"""Advanced Math question families (ids FD-xxx). See famkit.py for how families are verified."""
import sympy as sp
from sympy import Rational as R, Eq, solve, sqrt

from .famkit import F, T, A, D, lin, quad, coef, const, letter_of, pick, x, k

P = "FD"
SKE = "Equivalent expressions"
SKN = "Nonlinear equations in one variable and systems of equations in two variables"
SKF = "Nonlinear functions"
b_, c_ = sp.symbols("b c")


def vertex_val(f):
    xv = solve(sp.diff(f, x), x)[0]
    return xv, f.subs(x, xv)


# ---------------------------------------------------------------- 1. minimum / maximum from standard form
for (a, b, c) in [(2, -12, 23), (-3, 18, -7), (1, 7, 4), (4, -10, 1)]:
    f = a * x**2 + b * x + c
    xv, yv = vertex_val(f)
    word = "minimum" if a > 0 else "maximum"
    F(P, 1, domain="ADV", skill=SKF, diff=2, desmos=True,
      stem=rf"The function \(f\) is defined by \(f(x)={quad(a, b, c)}\). What is the {word} value of \(f(x)\)?",
      mc=pick(yv, [xv, c, -yv]), answer=A(yv),
      verify=(lambda f=f: (lambda xs: f.subs(x, xs[0]))(solve(sp.diff(f, x), x))),
      explain=rf"The vertex of \(y=ax^2+bx+c\) is at \(x=-\frac{{b}}{{2a}}=-\frac{{{b}}}{{2({a})}}={T(xv)}\). "
              rf"Then \(f({T(xv)})={T(yv)}\). Because \(a={a}\) is {'positive, the parabola opens up' if a > 0 else 'negative, the parabola opens down'}, so this is the {word}. "
              rf"The {word} <i>value</i> is the \(y\)-coordinate of the vertex, not the \(x\)-coordinate.",
      tip=rf"Graph <code>y={quad(a, b, c).replace('^2', '^2')}</code> and click the vertex; the {word} value is its \(y\)-coordinate.")

# ---------------------------------------------------------------- 2. exactly one solution (discriminant)
F(P, 2, domain="ADV", skill=SKN, diff=2, desmos=True,
  stem=r"In the equation \(x^2-6x+k=0\), \(k\) is a constant. For what value of \(k\) does the equation have exactly one real solution?",
  answer="9", verify=lambda: solve(Eq((-6)**2 - 4 * 1 * k, 0), k)[0],
  explain=r"A quadratic has exactly one real solution when its discriminant \(b^2-4ac\) is 0: \((-6)^2-4(1)(k)=0\), so \(36=4k\) and \(k=9\). (Then \(x^2-6x+9=(x-3)^2\), with the single solution \(x=3\).)",
  tip=r"Graph <code>y=x^2-6x+k</code> with a slider for \(k\). Exactly one solution means the vertex just touches the \(x\)-axis: \(k=9\).")
F(P, 2, domain="ADV", skill=SKN, diff=3, desmos=True,
  stem=r"In the \(xy\)-plane, the graphs of \(y=x^2+3x+7\) and \(y=-x+k\), where \(k\) is a constant, intersect at exactly one point. What is the value of \(k\)?",
  answer="3", verify=lambda: solve(sp.discriminant(sp.expand(x**2 + 3 * x + 7 - (-x + k)), x), k)[0],
  explain=r"Set the expressions equal: \(x^2+3x+7=-x+k\), so \(x^2+4x+(7-k)=0\). One intersection means one solution, so the discriminant is 0: \(4^2-4(1)(7-k)=0\). "
          r"Then \(16=28-4k\) and \(k=3\). (The line touches the parabola at \((-2,5)\).)",
  tip=r"Graph the parabola and <code>y=-x+k</code> with a slider for \(k\); drag until the line just touches the parabola: \(k=3\).")
F(P, 2, domain="ADV", skill=SKN, diff=3, desmos=True,
  stem=r"In the equation \(2x^2+bx+18=0\), \(b\) is a positive constant. If the equation has exactly one real solution, what is the value of \(b\)?",
  answer="12", verify=lambda: [v for v in solve(Eq(b_**2 - 4 * 2 * 18, 0), b_) if v > 0][0],
  explain=r"Exactly one real solution means \(b^2-4(2)(18)=0\), so \(b^2=144\) and \(b=\pm12\). Since \(b\) is positive, \(b=12\). "
          r"(Check: \(2x^2+12x+18=2(x+3)^2\).)",
  tip=r"Graph <code>y=2x^2+bx+18</code> with a slider for \(b\) and find the positive value where the vertex touches the \(x\)-axis.")
