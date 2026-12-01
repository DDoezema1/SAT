// Unit tests for app/js/engine.js.  Run: node tools/test_engine.js
const assert = require("assert");
global.window = {};
require("../app/js/questions.js");
const E = require("../app/js/engine.js");
const Q = window.SAT_QUESTIONS;
let passed = 0;
// A top-band test student (official score 750). New states have no built-in score.
const strong = () => { const st = E.defaultState(); E.setBaseline(st, 750); return st; };
function test(name, fn) { fn(); passed++; console.log("  ok  " + name); }

// Seeded RNG so failures are reproducible.
function rng(seed) { return () => ((seed = (seed * 1664525 + 1013904223) % 4294967296) / 4294967296); }

test("SPR exact equivalents are accepted", () => {
  assert(E.gradeSPR("41/3", "41/3"));
  assert(E.gradeSPR("82/6", "41/3"));
  assert(E.gradeSPR("6.5", "13/2"));
  assert(E.gradeSPR("13/2", "13/2"));
  assert(E.gradeSPR("6.50", "13/2"));
  assert(E.gradeSPR("-.4", "-2/5"));
  assert(E.gradeSPR("-0.4", "-2/5"));
  assert(E.gradeSPR("-2/5", "-2/5"));
  assert(E.gradeSPR("1682", "1682"));
  assert(E.gradeSPR("0", "0"));
});

test("SPR repeating decimals: must fill the box, truncated or rounded", () => {
  assert(E.gradeSPR("13.66", "41/3"));
  assert(E.gradeSPR("13.67", "41/3"));
  assert(!E.gradeSPR("13.6", "41/3"));
  assert(!E.gradeSPR("13.7", "41/3"));
  assert(E.gradeSPR(".4166", "5/12"));
  assert(E.gradeSPR(".4167", "5/12"));
  assert(E.gradeSPR("0.416", "5/12"));
  assert(E.gradeSPR("0.417", "5/12"));
  assert(!E.gradeSPR(".42", "5/12"));
  assert(!E.gradeSPR(".4168", "5/12"));
  assert(E.gradeSPR("7.714", "54/7"));
  assert(!E.gradeSPR("7.715", "54/7"));
  assert(E.gradeSPR("3.428", "24/7"));
  assert(E.gradeSPR("3.429", "24/7"));
  assert(!E.gradeSPR("3.43", "24/7"));
  assert(E.gradeSPR("-.3333", "-1/3"));
  assert(E.gradeSPR("-0.333", "-1/3"));
  assert(!E.gradeSPR("-.33", "-1/3"));
  assert(!E.gradeSPR(".3333", "-1/3"));
});

test("SPR rejects wrong values and invalid input", () => {
  assert(!E.gradeSPR("41/4", "41/3"));
  assert(!E.gradeSPR("", "5"));
  assert(!E.gradeSPR("5%", "5"));
  assert(!E.gradeSPR("$56", "56"));
  assert(!E.gradeSPR("1,682", "1682"));
  assert(!E.gradeSPR("123456", "123456"));
  assert(!E.gradeSPR("1/0", "5"));
  assert(!E.gradeSPR("5/", "5"));
  assert(!E.gradeSPR("2", "-2"));
});

test("every SPR key in the bank is gradable as entered", () => {
  for (const q of Q.filter((q) => q.type === "spr")) {
    const key = q.answer;
    const fits = E.sprInputAllowed(key);
    if (fits) assert(E.gradeSPR(key, key), q.id);
    else {
      // the key is too long to type: the truncated decimal must be accepted instead
      const v = E.parseRational(key);
      const s = (v.n / v.d).toFixed(6);
      const max = s.startsWith("-") ? 6 : 5;
      const trunc = s.slice(0, max);
      assert(E.gradeSPR(trunc, key), `${q.id} ${trunc}`);
    }
  }
});

test("MC grading", () => {
  const q = Q.find((q) => q.type === "mc");
  assert(E.isCorrect(q, q.answer));
  assert(!E.isCorrect(q, "ABCD".replace(q.answer, "")[0]));
  assert(!E.isCorrect(q, null));
});

