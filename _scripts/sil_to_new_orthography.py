#!/usr/bin/env python3
"""Convert the Huave text of our CoNLL-U files from SIL spelling to the recent orthography
used by apertium-huv (k, kw, g, ǘ ...).  Runs AFTER alignment, on the .conllu files.

Usage:
  python3 sil_to_new_orthography.py IN.conllu [--lexc apertium-huv.huv.lexc]
                                    [--exceptions huv_orth_exceptions.tsv] [--out OUT.conllu]
                                    
Example Call:
    for b in i ii iii; do
    python3 ../sil_to_new_orthography.py cuentos_huaves_$b.huv-spa.conllu \
        --lexc ../apertium-huv/apertium-huv.huv.lexc \
        --exceptions ../huv_orth_exceptions.tsv
    done

What it does, per token (punctuation untouched, accents kept):
  ý -> ǘ ; qu(e|i) -> k ; cu+vowel -> kw ; other c -> k (not ch) ; gu(e|i) -> g ; any word with c before e/i is Spanish: left whole
Then, for forms that are Spanish loans written the Spanish way, it keeps the SIL spelling:
  * a form that the lexicon lists verbatim (e.g. calle, carret, casa)   -> kept
  * a form listed in the exceptions file (keep | set | convert)         -> as told
Sentence level: the printed SIL text goes to '# text[orig]', '# text' is rebuilt from the
converted tokens (SpaceAfter=No respected).  Token count, IDs and all other columns are untouched.
Outputs: OUT.conllu, OUT.orth_changes.tsv (every word type), OUT.loan_candidates.tsv (review list).
"""
import argparse, collections, csv, re, sys, unicodedata

VOW = "aeiouüáéíóúǘ"
RULES = [  # applied in this order; case is preserved
    # ("ý>ǘ",          re.compile("ý", re.I),                    "ǘ"), # this rule is no longer needed as ý was an OCR error that is now fixed directly by the build_huv_spa_conllu_v3 script
    ("qu>k",         re.compile(r"qu(?=[eiéí])", re.I),         "k"),
    ("cu>kw",        re.compile(r"cu(?=[%s])" % VOW, re.I),     "kw"),
    ("c>k",          re.compile(r"c(?!h)", re.I),               "k"),     # 'ch' is protected
    ("gu>g",         re.compile(r"gu(?=[eiéí])", re.I),         "g"),
]

def _case(repl, m):
    s = m.group(0)
    if len(s) > 1 and s.isupper():
        return repl.upper()
    if s[0].isupper():
        return repl[0].upper() + repl[1:]
    return repl

def convert(word):
    """-> (new_word, [rule names that fired])"""
    fired = []
    if re.search(r"c[eiéí]", word, re.I):      # Spanish /s/ spelling => a Spanish word: leave it whole
        return word, ["skip:c+e/i"]
    for name, rx, repl in RULES:
        new = rx.sub(lambda m: _case(repl, m), word)
        if new != word:
            fired.append(name); word = new
    return word, fired

def match_case(orig, new):
    if orig.isupper() and len(orig) > 1: return new.upper()
    if orig[:1].isupper(): return new[:1].upper() + new[1:]
    return new

def selftest():
    cases = {  # SIL -> new, from the apertium-huv write-up, the sample file and the lexicon
        "miquiej": "mikiej", "cuane": "kwane", "xecawüy": "xekawüy", "aliüc": "aliük", "acuiür": "akwiür",
        "nguineay": "ngineay", "nguiane": "ngiane", "quiaj": "kiaj", "Quiaj": "Kiaj", "xique": "xike",
        "xicuüw": "xikwüw", "micerca": "micerca", "chüc": "chük", "Chüc": "Chük", "CHÜC": "CHÜK", # "wýxan": "wǘxan",
        "ngwaj": "ngwaj", "condom": "kondom", "ndiüc": "ndiük", "áag": "áag", "tsüc": "tsük",
    }
    bad = {k: (convert(k)[0], v) for k, v in cases.items() if convert(k)[0] != v}
    assert not bad, f"selftest failed: {bad}"

# ---------------------------------------------------------------- inputs
def load_lexicon(path):
    """Surface forms of the apertium-huv .lexc (right side of lexical:surface)."""
    surf = set()
    for line in open(path, encoding="utf-8"):
        s = line.strip()
        if not s or s.startswith(("!", "LEXICON")):
            continue
        m = re.match(r"^(\S*?):(\S+)\s", s.split("!")[0] + " ")
        if m and "%" not in m.group(2) and "@" not in m.group(2):
            surf.add(m.group(2).lower())
    return surf

def load_exceptions(path):
    exc = {}
    try:
        f = open(path, encoding="utf-8")
    except FileNotFoundError:
        return exc
    for row in csv.reader((l for l in f if l.strip() and not l.startswith("#")), delimiter="\t"):
        form, action = row[0].strip().lower(), row[1].strip()
        new = row[2].strip() if len(row) > 2 else ""
        assert action in ("keep", "set", "convert"), f"bad action in exceptions: {row}"
        assert action != "set" or new, f"'set' needs a new form: {row}"
        exc[form] = (action, new)
    return exc

# ---------------------------------------------------------------- conllu
def parse(path):
    blocks, cur = [], []
    for line in open(path, encoding="utf-8").read().split("\n"):
        if line.strip() == "":
            if cur: blocks.append(cur); cur = []
        else:
            cur.append(line)
    if cur: blocks.append(cur)
    return blocks

