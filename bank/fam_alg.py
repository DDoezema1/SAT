"""Algebra question families (ids FA-xxx). See famkit.py for how families are verified."""
import re

import sympy as sp
from sympy import Rational as R, Eq, solve, floor, ceiling, Line, Point

from .famkit import F, T, A, D, N, lin, coef, const, money, letter_of, pick, x, y, k

P = "FA"
SK1 = "Linear equations in one variable"
SKF = "Linear functions"
SK2 = "Linear equations in two variables"
SKS = "Systems of two linear equations in two variables"
SKI = "Linear inequalities in one or two variables"


def frac(num, den):
    return rf"\dfrac{{{num}}}{{{den}}}"


# ---------------------------------------------------------------- 1. equations with fractions
for (a, b, c, d, e, f, g, diff) in [(3, 5, 4, 1, -2, 6, 2, 2), (2, -3, 5, 1, 4, 3, -1, 2), (5, 1, 6, 2, -3, 4, 3, 2), (4, -7, 3, 3, 1, 5, 1, 2)]:
    L_ = sp.ilcm(c, f)
    lhs = sp.expand(L_ // c * (a * x + b) - L_ // f * (d * x + e))
    sol = solve(Eq(lhs, g * L_), x)[0]
    F(P, 1, domain="ALG", skill=SK1, diff=diff, desmos=True,
      stem=rf"\[{frac(lin(a, b), c)}-{frac(lin(d, e), f)}={T(g)}\]What value of \(x\) is the solution to the given equation?",
      mc=pick(sol, [solve(Eq(L_ // c * (a * x + b) - L_ // f * (d * x - e), g * L_), x)[0], solve(Eq(L_ // c * (a * x + b) - L_ // f * (d * x + e), g), x)[0], solve(Eq(L_ // c * (a * x + b) - (d * x + e), g * L_), x)[0]]), answer=A(sol),
      verify=(lambda a=a, b=b, c=c, d=d, e=e, f=f, g=g: solve(Eq((a * x + b) / c - (d * x + e) / f, g), x)[0]),
      explain=rf"Multiply both sides by \({L_}\), the least common multiple of \({c}\) and \({f}\), to clear the fractions: "
              rf"\({L_ // c}({lin(a, b)})-{L_ // f}({lin(d, e)})={T(g * L_)}\). "
              rf"Distribute carefully, including the minus sign in front of the second group: \({sp.latex(lhs)}={T(g * L_)}\), so \(x={T(sol)}\). "
              rf"Forgetting to distribute the minus sign to the \({T(abs(e))}\) is the most common error.",
      tip=r"Type the whole equation into Desmos as written (use <code>/</code> for the fractions). The vertical line it draws is at the solution; click where it crosses the \(x\)-axis to read the solution as a decimal, then type the fraction choices into Desmos to see which one matches." if not sp.nsimplify(sol).is_Integer else
          rf"Type the whole equation into Desmos as written (use <code>/</code> for the fractions). The vertical line it draws is at the solution; click where it crosses the \(x\)-axis: \(({T(sol)},0)\).")

# ---------------------------------------------------------------- 2. infinitely many / no solution
for (a, b, c, d, kind, diff) in [(4, 3, -2, -5, "inf", 2), (3, 2, 5, 4, "inf", 2), (5, -2, 3, 7, "none", 3), (6, 1, -4, -2, "none", 3)]:
    if kind == "inf":
        e = a * b + d   # x-coefficients match; k is then forced
        kk = a * c
        F(P, 2, domain="ALG", skill=SK1, diff=diff, desmos=False,
          stem=rf"\[{a}({lin(b, c)}){coef(d)}={lin(e, 0)}+k\]In the given equation, \(k\) is a constant. If the equation has infinitely many solutions, what is the value of \(k\)?",
          answer=A(kk),
          verify=(lambda a=a, b=b, c=c, d=d, e=e: (lambda ex: solve(ex.subs(x, 0), k)[0] if ex.coeff(x) == 0 else None)(
              sp.expand(a * (b * x + c) + d * x - (e * x + k)))),
          explain=rf"Simplify the left side: \({a}({lin(b, c)}){coef(d)}={lin(a * b + d, a * c)}\). "
                  rf"An equation has infinitely many solutions when both sides are identical, so the \(x\)-terms already match (\({lin(e, 0)}\)) and the constants must match too: \(k={T(kk)}\).")
    else:
        bad = 9 if a * c != 9 else 11   # constant on the right that does NOT match
        pp = a * b + d
        F(P, 2, domain="ALG", skill=SK1, diff=diff, desmos=False,
          stem=rf"\[{a}({lin(b, c)}){coef(d)}=px{const(bad)}\]In the given equation, \(p\) is a constant. If the equation has no solution, what is the value of \(p\)?",
          answer=A(pp),
          verify=(lambda a=a, b=b, c=c, d=d, bad=bad: (lambda ex: (lambda pv: pv if ex.subs({x: 0, k: pv}) != 0 else None)(solve(ex.coeff(x), k)[0]))(
              sp.expand(a * (b * x + c) + d * x - (k * x + bad)))),
          explain=rf"Simplify the left side: \({lin(a * b + d, a * c)}\). A linear equation has no solution when the \(x\)-coefficients are equal but the constants are different. "
                  rf"So \(p={T(pp)}\); then the equation becomes \({lin(pp, a * c)}={lin(pp, bad)}\), and since \({T(a * c)}\ne{T(bad)}\), no value of \(x\) works. "
                  rf"(If the constants also matched, there would be infinitely many solutions instead.)")

# ---------------------------------------------------------------- 3. linear model from two data points
CTX3 = [
    ("A candle burns at a constant rate. Its height is {y1} centimeters {x1} hours after it is lit and {y2} centimeters {x2} hours after it is lit.",
     "What is the height of the candle, in centimeters, {x3} hours after it is lit?", 2, 22, 7, 14.5, 9),
    ("The temperature in a laboratory freezer decreased at a constant rate after it was switched on. The temperature was {y1}&deg;F {x1} minutes after it was switched on and {y2}&deg;F {x2} minutes after it was switched on.",
     "What was the temperature, in degrees Fahrenheit, {x3} minutes after the freezer was switched on?", 10, 38, 25, 8, 40),
    ("A hiker descends a mountain trail at a constant rate. She is at an elevation of {y1} meters {x1} minutes after starting and at {y2} meters {x2} minutes after starting.",
     "At what elevation, in meters, did she start her descent?", 15, 2250, 40, 1900, 0),
    ("The balance in a savings account increases by the same amount each month. The balance is {y1} dollars after {x1} months and {y2} dollars after {x2} months.",
     "What will the balance be, in dollars, after {x3} months?", 4, 1310, 10, 1640, 18),
]
for (s1, s2, x1, y1, x2, y2, x3) in CTX3:
    unit = re.search(r"(hour|minute|month)s", s1).group(1)
    y1, y2 = R(str(y1)), R(str(y2))
    m = (y2 - y1) / (x2 - x1)
    val = y1 + m * (x3 - x1)
    F(P, 3, domain="ALG", skill=SKF, diff=2, desmos=True, decimals=True,
      stem=s1.format(x1=x1, y1=D(y1).replace("{,}", ","), x2=x2, y2=D(y2).replace("{,}", ",")) + " " + s2.format(x3=x3),
      mc=pick(val, [y1 - m * (x3 - x1), y1 + m * x3, y2]), answer=A(val),
      verify=(lambda x1=x1, y1=y1, x2=x2, y2=y2, x3=x3: Line(Point(x1, y1), Point(x2, y2)).intersection(Line(Point(x3, 0), Point(x3, 1)))[0].y),
      explain=rf"The rate of change is \(\frac{{{D(y2)}-{D(y1)}}}{{{x2}-{x1}}}={D(m)}\) per {unit}. "
              rf"From \({x1}\) to \({x3}\) is \({x3 - x1}\) {unit}s, so the value changes by \({x3 - x1}\times{N(m, D)}={D(m * (x3 - x1))}\): "
              rf"\({D(y1)}+{N(m * (x3 - x1), D)}={D(val)}\).",
      tip=rf"Make a table with the two points and type <code>y_1 ~ m x_1 + b</code>, then type <code>m*{x3}+b</code> to evaluate the model at \({x3}\) {unit}s.")

# ---------------------------------------------------------------- 4. shifted linear function
for (m, b, h, kk) in [(2, -5, 3, 4), (-3, 7, -2, -1), (R(1, 2), 4, 6, -3)]:
    g = m * (x - h) + b + kk
    xi = solve(Eq(g, 0), x)[0]
    F(P, 4, domain="ALG", skill=SKF, diff=2, desmos=True,
      stem=rf"The function \(f\) is defined by \(f(x)={lin(m, b)}\). The function \(g\) is defined by \(g(x)=f({lin(1, -h)}){const(kk)}\). What is the \(x\)-coordinate of the \(x\)-intercept of the graph of \(y=g(x)\) in the \(xy\)-plane?",
      mc=pick(xi, [solve(Eq(m * (x + h) + b + kk, 0), x)[0], solve(Eq(m * (x - h) + b, 0), x)[0], solve(Eq(m * x + b, 0), x)[0]]), answer=A(xi),
      verify=(lambda m=m, b=b, h=h, kk=kk: solve(Eq((m * x + b).subs(x, x - h) + kk, 0), x)[0]),
      explain=rf"Substitute \({lin(1, -h)}\) for \(x\) in \(f\), then add \({T(kk)}\): \(g(x)={T(m)}({lin(1, -h)}){const(b)}{const(kk)}={lin(sp.expand(g).coeff(x), sp.expand(g).subs(x, 0))}\). "
              rf"Set \(g(x)=0\): \(x={T(xi)}\). A common slip is shifting the graph the wrong way: \(f(x{const(-h)})\) moves the graph {'right' if h > 0 else 'left'} by \({abs(h)}\).",
      tip=r"Define <code>f(x)=...</code> in Desmos, then graph <code>g(x)=f(x-h)+k</code> with the given numbers and click the \(x\)-intercept.")

# ---------------------------------------------------------------- 5. x-intercept of a line through two points
for (p1, p2, diff) in [((-2, 7), (4, -2), 2), ((1, -3), (6, 7), 2), ((-5, -4), (3, 2), 2), ((2, 9), (8, 5), 2)]:
    ln = Line(Point(*p1), Point(*p2))
    xi = ln.intersection(Line(Point(0, 0), Point(1, 0)))[0].x
    m = R(p2[1] - p1[1], p2[0] - p1[0])
    F(P, 5, domain="ALG", skill=SK2, diff=diff, desmos=True,
      stem=rf"In the \(xy\)-plane, a line passes through the points \(({p1[0]},{p1[1]})\) and \(({p2[0]},{p2[1]})\). What is the \(x\)-coordinate of the point where the line crosses the \(x\)-axis?",
      mc=pick(xi, [ln.intersection(Line(Point(0, 0), Point(0, 1)))[0].y, -xi, m]), answer=A(xi),
      verify=(lambda p1=p1, p2=p2: solve(Eq(y, 0).subs(y, sp.Rational(p2[1] - p1[1], p2[0] - p1[0]) * (x - p1[0]) + p1[1]), x)[0]),
      explain=rf"The slope is \(\frac{{{p2[1]}-{N(p1[1])}}}{{{p2[0]}-{N(p1[0])}}}={T(m)}\), so the line is \(y{const(-p1[1])}={T(m)}(x{const(-p1[0])})\). "
              rf"Set \(y=0\): \({T(-p1[1])}={T(m)}(x{const(-p1[0])})\), so \(x{const(-p1[0])}={T(xi - p1[0])}\) and \(x={T(xi)}\).",
      tip=rf"Type <code>y=({m.p}/{m.q})(x-({p1[0]}))+({p1[1]})</code>, the line through both points, and click where it crosses the \(x\)-axis.")

# ---------------------------------------------------------------- 6. perpendicular line
for (a, b, c, p, q) in [(3, -4, 7, 6, -1), (2, 5, 10, -4, 3), (5, 2, -8, 10, 1), (1, -3, 6, 2, -5)]:
    ms = R(-a, b)
    mp = -1 / ms
    yint = q - mp * p
    F(P, 6, domain="ALG", skill=SK2, diff=3, desmos=False,
      stem=rf"Line \(\ell\) in the \(xy\)-plane is perpendicular to the graph of \({lin(a, 0)}{coef(b, 'y')}={T(c)}\) and passes through the point \(({p},{q})\). What is the \(y\)-coordinate of the \(y\)-intercept of line \(\ell\)?",
      mc=pick(yint, [q - ms * p, q - (1 / ms) * p, q + ms * p]), answer=A(yint),
      verify=(lambda a=a, b=b, c=c, p=p, q=q: Line(Point(0, R(c, b)), Point(1, R(c - a, b))).perpendicular_line(Point(p, q)).intersection(Line(Point(0, 0), Point(0, 1)))[0].y),
      explain=rf"Solve the given equation for \(y\) to find its slope: \(y={T(ms)}x{const(R(c, b))}\), so its slope is \({T(ms)}\). "
              rf"A perpendicular line has the negative reciprocal slope, \({T(mp)}\). Through \(({p},{q})\): \(y{const(-q)}={T(mp)}(x{const(-p)})\), and at \(x=0\), \(y={T(q)}-{N(mp)}\cdot{N(p)}={T(yint)}\). "
              rf"Using the reciprocal without changing the sign (or just changing the sign) is the trap.")

# ---------------------------------------------------------------- 7. system word problems
CTX7 = [
    ("A test has {n} questions. Each multiple-choice question is worth 2 points and each essay question is worth 5 points, for a total of {tot} points. How many essay questions are on the test?", 2, 5, 30, 81, "essay"),
    ("A florist sold {n} bouquets on Saturday. Small bouquets cost \\(\\$18\\) each and large bouquets cost \\(\\$32\\) each. The florist's total sales of bouquets were \\(\\${tot}\\). How many large bouquets were sold?", 18, 32, 64, 1516, "large"),
    ("A jar contains only dimes and quarters. There are {n} coins in the jar, and their total value is \\(\\${tot}\\). How many quarters are in the jar?", R(1, 10), R(1, 4), 52, R("8.50"), "quarters"),
    ("A theater sold {n} tickets for one performance. Adult tickets cost \\(\\$14.50\\) and child tickets cost \\(\\$9\\). Ticket sales totaled \\(\\${tot}\\). How many child tickets were sold?", R("14.5"), 9, 220, R("2750"), "child"),
]
for (s, p1, p2, n, tot, ask) in CTX7:
    a_, b_ = sp.symbols("a b")
    sol = solve([Eq(a_ + b_, n), Eq(p1 * a_ + p2 * b_, tot)], [a_, b_])
    want, other = sol[b_], sol[a_]      # every question asks for the second kind
    tot_s = money(tot)[2:]
    F(P, 7, domain="ALG", skill=SKS, diff=2, desmos=True,
      stem=s.format(n=n, tot=tot_s),
      answer=A(want),
      verify=(lambda p1=p1, p2=p2, n=n, tot=tot: [n - aa for aa in range(n + 1) if p1 * aa + p2 * (n - aa) == tot][0]),
      explain=rf"Let \(a\) be the number of the first kind and \(b\) the number of the second kind: \(a+b={n}\) and \({D(p1)}a+{D(p2)}b={tot_s}\). "
              rf"Substitute \(a={n}-b\): \({D(p1)}({n}-b)+{D(p2)}b={tot_s}\), which gives \(b={T(sol[b_])}\) and \(a={T(sol[a_])}\). "
              rf"The question asks for the {ask} count: \({T(want)}\). (Check: \({T(want)}+{T(other)}={n}\).)",
      tip=r"Graph \(x+y\) equals the total count and the money (or points) equation; zoom out and click the intersection. Read the coordinate the question asks for.")

# ---------------------------------------------------------------- 8. systems with parameters
a_, b_, c_ = sp.symbols("a b c")
# none_k
F(P, 8, domain="ALG", skill=SKS, diff=3, desmos=True,
  stem=r"\[kx+6y=9\]\[2x+3y=5\]In the given system of equations, \(k\) is a constant. For what value of \(k\) does the system have no solution?",
  answer="4", verify=lambda: [kv for kv in solve(sp.Matrix([[k, 6], [2, 3]]).det(), k) if R(9, 5) != R(6, 3)][0],
  explain=r"No solution means parallel lines: the coefficients are proportional but the constants are not. \(6\) is \(2\) times \(3\), so \(k\) must be \(2\times2=4\). "
          r"Then the first equation's left side is twice the second's, but \(9\ne2\times5\), so the lines are parallel and never meet.",
  tip=r"Graph both equations with a slider for \(k\). The lines become parallel at \(k=4\).")
# inf_sum: 3x+ay=12, bx-2y=8 -> second = (2/3) first
F(P, 8, domain="ALG", skill=SKS, diff=3, desmos=False,
  stem=r"\[3x+ay=12\]\[bx-2y=8\]In the given system of equations, \(a\) and \(b\) are constants. If the system has infinitely many solutions, what is the value of \(a+b\)?",
  answer="-1", verify=lambda: (lambda s: s[a_] + s[b_])(solve([Eq(R(8, 12) * 3, b_), Eq(R(8, 12) * a_, -2)], [a_, b_])),
  explain=r"Infinitely many solutions means the two equations describe the same line, so one is a multiple of the other. Compare the constants: \(8=\frac23\times12\). "
          r"So every coefficient of the second equation is \(\frac23\) of the first's: \(b=\frac23(3)=2\) and \(-2=\frac23a\), so \(a=-3\). Then \(a+b=-1\).")
# inf_kc: 4x - ky = 10, 6x + 9y = c -> multiplier 3/2
F(P, 8, domain="ALG", skill=SKS, diff=3, desmos=False,
  stem=r"\[4x-ky=10\]\[6x+9y=c\]In the given system of equations, \(k\) and \(c\) are constants. If the system has infinitely many solutions, what is the value of \(kc\)?",
  answer="-90", verify=lambda: (lambda s: s[k] * s[c_])(solve([Eq(R(6, 4) * (-k), 9), Eq(R(6, 4) * 10, c_)], [k, c_])),
  explain=r"The second equation must be a multiple of the first. The \(x\)-coefficients give the multiplier: \(\frac64=\frac32\). "
          r"Then \(9=\frac32(-k)\), so \(k=-6\), and \(c=\frac32(10)=15\). So \(kc=(-6)(15)=-90\).")
# none_a: ax+5y=7, 3x+10y=11
F(P, 8, domain="ALG", skill=SKS, diff=3, desmos=True,
  stem=r"\[ax+5y=7\]\[3x+10y=11\]In the given system of equations, \(a\) is a constant. For what value of \(a\) does the system have no solution?",
  answer="3/2", verify=lambda: [av for av in solve(sp.Matrix([[a_, 5], [3, 10]]).det(), a_) if R(7, 11) != R(5, 10)][0],
  explain=r"For no solution, the lines must be parallel: \(\frac{a}{3}=\frac{5}{10}\), so \(a=\frac32\). "
          r"The constants aren't in the same ratio (\(\frac{7}{11}\ne\frac12\)), so the lines are distinct parallel lines. Enter 3/2 or 1.5.",
  tip=r"Add a slider for \(a\) and drag until the lines are parallel, at \(a=1.5\).")

# ---------------------------------------------------------------- 9. combine equations for x+y or x-y
for (a, b, c, d, want, diff) in [(3, 5, 41, 39, "sum", 2), (7, 4, 50, 38, "diff", 3), (9, 2, 64, 24, "sum", 2), (6, 11, 13, 43, "diff", 3)]:
    sol = solve([Eq(a * x + b * y, c), Eq(b * x + a * y, d)], [x, y])
    val = sol[x] + sol[y] if want == "sum" else sol[x] - sol[y]
    how = (rf"Add the equations: \({a + b}x+{a + b}y={c + d}\), so \(x+y=\frac{{{c + d}}}{{{a + b}}}={T(val)}\)." if want == "sum" else
           rf"Subtract the second equation from the first: \({a - b}x{coef(b - a, 'y')}={c - d}\), so \({a - b}(x-y)={c - d}\) and \(x-y={T(val)}\).")
    F(P, 9, domain="ALG", skill=SKS, diff=diff, desmos=False,
      stem=rf"\[{a}x+{b}y={c}\]\[{b}x+{a}y={d}\]If \((x,y)\) is the solution to the given system of equations, what is the value of \({'x+y' if want == 'sum' else 'x-y'}\)?",
      answer=A(val),
      verify=(lambda a=a, b=b, c=c, d=d, want=want: (lambda s: s[x] + s[y] if want == "sum" else s[x] - s[y])(solve([Eq(a * x + b * y, c), Eq(b * x + a * y, d)], [x, y]))),
      explain=how + rf" Solving for \(x\) and \(y\) separately (\(x={T(sol[x])}\), \(y={T(sol[y])}\)) also works but takes longer; the coefficients are swapped on purpose so that combining the equations is faster.")

# ---------------------------------------------------------------- 10. inequality word problems
CTX10 = [
    ("A school has {cap} to spend on a field trip. The bus costs {fixed}, and admission is {per} per student. What is the greatest number of students who can go on the trip?", 2400, 650, R("28.50"), "max"),
    ("A salesperson earns a monthly base salary of {fixed} plus a commission of {pct}% of her sales. What is the least amount of sales, in dollars, she needs in a month to earn at least {cap}?", 3200, 1400, 6, "min_pct"),
    ("An elevator can safely carry at most {cap} pounds. A worker who weighs {fixed} pounds is moving boxes that each weigh {per} pounds. What is the greatest number of boxes the worker can take in the elevator in one trip?", 2000, 205, 65, "max_lb"),
    ("A gym charges a {fixed} sign-up fee plus {per} per month. A second gym charges no sign-up fee and {per2} per month. After how many months will the total cost at the second gym first be greater than at the first gym?", 120, 29, 45, "cross"),
]
for (s, cap, fixed, per, kind) in CTX10:
    n = sp.Symbol("n")
    if kind == "max":
        ans = floor((cap - fixed) / per)
        st = s.format(cap=rf"\({money(cap)}\)", fixed=rf"\({money(fixed)}\)", per=rf"\({money(per)}\)")
        vf = (lambda cap=cap, fixed=fixed, per=per: max(m for m in range(0, 500) if fixed + per * m <= cap))
        ex = (rf"\({money(fixed)}+{money(per)}n\le{money(cap)}\), so \({D(per, 2)}n\le{T(cap - fixed)}\) and \(n\le{D(R(cap - fixed) / per, 2)}\ldots\) "
              rf"The number of students must be a whole number, so round <i>down</i>: \({T(ans)}\). Rounding up would go over budget.")
    elif kind == "min_pct":
        ans = ceiling((cap - fixed) / (R(per, 100)))
        st = s.format(cap=rf"\({money(cap)}\)", fixed=rf"\({money(fixed)}\)", pct=per)
        vf = (lambda cap=cap, fixed=fixed, per=per: solve(Eq(fixed + R(per, 100) * n, cap), n)[0])
        ex = (rf"Earnings are \({T(fixed)}+0.0{per}s\). Set \({T(fixed)}+0.0{per}s\ge{T(cap)}\): \(0.0{per}s\ge{T(cap - fixed)}\), so \(s\ge\frac{{{T(cap - fixed)}}}{{0.0{per}}}={T(ans)}\). "
              rf"The least amount of sales is \({money(ans)}\). Using the whole \({money(cap)}\) instead of subtracting the base salary first is the trap.")
    elif kind == "max_lb":
        ans = floor(R(cap - fixed, per))
        st = s.format(cap=T(cap).replace("{,}", ","), fixed=fixed, per=per)
        vf = (lambda cap=cap, fixed=fixed, per=per: max(m for m in range(0, 500) if fixed + per * m <= cap))
        ex = (rf"\({fixed}+{per}b\le{T(cap)}\), so \({per}b\le{T(cap - fixed)}\) and \(b\le{D(R(cap - fixed, per), 2)}\ldots\) Round down to a whole number of boxes: \({T(ans)}\). "
              rf"Check: \({T(ans)}\) boxes bring the total to \({T(fixed + per * ans)}\) pounds; one more would make \({T(fixed + per * (ans + 1))}\).")
    else:
        fee, m1, m2 = cap, fixed, per
        ans = floor(R(fee, m2 - m1)) + 1
        st = s.format(fixed=rf"\({money(fee)}\)", per=rf"\({money(m1)}\)", per2=rf"\({money(m2)}\)")
        vf = (lambda fee=fee, m1=m1, m2=m2: min(m for m in range(1, 500) if m2 * m > fee + m1 * m))
        ex = (rf"After \(m\) months the first gym costs \({T(fee)}+{m1}m\) and the second costs \({m2}m\). The second is greater when \({m2}m\gt{T(fee)}+{m1}m\), "
              rf"so \({m2 - m1}m\gt{T(fee)}\) and \(m\gt{D(R(fee, m2 - m1), 2)}\). The first whole month that works is \({T(ans)}\). "
              rf"(At \({T(ans - 1)}\) months the costs are \({T(fee + m1 * (ans - 1))}\) and \({T(m2 * (ans - 1))}\); at \({T(ans)}\) they are \({T(fee + m1 * ans)}\) and \({T(m2 * ans)}\).)")
    F(P, 10, domain="ALG", skill=SKI, diff=2, desmos=False, stem=st, mc=pick(ans, {"max": [ans + 1, ans - 1, floor(R(cap, per))], "min_pct": [ceiling(R(cap) / R(per, 100)), ceiling(R(cap + fixed) / R(per, 100)), ans / 10],
                 "max_lb": [ans + 1, ans - 1, floor(R(cap, per))], "cross": [ans - 1, ans + 1, floor(R(cap, fixed))]}[kind]), answer=A(ans), verify=vf, explain=ex)

# ---------------------------------------------------------------- 11. which point satisfies a system of inequalities
SYS11 = [
    ((-2, 7, "lt"), (1, -5, "ge"), [(1, 3), (3, 2), (4, 1), (0, -6)]),
    ((3, -4, "gt"), (-1, 6, "le"), [(2, 3), (2, 5), (4, 1), (-1, -8)]),
    ((R(1, 2), 1, "ge"), (-2, 9, "lt"), [(2, 3), (4, 2), (0, 0), (5, -2)]),
    ((-1, 2, "le"), (2, -7, "gt"), [(3, -2), (1, -6), (5, 0), (0, 2)]),
]
SYM = {"lt": r"\lt ", "le": r"\le ", "gt": r"\gt ", "ge": r"\ge "}
OPS = {"lt": lambda a, b: bool(a < b), "le": lambda a, b: bool(a <= b), "gt": lambda a, b: bool(a > b), "ge": lambda a, b: bool(a >= b)}
for (i1, i2, pts) in SYS11:
    ok = [OPS[i1[2]](py, i1[0] * px + i1[1]) and OPS[i2[2]](py, i2[0] * px + i2[1]) for px, py in pts]
    assert sum(ok) == 1, (i1, i2, ok)
    key = "ABCD"[ok.index(True)]
    kp = pts[ok.index(True)]
    F(P, 11, domain="ALG", skill=SKI, diff=2, desmos=True,
      stem=rf"\[y{SYM[i1[2]]}{lin(i1[0], i1[1])}\]\[y{SYM[i2[2]]}{lin(i2[0], i2[1])}\]Which point \((x,y)\) is a solution to the given system of inequalities?",
      choices=[rf"\(({px},{py})\)" for px, py in pts], answer=key,
      verify=(lambda i1=i1, i2=i2, pts=pts: letter_of([OPS[i1[2]](py, i1[0] * px + i1[1]) and OPS[i2[2]](py, i2[0] * px + i2[1]) for px, py in pts])),
      explain=rf"Test each point in both inequalities. For \(({kp[0]},{kp[1]})\): \({kp[1]}{SYM[i1[2]]}{T(i1[0] * kp[0] + i1[1])}\) ✓ and \({kp[1]}{SYM[i2[2]]}{T(i2[0] * kp[0] + i2[1])}\) ✓. "
              rf"Each of the other points fails at least one inequality. Watch the boundary: a strict inequality (\(\lt\) or \(\gt\)) excludes points on its line.",
      tip=r"Type both inequalities into Desmos (<code>&lt;=</code> for \(\le\)) and the four points; the right one sits in the overlapping shaded region. A dashed boundary line means points on it don't count.")

# ---------------------------------------------------------------- 12. change in y from a change in x
for (a, b, c, dx, diff) in [(4, 3, 60, 6, 2), (5, 2, 40, 8, 2), (3, 7, 84, 14, 2)]:
    dy = R(-a * dx, b)
    F(P, 12, domain="ALG", skill=SK2, diff=diff, desmos=False,
      stem=rf"The equation \({a}x+{b}y={c}\) relates two quantities \(x\) and \(y\). If \(x\) increases by \({dx}\), by how much does \(y\) decrease?",
      mc=pick(-dy, [R(dx * b, a), dx * a, R(c, b)]), answer=A(-dy),
      verify=(lambda a=a, b=b, c=c, dx=dx: solve(Eq(a * x + b * y, c), y)[0].subs(x, 0) - solve(Eq(a * x + b * y, c), y)[0].subs(x, dx)),
      explain=rf"Solve for \(y\): \(y=-\frac{{{a}}}{{{b}}}x+{T(R(c, b))}\). The slope is \(-\frac{{{a}}}{{{b}}}\), so each 1-unit increase in \(x\) lowers \(y\) by \(\frac{{{a}}}{{{b}}}\). "
              rf"An increase of \({dx}\) lowers \(y\) by \({dx}\times\frac{{{a}}}{{{b}}}={T(-dy)}\). The constant \({c}\) doesn't matter.")

# ---------------------------------------------------------------- 13. count integer solutions of a compound inequality
for (lo, a, b, hi, strict_lo, strict_hi) in [(-7, 3, -4, 14, True, False), (-9, 2, 5, 17, False, True), (1, -4, 9, 25, True, True)]:
    sols = [n for n in range(-100, 101)
            if (lo < a * n + b if strict_lo else lo <= a * n + b) and (a * n + b <= hi if not strict_hi else a * n + b < hi)]
    s1 = r"\lt " if strict_lo else r"\le "
    s2 = r"\lt " if strict_hi else r"\le "
    bnd = sorted([R(lo - b, a), R(hi - b, a)])
    # after dividing, the sign that was next to lo ends up on the low side only when a > 0
    l1, l2 = (s1, s2) if a > 0 else (s2, s1)
    F(P, 13, domain="ALG", skill=SKI, diff=2 if a > 0 else 3, desmos=False,
      stem=rf"How many integers \(x\) satisfy \({T(lo)}{s1}{lin(a, b)}{s2}{T(hi)}\)?",
      mc=pick(len(sols), [len(sols) + 1, len(sols) - 1, len(sols) + 2]), answer=str(len(sols)),
      verify=(lambda lo=lo, a=a, b=b, hi=hi, sl=strict_lo, sh=strict_hi: len([n for n in range(-1000, 1001)
              if (lo < a * n + b if sl else lo <= a * n + b) and (a * n + b < hi if sh else a * n + b <= hi)])),
      explain=rf"{'Add' if b < 0 else 'Subtract'} \({T(abs(b))}\) {'to' if b < 0 else 'from'} all three parts and divide by \({a}\){' (dividing by a negative number reverses both inequality signs)' if a < 0 else ''}: "
              rf"\({T(bnd[0])}{l1}x{l2}{T(bnd[1])}\). "
              rf"The integers that work are \({sols[0]}\) through \({sols[-1]}\): \({len(sols)}\) integers. Check each endpoint against the original inequality before counting it.")

# ---------------------------------------------------------------- 14. one-step linear models (Medium)
CTX14 = [
    ("A phone plan charges \\(\\$35\\) per month plus \\(\\$0.10\\) for each text message. One month's bill was \\(\\$47.40\\). How many text messages were sent that month?", 35, R("0.10"), R("47.40")),
    ("A plumber charges a \\(\\$75\\) visit fee plus \\(\\$60\\) per hour. A repair cost \\(\\$255\\) in all. How many hours did the repair take?", 75, 60, 255),
    ("A taxi ride costs \\(\\$3.50\\) plus \\(\\$2.50\\) per mile. A ride cost \\(\\$26.50\\). How many miles long was the ride?", R("3.50"), R("2.50"), R("26.50")),
    ("A pool holds \\(1{,}200\\) gallons of water when a hose begins filling it at a rate of \\(15\\) gallons per minute. After how many minutes will the pool hold \\(3{,}000\\) gallons?", 1200, 15, 3000),
]
for (s, fixed, rate, total) in CTX14:
    ans = (total - fixed) / rate
    F(P, 14, domain="ALG", skill=SK1, diff=1, desmos=False, decimals=True, stem=s, mc=pick(ans, [R(total) / rate, R(total + fixed) / rate, ans + 10]), answer=A(ans),
      verify=(lambda fixed=fixed, rate=rate, total=total: solve(Eq(fixed + rate * x, total), x)[0]),
      explain=rf"Write the equation \({D(fixed)}+{D(rate)}x={D(total)}\). Subtract \({D(fixed)}\): \({D(rate)}x={D(total - fixed)}\). Divide: \(x={D(ans)}\).")
