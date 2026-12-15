#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
huave_extract.py
================
Extracts Huave-Spanish entries from Stairs & Scharfe de Stairs (1981),
Diccionario huave de San Mateo del Mar (assets/pdf/huv_diccionario_searchable.pdf),
and writes them as a JSON array, with every Huave form given in both the 1981
SIL spelling and the new orthography (see sil_to_new_orthography.py).

The PDF is a scan with an OCRmyPDF/Tesseract text layer.  The text layer has
no font information, and Tesseract reads the printed ü as ú, i, ii, il ...
So each page is also rendered and two things are measured on the image:

  * stroke width of every OCR word (mean horizontal run of dark pixels):
      bold ≈ 7-8.6 px, regular ≈ 5-6.2 px, italic ≈ 4-4.7 px at 300 dpi.
    Bold marks headwords and Huave example sentences.
  * marks above the x-height of bold words: two dots side by side are a
    diaeresis, so the OCR letters under them are rewritten as ü.

Layout: two columns.  A line starting at the column margin with a bold word
starts an entry; deeper indented lines starting bold are derived sub-entries;
everything else continues the current (sub-)entry.

Every uncertain decision is recorded in the entry's "flags" and in a review
TSV, for hand correction in huave_overrides.json (applied last, by entry id).

Requires: pdfplumber, numpy, scipy.
Usage:  huave_extract.py [--pages 28-37] [--out FILE] [--review FILE]
"""

import argparse
import csv
import json
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

import numpy as np
import pdfplumber
from scipy import ndimage

SCRIPTS = Path(__file__).resolve().parent
REPO_ROOT = SCRIPTS.parent
sys.path.insert(0, str(SCRIPTS))
from sil_to_new_orthography import convert, load_exceptions  # noqa: E402

PDF_PATH = REPO_ROOT / "assets/pdf/huv_diccionario_searchable.pdf"
OUTPUT_PATH = REPO_ROOT / "assets/json/huave_dictionary.json"
REVIEW_PATH = SCRIPTS / "huave_review.tsv"
OVERRIDES_PATH = SCRIPTS / "huave_overrides.json"
EXCEPTIONS_PATH = SCRIPTS / "huv_orth_exceptions.tsv"

PAGE_OFFSET = 25        # printed page = PDF page - 25
FIRST_PAGE, LAST_PAGE = 28, 211   # 1-based PDF pages of the Huave-Spanish part

DPI = 300
S = DPI / 72
BOLD_MIN = 6.6          # default bold threshold (px); each page gets its own (print density varies)
BOLD_BAND = 0.4         # +/- around the page threshold: borderline
HEADER_BOTTOM = 52      # pt; running header and page number sit above this
HEADING_HEIGHT = 9.5    # pt; taller OCR words are section letters / titles
LINE_TOL = 3.0          # pt
SUB_INDENT = 18.0       # pt beyond the margin: derived sub-entry (continuations sit at ~10)
ODD_INDENT = (13.0, 18.0)  # neither: usually the OCR dropped the line's first word

POS = {
    "s", "adj", "adv", "vi", "vt", "vr", "vp", "conj", "prep", "pron", "interj",
    "part", "ra", "sub", "voc", "imp", "num", "pref", "suf",
}
POS_OCR = {"$": "s", "S": "s", "5": "s", "vf": "vt", "ví": "v?", "vl": "vi", "adj.": "adj",
           "vi]": "vi", "vt]": "vt", "vi:": "vi", "vt:": "vt", "vit": "vt", "vir": "vr",
           "vií": "v?", "vÍ": "v?", "vil": "vi", "vic": "vi", "ad;": "adj", "ad": "adj",
           "¿mp": "imp", "ímp": "imp", "vit]": "vt"}
VERB_CLASS = re.compile(r"^[AEIO]$|^/$")
NOUN_CLASS = re.compile(r"^[a-zñ]+-[AEIO4]$|^-[AEIO4]$")
SENSE_NO = re.compile(r"^(\d+|[lI])[lI]?\.$")   # OCR reads "1." as "1l." or "l."
# word class with its class code run together by the OCR: vtA, so-E, smi-A, vt4
FUSED = re.compile(r"^(v[a-zí]{1,2}|s|adj)([AEIO/4]|[a-z]{1,2}-[AEIO4])$")
APPENDIX = re.compile(r"^(A[pv][eé]nd|[A-F],?$)")   # "Véase A 9, paradigma 39" = Appendix A
SENT_END = re.compile(r"[.?!]$")
OCR_SUSPECT = re.compile(r"[$¡|)}{\[\]0-9]")
U_LIKE = set("iíúuüùlI1!¡|")


# ---------------------------------------------------------------------------
# Image measurements
# ---------------------------------------------------------------------------

def stroke_width(a):
    tot = n = 0
    for row in a:
        d = np.diff(np.concatenate([[0], row.astype(np.int8), [0]]))
        st, en = np.where(d == 1)[0], np.where(d == -1)[0]
        if len(st):
            tot += (en - st).sum()
            n += len(st)
    return tot / n if n else 0.0


def crop(img, w, pad_top=10, pad_bot=3):
    x0, x1 = int(w["x0"] * S) - 1, int(w["x1"] * S) + 2
    t, b = int(w["top"] * S) - pad_top, int(w["bottom"] * S) + pad_bot
    return img[max(t, 0):b, max(x0, 0):x1], max(x0, 0)


def diacritics(img, w):
    """Blobs above the x-height: list of (x_center_pt, kind) with kind in
    'pair' (diaeresis), 'pair+acute' (ǘ) or 'single'."""
    a, ox = crop(img, w)
    if a.size == 0:
        return []
    lab, _ = ndimage.label(a)
    comps = []
    for i, sl in enumerate(ndimage.find_objects(lab), 1):
        ys, xs = sl
        comps.append({"y0": ys.start, "y1": ys.stop, "x": (xs.start + xs.stop) / 2,
                      "y": (ys.start + ys.stop) / 2, "w": xs.stop - xs.start,
                      "h": ys.stop - ys.start, "area": int((lab[sl] == i).sum())})
    letters = [c for c in comps if c["area"] > 60]
    if not letters:
        return []
    # top of the x-height: most letters have no ascender, so take a low quantile
    xtop = np.percentile([c["y0"] for c in letters], 75)
    blobs = [c for c in comps if 6 <= c["area"] <= 60 and c["h"] <= 8 and c["w"] <= 10
             and c["y1"] <= xtop + 1]
    blobs.sort(key=lambda b: b["x"])
    out, used = [], set()
    for i, b in enumerate(blobs):
        if i in used:
            continue
        nxt = blobs[i + 1] if i + 1 < len(blobs) else None
        if (nxt and nxt["x"] - b["x"] <= 8.5 and abs(nxt["y"] - b["y"]) <= 2
                and b["w"] <= 7 and nxt["w"] <= 7
                and max(b["area"], nxt["area"]) <= 1.6 * min(b["area"], nxt["area"])):
            used |= {i, i + 1}
            cx = (b["x"] + nxt["x"]) / 2
            kind = "pair"
            for j, c in enumerate(blobs):   # acute sitting above the pair
                if j not in used and abs(c["x"] - cx) < 4 and c["y"] < min(b["y"], nxt["y"]) - 2:
                    used.add(j)
                    kind = "pair+acute"
            out.append(((ox + cx) / S, kind))
        else:
            out.append(((ox + b["x"]) / S, "single"))
    return out


def repair_u(img, w):
    """Rewrite OCR letters lying under a diaeresis as ü / ǘ.
    Returns (new_text, list_of_flags)."""
    text, chars = w["text"], w["chars"]
    flags = []
    found = diacritics(img, w)
    marks = [m for m in found if m[1] != "single"]
    singles = [m[0] for m in found if m[1] == "single"]
    if not marks:
        if "ú" in text:
            flags.append("ú-unverified")
        return text, flags
    letters = list(text)
    centers = [(c["x0"] + c["x1"]) / 2 for c in chars]
    drop = set()
    for x, kind in marks:
        cand = [i for i, c in enumerate(letters) if c in U_LIKE and i not in drop]
        if not cand:
            flags.append("diaeresis-without-letter")
            continue
        i = min(cand, key=lambda k: abs(centers[k] - x))
        if abs(centers[i] - x) > 4:
            flags.append("diaeresis-far-from-letter")
            continue
        if any(letters[k] not in U_LIKE and abs(centers[k] - x) < abs(centers[i] - x) - 0.5
               for k in range(len(letters))):
            flags.append(f"ü-uncertain:{text}")
        # absorb a neighbouring u-like letter: OCR often splits ü into 'ii', 'il', 'li'
        for j in (i - 1, i + 1):
            if (0 <= j < len(letters) and letters[j] in "iIl1!|úu" and j not in drop
                    and abs(centers[j] - x) < 3.2
                    # a real i has its own dot just beside the diaeresis
                    and not any(0 < (x - sx) * (1 if j < i else -1) < 4.5 for sx in singles)):
                drop.add(j)
        letters[i] = "ǘ" if kind == "pair+acute" else "ü"
    out = "".join(c for k, c in enumerate(letters) if k not in drop)
    if out != text:
        # one-for-one swaps (ú→ü) are safe; merging letters (ii→ü) needs a look
        flags.append(f"{'fix:ü' if len(out) == len(text) else 'ü-merge'}:{text}→{out}")
    if "ú" in out:
        flags.append("ú-unverified")
    return out, flags


_last_thr = [BOLD_MIN]


def bold_threshold(sws):
    """Otsu split of a page's stroke widths into regular/italic vs bold."""
    v = np.array([x for x in sws if x > 0])
    if len(v) < 60:
        return None
    best, thr = -1, BOLD_MIN
    for t in np.arange(4.5, 8.5, 0.05):
        lo, hi = v[v < t], v[v >= t]
        if len(lo) < 10 or len(hi) < 10:
            continue
        between = len(lo) * len(hi) * (lo.mean() - hi.mean()) ** 2
        if between > best:
            best, thr = between, t
    return thr


