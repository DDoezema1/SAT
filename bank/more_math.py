"""More math questions, added for a second student who is just starting SAT practice.

The original bank was built for a student already scoring in the 700s, so it had few
Medium questions (8 in Algebra, 4 in Advanced Math, 10 in Problem-Solving and Data
Analysis, 4 in Geometry). A student without a score yet needs that tier for the Placement
Check and her first timed sets, so this file adds 16 Medium questions, plus Hard and Very
hard ones that deepen every domain for both students. Every answer is re-derived by code.
"""
from sympy import Rational as R, symbols, solve, Eq, sqrt, expand, simplify, floor, real_roots, Poly, pi
from .common import Q

x, y, t, k, c, b = symbols("x y t k c b")

T = "<table class='data'>"

# ====================================================================== Algebra
Q(id="MM-01", domain="ALG", skill="Linear equations in one variable", diff=1, desmos=False,
  stem=r"If \(3(x-4)+2x=23\), what is the value of \(x\)?",
  choices=[r"\(\dfrac{27}{5}\)", r"\(5\)", r"\(7\)", r"\(35\)"], vals=[R(27, 5), 5, 7, 35], answer="C",
  verify=lambda: solve(Eq(3 * (x - 4) + 2 * x, 23), x)[0],
  explain=r"Distribute: \(3x-12+2x=23\), so \(5x-12=23\), \(5x=35\), and \(x=7\). "
          r"Forgetting to distribute the 3 to the \(-4\) gives \(3x-4+2x=23\) and \(x=\frac{27}{5}\).")

Q(id="MM-02", domain="ALG", skill="Linear functions", diff=1, desmos=False,
  stem=r"For the linear function \(f\), \(f(2)=11\) and \(f(6)=31\). What is the value of \(f(0)\)?",
  choices=[r"\(-9\)", r"\(1\)", r"\(5\)", r"\(11\)"], vals=[-9, 1, 5, 11], answer="B",
  verify=lambda: (lambda m: 11 - 2 * m)(R(31 - 11, 6 - 2)),
  explain=r"The slope is \(\frac{31-11}{6-2}=5\). Going from \(x=2\) back to \(x=0\) lowers \(f\) by \(2\times5=10\), so \(f(0)=11-10=1\). "
          r"Choice 5 is the slope, not \(f(0)\).")

Q(id="MM-03", domain="ALG", skill="Linear equations in two variables", diff=1, desmos=False,
  stem=r"The graph of \(2x-5y=20\) in the \(xy\)-plane crosses the \(y\)-axis at the point \((0,b)\). What is the value of \(b\)?",
  choices=[r"\(-10\)", r"\(-4\)", r"\(4\)", r"\(10\)"], vals=[-10, -4, 4, 10], answer="B",
  verify=lambda: solve(Eq(2 * 0 - 5 * y, 20), y)[0],
  explain=r"On the \(y\)-axis, \(x=0\): \(-5y=20\), so \(y=-4\). The value 10 is the \(x\)-intercept (set \(y=0\)), a common mix-up.")

Q(id="MM-04", domain="ALG", skill="Systems of two linear equations in two variables", diff=1, desmos=True,
  stem=r"\[x+y=17\]\[3x-y=11\]What is the value of \(x\) in the solution \((x,y)\) to the given system of equations?",
  answer="7", verify=lambda: solve([Eq(x + y, 17), Eq(3 * x - y, 11)], [x, y])[x],
  explain=r"Add the equations to eliminate \(y\): \(4x=28\), so \(x=7\) (and \(y=10\)).",
  tip=r"Type both equations into Desmos and click the intersection: \((7,10)\).")

Q(id="MM-05", domain="ALG", skill="Linear inequalities in one or two variables", diff=2, desmos=False,
  stem=r"A delivery van can carry at most \(1{,}500\) pounds, including the driver. The driver weighs \(180\) pounds, and each package weighs \(42\) pounds. What is the greatest number of packages the van can carry on one trip?",
  answer="31", verify=lambda: floor(R(1500 - 180, 42)),
  explain=r"\(180+42p\le1{,}500\) gives \(42p\le1{,}320\), so \(p\le31.43\). The number of packages must be a whole number that satisfies the inequality, so the greatest is 31. "
          r"Check: 31 packages bring the total to \(1{,}482\) pounds, but 32 would make it \(1{,}524\), over the limit.")

