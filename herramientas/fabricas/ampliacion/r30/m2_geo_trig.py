"""Regla 30 · 2M-GEO-TRIG (trigonometría, 2° medio)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math

from util import E, S, num


def s1_otro(r):
    g = r.randint(15, 75)
    return S(f"En un triángulo rectángulo, un ángulo agudo mide ${g}^\\circ$. ¿Cuánto mide el otro ángulo agudo?", f"${90 - g}^\\circ$",
             [(f"${180 - g}^\\circ$", "resta de 180°"), (f"${g}^\\circ$", "cree que son iguales"), (f"${180 - 90 - g + 10}^\\circ$", "se equivoca al restar")], "Los ángulos agudos son complementarios.", "B") if g != 45 else None


def s1_opuesto(r):
    v = r.choice(["A", "B"])
    lado = "a" if v == "A" else "b"; otro = "b" if v == "A" else "a"
    return S(f"En el triángulo $ABC$ rectángulo en $C$, ¿cuál es el cateto opuesto al ángulo del vértice ${v}$?", f"${lado}$",
             [(f"${otro}$", "da el adyacente"), ("$c$", "da la hipotenusa"), (f"$\\overline{{{v}C}}$", "toma un lado que toca el vértice")], "El cateto opuesto está frente al ángulo.", "B")


def s1_razon(r):
    a, b, c = r.choice([(3, 4, 5), (5, 12, 13), (8, 15, 17)])
    t = r.choice(["sen", "cos", "tan"])
    v = {"sen": f"\\dfrac{{{a}}}{{{c}}}", "cos": f"\\dfrac{{{b}}}{{{c}}}", "tan": f"\\dfrac{{{a}}}{{{b}}}"}
    name = {"sen": "\\operatorname{sen}", "cos": "\\cos", "tan": "\\tan"}
    otros = [x for x in ["sen", "cos", "tan"] if x != t]
    return S(f"En un triángulo rectángulo, el cateto opuesto a $\\alpha$ mide ${a}$, el adyacente ${b}$ y la hipotenusa ${c}$. ¿Cuánto vale ${name[t]}\\alpha$?", f"${v[t]}$",
             [(f"${v[otros[0]]}$", "usa otra razón"), (f"${v[otros[1]]}$", "confunde los catetos"), (f"$\\dfrac{{{c}}}{{{a}}}$" if t != "sen" else f"$\\dfrac{{{c}}}{{{b}}}$", "invierte la fracción")], "Razones trigonométricas.", "M")


def e4_lado(r):
    g, h = r.choice([30, 37, 45, 53, 60]), r.randint(5, 20)
    return E("Calcula el lado pedido usando una razón trigonométrica (redondea a la décima).", f"La hipotenusa mide ${h}$ cm y un ángulo agudo mide ${g}^\\circ$. Calcula el cateto adyacente a ese ángulo.",
             f"$x={h}\\cos{g}^\\circ\\approx\\ro{{{num(round(h * math.cos(math.radians(g)), 1))}}}$ cm.", "M")


def e4_altura(r):
    g, d = r.choice([30, 40, 45, 60]), r.randint(10, 40)
    return E("Calcula la altura usando la tangente (redondea a la décima).", f"Desde ${d}$ m de la base de un árbol se ve su copa con un ángulo de elevación de ${g}^\\circ$.",
             f"$h={d}\\tan{g}^\\circ\\approx\\ro{{{num(round(d * math.tan(math.radians(g)), 1))}}}$ m.", "M", "Modelar")


def s6_ident(r):
    g = r.randint(10, 80)
    return S(f"¿Cuánto vale $\\operatorname{{sen}}^2 {g}^\\circ+\\cos^2 {g}^\\circ$?", "$1$",
             [("$0$", "cree que se anulan"), (f"${2 * g}$", "suma los ángulos"), ("$2$", "suma dos veces 1")], "Identidad fundamental.", "B")


PLANTILLAS = {1: {"sm": [s1_otro, s1_opuesto, s1_razon]}, 4: {"ej": [e4_lado, e4_altura]}, 6: {"sm": [s6_ident]}}
