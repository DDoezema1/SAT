// End-to-end test: drives the real app in Chromium.
// Usage: node tools/e2e.js [screenshotDir]   (serves ./app on a local port)
const { chromium } = require("playwright");
const http = require("http");
const fs = require("fs");
const path = require("path");
const assert = require("assert");

const ROOT = path.join(__dirname, "..", "app");
// Usage: node tools/e2e.js [screenshotDir] [--url=https://site/] [--real-desmos]
// --url tests a deployed site instead of the local app/ folder, and uses the real Desmos calculator.
const URL_ARG = (process.argv.find((a) => a.startsWith("--url=")) || "").slice(6);
const LIVE = !!URL_ARG;
const REAL_DESMOS = LIVE || process.argv.includes("--real-desmos");
const SHOTS = process.argv.slice(2).find((a) => !a.startsWith("--"));
const TYPES = { ".html": "text/html", ".js": "text/javascript", ".css": "text/css", ".woff2": "font/woff2" };

const server = http.createServer((req, res) => {
  const p = path.join(ROOT, decodeURIComponent(req.url.split("?")[0]).replace(/^\/$/, "/index.html"));
  if (!p.startsWith(ROOT) || !fs.existsSync(p)) { res.writeHead(404); return res.end(); }
  res.writeHead(200, { "Content-Type": TYPES[path.extname(p)] || "application/octet-stream" });
  fs.createReadStream(p).pipe(res);
});

