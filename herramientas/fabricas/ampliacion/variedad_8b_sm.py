"""variedad_8b_sm.py · Preguntas de alternativas de variedad para 8° básico (ver variedad.py y variedad_7b_sm.py)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math
from fractions import Fraction as F

from completar_20_plantillas import d, n, par
from variedad_7b_sm import iii, iii_alts, nom, paso
from variedad_8b import rq


# ------------------------------------------------------------------ ¿en qué paso está el error?
def p_ecu(r):
    a, b, x = r.randint(2, 6), r.randint(2, 9), r.randint(1, 8)
    c = a * x + b
    return paso("B", nom(r), f"resolvió ${a}x+{b}={c}$ así:",
                [f"${a}x={c}+{b}$", f"${a}x={c + b}$", f"$x={rq(F(c + b, a))}$"], 0, f"debía restar ${b}$ a ambos lados")


def p_ecu_par(r):
    a, b, c, x = r.randint(2, 5), r.randint(2, 6), r.randint(1, 9), r.randint(1, 6)
    rhs = a * (x - b) + c
    return paso("M", nom(r), f"resolvió ${a}(x-{b})+{c}={rhs}$ así:",
                [f"${a}x-{a * b}+{c}={rhs}$", f"${a}x={rhs}+{a * b}-{c}$", f"$x={rq(F(rhs + a * b + c, a))}$"],
                2, f"${rhs}+{a * b}-{c}={rhs + a * b - c}$, así que $x={rq(F(rhs + a * b - c, a))}$")


def p_inec(r):
    a, b = r.randint(2, 5), r.randint(1, 9)
    c = b - a * r.randint(1, 4)
    return paso("M", nom(r), f"resolvió $-{a}x+{b}\\le{c}$ así:",
                [f"$-{a}x\\le{c}-{b}$", f"$-{a}x\\le{c - b}$", f"$x\\le{rq(F(c - b, -a))}$"],
                2, "al dividir por un número negativo cambia el sentido de la desigualdad")


def p_pot(r):
    b, m, k, j = r.randint(2, 5), r.randint(3, 6), r.randint(2, 4), r.randint(2, 5)
    return paso("M", nom(r), f"simplificó $\\dfrac{{{b}^{m}\\cdot{b}^{k}}}{{{b}^{j}}}$ así:",
                [f"${b}^{m}\\cdot{b}^{k}={b}^{{{m * k}}}$", f"$\\dfrac{{{b}^{{{m * k}}}}}{{{b}^{j}}}={b}^{{{m * k - j}}}$", f"Resultado: ${b}^{{{m * k - j}}}$"],
                0, f"al multiplicar potencias de igual base se suman los exponentes (${b}^{{{m + k}}}$)")


def p_porc(r):
    a, b = r.choice([(20, 20), (10, 10), (25, 20), (30, 10)])
    pr = r.randint(10, 40) * 1000
    return paso("A", nom(r), f"calculó el precio de un artículo de $\\${n(pr)}$ que sube un ${a}\\%$ y después baja un ${b}\\%$:",
                [f"Factor de subida: ${d(1 + a / 100, 2)}$; factor de bajada: ${d(1 - b / 100, 2)}$",
                 f"Variación total: ${a}\\%-{b}\\%={a - b}\\%$", f"Precio final: $\\${n(pr * (100 + a - b) // 100)}$"],
                1, "los factores se multiplican; no se restan los porcentajes")


def p_pit(r):
    a, b, c = r.choice([(6, 8, 10), (5, 12, 13), (8, 15, 17), (9, 12, 15)])
    return paso("M", nom(r), f"calculó un cateto de un triángulo rectángulo con hipotenusa ${c}$ y el otro cateto ${a}$:",
                [f"$x^2+{a}^2={c}^2$", f"$x^2={c * c}+{a * a}$", f"$x=\\sqrt{{{c * c + a * a}}}$"],
                1, f"se debe restar: $x^2={c * c}-{a * a}={b * b}$")


def p_raiz(r):
    a, b = r.choice([(9, 16), (36, 64), (16, 9), (25, 144)])
    return paso("M", nom(r), f"calculó $\\sqrt{{{a}}}+\\sqrt{{{b}}}$ así:",
                [f"$\\sqrt{{{a}}}+\\sqrt{{{b}}}=\\sqrt{{{a}+{b}}}$", f"$=\\sqrt{{{a + b}}}$", f"$={d(math.sqrt(a + b), 1)}$"],
                0, "la suma de raíces no es la raíz de la suma")


def p_ent(r):
    a, b, c = -r.randint(2, 6), r.randint(2, 6), -r.randint(2, 5)
    return paso("B", nom(r), f"calculó $({a})\\cdot{b}\\cdot({c})$ así:",
                [f"$({a})\\cdot{b}={a * b}$", f"$({a * b})\\cdot({c})={a * b * c}$", f"Resultado: ${a * b * c}$"], 3, "")


def p_afin(r):
    x1, y1, x2, y2 = 1, r.randint(1, 5), 3, r.randint(6, 12)
    m = F(y2 - y1, x2 - x1)
    return paso("M", nom(r), f"calculó la pendiente de la recta que pasa por $({x1},{y1})$ y $({x2},{y2})$:",
                [f"$m=\\dfrac{{x_2-x_1}}{{y_2-y_1}}$", f"$m=\\dfrac{{{x2}-{x1}}}{{{y2}-{y1}}}$", f"$m={rq(F(x2 - x1, y2 - y1))}$"],
                0, "la pendiente es la variación de $y$ sobre la variación de $x$")


# ------------------------------------------------------------------ afirmaciones I, II y III
def t_ent(r):
    a, b = -r.randint(2, 9), -r.randint(2, 9)
    return iii_alts(r, iii("M", f"Si $a={a}$ y $b={b}$:", [f"$a\\cdot b={a * b}$", f"$a:b>0$", f"$a+b={abs(a + b)}$"], (True, True, False)))


def t_pot(r):
    b = r.randint(2, 5)
    return iii_alts(r, iii("M", "Respecto de las potencias:", [f"$(-{b})^2={b * b}$", f"$-{b}^2={b * b}$", f"${b}^3\\cdot{b}^2={b}^5$"],
                           (True, False, True)))


def t_raiz(r):
    a = r.randint(4, 12)
    return iii_alts(r, iii("M", "Respecto de las raíces cuadradas:", [f"$\\sqrt{{{a * a}}}={a}$", f"$\\sqrt{{{a * a + 1}}}$ está entre ${a}$ y ${a + 1}$",
                                                                    f"$\\sqrt{{{a * a * 4}}}={4 * a}$"], (True, True, False)))


def t_porc(r):
    p = r.choice([10, 20, 25])
    return iii_alts(r, iii("M", "Respecto de las variaciones porcentuales:",
                           [f"Aumentar un ${p}\\%$ es multiplicar por ${d(1 + p / 100, 2)}$.",
                            f"Disminuir un ${p}\\%$ es multiplicar por ${d(p / 100, 2)}$.",
                            f"Subir un ${p}\\%$ y luego bajar un ${p}\\%$ deja el precio igual."], (True, False, False)))


def t_afin(r):
    m, b = -r.randint(2, 5), r.randint(1, 8)
    return iii_alts(r, iii("M", f"Respecto de la función $f(x)={b}{m}x$:",
                           ["Es decreciente.", f"Corta al eje $Y$ en $(0,{b})$.", f"Su pendiente es ${b}$."], (True, True, False)))


def t_inec(r):
    a = r.randint(1, 6)
    return iii_alts(r, iii("M", f"Respecto de la inecuación $x\\ge{a}$:",
                           [f"$x={a}$ es solución.", f"Su solución es el intervalo $]{a},+\\infty[$.", f"$x={a + 3}$ es solución."], (True, False, True)))


def t_pit(r):
    a, b, c = r.choice([(5, 6, 8), (6, 8, 10), (7, 24, 25), (4, 5, 7)])
    rect = a * a + b * b == c * c
    return iii_alts(r, iii("M", f"Respecto de un triángulo de lados ${a}$, ${b}$ y ${c}$ cm:",
                           ["Es un triángulo rectángulo.", f"El lado mayor mide ${c}$ cm.", f"Su perímetro es ${a + b + c + 1}$ cm."],
                           (rect, True, False)))


def t_pris(r):
    k = r.randint(3, 7)
    return iii_alts(r, iii("M", f"Respecto de un prisma de base con ${k}$ lados:",
                           [f"Tiene ${k + 2}$ caras.", f"Tiene ${2 * k}$ vértices.", f"Tiene ${2 * k}$ aristas."], (True, True, False)))


def t_comb(r):
    a, b = r.randint(2, 5), r.randint(2, 5)
    return iii_alts(r, iii("M", f"Un menú tiene ${a}$ entradas y ${b}$ fondos:",
                           [f"Hay ${a * b}$ formas de elegir una entrada y un fondo.", f"Hay ${a + b}$ formas de elegir solo un plato (entrada o fondo).",
                            f"Hay ${a * b * 2}$ formas de elegir una entrada y un fondo."], (True, True, False)))


def t_iso(r):
    x, y = r.randint(1, 6), r.randint(1, 6)
    if x == y:
        return None
    return iii_alts(r, iii("M", f"Respecto del punto $P({x},{y})$:",
                           [f"Su simétrico respecto del origen es $({-x},{-y})$.", f"Al rotarlo $90^\\circ$ antihorario en torno al origen queda en $({-y},{x})$.",
                            f"Al trasladarlo según $(-{x},0)$ queda en el eje $X$."], (True, True, False)))


# ------------------------------------------------------------------ contexto con distractores de errores típicos
def c_iva(r):
    neto = r.randint(10, 60) * 1000
    return ("M", "Resolver problemas", f"Un producto vale $\\${n(neto)}$ más IVA ($19\\%$). ¿Cuánto se paga?",
            f"$\\${n(neto * 119 // 100)}$", [(f"$\\${n(neto * 19 // 100)}$", "da solo el IVA"), (f"$\\${n(neto + 19)}$", "suma $19$ pesos"),
                                              (f"$\\${n(neto * 81 // 100)}$", "descuenta el IVA")])


def c_var(r):
    a, b = r.choice([(800, 1000), (1200, 1500), (2000, 2500), (1500, 1800)])
    return ("M", "Resolver problemas", f"El pasaje en micro subió de $\\${n(a)}$ a $\\${n(b)}$. ¿En qué porcentaje subió?",
            f"${d(100 * (b - a) / a, 1)}\\%$", [(f"${d(100 * (b - a) / b, 1)}\\%$", "divide por el valor final"),
                                              (f"${b - a}\\%$", "toma la diferencia en pesos como porcentaje"),
                                              (f"${d(100 * b / a, 1)}\\%$", "no resta el $100\\%$ inicial")])


def c_inicial(r):
    p = r.choice([20, 25, 40])
    o = r.randint(8, 30) * 1000
    f = o * (100 - p) // 100
    return ("A", "Resolver problemas", f"Con ${p}\\%$ de descuento se pagan $\\${n(f)}$. ¿Cuál era el precio original?",
            f"$\\${n(o)}$", [(f"$\\${n(round(f * (100 + p) / 100))}$", f"suma el ${p}\\%$ al precio con descuento"),
                             (f"$\\${n(f + p * 100)}$", f"suma ${p}$ cientos"), (f"$\\${n(round(f * p / 100))}$", f"calcula el ${p}\\%$ del precio pagado")])


def c_ecu(r):
    x = r.randint(8, 25)
    return ("M", "Modelar", f"La suma de tres números consecutivos es ${3 * x + 3}$. ¿Cuál es el mayor?",
            f"${x + 2}$", [(f"${x}$", "da el menor"), (f"${x + 1}$", "da el del medio"), (f"${x + 3}$", "suma mal al plantear")])


def c_afin(r):
    f, p = r.randint(5, 15) * 100, r.randint(5, 12) * 100
    x = r.randint(5, 15)
    return ("M", "Modelar", f"Una gasfitería cobra $\\${n(f * 10)}$ por la visita y $\\${n(p * 10)}$ por hora de trabajo. "
                            f"¿Cuál función representa el costo $C$ de $x$ horas?",
            f"$C(x)={n(p * 10)}x+{n(f * 10)}$", [(f"$C(x)={n(f * 10)}x+{n(p * 10)}$", "intercambia pendiente y coeficiente de posición"),
                                                 (f"$C(x)={n((f + p) * 10)}x$", "suma ambos cobros por hora"),
                                                 (f"$C(x)={n(p * 10)}x$", "olvida el costo de la visita")])


def c_inec(r):
    s, p = r.randint(10, 20) * 1000, r.choice([2500, 3200, 3500, 2700])
    k = s // p
    return ("M", "Resolver problemas", f"Con $\\${n(s)}$, ¿cuántas entradas de $\\${n(p)}$ se pueden comprar como máximo?",
            f"${k}$", [(f"${k + 1}$", "aproxima hacia arriba"), (f"${d(s / p, 1)}$", "da el cociente decimal"),
                       (f"${k - 1}$", "se queda corto") if k > 1 else ("$0$", "se queda corto")])


def c_pit(r):
    a, b = r.choice([(6, 8), (9, 12), (12, 16), (5, 12)])
    c = int(math.hypot(a, b))
    return ("M", "Resolver problemas", f"Un poste de ${b}$ m se afirma con un cable desde su punta hasta un punto del suelo a ${a}$ m de su base. "
                                       f"¿Cuánto mide el cable?",
            f"${c}$ m", [(f"${a + b}$ m", "suma los catetos"), (f"$\\sqrt{{{b * b - a * a}}}$ m", "resta los cuadrados"),
                         (f"${a * a + b * b}$ m", "olvida sacar la raíz")])


def c_cil(r):
    rr, h = r.randint(2, 6), r.randint(5, 15)
    return ("M", "Resolver problemas", f"Un tarro cilíndrico tiene ${rr}$ cm de radio y ${h}$ cm de alto. ¿Cuál es su volumen?",
            f"${rr * rr * h}\\pi$ cm$^3$", [(f"${2 * rr * h}\\pi$ cm$^3$", "calcula el área lateral"), (f"${2 * rr * rr * h}\\pi$ cm$^3$", "multiplica por $2$ sin razón"),
                                            (f"${rr * h}\\pi$ cm$^3$", "no eleva el radio al cuadrado")])


def c_litros(r):
    a, b, c = r.randint(3, 8) * 10, r.randint(2, 5) * 10, r.randint(2, 5) * 10
    v = a * b * c
    return ("M", "Resolver problemas", f"¿Cuántos litros caben en un estanque de ${a}$ cm $\\times$ ${b}$ cm $\\times$ ${c}$ cm?",
            f"${d(v / 1000, 1)}$ L", [(f"${n(v)}$ L", "no convierte cm$^3$ a litros"), (f"${d(v / 100, 1)}$ L", "divide por $100$"),
                                       (f"${a + b + c}$ L", "suma las medidas")])


def c_prob(r):
    a = r.randint(1, 4)
    return ("M", "Resolver problemas", f"Se lanzan una moneda y un dado. ¿Cuál es la probabilidad de obtener sello y un número menor o igual que ${a}$?",
            f"${rq(F(a, 12))}$", [(f"${rq(F(1, 2) + F(a, 6))}$", "suma las probabilidades"), (f"${rq(F(a, 6))}$", "ignora la moneda"),
                                  (f"$\\dfrac{{{a + 1}}}{{8}}$", "cuenta mal los casos totales")])


def c_conteo(r):
    k = r.randint(3, 4)
    return ("B", "Resolver problemas", f"¿Cuántas patentes distintas de ${k}$ dígitos ($0$ al $9$, pueden repetirse) se pueden formar?",
            f"${n(10 ** k)}$", [(f"${10 * k}$", "multiplica $10$ por la cantidad de dígitos"), (f"${n(math.perm(10, k))}$", "no permite repetir"),
                                (f"${n(9 ** k)}$", "no considera el $0$")])


def c_mult_ent(r):
    b, k = r.randint(2, 6), r.randint(3, 9)
    return ("B", "Resolver problemas", f"Un submarino baja ${b}$ m cada minuto desde la superficie. ¿En qué posición está después de ${k}$ minutos?",
            f"${-b * k}$ m", [(f"${b * k}$ m", "olvida que está bajo el nivel del mar"), (f"${-b - k}$ m", "suma en vez de multiplicar"),
                              (f"${-b}$ m", "considera solo un minuto")])


PLANTILLAS = {
    "8B-ALG-ECU-01": [p_ecu], "8B-ALG-ECU-02": [p_ecu_par], "8B-ALG-ECU-05": [c_ecu],
    "8B-ALG-INEC-03": [p_inec], "8B-ALG-INEC-02": [t_inec], "8B-ALG-INEC-05": [c_inec],
    "8B-ALG-AFIN-07": [p_afin], "8B-ALG-AFIN-03": [t_afin], "8B-ALG-AFIN-08": [c_afin],
    "8B-NUM-POT-05": [p_pot], "8B-NUM-POT-01": [t_pot],
    "8B-NUM-PORC-08": [p_porc], "8B-NUM-PORC-01": [t_porc], "8B-NUM-PORC-07": [c_iva], "8B-NUM-PORC-05": [c_var], "8B-NUM-PORC-06": [c_inicial],
    "8B-NUM-RAIZ-09": [p_raiz], "8B-NUM-RAIZ-05": [t_raiz],
    "8B-NUM-ENT-04": [p_ent], "8B-NUM-ENT-05": [t_ent], "8B-NUM-ENT-01": [c_mult_ent],
    "8B-GEO-PIT-03": [p_pit], "8B-GEO-PIT-04": [t_pit], "8B-GEO-PIT-07": [c_pit],
    "8B-GEO-PRIS-01": [t_pris], "8B-GEO-PRIS-06": [c_cil], "8B-GEO-PRIS-03": [c_litros],
    "8B-GEO-ISO-05": [t_iso],
    "8B-EST-COMB-04": [t_comb], "8B-EST-COMB-05": [c_prob], "8B-EST-COMB-03": [c_conteo],
}
