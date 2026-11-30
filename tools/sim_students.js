// Simulated students: months of daily practice through the real engine.
// Each simulated student has a true ability per skill (on the engine's scale, score = 500 + 100 * ability),
// one or two weak skills, and improves a little with every question practiced in a skill. Answers are
// drawn from the same logistic model the engine assumes. The check is that, over months of use,
//   * the app's estimate tracks the student's true level,
//   * every set is built at full length with no repeats inside a set,
//   * Focus Sets start on the weak skills and move on once those improve,
//   * questions stay fresh (how long until the student has seen everything at her level), and
//   * the saved history stays small enough for browser storage.
// Usage: node tools/sim_students.js [math|rw] [--days=180] [--verbose]
const assert = require("assert");
global.window = {};
const SUBJ = process.argv.includes("rw") ? "rw" : "math";
const DAYS = +((process.argv.find((a) => a.startsWith("--days=")) || "=180").split("=")[1]);
const VERBOSE = process.argv.includes("--verbose");
require(SUBJ === "rw" ? "../app/js/rw_questions.js" : "../app/js/questions.js");
const E = require("../app/js/engine.js");
const Q = window.SAT_QUESTIONS;
if (SUBJ === "rw") E.configure({ pace: 71, speedPace: 60, target: { 1: 45, 2: 65, 3: 85 }, blueprint: { CRAFT: 7, INFO: 7, SEC: 7, EXPR: 6 },
  moduleLen: 27, moduleSec: 32 * 60, baseline: 700, sprShare: null, order: "domain", ungrouped: ["SEC"], routeThreshold: 17 });
const B = { 1: 0.5, 2: 1.5, 3: 2.3 };
const DAY = 86400000;
const sig = (x) => 1 / (1 + Math.exp(-x));
function rng(seed) { return () => ((seed = (seed * 1664525 + 1013904223) % 4294967296) / 4294967296); }
const SKILLS = [...new Set(Q.map((q) => q.skill))];
const MODULE_LEN = SUBJ === "rw" ? 27 : 22;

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
    E.recordAnswer(st, q, correct, now, { secs: 50, calc: false, hint: false });
    truth[q.skill] = Math.min(truth[q.skill] + gainOf(q.skill), 3.2);
    log.answers++;
    return { id: q.id, resp: "x", correct, secs: 50 };
  }
  function runSet(qs, n) {
    log.sets++;
    if (qs.length < n) log.short++;
    if (new Set(qs.map((q) => q.id)).size !== qs.length) log.dupes++;
    const items = qs.map(answer);
    sessions.push({ id: "s" + sessions.length, kind: "set", title: "Set", date: now, modules: [{ label: "Set", items }] });
  }

  for (let day = 0; day < DAYS; day++) {
    now += DAY;
    if (day === DAYS - 60) truthMid = Object.assign({}, truth);
    if (day % 30 === 29) {
      const trueNow = 500 + 100 * SKILLS.reduce((a, sk) => a + truth[sk], 0) / SKILLS.length;
      log.estimates.push({ day: day + 1, est: Math.round(500 + 100 * st.theta), truth: Math.round(trueNow) });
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

const domSkills = (d) => [...new Set(Q.filter((q) => q.domain === d).map((q) => q.skill))];
const PROFILES = SUBJ === "math" ? [
  ["740 student, weak in geometry", 740, [domSkills("GEO")[0]], 740],
  ["650 student, weak in two areas", 650, [domSkills("ADV")[0], domSkills("PSD")[0]], 650],
  ["550 student, no score yet", 550, [domSkills("ALG")[1]], null],
] : [
  ["700 student, weak in transitions", 700, ["Transitions"], 700],
  ["600 student, weak in two areas", 600, ["Words in Context", "Boundaries"], 600],
  ["520 student, no score yet", 520, ["Inferences"], null],
];

console.log(`Simulated ${SUBJ === "math" ? "Math" : "Reading & Writing"} students, ${DAYS} days of practice\n`);
let failures = 0;
for (const [i, [name, score, weak, official]] of PROFILES.entries()) {
  const out = simulate(name, score, weak, official, 1234 + i);
  const { log } = out;
  console.log(`${name}: ${out.nSessions} sessions, ${log.answers} answers`);
  console.log(`  estimate vs truth by month: ${log.estimates.map((e) => `${e.est}/${e.truth}`).join("  ")}`);
  const share = (w, a, b) => { const ds = log.focusDays.filter(([d]) => d >= a && d < b); return ds.length ? ds.filter(([, f]) => f.includes(w)).length / ds.length : 0; };
  for (const w of weak) console.log(`  weak skill "${w}" in the Focus Set: ${Math.round(100 * share(w, 14, 70))}% of practice days in weeks 3-10, ${Math.round(100 * share(w, DAYS - 60, DAYS))}% in the last two months; true level ${Math.round(500 + 100 * out.truth[w])} at the end`);
  if (VERBOSE) for (const [d, f] of log.focusHistory) console.log(`    day ${d}: ${f.join(", ")}`);
  console.log(`  never seen at the end (Medium, Hard, Very hard): ${out.unseen[1]}, ${out.unseen[2]}, ${out.unseen[3]}`);
  console.log(`  saved history: ${Math.round(out.bytes / 1024)} KB`);
  const check = (ok, msg) => { if (!ok) { failures++; console.log("  FAIL " + msg); } };
  check(log.short === 0, `${log.short} sets came out short`);
  check(log.dupes === 0, `${log.dupes} sets repeated a question`);
  for (const e of log.estimates.slice(2)) check(Math.abs(e.est - e.truth) <= 70, `month ${e.day / 30}: estimate ${e.est} is far from true level ${e.truth}`);
  const avgMid = SKILLS.reduce((a, sk) => a + out.truthMid[sk], 0) / SKILLS.length;
  for (const w of weak) {
    check(share(w, 14, 70) >= 0.25, `weak skill ${w} is rarely in the early Focus Sets`);
    // once a weak skill has caught up with the rest (two months before the end), the Focus Set should spend less time on it
    if (out.truthMid[w] >= avgMid - 0.1) check(share(w, DAYS - 60, DAYS) < share(w, 14, 70), `Focus Sets don't move on from ${w} after it caught up`);
  }
  check(out.bytes < 1.2e6, "saved history too large");
  console.log("");
}
assert.strictEqual(failures, 0, `${failures} simulation checks failed`);
console.log("Simulation checks passed");
