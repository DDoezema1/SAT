"""Mark the math questions whose topics the PSAT/NMSQT doesn't test (PSAT mode leaves them out).

College Board's Question Bank (December 2026) lists 1,955 PSAT/NMSQT/PSAT 10 math questions and
2,095 SAT questions; 1,533 of the PSAT questions are SAT questions too. The SAT questions with no
PSAT counterpart are all of Circles and a few dozen others that share a pattern: angles in
radians, the sine-cosine relationship between complementary angles, and rational exponents or
radicals. The rules below tag those topics here.
"""
import re

from .common import QUESTIONS

# The complementary-angle identity, sin(x) = cos(90 - x), in questions the patterns below miss.
_COMPLEMENT = {"GEO-07", "MM-33"}


def sat_only(q):
    text = q["stem"] + " " + " ".join(q.get("choices") or [])
    if q["skill"] == "Circles":
        return True
    if re.search(r"radian|\\sin\\left\(\\dfrac\{\\pi\}|\\cos\\left\(\\dfrac\{\\pi\}", text):
        return True
    if q["id"] in _COMPLEMENT:
        return True
    # rational exponents and radicals with an index (cube roots and beyond)
    return q["skill"] == "Equivalent expressions" and bool(re.search(r"\^\{?\\frac|\\sqrt\[", text))


for _q in QUESTIONS:
    if sat_only(_q):
        _q["satOnly"] = True
