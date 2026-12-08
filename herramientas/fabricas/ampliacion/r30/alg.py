"""alg.py · Escritura de polinomios para las plantillas de álgebra de r30."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from fractions import Fraction as F

from util import num


def q(x):
    x = F(x)
    if x.denominator == 1:
        return num(x.numerator)
    return f"{'-' if x < 0 else ''}\\dfrac{{{abs(x.numerator)}}}{{{x.denominator}}}"


def pol(terms):
    """terms: lista de (coeficiente, parte literal). Omite ceros; escribe 1 y -1 sin el número salvo en el término libre."""
    out = ""
    for c, lit in terms:
        c = F(c)
        if c == 0:
            continue
        s = "-" if c < 0 else ("+" if out else "")
        a = abs(c)
        cs = "" if (a == 1 and lit) else q(a)
        out += s + cs + lit
    return out or "0"


def cuad(a, b, c, v="x"):
    return pol([(a, f"{v}^2"), (b, v), (c, "")])


def lin(m, n, v="x"):
    return pol([(m, v), (n, "")])


def bin_(a, b, v="x"):
    """(a·v + b) como texto con paréntesis si hace falta."""
    return f"({pol([(a, v), (b, '')])})"