F(P, 2, domain="ADV", skill=SKN, diff=3, desmos=True,
  stem=r"In the \(xy\)-plane, the graph of \(y=3x^2-4x+c\), where \(c\) is a constant, intersects the line \(y=2x-1\) at exactly one point. What is the value of \(c\)?",
  answer="2", verify=lambda: solve(sp.discriminant(sp.expand(3 * x**2 - 4 * x + c_ - (2 * x - 1)), x), c_)[0],
  explain=r"Set the expressions equal: \(3x^2-4x+c=2x-1\), so \(3x^2-6x+(c+1)=0\). Exactly one solution: \((-6)^2-4(3)(c+1)=0\), so \(36=12(c+1)\), \(c+1=3\), and \(c=2\).",
  tip=r"Use a slider for \(c\) and drag until the parabola just touches the line: \(c=2\).")

# ---------------------------------------------------------------- 3. sums and products of solutions
F(P, 3, domain="ADV", skill=SKN, diff=2, desmos=False,
  stem=r"The equation \(3x^2-12x+c=0\), where \(c\) is a constant, has two real solutions. What is the sum of the two solutions?",
  answer="4", verify=lambda: sp.simplify(sum(solve(3 * x**2 - 12 * x + c_, x))),
  explain=r"For \(ax^2+bx+c=0\), the solutions add up to \(-\frac{b}{a}\): \(-\frac{-12}{3}=4\). The value of \(c\) changes the solutions but not their sum, which is why it isn't given.")
F(P, 3, domain="ADV", skill=SKN, diff=2, desmos=False,
  stem=r"What is the product of the solutions to \(2x^2+7x-15=0\)?",
  answer="-15/2", verify=lambda: sp.prod(solve(2 * x**2 + 7 * x - 15, x)),
  explain=r"Factor: \((2x-3)(x+5)=0\), so the solutions are \(\frac32\) and \(-5\), and their product is \(-\frac{15}{2}\). "
          r"(Shortcut: the product of the solutions of \(ax^2+bx+c=0\) is \(\frac{c}{a}\).) Enter \(-15/2\) or \(-7.5\).")
F(P, 3, domain="ADV", skill=SKN, diff=3, desmos=False,
  stem=r"If \(r\) and \(s\) are the two solutions to \(x^2-10x+7=0\), what is the value of \(r^2+s^2\)?",
  answer="86", verify=lambda: sp.simplify(sum(v**2 for v in solve(x**2 - 10 * x + 7, x))),
  explain=r"The solutions are messy (\(5\pm3\sqrt2\)), so use their sum and product: \(r+s=10\) and \(rs=7\). "
          r"Since \((r+s)^2=r^2+2rs+s^2\), \(r^2+s^2=(r+s)^2-2rs=100-14=86\).")

# ---------------------------------------------------------------- 4. exponential models: percent change per year
EXP4 = [
    ("The function \\(P(t)=3{,}200(1.21)^{t/2}\\) gives the population of a town \\(t\\) years after 2020. By what percent does the population increase each year?",
     R("1.21"), 2, [10, 21, R(21, 2), 42], "increase"),
    ("The value, in dollars, of a machine \\(t\\) years after it is bought is \\(V(t)=48{,}000(0.64)^{t/2}\\). By what percent does the value of the machine decrease each year?",
     R("0.64"), 2, [20, 36, 18, 32], "decrease"),
    ("The number of users of an app \\(t\\) months after launch is modeled by \\(N(t)=1{,}500(1.728)^{t/3}\\). By what percent does the number of users increase each month?",
     R("1.728"), 3, [20, 24, R("72.8"), 10], "increase"),
    ("The amount of a medication in a patient's bloodstream \\(t\\) hours after a dose is \\(M(t)=400(0.81)^{t/2}\\) milligrams. By what percent does the amount decrease each hour?",
     R("0.81"), 2, [19, 10, R(19, 2), 9], "decrease"),
]
for (s, base, per, opts, kind) in EXP4:
    true = abs((base ** R(1, per) - 1) * 100)
    F(P, 4, domain="ADV", skill=SKF, diff=3, desmos=False, stem=s,
      choices=[rf"\({D(o)}\%\)" for o in opts], vals=opts,
      answer="ABCD"[[i for i, o in enumerate(opts) if sp.nsimplify(o) == true][0]],
      verify=(lambda base=base, per=per: abs((sp.nsimplify(base) ** R(1, per) - 1) * 100)),
      explain=rf"Rewrite the base so the exponent is \(t\): \(({D(base)})^{{t/{per}}}=\left(({D(base)})^{{1/{per}}}\right)^t={D(base ** R(1, per))}^t\), because \({D(base ** R(1, per))}^{per}={D(base)}\). "
              rf"A growth factor of \({D(base ** R(1, per))}\) per unit of time means the quantity {'grows' if kind == 'increase' else 'shrinks'} by \({D(true)}\%\) each unit. "
              rf"The trap is reading the percent straight from \({D(base)}\), which is the change over {per} units of time, not one.")

