---
layout: default
title: Biloxi dictionary 🦅
permalink: /biloxi-dictionary/
---

<div id="password-gate" style="text-align: center; margin-top: 50px;">
  <h3>This dictionary is private.</h3>
  <p>Please enter the password to view the contents.</p>
  <input type="password" id="pass-input" placeholder="Password" style="padding: 10px; border-radius: 5px; border: 1px solid var(--global-divider-color);" />
  <button type="button" onclick="window.checkPassword()" style="padding: 10px 20px; border-radius: 5px; cursor: pointer; background-color: var(--global-theme-color); color: white; border: none;">Enter</button>
  <p id="pass-error" style="color: red; display: none; margin-top: 10px;">Incorrect password.</p>
</div>

<div id="dictionary-content" style="display: none;" markdown="1">

Welcome to the digital Biloxi dictionary, a work in progress based on data from Kaufman's (2020) *Kadakathi Tanêks-Tąyosą*. You can search for Biloxi words or their English translations below. 

<details class="known-issues">
  <summary>Known issues (3)</summary>
  <ul>
    <li>Ofo cognates occasionally appear in English definitions (e.g. <i>adê</i>).</li>
    <li>A few letter-section headers appear as entries (e.g. <i>DDdd</i>).</li>
    <li>Some entries have no source listed.</li>
  </ul>
</details>

