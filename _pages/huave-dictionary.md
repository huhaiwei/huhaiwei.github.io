---
layout: default
title: Huave dictionary 🌊
permalink: /huave-dictionary/
---

<div id="dictionary-content" markdown="1">

Welcome to the digital Huave dictionary of San Mateo del Mar, a work in progress based on Stairs and Scharfe de Stairs' (1981) *Diccionario huave de San Mateo del Mar*. You can search for Huave words or their Spanish translations below. Huave is shown in the current orthography by default; switch to the 1981 SIL spelling with the **Spelling** buttons. Searches match either spelling.

<details class="known-issues">
  <summary>Known issues (4)</summary>
  <ul>
    <li>The text comes from OCR of a scan; entries marked <span class="dict-flag">unverified</span> have an uncertain reading and are awaiting hand correction.</li>
    <li>Printed <i>ü</i> was misread by the OCR and restored from the page images; a few may still be wrong (<i>ú</i>, <i>i</i>, <i>ii</i>).</li>
    <li>The illustrated vocabulary charts (<i>cuadros</i>) and the Spanish–Huave section are not included yet.</li>
    <li>Respelling uses rules only: some Spanish loans may be respelled when they should not be (or vice versa).</li>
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

  /* Huave-specific additions. */
  #control-bars {
    display: flex;
    flex-wrap: wrap;
    gap: 6px 24px;
  }

  #orth-bar {
    display: flex;
    align-items: center;
    gap: 6px;
    margin-bottom: 10px;
    font-family: "SF Mono", "JetBrains Mono", Menlo, Consolas, monospace;
    font-size: 0.8rem;
    color: var(--global-text-color-light);
  }

  #orth-bar button {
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

  #orth-bar button:hover {
    background: rgba(85, 97, 63, 0.15);
  }

  #orth-bar button.active {
    background: var(--global-theme-color);
    border-color: var(--global-theme-color);
    color: white;
  }

  .dict-alt {
    font-size: 0.75em;
    font-weight: normal;
    color: var(--global-text-color-light);
    margin-left: 8px;
  }

  .dict-entry ol, .dict-entry ul {
    margin-bottom: 0;
  }

  .dict-entry li {
    margin-bottom: 6px;
  }

  .dict-cls, .dict-tag {
    font-size: 0.85em;
    color: var(--global-text-color-light);
  }

  .dict-note {
    font-style: italic;
  }

  .dict-ex {
    margin: 4px 0 0 1em;
    font-size: 0.95em;
  }

  .dict-huv {
    font-weight: bold;
  }

  .dict-spa {
    color: var(--global-text-color-light);
  }

  .dict-sub {
    margin-top: 8px;
    list-style: none;
    padding-left: 1em;
    border-left: 2px solid var(--global-divider-color);
  }

  .dict-flag {
    font-family: "SF Mono", "JetBrains Mono", Menlo, Consolas, monospace;
    font-size: 0.75rem;
    padding: 0 0.35rem;
    margin-left: 8px;
    border-radius: 3px;
    border: 1px solid rgba(180, 120, 0, 0.35);
    background: rgba(255, 200, 0, 0.12);
    cursor: help;
  }

  /* Generated conjugation table: small, borderless, scrolls on narrow screens. */
  .dict-paradigm {
    margin-top: 12px;
    font-size: 0.85em;
  }

  .dict-paradigm summary {
    cursor: pointer;
    color: var(--global-text-color-light);
  }

  .dict-paradigm-scroll {
    overflow-x: auto;
    margin-top: 6px;
  }

  .dict-paradigm table {
    border-collapse: collapse;
    margin: 0;
    width: auto;
  }

  .dict-paradigm th, .dict-paradigm td {
    border: none;
    padding: 3px 14px 3px 0;
    text-align: left;
    white-space: nowrap;
  }

  .dict-paradigm th {
    font-weight: normal;
    color: var(--global-text-color-light);
  }

  .dict-paradigm thead th {
    border-bottom: 1px solid var(--global-divider-color);
  }

  .dict-paradigm .alt-form {
    color: var(--global-text-color-light);
  }

  .dict-paradigm-note {
    margin: 4px 0 0;
    color: var(--global-text-color-light);
    font-size: 0.9em;
  }

  #show-more {
    font-family: "SF Mono", "JetBrains Mono", Menlo, Consolas, monospace;
    font-size: 0.8rem;
    padding: 0.35rem 0.6rem;
    border-radius: 3px;
    border: 1px solid rgba(85, 97, 63, 0.2);
    background: rgba(85, 97, 63, 0.08);
    color: var(--global-text-color);
    cursor: pointer;
  }
