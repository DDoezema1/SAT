# How the questions were reviewed

No question reaches the app unless it passes every round below. Rounds 1, 2, and 4 are automated and run again on every change, both through `tools/build_bank.py` and in the GitHub workflow. That means an edit that breaks a question also breaks the build.

## Round 1: Independent computation of every answer key

Each question in `bank/*.py` comes with a `verify()` function that solves the problem again from the original data. It uses SymPy (exact algebra), brute-force search, or simulation. It does **not** copy the key.

- **Multiple choice:** exactly one of the four choices must equal the computed answer, that choice must be the keyed letter, and no two choices may be equal.
- **Grid-in:** the key must equal the computed value, and it must be enterable in the SAT answer box (5 characters, or 6 with a minus sign).
- **"Must be true" questions:** random simulations test every choice. For example, PSD-10 runs 4,000 random score lists and ADV-08 runs 40 random polynomials. Only the keyed choice may hold in every case.

Results: **151 of 156** questions were verified by computation. The other 5 (PSD-13, PSD-14, PSD-15, PSD-32, PSD-33) test the interpretation of a study's design, which can't be computed. They were reviewed by hand in Round 3.

*Checking the checker:* wrong keys were planted on purpose (a wrong grid-in answer, a wrong letter, and two identical choices). The build caught all three and refused to export.

## Round 2: Rendering

- `tools/check_render.js` compiles all 1,817 math snippets with KaTeX in strict mode: **0 errors**.
- `tools/e2e.js` opens the real app in Chromium and renders the entire bank. It found **one real bug**: in PSD-08, `\(7<x<9\)` was read by the browser as an HTML tag, which broke that explanation. The fix applies to the whole bank: the build now rewrites `<` and `>` inside math as `\lt` and `\gt`, and a lint rule fails the build if a raw `<` ever appears inside math again.

## Round 3: Line-by-line read-through

Every stem, choice, key, and explanation was re-read and re-solved, looking for anything the computer can't judge: ambiguous wording, conventions that differ from the SAT's, misleading distractors, and explanations that don't match their question. Fixes made:

| Question | Problem | Fix |
|---|---|---|
| ADV-05 | Asked "which of the following *equivalent* functions…", but three of the choices are not equivalent | Now asks which function "is equivalent to \(f\) and shows…" |
| ADV-12 | Asked for "the value of A" while the answer choices are also labeled A–D | Renamed the constant to \(r\) |
| PSD-12 | "A ratio of 3 to 5" didn't say which color was which | Now "The ratio of red marbles to blue marbles is 3 to 5" |
| GEO-07 | The stem mixed two descriptions of the same setup | Rewritten in the standard form: \(\sin x^\circ=\cos(3x-10)^\circ\), both angles acute |
| PSD-01, PSD-18 | Asked for an answer "in dollars" while the choices already show $ | Removed the redundant phrase |
| ALG-17 | The explanation listed a decimal that is not accepted | Explanation corrected |

## Round 4: Fairness and format

- **Answer-letter balance:** as written, few keys landed on D. A test-savvy student could exploit that. The app now shuffles statement choices on each attempt and randomly reverses numeric choices, so the numbers stay in order. Seven explanations that referred to choices by letter ("Choice B…") were rewritten to describe the choice itself, so they stay correct after shuffling.
- **Grid-in grading** follows the SAT rules, and every grid-in key in the bank was checked against the grader: any exact equivalent is accepted (7/2, 3.5, 3.50); a repeating decimal must fill the answer box and may be truncated or rounded (2/3 accepts .6666, .6667, 0.666, 0.667, but not .66 or .67).
- **Blueprint:** module assembly is tested to always produce 22 unique questions in the SAT domain mix (7 Algebra, 7 Advanced Math, 4 Problem-Solving & Data Analysis, 4 Geometry & Trigonometry), with the harder Module 2 measurably harder than the standard one.

## Top-band additions (second batch)

26 questions aimed at the top score band (`bank/top.py`, ids `TOP-xx`) and 23 "Desmos alternative" notes on by-hand questions (`bank/desmos_alt.py`) went through the same rounds:

- **Round 1:** all 26 verified by computation. Examples: TOP-02 counts distinct real roots for every integer \(c\) from \(-60\) to \(59\); TOP-03 scans \(2^x-x^2\) for sign changes; TOP-20 brute-forces every list of 5 positive integers. Wrong keys were planted in two of them, and the build caught both.
- **Round 2:** rendered in KaTeX and in the browser with no errors.
- **Round 3:** read through and re-solved. One fix: TOP-06 asked what "must be true" about one specific data set; it now asks which statements "are true".
- Every Desmos alternative was checked against the question's own numbers. For example, the GEO-02 note gives the diameter as \(2\sqrt{17}\approx8.25\), and the PSD-24 list has the right 20 values.

