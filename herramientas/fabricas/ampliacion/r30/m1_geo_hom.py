"""Regla 30 · 1M-GEO-HOM (homotecia, 1° medio)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from fractions import Fraction as F

from util import S, num


def fr(q):
    q = F(q)
    return num(q.numerator) if q.denominator == 1 else f"{'-' if q < 0 else ''}\\dfrac{{{abs(q.numerator)}}}{{{q.denominator}}}"


def s1_prop(r):
    a, b, k = r.randint(2, 9), r.randint(2, 9), r.randint(2, 5)
    if a == b:
        return None
    return S(f"En la proporción $\\dfrac{{{a}}}{{{b}}}=\\dfrac{{{a * k}}}{{x}}$, ¿cuánto vale $x$?", f"${b * k}$",
             [(f"${a * k * b}$", "multiplica todo"), (f"${b + a * k - a}$", "suma la diferencia"), (f"${fr(F(a * a * k, b))}$", "despeja al revés")], "Se multiplica cruzado.", "B") if len({b * k, a * k * b, b + a * k - a, F(a * a * k, b)}) == 4 else None


def s5_razon(r):
    a, k = r.randint(2, 6), r.choice([2, 3, F(1, 2), -2])
    return S(f"En una homotecia, un segmento de ${a}$ cm tiene una imagen de ${num(abs(k) * a)}$ cm ubicada {'al mismo lado' if k > 0 else 'al otro lado'} del centro. ¿Cuál es la razón $k$?", f"${fr(k)}$",
             [(f"${fr(-k)}$", "olvida el signo según el lado"), (f"${fr(1 / F(k))}$", "invierte la razón"), (f"${fr(abs(k) * a - a)}$", "resta las medidas")], "La razón compara imagen con original; el signo indica el lado.", "M") if len({F(k), -F(k), 1 / F(k), abs(F(k)) * a - a}) == 4 else None


def s5_centro(r):
    p, k = r.randint(1, 4), r.choice([2, 3])
    c = r.randint(-3, 0)
    pp = c + k * (p - c)
    return S(f"En una homotecia de razón ${k}$ sobre el eje $X$, el punto $P({p},0)$ tiene imagen $P'({pp},0)$. ¿Dónde está el centro?", f"$({c},0)$",
             [("$(0,0)$" if c != 0 else "$(1,0)$", "supone que el centro es el origen"), (f"$({pp - p},0)$", "resta las coordenadas"), (f"$({(p + pp) // 2},0)$" if (p + pp) % 2 == 0 else f"$({p},0)$", "toma el punto medio")], f"$P'-C={k}(P-C)$.", "A") if len({c, 0 if c != 0 else 1, pp - p, (p + pp) // 2 if (p + pp) % 2 == 0 else p}) == 4 else None


PLANTILLAS = {1: {"sm": [s1_prop]}, 5: {"sm": [s5_razon, s5_centro]}}