<style>
  /* Search box and Advanced toggle share one row; the box fills the width
     (overriding the 700px cap in style.css). */
  #search-row {
    display: flex;
    align-items: stretch;
    gap: 8px;
    margin-bottom: 20px;
  }

  #search { 
    flex: 1;
    min-width: 0;
    width: auto;
    max-width: none;
    box-sizing: border-box;
    padding: 10px; 
    font-size: 16px; 
    margin: 0;
    border: 1px solid var(--global-divider-color);
    background-color: var(--global-bg-color);
    color: var(--global-text-color);
    border-radius: 5px;
  }

  .dict-entry { 
    border-bottom: 1px solid var(--global-divider-color); 
    padding: 15px 10px; 
    margin-bottom: 15px; 
    border-radius: 5px;
    transition: background-color 1s ease-out;
  }

  .dict-entry h3 { 
    margin: 0 0 10px 0; 
  }

  /* Semantic domain (ZOOL, BOT…), small caps as in the source dictionary. */
  .dict-domain {
    text-transform: lowercase;
    font-variant: small-caps;
    letter-spacing: 0.05em;
    color: var(--global-text-color-light);
  }

  /* Part of speech / domain labels: click to filter by them. */
  .dict-label {
    color: inherit;
    text-decoration: none;
    cursor: pointer;
  }

  .dict-label:hover {
    color: var(--global-theme-color);
    text-decoration: underline dotted;
  }

  .adv-row .adv-label-value {
    flex: 1;
    min-width: 140px;
  }

  /* Known issues: collapsed by default, with the native disclosure triangle
     like the other toggles. */
  .known-issues {
    margin: 0 0 1rem;
    color: var(--global-text-color-light);
    font-size: 0.9em;
  }

  .known-issues summary {
    cursor: pointer;
  }

  .known-issues ul {
    margin: 6px 0 0;
  }

  .dict-source { 
    color: var(--global-text-color-light); 
    font-size: 0.85em; 
    display: block;
    margin-top: 10px;
  }

  .dict-conjugation {
    margin-top: 10px;
    font-size: 0.9em;
    background-color: var(--global-bg-color);
    border: 1px solid var(--global-divider-color);
    padding: 10px;
    border-radius: 5px;
    display: inline-block;
  }

  .dict-conjugation table {
    margin-bottom: 0;
  }

  .dict-conjugation th, .dict-conjugation td {
    padding: 2px 15px 2px 0;
    border: none;
  }

  .dict-related {
    margin-top: 15px;
  }

  .dict-related a {
    color: var(--global-theme-color);
    text-decoration: underline;
    cursor: pointer;
  }

  .dict-related a:hover {
    color: var(--global-hover-color);
  }

  .char-btn:hover {
    background-color: var(--global-divider-color);
  }

  .dict-entry mark {
    background-color: rgba(255, 200, 0, 0.35);
    color: inherit;
    padding: 0;
    border-radius: 2px;
  }

  .dict-match {
    font-size: 0.8em;
    color: var(--global-text-color-light);
    margin-left: 8px;
    font-weight: normal;
  }

  /* Matches the site's .pill chips (monospace UI font, olive tint). */
  #scope-bar {
    display: flex;
    align-items: center;
    gap: 6px;
    margin-bottom: 10px;
    font-family: "SF Mono", "JetBrains Mono", Menlo, Consolas, monospace;
    font-size: 0.8rem;
    color: var(--global-text-color-light);
  }

  #scope-bar button {
    font-family: inherit;
    font-size: 0.8rem;
    padding: 0.35rem 0.6rem;
    border-radius: 3px;
    border: 1px solid rgba(85, 97, 63, 0.2);
    background: rgba(85, 97, 63, 0.08);
    color: var(--global-text-color);
    cursor: pointer;
    transition: background 0.15s;
  }

  #scope-bar button:hover {
    background: rgba(85, 97, 63, 0.15);
  }

  #scope-bar button.active {
    background: var(--global-theme-color);
    border-color: var(--global-theme-color);
    color: white;
  }

  #adv-toggle {
    flex: none;
    font-family: "SF Mono", "JetBrains Mono", Menlo, Consolas, monospace;
    font-size: 0.8rem;
    padding: 0 0.9rem;
    border-radius: 5px;
    border: 1px solid rgba(85, 97, 63, 0.2);
    background: rgba(85, 97, 63, 0.08);
    color: var(--global-text-color);
    cursor: pointer;
    transition: background 0.15s;
  }

  /* Triangle matching the native disclosure marker: points right, turns
     down when the panel is open. Drawn as a shape (not a ▶ character) so it
     rotates about its own centre instead of drifting down with the glyph's
     line box. */
  #adv-toggle::before {
    content: "";
    display: inline-block;
    width: 0.5em;
    height: 0.58em;
    margin-right: 0.45em;
    vertical-align: -0.02em;
    background: currentColor;
    clip-path: polygon(0 0, 100% 50%, 0 100%);
    transform-origin: 50% 50%;
    transition: transform 0.15s;
  }

  #adv-toggle[aria-expanded="true"]::before {
    transform: rotate(90deg);
  }

  #adv-toggle:hover {
    background: rgba(85, 97, 63, 0.15);
  }

  /* Advanced panel: same monospace UI font and olive tint as the pills. */
  #adv-panel {
    font-family: "SF Mono", "JetBrains Mono", Menlo, Consolas, monospace;
    font-size: 0.8rem;
    margin: -8px 0 20px;
    padding: 12px;
    border: 1px solid rgba(85, 97, 63, 0.2);
    border-radius: 5px;
    background: rgba(85, 97, 63, 0.04);
  }

  .adv-row {
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
    margin-bottom: 8px;
  }

  .adv-row select,
  .adv-row .adv-value {
    font-family: inherit;
    font-size: 0.8rem;
    padding: 0.35rem 0.5rem;
    border: 1px solid var(--global-divider-color);
    border-radius: 3px;
    background: var(--global-bg-color);
    color: var(--global-text-color);
  }

  /* Custom arrow so it sits away from the right edge (native arrows ignore padding). */
  .adv-row select {
    appearance: none;
    -webkit-appearance: none;
    padding-right: 1.9rem;
    background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='10' height='6' viewBox='0 0 10 6'%3E%3Cpath d='M1 1l4 4 4-4' fill='none' stroke='%2355613f' stroke-width='1.5'/%3E%3C/svg%3E");
    background-repeat: no-repeat;
    background-position: right 0.6rem center;
    cursor: pointer;
  }

  .adv-row .adv-value {
    flex: 1;
    min-width: 140px;
  }

  .adv-row .adv-value:focus,
  .adv-row select:focus {
    outline: none;
    border-color: var(--global-theme-color);
  }

  .adv-exact {
    display: flex;
    align-items: center;
    gap: 4px;
    color: var(--global-text-color-light);
    cursor: pointer;
    white-space: nowrap;
  }

  .adv-row .adv-exact input {
    flex: none;
    min-width: 0;
    margin: 0;
  }

  .adv-actions {
    display: flex;
    gap: 6px;
  }

  .adv-row .adv-remove,
  .adv-actions button {
    font-family: inherit;
    font-size: 0.8rem;
    padding: 0.35rem 0.6rem;
    border-radius: 3px;
    border: 1px solid rgba(85, 97, 63, 0.2);
    background: rgba(85, 97, 63, 0.08);
    color: var(--global-text-color);
    cursor: pointer;
  }

  .adv-row .adv-remove:hover,
  .adv-actions button:hover {
    background: rgba(85, 97, 63, 0.15);
  }

  .adv-help {
    margin: 12px 0 0;
    color: var(--global-text-color-light);
    line-height: 1.6;
  }

  /* Native disclosure triangle (right when closed, down when open), as on
     the Ka'apor FST page. */
  .adv-help summary {
    cursor: pointer;
    color: var(--global-text-color);
  }

  .adv-help[open] summary {
    margin-bottom: 6px;
  }

  .adv-help p {
    margin: 0 0 4px;
  }

  .adv-syntax {
    margin: 4px 0 0;
    border-collapse: collapse;
    font-size: inherit;
  }

  .adv-syntax td {
    padding: 2px 16px 2px 0;
    border: none;
    vertical-align: top;
  }

  #result-count {
    color: var(--global-text-color-light);
    font-size: 0.9em;
    margin-bottom: 10px;
  }
</style>

<div id="scope-bar" role="group" aria-label="Search scope">
  <span>Search in:</span>
  <button type="button" data-scope="both" class="active">Both</button>
  <button type="button" data-scope="biloxi">Biloxi</button>
  <button type="button" data-scope="english">English</button>
</div>

