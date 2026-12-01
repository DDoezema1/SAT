// End-to-end test for the Reading & Writing page.  Usage: node tools/e2e_rw.js [screenshotDir]
const { chromium } = require("playwright");
const http = require("http");
const fs = require("fs");
const path = require("path");
const assert = require("assert");

const ROOT = path.join(__dirname, "..", "app");
// Usage: node tools/e2e_rw.js [screenshotDir] [--url=https://site/]
const URL_ARG = (process.argv.find((a) => a.startsWith("--url=")) || "").slice(6);
const LIVE = !!URL_ARG;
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
  const base = LIVE ? URL_ARG : `http://localhost:${server.address().port}/`;
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1366, height: 860 } });
  const errors = [];
  page.on("pageerror", (e) => errors.push(e.message));
  page.on("console", (m) => { if (m.type() === "error") errors.push(m.text()); });
  page.on("dialog", (d) => d.accept());
  const shot = async (n) => { if (SHOTS) await page.screenshot({ path: path.join(SHOTS, n + ".png") }); };
  const step = (s) => console.log("  - " + s);
  const KEY = "satRWPractice.v1";
  const active = () => page.evaluate(() => window.SATApp.session());
  async function answer(correct) {
    const s = await active();
    const q = await page.evaluate((id) => window.SAT_QUESTIONS.find((q) => q.id === id), s.items[s.idx].id);
    if (q.type === "spr") {
      let v = q.answer;
      if (v.length > (v.startsWith("-") ? 6 : 5)) v = String(eval(v)).slice(0, v.startsWith("-") ? 6 : 5);
      await page.fill("#sprIn", correct ? v : "99999");
    } else await page.click(`.choice[data-o="${correct ? q.answer : "ABCD".replace(q.answer, "")[0]}"]`);
    return q;
  }

  // math page links to R&W
  await page.goto(base);
  // a first visit (including anyone the site is shared with) starts at the welcome screen, not someone else's scores
  await page.waitForSelector(".welcome");
  assert.strictEqual(await page.locator("#profSel").count(), 0);
  await page.fill("#nsName", "Test Student");
  await page.selectOption("#nsTest", "sat");
  await page.fill("#nsMath", "750");
  await page.fill("#nsRW", "690");
  await page.click("#nsAdd");
  await page.waitForSelector("#profSel");
  assert.strictEqual(await page.locator(".subjtabs a").count(), 2);
  await page.click(".subjtabs a[href='english.html']");
  await page.waitForSelector("#playbookBtn");
  step("R&W home loads from the Math tab");
  assert.match(await page.textContent(".hero"), /Reading & Writing/);
  assert(!/\b[2-8]\d0\b/.test(await page.textContent(".hero")), "no score on the home screen");
  const nRules = await page.evaluate(() => window.SAT_RULES.length);
  await shot("rw-01-home");

  // ------------------------------------------------ rules page and a rule drill
  step("must-know rules page and rule drill");
  await page.click("#playbookBtn");
  assert.strictEqual(await page.locator(".playbook .pb").count(), nRules);
  await shot("rw-02-rules");
  await page.click(".drillrule[data-rule='nonessential']");
  assert.match(await page.textContent("#secTitle"), /Rule Drill: Extra information/);
  assert.match(await page.textContent(".rulebox"), /Rule to apply/);
  assert(await page.locator(".qpane.passage .blank").count() === 1, "passage pane with a blank");
  assert(await page.locator("#calcBtn.hidden").count() === 1, "no calculator in R&W");
  await shot("rw-03-drill-question");
  await answer(false);
  await page.click("#nextBtn");
  await page.waitForSelector(".feedback.no");
  assert.match(await page.textContent(".feedback"), /Rule: Extra information[\s\S]*Trap:/);
  await shot("rw-04-drill-feedback");
  const nDrill = await page.evaluate(() => Math.min(8, window.SAT_QUESTIONS.filter((q) => q.rule === "nonessential").length));   // a drill serves up to 8
  await page.click("#nextBtn");
  for (let i = 1; i < nDrill; i++) {
    const q = await answer(true);
    assert.strictEqual(q.rule, "nonessential", "drill serves only its rule");
    await page.click("#nextBtn"); await page.waitForSelector(".feedback.ok"); await page.click("#nextBtn");
  }
  await page.waitForSelector(".bigscore");
  assert.strictEqual((await page.textContent(".bigscore")).trim(), `${nDrill - 1}/${nDrill}`);
  assert.match(await page.textContent(".cards"), /By rule[\s\S]*Drill next: Extra information/);

  // ------------------------------------------------ timed set: fast points
  step("timed set: 13 grammar/transition/notes questions with coach");
  await page.click("#homeBtn");
  await page.selectOption("#sLen", "13");
  await page.selectOption("#sDom", "QUICK");
  assert.match(await page.textContent("#setTime"), /15:23/);
  await page.click("#setBtn");
  assert.match(await page.textContent("#navBtn"), /Question 1 of 13/);
  assert(await page.locator("#refBtn.hidden").count() === 1, "no rules button during a timed set");
  const doms = await page.evaluate((k) => JSON.parse(localStorage.getItem(k)).active.items.map((i) => window.SAT_QUESTIONS.find((q) => q.id === i.id).domain), KEY);
  assert(doms.every((d) => d === "SEC" || d === "EXPR"), doms.join(","));
  const ORDER = ["CRAFT", "INFO", "SEC", "EXPR"];
  for (let i = 1; i < doms.length; i++) assert(ORDER.indexOf(doms[i]) >= ORDER.indexOf(doms[i - 1]), "official domain order: " + doms.join(","));
  await page.waitForTimeout(1100);
  assert.match(await page.textContent("#pace"), /on pace|ahead|behind/);
  await shot("rw-05-timed-set");
  for (let i = 0; i < 13; i++) { await answer(i % 4 !== 0); await page.click("#nextBtn"); }
  await page.click("#nextBtn");
  await page.waitForSelector(".bigscore");
  assert.strictEqual((await page.textContent(".bigscore")).trim(), "9/13");
  assert.match(await page.textContent(".cards"), /Timing[\s\S]*By rule/);
  assert.strictEqual(await page.locator(".qitem[open]:not(.hidden)").count(), 4, "the 4 missed questions are open");
  assert.match(await page.textContent(".qitem:not(.hidden) .whatwrong"), /You chose .* but the correct answer is/);
  assert(await page.locator(".qitem .passage-r").count() >= 1);
  await page.click("#coachBtn");
  const coach = await page.inputValue("#coachText");
  assert.match(coach, /^SAT Reading & Writing practice results/);
  assert.match(coach, /WRONG \| RW-[A-Z]+-\d+ \|/);
  assert.match(coach, /Passage: /);
  assert.match(coach, /which rules to drill next/i);
  if (process.env.COACH_OUT_RW) require("fs").writeFileSync(process.env.COACH_OUT_RW, coach);
  await page.click("#overlay .close");
  await shot("rw-06-results");

  // ------------------------------------------------ progress, trouble spots, separate storage
  step("progress by rule, trouble spots, separate storage from math");
  await page.click("#homeBtn");
  assert.match(await page.textContent("body"), /Rules[\s\S]*Mastery/);
  assert(!(await page.isDisabled("#retryBtn")));
  const keys = await page.evaluate(() => Object.keys(localStorage));
  assert(keys.includes(KEY));
  assert(!keys.includes("satMathPractice.v1") || await page.evaluate(() => !JSON.parse(localStorage.getItem("satMathPractice.v1")).sessions.length));
  await shot("rw-07-home-progress");

  // ------------------------------------------------ full R&W section
  step("full Reading & Writing section: 2 x 27 questions with routing");
  await page.click("#fullBtn");
  assert.strictEqual(await page.textContent("#secTitle"), "Section 1, Module 1: Reading and Writing");
  assert.match(await page.textContent("#timer"), /^3[12]:\d\d$/);
  assert.match(await page.textContent("#navBtn"), /Question 1 of 27/);
  const m1doms = (await active()).items.map((i) => i.id);
  for (let i = 0; i < 27; i++) { await answer(i < 20); await page.click("#nextBtn"); }
  await page.click("#nextBtn");
  await page.waitForSelector("#beginM2");
  assert.match(await page.textContent(".between"), /27 questions and 32 minutes/);
  assert.strictEqual((await active()).route, "m2hard", "20/27 routes to the harder module");
  await page.click("#beginM2");
  assert.strictEqual(await page.textContent("#secTitle"), "Section 1, Module 2: Reading and Writing");
  const m2ids = (await active()).items.map((i) => i.id);
  assert.strictEqual(new Set([...m1doms, ...m2ids]).size, 54, "no repeats across the two modules");
  for (let i = 0; i < 27; i++) { await answer(i % 3 !== 0); await page.click("#nextBtn"); }
  await page.click("#nextBtn");
  await page.waitForSelector(".bigscore");
  assert.match(await page.textContent(".scorecard"), /Estimated SAT Reading & Writing score[\s\S]*Module 1: 20\/27[\s\S]*harder/);
  await shot("rw-06b-full-results");

  // ------------------------------------------------ combined summary from the R&W page
  step("combined summary for Claude from the R&W page");
  await page.click("#homeBtn");
  await page.selectOption("#cRange", "all");
  await page.click("#coachAll");
  await page.waitForSelector("#coachText");
  const all = await page.inputValue("#coachText");
  assert.match(all, /=+ MATH =+\nNo Math practice yet\./);
  assert.match(all, /=+ READING & WRITING =+/);
  assert.match(all, /Rules, weakest first/);
  assert.match(all, /Reading & Writing session 3 \(most recent\): Full Reading & Writing Section, finished /);
  assert(all.indexOf("Reading & Writing session 3 (most recent)") < all.indexOf("Reading & Writing session 1:"), "newest first");
  assert(await page.evaluate(() => window.SAT_QUESTIONS[0].id.startsWith("RW") && window.SAT_RULES.length > 0 && !!window.SAT_BANKS.math), "math bank loaded without replacing the R&W bank");
  await page.click("#overlay .close");

  // ------------------------------------------------ second student: placement
  step("second student with no score: R&W placement check");
  await page.selectOption("#profSel", "__new");
  await page.fill("#nsName", "Sister");
  await page.click("#nsAdd");
  await page.waitForSelector("#placeBtn");
  await page.click("#placeBtn");
  const pd = [];
  for (let i = 0; i < 14; i++) { const q = await answer(i % 2 === 0); pd.push(q.domain); await page.click("#nextBtn"); }
  await page.waitForSelector(".bigscore");
  assert.match(await page.textContent(".scorecard"), /Placement Check[\s\S]*Rough estimate/);
  assert(["CRAFT", "INFO", "SEC", "EXPR"].every((d) => pd.includes(d)), "placement covers every domain: " + pd);
  const pl = await page.evaluate(() => window.SATApp.state().settings.placement);
  assert(pl.score >= 450 && pl.score <= 700, "half right gives a middle estimate: " + JSON.stringify(pl));
  await page.click("#homeBtn");
  await page.selectOption("#profSel", "p1");
  await page.waitForSelector("#playbookBtn");
  assert.strictEqual(await page.evaluate(() => window.SATApp.state().sessions.length), 3, "first student's sessions intact");

  // ------------------------------------------------ full-length test across both pages
  step("full-length test (harder version): R&W section, break, then Math on the other page, with a total");
  await page.selectOption("#ftLevel", "hard");
  await page.click("#ftBtn");
  await page.waitForSelector("#secTitle");
  assert.strictEqual(await page.textContent("#secTitle"), "Section 1, Module 1: Reading and Writing");
  assert.match((await active()).title, /Full-Length Test: Reading & Writing Section \(harder\)/);
  async function module(n, right) { for (let i = 0; i < n; i++) { await answer(right(i)); await page.click("#nextBtn"); } await page.click("#nextBtn"); }
  await module(27, () => true);
  await page.waitForSelector("#beginM2");
  assert.strictEqual((await active()).route, "top", "harder version: a strong Module 1 leads to the hardest Module 2");
  await page.click("#beginM2");
  await module(27, (i) => i % 2 === 0);
  await page.waitForSelector(".testnext");
  assert.match(await page.textContent(".testnext"), /Section 1 of 2 done[\s\S]*10-minute break/);
  await shot("rw-09-test-break");
  await page.click("#toMath");
  await page.waitForURL(/index\.html/);
  await page.waitForSelector("#secTitle");
  assert.strictEqual(await page.textContent("#secTitle"), "Section 1, Module 1: Math");
  assert(!/#test=/.test(page.url()), "the hand-off link is cleared");
  await module(22, (i) => i < 16);
  await page.waitForSelector("#beginM2");
  await page.click("#beginM2");
  await module(22, (i) => i % 2 === 0);
  await page.waitForSelector(".testtotal");
  const tot = await page.textContent(".testtotal");
  const m = tot.match(/Full-length SAT total(\d{3,4})[\s\S]*Reading & Writing: (\d{3})[\s\S]*Math: (\d{3})/);
  assert(m && +m[1] === +m[2] + +m[3], "total = R&W + Math: " + tot);
  await shot("rw-10-test-total");
  await page.click("#homeBtn");
  assert.match(await page.textContent("body"), /Start full-length test/, "the finished test is no longer in progress");
  await page.selectOption("#cSubj", "both");
  await page.click("#coachAll");
  await page.waitForSelector("#coachText");
  assert.match(await page.inputValue("#coachText"), /Full-length practice tests \(both sections, oldest first\):\n- .*: total \d{3,4} .* = Reading & Writing \d{3} \+ Math \d{3}, harder version/);
  await page.click("#overlay .close");
  await page.goto(base + "english.html");
  await page.waitForSelector("#playbookBtn");

  // ------------------------------------------------ parent area
  step("parent area renders every R&W question");
  await page.click("#parentBtn");
  await page.waitForSelector(".bank-q");
  const n = await page.locator(".bank-q").count();
  assert.strictEqual(n, await page.evaluate(() => window.SAT_QUESTIONS.length));
  assert.strictEqual(await page.locator(".bank-q .passage-r").count(), n);
  assert.strictEqual(await page.locator("#calcSet.hidden").count(), 1);

  // phone width
  await page.setViewportSize({ width: 390, height: 844 });
  await page.click("#homeBtn");
  const overflow = await page.evaluate(() => document.documentElement.scrollWidth > window.innerWidth + 1);
  assert(!overflow, "no horizontal scroll at phone width");
  await shot("rw-08-mobile");

  assert.deepStrictEqual(errors, [], "browser errors");
  console.log(`\nR&W E2E passed (${n} questions, ${nRules} rules, 0 page errors)`);
  await browser.close();
  if (!LIVE) server.close();
})().catch((e) => { console.error(e); process.exit(1); });
