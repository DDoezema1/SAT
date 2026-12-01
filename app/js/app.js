/* SAT Math Practice: user interface. Depends on window.SAT_QUESTIONS and window.Engine. */
(function () {
  "use strict";

  const QUESTIONS = window.SAT_QUESTIONS;
  const DOMAINS = window.SAT_DOMAINS;
  const SKILLS = window.SAT_SKILLS;
  const byId = Object.fromEntries(QUESTIONS.map((q) => [q.id, q]));
  const L = ["A", "B", "C", "D"];
  const RW = window.SAT_SUBJECT === "rw";       // Reading & Writing page (english.html)
  const SUBJ = RW ? "rw" : "math";
  // Per-subject facts that the combined coaching summary needs for both subjects.
  const SUBJECTS = {
    math: { store: "satMathPractice.v1", page: "index.html", name: "Math", pace: 95, target: { 0: 45, 1: 60, 2: 90, 3: 120 }, bank: "js/questions.js", placementLen: 12 },
    rw: { store: "satRWPractice.v1", page: "english.html", name: "Reading & Writing", pace: 71, target: { 0: 40, 1: 45, 2: 65, 3: 85 }, bank: "js/rw_questions.js", placementLen: 14 },
  };
  // Students. Each has separate progress in each subject. The first student keeps the
  // original storage keys, so progress saved before profiles existed carries over.
  const PROFILES = "satProfiles.v1";
  const storeKey = (pid, subj) => SUBJECTS[subj].store + (pid === "p1" ? "" : "." + pid);
  let profiles = loadProfiles();
  let STORE = profiles.current ? storeKey(profiles.current, SUBJ) : null;
  const RULES = Object.fromEntries((window.SAT_RULES || []).map((r) => [r.id, r]));
  if (RW) Engine.configure({ pace: 71, speedPace: 60, target: { 0: 40, 1: 45, 2: 65, 3: 85 },
    blueprint: { CRAFT: 7, INFO: 7, SEC: 7, EXPR: 6 }, moduleLen: 27, moduleSec: 32 * 60,
    sprShare: null, order: "domain", ungrouped: ["SEC"], routeThreshold: 17,
    // share of each skill within its domain in College Board's Question Bank (2,030 questions)
    skillShare: { "Words in Context": 0.56, "Text Structure and Purpose": 0.315, "Cross-Text Connections": 0.125, "Central Ideas and Details": 0.25,
      "Command of Evidence": 0.499, "Inferences": 0.251, "Boundaries": 0.504, "Form, Structure, and Sense": 0.496, "Rhetorical Synthesis": 0.511, "Transitions": 0.489 },
    skillOrder: ["Words in Context", "Text Structure and Purpose", "Cross-Text Connections", "Central Ideas and Details",
      "Command of Evidence", "Inferences", "Boundaries", "Form, Structure, and Sense", "Transitions", "Rhetorical Synthesis"] });
  // Desmos's public demo API key. To use your own, replace it here (see README).
  const DESMOS_URL = "https://www.desmos.com/api/v1.9/calculator.js?apiKey=dcb31709b452b1cf9dc26972add0fda6";
  const DRILL_LEN = 8;
  const MAX_SESSIONS = 150;     // sessions kept question by question; older ones are kept as stats

  const app = document.getElementById("app");
  /** The test the current student is preparing for: sets the score scale and full-section difficulty. */
  const applyTest = () => Engine.setTest((profiles.current && profile() && profile().test) || "sat");
  const TN = () => Engine.TEST_NAME;                              // "SAT" or "PSAT/NMSQT"
  const TS = () => (Engine.TEST === "psat" ? "PSAT" : "SAT");    // short form for tight spots
  applyTest();
  let state = load();
  let S = null;                 // the active session (also mirrored to state.active)
  let tickTimer = null, tickCount = 0, timerHidden = false, crossMode = false;
  let desmosCalc = null, desmosLoading = null, calcOpen = false, calcWide = false;

  // ------------------------------------------------------------------ storage
  function readJSON(key) { try { return JSON.parse(localStorage.getItem(key)); } catch (e) { return null; } }
  /** Save; returns false if the browser refused (storage full or blocked). */
  function writeJSON(key, v) { try { localStorage.setItem(key, JSON.stringify(v)); return true; } catch (e) { return false; } }
  /** A finished question as stored in history: only what reviews and summaries need, false flags omitted. */
  function slimItem(i) {
    const o = { id: i.id, resp: i.resp, correct: !!i.correct, secs: Math.round(i.secs || 0) };
    if (i.order && i.order.join("") !== "0123") o.order = i.order;
    for (const f of ["calc", "hint", "slow", "marked"]) if (i[f]) o[f] = true;
    return o;
  }
  function loadProfiles() {
    let p = readJSON(PROFILES);
    if (!p || !Array.isArray(p.list) || !p.list.length) {
      const olds = [readJSON(SUBJECTS.math.store), readJSON(SUBJECTS.rw.store)].filter((st) => st && st.version === 1);
      // A brand-new visitor (for example, someone this site was shared with) has no students
      // yet: the welcome screen asks who's practicing, so no one starts from another student's scores.
      if (!olds.length) return { list: [], current: null };
      // Progress saved before students existed becomes the first student.
      const old = olds.find((st) => st.name);
      p = { list: [{ id: "p1", name: (old && old.name) || "Student 1" }], current: "p1" };
      writeJSON(PROFILES, p);
    }
    if (!p.list.some((x) => x.id === p.current)) p.current = p.list[0].id;
    return p;
  }
  function profile() { return profiles.list.find((x) => x.id === profiles.current); }
  /** One subject's saved state for a student, or null if that student hasn't started it. */
  function readState(pid, subj) {
    const raw = readJSON(storeKey(pid, subj));
    if (!raw || raw.version !== 1) return null;
    const st = Object.assign(Engine.defaultState(), raw);
    st.settings = Object.assign(Engine.defaultState().settings, raw.settings || {});
    return st;
  }
  function load() {
    if (!profiles.current) return Engine.defaultState();
    const st = readState(profiles.current, SUBJ) || Engine.defaultState();
    st.name = profile().name;
    return st;
  }
  let saveWarned = false;
  function save() {
    if (!STORE) return;
    state.active = S;
    if (writeJSON(STORE, state)) return;
    // Storage is full: keep the latest 40 sessions question by question and the rest as stats only, then retry.
    if (state.sessions.length > 40) {
      const old = state.sessions.splice(0, state.sessions.length - 40);
      for (const r of old) (state.history = state.history || []).push({ date: r.date, title: r.title, kind: r.kind, score: r.score, harder: r.harder, stats: r.stats || statsOf(subjectCtx(SUBJ), r) });
      if (writeJSON(STORE, state)) return;
    }
    if (!saveWarned) {
      saveWarned = true;
      alert("This browser refused to save your progress (its storage is full or blocked, for example in a private window). Open the Parent area and use Export to save a backup file now.");
    }
  }
  /** Re-read the students record (the other subject's page may have changed it), apply fn, save. */
  function updateProfiles(fn) {
    const cur = profiles.current;
    profiles = readJSON(PROFILES) || profiles;
    profiles.current = cur;
    fn(profiles);
    writeJSON(PROFILES, profiles);
  }
  function switchStudent(id) {
    if (S) save();
    profiles.current = id;
    writeJSON(PROFILES, profiles);
    applyTest();
    STORE = storeKey(id, SUBJ);
    state = load();
    S = state.active;
    home();
  }
  /** Add a student. Scores are the latest official SAT or PSAT section scores, or null if not taken yet. */
  function addStudent(name, scores, test) {
    // The first student on a device uses the original storage keys.
    const id = profiles.list.length ? "p" + Date.now().toString(36) : "p1";
    profiles.list.push({ id, name, test: test === "psat" ? "psat" : "sat" });
    for (const subj of ["math", "rw"]) {
      const st = Engine.defaultState();
      st.name = name;
      st.settings.pin = state.settings.pin;
      Engine.setBaseline(st, scores[subj]);
      writeJSON(storeKey(id, subj), st);
    }
    switchStudent(id);
  }
  function studentPicker() {
    return `<label class="namefield">Student <select id="profSel">${profiles.list.map((x) => `<option value="${x.id}" ${x.id === profiles.current ? "selected" : ""}>${esc(x.name)}</option>`).join("")}
      <option value="__new">+ Add a student&hellip;</option></select></label>`;
  }
  function bindStudentPicker() {
    $("#profSel").onchange = (e) => {
      const v = e.target.value;
      if (v === "__new") { e.target.value = profiles.current; return showAddStudent(); }
      if (v !== profiles.current) switchStudent(v);
    };
  }
  const studentForm = (btn) => `<div class="form">
          <label for="nsName">Name</label><input id="nsName" maxlength="30" placeholder="First name">
          <label for="nsTest">Preparing for</label><select id="nsTest"><option value="psat" selected>PSAT/NMSQT</option><option value="sat">SAT</option></select>
          <label for="nsMath">Latest Math score</label><input id="nsMath" type="number" min="160" max="800" step="10" placeholder="not taken yet">
          <label for="nsRW">Latest R&amp;W score</label><input id="nsRW" type="number" min="160" max="800" step="10" placeholder="not taken yet">
        </div>
        <p class="small muted">Use the latest official SAT or PSAT section scores (they're on the same scale). Leave a score blank if the student hasn't taken either test or an official practice test; that subject then starts with a short Placement Check to find the right level.</p>
        <p><button class="btn primary" id="nsAdd">${btn}</button> <span class="small warnmsg" id="nsMsg"></span></p>`;
  /** First visit on this device: ask who's practicing. */
  function welcome() {
    view(`<div class="page">${subjectTabs()}
      <div class="hero"><div><h1>PSAT &amp; SAT Practice</h1><p>Math and Reading &amp; Writing practice that adapts to each student</p></div></div>
      <div class="cards"><div class="card feature welcome">
        <h2>Who's practicing?</h2>
        <p>Enter the student's name, the test she's preparing for, and her latest official scores.</p>
        ${studentForm("Start practicing")}
        <p class="small muted">Progress is saved only in this browser, on this device. Nothing is uploaded. If you share this site's link, everyone who opens it starts fresh with their own progress, and no one sees anyone else's results. To keep more than one student on this device, add them later from the Student menu.</p>
      </div></div></div>`);
    bindStudentForm(app);
    $("#nsName").focus();
  }
  function bindStudentForm(ov) {
    $("#nsAdd", ov).onclick = () => {
      const name = $("#nsName", ov).value.trim();
      const score = (el) => { const v = el.value.trim(); if (!v) return null; const n = Math.round(+v / 10) * 10; return n >= 160 && n <= 800 ? n : NaN; };
      const m = score($("#nsMath", ov)), r = score($("#nsRW", ov));
      if (!name) { $("#nsMsg", ov).textContent = "Enter a name."; return; }
      if (profiles.list.some((x) => x.name.toLowerCase() === name.toLowerCase())) { $("#nsMsg", ov).textContent = "There's already a student with that name."; return; }
      if (Number.isNaN(m) || Number.isNaN(r)) { $("#nsMsg", ov).textContent = "Scores must be between 160 and 800 (or blank)."; return; }
      closeOverlay();
      addStudent(name, { math: m, rw: r }, $("#nsTest", ov).value);
    };
  }
  function showAddStudent() {
    const ov = overlay(`<div class="pop"><button class="close" aria-label="Close">&times;</button><h3>Add a student</h3>
      <div class="modal-body">
        <p>Each student gets separate progress in Math and in Reading &amp; Writing.</p>
        ${studentForm("Add student")}
      </div></div>`);
    $("#nsName", ov).focus();
    bindStudentForm(ov);
  }

  // ------------------------------------------------------------------ helpers
  const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const $ = (sel, el) => (el || document).querySelector(sel);
  const $$ = (sel, el) => [...(el || document).querySelectorAll(sel)];
  function math(el) {
    if (window.renderMathInElement) {
      renderMathInElement(el, {
        delimiters: [{ left: "\\[", right: "\\]", display: true }, { left: "\\(", right: "\\)", display: false }],
        throwOnError: false,
      });
    }
  }
  function view(html) {
    stopTick();
    destroyCalc();
    closeOverlay();
    app.innerHTML = html;
    math(app);
    window.scrollTo(0, 0);
  }
  const fmtDateTime = (ts) => new Date(ts).toLocaleString([], { weekday: "short", year: "numeric", month: "short", day: "numeric", hour: "numeric", minute: "2-digit" });
  const fmtTime = (s) => { s = Math.max(0, Math.round(s)); return `${Math.floor(s / 60)}:${String(s % 60).padStart(2, "0")}`; };
  const pct = (a, b) => (b ? Math.round((100 * a) / b) : 0);
  const shuffle = (arr) => { for (let i = arr.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [arr[i], arr[j]] = [arr[j], arr[i]]; } return arr; };
  const level = (theta) => Engine.thetaToScore(theta);
  // A subject's current level on the score scale: each domain's level weighted by its share of the test.
  const BLUEPRINTS = { math: { ALG: 8, ADV: 8, PSD: 3, GEO: 3 }, rw: { CRAFT: 7, INFO: 7, SEC: 7, EXPR: 6 } };
  const levelOf = (st, subj = SUBJ) => {
    const qs = subj === SUBJ ? QUESTIONS : window.SAT_BANKS && window.SAT_BANKS[subj] && window.SAT_BANKS[subj].questions;
    return level(qs ? Engine.overallTheta(st, qs, BLUEPRINTS[subj]) : st.theta);
  };
  const lvlClass = (p) => (p == null ? "lvl-none" : p < 0.45 ? "lvl-low" : p < 0.7 ? "lvl-mid" : "lvl-hi");
  const diffTag = (d) => `<span class="tag">${Engine.DIFF_NAME[d]}</span>`;
  const ruleTitle = (id) => (RULES[id] || {}).title || "";
  const calcTag = (q) => RW ? `<span class="tag hand">${esc(ruleTitle(q.rule))}</span>`
    : q.desmos ? `<span class="tag desmos">Desmos</span>` : `<span class="tag hand">By hand</span>`;
  const ruleBox = (id, intro) => {
    const r = RULES[id];
    return r ? `<div class="tipbox rulebox"><b>${intro ? "Rule to apply" : "Rule"}: ${r.title}</b><div>${r.rule}</div>
      <div class="small" style="margin-top:6px"><b>Trap:</b> ${r.trap}</div></div>` : "";
  };
  const tipBox = (q) => RW ? ruleBox(q.rule)
    : q.tip ? `<div class="tipbox"><b>${q.desmos ? "Desmos strategy" : "Desmos alternative"}:</b> ${q.tip}</div>` : "";
  const subjectTabs = () => `<nav class="subjtabs"><a href="index.html" class="${RW ? "" : "on"}">Math</a><a href="english.html" class="${RW ? "on" : ""}">Reading &amp; Writing</a></nav>`;
  const target = (q) => Engine.TARGET_SEC[q.diff];

  function makeItem(q) {
    let order = [0, 1, 2, 3];
    if (q.type === "mc") order = q.ordered ? (Math.random() < 0.5 ? order : order.reverse()) : shuffle(order);
    return { id: q.id, resp: null, marked: false, crossed: [], secs: 0, locked: false, correct: null, order, calc: false, hint: false };
  }
  const displayLetter = (item, orig) => L[item.order.indexOf(L.indexOf(orig))];

  const ICON = {
    calc: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7"><rect x="5" y="2.5" width="14" height="19" rx="2"/><rect x="8" y="5.5" width="8" height="4" rx=".5"/><path d="M8.5 13h.01M12 13h.01M15.5 13h.01M8.5 16.5h.01M12 16.5h.01M15.5 16.5h.01" stroke-width="2.4" stroke-linecap="round"/></svg>',
    ref: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7"><path d="M4 4h11l5 5v11H4z"/><path d="M15 4v5h5M8 13h8M8 16.5h8M8 9.5h4"/></svg>',
    more: '<svg viewBox="0 0 24 24" fill="currentColor"><circle cx="12" cy="5" r="1.8"/><circle cx="12" cy="12" r="1.8"/><circle cx="12" cy="19" r="1.8"/></svg>',
    mark: '<svg viewBox="0 0 24 24"><path d="M6 3h12v18l-6-4.5L6 21z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/></svg>',
  };

  // ================================================================== HOME
  const rangeText = (p) => (p.low === p.high ? `about ${p.low}` : `${p.low}–${p.high}`);
  // Only for a student with no official score and little practice yet (older saved progress may lack a score).
  const needsPlacement = () => state.settings.baseline == null && !state.settings.placement && (state.n || 0) < 20;
  function placementCard(dis) {
    if (!needsPlacement()) return "";
    const n = SUBJECTS[SUBJ].placementLen;
    return `<div class="card feature placement">
          <h2>Start here: Placement Check</h2>
          <p class="grow">${n} questions across every ${RW ? "question type" : "topic"}, about ${Math.round((n * Engine.PACE_SEC) / 60)} minutes at ${TS()} pace. The questions adjust to your answers as you go, so this finds your level and the rest of the app starts at the right difficulty. Answers and explanations come at the end.</p>
          <div><button class="btn primary" id="placeBtn" ${dis}>Start placement check</button></div>
        </div>`;
  }
  const levelSelect = (id) => `<label for="${id}">Difficulty</label><select id="${id}"><option value="std">Like the real test</option><option value="hard">Harder than the real test</option></select>`;
  function fullCard(dis) {
    return `<div class="card">
          <h2>Full ${RW ? "Reading &amp; Writing" : "Math"} Section</h2>
          <p>Both modules: 2 &times; ${Engine.MODULE_LEN} questions, ${Engine.MODULE_SEC / 60} minutes each, like test day. Module 2 is harder or standard depending on Module 1. You get an estimated score at the end. You can save and exit between modules.</p>
          <div class="form grow">${levelSelect("fullLevel")}</div>
          <div><button class="btn primary" id="fullBtn" ${dis}>Start full section</button></div>
        </div>`;
  }
  // ------------------------------------------------------------------ full-length tests (both sections)
  const tests = () => (profile() && profile().tests) || [];
  const activeTest = () => tests().find((t) => t.stage !== "done" && !t.quit);
  function testCard(dis) {
    const t = activeTest();
    const next = t && (t.stage === "rw" ? "Reading &amp; Writing" : "Math");
    return `<div class="card">
          <h2>Full-Length Practice Test</h2>
          <p>The whole ${TN()} in one sitting, like test day: Reading &amp; Writing (2 modules, 64 minutes), a 10-minute break, then Math (2 modules, 70 minutes). Every test draws questions you haven't seen yet, and ends with a total score.</p>
          ${t ? `<p class="grow"><b>Test in progress</b> (started ${fmtDateTime(t.started)}${t.harder ? ", harder version" : ""}). Next: the ${next} section.</p>
            <div><button class="btn primary" id="ftBtn" ${dis}>Continue the test</button> <button class="linkbtn" id="ftQuit">Abandon this test</button></div>`
          : `<div class="form grow">${levelSelect("ftLevel")}</div>
            <div><button class="btn primary" id="ftBtn" ${dis}>Start full-length test</button></div>`}
        </div>`;
  }
  function startTest() {
    let t = activeTest();
    if (!t) {
      t = { id: "t" + Date.now(), test: Engine.TEST, started: Date.now(), harder: $("#ftLevel") && $("#ftLevel").value === "hard", stage: "rw" };
      updateProfiles((ps) => { const pr = ps.list.find((x) => x.id === ps.current); (pr.tests = pr.tests || []).push(t); });
    }
    continueTest(t);
  }
  /** Go to the section the test needs next, switching pages if it's the other subject. */
  function continueTest(t) {
    if (t.stage !== SUBJ) { location.href = SUBJECTS[t.stage].page + "#test=" + t.id; return; }
    startFull({ harder: t.harder, testId: t.id });
  }
  function quitTest() {
    const t = activeTest();
    if (!t || !confirm("Abandon this full-length test? Sections already finished stay in the history.")) return;
    updateProfiles((ps) => { const x = ps.list.find((p) => p.id === ps.current).tests.find((y) => y.id === t.id); x.quit = true; });
    home();
  }
  /** Record a finished section of a full-length test; returns the test. */
  function recordTestSection(testId, rec) {
    let out = null;
    updateProfiles((ps) => {
      const t = (ps.list.find((p) => p.id === ps.current).tests || []).find((y) => y.id === testId);
      if (!t) return;
      t[SUBJ] = { session: rec.id, date: rec.date, score: rec.score.score, low: rec.score.low, high: rec.score.high, route: rec.route };
      t.stage = SUBJ === "rw" ? "math" : "done";
      if (t.rw && t.math) {
        t.stage = "done"; t.total = t.rw.score + t.math.score; t.low = t.rw.low + t.math.low; t.high = t.rw.high + t.math.high;
        if (t.test === "psat") t.si = Engine.selectionIndex(t.rw.score, t.math.score);
      }
      out = t;
    });
    return out;
  }
  function coachCard() {
    const other = SUBJ === "math" ? "rw" : "math";
    return `<div class="card">
          <h2>Get pointers from Claude</h2>
          <p>One summary of your practice, in both subjects, to paste into a chat with Claude for focused coaching. It lists every question with your answer, the correct answer, and your time.</p>
          <div class="form grow coachopts">
            <label for="cRange">Sessions</label><select id="cRange"><option value="new">New since the last summary</option><option value="7">Last 7 days</option><option value="30">Last 30 days</option><option value="all">Everything</option></select>
            <label for="cSubj">Subjects</label><select id="cSubj"><option value="both">Math and Reading &amp; Writing</option><option value="${SUBJ}">${esc(SUBJECTS[SUBJ].name)} only</option><option value="${other}">${esc(SUBJECTS[other].name)} only</option></select>
          </div>
          <div><button class="btn primary" id="coachAll">Build summary</button></div>
        </div>`;
  }
  function focusCard(dis) {
    const f = Engine.focusSkills(state, QUESTIONS, 3);
    if (!f) return `<div class="card feature">
          <h2>Focus Set</h2>
          <p class="grow">After about ${Engine.FOCUS_MIN_ANSWERS} answers, this set narrows in on the three skills that need the most work, and the questions you missed or answered slowly come back first. You've answered ${state.n || 0} so far.</p>
          <div><button class="btn primary" disabled>Start focus set</button></div>
        </div>`;
    const pace = RW ? "1:11" : "1:35";
    return `<div class="card feature">
          <h2>Focus Set</h2>
          <p>11 questions on the skills that need the most work right now, each a little above your level. Questions you missed or answered slowly come back first. Your focus areas:</p>
          <ul class="focuslist">${f.map((x) => `<li><b>${esc(x.skill)}</b> <span class="muted small">(${Math.round(100 * x.mastery)}% chance on a hard question)</span></li>`).join("")}</ul>
          <div class="form grow">
            <label for="fLen">Length</label><select id="fLen"><option value="11">11 questions</option><option value="${Engine.MODULE_LEN}">${Engine.MODULE_LEN} questions (one module)</option></select>
            <label for="fPace">Pace</label><select id="fPace"><option value="sat">${TS()} pace (${pace} each)</option><option value="speed">Speed training</option></select>
            ${RW ? "" : `<label for="fDes">Questions</label><select id="fDes"><option value="all">All questions</option><option value="desmos">Desmos questions only</option></select>`}
          </div>
          <div><button class="btn primary" id="focusBtn" ${dis}>Start focus set</button></div>
        </div>`;
  }
  function startFocus() {
    const f = Engine.focusSkills(state, QUESTIONS, 3);
    if (!f) return;
    const len = +$("#fLen").value, pace = $("#fPace").value === "speed" ? Engine.SPEED_PACE_SEC : Engine.PACE_SEC;
    const desmos = !RW && $("#fDes") && $("#fDes").value === "desmos";
    const used = new Set();
    const qs = Engine.buildFocus(state, QUESTIONS, f.map((x) => x.skill), len, used, null, null, desmos ? { filter: (q) => q.desmos } : {});
    if (!qs.length) { alert("No questions match those settings."); return; }
    S = newSession({ kind: "set", title: `Focus Set (${qs.length} questions${desmos ? " · Desmos" : ""})`, focus: f.map((x) => x.skill), timed: true, timeLeft: qs.length * pace, pace, coach: true,
      feedback: false, items: qs.map(makeItem), used: [...used] });
    save();
    renderTest();
  }
  /** The student's own test date and goal, on her home page (they shape the coaching summary). */
  function goalBar() {
    const pr = profile(), d = daysUntil(pr.testDate);
    const left = d == null ? "" : d > 0 ? `${d} day${d === 1 ? "" : "s"} to go` : d === 0 ? "Test day!" : "";
    return `<div class="goalbar">
        <label for="tdIn">My ${TS()} date</label><input id="tdIn" type="date" value="${esc(pr.testDate || "")}">
        <label for="tgIn">My goal</label><input id="tgIn" type="number" min="320" max="1600" step="10" placeholder="total score" value="${esc(pr.target || "")}">
        <button class="btn small" id="goalBtn">Save</button>
        <span class="small muted" id="goalMsg">${left}</span>
      </div>`;
  }
  function bindGoalBar() {
    $("#goalBtn").onclick = () => {
      const td = $("#tdIn").value, raw = $("#tgIn").value.trim();
      const tg = raw === "" ? null : Math.round(+raw / 10) * 10;
      if (tg != null && !(tg >= 320 && tg <= 1600)) { $("#goalMsg").textContent = "Enter a goal between 320 and 1600."; return; }
      updateProfiles((ps) => { const p = ps.list.find((x) => x.id === ps.current); p.testDate = td || null; p.target = tg; });
      const d = daysUntil(td);
      $("#goalMsg").textContent = "Saved." + (d > 0 ? ` ${d} day${d === 1 ? "" : "s"} to go.` : "");
    };
  }
  function bindCommonHome() {
    bindGoalBar();
    if ($("#focusBtn")) $("#focusBtn").onclick = startFocus;
    bindStudentPicker();
    if ($("#placeBtn")) $("#placeBtn").onclick = startPlacement;
    $("#fullBtn").onclick = () => startFull({ harder: $("#fullLevel").value === "hard" });
    $("#ftBtn").onclick = startTest;
    if ($("#ftQuit")) $("#ftQuit").onclick = quitTest;
    $("#coachAll").onclick = () => buildCombined($("#cRange").value, $("#cSubj").value);
  }

  function home() {
    if (!profiles.list.length) return welcome();
    S = state.active;
    if (RW) return rwHome();
    const answered = Object.values(state.items).reduce((a, it) => a + it.n, 0);
    const trouble = Engine.troubleIds(state, QUESTIONS).length;
    const dis = S ? "disabled" : "";
    const resume = S ? `
      <div class="card resume">
        <h2>Resume: ${esc(S.title)}</h2>
        <p class="grow">${S.kind === "full" ? `Module ${S.moduleNo}, ` : ""}question ${S.idx + 1}${S.timed ? `, ${fmtTime(S.timeLeft)} left` : ""}.</p>
        <div><button class="btn primary" id="resumeBtn">Resume</button> <button class="btn warn small" id="abandonBtn">Discard</button></div>
      </div>` : "";
    const domOpts = `<option value="ALL">All domains</option>${Object.entries(DOMAINS).map(([k, v]) => `<option value="${k}">${esc(v)}</option>`).join("")}`;
    view(`
    <div class="page">
      ${subjectTabs()}
      <div class="hero">
        <div><h1>${TS()} Math Practice</h1><p>${Engine.TEST === "psat" ? "Questions at your level" : "Hard questions"} &middot; faster pacing &middot; Desmos first</p></div>
        ${studentPicker()}
      </div>
      ${goalBar()}
      <div class="cards">
        ${resume}
        ${placementCard(dis)}
        <div class="card ${needsPlacement() ? "" : "feature"}">
          <h2>Timed Set</h2>
          <p>The everyday format: 11 questions in 17:25, half a module, with the real test's mix of topics. Difficulty follows your level in each area, set a little above it so you're always stretching. You can move freely between questions, and results come at the end.</p>
          <div class="form grow">
            <label for="sLen">Length</label><select id="sLen"><option value="11">11 questions (half module)</option><option value="22">22 questions (one module)</option></select>
            <label for="sPace">Pace</label><select id="sPace"><option value="sat">${TS()} pace (1:35 each)</option><option value="speed">Speed training (1:20 each)</option></select>
            <label for="sDom">Focus</label><select id="sDom">${domOpts}<option value="DESMOS">Desmos questions only</option></select>
            <label for="sCoach">Coach</label><label class="check"><input type="checkbox" id="sCoach" checked> Show pacing coach</label>
          </div>
          <div><button class="btn primary" id="setBtn" ${dis}>Start timed set</button> <span class="small muted" id="setTime"></span></div>
        </div>
        ${focusCard(dis)}
        <div class="card">
          <h2>Desmos Speed Drill</h2>
          <p class="grow">${DRILL_LEN} questions built for Desmos. The calculator opens automatically. Each question shows a target time, there's a hint button if you're stuck (it counts as half credit), and the Desmos solution appears after you answer.</p>
          <div><button class="btn primary" id="drillBtn" ${dis}>Start drill</button></div>
        </div>
        <div class="card">
          <h2>Trouble Spots</h2>
          <p class="grow">${trouble ? `${trouble} question${trouble === 1 ? "" : "s"} you missed, answered slowly, or needed a hint on. Explanations appear after each one.` : "Nothing yet. Questions you miss or answer slowly will show up here."}</p>
          <div><button class="btn primary" id="retryBtn" ${trouble && !S ? "" : "disabled"}>Practice trouble spots</button></div>
        </div>
        <div class="card">
          <h2>Adaptive Practice</h2>
          <p>Questions are chosen one at a time based on your answers and your speed.</p>
          <div class="form grow">
            <label for="pLen">Questions</label><select id="pLen"><option>10</option><option selected>15</option><option>22</option></select>
            <label for="pDom">Focus</label><select id="pDom">${domOpts}</select>
            <label for="pCalc">Style</label><select id="pCalc"><option value="mix">Mixed</option><option value="desmos">Desmos only</option><option value="hand">By hand only</option></select>
            <label for="pFb">Feedback</label><select id="pFb"><option value="1">After each question</option><option value="0">At the end (test-like)</option></select>
            <label for="pTime">Timing</label><select id="pTime"><option value="sat">${TS()} pace (1:35 each)</option><option value="speed">Speed training (1:20 each)</option><option value="none">Untimed</option></select>
          </div>
          <div><button class="btn primary" id="practiceBtn" ${dis}>Start practice</button></div>
        </div>
        ${fullCard(dis)}
        ${testCard(dis)}
        <div class="card">
          <h2>Desmos Playbook</h2>
          <p class="grow">The Desmos moves that matter most on the ${TS()}: sliders, regressions, counting solutions, lists for statistics, and when <em>not</em> to use Desmos.</p>
          <div><button class="btn" id="playbookBtn">Open playbook</button></div>
        </div>
        ${coachCard()}
      </div>
      ${S ? `<p class="small muted">Finish or discard the session in progress to start a new one.</p>` : ""}
      ${progressHTML(answered)}
      ${historyHTML()}
      <p class="small muted" style="margin-top:40px">${QUESTIONS.length} questions in the bank, each with an answer re-derived by a computer check.
        &middot; <button class="linkbtn" id="parentBtn">Parent area (answer key &amp; settings)</button></p>
    </div>`);

    const setTime = () => { const n = +$("#sLen").value, p = $("#sPace").value === "speed" ? Engine.SPEED_PACE_SEC : Engine.PACE_SEC; $("#setTime").textContent = `${fmtTime(n * p)} on the clock`; };
    $("#sLen").onchange = setTime; $("#sPace").onchange = setTime; setTime();
    if (S) {
      $("#resumeBtn").onclick = () => S.phase === "between" ? betweenModules() : renderTest();
      $("#abandonBtn").onclick = () => { if (confirm("Discard the session in progress? Answers in it will not be saved.")) { S = null; save(); home(); } };
    }
    $("#setBtn").onclick = () => startSet({ len: +$("#sLen").value, pace: $("#sPace").value, focus: $("#sDom").value, coach: $("#sCoach").checked });
    $("#drillBtn").onclick = startDrill;
    $("#practiceBtn").onclick = () => {
      const t = $("#pTime").value;
      startPractice({ len: +$("#pLen").value, domain: $("#pDom").value, calc: $("#pCalc").value,
        feedback: $("#pFb").value === "1", timed: t !== "none", pace: t === "speed" ? Engine.SPEED_PACE_SEC : Engine.PACE_SEC });
    };
    $("#retryBtn").onclick = startTrouble;
    $("#playbookBtn").onclick = playbook;
    $("#parentBtn").onclick = parentGate;
    bindCommonHome();
    $$("[data-session]").forEach((b) => (b.onclick = () => results(state.sessions.find((s) => s.id === b.dataset.session))));
  }

  // ================================================================== READING & WRITING HOME
  function rwHome() {
    const answered = Object.values(state.items).reduce((a, it) => a + it.n, 0);
    const trouble = Engine.troubleIds(state, QUESTIONS).length;
    const dis = S ? "disabled" : "";
    const counts = {};
    for (const q of QUESTIONS) if (!state.disabled[q.id]) counts[q.rule] = (counts[q.rule] || 0) + 1;
    const groups = {};
    for (const r of window.SAT_RULES) if (counts[r.id]) (groups[r.group] = groups[r.group] || []).push(r);
    const ruleOpts = Object.entries(groups).map(([g, rs]) => `<optgroup label="${esc(g)}">${rs.map((r) => `<option value="${r.id}">${esc(r.title)} (${counts[r.id]})</option>`).join("")}</optgroup>`).join("");
    const weakest = weakRules()[0];
    const resume = S ? `
      <div class="card resume">
        <h2>Resume: ${esc(S.title)}</h2>
        <p class="grow">${S.kind === "full" ? `Module ${S.moduleNo}, q` : "Q"}uestion ${S.idx + 1}${S.timed ? `, ${fmtTime(S.timeLeft)} left` : ""}.</p>
        <div><button class="btn primary" id="resumeBtn">Resume</button> <button class="btn warn small" id="abandonBtn">Discard</button></div>
      </div>` : "";
    const domOpts = `<option value="ALL">All question types</option><option value="QUICK">Grammar, transitions &amp; notes (fast points)</option>${Object.entries(DOMAINS).map(([k, v]) => `<option value="${k}">${esc(v)}</option>`).join("")}`;
    view(`
    <div class="page">
      ${subjectTabs()}
      <div class="hero">
        <div><h1>${TS()} Reading &amp; Writing</h1><p>The must-know rules that win the most points</p></div>
        ${studentPicker()}
      </div>
      ${goalBar()}
      <div class="cards">
        ${resume}
        ${placementCard(dis)}
        <div class="card ${needsPlacement() ? "" : "feature"}">
          <h2>Must-Know Rules</h2>
          <p class="grow">The ~20 rules behind most Reading &amp; Writing points, each with an example and the trap the test sets. Start here: read the grammar rules once, then drill them.</p>
          <div><button class="btn primary" id="playbookBtn">Open the rules</button></div>
        </div>
        <div class="card">
          <h2>Rule Drill</h2>
          <p>Pick one rule. You'll see the rule first, then questions that test only that rule, with an explanation after each.</p>
          <div class="form grow"><label for="ruleSel">Rule</label><select id="ruleSel">${ruleOpts}</select></div>
          <div><button class="btn primary" id="ruleBtn" ${dis}>Drill this rule</button>
            ${weakest ? `<span class="small muted">Weakest so far: ${esc(ruleTitle(weakest))}</span>` : ""}</div>
        </div>
        <div class="card">
          <h2>Timed Set</h2>
          <p>The everyday format: 11 questions in about 13 minutes, in the real test's order and mix of question types. Difficulty follows your level in each area, set a little above it. Results show which rules cost you points and where your time went.</p>
          <div class="form grow">
            <label for="sLen">Length</label><select id="sLen"><option value="11" selected>11 questions</option><option value="13">13 questions (half module)</option><option value="27">27 questions (one module)</option></select>
            <label for="sPace">Pace</label><select id="sPace"><option value="sat">${TS()} pace (1:11 each)</option><option value="speed">Speed training (1:00 each)</option></select>
            <label for="sDom">Focus</label><select id="sDom">${domOpts}</select>
            <label for="sCoach">Coach</label><label class="check"><input type="checkbox" id="sCoach" checked> Show pacing coach</label>
          </div>
          <div><button class="btn primary" id="setBtn" ${dis}>Start timed set</button> <span class="small muted" id="setTime"></span></div>
        </div>
        ${focusCard(dis)}
        <div class="card">
          <h2>Trouble Spots</h2>
          <p class="grow">${trouble ? `${trouble} question${trouble === 1 ? "" : "s"} you missed or answered slowly. Each one comes back with its rule.` : "Nothing yet. Questions you miss or answer slowly will show up here."}</p>
          <div><button class="btn primary" id="retryBtn" ${trouble && !S ? "" : "disabled"}>Practice trouble spots</button></div>
        </div>
        <div class="card">
          <h2>Adaptive Practice</h2>
          <p>Questions are chosen one at a time based on your answers and your speed.</p>
          <div class="form grow">
            <label for="pLen">Questions</label><select id="pLen"><option>10</option><option selected>15</option><option>27</option></select>
            <label for="pDom">Focus</label><select id="pDom"><option value="ALL">All question types</option>${Object.entries(DOMAINS).map(([k, v]) => `<option value="${k}">${esc(v)}</option>`).join("")}</select>
            <label for="pFb">Feedback</label><select id="pFb"><option value="1">After each question</option><option value="0">At the end (test-like)</option></select>
            <label for="pTime">Timing</label><select id="pTime"><option value="sat">${TS()} pace (1:11 each)</option><option value="speed">Speed training (1:00 each)</option><option value="none">Untimed</option></select>
          </div>
          <div><button class="btn primary" id="practiceBtn" ${dis}>Start practice</button></div>
        </div>
        ${fullCard(dis)}
        ${testCard(dis)}
        ${coachCard()}
      </div>
      ${S ? `<p class="small muted">Finish or discard the session in progress to start a new one.</p>` : ""}
      ${progressHTML(answered)}
      ${historyHTML()}
      <p class="small muted" style="margin-top:40px">${QUESTIONS.length} Reading &amp; Writing questions, each tied to one rule.
        &middot; <button class="linkbtn" id="parentBtn">Parent area (answer key &amp; settings)</button></p>
    </div>`);
    const setTime = () => { const n = +$("#sLen").value, p = $("#sPace").value === "speed" ? Engine.SPEED_PACE_SEC : Engine.PACE_SEC; $("#setTime").textContent = `${fmtTime(n * p)} on the clock`; };
    $("#sLen").onchange = setTime; $("#sPace").onchange = setTime; setTime();
    if (weakest) $("#ruleSel").value = weakest;
    if (S) {
      $("#resumeBtn").onclick = () => S.phase === "between" ? betweenModules() : renderTest();
      $("#abandonBtn").onclick = () => { if (confirm("Discard the session in progress? Answers in it will not be saved.")) { S = null; save(); home(); } };
    }
    $("#playbookBtn").onclick = playbook;
    $("#ruleBtn").onclick = () => startRuleDrill($("#ruleSel").value);
    $("#setBtn").onclick = () => startSet({ len: +$("#sLen").value, pace: $("#sPace").value, focus: $("#sDom").value, coach: $("#sCoach").checked });
    $("#practiceBtn").onclick = () => {
      const t = $("#pTime").value;
      startPractice({ len: +$("#pLen").value, domain: $("#pDom").value, calc: "mix",
        feedback: $("#pFb").value === "1", timed: t !== "none", pace: t === "speed" ? Engine.SPEED_PACE_SEC : Engine.PACE_SEC });
    };
    $("#retryBtn").onclick = startTrouble;
    $("#parentBtn").onclick = parentGate;
    bindCommonHome();
    $$("[data-session]").forEach((b) => (b.onclick = () => results(state.sessions.find((s) => s.id === b.dataset.session))));
  }

  /** Rules ordered weakest first (most recent attempt on each question counts; slow = half). */
  function ruleStats() {
    const st = {};
    for (const [id, it] of Object.entries(state.items)) {
      const q = byId[id]; if (!q || !q.rule) continue;
      const t = (st[q.rule] = st[q.rule] || { n: 0, score: 0, slow: 0 });
      t.n++; t.score += it.lastCorrect ? (it.lastSlow ? 0.5 : 1) : 0; if (it.lastSlow) t.slow++;
    }
    return st;
  }
  function weakRules() {
    const st = ruleStats();
    return Object.entries(st).filter(([, t]) => t.score < t.n).sort((a, b) => a[1].score / a[1].n - b[1].score / b[1].n).map(([r]) => r);
  }
  function rwRuleTable() {
    const st = ruleStats();
    const rows = window.SAT_RULES.filter((r) => st[r.id]).map((r) => {
      const t = st[r.id], p = t.score / t.n;
      return `<tr><td>${esc(r.title)}</td><td><div class="bar"><i class="${lvlClass(p)}" style="width:${Math.round(p * 100)}%"></i></div></td>
        <td>${Math.round(p * 100)}%</td><td class="muted">${t.n} question${t.n === 1 ? "" : "s"}${t.slow ? `, ${t.slow} slow` : ""}</td></tr>`;
    }).join("");
    return rows ? `<h3 class="section-title">Rules</h3><div class="tablewrap"><table class="skills"><thead><tr><th>Rule</th><th>Mastery</th><th></th><th>Seen</th></tr></thead><tbody>${rows}</tbody></table></div>` : "";
  }

  function startRuleDrill(ruleId) {
    const ids = QUESTIONS.filter((q) => q.rule === ruleId && !state.disabled[q.id]).map((q) => q.id);
    if (!ids.length) return;
    startPractice({ len: Math.min(ids.length, 8), domain: "ALL", calc: "mix", onlyIds: ids, feedback: true, timed: false, coach: true,
      rule: ruleId, title: `Rule Drill: ${ruleTitle(ruleId)}` });
  }

  function progressHTML(answered) {
    if (!answered) return `<h3 class="section-title">Your progress</h3><p class="muted">Answer some questions to see your skill levels, speed, and Desmos use here.</p>`;
    let rows = "";
    for (const [dom, skills] of Object.entries(SKILLS)) {
      rows += `<tr class="dom"><td colspan="4">${esc(DOMAINS[dom])}</td></tr>`;
      for (const sk of skills) {
        const rec = state.skills[sk];
        const p = rec && rec.n ? Engine.mastery(state, sk) : null;
        rows += `<tr><td>${esc(sk)}</td>
          <td><div class="bar"><i class="${lvlClass(p)}" style="width:${p == null ? 0 : Math.round(p * 100)}%"></i></div></td>
          <td>${p == null ? '<span class="muted">not yet</span>' : `${Math.round(p * 100)}%`}</td>
          <td class="muted">${rec && rec.n ? `${rec.correct}/${rec.n} correct` : ""}</td></tr>`;
      }
    }
    const st = habitStats();
    return `
      <h3 class="section-title">Your progress</h3>
      <div class="statrow">
        <div class="stat"><div class="v">${answered}</div><div class="l">Questions answered</div></div>
        <div class="stat"><div class="v">${st.correctN ? fmtTime(st.avgCorrect) : "&mdash;"}</div><div class="l">Average time on<br>correct answers</div></div>
        <div class="stat"><div class="v">${st.slowN}</div><div class="l">Correct but slow<br>(over target)</div></div>
        ${RW ? `<div class="stat"><div class="v">${weakRules().length}</div><div class="l">Rules still costing<br>you points</div></div>`
          : `<div class="stat"><div class="v">${st.dN ? pct(st.dUsed, st.dN) + "%" : "&mdash;"}</div><div class="l">Desmos opened on<br>Desmos questions</div></div>`}
      </div>
      <p class="small muted">Chance on a hard question counts slow answers as only partly mastered, because time is points on test day.</p>
      ${RW ? rwRuleTable() : ""}
      <div class="tablewrap"><table class="skills"><thead><tr><th>Skill</th><th>Chance on a hard question</th><th></th><th>History</th></tr></thead><tbody>${rows}</tbody></table></div>`;
  }

  function habitStats() {
    let correctN = 0, correctSecs = 0, slowN = 0, dN = 0, dUsed = 0;
    for (const [id, it] of Object.entries(state.items)) {
      const q = byId[id]; if (!q) continue;
      if (it.lastCorrect && it.lastSecs != null) { correctN++; correctSecs += it.lastSecs; }
      if (it.lastSlow) slowN++;
      if (q.desmos && it.lastSecs != null) { dN++; if (it.lastCalc) dUsed++; }
    }
    return { correctN, avgCorrect: correctN ? correctSecs / correctN : 0, slowN, dN, dUsed };
  }

  function historyHTML() {
    if (!state.sessions.length) return "";
    const rows = state.sessions.slice().reverse().slice(0, 15).map((s) => {
      const all = s.modules.flatMap((m) => m.items);
      const c = all.filter((i) => i.correct).length;
      return `<tr><td>${new Date(s.date).toLocaleDateString()}</td><td>${esc(s.title)}</td><td>${c}/${all.length}</td>
        <td><button class="linkbtn" data-session="${s.id}">Review</button></td></tr>`;
    }).join("");
    return `<h3 class="section-title">Recent sessions</h3>
      <div class="tablewrap"><table class="skills"><thead><tr><th>Date</th><th>Session</th><th>Correct</th><th></th></tr></thead><tbody>${rows}</tbody></table></div>`;
  }

  // ================================================================== START
  function newSession(o) {
    return Object.assign({ id: "s" + Date.now(), started: Date.now(), idx: 0, phase: "q", done: [], used: [], moduleNo: 1, route: null,
      coach: false, pace: Engine.PACE_SEC, drill: false }, o);
  }

  function startFull(o) {
    o = o || {};
    const used = new Set();
    const qs = Engine.buildModule(state, QUESTIONS, o.harder ? "m1hard" : "m1", used);
    const name = RW ? "Reading & Writing" : "Math";
    const p = Engine.TEST === "psat" ? "PSAT " : "";
    const title = (o.testId ? `Full-Length ${p ? "PSAT" : "Test"}: ${name} Section` : `Full ${p}${name} Section`) + (o.harder ? " (harder)" : "");
    S = newSession({ kind: "full", title, harder: !!o.harder, testId: o.testId || null, timed: true, timeLeft: Engine.MODULE_SEC, feedback: false, items: qs.map(makeItem), used: [...used] });
    save();
    renderTest();
  }

  function startSet(o) {
    const used = new Set();
    const pace = o.pace === "speed" ? Engine.SPEED_PACE_SEC : Engine.PACE_SEC;
    const opts = o.focus === "DESMOS" ? { filter: (q) => q.desmos }
      : o.focus === "QUICK" ? { filter: (q) => q.domain === "SEC" || q.domain === "EXPR" } : { domain: o.focus };
    const qs = Engine.buildModule(state, QUESTIONS, "adaptive", used, null, null, o.len, Object.assign(opts, { adaptive: true }));
    if (!qs.length) { alert("No questions match those settings."); return; }
    const focus = o.focus === "ALL" ? "" : o.focus === "DESMOS" ? " · Desmos" : o.focus === "QUICK" ? " · Grammar & Expression" : ` · ${DOMAINS[o.focus]}`;
    S = newSession({ kind: "set", title: `Timed Set (${qs.length} questions${focus})`, timed: true, timeLeft: qs.length * pace, pace, coach: o.coach,
      feedback: false, items: qs.map(makeItem), used: [...used] });
    save();
    renderTest();
  }

  function startPractice(opts) {
    const used = new Set();
    const q = Engine.nextPractice(state, QUESTIONS, opts, used);
    if (!q) { alert("No questions match those settings."); return; }
    used.add(q.id);
    const label = opts.title || (opts.domain === "ALL" ? "Adaptive Practice" : `Practice: ${DOMAINS[opts.domain]}`);
    S = newSession({ kind: "practice", title: label, opts, target: opts.len, timed: opts.timed, timeLeft: opts.len * (opts.pace || Engine.PACE_SEC),
      pace: opts.pace || Engine.PACE_SEC, coach: opts.coach !== false, drill: !!opts.drill, feedback: opts.feedback, items: [makeItem(q)], used: [...used] });
    save();
    renderTest();
    if (S.drill) toggleCalc(true);
  }

  function startPlacement() {
    const n = SUBJECTS[SUBJ].placementLen;
    startPractice({ len: n, domain: "ALL", calc: "mix", feedback: false, timed: true, pace: Engine.PACE_SEC, coach: true,
      placement: true, title: "Placement Check" });
  }

  function startDrill() {
    startPractice({ len: DRILL_LEN, domain: "ALL", calc: "desmos", feedback: true, timed: false, coach: true, drill: true, title: "Desmos Speed Drill" });
  }

  function startTrouble() {
    const ids = Engine.troubleIds(state, QUESTIONS);
    if (!ids.length) return;
    startPractice({ len: Math.min(ids.length, 15), domain: "ALL", calc: "mix", onlyIds: ids, feedback: true, timed: false, coach: true, title: "Trouble Spots" });
  }

  // ================================================================== TEST SHELL
  function sectionTitle() {
    if (S.kind === "full") return `Section 1, Module ${S.moduleNo}: ${RW ? "Reading and Writing" : "Math"}`;
    return S.title;
  }
  const isModuleLike = () => S.kind === "full" || S.kind === "set";

  function buildShell() {
    stopTick();
    destroyCalc();
    app.innerHTML = `
    <div class="test" id="test">
      <header class="tbar">
        <div><div class="sectitle" id="secTitle"></div><button class="dirbtn" id="dirBtn">Directions &#9662;</button></div>
        <div class="tcenter"><div class="timer" id="timer"></div><div class="pace" id="pace"></div>${S.timed ? '<button class="btn small" id="hideBtn">Hide</button>' : ""}</div>
        <div class="tright">
          <button class="tool ${RW ? "hidden" : ""}" id="calcBtn">${ICON.calc}Calculator</button>
          <button class="tool ${RW && S.kind !== "practice" ? "hidden" : ""}" id="refBtn">${ICON.ref}${RW ? "Rules" : "Reference"}</button>
          <button class="tool" id="moreBtn">${ICON.more}More</button>
        </div>
      </header>
      <div class="tbody">
        <aside class="calc hidden" id="calcPanel">
          <div class="calchead">Desmos Graphing Calculator<span class="sp"></span><button id="calcTips">Playbook</button><button id="calcWide">Expand</button><button id="calcClose">Close</button></div>
          <div id="desmos"><div class="calcmsg">Loading calculator&hellip;</div></div>
        </aside>
        <div class="qscroll" id="qscroll"></div>
      </div>
      <footer class="tfoot">
        <div class="fname">${esc(state.name || "Student")}</div>
        <button class="qnavbtn" id="navBtn"></button>
        <div class="fbtns"><button class="btn primary" id="backBtn">Back</button><button class="btn primary" id="nextBtn">Next</button></div>
      </footer>
    </div>`;
    $("#dirBtn").onclick = showDirections;
    $("#refBtn").onclick = showReference;
    $("#moreBtn").onclick = showMore;
    $("#calcBtn").onclick = () => toggleCalc();
    $("#calcClose").onclick = () => toggleCalc(false);
    $("#calcTips").onclick = () => overlay(`<div class="pop wide"><button class="close" aria-label="Close">&times;</button><h3>Desmos Playbook</h3>${playbookHTML()}</div>`);
    $("#calcWide").onclick = () => { calcWide = !calcWide; $("#calcPanel").classList.toggle("wide", calcWide); $("#calcWide").textContent = calcWide ? "Collapse" : "Expand"; if (desmosCalc) desmosCalc.resize(); };
    if (S.timed) $("#hideBtn").onclick = () => { timerHidden = !timerHidden; updateTimer(); };
    $("#navBtn").onclick = showNavigator;
    $("#backBtn").onclick = goBack;
    $("#nextBtn").onclick = goNext;
    startTick();
  }

  function renderTest() {
    if (!$("#test")) buildShell();
    $("#secTitle").textContent = sectionTitle();
    updateTimer();
    if (S.phase === "review") return renderReviewPage();
    const item = S.items[S.idx], q = byId[item.id];
    const total = isModuleLike() ? S.items.length : S.target;
    $("#navBtn").innerHTML = `Question ${S.idx + 1} of ${total} &#9652;`;
    $("#backBtn").disabled = S.idx === 0;
    const nb = $("#nextBtn");
    nb.textContent = S.kind === "practice" && S.feedback && !item.locked ? "Check Answer" : "Next";

    if (!RW) {
      const calcAllowed = state.settings.calc !== "desmos-only" || q.desmos;
      $("#calcBtn").disabled = !calcAllowed;
      $("#calcBtn").title = calcAllowed ? "" : "Calculator is turned off for by-hand questions (Parent area setting)";
      if (!calcAllowed && calcOpen) toggleCalc(false);
      if (S.drill && !item.locked && !calcOpen) toggleCalc(true);
    }

    const showTags = S.kind === "practice" && item.locked;
    const watch = S.coach && !item.locked ? `<span class="watch" id="watch"></span>` : "";
    const hintBtn = S.drill && !item.locked && q.tip ? `<button class="btn small" id="hintBtn" ${item.hint ? "disabled" : ""}>${item.hint ? "Hint shown" : "Desmos hint"}</button>` : "";
    const head = `<div class="qhead"><span class="qnum">${S.idx + 1}</span>
      <button class="mark ${item.marked ? "on" : ""}" id="markBtn">${ICON.mark}${item.marked ? "Marked for Review" : "Mark for Review"}</button>
      <span class="sp"></span>${watch}${hintBtn}${showTags ? calcTag(q) + diffTag(q.diff) : ""}
      ${q.type === "mc" ? `<button class="abc ${crossMode ? "on" : ""}" id="abcBtn" title="Cross out answer choices">ABC</button>` : ""}</div>`;
    const hint = S.drill && item.hint && !item.locked ? `<div class="tipbox" style="margin:-8px 0 18px"><b>Hint:</b> ${q.tip}</div>` : "";
    let body;
    if (q.type === "mc") {
      const rows = item.order.map((oi, di) => {
        const orig = L[oi];
        const crossed = item.crossed.includes(orig);
        let cls = item.resp === orig ? " sel" : "";
        if (item.locked && S.feedback) cls = orig === q.answer ? " correct" : item.resp === orig ? " wrong" : "";
        if (crossed && !item.locked) cls += " crossed";
        return `<div class="crow"><button class="choice${cls}" data-o="${orig}" ${item.locked ? "disabled" : ""}><span class="letter">${L[di]}</span><span class="ctext">${q.choices[oi]}</span></button>
          ${crossMode && !item.locked ? `<button class="xout ${crossed ? "undo" : ""}" data-x="${orig}" aria-label="Cross out ${L[di]}">${crossed ? "Undo" : L[di]}</button>` : ""}</div>`;
      }).join("");
      const intro = RW && S.opts && S.opts.rule && S.idx === 0 && !item.locked ? ruleBox(S.opts.rule, true) : "";
      body = RW
        ? `<div class="qpanes"><div class="qpane passage">${q.passage}</div><div class="qpane"><div class="qcol">${head}${intro}<div class="stem rwstem">${q.stem}</div><div class="choices">${rows}</div>${feedbackHTML(item, q)}</div></div></div>`
        : `<div class="qpanes"><div class="qpane"><div class="qcol">${head}${hint}<div class="stem">${q.stem}</div><div class="choices">${rows}</div>${feedbackHTML(item, q)}</div></div></div>`;
    } else {
      body = `<div class="qpanes"><div class="qpane dirpane">${sprDirections()}</div>
        <div class="qpane"><div class="qcol">${head}${hint}<div class="stem">${q.stem}</div>
          <div class="sprbox"><input id="sprIn" inputmode="text" autocomplete="off" spellcheck="false" value="${esc(item.resp || "")}" ${item.locked ? "disabled" : ""} aria-label="Your answer">
          <div class="sprwarn" id="sprWarn"></div><div class="preview">Answer Preview: <span id="preview"></span></div></div>
          ${feedbackHTML(item, q)}</div></div></div>`;
    }
    const qs = $("#qscroll");
    qs.innerHTML = body;
    math(qs);
    qs.scrollTop = 0;
    markCalcUse();
    updateWatch();

    $("#markBtn").onclick = () => { item.marked = !item.marked; save(); renderTest(); };
    if ($("#hintBtn")) $("#hintBtn").onclick = () => { item.hint = true; save(); renderTest(); };
    if (q.type === "mc") {
      if ($("#abcBtn")) $("#abcBtn").onclick = () => { crossMode = !crossMode; renderTest(); };
      $$(".choice", qs).forEach((b) => (b.onclick = () => {
        if (item.locked) return;
        const o = b.dataset.o;
        item.crossed = item.crossed.filter((x) => x !== o);
        item.resp = item.resp === o ? null : o;
        save(); renderTest();
      }));
      $$(".xout", qs).forEach((b) => (b.onclick = () => {
        const o = b.dataset.x;
        if (item.crossed.includes(o)) item.crossed = item.crossed.filter((x) => x !== o);
        else { item.crossed.push(o); if (item.resp === o) item.resp = null; }
        save(); renderTest();
      }));
    } else {
      const inp = $("#sprIn");
      const upd = () => {
        const v = inp.value.trim();
        $("#sprWarn").textContent = v && !Engine.sprInputAllowed(v) ? "Use digits, one decimal point or fraction bar, and a leading minus sign. Max 5 characters (6 if negative)." : "";
        renderPreview(v);
      };
      inp.addEventListener("input", () => {
        const v = inp.value.trim(), max = v.startsWith("-") ? 6 : 5;
        if (v.length > max) inp.value = v.slice(0, max);
        item.resp = inp.value.trim() || null;
        save(); upd(); updatePace();
      });
      upd();
      if (!item.locked) inp.focus();
    }
  }

  function sprDirections() {
    return `<h3 style="margin-top:0">Student-produced response directions</h3>
      <ul>
        <li>If you find <b>more than one correct answer</b>, enter only one answer.</li>
        <li>You can enter up to 5 characters for a <b>positive</b> answer and up to 6 characters (including the negative sign) for a <b>negative</b> answer.</li>
        <li>If your answer is a <b>fraction</b> that doesn't fit in the space, enter the decimal equivalent.</li>
        <li>If your answer is a <b>decimal</b> that doesn't fit, enter it by truncating or rounding at the fourth digit.</li>
        <li>If your answer is a <b>mixed number</b> (such as 3&frac12;), enter it as an improper fraction (7/2) or its decimal equivalent (3.5).</li>
        <li>Don't enter <b>symbols</b> such as a percent sign, comma, or dollar sign.</li>
      </ul>
      <table class="data"><tr><th>Answer</th><th>Acceptable ways to enter</th><th>Not acceptable</th></tr>
        <tr><td>3.5</td><td>3.5, 3.50, 7/2</td><td>31/2, 3 1/2</td></tr>
        <tr><td>2/3</td><td>2/3, .6666, .6667, 0.666, 0.667</td><td>0.66, .66, 0.67, .67</td></tr>
        <tr><td>&minus;1/3</td><td>&minus;1/3, &minus;.3333, &minus;0.333</td><td>&minus;.33, &minus;0.33</td></tr></table>`;
  }

  function renderPreview(v) {
    const el = $("#preview");
    if (!el) return;
    if (!v) { el.textContent = ""; return; }
    let tex = esc(v);
    const m = v.match(/^(-?)(\d*)\/(\d*)$/);
    if (m) tex = `${m[1]}\\dfrac{${m[2] || "\\square"}}{${m[3] || "\\square"}}`;
    try { katex.render(tex, el, { throwOnError: false }); } catch (e) { el.textContent = v; }
  }

  function feedbackHTML(item, q) {
    if (!(S.kind === "practice" && S.feedback && item.locked)) return "";
    const ok = item.correct;
    const yours = item.resp == null ? "No answer." : q.type === "mc" ? `You chose ${displayLetter(item, item.resp)}.` : `You entered ${esc(item.resp)}.`;
    const key = q.type === "mc" ? `Correct answer: ${displayLetter(item, q.answer)}.` : `Correct answer: ${esc(q.answer)}.`;
    const t = target(q);
    const timeNote = item.secs > t * Engine.SLOW_FACTOR
      ? `<span class="slowtag">${fmtTime(item.secs)}: over the ${fmtTime(t)} target${ok ? ", so this counts as a trouble spot" : ""}</span>`
      : `<span class="muted">${fmtTime(item.secs)} (target ${fmtTime(t)})</span>`;
    const desmosNote = q.desmos && !item.calc ? `<div class="note" style="margin-top:10px">You didn't open Desmos on this one. It's a Desmos question, so try the strategy below next time.</div>` : "";
    return `<div class="feedback ${ok ? "ok" : "no"}"><h4>${ok ? (item.slow ? "Correct, but slow." : "Correct!") : "Not quite."}
      <span class="small" style="font-weight:500">${yours} ${key} ${timeNote}</span></h4>
      <div class="explain">${q.explain}</div>${tipBox(q)}${desmosNote}</div>`;
  }

  // ------------------------------------------------------------------ navigation
  function goBack() {
    if (S.phase === "review") { S.phase = "q"; S.idx = S.items.length - 1; save(); return renderTest(); }
    if (S.idx > 0) { S.idx--; save(); renderTest(); }
  }

  function goNext() {
    if (S.phase === "review") return confirmSubmitModule();
    const item = S.items[S.idx];
    if (S.kind === "practice") {
      if (!item.locked) {
        if (item.resp == null && !confirm("You haven't answered this question. Skip it? It will count as incorrect.")) return;
        lockAndRecord(item);
        if (S.feedback) { save(); return renderTest(); }
      }
      return practiceAdvance();
    }
    if (S.idx < S.items.length - 1) { S.idx++; save(); return renderTest(); }
    S.phase = "review"; save(); renderTest();
  }

  function lockAndRecord(item) {
    const q = byId[item.id];
    item.locked = true;
    item.correct = Engine.isCorrect(q, item.resp);
    const r = Engine.recordAnswer(state, q, item.correct, Date.now(), { secs: item.secs, calc: item.calc, hint: item.hint });
    item.slow = r.slow;
    save();   // right away, so another open tab picks up this answer instead of overwriting it
  }

  function practiceAdvance() {
    if (S.idx < S.items.length - 1) { S.idx++; save(); return renderTest(); }
    if (S.items.length >= S.target) return finishSession();
    const used = new Set(S.used);
    const q = Engine.nextPractice(state, QUESTIONS, S.opts, used);
    if (!q) return finishSession();
    S.used.push(q.id);
    S.items.push(makeItem(q));
    S.idx++;
    save(); renderTest();
  }

  function renderReviewPage() {
    $("#navBtn").innerHTML = `Check Your Work &#9652;`;
    $("#backBtn").disabled = false;
    $("#nextBtn").textContent = "Next";
    const qs = $("#qscroll");
    qs.innerHTML = `<div class="reviewpage"><h2>Check Your Work</h2>
      <p>On test day, you won't be able to move on to the next module until time expires.<br>For these questions, you can click <b>Next</b> when you're ready to move on.</p>
      <div class="pop"><h3>${esc(sectionTitle())} Questions</h3>${navLegend()}${navGrid(false)}</div></div>`;
    bindGrid(qs);
    updatePace();
  }

  function navLegend() {
    return `<div class="legend"><span>&#9660; Current</span><span><span class="gbox" style="width:18px;height:18px"></span> Unanswered</span><span><span class="gbox flag" style="width:18px;height:18px;border-style:solid"></span> For Review</span></div>`;
  }
  function navGrid(withCurrent) {
    return `<div class="grid">${S.items.map((it, i) => {
      let cls = it.resp != null ? "ans" : "";
      if (S.kind === "practice" && S.feedback && it.locked) cls = it.correct ? "ok" : "no";
      return `<button class="gbox ${cls} ${it.marked ? "flag" : ""} ${withCurrent && i === S.idx ? "cur" : ""}" data-i="${i}">${i + 1}</button>`;
    }).join("")}</div>`;
  }
  function bindGrid(el) {
    $$(".gbox[data-i]", el).forEach((b) => (b.onclick = () => { closeOverlay(); S.phase = "q"; S.idx = +b.dataset.i; save(); renderTest(); }));
  }

  function showNavigator() {
    if (S.phase === "review") return;
    const ov = overlay(`<div class="pop"><button class="close" aria-label="Close">&times;</button><h3>${esc(sectionTitle())} Questions</h3>${navLegend()}${navGrid(true)}
      ${isModuleLike() ? `<div class="center"><button class="btn" id="toReview">Go to Review Page</button></div>` : ""}</div>`, true);
    bindGrid(ov);
    if ($("#toReview", ov)) $("#toReview", ov).onclick = () => { closeOverlay(); S.phase = "review"; save(); renderTest(); };
  }

  function overlay(html, clear) {
    closeOverlay();
    const ov = document.createElement("div");
    ov.className = "overlay" + (clear ? " clear" : "");
    ov.id = "overlay";
    ov.innerHTML = html;
    ov.addEventListener("click", (e) => { if (e.target === ov || e.target.classList.contains("close")) closeOverlay(); });
    document.body.appendChild(ov);
    math(ov);
    return ov;
  }
  function closeOverlay() { const o = $("#overlay"); if (o) o.remove(); }

  function showDirections() {
    overlay(`<div class="pop"><button class="close" aria-label="Close">&times;</button><h3>Directions</h3><div class="modal-body">
      ${RW ? `<p>The questions in this section address a number of important reading and writing skills. Each question includes one or more passages, which may include a table or graph. Read each passage and question carefully, and then choose the best answer to the question based on the passage(s).</p>
      <p>All questions in this section are multiple-choice with four answer choices. Each question has a single best answer.</p>` : `
      <p>The questions in this section address a number of important math skills.</p>
      <p>Use of a calculator is permitted for all questions. A reference sheet, calculator, and these directions can be accessed throughout the test.</p>
      <p>Unless otherwise indicated:</p>
      <ul><li>All variables and expressions represent real numbers.</li>
      <li>Figures provided are drawn to scale.</li>
      <li>All figures lie in a plane.</li>
      <li>The domain of a given function \\(f\\) is the set of all real numbers \\(x\\) for which \\(f(x)\\) is a real number.</li></ul>
      <p>For <b>multiple-choice questions</b>, solve each problem and choose the correct answer from the choices provided. Each multiple-choice question has a single correct answer.</p>
      <p>For <b>student-produced response questions</b>, solve each problem and enter your answer as described in the directions shown next to the question.</p>`}
      ${S && S.coach ? `<p class="note">Pacing coach: the clock under the timer shows whether you're <b>ahead</b> or <b>behind</b> pace for the unanswered questions, and the stopwatch on each question turns amber at its target time and red when it's taking too long. Red means: make your best guess, mark it for review, and move on.</p>` : ""}
      ${S && S.kind === "practice" ? `<p class="note">Practice mode: questions are picked one at a time based on how you're doing. You can go back to earlier questions to review them, but you can't change locked answers.</p>` : ""}
      </div><div class="center"><button class="btn primary" onclick="document.getElementById('overlay').remove()">Close</button></div></div>`);
  }

  function showReference() {
    if (RW) return overlay(`<div class="pop wide"><button class="close" aria-label="Close">&times;</button><h3>Must-Know Rules</h3>${playbookHTML()}</div>`);
    overlay(`<div class="pop"><button class="close" aria-label="Close">&times;</button><h3>Reference</h3><div class="modal-body">
      <div class="refgrid">
        <div class="refcard"><b>Circle</b>\\(A=\\pi r^2\\)<br>\\(C=2\\pi r\\)</div>
        <div class="refcard"><b>Rectangle</b>\\(A=\\ell w\\)</div>
        <div class="refcard"><b>Triangle</b>\\(A=\\tfrac12 bh\\)</div>
        <div class="refcard"><b>Pythagorean theorem</b>\\(c^2=a^2+b^2\\)</div>
        <div class="refcard"><b>Special right triangles</b>\\(30^\\circ\\!\\text{-}60^\\circ\\!\\text{-}90^\\circ\\): \\(x,\\ x\\sqrt3,\\ 2x\\)<br>\\(45^\\circ\\!\\text{-}45^\\circ\\!\\text{-}90^\\circ\\): \\(s,\\ s,\\ s\\sqrt2\\)</div>
        <div class="refcard"><b>Rectangular prism</b>\\(V=\\ell wh\\)</div>
        <div class="refcard"><b>Cylinder</b>\\(V=\\pi r^2h\\)</div>
        <div class="refcard"><b>Sphere</b>\\(V=\\tfrac43\\pi r^3\\)</div>
        <div class="refcard"><b>Cone</b>\\(V=\\tfrac13\\pi r^2h\\)</div>
        <div class="refcard"><b>Pyramid</b>\\(V=\\tfrac13\\ell wh\\)</div>
      </div>
      <p>The number of degrees of arc in a circle is 360.<br>The number of radians of arc in a circle is \\(2\\pi\\).<br>The sum of the measures in degrees of the angles of a triangle is 180.</p>
      </div></div>`);
  }

  function showMore() {
    const ov = overlay(`<div class="pop" style="max-width:420px"><button class="close" aria-label="Close">&times;</button><h3>More</h3>
      <div class="modal-body" style="display:flex;flex-direction:column;gap:10px;align-items:stretch">
        <button class="btn" id="coachBtn">${S.coach ? "Turn off pacing coach" : "Turn on pacing coach"}</button>
        <button class="btn" id="saveExit">Save and exit to home</button>
        ${S.kind !== "full" ? `<button class="btn" id="endNow">End now and see results</button>` : ""}
        <p class="small muted">The timer pauses while you're away and resumes when you come back. (On the real test, the timer never pauses.)</p>
      </div></div>`);
    $("#coachBtn", ov).onclick = () => { S.coach = !S.coach; closeOverlay(); save(); renderTest(); };
    $("#saveExit", ov).onclick = () => { closeOverlay(); save(); home(); };
    if ($("#endNow", ov)) $("#endNow", ov).onclick = () => { closeOverlay(); S.kind === "set" ? submitModule() : finishSession(); };
  }

  // ------------------------------------------------------------------ timer & pacing coach
  function startTick() {
    stopTick();
    tickTimer = setInterval(tick, 1000);
  }
  function stopTick() { if (tickTimer) clearInterval(tickTimer); tickTimer = null; }
  function tick() {
    if (!S || !$("#test")) return stopTick();
    if (S.phase === "q") { const it = S.items[S.idx]; if (!it.locked) it.secs++; }
    if (S.timed) {
      S.timeLeft--;
      if (S.timeLeft <= 0) { S.timeLeft = 0; updateTimer(); return timeUp(); }
    }
    updateTimer();
    updateWatch();
    if (++tickCount % 5 === 0) save();
  }
  function updateTimer() {
    const el = $("#timer");
    if (!el || !S) return;
    if (!S.timed) { el.innerHTML = `<span class="muted small">Untimed</span>`; updatePace(); return; }
    const low = S.timeLeft <= 300;
    if (low) timerHidden = false;      // like the real test: the clock reappears for the last 5 minutes
    el.classList.toggle("low", low);
    el.innerHTML = timerHidden ? `<span class="timer-icon">&#9201;</span>` : fmtTime(S.timeLeft);
    const hb = $("#hideBtn");
    if (hb) { hb.textContent = timerHidden ? "Show" : "Hide"; hb.disabled = low; }
    updatePace();
  }
  /** Ahead/behind: time left minus the time the unanswered questions need at the target pace. */
  function updatePace() {
    const el = $("#pace");
    if (!el || !S) return;
    if (!S.coach || !S.timed || timerHidden) { el.textContent = ""; return; }
    const remaining = isModuleLike() ? S.items.filter((i) => i.resp == null).length
      : S.target - S.items.filter((i) => i.locked).length;
    // The question on screen has already used part of its budget.
    const cur = S.phase === "q" ? S.items[S.idx] : null;
    const curUsed = cur && cur.resp == null && !cur.locked ? Math.min(cur.secs, S.pace) : 0;
    const delta = S.timeLeft - (remaining * S.pace - curUsed);
    if (Math.abs(delta) < 10) { el.className = "pace ahead"; el.textContent = "● on pace"; return; }
    el.className = "pace " + (delta >= 0 ? "ahead" : "behind");
    el.textContent = `${delta >= 0 ? "▲" : "▼"} ${fmtTime(Math.abs(delta))} ${delta >= 0 ? "ahead" : "behind"}`;
  }
  /** Per-question stopwatch: amber past target, red past the slow threshold. */
  function updateWatch() {
    const el = $("#watch");
    if (!el || !S || S.phase !== "q") return;
    const it = S.items[S.idx];
    const t = isModuleLike() ? S.pace : target(byId[it.id]);
    const cls = it.secs > t * Engine.SLOW_FACTOR ? "over" : it.secs > t ? "warn" : "";
    el.className = "watch " + cls;
    el.textContent = `⏱ ${fmtTime(it.secs)} / ${fmtTime(t)}`;
    el.title = cls === "over" ? "Taking too long: guess, mark for review, and move on" : "Time on this question / target";
  }
  function timeUp() {
    stopTick();
    if (isModuleLike()) {
      alert(S.kind === "full" ? `Time's up for Module ${S.moduleNo}. Your answers have been submitted.` : "Time's up. Your answers have been submitted.");
      submitModule();
    } else {
      const it = S.items[S.idx];
      if (!it.locked) lockAndRecord(it);
      alert("Time's up for this practice set.");
      finishSession();
    }
  }

  // ------------------------------------------------------------------ calculator
  function loadDesmos() {
    if (window.Desmos) return Promise.resolve();
    if (desmosLoading) return desmosLoading;
    desmosLoading = new Promise((res, rej) => {
      const s = document.createElement("script");
      s.src = DESMOS_URL;
      s.onload = res;
      s.onerror = () => { desmosLoading = null; rej(new Error("load failed")); };
      document.head.appendChild(s);
    });
    return desmosLoading;
  }
  function markCalcUse() {
    if (calcOpen && S && S.phase === "q") {
      const it = S.items[S.idx];
      // save right away: mobile browsers may close the page before the next periodic save
      if (!it.locked && !it.calc) { it.calc = true; save(); }
    }
  }
  function toggleCalc(force) {
    calcOpen = force == null ? !calcOpen : force;
    const panel = $("#calcPanel");
    if (!panel) return;
    panel.classList.toggle("hidden", !calcOpen);
    $(".tbody").classList.toggle("calc-open", calcOpen);
    $("#calcBtn").classList.toggle("on", calcOpen);
    if (!calcOpen) return;
    markCalcUse();
    if (desmosCalc) { desmosCalc.resize(); return; }
    loadDesmos().then(() => {
      const el = $("#desmos");
      if (!el || desmosCalc) return;
      el.innerHTML = "";
      desmosCalc = Desmos.GraphingCalculator(el, { keypad: true, expressions: true, settingsMenu: true, zoomButtons: true, border: false });
    }).catch(() => {
      const el = $("#desmos");
      if (el) el.innerHTML = `<div class="calcmsg">The Desmos calculator couldn't load (it needs an internet connection).<br><br>
        You can open it in a new tab instead: <a href="https://www.desmos.com/calculator" target="_blank" rel="noopener">desmos.com/calculator</a></div>`;
    });
  }
  function destroyCalc() {
    if (desmosCalc) { try { desmosCalc.destroy(); } catch (e) { /* ignore */ } }
    desmosCalc = null; calcOpen = false; calcWide = false;
  }

  // ================================================================== MODULE FLOW
  function confirmSubmitModule() {
    const blank = S.items.filter((i) => i.resp == null).length;
    const name = S.kind === "full" ? `Module ${S.moduleNo}` : "this set";
    const msg = blank ? `You have ${blank} unanswered question${blank === 1 ? "" : "s"}. Submit ${name} anyway?` : `Submit ${name}? You won't be able to return to it.`;
    if (confirm(msg)) submitModule();
  }

  function submitModule() {
    for (const it of S.items) if (!it.locked) lockAndRecord(it);
    S.done.push({ label: S.kind === "full" ? `Module ${S.moduleNo}` : "Timed Set", route: S.route, items: S.items,
      allowed: S.kind === "full" ? Engine.MODULE_SEC : S.items.length * S.pace });
    if (S.kind === "full" && S.moduleNo === 1) {
      const used = new Set(S.used);
      S.route = Engine.route(S.items, S.harder);
      const qs = Engine.buildModule(state, QUESTIONS, S.route, used);
      S.used = [...used];
      S.moduleNo = 2;
      S.items = qs.map(makeItem);
      S.idx = 0;
      S.phase = "between";
      S.timeLeft = Engine.MODULE_SEC;
      save();
      return betweenModules();
    }
    finishSession();
  }

  function betweenModules() {
    view(`<div class="between">
      <h1>Module 1 complete</h1>
      <p>Nice work. Module 2 has ${Engine.MODULE_LEN} questions and ${Engine.MODULE_SEC / 60} minutes. On the real ${TS()}, which version of Module 2 you get depends on how you did on Module 1. You'll find out which one you got on your score report.</p>
      <p class="muted">Short on time? Save and exit now and start Module 2 later. The timer starts when you click Begin.</p>
      <p><button class="btn primary" id="beginM2">Begin Module 2</button> <button class="btn" id="reviewM1">Review Module 1 answers first</button> <button class="btn" id="laterM2">Save and exit</button></p>
      <p class="small muted">Reviewing Module 1 now doesn't use any Module 2 time. On the real ${TS()} you can't see answers until your score report, so skip it for a test-day dress rehearsal.</p></div>`);
    $("#beginM2").onclick = () => { S.phase = "q"; save(); renderTest(); };
    $("#reviewM1").onclick = reviewModule1;
    $("#laterM2").onclick = () => { save(); home(); };
  }

  function reviewModule1() {
    const m1 = S.done[0];
    const items = m1.items.map(slimItem);
    const c = items.filter((i) => i.correct).length;
    view(`<div class="page">
      <div class="hero"><div><h1>Module 1 review</h1><p><b>${c} of ${items.length}</b> correct &middot; ${c >= Engine.ROUTE_THRESHOLD ? "enough for the harder Module 2" : `${Engine.ROUTE_THRESHOLD} needed for the harder Module 2`}</p></div>
        <div><button class="btn primary" id="beginM2">Begin Module 2</button> <button class="btn" id="backBetween">Back</button></div></div>
      ${reviewListHTML([{ label: "Module 1", items }])}
      <p style="margin-top:24px"><button class="btn primary" id="beginM2b">Begin Module 2</button></p>
    </div>`);
    bindReviewList(app);
    const begin = () => { S.phase = "q"; save(); renderTest(); };
    $("#beginM2").onclick = begin; $("#beginM2b").onclick = begin;
    $("#backBetween").onclick = betweenModules;
  }

  function finishSession() {
    stopTick();
    if (S.kind === "practice") {
      const it = S.items[S.idx];
      if (it && !it.locked && it.resp != null) lockAndRecord(it);
      S.done.push({ label: "Practice", items: S.items.filter((i) => i.locked), allowed: S.timed ? S.target * S.pace : null });
    }
    const rec = {
      id: S.id, kind: S.kind, title: S.title, date: Date.now(), route: S.route, pace: S.pace, test: Engine.TEST,
      modules: S.done.map((m) => ({ label: m.label, route: m.route, allowed: m.allowed,
        items: m.items.map(slimItem) })),
    };
    if (S.opts && S.opts.placement) {
      rec.placement = Engine.applyPlacement(state, rec.modules.flatMap((m) => m.items.map((i) => ({ diff: byId[i.id].diff, correct: i.correct }))));
    }
    if (S.kind === "full") {
      rec.score = Engine.estimateScore(rec.modules.flatMap((m) => m.items.map((i) => ({ diff: byId[i.id].diff, correct: i.correct }))));
      if (S.harder) rec.harder = true;
    }
    rec.started = S.started;
    rec.stats = statsOf(subjectCtx(SUBJ), rec);
    rec.stats.level = levelOf(state);
    if (S.testId) { rec.testId = S.testId; recordTestSection(S.testId, rec); }
    state.sessions.push(rec);
    // Keep the most recent sessions in full; older ones keep their stats for the progress log.
    while (state.sessions.length > MAX_SESSIONS) {
      const old = state.sessions.shift();
      (state.history = state.history || []).push({ date: old.date, title: old.title, kind: old.kind, score: old.score, harder: old.harder,
        stats: old.stats || statsOf(subjectCtx(SUBJ), old) });
    }
    S = null;
    save();
    results(rec);
  }

  // ================================================================== RESULTS
  const routeName = (r) => (r === "top" ? "hardest" : r === "m2hard" ? "harder" : "standard");
  /** After a section of a full-length test: the break and next section, or the total. */
  function testBanner(rec) {
    const t = rec.testId && tests().find((x) => x.id === rec.testId);
    if (!t) return "";
    if (t.stage === "done" && t.total) return `<div class="scorecard testtotal"><div><div class="muted small">Full-length ${t.test === "psat" ? "PSAT/NMSQT" : "SAT"} total</div><div class="bigscore">${t.total}</div>
        <div class="muted small">likely range ${t.low}&ndash;${t.high}</div></div>
        <div style="line-height:1.7">Reading &amp; Writing: <b>${t.rw.score}</b><br>Math: <b>${t.math.score}</b><br>${t.si != null ? `National Merit Selection Index: <b>${t.si}</b> <span class="small muted">(2 &times; R&amp;W + Math) &divide; 10</span><br>` : ""}<span class="small muted">${t.harder ? "Harder-than-real-test version. " : ""}Taken ${fmtDateTime(t.started)}.</span></div></div>`;
    if (t.stage === "math" && !t.quit) return `<div class="note testnext"><b>Section 1 of 2 done.</b> On test day you'd now get a 10-minute break: stand up, drink some water, and rest your eyes.
        <span class="breakclock" id="breakClock">10:00</span><br><button class="btn primary" id="toMath">Start the Math section</button></div>`;
    return "";
  }
  function bindTestBanner(rec) {
    const b = $("#toMath");
    if (!b) return;
    b.onclick = () => { const t = activeTest(); if (t) continueTest(t); };
    const end = Date.now() + 600000;
    const tickBreak = () => { const el = $("#breakClock"); if (!el) return; el.textContent = fmtTime((end - Date.now()) / 1000); if (Date.now() < end) setTimeout(tickBreak, 1000); else el.textContent = "Break's over"; };
    tickBreak();
  }

  function results(rec) {
    if (!rec) return home();
    const all = rec.modules.flatMap((m) => m.items).filter((i) => byId[i.id]);
    const correct = all.filter((i) => i.correct).length;
    const time = all.reduce((a, i) => a + i.secs, 0);
    const allowed = rec.modules.reduce((a, m) => a + (m.allowed || 0), 0);
    const byDom = {};
    for (const i of all) {
      const q = byId[i.id];
      const d = (byDom[q.domain] = byDom[q.domain] || [0, 0]); d[0] += i.correct ? 1 : 0; d[1]++;
    }
    const domRows = Object.entries(byDom).map(([d, [c, n]]) => `<tr><td>${esc(DOMAINS[d])}</td>
      <td><div class="bar"><i class="${lvlClass(c / n)}" style="width:${pct(c, n)}%"></i></div></td><td>${c}/${n}</td></tr>`).join("");

    // timing analysis
    const slowCorrect = all.filter((i) => i.correct && Engine.isSlow(byId[i.id], i.secs));
    const sinks = all.filter((i) => i.secs > target(byId[i.id])).sort((a, b) => b.secs - a.secs).slice(0, 4);
    const lostOnWrong = all.filter((i) => !i.correct).reduce((a, i) => a + i.secs, 0);
    const numOf = (i) => all.indexOf(i) + 1;

    // Desmos analysis
    const dq = all.filter((i) => byId[i.id].desmos);
    const dUsed = dq.filter((i) => i.calc);
    const dNot = dq.filter((i) => !i.calc);
    const avg = (arr) => arr.length ? arr.reduce((a, i) => a + i.secs, 0) / arr.length : 0;
    const acc = (arr) => `${arr.filter((i) => i.correct).length}/${arr.length}`;
    const missed = dNot.filter((i) => !i.correct || Engine.isSlow(byId[i.id], i.secs));

    let header;
    if (rec.kind === "full" && rec.score) {
      const m1 = rec.modules[0], m2 = rec.modules[1];
      const c1 = m1.items.filter((i) => i.correct).length, c2 = m2 ? m2.items.filter((i) => i.correct).length : 0;
      header = `<div class="scorecard">
        <div><div class="muted small">Estimated ${rec.test === "psat" ? "PSAT" : "SAT"} ${RW ? "Reading &amp; Writing" : "Math"} score</div><div class="bigscore">${rec.score.score}</div><div class="muted small">likely range ${rec.score.low}&ndash;${rec.score.high}</div></div>
        <div class="grow" style="flex:1;min-width:240px;line-height:1.7">
          Module 1: <b>${c1}/${m1.items.length}</b><br>
          Module 2 (<b>${routeName(rec.route)}</b> version): <b>${c2}/${m2 ? m2.items.length : Engine.MODULE_LEN}</b><br>
          <span class="small muted">${rec.route !== "m2std" ? `You did well enough on Module 1 to get the ${routeName(rec.route)} Module 2, which you need for the top score range.` : `You needed ${Engine.ROUTE_THRESHOLD} correct on Module 1 for the harder Module 2. The standard Module 2 caps the score range, so Module 1 accuracy matters a lot.`}</span>
        </div></div>
        <p class="small muted">The estimate uses a statistical model of question difficulty. It's a rough guide, not an official College Board conversion.</p>
        ${testBanner(rec)}`;
    } else if (rec.placement) {
      header = `<div class="scorecard"><div><div class="muted small">Placement Check</div><div class="bigscore">${correct}/${all.length}</div></div>
        <div style="flex:1;min-width:240px;line-height:1.7">Your starting level is set, so practice now starts at the right difficulty.<br>
          Rough estimate: <b>${rangeText(rec.placement)}</b><br>
          <span class="small muted">That's a wide range because it comes from only ${all.length} questions. It narrows as you practice, and a full section gives a better estimate.</span></div></div>`;
    } else {
      header = `<div class="scorecard"><div><div class="muted small">Correct</div><div class="bigscore">${correct}/${all.length}</div></div>
        <div style="line-height:1.7">Current level: <b>${levelOf(state)}</b> on the score scale</div></div>`;
    }

    const timingCard = `<div class="card"><h2>Timing</h2>
      <p>${allowed ? `Used <b>${fmtTime(time)}</b> of <b>${fmtTime(allowed)}</b>${time < allowed ? ` (${fmtTime(allowed - time)} to spare)` : ""}.<br>` : `Total time: <b>${fmtTime(time)}</b>.<br>`}
        Average <b>${fmtTime(all.length ? time / all.length : 0)}</b> per question (${TS()} pace is ${fmtTime(Engine.PACE_SEC)}).<br>
        Correct but slow: <b>${slowCorrect.length}</b>${slowCorrect.length ? " (these will come back in Trouble Spots)" : ""}.<br>
        Time spent on questions you missed: <b>${fmtTime(lostOnWrong)}</b>.</p>
      ${sinks.length ? `<p class="small"><b>Biggest time sinks:</b> ${sinks.map((i) => `#${numOf(i)} (${fmtTime(i.secs)}${i.correct ? "" : ", missed"})`).join(", ")}.</p>` : ""}
      <p class="small muted">${sinks.length >= 3 ? `When a question passes about ${fmtTime(Engine.TARGET_SEC[3])}, guess, mark it for review, and come back if there's time. The pacing coach shows this live.` : "Nice pacing."}</p></div>`;
    let desmosCard = `<div class="card"><h2>Desmos use</h2>
      ${dq.length ? `<p>Desmos questions: opened Desmos on <b>${dUsed.length} of ${dq.length}</b>.<br>
        With Desmos: <b>${acc(dUsed)}</b> correct, avg <b>${fmtTime(avg(dUsed))}</b>.<br>
        Without Desmos: <b>${acc(dNot)}</b> correct, avg <b>${fmtTime(avg(dNot))}</b>.</p>
        ${missed.length ? `<p class="small"><b>Missed Desmos opportunities:</b> ${missed.map((i) => `#${numOf(i)}`).join(", ")}. These were Desmos questions you got wrong or answered slowly without opening the calculator. Open each one below and read its Desmos strategy.</p>` : `<p class="small">No missed Desmos opportunities. 👍</p>`}`
        : `<p class="muted">No Desmos-route questions in this session.</p>`}</div>`;

    if (RW) {
      const byRule = {};
      for (const i of all) { const r = byId[i.id].rule; const t = (byRule[r] = byRule[r] || { c: 0, n: 0, slow: 0 }); t.n++; if (i.correct) t.c++; if (i.correct && Engine.isSlow(byId[i.id], i.secs)) t.slow++; }
      const rows = Object.entries(byRule).sort((a, b) => (a[1].c / a[1].n) - (b[1].c / b[1].n));
      const weak = rows.filter(([, t]) => t.c < t.n || t.slow).map(([r]) => r);
      desmosCard = `<div class="card"><h2>By rule</h2><table class="skills"><tbody>${rows.map(([r, t]) => `<tr><td>${esc(ruleTitle(r))}</td><td>${t.c}/${t.n}${t.slow ? ` <span class="slowtag small">(${t.slow} slow)</span>` : ""}</td></tr>`).join("")}</tbody></table>
        ${weak.length ? `<p class="small"><b>Drill next:</b> ${weak.slice(0, 3).map((r) => esc(ruleTitle(r))).join(", ")}. Use Rule Drill on the home page.</p>` : `<p class="small">Every rule in this set was answered correctly and on time. 👍</p>`}</div>`;
    }
    view(`<div class="page">
      <div class="hero"><div><h1>${esc(rec.title)}: Results</h1><p>${new Date(rec.date).toLocaleString()}</p></div>
        <div><button class="btn" id="coachBtn">Get pointers from Claude</button> <button class="btn primary" id="homeBtn">Back to home</button></div></div>
      ${header}
      <div class="cards" style="margin-bottom:10px">${timingCard}${desmosCard}
        <div class="card"><h2>By domain</h2><table class="skills"><tbody>${domRows}</tbody></table></div>
      </div>
      ${reviewListHTML(rec.modules)}
    </div>`);
    $("#homeBtn").onclick = home;
    $("#coachBtn").onclick = () => showCoach(sessionSummary(rec), "this session");
    bindReviewList(app);
    bindTestBanner(rec);
  }

  /**
   * Question-by-question review with filters. Missed and skipped questions open
   * automatically, and by default only they are shown, so what went wrong is
   * visible without clicking through every question.
   */
  function reviewListHTML(modules) {
    const all = modules.flatMap((m) => m.items).filter((i) => byId[i.id]);
    const missed = all.filter((i) => !i.correct).length;
    const slow = all.filter((i) => i.correct && Engine.isSlow(byId[i.id], i.secs)).length;
    const marked = all.filter((i) => i.marked).length;
    const def = missed ? "missed" : "all";
    const fbtn = (k, label, n) => `<button class="btn small ${k === def ? "primary" : ""}" data-filter="${k}" ${n === 0 && k !== "all" ? "disabled" : ""}>${label} (${n})</button>`;
    return `<h3 class="section-title">Question review</h3>
      <div class="toolbar reviewbar">
        ${fbtn("missed", "Missed &amp; skipped", missed)}${fbtn("slow", "Correct but slow", slow)}${fbtn("marked", "Marked for review", marked)}${fbtn("all", "All", all.length)}
        <span class="sp" style="flex:1"></span><button class="linkbtn" data-expand="1">Expand all</button>&nbsp;&middot;&nbsp;<button class="linkbtn" data-expand="0">Collapse all</button>
      </div>
      <p class="small muted" id="reviewHint">${missed ? "Showing the questions you missed, with the correct answer and explanation open. Use the buttons above to see the rest." : "No missed questions. Click any question to see its full solution."} Times in red were over target.</p>
      ${modules.map((m) => `${modules.length > 1 ? `<h4 class="modhead">${esc(m.label)}${m.route ? ` (${routeName(m.route)})` : ""}</h4>` : ""}
        <div class="qlist">${m.items.map((i) => reviewItem(i, all.indexOf(i))).join("")}</div>`).join("")}`;
  }

  function bindReviewList(root) {
    const items = $$(".qitem", root);
    const apply = (k) => {
      $$("[data-filter]", root).forEach((b) => b.classList.toggle("primary", b.dataset.filter === k));
      for (const el of items) {
        const show = k === "all" || (k === "missed" && el.dataset.res !== "ok") || (k === "slow" && el.dataset.slow === "1") || (k === "marked" && el.dataset.marked === "1");
        el.classList.toggle("hidden", !show);
      }
      $$(".modhead", root).forEach((h) => { const list = h.nextElementSibling; h.classList.toggle("hidden", !$$(".qitem:not(.hidden)", list).length); });
      const hint = $("#reviewHint", root);
      if (hint) hint.textContent = ({ missed: "Showing the questions you missed or skipped, with the correct answer and explanation open.",
        slow: "Showing questions you got right but slower than the target time; each has the faster route.",
        marked: "Showing the questions you marked for review during the test.",
        all: "Showing every question. Missed ones are open; click any other to see its solution." })[k] + " Times in red were over target.";
    };
    $$("[data-filter]", root).forEach((b) => (b.onclick = () => apply(b.dataset.filter)));
    $$("[data-expand]", root).forEach((b) => (b.onclick = () => items.forEach((el) => { if (!el.classList.contains("hidden")) el.open = b.dataset.expand === "1"; })));
    const def = $("[data-filter].primary", root);
    if (def) apply(def.dataset.filter);
  }

  function reviewItem(i, n) {
    const q = byId[i.id];
    if (!q) return "";
    const res = i.resp == null ? "skip" : i.correct ? "ok" : "no";
    const order = i.order || [0, 1, 2, 3];
    const it = { order };
    const yours = i.resp == null ? "&mdash;" : q.type === "mc" ? displayLetter(it, i.resp) : esc(i.resp);
    const key = q.type === "mc" ? displayLetter(it, q.answer) : esc(q.answer);
    const over = i.secs > target(q);
    const choices = q.type === "mc" ? `<div class="choices">${order.map((oi, di) => {
      const o = L[oi];
      const cls = o === q.answer ? " correct" : o === i.resp ? " wrong" : "";
      return `<div class="crow"><div class="choice${cls}"><span class="letter">${L[di]}</span><span class="ctext">${q.choices[oi]}</span></div></div>`;
    }).join("")}</div>` : "";
    const slowOk = i.correct && Engine.isSlow(q, i.secs);
    const choiceText = (o) => q.choices[L.indexOf(o)].replace(/<[^>]+>/g, "").trim();
    let wrong = "";
    if (i.resp == null) wrong = `You left this blank. The correct answer is <b>${key}</b>.`;
    else if (!i.correct) wrong = q.type === "mc"
      ? `You chose <b>${yours}</b> (${esc(choiceText(i.resp).slice(0, 90))}), but the correct answer is <b>${key}</b> (${esc(choiceText(q.answer).slice(0, 90))}).`
      : `You entered <b>${yours}</b>, but the correct answer is <b>${key}</b>.`;
    else if (slowOk) wrong = `Correct, but it took ${fmtTime(i.secs)} against a ${fmtTime(target(q))} target.${q.tip ? " The faster route is below." : ""}`;
    const flags = `${i.marked ? '<span class="tag">marked</span>' : ""}${i.calc ? '<span class="tag">used Desmos</span>' : ""}${i.hint ? '<span class="tag">hint</span>' : ""}${q.desmos && !i.calc && (!i.correct || Engine.isSlow(q, i.secs)) ? '<span class="tag warn">Desmos would help</span>' : ""}`;
    return `<details class="qitem" data-res="${res}" data-slow="${slowOk ? 1 : 0}" data-marked="${i.marked ? 1 : 0}" ${res !== "ok" ? "open" : ""}><summary><span class="muted">${n + 1}</span><span class="res ${res}">${res === "ok" ? "&#10003;" : res === "no" ? "&#10007;" : "&ndash;"}</span>
      <span class="meta">${esc(q.skill)} ${calcTag(q)} ${diffTag(q.diff)} ${flags}</span><span class="small ${over ? "slowtime" : "muted"}">${fmtTime(i.secs)}</span></summary>
      <div class="body">${wrong ? `<div class="whatwrong ${res === "ok" ? "slow" : ""}">${wrong}</div>` : ""}${RW ? `<div class="passage-r">${q.passage}</div>` : ""}<div class="stem">${q.stem}</div>${choices}
        <div class="answers"><span>Your answer: <b>${yours}</b></span><span>Correct answer: <b>${key}</b></span><span>Time: ${fmtTime(i.secs)} (target ${fmtTime(target(q))})</span><span class="muted">${q.id}</span></div>
        <div class="explain">${q.explain}</div>${tipBox(q)}</div></details>`;
  }

  // ================================================================== COACHING SUMMARY
  // Plain-text summaries meant to be pasted into a chat with Claude for focused pointers.
  // They include question IDs (so a Claude session with this repository can look up every
  // question) plus enough text to make sense on their own in any Claude chat.
  function plain(h, max) {
    const d = document.createElement("textarea");
    d.innerHTML = String(h || "").replace(/<svg[\s\S]*?<\/svg>/gi, " [figure] ")
      .replace(/<table[^>]*>/gi, " [table: ").replace(/<\/table>/gi, "] ")        // tables stay readable: cells "|", rows ";"
      .replace(/<\/t[dh]>\s*(?=<t[dh])/gi, " | ").replace(/<\/tr>\s*(?=<tr)/gi, "; ")
      .replace(/<(tr|p|li|br|div)[^>]*>/gi, " ").replace(/<[^>]+>/g, "");
    let t = d.value.replace(/\\[()[\]]/g, "").replace(/\\lt(?![a-zA-Z])/g, "<").replace(/\\gt(?![a-zA-Z])/g, ">").replace(/\\le(?![a-zA-Z])/g, "≤").replace(/\\ge(?![a-zA-Z])/g, "≥")
      .replace(/\{,\}/g, ",").replace(/\\(?:tfrac|dfrac)/g, "\\frac").replace(/\s+/g, " ").trim();
    if (max && t.length > max) t = t.slice(0, max - 1) + "…";
    return t;
  }

  /**
   * Everything a summary needs about one subject for the current student: the saved state,
   * the question bank, and the subject's timing targets. The other subject's bank is loaded
   * on demand (see loadBank), so both subjects can go into one summary from either page.
   */
  function subjectCtx(subj) {
    if (subj === SUBJ) return { subj, rw: RW, cfg: SUBJECTS[subj], state, byId, domains: DOMAINS, rules: RULES, questions: QUESTIONS };
    const bank = window.SAT_BANKS && window.SAT_BANKS[subj];
    const st = readState(profiles.current, subj);
    if (!bank || !st) return null;
    return { subj, rw: subj === "rw", cfg: SUBJECTS[subj], state: st, byId: Object.fromEntries(bank.questions.map((q) => [q.id, q])),
      domains: bank.domains, rules: Object.fromEntries((bank.rules || []).map((r) => [r.id, r])), questions: bank.questions };
  }
  function loadBank(subj) {
    if (subj === SUBJ || (window.SAT_BANKS && window.SAT_BANKS[subj])) return Promise.resolve();
    return new Promise((resolve) => {
      window.SAT_BANK_LAZY = true;        // register the bank without replacing this page's globals
      const el = document.createElement("script");
      el.src = SUBJECTS[subj].bank;
      el.onload = el.onerror = () => resolve();
      document.head.appendChild(el);
    });
  }
  const slowIn = (c, q, secs) => secs != null && secs > c.cfg.target[q.diff] * Engine.SLOW_FACTOR;
  const choiceOf = (q, letter) => (q.type === "mc" ? plain(q.choices[L.indexOf(letter)], 120) : letter);
  function levelLine(c) {
    const st = c.state, b = st.settings.baseline, pl = st.settings.placement;
    return `Preparing for: ${TN()}. Latest official ${c.cfg.name} score (SAT or PSAT): ${b == null ? "none yet" : b}.` +
      (pl ? ` Placement Check estimate: ${rangeText(pl)}.` : "") + ` App's current estimate: ${levelOf(st, c.subj)}.`;
  }

  /** Lines for one session: a header and every question, with details for misses and slow answers. */
  function sessionLines(c, rec, label) {
    const all = rec.modules.flatMap((m) => m.items).filter((i) => c.byId[i.id]);
    const correct = all.filter((i) => i.correct).length;
    const time = all.reduce((a, i) => a + i.secs, 0);
    const allowed = rec.modules.reduce((a, m) => a + (m.allowed || 0), 0);
    const out = [];
    out.push(`${label}: ${rec.title}, finished ${fmtDateTime(rec.date)}. Correct: ${correct}/${all.length}.` +
      (rec.score ? ` Estimated score ${rec.score.score} (range ${rec.score.low}-${rec.score.high}), Module 2 ${routeName(rec.route)} version${rec.harder ? ", harder-than-real-test section" : ""}.` : "") +
      (rec.placement ? ` Placement estimate ${rangeText(rec.placement)}.` : ""));
    out.push(`Time: ${fmtTime(time)} used${allowed ? ` of ${fmtTime(allowed)} allowed` : ""}; average ${fmtTime(all.length ? time / all.length : 0)} per question (${TS()} pace ${fmtTime(c.cfg.pace)}).`);
    const byDom = {};
    for (const i of all) { const d = (byDom[c.byId[i.id].domain] = byDom[c.byId[i.id].domain] || [0, 0]); d[1]++; if (i.correct) d[0]++; }
    out.push("By domain: " + Object.entries(byDom).map(([d, [k, n]]) => `${c.domains[d]} ${k}/${n}`).join("; ") + ".");
    if (!c.rw) {
      const dq = all.filter((i) => c.byId[i.id].desmos);
      if (dq.length) out.push(`Desmos: opened on ${dq.filter((i) => i.calc).length} of ${dq.length} Desmos-route questions.`);
    }
    out.push("Question by question (number. result | ID | skill | difficulty | " + (c.rw ? "rule" : "route") + " | time vs target | notes):");
    all.forEach((i, n) => {
      const q = c.byId[i.id];
      const slow = i.correct && slowIn(c, q, i.secs);
      const res = i.resp == null ? "SKIPPED" : i.correct ? (slow ? "correct but slow" : "correct") : "WRONG";
      const notes = [i.marked ? "marked for review" : "", i.hint ? "used hint" : "", !c.rw && i.calc ? "used Desmos" : "", !c.rw && q.desmos && !i.calc ? "no Desmos" : ""].filter(Boolean).join(", ");
      const rule = c.rw ? ((c.rules[q.rule] || {}).title || q.rule) : q.desmos ? "Desmos" : "by hand";
      out.push(`${n + 1}. ${res} | ${q.id} | ${q.skill} | ${Engine.DIFF_NAME[q.diff]} | ${rule} | ${fmtTime(i.secs)} vs ${fmtTime(c.cfg.target[q.diff])}${notes ? " | " + notes : ""}`);
      if (!i.correct || slow) {
        if (c.rw) out.push(`   Passage: ${plain(q.passage, 320)}`);
        out.push(`   Question: ${plain(q.stem, c.rw ? 160 : 450)}`);
        if (!i.correct) {
          out.push(`   Answer given: ${i.resp == null ? "(blank)" : choiceOf(q, i.resp)} | Correct: ${choiceOf(q, q.answer)}`);
          out.push(`   App's explanation: ${plain(q.explain, 300)}`);
        }
      }
    });
    return out;
  }

  /** Lines describing a subject's overall progress (skills, rules, trouble spots). */
  function progressLines(c) {
    const st = c.state;
    const answered = Object.values(st.items).reduce((a, it) => a + it.n, 0);
    let correctN = 0, correctSecs = 0, slowN = 0, dN = 0, dUsed = 0;
    for (const [id, it] of Object.entries(st.items)) {
      const q = c.byId[id]; if (!q) continue;
      if (it.lastCorrect && it.lastSecs != null) { correctN++; correctSecs += it.lastSecs; }
      if (it.lastSlow) slowN++;
      if (q.desmos && it.lastSecs != null) { dN++; if (it.lastCalc) dUsed++; }
    }
    const out = [levelLine(c) + ` Questions answered: ${answered}.`];
    out.push(`Average time on correct answers: ${correctN ? fmtTime(correctSecs / correctN) : "n/a"} (${TS()} pace ${fmtTime(c.cfg.pace)}). Correct-but-slow questions: ${slowN}.` +
      (!c.rw && dN ? ` Desmos opened on ${pct(dUsed, dN)}% of Desmos-route questions.` : ""));
    const skills = Object.entries(st.skills).filter(([, r]) => r.n).map(([sk, r]) => [sk, Engine.mastery(st, sk), r]).sort((a, b) => a[1] - b[1]);
    if (skills.length) {
      out.push("Skills, weakest first (chance on a hard question | correct/attempted):");
      for (const [sk, p, r] of skills) out.push(`- ${sk}: ${Math.round(p * 100)}% | ${r.correct}/${r.n}`);
    }
    if (c.rw) {
      const rs = {};
      for (const [id, it] of Object.entries(st.items)) {
        const q = c.byId[id]; if (!q || !q.rule) continue;
        const t = (rs[q.rule] = rs[q.rule] || { n: 0, score: 0, slow: 0 });
        t.n++; t.score += it.lastCorrect ? (it.lastSlow ? 0.5 : 1) : 0; if (it.lastSlow) t.slow++;
      }
      const rows = Object.entries(rs).map(([id, t]) => [(c.rules[id] || {}).title || id, t.score / t.n, t]).sort((a, b) => a[1] - b[1]);
      if (rows.length) {
        out.push("Rules, weakest first (mastery | questions seen | slow):");
        for (const [t, p, r] of rows) out.push(`- ${t}: ${Math.round(p * 100)}% | ${r.n} | ${r.slow}`);
      }
    }
    const trouble = Engine.troubleIds(st, c.questions);
    out.push(`Trouble spots (missed, slow, or needed a hint), ${trouble.length}: ${trouble.slice(0, 40).join(", ")}${trouble.length > 40 ? ", …" : ""}`);
    return out;
  }

  /**
   * Compact stats for one session, kept with it (and kept after the question-by-question
   * record is trimmed) so the progress log can show the whole history.
   */
  function statsOf(c, rec) {
    if (rec.stats) return rec.stats;
    const all = rec.modules.flatMap((m) => m.items).filter((i) => c.byId[i.id]);
    const st = { n: all.length, correct: 0, hardN: 0, hardC: 0, secs: 0, tsecs: 0, slow: 0 };
    for (const i of all) {
      const q = c.byId[i.id];
      st.secs += i.secs || 0; st.tsecs += c.cfg.target[q.diff];
      if (i.correct) st.correct++;
      if (q.diff >= 2) { st.hardN++; if (i.correct) st.hardC++; }
      if (i.correct && slowIn(c, q, i.secs)) st.slow++;
    }
    return st;
  }

  /** Every session ever (trimmed history plus kept sessions), oldest first, with stats. */
  function allSessions(c) {
    return [...(c.state.history || []), ...c.state.sessions].map((r) => Object.assign({}, r, { stats: statsOf(c, r) })).sort((a, b) => a.date - b.date);
  }

  /** The progress log: one line per week, so the arc of improvement is visible over months. */
  function weeklyLog(c) {
    const weeks = new Map();
    for (const r of allSessions(c)) {
      const d = new Date(r.date); d.setHours(0, 0, 0, 0); d.setDate(d.getDate() - ((d.getDay() + 6) % 7));   // Monday
      const w = weeks.get(+d) || { start: +d, sessions: 0, n: 0, correct: 0, hardN: 0, hardC: 0, secs: 0, tsecs: 0, slow: 0, level: null, full: [] };
      const st = r.stats;
      w.sessions++; for (const k of ["n", "correct", "hardN", "hardC", "secs", "tsecs", "slow"]) w[k] += st[k] || 0;
      if (st.level != null) w.level = st.level;
      if (r.score) w.full.push(r.score.score + (r.harder ? " (harder)" : ""));
      weeks.set(+d, w);
    }
    return [...weeks.values()].sort((a, b) => a.start - b.start);
  }
  const weekLine = (w) => `- Week of ${new Date(w.start).toLocaleDateString()}: ${w.sessions} session${w.sessions === 1 ? "" : "s"}, ${w.n} questions, ` +
    `${pct(w.correct, w.n)}% correct (Hard/Very hard: ${w.hardN ? `${pct(w.hardC, w.hardN)}% of ${w.hardN}` : "none"}), ` +
    `time ${w.tsecs ? pct(w.secs, w.tsecs) : 0}% of target, ${w.slow} correct but slow` +
    (w.level != null ? `, level at week's end ${w.level}` : "") + (w.full.length ? `; full section ${w.full.join(", ")}` : "") + ".";

  /** Lines for every full section ever taken in one subject. */
  function fullLines(c) {
    const full = allSessions(c).filter((r) => r.score);
    return full.length ? ["Full sections (all, oldest first):", ...full.map((r) => `- ${fmtDateTime(r.date)}: ${r.score.score} (range ${r.score.low}-${r.score.high})` +
      `${r.route ? `, Module 2 ${routeName(r.route)} version` : ""}${r.harder ? ", harder-than-real-test version" : ""}${r.testId ? ", part of a full-length test" : ""}`)] : ["Full sections: none yet."];
  }
  function testLines() {
    const done = tests().filter((t) => t.stage === "done" && t.total);
    return done.length ? ["Full-length practice tests (both sections, oldest first):", ...done.map((t) =>
      `- ${fmtDateTime(t.started)}: total ${t.total} (range ${t.low}-${t.high}) = Reading & Writing ${t.rw.score} + Math ${t.math.score}${t.si != null ? `, National Merit Selection Index ${t.si}` : ""}${t.test === "psat" ? " (PSAT/NMSQT)" : ""}${t.harder ? ", harder version" : ""}`)]
      : ["Full-length practice tests: none yet."];
  }

  function coachRequest(subjs, multi) {
    const both = subjs.length > 1, m = subjs.includes("math"), r = subjs.includes("rw");
    const asks = [
      `${both ? "For each subject, the" : "The"} 2-3 patterns behind my mistakes and slow answers (concepts, traps, or habits), citing ${multi ? "the session and question number or the question ID" : "question numbers"}.`,
      "What has improved over time, what keeps recurring, and what is new, based on the weekly progress log and the full sections.",
      m ? "Math: where Desmos would have been faster, and one Desmos habit to build." : "",
      r ? "Reading & Writing: which rules to drill next, and the one trap I keep falling for." : "",
      "A pacing fix, if timing cost me points.",
      (() => { const d = daysUntil(profile().testDate); return d != null && d > 0 ? `My test is ${d} days away: how to use that time (what to work on now, when to take full-length practice tests, and what to do in the last week).` : ""; })(),
      profile().target ? `Whether my goal of ${profile().target} looks realistic from these results, and what has to improve to reach it.` : "",
      both ? "A plan for my next few practice sessions in the app: which mode, length, and focus, and how to split time between Math and Reading & Writing."
        : "Exactly what to practice next in the app (which mode, length, and focus).",
    ].filter(Boolean);
    return `Please act as my ${TN()} ${both ? "Math and Reading & Writing" : SUBJECTS[subjs[0]].name} coach. ` +
      `Focus first on my most recent sessions (listed newest first), but use my whole history (the weekly progress log, all full sections, and my overall skill levels) ` +
      `to judge which problems are current and which I've already fixed. Give me focused pointers:\n` +
      asks.map((a, k) => `${k + 1}. ${a}`).join("\n") + "\nKeep it short and specific.";
  }

  /** Days from today to a yyyy-mm-dd date (local time), or null. */
  const daysUntil = (iso) => {
    if (!iso) return null;
    const [y, m, d] = iso.split("-").map(Number);
    const t = new Date(); t.setHours(0, 0, 0, 0);
    return Math.round((new Date(y, m - 1, d) - t) / 86400000);
  };
  /**
   * What a coach needs to know before reading the results: the student's goal and timeline, the
   * test's format, and what the app's modes, labels, and notes mean (so the plan can name them).
   */
  function contextLines(subjs) {
    const pr = profile(), psat = Engine.TEST === "psat";
    const days = daysUntil(pr.testDate);
    const lvl = {};
    for (const s of ["math", "rw"]) { const c = subjectCtx(s); if (c) lvl[s] = { off: c.state.settings.baseline, est: levelOf(c.state, s) }; }
    const scoreBits = ["math", "rw"].filter((s) => lvl[s]).map((s) =>
      `${SUBJECTS[s].name}: latest official ${lvl[s].off ?? "none yet"}, app's estimate ${lvl[s].est}`);
    const est = lvl.math && lvl.rw ? lvl.math.est + lvl.rw.est : null;
    return [
      "WHAT THIS IS",
      `I'm a high school student preparing for the ${TN()}, and I practice with an app that adapts to my level. This is my practice record from that app, copied for you. ` +
        "Please read it as my coach: find the patterns behind my mistakes and slow answers, tell me what to fix first, and give me a plan of practice in the app that moves me toward my goal by test day. " +
        "My specific questions are at the end.",
      ...(psat ? ["For high school juniors, the PSAT/NMSQT is also the qualifying test for the National Merit Scholarship Program, which uses the Selection Index below."] : []),
      "",
      "ABOUT ME",
      `- Preparing for: ${TN()}.` + (pr.testDate ? ` Test date: ${new Date(pr.testDate + "T12:00").toLocaleDateString(undefined, { weekday: "short", month: "short", day: "numeric", year: "numeric" })}${days != null ? ` (${days > 0 ? days + " days away" : days === 0 ? "today" : Math.abs(days) + " days ago"})` : ""}.` : " Test date: not set."),
      `- Goal: ${pr.target ? `a total of ${pr.target}` : "not set"}.` + (est ? ` The app's current estimates add up to about ${est}${psat && lvl.math && lvl.rw ? ` (Selection Index about ${Engine.selectionIndex(lvl.rw.est, lvl.math.est)})` : ""}.` : ""),
      ...(scoreBits.length ? [`- Scores: ${scoreBits.join("; ")}.`] : []),
      "",
      "ABOUT THE TEST",
      `- ${TN()}: Reading & Writing (2 modules of 27 questions, 32 minutes each), then Math (2 modules of 22 questions, 35 minutes each). Each section's Module 2 is harder or easier depending on Module 1. ` +
        `Desmos and a reference sheet are built in for all of Math. No penalty for guessing. Each section is scored ${Engine.SCORE_MIN}-${Engine.SCORE_MAX}` +
        (psat ? "; the National Merit Selection Index is (2 x Reading & Writing + Math) / 10, from 48 to 228." : "."),
      ...(psat ? ["- The PSAT/NMSQT leaves out some SAT topics (circles, radians, and a few others), so the app skips them for me."] : []),
      "",
      "ABOUT THE APP (so your plan can name its modes)",
      "- Modes: Timed Set (11 questions at test pace; difficulty follows my level in each area), Focus Set (11 questions on my 3 weakest skills; missed and slow questions come back first), " +
        "Adaptive Practice (feedback after every question; timed or untimed), Trouble Spots (redo missed and slow questions), full section (2 modules routed like the real test), " +
        "full-length test (both sections with a break), Math: Desmos Speed Drill and Desmos Playbook; Reading & Writing: Must-Know Rules and Rule Drill.",
      `- Difficulty labels: Easy and Medium match College Board's labels; Hard and Very hard split College Board's Hard. Target times in Math: ${["0:45", "1:00", "1:30", "2:00"].join(", ")} for Easy to Very hard; ` +
        "Reading & Writing: 0:40, 0:45, 1:05, 1:25. “Correct but slow” means more than 30% over the target; it counts as only partly mastered.",
      "- Math route: “Desmos” marks questions where graphing is the fastest route; “no Desmos” means I didn't open the calculator on one of them. Question IDs are the app's own.",
      "- “Chance on a hard question” is the app's estimate of how often I'd get a typical Hard question in that skill right. Score estimates come from a statistical model: a rough guide, not an official score.",
    ];
  }

  /** The history every summary carries: overall levels, the weekly log, and full sections. */
  function historyLines(c) {
    const out = ["Overall, across all practice:", ...progressLines(c), "", "Progress log (all practice ever, by week, oldest first):"];
    const log = weeklyLog(c);
    out.push(...(log.length ? log.map(weekLine) : ["- No sessions yet."]), "", ...fullLines(c));
    return out;
  }

  /** Summary of one session (the button on a results page), with the history for context. */
  function sessionSummary(rec) {
    const c = subjectCtx(SUBJ);
    const out = [`${TN()} ${c.cfg.name} practice results for ${profile().name} (from the PSAT & SAT practice app), made ${fmtDateTime(Date.now())}.`, "", ...contextLines([SUBJ]), "", levelLine(c), ""];
    out.push(...sessionLines(c, rec, "Most recent session"));
    out.push("", ...historyLines(c));
    out.push("", coachRequest([SUBJ], false));
    return out.join("\n");
  }

  const RANGE_TEXT = { new: "sessions since the last summary", 7: "the last 7 days", 30: "the last 30 days", all: "all saved sessions" };
  /**
   * One summary for one or both subjects: the chosen sessions in detail (newest first), plus
   * the whole history (weekly progress log, every full section and full-length test), so
   * Claude can weigh recent work most but see the long-term arc.
   */
  async function buildCombined(range, which) {
    const subjs = which === "both" ? ["math", "rw"] : [which];
    await Promise.all(subjs.map(loadBank));
    const now = Date.now();
    const since = (c) => range === "new" ? (c.state.coachMark || 0) : range === "all" ? 0 : now - (+range) * 86400000;
    const out = [`${TN()} practice summary for ${profile().name} (from the PSAT & SAT practice app), made ${fmtDateTime(now)}.`,
      "", ...contextLines(subjs), "",
      `Sessions in detail: ${RANGE_TEXT[range]}, newest first. History: everything, for ${subjs.map((x) => SUBJECTS[x].name).join(" and ")}.`];
    if (subjs.length > 1) out.push("", ...testLines());
    const used = [];
    let nSessions = 0;
    const MAX_DETAIL = 25;
    for (const subj of subjs) {
      const c = subjectCtx(subj);
      const NAME = SUBJECTS[subj].name;
      out.push("", `==================== ${NAME.toUpperCase()} ====================`);
      if (!c || (!c.state.sessions.length && !(c.state.history || []).length)) { out.push(`No ${NAME} practice yet.`); continue; }
      used.push(c);
      const recs = c.state.sessions.filter((r) => r.date > since(c)).reverse();     // newest first
      nSessions += recs.length;
      const base = (c.state.history || []).length;
      const num = (r) => base + c.state.sessions.indexOf(r) + 1;
      out.push(`Sessions in this summary: ${recs.length}.`);
      recs.slice(0, MAX_DETAIL).forEach((r, k) => { out.push(""); out.push(...sessionLines(c, r, `${NAME} session ${num(r)}${k === 0 ? " (most recent)" : ""}`)); });
      if (recs.length > MAX_DETAIL) {
        out.push("", `Earlier sessions in this period (results only; the latest ${MAX_DETAIL} are above in full):`);
        for (const r of recs.slice(MAX_DETAIL)) { const st = statsOf(c, r); out.push(`- ${NAME} session ${num(r)}, ${fmtDateTime(r.date)}, ${r.title}: ${st.correct}/${st.n}`); }
      }
      out.push("", ...historyLines(c));
    }
    out.push("", coachRequest(subjs, true));
    const mark = () => {
      for (const c of used) {
        if (c.subj === SUBJ) { state.coachMark = now; save(); }
        else { c.state.coachMark = now; writeJSON(storeKey(profiles.current, c.subj), c.state); }
      }
    };
    showCoach(out.join("\n"), `${nSessions} session${nSessions === 1 ? "" : "s"} (${RANGE_TEXT[range]}) plus the full history`, mark);
  }

  function showCoach(text, what, onTaken) {
    const canShare = typeof navigator.share === "function";
    const taken = () => { if (onTaken) onTaken(); };
    const ov = overlay(`<div class="pop wide"><button class="close" aria-label="Close">&times;</button><h3>Get pointers from Claude</h3>
      <div class="modal-body">
        <p>Copy this summary of ${esc(what)} and paste it into a chat with Claude (claude.ai or the Claude app). It lists every question with your answer, the correct answer, and your time, plus a dated week-by-week progress log, and asks for focused pointers.</p>
        <textarea id="coachText" readonly rows="14" class="coachtext">${esc(text)}</textarea>
        <div style="display:flex;gap:10px;flex-wrap:wrap;margin-top:10px">
          <button class="btn primary" id="copyCoach">Copy summary</button>
          ${canShare ? `<button class="btn" id="shareCoach">Share…</button>` : ""}
          <button class="btn" id="dlCoach">Download as a file</button>
          <span class="small muted" id="copyMsg"></span>
        </div>
        <p class="small muted">Tip: pasting it into the Claude Code session that built this app gives the most specific advice, because it can open each question by its ID. Nothing is sent anywhere until you paste it yourself.</p>
      </div></div>`);
    $("#copyCoach", ov).onclick = async () => {
      const ta = $("#coachText", ov);
      try { await navigator.clipboard.writeText(text); $("#copyMsg", ov).textContent = "Copied. Now paste it into Claude."; }
      catch (e) { ta.focus(); ta.select(); $("#copyMsg", ov).textContent = "Selected. Press Ctrl/Cmd+C (or tap Copy) to copy."; }
      taken();
    };
    if (canShare) $("#shareCoach", ov).onclick = () => { navigator.share({ title: `${TS()} practice results`, text }).catch(() => {}); taken(); };
    $("#dlCoach", ov).onclick = () => {
      const a = document.createElement("a");
      a.href = URL.createObjectURL(new Blob([text], { type: "text/plain" }));
      const d = new Date(), z = (v) => String(v).padStart(2, "0");
      a.download = `sat-pointers-${fileSlug(profile().name)}-${d.getFullYear()}-${z(d.getMonth() + 1)}-${z(d.getDate())}-${z(d.getHours())}${z(d.getMinutes())}.txt`;
      a.click();
      $("#copyMsg", ov).textContent = "Downloaded. Attach or paste the file into a chat with Claude.";
      taken();
    };
  }
  const fileSlug = (n) => String(n || "student").toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "") || "student";

  // ================================================================== DESMOS PLAYBOOK
  function rwPlaybookHTML() {
    const groups = {};
    for (const r of window.SAT_RULES) (groups[r.group] = groups[r.group] || []).push(r);
    const counts = {};
    for (const q of QUESTIONS) counts[q.rule] = (counts[q.rule] || 0) + 1;
    return `<div class="playbook">
      <p class="note"><b>Where the points are near the top of the scale:</b> about half of each module is grammar, transitions, and notes questions. Those are pure rules, and you can get every one of them right in under 40 seconds. Learn the first 13 rules cold, then use the time you save on the reading questions.</p>
      ${Object.entries(groups).map(([g, rs]) => `<h3 class="pbgroup">${esc(g)}</h3>${rs.map((r) => `<div class="pb"><h4>${r.title} <span class="tag">${r.freq}</span></h4>
        <p>${r.rule}</p><p class="ex"><b>Example:</b> ${r.example}</p><p class="trap"><b>Trap:</b> ${r.trap}</p>
        ${counts[r.id] ? `<button class="btn small drillrule" data-rule="${r.id}">Drill this rule (${counts[r.id]})</button>` : ""}</div>`).join("")}`).join("")}
    </div>`;
  }

  function playbookHTML() {
    if (RW) return rwPlaybookHTML();
    const card = (t, body) => `<div class="pb"><h4>${t}</h4>${body}</div>`;
    return `<div class="playbook">
      <p class="note"><b>The rule for the top score band:</b> on every question, ask in the first 10 seconds, &ldquo;Can I graph this?&rdquo; If the question says <em>how many solutions</em>, <em>for what value of k</em>, <em>maximum/minimum</em>, <em>intersect</em>, <em>best fit</em>, or has messy decimals, the answer is almost always yes.</p>
      ${card("1. Solve any equation in one variable", `<p>Type the whole equation, like <code>(3x-5)/4-(x+1)/6=x/3+2</code>. Desmos draws a vertical line at each solution; click it. Or graph each side as <code>y=</code> and click the intersections. Extraneous solutions (from square roots or fractions) simply don't appear.</p>`)}
      ${card("2. Systems of equations", `<p>Type both equations and click the gray intersection point. This works for messy decimals, fractions, circles, and parabolas. When a question asks for <code>x+y</code> or <code>xy</code>, read the point and combine.</p>`)}
      ${card("3. Sliders for unknown constants", `<p>When a constant like \\(k\\) or \\(c\\) is unknown, type it as a letter and click <b>add slider</b>. Then drag to make the condition happen: the line <em>just touches</em> the parabola (tangent, one solution), the lines become <em>parallel</em> (no solution), or the curve passes through a given point. Set the slider's range and step by clicking its endpoints.</p>`)}
      ${card("4. Counting solutions", `<p>Graph both sides and count intersections, or graph <code>y=left−right</code> and count \\(x\\)-intercepts. <b>Always zoom out once</b>: a third crossing (like the one near \\(-0.77\\) for \\(2^x=x^2\\)) is easy to miss.</p>`)}
      ${card("5. Maximum and minimum", `<p>Click the vertex or turning point: Desmos labels it. To limit the domain, add braces: <code>f(x)=2x^3-3x^2-12x+7 {0≤x≤5}</code>. For the max of \\(f(x)-g(x)\\), define both functions and graph <code>y=f(x)-g(x)</code>.</p>`)}
      ${card("6. Regression from a table", `<p>Add a table (the <b>+</b> button, then <b>table</b>), enter the data as \\(x_1, y_1\\), then type a model with <code>~</code>:</p>
        <ul><li><code>y_1 ~ m x_1 + b</code> (linear)</li><li><code>y_1 ~ a x_1^2 + b x_1 + c</code> (quadratic)</li><li><code>y_1 ~ a b^{x_1}</code> (exponential)</li><li><code>y_1 ~ a(1.5)^{x_1} + b</code> (any custom form)</li></ul>
        <p>With exactly enough points, this <em>solves for the constants</em>, even when the question doesn't look like a statistics question.</p>`)}
      ${card("7. Statistics with lists", `<p><code>L=[12,15,15,18]</code>, then <code>mean(L)</code>, <code>median(L)</code>, <code>stdev(L)</code>, <code>stdevp(L)</code>, <code>max(L)-min(L)</code>. To test what a transformation does, compare <code>stdev(3L+5)</code> with <code>stdev(L)</code>.</p>`)}
      ${card("8. Function notation", `<p>Define <code>f(x)=2x-3</code> and <code>g(x)=x^2+1</code> on separate lines. Then <code>f(g(-2))</code>, <code>f(5)-g(1)</code>, and <code>y=f(x-4)+3</code> all just work.</p>`)}
      ${card("9. Equivalent expressions", `<p>Graph the original expression and each answer choice. Equivalent expressions produce the <em>same</em> graph. Turn graphs on and off by clicking the colored circles.</p>`)}
      ${card("10. Inequalities and regions", `<p>Type inequalities directly (<code>y≤-2x+10</code>). The overlap is the solution region; click the corners. To maximize something like \\(2x+y\\) over a region, check each corner.</p>`)}
      ${card("11. Circles", `<p>Type the equation exactly as given, even unsimplified, like <code>2x^2+2y^2+12x-20y=-34</code>. Click the leftmost and rightmost points to read the diameter, or the top and bottom points for the center's \\(x\\). For tangency, use a slider for \\(r\\).</p>`)}
      ${card("12. Trig: check the mode", `<p>The wrench icon switches between <b>Degrees</b> and <b>Radians</b>. Most SAT triangle questions use degrees, and the wrong mode gives a confident wrong answer.</p>`)}
      ${card("13. Plug in a convenient point", `<p>If any \\(x\\) and \\(y\\) satisfying a condition give the same answer, pick easy ones. For example, with \\(4x-6y=10\\), use \\(x=2.5\\), \\(y=0\\) and compute <code>9^{2.5}/27^0</code>.</p>`)}
      ${card("When NOT to use Desmos", `<p>Interpretation questions (what a number means), study-design questions, and one-step arithmetic. Also &ldquo;must be true&rdquo; questions about general functions, where reasoning beats any single graph. Don't spend 30 seconds typing what you can do in 10 in your head.</p>`)}
      ${card("Speed habits", `<ul><li>Keep Desmos open for the whole module. Don't close and reopen it.</li><li>Use <code>/</code> for fractions and <code>^</code> for exponents; typing <code>sqrt</code> and <code>pi</code> works too.</li><li>Delete old expressions (Ctrl/Cmd + Shift + Delete clears a line) so graphs don't pile up.</li><li>If a graph doesn't show up, zoom out (the home button resets the view).</li></ul>`)}
    </div>`;
  }

  function playbook() {
    if (RW) {
      view(`<div class="page">${subjectTabs()}
        <div class="hero"><div><h1>Must-Know Rules</h1><p>The high-impact Reading &amp; Writing rules, in order of how many points they're worth</p></div>
          <div><button class="btn primary" id="homeBtn">Back to home</button></div></div>${rwPlaybookHTML()}</div>`);
      $("#homeBtn").onclick = home;
      $$(".drillrule").forEach((b) => (b.onclick = () => { if (S) { alert("Finish or discard the session in progress first."); return; } startRuleDrill(b.dataset.rule); }));
      return;
    }
    view(`<div class="page">
      <div class="hero"><div><h1>Desmos Playbook</h1><p>The calculator moves that turn 2-minute questions into 30-second ones</p></div>
        <div><button class="btn primary" id="homeBtn">Back to home</button> <button class="btn" id="drill2">Start a Desmos drill</button></div></div>
      ${playbookHTML()}</div>`);
    $("#homeBtn").onclick = home;
    $("#drill2").onclick = () => { if (S) { alert("Finish or discard the session in progress first."); return; } startDrill(); };
  }

  // ================================================================== PARENT AREA
  function progressLogHTML() {
    const log = weeklyLog(subjectCtx(SUBJ));
    if (!log.length) return "";
    const rows = log.slice().reverse().map((w) => `<tr><td>${new Date(w.start).toLocaleDateString()}</td><td>${w.sessions}</td><td>${w.n}</td>
      <td>${pct(w.correct, w.n)}%</td><td>${w.hardN ? pct(w.hardC, w.hardN) + "%" : "&mdash;"}</td><td>${w.tsecs ? pct(w.secs, w.tsecs) : 0}%</td>
      <td>${w.level ?? "&mdash;"}</td><td>${w.full.join(", ") || ""}</td></tr>`).join("");
    return `<h3 class="section-title">Progress log (${RW ? "Reading &amp; Writing" : "Math"}, by week)</h3>
      <p class="small muted">The same log goes into every &ldquo;Get pointers from Claude&rdquo; summary. Time is the share of the target time used: under 100% is faster than target.</p>
      <div class="tablewrap"><table class="skills"><thead><tr><th>Week of</th><th>Sessions</th><th>Questions</th><th>Correct</th><th>Hard &amp; Very hard correct</th><th>Time</th><th>Level</th><th>Full sections</th></tr></thead><tbody>${rows}</tbody></table></div>`;
  }

  function parentGate() {
    if (state.settings.pin) {
      const p = prompt("Enter the parent PIN:");
      if (p !== state.settings.pin) { if (p != null) alert("Incorrect PIN."); return; }
    }
    // the other subject's bank gives its level for the Selection Index estimate
    loadBank(RW ? "math" : "rw").then(() => parent("ALL"));
  }

  function parent(filter) {
    const list = QUESTIONS.filter((q) => filter === "ALL" || q.domain === filter || (filter === "OFF" && state.disabled[q.id]) || (filter === "TOP" && q.id.startsWith("TOP")));
    const cards = list.map((q) => {
      const it = state.items[q.id];
      const choices = q.type === "mc" ? `<ol type="A">${q.choices.map((c, k) => `<li class="${L[k] === q.answer ? "key" : ""}">${c}</li>`).join("")}</ol>` : "";
      return `<div class="bank-q ${state.disabled[q.id] ? "off" : ""}">
        <div class="head"><b>${q.id}</b> ${esc(q.skill)} ${calcTag(q)} ${diffTag(q.diff)}
          <span class="tag">${q.type === "mc" ? "Multiple choice" : "Student-produced"}</span>
          <span class="tag" title="How the answer key was checked">${q.verified === "computed" ? "&#10003; computer-verified" : RW ? "&#10003; reviewed" : "&#10003; reviewed (interpretation)"}</span>
          <span class="muted small">${it ? `${it.correct}/${it.n} correct${it.lastSecs != null ? `, last ${fmtTime(it.lastSecs)}` : ""}` : "not seen yet"}</span>
          <span class="sp" style="flex:1"></span>
          <label class="small"><input type="checkbox" data-dis="${q.id}" ${state.disabled[q.id] ? "checked" : ""}> Remove from practice</label></div>
        ${RW ? `<div class="passage-r">${q.passage}</div>` : ""}<div class="stem">${q.stem}</div>${choices}
        <p><b>Answer: ${esc(q.answer)}</b></p><div class="explain">${q.explain}</div>${tipBox(q)}</div>`;
    }).join("");
    const nDis = Object.keys(state.disabled).filter((k) => state.disabled[k]).length;
    view(`<div class="page">
      <div class="hero"><div><h1>Parent area</h1><p>Answer key, question review, and settings</p></div><div><button class="btn primary" id="homeBtn">Back to home</button></div></div>
      <div class="cards">
        <div class="card"><h2>Settings</h2>
          <div class="form">
            <label for="testSet">Preparing for</label><select id="testSet"><option value="sat" ${Engine.TEST === "sat" ? "selected" : ""}>SAT</option><option value="psat" ${Engine.TEST === "psat" ? "selected" : ""}>PSAT/NMSQT</option></select>
            <label for="baseSet">${RW ? "Latest R&amp;W score" : "Latest Math score"}</label><input id="baseSet" type="number" min="160" max="800" step="10" placeholder="not taken yet" value="${state.settings.baseline ?? ""}">
            <label for="calcSet" class="${RW ? "hidden" : ""}">Calculator</label><select id="calcSet" class="${RW ? "hidden" : ""}">
              <option value="always" ${state.settings.calc === "always" ? "selected" : ""}>Available on every question (like the real test)</option>
              <option value="desmos-only" ${state.settings.calc === "desmos-only" ? "selected" : ""}>Only on Desmos questions (builds by-hand skills)</option></select>
            <label for="chalSet">Challenge</label><select id="chalSet">
              <option value="level" ${state.settings.challenge === "level" ? "selected" : ""}>At her level</option>
              <option value="stretch" ${(state.settings.challenge || "stretch") === "stretch" ? "selected" : ""}>A little above her level (recommended)</option>
              <option value="max" ${state.settings.challenge === "max" ? "selected" : ""}>Well above her level (maximum challenge)</option></select>
            <label for="pinSet">Parent PIN</label><input id="pinSet" placeholder="optional" value="${esc(state.settings.pin)}" maxlength="12">
          </div>
          <p class="small">Challenge sets how far above her measured level timed sets and practice aim, in each skill area. The latest official score sets the starting difficulty; leave it blank if she hasn't taken the SAT or PSAT yet, and the app offers a Placement Check instead. After about 20 answers, the app's own estimate takes over. The PIN keeps the answer key one click away from casual browsing; it is not real security.</p>
          <div><button class="btn small" id="saveSet">Save settings</button></div></div>
        <div class="card"><h2>Scores</h2>
          <p>Latest official score: <b>${state.settings.baseline ?? "not taken yet"}</b><br>
            ${state.settings.placement ? `Placement Check (${new Date(state.settings.placement.date).toLocaleDateString()}): <b>${rangeText(state.settings.placement)}</b><br>` : ""}
            App's current estimate: <b>${levelOf(state)}</b>${(() => {
              if (Engine.TEST !== "psat") return "";
              const other = readState(profiles.current, RW ? "math" : "rw");
              if (!other) return "";
              const rw = levelOf(RW ? state : other, "rw"), m = levelOf(RW ? other : state, "math");
              return `<br>Estimated National Merit Selection Index from current levels: <b>${Engine.selectionIndex(rw, m)}</b> <span class="small muted">(2 &times; ${rw} R&amp;W + ${m} Math) &divide; 10</span>`;
            })()}</p>
          ${(() => { const full = state.sessions.filter((r) => r.score).slice(-5).reverse();
            return full.length ? `<p class="small"><b>Recent full-section estimates:</b><br>${full.map((r) => `${new Date(r.date).toLocaleDateString()}: ${r.score.score} (${r.score.low}&ndash;${r.score.high})${r.harder ? ", harder version" : ""}`).join("<br>")}</p>` : `<p class="small muted">No full sections yet.</p>`; })()}
          ${(() => { const done = tests().filter((t) => t.stage === "done" && t.total).slice(-5).reverse();
            return done.length ? `<p class="small"><b>Full-length tests:</b><br>${done.map((t) => `${new Date(t.started).toLocaleDateString()}: <b>${t.total}</b> (R&amp;W ${t.rw.score} + Math ${t.math.score})${t.si != null ? `, Selection Index ${t.si}` : ""}${t.test === "psat" ? " PSAT" : ""}${t.harder ? ", harder version" : ""}`).join("<br>")}</p>` : ""; })()}
          <p class="small muted">Scores are kept here, off the student's home screen, so practice stays focused on skills rather than the number. A score still appears on the results page right after a full section.</p></div>
        <div class="card"><h2>Students</h2>
          <p>This is <b>${esc(profile().name)}</b>'s progress. Each student has separate progress in Math and in Reading &amp; Writing; switch with the Student menu at the top of the home page.</p>
          <div class="form"><label for="renIn">Name</label><input id="renIn" value="${esc(profile().name)}" maxlength="30"></div>
          <div style="display:flex;gap:8px;flex-wrap:wrap;margin-top:8px"><button class="btn small" id="renBtn">Rename</button> <button class="btn small" id="addStu">Add a student</button></div>
          ${profiles.list.length > 1 ? `<p class="small" style="margin-top:10px">Remove a student and erase her progress in both subjects: ${profiles.list.filter((x) => x.id !== profiles.current).map((x) => `<button class="linkbtn" data-delstu="${x.id}">${esc(x.name)}</button>`).join(" &middot; ")}</p>` : ""}</div>
        <div class="card"><h2>Progress data</h2>
          <p class="grow">${esc(profile().name)}'s ${RW ? "Reading &amp; Writing" : "Math"} progress is saved in this browser only. Export it to back it up or move it to another computer.</p>
          <div style="display:flex;gap:8px;flex-wrap:wrap"><button class="btn small" id="expBtn">Export</button>
            <label class="btn small">Import<input type="file" id="impIn" accept="application/json" class="hidden"></label>
            <button class="btn small warn" id="resetBtn">Reset all progress</button></div></div>
      </div>
      ${progressLogHTML()}
      <h3 class="section-title">Question bank (${QUESTIONS.length} questions${nDis ? `, ${nDis} removed` : ""})</h3>
      <p class="small muted">Every answer here passed an automated check that re-solved the problem independently. If you find a question you don't like, check &ldquo;Remove from practice&rdquo; and it will never be served.</p>
      <div class="toolbar">${["ALL", ...Object.keys(DOMAINS), ...(RW ? [] : ["TOP"]), "OFF"].map((k) => `<button class="btn small ${k === filter ? "primary" : ""}" data-f="${k}">${k === "ALL" ? "All" : k === "OFF" ? "Removed" : k === "TOP" ? "Top-band set" : DOMAINS[k]}</button>`).join("")}</div>
      ${cards || '<p class="muted">None.</p>'}
    </div>`);
    $("#homeBtn").onclick = home;
    $$("[data-f]").forEach((b) => (b.onclick = () => parent(b.dataset.f)));
    $$("[data-dis]").forEach((c) => (c.onchange = () => { state.disabled[c.dataset.dis] = c.checked; if (!c.checked) delete state.disabled[c.dataset.dis]; save(); c.closest(".bank-q").classList.toggle("off", c.checked); }));
    $("#saveSet").onclick = () => {
      const raw = $("#baseSet").value.trim();
      const b = raw === "" ? null : Math.round(+raw / 10) * 10;
      if (b != null && !(b >= 160 && b <= 800)) { alert("Enter a score between 160 and 800, or leave it blank."); return; }
      const test = $("#testSet").value;
      if (test !== Engine.TEST) { updateProfiles((ps) => { ps.list.find((x) => x.id === ps.current).test = test; }); applyTest(); }
      if (b !== state.settings.baseline) Engine.setBaseline(state, b);
      state.settings.calc = $("#calcSet").value; state.settings.pin = $("#pinSet").value.trim(); state.settings.challenge = $("#chalSet").value; save(); alert("Settings saved."); parent();
    };
    $("#expBtn").onclick = () => {
      const blob = new Blob([JSON.stringify(state, null, 1)], { type: "application/json" });
      const a = document.createElement("a"); a.href = URL.createObjectURL(blob); a.download = `sat-${SUBJ}-progress-${fileSlug(profile().name)}-${new Date().toISOString().slice(0, 10)}.json`; a.click();
    };
    $("#renBtn").onclick = () => {
      const n = $("#renIn").value.trim();
      if (!n) return;
      if (profiles.list.some((x) => x.id !== profiles.current && x.name.toLowerCase() === n.toLowerCase())) { alert("There's already a student with that name."); return; }
      profile().name = n; state.name = n; writeJSON(PROFILES, profiles); save(); parent(filter);
    };
    $("#addStu").onclick = showAddStudent;
    $$("[data-delstu]").forEach((b) => (b.onclick = () => {
      const x = profiles.list.find((p) => p.id === b.dataset.delstu);
      if (!x || !confirm(`Remove ${x.name} and erase her progress in both subjects on this computer? This can't be undone.`)) return;
      for (const subj of ["math", "rw"]) { try { localStorage.removeItem(storeKey(x.id, subj)); } catch (e) { /* ignore */ } }
      profiles.list = profiles.list.filter((p) => p.id !== x.id); writeJSON(PROFILES, profiles); parent(filter);
    }));
    $("#impIn").onchange = (e) => {
      const f = e.target.files[0]; if (!f) return;
      f.text().then((t) => {
        try { const s = JSON.parse(t); if (s.version !== 1) throw new Error(); state = Object.assign(Engine.defaultState(), s); state.name = profile().name; S = state.active; save(); alert(`Progress imported for ${profile().name}.`); home(); }
        catch (err) { alert("That file isn't a valid progress export."); }
      });
    };
    $("#resetBtn").onclick = () => {
      if (confirm("Erase all progress, history, and settings on this computer? This can't be undone.")) {
        const { pin, baseline } = state.settings;
        state = Engine.defaultState(); state.settings.pin = pin; Engine.setBaseline(state, baseline); S = null; save(); home();
      }
    };
  }

  // ------------------------------------------------------------------ boot
  window.addEventListener("beforeunload", () => { if (S) save(); });
  // Another tab saved this student's progress: adopt it, so this tab's next save can't erase it.
  let otherTabWarned = false;
  window.addEventListener("storage", (e) => {
    if (e.key === PROFILES && e.newValue) {
      const cur = profiles.current;
      profiles = loadProfiles();
      if (profiles.list.some((x) => x.id === cur)) profiles.current = cur;
      else if (cur) return switchStudent(profiles.current);   // this tab's student was removed elsewhere
      if (!S) applyTest();
      if (!S && $("#profSel")) home();
      return;
    }
    if (!STORE || e.key !== STORE || !e.newValue) return;
    const mine = S;
    state = load();
    if (!mine) { S = state.active; if ($("#profSel")) home(); return; }
    if (state.sessions.some((r) => r.id === mine.id)) {
      // the same session was finished in the other tab
      S = null; stopTick();
      alert("This session was finished in another tab, so it's closed here.");
      return home();
    }
    S = mine;
    if (state.active && state.active.id !== mine.id && !otherTabWarned) {
      otherTabWarned = true;
      alert(`${profile().name} is also practicing in another tab. Use one tab at a time; if both have a session in progress, only one can be resumed later.`);
    }
  });
  window.addEventListener("resize", () => { if (desmosCalc) desmosCalc.resize(); });
  window.SATApp = { home, state: () => state, session: () => S, plain };
  const testHash = /^#test=(\w+)$/.exec(location.hash);
  if (testHash) history.replaceState(null, "", location.pathname + location.search);
  const t0 = testHash && profiles.current && activeTest();
  if (t0 && t0.id === testHash[1] && t0.stage === SUBJ && !state.active) { S = null; startFull({ harder: t0.harder, testId: t0.id }); }
  else home();
})();