<div id="search-row">
  <input id="search" placeholder="Search for a Biloxi word, conjugated form, or English translation..." />
  <button type="button" id="adv-toggle" aria-expanded="false" aria-controls="adv-panel">Advanced</button>
</div>

<div id="adv-panel" hidden>
  <div id="adv-rows"></div>
  <div class="adv-actions">
    <button type="button" id="adv-add">+ Add condition</button>
    <button type="button" id="adv-clear">Clear all</button>
  </div>
  <details class="adv-help">
    <summary>How to search</summary>
    <p>All conditions must match, but not necessarily in the same sense of an entry: <code>pos:v en:fire</code> finds <i>adê</i>, a verb (“to blaze, burn”) that also has the noun sense “fire”.</p>
    <p>Wildcards: <code>*</code> any letters, <code>?</code> one letter (e.g. <code>a*ni</code>, <code>t?k</code>).</p>
    <p>Click a part of speech or domain in a result to filter by it.</p>
    <p>Diacritics are ignored (“a” also matches “ą”) unless you tick <b>Match diacritics</b>.</p>
    <p><b>Shortcut:</b> the search box shows the typed equivalent of these conditions, which you can also type directly:</p>
    <table class="adv-syntax">
      <tr><td><code>^ak</code></td><td>starts with <i>ak</i></td></tr>
      <tr><td><code>ni$</code></td><td>ends with <i>ni</i></td></tr>
      <tr><td><code>^ten$</code></td><td>whole word <i>ten</i></td></tr>
      <tr><td><code>"table knife"</code></td><td>phrase</td></tr>
      <tr><td><code>bil:</code> / <code>en:</code></td><td>Biloxi / English field</td></tr>
      <tr><td><code>=ǫ</code></td><td>match diacritics</td></tr>
      <tr><td><code>pos:v</code> / <code>pos:v,adj</code></td><td>part of speech (either of a list)</td></tr>
      <tr><td><code>dom:zool</code></td><td>semantic domain</td></tr>
    </table>
  </details>
</div>

<div id="char-bar" style="
  margin-bottom: 15px;
  padding: 8px;
  border: 1px solid var(--global-divider-color);
  border-radius: 5px;
  font-size: 16px;
  display: inline-flex;
  max-width: 100%;
  flex-wrap: wrap;
  gap: 6px;
"></div>

<div id="result-count"></div>

<div id="entries"></div>

</div>

<script>
let data = [];
let indexes = { strict: [], loose: [] };
let byId = new Map();
let debounceTimer;

// PASSWORD
const correctPassword = "ayeki";

/* if (sessionStorage.getItem("dictAuth") === "true") {
  unlockDictionary();
} */

unlockDictionary();


document.getElementById("pass-input").addEventListener("keypress", function(event) {
  if (event.key === "Enter") checkPassword();
});

function checkPassword() {
  const input = document.getElementById('pass-input').value;
  if (input === correctPassword) {
    sessionStorage.setItem("dictAuth", "true");
    unlockDictionary();
  } else {
    document.getElementById('pass-error').style.display = 'block';
  }
}

function unlockDictionary() {
  document.getElementById('password-gate').style.display = 'none';
  document.getElementById('dictionary-content').style.display = 'block';
  loadDictionary();
}

// LOAD
function loadDictionary() {
  fetch("{{ '/assets/json/biloxi_dictionary.json' | relative_url }}")
    .then(res => res.json())
    .then(json => {
      data = json;
      byId = new Map(data.map(e => [e.id, e]));
      indexes.strict = buildIndex(true);
      indexes.loose = buildIndex(false);
      renderCharBar();
      applyUrlState();
    });
}

// NORMALISATION
// Combining marks plus the spacing acute (´, U+00B4), which some headwords use
// as a standalone mark and which NFD does not decompose.
const STRIP_RE = /[̀-ͯ´]/g;

// Folds a string for matching and records, for each folded character, the
// span it came from in the (NFC) original, so matches can be highlighted.
function fold(str, strict) {
  const src = (str || "").normalize("NFC");
  let text = "";
  const starts = [];
  const ends = [];
  let i = 0;
  for (const ch of src) {
    let f = ch.toLowerCase();
    if (!strict) f = f.normalize("NFD").replace(STRIP_RE, "");
    for (let k = 0; k < f.length; k++) {
      starts.push(i);
      ends.push(i + ch.length);
    }
    text += f;
    i += ch.length;
  }
  return { src, text, starts, ends };
}

function buildIndex(strict) {
  return data.map(entry => {
    const fields = [{ key: "hw", kind: "headword", ...fold(entry.headword, strict) }];
    entry.definitions.forEach((d, i) =>
      fields.push({ key: "def" + i, kind: "gloss", ...fold(d.text, strict) }));
    Object.entries(entry.conjugation || {}).forEach(([person, word]) =>
      fields.push({ key: "conj:" + person, kind: "conj", person, ...fold(word, strict) }));
    return {
      entry,
      fields,
      fieldsByKey: Object.fromEntries(fields.map(f => [f.key, f])),
      sortKey: fold(entry.headword, false).text,
      // Lowercased labels per definition, for pos:/dom: filters.
      labels: entry.definitions.map(d => ({
        pos: (d.part_of_speech || "").toLowerCase(),
        dom: (d.domain || "").toLowerCase()
      }))
    };
  });
}

