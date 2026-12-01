"""Easy question families (ids EA/ED/EP/EG-xxx): College Board's Easy level, for the PSAT/NMSQT.

Calibrated on a sample of official Easy questions from the PSAT/NMSQT Question Bank: one or two
steps, a familiar setup, and distractors that come from a single slip (adding instead of
subtracting, mixing up slope and intercept, forgetting a unit conversion). No official question
is copied; contexts and numbers are new. Every member is re-solved by its verify().
"""
import sympy as sp
from sympy import Rational as R, Eq, solve, Point, Triangle, Polygon

from .famkit import F, T, A, D, lin, money, letter_of, pick, x, y

SK1 = "Linear equations in one variable"
SKF = "Linear functions"
SK2 = "Linear equations in two variables"
SKS = "Systems of two linear equations in two variables"
SKI = "Linear inequalities in one or two variables"
SKE = "Equivalent expressions"
SKN = "Nonlinear equations in one variable and systems of equations in two variables"
SKNF = "Nonlinear functions"
SKR = "Ratios, rates, proportional relationships, and units"
SKP = "Percentages"
SKD1 = "One-variable data: distributions and measures of center and spread"
SKD2 = "Two-variable data: models and scatterplots"
SKB = "Probability and conditional probability"
SKIN = "Inference from sample statistics and margin of error"
SKA = "Area and volume"
SKL = "Lines, angles, and triangles"
SKT = "Right triangles and trigonometry"
E = 0   # difficulty: Easy

# ================================================================ Algebra
# 1. one- and two-step equations
for (a, b, c) in [(7, 25, 88), (4, -15, 33), (9, 12, -24), (4, 2.5, 18.5)]:
    a, b, c = R(str(a)), R(str(b)), R(str(c))
    sol = (c - b) / a
    F("EA", 1, domain="ALG", skill=SK1, diff=E, desmos=False,
      stem=rf"\[{lin(a, b) if b.q == 1 else T(a) + 'x' + ('+' if b > 0 else '-') + D(abs(b))}={D(c)}\]What value of \(x\) is the solution to the given equation?",
      mc=pick(sol, [(c + b) / a, c / a - b, c - b]), answer=A(sol), decimals=True,
      verify=(lambda a=a, b=b, c=c: solve(Eq(a * x + b, c), x)[0]),
      explain=rf"{'Subtract' if b > 0 else 'Add'} \({D(abs(b))}\) {'from' if b > 0 else 'to'} both sides: \({T(a)}x={D(c - b)}\). Then divide by \({T(a)}\): \(x={D(sol)}\). "
              rf"{'Adding' if b > 0 else 'Subtracting'} \({D(abs(b))}\) instead gives \(x={T((c + b) / a) if ((c + b) / a).q not in (1, 2, 4, 5, 8, 10, 20, 25) else D((c + b) / a)}\), a common slip.")

# 2. write the equation for a situation (fixed amount + rate)
CTX2 = [("A gym charges a one-time fee of {f} plus {r} per month. Which equation gives the total cost \\(C\\), in dollars, of a membership for \\(m\\) months?", "C", "m", 40, 25),
        ("A plumber charges {f} for a visit plus {r} for each hour of work. Which equation gives the total charge \\(C\\), in dollars, for a job that takes \\(h\\) hours?", "C", "h", 65, 48),
        ("A bike rental costs {f} plus {r} per hour. Which equation gives the total cost \\(C\\), in dollars, of renting a bike for \\(h\\) hours?", "C", "h", 12, 7),
        ("A school club has {f} in its account and adds {r} each week. Which equation gives the amount \\(A\\), in dollars, in the account after \\(w\\) weeks?", "A", "w", 150, 20)]
for (s, out, v, f, r) in CTX2:
    good = rf"\({out}={r}{v}+{f}\)"
    ch = [good, rf"\({out}={f}{v}+{r}\)", rf"\({out}={f + r}{v}\)", rf"\({out}={r}{v}-{f}\)"]
    exprs = [r * x + f, f * x + r, (f + r) * x, r * x - f]
    F("EA", 2, domain="ALG", skill=SK1, diff=E, desmos=False,
      stem=s.format(f=money(f), r=money(r)), choices=ch, answer="A",
      verify=(lambda f=f, r=r, exprs=exprs: letter_of([all(e.subs(x, n) == f + r * n for n in range(1, 6)) for e in exprs])),
      explain=rf"The {money(r)} comes once for each unit of \({v}\), so it multiplies \({v}\); the {money(f)} counts only once. That gives {good}. "
              rf"Swapping the two numbers puts the one-time amount on \({v}\).")