def smooth_bold(toks, thr):
    """A borderline word whose style differs from both neighbours takes theirs."""
    for k in range(1, len(toks) - 1):
        t, a, b = toks[k], toks[k - 1], toks[k + 1]
        if (a["bold"] == b["bold"] != t["bold"]
                and abs(t["sw"] - thr) <= BOLD_BAND):
            t["bold"] = a["bold"]
            t["flags"].append(f"fix:bold:{t['text']}:{t['sw']}")
    # sense numbers are bold in print but are not Huave
    for t in toks:
        if SENSE_NO.match(t["text"]):
            t["bold"] = False


# ---------------------------------------------------------------------------
# Page -> styled lines
# ---------------------------------------------------------------------------

def page_lines(pg, pno):
    img = np.asarray(pg.to_image(resolution=DPI).original.convert("L")) < 140
    mid = pg.width / 2
    words = pg.extract_words(return_chars=True, keep_blank_chars=False)
    cols = {0: [], 1: []}
    for w in words:
        if w["bottom"] < HEADER_BOTTOM or (w["bottom"] - w["top"]) > HEADING_HEIGHT:
            continue
        a, _ = crop(img, w, 0, 1)
        sw = stroke_width(a) if a.size else 0
        tok = {"text": w["text"], "x0": w["x0"], "top": w["top"], "sw": round(sw, 2),
               "flags": [], "page": pno}
        tok["_w"] = w
        cols[0 if w["x0"] < mid else 1].append(tok)
    thr = bold_threshold([t["sw"] for c in cols.values() for t in c])
    if thr is None:                 # too little text: reuse the previous page's
        thr = _last_thr[0]
    _last_thr[0] = thr
    for c in cols.values():
        for t in c:
            t["bold"], t["thr"] = t["sw"] >= thr, round(thr, 2)
    lines = []
    for ci in (0, 1):
        ws = sorted(cols[ci], key=lambda t: (t["top"], t["x0"]))
        col_lines = []
        for t in ws:
            if col_lines and abs(col_lines[-1][0]["top"] - t["top"]) < LINE_TOL:
                col_lines[-1].append(t)
            else:
                col_lines.append([t])
        col_lines = [sorted(l, key=lambda t: t["x0"]) for l in col_lines]
        smooth_bold([t for l in col_lines for t in l], thr)
        for l in col_lines:
            for t in l:
                w = t.pop("_w")
                if t["bold"]:
                    t["text"], f = repair_u(img, w)
                    t["flags"] += f
        # drop isolated short tokens (lone letter headings the height filter missed)
        col_lines = [l for l in col_lines if not (len(l) == 1 and len(l[0]["text"]) <= 3
                                                   and l[0]["text"][:1].isupper())]
        if not col_lines:
            continue
        margin = np.percentile([l[0]["x0"] for l in col_lines], 5)
        for l in col_lines:
            lines.append({"indent": l[0]["x0"] - margin, "tokens": l, "page": pno})
    return lines


