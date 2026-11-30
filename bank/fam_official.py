"""Question families modeled on College Board's Question Bank, for the skills the official
bank uses more often than this app did: Linear functions (28% of Algebra officially),
Linear equations in two variables, Equivalent expressions, and Two-variable data. The
formats follow official questions: a table of values for a linear function, "the given
equation," a linear model rounded to the nearest whole number, partial fractions, and
choosing a model type from a description. Every answer is re-derived independently.
"""
import sympy as sp
from sympy import Rational as R, Eq, solve, Line, Point

from .famkit import F, T, A, D, N, lin, quad, pick, letter_of, x, y as y_

SKLF = "Linear functions"
SKLE = "Linear equations in two variables"
SKEE = "Equivalent expressions"
SK2V = "Two-variable data: models and scatterplots"
TBL = "<table class='data'>"


def table(xs, ys, xl=r"\(x\)", yl=r"\(f(x)\)"):
    return (TBL + f"<tr><th>{xl}</th><th>{yl}</th></tr>" +
            "".join(rf"<tr><td>\({T(a)}\)</td><td>\({T(b)}\)</td></tr>" for a, b in zip(xs, ys)) + "</table>")


# ---------------------------------------------------------------- Linear functions: table of values -> a + b or f(k)
for (a, b, xs, ask, diff) in [(R(5, 2), -7, [-2, 4, 10], "a+b", 2), (-3, 22, [1, 5, 9], "f(k)", 2), (R(-4, 3), 9, [-6, 3, 12], "a+b", 2), (7, -31, [3, 6, 11], "f(k)", 2)]:
    ys = [a * v + b for v in xs]
    if ask == "a+b":
        ans, q = a + b, r"Function \(f\) is defined by \(f(x)=ax+b\), where \(a\) and \(b\) are constants. What is the value of \(a+b\)?"
    else:
        ans, q = a * 20 + b, r"What is the value of \(f(20)\)?"
    F("FA", 15, domain="ALG", skill=SKLF, diff=diff, desmos=True,
      stem=r"For the linear function \(f\), the table shows three values of \(x\) and their corresponding values of \(f(x)\)." + table(xs, ys) + q,
      answer=A(ans),
      verify=(lambda xs=xs, ys=ys, ask=ask: (lambda ln: (lambda m, c: m + c if ask == "a+b" else m * 20 + c)(ln.slope, ln.intersection(Line(Point(0, 0), Point(0, 1)))[0].y))(Line(Point(xs[0], ys[0]), Point(xs[2], ys[2])))),
      explain=rf"Write \(f(x)=ax+b\). The slope is \(a=\frac{{{T(ys[1])}-{N(ys[0])}}}{{{xs[1]}-{N(xs[0])}}}={T(a)}\). Substitute a point: \({T(ys[0])}={T(a)}({xs[0]})+b\), so \(b={T(b)}\). "
              + (rf"Then \(a+b={T(a)}+{N(b)}={T(ans)}\)." if ask == "a+b" else rf"Then \(f(20)={T(a)}(20)+{N(b)}={T(ans)}\).")
              + r" Check the third row to make sure the equation fits every point.",
      tip=(r"Enter the table in Desmos and type <code>y_1 ~ a x_1 + b</code>; Desmos reports \(a\) and \(b\)"
           + (r" (a fraction such as \(-\frac43\) appears as a decimal, \(-1.33333\))" if sp.nsimplify(a).q != 1 else "")
           + (r". Then type <code>a+b</code>." if ask == "a+b" else r". Then type <code>20a+b</code>.")))