# ---------------------------------------------------------------- 5. factor and remainder theorem
F(P, 5, domain="ADV", skill=SKE, diff=2, desmos=False,
  stem=r"The polynomial \(p(x)=2x^3-5x^2+kx-6\), where \(k\) is a constant, has \(x-2\) as a factor. What is the value of \(k\)?",
  answer="5", verify=lambda: solve(sp.rem(2 * x**3 - 5 * x**2 + k * x - 6, x - 2, x), k)[0],
  explain=r"If \(x-2\) is a factor, then \(p(2)=0\): \(2(8)-5(4)+2k-6=0\), so \(16-20+2k-6=0\), \(2k=10\), and \(k=5\).")
F(P, 5, domain="ADV", skill=SKE, diff=3, desmos=False,
  stem=r"The polynomial \(p(x)=x^3+kx^2-4x+12\), where \(k\) is a constant, is divisible by \(x+3\). What is the value of \(k\)?",
  answer="1/3", verify=lambda: solve(sp.rem(x**3 + k * x**2 - 4 * x + 12, x + 3, x), k)[0],
  explain=r"Divisible by \(x+3\) means \(p(-3)=0\) (the root is \(-3\), not 3): \(-27+9k+12+12=0\), so \(9k=3\) and \(k=\frac13\). Enter 1/3, .3333, or 0.333.")
F(P, 5, domain="ADV", skill=SKE, diff=2, desmos=False,
  stem=r"What is the remainder when \(p(x)=x^4-3x^2+5x-2\) is divided by \(x-2\)?",
  answer="12", verify=lambda: sp.rem(x**4 - 3 * x**2 + 5 * x - 2, x - 2, x),
  explain=r"By the remainder theorem, the remainder when \(p(x)\) is divided by \(x-2\) is \(p(2)=16-12+10-2=12\). No long division needed.")

# ---------------------------------------------------------------- 6. transformed functions
F(P, 6, domain="ADV", skill=SKF, diff=2, desmos=True,
  stem=r"The function \(f\) is defined by \(f(x)=(x-3)^2+1\). The function \(g\) is defined by \(g(x)=f(x+4)-6\). What is the minimum value of \(g(x)\)?",
  mc=[1, -6, -9], answer="-5", verify=lambda: (lambda g: g.subs(x, solve(sp.diff(g, x), x)[0]))(((x - 3)**2 + 1).subs(x, x + 4) - 6),
  explain=r"The minimum of \(f\) is 1. Replacing \(x\) with \(x+4\) only slides the graph left, which doesn't change the minimum; subtracting 6 lowers it by 6. So the minimum of \(g\) is \(1-6=-5\).",
  tip=r"Define <code>f(x)=(x-3)^2+1</code>, graph <code>g(x)=f(x+4)-6</code>, and click its vertex: \((-1,-5)\).")
F(P, 6, domain="ADV", skill=SKF, diff=3, desmos=True,
  stem=r"The function \(f\) is defined by \(f(x)=x^2-8x+10\). The graph of \(y=g(x)\) is the graph of \(y=f(x)\) shifted 5 units to the right and 2 units up. What is the \(x\)-coordinate of the vertex of the graph of \(y=g(x)\)?",
  mc=[-1, 4, 5], answer="9", verify=lambda: solve(sp.diff((x**2 - 8 * x + 10).subs(x, x - 5) + 2, x), x)[0],
  explain=r"The vertex of \(f\) is at \(x=-\frac{-8}{2}=4\). Shifting right 5 moves it to \(x=9\); shifting up doesn't change the \(x\)-coordinate. "
          r"(In function notation, \(g(x)=f(x-5)+2\): the minus sign means right.)",
  tip=r"Define <code>f(x)=x^2-8x+10</code>, graph <code>f(x-5)+2</code>, and click the vertex: \((9,-4)\).")