# ---------------------------------------------------------------------------
# Lines -> raw entries -> parsed entries
# ---------------------------------------------------------------------------

def unbolded_headword(tokens):
    """A line-initial word measured as regular but followed by a word class:
    short headwords (pet, coy, ayac) carry too little ink to measure."""
    if len(tokens) < 2 or tokens[0]["bold"]:
        return False
    w, nxt = tokens[0]["text"].rstrip(","), tokens[1]["text"]
    return (bool(re.fullmatch(r"-?[a-zñáéíóúüǘ]+-?", w))
            and bool(norm_pos(nxt) or (FUSED.match(nxt) and norm_pos(FUSED.match(nxt).group(1)))))


def group_entries(lines):
    entries, cur = [], None
    for ln in lines:
        first = ln["tokens"][0]
        if (ln["indent"] < 4 or ln["indent"] >= SUB_INDENT) and unbolded_headword(ln["tokens"]):
            first["bold"] = True
            first["flags"].append(f"fix:headword-bold:{first['text']}")
        if ln["indent"] < 4 and first["bold"]:
            cur = {"page": ln["page"], "tokens": list(ln["tokens"]), "subs": []}
            entries.append(cur)
        elif ln["indent"] >= SUB_INDENT and first["bold"] and cur is not None:
            cur["subs"].append({"page": ln["page"], "tokens": list(ln["tokens"])})
        elif cur is not None:
            (cur["subs"][-1] if cur["subs"] else cur)["tokens"].extend(ln["tokens"])
            if ODD_INDENT[0] <= ln["indent"] < ODD_INDENT[1] and not cur["subs"]:
                cur.setdefault("flags", []).append(f"word-missing-before:{first['text']}")
        if ln["indent"] < 4 and not first["bold"] and cur is not None:
            cur.setdefault("flags", []).append(f"margin-line-not-bold:{first['text']}")
    return entries