# 3. slope and y-intercept from an equation
for (m, b, ask) in [(3, -7, "int"), (-2, 9, "slope"), (R(1, 2), 4, "int"), (5, 1, "slope")]:
    eq = rf"y={lin(m, b)}"
    if ask == "int":
        good, others = rf"\((0,{T(b)})\)", [rf"\((0,{T(m)})\)", rf"\(({T(b)},0)\)", rf"\(({T(m)},0)\)"]
        q = "What is the \\(y\\)-intercept of the graph of this equation in the \\(xy\\)-plane?"
        expl = rf"In \(y=mx+b\), the \(y\)-intercept is \((0,b)\). Here \(b={T(b)}\), so the \(y\)-intercept is \((0,{T(b)})\). The slope is \({T(m)}\), not part of the intercept."
        cands = [(0, b), (0, m), (b, 0), (m, 0)]
        ok = (lambda m=m, b=b, cands=cands: [p[0] == 0 and sp.Line(sp.Point(0, b), sp.Point(1, m + b)).contains(sp.Point(*p)) for p in cands])
    else:
        good, others = rf"\({T(m)}\)", [rf"\({T(b)}\)", rf"\({T(-m)}\)", rf"\({T(m + b)}\)"]
        q = "What is the slope of the graph of this equation in the \\(xy\\)-plane?"
        expl = rf"In \(y=mx+b\), the slope is the coefficient of \(x\): \({T(m)}\). The constant \({T(b)}\) is the \(y\)-intercept."
        ok = (lambda m=m, b=b: [sp.Line(sp.Point(0, b), sp.Point(1, m + b)).slope == c for c in (m, b, -m, m + b)])
    F("EA", 3, domain="ALG", skill=SKF, diff=E, desmos=ask == "int",
      stem=rf"\[{eq}\]{q}", choices=[good] + others, answer="A",
      verify=(lambda ok=ok: letter_of(ok())), explain=expl,
      tip=(rf"Graph <code>y={T(m) if sp.nsimplify(m).q == 1 else D(m)}x{'+' if b >= 0 else ''}{b}</code> and click where the line crosses the y-axis." if ask == "int" else ""))

# 4. evaluate a linear function
for (m, b, v) in [(4, -9, 5), (-3, 20, 6), (R(1, 2), 7, 10), (6, 0, -4)]:
    val = m * v + b
    F("EA", 4, domain="ALG", skill=SKF, diff=E, desmos=False,
      stem=rf"The function \(f\) is defined by \(f(x)={lin(m, b)}\). What is the value of \(f({v})\)?",
      answer=A(val), verify=(lambda m=m, b=b, v=v: sp.Lambda(x, m * x + b)(v)),
      explain=rf"Substitute \(x={v}\): \(f({v})={T(m)}({v}){('+' if b >= 0 else '-') + str(abs(b)) if b else ''}={T(val)}\).")

# 5. linear equation in two variables: one value given
for (a, b, c, av) in [(2, 3, 30, 6), (5, 2, 41, 7), (4, 5, 60, 10), (3, 8, 50, 6)]:
    bv = R(c - a * av, b)
    F("EA", 5, domain="ALG", skill=SK2, diff=E, desmos=False,
      stem=rf"\[{a}a+{b}b={c}\]In the given equation, if \(a={av}\), what is the value of \(b\)?",
      answer=A(bv), verify=(lambda a=a, b=b, c=c, av=av: solve(Eq(a * av + b * y, c), y)[0]),
      explain=rf"Substitute \(a={av}\): \({a * av}+{b}b={c}\), so \({b}b={c - a * av}\) and \(b={T(bv)}\).")

