"""Geometry and Trigonometry question families (ids FG-xxx). See famkit.py."""
import sympy as sp
from sympy import Rational as R, Eq, solve, sqrt, pi, Point, Circle, Line, Triangle, Polygon

from .famkit import F, T, A, D, letter_of, pick, x, y

P = "FG"
SKA = "Area and volume"
SKL = "Lines, angles, and triangles"
SKT = "Right triangles and trigonometry"
SKC = "Circles"


def circle_from(expr):
    """Center and radius of the circle expr = 0 (expr has x^2 + y^2 with equal coefficients)."""
    p = sp.Poly(sp.expand(expr), x, y)
    a = p.coeff_monomial(x**2)
    e = sp.expand(expr / a)
    h = -e.coeff(x, 1) / 2
    k = -e.coeff(y, 1) / 2
    c = e.subs({x: 0, y: 0})
    return h, k, sqrt(h**2 + k**2 - c)


# ---------------------------------------------------------------- 1. circle equations
CIRC1 = [
    (r"x^2+y^2+6x-8y=11", x**2 + y**2 + 6 * x - 8 * y - 11, "radius", 2),
    (r"x^2+y^2-14x+2y+34=0", x**2 + y**2 - 14 * x + 2 * y + 34, "radius", 2),
    (r"2x^2+2y^2-8x+12y=6", 2 * x**2 + 2 * y**2 - 8 * x + 12 * y - 6, "center_sum", 3),
    (r"x^2+10x+y^2-4y=-20", x**2 + 10 * x + y**2 - 4 * y + 20, "area", 3),
]
for (eq, expr, ask, diff) in CIRC1:
    h, kk, r = circle_from(expr)
    q = {"radius": "What is the radius of the circle?",
         "center_sum": r"The center of the circle is \((h,k)\). What is the value of \(h+k\)?",
         "area": r"The area of the circle is \(m\pi\). What is the value of \(m\)?"}[ask]
    ans = {"radius": r, "center_sum": h + kk, "area": r**2}[ask]
    F(P, 1, domain="GEO", skill=SKC, diff=diff, desmos=True,
      stem=rf"A circle in the \(xy\)-plane has the equation \({eq}\). {q}",
      mc=pick(ans, {"radius": [r**2, 2 * r, r / 2], "center_sum": [-(h + kk), h - kk, kk - h], "area": [r, r**4, 2 * r]}[ask]), answer=A(ans),
      verify=(lambda expr=expr, ask=ask: (lambda c: {"radius": c.radius, "center_sum": c.center.x + c.center.y, "area": c.radius**2}[ask])(
          (lambda pts: Circle(*[Point(*p) for p in pts]))([(xv, yv) for xv in range(-30, 31) for yv in
              [s for s in solve(expr.subs(x, xv), y) if s.is_real] if True][:3]))),
      explain=(rf"{'Divide every term by 2 first so the squared terms have coefficient 1. ' if diff == 3 and ask == 'center_sum' else ''}"
               rf"Complete the square in \(x\) and in \(y\): \((x{'+' if h < 0 else '-'}{T(abs(h))})^2+(y{'+' if kk < 0 else '-'}{T(abs(kk))})^2={T(r**2)}\). "
               rf"So the center is \(({T(h)},{T(kk)})\) and the radius is \(\sqrt{{{T(r**2)}}}={T(r)}\). "
               + {"radius": rf"Answering \({T(r**2)}\), the value of \(r^2\), instead of its square root is the trap. Remember to add the completed-square constants to both sides{' after moving the constant term to the right' if expr.subs({x: 0, y: 0}) > 0 else ''}.",
                  "center_sum": rf"So \(h+k={T(h)}+({T(kk)})={T(h + kk)}\). Watch the signs: \((x-2)^2\) means \(h=2\).",
                  "area": rf"The area is \(\pi r^2={T(r**2)}\pi\), so \(m={T(r**2)}\)."}[ask]),
      tip=rf"Type the equation exactly as given and read the circle off the grid: its leftmost and rightmost \(x\)-values give the diameter and the center's \(x\)-coordinate, and its top and bottom give the center's \(y\)-coordinate. To get exact points, add the horizontal line through the middle of the circle, <code>y={T(kk)}</code>, and click where it crosses the circle.")

