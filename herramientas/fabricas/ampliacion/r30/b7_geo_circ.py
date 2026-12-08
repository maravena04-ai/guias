"""Regla 30 · 7B-GEO-CIRC (circunferencia y círculo, 7° básico)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from util import E, S, num


def s1_posicion(r):
    rad, d = r.randint(3, 12), r.randint(1, 15)
    t = "interior" if d < rad else ("sobre la circunferencia" if d == rad else "exterior")
    otros = [x for x in ["interior", "sobre la circunferencia", "exterior"] if x != t]
    return S(f"Una circunferencia tiene radio ${rad}$ cm. ¿Cómo es un punto que está a ${d}$ cm del centro?", t.capitalize() if t != "sobre la circunferencia" else "Está sobre la circunferencia",
             [((o.capitalize() if o != "sobre la circunferencia" else "Está sobre la circunferencia"), e) for o, e in zip(otros, ["compara mal las distancias", "confunde interior con exterior"])] + [("Es el centro", "no compara con el radio")], "Se compara la distancia con el radio.", "B")


def s1_def(r):
    return S("¿Cuál es la diferencia entre circunferencia y círculo?", "La circunferencia es la línea; el círculo es la región que encierra",
             [("Son lo mismo", "no distingue línea de región"), ("El círculo es la línea y la circunferencia la región", "los intercambia"), ("La circunferencia es más grande", "compara tamaños")], "La circunferencia es el borde.", "B") if r else None


def s1_cuantos(r):
    rad = r.randint(4, 10)
    return S(f"Un punto está a ${rad + r.randint(1, 5)}$ cm del centro de una circunferencia de radio ${rad}$ cm. ¿Cuántas rectas tangentes a la circunferencia pasan por él?", "Dos",
             [("Una", "piensa solo en una"), ("Ninguna", "cree que solo hay tangentes desde puntos de la circunferencia"), ("Infinitas", "confunde con secantes")], "Desde un punto exterior hay dos tangentes.", "A")


def s1_diametro(r):
    d = r.randint(6, 30)
    return S(f"Una rueda mide ${d}$ cm de diámetro. ¿A qué distancia del centro está el borde?", f"${num(d / 2)}$ cm",
             [(f"${d}$ cm", "usa el diámetro"), (f"${2 * d}$ cm", "duplica"), (f"${num(d * 3.14)}$ cm", "calcula el perímetro")], "La distancia del centro al borde es el radio.", "B")


def s1_lugar(r):
    rad = r.randint(2, 9)
    return S(f"¿Qué figura forman todos los puntos del plano que están a ${rad}$ cm de un punto $O$?", f"Una circunferencia de centro $O$ y radio ${rad}$ cm",
             [(f"Un círculo de radio ${rad}$ cm", "incluye el interior"), (f"Un cuadrado de lado ${rad}$ cm", "inventa una figura"), (f"Una recta a ${rad}$ cm de $O$", "lo confunde con una paralela")], "Es la definición de circunferencia.", "B")


def s2_elementos(r):
    t = r.choice([("une dos puntos de la circunferencia", "Cuerda"), ("une el centro con un punto de la circunferencia", "Radio"), ("corta a la circunferencia en dos puntos", "Secante"), ("toca a la circunferencia en un solo punto", "Tangente")])
    otros = [x for x in ["Cuerda", "Radio", "Secante", "Tangente", "Diámetro"] if x != t[1]][:3]
    return S(f"¿Cómo se llama el segmento o recta que {t[0]}?", t[1], [(o, e) for o, e in zip(otros, ["confunde los nombres", "no distingue segmento de recta", "elige otro elemento"])], "Elementos de la circunferencia.", "B")


def s2_radio(r):
    d = r.randint(5, 40)
    return S(f"Si el diámetro de una circunferencia mide ${d}$ cm, ¿cuánto mide el radio?", f"${num(d / 2)}$ cm",
             [(f"${2 * d}$ cm", "multiplica por 2"), (f"${d}$ cm", "repite"), (f"${num(d * 3.14)}$ cm", "calcula el perímetro")], "El radio es la mitad del diámetro.", "B")


def s2_mayor(r):
    return S("¿Cuál es la cuerda más larga de una circunferencia?", "El diámetro",
             [("El radio", "no es una cuerda"), ("La tangente", "es una recta"), ("Todas miden lo mismo", "cree que las cuerdas son iguales")], "El diámetro pasa por el centro.", "M") if r else None


def e5_sector(r):
    rad, g = r.randint(3, 10), r.choice([45, 60, 90, 120, 180])
    return E("Calcula el área del sector circular (usa $\\pi\\approx3{,}14$).", f"Sector de radio ${rad}$ cm y ángulo ${g}^\\circ$.",
             f"$\\dfrac{{{g}}}{{360}}\\cdot3{{,}}14\\cdot{rad}^2\\approx\\ro{{{num(round(g / 360 * 3.14 * rad * rad, 2))}}}$ cm$^2$.", "M")


PLANTILLAS = {1: {"sm": [s1_posicion, s1_def, s1_cuantos, s1_diametro, s1_lugar]}, 2: {"sm": [s2_elementos, s2_radio, s2_mayor]}, 5: {"ej": [e5_sector]}}