# ---------------------------------------------------------------- Linear functions: linear model between two years, rounded
for (thing, unit, y1, v1, y2, v2, y3, diff) in [("the population of a city", "thousand", 1995, 64, 2015, 231, 2020, 2),
                                                  ("the number of members of a hiking club", "", 2004, 312, 2016, 579, 2021, 2),
                                                  ("the average price of a used car in a certain region", "hundred dollars", 2010, 118, 2018, 163, 2023, 2)]:
    val = v1 + R(v2 - v1, y2 - y1) * (y3 - y1)
    ans = int(sp.floor(val + R(1, 2)))
    u = f" {unit}" if unit else ""
    F("FA", 16, domain="ALG", skill=SKLF, diff=diff, desmos=True,
      stem=rf"A linear model estimates {thing} from \({y1}\) to \({y3}\). The model estimates the value was \({T(v1)}\){u} in \({y1}\), \({T(v2)}\){u} in \({y2}\), and \(x\){u} in \({y3}\). To the nearest whole number, what is the value of \(x\)?",
      answer=str(ans),
      verify=(lambda y1=y1, v1=v1, y2=y2, v2=v2, y3=y3: sp.floor(Line(Point(y1, v1), Point(y2, v2)).intersection(Line(Point(y3, 0), Point(y3, 1)))[0].y + R(1, 2))),
      explain=rf"The model changes by \(\frac{{{v2}-{v1}}}{{{y2}-{y1}}}={D(R(v2 - v1, y2 - y1), 4)}\) per year. From \({y1}\) to \({y3}\) is \({y3 - y1}\) years, so \(x={v1}+{y3 - y1}\times{D(R(v2 - v1, y2 - y1), 4)}\approx{D(val, 2)}\), "
              rf"which rounds to \({ans}\). Using the change from \({y2}\) instead of \({y1}\) works too: \({v2}+{y3 - y2}\times{D(R(v2 - v1, y2 - y1), 4)}\).",
      tip=r"Make a table with the two years and values, fit <code>y_1 ~ m x_1 + b</code>, then evaluate <code>m*" + str(y3) + r"+b</code>.")

# ---------------------------------------------------------------- Linear functions: combining function values
for (a1, b1, a2, b2, c1, c2, at) in [(1, 5, 4, 0, 6, -1, 3), (3, -4, -2, 5, 2, 3, 4), (R(1, 2), 8, 4, -3, 6, -1, 6)]:
    f = a1 * x + b1; g = a2 * x + b2
    val = c1 * f.subs(x, at) + c2 * g.subs(x, at)
    combo = (f"{c1}f({at})" if c1 != 1 else f"f({at})") + ("-" if c2 < 0 else "+") + (f"{abs(c2)}g({at})" if abs(c2) != 1 else f"g({at})")
    F("FA", 17, domain="ALG", skill=SKLF, diff=1, desmos=False,
      stem=rf"If \(f(x)={lin(a1, b1)}\) and \(g(x)={lin(a2, b2)}\), what is the value of \({combo}\)?",
      mc=pick(val, [c1 * f.subs(x, at) - c2 * g.subs(x, at), f.subs(x, at) + g.subs(x, at), c1 * f.subs(x, at)]), answer=A(val),
      verify=(lambda f=f, g=g, c1=c1, c2=c2, at=at: c1 * f.subs(x, at) + c2 * g.subs(x, at)),
      explain=rf"\(f({at})={T(f.subs(x, at))}\) and \(g({at})={T(g.subs(x, at))}\), so \({combo}={c1}({T(f.subs(x, at))}){'-' if c2 < 0 else '+'}{abs(c2)}({T(g.subs(x, at))})={T(val)}\).")