# ---------------------------------------------------------------- 2. arcs and sectors in degrees
F(P, 2, domain="GEO", skill=SKC, diff=2, desmos=False,
  stem=r"A circle has a radius of \(9\) inches. An arc of the circle has a central angle of \(80^\circ\). The length of the arc is \(k\pi\) inches. What is the value of \(k\)?",
  mc=[8, 2, 18], answer="4", verify=lambda: (2 * pi * 9 * R(80, 360)) / pi,
  explain=r"An \(80^\circ\) arc is \(\frac{80}{360}=\frac29\) of the circle. The circumference is \(2\pi(9)=18\pi\), so the arc length is \(\frac29(18\pi)=4\pi\), and \(k=4\).")
F(P, 2, domain="GEO", skill=SKC, diff=2, desmos=False,
  stem=r"A sector of a circle with radius \(12\) centimeters has a central angle of \(150^\circ\). The area of the sector is \(k\pi\) square centimeters. What is the value of \(k\)?",
  mc=[120, 30, 144], answer="60", verify=lambda: (pi * 12**2 * R(150, 360)) / pi,
  explain=r"The sector is \(\frac{150}{360}=\frac{5}{12}\) of the circle, whose area is \(144\pi\). So the sector's area is \(\frac{5}{12}(144\pi)=60\pi\).")
F(P, 2, domain="GEO", skill=SKC, diff=3, desmos=False,
  stem=r"In a circle with radius \(10\), an arc has length \(5\pi\). What is the measure, in degrees, of the arc's central angle?",
  mc=[45, 180, 25], answer="90", verify=lambda: solve(Eq(2 * pi * 10 * x / 360, 5 * pi), x)[0],
  explain=r"The circumference is \(20\pi\), and \(\frac{5\pi}{20\pi}=\frac14\) of it. A quarter of the circle has a central angle of \(\frac14(360^\circ)=90^\circ\).")
F(P, 2, domain="GEO", skill=SKC, diff=3, desmos=False,
  stem=r"A sector of a circle with radius \(6\) has an area of \(15\pi\). What is the measure, in degrees, of the sector's central angle?",
  mc=[75, 300, 15], answer="150", verify=lambda: solve(Eq(pi * 36 * x / 360, 15 * pi), x)[0],
  explain=r"The whole circle has area \(36\pi\), and the sector is \(\frac{15\pi}{36\pi}=\frac{5}{12}\) of it. So the central angle is \(\frac{5}{12}(360^\circ)=150^\circ\).")

# ---------------------------------------------------------------- 3. similar triangles
F(P, 3, domain="GEO", skill=SKL, diff=2, desmos=False,
  stem=r"At the same time of day, a \(6\)-foot-tall person casts a shadow \(4\) feet long and a flagpole casts a shadow \(18\) feet long. Assuming the person and the flagpole stand vertically on level ground, what is the height of the flagpole, in feet?",
  mc=[12, 28, 24], answer="27", verify=lambda: solve(Eq(R(6, 4), x / 18), x)[0],
  explain=r"The sun's rays make similar right triangles, so height is proportional to shadow length: \(\frac{6}{4}=\frac{h}{18}\), and \(h=27\) feet.")
F(P, 3, domain="GEO", skill=SKL, diff=2, desmos=False,
  stem=r"Triangle \(ABC\) is similar to triangle \(DEF\), where \(A\), \(B\), and \(C\) correspond to \(D\), \(E\), and \(F\), respectively. The perimeter of triangle \(ABC\) is \(36\), \(AB=9\), and \(DE=12\). What is the perimeter of triangle \(DEF\)?",
  mc=[27, 45, 39], answer="48", verify=lambda: 36 * R(12, 9),
  explain=r"The scale factor from \(ABC\) to \(DEF\) is \(\frac{12}{9}=\frac43\). Perimeters scale by the same factor as sides: \(36\times\frac43=48\).")