## Reading & Writing questions

English answers can't be computed, so these questions (67 in the first batch) went through different rounds. They are labeled "reviewed", not "computer-verified".

1. **Automated consistency checks** (`tools/build_rw.py`, run on every build and in CI):
   - every question links to a real rule
   - 4 distinct choices and exactly one blank in fill-in questions
   - passages within SAT length
   - no explanation refers to a choice by its letter (choices are shuffled)
   - **each explanation must quote the keyed choice exactly** in quotation marks, which catches a key typed with the wrong letter

   To test the checks, wrong letters were planted on three questions, and the build caught all three. (While doing this, I found that Python could run a stale cached copy of the bank; the build scripts now bypass that cache.)
2. **Separate re-solve:** I printed the reading and rhetoric questions with the answers hidden, solved each one again, and compared with the keys. Every key matched. Two items were tightened:
   - **RW-INF-01:** a wrong quotation could arguably support the original claim, so the claim was rewritten until exactly one quotation fits.
   - **RW-EXP-12:** the keyed answer said "became widely known", which the notes never state. Notes answers must stick to the notes, so it now says only what the notes support.
3. **Grammar items** were written against the rule they test, with distractors that each break a specific rule, and re-checked against that rule.
4. **Browser check:** all 67 questions render in the app, in the Parent area and in practice.

Passages use well-established facts (for example the 1815 Tambora eruption, the 1994 Card–Krueger study, and Fleming's 1928 observation). The quoted literary texts are public domain (Dickinson; Austen's *Pride and Prejudice*) and were checked against their standard wording.

## Questions for a newer student (third batch)

38 math questions (`bank/more_math.py`, ids `MM-xx`) and 51 Reading & Writing questions (`bank_rw/more.py`, ids `RW-M-xx`) were added. They give a second student without a score yet a Medium tier, and give Reading & Writing enough questions for full two-module sections.

**Math.** The same rounds as the earlier batches:
- **Computation:** every answer is re-derived by code. For example:
  - MM-09 tries every combination of notebooks and pens
  - MM-20 checks which value of \(c\) leaves the cubic with exactly two distinct real roots
  - MM-36 solves the sector equations

  Wrong keys planted in two questions (one grid-in, one multiple choice) were both caught.
- **Rendering:** all 2,571 math snippets compile in KaTeX, and all 220 questions render in the browser.
- **Read-through:** every explanation was checked against its own numbers. Three fixes were made before they shipped:
  - MM-14 named the wrong trap in its explanation
  - MM-19 gave the wrong point of tangency
  - MM-05 had a confusing note about rounding

**Reading & Writing.**
- **Automated checks:** all 51 questions pass the same checks as the rest of the bank.
- **A gap in the checks, now closed:** a planted wrong key on RW-M-24 (*its* → *their*) slipped through. The explanation quotes the wrong choice too ("“their” is plural"), so "the key is quoted somewhere" wasn't enough. The check now requires the keyed choice to be quoted **before** any wrong choice, and a quote can't be a different choice plus punctuation ("“Earth;”" no longer counts for "Earth"). One older explanation (RW-SEC-27) was reordered to meet the rule.
- **How much the checks catch:** every possible wrong-letter key on every question was tested, 465 in all.
  - The checks catch every wrong key on short-answer questions except three. Those three (RW-INF-01, RW-SEC-02, RW-SEC-33) have choices that contain quotation marks, so they were checked by hand.
  - Long-answer questions (sentences, quotations) can't be key-checked mechanically. For those, the review below is the check.
- **Key-by-key review:** every new question was re-read against its key, distractor by distractor. The review looked for any wrong choice that could also be defended. Examples:
  - RW-M-11 offers no other choice that states size
  - RW-M-15's awards choice is a similarity between the writers, not their themes
  - RW-M-42's "never encountered" finding is what the hypothesis predicts, so it doesn't weaken it
- **Facts and quotations:** facts were checked, including the 1858 telegraph cable, Wu's 1956 experiment, the 1977 Daphne Major drought, the 2018 Spanish cave-art dates and the critique of them, and Patterson's 1956 age of Earth. Literary quotations are public domain:
  - Austen's *Emma*
  - Alcott's *Little Women*
  - Douglass's *Narrative*

  Each was checked against its standard text.

## At least 100 questions per domain (fourth batch)

This batch added 181 math questions and 248 Reading & Writing questions, bringing every domain to at least 100.

