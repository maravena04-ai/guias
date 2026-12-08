"""variedad_3m_sm.py · Preguntas de alternativas de variedad para 3° medio (ver variedad.py y variedad_7b_sm.py)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math
from fractions import Fraction as F

from completar_20_plantillas import d, n
from variedad_7b_sm import iii, iii_alts, nom, paso
from variedad_8b import rq


def p_comp(r):
    a, b, c, e = r.randint(1, 5), r.randint(2, 5), r.randint(1, 5), r.randint(2, 5)
    re, im = a * c - b * e, a * e + b * c
    return paso("M", nom(r), f"multiplicó $({a}+{b}i)({c}+{e}i)$ así:",
                [f"$={a * c}+{a * e}i+{b * c}i+{b * e}i^2$", f"$={a * c}+{a * e + b * c}i+{b * e}$", f"$={a * c + b * e}+{a * e + b * c}i$"],
                1, f"$i^2=-1$, así que el resultado es ${re}{'+' if im >= 0 else ''}{im}i$")


def p_log(r):
    a = r.randint(2, 6)
    return paso("M", nom(r), f"resolvió $\\log_2(x+{a})=3$ así:",
                [f"$x+{a}=3^2$", f"$x+{a}=9$", f"$x={9 - a}$"], 0, f"por definición $x+{a}=2^3=8$, $x={8 - a}$")


def p_cond(r):
    a, b = r.randint(10, 20), r.randint(5, 15)
    return paso("M", nom(r), f"calculó $P(\\text{{deportista}}\\mid\\text{{mujer}})$ en un curso con ${a}$ mujeres, de las cuales ${b}$ practican deporte, y ${b + 7}$ deportistas en total:" if b < a else None,
                ["Casos favorables: mujeres deportistas, " + f"${b}$.", f"Casos posibles: total de deportistas, ${b + 7}$.", f"$P=\\dfrac{{{b}}}{{{b + 7}}}$"],
                1, f"se condiciona a las mujeres: los casos posibles son ${a}$")


def p_disp(r):
    xs = r.choice([[2, 4, 6, 8], [1, 3, 5, 7], [3, 5, 7, 9]])
    m = sum(xs) / 4
    return paso("M", nom(r), f"calculó la varianza de ${', '.join(map(str, xs))}$:",
                [f"$\\bar x={d(m, 1)}$", f"Desviaciones al cuadrado: ${', '.join(str(int((x - m) ** 2)) for x in xs)}$",
                 f"$\\sigma^2=\\sqrt{{\\dfrac{{{int(sum((x - m) ** 2 for x in xs))}}}{{4}}}}$"],
                2, f"la varianza no lleva raíz: $\\sigma^2={int(sum((x - m) ** 2 for x in xs)) // 4}$")


def t_comp(r):
    return iii_alts(r, iii("M", "Respecto de los números complejos:", ["$i^2=-1$", "$i^4=1$", "$|3+4i|=7$"], (True, True, False)))


def t_fexp(r):
    return iii_alts(r, iii("M", "Respecto de la función $f(x)=\\left(\\dfrac12\\right)^x$:",
                           ["Es decreciente.", "Corta al eje $Y$ en $(0,1)$.", "Toma valores negativos para $x>0$."], (True, True, False)))


def t_circ(r):
    a = r.randint(25, 70)
    return iii_alts(r, iii("M", f"En una circunferencia, un ángulo del centro mide ${2 * a}^\\circ$. Respecto de un ángulo inscrito que subtiende el mismo arco:",
                           [f"Mide ${a}^\\circ$.", f"Mide lo mismo que cualquier otro inscrito en ese arco.", f"Mide ${4 * a}^\\circ$."], (True, True, False)))


def t_disp(r):
    return iii_alts(r, iii("M", "Respecto de las medidas de dispersión:",
                           ["La desviación estándar es la raíz de la varianza.", "La varianza puede ser negativa.", "Si todos los datos son iguales, la desviación es $0$."], (True, False, True)))


def c_fexp(r):
    c, h = r.choice([(100, 3), (200, 2), (50, 4)])
    t = r.randint(3, 5)
    return ("M", "Modelar", f"Un cultivo tiene ${c}$ bacterias y se duplica cada ${h}$ horas. ¿Cuántas habrá en ${h * t}$ horas?",
            f"${n(c * 2 ** t)}$", [(f"${n(c * 2 * t)}$", "multiplica por $2$ veces los períodos"), (f"${n(c * 2 ** (h * t))}$", "duplica cada hora"),
                                  (f"${n(c + 2 ** t)}$", "suma en vez de multiplicar")])


def c_cond(r):
    a, b, c, e = r.randint(10, 30), r.randint(10, 30), r.randint(10, 30), r.randint(10, 30)
    if len({F(a, a + b), F(a, a + c), F(a, a + b + c + e), F(c, c + e)}) < 4:
        return None
    return ("M", "Resolver problemas", f"En un liceo, ${a}$ estudiantes de 3° medio y ${b}$ de 4° medio usan transporte público; ${c}$ de 3° y ${e}$ de 4° no lo usan. Si se elige al azar un estudiante de 3° medio, ¿cuál es la probabilidad de que use transporte público?",
            f"${rq(F(a, a + c))}$", [(f"${rq(F(a, a + b))}$", "condiciona a los que usan transporte"), (f"${rq(F(a, a + b + c + e))}$", "divide por el total"),
                                    (f"${rq(F(c, a + c))}$", "calcula el complemento")])


def c_log(r):
    k = r.randint(2, 3)
    return ("M", "Resolver problemas", f"Un sismo de magnitud ${5 + k}$, ¿cuántas veces mayor amplitud tiene que uno de magnitud $5$?",
            f"${n(10 ** k)}$", [(f"${k}$", "resta las magnitudes"), (f"${10 * k}$", "multiplica $10$ por la diferencia"), (f"${rq(F(5 + k, 5))}$", "divide las magnitudes")])


def c_circ(r):
    rr = r.randint(5, 13)
    dd = r.randint(2, rr - 1)
    m = rr * rr - dd * dd
    if math.isqrt(m) ** 2 != m:
        return None
    return ("M", "Resolver problemas", f"En una circunferencia de radio ${rr}$ cm, una cuerda está a ${dd}$ cm del centro. ¿Cuánto mide la cuerda?",
            f"${2 * math.isqrt(m)}$ cm", [(f"${math.isqrt(m)}$ cm", "da solo media cuerda"), (f"${2 * (rr - dd)}$ cm", "resta la distancia al radio"),
                                          (f"${2 * rr}$ cm", "da el diámetro")])


PLANTILLAS = {
    "3M-NUM-COMP-07": [p_comp], "3M-NUM-COMP-01": [t_comp],
    "3M-ALG-LOG-07": [p_log], "3M-ALG-LOG-08": [c_log],
    "3M-ALG-FEXP-02": [t_fexp], "3M-ALG-FEXP-06": [c_fexp],
    "3M-EST-COND-01": [p_cond], "3M-EST-COND-02": [c_cond],
    "3M-EST-DISP-03": [p_disp], "3M-EST-DISP-04": [t_disp],
    "3M-GEO-CIRC-02": [t_circ], "3M-GEO-CIRC-06": [c_circ],
}
