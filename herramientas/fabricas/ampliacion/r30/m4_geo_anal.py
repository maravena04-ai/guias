"""Regla 30 · 4M-GEO-ANAL (geometría analítica, 4° medio)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from fractions import Fraction as F

from alg import lin, q
from util import E, S, num


def e3_triangulo(r):
    a, b, h = r.randint(0, 3), r.randint(5, 10), r.randint(3, 8); c = r.randint(1, 8)
    return E("Calcula el área del triángulo a partir de sus vértices.", f"$A({a},1)$, $B({b},1)$ y $C({c},{1 + h})$.",
             f"Base ${b - a}$, altura ${h}$: área $=\\dfrac{{{b - a}\\cdot{h}}}{{2}}=\\ro{{{num((b - a) * h / 2)}}}$.", "M")


def s6_pendiente(r):
    x1, y1, x2, y2 = r.randint(-5, 5), r.randint(-5, 5), r.randint(-5, 5), r.randint(-5, 5)
    if x1 == x2 or y1 == y2:
        return None
    m = F(y2 - y1, x2 - x1)
    return S(f"¿Cuál es la pendiente de la recta que pasa por $({x1},{y1})$ y $({x2},{y2})$?", f"${q(m)}$",
             [(f"${q(1 / m)}$", "invierte el cociente"), (f"${q(-m)}$", "cambia el signo"), (f"${q(F(y2 + y1, x2 + x1)) if x1 + x2 else y2 + y1}$", "suma en vez de restar")], "$m=\\dfrac{y_2-y_1}{x_2-x_1}$.", "M") if len({m, 1 / m, -m, F(y2 + y1, x2 + x1) if x1 + x2 else y2 + y1}) == 4 else None


def s6_ecuacion(r):
    m, n = r.choice([-3, -2, -1, 2, 3]), r.randint(-6, 6)
    x0 = r.randint(-3, 3)
    return S(f"¿Cuál es la ecuación de la recta de pendiente ${m}$ que pasa por $({x0},{m * x0 + n})$?", f"$y={lin(m, n)}$",
             [(f"$y={lin(m, m * x0 + n)}$", "usa la ordenada del punto como coeficiente de posición"), (f"$y={lin(-m, n)}$", "cambia el signo de la pendiente"), (f"$y={lin(m, -n)}$" if n else f"$y={lin(m, 1)}$", "despeja mal $n$")], "Punto-pendiente: $y-y_0=m(x-x_0)$.", "M") if x0 and n != m * x0 + n and len({n, m * x0 + n, -n}) == 3 else None


PLANTILLAS = {3: {"ej": [e3_triangulo]}, 6: {"sm": [s6_pendiente, s6_ecuacion]}}