test("module 1 follows the blueprint: 22 unique questions, domain counts, mixed difficulty", () => {
  const st = strong();
  const used = new Set();
  const m = E.buildModule(st, Q, "m1", used, rng(1));
  assert.strictEqual(m.length, 22);
  assert.strictEqual(new Set(m.map((q) => q.id)).size, 22);
  const dom = {}; for (const q of m) dom[q.domain] = (dom[q.domain] || 0) + 1;
  assert.deepStrictEqual(dom, { ALG: 8, ADV: 8, PSD: 3, GEO: 3 });
  const diffs = new Set(m.map((q) => q.diff));
  assert(diffs.size === 3);
  for (let i = 1; i < m.length; i++) assert(m[i].diff >= m[i - 1].diff, "ordered by difficulty");
});

test("harder module 2 is harder than the standard one, and never repeats module 1", () => {
  const st = strong();
  const used1 = new Set(); E.buildModule(st, Q, "m1", used1, rng(2));
  const hard = E.buildModule(st, Q, "m2hard", new Set(used1), rng(3));
  const std = E.buildModule(st, Q, "m2std", new Set(used1), rng(3));
  const avg = (m) => m.reduce((a, q) => a + q.diff, 0) / m.length;
  assert(avg(hard) > avg(std) + 0.5 && avg(hard) >= 2.2 && avg(std) <= 2.0, `${avg(hard)} vs ${avg(std)}`);
  for (let seed = 10; seed < 30; seed++) {           // holds across many random draws, not just one
    const u = new Set(); E.buildModule(st, Q, "m1", u, rng(seed));
    const h = E.buildModule(st, Q, "m2hard", new Set(u), rng(seed)), d = E.buildModule(st, Q, "m2std", new Set(u), rng(seed));
    assert(avg(h) > avg(d) + 0.5, `seed ${seed}: ${avg(h)} vs ${avg(d)}`);
  }
  for (const q of hard.concat(std)) assert(!used1.has(q.id));
  assert.strictEqual(hard.length, 22);
  assert.strictEqual(std.length, 22);
});

test("bank supports two full sections without repeats", () => {
  const st = strong();
  const used = new Set();
  for (const key of ["m1", "m2hard", "m1", "m2std"]) assert.strictEqual(E.buildModule(st, Q, key, used, rng(4)).length, 22);
  assert.strictEqual(used.size, 88);
});

test("routing threshold", () => {
  const mk = (n) => Array.from({ length: 22 }, (_, i) => ({ correct: i < n }));
  assert.strictEqual(E.route(mk(E.ROUTE_THRESHOLD)), "m2hard");
  assert.strictEqual(E.route(mk(E.ROUTE_THRESHOLD - 1)), "m2std");
});

test("removed (disabled) questions are never served", () => {
  const st = strong();
  for (const q of Q.filter((q) => q.domain === "GEO").slice(0, 10)) st.disabled[q.id] = true;
  const used = new Set();
  const m = E.buildModule(st, Q, "m1", used, rng(5));
  for (const q of m) assert(!st.disabled[q.id]);
  for (let i = 0; i < 50; i++) { const q = E.nextPractice(st, Q, { domain: "GEO" }, used, rng(i)); if (!q) break; assert(!st.disabled[q.id]); used.add(q.id); }
});

test("adaptive practice targets the weak skill", () => {
  // Simulated student: perfect except at circles.
  const st = strong();
  const R = rng(9);
  const picks = {};
  const used = new Set();
  for (let i = 0; i < 60; i++) {
    const q = E.nextPractice(st, Q, { domain: "GEO" }, used, R);
    if (!q) { used.clear(); continue; }
    used.add(q.id);
    picks[q.skill] = (picks[q.skill] || 0) + 1;
    E.recordAnswer(st, q, q.skill !== "Circles", Date.now());
  }
  const circles = picks["Circles"] || 0;
  const others = Object.entries(picks).filter(([k]) => k !== "Circles").map(([, v]) => v);
  assert(circles > Math.max(...others), JSON.stringify(picks));
  assert(E.mastery(st, "Circles") < 0.3);
  assert(E.mastery(st, "Area and volume") > 0.7);
});

test("adaptive practice raises difficulty for a strong student", () => {
  const st = strong();
  const used = new Set();
  const diffs = [];
  for (let i = 0; i < 20; i++) {
    const q = E.nextPractice(st, Q, { domain: "ALL" }, used, rng(100 + i));
    used.add(q.id); diffs.push(q.diff);
    E.recordAnswer(st, q, true, Date.now());
  }
  const late = diffs.slice(10).reduce((a, b) => a + b, 0) / 10;
  assert(late >= 2.3, diffs.join(","));
  assert(!diffs.slice(3).includes(1), "no medium questions once the student is clearly strong: " + diffs.join(","));
});

