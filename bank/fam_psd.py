"""Problem-Solving and Data Analysis question families (ids FP-xxx). See famkit.py."""
import statistics
import sympy as sp
from sympy import Rational as R, Eq, solve

from .famkit import F, T, A, D, money, letter_of, pick, x

P = "FP"
SKR = "Ratios, rates, proportional relationships, and units"
SKP = "Percentages"
SK1 = "One-variable data: distributions and measures of center and spread"
SK2 = "Two-variable data: models and scatterplots"
SKB = "Probability and conditional probability"
SKI = "Inference from sample statistics and margin of error"
TB = "<table class='data'>"

# ---------------------------------------------------------------- 1. successive percent changes
for (a, b, item) in [(25, 20, "a jacket"), (30, 10, "a concert ticket"), (50, 40, "a share of stock"), (15, 20, "a bicycle")]:
    p = (1 + R(a, 100)) * (1 - R(b, 100)) * 100
    F(P, 1, domain="PSD", skill=SKP, diff=2, desmos=False,
      stem=rf"The price of {item} was increased by \({a}\%\). Later, the new price was decreased by \({b}\%\). The final price is \(p\%\) of the original price. What is the value of \(p\)?",
      answer=A(p),
      verify=(lambda a=a, b=b: solve(Eq(100 * (1 + R(a, 100)) * (1 - R(b, 100)), x), x)[0]),
      explain=rf"Start with 100. A \({a}\%\) increase gives \({100 + a}\). A \({b}\%\) decrease takes away \({b}\%\) of \({100 + a}\), leaving \({100 + a}\times{D(1 - R(b, 100))}={D(p)}\). "
              rf"So the final price is \({D(p)}\%\) of the original. Simply adding the percents (\({a}-{b}\)) is the trap: the second change is a percent of the new price.")

# ---------------------------------------------------------------- 2. percent relationships between three quantities
for (a, b) in [(20, 25), (60, 25), (25, 30), (10, 10)]:
    p = (1 + R(a, 100)) * (1 - R(b, 100)) * 100
    F(P, 2, domain="PSD", skill=SKP, diff=3, desmos=False,
      stem=rf"The positive number \(m\) is \({a}\%\) greater than the positive number \(n\), and \(n\) is \({b}\%\) less than the positive number \(q\). The number \(m\) is \(p\%\) of \(q\). What is the value of \(p\)?",
      answer=A(p),
      verify=(lambda a=a, b=b: solve(Eq((1 + R(a, 100)) * (1 - R(b, 100)) * 100, x), x)[0]),
      explain=rf"Write each relationship as a multiplier: \(n={D(1 - R(b, 100))}q\) and \(m={D(1 + R(a, 100))}n\). "
              rf"So \(m={D(1 + R(a, 100))}({D(1 - R(b, 100))}q)={D(p / 100)}q\), which is \({D(p)}\%\) of \(q\). Enter {A(p)}{' or ' + D(p) if not sp.nsimplify(p).is_Integer else ''}.")

# ---------------------------------------------------------------- 3. unit conversions (including squared and cubed units)
F(P, 3, domain="PSD", skill=SKR, diff=1, desmos=False,
  stem=r"A rectangular room measures \(15\) feet by \(12\) feet. Carpet costs \(\$27\) per square yard. What is the cost, in dollars, of carpet to cover the entire floor of the room? \((1\text{ yard}=3\text{ feet})\)",
  mc=[1620, 180, 60], answer="540", verify=lambda: R(15 * 12, 3 * 3) * 27,
  explain=r"The area is \(15\times12=180\) square feet. One square yard is \(3\times3=9\) square feet, so the area is \(\frac{180}{9}=20\) square yards, and the cost is \(20\times\$27=\$540\). "
          r"Dividing by 3 instead of 9 (giving \(\$1{,}620\)) is the trap: square units convert with the square of the factor.")
F(P, 3, domain="PSD", skill=SKR, diff=2, desmos=False,
  stem=r"A train travels at a constant speed of \(90\) kilometers per hour. What is this speed in meters per second?",
  mc=[324, 1500, 150], answer="25", verify=lambda: R(90 * 1000, 3600),
  explain=r"\(90\) kilometers is \(90{,}000\) meters, and 1 hour is \(3{,}600\) seconds: \(\frac{90{,}000}{3{,}600}=25\) meters per second.")