Q(id="MM-06", domain="ALG", skill="Linear functions", diff=2, desmos=True,
  stem=T + r"<tr><th>\(x\)</th><td>\(-1\)</td><td>\(2\)</td><td>\(5\)</td></tr><tr><th>\(g(x)\)</th><td>\(7\)</td><td>\(-2\)</td><td>\(-11\)</td></tr></table>"
       r"The table shows three values of \(x\) and their corresponding values of \(g(x)\) for the linear function \(g\). Which equation defines \(g\)?",
  choices=[r"\(g(x)=-3x+4\)", r"\(g(x)=-3x+7\)", r"\(g(x)=3x+4\)", r"\(g(x)=-\frac{1}{3}x+4\)"],
  vals=["-3*x+4", "-3*x+7", "3*x+4", "-x/3+4"], answer="A",
  verify=lambda: (lambda m: m * x + (-2 - m * 2))(R(-2 - 7, 2 - (-1))),
  explain=r"The slope is \(\frac{-2-7}{2-(-1)}=\frac{-9}{3}=-3\). Using \((2,-2)\): \(-2=-3(2)+b\), so \(b=4\). Check \((5,-11)\): \(-15+4=-11\) ✓. "
          r"\(-3x+7\) uses the first \(g\)-value as the intercept, but that value is at \(x=-1\), not \(x=0\).",
  tip=r"Enter the table in Desmos and type <code>y_1 ~ m x_1 + b</code>: \(m=-3\), \(b=4\).")

Q(id="MM-07", domain="ALG", skill="Systems of two linear equations in two variables", diff=2, desmos=True,
  stem=r"A school sold \(410\) tickets to its spring play. Student tickets cost \(\$6\) each, adult tickets cost \(\$11\) each, and ticket sales totaled \(\$3{,}135\). How many adult tickets were sold?",
  answer="135", verify=lambda: solve([Eq(x + y, 410), Eq(6 * x + 11 * y, 3135)], [x, y])[y],
  explain=r"Let \(s\) and \(a\) be the numbers of student and adult tickets: \(s+a=410\) and \(6s+11a=3{,}135\). "
          r"Multiply the first equation by 6: \(6s+6a=2{,}460\). Subtract: \(5a=675\), so \(a=135\) (and \(s=275\)).",
  tip=r"Type <code>x+y=410</code> and <code>6x+11y=3135</code>; zoom out and click the intersection, \((275,135)\). The question asks for adults, the \(y\)-value.")

Q(id="MM-08", domain="ALG", skill="Systems of two linear equations in two variables", diff=3, desmos=False,
  stem=r"\[3x+ky=7\]\[12x-8y=5\]In the given system of equations, \(k\) is a constant. For what value of \(k\) does the system have no solution?",
  answer="-2",
  verify=lambda: (lambda kk: kk if R(7, 5) != R(3, 12) else None)(solve(Eq(R(3, 12), k / -8), k)[0]),
  explain=r"No solution means parallel lines: the \(x\)- and \(y\)-coefficients are proportional, but the constants are not. "
          r"The first equation's \(x\)-coefficient is \(\frac{3}{12}=\frac14\) of the second's, so \(k\) must be \(\frac14(-8)=-2\). "
          r"Then the left side of the first equation is \(\frac14\) of the second's, but \(7\ne\frac14(5)\), so the lines are parallel and distinct. ✓")

Q(id="MM-09", domain="ALG", skill="Linear inequalities in one or two variables", diff=3, desmos=True,
  stem=r"Notebooks cost \(\$3.00\) each and pens cost \(\$1.25\) each. Maya wants to buy at least \(20\) items in total and spend no more than \(\$40.00\). What is the greatest number of notebooks she can buy?",
  answer="8",
  verify=lambda: max(n for n in range(0, 40) for p in range(0, 60) if n + p >= 20 and 3 * n + R(5, 4) * p <= 40),
  explain=r"With \(n\) notebooks and \(p\) pens: \(n+p\ge20\) and \(3n+1.25p\le40\). To fit as many notebooks as possible, buy only as many pens as needed to reach 20 items: \(p=20-n\). "
          r"Then \(3n+1.25(20-n)\le40\), so \(1.75n\le15\) and \(n\le8.57\). The greatest whole number is 8 (8 notebooks and 12 pens cost \(\$39\)). "
          r"Nine notebooks and 11 pens would cost \(\$40.75\).",
  tip=r"Graph <code>x+y≥20</code> and <code>3x+1.25y≤40</code>. Click the corner where the boundary lines cross, \((8.57,11.43)\); the greatest whole \(x\) in the overlap is 8.")