test("adaptive practice eases off for a struggling student", () => {
  const st = strong();
  E.setBaseline(st, 600);
  const used = new Set();
  const diffs = [];
  for (let i = 0; i < 20; i++) {
    const q = E.nextPractice(st, Q, { domain: "ALL" }, used, rng(200 + i));
    used.add(q.id); diffs.push(q.diff);
    E.recordAnswer(st, q, false, Date.now());
  }
  const late = diffs.slice(10).reduce((a, b) => a + b, 0) / 10;
  assert(late <= 1.6, diffs.join(","));
});

test("practice filters: Desmos-only and by-hand-only", () => {
  const st = strong();
  for (let i = 0; i < 20; i++) {
    assert(E.nextPractice(st, Q, { calc: "desmos" }, new Set(), rng(i)).desmos);
    assert(!E.nextPractice(st, Q, { calc: "hand" }, new Set(), rng(i)).desmos);
  }
});

test("score estimate: monotonic, bounded, sensible anchors", () => {
  const mk = (n, diff) => Array.from({ length: 44 }, (_, i) => ({ diff, correct: i < n }));
  let prev = 0;
  for (let n = 0; n <= 44; n++) {
    const s = E.estimateScore(mk(n, 2)).score;
    assert(s >= prev && s >= 200 && s <= 800);
    prev = s;
  }
  assert(E.estimateScore(mk(44, 3)).score >= 760);
  assert(E.estimateScore(mk(0, 1)).score <= 350);
  assert(E.estimateScore(mk(22, 2)).score > 600 && E.estimateScore(mk(22, 2)).score < 700);
});

test("a new state has no built-in score: it starts at the no-score level until one is set", () => {
  const st = E.defaultState();
  assert.strictEqual(st.settings.baseline, null);
  assert.strictEqual(E.thetaToScore(st.theta), E.UNKNOWN_START);
  E.setBaseline(st, 680);
  assert.strictEqual(E.thetaToScore(st.theta), 680);
});

test("slow correct answers count as partial mastery and become trouble spots", () => {
  const q = Q.find((q) => q.diff === 3);
  const fast = strong(), slow = strong();
  const rf = E.recordAnswer(fast, q, true, Date.now(), { secs: 60 });
  const rs = E.recordAnswer(slow, q, true, Date.now(), { secs: 400 });
  assert(!rf.slow && rs.slow);
  assert(slow.skills[q.skill].theta < fast.skills[q.skill].theta);
  assert(!E.isTrouble(fast.items[q.id]));
  assert(E.isTrouble(slow.items[q.id]));
  assert.deepStrictEqual(E.troubleIds(slow, Q), [q.id]);
});

test("using the Desmos hint caps credit and marks a trouble spot", () => {
  const q = Q.find((q) => q.desmos);
  const st = strong();
  const r = E.recordAnswer(st, q, true, Date.now(), { secs: 30, hint: true });
  assert.strictEqual(r.credit, 0.5);
  assert(E.isTrouble(st.items[q.id]));
});

test("trouble spots are re-served ahead of mastered questions after a few days", () => {
  const st = strong();
  const old = Date.now() - 5 * 86400000;
  const geo = Q.filter((q) => q.domain === "GEO");
  for (const q of geo) E.recordAnswer(st, q, true, old, { secs: 30 });          // all fast and correct...
  const slowQ = geo[3];
  E.recordAnswer(st, slowQ, true, old, { secs: 500 });                         // ...except one slow one
  const picked = E.nextPractice(st, Q, { domain: "GEO" }, new Set(), rng(3));
  assert.strictEqual(picked.id, slowQ.id);
});