F(P, 3, domain="PSD", skill=SKR, diff=1, desmos=False,
  stem=r"A leaky faucet drips at a constant rate of \(15\) milliliters per minute. How many liters of water drip from the faucet in one week? \((1\text{ liter}=1{,}000\text{ milliliters})\)",
  mc=[R("15.12"), 1512, R("21.6")], answer="756/5", verify=lambda: R(15 * 60 * 24 * 7, 1000),
  explain=r"One week is \(7\times24\times60=10{,}080\) minutes. \(15\times10{,}080=151{,}200\) milliliters, which is \(151.2\) liters. Enter 151.2 or 756/5.")
F(P, 3, domain="PSD", skill=SKR, diff=2, desmos=False,
  stem=r"A storage box is \(2\) feet long, \(3\) feet wide, and \(4\) feet high. What is the volume of the box in cubic inches? \((1\text{ foot}=12\text{ inches})\)",
  mc=[288, 3456, 24], answer="41472", verify=lambda: (2 * 12) * (3 * 12) * (4 * 12),
  explain=r"Convert each dimension first: \(24\), \(36\), and \(48\) inches. The volume is \(24\times36\times48=41{,}472\) cubic inches. "
          r"(Equivalently, \(24\) cubic feet \(\times12^3=24\times1{,}728\).) Multiplying \(24\) by 12 only once is the trap.")

# ---------------------------------------------------------------- 4. how a mean changes
F(P, 4, domain="PSD", skill=SK1, diff=2, desmos=False,
  stem=r"The mean of a data set of \(8\) numbers is \(15\). Two more numbers, whose mean is \(20\), are added to the data set. What is the mean of the new data set of \(10\) numbers?",
  mc=[R(35, 2), 15, 20], answer="16", verify=lambda: R(8 * 15 + 2 * 20, 10),
  explain=r"Use totals: the 8 numbers add up to \(120\) and the 2 new ones to \(40\), so the 10 numbers add up to \(160\), and the mean is \(16\). Averaging the two means (\(17.5\)) ignores that the groups have different sizes.")
F(P, 4, domain="PSD", skill=SK1, diff=2, desmos=False,
  stem=r"A student's mean score on \(12\) quizzes was \(70\). After three more quizzes, with a mean score of \(85\), what was the student's mean score on all \(15\) quizzes?",
  mc=[R(155, 2), 70, 85], answer="73", verify=lambda: R(12 * 70 + 3 * 85, 15),
  explain=r"Total for the first 12: \(840\). Total for the next 3: \(255\). Mean of all 15: \(\frac{840+255}{15}=\frac{1{,}095}{15}=73\).")
F(P, 4, domain="PSD", skill=SK1, diff=2, desmos=False,
  stem=r"The mean of \(6\) numbers is \(24\). When one of the numbers, \(9\), is removed, what is the mean of the remaining \(5\) numbers?",
  mc=[24, 15, R(144, 5)], answer="27", verify=lambda: R(6 * 24 - 9, 5),
  explain=r"The 6 numbers add up to \(144\). Without the 9, the total is \(135\), and \(\frac{135}{5}=27\). Removing a number below the mean raises the mean.")
F(P, 4, domain="PSD", skill=SK1, diff=3, desmos=False,
  stem=r"The mean of a data set of \(10\) values was calculated as \(31\). Later it was found that one value had been recorded as \(85\) instead of the correct value, \(58\). What is the mean of the corrected data set?",
  mc=[31, R(337, 10), 29], answer="283/10", verify=lambda: R(10 * 31 - 85 + 58, 10),
  explain=r"The recorded total is \(10\times31=310\). Fixing the error lowers the total by \(85-58=27\), to \(283\). The corrected mean is \(\frac{283}{10}=28.3\).")