# ---------------------------------------------------------------- Linear functions: equation from two points
for (p1, p2) in [((0, -3), (6, 21)), ((5, 17), (8, 26)), ((-3, 11), (5, -5))]:
    m = R(p2[1] - p1[1], p2[0] - p1[0]); c = p1[1] - m * p1[0]
    opts = [(m, c), (m, -c), (1 / m, c), (-m, c + 2 * m * p1[0])]
    vals = [f"{a}*x+{b}" for a, b in opts]
    F("FA", 18, domain="ALG", skill=SKLF, diff=1, desmos=True,
      stem=rf"In the \(xy\)-plane, the graph of the linear function \(f\) contains the points \(({p1[0]},{p1[1]})\) and \(({p2[0]},{p2[1]})\). Which equation defines \(f\)?",
      choices=[rf"\(f(x)={lin(a, b)}\)" for a, b in opts], vals=vals, answer="A",
      verify=(lambda p1=p1, p2=p2: (lambda ln: ln.slope * x + ln.intersection(Line(Point(0, 0), Point(0, 1)))[0].y)(Line(Point(*p1), Point(*p2)))),
      explain=rf"The slope is \(\frac{{{p2[1]}-{N(p1[1])}}}{{{p2[0]}-{N(p1[0])}}}={T(m)}\), and substituting \(({p1[0]},{p1[1]})\) gives \(b={T(c)}\): \(f(x)={lin(m, c)}\). Check: \(f({p2[0]})={T(m * p2[0] + c)}\) ✓.",
      tip=r"Plot the two points and each choice; only the right line passes through both.")

# ---------------------------------------------------------------- Linear functions: translated table
for (xs, ys, shift, diff) in [([-2, 1, 4], [11, 5, -1], -5, 3), ([0, 3, 6], [-8, -2, 4], 7, 3)]:
    m = R(ys[1] - ys[0], xs[1] - xs[0]); c = ys[0] - m * xs[0]
    xi = solve(Eq(m * x + c + shift, 0), x)[0]
    F("FA", 19, domain="ALG", skill=SKLF, diff=diff, desmos=True,
      stem=r"For line \(h\), the table shows three values of \(x\) and their corresponding values of \(y\)." + table(xs, ys, yl=r"\(y\)") +
           rf"Line \(k\) is the result of translating line \(h\) {'down' if shift < 0 else 'up'} \({abs(shift)}\) units in the \(xy\)-plane. What is the \(x\)-coordinate of the \(x\)-intercept of line \(k\)?",
      answer=A(xi),
      verify=(lambda xs=xs, ys=ys, shift=shift: solve(Eq(Line(Point(xs[0], ys[0]), Point(xs[2], ys[2])).slope * (x - xs[0]) + ys[0] + shift, 0), x)[0]),
      explain=rf"Line \(h\) has slope \({T(m)}\) and \(y\)-intercept \({T(c)}\): \(y={lin(m, c)}\). Translating {'down' if shift < 0 else 'up'} \({abs(shift)}\) gives line \(k\): \(y={lin(m, c + shift)}\). "
              rf"Set \(y=0\): \(x={T(xi)}\). Finding line \(h\)'s \(x\)-intercept instead is the trap.",
      tip=r"Enter the table, fit <code>y_1 ~ m x_1 + b</code>, then graph <code>y=mx+b" + ("-" if shift < 0 else "+") + str(abs(shift)) + r"</code> and click its \(x\)-intercept.")

# ---------------------------------------------------------------- Linear equations in two variables
F("FA", 20, domain="ALG", skill=SKLE, diff=1, desmos=False,
  stem=r"A line in the \(xy\)-plane has a slope of \(6\) and passes through the point \((0,-11)\). The equation \(y=px+r\) defines the line, where \(p\) and \(r\) are constants. What is the value of \(p+r\)?",
  answer="-5", verify=lambda: (lambda ln: ln.slope + ln.intersection(Line(Point(0, 0), Point(0, 1)))[0].y)(Line(Point(0, -11), slope=6)),
  explain=r"The slope is \(p=6\), and the line passes through \((0,-11)\), which is its \(y\)-intercept, so \(r=-11\). Then \(p+r=-5\).")
F("FA", 20, domain="ALG", skill=SKLE, diff=2, desmos=True,
  stem=r"In the \(xy\)-plane, line \(p\) has a slope of \(-\dfrac{4}{3}\) and an \(x\)-intercept of \((-9,0)\). What is the \(y\)-coordinate of the \(y\)-intercept of line \(p\)?",
  answer="-12", verify=lambda: Line(Point(-9, 0), slope=R(-4, 3)).intersection(Line(Point(0, 0), Point(0, 1)))[0].y,
  explain=r"From \((-9,0)\) to \(x=0\) is 9 units to the right, and the slope says \(y\) falls \(\frac43\) for each unit: \(0-\frac43(9)=-12\).",
  tip=r"Graph <code>y=-4/3(x+9)</code> and click the \(y\)-intercept.")
