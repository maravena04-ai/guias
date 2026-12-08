"""variedad_7b_sm.py · Preguntas de alternativas de variedad para 7° básico (ver variedad.py).

Tres tipos:
- paso(...)   «¿En qué paso está el error?»: alternativas en orden fijo (paso 1, 2, 3, sin error).
- iii(...)    afirmaciones I, II y III: alternativas en orden fijo.
- contexto    problema con cuatro alternativas; los distractores salen de errores típicos y se sortea su orden.
Las plantillas de orden fijo devuelven (dif, hab, enunciado, alternativas, índice_correcta, {índice: error})."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math
from fractions import Fraction as F

from completar_20_plantillas import d, n
from variedad_7b import NOM, fx, mcd, mcm

NL = "\\newline "
PASOS = ["En el paso 1", "En el paso 2", "En el paso 3", "No cometió errores"]
COMB = ["Solo I", "Solo II", "Solo III", "Solo I y II", "Solo I y III", "Solo II y III", "I, II y III"]


def nom(r):
    return r.choice(NOM)


def paso(dif, quien, tarea, pasos, malo, causa):
    """pasos: tres textos; malo: índice (0, 1, 2) del primer paso con error."""
    enun = f"{quien} {tarea}" + "".join(f"{NL}Paso {k + 1}: {p}" for k, p in enumerate(pasos)) + f"{NL}¿En qué paso cometió el primer error?"
    if malo == 3:
        errores = {k: "el procedimiento está correcto" for k in range(3)}
    else:
        errores = {k: (f"el error está en el paso {malo + 1}: {causa}" if k != 3 else "no detecta el error")
                   for k in range(4) if k != malo}
    return (dif, "Argumentar", enun, PASOS, malo, errores)


def iii(dif, intro, afirm, verdad):
    """afirm: tres afirmaciones; verdad: tupla de booleanos. Se eligen 4 combinaciones que incluyen la correcta."""
    ok = ["I" * 1, "II", "III"]
    sel = [ok[k] for k in range(3) if verdad[k]]
    if not sel:
        return None
    clave = {("I",): 0, ("II",): 1, ("III",): 2, ("I", "II"): 3, ("I", "III"): 4, ("II", "III"): 5, ("I", "II", "III"): 6}[tuple(sel)]
    enun = intro + "".join(f"{NL}{ok[k]}) {a}" for k, a in enumerate(afirm)) + f"{NL}¿Cuál(es) es (son) verdadera(s)?"
    return (dif, "Argumentar", enun, clave)


def iii_alts(r, c):
    """Convierte la salida de iii en alternativas de orden fijo con 4 combinaciones."""
    dif, hab, enun, clave = c
    otras = [k for k in range(7) if k != clave]
    r.shuffle(otras)
    idx = sorted([clave] + otras[:3])
    alts = [COMB[k] for k in idx]
    return (dif, hab, enun, alts, idx.index(clave),
            {i: "considera verdadera una afirmación falsa o descarta una verdadera" for i in range(4) if idx[i] != clave})


# ------------------------------------------------------------------ paso: dónde está el error
def p_mcm(r):
    a, b = r.choice([(12, 18), (8, 12), (10, 15), (18, 24)])
    q = nom(r)
    fa = {12: "2^2\\cdot3", 18: "2\\cdot3^2", 8: "2^3", 10: "2\\cdot5", 15: "3\\cdot5", 24: "2^3\\cdot3"}
    mal = mcd(a, b)
    return paso("M", q, f"calculó el m.c.m. de ${a}$ y ${b}$ así:",
                [f"${a}={fa[a]}$", f"${b}={fa[b]}$", f"m.c.m. = factores comunes con menor exponente $={mal}$"],
                2, f"eso da el MCD; el m.c.m. usa todos los factores con su mayor exponente ($={mcm(a, b)}$)")


def p_frac_suma(r):
    a, b, c, e = r.choice([(1, 4), (3, 4), (2, 3)]) + r.choice([(1, 6), (5, 6), (1, 2)])
    if b == e:
        return None
    m = mcm(b, e)
    q = nom(r)
    return paso("M", q, f"sumó $\\dfrac{{{a}}}{{{b}}}+\\dfrac{{{c}}}{{{e}}}$ así:",
                [f"m.c.m.$({b},{e})={m}$", f"$\\dfrac{{{a * m // b}}}{{{m}}}+\\dfrac{{{c * m // e}}}{{{m}}}$",
                 f"$=\\dfrac{{{a * m // b + c * m // e}}}{{{2 * m}}}$"],
                2, "con igual denominador se suman los numeradores y se conserva el denominador")


def p_ent(r):
    a, b, c = r.randint(3, 9), r.randint(2, 8), r.randint(2, 8)
    q = nom(r)
    return paso("M", q, f"calculó ${a}-({b}-{c})$ así:",
                [f"${a}-({b}-{c})$", f"$={a}-{b}-{c}$", f"$={a - b - c}$"],
                1, "al quitar un paréntesis precedido de $-$ cambian los signos interiores")


def p_porc(r):
    pr = r.randint(10, 40) * 1000
    p = r.choice([10, 20, 25])
    q = nom(r)
    return paso("M", q, f"calculó el precio de un artículo de $\\${n(pr)}$ que sube un ${p}\\%$ y luego baja un ${p}\\%$:",
                [f"Sube: ${n(pr)}+{n(pr * p // 100)}={n(pr * (100 + p) // 100)}$",
                 f"Baja: ${n(pr * (100 + p) // 100)}-{n(pr * p // 100)}={n(pr)}$", f"Precio final: $\\${n(pr)}$"],
                1, f"el descuento es el ${p}\\%$ del nuevo precio, no del original")


def p_expr(r):
    a, b, c = r.randint(2, 6), r.randint(2, 6), r.randint(2, 6)
    q = nom(r)
    return paso("B", q, f"redujo ${a}x+{b}+{c}x$ así:",
                [f"${a}x+{c}x+{b}$", f"$=({a}+{c})x+{b}$", f"$={a + c + b}x$"],
                2, "solo se suman términos semejantes; el número no se junta con $x$")


def p_ecu(r):
    a, b = r.randint(2, 5), r.randint(3, 12)
    x = r.randint(2, 6)
    c = a * x + b
    q = nom(r)
    return paso("M", q, f"resolvió ${a}x+{b}={c}$ así:",
                [f"${a}x={c}+{b}$", f"${a}x={c + b}$", f"$x={fx(F(c + b, a))}$"],
                0, f"se debe restar ${b}$ a ambos lados")


def p_media(r):
    xs = [r.randint(3, 9) for _ in range(5)]
    q = nom(r)
    return paso("B", q, f"calculó la media de ${', '.join(map(str, xs))}$ así:",
                [f"Suma: ${'+'.join(map(str, xs))}={sum(xs)}$", "Cantidad de datos: $5$", f"Media: ${sum(xs)}:5={d(sum(xs) / 5, 1)}$"],
                3, "")


def p_area(r):
    b, h = r.randint(4, 12), r.randint(3, 9)
    q = nom(r)
    return paso("B", q, f"calculó el área de un triángulo de base ${b}$ cm y altura ${h}$ cm:",
                ["Fórmula: $A=\\dfrac{b\\cdot h}{2}$", f"$A=\\dfrac{{{b}\\cdot{h}}}{{2}}$", f"$A={b * h}$ cm$^2$"],
                2, "olvidó dividir por $2$")


def p_prop(r):
    p_, dd = r.choice([(3, 12), (4, 15), (6, 10)])
    q = nom(r)
    return paso("M", q, f"resolvió: «${p_}$ pintores pintan una casa en ${dd}$ días; ¿cuánto tardan ${2 * p_}$ pintores?»",
                ["Más pintores, más días: es proporcionalidad directa.", f"$\\dfrac{{{p_}}}{{{dd}}}=\\dfrac{{{2 * p_}}}{{x}}$",
                 f"$x={2 * dd}$ días"],
                0, "es proporcionalidad inversa: más pintores, menos días")


# ------------------------------------------------------------------ iii: afirmaciones I, II y III
def t_div2(r):
    a = r.choice([12, 18, 20, 30])
    divs = [k for k in range(1, a + 1) if a % k == 0]
    m = r.choice([4, 7])
    return iii_alts(r, iii("M", f"Respecto del número ${a}$:",
                           [f"Tiene ${len(divs)}$ divisores.", f"Es múltiplo de ${m}$.", "Es un número compuesto."],
                           (True, a % m == 0, True)))


def t_ent(r):
    a, b = -r.randint(2, 9), r.randint(2, 9)
    return iii_alts(r, iii("M", f"Si $a={a}$ y $b={b}$:",
                           [f"$a+b={a + b}$", f"$a-b={a + b}$", f"$|a|>b$"], (True, False, -a > b)))


def t_frac(r):
    a, b = r.choice([(2, 3), (3, 4), (3, 5), (5, 6)])
    return iii_alts(r, iii("M", f"Respecto de la fracción $\\dfrac{{{a}}}{{{b}}}$:",
                           [f"Es equivalente a $\\dfrac{{{2 * a}}}{{{2 * b}}}$.", f"Es mayor que $\\dfrac{{1}}{{2}}$.",
                            f"Su expresión decimal es ${a}{{,}}{b}$."], (True, F(a, b) > F(1, 2), False)))


def t_porc(r):
    t = r.randint(2, 9) * 40
    return iii_alts(r, iii("M", f"Respecto de ${t}$:",
                           [f"El $25\\%$ es ${t // 4}$.", f"El $10\\%$ es ${t // 10}$.", f"El $150\\%$ es ${t + t // 4}$."],
                           (True, t % 10 == 0, t + t // 4 == t * 3 // 2)))


def t_pot(r):
    a, b = r.randint(2, 5), r.randint(2, 4)
    return iii_alts(r, iii("M", "Respecto de las potencias de base $10$:",
                           [f"$10^{a}\\cdot10^{b}=10^{{{a + b}}}$", "$10^0=0$", f"$10^{a}={n(10 ** a)}$"],
                           (True, False, True)))


def t_expr(r):
    a, b = r.randint(2, 6), r.randint(2, 6)
    return iii_alts(r, iii("M", "Respecto de las expresiones algebraicas:",
                           [f"${a}x+{b}x={a + b}x$", f"${a}x\\cdot{b}x={a * b}x$", f"El grado de $x^{a}y^{b}$ es ${a + b}$."],
                           (True, False, True)))


def t_prop(r):
    k = r.randint(2, 6)
    return iii_alts(r, iii("M", "Respecto de la proporcionalidad:",
                           ["Si se duplica la velocidad, el tiempo de un mismo viaje se reduce a la mitad.",
                            f"En una proporcionalidad directa, el cociente entre las variables es constante.",
                            f"Si ${k}$ cuadernos cuestan $\\${n(k * 1000)}$, entonces ${2 * k}$ cuadernos cuestan $\\${n(k * 1000 + 1000)}$."],
                           (True, True, False)))


def t_mtc(r):
    m = r.randint(3, 6)
    xs = [m, m, m + 2, m + 4, m + 6]
    return iii_alts(r, iii("M", f"Para los datos ${', '.join(map(str, xs))}$:",
                           [f"La moda es ${m}$.", f"La mediana es ${m + 2}$.", f"El rango es ${m + 6}$."],
                           (True, True, False)))


def t_prob(r):
    a, b = r.randint(2, 5), r.randint(3, 7)
    return iii_alts(r, iii("M", f"Una bolsa tiene ${a}$ bolitas rojas y ${b}$ azules. Se saca una al azar:",
                           [f"$P(\\text{{roja}})=\\dfrac{{{a}}}{{{a + b}}}$", f"$P(\\text{{roja}})+P(\\text{{azul}})=1$",
                            "Es más probable sacar roja que azul."], (True, True, a > b)))


def t_tri(r):
    a, b = r.randint(3, 7), r.randint(3, 7)
    c = r.choice([a + b, a + b - 1, abs(a - b) + 1])
    return iii_alts(r, iii("M", "Respecto de los triángulos:",
                           ["La suma de sus ángulos interiores es $180^\\circ$.",
                            f"Se puede construir un triángulo de lados ${a}$, ${b}$ y ${c}$ cm.",
                            "Un triángulo puede tener dos ángulos rectos."],
                           (True, c < a + b and c > abs(a - b), False)))


def t_ang(r):
    a = r.randint(20, 70)
    return iii_alts(r, iii("M", f"Respecto de un ángulo de ${a}^\\circ$:",
                           [f"Su complemento mide ${90 - a}^\\circ$.", f"Su suplemento mide ${180 - a}^\\circ$.",
                            "Es un ángulo obtuso."], (True, True, False)))


def t_cart(r):
    x, y = -r.randint(1, 7), r.randint(1, 7)
    return iii_alts(r, iii("M", f"Respecto del punto $P({x},{y})$:",
                           ["Está en el segundo cuadrante.", f"Su reflejo respecto del eje $Y$ es $({-x},{y})$.",
                            f"Su reflejo respecto del eje $X$ es $({-x},{-y})$."], (True, True, False)))


# ------------------------------------------------------------------ contexto con distractores de errores típicos
def c_mcm(r):
    a, b = r.choice([(12, 18), (8, 12), (10, 15), (6, 8)])
    return ("M", "Resolver problemas",
            f"Una micro pasa cada ${a}$ minutos y otra cada ${b}$ minutos. Si pasan juntas a las $7{{:}}00$, ¿cuántos "
            f"minutos después vuelven a coincidir?",
            f"${mcm(a, b)}$", [(f"${mcd(a, b)}$", "usa el MCD"), (f"${a * b}$", "multiplica sin buscar el menor"),
                               (f"${a + b}$", "suma los tiempos")])


def c_mcd(r):
    a, b = r.choice([(24, 36), (30, 45), (40, 60), (18, 27)])
    return ("M", "Resolver problemas",
            f"Se tienen ${a}$ manzanas y ${b}$ peras para armar bolsas iguales sin que sobre fruta. ¿Cuántas bolsas, como máximo?",
            f"${mcd(a, b)}$", [(f"${mcm(a, b)}$", "usa el m.c.m."), (f"${a + b}$", "suma las frutas"),
                               (f"${b - a}$", "resta las cantidades")])


def c_ent(r):
    t1, t2 = -r.randint(3, 9), r.randint(4, 15)
    return ("B", "Resolver problemas",
            f"En Coyhaique la temperatura subió de ${t1}\\,^\\circ$C a ${t2}\\,^\\circ$C. ¿Cuántos grados subió?",
            f"${t2 - t1}\\,^\\circ$C", [(f"${t2 + t1}\\,^\\circ$C", "resta el valor absoluto"),
                                        (f"${t1 - t2}\\,^\\circ$C", "resta en orden inverso"),
                                        (f"${-t1}\\,^\\circ$C", "toma solo la temperatura inicial")])


def c_frac(r):
    a, b, c, e = r.choice([(1, 3), (1, 4)]) + r.choice([(2, 5), (1, 6), (3, 8)])
    rest = 1 - F(a, b) - F(c, e)
    return ("M", "Resolver problemas",
            f"{nom(r)} gasta $\\dfrac{{{a}}}{{{b}}}$ de su mesada en transporte y $\\dfrac{{{c}}}{{{e}}}$ en colaciones. "
            f"¿Qué fracción de la mesada le queda?",
            f"${fx(rest)}$", [(f"${fx(F(a, b) + F(c, e))}$", "calcula lo gastado, no lo que queda"),
                              (f"$\\dfrac{{{b + e - a - c}}}{{{b + e}}}$", "suma numeradores y denominadores"),
                              (f"${fx(1 - F(a + c, b * e))}$", "multiplica denominadores sin amplificar")])


def c_porc(r):
    pr = r.randint(10, 50) * 1000
    p = r.choice([15, 20, 25, 30])
    return ("M", "Resolver problemas",
            f"Un polerón cuesta $\\${n(pr)}$ y tiene ${p}\\%$ de descuento. ¿Cuánto se paga?",
            f"$\\${n(pr * (100 - p) // 100)}$", [(f"$\\${n(pr * p // 100)}$", "da el descuento, no el precio final"),
                                                (f"$\\${n(pr - p * 100)}$", f"resta ${p}$ cientos"),
                                                (f"$\\${n(pr * (100 + p) // 100)}$", "suma el porcentaje")])


def c_porc_total(r):
    p, x = r.choice([(20, 30), (25, 40), (40, 60), (15, 30)])
    return ("M", "Resolver problemas",
            f"En un curso, ${x}$ estudiantes son el ${p}\\%$ del total del nivel. ¿Cuántos estudiantes tiene el nivel?",
            f"${x * 100 // p}$", [(f"${d(p * x / 100)}$", f"calcula el ${p}\\%$ de ${x}$"),
                                   (f"${x + p}$", "suma el porcentaje"), (f"${x * p}$", "multiplica sin dividir por $100$")])


def c_prop_inv(r):
    v, t = r.choice([(60, 3), (80, 3), (90, 2), (50, 4)])
    v2 = r.choice([x for x in (40, 60, 80, 100, 120) if (v * t) % x == 0 and x != v] or [None])
    if not v2:
        return None
    return ("M", "Resolver problemas",
            f"Un viaje dura ${t}$ horas a ${v}$ km/h. ¿Cuántas horas dura a ${v2}$ km/h?",
            f"${d(v * t / v2, 2)}$", [(f"${d(v2 * t / v, 2)}$", "usa proporcionalidad directa"),
                                      (f"${d(t + (v - v2) / 10, 2)}$" if t + (v - v2) / 10 > 0 else "$1$", "cambia el tiempo en lo mismo que la velocidad"),
                                      (f"${d(v * t / v2 + 1, 2)}$", "error al despejar")])


def c_media(r):
    ns = [r.randint(40, 65) / 10 for _ in range(3)]
    need = round(20 - sum(ns), 1)
    if not 1 <= need <= 7:
        return None
    nt = lambda x: f"{x:.1f}".replace(".", "{,}")
    return ("A", "Resolver problemas",
            f"{nom(r)} tiene notas ${',\\ '.join(nt(x) for x in ns)}$. ¿Qué nota necesita en la cuarta prueba para tener promedio $5{{,}}0$?",
            f"${nt(need)}$", [(f"${nt(round(sum(ns) / 3, 1))}$", "calcula el promedio actual"),
                              ("$4{,}0$" if need != 4.0 else "$7{,}0$", "piensa en la nota mínima de aprobación"),
                              (f"${nt(5.0)}$", "piensa que basta con sacar un $5{,}0$")])


def c_prob(r):
    a, b, c = r.randint(2, 6), r.randint(2, 6), r.randint(2, 6)
    t = a + b + c
    return ("B", "Resolver problemas",
            f"En una caja hay ${a}$ dulces de frutilla, ${b}$ de menta y ${c}$ de limón. Si se saca uno al azar, ¿cuál es la "
            f"probabilidad de que no sea de menta?",
            f"${fx(F(a + c, t))}$", [(f"${fx(F(b, t))}$", "calcula la probabilidad de menta"),
                                     (f"$\\dfrac{{{a + c}}}{{{b}}}$", "divide por los casos desfavorables"),
                                     (f"$\\dfrac{{1}}{{3}}$", "supone que los tres sabores son igual de probables")
                                     if F(a + c, t) != F(1, 3) and F(b, t) != F(1, 3) else (f"$\\dfrac{{{a}}}{{{t}}}$", "cuenta solo un sabor")])


def c_area(r):
    a, b = r.randint(3, 6), r.randint(2, 5)
    p = r.choice([8000, 10000, 12000])
    return ("M", "Resolver problemas",
            f"Se quiere cubrir con pasto un patio de ${a}$ m por ${b}$ m. El pasto cuesta $\\${n(p)}$ el m$^2$. ¿Cuánto cuesta?",
            f"$\\${n(a * b * p)}$", [(f"$\\${n(2 * (a + b) * p)}$", "usa el perímetro en vez del área"),
                                     (f"$\\${n((a + b) * p)}$", "suma los lados"), (f"$\\${n(a * b * p // 2)}$", "divide por $2$ como en el triángulo")])


def c_circ(r):
    dd = r.choice([20, 30, 40, 60])
    return ("M", "Resolver problemas",
            f"Una rueda de bicicleta mide ${dd}$ cm de diámetro. ¿Cuánto avanza en una vuelta completa? (Usa $\\pi\\approx3{{,}}14$.)",
            f"${d(3.14 * dd, 1)}$ cm", [(f"${d(3.14 * dd * 2, 1)}$ cm", "usa el diámetro como radio"),
                                        (f"${d(3.14 * (dd / 2) ** 2, 1)}$ cm", "calcula el área"),
                                        (f"${d(3.14 * dd / 2, 1)}$ cm", "usa $\\pi r$")])


def c_pot(r):
    m = r.choice([(150000000, "km", "la distancia de la Tierra al Sol"), (384000, "km", "la distancia de la Tierra a la Luna"),
                  (19700000, "personas", "la población de Chile")])
    e = len(str(m[0])) - 1
    mant = m[0] / 10 ** e
    return ("B", "Representar",
            f"¿Cómo se escribe en notación científica {m[2]}, aproximadamente ${n(m[0])}$ {m[1]}?",
            f"${d(mant, 2)}\\cdot10^{{{e}}}$", [(f"${d(mant * 10, 2)}\\cdot10^{{{e - 1}}}$", "mantisa mayor que $10$"),
                                               (f"${d(mant, 2)}\\cdot10^{{{e + 1}}}$", "cuenta mal las cifras"),
                                               (f"${d(mant, 2)}\\cdot10^{{{len(str(m[0]).rstrip('0'))}}}$", "cuenta solo las cifras distintas de cero")])


def c_expr(r):
    f, p = r.randint(5, 12) * 100, r.randint(3, 8) * 100
    x = r.randint(8, 20)
    return ("M", "Modelar",
            f"Un taxi cobra $\\${n(f)}$ fijos más $\\${n(p)}$ por cada tramo recorrido. ¿Cuánto cuesta un viaje de ${x}$ tramos?",
            f"$\\${n(f + p * x)}$", [(f"$\\${n((f + p) * x)}$", "multiplica también el cobro fijo"),
                                     (f"$\\${n(f + p + x)}$", "suma en vez de multiplicar"), (f"$\\${n(p * x)}$", "olvida el cobro fijo")])


PLANTILLAS = {
    "7B-NUM-DIV-09": [p_mcm, c_mcm], "7B-NUM-DIV-08": [c_mcd], "7B-NUM-DIV-04": [t_div2],
    "7B-NUM-ENT-11": [p_ent], "7B-NUM-ENT-09": [c_ent], "7B-NUM-ENT-08": [t_ent],
    "7B-NUM-FRAC-07": [p_frac_suma, c_frac], "7B-NUM-FRAC-04": [t_frac],
    "7B-NUM-PORC-12": [p_porc, c_porc], "7B-NUM-PORC-08": [c_porc_total], "7B-NUM-PORC-03": [t_porc],
    "7B-NUM-POT-09": [t_pot], "7B-NUM-POT-10": [c_pot],
    "7B-ALG-EXPR-05": [p_expr, t_expr], "7B-ALG-EXPR-04": [c_expr],
    "7B-ALG-PROP-06": [p_prop, c_prop_inv], "7B-ALG-PROP-05": [t_prop],
    "7B-EST-MTC-01": [p_media, c_media], "7B-EST-MTC-04": [t_mtc],
    "7B-EST-PROB-03": [c_prob, t_prob],
    "7B-GEO-AREA-05": [p_area], "7B-GEO-AREA-04": [c_area], "7B-GEO-CIRC-03": [c_circ],
    "7B-GEO-TRI-05": [t_tri], "7B-GEO-ANG-06": [t_ang], "7B-GEO-CART-03": [t_cart],
}