# ---------------------------------------------------------------- 5. combined (weighted) means
for (n1, m1, n2, m2, g1, g2) in [(18, 82, 24, 75, "students in Class A", "students in Class B"), (12, 90, 28, 80, "students in the morning section", "students in the afternoon section"),
                                  (30, 64, 20, 74, "adults in an evening class", "teenagers in a summer class"), (15, 92, 25, 80, "players on the varsity team", "players on the junior varsity team")]:
    mean = R(n1 * m1 + n2 * m2, n1 + n2)
    F(P, 5, domain="PSD", skill=SK1, diff=2, desmos=False,
      stem=rf"On the same test, the \({n1}\) {g1} had a mean score of \({m1}\), and the \({n2}\) {g2} had a mean score of \({m2}\). What was the mean score of all \({n1 + n2}\) people who took the test?",
      mc=pick(mean, [R(m1 + m2, 2), R(n1 * m2 + n2 * m1, n1 + n2), max(m1, m2)]), answer=A(mean),
      verify=(lambda n1=n1, m1=m1, n2=n2, m2=m2: R(sum([m1] * n1 + [m2] * n2), n1 + n2)),
      explain=rf"Total points: \({n1}\times{m1}+{n2}\times{m2}={T(n1 * m1)}+{T(n2 * m2)}={T(n1 * m1 + n2 * m2)}\). Divide by \({n1 + n2}\): \({D(mean)}\). "
              rf"The simple average of the two means, \({D(R(m1 + m2, 2))}\), is wrong because the groups have different sizes; the result is pulled toward the larger group's mean.")

# ---------------------------------------------------------------- 6. conditional probability from two-way tables
TABLES6 = [
    ("A survey asked 160 juniors and seniors which sport they prefer to watch.", ["Basketball", "Soccer", "Neither"], [("Juniors", [28, 22, 30]), ("Seniors", [36, 14, 30])],
     ("col", 0), "If a student who prefers basketball is chosen at random, what is the probability that the student is a senior?", ("row", 1), "students"),
    ("A clinic recorded whether 250 patients received a new treatment and whether their symptoms improved.", ["Improved", "Did not improve"], [("Treatment", [96, 54]), ("No treatment", [52, 48])],
     ("row", 0), "If one of the patients who received the treatment is chosen at random, what is the probability that the patient's symptoms improved?", ("col", 0), "patients"),
    ("A bakery tracked 300 orders by size and by whether they were picked up or delivered.", ["Pickup", "Delivery"], [("Small", [84, 36]), ("Medium", [60, 45]), ("Large", [21, 54])],
     ("col", 1), "If one of the delivered orders is chosen at random, what is the probability that it is a large order?", ("row", 2), "orders"),
    ("A city surveyed 400 residents about whether they own a car and whether they use public transit at least once a week.", ["Uses transit weekly", "Does not"], [("Owns a car", [72, 188]), ("Does not own a car", [98, 42])],
     ("col", 0), "If a resident who uses transit weekly is chosen at random, what is the probability that the resident does not own a car?", ("row", 1), "residents"),
]
for (intro, cols, rows, given, q, want, noun) in TABLES6:
    grid = [r[1] for r in rows]
    total = sum(map(sum, grid))
    if given[0] == "col":
        gtot = sum(r[given[1]] for r in grid)
        hit = grid[want[1]][given[1]]
        wrong_all = R(hit, total)
        wrong_row = R(hit, sum(grid[want[1]]))
    else:
        gtot = sum(grid[given[1]])
        hit = grid[given[1]][want[1]]
        wrong_all = R(hit, total)
        wrong_row = R(hit, sum(r[want[1]] for r in grid))
    pr = R(hit, gtot)
    vals = [pr, wrong_all, wrong_row, 1 - pr]
    assert len(set(vals)) == 4, (intro, vals)
    head = "<tr><th></th>" + "".join(f"<th>{c}</th>" for c in cols) + "<th>Total</th></tr>"
    body = "".join(f"<tr><th>{name}</th>" + "".join(f"<td>{v}</td>" for v in vals_) + f"<td>{sum(vals_)}</td></tr>" for name, vals_ in rows)
    foot = "<tr><th>Total</th>" + "".join(f"<td>{sum(r[i] for r in grid)}</td>" for i in range(len(cols))) + f"<td>{total}</td></tr>"
    F(P, 6, domain="PSD", skill=SKB, diff=1, desmos=False,
      stem=intro + TB + head + body + foot + "</table>" + q,
      choices=[rf"\({T(v)}\)" for v in vals], vals=vals, answer="A",
      verify=(lambda grid=grid, given=given, want=want: R(grid[want[1]][given[1]], sum(r[given[1]] for r in grid)) if given[0] == "col"
              else R(grid[given[1]][want[1]], sum(grid[given[1]]))),
      explain=rf"&ldquo;Is chosen at random&rdquo; from a <i>specific group</i> means that group is the whole sample space. There are \({gtot}\) {noun} in that group, and \({hit}\) of them fit the question, "
              rf"so the probability is \(\frac{{{hit}}}{{{gtot}}}={T(pr)}\). Dividing by the grand total (\({total}\)) or by the wrong row or column total are the two traps.")