F(P, 6, domain="ADV", skill=SKF, diff=3, desmos=True,
  stem=r"The function \(f\) is defined by \(f(x)=-(x+2)^2+9\), and \(g(x)=3f(x)-4\). What is the maximum value of \(g(x)\)?",
  mc=[15, 27, 5], answer="23", verify=lambda: (lambda g: g.subs(x, solve(sp.diff(g, x), x)[0]))(3 * (-(x + 2)**2 + 9) - 4),
  explain=r"The maximum of \(f\) is 9, at \(x=-2\). Multiplying by 3 stretches it to 27, and subtracting 4 gives \(27-4=23\). "
          r"(Doing the operations in the other order, \(3(9-4)=15\), is the trap.)",
  tip=r"Define \(f\), graph <code>g(x)=3f(x)-4</code>, and click the top of the parabola: \((-2,23)\).")
F(P, 6, domain="ADV", skill=SKF, diff=3, desmos=True,
  stem=r"The function \(f\) is defined by \(f(x)=2x^2+4x-1\). For what value of the constant \(k\) does the graph of \(y=f(x)+k\) have exactly one \(x\)-intercept?",
  mc=[-3, 1, -1], answer="3", verify=lambda: solve(sp.discriminant(2 * x**2 + 4 * x - 1 + k, x), k)[0],
  explain=r"Exactly one \(x\)-intercept means the vertex sits on the \(x\)-axis. The vertex of \(f\) is at \(x=-\frac{4}{2(2)}=-1\), where \(f(-1)=2-4-1=-3\). "
          r"Adding \(k\) raises the graph by \(k\), so \(-3+k=0\) and \(k=3\).",
  tip=r"Graph <code>y=2x^2+4x-1+k</code> with a slider for \(k\) and drag until the vertex touches the \(x\)-axis.")

# ---------------------------------------------------------------- 7. equivalent expressions with exponents
EXP7 = [
    (r"\sqrt{x^3}\cdot\sqrt[3]{x}", ["x**(11/6)", "x**(1/2)", "x**(3/2)", "x**(4/5)"], [r"x^{\frac{11}{6}}", r"x^{\frac{1}{2}}", r"x^{\frac{3}{2}}", r"x^{\frac{4}{5}}"],
     sp.sqrt(x**3) * sp.root(x, 3), r"\(\sqrt{x^3}=x^{3/2}\) and \(\sqrt[3]{x}=x^{1/3}\). Multiplying adds exponents: \(\frac32+\frac13=\frac{9}{6}+\frac{2}{6}=\frac{11}{6}\)."),
    (r"(8x^6)^{\frac{2}{3}}", ["4*x**4", "16*x**4", "16*x**4/3", "4*x**9"], [r"4x^4", r"16x^4", r"\frac{16}{3}x^4", r"4x^9"],
     (8 * x**6)**R(2, 3), r"Raise each factor to the \(\frac23\) power: \(8^{2/3}=(\sqrt[3]{8})^2=4\) and \((x^6)^{2/3}=x^{4}\). So the result is \(4x^4\)."),
    (r"\dfrac{x^{-2}\left(x^5\right)^{\frac{1}{3}}}{x^{\frac{1}{3}}}", ["x**(-2/3)", "x**(2/3)", "x**(-1)", "x**(4/3)"], [r"\dfrac{1}{x^{\frac{2}{3}}}", r"x^{\frac{2}{3}}", r"\dfrac{1}{x}", r"x^{\frac{4}{3}}"],
     x**-2 * (x**5)**R(1, 3) / x**R(1, 3), r"\((x^5)^{1/3}=x^{5/3}\). Combine: \(-2+\frac53-\frac13=-2+\frac43=-\frac23\), so the expression is \(x^{-2/3}=\frac{1}{x^{2/3}}\)."),
]
for (expr_tex, vals, ch, sym, how) in EXP7:
    F(P, 7, domain="ADV", skill=SKE, diff=2, desmos=False,
      stem=rf"Which expression is equivalent to \({expr_tex}\), where \(x\gt 0\)?",
      choices=[rf"\({c}\)" for c in ch], vals=vals, answer="A",
      verify=(lambda sym=sym: sym),
      explain=how + r" Keep the rules straight: multiplying powers adds exponents, a power of a power multiplies them, and dividing subtracts them.")

