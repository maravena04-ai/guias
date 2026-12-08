"""Regla 30 · 7B-GEO-CART (plano cartesiano, 7° básico)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from util import E, S


def e1_igualdad(r):
    a, b, c = r.randint(1, 9), r.randint(1, 9), r.randint(1, 9)
    return E("Encuentra los valores de $x$ e $y$ usando la igualdad de pares ordenados.", f"$(x-{a},\\ {b})=({c},\\ y+{a})$",
             f"$x-{a}={c}$ y ${b}=y+{a}$: \\ro{{$x={c + a}$, $y={b - a}$}}.", "M")


def s1_ordenada(r):
    a, b = r.randint(-9, 9), r.randint(-9, 9)
    return S(f"En el punto $P({a},{b})$, ¿cuál es la ordenada?", f"${b}$",
             [(f"${a}$", "da la abscisa"), (f"$({b},{a})$", "invierte el par"), (f"${a + b}$", "suma")], "La ordenada es la segunda coordenada.", "B") if len({a, b, a + b}) == 3 else None


PLANTILLAS = {1: {"ej": [e1_igualdad], "sm": [s1_ordenada]}}