# ---------------------------------------------------------------- 7. residuals
for (m, b, xv, actual, ctx) in [(R("2.4"), 15, 10, 41, "hours studied and test score"), (R("-1.5"), 80, 12, 59, "age of a car, in years, and its resale value, in hundreds of dollars"),
                                 (R("0.8"), R("3.2"), 25, 21, "outdoor temperature and number of iced drinks sold per hour"), (R("3.5"), -4, 8, 30, "number of employees and weekly output")]:
    pred = m * xv + b
    res = actual - pred
    F(P, 7, domain="PSD", skill=SK2, diff=2, desmos=False,
      stem=rf"A scatterplot shows the relationship between the {ctx} for a set of data. The line of best fit is \(y={D(m)}x{'+' if b >= 0 else '-'}{D(abs(b))}\). One data point is \(({xv},{actual})\). "
           rf"What is the residual for this data point (actual \(y\)-value minus the \(y\)-value predicted by the line)?",
      mc=pick(res, [-res, pred, actual - m * xv]), answer=A(res),
      verify=(lambda m=m, b=b, xv=xv, actual=actual: actual - (m * x + b).subs(x, xv)),
      explain=rf"Predicted: \(y={D(m)}({xv}){'+' if b >= 0 else '-'}{D(abs(b))}={D(pred)}\). Residual: \({actual}-{D(pred)}={D(res)}\). "
              rf"{'A positive residual means the point lies above the line.' if res > 0 else 'A negative residual means the point lies below the line.'}")

# ---------------------------------------------------------------- 8. ratios
F(P, 8, domain="PSD", skill=SKR, diff=2, desmos=False,
  stem=r"A cleaning solution is mixed in the ratio of \(3\) parts concentrate to \(5\) parts water. How many liters of concentrate are needed to make \(24\) liters of the solution?",
  mc=[R(72, 5), 15, 3], answer="9", verify=lambda: solve(Eq(3 * x + 5 * x, 24), x)[0] * 3,
  explain=r"The ratio has \(3+5=8\) parts, and \(24\) liters divided into 8 parts is \(3\) liters per part. Concentrate is 3 parts: \(9\) liters. Using \(\frac35\) of 24 is the trap.")
F(P, 8, domain="PSD", skill=SKR, diff=3, desmos=False,
  stem=r"A jar contains red and blue marbles in the ratio \(3:5\). After \(12\) red marbles are added, the ratio of red to blue marbles is \(1:1\). How many blue marbles are in the jar?",
  mc=[18, 12, 20], answer="30", verify=lambda: 5 * solve(Eq(3 * x + 12, 5 * x), x)[0],
  explain=r"Let the jar start with \(3k\) red and \(5k\) blue. After adding 12 red: \(3k+12=5k\), so \(k=6\). There are \(5(6)=30\) blue marbles (and the number of blue marbles didn't change).")
F(P, 8, domain="PSD", skill=SKR, diff=2, desmos=False,
  stem=r"The ratio of boys to girls in a club is \(4:7\). There are \(18\) more girls than boys in the club. How many members does the club have?",
  mc=[42, 24, 44], answer="66", verify=lambda: 11 * solve(Eq(7 * x - 4 * x, 18), x)[0],
  explain=r"With \(4k\) boys and \(7k\) girls, the difference is \(3k=18\), so \(k=6\). The club has \(4k+7k=11k=66\) members.")