# ====================================================================== Advanced Math
Q(id="MM-10", domain="ADV", skill="Equivalent expressions", diff=1, desmos=False,
  stem=r"Which expression is equivalent to \((2x+3)(x-4)\)?",
  choices=[r"\(2x^2-5x-12\)", r"\(2x^2-11x-12\)", r"\(2x^2+5x-12\)", r"\(2x^2-8x-12\)"],
  vals=["2*x**2-5*x-12", "2*x**2-11*x-12", "2*x**2+5*x-12", "2*x**2-8*x-12"], answer="A",
  verify=lambda: expand((2 * x + 3) * (x - 4)),
  explain=r"\((2x+3)(x-4)=2x^2-8x+3x-12=2x^2-5x-12\). \(2x^2-8x-12\) forgets the \(3\cdot x\) term.")

Q(id="MM-11", domain="ADV", skill="Nonlinear functions", diff=1, desmos=True,
  stem=r"The function \(f\) is defined by \(f(x)=x^2-6x+11\). What is the minimum value of \(f(x)\)?",
  answer="2", verify=lambda: (x ** 2 - 6 * x + 11).subs(x, solve((x ** 2 - 6 * x + 11).diff(x), x)[0]),
  explain=r"Complete the square: \(f(x)=(x-3)^2+2\). The square is never negative, so the minimum is 2, at \(x=3\). "
          r"(Or: the vertex is at \(x=-\frac{b}{2a}=3\), and \(f(3)=9-18+11=2\).) The answer is the \(y\)-value of the vertex, not the \(x\)-value.",
  tip=r"Graph <code>y=x^2-6x+11</code> and click the vertex: \((3,2)\). The minimum <i>value</i> is the \(y\)-coordinate, 2.")

def _mm12():
    roots = sorted(solve(Eq(x ** 2 - 2 * x - 24, 0), x))
    return "B" if roots == [-4, 6] else "?"

Q(id="MM-12", domain="ADV", skill="Nonlinear equations in one variable and systems of equations in two variables", diff=1, desmos=False,
  stem=r"What are the solutions to \(x^2-2x-24=0\)?",
  choices=[r"\(-6\) and \(4\)", r"\(-4\) and \(6\)", r"\(-3\) and \(8\)", r"\(-8\) and \(3\)"], answer="B", verify=_mm12,
  explain=r"Factor: \(x^2-2x-24=(x-6)(x+4)\), which is zero when \(x=6\) or \(x=-4\). The signs flip from the factors: \((x-6)\) gives \(+6\). "
          r"\(-6\) and \(4\) is the sign mistake.")

Q(id="MM-13", domain="ADV", skill="Nonlinear functions", diff=1, desmos=False,
  stem=r"A colony of \(2{,}400\) bacteria doubles in size every \(3\) hours. Which function \(P\) models the number of bacteria \(t\) hours from now?",
  choices=[r"\(P(t)=2{,}400(2)^{t/3}\)", r"\(P(t)=2{,}400(2)^{3t}\)", r"\(P(t)=2{,}400(3)^{t/2}\)", r"\(P(t)=2{,}400+2^{t/3}\)"],
  vals=["2400*2**(t/3)", "2400*2**(3*t)", "2400*3**(t/2)", "2400+2**(t/3)"], answer="A",
  verify=lambda: 2400 * 2 ** (t / 3),
  explain=r"The colony doubles once every 3 hours, so after \(t\) hours it has doubled \(\frac{t}{3}\) times: \(P(t)=2{,}400(2)^{t/3}\). Check: \(P(3)=4{,}800\) ✓. "
          r"\(2^{3t}\) would double three times every hour.")

Q(id="MM-14", domain="ADV", skill="Equivalent expressions", diff=1, desmos=False,
  stem=r"If \(\dfrac{x^5\cdot x^a}{x^2}=x^9\) for all positive values of \(x\), what is the value of \(a\)?",
  choices=[r"\(2\)", r"\(6\)", r"\(12\)", r"\(16\)"], vals=[2, 6, 12, 16], answer="B",
  verify=lambda: solve(Eq(5 + k - 2, 9), k)[0],
  explain=r"Multiplying adds exponents and dividing subtracts them: \(5+a-2=9\), so \(a=6\). "
          r"Adding the 2 instead of subtracting it (\(5+a+2=9\)) gives 2, the most common mistake.")