// QUERY SYNTAX
// A plain query (no operators) is one "contains" condition, spaces included.
// Otherwise the query is split into space-separated conditions, all of which
// must match:
//   ^ak      a word starts with "ak"      ni$     a word ends with "ni"
//   ^ten$    whole word "ten"             a*ni    * = any letters, ? = one letter
//   "a b"    phrase (quotes group words)  bil:x / en:x   search only that field
//   =ǫdǫ     exact diacritics for this condition (default: "a" matches "ą")
//   pos:v    part of speech (pos:v,adj = either)   dom:zool   semantic domain
// Conditions without a field prefix use the scope buttons. Order within a
// condition is prefix, =, then the value: bil:=^ǫ*ni$
//
// All conditions are checked against the whole entry, not one sense: they
// may be met by different definitions. pos:v en:fire finds adê, whose verb
// sense is "To blaze, burn" and whose noun sense is "Fire, blaze".
const OP_RE = /[\^$*?"]|(^|\s)(bil|en|pos|dom):|(^|\s|:)=/i;
const isPlainQuery = text => !OP_RE.test(text);
const LABEL_FIELDS = ["pos", "dom"];

function parseQuery(raw) {
  const text = (raw || "").normalize("NFC").trim();
  if (!text) return [];
  if (isPlainQuery(text)) return [{ field: "default", op: "contains", strict: false, value: text }];

  const conds = [];
  const tokenRe = /(?:(bil|en|pos|dom):)?(=)?(?:"([^"]*)"?|(\S+))/gi;
  let m;
  while ((m = tokenRe.exec(text))) {
    let value = m[3] !== undefined ? m[3] : m[4];
    const prefix = (m[1] || "").toLowerCase();
    if (LABEL_FIELDS.includes(prefix)) {
      // pos:v,adj / dom:zool: a list of labels, any of which may match.
      const values = value.toLowerCase().split(",").map(v => v.trim()).filter(Boolean);
      if (values.length) conds.push({ field: prefix, op: "is", strict: false, value: values.join(",") });
      continue;
    }
    const field = !prefix ? "default" : prefix === "bil" ? "biloxi" : "english";
    let strict = Boolean(m[2]);
    let starts = false, ends = false;
    if (value.startsWith("^")) { starts = true; value = value.slice(1); }
    if (value.startsWith("=")) { strict = true; value = value.slice(1); } // also accept ^=x
    if (value.endsWith("$")) { ends = true; value = value.slice(0, -1); }
    value = value.trim();
    if (!value.replace(/[*?]/g, "")) continue; // nothing but wildcards
    const op = starts && ends ? "word" : starts ? "starts" : ends ? "ends" : "contains";
    conds.push({ field, op, strict, value });
  }
  return conds;
}

const WORD_CH = "[\\p{L}\\p{M}]";
const escapeRe = s => s.replace(/[.*+?^$()|[\]\\{}]/g, "\\$&");

// Compiles a condition into a regex over folded text, so wildcards and
// anchors respect strict / diacritic-insensitive matching.
function compileCondition(cond, strict) {
  let src = "";
  let literal = "";
  const flush = () => {
    if (literal) src += escapeRe(fold(literal, strict).text);
    literal = "";
  };
  for (const ch of cond.value) {
    if (ch === "*") { flush(); src += WORD_CH + "*"; }
    else if (ch === "?") { flush(); src += WORD_CH; }
    else literal += ch;
  }
  flush();
  if (cond.op === "starts" || cond.op === "word") src = "(?<!" + WORD_CH + ")" + src;
  if (cond.op === "ends" || cond.op === "word") src += "(?!" + WORD_CH + ")";
  return new RegExp(src, "gu");
}

// MATCHING
const LETTER_RE = /[\p{L}\p{M}]/u;
const isLetter = c => c !== undefined && LETTER_RE.test(c);

function findMatches(re, text) {
  const out = [];
  re.lastIndex = 0;
  let m;
  while ((m = re.exec(text))) {
    if (m[0].length === 0) { re.lastIndex++; continue; }
    out.push([m.index, m[0].length]);
  }
  return out;
}

function isWholeWord(hay, pos, len) {
  return !isLetter(hay[pos - 1]) && !isLetter(hay[pos + len]);
}

// Lower tier = better match.
//   0 exact headword          4 headword contains
//   1 headword starts with    5 conjugated form starts with / contains
//   2 exact conjugated form   6 gloss substring (e.g. "ten" in "often")
//   3 gloss whole word
function tierFor(field, matches) {
  const whole = ([p, l]) => p === 0 && l === field.text.length;
  if (field.kind === "headword") {
    if (matches.some(whole)) return 0;
    if (matches.some(([p]) => p === 0)) return 1;
    return 4;
  }
  if (field.kind === "conj") return matches.some(whole) ? 2 : 5;
  return matches.some(([p, l]) => isWholeWord(field.text, p, l)) ? 3 : 6;
}