F(P, 8, domain="PSD", skill=SKR, diff=2, desmos=False,
  stem=r"On a map, \(1\) centimeter represents \(2.5\) kilometers. Two towns are \(7.2\) centimeters apart on the map. What is the actual distance between the towns, in kilometers?",
  mc=[R(72, 25), R("9.7"), 25], answer="18", verify=lambda: R("7.2") * R("2.5"),
  explain=r"Each centimeter is \(2.5\) kilometers, so \(7.2\) centimeters is \(7.2\times2.5=18\) kilometers.")

# ---------------------------------------------------------------- 9. margin of error: plausible values
MOE9 = [
    ("A random sample of voters in a district found that \\(38\\%\\) support a new library tax. The margin of error for this estimate is \\(4\\) percentage points.",
     "Which of the following is a plausible value for the percent of all voters in the district who support the tax?", 38, 4, [31, 35, 43, 45], "\\%"),
    ("A random sample of adult women in a city was used to estimate their mean height as \\(162\\) centimeters, with a margin of error of \\(3.5\\) centimeters.",
     "Which of the following is a plausible value for the mean height, in centimeters, of all adult women in the city?", 162, R("3.5"), [157, 160, 166, 168], ""),
    ("Based on a random sample of students at a high school, the mean time spent on homework each night is estimated to be \\(2.4\\) hours, with a margin of error of \\(0.3\\) hours.",
     "Which of the following is a plausible value for the mean nightly homework time, in hours, of all students at the school?", R("2.4"), R("0.3"), [R("2.0"), R("2.2"), R("2.8"), R("3.0")], ""),
]
for (intro, q, est, moe, opts, unit) in MOE9:
    lo, hi = est - moe, est + moe
    ok = [bool(lo <= o <= hi) for o in opts]
    assert sum(ok) == 1
    F(P, 9, domain="PSD", skill=SKI, diff=2, desmos=False,
      stem=intro + " " + q, choices=[rf"\({D(o)}{unit}\)" for o in opts], answer="ABCD"[ok.index(True)],
      verify=(lambda est=est, moe=moe, opts=opts: letter_of([bool(est - moe <= o <= est + moe) for o in opts])),
      explain=rf"The plausible values run from \({D(est)}-{D(moe)}={D(lo)}\) to \({D(est)}+{D(moe)}={D(hi)}\). Only \({D(opts[ok.index(True)])}\) falls in that interval. "
              rf"Values outside it aren't impossible, but they aren't supported by this sample.")

# ---------------------------------------------------------------- 10. comparing standard deviations
SD10 = [([10, 20, 30, 40, 50], [28, 29, 30, 31, 32]), ([5, 5, 5, 5, 9], [1, 3, 5, 7, 9]), ([3, 7, 11, 15], [103, 107, 111, 115])]
for (la, lb), sddiff in zip(SD10, [1, 2, 2]):
    sa, sb = statistics.pstdev(la), statistics.pstdev(lb)
    cmp_ = 0 if abs(sa - sb) < 1e-9 else (1 if sa > sb else 2)
    key = {1: "A", 2: "B", 0: "C"}[cmp_]
    why = {1: "List A's values are spread far from their mean, while List B's are bunched close to theirs",
           2: "List B's values are spread out across its whole range, while most of List A's values are identical",
           0: "List B is List A with 100 added to every value. Adding a constant shifts the data but doesn't change how spread out it is"}[cmp_]
    F(P, 10, domain="PSD", skill=SK1, diff=sddiff, desmos=True,
      stem=rf"List A: \({', '.join(map(str, la))}\)<br>List B: \({', '.join(map(str, lb))}\)<br>Which statement correctly compares the standard deviations of the two lists?",
      choices=["The standard deviation of List A is greater.", "The standard deviation of List B is greater.",
               "The two lists have the same standard deviation.", "The standard deviations can't be compared without more information."],
      answer=key,
      verify=(lambda la=la, lb=lb: {1: "A", 2: "B", 0: "C"}[0 if abs(statistics.pstdev(la) - statistics.pstdev(lb)) < 1e-9 else (1 if statistics.pstdev(la) > statistics.pstdev(lb) else 2)]),
      explain=rf"Standard deviation measures how far values typically are from the mean. {why}. "
              rf"(The population standard deviations are about \({sa:.2f}\) for List A and \({sb:.2f}\) for List B.) No calculation is needed on the test, just a look at the spread.",
      tip=r"To check, type <code>A=[...]</code> and <code>B=[...]</code> into Desmos, then <code>stdevp(A)</code> and <code>stdevp(B)</code> for the population standard deviations. (<code>stdev</code> gives the sample version, which is slightly larger but ranks the lists the same way.)")