F(P, 3, domain="GEO", skill=SKL, diff=3, desmos=False,
  stem=r"In triangle \(ABC\), point \(D\) lies on \(\overline{AB}\) and point \(E\) lies on \(\overline{AC}\) so that \(\overline{DE}\) is parallel to \(\overline{BC}\). If \(AD=4\), \(AB=10\), and \(AE=6\), what is the length of \(\overline{EC}\)?",
  mc=[15, 6, 4], answer="9", verify=lambda: solve(Eq(R(4, 10), 6 / x), x)[0] - 6,
  explain=r"Triangle \(ADE\) is similar to triangle \(ABC\), so \(\frac{AD}{AB}=\frac{AE}{AC}\): \(\frac{4}{10}=\frac{6}{AC}\), so \(AC=15\). The question asks for \(EC=AC-AE=15-6=9\). Stopping at \(AC=15\) is the trap.")
F(P, 3, domain="GEO", skill=SKL, diff=3, desmos=False,
  stem=r"Two similar triangles have areas of \(50\) square centimeters and \(72\) square centimeters. The shortest side of the smaller triangle is \(10\) centimeters long. How long, in centimeters, is the shortest side of the larger triangle?",
  mc=[R(72, 5), 10, R(36, 5)], answer="12", verify=lambda: 10 * sqrt(R(72, 50)),
  explain=r"Areas scale by the square of the length scale factor. The area ratio is \(\frac{72}{50}=\frac{36}{25}\), so the length ratio is \(\sqrt{\frac{36}{25}}=\frac65\). The side is \(10\times\frac65=12\). Using \(\frac{72}{50}\) directly gives \(14.4\), the trap.")

# ---------------------------------------------------------------- 4. special right triangles
F(P, 4, domain="GEO", skill=SKT, diff=2, desmos=False,
  stem=r"In a right triangle, one angle measures \(30^\circ\) and the hypotenuse has length \(14\). The length of the longer leg is \(k\sqrt{3}\). What is the value of \(k\)?",
  mc=[14, R(7, 2), 21], answer="7", verify=lambda: 14 * sp.cos(pi / 6) / sqrt(3),
  explain=r"In a \(30^\circ\)-\(60^\circ\)-\(90^\circ\) triangle, the sides are in the ratio \(1:\sqrt3:2\). The hypotenuse is \(14\), so the short leg is \(7\) and the longer leg is \(7\sqrt3\): \(k=7\).")
F(P, 4, domain="GEO", skill=SKT, diff=2, desmos=False,
  stem=r"The diagonal of a square has length \(10\sqrt{2}\). What is the area of the square?",
  mc=[200, 50, 10], answer="100", verify=lambda: (10 * sqrt(2) / sqrt(2))**2,
  explain=r"A diagonal splits the square into two \(45^\circ\)-\(45^\circ\)-\(90^\circ\) triangles, where the hypotenuse is \(\sqrt2\) times a leg. So the side is \(10\) and the area is \(100\).")
F(P, 4, domain="GEO", skill=SKT, diff=2, desmos=False,
  stem=r"An equilateral triangle has sides of length \(12\). Its height is \(k\sqrt{3}\). What is the value of \(k\)?",
  mc=[12, 3, 2], answer="6", verify=lambda: sqrt(12**2 - 6**2) / sqrt(3),
  explain=r"The height splits the triangle into two \(30^\circ\)-\(60^\circ\)-\(90^\circ\) triangles with hypotenuse \(12\) and short leg \(6\). The height is the longer leg: \(6\sqrt3\), so \(k=6\).")
F(P, 4, domain="GEO", skill=SKT, diff=1, desmos=False,
  stem=r"In a right triangle, the side opposite a \(30^\circ\) angle has length \(8\). What is the length of the hypotenuse?",
  mc=[4, 8, 12], answer="16", verify=lambda: 8 / sp.sin(pi / 6),
  explain=r"In a \(30^\circ\)-\(60^\circ\)-\(90^\circ\) triangle, the hypotenuse is twice the side opposite the \(30^\circ\) angle: \(16\). (Equivalently, \(\sin30^\circ=\frac{8}{c}=\frac12\).)")

# ---------------------------------------------------------------- 5. trigonometric ratios
F(P, 5, domain="GEO", skill=SKT, diff=2, desmos=False,
  stem=r"A right triangle has legs of lengths \(20\) and \(21\) and a hypotenuse of length \(29\). What is the sine of the angle opposite the side of length \(20\)?",
  choices=[r"\(\dfrac{20}{29}\)", r"\(\dfrac{21}{29}\)", r"\(\dfrac{20}{21}\)", r"\(\dfrac{29}{20}\)"], vals=[R(20, 29), R(21, 29), R(20, 21), R(29, 20)], answer="A",
  verify=lambda: R(20, 29) if 20**2 + 21**2 == 29**2 else None,
  explain=r"Sine is opposite over hypotenuse: \(\frac{20}{29}\). \(\frac{21}{29}\) is the cosine of that angle, and \(\frac{20}{21}\) is its tangent.")