test("timed sets: 11 and 22 questions, scaled blueprint, top-band mix for a top-band student", () => {
  assert.deepStrictEqual(E.scaleBlueprint(11), { ALG: 4, ADV: 4, PSD: 2, GEO: 1 });
  assert.deepStrictEqual(E.scaleBlueprint(22), { ALG: 8, ADV: 8, PSD: 3, GEO: 3 });
  const st = strong();
  assert.strictEqual(E.levelMix(st), "top");
  for (const n of [11, 22]) {
    const set = E.buildModule(st, Q, E.levelMix(st), new Set(), rng(n), null, n);
    assert.strictEqual(set.length, n);
    assert(!set.some((q) => q.diff === 1), "no medium questions for a top-band student");
    assert(set.filter((q) => q.diff === 3).length >= n / 2, "mostly very hard");
  }
  const dset = E.buildModule(st, Q, "top", new Set(), rng(1), null, 11, { filter: (q) => q.desmos });
  assert.strictEqual(dset.length, 11);
  assert(dset.every((q) => q.desmos));
  const alg = E.buildModule(st, Q, "top", new Set(), rng(1), null, 11, { domain: "ALG" });
  assert(alg.length === 11 && alg.every((q) => q.domain === "ALG"));
});

test("PSAT/NMSQT: 160-760 scale, Selection Index, and slightly easier full sections", () => {
  const mean = (qs) => qs.reduce((a, q) => a + q.diff, 0) / qs.length;
  const sections = (kind) => {
    E.setTest(kind);
    const out = [];
    for (let seed = 1; seed <= 10; seed++) out.push(...E.buildModule(strong(), Q, "m1", new Set(), rng(seed)), ...E.buildModule(strong(), Q, "m2hard", new Set(), rng(seed + 50)));
    return out;
  };
  const sat = sections("sat"), psat = sections("psat");
  assert(mean(psat) < mean(sat) - 0.15, `PSAT sections are easier: ${mean(psat).toFixed(2)} vs ${mean(sat).toFixed(2)}`);
  E.setTest("psat");
  assert.strictEqual(E.TEST_NAME, "PSAT/NMSQT");
  assert.strictEqual(E.thetaToScore(5), 760);
  assert.strictEqual(E.thetaToScore(-5), 160);
  const allRight = Array.from({ length: 44 }, () => ({ diff: 3, correct: true }));
  assert.strictEqual(E.estimateScore(allRight).score, 760);
  assert.strictEqual(E.estimateScore(allRight.map((r) => ({ diff: 1, correct: false }))).low, 160);
  assert.strictEqual(E.selectionIndex(760, 760), 228);
  assert.strictEqual(E.selectionIndex(160, 160), 48);
  assert.strictEqual(E.selectionIndex(700, 650), 205);
  // a mid-range student scores the same on both tests (one vertical scale)
  const mid = Array.from({ length: 44 }, (_, i) => ({ diff: 2, correct: i % 2 === 0 }));
  const p = E.estimateScore(mid).score;
  E.setTest("sat");
  assert.strictEqual(E.estimateScore(mid).score, p);
  assert.strictEqual(E.estimateScore(allRight).score, 800);
});

test("Easy level: in PSAT sections, out of SAT sections; SAT-only topics never reach a PSAT student", () => {
  const count = (kind, key) => {
    E.setTest(kind);
    const qs = [];
    for (let seed = 1; seed <= 12; seed++) qs.push(...E.buildModule(strong(), Q, key, new Set(), rng(seed)));
    return qs;
  };
  const psat = [...count("psat", "m1"), ...count("psat", "m2std")], sat = [...count("sat", "m1"), ...count("sat", "m2hard")];
  assert(psat.filter((q) => q.diff === 0).length / psat.length > 0.3, "PSAT sections lean on Easy questions");
  assert.strictEqual(sat.filter((q) => q.diff === 0).length, 0, "SAT sections keep their harder mix");
  assert.strictEqual(psat.filter((q) => q.satOnly).length, 0, "no circles, radians, or other SAT-only topics on the PSAT");
  assert(sat.some((q) => q.satOnly), "SAT sections still include them");
  // adaptive practice for a beginning student reaches the Easy level, and a strong student's doesn't
  E.setTest("psat");
  const low = E.defaultState(); E.setBaseline(low, 450);
  const lowSet = E.buildModule(low, Q, "adaptive", new Set(), rng(3), null, 11, { adaptive: true });
  assert(lowSet.filter((q) => q.diff === 0).length >= 4, "a 450 student gets mostly Easy questions: " + lowSet.map((q) => q.diff));
  assert(!lowSet.some((q) => q.satOnly));
  E.setTest("sat");
  const topSet = E.buildModule(strong(), Q, "adaptive", new Set(), rng(3), null, 11, { adaptive: true });
  assert(!topSet.some((q) => q.diff === 0), "a top-band student doesn't get Easy questions");
  assert.strictEqual(E.DIFF_NAME[0], "Easy");
  // Focus Sets for a PSAT student never pick an SAT-only skill
  E.setTest("psat");
  const st = strong();
  for (const q of Q.filter((q) => q.skill === "Circles").slice(0, 5)) E.recordAnswer(st, q, false, Date.now(), { secs: 60 });
  for (const q of Q.filter((q) => q.skill !== "Circles").slice(0, 30)) E.recordAnswer(st, q, true, Date.now(), { secs: 40 });
  assert(!E.focusSkills(st, Q, 3).some((f) => f.skill === "Circles"), "Circles isn't a PSAT focus skill");
  E.setTest("sat");
  assert(E.focusSkills(st, Q, 3).some((f) => f.skill === "Circles"), "but it is for the SAT");
});