F("FA", 20, domain="ALG", skill=SKLE, diff=1, desmos=False,
  stem=r"A volunteer signed up for \(34\) hours of service at a food bank. The equation \(3x+5y=34\) represents this situation, where \(x\) is the number of weekday shifts and \(y\) is the number of weekend shifts the volunteer signed up for. How many more hours long is each weekend shift than each weekday shift?",
  answer="2", verify=lambda: (lambda e: e.coeff(y_) - e.coeff(x))(3 * x + 5 * y_),
  explain=r"In \(3x+5y=34\), each weekday shift contributes 3 hours and each weekend shift 5 hours (the coefficients). So each weekend shift is \(5-3=2\) hours longer. Solving for \(x\) or \(y\) isn't needed.")
F("FA", 20, domain="ALG", skill=SKLE, diff=2, desmos=False,
  stem=r"\[24x+60y=300\]The given equation relates the volume of sand \(x\), in cubic feet, and the volume of gravel \(y\), in cubic feet, in a mixture that weighs \(300\) pounds. If the mixture contains \(2\) cubic feet of gravel, how many cubic feet of sand does it contain?",
  answer="15/2", verify=lambda: solve(Eq(24 * x + 60 * 2, 300), x)[0],
  explain=r"Substitute \(y=2\): \(24x+120=300\), so \(24x=180\) and \(x=7.5\) cubic feet.")
F("FA", 20, domain="ALG", skill=SKLE, diff=3, desmos=True,
  stem=r"\[3x+8y=2\]\[ax+by=2\]In the given pair of equations, \(a\) and \(b\) are constants. The graph of this pair of equations in the \(xy\)-plane is a pair of perpendicular lines. Which of the following pairs of equations also represents a pair of perpendicular lines?",
  choices=[r"\(6x+8y=2\) and \(ax+2by=2\)", r"\(6x+8y=2\) and \(ax-2by=2\)", r"\(3x+8y=2\) and \(2ax+by=2\)", r"\(3x-8y=2\) and \(ax+by=2\)"],
  answer="A",
  verify=lambda: (lambda a_, b_: letter_of([sp.simplify(m1 * m2) == -1 for m1, m2 in [
      (R(-6, 8), -a_ / (2 * b_)), (R(-6, 8), -a_ / (-2 * b_)), (R(-3, 8), -2 * a_ / b_), (R(3, 8), -a_ / b_)]]))(R(8), R(-3)),
  explain=r"Perpendicular slopes multiply to \(-1\). The given lines have slopes \(-\frac38\) and \(-\frac ab\), so \(\left(-\frac38\right)\left(-\frac ab\right)=-1\), which means \(\frac ab=-\frac83\). "
          r"For \(6x+8y=2\) and \(ax+2by=2\), the slopes are \(-\frac34\) and \(-\frac{a}{2b}=-\frac12\left(-\frac83\right)=\frac43\), and \(\left(-\frac34\right)\left(\frac43\right)=-1\). ✓ "
          r"In the other choices the product of the slopes is \(1\), \(-2\), or \(1\), so those lines aren't perpendicular.",
  tip=r"Pick numbers that work for the original pair, such as \(a=8\) and \(b=-3\) (so \(\frac ab=-\frac83\)), then graph each choice and see which pair meets at a right angle.")
F("FA", 20, domain="ALG", skill=SKLE, diff=2, desmos=False,
  stem=r"\[2x+2y=58\]A rectangular garden has a length of \(x\) meters and a width of \(y\) meters. The given equation represents this situation. Which of the following is the best interpretation of \(58\) in this context?",
  choices=["The perimeter, in meters, of the garden", "The length, in meters, of the garden", "The area, in square meters, of the garden", "The combined length, in meters, of one length and one width"],
  answer="A", verify=None, reasoning=True,
  explain=r"\(2x+2y\) is \(x+x+y+y\), the sum of all four side lengths, so \(58\) is the perimeter of the garden in meters. One length plus one width would be half of that, \(29\).")

