# PSAT & SAT Practice: Math and Reading & Writing

A practice app for the digital PSAT/NMSQT and SAT. The **Math** page (`app/index.html`) and the **Reading & Writing** page (`app/english.html`) share one interface and switch with the tabs at the top.

The math section was first tuned for a student who already scores in the 700s, so the goal is the last 50–60 points. In practice that means three things: more accuracy on the hardest questions, faster pacing, and reaching for Desmos whenever it's the fastest route.

## Students and sharing

The first time anyone opens the site on a device, it asks **who's practicing**: a name, the test she's preparing for (PSAT/NMSQT, the default, or SAT), and her latest official SAT or PSAT scores (or blank). Progress is saved only in that browser and is never uploaded. If you share the link, everyone who opens it starts fresh with their own progress, and no one sees anyone else's results.

The app keeps **separate progress for each student**, in each subject. Pick the student from the **Student** menu at the top of either home page, or choose **+ Add a student…** to add one. Enter her latest official SAT or PSAT scores, or leave them blank if she hasn't taken either yet.

**No score yet? Placement Check.** A student without a score starts with a **Placement Check** in each subject. Math has 12 questions (about 19 minutes) and Reading & Writing has 14 (about 17 minutes). The questions adjust as she answers: each one is the difficulty that tells the most about her level, and they cover every domain. Afterward:

- every mode starts at her level
- the results page shows a rough estimate range
- explanations for every question are on the results page

In simulation, the estimate usually lands within 70–90 points of a student's true level, and the app keeps refining it as she practices. For a real baseline, an official full-length practice test in College Board's Bluebook app is still the best measure.

**SAT or PSAT/NMSQT.** Each student is set to one test (change it in the Parent area). The digital PSAT/NMSQT has the SAT's format: the same domains and question types, two adaptive modules per section, 54 Reading & Writing questions in 64 minutes and 44 Math questions in 70, with Desmos. For a PSAT student:

- scores use the PSAT scale: 160–760 per section and 320–1520 total. The SAT and PSAT share one scale, so the same performance earns the same score; the PSAT just stops at 760.
- full sections and full-length tests use the PSAT's mix: on College Board's labels its questions are about 40% Easy, 31% Medium, and 29% Hard, so PSAT sections draw heavily on the Easy level
- topics the PSAT/NMSQT doesn't test (circles, radians, and a few others) never appear
- full-length tests also show the **National Merit Selection Index**: (2 × Reading & Writing + Math) ÷ 10, from 48 to 228, and the Parent area shows an estimated Selection Index from her current levels in both subjects
- labels, pacing, and the coaching summary say PSAT

Rename or remove students in the Parent area. Progress that was in the browser before students were added belongs to the first student.

## Math: what's in it

**Timed Set (the everyday mode).** A short, test-like block: 11 questions (half a module, 17:25) or 22 (one module, 35:00). The 11-question set is the default in both subjects. Each set follows the real test's mix of question types: within each domain, skills appear in the same proportions as in College Board's Question Bank. Within each skill, it picks her trouble spots and questions she hasn't seen.

**Focus Set (narrowing in).** Once a student has answered about 25 questions, the Focus Set builds 11 questions on the **three skills where she's weakest right now**, each a little above her level in that skill.
- Questions she missed or answered slowly come back first.
- The home page names the three focus areas and her current chance on a hard question in each.
- In Math it can be limited to Desmos questions.
- As she improves, the focus areas move on to whatever is weakest next.

**How difficulty adapts to each student.** The app keeps a running estimate of each student's level in every skill, updated after every answer, with recent answers counting most.
- **Timed sets:** each domain's difficulty follows her level in that domain. A strong Algebra student gets harder Algebra questions even while her Geometry questions stay a step easier, and a student near the top of the scale gets almost only Hard and Very hard questions.
- **Adaptive Practice:** picks one question at a time from her weakest skills, at a difficulty just above her level in that skill.
- **The Challenge setting** in the Parent area sets how far above her level both aim: at her level, a little above (the default), or well above. Pace is either SAT pace (1:35 per question) or **speed training** (1:20 per question, which builds a time buffer for test day). It can focus on one domain or on Desmos questions only.

**Pacing coach** (optional, in any timed mode):

- under the timer, a live **ahead / on pace / behind** indicator
- on each question, a **stopwatch** that turns amber at the target time and red when it's time to guess, mark the question, and move on

**Desmos Speed Drill.** 8 Desmos-route questions. The calculator opens automatically, each question has a target time, and a "Desmos hint" button is available if she's stuck (it counts as half credit). The Desmos solution appears after each answer.