test("modules are about 25% student-produced response, like the real test", () => {
  for (let seed = 1; seed <= 20; seed++) {
    const st = strong();
    for (const key of ["m1", "m2hard", "m2std", "top"]) {
      const m = E.buildModule(st, Q, key, new Set(), rng(seed), null, 22);
      const spr = m.filter((q) => q.type === "spr").length;
      assert(spr >= 5 && spr <= 6, `${key} seed ${seed}: ${spr} SPR`);
    }
    const half = E.buildModule(st, Q, "top", new Set(), rng(seed), null, 11).filter((q) => q.type === "spr").length;
    assert(half >= 2 && half <= 3, `11-question set: ${half} SPR`);
  }
});

test("adaptive timed sets: difficulty follows the student's level in each domain", () => {
  const avg = (qs) => qs.reduce((a, q) => a + q.diff, 0) / qs.length;
  // A top-band student: no Medium questions, mostly Very hard.
  const top = strong();
  for (const n of [11, 22]) {
    const set = E.buildModule(top, Q, "adaptive", new Set(), rng(n), null, n, { adaptive: true });
    assert.strictEqual(set.length, n);
    assert(!set.some((q) => q.diff === 1), "no Medium for a top-band student");
    assert(set.filter((q) => q.diff === 3).length >= n / 2, "mostly Very hard");
  }
  // Strong in Algebra, weak in Geometry: Algebra questions come out harder than Geometry ones.
  const st = strong();
  E.setBaseline(st, 650);
  for (const sk of window.SAT_SKILLS.ALG) st.skills[sk] = { theta: 2.8, n: 10, correct: 9 };
  for (const sk of window.SAT_SKILLS.GEO) st.skills[sk] = { theta: 0.8, n: 10, correct: 4 };
  assert(E.domainTheta(st, Q, "ALG") > E.domainTheta(st, Q, "GEO") + 1.2);
  let algD = 0, geoD = 0;
  for (let seed = 1; seed <= 10; seed++) {
    algD += avg(E.buildModule(st, Q, "adaptive", new Set(), rng(seed), null, 11, { adaptive: true, domain: "ALG" }));
    geoD += avg(E.buildModule(st, Q, "adaptive", new Set(), rng(seed), null, 11, { adaptive: true, domain: "GEO" }));
  }
  assert(algD / 10 > geoD / 10 + 0.5, `Algebra ${algD / 10} vs Geometry ${geoD / 10}`);
  // The challenge setting raises difficulty.
  const lvl = strong(); E.setBaseline(lvl, 620); lvl.settings.challenge = "level";
  const max = strong(); E.setBaseline(max, 620); max.settings.challenge = "max";
  let a = 0, b = 0;
  for (let seed = 1; seed <= 10; seed++) {
    a += avg(E.buildModule(lvl, Q, "adaptive", new Set(), rng(seed), null, 22, { adaptive: true }));
    b += avg(E.buildModule(max, Q, "adaptive", new Set(), rng(seed), null, 22, { adaptive: true }));
  }
  assert(b > a + 0.2, `maximum challenge ${b / 10} vs at-level ${a / 10}`);
});