def huave_text(toks):
    return " ".join(t["text"] for t in toks)


def to_new(text, exc):
    def sub(m):
        w = m.group(0)
        key = w.lower()
        if key in exc:
            action, new = exc[key]
            if action == "keep":
                return w
            if action == "set":
                return new
        return convert(w)[0]
    return re.sub(r"[^\W\d_]+", sub, text)


def sense_no(m):
    return int(m.group(1)) if m.group(1).isdigit() else 1


def norm_pos(t):
    s = t.strip(".,;")
    if s in POS:
        return s
    return POS_OCR.get(t) or POS_OCR.get(s)


def parse_tokens(toks, exc, flags):
    """Parse one (sub-)entry's token stream."""
    i, n = 0, len(toks)
    hw = []
    while i < n and (toks[i]["bold"] or (toks[i]["text"] in ("...", "…") and i + 1 < n
                                          and toks[i + 1]["bold"])):
        hw.append(toks[i])
        i += 1
    headword = huave_text(hw).rstrip(",")
    senses, sense = [], None
    related, see, paradigms = [], [], []

    def new_sense(num=None):
        s = {"n": num, "pos": None, "grammar": [], "gloss": [], "notes": [], "examples": []}
        senses.append(s)
        return s

    sense = new_sense()
    state = "pos"   # pos -> gloss -> ex_huv -> ex_spa
    while i < n:
        t = toks[i]
        txt = t["text"]
        m = SENSE_NO.match(txt)
        if m:
            if sense["gloss"] or sense["examples"]:
                sense = new_sense(sense_no(m))
            else:
                sense["n"] = sense_no(m)
            state = "pos"
            i += 1
            continue
        if txt in ("Véase", "Vease", "véase"):
            j = i + 1
            ref = []
            while j < n and not (toks[j]["text"] in ("Dim", "Aum") or SENSE_NO.match(toks[j]["text"])):
                ref.append(toks[j]["text"])
                j += 1
                in_app = any(APPENDIX.match(r) for r in ref)
                if SENT_END.search(ref[-1]):
                    break
                if (not in_app and not ref[-1].endswith(",") and j < n and not toks[j]["bold"]
                        and not APPENDIX.match(toks[j]["text"])):
                    break
            k = next((x for x, r in enumerate(ref) if APPENDIX.match(r)), len(ref))
            if k < len(ref):
                app = " ".join(ref[k:]).rstrip(".")
                app = re.sub(r"^A[pv][eé]ndice\s+", "", app)
                paradigms.append("Apéndice " + app)
            ref_s = " ".join(ref[:k]).rstrip(".")
            see += [r.strip() for r in ref_s.split(",") if r.strip()]
            i = j
            state = "gloss"
            continue
        dm = re.match(r"^\W?\d?(Dim|Aum)$", txt)
        if dm:
            txt = dm.group(1)
            j = i + 1
            form = []
            while j < n and toks[j]["bold"]:
                form.append(toks[j]["text"])
                j += 1
            if not form and j < n:          # bold missed: take one word
                form.append(toks[j]["text"])
                j += 1
                flags.append(f"{txt}-target-not-bold")
            related.append({"type": "diminutive" if txt == "Dim" else "augmentative",
                            "form": " ".join(form).rstrip(".")})
            i = j
            continue
        if state == "pos" and not t["bold"]:
            fm = FUSED.match(txt)
            if fm and norm_pos(fm.group(1)):
                code = fm.group(2).replace("4", "A")
                toks = toks[:i] + [dict(t, text=fm.group(1)), dict(t, text=code)] + toks[i + 1:]
                n += 1
                txt = fm.group(1)
            p = norm_pos(txt)
            if p:
                sense["pos"] = p
                i += 1
                while i < n and not toks[i]["bold"] and (
                        VERB_CLASS.match(toks[i]["text"]) or NOUN_CLASS.match(toks[i]["text"])
                        or toks[i]["text"] in ("(esp)", "pl", "pret", "3", "fut", "imp", "(zap)", "antig")):
                    g = toks[i]["text"]
                    sense["grammar"].append("I" if g == "/" else g.replace("4", "A"))
                    i += 1
                state = "gloss"
                continue
            state = "gloss"
        if (state == "gloss" and not t["bold"] and txt[:1].isupper() and t["sw"] >= t["thr"] - 0.6
                and i + 1 < n and toks[i + 1]["bold"]):
            t = toks[i] = dict(t, bold=True)    # first word of an example read as regular
            flags.append(f"fix:bold:{txt}")
        if t["bold"]:
            if state in ("gloss", "pos") or state == "ex_spa":
                sense["examples"].append({"huv": [], "spa": []})
            sense["examples"][-1]["huv"].append(t)
            state = "ex_huv"
        elif state == "ex_huv" or state == "ex_spa":
            sense["examples"][-1]["spa"].append(txt)
            state = "ex_spa"
        else:
            sense["gloss"].append(txt)
        i += 1

    out_senses = []
    prev_pos = None
    for s in senses:
        gloss = " ".join(s["gloss"])
        notes = re.findall(r"\(([^)]*)\)", gloss)
        gloss = re.sub(r"\s*\([^)]*\)\s*", " ", gloss).strip(" ,;")
        obj = re.match(r"^(lo|la|los|las)\b", gloss)
        if s["pos"] == "v?":    # OCR 'ví' is italic vt or vi: vt if the gloss has an object clitic
            s["pos"] = "vt" if obj else "vi"
            flags.append(f"fix:pos:ví→{s['pos']}" if obj else "pos-guessed:vi")
        elif s["pos"] == "vi" and obj:
            s["pos"] = "vt"
            flags.append("fix:pos:vi→vt (object clitic)")
        elif s["pos"] == "vr" and obj:
            flags.append("pos-vr-with-object")
        if s["pos"] is None and prev_pos and (gloss or s["examples"]):
            s["pos"] = prev_pos     # the class code is printed once, for the first sense
        prev_pos = s["pos"] or prev_pos
        exs = []
        for e in s["examples"]:
            huv = huave_text(e["huv"])
            if re.match(r"^l[^aeiouáéíóúüǘl\W]", huv):   # OCR l for a sentence-initial I
                flags.append(f"fix:I:{huv.split()[0]}")
                huv = "I" + huv[1:]
            exs.append({"huv_sil": huv, "huv": to_new(huv, exc), "spa": " ".join(e["spa"])})
            if not e["spa"]:
                flags.append("example-without-translation")
        if not (gloss or exs or s["pos"]):
            continue
        out_senses.append({"n": s["n"], "pos": s["pos"], "grammar": s["grammar"],
                           "gloss": gloss, "notes": notes, "examples": exs})
    if not out_senses or not any(s["gloss"] for s in out_senses):
        flags.append("no-gloss")
    if (any(s["pos"] is None for s in out_senses) and not see
            and " " not in headword.split(",")[0].strip()):
        flags.append("no-pos")
    for t in toks:
        flags.extend(t["flags"])
        if t["bold"] and OCR_SUSPECT.search(t["text"]) and not SENSE_NO.match(t["text"]):
            flags.append(f"ocr-suspect:{t['text']}")
    return {
        "headword_sil": headword,
        "headword": to_new(headword, exc),
        "senses": out_senses,
        "see": [{"form": to_new(x, exc), "form_sil": x} for x in see],
        "related": [dict(r, form=to_new(r["form"], exc), form_sil=r["form"]) for r in related],
        "paradigms": paradigms,
    }