def rebuild_text(tok_rows):
    out = ""
    for f in tok_rows:
        out += f[1] + ("" if "SpaceAfter=No" in f[9].split("|") else " ")
    return out.strip()

def strip_acc(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("infile")
    ap.add_argument("--lexc"); ap.add_argument("--exceptions", default="huv_orth_exceptions.tsv")
    ap.add_argument("--out")
    a = ap.parse_args()
    selftest()
    out = a.out or re.sub(r"\.conllu$", "", a.infile) + ".new-orth.conllu"
    stem = re.sub(r"\.conllu$", "", out)
    lex = load_lexicon(a.lexc) if a.lexc else set()
    exc = load_exceptions(a.exceptions)

    blocks = parse(a.infile)
    types = collections.OrderedDict()
    spa_hits = collections.Counter()
    new_blocks, n_tok = [], 0
    for b in blocks:
        if any(l.startswith("# text[orig] = ") for l in b):
            sys.exit("input already has text[orig]: refusing to convert twice")
        comments = [l for l in b if l.startswith("#")]
        toks = [l.split("\t") for l in b if not l.startswith("#")]
        assert all(len(t) == 10 for t in toks), "malformed token line"
        text = next(l[len("# text = "):] for l in comments if l.startswith("# text = "))
        spa = next((l[len("# text[spa] = "):] for l in comments if l.startswith("# text[spa] = ")), "")
        assert rebuild_text(toks) == text, f"tokens do not reproduce '# text' in {b[0]}"
        spa_words = set(re.findall(r"\w+", strip_acc(spa.lower())))
        for t in toks:
            n_tok += 1
            form = t[1]
            if "-" in t[0] or not re.search(r"\w", form):      # multiword-token ranges, punctuation
                continue
            key = form.lower()
            auto, rules = convert(form)
            if key in exc:
                action, newf = exc[key]
                status = {"keep": "kept (exceptions)", "convert": "converted (exceptions)",
                          "set": "set (exceptions)"}[action]
                new = form if action == "keep" else (auto if action == "convert" else match_case(form, newf))
            elif auto != form and key in lex and auto.lower() not in lex:
                new, status = form, "kept (lexicon lists this spelling, not the converted one)"
            else:
                new, status = auto, ("converted" if auto != form else "unchanged")
            ty = types.setdefault(key, {"sil": key, "new": new.lower(), "n": 0, "status": status,
                                        "rules": ">".join(rules), "spa": 0})
            ty["n"] += 1
            if len(key) >= 4 and strip_acc(key) in spa_words:
                ty["spa"] += 1
            t[1] = new
        new_text = rebuild_text(toks)
        nb = []
        for l in comments:
            if l.startswith("# text = "):
                nb += ["# text = " + new_text, "# text[orig] = " + text]
            else:
                nb.append(l)
        nb += ["\t".join(t) for t in toks]
        new_blocks.append(nb)
    open(out, "w", encoding="utf-8").write("\n\n".join("\n".join(b) for b in new_blocks) + "\n")

    # ---- reports
    kept_lex_stems = {k for k, v in types.items() if v["status"].startswith("kept") and len(k) >= 5}
    cand = []
    for k, v in types.items():
        sig = []
        if v["spa"]: sig.append(f"in own Spanish line ({v['spa']}x)")
        if re.search(r"[vzñf]|ll", k): sig.append("letters not used in native Huave stems")
        if re.search(r"c[eiéí]", k): sig.append("c before e/i = Spanish /s/: word left unconverted")
        if any(s in k and s != k for s in kept_lex_stems): sig.append("contains a lexicon-listed loan")
        if v["status"].startswith(("kept", "set")): sig.append(v["status"])
        if sig: cand.append((k, v, sig))
    with open(stem + ".orth_changes.tsv", "w", encoding="utf-8") as f:
        f.write("sil_form\tnew_form\ttokens\tstatus\trules\n")
        for v in sorted(types.values(), key=lambda v: (v["status"] == "unchanged", -v["n"])):
            f.write(f"{v['sil']}\t{v['new']}\t{v['n']}\t{v['status']}\t{v['rules']}\n")
    with open(stem + ".loan_candidates.tsv", "w", encoding="utf-8") as f:
        f.write("sil_form\tnew_form\ttokens\tstatus\tsignals\tdecision (fill in: keep|convert|set)\n")
        for k, v, sig in sorted(cand, key=lambda c: -c[1]["n"]):
            f.write(f"{k}\t{v['new']}\t{v['n']}\t{v['status']}\t{'; '.join(sig)}\t\n")

    # ---- summary
    c = collections.Counter(v["status"] for v in types.values())
    ct = collections.Counter()
    for v in types.values(): ct[v["status"]] += v["n"]
    print(f"{len(blocks)} sentences, {n_tok} tokens -> {out}")
    print("word types / tokens by status:")
    for s in c: print(f"  {s:38} {c[s]:5} types {ct[s]:6} tokens")
    if lex:
        before = {k for k in types if k in lex}; after = {k for k, v in types.items() if v["new"] in lex}
        tb = sum(types[k]["n"] for k in before); ta = sum(types[k]["n"] for k in after)
        print(f"exact lexicon-stem matches: {len(before)} -> {len(after)} types; {tb} -> {ta} tokens of "
              f"{sum(v['n'] for v in types.values())} word tokens")
    print(f"loan-candidate rows: {len(cand)} (see {stem}.loan_candidates.tsv)")

if __name__ == "__main__":
    main()
