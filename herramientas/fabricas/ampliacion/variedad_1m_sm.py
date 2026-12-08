"""variedad_1m_sm.py · Preguntas de alternativas de variedad para 1° medio (ver variedad.py y variedad_7b_sm.py)."""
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
from variedad_8b import rq, sg


def p_cuad(r):
    a, b = r.randint(2, 5), r.randint(2, 7)
    return paso("M", nom(r), f"desarrolló $({a}x-{b})^2$ así:",
                [f"$({a}x)^2-2\\cdot{a}x\\cdot{b}+{b}^2$", f"$={a * a}x^2-{2 * a * b}x+{b * b}$", f"$={a * a}x^2+{b * b}-{2 * a * b}x$"], 3, "")


def p_cuad_mal(r):
    a, b = r.randint(2, 5), r.randint(2, 7)
    return paso("B", nom(r), f"desarrolló $({a}x+{b})^2$ así:",
                [f"$({a}x)^2+{b}^2$", f"$={a * a}x^2+{b * b}$", f"Resultado: ${a * a}x^2+{b * b}$"], 0, "falta el doble producto $2\\cdot" + f"{a}x\\cdot{b}$")


def p_fact(r):
    p, q_ = r.randint(2, 7), r.randint(2, 7)
    if p == q_:
        return None
    return paso("M", nom(r), f"factorizó $x^2-{p + q_}x+{p * q_}$ así:",
                [f"Busco dos números que multipliquen ${p * q_}$ y sumen $-{p + q_}$", f"Son $-{p}$ y $-{q_}$", f"$(x+{p})(x+{q_})$"],
                2, f"los números son negativos: $(x-{p})(x-{q_})$")


def p_sist(r):
    x, y = r.randint(1, 6), r.randint(1, 6)
    return paso("M", nom(r), f"resolvió $x+y={x + y}$, $x-y={x - y}$ por reducción:",
                [f"Sumando: $2x={2 * x}$", f"$x={x}$", f"Reemplazando: $y={x + y}+{x}={x + y + x}$"], 2, f"$y={x + y}-{x}={y}$")


def p_pot(r):
    b, m, k = r.randint(2, 5), r.randint(2, 4), r.randint(2, 4)
    return paso("M", nom(r), f"simplificó $\\dfrac{{({b}^{m})^{k}}}{{{b}^{{-2}}}}$ así:",
                [f"$({b}^{m})^{k}={b}^{{{m * k}}}$", f"$\\dfrac{{{b}^{{{m * k}}}}}{{{b}^{{-2}}}}={b}^{{{m * k - 2}}}$", f"Resultado: ${b}^{{{m * k - 2}}}$"],
                1, f"al dividir se restan los exponentes: ${m * k}-(-2)={m * k + 2}$")


def p_recta(r):
    m, x0, y0 = r.randint(2, 4), r.randint(1, 4), r.randint(1, 6)
    return paso("M", nom(r), f"buscó la recta de pendiente ${m}$ que pasa por $({x0},{y0})$:",
                [f"$y-{y0}={m}(x-{x0})$", f"$y-{y0}={m}x-{m * x0}$", f"$y={m}x-{m * x0 + y0}$"],
                2, f"al despejar se suma ${y0}$: $y={poli(m, y0 - m * x0)}$")


def p_prob(r):
    a, b = r.randint(3, 6), r.randint(3, 6)
    t = a + b
    return paso("A", nom(r), f"calculó la probabilidad de sacar dos rojas sin reposición de una bolsa con ${a}$ rojas y ${b}$ azules:",
                [f"Primera roja: $\\dfrac{{{a}}}{{{t}}}$", f"Segunda roja: $\\dfrac{{{a}}}{{{t}}}$", f"$P=\\dfrac{{{a}}}{{{t}}}\\cdot\\dfrac{{{a}}}{{{t}}}={rq(F(a * a, t * t))}$"],
                1, f"sin reposición quedan ${a - 1}$ rojas de ${t - 1}$")