F(P, 5, domain="GEO", skill=SKT, diff=2, desmos=False,
  stem=r"In right triangle \(ABC\), angle \(C\) is the right angle and \(\tan A=\dfrac{5}{12}\). What is the value of \(\sin A\)?",
  choices=[r"\(\dfrac{5}{13}\)", r"\(\dfrac{12}{13}\)", r"\(\dfrac{5}{12}\)", r"\(\dfrac{13}{5}\)"], vals=[R(5, 13), R(12, 13), R(5, 12), R(13, 5)], answer="A",
  verify=lambda: sp.sin(sp.atan(R(5, 12))),
  explain=r"\(\tan A=\frac{5}{12}\) means the opposite side is 5 and the adjacent side is 12 (or a multiple). The hypotenuse is \(\sqrt{5^2+12^2}=13\), so \(\sin A=\frac{5}{13}\).")
F(P, 5, domain="GEO", skill=SKT, diff=2, desmos=False,
  stem=r"In a right triangle, \(\cos B=0.6\) for one of the acute angles \(B\). What is the value of \(\sin B\)?",
  choices=[r"\(0.8\)", r"\(0.6\)", r"\(0.4\)", r"\(0.75\)"], vals=[R(4, 5), R(3, 5), R(2, 5), R(3, 4)], answer="A",
  verify=lambda: sqrt(1 - R(3, 5)**2),
  explain=r"\(0.6=\frac35\), so think of a 3-4-5 triangle with the side adjacent to \(B\) equal to 3 and the hypotenuse 5. The opposite side is 4, so \(\sin B=\frac45=0.8\). (Also, \(\sin^2B+\cos^2B=1\).) "
          r"\(0.4=1-0.6\) is the trap.")
F(P, 5, domain="GEO", skill=SKT, diff=2, desmos=False,
  stem=r"In a right triangle with a hypotenuse of length \(25\), the sine of acute angle \(x\) is \(\dfrac{7}{25}\). What is the length of the leg adjacent to angle \(x\)?",
  mc=[18, 32, 7], answer="24", verify=lambda: sqrt(25**2 - (25 * R(7, 25))**2),
  explain=r"\(\sin x=\frac{7}{25}\) with hypotenuse 25 means the opposite leg is 7. The adjacent leg is \(\sqrt{25^2-7^2}=\sqrt{576}=24\).")

# ---------------------------------------------------------------- 6. volume
F(P, 6, domain="GEO", skill=SKA, diff=1, desmos=False,
  stem=r"A solid is made of a right circular cylinder with a right circular cone on top. The cylinder and the cone each have radius \(3\). The cylinder's height is \(10\) and the cone's height is \(4\). The volume of the solid is \(k\pi\). What is the value of \(k\)?",
  mc=[126, 90, 138], answer="102", verify=lambda: (pi * 3**2 * 10 + R(1, 3) * pi * 3**2 * 4) / pi,
  explain=r"Cylinder: \(\pi(3^2)(10)=90\pi\). Cone: \(\frac13\pi(3^2)(4)=12\pi\). Total: \(102\pi\). Forgetting the \(\frac13\) for the cone gives \(126\pi\).")
F(P, 6, domain="GEO", skill=SKA, diff=1, desmos=False,
  stem=r"A sphere has a diameter of \(12\) centimeters. Its volume is \(k\pi\) cubic centimeters. What is the value of \(k\)?",
  mc=[2304, 216, 144], answer="288", verify=lambda: (R(4, 3) * pi * 6**3) / pi,
  explain=r"The radius is \(6\). The volume is \(\frac43\pi(6^3)=\frac43\pi(216)=288\pi\). Using the diameter in the formula is the trap.")