test("harder full sections: harder Module 1, and Module 2 routes one level up", () => {
  const st = strong();
  const avg = (qs) => qs.reduce((x, q) => x + q.diff, 0) / qs.length;
  let std = 0, hard = 0;
  for (let seed = 1; seed <= 10; seed++) {
    std += avg(E.buildModule(st, Q, "m1", new Set(), rng(seed)));
    hard += avg(E.buildModule(st, Q, "m1hard", new Set(), rng(seed)));
  }
  assert(hard > std + 0.25, `harder Module 1 ${hard / 10} vs ${std / 10}`);
  const mk = (n) => Array.from({ length: 22 }, (_, i) => ({ correct: i < n }));
  assert.strictEqual(E.route(mk(14), true), "top");
  assert.strictEqual(E.route(mk(13), true), "m2hard");
  assert.strictEqual(E.route(mk(14)), "m2hard");
});

test("modules follow the official Question Bank's mix of skills within each domain", () => {
  const st = strong();
  const c = {}, d = {};
  for (let seed = 1; seed <= 150; seed++) for (const q of E.buildModule(st, Q, "m1", new Set(), rng(seed))) { c[q.skill] = (c[q.skill] || 0) + 1; d[q.domain] = (d[q.domain] || 0) + 1; }
  const dom = Object.fromEntries(Q.map((q) => [q.skill, q.domain]));
  // Linear functions is the most common Algebra skill officially (28%); every skill shows up.
  for (const sk of Object.keys(dom)) assert(c[sk] > 0, "skill never served: " + sk);
  assert(c["Linear functions"] / d.ALG > 0.2, "Linear functions share " + c["Linear functions"] / d.ALG);
  assert(c["Nonlinear functions"] / d.ADV > 0.35, "Nonlinear functions share " + c["Nonlinear functions"] / d.ADV);
  assert(c["Circles"] / d.GEO < 0.3, "Circles no longer over-represented: " + c["Circles"] / d.GEO);
});

test("focus sets: need a track record, then target the weakest skills, trouble spots first", () => {
  const st = strong();
  assert.strictEqual(E.focusSkills(st, Q), null, "no focus before any answers");
  const now = Date.now() - 5 * 86400000;
  // 30 answers, 6 in each of 5 skills: Circles and Percentages mostly wrong, the rest right.
  const weak = new Set(["Circles", "Percentages"]);
  const missed = [];
  for (const sk of ["Circles", "Percentages", "Linear functions", "Area and volume", "Equivalent expressions"]) {
    Q.filter((q) => q.skill === sk).slice(0, 6).forEach((q, j) => {
      const ok = !weak.has(sk) || j === 0;
      E.recordAnswer(st, q, ok, now, { secs: 60 });
      if (!ok) missed.push(q.id);
    });
  }
  const f = E.focusSkills(st, Q, 3);
  assert(f && f.length >= 2, "focus available after 30 answers");
  assert(weak.has(f[0].skill) && weak.has(f[1].skill), "weakest skills first: " + f.map((x) => x.skill));
  const set = E.buildFocus(st, Q, f.map((x) => x.skill), 11, new Set(), rng(3));
  assert.strictEqual(set.length, 11);
  assert(set.every((q) => f.some((x) => x.skill === q.skill)), "only focus skills");
  assert(set.filter((q) => missed.includes(q.id)).length >= 3, "missed questions come back in the focus set");
  const des = E.buildFocus(st, Q, f.map((x) => x.skill), 11, new Set(), rng(3), null, { filter: (q) => q.desmos });
  assert(des.length > 0 && des.every((q) => q.desmos), "Desmos-only focus set");
});

// Simulate a student whose true ability is `theta` answering placement questions (Rasch model).
function runPlacement(theta, seed, n, questions, Eng) {
  const r = rng(seed);
  const st = Eng.defaultState();
  Eng.setBaseline(st, null);
  const used = new Set(), resp = [], doms = [];
  for (let i = 0; i < n; i++) {
    const q = Eng.nextPractice(st, questions, { placement: true, domain: "ALL", calc: "mix" }, used, r, Date.now());
    used.add(q.id);
    const correct = r() < 1 / (1 + Math.exp(-(theta - Eng.B[q.diff])));
    Eng.recordAnswer(st, q, correct, Date.now(), { secs: 60 });
    resp.push({ diff: q.diff, correct }); doms.push(q.domain);
  }
  const est = Eng.applyPlacement(st, resp);
  return { st, est, doms, diffs: resp.map((x) => x.diff) };
}