# ---------------------------------------------------------------- Equivalent expressions
for (a, b, c, d, diff) in [(7, -2, -5, 9, 1), (-2, 9, 7, -14, 2)]:
    bb = a - c; k = b - d
    F("FD", 10, domain="ADV", skill=SKEE, diff=diff, desmos=False,
      stem=rf"\[({lin(a, b, 'x^3')})-({lin(c, d, 'x^3')})\]The given expression is equivalent to \(bx^3{'+' if k >= 0 else '-'}{abs(k)}\), where \(b\) is a constant. What is the value of \(b\)?",
      answer=A(bb), verify=(lambda a=a, b=b, c=c, d=d: sp.expand((a * x**3 + b) - (c * x**3 + d)).coeff(x, 3)),
      explain=rf"Distribute the minus sign to both terms in the second group: \({lin(a, b, 'x^3')}{lin(-c, -d, 'x^3') if -c < 0 else '+' + lin(-c, -d, 'x^3')}={lin(bb, k, 'x^3')}\). So \(b={T(bb)}\). Forgetting to distribute the minus sign to \({T(c)}x^3\) gives \({T(a + c)}\), the trap.")
for (p, q, r_, diff) in [(2, 30, 112, 3), (3, 39, 108, 3)]:
    roots = sorted(-v for v in solve(p * x**2 + q * x + r_, x))
    F("FD", 10, domain="ADV", skill=SKEE, diff=diff, desmos=True,
      stem=rf"One of the factors of \({p}x^3+{q}x^2+{r_}x\) is \(x+b\), where \(b\) is a positive constant. What is the smallest possible value of \(b\)?",
      answer=A(roots[0]), verify=(lambda p=p, q=q, r_=r_: min(-v for v in solve(p * x**3 + q * x**2 + r_ * x, x) if -v > 0)),
      explain=rf"Factor out the GCF: \({p}x(x^2+{q // p}x+{r_ // p})\), and the quadratic factors as \((x+{roots[0]})(x+{roots[1]})\). "
              rf"The factors of the form \(x+b\) with \(b>0\) are \(x+{roots[0]}\) and \(x+{roots[1]}\), so the smallest \(b\) is \({roots[0]}\). (The factor \(x\) has \(b=0\), which isn't positive.)",
      tip=rf"Graph <code>y={p}x^3+{q}x^2+{r_}x</code>; its zeros are \(0\), \({-roots[0]}\), and \({-roots[1]}\), so the factors are \(x\), \(x+{roots[0]}\), and \(x+{roots[1]}\).")
for (p_, w_, s_, diff) in [(4, 19, 37, 3), (3, -1, 12, 3)]:
    # (p+w)x + p*s over x(x+s)
    num = (p_ + w_) * x + p_ * s_
    F("FD", 10, domain="ADV", skill=SKEE, diff=diff, desmos=False,
      stem=rf"The expression \(\dfrac{{{sp.latex(num)}}}{{x(x+{s_})}}\) is equivalent to \(\dfrac{{p}}{{x}}+\dfrac{{w}}{{x+{s_}}}\), where \(p\) and \(w\) are constants and \(x\gt 0\). What is the value of \(p\)?",
      answer=A(p_), verify=(lambda num=num, s_=s_: sp.limit(num / (x + s_), x, 0)),
      explain=rf"Combine the right side over the common denominator: \(\frac{{p(x+{s_})+wx}}{{x(x+{s_})}}=\frac{{(p+w)x+{s_}p}}{{x(x+{s_})}}\). "
              rf"Matching constant terms, \({s_}p={p_ * s_}\), so \(p={p_}\). (Matching \(x\)-terms then gives \(w={w_}\).)")