Q(id="MM-15", domain="ADV", skill="Nonlinear equations in one variable and systems of equations in two variables", diff=2, desmos=True,
  stem=r"\[y=x^2-4x+1\]\[y=2x-7\]The graphs of the given equations intersect at two points. What is the sum of the \(x\)-coordinates of the two points?",
  answer="6", verify=lambda: sum(solve(Eq(x ** 2 - 4 * x + 1, 2 * x - 7), x)),
  explain=r"Set the expressions equal: \(x^2-4x+1=2x-7\), so \(x^2-6x+8=0\), which factors as \((x-2)(x-4)=0\). The \(x\)-coordinates are 2 and 4, and their sum is 6. "
          r"(Shortcut: for \(x^2+bx+c=0\), the solutions add up to \(-b\).)",
  tip=r"Graph both equations and click the two intersections: \((2,-3)\) and \((4,1)\). Add the \(x\)-values.")

Q(id="MM-16", domain="ADV", skill="Nonlinear functions", diff=2, desmos=True,
  stem=r"The function \(h\) is defined by \(h(x)=-2(x-3)(x+7)\). What is the maximum value of \(h(x)\)?",
  answer="50", verify=lambda: (-2 * (x - 3) * (x + 7)).subs(x, R(3 + (-7), 2)),
  explain=r"The zeros are \(3\) and \(-7\), and the vertex of a parabola is halfway between its zeros: \(x=\frac{3+(-7)}{2}=-2\). "
          r"Then \(h(-2)=-2(-5)(5)=50\). The leading coefficient is negative, so the parabola opens down and 50 is the maximum.",
  tip=r"Graph <code>y=-2(x-3)(x+7)</code>, zoom out until the top shows, and click the vertex: \((-2,50)\).")

Q(id="MM-17", domain="ADV", skill="Equivalent expressions", diff=2, desmos=False,
  stem=r"Which expression is equivalent to \(\dfrac{x^2-9}{x^2+x-6}\) for \(x\ne-3\) and \(x\ne2\)?",
  choices=[r"\(\dfrac{x-3}{x-2}\)", r"\(\dfrac{x+3}{x-2}\)", r"\(\dfrac{x-3}{x+2}\)", r"\(\dfrac{3}{2}\)"],
  vals=["(x-3)/(x-2)", "(x+3)/(x-2)", "(x-3)/(x+2)", "3/2"], answer="A",
  verify=lambda: simplify((x ** 2 - 9) / (x ** 2 + x - 6)),
  explain=r"Factor both: \(\frac{(x-3)(x+3)}{(x+3)(x-2)}\). Cancel \((x+3)\) to get \(\frac{x-3}{x-2}\). "
          r"&ldquo;Canceling&rdquo; the \(x^2\) terms to get \(\frac{-9}{x-6}\) or \(\frac32\) is never allowed: only common <i>factors</i> cancel.")

Q(id="MM-18", domain="ADV", skill="Nonlinear functions", diff=2, desmos=True,
  stem=r"The function \(f\) is defined by \(f(x)=ab^x\), where \(a\) and \(b\) are positive constants. If \(f(1)=12\) and \(f(3)=108\), what is the value of \(f(4)\)?",
  answer="324",
  verify=lambda: (lambda bb: R(12) / bb * bb ** 4)([s for s in solve(Eq(b ** 2, R(108, 12)), b) if s > 0][0]),
  explain=r"Divide: \(\frac{f(3)}{f(1)}=\frac{ab^3}{ab}=b^2=9\), so \(b=3\). Then \(a\cdot3=12\) gives \(a=4\), and \(f(4)=4(3)^4=324\). "
          r"Each step of 1 in \(x\) multiplies \(f\) by 3, so you can also go \(108\times3=324\).",
  tip=r"Make a table with \((1,12)\) and \((3,108)\) and type <code>y_1 ~ a b^{x_1}</code>: \(a=4\), \(b=3\). Then <code>4*3^4</code>.")

def _mm19():
    sols = [bb for bb in solve(Eq((b - 2) ** 2 - 16, 0), b) if bb > 0]
    return sols[0]

