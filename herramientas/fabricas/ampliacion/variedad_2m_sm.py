"""variedad_2m_sm.py · Preguntas de alternativas de variedad para 2° medio (ver variedad.py y variedad_7b_sm.py)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math
from fractions import Fraction as F

from completar_20_plantillas import d, n
from variedad_1m import poli
from variedad_7b_sm import iii, iii_alts, nom, paso
from variedad_8b import rq


def p_ecuad(r):
    x1, x2 = r.randint(1, 6), -r.randint(1, 6)
    b, c = -(x1 + x2), x1 * x2
    if b == 0:
        return None
    disc = b * b - 4 * c
    return paso("M", nom(r), f"resolvió ${poli(1, b, c)}=0$ con la fórmula general:",
                [f"$\\Delta={b}^2-4\\cdot1\\cdot({c})={disc}$" if b > 0 else f"$\\Delta=({b})^2-4\\cdot1\\cdot({c})={disc}$",
                 f"$x=\\dfrac{{{b}\\pm\\sqrt{{{disc}}}}}{{2}}$", f"$x={(b + math.isqrt(disc)) // 2}$ o $x={(b - math.isqrt(disc)) // 2}$"],
                1, f"en la fórmula va $-b={-b}$")


def p_raiz(r):
    a, b = r.choice([(4, 3), (9, 2), (4, 5)])
    k = r.randint(2, 4)
    return paso("M", nom(r), f"simplificó $\\sqrt{{{a * b}}}+{k}\\sqrt{{{b}}}$ así:",
                [f"$\\sqrt{{{a * b}}}=\\sqrt{{{a}}}\\cdot\\sqrt{{{b}}}$", f"$={math.isqrt(a)}\\sqrt{{{b}}}$", f"$={math.isqrt(a)}\\sqrt{{{b}}}+{k}\\sqrt{{{b}}}={math.isqrt(a) + k}\\sqrt{{{2 * b}}}$"],
                2, f"se suman los coeficientes y se conserva la raíz: ${math.isqrt(a) + k}\\sqrt{{{b}}}$")


def p_log(r):
    a, b = r.randint(2, 9), r.randint(2, 9)
    return paso("M", nom(r), f"desarrolló $\\log\\left(\\dfrac{{{a}x^2}}{{{b}}}\\right)$ así:",
                [f"$\\log({a}x^2)-\\log{b}$", f"$=\\log{a}+\\log x^2-\\log{b}$", f"$=\\log{a}+(\\log x)^2-\\log{b}$"],
                2, "$\\log x^2=2\\log x$")


def p_vertice(r):
    a, h, k = r.randint(1, 3), r.randint(1, 4), r.randint(-5, 5)
    b, c = -2 * a * h, a * h * h + k
    return paso("M", nom(r), f"calculó el vértice de $f(x)={poli(a, b, c)}$:",
                [f"$x_v=-\\dfrac{{b}}{{2a}}=-\\dfrac{{{b}}}{{{2 * a}}}={h}$", f"$y_v=f({h})={k}$", f"Vértice: $({k},{h})$"], 2, f"el vértice es $(x_v,y_v)=({h},{k})$" if h != k else None)


def p_comb(r):
    m, k = r.randint(6, 9), r.randint(2, 3)
    return paso("M", nom(r), f"calculó de cuántas formas se elige un grupo de ${k}$ estudiantes entre ${m}$ para una comisión:",
                ["En una comisión no importa el orden.", f"Se usan variaciones: $V={n(math.perm(m, k))}$", f"Hay ${n(math.perm(m, k))}$ formas"],
                1, f"si no importa el orden se usan combinaciones: $\\binom{{{m}}}{{{k}}}={math.comb(m, k)}$")


def t_ecuad(r):
    a = r.randint(2, 7)
    return iii_alts(r, iii("M", f"Respecto de la ecuación $x^2-{a * a}=0$:",
                           [f"Sus soluciones son ${a}$ y $-{a}$.", "Su discriminante es positivo.", f"La suma de sus soluciones es ${2 * a}$."], (True, True, False)))


def t_fcuad(r):
    a, h, k = -r.randint(1, 3), r.randint(1, 4), r.randint(1, 6)
    return iii_alts(r, iii("M", f"Respecto de $f(x)={a}(x-{h})^2+{k}$:",
                           ["Es cóncava hacia abajo.", f"Su vértice es $({h},{k})$.", f"Su recorrido es $[{k},+\\infty[$."], (True, True, False)))


def t_log(r):
    return iii_alts(r, iii("M", "Respecto de los logaritmos:", ["$\\log_2 32=5$", "$\\log(a+b)=\\log a+\\log b$", "$\\log 1=0$"], (True, False, True)))


def t_pot(r):
    return iii_alts(r, iii("M", "Respecto de las potencias de exponente racional:",
                           ["$8^{\\frac13}=2$", "$16^{\\frac34}=8$", "$9^{-\\frac12}=-3$"], (True, True, False)))


def t_vec(r):
    a, b = r.choice([(3, 4), (6, 8), (5, 12)])
    m = int(math.hypot(a, b))
    return iii_alts(r, iii("M", f"Respecto del vector $\\vec v=({a},{b})$:",
                           [f"$|\\vec v|={m}$", f"$2\\vec v=({2 * a},{2 * b})$", f"Es un vector unitario."], (True, True, False)))


def t_trig(r):
    return iii_alts(r, iii("M", "Respecto de las razones trigonométricas:",
                           ["$\\operatorname{sen}30^\\circ=\\dfrac12$", "$\\tan45^\\circ=1$", "$\\cos60^\\circ=\\dfrac{\\sqrt3}{2}$"], (True, True, False)))


def c_exp(r):
    c, i, t = r.randint(2, 9) * 100000, r.choice([5, 10]), r.randint(2, 3)
    f = round(c * (1 + i / 100) ** t)
    return ("M", "Resolver problemas", f"Se depositan $\\${n(c)}$ a interés compuesto del ${i}\\%$ anual. ¿Cuánto hay al cabo de ${t}$ años?",
            f"$\\${n(f)}$", [(f"$\\${n(c + c * i * t // 100)}$", "usa interés simple"), (f"$\\${n(c * i * t // 100)}$", "da solo los intereses simples"),
                             (f"$\\${n(round(c * (1 + i * t / 100) ** t))}$", "multiplica la tasa por los años y además eleva")])


def c_ecuad(r):
    a = r.randint(4, 12)
    k = r.randint(2, 6)
    return ("M", "Modelar", f"El largo de un rectángulo mide ${k}$ cm más que su ancho y su área es ${a * (a + k)}$ cm$^2$. ¿Cuánto mide el ancho?",
            f"${a}$ cm", [(f"${a + k}$ cm", "da el largo"), (f"$-{a + k}$ cm", "toma la solución negativa"), (f"${d(math.sqrt(a * (a + k)), 1)}$ cm", "supone que es un cuadrado")])


def c_esf(r):
    rr = r.randint(2, 6)
    return ("M", "Resolver problemas", f"¿Cuánto cuero se necesita para forrar una pelota de ${rr}$ cm de radio?",
            f"${4 * rr * rr}\\pi$ cm$^2$", [(f"${rr * rr}\\pi$ cm$^2$", "usa el área del círculo"), (f"${rq(F(4 * rr ** 3, 3))}\\pi$ cm$^2$", "calcula el volumen"),
                                            (f"${2 * rr * rr}\\pi$ cm$^2$", "usa la mitad del área")])


def c_trig(r):
    L = r.randint(4, 10)
    return ("M", "Resolver problemas", f"Una escalera de ${L}$ m forma un ángulo de $60^\\circ$ con el suelo. ¿A qué altura llega?",
            f"${d(L * math.sqrt(3) / 2, 2)}$ m", [(f"${d(L / 2, 1)}$ m", "usa el coseno"), (f"${d(L * math.sqrt(3), 2)}$ m", "usa la tangente"),
                                                  (f"${L}$ m", "toma la longitud de la escalera")])


def c_vad(r):
    pz, t, pr = r.choice([(100, 1000, 50000), (50, 2000, 20000), (200, 500, 60000)])
    e = pr / pz - t
    return ("M", "Resolver problemas", f"Una rifa tiene ${pz}$ números a $\\${n(t)}$ y un premio de $\\${n(pr)}$. ¿Cuál es la ganancia esperada al comprar un número?",
            f"$-\\${n(round(-e))}$" if e < 0 else f"$\\${n(round(e))}$", [(f"$\\${n(pr // pz)}$", "olvida restar el valor del número"),
                                                                       (f"$\\${n(pr - t)}$", "supone que siempre gana"), (f"$-\\${n(t)}$", "supone que nunca gana")])


PLANTILLAS = {
    "2M-ALG-ECUAD-05": [p_ecuad], "2M-ALG-ECUAD-02": [t_ecuad], "2M-ALG-ECUAD-10": [c_ecuad],
    "2M-NUM-RAIZ-07": [p_raiz], "2M-NUM-LOG-08": [p_log], "2M-NUM-LOG-02": [t_log], "2M-NUM-POT-03": [t_pot],
    "2M-ALG-FCUAD-05": [p_vertice], "2M-ALG-FCUAD-10": [t_fcuad],
    "2M-EST-COMB-05": [p_comb], "2M-EST-VAD-04": [c_vad],
    "2M-GEO-VEC-02": [t_vec], "2M-GEO-TRIG-03": [t_trig], "2M-GEO-TRIG-07": [c_trig], "2M-GEO-ESF-02": [c_esf],
    "2M-ALG-EXP-04": [c_exp],
}
