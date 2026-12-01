"""Helpers for question families: one SAT pattern, several sets of numbers.

A family's generator writes the stem, choices, and explanation from its numbers and
computes the key with a direct formula. Each question's verify() re-derives the answer
independently (SymPy solve, brute force, or geometry objects) from the same raw numbers,
so a formula or formatting slip in the generator fails the build.
"""
import re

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


def N(v, fmt=None):
    """A number to write after a minus sign or times sign: parenthesized only if negative."""
    t = (fmt or T)(v)
    return f"({t})" if sp.nsimplify(v) < 0 else t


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


def _strip_entry_notes(h):
    """Remove grid-in instructions ("Enter 3/2 or 1.5.") from an explanation."""
    h = re.sub(r"\s*\(enter [^)]*\)", "", h)
    return re.sub(r"\s*Enter .*?\.(?=\s|$|\))", "", h)


def F(prefix, fam, **kw):
    """Register one family member with id like FA-011 (family 01, member 1).

    mc=[d1, d2, d3] turns a numeric question into multiple choice: the key plus three
    distractors, each the result of a specific mistake, listed in increasing order (as
    the SAT lists numeric choices). The build still checks that exactly one choice
    equals the independently computed answer.
    """
    mc = kw.pop("mc", None)
    decimals = kw.pop("decimals", False)   # a context given in decimals gets decimal choices
    fractions = kw.pop("fractions", False)  # probabilities read best as fractions, all four alike
    if mc is not None:
        key = sp.nsimplify(sp.Rational(kw["answer"]))
        vals = [key] + [sp.nsimplify(v) for v in mc]
        if len(set(vals)) != 4:
            raise ValueError(f"{prefix}-{fam}: choices are not distinct: {vals}")
        order = sorted(range(4), key=lambda i: float(vals[i]))
        vals = [vals[i] for i in order]
        def fmt(v):
            # Data questions show terminating values as decimals (78.5, not 157/2), as the SAT does.
            if not fractions and (decimals or kw.get("domain") == "PSD") and not v.is_Integer and 10**4 % v.q == 0:
                return D(v)
            return T(v)
        kw["choices"] = [rf"\({fmt(v)}\)" for v in vals]
        kw["vals"] = vals
        kw["answer"] = "ABCD"[order.index(0)]
        kw["explain"] = _strip_entry_notes(kw["explain"])
    n = _counters[(prefix, fam)] = _counters.get((prefix, fam), 0) + 1
    kw["id"] = f"{prefix}-{fam:02d}{n}"
    Q(**kw)


def pick(key, cands):
    """Three distractors: the first candidates (likely mistakes) that differ from the key and
    from each other, with simple fallbacks if a candidate happens to coincide."""
    key = sp.nsimplify(key)
    out = []
    for c in list(cands) + [key + 1, key - 1, -key, 2 * key, key + 2]:
        c = sp.nsimplify(c)
        if c != key and c not in out:
            out.append(c)
        if len(out) == 3:
            return out
    raise ValueError(f"no distractors for {key}")


def letter_of(choices_ok):
    """verify() helper for MC without vals: the one letter whose check is True."""
    hits = [L for L, ok in zip("ABCD", choices_ok) if ok]
    return hits[0] if len(hits) == 1 else f"ambiguous:{hits}"