</style>

<div id="control-bars">
  <div id="scope-bar" role="group" aria-label="Search scope">
    <span>Search in:</span>
    <button type="button" data-scope="both" class="active">Both</button>
    <button type="button" data-scope="huave">Huave</button>
    <button type="button" data-scope="spanish">Spanish</button>
  </div>

  <div id="orth-bar" role="group" aria-label="Huave spelling">
    <span>Spelling:</span>
    <button type="button" data-orth="new" class="active" title="Current orthography (k, kw, g)">New</button>
    <button type="button" data-orth="1981" title="SIL orthography of the 1981 dictionary (c, qu, cu, gu)">1981</button>
  </div>
</div>

<div id="search-row">
  <input id="search" placeholder="Search for a Huave word or Spanish translation..." />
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
    <p>Huave searches match both the new and the 1981 spelling: <code>kiaj</code> and <code>quiaj</code> find the same entry.</p>
    <p>Inflected forms lead to their headword: <code>tarangas</code> finds <i>arang</i> (past, 1sg). This covers forms that occur in the example sentences and in Huave texts, plus the conjugations generated for about 280 verbs, all from <a href="https://github.com/apertium/apertium-huv">apertium-huv</a>. Those verbs show their conjugation table, with the searched form marked.</p>
    <p>All conditions must match, but not necessarily in the same sense of an entry: <code>pos:vt es:corta</code> finds verbs with a transitive sense and “corta” anywhere in their translations.</p>
    <p>Wildcards: <code>*</code> any letters, <code>?</code> one letter (e.g. <code>a*ch</code>, <code>n?t</code>).</p>
    <p>Click a part of speech or class in a result to filter by it.</p>
    <p>Diacritics are ignored (“u” also matches “ü”) unless you tick <b>Match diacritics</b>.</p>
    <p><b>Shortcut:</b> the search box shows the typed equivalent of these conditions, which you can also type directly:</p>
    <table class="adv-syntax">
      <tr><td><code>^ak</code></td><td>starts with <i>ak</i></td></tr>
      <tr><td><code>ch$</code></td><td>ends with <i>ch</i></td></tr>
      <tr><td><code>^nüt$</code></td><td>whole word <i>nüt</i></td></tr>
      <tr><td><code>"lo corta"</code></td><td>phrase</td></tr>
      <tr><td><code>huv:</code> / <code>es:</code></td><td>Huave / Spanish field</td></tr>
      <tr><td><code>=ü</code></td><td>match diacritics</td></tr>
      <tr><td><code>pos:vt</code> / <code>pos:vt,vi</code></td><td>part of speech (either of a list)</td></tr>
      <tr><td><code>cls:e</code></td><td>inflection class (e.g. <code>a</code>, <code>mi-a</code>)</td></tr>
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
let byHeadword = new Map();
let debounceTimer;
let orth = "new";          // "new" or "1981": which spelling is displayed
const PAGE_SIZE = 200;     // results rendered before "Show all"
let showAll = false;

loadDictionary();