// Which field kinds each scope searches.
const SCOPE_KINDS = {
  both: ["headword", "conj", "gloss"],
  biloxi: ["headword", "conj"],
  english: ["gloss"]
};

// Each condition matches against the strict or the diacritic-folded copy of
// the index. Both copies list the same entries and fields in the same order,
// and their highlight offsets refer to the same original text.
function search(rawQuery, scope) {
  const parsed = parseQuery(rawQuery);
  const labelConds = parsed.filter(c => LABEL_FIELDS.includes(c.field))
    .map(c => ({ field: c.field, values: c.value.split(",") }));
  const conds = parsed.filter(c => !LABEL_FIELDS.includes(c.field)).map(c => ({
    re: compileCondition(c, c.strict),
    idx: c.strict ? indexes.strict : indexes.loose,
    kinds: SCOPE_KINDS[c.field === "default" ? scope : c.field] || SCOPE_KINDS.both
  }));
  if (conds.length === 0 && labelConds.length === 0) {
    return indexes.loose.map(item => ({ item, hits: {} }));
  }

  const results = [];
  for (let i = 0; i < indexes.loose.length; i++) {
    const item = indexes.loose[i];
    let best = Infinity;
    let bestField = null;
    const hits = {};
    let allMatched = true;

    // Label filters: some definition of the entry carries one of the labels.
    // Matching labels are highlighted ("label:pos0" = definition 0's POS).
    for (const lc of labelConds) {
      let found = false;
      item.labels.forEach((l, d) => {
        if (lc.values.includes(l[lc.field])) {
          found = true;
          hits[`label:${lc.field}${d}`] = true;
        }
      });
      if (!found) { allMatched = false; break; }
    }
    if (!allMatched) continue;

    for (const cond of conds) {
      let found = false;
      for (const f of cond.idx[i].fields) {
        if (!cond.kinds.includes(f.kind)) continue;
        const matches = findMatches(cond.re, f.text);
        if (matches.length === 0) continue;
        found = true;
        (hits[f.key] = hits[f.key] || []).push(
          ...matches.map(([p, l]) => [f.starts[p], f.ends[p + l - 1]]));
        const tier = tierFor(f, matches);
        if (tier < best) {
          best = tier;
          bestField = f;
        }
      }
      if (!found) { allMatched = false; break; }
    }
    if (allMatched) results.push({ item, tier: best, field: bestField, hits });
  }

  // Within a tier, a match in a shorter field is more relevant (a gloss of
  // just "Ten" beats a long sentence containing "ten"), then alphabetical.
  // (Filter-only searches have no text match, so no tier or field.)
  const fieldLength = r => (r.field ? r.field.text.length : 0);
  results.sort((a, b) =>
    a.tier - b.tier ||
    fieldLength(a) - fieldLength(b) ||
    a.item.sortKey.localeCompare(b.item.sortKey));
  return results;
}

// LABEL NAMES, from the dictionary's abbreviation list where it gives one.
const LABEL_NAMES = {
  pos: {
    n: "noun", np: "proper noun", v: "verb", adj: "adjective", adv: "adverb",
    var: "variant", part: "particle", dir: "directional", loc: "locative",
    exclam: "exclamation", pron: "pronoun", conj: "conjunction", num: "numerical",
    pref: "prefix", suf: "suffix", pos: "positional classifier", interj: "interjection",
    dem: "demonstrative", meas: "measure", quant: "quantifier", evid: "evidential",
    imper: "imperative"
  },
  dom: {
    zool: "zoological", anat: "anatomical", bot: "botanical", myth: "mythological",
    astr: "astronomical", med: "medicinal", dir: "directional", loc: "locative",
    meas: "measure", evid: "evidential"
  }
};

function labelName(field, code) {
  const name = LABEL_NAMES[field][code];
  const display = field === "dom" ? code.toUpperCase() : code;
  return name ? `${display} (${name})` : display;
}

// Labels present in the data, most frequent first, with counts.
function labelCounts(field) {
  const counts = new Map();
  for (const item of indexes.loose) {
    for (const code of new Set(item.labels.map(l => l[field]).filter(Boolean))) {
      counts.set(code, (counts.get(code) || 0) + 1);
    }
  }
  return [...counts].sort((a, b) => b[1] - a[1]);
}

// RENDER
function escapeHtml(s) {
  return String(s)
    .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;").replace(/'/g, "&#39;");
}

function highlight(text, ranges) {
  if (!ranges || ranges.length === 0) return escapeHtml(text);
  ranges = [...ranges].sort((x, y) => x[0] - y[0]);
  // Merge touching ranges so "ǫǫ" highlights as one span, not two.
  const merged = [];
  for (const [s, e] of ranges) {
    const prev = merged[merged.length - 1];
    if (prev && s <= prev[1]) prev[1] = Math.max(prev[1], e);
    else merged.push([s, e]);
  }
  let out = "";
  let last = 0;
  for (const [s, e] of merged) {
    out += escapeHtml(text.slice(last, s)) + "<mark>" + escapeHtml(text.slice(s, e)) + "</mark>";
    last = e;
  }
  return out + escapeHtml(text.slice(last));
}

