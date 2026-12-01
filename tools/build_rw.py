#!/usr/bin/env python3
"""Check the Reading & Writing bank and export it for the app.

Reading & Writing answers can't be computed the way math answers can, so these checks
catch the mistakes that slip into hand-written items:
  * every question links to a real rule, and the skill belongs to its domain
  * 4 distinct choices and a valid key
  * fill-in-the-blank questions contain exactly one blank; others contain none
  * passages are 25-150 words by College Board's definition (1 word = 6 characters)
  * the explanation quotes the keyed choice (short choices), before quoting any wrong
    choice, so a key typed with the wrong letter is caught; for long choices it must not quote a wrong choice instead
  * no explanation calls a choice by its letter or position (choices are shuffled in the app)
Any failure aborts the build.

Usage:  python3 tools/build_rw.py
Writes: app/js/rw_questions.js and review/rw-answer-key.md
"""
import html
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.dont_write_bytecode = True   # never run a stale cached copy of the bank
from bank_rw.rules import RULES  # noqa: E402
from bank_rw.questions import QUESTIONS  # noqa: E402
import bank_rw.hard  # noqa: E402,F401  (adds the harder, calibrated questions)
import bank_rw.more  # noqa: E402,F401  (Medium tier and enough questions for a full section)
import bank_rw.sec2  # noqa: E402,F401
import bank_rw.expr2  # noqa: E402,F401
import bank_rw.craft2  # noqa: E402,F401
import bank_rw.info2  # noqa: E402,F401
import bank_rw.easy  # noqa: E402,F401  (Easy level, for the PSAT/NMSQT)
import bank_rw.context  # noqa: E402,F401  (context sentences: official passage lengths)

DOMAINS = {"CRAFT": "Craft and Structure", "INFO": "Information and Ideas",
           "SEC": "Standard English Conventions", "EXPR": "Expression of Ideas"}
SKILLS = {
    "CRAFT": ["Words in Context", "Text Structure and Purpose", "Cross-Text Connections"],
    "INFO": ["Central Ideas and Details", "Command of Evidence", "Inferences"],
    "SEC": ["Boundaries", "Form, Structure, and Sense"],
    "EXPR": ["Rhetorical Synthesis", "Transitions"],
}
FILL_STEMS = ("completes the text", "complete the statement")
BLANK = "______"
LETTERS = "ABCD"
rule_ids = {r["id"] for r in RULES}
errors = []


def text(h):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", h))).strip()


def norm(h):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", h))).strip().lower()


seen = set()
for q in QUESTIONS:
    e = lambda m: errors.append(f"{q['id']}: {m}")  # noqa: E731
    if q["id"] in seen: e("duplicate id")
    seen.add(q["id"])
    if q["domain"] not in SKILLS: e("bad domain"); continue
    if q["skill"] not in SKILLS[q["domain"]]: e(f"skill {q['skill']} not in {q['domain']}")
    if q["rule"] not in rule_ids: e(f"unknown rule {q['rule']}")
    if q["diff"] not in (0, 1, 2, 3): e("diff must be 0-3")
    ch = q["choices"]
    if len(ch) != 4 or len({norm(c) for c in ch}) != 4: e("needs 4 distinct choices")
    if q["answer"] not in LETTERS: e("answer must be A-D"); continue
    fill = any(s in q["stem"] for s in FILL_STEMS)
    nblank = q["passage"].count(BLANK)
    if fill and nblank != 1: e(f"fill-in question must have exactly one blank (has {nblank})")
    if fill and nblank == 1:
        # a choice that carries its own punctuation must not meet punctuation already in the passage
        after = text(q["passage"].split(BLANK, 1)[1])[:1]
        if after and after in ",;:." and any(text(c)[-1:] in ",;:." for c in ch): e("doubled punctuation at the blank")
    if not fill and nblank: e("blank in a non-fill question")
    # College Board: each passage (or pair) is 25-150 words, where a "word" is 6 characters
    # including spaces and punctuation. Tables are counted separately, so they're excluded.
    body = re.sub(r"<table.*?</table>", " ", q["passage"], flags=re.S)
    sat_words = len(text(body)) / 6
    if not 25 <= sat_words <= 150: e(f"passage is {sat_words:.0f} SAT words (must be 25-150)")
    key = norm(ch[LETTERS.index(q["answer"])])
    ex = norm(q["explain"])
    if len(key) <= 60:
        # the keyed choice must appear in quotation marks exactly ("Mexico;" not just Mexico)
        bare = key.strip("“”")   # a choice that is itself a quotation already carries quotation marks
        texts = {norm(c).strip("“”") for c in ch}

        def quoted(w):
            # A quotation may end with the sentence's own punctuation ("“combine,”"), unless that
            # would make it another choice ("“Earth;”" must not count as a quote of "Earth").
            punct = "".join(p for p in ".,;:" if w + p not in texts)
            return re.search("“" + re.escape(w) + (f"[{re.escape(punct)}]?" if punct else "") + "”", ex)
        m = quoted(bare)
        if not m:
            e(f"explanation doesn't quote the keyed choice “{key}” exactly")
        else:
            # Explanations often quote wrong choices too ("“their” is plural"), so a key typed with
            # the wrong letter could still be quoted somewhere. Require the key to be quoted first.
            for i, c in enumerate(ch):
                w = norm(c).strip("“”")
                if LETTERS[i] != q["answer"] and len(w) <= 60:
                    mw = quoted(w)
                    if mw and mw.start() < m.start():
                        e(f"explanation quotes wrong choice “{w}” before the keyed choice")
    else:
        # Long choices are quoted by their opening words. If the explanation quotes any wrong
        # choice, it must quote the keyed one first.
        def at(c):
            w = " ".join(norm(c).strip("“”").replace("“", "‘").replace("”", "’").split()[:5])
            i = ex.find("“" + w)
            return i if i >= 0 else ex.find(w)
        k = at(ch[LETTERS.index(q["answer"])])
        for i, c in enumerate(ch):
            if LETTERS[i] != q["answer"]:
                w = at(c)
                if w >= 0 and (k < 0 or w < k):
                    e(f"explanation quotes wrong choice {LETTERS[i]} before the keyed choice")
    if re.search(r"\b(choice|option)s? [A-D]\b|\(([A-D])\)", q["explain"]):
        e("explanation refers to a choice by letter")
    # Choices are shuffled in the app and passages may open with a context sentence, so an
    # explanation must name a choice by quoting it and must not count sentences.
    outside = re.sub(r"“[^”]*”", " ", text(q["explain"]))
    if re.search(r"\b(first|second|third|fourth|last)\b( (and|or) \w+)?( two)? (choice|option|quotation|answer)s?\b|\bthe (first|second|third|last) (is|one)\b", outside, re.I):
        e("explanation refers to a choice by position")
    if re.search(r"\b(first|second|third|fourth|fifth) sentence\b", outside, re.I) and q["skill"] == "Transitions":
        e("transition explanation counts sentences")