def slug(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]+", "_", s).strip("_") or "x"


def build(pages, exc):
    pdf = pdfplumber.open(PDF_PATH)
    lines = []
    for p in pages:
        lines += page_lines(pdf.pages[p - 1], p)
        print(f"page {p}", file=sys.stderr)
    raw = group_entries(lines)
    out, ids = [], Counter()
    for r in raw:
        flags = list(r.get("flags", []))
        e = parse_tokens(r["tokens"], exc, flags)
        base = slug(e["headword"])
        ids[base] += 1
        e = {"id": f"{base}_{ids[base]}", "page": r["page"], **e, "subentries": []}
        for s in r["subs"]:
            sflags = []
            sub = parse_tokens(s["tokens"], exc, sflags)
            sub.pop("subentries", None)
            e["subentries"].append(sub)
            flags += [f"sub:{f}" for f in sflags]
        e["flags"] = sorted(set(flags))
        out.append(e)
    return out


def apply_overrides(entries):
    if not OVERRIDES_PATH.exists():
        return entries
    ov = json.loads(OVERRIDES_PATH.read_text(encoding="utf-8"))
    by_id = {e["id"]: e for e in entries}
    for eid, patch in ov.items():
        if eid.startswith("_"):
            continue
        if patch is None:
            by_id.pop(eid, None)
        elif eid in by_id:
            by_id[eid].update(patch)
            by_id[eid]["flags"] = []
        else:
            print(f"override for unknown id {eid}", file=sys.stderr)
    return [e for e in entries if e["id"] in by_id]


