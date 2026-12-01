// Simulated students: months of daily practice through the real engine.
// Each simulated student has a true ability per skill (on the engine's scale, score = 500 + 100 * ability),
// one or two weak skills, and improves a little with every question practiced in a skill. Answers are
// drawn from the same logistic model the engine assumes. The check is that, over months of use,
//   * the app's estimate tracks the student's true level,
//   * every set is built at full length with no repeats inside a set,
//   * Focus Sets find the weak skills early and move on once those improve,
//   * questions stay fresh (how long until the student has seen everything at her level), and
//   * the saved history stays small enough for browser storage.
// Usage: node tools/sim_students.js [math|rw] [--psat] [--days=180] [--runs=5] [--seed=1234] [--verbose]
const assert = require("assert");
global.window = {};
const SUBJ = process.argv.includes("rw") ? "rw" : "math";
const DAYS = +((process.argv.find((a) => a.startsWith("--days=")) || "=180").split("=")[1]);
const VERBOSE = process.argv.includes("--verbose");
const PSAT = process.argv.includes("--psat");   // students preparing for the PSAT/NMSQT
const RUNS = +((process.argv.find((a) => a.startsWith("--runs=")) || "=5").split("=")[1]);
const SEED = +((process.argv.find((a) => a.startsWith("--seed=")) || "=1234").split("=")[1]);
require(SUBJ === "rw" ? "../app/js/rw_questions.js" : "../app/js/questions.js");
const E = require("../app/js/engine.js");
const Q = window.SAT_QUESTIONS;
if (SUBJ === "rw") E.configure({ pace: 71, speedPace: 60, target: { 0: 40, 1: 45, 2: 65, 3: 85 }, blueprint: { CRAFT: 7, INFO: 7, SEC: 7, EXPR: 6 },
  moduleLen: 27, moduleSec: 32 * 60, sprShare: null, order: "domain", ungrouped: ["SEC"], routeThreshold: 17 });
if (PSAT) E.setTest("psat");
const B = E.B;   // the engine's own difficulty scale (includes Easy)
const DAY = 86400000;
const sig = (x) => 1 / (1 + Math.exp(-x));
function rng(seed) { return () => ((seed = (seed * 1664525 + 1013904223) % 4294967296) / 4294967296); }
const SKILLS = [...new Set(Q.map((q) => q.skill))];
const MODULE_LEN = SUBJ === "rw" ? 27 : 22;

// The true score: each domain weighted by its share of the test, skills equally within a domain
// (the same weighting the app uses for its estimate).
const BP = SUBJ === "rw" ? { CRAFT: 7, INFO: 7, SEC: 7, EXPR: 6 } : { ALG: 8, ADV: 8, PSD: 3, GEO: 3 };
const DOM_SKILLS = Object.fromEntries(Object.keys(BP).map((d) => [d, [...new Set(Q.filter((q) => q.domain === d).map((q) => q.skill))]]));
const trueLevel = (truth) => Object.entries(BP).reduce((a, [d, w]) =>
  a + (w / Object.values(BP).reduce((x, y) => x + y, 0)) * DOM_SKILLS[d].reduce((s, sk) => s + truth[sk], 0) / DOM_SKILLS[d].length, 0);