# 6. a simple system by substitution
for (xv, m, b, ask) in [(6, 2, -3, "y"), (-2, 3, 10, "y"), (7, -1, 12, "y"), (3, 4, -5, "y")]:
    yv = m * xv + b
    F("EA", 6, domain="ALG", skill=SKS, diff=E, desmos=True,
      stem=rf"\[x={xv}\]\[y={lin(m, b)}\]The solution to the given system of equations is \((x,y)\). What is the value of \(y\)?",
      mc=pick(yv, [m + b, xv, m * xv - b]), answer=A(yv),
      verify=(lambda xv=xv, m=m, b=b: solve([Eq(x, xv), Eq(y, m * x + b)], [x, y])[y]),
      explain=rf"The first equation gives \(x={xv}\). Substitute it into the second: \(y={'-' if m == -1 else '' if m == 1 else T(m)}({xv}){'+' if b >= 0 else '-'}{abs(b)}={yv}\).",
      tip=rf"Graph <code>x={xv}</code> and <code>y={lin(m, b)}</code> and click the intersection.")

# 7. "at least" word problems
CTX7 = [("A student needs at least {need} volunteer hours to graduate. She has already completed {have} hours. What is the minimum number of additional hours she must complete?", 40, 26),
        ("A food drive aims to collect at least {need} cans. So far, {have} cans have been collected. What is the minimum number of additional cans needed to reach the goal?", 500, 315),
        ("To qualify for a race, a runner must log at least {need} miles of training. The runner has logged {have} miles. What is the minimum number of additional miles needed?", 120, 87),
        ("A library wants at least {need} people at its reading event. So far, {have} people have signed up. What is the minimum number of additional people needed?", 75, 48)]
for (s, need, have) in CTX7:
    F("EA", 7, domain="ALG", skill=SKI, diff=E, desmos=False,
      stem=s.format(need=need, have=have), mc=pick(need - have, [need + have, have, need]), answer=A(need - have),
      verify=(lambda need=need, have=have: min(n for n in range(0, 10000) if have + n >= need)),
      explain=rf"The total must satisfy \({have}+n\ge{need}\), so \(n\ge{need}-{have}={need - have}\). The minimum is \({need - have}\).")