function render(results, query) {
  const container = document.getElementById('entries');
  const count = document.getElementById('result-count');

  count.textContent = query.trim()
    ? `${results.length.toLocaleString()} result${results.length === 1 ? "" : "s"}`
    : `${results.length.toLocaleString()} entries`;

  if (results.length === 0) {
    container.innerHTML = '<p>No results found.</p>';
    return;
  }

  const html = results.map(({ item, field, hits }) => {
    const { entry, fieldsByKey } = item;
    const show = key => highlight(fieldsByKey[key].src, hits[key]);

    // Labels are links that add a pos:/dom: filter; matched ones are marked.
    const labelLink = (field, value, i, cls) => {
      const code = value.toLowerCase();
      const inner = escapeHtml(value);
      const shown = hits[`label:${field}${i}`] ? `<mark>${inner}</mark>` : inner;
      return `<a class="dict-label ${cls}" data-filter="${field}:${escapeHtml(code)}"
        title="Filter by ${escapeHtml(labelName(field, code))}">${shown}</a>`;
    };
    const definitionsHtml = entry.definitions.map((d, i) => {
      const pos = d.part_of_speech ? `<b>${labelLink("pos", d.part_of_speech, i, "")}</b>` : '';
      const domain = d.domain ? ` ${labelLink("dom", d.domain, i, "dict-domain")}` : '';
      const label = pos || domain ? `${pos}${domain}: ` : '';
      return `<li>${label}${show("def" + i)}</li>`;
    }).join('');

    let conjugationHtml = '';
    if (entry.conjugation && Object.keys(entry.conjugation).length > 0) {
      const conjRows = Object.keys(entry.conjugation).map(person =>
        `<tr><td><b>${escapeHtml(person)}</b></td><td>${show("conj:" + person)}</td></tr>`
      ).join('');

      conjugationHtml = `
        <div class="dict-conjugation">
          <b>Conjugations:</b>
          <table>${conjRows}</table>
        </div>`;
    }

    let relatedHtml = '';
    if (entry.related_entries && entry.related_entries.length > 0) {
      const relatedLinks = entry.related_entries.map(relId => {
        const relEntry = byId.get(relId);
        const text = relEntry ? relEntry.headword : relId;
        return `<a href="${escapeHtml(entryUrl(relId))}" data-goto="${escapeHtml(relId)}">${escapeHtml(text)}</a>`;
      }).join(', ');

      relatedHtml = `<div class="dict-related"><b>Related:</b> ${relatedLinks}</div>`;
    }

    const matchNote = field && field.kind === "conj"
      ? `<span class="dict-match">matched conjugated form (${escapeHtml(field.person)})</span>`
      : '';

    return `
      <div class="dict-entry" id="${escapeHtml(entry.id)}">
        <h3>${show("hw")}${matchNote}</h3>
        <ul>${definitionsHtml}</ul>
        ${conjugationHtml}
        ${relatedHtml}
        <span class="dict-source">Source: ${escapeHtml(entry.source || 'Unknown')}</span>
      </div>`;
  }).join('');

  container.innerHTML = html;
}

// STATE <-> URL
const searchInput = document.getElementById('search');
const advPanel = document.getElementById('adv-panel');
const advToggle = document.getElementById('adv-toggle');
const advRows = document.getElementById('adv-rows');

let scope = "both";
const SCOPE_LABELS = { both: "Both", biloxi: "Biloxi", english: "English" };

function setScope(value) {
  scope = SCOPE_KINDS[value] ? value : "both";
  document.querySelectorAll('#scope-bar button[data-scope]').forEach(btn =>
    btn.classList.toggle('active', btn.dataset.scope === scope));
  advRows.querySelectorAll('option[value="default"]').forEach(opt =>
    opt.textContent = `Scope (${SCOPE_LABELS[scope]})`);
}

function runSearch() {
  const query = searchInput.value;
  render(search(query, scope), query);
}

function scheduleSearch() {
  clearTimeout(debounceTimer);
  debounceTimer = setTimeout(() => {
    runSearch();
    updateUrl();
  }, 200);
}

function stateUrl(query, scopeValue, hash) {
  const params = new URLSearchParams();
  if (query.trim()) params.set("q", query.trim());
  if (scopeValue && scopeValue !== "both") params.set("scope", scopeValue);
  const qs = params.toString();
  return location.pathname + (qs ? "?" + qs : "") + (hash ? "#" + hash : "");
}

// Related-entry links search by headword, so they always use Both scope.
function entryUrl(id) {
  const entry = byId.get(id);
  return stateUrl(entry ? entry.headword : "", "both", id);
}

function updateUrl() {
  history.replaceState(null, "", stateUrl(searchInput.value, scope));
}