**Math: question families** (`bank/fam_*.py`, ids `FA`/`FD`/`FP`/`FG`).
- **How a family works:** each family is one SAT pattern with several sets of numbers. Its code writes the stem, the explanation, and the key from the numbers.
- **An independent check:** a separate `verify()` re-solves each question from the raw numbers in a different way (SymPy `solve`, geometry objects, brute-force search, or `statistics`). A slip in a formula or in how a number is printed fails the build.
- **Bugs caught before shipping:**
  - The first build found a gym-membership question that divided by zero.
  - Ticket and coin problems counted the wrong kind of ticket or coin.
  - Two price totals didn't give whole-number answers.
  - Two "infinitely many / no solution" checks would always have failed.
  - A missing space after `\ge` would have broken rendering.
  - A geometry check returned the wrong value.
- **Multiple-choice conversion:** 116 family questions were converted to multiple choice. Each distractor comes from a named mistake, and the build checks that exactly one choice equals the computed answer.
- **Why it mattered:** before the conversion, simulated back-to-back full sections went from 27% grid-in to 70–90% grid-in after the third test, as the multiple-choice questions ran out. Afterward, the first four tests come out at about 27% grid-in, close to the real test's 25%. Tests 5–8 still vary (from 30% to 70%) because the hardest multiple-choice questions run low.
- **Read-through:** every family's text was read in its rendered form. Fixes included "subtract \(-4\)" (now "add 4"), awkward group names in mean problems, and the right noun in each probability explanation.

**Reading & Writing** (`bank_rw/sec2.py`, `expr2.py`, `craft2.py`, `info2.py`).
- **Automated checks:** every question passes them, including the stricter key check.
- **Key-first listing:** in these files, the keyed choice is always listed first in the code (the app shuffles choices), so a key can't be typed with the wrong letter.
- **Planted wrong keys:** every possible wrong key on all 402 questions was tested, 1,206 in all.
  - The checks catch every wrong key on short-answer questions except five whose choices contain quotation marks or long phrases.
  - For the 142 long-answer questions (sentences and quotations), the key can't be checked mechanically. Key-first listing and the review below cover those.