# ---------------------------------------------------------------- 8. radical equations with an extraneous solution
RAD8 = [
    (r"\sqrt{x+7}=x-5", sp.sqrt(x + 7), x - 5, 2),
    (r"\sqrt{2x+15}=x", sp.sqrt(2 * x + 15), x, 2),
    (r"x-\sqrt{x+1}=5", sp.sqrt(x + 1), x - 5, 2),
    (r"\sqrt{3x+4}+2=x", sp.sqrt(3 * x + 4), x - 2, 3),
]
for (eq_tex, rad, rhs, diff) in RAD8:
    cands = solve(Eq(sp.expand(rad**2), sp.expand(rhs**2)), x)
    good = [v for v in cands if sp.simplify(rad.subs(x, v) - rhs.subs(x, v)) == 0]
    bad = [v for v in cands if v not in good]
    assert len(good) == 1 and len(bad) == 1, (eq_tex, cands)
    g, bd = good[0], bad[0]
    F(P, 8, domain="ADV", skill=SKN, diff=diff, desmos=True,
      stem=rf"Which of the following describes all solutions to the equation \({eq_tex}\)?",
      choices=[rf"\({T(g)}\) only", rf"\({T(bd)}\) only", rf"\({T(min(g, bd))}\) and \({T(max(g, bd))}\)", "There is no solution."], answer="A",
      verify=(lambda rad=rad, rhs=rhs, g=g: "A" if set(sp.solveset(Eq(rad, rhs), x, domain=sp.S.Reals)) == {g} else "?"),
      explain=rf"Isolate the square root (\({sp.latex(rad)}={sp.latex(rhs)}\)) and square both sides: \({sp.latex(sp.expand(rad**2))}={sp.latex(sp.expand(rhs**2))}\). "
              rf"This gives \(x={T(g)}\) or \(x={T(bd)}\). Check both in the original equation: \(x={T(bd)}\) makes the square root equal \({T(rad.subs(x, bd))}\) but the other side \({T(rhs.subs(x, bd))}\), so it's extraneous. "
              rf"The only solution is \({T(g)}\). Squaring can create false solutions, so always check.",
      tip=rf"Graph each side of the original equation as <code>y=</code> and click the single intersection. Desmos never shows the extraneous solution.")

# ---------------------------------------------------------------- 9. exponential equations with a common base
EXP9 = [
    (r"4^{x+1}=8^{x-2}", 2, 2 * (x + 1), 3 * (x - 2), 2, r"4=2^2", r"8=2^3"),
    (r"9^{2x}=27^{x+3}", 3, 2 * 2 * x, 3 * (x + 3), 2, r"9=3^2", r"27=3^3"),
    (r"\left(\frac{1}{2}\right)^{x-4}=16^{x}", 2, -(x - 4), 4 * x, 3, r"\frac12=2^{-1}", r"16=2^4"),
    (r"25^{x}\cdot5^{x+1}=125^{4}", 5, 2 * x + x + 1, 12, 2, r"25=5^2", r"125=5^3"),
]
LHS9 = [4**(x + 1) - 8**(x - 2), 9**(2 * x) - 27**(x + 3), R(1, 2)**(x - 4) - 16**x, 25**x * 5**(x + 1) - 125**4]
for (eq_tex, base, e1, e2, diff, r1, r2), expr in zip(EXP9, LHS9):
    sol = solve(Eq(e1, e2), x)[0]
    F(P, 9, domain="ADV", skill=SKN, diff=diff, desmos=False,
      stem=rf"What value of \(x\) satisfies \({eq_tex}\)?",
      answer=A(sol),
      verify=(lambda expr=expr: [v for v in sp.solveset(expr, x, domain=sp.S.Reals)][0]),
      explain=rf"Write both sides as powers of \({base}\) (\({r1}\), \({r2}\)): the exponents must then be equal, so \({sp.latex(sp.expand(e1))}={sp.latex(sp.expand(e2))}\) and \(x={T(sol)}\).")