def is_fix(f):
    return f.startswith(("fix:", "sub:fix:"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pages", default=f"{FIRST_PAGE}-{LAST_PAGE}")
    ap.add_argument("--out", default=str(OUTPUT_PATH))
    ap.add_argument("--review", default=str(REVIEW_PATH))
    a = ap.parse_args()
    lo, _, hi = a.pages.partition("-")
    pages = range(int(lo), int(hi or lo) + 1)
    exc = load_exceptions(EXCEPTIONS_PATH)
    entries = apply_overrides(build(pages, exc))
    with open(a.review, "w", encoding="utf-8", newline="") as f:
        wr = csv.writer(f, delimiter="\t")
        wr.writerow(["id", "pdf_page", "headword_sil", "flags", "auto_fixes"])
        for e in entries:
            fl = [f for f in e["flags"] if not is_fix(f)]
            fx = [f[4:] for f in e["flags"] if is_fix(f)]
            if fl or fx:
                wr.writerow([e["id"], e["page"], e["headword_sil"], " | ".join(fl), " | ".join(fx)])
    fc = Counter(f.split(":")[0] if not is_fix(f) else "fix:" + f.split(":")[1 + f.startswith("sub:")]
                 for e in entries for f in e["flags"])
    flagged = sum(1 for e in entries if any(not is_fix(f) for f in e["flags"]))
    # The site gets the printed page and only the flags still needing review.
    for e in entries:
        e["page"] = e.pop("page") - PAGE_OFFSET
        e["flags"] = [f for f in e["flags"] if not is_fix(f)]
    Path(a.out).write_text(json.dumps(entries, ensure_ascii=False, separators=(",", ":")),
                           encoding="utf-8")
    print(f"{len(entries)} entries, {flagged} flagged for review -> {a.out}")
    for k, v in fc.most_common():
        print(f"  {k:32} {v}")


if __name__ == "__main__":
    main()