Q(id="MM-19", domain="ADV", skill="Nonlinear equations in one variable and systems of equations in two variables", diff=3, desmos=True,
  stem=r"In the \(xy\)-plane, the graph of \(y=x^2+bx+4\), where \(b\) is a positive constant, intersects the graph of \(y=2x\) at exactly one point. What is the value of \(b\)?",
  answer="6", verify=_mm19,
  explain=r"Setting \(x^2+bx+4=2x\) gives \(x^2+(b-2)x+4=0\). Exactly one intersection means exactly one solution, so the discriminant is 0: \((b-2)^2-4(1)(4)=0\). "
          r"Then \(b-2=\pm4\), so \(b=6\) or \(b=-2\). Since \(b\) is positive, \(b=6\). (The parabola touches the line at \((-2,-4)\).)",
  tip=r"Type <code>y=x^2+bx+4</code>, add a slider for \(b\), and graph <code>y=2x</code>. Drag \(b\) until the parabola just touches the line: \(b=6\).")

def _mm20():
    f = x ** 3 - 6 * x ** 2 + 9 * x + c
    cands = set(solve(Eq(f.subs(x, 1), 0), c)) | set(solve(Eq(f.subs(x, 3), 0), c))
    good = [cc for cc in cands if cc < 0 and len(set(real_roots(Poly(f.subs(c, cc), x)))) == 2]
    return good[0] if len(good) == 1 else None

Q(id="MM-20", domain="ADV", skill="Nonlinear functions", diff=3, desmos=True,
  stem=r"The function \(f\) is defined by \(f(x)=x^3-6x^2+9x+c\), where \(c\) is a negative constant. The graph of \(y=f(x)\) in the \(xy\)-plane has exactly two \(x\)-intercepts. What is the value of \(c\)?",
  answer="-4", verify=_mm20,
  explain=r"A cubic has exactly two \(x\)-intercepts only when one of its turning points sits on the \(x\)-axis. Here \(x^3-6x^2+9x=x(x-3)^2\), whose turning points are at \(x=1\) (value 4) and \(x=3\) (value 0). "
          r"Adding \(c\) shifts the graph up or down. To put a turning point on the axis, either \(4+c=0\) or \(0+c=0\). Since \(c\) is negative, \(c=-4\). "
          r"Then \(f(x)=(x-1)^2(x-4)\), with intercepts at 1 and 4. ✓",
  tip=r"Type <code>y=x^3-6x^2+9x+c</code> with a slider for \(c\). Drag \(c\) below 0 until the local maximum touches the \(x\)-axis: \(c=-4\).")

# ====================================================================== Problem-Solving and Data Analysis
Q(id="MM-21", domain="PSD", skill="Ratios, rates, proportional relationships, and units", diff=1, desmos=False,
  stem=r"A recipe uses \(3\) cups of flour for every \(2\) cups of sugar. How many cups of flour are needed for \(7\) cups of sugar?",
  answer="21/2", verify=lambda: R(3, 2) * 7,
  explain=r"Flour is \(\frac32\) times sugar: \(\frac32\times7=\frac{21}{2}=10.5\) cups. Enter 21/2 or 10.5. "
          r"Using the ratio upside down gives \(\frac23\times7\approx4.67\), less flour than sugar, which contradicts the recipe.")

Q(id="MM-22", domain="PSD", skill="Percentages", diff=1, desmos=False,
  stem=r"After a \(15\%\) discount, a jacket costs \(\$68\). What was the price of the jacket, in dollars, before the discount?",
  choices=[r"\(76.00\)", r"\(78.20\)", r"\(80.00\)", r"\(83.00\)"], vals=[76, R(782, 10), 80, 83], answer="C",
  verify=lambda: solve(Eq(x * R(85, 100), 68), x)[0],
  explain=r"After a 15% discount, 85% of the price remains: \(0.85p=68\), so \(p=80\). "
          r"Adding 15% of 68 (to get 78.20) is the trap: the discount was 15% of the <i>original</i> price, not of 68.")

Q(id="MM-23", domain="PSD", skill="One-variable data: distributions and measures of center and spread", diff=1, desmos=False,
  stem=r"The mean of five numbers is \(18\). When a sixth number is added, the mean of the six numbers is \(20\). What is the sixth number?",
  choices=[r"\(20\)", r"\(22\)", r"\(30\)", r"\(38\)"], vals=[20, 22, 30, 38], answer="C",
  verify=lambda: 6 * 20 - 5 * 18,
  explain=r"Work with totals. Five numbers with mean 18 add up to 90. Six numbers with mean 20 add up to 120. The sixth number is \(120-90=30\).")

