# Calibration against the official SAT

This compares the app with College Board's published specifications for the digital SAT, then lists what was changed as a result.

**Scope and limits.** College Board's site (satsuite.collegeboard.org) was blocked by the network policy of the environment this was built in. The specifications below therefore come from College Board's own documents as returned by web search, not from reading the documents directly. The official practice tests and the Educator Question Bank could not be opened at all, so the questions have **not** yet been compared one by one with real test questions. See "Not yet verified" at the end.

## Math

| Official specification | App before | Status |
|---|---|---|
| 2 modules × 22 questions (20 scored + 2 unscored pretest), 35 minutes each | Same | ✅ matches |
| Domains (of 40 scored): Algebra 13–15, Advanced Math 13–15, Problem-Solving & Data Analysis 5–7, Geometry & Trigonometry 5–7 | 7 / 7 / 4 / 4 per module (14/14/8/8 per test): PSDA and Geometry slightly overweighted | **Fixed:** 8 / 8 / 3 / 3 per module = 16 / 16 / 6 / 6 per test (the official counts plus the 4 pretest slots) |
| ≈75% multiple choice, ≈25% student-produced response | Not controlled. The bank is 45% grid-in, so a module could have about 10 grid-ins | **Fixed:** 5–6 grid-ins per 22-question module (2–3 per 11), spread through the module. Tested across 20 random draws per module type |
| Within a module, questions run from easiest to hardest | Same | ✅ matches |
| Module 2 still mixes easy, medium, and hard questions, with average difficulty set by Module 1 performance | Same design | ✅ matches. Harder vs. standard Module 2 average difficulty differs by 0.57 on the app's 1–3 scale (minimum 0.55 over 200 draws) |
| Desmos graphing calculator available on every math question; College Board notes that some questions are better done without a calculator | Same; questions tagged "Desmos" or "By hand" | ✅ matches |
| Some (not all) math questions are set in real-world contexts | Mix of context and pure-math items | ✅ matches |
| Official difficulty labels: Easy / Medium / Hard | Medium / Hard / Very hard | ⚠️ Intentional: the app's scale is shifted up for a student aiming at the top score band. Its "Medium" ≈ official Medium; its "Hard" and "Very hard" split the official Hard band |

## Reading & Writing

| Official specification | App before | Status |
|---|---|---|
| 2 modules × 27 questions (25 scored + 2 pretest), 32 minutes each | Same | ✅ matches |
| Domains: Craft & Structure ≈28% (13–15), Information & Ideas ≈26% (12–14), Standard English Conventions ≈26%, Expression of Ideas ≈20% (8–12) | 7 / 7 / 7 / 6 per 27-question module | ✅ matches |
| All questions are discrete four-option multiple choice, one passage (or passage pair) each | Same | ✅ matches |
| Each passage (or pair) is 25–150 words, where a "word" is 6 characters | Linted with a looser rule; 8 grammar passages were 7–24 words | **Fixed:** context sentences added to the 8 short passages; the build now enforces 25–150 by College Board's definition. Current range: 25–98 |
| Module order: Craft & Structure, then Information & Ideas, then Conventions, then Expression of Ideas; similar skills grouped, easiest to hardest | Timed sets ordered only by difficulty | **Fixed:** timed sets follow the official domain order, with skills grouped and easiest to hardest within each. Conventions questions are ordered by difficulty regardless of rule; that last detail comes from prep-company sources, not College Board |
| Question wording ("Which choice completes the text so that it conforms to the conventions of Standard English?", "…with the most logical transition?", "…most effectively uses relevant information from the notes…") | Same wording | ✅ consistent with the wording seen in search results. The third phrase was not found in search results, so it is still unverified |

## Question-by-question comparison with official practice tests 4, 7 and 10

Once satsuite.collegeboard.org was allowed, the PDF editions of official practice tests 4, 7 and 10 and their answer explanations were downloaded and analyzed: 198 Reading & Writing and 162 math questions. They were used only as a yardstick. No official question was copied into the app.

