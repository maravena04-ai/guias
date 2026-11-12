"""amp_util.py · Utilidades de formato para los generadores de algebra_ampliacion.py."""
import math
import os
import sys
from fractions import Fraction as Q

import sympy as sp

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from alg import P, R  # noqa: E402,F401
from mp import num  # noqa: E402

X, Y = sp.symbols("x y")
SYM = {ch: sp.Symbol(ch) for ch in "abckmnpqrstuvwxyz"}


def ro(t):
    return f"\\ro{{{t}}}"


def rom(t):
    """Respuesta en modo matemático: $\\ro{t}$."""
    return f"$\\ro{{{t}}}$"


def nz(rng, lo, hi, excl=(0,)):
    while True:
        v = rng.randint(lo, hi)
        if v not in excl:
            return v


def DEC(v, k=2):
    """Número real -> texto con coma decimal y punto de miles ({,} y {.}), sin ceros sobrantes."""
    v = round(float(v), k)
    if abs(v - round(v)) < 1e-9:
        return num(int(round(v)))
    neg = v < 0
    s = f"{abs(v):.{k}f}".rstrip("0")
    ent, fra = s.split(".")
    out = num(int(ent)) + "{,}" + fra
    return ("-" if neg else "") + out


def PES(v):
    """Pesos chilenos: \\$1.200."""
    return "\\$" + num(int(round(v)))


def J(*partes):
    """Une términos LaTeX: agrega + delante de los que no empiezan con signo."""
    out = ""
    for i, p_ in enumerate(partes):
        p_ = str(p_)
        if not p_ or p_ == "0":
            continue
        if out and not p_.startswith("-"):
            out += "+"
        out += p_
    return out or "0"


def EQ(izq, der):
    return f"{P(izq)}={P(der)}"


def INTV(rel, v):
    """Conjunto solución de x rel v como intervalo."""
    V = R(v)
    return {"<": f"\\left]-\\infty,\\,{V}\\right[", "\\le": f"\\left]-\\infty,\\,{V}\\right]",
            ">": f"\\left]{V},\\,+\\infty\\right[", "\\ge": f"\\left[{V},\\,+\\infty\\right["}[rel]


INV_REL = {"<": ">", ">": "<", "\\le": "\\ge", "\\ge": "\\le"}


def par(a_, b_):
    return f"({R(a_)},{R(b_)})"


def pt(a_, b_):
    """Par ordenado con \\left( \\right) si hay fracciones."""
    s = f"{R(a_)},{R(b_)}"
    return f"\\left({s}\\right)" if "frac" in s else f"({s})"


def mcd(a_, b_):
    return math.gcd(a_, b_)


def frac_lin(m, n):
    """mx+n en LaTeX (m y n racionales)."""
    return P(sp.Rational(m) * X + sp.Rational(n))