# ---------------------------------------------------------------- 11. density
F(P, 11, domain="PSD", skill=SKR, diff=1, desmos=False,
  stem=r"A solid metal cube has edges of length \(4\) centimeters and a mass of \(691.2\) grams. What is the density of the metal, in grams per cubic centimeter?",
  mc=[R("43.2"), R("57.6"), 64], answer="54/5", verify=lambda: R("691.2") / 4**3,
  explain=r"The volume is \(4^3=64\) cubic centimeters. Density is mass divided by volume: \(\frac{691.2}{64}=10.8\) grams per cubic centimeter. Using \(4^2\) (the area of one face) is the trap.")
F(P, 11, domain="PSD", skill=SKR, diff=2, desmos=False,
  stem=r"A rectangular block of wood measures \(10\) centimeters by \(5\) centimeters by \(4\) centimeters. The wood has a density of \(0.6\) gram per cubic centimeter. What is the mass of the block, in grams?",
  mc=[200, 12, 80], answer="120", verify=lambda: 10 * 5 * 4 * R("0.6"),
  explain=r"The volume is \(10\times5\times4=200\) cubic centimeters, and mass is density times volume: \(0.6\times200=120\) grams.")
F(P, 11, domain="PSD", skill=SKR, diff=2, desmos=False,
  stem=r"A town has a population density of \(3{,}250\) people per square mile and an area of \(12\) square miles. What is the population of the town?",
  mc=[3262, 6500, 36000], answer="39000", verify=lambda: 3250 * 12,
  explain=r"Population is density times area: \(3{,}250\times12=39{,}000\) people.")

# ---------------------------------------------------------------- 12. median and range
F(P, 12, domain="PSD", skill=SK1, diff=2, desmos=False,
  stem=r"What is the median of the data set \(12, 7, 19, 4, 15, 7, 22, 10\)?",
  mc=[R(19, 2), 12, 10], answer="11", verify=lambda: R(statistics.median([12, 7, 19, 4, 15, 7, 22, 10])).limit_denominator(),
  explain=r"Put the values in order: \(4, 7, 7, 10, 12, 15, 19, 22\). With 8 values, the median is the mean of the 4th and 5th: \(\frac{10+12}{2}=11\). Taking the middle of the unsorted list is the trap.")
F(P, 12, domain="PSD", skill=SK1, diff=3, desmos=False,
  stem=r"A data set consists of the values \(3, 8, 8, 9, 14, 15, 21\). If the value \(30\) is added to the data set, by how much does the median increase?",
  mc=[5, R(23, 2), 1], answer="5/2", verify=lambda: R(statistics.median([3, 8, 8, 9, 14, 15, 21, 30])).limit_denominator() - statistics.median([3, 8, 8, 9, 14, 15, 21]),
  explain=r"Before: 7 values, so the median is the 4th, \(9\). After: 8 values, so the median is the mean of the 4th and 5th, \(\frac{9+14}{2}=11.5\). The increase is \(2.5\). "
          r"The size of the new value (30) doesn't matter, only that it's above the middle.")
F(P, 12, domain="PSD", skill=SK1, diff=2, desmos=False,
  stem=r"What is the range of the data set \(31, 18, 45, 27, 9, 52, 40\)?",
  mc=[52, 34, 40], answer="43", verify=lambda: max([31, 18, 45, 27, 9, 52, 40]) - min([31, 18, 45, 27, 9, 52, 40]),
  explain=r"The range is the greatest value minus the least: \(52-9=43\).")
F(P, 12, domain="PSD", skill=SK1, diff=2, desmos=False,
  stem=r"For the data set \(2, 3, 3, 4, 13\), what is the mean minus the median?",
  mc=[3, 5, 0], answer="2", verify=lambda: R(sum([2, 3, 3, 4, 13]), 5) - statistics.median([2, 3, 3, 4, 13]),
  explain=r"The mean is \(\frac{25}{5}=5\) and the median (the middle value) is \(3\), so the difference is \(2\). The outlier 13 pulls the mean up but barely affects the median.")