# ================================================================ Advanced Math
# 1. combine like terms / factor out a common factor
for (kind, a, b, c) in [("like", 9, -2, 4), ("like", 6, 7, 2), ("gcf", 6, 15, 0), ("gcf", 8, 20, 0)]:
    if kind == "like":
        expr = rf"{a}x^{c}{'+' if b > 0 else '-'}{abs(b)}x^{c}"
        good = rf"\({a + b}x^{c}\)"
        ch = [good, rf"\({a + b}x^{{{2 * c}}}\)", rf"\({a - b}x^{c}\)", rf"\({a * b}x^{c}\)"]
        ok = [sp.expand(e - (a * x**c + b * x**c)) == 0 for e in [(a + b) * x**c, (a + b) * x**(2 * c), (a - b) * x**c, a * b * x**c]]
        ex = rf"Like terms combine by adding coefficients and keeping the exponent: \(({a}{'+' if b > 0 else '-'}{abs(b)})x^{c}={a + b}x^{c}\). Adding the exponents is the trap; that happens only when multiplying."
    else:
        g = sp.gcd(a, b)
        expr = rf"{a}x+{b}"
        good = rf"\({g}({a // g}x+{b // g})\)"
        ch = [good, rf"\({g}({a // g}x+{b})\)", rf"\({a}(x+{b // g})\)", rf"\({g}({a}x+{b // g})\)"]
        ok = [sp.expand(e - (a * x + b)) == 0 for e in [g * (a // g * x + b // g), g * (a // g * x + b), a * (x + b // g), g * (a * x + b // g)]]
        ex = rf"Both terms are multiples of \({g}\): \({a}x={g}\cdot{a // g}x\) and \({b}={g}\cdot{b // g}\). So \({a}x+{b}={g}({a // g}x+{b // g})\). Check by distributing."
    F("ED", 1, domain="ADV", skill=SKE, diff=E, desmos=False,
      stem=rf"Which expression is equivalent to \({expr}\)?", choices=ch, answer="A",
      verify=(lambda ok=ok: letter_of(ok)), explain=ex)

# 2. evaluate a quadratic or exponential function
for (kind, p, q_, v) in [("quad", 1, 6, 5), ("quad", 2, -3, 4), ("exp", 5, 2, 3), ("exp", 3, 4, 2)]:
    if kind == "quad":
        val = p * v**2 + q_
        stem = rf"The function \(g\) is defined by \(g(x)={'' if p == 1 else p}x^2{'+' if q_ > 0 else '-'}{abs(q_)}\). What is the value of \(g({v})\)?"
        f = sp.Lambda(x, p * x**2 + q_)
        ex = rf"Substitute \(x={v}\): \(g({v})={'' if p == 1 else str(p) + '('}{v}^2{'' if p == 1 else ')'}{'+' if q_ > 0 else '-'}{abs(q_)}={T(val)}\). Square first{', then multiply' if p != 1 else ''}, then {'add' if q_ > 0 else 'subtract'}."
    else:
        val = p * q_**v
        stem = rf"The function \(g\) is defined by \(g(x)={p}({q_})^x\). What is the value of \(g({v})\)?"
        f = sp.Lambda(x, p * q_**x)
        ex = rf"Substitute \(x={v}\): \(g({v})={p}({q_})^{v}={p}\cdot{q_**v}={T(val)}\). Multiplying \({p}\cdot{q_}\) first and then raising to the power is the trap."
    F("ED", 2, domain="ADV", skill=SKNF, diff=E, desmos=True, stem=stem, answer=A(val),
      verify=(lambda f=f, v=v: f(v)), explain=ex,
      tip=rf"Define the function in Desmos and type <code>g({v})</code>.")

# 3. exponential y-intercept and growth factor
for (a, b, ask) in [(300, R(11, 10), "start"), (50, 2, "start"), (1200, R(9, 10), "factor"), (80, 3, "factor")]:
    stem = rf"The function \(f(t)={a}({D(b)})^t\) gives the number of {'bacteria in a sample' if b > 1 else 'grams of a substance remaining'} \(t\) hours after an experiment begins. "
    if ask == "start":
        stem += "What is the number at the start of the experiment?"
        val = a
        ex = rf"At the start, \(t=0\), and any nonzero number to the power 0 is 1: \(f(0)={a}({D(b)})^0={a}\)."
    else:
        stem += "By what factor does the number change each hour?"
        val = b
        ex = rf"In \(f(t)=a(b)^t\), the base \(b\) is the factor applied each hour: \({D(b)}\). The \({a}\) is the starting amount."
    F("ED", 3, domain="ADV", skill=SKNF, diff=E, desmos=False, stem=stem,
      mc=pick(val, [b if ask == "start" else a, a * b, b - 1 if b > 1 else 1 - b]), answer=A(val), decimals=True,
      verify=(lambda a=a, b=b, ask=ask: a * b**0 if ask == "start" else (a * b**1) / (a * b**0)), explain=ex)

# 4. x^2 = c or a simple nonlinear system
for (kind, c) in [("sq", 49), ("sq", 121), ("sys", 3), ("sys", -5)]:
    if kind == "sq":
        sol = max(solve(Eq(x**2, c), x))
        F("ED", 4, domain="ADV", skill=SKN, diff=E, desmos=False,
          stem=rf"\[x^2={c}\]What is the positive solution to the given equation?",
          mc=pick(sol, [R(c, 2), c, -sol]), answer=A(sol), decimals=True,
          verify=(lambda c=c: max(solve(Eq(x**2, c), x))),
          explain=rf"Take the square root of both sides: \(x=\pm\sqrt{{{c}}}=\pm{sol}\). The positive solution is \({sol}\). Dividing \({c}\) by 2 instead of taking the square root, or giving the negative solution, are the traps.")
    else:
        good = rf"\((3,{9 + c})\)"
        sols = solve([Eq(y, 3 * x + c), Eq(y, x**2 + c)], [x, y])
        F("ED", 4, domain="ADV", skill=SKN, diff=E, desmos=True,
          stem=rf"\[y=x^2{'+' if c >= 0 else '-'}{abs(c)}\]\[y=3x{'+' if c >= 0 else '-'}{abs(c)}\]Which ordered pair \((x,y)\) is a solution to the given system of equations?",
          choices=[good, rf"\((3,{3 + c})\)", rf"\((9,{3 + c})\)", rf"\((1,{1 + c})\)"], answer="A",
          verify=(lambda sols=sols, c=c: letter_of([(p in [tuple(s) for s in sols]) for p in [(3, 9 + c), (3, 3 + c), (9, 3 + c), (1, 1 + c)]])),
          explain=rf"Check each pair in both equations. \((3,{9 + c})\): \(3^2{'+' if c >= 0 else '-'}{abs(c)}={9 + c}\) ✓ and \(3(3){'+' if c >= 0 else '-'}{abs(c)}={9 + c}\) ✓. "
                  rf"\((1,{1 + c})\) fits the first equation but not the second, and the other pairs fit neither. (\((0,{c})\) is the other solution.)",
          tip="Graph both equations and click the intersection points.")

# ================================================================ Problem-Solving and Data Analysis
# 1. unit conversions and rates
CTXR = [("A recipe calls for \\(11.5\\) kilograms of flour for a large catering order. How many grams of flour is that? There are 1,000 grams in 1 kilogram.", R(23, 2) * 1000,
         [R(23, 2) / 1000, R(23, 2) * 100, R(23, 2) + 1000], lambda: solve(Eq(x / 1000, R(23, 2)), x)[0],
         "Each kilogram is 1,000 grams, so multiply: \\(11.5\\times1{,}000=11{,}500\\). Dividing by 1,000 or multiplying by 100 are the traps."),
        ("A movie runs \\(150\\) minutes. How long is the movie, in hours?", R(5, 2),
         [R(3, 2), 9000, 15], lambda: solve(Eq(60 * x, 150), x)[0],
         "There are 60 minutes in an hour, so divide: \\(\\frac{150}{60}=2.5\\) hours. Dividing by 100 instead of 60 gives 1.5, the trap."),
        ("A printer prints \\(18\\) pages per minute. At this rate, how many pages does it print in \\(12\\) minutes?", 216,
         [30, R(3, 2), 180], lambda: sum(18 for _ in range(12)),
         "Rate times time: \\(18\\times12=216\\) pages."),
        ("A car travels \\(30\\) miles on each gallon of gas. How many gallons of gas does it use to travel \\(210\\) miles?", 7,
         [6300, 240, 180], lambda: solve(Eq(30 * x, 210), x)[0],
         "Divide the distance by the miles per gallon: \\(\\frac{210}{30}=7\\) gallons. Multiplying gives a far too large number of gallons.")]
for (s_, val, d, ver, ex) in CTXR:
    F("EP", 1, domain="PSD", skill=SKR, diff=E, desmos=False, stem=s_, mc=pick(val, d), answer=A(val), verify=ver,
      explain=ex + " Check that the answer has a sensible size for the units.")

# 2. percent of a number, simple percent change
for (kind, p, n) in [("of", 15, 240), ("of", 40, 85), ("up", 20, 350), ("down", 25, 64)]:
    if kind == "of":
        val = R(p, 100) * n
        stem = rf"What is \({p}\%\) of \({n}\)?"
        ex = rf"\({p}\%\) means \(\frac{{{p}}}{{100}}\): \(\frac{{{p}}}{{100}}\times{n}={D(val)}\)."
        d = [n - val, R(n, p), p * n]
    else:
        f = 1 + R(p, 100) if kind == "up" else 1 - R(p, 100)
        val = n * f
        stem = (rf"The price of a jacket was \(\${n}\). The price was {'increased' if kind == 'up' else 'decreased'} by \({p}\%\). What is the new price, in dollars?")
        ex = rf"The new price is \({D(f * 100)}\%\) of the old one: \({n}\times{D(f)}={D(val)}\). Finding only the {'increase' if kind == 'up' else 'decrease'}, \({D(n * R(p, 100))}\), is the trap."
        d = [n * R(p, 100), n + p if kind == "up" else n - p, n * (2 - f)]
    F("EP", 2, domain="PSD", skill=SKP, diff=E, desmos=False, stem=stem, mc=pick(val, d), answer=A(val), decimals=True,
      verify=(lambda kind=kind, p=p, n=n: R(p, 100) * n if kind == "of" else n * (1 + R(p, 100) if kind == "up" else 1 - R(p, 100))),
      explain=ex)

# 3. mean, median, range of a small list
for (data, ask) in [([4, 9, 7, 12, 8], "mean"), ([15, 3, 11, 8, 6, 20, 9], "median"), ([31, 22, 18, 27, 40], "range"), ([6, 10, 10, 14], "mean")]:
    s = sorted(data)
    if ask == "mean":
        val = R(sum(data), len(data))
        ex = rf"Add the values and divide by how many there are: \(\frac{{{sum(data)}}}{{{len(data)}}}={D(val)}\)."
        d = [s[len(s) // 2], max(data) - min(data), sum(data)]
    elif ask == "median":
        val = s[len(s) // 2]
        ex = rf"Put the values in order: \({', '.join(map(str, s))}\). The middle (4th of 7) value is \({val}\). Taking the middle of the unsorted list is the trap."
        d = [data[len(data) // 2], R(sum(data), len(data)), max(data) - min(data)]
    else:
        val = max(data) - min(data)
        ex = rf"Range is greatest minus least: \({max(data)}-{min(data)}={val}\)."
        d = [max(data), R(sum(data), len(data)), s[len(s) // 2]]
    F("EP", 3, domain="PSD", skill=SKD1, diff=E, desmos=True,
      stem=rf"The list shows the number of points a player scored in each of {len(data)} games: \({', '.join(map(str, data))}\). What is the {ask} of the list?",
      mc=pick(val, d), answer=A(val), decimals=True,
      verify=(lambda data=data, ask=ask: (lambda s: R(sum(s), len(s)) if ask == "mean" else s[len(s) // 2] if ask == "median" else s[-1] - s[0])(sorted(data))),
      explain=ex, tip=(rf"Type <code>max([{','.join(map(str, data))}])-min([{','.join(map(str, data))}])</code> into Desmos." if ask == "range" else rf"Type <code>{ask}([{','.join(map(str, data))}])</code> into Desmos."))

# 4. probability from counts
CTXB = [("A bag contains {a} red marbles, {b} blue marbles, and {c} green marbles. If one marble is chosen at random, what is the probability that it is blue?", 6, 9, 5),
        ("A class has {a} students who walk to school, {b} who ride the bus, and {c} who are driven. If one student is chosen at random, what is the probability that the student rides the bus?", 7, 12, 11),
        ("A box holds {a} chocolate cookies, {b} oatmeal cookies, and {c} sugar cookies. If one cookie is chosen at random, what is the probability that it is an oatmeal cookie?", 10, 4, 6),
        ("A playlist has {a} pop songs, {b} rock songs, and {c} jazz songs. If one song is played at random, what is the probability that it is a rock song?", 18, 15, 7)]
for (s, a, b, c) in CTXB:
    val = R(b, a + b + c)
    F("EP", 4, domain="PSD", skill=SKB, diff=E, desmos=False, stem=s.format(a=a, b=b, c=c),
      mc=pick(val, [R(b, a + c), R(a, a + b + c), R(1, 3)]), answer=A(val), fractions=True,
      verify=(lambda a=a, b=b, c=c: R(sum(1 for i in range(a + b + c) if a <= i < a + b), a + b + c)),
      explain=rf"Probability is the number of favorable outcomes divided by the total: \(\frac{{{b}}}{{{a}+{b}+{c}}}=\frac{{{b}}}{{{a + b + c}}}{'' if T(val) == rf'\frac{{{b}}}{{{a + b + c}}}' else '=' + T(val)}\). Dividing by only the other items, \({a + c}\), is the trap.")

# 5. predict from a line of best fit
for (m, b, v) in [(R(5, 2), 10, 4), (3, 25, 7), (R(3, 2), 60, 8), (12, 150, 5)]:
    val = m * v + b
    F("EP", 5, domain="PSD", skill=SKD2, diff=E, desmos=False,
      stem=rf"A scatterplot shows data for several stores, and the line of best fit is \(y={lin(m, b)}\), where \(y\) is weekly sales, in hundreds of dollars, and \(x\) is the number of advertisements. Based on the line of best fit, what are the predicted weekly sales, in hundreds of dollars, for \(x={v}\)?",
      mc=pick(val, [m * v, m + b, b]), answer=A(val), decimals=True,
      verify=(lambda m=m, b=b, v=v: sp.Lambda(x, m * x + b)(v)),
      explain=rf"Substitute \(x={v}\) into the equation of the line: \(y={T(m)}({v})+{b}={D(val)}\). Leaving off the \({b}\) is the trap.")

# 6. estimate a population count from a random sample
for (n, k_, N) in [(200, 30, 5000), (150, 45, 1200), (80, 12, 2000), (250, 100, 3000)]:
    val = R(k_, n) * N
    F("EP", 6, domain="PSD", skill=SKIN, diff=E, desmos=False,
      stem=rf"In a random sample of \({n}\) students at a school, \({k_}\) said they walk to school. There are \({T(N)}\) students at the school. Based on the sample, about how many students at the school walk to school?",
      mc=pick(val, [k_ * 10, R(N, n), N - val]), answer=A(val),
      verify=(lambda n=n, k_=k_, N=N: solve(Eq(x / N, R(k_, n)), x)[0]),
      explain=rf"The sample proportion is \(\frac{{{k_}}}{{{n}}}={D(R(k_, n))}\). Apply it to the whole school: \({D(R(k_, n))}\times{N}={T(val)}\). Because the sample was random, it fairly represents the school.")

# ================================================================ Geometry and Trigonometry
# 1. angles: supplementary, vertical, triangle sum
for (kind, a, b) in [("supp", 115, 0), ("tri", 48, 67), ("vert", 3, 21), ("supp", 72, 0)]:
    if kind == "supp":
        val = 180 - a
        stem = rf"Two angles form a straight line. One angle measures \({a}^\circ\). What is the measure, in degrees, of the other angle?"
        ex = rf"Angles that form a straight line add to \(180^\circ\): \(180-{a}={val}\). Subtracting \(90\) instead (as if the angles formed a right angle) is the trap."
        d = [90 - a if a < 90 else a - 90, a, 360 - a]
        ver = lambda a=a: solve(Eq(x + a, 180), x)[0]
    elif kind == "tri":
        val = 180 - a - b
        stem = rf"In a triangle, two of the angles measure \({a}^\circ\) and \({b}^\circ\). What is the measure, in degrees, of the third angle?"
        ex = rf"The angles of a triangle add to \(180^\circ\): \(180-{a}-{b}={val}\)."
        d = [360 - a - b, a + b, 90 - (a + b - 90)]
        ver = lambda a=a, b=b: solve(Eq(x + a + b, 180), x)[0]
    else:
        stem = rf"Two lines intersect, forming vertical angles that measure \({a}x^\circ\) and \({b * 3}^\circ\). What is the value of \(x\)?"
        val = R(b * 3, a)
        ex = rf"Vertical angles are equal: \({a}x={b * 3}\), so \(x={T(val)}\)."
        d = [R(180 - b * 3, a), b * 3, b * 3 - a]
        ver = lambda a=a, b=b: solve(Eq(a * x, b * 3), x)[0]
    F("EG", 1, domain="GEO", skill=SKL, diff=E, desmos=False, stem=stem, mc=pick(val, d), answer=A(val), verify=ver, explain=ex)

# 2. area and volume of basic figures
for (kind, a, b, c) in [("rect", 14, 9, 0), ("tri", 12, 7, 0), ("box", 5, 4, 6), ("box", 10, 3, 2)]:
    if kind == "rect":
        val = a * b
        stem = rf"A rectangular garden is \({a}\) meters long and \({b}\) meters wide. What is the area of the garden, in square meters?"
        ex = rf"Area of a rectangle is length times width: \({a}\times{b}={val}\). The perimeter, \({2 * (a + b)}\), is the trap."
        d = [2 * (a + b), a + b, a * b * 2]
        ver = lambda a=a, b=b: Polygon(Point(0, 0), Point(a, 0), Point(a, b), Point(0, b)).area
    elif kind == "tri":
        val = R(a * b, 2)
        stem = rf"A triangle has a base of \({a}\) inches and a height of \({b}\) inches. What is the area of the triangle, in square inches?"
        ex = rf"Area of a triangle is \(\frac12bh=\frac12({a})({b})={T(val)}\). Forgetting the \(\frac12\) gives \({a * b}\)."
        d = [a * b, a + b, 2 * (a + b)]
        ver = lambda a=a, b=b: abs(Polygon(Point(0, 0), Point(a, 0), Point(3, b)).area)
    else:
        val = a * b * c
        stem = rf"A rectangular box is \({a}\) centimeters long, \({b}\) centimeters wide, and \({c}\) centimeters tall. What is the volume of the box, in cubic centimeters?"
        ex = rf"Volume of a rectangular box is length \(\times\) width \(\times\) height: \({a}\times{b}\times{c}={val}\)."
        d = [a + b + c, 2 * (a * b + b * c + a * c), a * b]
        ver = lambda a=a, b=b, c=c: sp.Integer(a) * b * c
    F("EG", 2, domain="GEO", skill=SKA, diff=E, desmos=False, stem=stem, mc=pick(val, d), answer=A(val), verify=ver,
      explain=ex + " The formulas are on the reference sheet.")

# 3. right triangles: Pythagorean theorem and a basic trig ratio
for (kind, a, b) in [("hyp", 6, 8), ("leg", 5, 13), ("sin", 9, 41), ("cos", 20, 29)]:
    if kind == "hyp":
        val = sp.sqrt(a**2 + b**2)
        stem = rf"A right triangle has legs of length \({a}\) and \({b}\). What is the length of the hypotenuse?"
        ex = rf"By the Pythagorean theorem, \(c^2={a}^2+{b}^2={a**2 + b**2}\), so \(c={T(val)}\). Adding the legs, \({a + b}\), is the trap."
        d = [a + b, a**2 + b**2, b - a]
        ver = lambda a=a, b=b: Point(0, 0).distance(Point(a, b))
    elif kind == "leg":
        val = sp.sqrt(b**2 - a**2)
        stem = rf"A right triangle has a hypotenuse of length \({b}\) and one leg of length \({a}\). What is the length of the other leg?"
        ex = rf"\({a}^2+x^2={b}^2\), so \(x^2={b**2}-{a**2}={b**2 - a**2}\) and \(x={T(val)}\). Stopping at \(x^2={b**2 - a**2}\), or just subtracting \({b}-{a}={b - a}\), are the traps."
        d = [b - a, b**2 - a**2, b + a]
        ver = lambda a=a, b=b: max(solve(Eq(a**2 + x**2, b**2), x))
    else:
        leg = int(sp.sqrt(b**2 - a**2))
        val = R(a, b)
        name = "sin" if kind == "sin" else "cos"
        stem = (rf"In right triangle \(ABC\), angle \(C\) is a right angle, \(AB={b}\), \(BC={a}\), and \(AC={leg}\). What is the value of \(\sin A\)?"
                if name == "sin" else
                rf"In right triangle \(ABC\), angle \(C\) is a right angle, \(AB={b}\), \(AC={a}\), and \(BC={leg}\). What is the value of \(\cos A\)?")
        ex = (rf"\(\sin A\) is the side opposite \(A\) over the hypotenuse. The side opposite \(A\) is \(BC={a}\), and the hypotenuse is \(AB={b}\): \(\sin A=\frac{{{a}}}{{{b}}}\)."
              if name == "sin" else
              rf"\(\cos A\) is the side adjacent to \(A\) over the hypotenuse. The side adjacent to \(A\) (other than the hypotenuse) is \(AC={a}\), and the hypotenuse is \(AB={b}\): \(\cos A=\frac{{{a}}}{{{b}}}\).")
        d = [R(leg, b), R(a, leg), R(leg, a)]
        ver = (lambda a=a, b=b, leg=leg, name=name: (lambda A_, B_, C_: (B_.distance(C_) if name == "sin" else A_.distance(C_)) / A_.distance(B_))(
            Point(leg, 0) if name == "sin" else Point(a, 0), Point(0, a) if name == "sin" else Point(0, leg), Point(0, 0)))
    F("EG", 3, domain="GEO", skill=SKT, diff=E, desmos=False, stem=stem, mc=pick(val, d), answer=A(val), verify=ver, explain=ex)