def t_pnot(r):
    a = r.randint(2, 7)
    return iii_alts(r, iii("M", "Respecto de los productos notables:",
                           [f"$(x+{a})(x-{a})=x^2-{a * a}$", f"$(x-{a})^2=x^2-{a * a}$", f"$(x+{a})^2=x^2+{2 * a}x+{a * a}$"], (True, False, True)))


def t_fact(r):
    a = r.randint(2, 6)
    return iii_alts(r, iii("M", "¿Cuáles de las siguientes factorizaciones son correctas?",
                           [f"$x^2-{a * a}=(x+{a})(x-{a})$", f"$x^2+{a * a}=(x+{a})^2$", f"$x^3-{a ** 3}=(x-{a})(x^2+{a}x+{a * a})$"], (True, False, True)))


def t_pot(r):
    b = r.randint(2, 5)
    return iii_alts(r, iii("M", "Respecto de las potencias:", [f"${b}^{{-2}}=\\dfrac{{1}}{{{b * b}}}$", f"$(-{b})^{{0}}=-1$", f"$({b}^2)^3={b}^6$"],
                           (True, False, True)))


def t_sist(r):
    a, b = r.randint(1, 4), r.randint(1, 4)
    return iii_alts(r, iii("M", f"Respecto del sistema ${sg(a)}+{sg(b, 'y')}=5$, ${sg(2 * a)}+{sg(2 * b, 'y')}=10$:",
                           ["Tiene infinitas soluciones.", "Sus rectas son coincidentes.", "Tiene solución única."], (True, True, False)))


def t_recta(r):
    m, b = r.randint(2, 5), r.randint(1, 6)
    return iii_alts(r, iii("M", f"Respecto de la recta $y={m}x-{b}$:",
                           [f"Su pendiente es ${m}$.", f"Corta al eje $Y$ en $(0,-{b})$.", f"Es paralela a $y=-{m}x+1$."], (True, True, False)))


def t_prob(r):
    return iii_alts(r, iii("M", "Se lanza un dado. Sean $A$: «sale par» y $B$: «sale mayor que $4$»:",
                           ["$P(A)=\\dfrac{1}{2}$", "$P(A\\cap B)=\\dfrac{1}{6}$", "$P(A\\cup B)=P(A)+P(B)$"], (True, True, False)))


def t_sem(r):
    k = r.choice([2, 3])
    return iii_alts(r, iii("M", f"Dos figuras son semejantes con razón ${k}$:",
                           [f"Sus perímetros están en razón ${k}$.", f"Sus áreas están en razón ${k * k}$.", f"Sus áreas están en razón ${k}$."], (True, True, False)))


def t_cono(r):
    rr, h = r.randint(2, 5), r.randint(3, 9)
    return iii_alts(r, iii("M", f"Un cono y un cilindro tienen radio ${rr}$ y altura ${h}$:",
                           [f"El volumen del cilindro es ${rr * rr * h}\\pi$.", f"El volumen del cono es ${rq(F(rr * rr * h, 3))}\\pi$.",
                            "El cono tiene la mitad del volumen del cilindro."], (True, True, False)))


def c_cuad(r):
    a, k = r.randint(5, 12), r.randint(1, 3)
    return ("M", "Modelar", f"El lado de un terreno cuadrado de ${a}$ m aumenta en ${k}$ m. ¿En cuánto aumenta su área?",
            f"${2 * a * k + k * k}$ m$^2$", [(f"${k * k}$ m$^2$", "olvida el doble producto"), (f"${2 * a * k}$ m$^2$", "olvida el cuadrado del aumento"),
                                             (f"${4 * k}$ m$^2$", "calcula el aumento del perímetro")])


def c_sist(r):
    a, b = r.randint(5, 15), r.randint(5, 15)
    if a == b:
        return None
    return ("M", "Modelar", f"En un estacionamiento hay ${a + b}$ vehículos entre autos y motos, con ${4 * a + 2 * b}$ ruedas en total. ¿Cuántos autos hay?",
            f"${a}$", [(f"${b}$", "da la cantidad de motos"), (f"${(4 * a + 2 * b) // 4}$", "divide las ruedas por $4$"),
                       (f"${(a + b) // 2}$", "reparte por mitades")])