**Trouble Spots.** Re-serves every question she **missed, answered slowly, or needed a hint on**. A correct answer that took too long counts as a trouble spot, because on test day time costs points.

**Adaptive Practice.** Questions are chosen one at a time based on accuracy *and speed*, with feedback after each question or only at the end.

**Full Math Section.** Both modules, 2 × 22 questions at 35 minutes each. Choose **Like the real test** or **Harder than the real test**. The harder version puts more Hard and Very hard questions in Module 1 and routes Module 2 one level up. A student who gets 14 or more right on Module 1 is routed to the harder Module 2. You can save and exit between modules. At the end you get an estimated score.

**Desmos Playbook.** One page of the Desmos techniques that matter on the SAT: sliders for unknown constants, counting solutions, max/min, regression from a table, lists for statistics, equivalent expressions, degree mode, and when *not* to use Desmos. It's also reachable from inside the calculator panel.

**Full-Length Practice Test.** The whole SAT in one sitting, like test day:
- Reading & Writing (2 modules, 64 minutes)
- a 10-minute break, with a clock
- Math (2 modules, 70 minutes)

The test moves between the two pages on its own. It ends with a total score, the Reading & Writing and Math scores, and every question for review. Each test draws questions the student hasn't seen yet, in the real-test or harder version. A test in progress can be continued later from either home page.

**Scores stay in the background.** The home screens don't show the student's official score or the app's estimate. An estimated score appears on the results page right after a full section. The Parent area has a **Scores** card with the latest official score, the current estimate, and recent full-section estimates.

**Seeing the answers.**
- Practice modes (Adaptive Practice, Desmos Drill, Trouble Spots, Rule Drill) show the correct answer, the explanation, and the Desmos strategy or rule right after each question.
- Timed Sets show answers on the results page.
- The Full Math Section has an optional **Review Module 1 answers first** button between the modules. It doesn't use any Module 2 time, but skip it for a test-day dress rehearsal.
- On every review, missed and skipped questions open automatically. Each shows a plain line ("You chose B (…), but the correct answer is A (…)"), the choices marked red and green, the full explanation, and the faster Desmos route or rule.
- Filters show Missed & skipped / Correct but slow / Marked for review / All.

**Getting pointers from Claude.**
- The **Get pointers from Claude** card on either home page builds **one summary of many sessions in both subjects**. Choose the sessions (new since the last summary, the last 7 or 30 days, or everything) and the subjects (both, or one).
- "New since the last summary" picks up where the last copied, shared, or downloaded summary left off, so a week of short sets goes to Claude in one paste.
- **Every summary carries the whole history**, whatever period you pick:
  - a dated **week-by-week progress log** (questions, accuracy, accuracy on Hard and Very hard questions, time against target, and her level at the end of each week)
  - every full section and full-length test
  - overall skill levels

  Sessions in the chosen period come first, newest first, so Claude focuses on recent work but can see what has improved and what keeps coming back.
- Every results page also has a button for that one session, with the same history attached.
- Downloaded files are named with the date and time, for example `sat-pointers-ava-2026-12-01-1635.txt`. The **Progress log** table in the Parent area shows the same week-by-week numbers.
- The summary is plain text:
  - **what it is and what to do with it** at the very top: a student preparing for the test, sharing her practice record so Claude can coach her toward her goal by test day (and, for the PSAT/NMSQT, that it is also the National Merit qualifying test for juniors)
  - **context for Claude**: the test she's preparing for, her test date and goal (she sets them herself in the bar under the title on either home page; both optional), her latest official scores and the app's estimates, the test's format, and what the app's modes, difficulty labels, target times, and notes mean, so the advice can name the right practice
  - each subject's skills (weakest first), rules for Reading & Writing, and trouble spots
  - every question in every session, with its ID, result, time against target, and Desmos use
  - for misses: the question (tables kept as rows and cells), the answer given, the correct answer, and the app's explanation
  - a request for focused coaching, including a plan that splits time between the subjects, a plan for the days left before the test (when a test date is set), and whether the goal looks realistic (when a goal is set)
- **Copy** it, **Share** it from a phone, or **Download** it as a text file, then paste or attach it in a chat with Claude.
- Nothing is sent anywhere automatically.

**Results after every session** cover:

- **Timing:** time used vs. allowed, average per question, correct-but-slow count, time spent on missed questions, and the biggest time sinks
- **Desmos use:** how often she opened Desmos on Desmos questions; accuracy and time with vs. without it; "missed Desmos opportunities"
- a worked solution and Desmos strategy for every question