test("no official score yet: starts at 600 and keeps the baseline empty", () => {
  const st = E.defaultState();
  E.setBaseline(st, null);
  assert.strictEqual(st.settings.baseline, null);
  assert.strictEqual(E.thetaToScore(st.theta), E.UNKNOWN_START);
  assert.strictEqual(E.levelMix(st), "m1", "a new student gets the mixed-difficulty set, not the top band");
});

test("placement check: covers every domain, adapts difficulty, and separates strong from average students", () => {
  const strong = [], average = [];
  for (let seed = 1; seed <= 30; seed++) {
    const s = runPlacement(2.4, seed, 12, Q, E), a = runPlacement(0.9, seed, 12, Q, E);
    for (const d of ["ALG", "ADV", "PSD", "GEO"]) assert(s.doms.includes(d) && a.doms.includes(d), `seed ${seed}: every domain`);
    assert.strictEqual(new Set(s.doms).size, 4);
    assert(s.st.settings.placement && s.st.settings.placement.low <= s.est.score && s.est.score <= s.st.settings.placement.high);
    assert.strictEqual(s.st.theta, s.est.theta, "the placement estimate becomes the starting level");
    strong.push(s.est.score); average.push(a.est.score);
    const hardShare = (r) => r.diffs.filter((d) => d === 3).length;
    assert(hardShare(s) >= hardShare(a), `seed ${seed}: the stronger student sees at least as many very hard questions`);
  }
  const mean = (a) => a.reduce((x, y) => x + y, 0) / a.length;
  assert(mean(strong) >= 690 && mean(strong) <= 800, "strong student (~750) averages " + mean(strong));
  assert(mean(average) >= 520 && mean(average) <= 660, "average student (~590) averages " + mean(average));
  assert(mean(strong) - mean(average) >= 80);
});

test("the Medium tier can carry a new student's first timed sets", () => {
  const st = strong();
  E.setBaseline(st, null);
  const m = E.buildModule(st, Q, E.levelMix(st), new Set(), rng(9), null, 22);
  assert.strictEqual(m.length, 22);
  assert(m.filter((q) => q.diff === 1).length >= 5, "a 600-level set includes Medium questions");
});

test("Reading & Writing bank supports a full two-module section without repeats", () => {
  delete require.cache[require.resolve("../app/js/engine.js")];
  const R = require("../app/js/engine.js");
  window.SAT_BANK_LAZY = true;
  require("../app/js/rw_questions.js");
  const RQ = window.SAT_BANKS.rw.questions;
  assert.strictEqual(window.SAT_QUESTIONS, Q, "loading the R&W bank lazily leaves the math globals alone");
  R.configure({ pace: 71, speedPace: 60, target: { 0: 35, 1: 45, 2: 65, 3: 85 }, blueprint: { CRAFT: 7, INFO: 7, SEC: 7, EXPR: 6 },
    moduleLen: 27, moduleSec: 1920, sprShare: null, order: "domain", ungrouped: ["SEC"], routeThreshold: 17 });
  for (let seed = 1; seed <= 10; seed++) {
    for (const second of ["m2hard", "m2std"]) {
      const st = R.defaultState(), used = new Set();
      const m1 = R.buildModule(st, RQ, "m1", used, rng(seed)), m2 = R.buildModule(st, RQ, second, used, rng(seed + 100));
      assert.strictEqual(m1.length + m2.length, 54);
      assert.strictEqual(used.size, 54);
      for (const m of [m1, m2]) {
        const c = {};
        for (const q of m) c[q.domain] = (c[q.domain] || 0) + 1;
        assert.deepStrictEqual(c, { CRAFT: 7, INFO: 7, SEC: 7, EXPR: 6 }, `seed ${seed} ${second}: ${JSON.stringify(c)}`);
      }
    }
  }
  assert.strictEqual(R.route(Array.from({ length: 27 }, (_, i) => ({ correct: i < 17 }))), "m2hard");
  assert.strictEqual(R.route(Array.from({ length: 27 }, (_, i) => ({ correct: i < 16 }))), "m2std");
  const r = runPlacement(1.5, 3, 14, RQ, R);
  assert.deepStrictEqual(new Set(r.doms), new Set(["CRAFT", "INFO", "SEC", "EXPR"]));
});

console.log(`\n${passed} tests passed`);