// LOAD
function loadDictionary() {
  fetch("{{ '/assets/json/huave_dictionary.json' | relative_url }}")
    .then(res => res.json())
    .then(json => {
      data = json;
      byId = new Map(data.map(e => [e.id, e]));
      // Headword variants ("a, aag, aaga") and derived forms, in both
      // spellings, point to their entry, for cross-reference links.
      const addForms = (text, id) => (text || "").split(",").forEach(v => {
        const key = v.trim().toLowerCase();
        if (key && !byHeadword.has(key)) byHeadword.set(key, id);
      });
      data.forEach(e => { addForms(e.headword, e.id); addForms(e.headword_sil, e.id); });
      data.forEach(e => e.subentries.forEach(s => {
        addForms(s.headword, e.id); addForms(s.headword_sil, e.id);
      }));
      renderCharBar();
      applyUrlState();
      loadForms();
    });
}

// INFLECTED FORMS: a table from word forms (new spelling) to the entries they
// belong to, built with the apertium-huv analyser (_scripts/huave_forms.py).
// Keyed by the diacritic-folded form; each value lists [form, [[id, analysis]]].
let formsLoose = new Map();

function loadForms() {
  fetch("{{ '/assets/json/huave_forms.json' | relative_url }}")
    .then(res => res.json())
    .then(json => {
      for (const [form, links] of Object.entries(json)) {
        const key = fold(form, false).text;
        if (!formsLoose.has(key)) formsLoose.set(key, []);
        formsLoose.get(key).push([form, links]);
      }
      return fetch("{{ '/assets/json/huave_paradigms.json' | relative_url }}");
    })
    .then(res => res.json())
    .then(json => {
      paradigms = json;
      // Every generated form also leads to its verb.
      for (const [id, table] of Object.entries(json.verbs)) {
        table.forEach((row, p) => row.forEach((cell, t) => cell.forEach(form => {
          const key = fold(form, false).text;
          if (!formsLoose.has(key)) formsLoose.set(key, []);
          const list = formsLoose.get(key);
          const analysis = `${json.tenses[t]} ${json.persons[p]}`;
          let item = list.find(([f]) => f === form);
          if (!item) list.push(item = [form, []]);
          if (!item[1].some(([i]) => i === id)) item[1].push([id, analysis]);
        })));
      }
      runSearch();
    })
    .catch(() => {});
}

let paradigms = null;

// Conjugation table for a verb, with the searched forms marked. Open when the
// entry was found through one of its forms, folded away otherwise.
function paradigmHtml(id, marked, open) {
  const table = paradigms && paradigms.verbs[id];
  if (!table) return "";
  const isMarked = form => marked.has(form);
  const head = paradigms.tenses.map(t => `<th scope="col">${escapeHtml(t)}</th>`).join("");
  const body = table.map((row, p) => {
    const cells = row.map(cell => `<td>${cell.map((form, k) => {
      const text = isMarked(form) ? `<mark>${escapeHtml(form)}</mark>` : escapeHtml(form);
      return k === 0 ? text : `<span class="alt-form"> / </span>${text}`;
    }).join("") || "<span class=\"alt-form\">–</span>"}</td>`).join("");
    return `<tr><th scope="row">${escapeHtml(paradigms.persons[p])}</th>${cells}</tr>`;
  }).join("");
  return `
    <details class="dict-paradigm"${open ? " open" : ""}>
      <summary>Conjugation${sil() ? " (new spelling)" : ""}</summary>
      <div class="dict-paradigm-scroll">
        <table><thead><tr><th></th>${head}</tr></thead><tbody>${body}</tbody></table>
      </div>
      <p class="dict-paradigm-note">Machine-generated (apertium-huv) forms; not checked by a speaker.</p>
    </details>`;
}

// SIL (1981) to new spelling, same rules as sil_to_new_orthography.py, so a
// form typed in either spelling finds the table.
function silToNew(word) {
  if (/c[eiéí]/.test(word)) return word;     // Spanish c before e/i: left alone
  return word
    .replace(/qu(?=[eiéí])/g, "k")
    .replace(/cu(?=[aeiouüáéíóúǘ])/g, "kw")
    .replace(/c(?!h)/g, "k")
    .replace(/gu(?=[eiéí])/g, "g");
}

