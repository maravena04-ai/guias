"""Regla 30 · 1M-GEO-SEM (semejanza y Tales, 1° medio)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from fractions import Fraction as F

from util import E, num


def e4_paralela(r):
    ad, db, bc = r.randint(2, 8), r.randint(2, 8), r.randint(6, 20)
    de = F(ad * bc, ad + db)
    return E("Calcula usando la semejanza de triángulos que produce una paralela a un lado.", f"En el $\\triangle ABC$, $\\overline{{DE}}\\parallel\\overline{{BC}}$ con $D$ en $\\overline{{AB}}$ y $E$ en $\\overline{{AC}}$. Si $\\overline{{AD}}={ad}$, $\\overline{{DB}}={db}$ y $\\overline{{BC}}={bc}$, calcula $\\overline{{DE}}$.",
             f"$\\dfrac{{DE}}{{{bc}}}=\\dfrac{{{ad}}}{{{ad + db}}}$, así $\\overline{{DE}}=\\ro{{{num(round(float(de), 2))}}}$.", "M")


def e5_tales(r):
    a, b, c = r.randint(2, 9), r.randint(2, 9), r.randint(2, 9)
    d = F(b * c, a)
    return E("Calcula usando el teorema de Tales.", f"Tres rectas paralelas cortan a dos transversales. En la primera determinan segmentos de ${a}$ y ${b}$ cm; en la segunda, el segmento correspondiente al de ${a}$ cm mide ${c}$ cm. ¿Cuánto mide el otro?",
             f"$\\dfrac{{{a}}}{{{b}}}=\\dfrac{{{c}}}{{x}}\\Rightarrow x=\\ro{{{num(round(float(d), 2))}}}$ cm.", "M")


def e5_dividir(r):
    n, l = r.choice([3, 4, 5]), r.randint(7, 15)
    return E("Explica cómo dividir el segmento en partes iguales usando el teorema de Tales, y cuánto mide cada parte.", f"Un segmento de ${l}$ cm en ${n}$ partes iguales.",
             f"Se traza una semirrecta desde un extremo, se marcan ${n}$ segmentos iguales, se une la última marca con el otro extremo y se trazan paralelas. Cada parte mide ${num(round(l / n, 2))}$ cm.", "M", "Argumentar")


def e5_razon(r):
    a, b, l = r.randint(1, 4), r.randint(1, 4), r.choice([10, 12, 14, 15, 20])
    if a == b:
        return None
    return E("Divide el segmento en la razón dada y calcula cada parte.", f"Un segmento de ${l}$ cm en la razón ${a}:{b}$.",
             f"Partes: ${num(round(l * a / (a + b), 2))}$ cm y ${num(round(l * b / (a + b), 2))}$ cm.", "M")


def e5_sombra(r):
    p, s, S_ = r.choice([1.6, 1.8, 1.5]), r.choice([2, 2.4, 1.2]), r.randint(6, 20)
    return E("Calcula la altura usando triángulos semejantes formados por las sombras.", f"Una persona de ${num(p)}$ m proyecta una sombra de ${num(s)}$ m; a la misma hora, un poste proyecta una sombra de ${S_}$ m. ¿Cuánto mide el poste?",
             f"$\\dfrac{{h}}{{{S_}}}=\\dfrac{{{num(p)}}}{{{num(s)}}}\\Rightarrow h=\\ro{{{num(round(p * S_ / s, 2))}}}$ m.", "M", "Modelar")


def e5_transversal(r):
    a, b, c, d = r.randint(2, 6), r.randint(2, 6), r.randint(2, 6), None
    x = F(a * c, b)
    return E("Calcula usando el teorema de Tales.", f"Si $L_1\\parallel L_2\\parallel L_3$ y en una transversal $\\overline{{AB}}={a}$ y $\\overline{{BC}}={b}$, mientras en otra $\\overline{{DE}}=x$ y $\\overline{{EF}}={c}$, calcula $x$.",
             f"$\\dfrac{{{a}}}{{{b}}}=\\dfrac{{x}}{{{c}}}\\Rightarrow x=\\ro{{{num(round(float(x), 2))}}}$.", "M")


PLANTILLAS = {4: {"ej": [e4_paralela]}, 5: {"ej": [e5_tales, e5_dividir, e5_razon, e5_sombra, e5_transversal]}}