def c_hom(r):
    k, A = r.choice([2, 3]), r.randint(4, 12)
    return ("M", "Resolver problemas", f"Una foto de ${A}$ cm$^2$ se amplía al ${k * 100}\\%$ de su tamaño (cada lado por ${k}$). ¿Qué área tiene la ampliación?",
            f"${k * k * A}$ cm$^2$", [(f"${k * A}$ cm$^2$", "multiplica el área por la razón"), (f"${k ** 3 * A}$ cm$^2$", "usa el cubo de la razón"),
                                      (f"${A + k}$ cm$^2$", "suma la razón")])


def c_sombra(r):
    h, s, S = r.choice([(2, 3, 12), (1.5, 2, 10), (1.8, 1.2, 9)])
    x = h * S / s
    return ("M", "Resolver problemas", f"Una persona de ${d(h, 1)}$ m proyecta una sombra de ${d(s, 1)}$ m. A la misma hora un poste proyecta una sombra de ${S}$ m. ¿Cuánto mide el poste?",
            f"${d(x, 1)}$ m", [(f"${d(s * S / h, 1)}$ m", "invierte la proporción"), (f"${d(S + h - s, 1)}$ m", "suma y resta en vez de usar proporciones"),
                               (f"${d(h * S, 1)}$ m", "no divide por la sombra de la persona")])


def c_notcien(r):
    a, b = r.randint(2, 9), r.randint(2, 9)
    e1, e2 = r.randint(4, 8), r.randint(3, 7)
    p = a * b
    ok = (d(p / 10, 1), e1 + e2 + 1) if p >= 10 else (str(p), e1 + e2)
    return ("M", "Resolver problemas", f"¿Cuánto es $({a}\\cdot10^{e1})\\cdot({b}\\cdot10^{e2})$ en notación científica?",
            f"${ok[0]}\\cdot10^{{{ok[1]}}}$", [(f"${p}\\cdot10^{{{e1 * e2}}}$", "multiplica los exponentes"),
                                              (f"${p}\\cdot10^{{{e1 + e2}}}$" if p >= 10 else f"${p}\\cdot10^{{{e1 + e2 + 1}}}$", "mantisa fuera de rango o exponente mal ajustado"),
                                              (f"${a + b}\\cdot10^{{{e1 + e2}}}$", "suma las mantisas")])


def c_prob(r):
    p = r.choice([F(3, 5), F(7, 10), F(4, 5)])
    return ("A", "Resolver problemas", f"Un arquero ataja un penal con probabilidad ${rq(1 - p)}$. ¿Cuál es la probabilidad de que ataje al menos uno de dos penales?",
            f"${rq(1 - p * p)}$", [(f"${rq((1 - p) ** 2)}$", "calcula atajar ambos"), (f"${rq(2 * (1 - p))}$", "suma las probabilidades"),
                                   (f"${rq(p * p)}$", "calcula no atajar ninguno")])


PLANTILLAS = {
    "1M-ALG-PNOT-04": [p_cuad, p_cuad_mal, c_cuad], "1M-ALG-PNOT-05": [t_pnot],
    "1M-ALG-FACT-06": [p_fact], "1M-ALG-FACT-05": [t_fact],
    "1M-ALG-SIST-06": [p_sist], "1M-ALG-SIST-02": [t_sist], "1M-ALG-SIST-07": [c_sist],
    "1M-NUM-POT-08": [p_pot], "1M-NUM-POT-05": [t_pot], "1M-NUM-POT-11": [c_notcien],
    "1M-ALG-RECTA-05": [p_recta], "1M-ALG-RECTA-04": [t_recta],
    "1M-EST-PROB-04": [p_prob], "1M-EST-PROB-02": [t_prob], "1M-EST-PROB-05": [c_prob],
    "1M-GEO-SEM-02": [t_sem], "1M-GEO-SEM-07": [c_sombra], "1M-GEO-HOM-04": [c_hom], "1M-GEO-CONO-05": [t_cono],
}
