"""Helpers for question families: one SAT pattern, several sets of numbers.

A family's generator writes the stem, choices, and explanation from its numbers and
computes the key with a direct formula. Each question's verify() re-derives the answer
independently (SymPy solve, brute force, or geometry objects) from the same raw numbers,
so a formula or formatting slip in the generator fails the build.
"""
import sympy as sp
from sympy import Rational as R

from .common import Q

x, y, k, t = sp.symbols("x y k t")


def T(v):
    """A number in TeX: 12{,}000, -7, \\frac{5}{7}, -\\frac{3}{2}."""
    v = sp.nsimplify(v)
    if v.is_Integer:
        n = int(v)
        return ("-" if n < 0 else "") + f"{abs(n):,}".replace(",", "{,}")
    if v.is_Rational:
        return ("-" if v.p < 0 else "") + rf"\frac{{{abs(v.p)}}}{{{v.q}}}"
    return sp.latex(v)


def D(v, places=None):
    """A terminating decimal in TeX (2.5, 0.75, 1{,}234.5)."""
    v = sp.nsimplify(v)
    if v.is_Integer:
        return T(v)
    f = float(v)
    s = f"{f:,.{places}f}" if places is not None else f"{f:,}"
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    return s.replace(",", "{,}")


def A(v):
    """Student-produced-response key: '7', '-3', '5/7'."""
    v = sp.nsimplify(v)
    return str(v.p) if v.q == 1 else f"{v.p}/{v.q}"


def coef(a, var="x", first=False):
    """The term a*var with SAT formatting: x, -x, 3x, -\\frac{1}{2}x."""
    a = sp.nsimplify(a)
    if a == 0:
        return ""
    body = var if abs(a) == 1 else f"{T(abs(a))}{var}"
    if first:
        return ("-" if a < 0 else "") + body
    return ("-" if a < 0 else "+") + body


def const(b, first=False):
    b = sp.nsimplify(b)
    if b == 0:
        return "0" if first else ""
    if first:
        return T(b)
    return ("-" if b < 0 else "+") + T(abs(b))


def lin(a, b, var="x"):
    """ax+b written the way the SAT writes it."""
    if a == 0:
        return const(b, first=True)
    return coef(a, var, first=True) + const(b)


def quad(a, b, c, var="x"):
    """ax^2+bx+c."""
    out = coef(a, var + "^2", first=True)
    out += coef(b, var) if out else coef(b, var, first=True)
    out += const(c) if out else const(c, first=True)
    return out


def money(v):
    """\\$2{,}400 or \\$28.50 (cents kept when not whole)."""
    v = sp.nsimplify(v)
    return r"\$" + (T(v) if v.is_Integer else f"{float(v):,.2f}".replace(",", "{,}"))


_counters = {}


def F(prefix, fam, **kw):
    """Register one family member with id like FA-011 (family 01, member 1)."""
    n = _counters[(prefix, fam)] = _counters.get((prefix, fam), 0) + 1
    kw["id"] = f"{prefix}-{fam:02d}{n}"
    Q(**kw)


def letter_of(choices_ok):
    """verify() helper for MC without vals: the one letter whose check is True."""
    hits = [L for L, ok in zip("ABCD", choices_ok) if ok]
    return hits[0] if len(hits) == 1 else f"ambiguous:{hits}"