F(P, 6, domain="GEO", skill=SKA, diff=2, desmos=False,
  stem=r"A right circular cylinder has a volume of \(72\pi\) cubic inches and a radius of \(3\) inches. What is the height of the cylinder, in inches?",
  mc=[24, R(8, 3), 4], answer="8", verify=lambda: solve(Eq(pi * 9 * x, 72 * pi), x)[0],
  explain=r"\(V=\pi r^2h\): \(72\pi=\pi(9)h\), so \(h=8\).")
F(P, 6, domain="GEO", skill=SKA, diff=1, desmos=False,
  stem=r"A right circular cone has a volume of \(96\pi\) cubic centimeters and a height of \(8\) centimeters. What is the radius of the base of the cone, in centimeters?",
  mc=[36, 12, 3], answer="6", verify=lambda: [v for v in solve(Eq(R(1, 3) * pi * x**2 * 8, 96 * pi), x) if v > 0][0],
  explain=r"\(V=\frac13\pi r^2h\): \(96\pi=\frac13\pi r^2(8)\), so \(r^2=\frac{96\times3}{8}=36\) and \(r=6\). \(36\) is \(r^2\) (forgetting the square root), and \(12\) comes from leaving out the \(\frac13\) and also forgetting the square root.")

# ---------------------------------------------------------------- 7. angles
F(P, 7, domain="GEO", skill=SKL, diff=1, desmos=False,
  stem=r"Two parallel lines are cut by a transversal. Two alternate interior angles formed by the lines measure \((5x+10)^\circ\) and \((3x+30)^\circ\). What is the value of \(x\)?",
  mc=[20, 30, 60], answer="10", verify=lambda: solve(Eq(5 * x + 10, 3 * x + 30), x)[0],
  explain=r"Alternate interior angles formed by parallel lines are equal: \(5x+10=3x+30\), so \(2x=20\) and \(x=10\). (Each angle measures \(60^\circ\).)")
F(P, 7, domain="GEO", skill=SKL, diff=2, desmos=False,
  stem=r"Two parallel lines are cut by a transversal. Two same-side interior angles formed by the lines measure \((2x+15)^\circ\) and \((4x-3)^\circ\). What is the value of \(x\)?",
  mc=[9, 18, 32], answer="28", verify=lambda: solve(Eq(2 * x + 15 + 4 * x - 3, 180), x)[0],
  explain=r"Same-side interior angles are supplementary: \((2x+15)+(4x-3)=180\), so \(6x+12=180\) and \(x=28\). Setting them equal (as for alternate angles) is the trap.")
F(P, 7, domain="GEO", skill=SKL, diff=2, desmos=False,
  stem=r"An exterior angle of a triangle measures \(120^\circ\). The two interior angles of the triangle that are not adjacent to it measure \((x+20)^\circ\) and \((2x+10)^\circ\). What is the value of \(x\)?",
  mc=[10, 40, 60], answer="30", verify=lambda: solve(Eq(x + 20 + 2 * x + 10, 120), x)[0],
  explain=r"An exterior angle equals the sum of the two remote interior angles: \((x+20)+(2x+10)=120\), so \(3x=90\) and \(x=30\).")
F(P, 7, domain="GEO", skill=SKL, diff=1, desmos=False,
  stem=r"In an isosceles triangle, the angle between the two equal sides measures \(40^\circ\). What is the measure, in degrees, of each of the other two angles?",
  mc=[140, 40, 50], answer="70", verify=lambda: solve(Eq(40 + 2 * x, 180), x)[0],
  explain=r"The two base angles are equal and the three angles add up to \(180^\circ\): \(40+2x=180\), so \(x=70\).")

# ---------------------------------------------------------------- 8. scaling area
F(P, 8, domain="GEO", skill=SKA, diff=3, desmos=False,
  stem=r"A triangle has an area of \(14\) square units. Each side length of the triangle is multiplied by \(3\) to form a new triangle. What is the area of the new triangle, in square units?",
  mc=[42, 252, 378], answer="126", verify=lambda: abs(Triangle(Point(0, 0), Point(7, 0), Point(0, 4)).scale(3, 3).area),   # a triangle with area 14, scaled by 3
  explain=r"When lengths are multiplied by 3, area is multiplied by \(3^2=9\): \(14\times9=126\). Multiplying the area by 3 is the trap.")