function simulate(name, trueScore, weak, official, seed) {
  const r = rng(seed);
  const truth = {};
  for (const sk of SKILLS) truth[sk] = (trueScore - 500) / 100 + (weak.includes(sk) ? -1.0 : 0.15 * (r() - 0.5));
  // ability gained per question practiced: targeted practice on a weak skill pays off faster
  const gainOf = (sk) => (weak.includes(sk) ? 0.006 : 0.002);
  const st = E.defaultState();
  E.setBaseline(st, official);
  let now = Date.UTC(2026, 0, 5);
  const log = { short: 0, dupes: 0, sets: 0, answers: 0, focusFirst: null, focusChanges: 0, focusHistory: [], focusDays: [], estimates: [] };
  let lastFocus = "";
  const sessions = [];
  let truthMid = truth;

  function answer(q) {
    const p = sig(truth[q.skill] - B[q.diff]);
    const correct = r() < p;
    E.recordAnswer(st, q, correct, now, { secs: Math.round(0.8 * E.TARGET_SEC[q.diff]), calc: false, hint: false });   // answered within the target time
    truth[q.skill] = Math.min(truth[q.skill] + gainOf(q.skill), 3.2);
    log.answers++;
    return { id: q.id, resp: "x", correct, secs: Math.round(0.8 * E.TARGET_SEC[q.diff]) };
  }
  function runSet(qs, n) {
    log.sets++;
    if (qs.length < n) log.short++;
    if (new Set(qs.map((q) => q.id)).size !== qs.length) log.dupes++;
    if (PSAT && qs.some((q) => q.satOnly)) log.satOnly = (log.satOnly || 0) + 1;
    const items = qs.map(answer);
    sessions.push({ id: "s" + sessions.length, kind: "set", title: "Set", date: now, modules: [{ label: "Set", items }] });
  }

  for (let day = 0; day < DAYS; day++) {
    now += DAY;
    if (day === DAYS - 60) truthMid = Object.assign({}, truth);
    if (day % 30 === 29) {
      const trueNow = 500 + 100 * trueLevel(truth);
      // the level the app shows: each domain weighted by its share of the test
      log.estimates.push({ day: day + 1, est: Math.round(500 + 100 * E.overallTheta(st, Q)), truth: Math.round(trueNow) });
    }
    if (r() > 0.65) continue;                          // practices about 4-5 days a week
    const roll = r();
    const f = E.focusSkills(st, Q, 3);
    if (f) {
      const key = f.map((x) => x.skill).sort().join("|");
      if (!log.focusFirst) log.focusFirst = f.map((x) => x.skill);
      log.focusDays.push([day, f.map((x) => x.skill)]);
      if (key !== lastFocus) { if (lastFocus) log.focusChanges++; log.focusHistory.push([day, f.map((x) => x.skill)]); lastFocus = key; }
    }
    if (roll < 0.08) {                                 // a full section now and then
      const used = new Set();
      const m1 = E.buildModule(st, Q, "m1", used, r, now);
      if (m1.length < MODULE_LEN) log.short++;
      const a1 = m1.map(answer);
      const m2 = E.buildModule(st, Q, E.route(a1, false), used, r, now);
      if (m2.length < MODULE_LEN) log.short++;
      const a2 = m2.map(answer);
      log.sets += 2;
      sessions.push({ id: "s" + sessions.length, kind: "full", title: "Full", date: now, modules: [{ label: "Module 1", items: a1 }, { label: "Module 2", items: a2 }] });
    } else if (roll < 0.35 && f) {                    // Focus Set
      runSet(E.buildFocus(st, Q, f.map((x) => x.skill), 11, new Set(), r, now), 11);
    } else {                                           // the everyday 11-question set
      runSet(E.buildModule(st, Q, "adaptive", new Set(), r, now, 11, { adaptive: true }), 11);
    }
  }
  // freshness: how much of the bank near her level she has never seen
  const seen = new Set(Object.keys(st.items));
  const unseen = {};
  for (const d of [1, 2, 3]) {
    const all = Q.filter((q) => q.diff === d);
    unseen[d] = `${all.filter((q) => !seen.has(q.id)).length}/${all.length}`;
  }
  // storage: what the app would keep (latest 150 sessions question by question)
  const kept = sessions.slice(-150);
  const bytes = JSON.stringify(Object.assign({}, st, { sessions: kept })).length;
  return { name, st, log, unseen, bytes, nSessions: sessions.length, truth, truthMid };
}

// skills the student can actually practice (PSAT practice leaves out SAT-only topics such as circles)
const domSkills = (d) => [...new Set(Q.filter((q) => q.domain === d && !(PSAT && q.satOnly)).map((q) => q.skill))].filter((sk) => !(PSAT && Q.filter((q) => q.skill === sk).every((q) => q.satOnly)));
const PROFILES = SUBJ === "math" ? [
  ["750 student, weak in geometry", 750, [domSkills("GEO")[0]], 750],
  ["650 student, weak in two areas", 650, [domSkills("ADV")[0], domSkills("PSD")[0]], 650],
  ["550 student, no score yet", 550, [domSkills("ALG")[1]], null],
] : [
  ["690 student, weak in transitions", 690, ["Transitions"], 690],
  ["600 student, weak in two areas", 600, ["Words in Context", "Boundaries"], 600],
  ["520 student, no score yet", 520, ["Inferences"], null],
];

