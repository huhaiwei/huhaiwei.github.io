#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
huave_forms.py
==============
Builds assets/json/huave_forms.json: a table from inflected Huave word forms
to the dictionary entries they belong to, so the dictionary page can find
"tarangas" under arang.

Forms come from the dictionary's own example sentences and from the CoNLL-U
corpora in _scripts/huave/corpora/.  Each form is analysed with apertium-huv
(_scripts/huave/apertium-huv/huv.automorf.hfst).  apertium-huv lemmas are stems
("rang"), while the dictionary lists verbs by their present 3sg form ("arang"),
so the dictionary headwords are analysed too, to map stems to entries.  Forms
the analyser does not know fall back to the corpus LEMMA column.

All Huave here is in the new orthography (the analyser's).

Requires: hfst (Python bindings).
Usage:  huave_forms.py
"""

import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import hfst

SCRIPTS = Path(__file__).resolve().parent
REPO_ROOT = SCRIPTS.parent
ANALYSER = SCRIPTS / "huave/apertium-huv/huv.automorf.hfst"
CORPORA = SCRIPTS / "huave/corpora"
DICT_PATH = REPO_ROOT / "assets/json/huave_dictionary.json"
OUT_PATH = REPO_ROOT / "assets/json/huave_forms.json"
GENERATOR = SCRIPTS / "huave/apertium-huv/huv.autogen.hfst"
PARADIGMS_PATH = REPO_ROOT / "assets/json/huave_paradigms.json"

# Verb paradigm shown on the page: tenses (columns) x persons (rows), as
# apertium-huv tag strings.
TENSES = [("pres", "present"), ("past", "past"), ("prog", "progressive"),
          ("subj", "subordinate"), ("irre><dep", "irrealis")]
PERSONS = [("sg1", "1sg"), ("sg2", "2sg"), ("sg3", "3sg"), ("du1", "1du (incl.)"),
           ("pl1><ex", "1pl (excl.)"), ("pl1><in", "1pl (incl.)"), ("pl2", "2pl"),
           ("pl3", "3pl")]

# The generator offers every vowel variant of a person suffix; the entry's
# suffix class (A, E, I, O) picks one (grammar appendix 0.6, 2.1.2).  Listed in
# order of preference; checked against the corpus.
CLASS_SUFFIXES = {
    "A": ["as", "ar", "an", "aats", "üw", "aw"],
    "E": ["iüs", "üs", "iür", "ür", "iün", "ün", "iüts", "üts", "iw"],
    "I": ["ias", "eas", "iar", "ear", "ian", "ean", "iaats", "eaats", "iaw", "eaw"],
    "O": ["os", "or", "on", "oots", "oj", "ej", "ow"],
}

WORD = re.compile(r"[^\W\d_]+")
FLAG = re.compile(r"@[^@]*@")
TAG = re.compile(r"<([^>]+)>")

# Main word-class tags of apertium-huv.
POS_TAGS = {"v", "n", "adv", "adj", "prn", "pr", "num", "det", "ij", "cnjsub", "cnjcoo",
            "part", "cop"}

# Readable labels for the tags shown on the page; others are dropped.
LABELS = {
    "past": "past", "pres": "present", "irre": "irrealis", "prog": "progressive",
    "subj": "subordinate", "dep": "dependent", "stat": "stative", "punt": "punctual",
    "refl": "reflexive", "caus": "causative", "pl": "plural",
    "sg1": "1sg", "sg2": "2sg", "sg3": "3sg", "pl1": "1pl", "pl2": "2pl", "pl3": "3pl",
    "du1": "1du",
    "px1sg": "my", "px2sg": "your (sg)", "px3sg": "his/her/its", "px1pl": "our",
    "px2pl": "your (pl)", "px3pl": "their", "px1du": "our (du)",
}
ORDER = list(LABELS)

# Derivational tags: arang and arangüy (refl) are separate entries with one stem.
DERIV = {"refl", "caus", "stat", "punt"}


def parse(analysis):
    """'@..@<past><sg1>rang<v><tv>@..@' -> (lemma, pos, [tags])"""
    a = FLAG.sub("", analysis)
    lemma = TAG.sub("", a)
    tags = TAG.findall(a)
    pos = next((t for t in tags if t in POS_TAGS), None)
    return lemma, pos, tuple(tags)


def describe(tags):
    seen = [t for t in ORDER if t in tags]
    return " ".join(LABELS[t] for t in seen)


def corpus_tokens():
    """(form, lemma) pairs from every .conllu file in the corpora folder."""
    for path in sorted(CORPORA.glob("*.conllu")):
        for line in open(path, encoding="utf-8"):
            f = line.rstrip("\n").split("\t")
            if len(f) == 10 and f[0].isdigit() and WORD.fullmatch(f[1]):
                yield f[1].lower(), f[2].lower()


def main():
    fst = hfst.HfstInputStream(str(ANALYSER)).read()
    cache = {}

    def lookup(w):
        if w not in cache:
            cache[w] = sorted({parse(a) for a, _ in fst.lookup(w)},
                              key=lambda x: (x[0], x[1] or "", x[2]))
        return cache[w]

    entries = json.loads(DICT_PATH.read_text(encoding="utf-8"))

    # Headword variants (and derived forms) of each entry, new spelling.
    headwords = defaultdict(list)          # form -> [entry id]
    for e in entries:
        forms = [e["headword"]] + [s["headword"] for s in e["subentries"]]
        for f in forms:
            for v in f.split(","):
                v = v.strip().lower()
                if WORD.fullmatch(v) and e["id"] not in headwords[v]:
                    headwords[v].append(e["id"])

    # Stem -> entries, from the analyses of the headwords themselves.  For a
    # verb the citation form is the present 3sg; other words are taken as is.
    def key(lemma, pos, tags):
        return lemma, pos, tuple(sorted(DERIV & set(tags)))

    by_stem = defaultdict(list)            # (lemma, pos, derivation) -> [entry id]
    for form, ids in headwords.items():
        for lemma, pos, tags in lookup(form):
            if pos == "v" and not ({"pres", "sg3"} <= set(tags)):
                continue
            for i in ids:
                if i not in by_stem[key(lemma, pos, tags)]:
                    by_stem[key(lemma, pos, tags)].append(i)
    by_lemma = defaultdict(list)           # lemma -> [entry id], any pos
    for (lemma, _, _), ids in by_stem.items():
        for i in ids:
            if i not in by_lemma[lemma]:
                by_lemma[lemma].append(i)

    # Word forms to cover.
    forms = Counter()
    corpus_lemmas = defaultdict(Counter)
    for e in entries:
        for s in e["senses"]:
            for x in s["examples"]:
                forms.update(w.lower() for w in WORD.findall(x["huv"]))
    for form, lemma in corpus_tokens():
        forms[form] += 1
        corpus_lemmas[form][lemma] += 1

    out, stats = {}, Counter()
    unknown_stems = Counter()
    for form, n in forms.items():
        if form in headwords:
            stats["is a headword"] += 1
            continue
        links = []
        analyses = lookup(form)
        for lemma, pos, tags in analyses:
            ids = by_stem.get(key(lemma, pos, tags)) or by_lemma.get(lemma) or []
            if not ids:
                unknown_stems[f"{lemma}<{pos}>"] += n
            for i in ids:
                links.append([i, describe(tags)])
        if not analyses and corpus_lemmas.get(form):
            for lemma in corpus_lemmas[form]:
                for i in by_lemma.get(lemma) or headwords.get(lemma) or []:
                    links.append([i, ""])
            stats["via corpus lemma"] += bool(links)
        # Dedupe, keeping the first description per entry and joining others.
        merged = {}
        for i, desc in links:
            merged.setdefault(i, [])
            if desc and desc not in merged[i]:
                merged[i].append(desc)
        if merged:
            out[form] = [[i, "; ".join(d)] for i, d in merged.items()]
            stats["linked"] += 1
        elif analyses:
            stats["analysed, stem not in dictionary"] += 1
        else:
            stats["not analysed"] += 1

    OUT_PATH.write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":"), sort_keys=True),
                        encoding="utf-8")
    write_paradigms(entries, fst)
    print(f"{len(forms)} word types ({sum(forms.values())} tokens) -> {len(out)} linked forms -> {OUT_PATH}")
    for k, v in stats.most_common():
        print(f"  {k:36} {v}")
    print("most frequent stems with no dictionary entry:",
          ", ".join(f"{k} ({v})" for k, v in unknown_stems.most_common(15)), file=sys.stderr)


def write_paradigms(entries, fst):
    """Generate the paradigm of every verb entry that has a suffix class."""
    gen = hfst.HfstInputStream(str(GENERATOR)).read()

    def pick(raw_forms, cls):
        """Forms whose person suffix (text after the last flag) suits the class."""
        cands = []
        for raw in raw_forms:
            suffix = FLAG.split(raw)[-1]
            form = FLAG.sub("", raw)
            if not suffix:
                rank = 0
            elif suffix in CLASS_SUFFIXES[cls]:
                rank = 1 + CLASS_SUFFIXES[cls].index(suffix)
            else:
                continue
            cands.append((rank, form))
        if not cands:
            return []
        best = min(r for r, _ in cands)
        return sorted({f for r, f in cands if r == best})

    verbs, n_forms = {}, 0
    for e in entries:
        if " " in e["headword"] or "," in e["headword"]:
            continue
        verb_senses = [s for s in e["senses"] if s["pos"] in ("vt", "vi", "vr", "vp")]
        cls = next((g for s in verb_senses for g in s["grammar"] if g in CLASS_SUFFIXES), None)
        if not cls:
            continue
        want = {"vt": "<tv>", "vi": "<iv>"}.get(verb_senses[0]["pos"])
        rests = []
        for raw, _ in fst.lookup(e["headword"].lower()):
            a = FLAG.sub("", raw)
            m = re.match(r"^<pres><sg3>(.*<v>.*)$", a)
            if m:
                rests.append(m.group(1))
        if want and any(want in r for r in rests):
            rests = [r for r in rests if want in r]
        if not rests:
            continue
        rest = sorted(rests)[0]
        table = []
        for p_tag, _ in PERSONS:
            row = []
            for t_tag, _ in TENSES:
                forms = pick([f for f, _ in gen.lookup(f"<{t_tag}><{p_tag}>{rest}")], cls)
                row.append(forms)
                n_forms += len(forms)
            table.append(row)
        if any(any(c) for r in table for c in r):
            verbs[e["id"]] = table
    out = {"tenses": [t for _, t in TENSES], "persons": [p for _, p in PERSONS], "verbs": verbs}
    PARADIGMS_PATH.write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")),
                              encoding="utf-8")
    print(f"paradigms for {len(verbs)} verbs ({n_forms} forms) -> {PARADIGMS_PATH}")


if __name__ == "__main__":
    main()