// Inflected-form matches for a query that is a single plain Huave word:
// [{ id, form, analysis }].
function inflectedMatches(parsed, scope) {
  if (parsed.length !== 1) return [];
  const c = parsed[0];
  const field = c.field === "default" ? scope : c.field;
  if (!["both", "huave"].includes(field) || !["contains", "word"].includes(c.op)) return [];
  const word = c.value.toLowerCase().normalize("NFC");
  if (!/^[\p{L}\p{M}]+$/u.test(word)) return [];
  const out = [];
  for (const variant of new Set([word, silToNew(word)])) {
    for (const [form, links] of formsLoose.get(fold(variant, false).text) || []) {
      if (c.strict && form !== variant) continue;
      for (const [id, analysis] of links) out.push({ id, form, analysis });
    }
  }
  return out;
}

const sil = () => orth === "1981";
const hwOf = (o, old = sil()) => old ? o.headword_sil : o.headword;
const exOf = (x, old = sil()) => old ? x.huv_sil : x.huv;
const formOf = (r, old = sil()) => old ? r.form_sil : r.form;

// NORMALISATION
// Combining marks plus the spacing acute (´, U+00B4), which NFD does not decompose.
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

// Inflection-class codes (A, E, I, O; mi-A, o-E ...) as opposed to other
// grammatical notes such as (esp) or pret.
const CLASS_RE = /^([a-z]{0,2}-)?[AEIO]$/;

// Every Huave field is indexed in the displayed spelling and, when it
// differs, in the other one ("alt": matched but not shown).
function buildIndex(strict) {
  return data.map(entry => {
    const fields = [];
    const add = (key, kind, text, alt = false) => {
      if (text) fields.push({ key, kind, alt, ...fold(text, strict) });
    };
    const addHuave = (key, kind, obj, getter) => {
      const shown = getter(obj, sil());
      const other = getter(obj, !sil());
      add(key, kind, shown);
      if (other && other !== shown) add(key + "~", kind, other, true);
    };
    addHuave("hw", "headword", entry, hwOf);
    entry.senses.forEach((s, i) => {
      add("g" + i, "gloss", s.gloss);
      add("n" + i, "gloss", s.notes.join("; "));
      s.examples.forEach((x, j) => {
        addHuave(`x${i}.${j}`, "example", x, exOf);
        add(`t${i}.${j}`, "translation", x.spa);
      });
    });
    entry.subentries.forEach((sub, k) => {
      addHuave("s" + k, "sub", sub, hwOf);
      sub.senses.forEach((s, i) => add(`sg${k}.${i}`, "gloss", s.gloss));
    });
    return {
      entry,
      fields,
      fieldsByKey: Object.fromEntries(fields.map(f => [f.key, f])),
      sortKey: fold(hwOf(entry), false).text,
      // Lowercased labels per sense, for pos:/cls: filters.
      labels: entry.senses.map(s => ({
        pos: [(s.pos || "").toLowerCase()].filter(Boolean),
        cls: s.grammar.filter(g => CLASS_RE.test(g)).map(g => g.toLowerCase())
      }))
    };
  });
}

function rebuildIndexes() {
  indexes.strict = buildIndex(true);
  indexes.loose = buildIndex(false);
}