**Starting level.** Each student starts at her latest official score, entered when she's added, or with a Placement Check if she doesn't have one. The score can be changed in the Parent area. After about 20 answers, the app's own estimate takes over.

**Test-like interface.** Timer with Hide, Calculator (Desmos) panel, Reference sheet, Directions, Mark for Review, answer cross-out, grid-in answer preview, question navigator, and a Check Your Work page.

**Parent area** (bottom of the home page, optional PIN):

- answer key with explanations
- "Remove from practice" switch for each question
- baseline score (blank if she hasn't taken the SAT), Challenge level, and calculator setting
- the week-by-week progress log
- add, rename, or remove students
- export, import, and reset of progress (per student and subject)

## Math question bank

There are 513 original questions, at least 100 in every domain. 30 of them have a figure, graph, or table:

| Domain | Count | Easy / Medium / Hard / Very hard |
|---|---|---|
| Algebra | 150 | 28 / 25 / 69 / 28 |
| Advanced Math | 122 | 16 / 13 / 44 / 49 |
| Problem-Solving & Data Analysis | 129 | 24 / 21 / 59 / 25 |
| Geometry & Trigonometry | 112 | 12 / 16 / 50 / 34 |

- **80 Easy questions for the PSAT/NMSQT** (`EA`, `ED`, `EP`, `EG` ids): College Board's Easy level, one or two steps, in 20 families whose answers are re-derived by computer. Full SAT sections don't use them; PSAT sections and adaptive sets for students at that level do.
- **45 questions are SAT-only**: circles, angles in radians, the sine-cosine complementary-angle identity, and rational exponents. College Board's Question Bank shows the PSAT/NMSQT doesn't test those topics, so PSAT practice leaves them out.

- **153 are Desmos-route questions** (graphing is the intended fast route).
- **23 by-hand questions also show a "Desmos alternative"**, so 176 questions teach a Desmos method.
- **213 are question families** (`FA`, `FD`, `FP`, `FG` ids): 57 common SAT patterns, each with several sets of numbers. The newest 32 are modeled on College Board's Question Bank, in the skills it uses most (Linear functions above all), with new numbers and contexts.
  - Each family's code writes the question and explanation.
  - A separate computer check re-solves every version from its raw numbers.
  - Multiple-choice distractors come from specific mistakes, such as a dropped minus sign, a unit converted with the wrong factor, or the extraneous root.
- **About 62% are multiple choice**, so full sections can keep the real test's mix of about 75% multiple choice and 25% grid-in across several tests.
- **38 were added for a newer student** (`MM-xx`): 16 Medium questions, which the bank had few of, plus Hard and Very hard ones in every domain.
- A top-band set of 26 questions targets what separates a high score from a near-perfect one: tangency and number-of-solutions conditions with parameters, regressions, cubic behavior, messy systems, and statistics from lists.
- All 19 official SAT math skills are covered.

Every answer key went through several review rounds before it could reach the app. See [review/REVIEW.md](review/REVIEW.md) for the details and [review/answer-key.md](review/answer-key.md) for a readable answer key.

## Reading & Writing

This page is built around **must-know rules**. Each of its 461 questions is tied to one of 21 high-impact rules, with at least 100 in each domain: Standard English Conventions 120, Expression of Ideas 109, Craft and Structure 117, and Information and Ideas 115. They include:

- 18 dense, official-style hard questions (100–150-word research passages and long-sentence grammar), calibrated against College Board's Question Bank
- 59 Easy questions for the PSAT/NMSQT (`RW-EZ-xx`): short passages with the clue right next to the blank, across all ten skills
- 51 added for a newer student and for full sections (`RW-M-xx`): Medium grammar and transitions, notes questions, two-text and literary questions, and the two grammar topics that were missing (a statement that reports a question, and an essential clause that takes no commas)
- 248 more (`RW-SB`, `RW-EB`, `RW-CB`, `RW-IB`), mostly Hard and Very hard:
  - about four more per grammar rule, with the blank buried in long sentences
  - 40 transitions and 31 notes questions
  - 30 words-in-context questions, some from public-domain literature (Shelley, Dickens, Thoreau, Austen)
  - purpose, structure, and two-text questions on real research
  - evidence, data-table, inference, and central-idea questions

Its questions are weighted toward the question types that are pure rules: grammar/punctuation, transitions, and student-notes questions. Those make up about half of each module and can be answered in 20–40 seconds once the rules are automatic.

- **Must-Know Rules:** every rule on one page, ordered by points, each with an example, the trap the test sets, and a "Drill this rule" button. Covers:
  - punctuation: joining sentences, colons, nonessential elements, no punctuation in the core, *however*, possessives
  - grammar: agreement, pronouns, tense, modifiers, complete sentences and parallel forms
  - transitions and notes questions
  - reading strategies: words in context, purpose, cross-text, evidence, data, inferences, main idea
  - pacing
- **Rule Drill:** shows the rule, then questions that test only that rule, with the rule and its trap repeated after every answer. The home page preselects her weakest rule.
- **Timed Set:** 9, 13, or 27 questions at SAT pace (1:11 per question) or speed training (1:00 per question). One focus option is "Grammar, transitions & notes", the fast-points block. Results show **which rules cost points** and recommend what to drill next.
- **Full Reading & Writing Section:** both modules, 2 × 27 questions at 32 minutes each, in the official domain order. Seventeen or more right on Module 1 leads to the harder Module 2. You get an estimated score at the end.
- **Trouble Spots**, **Adaptive Practice**, and the pacing coach work as they do in Math, starting from the student's own Reading &amp; Writing score.
- Math and Reading & Writing keep **separate progress**.

The bank has enough questions for about seven full Reading & Writing sections before any question repeats. After that, repeats favor the ones she missed.

## Running it

It is a static web page with no server and no install.

- **On one computer:** open `app/index.html` (Math) or `app/english.html` (Reading & Writing) in Chrome, Edge, or Safari. The math renders offline. The Desmos calculator needs an internet connection.
- **As a website (recommended):** the included GitHub workflow publishes `app/` to GitHub Pages. One-time setup: in the repo, go to **Settings → Pages → Source** and choose **GitHub Actions**. After the next push to `main`, the site is at `https://<your-user>.github.io/<repo>/`.

Progress is saved in the browser, so use the same computer and browser each time. To move to another computer, use Export/Import in the Parent area.

### Desmos API key

The app loads Desmos with the public demo API key from Desmos's documentation (in `app/js/app.js`, `DESMOS_URL`). If Desmos ever rejects that key, request a free key at <https://www.desmos.com/api> and paste it in. If the calculator can't load, the panel shows a link to open desmos.com/calculator in a new tab.

## Adding or editing questions

Questions are written in Python under `bank/`. Each one has a `verify` function that re-derives the answer from scratch with SymPy. The build refuses to export a question if its key doesn't match the computed answer.

```bash
pip install sympy
cd tools && npm ci && cd ..
python3 tools/build_bank.py     # verify every math question and regenerate app/js/questions.js
python3 tools/build_rw.py       # check the Reading & Writing bank and regenerate app/js/rw_questions.js
node tools/check_render.js      # compile every math snippet with KaTeX
node tools/test_engine.js       # grading, adaptivity, pacing, and scoring tests
node tools/e2e.js               # drives the Math page in a browser (needs Playwright)
node tools/e2e_rw.js            # drives the Reading & Writing page
node tools/e2e_edge.js          # reloads mid-test, time running out, two tabs, switching students, full storage
node tools/sim_students.js math # simulated students: six months of practice through the real engine (also: rw, and --psat)
```

Math goes inside `\( ... \)` or `\[ ... \]`. A plain `$` is just a dollar sign.

## Notes and limits

- The score estimate comes from a statistical model of question difficulty (a Rasch model). It's a useful guide, not an official College Board conversion.
- Target times per question in Math: 0:45 for Easy, 1:00 for Medium, 1:30 for Hard, 2:00 for Very hard (Reading & Writing: 0:40, 0:45, 1:05, 1:25). A correct answer more than 30% over its target is counted as "slow".
- Most geometry questions describe their figures in words; 13 math questions (FIG-01 to FIG-13) include a drawn graph, chart, or diagram.
- The bank has enough questions for about seven or eight full-length tests (both sections) without repeating a question, plus many short timed sets. Once a student has seen everything at her level, the app re-serves trouble spots first.
- Progress is saved in the browser on this device (about 150–200 KB per subject per student after six months of daily practice; browsers allow about 5 MB). If the browser's storage ever fills, the app keeps the latest 40 sessions question by question and the older ones as summary statistics, and warns once if it still can't save. Safari on iPhone and iPad may clear a site's saved data after about a week without a visit, so export a backup from the Parent area now and then.
- Using the app in two tabs at once is safe: each tab picks up the other's saved progress. Keep one session going at a time per student, though; only one in-progress session can be resumed.
- This is an independent practice tool and isn't affiliated with or endorsed by College Board. SAT is a trademark of College Board.