Q(id="MM-24", domain="PSD", skill="Probability and conditional probability", diff=2, desmos=False,
  stem=T + r"<tr><th></th><th>Online</th><th>In person</th><th>Total</th></tr>"
       r"<tr><th>10th grade</th><td>36</td><td>64</td><td>100</td></tr>"
       r"<tr><th>11th grade</th><td>54</td><td>46</td><td>100</td></tr>"
       r"<tr><th>Total</th><td>90</td><td>110</td><td>200</td></tr></table>"
       r"The table shows how 200 students answered a survey about whether they prefer online or in-person tutoring. If one of the students who prefer online tutoring is chosen at random, what is the probability that the student is in 11th grade?",
  choices=[r"\(\dfrac{27}{100}\)", r"\(\dfrac{9}{20}\)", r"\(\dfrac{27}{50}\)", r"\(\dfrac{3}{5}\)"],
  vals=[R(27, 100), R(9, 20), R(27, 50), R(3, 5)], answer="D",
  verify=lambda: R(54, 36 + 54),
  explain=r"&ldquo;One of the students who prefer online&rdquo; means the group is the 90 online students. Of those, 54 are in 11th grade: \(\frac{54}{90}=\frac35\). "
          r"\(\frac{54}{200}=\frac{27}{100}\) uses all 200 students, and \(\frac{54}{100}\) uses all 11th graders: both use the wrong group.")

def _mm25():
    p, moe = 56, R(49, 10)
    lo, hi = p - moe, p + moe
    return "B" if (lo, hi) == (R(511, 10), R(609, 10)) else "?"

Q(id="MM-25", domain="PSD", skill="Inference from sample statistics and margin of error", diff=2, desmos=False,
  stem=r"In a random sample of \(400\) registered voters in a city, \(56\%\) said they support a proposed park. The margin of error for this estimate is \(4.9\) percentage points. Which of the following is the most plausible range for the percent of all registered voters in the city who support the park?",
  choices=[r"\(53.55\%\) to \(58.45\%\)", r"\(51.1\%\) to \(60.9\%\)", r"\(56\%\) to \(60.9\%\)", r"\(46.2\%\) to \(65.8\%\)"],
  answer="B", verify=_mm25,
  explain=r"A margin of error extends the same distance on both sides of the sample result: \(56\pm4.9\), from 51.1% to 60.9%. "
          r"Splitting the margin in half (53.55 to 58.45) or adding it on only one side are the common mistakes.")

Q(id="MM-26", domain="PSD", skill="Percentages", diff=2, desmos=False,
  stem=r"The price of a share of stock increased by \(20\%\) on Monday and then decreased by \(20\%\) on Tuesday. The price at the end of Tuesday was \(p\%\) less than the price at the start of Monday. What is the value of \(p\)?",
  answer="4", verify=lambda: (1 - R(120, 100) * R(80, 100)) * 100,
  explain=r"Start with 100. After a 20% increase: 120. A 20% decrease takes away 20% of 120, which is 24, leaving 96. That's 4% less than 100, so \(p=4\). "
          r"The two changes don't cancel because the second 20% is taken of a bigger number.")

Q(id="MM-27", domain="PSD", skill="Ratios, rates, proportional relationships, and units", diff=3, desmos=False,
  stem=r"A tank holds \(420\) cubic feet of water. A pump fills the empty tank at a constant rate of \(4.5\) gallons per minute. If \(1\) cubic foot is \(7.5\) gallons, how many hours does it take the pump to fill the tank?",
  answer="35/3", verify=lambda: R(420) * R(15, 2) / R(9, 2) / 60,
  explain=r"Volume in gallons: \(420\times7.5=3{,}150\). Time in minutes: \(\frac{3{,}150}{4.5}=700\). In hours: \(\frac{700}{60}=\frac{35}{3}\approx11.67\). "
          r"Enter 35/3, 11.66, or 11.67. Stopping at 700 (minutes) is the trap: the question asks for hours.")

Q(id="MM-28", domain="PSD", skill="One-variable data: distributions and measures of center and spread", diff=3, desmos=False,
  stem=r"The mean of a list of \(10\) numbers is \(24\). When the largest number is removed, the mean of the remaining numbers is \(21\). When the smallest number is then also removed, the mean of the remaining \(8\) numbers is \(22.5\). What is the range of the original list of \(10\) numbers?",
  answer="42", verify=lambda: (10 * 24 - 9 * 21) - (9 * 21 - 8 * R(45, 2)),
  explain=r"Use totals. The 10 numbers add up to 240 and the 9 without the largest add up to 189, so the largest is \(240-189=51\). "
          r"The 8 that remain add up to \(8\times22.5=180\), so the smallest is \(189-180=9\). The range is \(51-9=42\).")