function flashEntry(id) {
  const target = document.getElementById(id);
  if (!target) return;
  target.scrollIntoView({ behavior: 'smooth', block: 'center' });
  target.style.backgroundColor = 'var(--global-divider-color)';
  setTimeout(() => target.style.backgroundColor = 'transparent', 1500);
}

function applyUrlState() {
  const params = new URLSearchParams(location.search);
  searchInput.value = params.get("q") || "";
  syncRowsFromQuery();
  // Older links used a page-wide strict=1; apply it to every condition.
  if (params.get("strict") === "1" && searchInput.value.trim()) {
    rows.forEach(r => { r.strict = true; });
    renderRows();
    searchInput.value = rowsToQuery();
    history.replaceState(null, "", stateUrl(searchInput.value, params.get("scope") || "both", location.hash.slice(1)));
  }
  setScope(params.get("scope") || "both");
  // Open the panel for shared links that use advanced syntax.
  if (!isPlainQuery(searchInput.value.trim())) setPanelOpen(true);
  runSearch();
  const hash = decodeURIComponent(location.hash.slice(1));
  if (hash) flashEntry(hash);
}

window.addEventListener('popstate', applyUrlState);

searchInput.addEventListener('input', () => {
  syncRowsFromQuery();
  scheduleSearch();
});

document.getElementById('scope-bar').addEventListener('click', e => {
  const btn = e.target.closest('button[data-scope]');
  if (!btn) return;
  setScope(btn.dataset.scope);
  runSearch();
  updateUrl();
});

// ADVANCED PANEL
// The rows and the search box are two views of the same query: editing a row
// rewrites the search box in operator syntax, and typing in the search box
// rebuilds the rows.
const FIELD_OPTIONS = [
  ["default", "Scope"], ["biloxi", "Biloxi"], ["english", "English"],
  ["pos", "Part of speech"], ["dom", "Domain"]
];
const isLabelField = field => LABEL_FIELDS.includes(field);
const OP_OPTIONS = [
  ["contains", "contains"], ["starts", "starts with"],
  ["ends", "ends with"], ["word", "whole word"]
];
const blankRow = () => ({ field: "default", op: "contains", strict: false, value: "" });
let rows = [blankRow()];

