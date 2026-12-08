"""Regla 30 · 1M-ALG-RECTA (ecuación de la recta, 1° medio)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from util import S


def s8_vertical(r):
    a, b = r.randint(-8, 8), r.randint(-8, 8)
    if a in (0, b, -b):
        return None
    return S(f"¿Cuál es la ecuación de la recta vertical que pasa por $({a},{b})$?", f"$x={a}$",
             [(f"$y={b}$", "da la horizontal"), (f"$y={a}$", "confunde la variable"), (f"$x={b}$", "usa la otra coordenada")], "Una recta vertical tiene todos sus puntos con la misma $x$.", "B")


def s8_pendiente(r):
    k = r.randint(-9, 9)
    tipo = r.choice(["h", "v"])
    if tipo == "h":
        return S(f"¿Cuál es la pendiente de la recta $y={k}$?", "$0$",
                 [(f"${k}$", "toma el número como pendiente"), ("No está definida", "la confunde con una vertical"), ("$1$", "supone pendiente 1")], "Es horizontal.", "M")
    return S(f"¿Qué se puede decir de la pendiente de la recta $x={k}$?", "No está definida",
             [("Es $0$", "la confunde con una horizontal"), (f"Es ${k}$", "toma el número como pendiente"), ("Es $1$", "supone pendiente 1")], "Es vertical: no hay avance horizontal.", "M")


def s8_interseccion(r):
    a, b = r.randint(-7, 7), r.randint(-7, 7)
    return S(f"¿En qué punto se cortan las rectas $x={a}$ e $y={b}$?", f"$({a},{b})$",
             [(f"$({b},{a})$", "invierte las coordenadas"), (f"$({a},0)$", "no usa la segunda recta"), ("No se cortan", "cree que son paralelas")], "Toma $x$ de la vertical e $y$ de la horizontal.", "B") if a != b else None


def s8_paralela(r):
    k = r.randint(-6, 6); a, b = r.randint(-6, 6), r.randint(-6, 6)
    if b == k:
        return None
    return S(f"¿Qué recta es paralela a $y={k}$ y pasa por $({a},{b})$?", f"$y={b}$",
             [(f"$x={a}$", "da la perpendicular"), (f"$y={k}$", "repite la recta"), (f"$y={a}$", "usa la coordenada $x$")], "Es horizontal y pasa a la altura del punto.", "M") if a != b else None


def s8_perpendicular(r):
    k = r.randint(-6, 6); a, b = r.randint(-6, 6), r.randint(-6, 6)
    if a == b or a == k:
        return None
    return S(f"¿Qué recta es perpendicular a $y={k}$ y pasa por $({a},{b})$?", f"$x={a}$",
             [(f"$y={b}$", "da la paralela"), (f"$x={b}$", "usa la coordenada $y$"), (f"$x={k}$", "usa el número de la recta")], "La perpendicular a una horizontal es vertical.", "M")


def s8_distancia(r):
    a, b = sorted(r.sample(range(-8, 9), 2))
    return S(f"¿Cuál es la distancia entre las rectas $x={a}$ y $x={b}$?", f"${b - a}$",
             [(f"${b + a}$", "suma"), (f"${abs(a)}$", "toma un solo valor"), (f"${(b - a) ** 2}$", "eleva al cuadrado")], "Se restan las abscisas.", "M") if len({b - a, b + a, abs(a), (b - a) ** 2}) == 4 else None


def s8_puntos(r):
    a = r.randint(-6, 6); y1, y2 = r.sample(range(-6, 7), 2)
    return S(f"¿Qué recta pasa por los puntos $({a},{y1})$ y $({a},{y2})$?", f"$x={a}$",
             [(f"$y={y1}$", "usa solo un punto"), (f"$y={a}$", "confunde la variable"), (f"$x={y1 + y2}$", "suma las ordenadas")], "Ambos puntos tienen la misma $x$.", "M") if a not in (y1, y1 + y2) else None


PLANTILLAS = {8: {"sm": [s8_vertical, s8_pendiente, s8_interseccion, s8_paralela, s8_perpendicular, s8_distancia, s8_puntos]}}