# ====================================================================== Geometry and Trigonometry
Q(id="MM-29", domain="GEO", skill="Lines, angles, and triangles", diff=1, desmos=False,
  stem=r"The measures of the angles of a triangle are \((3x)^\circ\), \((4x+5)^\circ\), and \((2x+13)^\circ\). What is the value of \(x\)?",
  choices=[r"\(16\)", r"\(18\)", r"\(20\)", r"\(23\)"], vals=[16, 18, 20, 23], answer="B",
  verify=lambda: solve(Eq(3 * x + 4 * x + 5 + 2 * x + 13, 180), x)[0],
  explain=r"The angles add up to \(180^\circ\): \(9x+18=180\), so \(9x=162\) and \(x=18\). (The angles are \(54^\circ\), \(77^\circ\), and \(49^\circ\).)")

Q(id="MM-30", domain="GEO", skill="Right triangles and trigonometry", diff=1, desmos=False,
  stem=r"A right triangle has legs of length \(9\) and \(12\). What is the length of its hypotenuse?",
  choices=[r"\(3\sqrt{7}\)", r"\(15\)", r"\(21\)", r"\(108\)"], vals=[3 * sqrt(7), 15, 21, 108], answer="B",
  verify=lambda: sqrt(9 ** 2 + 12 ** 2),
  explain=r"\(c=\sqrt{9^2+12^2}=\sqrt{81+144}=\sqrt{225}=15\). (It's the 3-4-5 triangle scaled by 3.) \(3\sqrt7\) comes from subtracting the squares instead of adding them.")

Q(id="MM-31", domain="GEO", skill="Circles", diff=1, desmos=False,
  stem=r"A circle has a circumference of \(18\pi\) centimeters. The area of the circle is \(k\pi\) square centimeters. What is the value of \(k\)?",
  choices=[r"\(9\)", r"\(18\)", r"\(81\)", r"\(324\)"], vals=[9, 18, 81, 324], answer="C",
  verify=lambda: (R(18, 2)) ** 2,
  explain=r"Circumference \(2\pi r=18\pi\), so \(r=9\). Area \(\pi r^2=81\pi\), so \(k=81\). Using the diameter (18) in the area formula gives 324.")

Q(id="MM-32", domain="GEO", skill="Area and volume", diff=1, desmos=False,
  stem=r"A cube has a total surface area of \(150\) square centimeters. What is the volume of the cube, in cubic centimeters?",
  choices=[r"\(25\)", r"\(125\)", r"\(150\)", r"\(625\)"], vals=[25, 125, 150, 625], answer="B",
  verify=lambda: (sqrt(R(150, 6))) ** 3,
  explain=r"A cube has 6 square faces, so each face has area \(\frac{150}{6}=25\), and each edge is 5. The volume is \(5^3=125\). 25 is the area of one face, not the volume.")

def _mm33():
    sinA = R(8, 17)
    cosB = sinA                     # B = 90 - A, so cos B = sin A
    return cosB

Q(id="MM-33", domain="GEO", skill="Right triangles and trigonometry", diff=2, desmos=False,
  stem=r"In right triangle \(ABC\), angle \(C\) is a right angle and \(\sin A=\dfrac{8}{17}\). What is the value of \(\cos B\)?",
  choices=[r"\(\dfrac{8}{17}\)", r"\(\dfrac{15}{17}\)", r"\(\dfrac{8}{15}\)", r"\(\dfrac{17}{8}\)"],
  vals=[R(8, 17), R(15, 17), R(8, 15), R(17, 8)], answer="A", verify=_mm33,
  explain=r"Angles \(A\) and \(B\) add up to \(90^\circ\). The side opposite \(A\) is the side adjacent to \(B\), so \(\cos B=\sin A=\frac{8}{17}\). "
          r"\(\frac{15}{17}\) is \(\cos A\), what you get if you find the third side and then use the wrong angle.")