function condToToken(cond) {
  let v = cond.value.replace(/"/g, "").trim();
  if (!v) return "";
  if (isLabelField(cond.field)) return `${cond.field}:${v.replace(/\s+/g, "")}`;
  if (cond.op === "starts" || cond.op === "word") v = "^" + v;
  if (cond.op === "ends" || cond.op === "word") v = v + "$";
  if (/\s/.test(v)) v = `"${v}"`;
  const prefix = cond.field === "biloxi" ? "bil:" : cond.field === "english" ? "en:" : "";
  return prefix + (cond.strict ? "=" : "") + v;
}

function rowsToQuery() {
  const filled = rows.filter(r => r.value.trim());
  // A single scope-wide "contains" row is just a plain search.
  if (filled.length === 1 && filled[0].field === "default" && !filled[0].strict &&
      filled[0].op === "contains" && isPlainQuery(filled[0].value.trim())) {
    return filled[0].value.trim();
  }
  return filled.map(condToToken).filter(Boolean).join(" ");
}

function syncRowsFromQuery() {
  const conds = parseQuery(searchInput.value);
  rows = conds.length ? conds : [blankRow()];
  renderRows();
}

function optionsHtml(options, selected) {
  return options.map(([value, label]) => {
    const text = value === "default" ? `Scope (${SCOPE_LABELS[scope]})` : label;
    return `<option value="${value}"${value === selected ? " selected" : ""}>${text}</option>`;
  }).join("");
}

// Value choices for a part-of-speech / domain row, plus the row's current
// value if it is not one of them (e.g. a typed list such as "v,adj").
function labelOptions(field, current) {
  const options = labelCounts(field).map(([code, n]) => [code, `${labelName(field, code)} · ${n}`]);
  if (current && !options.some(([code]) => code === current)) options.unshift([current, current]);
  return options;
}

function renderRows() {
  advRows.innerHTML = rows.map((row, i) => isLabelField(row.field) ? `
    <div class="adv-row" data-i="${i}">
      <select data-key="field" aria-label="Field">${optionsHtml(FIELD_OPTIONS, row.field)}</select>
      <select data-key="value" class="adv-label-value" aria-label="Value">${optionsHtml(labelOptions(row.field, row.value), row.value)}</select>
      <button type="button" class="adv-remove" aria-label="Remove condition">✕</button>
    </div>` : `
    <div class="adv-row" data-i="${i}">
      <select data-key="field" aria-label="Field">${optionsHtml(FIELD_OPTIONS, row.field)}</select>
      <select data-key="op" aria-label="Operator">${optionsHtml(OP_OPTIONS, row.op)}</select>
      <input data-key="value" class="adv-value" type="text" value="${escapeHtml(row.value)}"
             placeholder="e.g. ak, ni, tree, a*ni" aria-label="Value" />
      <label class="adv-exact" title="When unticked, “a” also matches “ą”">
        <input data-key="strict" type="checkbox"${row.strict ? " checked" : ""} /> Match diacritics
      </label>
      <button type="button" class="adv-remove" aria-label="Remove condition">✕</button>
    </div>`).join("");
}

function onRowsChanged() {
  searchInput.value = rowsToQuery();
  scheduleSearch();
}

function setPanelOpen(open) {
  advPanel.hidden = !open;
  advToggle.setAttribute('aria-expanded', String(open));
}

advToggle.addEventListener('click', () => setPanelOpen(advPanel.hidden));

function rowEdit(e) {
  const rowEl = e.target.closest('.adv-row');
  const key = e.target.dataset.key;
  if (!rowEl || !key) return;
  const row = rows[Number(rowEl.dataset.i)];
  const wasLabel = isLabelField(row.field);
  row[key] = e.target.type === "checkbox" ? e.target.checked : e.target.value;
  // Switching between a text field and a label field swaps the controls.
  if (key === "field" && (wasLabel || isLabelField(row.field))) {
    if (isLabelField(row.field)) {
      row.value = (labelCounts(row.field)[0] || [""])[0];
      row.op = "is";
      row.strict = false;
    } else {
      row.value = "";
      row.op = "contains";
    }
    renderRows();
  }
  onRowsChanged();
}
advRows.addEventListener('input', rowEdit);
advRows.addEventListener('change', rowEdit);

advRows.addEventListener('click', e => {
  if (!e.target.classList.contains('adv-remove')) return;
  const i = Number(e.target.closest('.adv-row').dataset.i);
  rows.splice(i, 1);
  if (rows.length === 0) rows.push(blankRow());
  renderRows();
  onRowsChanged();
});

document.getElementById('adv-add').addEventListener('click', () => {
  rows.push(blankRow());
  renderRows();
  advRows.querySelector('.adv-row:last-child .adv-value').focus();
});

document.getElementById('adv-clear').addEventListener('click', () => {
  rows = [blankRow()];
  renderRows();
  onRowsChanged();
  searchInput.focus();
});

// LABEL FILTERS: clicking a part of speech or domain in a result adds it as
// a pos:/dom: condition (Back removes it again).
document.addEventListener('click', e => {
  const link = e.target.closest('a[data-filter]');
  if (!link) return;
  e.preventDefault();
  const token = link.dataset.filter;
  const tokens = searchInput.value.trim().split(/\s+/).filter(Boolean);
  if (!tokens.some(t => t.toLowerCase() === token)) {
    // Keep a plain multi-word query together as a phrase.
    const current = searchInput.value.trim();
    const base = current && isPlainQuery(current) && /\s/.test(current) ? `"${current}"` : current;
    searchInput.value = (base ? base + " " : "") + token;
  }
  syncRowsFromQuery();
  history.pushState(null, "", stateUrl(searchInput.value, scope));
  runSearch();
  window.scrollTo({ top: searchInput.getBoundingClientRect().top + window.scrollY - 120, behavior: 'smooth' });
});

// NAVIGATION: related entries search for the target headword, keeping the
// previous search in history so Back returns to it.
document.addEventListener('click', e => {
  const link = e.target.closest('a[data-goto]');
  if (!link) return;
  e.preventDefault();
  const id = link.dataset.goto;
  const entry = byId.get(id);
  if (!entry) return;
  searchInput.value = entry.headword;
  syncRowsFromQuery();
  setScope("both");
  history.pushState(null, "", stateUrl(entry.headword, "both", id));
  runSearch();
  flashEntry(id);
});

// CHARACTER BAR: characters that occur in the data. Common Kaufman
// orthography first, then ų and rarer characters that appear only in
// gloss text (mostly older transcriptions), roughly by frequency.
const charList = [
  "ą", "į", "ǫ", "ų", "ê", "ô", "č", "š", "´",
  "á", "ú", "ạ", "ʔ", "ę", "ē", "ū", "û"
];

function renderCharBar() {
  const bar = document.getElementById("char-bar");

  bar.innerHTML = charList.map(ch =>
    `<span class="char-btn" data-char="${ch}" style="
      cursor:pointer;
      padding:6px 8px;
      border-radius:4px;
      display:inline-block;
    ">${ch}</span>`
  ).join("");
}

// CLICK INSERT: into whichever text box was used last (the search box or an
// advanced-panel value), at the cursor.
let lastTextInput = searchInput;
document.addEventListener('focusin', e => {
  if (e.target === searchInput || e.target.classList.contains('adv-value')) {
    lastTextInput = e.target;
  }
});

document.addEventListener("click", e => {
  if (!e.target.classList.contains("char-btn")) return;
  const input = document.body.contains(lastTextInput) ? lastTextInput : searchInput;
  const ch = e.target.dataset.char;
  const start = input.selectionStart ?? input.value.length;
  const end = input.selectionEnd ?? input.value.length;
  input.value = input.value.slice(0, start) + ch + input.value.slice(end);
  input.focus();
  input.setSelectionRange(start + ch.length, start + ch.length);
  input.dispatchEvent(new Event("input", { bubbles: true }));
});
</script>