counts = {}
for q in QUESTIONS:
    counts[q["rule"]] = counts.get(q["rule"], 0) + 1
for r in RULES:
    if r["id"] != "pacing" and not counts.get(r["id"]):
        errors.append(f"rule {r['id']} has no practice questions")

if errors:
    print("BUILD FAILED:\n  " + "\n  ".join(errors))
    sys.exit(1)

out = [{k: q[k] for k in ("id", "domain", "skill", "diff", "rule", "passage", "stem", "choices", "answer", "explain")}
       | {"type": "mc", "ordered": False, "desmos": False, "tip": "", "verified": "reviewed"} for q in QUESTIONS]
with open(os.path.join(ROOT, "app", "js", "rw_questions.js"), "w") as f:
    f.write("// GENERATED by tools/build_rw.py -- do not edit by hand. Edit bank_rw/*.py and rebuild.\n")
    f.write("// Registers the bank in window.SAT_BANKS.rw. On its own page it also sets the page globals;\n")
    f.write("// the Math page loads it with SAT_BANK_LAZY set, for combined summaries.\n")
    f.write("(function () {\nvar BANK = {\"subject\": \"rw\",\n")
    f.write("\"domains\": " + json.dumps(DOMAINS) + ",\n")
    f.write("\"skills\": " + json.dumps(SKILLS, indent=1) + ",\n")
    f.write("\"rules\": " + json.dumps(RULES, indent=1, ensure_ascii=False) + ",\n")
    f.write("\"questions\": " + json.dumps(out, indent=1, ensure_ascii=False) + "};\n")
    f.write("window.SAT_BANKS = window.SAT_BANKS || {};\nwindow.SAT_BANKS.rw = BANK;\n")
    f.write("if (!window.SAT_BANK_LAZY) {\n  window.SAT_SUBJECT = 'rw';\n  window.SAT_DOMAINS = BANK.domains;\n  window.SAT_SKILLS = BANK.skills;\n"
            "  window.SAT_RULES = BANK.rules;\n  window.SAT_QUESTIONS = BANK.questions;\n}\n})();\n")

with open(os.path.join(ROOT, "review", "rw-answer-key.md"), "w") as f:
    f.write("# Reading & Writing answer key (generated)\n\n")
    for r in RULES:
        qs = [q for q in QUESTIONS if q["rule"] == r["id"]]
        if not qs: continue
        f.write(f"## {r['title']}\n\n")
        for q in qs:
            f.write(f"### {q['id']} · {q['skill']} · difficulty {q['diff']}\n\n{text(q['passage'])}\n\n*{text(q['stem'])}*\n\n")
            for L, c in zip(LETTERS, q["choices"]):
                f.write(f"- {L}) {text(c)}\n")
            f.write(f"\n**Answer:** {q['answer']}\n\n**Why:** {text(q['explain'])}\n\n")

by_dom = {}
for q in QUESTIONS:
    by_dom[q["domain"]] = by_dom.get(q["domain"], 0) + 1
print(f"OK: {len(QUESTIONS)} R&W questions checked, {len(RULES)} rules. By domain: {by_dom}")
print("  per rule: " + ", ".join(f"{k}={v}" for k, v in counts.items()))