console.log(`Simulated ${PSAT ? "PSAT/NMSQT " : ""}${SUBJ === "math" ? "Math" : "Reading & Writing"} students, ${DAYS} days of practice, ${RUNS} runs each\n`);
let failures = 0;
const check = (ok, msg) => { if (!ok) { failures++; console.log("  FAIL " + msg); } };
// Focus Sets are judged across all runs: chance alone can hide a weak skill in one run.
const focus = { weak: 0, found: 0, early: [], caughtUp: 0, movedOn: 0 };
const errs = [];
for (let run = 0; run < RUNS; run++) {
  for (const [i, [name, score, weak, official]] of PROFILES.entries()) {
    const out = simulate(name, score, weak, official, SEED + 101 * run + i);
    const { log } = out;
    const share = (w, a, b) => { const ds = log.focusDays.filter(([d]) => d >= a && d < b); return ds.length ? ds.filter(([, f]) => f.includes(w)).length / ds.length : 0; };
    const show = run === 0 || VERBOSE;
    if (show) {
      console.log(`${name} (run ${run + 1}): ${out.nSessions} sessions, ${log.answers} answers`);
      console.log(`  estimate vs truth by month: ${log.estimates.map((e) => `${e.est}/${e.truth}`).join("  ")}`);
      for (const w of weak) console.log(`  weak skill "${w}" in the Focus Set: ${Math.round(100 * share(w, 14, 70))}% of practice days in weeks 3-10, ${Math.round(100 * share(w, DAYS - 60, DAYS))}% in the last two months; true level ${Math.round(500 + 100 * out.truth[w])} at the end`);
      if (VERBOSE) for (const [d, f] of log.focusHistory) console.log(`    day ${d}: ${f.join(", ")}`);
      console.log(`  never seen at the end (Medium, Hard, Very hard): ${out.unseen[1]}, ${out.unseen[2]}, ${out.unseen[3]}`);
      console.log(`  saved history: ${Math.round(out.bytes / 1024)} KB\n`);
    }
    check(log.short === 0, `${name}: ${log.short} sets came out short`);
    check(log.dupes === 0, `${name}: ${log.dupes} sets repeated a question`);
    check(!log.satOnly, `${name}: ${log.satOnly} PSAT sets included an SAT-only topic`);
    for (const e of log.estimates.slice(2)) errs.push(Math.abs(e.est - e.truth));
    for (const e of log.estimates.slice(2)) check(Math.abs(e.est - e.truth) <= 100, `${name}, month ${e.day / 30}: estimate ${e.est} is far from true level ${e.truth}`);
    check(out.bytes < 1.2e6, "saved history too large");
    const avgMid = SKILLS.reduce((a, sk) => a + out.truthMid[sk], 0) / SKILLS.length;
    for (const w of weak) {
      focus.weak++;
      focus.early.push(share(w, 14, 70));
      // found within four months: in the Focus Set on most practice days of some 30-day stretch
      if ([...Array(91).keys()].some((d0) => share(w, d0 + 14, d0 + 44) >= 0.5)) focus.found++;
      // once a weak skill has caught up with the rest (two months before the end), the Focus Set should spend less time on it
      if (out.truthMid[w] >= avgMid - 0.1) { focus.caughtUp++; if (share(w, DAYS - 60, DAYS) < share(w, 14, 70)) focus.movedOn++; }
    }
  }
}
errs.sort((a, b) => a - b);
console.log(`Estimate error from month 3 on: median ${errs[errs.length >> 1]} points, 90th percentile ${errs[Math.floor(errs.length * 0.9)]}, worst ${errs[errs.length - 1]}`);
check(errs[Math.floor(errs.length * 0.9)] <= 45, "the estimate is often far from the true level");
check(errs[errs.length >> 1] <= 20, "the typical estimate error is too large");
const earlyAvg = focus.early.reduce((a, b) => a + b, 0) / focus.early.length;
console.log(`Across ${RUNS} runs: weak skills found by the Focus Set within four months ${focus.found}/${focus.weak}; ` +
  `average share of early Focus Sets ${Math.round(100 * earlyAvg)}%; moved on after catching up ${focus.movedOn}/${focus.caughtUp}`);
check(focus.found / focus.weak >= 0.85, "too many weak skills missed by the Focus Set");
check(earlyAvg >= 0.6, "weak skills are in too few of the early Focus Sets");
check(focus.movedOn >= 0.8 * focus.caughtUp, "Focus Sets don't move on once a weak skill catches up");
assert.strictEqual(failures, 0, `${failures} simulation checks failed`);
console.log("Simulation checks passed");