Q(id="MM-34", domain="GEO", skill="Circles", diff=2, desmos=True,
  stem=r"The equation of a circle in the \(xy\)-plane is \(x^2+y^2-10x+4y=7\). What is the radius of the circle?",
  answer="6", verify=lambda: sqrt(7 + 5 ** 2 + 2 ** 2),
  explain=r"Complete the square for each variable: \((x^2-10x+25)+(y^2+4y+4)=7+25+4\), so \((x-5)^2+(y+2)^2=36\). The radius is \(\sqrt{36}=6\). "
          r"Answering 36 (\(r^2\)) or forgetting to add 25 and 4 to the right side are the common mistakes.",
  tip=r"Type the equation exactly as given, then add the line <code>y=-2</code> through the middle of the circle and click where it crosses the circle: \((-1,-2)\) and \((11,-2)\). The diameter is 12, so the radius is 6.")

Q(id="MM-35", domain="GEO", skill="Lines, angles, and triangles", diff=2, desmos=False,
  stem=r"In triangle \(ABC\), point \(D\) is on side \(\overline{AB}\) and point \(E\) is on side \(\overline{AC}\), so that \(\overline{DE}\) is parallel to \(\overline{BC}\). If \(AD=6\), \(DB=9\), and \(DE=8\), what is the length of \(\overline{BC}\)?",
  choices=[r"\(12\)", r"\(16\)", r"\(20\)", r"\(24\)"], vals=[12, 16, 20, 24], answer="C",
  verify=lambda: R(8) * R(6 + 9, 6),
  explain=r"Because \(\overline{DE}\parallel\overline{BC}\), triangle \(ADE\) is similar to triangle \(ABC\). Compare <i>whole</i> sides: \(AB=6+9=15\), so the scale factor is \(\frac{15}{6}=2.5\), and \(BC=2.5\times8=20\). "
          r"Using \(DB\) instead of \(AB\) (\(\frac96\times8=12\)) is the trap.")

Q(id="MM-36", domain="GEO", skill="Circles", diff=3, desmos=False,
  stem=r"A sector of a circle has an area of \(24\pi\) square inches and an arc length of \(4\pi\) inches. What is the radius of the circle, in inches?",
  answer="12",
  verify=lambda: [rr for rr in solve(Eq(R(1, 2) * x * 4 * pi, 24 * pi), x) if rr > 0][0],
  explain=r"A sector is the same fraction of the circle for both its area and its arc: \(\frac{24\pi}{\pi r^2}=\frac{4\pi}{2\pi r}\). "
          r"Simplify: \(\frac{24}{r^2}=\frac{2}{r}\), so \(24=2r\) and \(r=12\). (Equivalently, sector area \(=\frac12\times r\times\text{arc length}\).) "
          r"Check: the full circle has area \(144\pi\) and circumference \(24\pi\), and \(\frac{24\pi}{144\pi}=\frac{4\pi}{24\pi}=\frac16\). ✓")

Q(id="MM-37", domain="GEO", skill="Area and volume", diff=3, desmos=False,
  stem=r"A right circular cylinder has a volume of \(600\pi\) cubic centimeters. If the cylinder's radius is increased by \(50\%\) and its height is decreased by \(20\%\), the volume of the new cylinder is \(k\pi\) cubic centimeters. What is the value of \(k\)?",
  answer="1080", verify=lambda: 600 * R(3, 2) ** 2 * R(4, 5),
  explain=r"Volume is \(\pi r^2h\). The radius is multiplied by 1.5, which multiplies \(r^2\) by \(1.5^2=2.25\); the height is multiplied by 0.8. "
          r"So the volume is multiplied by \(2.25\times0.8=1.8\): \(600\pi\times1.8=1{,}080\pi\), and \(k=1{,}080\). "
          r"Forgetting to square the 1.5 gives \(600\times1.5\times0.8=720\).")

Q(id="MM-38", domain="GEO", skill="Right triangles and trigonometry", diff=3, desmos=False,
  stem=r"In the equation \(\sin(x^\circ)=\cos\big((2x-30)^\circ\big)\), \(x\) is a constant and \(0\lt x\lt 90\). What is the value of \(x\)?",
  choices=[r"\(20\)", r"\(30\)", r"\(40\)", r"\(60\)"], vals=[20, 30, 40, 60], answer="C",
  verify=lambda: [s for s in solve(Eq(x + 2 * x - 30, 90), x) if 0 < s < 90 and 0 < 2 * s - 30 < 90][0],
  explain=r"\(\sin a=\cos b\) for acute angles exactly when \(a+b=90\) (complementary angles). So \(x+(2x-30)=90\), \(3x=120\), and \(x=40\). "
          r"Check: \(\sin40^\circ=\cos50^\circ\) ✓. Setting the angles equal (\(x=2x-30\), so \(x=30\)) is the trap.")
