"""Regla 30 · 2M-GEO-VEC (vectores, 2° medio)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math

from util import S, num


def s1_mag(r):
    v = r.sample(["la velocidad de un auto hacia el norte", "una fuerza de $10$ N hacia abajo", "el desplazamiento de $3$ km al este"], 1)[0]
    return S("¿Cuál de estas magnitudes necesita dirección y sentido para quedar bien descrita?", v.capitalize(),
             [("La temperatura de una sala", "no distingue escalar de vectorial"), ("La masa de una mochila", "confunde masa con peso"), ("El tiempo de un viaje", "cree que todo lo medible es vectorial")], "Tiene magnitud, dirección y sentido.", "B")


def s1_esc(r):
    v = r.choice(["El volumen de una botella", "La rapidez de un corredor", "La energía de una batería"])
    return S("¿Cuál de estas magnitudes queda completamente descrita con un número y su unidad?", v,
             [("La velocidad de un avión hacia el sur", "no ve la dirección"), ("Una fuerza de empuje hacia arriba", "olvida el sentido"), ("El desplazamiento de un barco al oeste", "no distingue desplazamiento de distancia")], "Queda determinada solo por un número y su unidad.", "B")


def s1_que(r):
    return S("¿Qué se necesita para describir completamente una magnitud vectorial?", "Magnitud (módulo), dirección y sentido",
             [("Solo su valor numérico", "la trata como escalar"), ("Solo la dirección", "olvida el módulo"), ("Su unidad de medida", "olvida dirección y sentido")], "Un vector tiene tres características.", "B") if r else None


def s1_rapidez(r):
    return S("¿Cuál es la diferencia entre rapidez y velocidad?", "La velocidad incluye dirección y sentido; la rapidez no",
             [("Son lo mismo", "no distingue"), ("La rapidez es vectorial", "las intercambia"), ("La velocidad no tiene unidad", "confunde")], "Rapidez es el módulo de la velocidad.", "M") if r else None


def s4_resta(r):
    a, b, c, d = (r.randint(-6, 6) for _ in range(4))
    return S(f"Si $\\vec u=({a},{b})$ y $\\vec v=({c},{d})$, ¿cuál es $\\vec v-\\vec u$?", f"$({c - a},{d - b})$",
             [(f"$({a - c},{b - d})$", "resta al revés"), (f"$({a + c},{b + d})$", "suma"), (f"$({c - a},{b - d})$", "resta al revés en una componente")], "Componente a componente.", "M") if len({(c - a, d - b), (a - c, b - d), (a + c, b + d), (c - a, b - d)}) == 4 else None


def s6_unit(r):
    a, b, c = r.choice([(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 15, 17)])
    s1, s2 = r.choice([1, -1]), r.choice([1, -1])
    return S(f"¿Cuál es el vector unitario en la dirección de $\\vec v=({s1 * a},{s2 * b})$?", f"$\\left({'-' if s1 < 0 else ''}\\dfrac{{{a}}}{{{c}}},{'-' if s2 < 0 else ''}\\dfrac{{{b}}}{{{c}}}\\right)$",
             [(f"$({s1 * a},{s2 * b})$", "no divide por el módulo"), (f"$\\left({'-' if s1 < 0 else ''}\\dfrac{{1}}{{{a}}},{'-' if s2 < 0 else ''}\\dfrac{{1}}{{{b}}}\\right)$", "invierte cada componente"), (f"$\\left({'-' if s1 < 0 else ''}\\dfrac{{{a}}}{{{a + b}}},{'-' if s2 < 0 else ''}\\dfrac{{{b}}}{{{a + b}}}\\right)$", "divide por la suma de componentes")], f"$|\\vec v|={c}$.", "M")


def s6_modulo(r):
    a, b = r.randint(1, 9), r.randint(1, 9)
    return S(f"¿Cuál es el módulo del vector unitario de $\\vec v=({a},{b})$?", "$1$",
             [(f"$\\sqrt{{{a * a + b * b}}}$", "da el módulo de $\\vec v$"), (f"${a + b}$", "suma componentes"), ("$0$", "confunde con el vector nulo")], "Todo vector unitario mide 1.", "B")


def s6_es(r):
    ok = r.choice([("\\left(\\dfrac35,\\dfrac45\\right)", True), ("\\left(\\dfrac12,\\dfrac12\\right)", False)])
    return S(f"¿Es unitario el vector ${ok[0]}$?", "Sí, su módulo es $1$" if ok[1] else "No, su módulo no es $1$",
             [("No, su módulo no es $1$" if ok[1] else "Sí, su módulo es $1$", "calcula mal el módulo"), ("Solo si sus componentes suman $1$", "suma en vez de usar Pitágoras"), ("Ningún vector con fracciones es unitario", "generaliza mal")], "Se calcula $\\sqrt{x^2+y^2}$.", "M")


PLANTILLAS = {1: {"sm": [s1_mag, s1_esc, s1_que, s1_rapidez]}, 4: {"sm": [s4_resta]}, 6: {"sm": [s6_unit, s6_modulo, s6_es]}}