F(P, 8, domain="GEO", skill=SKA, diff=3, desmos=False,
  stem=r"The radius of a circle is increased by \(50\%\). By what percent does the area of the circle increase?",
  mc=[50, 225, 150], answer="125", verify=lambda: (R(3, 2)**2 - 1) * 100,
  explain=r"The new radius is \(1.5r\), so the new area is \(\pi(1.5r)^2=2.25\pi r^2\), which is \(225\%\) of the original area: an increase of \(125\%\). Answering 50 or 225 are the traps.")
F(P, 8, domain="GEO", skill=SKA, diff=3, desmos=False,
  stem=r"Each side of a square is decreased by \(20\%\). The area of the new square is \(p\%\) of the area of the original square. What is the value of \(p\)?",
  mc=[80, 36, 60], answer="64", verify=lambda: R(4, 5)**2 * 100,
  explain=r"The new side is \(0.8s\), so the new area is \((0.8s)^2=0.64s^2\), which is \(64\%\) of the original. Subtracting 20% from the area (80) is the trap.")

# ---------------------------------------------------------------- 9. distance and midpoint
F(P, 9, domain="GEO", skill=SKT, diff=2, desmos=False,
  stem=r"What is the distance between the points \((-3,5)\) and \((9,0)\) in the \(xy\)-plane?",
  mc=[17, 12, 169], answer="13", verify=lambda: Point(-3, 5).distance(Point(9, 0)),
  explain=r"The horizontal change is \(12\) and the vertical change is \(5\). By the Pythagorean theorem, the distance is \(\sqrt{12^2+5^2}=\sqrt{169}=13\).")
F(P, 9, domain="GEO", skill=SKT, diff=2, desmos=False,
  stem=r"What is the distance between the points \((2,-1)\) and \((10,14)\) in the \(xy\)-plane?",
  mc=[23, 289, 15], answer="17", verify=lambda: Point(2, -1).distance(Point(10, 14)),
  explain=r"The changes are \(8\) and \(15\), so the distance is \(\sqrt{8^2+15^2}=\sqrt{289}=17\).")
F(P, 9, domain="GEO", skill=SKL, diff=2, desmos=False,
  stem=r"The midpoint of the segment with endpoints \((-4,7)\) and \((10,-3)\) is \((a,b)\). What is the value of \(a+b\)?",
  mc=[10, 3, 7], answer="5", verify=lambda: (lambda m: m.x + m.y)(Point(-4, 7).midpoint(Point(10, -3))),
  explain=r"The midpoint averages the coordinates: \(a=\frac{-4+10}{2}=3\) and \(b=\frac{7+(-3)}{2}=2\), so \(a+b=5\).")

# ---------------------------------------------------------------- 10. angles and arcs in circles
F(P, 10, domain="GEO", skill=SKC, diff=2, desmos=False,
  stem=r"In a circle, an inscribed angle measures \(34^\circ\). What is the measure, in degrees, of the central angle that intercepts the same arc?",
  mc=[34, 17, 112], answer="68", verify=lambda: 2 * 34,
  explain=r"A central angle is twice any inscribed angle that intercepts the same arc: \(2\times34^\circ=68^\circ\).")
F(P, 10, domain="GEO", skill=SKC, diff=2, desmos=False,
  stem=r"In a circle, a central angle measures \(110^\circ\). What is the measure, in degrees, of an inscribed angle that intercepts the same arc?",
  mc=[110, 220, 70], answer="55", verify=lambda: R(110, 2),
  explain=r"An inscribed angle is half the central angle that intercepts the same arc: \(\frac{110^\circ}{2}=55^\circ\).")
F(P, 10, domain="GEO", skill=SKC, diff=2, desmos=False,
  stem=r"Triangle \(ABC\) is inscribed in a circle, and side \(\overline{AB}\) is a diameter of the circle. If angle \(A\) measures \(35^\circ\), what is the measure, in degrees, of angle \(B\)?",
  mc=[35, 90, 145], answer="55", verify=lambda: 180 - 90 - 35,
  explain=r"An angle inscribed in a semicircle is a right angle, so angle \(C=90^\circ\). Then \(B=180-90-35=55^\circ\).")