# ---------------------------------------------------------------- Two-variable data
for (xs, ys, a, b, diff) in [([2, 5, 9, 14], [31, 40, 58, 71], 5, 14, 2), ([1, 4, 8, 13], [120, 99, 62, 30], 4, 13, 2)]:
    rate = R(ys[xs.index(b)] - ys[xs.index(a)], b - a)
    F("FP", 13, domain="PSD", skill=SK2V, diff=diff, desmos=False,
      stem=r"The table shows four data points that lie on the graph of a function in the \(xy\)-plane." + table(xs, ys, yl=r"\(y\)") +
           rf"What is the average rate of change of \(y\) with respect to \(x\) from \(x={a}\) to \(x={b}\)?",
      answer=A(rate), verify=(lambda xs=xs, ys=ys, a=a, b=b: R(ys[xs.index(b)] - ys[xs.index(a)], b - a)),
      explain=rf"Average rate of change is the change in \(y\) divided by the change in \(x\): \(\frac{{{ys[xs.index(b)]}-{ys[xs.index(a)]}}}{{{b}-{a}}}={T(rate)}\){'' if rate.q == 1 else rf', about \({D(rate, 3)}\)'}. Only the two endpoints matter.")
F("FP", 13, domain="PSD", skill=SK2V, diff=3, desmos=False,
  stem=r"For \(x\gt 0\), the function \(f\) is defined as follows: \(f(x)\) equals \(85\%\) of \(x\). Which of the following could describe this function?",
  choices=["Increasing linear", "Decreasing linear", "Increasing exponential", "Decreasing exponential"], answer="A",
  verify=lambda: letter_of([R(85, 100) > 0, R(85, 100) < 0, False, False]),
  explain=r"\(f(x)=0.85x\) is a constant multiple of \(x\), so it's linear, and since \(0.85\) is positive, \(f(x)\) gets larger as \(x\) does: increasing. "
          r"&ldquo;85% of&rdquo; tempts you toward &ldquo;decreasing&rdquo; (each output is less than its input) or exponential, but nothing is raised to a power of \(x\).")
F("FP", 13, domain="PSD", skill=SK2V, diff=2, desmos=False,
  stem=r"A scatterplot shows the relationship between the number of hours \(x\) that a group of students studied and their scores \(y\) on a test. The line of best fit is \(y=4.2x+61\). Based on the line of best fit, what is the predicted score for a student who studied \(7.5\) hours?",
  mc=[R("72.2"), R("65.2"), R("98")], answer="92.5", verify=lambda: R("4.2") * R("7.5") + 61,
  explain=r"Substitute \(x=7.5\): \(y=4.2(7.5)+61=31.5+61=92.5\).")
F("FP", 13, domain="PSD", skill=SK2V, diff=3, desmos=True,
  stem=r"The table shows the value \(y\), in dollars, of a collectible card \(x\) years after it was first sold." + table([0, 2, 4, 6], [40, 52, 68, 88], yl=r"\(y\)") +
       r"Which type of model best fits these data?",
  choices=["Increasing exponential", "Increasing linear", "Decreasing exponential", "Decreasing linear"], answer="A",
  verify=lambda: letter_of([abs(R(52, 40) - R(68, 52)) < R(1, 20) and abs(R(68, 52) - R(88, 68)) < R(1, 20) and (52 - 40) != (68 - 52), False, False, False]),
  explain=r"The value grows by \(12\), then \(16\), then \(20\) every two years, so the change isn't constant (not linear). But the ratio is nearly constant: \(\frac{52}{40}=1.3\), \(\frac{68}{52}\approx1.31\), \(\frac{88}{68}\approx1.29\). "
          r"Growth by about the same <i>percent</i> each period means an increasing exponential model.",
  tip=r"Enter the table and compare <code>y_1 ~ m x_1 + b</code> with <code>y_1 ~ a b^{x_1}</code>; the exponential fit has the higher \(R^2\).")
