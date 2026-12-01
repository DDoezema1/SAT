// End-to-end edge cases: reloads at awkward moments, the timer running out on the review page,
// a full-length test across both pages, switching students, two tabs open, and full storage.
// Usage: node tools/e2e_edge.js   (serves ./app on a local port; Desmos is stubbed)
const { chromium } = require("playwright");
const http = require("http");
const fs = require("fs");
const path = require("path");
const assert = require("assert");

const ROOT = path.join(__dirname, "..", "app");
const TYPES = { ".html": "text/html", ".js": "text/javascript", ".css": "text/css", ".woff2": "font/woff2" };
const server = http.createServer((req, res) => {
  const p = path.join(ROOT, decodeURIComponent(req.url.split("?")[0]).replace(/^\/$/, "/index.html"));
  if (!p.startsWith(ROOT) || !fs.existsSync(p)) { res.writeHead(404); return res.end(); }
  res.writeHead(200, { "Content-Type": TYPES[path.extname(p)] || "application/octet-stream" });
  fs.createReadStream(p).pipe(res);
});
const step = (s) => console.log("  - " + s);
const MATH = "satMathPractice.v1";

(async () => {
  await new Promise((r) => server.listen(0, r));
  const url = `http://localhost:${server.address().port}/`;
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ viewport: { width: 1366, height: 860 } });
  await ctx.route(/desmos\.com\/api/, (route) => route.fulfill({ contentType: "text/javascript",
    body: "window.Desmos={GraphingCalculator(el){el.innerHTML='[Desmos stand-in]';return{resize(){},destroy(){}};}};" }));
  const errors = [], dialogs = [];
  const watch = (pg, tag) => {
    pg.on("pageerror", (e) => errors.push(tag + ": " + e.message));
    pg.on("console", (m) => { if (m.type() === "error") errors.push(tag + ": " + m.text()); });
    pg.on("dialog", (d) => { dialogs.push(tag + ": " + d.message()); d.accept(); });
  };
  const page = await ctx.newPage();
  watch(page, "tab1");

  const S = (pg = page) => pg.evaluate(() => JSON.parse(JSON.stringify(window.SATApp.session())));
  const stored = (key = MATH, pg = page) => pg.evaluate((k) => JSON.parse(localStorage.getItem(k)), key);
  async function answer(pg = page) {
    const q = await pg.evaluate(() => { const s = window.SATApp.session(); return window.SAT_QUESTIONS.find((q) => q.id === s.items[s.idx].id); });
    if (q.type === "mc") await pg.click(`.choice[data-o="${q.answer}"]`);
    else await pg.fill("#sprIn", String(eval(q.answer)).slice(0, 5));
  }
  /** Run the module clock down to zero (the app submits the module itself). */
  const expire = async (pg = page) => { await pg.evaluate(() => { window.SATApp.session().timeLeft = 1; }); };

  await page.goto(url);
  await page.waitForSelector(".welcome");
  await page.fill("#nsName", "Student A");
  await page.selectOption("#nsTest", "sat");
  await page.fill("#nsMath", "750");
  await page.fill("#nsRW", "690");
  await page.click("#nsAdd");
  await page.waitForSelector("#fullBtn");

  // ---------------------------------------------------------------- reload in the middle of a module
  step("reload in the middle of a timed module: answers, position and clock survive");
  await page.click("#fullBtn");
  await page.waitForSelector("#test");
  for (let i = 0; i < 3; i++) { await answer(); await page.click("#nextBtn"); }
  const before = await S();
  await page.reload();
  await page.click("#resumeBtn");
  await page.waitForSelector("#test");
  const after = await S();
  assert.strictEqual(after.idx, 3);
  assert.deepStrictEqual(after.items.slice(0, 3).map((i) => i.resp), before.items.slice(0, 3).map((i) => i.resp));
  assert(after.timeLeft <= before.timeLeft && after.timeLeft > before.timeLeft - 15, `clock ${before.timeLeft} -> ${after.timeLeft}`);

  // ---------------------------------------------------------------- time runs out on Check Your Work
  step("time runs out on the Check Your Work page: the module is submitted");
  await page.click("#navBtn");
  await page.click("#toReview");
  await page.waitForSelector(".reviewpage");
  await expire();
  await page.waitForSelector(".between", { timeout: 5000 });
  assert(dialogs.some((d) => /Time's up for Module 1/.test(d)), dialogs.join(" | "));
  let s = await S();
  assert.strictEqual(s.moduleNo, 2);
  assert.strictEqual(s.phase, "between");
  assert.strictEqual(s.done[0].items.filter((i) => i.locked).length, 22, "every Module 1 question was recorded");

  // ---------------------------------------------------------------- reload between modules
  step("reload between modules: Module 2's clock doesn't start until Begin");
  await page.reload();
  await page.click("#resumeBtn");
  await page.waitForSelector(".between");
  await page.waitForTimeout(2200);
  s = await S();
  assert.strictEqual(s.timeLeft, 35 * 60);
  await page.click("#beginM2");
  await page.waitForSelector("#test");
  await expire();
  await page.waitForSelector(".bigscore", { timeout: 5000 });
  const fullRec = (await stored()).sessions.slice(-1)[0];
  assert.strictEqual(fullRec.modules.length, 2);
  assert.strictEqual(fullRec.modules[1].items.length, 22);
  assert(!("hint" in fullRec.modules[0].items[0]) || fullRec.modules[0].items[0].hint === true, "stored items omit false flags");
  await page.click("#homeBtn");

  // ---------------------------------------------------------------- full-length test, reload during the break
  step("full-length test: R&W page, reload during the break, then Math, with a total score");
  await page.click("#ftBtn");
  await page.waitForURL(/english\.html/);
  await page.waitForSelector("#test");
  await expire(); await page.waitForSelector(".between", { timeout: 5000 });
  await page.click("#beginM2"); await page.waitForSelector("#test");
  await expire(); await page.waitForSelector("#toMath", { timeout: 5000 });
  await page.reload();   // during the 10-minute break
  await page.waitForSelector("#ftBtn");
  assert.match(await page.textContent("body"), /Next: the Math section/);
  await page.click("#ftBtn");
  await page.waitForURL(/index\.html|\/$/);
  await page.waitForSelector("#test");
  assert(/Full-Length Test: Math/.test((await S()).title));
  await page.reload();   // in the middle of the Math section
  await page.click("#resumeBtn");
  await page.waitForSelector("#test");
  assert((await S()).testId, "resumed session still belongs to the test");
  await expire(); await page.waitForSelector(".between", { timeout: 5000 });
  await page.click("#beginM2"); await page.waitForSelector("#test");
  await expire(); await page.waitForSelector(".testtotal", { timeout: 5000 });
  const prof = await stored("satProfiles.v1");
  const t = prof.list[0].tests[0];
  assert.strictEqual(t.stage, "done");
  assert.strictEqual(t.total, t.rw.score + t.math.score);
  await page.click("#homeBtn");

  // ---------------------------------------------------------------- switching students mid-session
  step("switch students with a session in progress: each student keeps their own");
  await page.click("#practiceBtn");
  await page.waitForSelector("#test");
  await answer(); await page.click("#nextBtn"); await page.waitForSelector(".feedback");
  const aSession = (await S()).id;
  await page.click("#moreBtn"); await page.click("#saveExit");
  await page.waitForSelector("#resumeBtn");
  await page.selectOption("#profSel", "__new");
  await page.fill("#nsName", "Student B");
  await page.click("#nsAdd");
  await page.waitForSelector("#placeBtn");
  assert.strictEqual(await page.locator("#resumeBtn").count(), 0, "B doesn't see A's session");
  await page.selectOption("#profSel", "p1");
  await page.waitForSelector("#resumeBtn");
  assert.strictEqual((await S()).id, aSession);

  // ---------------------------------------------------------------- two tabs
  step("two tabs on the same student: neither tab erases the other's work");
  await page.click("#resumeBtn"); await page.waitForSelector("#test");
  await page.click("#moreBtn"); await page.click("#endNow");
  await page.waitForSelector(".bigscore"); await page.click("#homeBtn");
  const nBefore = (await stored()).sessions.length;
  const tab2 = await ctx.newPage();
  watch(tab2, "tab2");
  await tab2.goto(url);
  await tab2.waitForSelector("#practiceBtn");
  await tab2.click("#practiceBtn");
  await tab2.waitForSelector("#test");
  for (let i = 0; i < 2; i++) { await answer(tab2); await tab2.click("#nextBtn"); await tab2.waitForSelector(".feedback"); await tab2.click("#nextBtn"); }
  await tab2.click("#moreBtn"); await tab2.click("#endNow");
  await tab2.waitForSelector(".bigscore");
  // tab 1 was sitting on its home page the whole time; now it does a session of its own
  await page.click("#practiceBtn");
  await page.waitForSelector("#test");
  await answer(); await page.click("#nextBtn"); await page.waitForSelector(".feedback");
  await page.click("#moreBtn"); await page.click("#endNow");
  await page.waitForSelector(".bigscore");
  const after2 = await stored();
  assert.strictEqual(after2.sessions.length, nBefore + 2, "both tabs' sessions are saved");
  await tab2.close();
  await page.click("#homeBtn");

  // ---------------------------------------------------------------- a PSAT student
  step("PSAT/NMSQT student: PSAT labels, a full-length test on the 320-1520 scale, and the Selection Index");
  await page.selectOption("#profSel", "__new");
  await page.fill("#nsName", "Student C");
  assert.strictEqual(await page.inputValue("#nsTest"), "psat", "PSAT/NMSQT is the default");
  await page.fill("#nsMath", "600");
  await page.fill("#nsRW", "620");
  await page.click("#nsAdd");
  await page.waitForSelector("#ftBtn");
  assert.match(await page.textContent("h1"), /PSAT Math Practice/);
  assert.match(await page.textContent("body"), /The whole PSAT\/NMSQT in one sitting/);
  await page.click("#ftBtn");
  await page.waitForURL(/english\.html/);
  await page.waitForSelector("#test");
  await expire(); await page.waitForSelector(".between", { timeout: 5000 });
  await page.click("#beginM2"); await page.waitForSelector("#test");
  await expire(); await page.waitForSelector("#toMath", { timeout: 5000 });
  assert.match(await page.textContent(".scorecard"), /Estimated PSAT Reading & Writing score/);
  await page.click("#toMath");
  await page.waitForURL(/index\.html|\/$/);
  await page.waitForSelector("#test");
  assert.match((await S()).title, /Full-Length PSAT: Math/);
  await expire(); await page.waitForSelector(".between", { timeout: 5000 });
  await page.click("#beginM2"); await page.waitForSelector("#test");
  await expire(); await page.waitForSelector(".testtotal", { timeout: 5000 });
  const pt = (await stored("satProfiles.v1")).list.find((x) => x.name === "Student C").tests[0];
  assert.strictEqual(pt.test, "psat");
  assert(pt.rw.score >= 160 && pt.rw.score <= 760 && pt.math.score >= 160 && pt.math.score <= 760);
  assert.strictEqual(pt.si, (2 * pt.rw.score + pt.math.score) / 10);
  assert.match(await page.textContent(".testtotal"), new RegExp(`Full-length PSAT/NMSQT total[\\s\\S]*National Merit Selection Index: ${pt.si}`));
  await page.click("#homeBtn");
  // the student sets her own test date and goal on her home page; they go into the summary for Claude
  await page.fill("#tdIn", "2027-10-13");
  await page.fill("#tgIn", "1250");
  await page.click("#goalBtn");
  assert.match(await page.textContent("#goalMsg"), /Saved\. \d+ days to go\./);
  const prC = (await stored("satProfiles.v1")).list.find((x) => x.name === "Student C");
  assert.strictEqual(prC.testDate, "2027-10-13");
  assert.strictEqual(prC.target, 1250);
  await page.click("#coachAll");
  await page.waitForSelector("#coachText");
  const sumC = await page.inputValue("#coachText");
  assert.match(sumC, /^PSAT\/NMSQT practice summary[\s\S]*WHAT THIS IS\nI'm a high school student preparing for the PSAT\/NMSQT[\s\S]*National Merit Scholarship Program/);
  assert.match(sumC, /Test date: .*Oct 13, 2027 \(\d+ days away\)\.\n- Goal: a total of 1250\./);
  assert.match(sumC, /My test is \d+ days away: how to use that time/);
  await page.click("#overlay .close");
  // the parent area switches a student between the tests
  await page.click("#parentBtn");
  await page.waitForSelector("#testSet");
  assert.strictEqual(await page.inputValue("#testSet"), "psat");
  assert.match(await page.textContent(".cards"), /Estimated National Merit Selection Index from current levels: \d{2,3}/);

  await page.selectOption("#testSet", "sat");
  await page.click("#saveSet");
  await page.click("#homeBtn");
  assert.match(await page.textContent("h1"), /^SAT Math Practice/);
  await page.selectOption("#profSel", "p1");
  await page.waitForSelector("#fullBtn");

  // ---------------------------------------------------------------- storage
  step("storage: size of a heavy user's history, then a full browser storage");
  const sizes = await page.evaluate((rec) => {
    const st = window.SATApp.state();
    const many = [];
    for (let i = 0; i < 150; i++) many.push(Object.assign({}, rec, { id: "x" + i, date: Date.now() - i * 864e5 }));
    st.sessions = many;
    return { full: JSON.stringify(st).length, perSession: JSON.stringify(rec).length };
  }, fullRec);
  console.log(`    150 full sections stored question by question: ${Math.round(sizes.full / 1024)} KB (${sizes.perSession} characters each)`);
  assert(sizes.full < 1.2e6, "one subject's history stays well under the browser's storage limit");
  // fill the rest of this origin's storage, leaving room for the trimmed history but not the full one
  const fill = await page.evaluate((need) => {
    localStorage.removeItem("junk");
    let lo = 0, hi = 12e6;
    while (hi - lo > 1000) {
      const mid = (lo + hi) >> 1;
      try { localStorage.setItem("junk", "x".repeat(mid)); lo = mid; } catch (e) { hi = mid; }
    }
    localStorage.setItem("junk", "x".repeat(Math.max(0, lo - need)));
    return lo;
  }, Math.round(sizes.full * 0.5));
  console.log(`    browser storage limit here: about ${Math.round(fill / 1e6 * 10) / 10} million characters`);
  dialogs.length = 0;
  await page.click("#practiceBtn");
  await page.waitForSelector("#test");
  await page.click("#moreBtn"); await page.click("#saveExit");
  const trimmed = await stored();
  assert(trimmed && trimmed.sessions.length === 40, "oldest sessions kept as stats: " + (trimmed && trimmed.sessions.length));
  assert(trimmed.history.length >= 110, "trimmed sessions moved to history");
  assert.deepStrictEqual(dialogs, [], "no warning when trimming was enough");
  // now leave no room at all
  await page.evaluate(() => { const j = localStorage.getItem("junk"); try { localStorage.setItem("junk", j + "x".repeat(2e6)); } catch (e) {
    let lo = j.length, hi = j.length + 4e6; while (hi - lo > 100) { const m = (lo + hi) >> 1; try { localStorage.setItem("junk", "x".repeat(m)); lo = m; } catch (e2) { hi = m; } } } });
  await page.click("#resumeBtn");
  await page.waitForSelector("#test");
  await answer();
  await page.click("#nextBtn"); await page.waitForSelector(".feedback");
  await page.waitForTimeout(300);
  assert(dialogs.some((d) => /refused to save your progress/.test(d)), "warns once when nothing can be saved: " + dialogs.join(" | "));
  assert.strictEqual(dialogs.filter((d) => /refused/.test(d)).length, 1, "warns only once");
  await page.evaluate(() => localStorage.removeItem("junk"));

  assert.deepStrictEqual(errors, [], "browser errors");
  console.log("\nEdge-case E2E passed");
  await browser.close();
  server.close();
})().catch((e) => { console.error(e); process.exit(1); });
