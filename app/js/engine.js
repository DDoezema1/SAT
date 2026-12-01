/* Core logic: answer grading, the student model, adaptive question selection, and
 * score estimation. No DOM access here, so it can be unit-tested in Node. */
(function (root) {
  "use strict";

  // Item difficulty on a logit scale. The scale is anchored so that a student whose
  // ability theta equals b has a 50% chance on that item, and the SAT-like score is
  // roughly 500 + 100*theta. Medium is about a 550 item, hard 650, very hard 730.
  // Easy (0) matches College Board's Easy label, Medium (1) its Medium; Hard (2) and Very hard (3)
  // split its Hard band. Easy questions serve the PSAT/NMSQT and students still building up.
  const B = { 0: -0.4, 1: 0.5, 2: 1.5, 3: 2.3 };
  const DIFF_NAME = { 0: "Easy", 1: "Medium", 2: "Hard", 3: "Very hard" };
  const LEVELS = [0, 1, 2, 3];
  let PACE_SEC = 95;              // 35 min / 22 questions, about the real pace
  let SPEED_PACE_SEC = 80;        // training pace: builds a time buffer for the hardest questions
  // Time a strong student should need per question, by difficulty. Correct answers that
  // take more than SLOW_FACTOR times this count as "slow" (only partly mastered).
  const TARGET_SEC = { 0: 45, 1: 60, 2: 90, 3: 120 };
  const SLOW_FACTOR = 1.3;
  let DEFAULT_BASELINE = null;    // a new state has no official score; each student's own score is set when she's added
  let MODULE_SEC = 35 * 60;
  let MODULE_LEN = 22;
  // Per 22-question module. College Board: Algebra 13-15, Advanced Math 13-15, PSDA 5-7,
  // Geometry & Trig 5-7 of the 40 scored questions (+4 unscored pretest) -> 16/16/6/6 per test.
  const BLUEPRINT = { ALG: 8, ADV: 8, PSD: 3, GEO: 3 };
  let SPR_SHARE = 0.25;           // College Board: ~75% multiple choice, ~25% student-produced response
  // How questions are ordered within a module. Math: easiest to hardest. Reading & Writing:
  // by domain (in blueprint order), similar skills grouped, easiest to hardest within each.
  let ORDER = "difficulty";
  let SKILL_ORDER = [];
  let UNGROUPED_DOMAINS = [];     // domains sorted purely by difficulty regardless of skill
  const DIFF_MIX = {
    m1: { 1: 6, 2: 10, 3: 6 },
    m2hard: { 1: 2, 2: 9, 3: 11 },
    m2std: { 1: 9, 2: 10, 3: 3 },
    top: { 1: 0, 2: 8, 3: 14 },   // for students already near the top of the scale: hard and very hard only
    m1hard: { 1: 2, 2: 10, 3: 10 },   // "harder than the real test" full sections
  };
  // The PSAT/NMSQT has the SAT's format but is a little easier, and its scale stops at 760
  // per section (160-760). Its full sections use these mixes instead.
  const SAT_MIX = { m1: DIFF_MIX.m1, m2hard: DIFF_MIX.m2hard, m2std: DIFF_MIX.m2std };
  // In College Board's Question Bank the PSAT/NMSQT draws on the same questions as the SAT; on the
  // SAT's labels its pool is about 40% Easy, 31% Medium, and 29% Hard. These mixes follow that.
  const PSAT_MIX = { m1: { 0: 8, 1: 7, 2: 5, 3: 2 }, m2hard: { 0: 3, 1: 7, 2: 8, 3: 4 }, m2std: { 0: 12, 1: 7, 2: 3, 3: 0 } };
  const SCALES = { sat: { lo: 200, hi: 800, name: "SAT" }, psat: { lo: 160, hi: 760, name: "PSAT/NMSQT" } };
  let SCALE = SCALES.sat;
  // Share of each skill within its domain in College Board's Question Bank (all 2,095 math
  // questions; the Reading & Writing page replaces this with its own shares). Modules and sets
  // follow these shares, so practice has the real test's mix of question types.
  let SKILL_SHARE = {
    "Linear equations in one variable": 0.178, "Linear functions": 0.28, "Linear equations in two variables": 0.214,
    "Systems of two linear equations in two variables": 0.202, "Linear inequalities in one or two variables": 0.127,
    "Equivalent expressions": 0.209, "Nonlinear equations in one variable and systems of equations in two variables": 0.306, "Nonlinear functions": 0.485,
    "Ratios, rates, proportional relationships, and units": 0.231, "Percentages": 0.2,
    "One-variable data: distributions and measures of center and spread": 0.198, "Two-variable data: models and scatterplots": 0.17,
    "Probability and conditional probability": 0.112, "Inference from sample statistics and margin of error": 0.062,
    "Evaluating statistical claims: observational studies and experiments": 0.026,
    "Area and volume": 0.322, "Lines, angles, and triangles": 0.297, "Right triangles and trigonometry": 0.199, "Circles": 0.183,
  };
  // Focus sets: once a student has this many answers, practice can narrow to her weakest skills.
  const FOCUS_MIN_ANSWERS = 25;
  const FOCUS_DOUBT = 1.2;      // see focusSkills
  // How far above the student's measured level practice aims (logits; 0.1 logit is about 10 points).
  const STRETCH = { level: 0, stretch: 0.2, max: 0.6 };
  let ROUTE_THRESHOLD = 14;       // correct answers in module 1 (of 22) to reach the harder module 2
  // Starting level for a student with no official score yet. The model learns quickly over
  // the first answers (and a Placement Check sets it directly), so this is only a first guess.
  const UNKNOWN_START = 600;
  const DAY = 86400000;

  const sigmoid = (z) => 1 / (1 + Math.exp(-z));

  // ---------------------------------------------------------------- grading
  function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) [a, b] = [b, a % b]; return a; }

  /** Parse "41/3", "-2.5", ".75" into {n, d} (exact rational), or null. */
  function parseRational(str) {
    const s = String(str).trim();
    let m;
    if ((m = s.match(/^(-?)(\d+)\/(\d+)$/))) {
      const n = parseInt(m[2], 10) * (m[1] ? -1 : 1), d = parseInt(m[3], 10);
      if (d === 0) return null;
      const g = gcd(n, d) || 1;
      return { n: n / g, d: d / g };
    }
    if ((m = s.match(/^(-?)(\d*)\.?(\d*)$/)) && (m[2] + m[3]).length > 0) {
      const decs = m[3].length;
      const d = Math.pow(10, decs);
      const n = parseInt((m[2] || "0") + m[3], 10) * (m[1] ? -1 : 1);
      const g = gcd(n, d) || 1;
      return { n: n / g, d: d / g };
    }
    return null;
  }

  /** Validate characters/length the way the SAT answer box does. */
  function sprInputAllowed(str) {
    if (!/^-?[0-9./]*$/.test(str)) return false;
    const max = str.startsWith("-") ? 6 : 5;
    if (str.length > max) return false;
    if ((str.match(/\./g) || []).length > 1 || (str.match(/\//g) || []).length > 1) return false;
    if (str.includes(".") && str.includes("/")) return false;
    return true;
  }

  /**
   * SAT rules for student-produced responses: any exact equivalent is correct
   * (fraction or decimal). For a non-terminating value, a decimal is correct if it
   * fills the whole answer box and equals the value either truncated or rounded.
   */
  function gradeSPR(input, answer) {
    const s = String(input || "").trim();
    if (!s || !sprInputAllowed(s)) return false;
    const key = parseRational(answer), v = parseRational(s);
    if (!key || !v) return false;
    if (v.n * key.d === key.n * v.d) return true;
    if (!s.includes(".")) return false;
    const max = s.startsWith("-") ? 6 : 5;
    if (s.length < max) return false;                 // must use all available space
    const decs = s.split(".")[1].length;
    const exact = key.n / key.d;
    const scaled = Math.abs(exact) * Math.pow(10, decs);
    if ((v.n < 0) !== (exact < 0)) return false;
    const entered = Math.round(Math.abs(v.n / v.d) * Math.pow(10, decs));
    return entered === Math.floor(scaled + 1e-9) || entered === Math.round(scaled);
  }

  function isCorrect(q, response) {
    if (response == null || response === "") return false;
    return q.type === "mc" ? response === q.answer : gradeSPR(response, q.answer);
  }

  // ---------------------------------------------------------------- student model
  const scoreToTheta = (score) => (score - 500) / 100;
  const clampScore = (v) => Math.max(SCALE.lo, Math.min(SCALE.hi, Math.round(v / 10) * 10));
  const thetaToScore = (th) => clampScore(500 + 100 * th);

  function defaultState() {
    return {
      version: 1,
      name: "",
      settings: { calc: "always", pin: "", baseline: DEFAULT_BASELINE, challenge: "stretch" },
      theta: scoreToTheta(DEFAULT_BASELINE ?? UNKNOWN_START),   // overall ability on the score scale
      skills: {},           // skill -> {theta, n, correct}
      items: {},            // question id -> {n, correct, last, lastCorrect, lastSlow, lastSecs, lastCalc}
      sessions: [],
      history: [],          // compact stats for sessions too old to keep in full
      disabled: {},         // question id -> true (parent removed it)
      active: null,         // in-progress session snapshot
    };
  }

  function skillRec(state, skill) {
    return state.skills[skill] || (state.skills[skill] = { theta: state.theta, n: 0, correct: 0 });
  }

  /**
   * Set the starting level from an official score (null = no official score yet).
   * Only moves the estimate while there is little data.
   */
  function setBaseline(state, score) {
    state.settings.baseline = score == null ? null : score;
    if ((state.n || 0) < 20) {
      state.theta = scoreToTheta(score == null ? UNKNOWN_START : score);
      for (const sk of Object.values(state.skills)) if (sk.n < 3) sk.theta = state.theta;
    }
  }

  const isSlow = (q, secs) => secs != null && secs > TARGET_SEC[q.diff] * SLOW_FACTOR;

  /**
   * Elo-style update after one answer. Unanswered counts as wrong. A correct answer that
   * took too long earns only partial credit (0.6), and so does one where the Desmos hint
   * was used (0.5): on test day both cost points through lost time.
   * extra = {secs, calc, hint}
   */
  function recordAnswer(state, q, correct, now, extra) {
    extra = extra || {};
    const slow = !!correct && isSlow(q, extra.secs);
    let y = correct ? (slow ? 0.6 : 1) : 0;
    if (extra.hint) y = Math.min(y, 0.5);
    const b = B[q.diff];
    const sk = skillRec(state, q.skill);
    const kSkill = Math.max(0.25, 0.9 / Math.sqrt(1 + sk.n / 4));
    sk.theta += kSkill * (y - sigmoid(sk.theta - b));
    sk.n += 1; sk.correct += correct ? 1 : 0;
    state.n = (state.n || 0) + 1;
    const kGlobal = Math.max(0.15, 0.5 / Math.sqrt(1 + state.n / 6));
    state.theta += kGlobal * (y - sigmoid(state.theta - b));
    const it = state.items[q.id] || (state.items[q.id] = { n: 0, correct: 0, last: 0, lastCorrect: false });
    it.n += 1; it.correct += correct ? 1 : 0; it.last = now || Date.now(); it.lastCorrect = !!correct;
    it.lastSlow = slow; it.lastSecs = extra.secs; it.lastCalc = !!extra.calc; it.lastHint = !!extra.hint;
    return { slow, credit: y };
  }

  /** A question is a trouble spot if the last attempt was wrong, slow, or needed the hint. */
  const isTrouble = (it) => !!it && (!it.lastCorrect || !!it.lastSlow || !!it.lastHint);
  function troubleIds(state, questions) {
    return questions.filter((q) => !state.disabled[q.id] && isTrouble(state.items[q.id])).map((q) => q.id);
  }

  /**
   * Overall level: each domain's level weighted by its share of the test. The running overall
   * estimate (state.theta) counts every answer equally, so it sinks when practice concentrates
   * on weak skills; this keeps the estimate tied to the test's blueprint instead.
   */
  function overallTheta(state, questions, blueprint) {
    const bp = blueprint || BLUEPRINT;
    const doms = Object.keys(bp).filter((d) => questions.some((q) => q.domain === d));
    const tot = doms.reduce((a, d) => a + bp[d], 0);
    return doms.reduce((a, d) => a + (bp[d] / tot) * domainTheta(state, questions, d), 0);
  }

  /** Ability in one domain: the student's skill estimates there, weighted by how much each was practiced. */
  function domainTheta(state, questions, dom) {
    const skills = [...new Set(questions.filter((q) => q.domain === dom).map((q) => q.skill))];
    let w = 0, sum = 0;
    for (const sk of skills) {
      const r = state.skills[sk];
      if (r && r.n) { const k = Math.min(r.n, 10); w += k; sum += k * r.theta; }
    }
    // With little data in the domain, lean on the overall level.
    const prior = 3;
    return (sum + prior * state.theta) / (w + prior);
  }

  /**
   * Difficulty mix aimed at a target ability: most questions near the difficulty the student
   * gets right a bit more than half the time, with some on either side.
   */
  function adaptiveMix(target) {
    const out = {};
    for (const d of LEVELS) out[d] = Math.exp(-((B[d] - target) ** 2) / (2 * 0.7 * 0.7));
    return out;
  }
  const stretchOf = (state) => STRETCH[(state.settings && state.settings.challenge) || "stretch"] ?? STRETCH.stretch;

  /** Difficulty mix for a timed set, based on the current level. */
  function levelMix(state) {
    return state.theta >= 2.0 ? "top" : state.theta >= 1.2 ? "m2hard" : "m1";
  }

  /** Probability of answering a typical Hard question in this skill correctly. */
  function mastery(state, skill) {
    const sk = state.skills[skill];
    return sigmoid((sk ? sk.theta : state.theta) - B[2]);
  }

  // ---------------------------------------------------------------- selection
  function rand(rng) { return rng ? rng() : Math.random(); }

  /** Desirability of serving question q now (higher is better). */
  function priority(state, q, now, rng) {
    const it = state.items[q.id];
    let p = 2.0 * (1 - mastery(state, q.skill));     // weak skills first
    if (!it) p += 3;                                  // brand new
    else if (isTrouble(it) && now - it.last > 2 * DAY) p += it.lastCorrect ? 2.5 : 3;   // missed or slow before: spaced retry
    else if (isTrouble(it)) p -= 1;                   // just seen: wait a bit
    else p -= 3 + Math.min(it.correct, 3);            // answered correctly and quickly: rarely repeat
    if (it) p -= Math.max(0, 1.5 - (now - it.last) / (7 * DAY));     // seen in the past week
    return p + 0.6 * rand(rng);
  }

  function available(state, questions, exclude) {
    // Topics the PSAT/NMSQT doesn't test (circles, radians, and a few others) stay out of PSAT practice.
    const psat = api.TEST === "psat";
    return questions.filter((q) => !state.disabled[q.id] && !exclude.has(q.id) && !(psat && q.satOnly));
  }

  function pickBest(cands, state, now, rng) {
    let best = null, bestP = -Infinity;
    for (const q of cands) {
      const p = priority(state, q, now, rng);
      if (p > bestP) { bestP = p; best = q; }
    }
    return best;
  }

  /**
   * Choose among candidates so the skills in a set follow the official mix: first pick the
   * skill that is furthest below its share (with a little randomness), then the question the
   * student most needs within that skill.
   */
  function pickSkillBalanced(cands, skillCount, state, now, rng) {
    if (!cands.length) return null;
    const skills = [...new Set(cands.map((q) => q.skill))];
    // Sample a skill in proportion to its share, discounted for each time it's already in the set.
    const w = skills.map((sk) => ((SKILL_SHARE[sk] == null ? 0.2 : SKILL_SHARE[sk]) + 0.005) * Math.pow(0.35, skillCount[sk] || 0));
    let r = rand(rng) * w.reduce((a, b) => a + b, 0), best = skills[skills.length - 1];
    for (let i = 0; i < skills.length; i++) { r -= w[i]; if (r <= 0) { best = skills[i]; break; } }
    return pickBest(cands.filter((q) => q.skill === best), state, now, rng);
  }

  /**
   * The skills that need the most work: the lowest chance on a hard question, among skills
   * with at least 3 answers, once the student has FOCUS_MIN_ANSWERS answers in all.
   * Returns null while there isn't enough of a track record yet.
   */
  function focusSkills(state, questions, k) {
    k = k || 3;
    if ((state.n || 0) < FOCUS_MIN_ANSWERS) return null;
    const inBank = new Set(available(state, questions, new Set()).map((q) => q.skill));
    // Rank by how weak each skill might be: a skill with only a few answers gets the benefit of
    // the doubt toward "needs work", so a weak area that rarely comes up in regular sets is found
    // early instead of after months. Once it has enough answers, its estimate speaks for itself.
    const cands = Object.entries(state.skills).filter(([sk, r]) => r.n >= 3 && inBank.has(sk))
      .map(([sk, r]) => [sk, mastery(state, sk), sigmoid(r.theta - B[2] - FOCUS_DOUBT / Math.sqrt(r.n))])
      .sort((a, b) => a[2] - b[2]);
    return cands.length ? cands.slice(0, k).map(([sk, p]) => ({ skill: sk, mastery: p })) : null;
  }

  /**
   * A focus set: n questions spread across the given skills, each at a difficulty just above
   * the student's level in that skill. Within a skill, questions she missed or answered slowly
   * come back first (once a couple of days have passed), then ones she hasn't seen.
   */
  function buildFocus(state, questions, skills, n, used, rng, now, opts) {
    now = now || Date.now();
    opts = opts || {};
    const base = opts.filter ? questions.filter(opts.filter) : questions;
    const picked = [];
    const stretch = stretchOf(state);
    for (let i = 0; picked.length < n && i < n * 3; i++) {
      const sk = skills[i % skills.length];
      const pool = available(state, base, used).filter((q) => q.skill === sk);
      if (!pool.length) continue;
      const r = state.skills[sk];
      const target = (r ? r.theta : state.theta) + stretch;
      let best = null, bestP = -Infinity;
      for (const q of pool) {
        let p = priority(state, q, now, rng) - 1.5 * Math.abs(B[q.diff] - target);
        if (isTrouble(state.items[q.id])) p += 2.5;     // the questions that need the most work come first
        if (p > bestP) { bestP = p; best = q; }
      }
      picked.push(best); used.add(best.id);
    }
    return orderModule(picked, rng);
  }

  /** Split n slots across difficulties in proportion to mix. */
  function allocate(n, mix) {
    const w = LEVELS.map((d) => mix[d] || 0);
    const total = w.reduce((a, b) => a + b, 0);
    const raw = w.map((x) => (n * x) / total);
    const out = raw.map(Math.floor);
    let left = n - out.reduce((a, b) => a + b, 0);
    const order = [0, 1, 2, 3].filter((i) => w[i] > 0).sort((i, j) => (raw[j] - out[j]) - (raw[i] - out[i]));
    for (let i = 0; left > 0; i = (i + 1) % order.length, left--) out[order[i]]++;
    return { 0: out[0], 1: out[1], 2: out[2], 3: out[3] };
  }

  /** Scale the 22-question domain blueprint to n questions (largest-remainder rounding). */
  function scaleBlueprint(n, domains) {
    const doms = domains || Object.keys(BLUEPRINT);
    const tot = doms.reduce((a, d) => a + BLUEPRINT[d], 0);
    const raw = doms.map((d) => (n * BLUEPRINT[d]) / tot);
    const out = raw.map(Math.floor);
    let left = n - out.reduce((a, b) => a + b, 0);
    const order = doms.map((_, i) => i).sort((i, j) => (raw[j] - out[j]) - (raw[i] - out[i]) || i - j);
    for (let i = 0; left > 0; i = (i + 1) % doms.length, left--) out[order[i]]++;
    return Object.fromEntries(doms.map((d, i) => [d, out[i]]));
  }

  /**
   * Assemble a module or timed set: domain blueprint scaled to n questions, a difficulty
   * mix, and within that, the questions the student most needs (weak skills, trouble spots,
   * unseen questions). opts.filter optionally restricts the pool (e.g. Desmos-only).
   */
  function buildModule(state, questions, mixKey, used, rng, now, n, opts) {
    now = now || Date.now();
    n = n || MODULE_LEN;
    opts = opts || {};
    const mix = DIFF_MIX[mixKey];
    // Adaptive sets: each domain's difficulty follows the student's level in that domain,
    // plus the challenge setting, so strong areas get harder questions than weak ones.
    const mixFor = (dom) => (opts.adaptive ? adaptiveMix(domainTheta(state, questions, dom) + stretchOf(state)) : mix);
    const base = opts.filter ? questions.filter(opts.filter) : questions;
    const domains = opts.domain && opts.domain !== "ALL" ? [opts.domain] : null;
    const picked = [];
    const skillCount = {};
    // Student-produced responses: aim for SPR_SHARE of the set, spread across domains.
    let sprLeft = SPR_SHARE == null ? null : Math.round(n * SPR_SHARE);
    let slotsLeft = n;
    // Which formats to try for the next slot. The SPR share is a soft preference (spread
    // evenly across the module) until the end of the module, where it becomes a hard limit.
    const typeOrder = () => {
      if (sprLeft == null) return [null];
      if (sprLeft >= slotsLeft) return ["spr"];
      if (sprLeft <= 0) return ["mc"];
      return rand(rng) < sprLeft / slotsLeft ? ["spr", "mc"] : ["mc", "spr"];
    };
    for (const [dom, count] of Object.entries(scaleBlueprint(n, domains))) {
      const want = allocate(count, mixFor(dom));
      for (const d of [3, 2, 1, 0]) {
        for (let i = 0; i < want[d]; i++) {
          const pool = available(state, base, used).filter((q) => q.domain === dom);
          // Difficulty comes first: try the target difficulty in either allowed format before
          // stepping to the nearest difficulty.
          const order = { 0: [0, 1, 2, 3], 1: [1, 2, 0, 3], 2: [2, 3, 1, 0], 3: [3, 2, 1, 0] }[d];
          const types = typeOrder();
          let q = null;
          for (const dd of order) {
            for (const t of types) {
              q = pickSkillBalanced(pool.filter((x) => x.diff === dd && (t == null || x.type === t)), skillCount, state, now, rng);
              if (q) break;
            }
            if (q) break;
          }
          if (!q) {   // a hard format limit couldn't be met in this domain: relax it
            for (const dd of order) { q = pickBest(pool.filter((x) => x.diff === dd), state, now, rng); if (q) break; }
          }
          if (!q) q = pickBest(available(state, base, used), state, now, rng);
          if (!q) break;
          picked.push(q); used.add(q.id);
          skillCount[q.skill] = (skillCount[q.skill] || 0) + 1;
          slotsLeft--; if (q.type === "spr" && sprLeft != null) sprLeft--;
        }
      }
    }
    return orderModule(picked, rng);
  }

  /** Order a module the way the real test does (see ORDER). Ties are shuffled. */
  function orderModule(qs, rng) {
    const doms = Object.keys(BLUEPRINT);
    const key = (q) => {
      if (ORDER !== "domain") return [q.diff];
      const skill = UNGROUPED_DOMAINS.includes(q.domain) ? 0 : Math.max(0, SKILL_ORDER.indexOf(q.skill));
      return [doms.indexOf(q.domain), skill, q.diff];
    };
    return qs.map((q) => [key(q), rand(rng), q]).sort((a, b) => {
      for (let i = 0; i < a[0].length; i++) if (a[0][i] !== b[0][i]) return a[0][i] - b[0][i];
      return a[1] - b[1];
    }).map((p) => p[2]);
  }

  /** Module 2 version. The harder full section steps every route up one level. */
  function route(module1Responses, harder) {
    const pass = module1Responses.filter((r) => r.correct).length >= ROUTE_THRESHOLD;
    if (harder) return pass ? "top" : "m2hard";
    return pass ? "m2hard" : "m2std";
  }

  /**
   * Adaptive practice: choose the next question one at a time, favoring weak skills at a
   * difficulty slightly above the student's current level in that skill.
   */
  function nextPractice(state, questions, opts, used, rng, now) {
    now = now || Date.now();
    let pool = available(state, questions, used);
    if (opts.domain && opts.domain !== "ALL") pool = pool.filter((q) => q.domain === opts.domain);
    if (opts.calc === "desmos") pool = pool.filter((q) => q.desmos);
    if (opts.calc === "hand") pool = pool.filter((q) => !q.desmos);
    if (opts.onlyIds) pool = pool.filter((q) => opts.onlyIds.includes(q.id));
    if (!pool.length) return null;
    if (opts.placement) return nextPlacement(state, questions, pool, used, rng);

    // Score every candidate: weak skills first (inside priority), difficulty close to
    // slightly above the student's level in that skill, and avoid repeating the skill
    // that was just practiced.
    const ids = [...used];
    const last = ids.length ? questions.find((q) => q.id === ids[ids.length - 1]) : null;
    let best = null, bestP = -Infinity;
    for (const q of pool) {
      const sk = state.skills[q.skill];
      const target = (sk ? sk.theta : state.theta) + 0.2 + stretchOf(state);
      let p = priority(state, q, now, rng) - 1.5 * Math.abs(B[q.diff] - target);
      if (last && last.skill === q.skill) p -= 0.8;
      if (p > bestP) { bestP = p; best = q; }
    }
    return best;
  }

  /**
   * Placement Check: a short adaptive test for a student with no score yet. Domains are
   * covered in blueprint proportion, and each question's difficulty is the one closest to
   * the current ability estimate (the most informative item), so the estimate converges fast.
   */
  function nextPlacement(state, questions, pool, used, rng) {
    const byIdMap = Object.fromEntries(questions.map((q) => [q.id, q]));
    const seen = [...used].map((id) => byIdMap[id]).filter(Boolean);
    const doms = Object.keys(BLUEPRINT).filter((d) => pool.some((q) => q.domain === d));
    const tot = doms.reduce((a, d) => a + BLUEPRINT[d], 0);
    const k = seen.length + 1;
    let dom = doms[0], need = -Infinity;
    for (const d of doms) {
      const n = (k * BLUEPRINT[d]) / tot - seen.filter((q) => q.domain === d).length;
      if (n > need + 1e-9) { need = n; dom = d; }
    }
    const last = seen[seen.length - 1];
    let best = null, bestP = -Infinity;
    for (const q of pool.filter((x) => x.domain === dom)) {
      let p = -2 * Math.abs(B[q.diff] - state.theta) + (state.items[q.id] ? -2 : 0) + 0.5 * rand(rng);
      if (last && last.skill === q.skill) p -= 0.7;
      if (seen.some((s) => s.skill === q.skill)) p -= 0.4;
      if (p > bestP) { bestP = p; best = q; }
    }
    return best;
  }

  /**
   * Apply a finished Placement Check: the ability estimate from its answers becomes the
   * starting level, and skills with almost no data start from it too.
   */
  function applyPlacement(state, responses) {
    const est = estimateScore(responses);
    if (!est) return null;
    state.theta = est.theta;
    for (const sk of Object.values(state.skills)) if (sk.n < 3) sk.theta = est.theta;
    state.settings.placement = { score: est.score, low: est.low, high: est.high, date: Date.now() };
    return est;
  }

  // ---------------------------------------------------------------- scoring
  /**
   * Estimate a section score (200-800 for the SAT, 160-760 for the PSAT/NMSQT) from responses [{diff, correct}] using a
   * one-parameter (Rasch) model with a mild prior, so all-correct or all-wrong still
   * gives a finite estimate. This is an approximation, not an official conversion.
   */
  function estimateScore(responses) {
    if (!responses.length) return null;
    const mu = 1.0, sd = 1.5;
    let th = mu;
    for (let iter = 0; iter < 50; iter++) {
      let g = -(th - mu) / (sd * sd), h = -1 / (sd * sd);
      for (const r of responses) {
        const p = sigmoid(th - B[r.diff]);
        g += (r.correct ? 1 : 0) - p;
        h -= p * (1 - p);
      }
      const step = g / h;
      th -= step;
      if (Math.abs(step) < 1e-6) break;
    }
    let info = 1 / (sd * sd);
    for (const r of responses) { const p = sigmoid(th - B[r.diff]); info += p * (1 - p); }
    const se = 1 / Math.sqrt(info);
    const clamp = clampScore;
    return { score: clamp(500 + 100 * th), low: clamp(500 + 100 * (th - se)), high: clamp(500 + 100 * (th + se)), theta: th };
  }

  /**
   * Switch subject-specific settings (used by the Reading & Writing page). Must be called
   * before any state is created. cfg: {pace, speedPace, target, blueprint, moduleLen,
   * moduleSec, baseline}
   */
  function configure(cfg) {
    if (cfg.pace) PACE_SEC = cfg.pace;
    if (cfg.speedPace) SPEED_PACE_SEC = cfg.speedPace;
    if (cfg.target) Object.assign(TARGET_SEC, cfg.target);
    if (cfg.blueprint) { for (const k of Object.keys(BLUEPRINT)) delete BLUEPRINT[k]; Object.assign(BLUEPRINT, cfg.blueprint); }
    if (cfg.moduleLen) MODULE_LEN = cfg.moduleLen;
    if (cfg.moduleSec) MODULE_SEC = cfg.moduleSec;
    if ("sprShare" in cfg) SPR_SHARE = cfg.sprShare;
    if (cfg.order) ORDER = cfg.order;
    if (cfg.skillOrder) SKILL_ORDER = cfg.skillOrder;
    if (cfg.ungrouped) UNGROUPED_DOMAINS = cfg.ungrouped;
    if (cfg.routeThreshold) ROUTE_THRESHOLD = cfg.routeThreshold;
    if (cfg.skillShare) SKILL_SHARE = cfg.skillShare;
    Object.assign(api, { PACE_SEC, SPEED_PACE_SEC, MODULE_LEN, MODULE_SEC, DEFAULT_BASELINE, ROUTE_THRESHOLD });
  }

  /**
   * Which test the student is preparing for: "sat" or "psat". The digital SAT Suite shares one
   * vertical scale, so the same performance earns the same score on both; the PSAT just stops at
   * 760 per section and its full sections are a little easier.
   */
  function setTest(kind) {
    const k = kind === "psat" ? "psat" : "sat";
    SCALE = SCALES[k];
    Object.assign(DIFF_MIX, k === "psat" ? PSAT_MIX : SAT_MIX);
    api.TEST = k; api.TEST_NAME = SCALE.name; api.SCORE_MIN = SCALE.lo; api.SCORE_MAX = SCALE.hi;
  }
  /** Selection Index for National Merit, from PSAT/NMSQT section scores: (2 x R&W + Math) / 10. */
  const selectionIndex = (rw, math) => (2 * rw + math) / 10;

  const api = {
    configure, setTest, selectionIndex, TEST: "sat", TEST_NAME: "SAT", SCORE_MIN: 200, SCORE_MAX: 800,
    B, DIFF_NAME, LEVELS, PACE_SEC, SPEED_PACE_SEC, TARGET_SEC, SLOW_FACTOR, MODULE_SEC, MODULE_LEN, BLUEPRINT, ROUTE_THRESHOLD, DEFAULT_BASELINE,
    parseRational, sprInputAllowed, gradeSPR, isCorrect, isSlow, isTrouble, troubleIds,
    defaultState, setBaseline, scoreToTheta, thetaToScore, overallTheta, recordAnswer, mastery, levelMix, scaleBlueprint, domainTheta, adaptiveMix, STRETCH,
    buildModule, orderModule, route, nextPractice, estimateScore, applyPlacement, UNKNOWN_START, focusSkills, buildFocus, FOCUS_MIN_ANSWERS,
  };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  else root.Engine = api;
})(typeof window !== "undefined" ? window : globalThis);