F(P, 10, domain="GEO", skill=SKC, diff=3, desmos=False,
  stem=r"In a circle with radius \(9\), an arc has a measure of \(100^\circ\). The length of the arc is \(k\pi\). What is the value of \(k\)?",
  mc=[10, R(5, 2), 25], answer="5", verify=lambda: (2 * pi * 9 * R(100, 360)) / pi,
  explain=r"The arc is \(\frac{100}{360}=\frac{5}{18}\) of the circumference \(18\pi\): \(\frac{5}{18}(18\pi)=5\pi\), so \(k=5\).")

# ---------------------------------------------------------------- 11. radians and special angles
F(P, 11, domain="GEO", skill=SKT, diff=1, desmos=False,
  stem=r"An angle measures \(\dfrac{5\pi}{6}\) radians. What is the measure of the angle in degrees?",
  answer="150", verify=lambda: R(5, 6) * 180,
  explain=r"\(\pi\) radians is \(180^\circ\), so multiply by \(\frac{180}{\pi}\): \(\frac{5\pi}{6}\times\frac{180}{\pi}=150^\circ\).")
F(P, 11, domain="GEO", skill=SKT, diff=1, desmos=False,
  stem=r"An angle measures \(135^\circ\). Its measure in radians is \(k\pi\). What is the value of \(k\)?",
  answer="3/4", verify=lambda: R(135, 180),
  explain=r"Multiply by \(\frac{\pi}{180}\): \(135\times\frac{\pi}{180}=\frac34\pi\), so \(k=\frac34\) (enter 3/4 or .75).")
F(P, 11, domain="GEO", skill=SKT, diff=2, desmos=False,
  stem=r"What is the value of \(\sin\left(\dfrac{\pi}{6}\right)+\cos\left(\dfrac{\pi}{3}\right)\)?",
  answer="1", verify=lambda: sp.sin(pi / 6) + sp.cos(pi / 3),
  explain=r"\(\frac{\pi}{6}\) is \(30^\circ\) and \(\frac{\pi}{3}\) is \(60^\circ\). \(\sin30^\circ=\frac12\) and \(\cos60^\circ=\frac12\), so the sum is 1. (A calculator in degree mode gives the wrong answer here; check the mode.)")

# ---------------------------------------------------------------- 12. polygons
F(P, 12, domain="GEO", skill=SKL, diff=2, desmos=False,
  stem=r"Each interior angle of a regular polygon measures \(156^\circ\). How many sides does the polygon have?",
  mc=[24, 12, 10], answer="15", verify=lambda: solve(Eq(180 * (x - 2) / x, 156), x)[0],
  explain=r"Each exterior angle is \(180^\circ-156^\circ=24^\circ\), and the exterior angles of any polygon add up to \(360^\circ\), so there are \(\frac{360}{24}=15\) sides.")
F(P, 12, domain="GEO", skill=SKL, diff=2, desmos=False,
  stem=r"What is the sum of the measures, in degrees, of the interior angles of an octagon?",
  mc=[1440, 1260, 900], answer="1080", verify=lambda: 180 * (8 - 2),
  explain=r"A polygon with \(n\) sides can be cut into \(n-2\) triangles, so the angle sum is \(180(n-2)\). For an octagon: \(180\times6=1{,}080^\circ\).")
F(P, 12, domain="GEO", skill=SKA, diff=3, desmos=False,
  stem=r"A regular hexagon has sides of length \(4\). Its area is \(k\sqrt{3}\). What is the value of \(k\)?",
  mc=[12, 48, 16], answer="24", verify=lambda: Polygon(*[Point(4 * sp.cos(pi * j / 3), 4 * sp.sin(pi * j / 3)) for j in range(6)]).area / sqrt(3),
  explain=r"A regular hexagon is six equilateral triangles with side 4. Each has area \(\frac{\sqrt3}{4}(4^2)=4\sqrt3\), so the hexagon's area is \(24\sqrt3\).")

# ---------------------------------------------------------------- 13. tangents
F(P, 13, domain="GEO", skill=SKC, diff=3, desmos=False,
  stem=r"Point \(P\) lies outside a circle with radius \(9\). A segment from \(P\) is tangent to the circle at point \(T\), and \(PT=12\). What is the distance from \(P\) to the center of the circle?",
  mc=[21, 225, 3], answer="15", verify=lambda: sqrt(9**2 + 12**2),
  explain=r"A radius drawn to a point of tangency is perpendicular to the tangent, so the radius (9), the tangent segment (12), and the segment from \(P\) to the center form a right triangle with the last one as hypotenuse: \(\sqrt{81+144}=15\).")
