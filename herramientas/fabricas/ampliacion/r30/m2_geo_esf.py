"""Regla 30 · 2M-GEO-ESF (esfera, 2° medio)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from util import S, num


def s1_radio(r):
    d = r.choice([10, 12, 18, 22, 24, 30])
    obj = r.choice(["una pelota de fútbol", "un globo terráqueo", "una bola de bowling"])
    return S(f"El diámetro de {obj} es ${d}$ cm. ¿Cuánto mide su radio?", f"${d // 2}$ cm",
             [(f"${2 * d}$ cm", "multiplica por 2"), (f"${d}$ cm", "repite el diámetro"), (f"${num(round(d * 3.14, 2))}$ cm", "calcula una circunferencia")], "El radio es la mitad del diámetro.", "B")


def s1_corte(r):
    return S("Al cortar una esfera con un plano que NO pasa por su centro se obtiene:", "un círculo menor",
             [("un círculo máximo", "lo confunde con el corte por el centro"), ("una elipse", "piensa en un cono"), ("un cuadrado", "inventa")], "Todo corte plano de una esfera es un círculo.", "M") if r else None


def s1_cuerda(r):
    rad = r.randint(3, 15)
    return S(f"¿Cuál es la mayor distancia entre dos puntos de una esfera de radio ${rad}$ cm?", f"${2 * rad}$ cm",
             [(f"${rad}$ cm", "da el radio"), (f"${num(round(3.14 * rad, 2))}$ cm", "calcula media circunferencia"), (f"${rad * rad}$ cm", "eleva")], "Es el diámetro.", "B") if rad * rad != 2 * rad else None


PLANTILLAS = {1: {"sm": [s1_radio, s1_corte, s1_cuerda]}}