// QUERY SYNTAX
// A plain query (no operators) is one "contains" condition, spaces included.
// Otherwise the query is split into space-separated conditions, all of which
// must match:
//   ^ak      a word starts with "ak"      ch$     a word ends with "ch"
//   ^nüt$    whole word "nüt"             a*ch    * = any letters, ? = one letter
//   "a b"    phrase (quotes group words)  huv:x / es:x   search only that field
//   =ü       exact diacritics for this condition (default: "u" matches "ü")
//   pos:vt   part of speech (pos:vt,vi = either)   cls:e   inflection class
// Conditions without a field prefix use the scope buttons. Order within a
// condition is prefix, =, then the value: huv:=^ü*ch$
const OP_RE = /[\^$*?"]|(^|\s)(huv|es|pos|cls):|(^|\s|:)=/i;
const isPlainQuery = text => !OP_RE.test(text);
const LABEL_FIELDS = ["pos", "cls"];

function parseQuery(raw) {
  const text = (raw || "").normalize("NFC").trim();
  if (!text) return [];
  if (isPlainQuery(text)) return [{ field: "default", op: "contains", strict: false, value: text }];

  const conds = [];
  const tokenRe = /(?:(huv|es|pos|cls):)?(=)?(?:"([^"]*)"?|(\S+))/gi;
  let m;
  while ((m = tokenRe.exec(text))) {
    let value = m[3] !== undefined ? m[3] : m[4];
    const prefix = (m[1] || "").toLowerCase();
    if (LABEL_FIELDS.includes(prefix)) {
      const values = value.toLowerCase().split(",").map(v => v.trim()).filter(Boolean);
      if (values.length) conds.push({ field: prefix, op: "is", strict: false, value: values.join(",") });
      continue;
    }
    const field = !prefix ? "default" : prefix === "huv" ? "huave" : "spanish";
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
//   0 exact headword (or one of its variants)   5 derived form contains
//   1 headword starts with                      6 gloss substring
//   2 exact derived form                        7 example / translation, whole word
//   3 gloss whole word                          8 example / translation substring
//   4 headword contains
function tierFor(field, matches) {
  const variantWhole = ([p, l]) =>
    (p === 0 || /,\s*$/.test(field.text.slice(0, p))) &&
    (p + l === field.text.length || field.text[p + l] === ",");
  if (field.kind === "headword") {
    if (matches.some(variantWhole)) return 0;
    if (matches.some(([p]) => p === 0)) return 1;
    return 4;
  }
  if (field.kind === "sub") return matches.some(variantWhole) ? 2 : 5;
  const whole = matches.some(([p, l]) => isWholeWord(field.text, p, l));
  if (field.kind === "gloss") return whole ? 3 : 6;
  return whole ? 7 : 8;
}

// Which field kinds each scope searches.
const SCOPE_KINDS = {
  both: ["headword", "sub", "gloss", "example", "translation"],
  huave: ["headword", "sub", "example"],
  spanish: ["gloss", "translation"]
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

    // Label filters: some sense of the entry carries one of the labels.
    // Matching labels are highlighted ("label:pos0:vt" = sense 0's POS).
    for (const lc of labelConds) {
      let found = false;
      item.labels.forEach((l, d) => {
        for (const v of l[lc.field]) {
          if (lc.values.includes(v)) {
            found = true;
            hits[`label:${lc.field}${d}:${v}`] = true;
          }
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
        if (tier < best || (tier === best && bestField && bestField.alt && !f.alt)) {
          best = tier;
          bestField = f;
        }
      }
      if (!found) { allMatched = false; break; }
    }
    if (allMatched) results.push({ item, tier: best, field: bestField, hits });
  }

  // An inflected form ("tarangas") brings in its dictionary entry (arang),
  // ranked just after exact headword matches.
  const position = new Map(indexes.loose.map((item, i) => [item.entry.id, i]));
  for (const m of inflectedMatches(parsed, scope)) {
    const i = position.get(m.id);
    if (i === undefined) continue;
    let r = results.find(r => r.item.entry.id === m.id);
    if (!r) {
      r = { item: indexes.loose[i], tier: Infinity, field: null, hits: {} };
      results.push(r);
    }
    r.inflected = r.inflected || [];
    if (!r.inflected.some(x => x.form === m.form && x.analysis === m.analysis)) r.inflected.push(m);
    r.tier = Math.min(r.tier, 0.5);
  }

  // Within a tier, a match in a shorter field is more relevant, then alphabetical.
  const fieldLength = r => (r.field ? r.field.text.length : 0);
  results.sort((a, b) =>
    a.tier - b.tier ||
    fieldLength(a) - fieldLength(b) ||
    a.item.sortKey.localeCompare(b.item.sortKey));
  return results;
}

// LABEL NAMES, from the dictionary's abbreviation list.
const POS_NAMES = {
  s: "noun", adj: "adjective", adv: "adverb", vi: "intransitive verb",
  vt: "transitive verb", vr: "reflexive verb", vp: "passive verb", conj: "conjunction",
  prep: "preposition", pron: "pronoun", interj: "interjection", part: "participle",
  imp: "imperative", voc: "vocative", pref: "prefix", suf: "suffix", ra: "root",
  sub: "subordinate verb", num: "numeral"
};

// Class codes as printed: "mi-a" -> "mi-A".
const clsDisplay = code => code.replace(/[aeio]$/, c => c.toUpperCase());

function labelName(field, code) {
  if (field === "pos") return POS_NAMES[code] ? `${code} (${POS_NAMES[code]})` : code;
  const m = code.match(/^(?:([a-z]{1,2})-)?([aeio])$/);
  if (!m) return code;
  const suffix = `suffix class ${m[2].toUpperCase()}`;
  return `${clsDisplay(code)} (${m[1] ? `person prefix ${m[1]}-, ` : ""}${suffix})`;
}

// Labels present in the data, most frequent first, with counts.
function labelCounts(field) {
  const counts = new Map();
  for (const item of indexes.loose) {
    for (const code of new Set(item.labels.flatMap(l => l[field]))) {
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

const OTHER_GRAMMAR = { "(esp)": "Spanish loan", "(zap)": "Zapotec loan" };

// A cross-reference: a link when the form is a headword, plain text otherwise.
function formLink(form) {
  const id = byHeadword.get((form || "").toLowerCase());
  const text = escapeHtml(form);
  return id ? `<a href="${escapeHtml(entryUrl(id))}" data-goto="${escapeHtml(id)}">${text}</a>` : text;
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

  const shown = showAll ? results : results.slice(0, PAGE_SIZE);
  const html = shown.map(({ item, field, hits, inflected }) => {
    const { entry, fieldsByKey } = item;
    const show = key => fieldsByKey[key] ? highlight(fieldsByKey[key].src, hits[key]) : "";

    // Labels are links that add a pos:/cls: filter; matched ones are marked.
    const labelLink = (field, value, i, cls) => {
      const code = value.toLowerCase();
      const inner = escapeHtml(field === "cls" ? clsDisplay(code) : value);
      const marked = hits[`label:${field}${i}:${code}`] ? `<mark>${inner}</mark>` : inner;
      return `<a class="dict-label ${cls}" data-filter="${field}:${escapeHtml(code)}"
        title="Filter by ${escapeHtml(labelName(field, code))}">${marked}</a>`;
    };

    const sensesHtml = entry.senses.map((s, i) => {
      // A class carried over from the previous sense is not repeated, as in print.
      const repeated = i > 0 && s.pos === entry.senses[i - 1].pos && !hits[`label:pos${i}:${s.pos}`];
      const pos = s.pos && !repeated ? `<b>${labelLink("pos", s.pos, i, "")}</b> ` : "";
      const grammar = s.grammar.map(g =>
        CLASS_RE.test(g) ? labelLink("cls", g, i, "dict-cls")
          : `<span class="dict-tag">${escapeHtml(OTHER_GRAMMAR[g] || g)}</span>`).join(" ");
      const notes = s.notes.length ? ` <span class="dict-note">(${show("n" + i)})</span>` : "";
      const examples = s.examples.map((x, j) => `
        <div class="dict-ex">
          <span class="dict-huv">${show(`x${i}.${j}`)}</span>
          <span class="dict-spa">${show(`t${i}.${j}`)}</span>
        </div>`).join("");
      return `<li>${pos}${grammar}${grammar ? " " : ""}${show("g" + i)}${notes}${examples}</li>`;
    }).join("");
    const numbered = entry.senses.length > 1;
    const sensesList = numbered ? `<ol>${sensesHtml}</ol>` : `<ul>${sensesHtml}</ul>`;

    let subHtml = "";
    if (entry.subentries.length) {
      subHtml = `<ul class="dict-sub">${entry.subentries.map((sub, k) => {
        const senses = sub.senses.map((s, i) =>
          `${s.pos ? `<i>${escapeHtml(s.pos)}</i> ` : ""}${show(`sg${k}.${i}`)}`).join("; ");
        return `<li><b>${show("s" + k)}</b> ${senses}</li>`;
      }).join("")}</ul>`;
    }

    const refs = [];
    if (entry.see.length) refs.push(`<b>See:</b> ${entry.see.map(r => formLink(formOf(r))).join(", ")}`);
    for (const type of ["diminutive", "augmentative"]) {
      const forms = entry.related.filter(r => r.type === type);
      if (forms.length) refs.push(`<b>${type[0].toUpperCase() + type.slice(1)}:</b> ${forms.map(r => formLink(formOf(r))).join(", ")}`);
    }
    if (entry.paradigms.length) refs.push(`<b>Grammar:</b> ${entry.paradigms.map(escapeHtml).join("; ")}`);
    const refsHtml = refs.length ? `<div class="dict-related">${refs.join("<br>")}</div>` : "";

    const other = hwOf(entry, !sil());
    const altNote = other !== hwOf(entry)
      ? `<span class="dict-alt">${sil() ? "new" : "1981"}: ${field && field.key === "hw~" ? highlight(other, hits["hw~"]) : escapeHtml(other)}</span>`
      : "";
    let matchNote = "";
    if (inflected) {
      const parts = inflected.map(m =>
        `<i>${escapeHtml(m.form)}</i>${m.analysis ? ` (${escapeHtml(m.analysis)})` : ""}`);
      matchNote = `<span class="dict-match">inflected form: ${parts.join(", ")}</span>`;
    } else if (field && field.alt && field.key !== "hw~") {
      matchNote = `<span class="dict-match">matched ${sil() ? "new" : "1981"} spelling: ${escapeHtml(field.src)}</span>`;
    }
    const flag = entry.flags.length
      ? `<span class="dict-flag" title="${escapeHtml("Uncertain OCR reading, awaiting correction: " + entry.flags.join("; "))}">unverified</span>`
      : "";

    return `
      <div class="dict-entry" id="${escapeHtml(entry.id)}">
        <h3>${show("hw")}${altNote}${matchNote}</h3>
        ${sensesList}
        ${paradigmHtml(entry.id, new Set((inflected || []).map(m => m.form)), Boolean(inflected))}
        ${subHtml}
        ${refsHtml}
        <span class="dict-source">Source: Stairs &amp; Scharfe de Stairs (1981), p. ${entry.page}${flag}</span>
      </div>`;
  }).join('');

  const more = results.length > shown.length
    ? `<p><button type="button" id="show-more">Show all ${results.length.toLocaleString()}</button></p>`
    : "";
  container.innerHTML = html + more;
}

// STATE <-> URL
const searchInput = document.getElementById('search');
const advPanel = document.getElementById('adv-panel');
const advToggle = document.getElementById('adv-toggle');
const advRows = document.getElementById('adv-rows');

let scope = "both";
const SCOPE_LABELS = { both: "Both", huave: "Huave", spanish: "Spanish" };

function setScope(value) {
  scope = SCOPE_KINDS[value] ? value : "both";
  document.querySelectorAll('#scope-bar button[data-scope]').forEach(btn =>
    btn.classList.toggle('active', btn.dataset.scope === scope));
  advRows.querySelectorAll('option[value="default"]').forEach(opt =>
    opt.textContent = `Scope (${SCOPE_LABELS[scope]})`);
}

function setOrth(value) {
  const next = value === "1981" ? "1981" : "new";
  document.querySelectorAll('#orth-bar button[data-orth]').forEach(btn =>
    btn.classList.toggle('active', btn.dataset.orth === next));
  if (next === orth && indexes.loose.length) return;
  orth = next;
  rebuildIndexes();
}

function runSearch() {
  const query = searchInput.value;
  render(search(query, scope), query);
}

function scheduleSearch() {
  clearTimeout(debounceTimer);
  debounceTimer = setTimeout(() => {
    showAll = false;
    runSearch();
    updateUrl();
  }, 200);
}

function stateUrl(query, scopeValue, hash) {
  const params = new URLSearchParams();
  if (query.trim()) params.set("q", query.trim());
  if (scopeValue && scopeValue !== "both") params.set("scope", scopeValue);
  if (orth !== "new") params.set("orth", orth);
  const qs = params.toString();
  return location.pathname + (qs ? "?" + qs : "") + (hash ? "#" + hash : "");
}

// Cross-reference links search by headword, so they always use Both scope.
function entryUrl(id) {
  const entry = byId.get(id);
  return stateUrl(entry ? hwOf(entry) : "", "both", id);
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
  setOrth(params.get("orth"));
  searchInput.value = params.get("q") || "";
  syncRowsFromQuery();
  setScope(params.get("scope") || "both");
  if (!isPlainQuery(searchInput.value.trim())) setPanelOpen(true);
  showAll = false;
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

document.getElementById('orth-bar').addEventListener('click', e => {
  const btn = e.target.closest('button[data-orth]');
  if (!btn) return;
  setOrth(btn.dataset.orth);
  runSearch();
  updateUrl();
});

document.getElementById('entries').addEventListener('click', e => {
  if (e.target.id !== 'show-more') return;
  showAll = true;
  runSearch();
});

// ADVANCED PANEL
// The rows and the search box are two views of the same query: editing a row
// rewrites the search box in operator syntax, and typing in the search box
// rebuilds the rows.
const FIELD_OPTIONS = [
  ["default", "Scope"], ["huave", "Huave"], ["spanish", "Spanish"],
  ["pos", "Part of speech"], ["cls", "Class"]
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
  const prefix = cond.field === "huave" ? "huv:" : cond.field === "spanish" ? "es:" : "";
  return prefix + (cond.strict ? "=" : "") + v;
}

function rowsToQuery() {
  const filled = rows.filter(r => r.value.trim());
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
    return `<option value="${escapeHtml(value)}"${value === selected ? " selected" : ""}>${escapeHtml(text)}</option>`;
  }).join("");
}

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
             placeholder="e.g. ak, ch, corta, a*ch" aria-label="Value" />
      <label class="adv-exact" title="When unticked, “u” also matches “ü”">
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

// LABEL FILTERS: clicking a part of speech or class in a result adds it as
// a pos:/cls: condition (Back removes it again).
document.addEventListener('click', e => {
  const link = e.target.closest('a[data-filter]');
  if (!link) return;
  e.preventDefault();
  const token = link.dataset.filter;
  const tokens = searchInput.value.trim().split(/\s+/).filter(Boolean);
  if (!tokens.some(t => t.toLowerCase() === token)) {
    const current = searchInput.value.trim();
    const base = current && isPlainQuery(current) && /\s/.test(current) ? `"${current}"` : current;
    searchInput.value = (base ? base + " " : "") + token;
  }
  syncRowsFromQuery();
  history.pushState(null, "", stateUrl(searchInput.value, scope));
  showAll = false;
  runSearch();
  window.scrollTo({ top: searchInput.getBoundingClientRect().top + window.scrollY - 120, behavior: 'smooth' });
});

// NAVIGATION: cross-references search for the target headword, keeping the
// previous search in history so Back returns to it.
document.addEventListener('click', e => {
  const link = e.target.closest('a[data-goto]');
  if (!link) return;
  e.preventDefault();
  const id = link.dataset.goto;
  const entry = byId.get(id);
  if (!entry) return;
  const query = condToToken({ field: "default", op: "word", strict: false,
                              value: hwOf(entry).split(",")[0].trim() });
  searchInput.value = query;
  syncRowsFromQuery();
  setScope("both");
  history.pushState(null, "", stateUrl(query, "both", id));
  showAll = false;
  runSearch();
  flashEntry(id);
});

// CHARACTER BAR
const charList = ["ü", "á", "é", "í", "ó", "ú", "ǘ", "ñ"];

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

// CLICK INSERT: into whichever text box was used last, at the cursor.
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