F(P, 13, domain="GEO", skill=SKC, diff=3, desmos=False,
  stem=r"Point \(P\) is \(26\) units from the center of a circle with radius \(10\). A line through \(P\) is tangent to the circle at point \(T\). What is the length of \(\overline{PT}\)?",
  mc=[16, 36, 28], answer="24", verify=lambda: sqrt(26**2 - 10**2),
  explain=r"The radius to \(T\) is perpendicular to the tangent, so \(PT^2+10^2=26^2\): \(PT=\sqrt{676-100}=\sqrt{576}=24\).")
F(P, 13, domain="GEO", skill=SKC, diff=3, desmos=True,
  stem=r"The circle \(x^2+y^2=25\) and a line that is tangent to it at the point \((3,4)\) are graphed in the \(xy\)-plane. What is the \(y\)-coordinate of the \(y\)-intercept of the tangent line?",
  mc=[R(7, 4), 4, R(-25, 4)], answer="25/4", verify=lambda: Circle(Point(0, 0), 5).tangent_lines(Point(3, 4))[0].intersection(Line(Point(0, 0), Point(0, 1)))[0].y,
  explain=r"The radius to \((3,4)\) has slope \(\frac43\). The tangent is perpendicular to it, so its slope is \(-\frac34\): \(y-4=-\frac34(x-3)\). At \(x=0\), \(y=4+\frac94=\frac{25}{4}\). Enter 25/4 or 6.25.",
  tip=r"Graph the circle and the line <code>y-4=m(x-3)</code> with a slider for \(m\); the line touches the circle at one point when \(m=-0.75\). Then read the \(y\)-intercept.")

# ---------------------------------------------------------------- 15. circles from a diameter
F(P, 15, domain="GEO", skill=SKC, diff=2, desmos=True,
  stem=r"In the \(xy\)-plane, the points \((1,2)\) and \((7,10)\) are the endpoints of a diameter of a circle. The area of the circle is \(k\pi\). What is the value of \(k\)?",
  mc=[100, 5, 50], answer="25", verify=lambda: (Point(1, 2).distance(Point(7, 10)) / 2)**2,
  explain=r"The diameter is \(\sqrt{6^2+8^2}=10\), so the radius is 5 and the area is \(25\pi\). Using the diameter as the radius (giving 100) is the trap.",
  tip=r"Plot the two points; the distance formula <code>distance((1,2),(7,10))</code> gives the diameter directly.")
F(P, 15, domain="GEO", skill=SKC, diff=2, desmos=True,
  stem=r"In the \(xy\)-plane, the points \((-3,4)\) and \((5,-2)\) are the endpoints of a diameter of a circle. The circumference of the circle is \(k\pi\). What is the value of \(k\)?",
  mc=[5, 20, 100], answer="10", verify=lambda: Point(-3, 4).distance(Point(5, -2)),
  explain=r"The diameter is \(\sqrt{8^2+6^2}=10\), and the circumference is \(\pi d=10\pi\).",
  tip=r"Type <code>distance((-3,4),(5,-2))</code> to get the diameter.")
F(P, 15, domain="GEO", skill=SKC, diff=3, desmos=True,
  stem=r"In the \(xy\)-plane, the points \((2,-1)\) and \((8,7)\) are the endpoints of a diameter of a circle. An equation of the circle is \((x-h)^2+(y-k)^2=r^2\). What is the value of \(h+k+r^2\)?",
  mc=[108, 13, 17], answer="33", verify=lambda: (lambda c: c.center.x + c.center.y + c.radius**2)(Circle(Point(2, -1).midpoint(Point(8, 7)), Point(2, -1).distance(Point(8, 7)) / 2)),
  explain=r"The center is the midpoint: \((5,3)\). The radius is half the diameter \(\sqrt{6^2+8^2}=10\), so \(r=5\) and \(r^2=25\). Then \(h+k+r^2=5+3+25=33\).",
  tip=r"Plot the points; the midpoint <code>((2+8)/2,(-1+7)/2)</code> is the center, and <code>distance</code> gives the diameter.")