- **Second review:** a second read-through of the types most prone to a defensible wrong answer: transitions, words in context, and inferences.
  - Each transition was checked for a second choice that could also fit (for example, "Moreover" vs. "Similarly," "As a result" vs. "Nevertheless").
  - One modifier distractor (&ldquo;Tutankhamun's treasures numbered&rdquo;) could arguably have been correct and was replaced.
- **Facts:** passages use well-documented research and history, and data tables use invented data, as many official data questions do. Literary quotations come from public-domain works (Shelley, Dickens, Thoreau, Whitman, Rossetti, Shakespeare, London, Alcott, Austen) and were checked against their standard texts.

## Independent review by separate reviewers (fifth round)

Twenty separate reviewers (AI agents that hadn't seen how the questions were written) checked the whole bank:

- **Reading & Writing, blind re-solve:** 8 reviewers answered all 402 questions with the choices shuffled and no key. They agreed with the key on **402 of 402**. They flagged 3 questions where a second choice could be defended (CRF-03 "stopping", CB-28 "chilly", IB-03 winter heating); all three distractors were replaced.
- **Reading & Writing, explanations:** 6 reviewers read every passage, key, and explanation, including the reasons given for each wrong answer. No key was wrong. Main problems found and fixed:
  - About 90 explanations named choices by position ("the first choice"). That was true in the source file but wrong on screen, because the app shuffles choices. They now quote the choice, and the build rejects position words.
  - The opening sentences added in the previous round to bring passages to official length often referred to something before the passage introduced it ("The project…", "Hadid…", "the telescope…"), and a few contradicted the passage (a pier that became a bridge). About 90 were rewritten to stand on their own. Transition explanations that counted sentences ("the second sentence") now say "the sentence with the blank", and the build rejects sentence numbers on any passage with an added opening.
  - Five more defensible distractors (CB-26, SB-02, SB-10, SB-34, EB-33), a run-on with a missing colon (CRF-01), and fact fixes: Eris is about Pluto's *size* but more massive (CB-36); Antarctic ice averages about 2 km thick (M-28); the alligator was first protected in 1967 (SB-34); Shoemaker's 1960 high-pressure mineral (CB-61); the 2017 survey counted animals, not species (IB-61).
- **Math, explanations and Desmos tips:** 6 reviewers re-solved all 433 questions and checked every explanation, trap claim, and Desmos tip. No key was wrong. Fixed: Desmos tips with wrong numbers (Desmos's `stdev` is the *sample* standard deviation, so tips now use `stdevp`; one intersection point was wrong), tips that relied on clicking the edge of a circle (Desmos doesn't mark those points; tips now add a line through the center), trap notes that named the wrong mistake (FD-101, FD-102, FG-011, FG-012, ADV-36), an item whose two lines coincided (ALG-20), a triangle whose intended trap gave the right answer (TOP-22), fraction choices in decimal contexts (FA-03x, FA-143), and about 35 difficulty labels that were too high (Very hard → Hard or Medium), which matters because difficulty drives the adaptive engine.
- **Second check of the fixes:** every changed question (210 Reading & Writing, 68 Math) went to three fresh reviewers. Again no key was wrong and no distractor was defensible. They found 39 smaller problems, all fixed: more passages that mentioned "the city" or "the mayor" before introducing one, a few repeated phrases, explanations with a weak reason for rejecting a wrong answer (INF-10, CB-28, CB-56), trap notes that didn't match the choices (FG-064, TOP-17), leftover parentheses in math explanations such as \(5-(9)\), and four more difficulty labels.

## App behavior under stress

- `tools/e2e_edge.js` (in CI): reload in the middle of a timed module, time running out on the Check Your Work page, reload between modules (Module 2's clock waits for Begin), a full-length test across both pages with a reload during the break and again mid-section, switching students with a session in progress, two tabs on the same student, and a browser whose storage is full.
  - **Bug found and fixed:** with two tabs open on the same student, the tab that saved last erased the other's sessions. Each tab now picks up the other's saved progress.
  - **Storage:** 150 full sections stored question by question take about 470 KB per subject per student, against a browser limit of about 5 million characters. If storage does fill, the app keeps the latest 40 sessions in full and older ones as summary statistics, and warns once if it still can't save.
- `tools/sim_students.js` (in CI, for both the SAT and the PSAT/NMSQT): simulated students (Math 550/650/750; R&W 520/600/690, each with weak skills) practice 4–5 days a week for six months through the real engine. Each subject runs five seeded simulations of three students. Checks: from month 3 on, the level the app shows is within about 10 points of the true level in a typical month and within about 25 in 90% of months, after two fixes found this way: the level now weights each domain by its share of the test (before, practice that concentrated on weak skills dragged it down), and Easy Reading & Writing questions get 40 seconds rather than 35 before a correct answer counts as slow; every set is full length with no repeats; Focus Sets find nearly every weak skill and move on once it catches up.
  - **Engine change from this:** a weak skill that rarely comes up in regular sets (one Geometry question in 11) could take two to three months to reach the Focus Set. Focus Sets now give a skill with only a few answers the benefit of the doubt toward "needs work", so it gets sampled and confirmed or cleared quickly. In the Math simulation, the share of early Focus Sets that include the weak skill rose from about 40% to about 67% (85% in Reading & Writing).
  - A strong student who practices most days sees every Very hard Math question within about six months; after that, missed questions come back first.

## Easy questions for the PSAT/NMSQT (sixth batch)

80 Easy Math questions (`EA`/`ED`/`EP`/`EG` ids, 20 families) and 59 Easy Reading & Writing questions (`RW-EZ-xx`), calibrated on a sample of 79 official Easy questions from the PSAT/NMSQT Question Bank.

- **Round 1:** every math answer was re-derived by computer (SymPy, brute force, or geometry objects); every multiple-choice item has exactly one choice equal to the computed answer. Choices that test a symbolic idea (which expression is equivalent, which ordered pair solves a system) are checked by substituting values or expanding.
- **Round 2:** all 5,919 math snippets compile in KaTeX, and the browser renders every question. The render check caught four explanations with doubled backslashes before release.
- **No copying:** every new question was compared word by word and number by number with the official samples. Four were too close to an official question and were rewritten, among them one that reused an official question's numbers (11x³ − 5x³) and a kilograms-to-grams item with the same setup.
- **Independent review:** a reviewer answered all 59 Reading & Writing questions blind (choices shuffled, no key) and agreed with every key. Two more reviewers checked every explanation; no key was wrong and no wrong answer was defensible. Fixed: trap notes that named a mistake whose value wasn't among the choices, trap values printed as long decimals, a Desmos tip that typed `1/2x` (which Desmos reads as 1/(2x)), mixed fraction and decimal choices, a passage that used "however" twice, and a few explanations whose reasons didn't hold.
- **A labeling fix across the bank:** College Board files possessives under Form, Structure, and Sense; this bank had all 10 possessive questions under Boundaries. They are relabeled.

## Your round

In the app, the **Parent area** (link at the bottom of the home page) shows every question with its answer and explanation. If anything looks off to you, check **Remove from practice** and that question will never be served. [answer-key.md](answer-key.md) (Math) and [rw-answer-key.md](rw-answer-key.md) (Reading & Writing, grouped by rule) have the same content as plain documents you can read through or print.