(async () => {
  if (!LIVE) await new Promise((r) => server.listen(0, r));
  const url = LIVE ? URL_ARG : `http://localhost:${server.address().port}/`;
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1366, height: 860 } });
  const errors = [];
  page.on("pageerror", (e) => errors.push(e.message));
  page.on("console", (m) => { if (m.type() === "error" && !/desmos/i.test(m.text())) errors.push(m.text()); });
  page.on("dialog", (d) => d.accept());
  // The sandbox that runs this test can't reach desmos.com, so serve a stand-in that
  // implements the parts of the Desmos API the app uses. Pass --real-desmos to skip.
  const calls = [];
  if (!REAL_DESMOS) {
    await page.route(/desmos\.com\/api/, (route) => route.fulfill({ contentType: "text/javascript", body: `
      window.Desmos = { GraphingCalculator(el, opts) {
        window.__desmosCalls = (window.__desmosCalls || []).concat(["create:" + JSON.stringify(opts)]);
        el.innerHTML = '<div class="dcg-container" style="height:100%;background:#f7f9fc;display:grid;place-items:center;color:#666">[Desmos calculator stand-in]</div>';
        return { resize() { window.__desmosCalls.push("resize"); }, destroy() { window.__desmosCalls.push("destroy"); } };
      } };` }));
  }
  const shot = async (name) => { if (SHOTS) await page.screenshot({ path: path.join(SHOTS, name + ".png") }); };
  const step = (s) => console.log("  - " + s);

  await page.goto(url);
  // a first visit (including anyone the site is shared with) starts at the welcome screen, not someone else's scores
  await page.waitForSelector(".welcome");
  assert.strictEqual(await page.locator("#profSel").count(), 0);
  await page.fill("#nsName", "Test Student");
  await page.selectOption("#nsTest", "sat");   // this run covers the SAT; PSAT is the default
  await page.fill("#nsMath", "750");
  await page.fill("#nsRW", "690");
  await page.click("#nsAdd");
  await page.waitForSelector("#profSel");
  assert.strictEqual(await page.locator("#profSel option").count(), 2, "one student plus 'Add a student'");
  assert.strictEqual(await page.evaluate(() => JSON.parse(localStorage.getItem("satMathPractice.v1")).settings.baseline), 750);
  await shot("01-home");

  // Answer the current question. correct=true picks the key; false picks a wrong answer.
  async function answer(correct) {
    const id = await page.evaluate(() => { const s = window.SATApp.session(); return s.items[s.idx].id; });
    const q = await page.evaluate((id) => window.SAT_QUESTIONS.find((q) => q.id === id), id);
    if (q.type === "mc") {
      const pick = correct ? q.answer : "ABCD".replace(q.answer, "")[0];
      await page.click(`.choice[data-o="${pick}"]`);
    } else {
      let v = q.answer;
      if (v.length > (v.startsWith("-") ? 6 : 5)) v = String(eval(v)).slice(0, v.startsWith("-") ? 6 : 5);
      await page.fill("#sprIn", correct ? v : "99999");
    }
    return q;
  }

  // ---------------------------------------------------------------- full section
  step("full section: module 1");
  await page.click("#fullBtn");
  assert.strictEqual(await page.textContent("#secTitle"), "Section 1, Module 1: Math");
  assert.match(await page.textContent("#timer"), /^3[45]:\d\d$/);
  assert.match(await page.textContent("#navBtn"), /Question 1 of 22/);
  let sawSpr = false, sawMc = false;
  for (let i = 0; i < 22; i++) {
    const q = await answer(i < 16);
    if (q.type === "spr" && !sawSpr) { sawSpr = true; await shot("03-spr-question"); }
    if (q.type === "mc" && !sawMc) { sawMc = true; await shot("02-mc-question"); }
    if (i === 2) {
      await page.click("#markBtn");
      assert.match(await page.textContent("#markBtn"), /Marked/);
    }
    await page.click("#nextBtn");
  }
  assert.match(await page.textContent("#qscroll"), /Check Your Work/);
  assert.strictEqual(await page.locator(".grid .gbox.ans").count(), 22);
  assert.strictEqual(await page.locator(".grid .gbox.flag").count(), 1);
  await shot("04-check-your-work");
  await page.click("#nextBtn");               // submit (dialog auto-accepted)
  await page.waitForSelector("#beginM2");
  const route = await page.evaluate(() => JSON.parse(localStorage.getItem("satMathPractice.v1")).active.route);
  assert.strictEqual(route, "m2hard", "16/22 correct must route to the harder module");
  step("routed to harder module 2 after 16/22");
  // optional Module 1 review before Module 2: 16 right, 6 wrong were answered above
  step("Module 1 answer review before Module 2");
  await page.click("#reviewM1");
  assert.match(await page.textContent(".hero"), /16 of 22/);
  assert.strictEqual(await page.locator(".qitem").count(), 22);
  assert.strictEqual(await page.locator(".qitem:not(.hidden)").count(), 6, "missed questions shown by default");
  assert.strictEqual(await page.locator(".qitem[open]:not(.hidden)").count(), 6, "missed questions open automatically");
  assert.match(await page.textContent(".qitem:not(.hidden) .whatwrong"), /You (chose|entered) .* but the correct answer is/);
  await shot("04b-module1-review");
  await page.click("[data-filter='all']");
  assert.strictEqual(await page.locator(".qitem:not(.hidden)").count(), 22);
  await page.click("[data-filter='marked']");
  assert.strictEqual(await page.locator(".qitem:not(.hidden)").count(), 1, "the one marked question");
  await page.click("[data-expand='1']");
  await page.click("#beginM2");
  assert.strictEqual(await page.textContent("#secTitle"), "Section 1, Module 2: Math");

  // calculator
  await page.click("#calcBtn");
  if (REAL_DESMOS) await page.waitForSelector("#desmos .dcg-container", { timeout: 30000 }).catch(() => {});
  else await page.waitForTimeout(4000);
  const desmosOk = await page.evaluate(() => !!document.querySelector("#desmos .dcg-container, #desmos .dcg-calculator-api-container"));
  if (REAL_DESMOS) {
    assert(desmosOk, "real Desmos calculator should mount");
  } else {
    assert(desmosOk, "Desmos stand-in should mount");
    await page.click("#calcWide");
    assert(await page.evaluate(() => document.querySelector("#calcPanel").classList.contains("wide")));
    assert((await page.evaluate(() => window.__desmosCalls)).includes("resize"));
  }
  const desmosMsg = await page.textContent("#desmos");
  step(desmosOk ? "Desmos calculator loaded" : "Desmos unavailable here; fallback message shown: " + /couldn't load/.test(desmosMsg));
  assert(desmosOk || /couldn't load/.test(desmosMsg));
  await shot("05-calculator");
  // Desmos use must be saved immediately, including on the next question while the panel stays open
  await page.click("#nextBtn");
  const readFlags = () => page.evaluate(() => { const a = JSON.parse(localStorage.getItem("satMathPractice.v1")).active; return [a.items[a.idx - 1].calc, a.items[a.idx].calc]; });
  let flags = await readFlags();
  if (LIVE && !(flags[0] && flags[1])) {      // a deployed site may predate the immediate-save fix
    await page.waitForTimeout(6000);
    flags = await readFlags();
    step("NOTE: Desmos use was saved only by the periodic save (immediate-save fix not deployed yet)");
  }
  assert.deepStrictEqual(flags, [true, true], "Desmos use saved immediately");
  await page.click("#backBtn");
  await page.click("#calcClose");

  // reference + navigator
  await page.click("#refBtn");
  assert.match(await page.textContent(".pop"), /Pythagorean/);
  await shot("06-reference");
  await page.click(".pop .close");
  await page.click("#navBtn");
  assert.strictEqual(await page.locator("#overlay .grid .gbox").count(), 22);
  await shot("07-navigator");
  await page.click("#overlay .gbox[data-i='5']");
  assert.match(await page.textContent("#navBtn"), /Question 6 of 22/);

  // module 2: answer half, leave rest blank, then submit via review page
  for (let i = 0; i < 6; i++) { await answer(i % 2 === 0); await page.click("#nextBtn"); }
  await page.click("#navBtn");
  await page.click("#toReview");
  await page.click("#nextBtn");
  await page.waitForSelector(".bigscore");
  const score = +(await page.textContent(".bigscore"));
  step(`results page: estimated score ${score}`);
  assert(score >= 200 && score <= 800);
  assert.strictEqual(await page.locator(".qitem").count(), 44);
  const missedShown = await page.locator(".qitem:not(.hidden)").count();
  assert(missedShown > 0 && missedShown < 44, "results open on missed questions only");
  assert.strictEqual(await page.locator(".qitem[open]:not(.hidden)").count(), missedShown);
  await page.click("[data-filter='all']");
  assert.strictEqual(await page.locator(".qitem:not(.hidden)").count(), 44);
  // coaching summary for Claude
  await page.click("#coachBtn");
  const coach = await page.inputValue("#coachText");
  assert.match(coach, /^SAT Math practice results/);
  assert.match(coach, /Estimated score \d+/);
  assert.match(coach, /\d+\. WRONG \| [A-Z]+-\d+ \|/);
  assert.match(coach, /Answer given: .* \| Correct: /);
  assert(!/\\lt|\{,\}/.test(coach), "math codes converted to plain symbols");
  const leftover = await page.evaluate(() => window.SAT_QUESTIONS.filter((q) =>
    [q.stem, ...(q.choices || [])].some((h) => /\\(lt|gt|le|ge)(?![a-zA-Z])|\{,\}/.test(window.SATApp.plain(h)))).map((q) => q.id));
  assert.deepStrictEqual(leftover, [], "every question's text converts to plain symbols for summaries");
  assert.match(coach, /Please act as my SAT Math coach/);
  if (process.env.COACH_OUT) require("fs").writeFileSync(process.env.COACH_OUT, coach);
  await shot("08b-coach");
  await page.click("#overlay .close");
  await page.click("[data-filter='missed']");
  await shot("08-results");

  // ---------------------------------------------------------------- practice with feedback
  step("adaptive practice with feedback");
  await page.click("#homeBtn");
  await page.selectOption("#pLen", "10");
  await page.click("#practiceBtn");
  assert.match(await page.textContent("#nextBtn"), /Check Answer/);
  await answer(false);
  await page.click("#nextBtn");
  await page.waitForSelector(".feedback.no");
  assert.match(await page.textContent(".feedback"), /Not quite/);
  await shot("09-practice-feedback");
  await page.click("#nextBtn");
  for (let i = 1; i < 10; i++) {
    await answer(true);
    await page.click("#nextBtn");
    await page.waitForSelector(".feedback.ok");
    await page.click("#nextBtn");
  }
  await page.waitForSelector(".bigscore");
  assert.strictEqual((await page.textContent(".bigscore")).trim(), "9/10");
  step("practice results 9/10");

  // ---------------------------------------------------------------- timed set (11 questions, speed pace, coach)
  step("timed set: 11 questions at speed pace with pacing coach");
  await page.click("#homeBtn");
  assert(!/\b[2-8]\d0\b/.test(await page.textContent(".hero")), "no score on the home screen");
  await page.selectOption("#sLen", "11");
  await page.selectOption("#sPace", "speed");
  assert.match(await page.textContent("#setTime"), /14:40/);
  await page.click("#setBtn");
  assert.match(await page.textContent("#navBtn"), /Question 1 of 11/);
  assert.match(await page.textContent("#timer"), /^14:[34]\d$/);
  await page.waitForTimeout(1200);
  assert.match(await page.textContent("#pace"), /on pace/);
  assert.match(await page.textContent("#watch"), /⏱ 0:0\d \/ 1:20/);
  const setDiffs = await page.evaluate(() => JSON.parse(localStorage.getItem("satMathPractice.v1")).active.items.map((i) => window.SAT_QUESTIONS.find((q) => q.id === i.id).diff));
  assert(setDiffs.filter((d) => d === 1).length <= 1, "a top-band student gets almost no medium questions in a timed set: " + setDiffs);
  await shot("13-timed-set-coach");
  for (let i = 0; i < 11; i++) {
    await answer(i !== 4);
    if (i === 2) { await page.click("#calcBtn"); await page.click("#calcClose"); }   // Desmos use gets tracked
    await page.click("#nextBtn");
  }
  await page.click("#nextBtn");               // submit from Check Your Work
  await page.waitForSelector(".bigscore");
  assert.strictEqual((await page.textContent(".bigscore")).trim(), "10/11");
  assert.match(await page.textContent(".cards"), /Timing[\s\S]*of 14:40[\s\S]*Desmos use/);
  const calcFlag = await page.evaluate(() => JSON.parse(localStorage.getItem("satMathPractice.v1")).sessions.at(-1).modules[0].items[2].calc);
  assert.strictEqual(calcFlag, true, "opening Desmos on a question is recorded");
  await shot("14-timed-set-results");

  // ---------------------------------------------------------------- Desmos drill
  step("Desmos speed drill: calculator auto-opens, hint, feedback");
  await page.click("#homeBtn");
  await page.click("#drillBtn");
  assert(await page.evaluate(() => !document.querySelector("#calcPanel").classList.contains("hidden")), "calculator opens automatically");
  const drillQ = await page.evaluate(() => { const s = JSON.parse(localStorage.getItem("satMathPractice.v1")).active; return window.SAT_QUESTIONS.find((q) => q.id === s.items[0].id); });
  assert(drillQ.desmos, "drill serves Desmos questions");
  await page.click("#hintBtn");
  assert.match(await page.textContent(".qcol"), /Hint:/);
  await shot("15-drill-hint");
  await answer(true);
  await page.click("#nextBtn");
  await page.waitForSelector(".feedback");
  assert.match(await page.textContent(".feedback"), /Desmos strategy/);
  const drillItem = await page.evaluate(() => JSON.parse(localStorage.getItem("satMathPractice.v1")).active.items[0]);
  assert(drillItem.hint && drillItem.calc);
  await page.click("#moreBtn");
  await page.click("#endNow");
  await page.waitForSelector(".bigscore");

  // ---------------------------------------------------------------- trouble spots + playbook
  step("trouble spots and playbook");
  await page.click("#homeBtn");
  assert.match(await page.textContent("body"), /you missed, answered slowly, or needed a hint on/);
  assert(!(await page.isDisabled("#retryBtn")));
  await page.click("#retryBtn");
  const tIds = await page.evaluate(() => { const st = JSON.parse(localStorage.getItem("satMathPractice.v1")); return [st.active.items[0].id, Object.entries(st.items).filter(([, it]) => !it.lastCorrect || it.lastSlow || it.lastHint).map(([id]) => id)]; });
  assert(tIds[1].includes(tIds[0]), "trouble-spot session serves a trouble spot");
  await page.click("#moreBtn");
  await page.click("#saveExit");
  await page.click("#abandonBtn");
  await page.click("#playbookBtn");
  assert.match(await page.textContent(".playbook"), /Regression from a table/);
  await shot("16-playbook");
  await page.click("#homeBtn");

  // ---------------------------------------------------------------- focus set
  step("focus set: narrows to the weakest skills once there's a track record");
  assert(await page.locator("#focusBtn").count(), "focus set available after enough answers");
  const focusSkills = await page.evaluate(() => [...document.querySelectorAll(".focuslist b")].map((b) => b.textContent));
  assert.strictEqual(focusSkills.length, 3);
  await page.click("#focusBtn");
  const fs = await page.evaluate(() => window.SATApp.session().items.map((i) => window.SAT_QUESTIONS.find((q) => q.id === i.id).skill));
  assert.strictEqual(fs.length, 11);
  assert(fs.every((sk) => focusSkills.includes(sk)), "focus set uses only the focus skills: " + fs);
  assert.match(await page.textContent("#secTitle"), /Focus Set \(11 questions\)/);
  await page.click("#moreBtn");
  await page.click("#endNow");
  await page.waitForSelector(".bigscore");
  await page.click("#homeBtn");

  // ---------------------------------------------------------------- resume
  step("save & resume");
  await page.click("#practiceBtn");
  await answer(true);
  await page.click("#moreBtn");
  await page.click("#saveExit");
  await page.reload();
  await page.click("#resumeBtn");
  assert(await page.locator("#test").count());
  await page.click("#moreBtn");
  await page.click("#endNow");
  await page.waitForSelector(".bigscore");

  // ---------------------------------------------------------------- parent area renders every question
  step("parent area: render every question");
  await page.click("#homeBtn");
  await shot("10-home-progress");
  step("one combined summary for Claude across sessions and subjects");
  await page.click("#coachAll");             // default: sessions since the last summary, both subjects
  await page.waitForSelector("#coachText");
  const overall = await page.inputValue("#coachText");
  // context for the coach: the student's goal and timeline, the test, and what the app's modes and labels mean
  assert.match(overall, /WHAT THIS IS\nI'm a high school student preparing for the SAT[\s\S]*Please read it as my coach/);
  assert.match(overall, /ABOUT ME\n- Preparing for: SAT\. Test date: not set\.\n- Goal: not set\./);
  assert.match(overall, /ABOUT THE TEST\n- SAT: Reading & Writing \(2 modules of 27 questions[\s\S]*scored 200-800/);
  assert.match(overall, /ABOUT THE APP[\s\S]*Focus Set \(11 questions[\s\S]*Correct but slow/);
  assert.match(overall, /App's explanation: /, "missed questions carry the app's explanation");
  const nSess = await page.evaluate(() => window.SATApp.state().sessions.length);
  assert.match(overall, /^SAT practice summary for /);
  assert.match(overall, /=+ MATH =+/);
  assert.match(overall, /Skills, weakest first/);
  assert.match(overall, /Trouble spots/);
  assert.match(overall, new RegExp(`Sessions in this summary: ${nSess}\\.`));
  for (let k = 1; k <= nSess; k++) assert.match(overall, new RegExp(`Math session ${k}( \\(most recent\\))?: `));
  assert.match(overall, /=+ READING & WRITING =+\nNo Reading & Writing practice yet\./);
  assert.match(overall, /Math and Reading & Writing coach/);
  assert.match(overall, /Focus first on my most recent sessions/);
  assert.match(overall, /Progress log \(all practice ever, by week, oldest first\):\n- Week of /);
  assert.match(overall, /level at week's end \d{3}/);
  assert.match(overall, /Full sections \(all, oldest first\):\n- .*: \d{3} \(range/);
  assert.match(overall, new RegExp(`Math session ${nSess} \\(most recent\\): `), "newest session first");
  assert(overall.indexOf(`Math session ${nSess} (most recent)`) < overall.indexOf("Math session 1:"), "newest first");
  assert(await page.evaluate(() => !window.SAT_QUESTIONS[0].id.startsWith("RW") && !!window.SAT_BANKS.rw), "R&W bank loaded without replacing the math bank");
  if (process.env.COACH_OUT_ALL) require("fs").writeFileSync(process.env.COACH_OUT_ALL, overall);
  await page.click("#copyCoach");
  await page.click("#overlay .close");
  await page.click("#coachAll");
  await page.waitForSelector("#coachText");
  assert.match(await page.inputValue("#coachText"), /Sessions in this summary: 0\./, "copying marks those sessions as sent");
  await page.click("#overlay .close");
  assert(!/Est\. score|Current level/.test(await page.textContent(".page")), "no scores on the home page");
  await page.click("#parentBtn");
  assert.match(await page.textContent(".cards"), /Latest official score: 750[\s\S]*Recent full-section estimates:/);
  const n = await page.locator(".bank-q").count();
  const katexErrors = await page.locator(".katex-error").count();
  const rawDelims = await page.evaluate(() => [...document.querySelectorAll(".bank-q")].filter((el) => /\\\(|\\\[/.test(el.innerText)).map((el) => el.querySelector("b").textContent));
  assert.strictEqual(n, await page.evaluate(() => window.SAT_QUESTIONS.length));
  assert.strictEqual(katexErrors, 0, "KaTeX errors in rendered bank");
  assert.deepStrictEqual(rawDelims, [], "unrendered math delimiters");
  await shot("11-parent");
  // remove a question
  const firstId = await page.textContent(".bank-q .head b");
  await page.check(`[data-dis="${firstId}"]`);
  const dis = await page.evaluate(() => JSON.parse(localStorage.getItem("satMathPractice.v1")).disabled);
  assert(dis[firstId]);
  // baseline setting
  await page.fill("#baseSet", "700");
  await page.click("#saveSet");
  assert.strictEqual(await page.evaluate(() => JSON.parse(localStorage.getItem("satMathPractice.v1")).settings.baseline), 700);

  // ---------------------------------------------------------------- a second student with no score yet
  step("second student: no score yet, placement check, separate progress");
  await page.click("#homeBtn");
  const firstSessions = await page.evaluate(() => JSON.parse(localStorage.getItem("satMathPractice.v1")).sessions.length);
  await page.selectOption("#profSel", "__new");
  await page.fill("#nsName", "Second Student");
  await page.click("#nsAdd");
  await page.waitForSelector("#placeBtn");
  assert.match(await page.textContent("h1"), /PSAT Math Practice/, "new students default to the PSAT/NMSQT");
  assert.match(await page.textContent("#profSel option:checked"), /Second Student/);
  assert.match(await page.textContent(".placement"), /12 questions/);
  assert(!(await page.locator("#historyTable, [data-session]").count()), "new student starts with no history");
  await shot("13-placement-card");
  await page.click("#placeBtn");
  const pdiffs = [], pdoms = [];
  for (let i = 0; i < 12; i++) { const q = await answer(true); pdiffs.push(q.diff); pdoms.push(q.domain); await page.click("#nextBtn"); }
  await page.waitForSelector(".bigscore");
  assert.match(await page.textContent(".scorecard"), /Placement Check[\s\S]*Rough estimate: (about \d{3}|\d{3}–\d{3})/);
  const st2 = await page.evaluate(() => window.SATApp.state());
  assert.strictEqual(st2.settings.baseline, null);
  assert(st2.settings.placement && st2.settings.placement.high >= 700, JSON.stringify(st2.settings.placement));
  assert(pdiffs.slice(-4).every((d) => d === 3), "all-correct placement climbs to the hardest questions: " + pdiffs);
  assert(["ALG", "ADV", "PSD", "GEO"].every((d) => pdoms.includes(d)), "placement covers every domain: " + pdoms);
  await shot("14-placement-results");
  await page.click("#homeBtn");
  assert.strictEqual(await page.locator("#placeBtn").count(), 0, "placement card goes away once done");
  assert.strictEqual(await page.evaluate(() => JSON.parse(localStorage.getItem("satMathPractice.v1")).sessions.length), firstSessions, "first student's progress untouched");
  await page.selectOption("#profSel", "p1");
  await page.waitForSelector("#setBtn");
  assert.strictEqual(await page.evaluate(() => window.SATApp.state().sessions.length), firstSessions);
  assert.strictEqual(await page.evaluate(() => window.SATApp.state().settings.baseline), 700);
  await page.click("#parentBtn");
  assert.match(await page.textContent(".cards"), /Students[\s\S]*Remove a student[\s\S]*Second Student/);
  assert.match(await page.textContent("body"), /Progress log \(Math, by week\)/);

  // mobile layout sanity
  await page.setViewportSize({ width: 390, height: 844 });
  await page.click("#homeBtn");
  const overflow = await page.evaluate(() => [...document.querySelectorAll("body *")]
    .filter((e) => e.getBoundingClientRect().right > window.innerWidth + 1)
    .map((e) => e.tagName + "." + e.className));
  assert.deepStrictEqual(overflow, [], "no horizontal scroll on phone width");
  await shot("12-mobile-home");

  assert.deepStrictEqual(errors, [], "browser errors");
  console.log(`\nE2E passed (${n} questions rendered, 0 KaTeX errors, 0 page errors)`);
  await browser.close();
  if (!LIVE) server.close();
})().catch(async (e) => { console.error(e); process.exit(1); });