| What was measured | Official tests | App before | Action |
|---|---|---|---|
| Math answer format | Exactly 20 multiple choice + 7 grid-in per 27-question module (26%), all six modules | Fixed to ~25% in the previous round | ✅ confirmed |
| Hardest math topics (Module 2, last third) | Parameter giving exactly one or no solution, discriminant, *g(c+7)=4c*-style linear functions, exponential forms showing a value, factor with a parameter, circle equations, data displays, multi-step area/volume, unit conversion | All present in the app's Hard/Very hard set except squared-unit conversion | Added a squared-unit conversion (FIG-12) and an absolute-value equation (FIG-13) |
| Math questions with a figure, graph, or table | About 15% (graphs, dot plots, histograms, parallel-line and triangle diagrams; this is a lower bound from text matching) | 4 of 156 (3%) | **Added 11 figure questions** (graphs of lines, a parabola, an exponential, and a circle; a dot plot, a histogram, scatterplots, and a bar graph; parallel lines; a right triangle with an altitude). Every figure is drawn by code from the same numbers the verifier solves |
| R&W question wording | Same wording for every type | Same | ✅ confirmed (including the notes-question wording that search couldn't confirm earlier) |
| Words in Context share | 31 of 198 (16%), the single most common type | 4 of 67 (6%) | **Added 10**, including 2 from public-domain novels |
| Transitions share | 20 of 198 (10%) | 7 of 67 (10%) | ✅ matches |
| Grammar topics tested | Tense and verb forms most often (12 of 48), then punctuation between clauses, supplements, agreement, modifiers, possessives, series | Tense and verb forms 6 of 36 | **Added 4** tense/verb-form/agreement items |
| Literary passages | 16 of 198 (8%) | 2 of 67 (3%) | Added 2 (Jack London, Herman Melville) |
| Purpose, inference, data questions | 10%, 7%, 6% | 3%, 4%, 3% | Added 2 purpose, 2 inference, 1 data-table item |

Two grammar topics appeared once each in the 198 questions and weren't covered at first: end-of-sentence punctuation for a statement that reports a question, and punctuation of integrated (essential) relative clauses. Both are now covered (RW-M-20 and RW-M-19).

All new items went through the same checks as the rest of the bank:
- Math is re-derived by computer. This caught two errors before they shipped: two answer choices that were the same function in different forms, and a key/verifier mismatch.
- Reading & Writing passes the automated checks and a separate re-solve, which led to replacing two arguably defensible distractors.
- Every figure was rendered and inspected; one unreadable axis was fixed.

## Comparison with the College Board Question Bank (hardest tier)

The official Question Bank lists 1,925 math and 1,845 Reading & Writing questions, 610 of each rated Hard (split between score bands 6 and 7). A stratified sample of the hardest tier (Hard, band 7) was read for calibration: 54 math and 40 Reading & Writing questions. No official question was copied.

| What was measured | Official Hard, band 7 | App before | Action |
|---|---|---|---|
| Math: where the difficulty comes from | Often traps and awkward numbers rather than advanced concepts: percent-of-percent wording, "which function models this pricing," squared and cubed unit conversions, messy-number geometry, parametric solutions of dependent systems | Concepts as hard or harder, but mostly clean numbers and few of these trap types | **Added 13 math questions** (HM-01 to HM-13) in these styles, all computer-verified |
| Math: grid-in share / figures | 20 of 54 grid-in; 14 of 54 with a figure or table | 25% grid-in per module; figures added in #3 | ✅ |
| R&W: reading passage length | Median **120** words (range 61–150) | Median **46** words | **Added 14 dense reading questions** (median ~110 words) built on well-documented research and public-domain literature |
| R&W: hard question types | Command of Evidence (121 Hard), Boundaries (97), Inferences (72) lead | Few evidence and inference items | Added 4 evidence (support / weaken / quotation / table), 3 inference, 2 central idea, 2 purpose, 2 cross-text, 1 vocabulary |
| R&W: hard grammar | The blank is buried in long, complex sentences | Short, simple sentences | **Added 4 grammar questions** with long interruptions, "together with" subjects, and possessive + appositive structures |
| R&W difficulty labels | Hard means dense passages | Short passages labeled Hard / Very hard | Original reading items under 90 words **lowered one level**, so the hardest slots in timed sets go to the dense passages |

Every new math question passes the computer check (a planted wrong key was caught). Every new Reading & Writing question passes the consistency checks (a planted wrong key was caught) and a separate re-solve, with the facts in each passage checked.

## A second student and full Reading & Writing sections

The original bank was tuned for a student already scoring near the top of the scale. Two gaps showed up for a student who is just starting:

| Gap | Before | Now |
|---|---|---|
| Math Medium tier (official Medium ≈ the app's Medium) | 26 questions; only 4 each in Advanced Math and Geometry | 42, at least 8 in every domain |
| R&W Expression of Ideas (transitions and notes, 20% of the test) | 13 questions, too few for two 27-question modules (12 needed) | 29 |
| R&W Medium grammar | 1 question | 7 |
| Full R&W section | Not offered | Two 27-question modules with the official 7 / 7 / 7 / 6 domain blueprint, tested across 20 builds without repeats |

The Placement Check uses the same question difficulty scale as everything else. In simulation (200 students at each of five levels from 550 to 750), 80% of estimates land within 90 points of the true level. The average is on target up to 650 and runs 15–20 points low at 700–740, where a 12-question check runs out of harder questions to tell students apart.

## Several full-length tests

| What was measured | Target | Now |
|---|---|---|
| Questions per domain | 100+ in each of the 8 domains | Math 101 / 100 / 100 / 100; R&W 102 / 100 / 100 / 100 |
| Difficulty | Emphasis on Hard and Very hard | Math: 88% Hard or Very hard. R&W: 85% |
| Math answer format across repeated full sections | About 25% grid-in, like the real test | About 27% in each of the first four simulated full sections without repeats; tests 5&ndash;8 vary (30&ndash;70%) as the hardest multiple-choice questions run low |
| Full sections without a repeated question | Several | About 8 math and 7 Reading & Writing |

## Comparison with the full Question Bank (second round)

This round compared the whole app with College Board's Question Bank. The comparison used the full official list (2,095 math and 2,030 Reading & Writing questions, each with its skill and difficulty) and a stratified sample of 145 math and 60 Reading & Writing questions read in full: up to four Medium and four Hard per skill in math, and three per skill in Reading & Writing.

| What was measured | Official | App before | Action |
|---|---|---|---|
| Skill mix within each domain (math) | Linear functions 28% of Algebra; Nonlinear functions 49% of Advanced Math; Circles 18% of Geometry | Linear functions 18% of Algebra; Circles 35% of Geometry (the bank's mix carried into every set) | Sets and sections now draw skills in the official proportions. Over 200 simulated modules, each skill lands within about 7 points of its official share. 15 Linear functions questions were added |
| Math wording | &ldquo;the given equation,&rdquo; &ldquo;the given system of equations&rdquo; | &ldquo;the equation above&rdquo; in about two dozen questions | Reworded throughout |
| Math formats | Tables of values for linear functions; linear models rounded to the nearest whole number; partial fractions; &ldquo;which model type&rdquo;; interpreting a constant in context | Few of these | 32 questions added in these formats (Linear functions, Linear equations in two variables, Equivalent expressions, Two-variable data) |
| R&W passage length (median words) | Grammar 46&ndash;52, transitions 51, words in context 52 | 30&ndash;37 | Context sentences added to 172 passages; now 45&ndash;47. A sentence placed before the tested sentence can't change the answer |
| Copies of official questions | &mdash; | &mdash; | About a dozen of the newly written math questions first reused an official question's numbers or context; all were rewritten with new ones. A scan of every app question against all downloaded official questions found no remaining copies, only shared template wording (&ldquo;What is the solution to the given equation?&rdquo;), which official questions also repeat |

Still shorter than official: cross-text pairs (median 82 words vs. 140) and inference passages (56 vs. 83).

## The PSAT/NMSQT (December 2026)

College Board's Question Bank lists 1,955 PSAT/NMSQT and PSAT 10 Math questions and 2,029 Reading & Writing questions. Matching them to the SAT bank by question ID shows:

- **The PSAT draws on the SAT's questions.** All 2,029 Reading & Writing questions and 1,533 of the 1,955 Math questions are also SAT questions. The difficulty labels shift for PSAT takers: of the questions labeled Easy for the SAT, about 30% (Math) to 50% (R&W) are labeled Medium for the PSAT, and of those labeled Medium for the SAT, about 35-45% are labeled Hard for the PSAT. On the SAT's labels, the PSAT pool is about 40% Easy, 31% Medium, and 29% Hard. The app's PSAT sections follow that mix, which is why the bank needed an Easy level.
- **What the PSAT leaves out:** every Circles question, and SAT questions on angles in radians, the sine-cosine relationship between complementary angles, rational exponents and radicals, and a few complex rational expressions and statistics questions. The app tags its questions on those topics SAT-only (`bank/psat.py`) and keeps them out of PSAT practice.
- **The Easy level** (College Board's Easy) is new. A sample of 79 official Easy questions, about three per skill, set its style: one or two steps, a familiar setup, a context clue right next to the blank, and wrong choices that each come from one slip.
- **Score scale:** the digital SAT Suite shares one vertical scale, so the app estimates PSAT scores the same way as SAT scores and caps them at 760 per section. The National Merit Selection Index is (2 × R&W + Math) ÷ 10.
- **In simulation** (three students per subject, five runs, six months), PSAT students' estimates land within about 10 points of their true level in a typical month and within about 20 in nine months of ten. Every set is full length, and no PSAT set includes an SAT-only topic.

## Still not verified

- **Item-level statistics.** The app's difficulty labels are calibrated by comparison with the official Hard tier, but not with real student response data, so they are informed estimates.
- **The adaptive Bluebook versions** of these tests (22 and 27 questions per module) weren't available; the PDF editions use longer modules drawn from the same question pool.

## Sources

- [Assessment Framework for the Digital SAT Suite](https://satsuite.collegeboard.org/media/pdf/assessment-framework-for-digital-sat-suite.pdf)
- [Digital SAT Suite Specifications Overview](https://satsuite.collegeboard.org/media/pdf/digital-sat-test-spec-overview.pdf)
- [Math Specifications](https://satsuite.collegeboard.org/k12-educators/about/alignment/math)
- [Reading and Writing Specifications](https://satsuite.collegeboard.org/k12-educators/about/alignment/reading)
- [The SAT Math Section: Overview](https://satsuite.collegeboard.org/sat/whats-on-the-test/math/overview)
- [The SAT Reading and Writing Section](https://satsuite.collegeboard.org/sat/whats-on-the-test/reading-writing)
- [How the SAT Is Structured](https://satsuite.collegeboard.org/sat/whats-on-the-test/structure)
- [Official SAT Practice Test 4](https://satsuite.collegeboard.org/media/pdf/sat-practice-test-4-digital.pdf), [7](https://satsuite.collegeboard.org/media/pdf/sat-practice-test-7-digital.pdf), and [10](https://satsuite.collegeboard.org/media/pdf/sat-practice-test-10-digital.pdf), with their answer explanations
- [Digital SAT Suite Technical Manual](https://research.collegeboard.org/media/pdf/Digital%20SAT%20Suite%20of%20Assessments%20Technical%20Manual-FINAL.pdf)
- [SAT Suite Calculator Policy](https://satsuite.collegeboard.org/in-school-assessments/calculator-policy)
- [Texas alignment document (domain counts)](https://satsuite.collegeboard.org/media/pdf/tx-sat-suite-alignment-texas-standards.pdf) and [Kentucky alignment document](https://satsuite.collegeboard.org/media/pdf/ky-sat-suite-alignment-kentucky-standards.pdf)
- [SAT Suite Educator Question Bank help (difficulty levels)](https://satsuitequestionbank.collegeboard.org/help)
- Ordering of Conventions questions: [Acely SAT Reading & Writing guide](https://acely.com/sat-prep/sat-reading-and-writing-guide) and [Test Ninjas](https://test-ninjas.com/sat-reading-writing-question-types) (third-party)
