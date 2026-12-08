"""mod_num.py · Preguntas de modelamiento de Números (debilidad 3 de la auditoría, 06-12-2026).

Cada plantilla describe una situación y pregunta qué expresión, ecuación o modelo la representa. La alternativa
correcta se construye con los mismos datos de la situación; los distractores son errores típicos de traducción
(operación cambiada, orden invertido, dato olvidado, porcentaje mal escrito). Lo usa modelar_argumentar.py."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import os
import sys
from fractions import Fraction as Q

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import est as E  # noqa: E402
from graficos_complemento_datos import SM, m, tres  # noqa: E402

N, FR = E.N, E.FR
MO = "Modelar"
NOMBRES = ["Sofía", "Benjamín", "Valentina", "Matías", "Florencia", "Tomás", "Antonia", "Joaquín", "Isidora", "Vicente",
           "Catalina", "Agustín", "Javiera", "Martín", "Fernanda", "Lucas"]


def q(**kw):
    return kw


def op(c, *d):
    return tres(m(c), [(m(a), e) for a, e in d])


# ------------------------------------------------------------------ 7B-NUM-ENT
def ent_cuenta(r):
    s, g, d = r.randint(5, 40) * 1000, r.randint(10, 60) * 1000, r.randint(5, 30) * 1000
    n = r.choice(NOMBRES)
    return SM("13", f"{n} tenía ${N(s)}$ pesos en su cuenta. Hizo un giro de ${N(g)}$ pesos y luego un depósito de ${N(d)}$ pesos. "
                    "¿Qué expresión representa su saldo final?",
              m(f"{N(s)}-{N(g)}+{N(d)}"),
              tres(m(f"{N(s)}-{N(g)}+{N(d)}"), [(m(f"{N(s)}+{N(g)}-{N(d)}"), "intercambia el giro con el depósito"),
                                                (m(f"{N(s)}+{N(g)}+{N(d)}"), "suma el giro en vez de restarlo"),
                                                (m(f"-{N(g)}+{N(d)}"), "olvida el saldo inicial")]), "M", MO)


def ent_temp(r):
    t, b, s = r.randint(-8, 5), r.randint(3, 9), r.randint(2, 8)
    tt = f"({t})" if t < 0 else f"{t}"
    return SM("13", f"A las 6:00 la temperatura era ${t}^\\circ$C. Hasta las 10:00 bajó ${b}^\\circ$C y luego subió ${s}^\\circ$C. "
                    "¿Qué expresión permite calcular la temperatura final?",
              m(f"{tt}-{b}+{s}"),
              tres(m(f"{tt}-{b}+{s}"), [(m(f"{tt}+{b}-{s}"), "invierte el sentido de las variaciones"),
                                        (m(f"{-t}-{b}+{s}" if t < 0 else f"-{t}-{b}+{s}"), "cambia el signo de la temperatura inicial"),
                                        (m(f"{b}+{s}"), "olvida la temperatura inicial")]), "M", MO)


# ------------------------------------------------------------------ 7B-NUM-DIV
def div_buses(r):
    a, b = r.sample([4, 6, 8, 9, 10, 12, 15, 18, 20], 2)
    return SM("11", f"Dos buses salen juntos del terminal. Uno sale cada ${a}$ minutos y el otro cada ${b}$ minutos. "
                    "¿Qué cálculo permite saber en cuántos minutos vuelven a salir juntos?",
              m(f"\\text{{m.c.m.}}({a},{b})"),
              tres(m(f"\\text{{m.c.m.}}({a},{b})"), [(m(f"\\text{{MCD}}({a},{b})"), "confunde volver a coincidir con repartir"),
                                                     (m(f"{a}+{b}"), "suma los intervalos"), (m(f"{a}\\cdot{b}"), "multiplica sin buscar el menor múltiplo común")]),
              "M", MO)


def div_reparto(r):
    a, b = r.sample([12, 18, 24, 30, 36, 40, 48, 60], 2)
    return SM("11", f"Se quieren armar bolsas iguales con ${a}$ chocolates y ${b}$ caramelos, sin que sobre nada y con la mayor "
                    "cantidad de dulces por bolsa. ¿Qué cálculo da el número de bolsas que se pueden armar?",
              m(f"\\text{{MCD}}({a},{b})"),
              tres(m(f"\\text{{MCD}}({a},{b})"), [(m(f"\\text{{m.c.m.}}({a},{b})"), "confunde repartir con volver a coincidir"),
                                                  (m(f"{a}+{b}"), "suma las cantidades"), (m(f"{max(a, b)}-{min(a, b)}"), "resta las cantidades")]),
              "M", MO)


# ------------------------------------------------------------------ 7B-NUM-FRAC
def frac_gasto(r):
    t = r.choice([24, 36, 48, 60, 72, 90, 120]) * 1000
    a, b = r.choice([(Q(1, 2), Q(1, 4)), (Q(1, 3), Q(1, 6)), (Q(2, 5), Q(1, 4)), (Q(1, 4), Q(1, 3)), (Q(3, 8), Q(1, 4))])
    n = r.choice(NOMBRES)
    return SM("13", f"{n} tenía ${N(t)}$ pesos. Gastó ${FR(a)}$ del dinero en un libro y ${FR(b)}$ del dinero en transporte. "
                    "¿Qué expresión representa el dinero que le queda?",
              m(f"{N(t)}-\\left({FR(a)}+{FR(b)}\\right)\\cdot{N(t)}"),
              tres(m(f"{N(t)}-\\left({FR(a)}+{FR(b)}\\right)\\cdot{N(t)}"),
                   [(m(f"\\left({FR(a)}+{FR(b)}\\right)\\cdot{N(t)}"), "calcula lo gastado, no lo que queda"),
                    (m(f"{N(t)}-{FR(a)}-{FR(b)}"), "resta las fracciones al dinero sin multiplicar"),
                    (m(f"{FR(a)}\\cdot{FR(b)}\\cdot{N(t)}"), "multiplica las fracciones entre sí")]), "M", MO)


def frac_resto(r):
    a, b = r.choice([(Q(1, 3), Q(1, 2)), (Q(1, 4), Q(1, 3)), (Q(2, 5), Q(1, 2)), (Q(1, 2), Q(1, 3))])
    L = r.choice([30, 60, 90, 120])
    return SM("13", f"De un estanque de ${L}$ litros se usa ${FR(a)}$ del agua y, de lo que queda, se usa ${FR(b)}$. "
                    "¿Qué expresión da los litros que se usaron la segunda vez?",
              m(f"{FR(b)}\\cdot\\left(1-{FR(a)}\\right)\\cdot{L}"),
              tres(m(f"{FR(b)}\\cdot\\left(1-{FR(a)}\\right)\\cdot{L}"),
                   [(m(f"{FR(b)}\\cdot{L}"), "calcula la fracción del total, no de lo que queda"),
                    (m(f"\\left({FR(b)}-{FR(a)}\\right)\\cdot{L}"), "resta las fracciones"),
                    (m(f"{FR(b)}\\cdot{FR(a)}\\cdot{L}"), "toma la fracción de lo usado, no de lo que queda")]), "A", MO)


# ------------------------------------------------------------------ porcentajes (7B y 8B)
def porc_desc(sub, nivel):
    def g(r):
        p, pr = r.choice([10, 15, 20, 25, 30, 40]), r.randint(8, 60) * 1000
        return SM(sub, f"Un producto cuesta ${N(pr)}$ pesos y tiene un descuento del ${p}\\%$. ¿Qué expresión da el precio con descuento?",
                  m(f"{N(pr)}\\cdot{N(Q(100 - p, 100), 2)}"),
                  tres(m(f"{N(pr)}\\cdot{N(Q(100 - p, 100), 2)}"),
                       [(m(f"{N(pr)}\\cdot{N(Q(p, 100), 2)}"), "calcula el descuento, no el precio final"),
                        (m(f"{N(pr)}-{p}"), "resta el porcentaje como si fueran pesos"),
                        (m(f"{N(pr)}\\cdot{N(Q(100 + p, 100), 2)}"), "aplica un aumento en vez de un descuento")]), nivel, MO)
    g.__name__ = "porc_desc"
    return g


def porc_parte(r):
    t, p = r.choice([200, 300, 400, 500, 800, 1200]), r.choice([12, 15, 25, 35, 40, 45])
    return SM("06", f"En un colegio de ${N(t)}$ estudiantes, el ${p}\\%$ participa en talleres deportivos. Si $x$ es la cantidad de "
                    "estudiantes que participa, ¿qué proporción permite calcular $x$?",
              m(f"\\dfrac{{x}}{{{N(t)}}}=\\dfrac{{{p}}}{{100}}"),
              tres(m(f"\\dfrac{{x}}{{{N(t)}}}=\\dfrac{{{p}}}{{100}}"),
                   [(m(f"\\dfrac{{x}}{{100}}=\\dfrac{{{p}}}{{{N(t)}}}"), "ubica el total y el 100 en lugares cruzados"),
                    (m(f"\\dfrac{{{N(t)}}}{{x}}=\\dfrac{{{p}}}{{100}}"), "invierte la razón entre la parte y el total"),
                    (m(f"x={N(t)}+{p}"), "suma el porcentaje al total")]), "M", MO)


def porc_iva(r):
    n = r.randint(10, 90) * 1000
    return SM("07", f"El precio neto de un artículo es ${N(n)}$ pesos. ¿Qué expresión da su precio con IVA ($19\\%$)?",
              m(f"{N(n)}\\cdot1{{,}}19"),
              tres(m(f"{N(n)}\\cdot1{{,}}19"), [(m(f"{N(n)}\\cdot0{{,}}19"), "calcula solo el impuesto"),
                                               (m(f"{N(n)}+19"), "suma $19$ pesos"), (m(f"\\dfrac{{{N(n)}}}{{1{{,}}19}}"), "divide por el factor en vez de multiplicar")]),
              "B", MO)


def porc_sucesivo(r):
    v, a, b = r.randint(20, 90) * 1000, r.choice([10, 20, 25]), r.choice([5, 10, 15])
    fa, fb = N(Q(100 + a, 100), 2), N(Q(100 - b, 100), 2)
    return SM("08", f"Un precio de ${N(v)}$ pesos sube un ${a}\\%$ y después baja un ${b}\\%$. ¿Qué expresión da el precio final?",
              m(f"{N(v)}\\cdot{fa}\\cdot{fb}"),
              tres(m(f"{N(v)}\\cdot{fa}\\cdot{fb}"), [(m(f"{N(v)}\\cdot{N(Q(100 + a - b, 100), 2)}"), "suma y resta los porcentajes en un solo cambio"),
                                                      (m(f"{N(v)}\\cdot{N(Q(a, 100), 2)}\\cdot{N(Q(b, 100), 2)}"), "multiplica por los porcentajes y no por los factores"),
                                                      (m(f"{N(v)}+{a}-{b}"), "suma y resta los porcentajes como pesos")]), "A", MO)


def porc_interes(r):
    c, i, t = r.randint(2, 20) * 100000, r.choice([2, 3, 4, 5, 6]), r.randint(2, 6)
    return SM("09", f"Se depositan ${N(c)}$ pesos a interés simple del ${i}\\%$ anual. ¿Qué expresión da el interés ganado en ${t}$ años?",
              m(f"{N(c)}\\cdot{N(Q(i, 100), 2)}\\cdot{t}"),
              tres(m(f"{N(c)}\\cdot{N(Q(i, 100), 2)}\\cdot{t}"), [(m(f"{N(c)}\\cdot{N(Q(100 + i, 100), 2)}^{{{t}}}"), "usa interés compuesto"),
                                                                  (m(f"{N(c)}\\cdot{i}\\cdot{t}"), "no divide el porcentaje por 100"),
                                                                  (m(f"{N(c)}\\cdot{N(Q(i, 100), 2)}+{t}"), "suma los años en vez de multiplicar")]), "M", MO)


# ------------------------------------------------------------------ potencias
def pot_bacterias(sub, nivel):
    def g(r):
        b0, k, h = r.choice([1, 2, 3, 5, 10]), r.choice([2, 3]), r.randint(3, 8)
        cosa = "se duplica" if k == 2 else "se triplica"
        ini = "Una bacteria" if b0 == 1 else f"Una colonia de ${b0}$ bacterias"
        c = f"{b0}\\cdot{k}^{{{h}}}" if b0 > 1 else f"{k}^{{{h}}}"
        return SM(sub, f"{ini} {cosa} cada hora. ¿Qué expresión da la cantidad de bacterias después de ${h}$ horas?", m(c),
                  tres(m(c), [(m(f"{b0}\\cdot{k}\\cdot{h}" if b0 > 1 else f"{k}\\cdot{h}"), "multiplica por las horas en vez de usar una potencia"),
                              (m(f"{b0 * k}^{{{h}}}" if b0 > 1 else f"{h}^{{{k}}}"), "eleva el producto o invierte base y exponente"),
                              (m(f"{b0}+{k}^{{{h}}}" if b0 > 1 else f"{k}^{{{h - 1}}}"), "suma la cantidad inicial o se salta una hora")]), nivel, MO)
    g.__name__ = "pot_bacterias"
    return g


def pot_cientifica(r):
    a, e, n = r.choice([3, 4, 5, 6, 8]), r.randint(5, 9), r.choice([20, 30, 40, 50, 200])
    return SM("12", f"Un grano de arena tiene una masa aproximada de ${a}\\cdot10^{{-{e}}}$ kg. ¿Qué expresión da la masa de "
                    f"${n}$ granos?",
              m(f"{n}\\cdot{a}\\cdot10^{{-{e}}}"),
              tres(m(f"{n}\\cdot{a}\\cdot10^{{-{e}}}"), [(m(f"{a}\\cdot10^{{-{e}\\cdot{n}}}"), "multiplica el exponente por la cantidad"),
                                                       (m(f"{a}\\cdot10^{{-{e}+{n}}}"), "suma la cantidad al exponente"),
                                                       (m(f"\\dfrac{{{a}\\cdot10^{{-{e}}}}}{{{n}}}"), "divide en vez de multiplicar")]), "M", MO)


# ------------------------------------------------------------------ 8B-NUM-ENT / 8B-NUM-RAC
def ent_buceo(r):
    v, t = r.randint(2, 6), r.randint(3, 9)
    return SM("13", f"Un buzo parte desde la superficie y desciende ${v}$ metros por minuto. Si las profundidades se escriben con números "
                    f"negativos, ¿qué expresión da su posición después de ${t}$ minutos?",
              m(f"(-{v})\\cdot{t}"),
              tres(m(f"(-{v})\\cdot{t}"), [(m(f"{v}\\cdot{t}"), "olvida que descender es negativo"), (m(f"-{v}+{t}"), "suma en vez de multiplicar"),
                                          (m(f"\\dfrac{{-{v}}}{{{t}}}"), "divide en vez de multiplicar")]), "M", MO)


def rac_cinta(r):
    L, p = r.choice([Q(15, 2), Q(9, 2), Q(21, 4), Q(10, 3)]), r.choice([Q(3, 4), Q(1, 2), Q(2, 3), Q(5, 4)])
    return SM("08", f"Una cinta mide ${FR(L)}$ m y se corta en trozos de ${FR(p)}$ m. ¿Qué expresión da la cantidad de trozos?",
              m(f"{FR(L)}:{FR(p)}"),
              tres(m(f"{FR(L)}:{FR(p)}"), [(m(f"{FR(L)}\\cdot{FR(p)}"), "multiplica en vez de dividir"), (m(f"{FR(p)}:{FR(L)}"), "divide en el orden contrario"),
                                           (m(f"{FR(L)}-{FR(p)}"), "resta un solo trozo")]), "M", MO)


# ------------------------------------------------------------------ 8B-NUM-RAIZ
def raiz_terreno(r):
    a = r.choice([49, 64, 81, 100, 121, 144, 169, 196, 225, 400])
    return SM("12", f"Un terreno cuadrado tiene ${a}$ m$^2$ de área. ¿Qué expresión da el largo de cerco necesario para rodearlo?",
              m(f"4\\cdot\\sqrt{{{a}}}"),
              tres(m(f"4\\cdot\\sqrt{{{a}}}"), [(m(f"\\sqrt{{4\\cdot{a}}}"), "mete el 4 dentro de la raíz"), (m(f"\\dfrac{{{a}}}{{4}}"), "divide el área por 4"),
                                               (m(f"\\sqrt{{{a}}}"), "calcula solo un lado")]), "M", MO)


# ------------------------------------------------------------------ 1M-NUM-RAC
def racm_jarra(r):
    a, b = r.choice([(Q(3, 4), Q(1, 6)), (Q(2, 3), Q(1, 4)), (Q(5, 6), Q(1, 8)), (Q(3, 5), Q(1, 10))])
    return SM("07", f"Una jarra tiene ${FR(a)}$ L de jugo y se sirven vasos de ${FR(b)}$ L. Si $x$ es la cantidad de vasos que se llenan, "
                    "¿qué ecuación representa la situación?",
              m(f"{FR(b)}\\cdot x={FR(a)}"),
              tres(m(f"{FR(b)}\\cdot x={FR(a)}"), [(m(f"{FR(a)}\\cdot x={FR(b)}"), "intercambia la capacidad del vaso y de la jarra"),
                                                   (m(f"x+{FR(b)}={FR(a)}"), "suma en vez de multiplicar"), (m(f"x={FR(a)}\\cdot{FR(b)}"), "multiplica las cantidades")]),
              "M", MO)


# ------------------------------------------------------------------ 1M-NUM-POT
def potm_virus(r):
    a, e, f = r.choice([2, 4, 5, 8]), r.randint(6, 9), r.choice([2, 3, 5])
    return SM("13", f"Un virus mide ${a}\\cdot10^{{-{e}}}$ m. Una célula mide ${f}\\cdot10^{{-5}}$ m. ¿Qué expresión indica cuántas veces "
                    "cabe el largo del virus en el largo de la célula?",
              m(f"\\dfrac{{{f}\\cdot10^{{-5}}}}{{{a}\\cdot10^{{-{e}}}}}"),
              tres(m(f"\\dfrac{{{f}\\cdot10^{{-5}}}}{{{a}\\cdot10^{{-{e}}}}}"),
                   [(m(f"\\dfrac{{{a}\\cdot10^{{-{e}}}}}{{{f}\\cdot10^{{-5}}}}"), "divide en el orden contrario"),
                    (m(f"{f}\\cdot10^{{-5}}\\cdot{a}\\cdot10^{{-{e}}}"), "multiplica en vez de dividir"),
                    (m(f"{f}\\cdot10^{{-5}}-{a}\\cdot10^{{-{e}}}"), "resta los largos")]), "M", MO)


def potm_desint(r):
    m0, h = r.choice([800, 1200, 1600, 3200]), r.randint(2, 6)
    return SM("12", f"Una sustancia de ${N(m0)}$ g pierde la mitad de su masa cada hora. ¿Qué expresión da la masa que queda después de ${h}$ horas?",
              m(f"{N(m0)}\\cdot\\left(\\dfrac{{1}}{{2}}\\right)^{{{h}}}"),
              tres(m(f"{N(m0)}\\cdot\\left(\\dfrac{{1}}{{2}}\\right)^{{{h}}}"),
                   [(m(f"{N(m0)}\\cdot2^{{{h}}}"), "modela un crecimiento"), (m(f"{N(m0)}-\\dfrac{{{N(m0)}}}{{2}}\\cdot{h}"), "resta siempre la mitad inicial"),
                    (m(f"\\dfrac{{{N(m0)}}}{{2\\cdot{h}}}"), "divide por el doble de las horas")]), "M", MO)


# ------------------------------------------------------------------ 2M-NUM-REAL / RAIZ / POT / LOG
def real_diag(r):
    a = r.randint(2, 12)
    return SM("13", f"Se quiere saber cuánto mide la diagonal de una baldosa cuadrada de ${a}$ cm de lado. ¿Qué expresión la representa?",
              m(f"{a}\\sqrt{{2}}"),
              tres(m(f"{a}\\sqrt{{2}}"), [(m(f"2\\cdot{a}"), "suma dos lados"), (m(f"\\sqrt{{{a}}}"), "saca la raíz del lado"),
                                          (m(f"{a}^2\\sqrt{{2}}"), "usa el área en vez del lado")]), "M", MO)


def raiz_escala(r):
    a = r.choice([2, 3, 5, 6, 7])
    k = r.choice([2, 3, 4])
    return SM("13", f"El área de un cuadrado es ${a}$ cm$^2$. Se construye otro cuadrado con un área ${k}$ veces mayor. ¿Qué expresión da el lado "
                    "del cuadrado nuevo?",
              m(f"\\sqrt{{{k}\\cdot{a}}}"),
              tres(m(f"\\sqrt{{{k}\\cdot{a}}}"), [(m(f"{k}\\sqrt{{{a}}}"), "multiplica el lado por el factor del área"),
                                                 (m(f"\\sqrt{{{a}}}+{k}"), "suma el factor al lado"), (m(f"{k}\\cdot{a}"), "da el área, no el lado")]), "A", MO)


def pot2_lado(r):
    v = r.choice([8, 27, 64, 125, 216, 343])
    return SM("11", f"Un cubo tiene un volumen de ${v}$ cm$^3$. ¿Qué expresión da la medida de su arista?",
              m(f"{v}^{{\\frac{{1}}{{3}}}}"),
              tres(m(f"{v}^{{\\frac{{1}}{{3}}}}"), [(m(f"{v}^{{3}}"), "eleva al cubo en vez de sacar raíz"), (m(f"\\dfrac{{{v}}}{{3}}"), "divide por 3"),
                                                   (m(f"{v}^{{\\frac{{1}}{{2}}}}"), "saca raíz cuadrada")]), "M", MO)


def log_tiempo(r):
    k = r.choice([2, 3])
    meta = r.choice([16, 32, 64, 81, 243, 128]) if k == 2 else r.choice([27, 81, 243])
    if k == 2 and meta in (81, 243):
        meta = 64
    cosa = "se duplica" if k == 2 else "se triplica"
    return SM("12", f"Una población {cosa} cada año. ¿Qué expresión da los años que tarda en multiplicarse por ${meta}$?",
              m(f"\\log_{{{k}}}{meta}"),
              tres(m(f"\\log_{{{k}}}{meta}"), [(m(f"\\log_{{{meta}}}{k}"), "invierte la base y el argumento"), (m(f"\\dfrac{{{meta}}}{{{k}}}"), "divide en vez de usar logaritmo"),
                                               (m(f"{k}^{{{meta}}}"), "eleva en vez de buscar el exponente")]), "M", MO)


def log_sonido(r):
    i = r.randint(3, 9)
    return SM("12", f"El nivel de un sonido en decibeles es $10\\cdot\\log\\left(\\dfrac{{I}}{{I_0}}\\right)$. Si un sonido es $10^{{{i}}}$ veces más intenso "
                    "que $I_0$, ¿qué expresión da su nivel?",
              m(f"10\\cdot\\log\\left(10^{{{i}}}\\right)"),
              tres(m(f"10\\cdot\\log\\left(10^{{{i}}}\\right)"), [(m(f"\\log\\left(10\\cdot10^{{{i}}}\\right)"), "mete el 10 dentro del logaritmo"),
                                                                  (m(f"10^{{{i}}}\\cdot10"), "multiplica la intensidad por 10"),
                                                                  (m(f"10\\cdot{i}^{{10}}"), "eleva el exponente a 10")]), "M", MO)


# ------------------------------------------------------------------ 3M-NUM-COMP
def comp_plano(r):
    a, b, c, d = r.randint(-5, 5), r.randint(1, 6), r.randint(1, 6), r.randint(-5, 5)
    if a == 0 or d == 0:
        return None
    z = f"{a}+{b}i"
    w = f"{c}{d:+d}i"
    return SM("14", f"Un punto del plano complejo está en ${z}$ y se desplaza según el número ${w}$. ¿Qué operación da su nueva posición?",
              m(f"({z})+({w})"),
              tres(m(f"({z})+({w})"), [(m(f"({z})\\cdot({w})"), "multiplica en vez de sumar"), (m(f"({z})-({w})"), "resta el desplazamiento"),
                                       (m(f"({a}+{c})+({b}\\cdot{d})i"), "multiplica las partes imaginarias")]), "M", MO)


# ------------------------------------------------------------------ 4M-NUM-FIN
def fin_comp(r):
    c, i, t = r.randint(1, 9) * 1000000, r.choice([3, 4, 5, 6, 8]), r.randint(3, 10)
    return SM("14", f"Se invierten ${N(c)}$ pesos al ${i}\\%$ anual con interés compuesto. ¿Qué expresión da el monto al cabo de ${t}$ años?",
              m(f"{N(c)}\\cdot{N(Q(100 + i, 100), 2)}^{{{t}}}"),
              tres(m(f"{N(c)}\\cdot{N(Q(100 + i, 100), 2)}^{{{t}}}"), [(m(f"{N(c)}\\cdot\\left(1+{N(Q(i, 100), 2)}\\cdot{t}\\right)"), "usa interés simple"),
                                                                    (m(f"{N(c)}\\cdot{N(Q(i, 100), 2)}^{{{t}}}"), "eleva la tasa sin sumarle 1"),
                                                                    (m(f"{N(c)}\\cdot{N(Q(100 + i, 100), 2)}\\cdot{t}"), "multiplica por los años en vez de elevar")]), "M", MO)


def fin_mensual(r):
    c, i, t = r.randint(1, 9) * 1000000, r.choice([6, 12]), r.randint(2, 5)
    return SM("14", f"Un depósito de ${N(c)}$ pesos gana un ${i}\\%$ anual capitalizable mensualmente. ¿Qué expresión da el monto en ${t}$ años?",
              m(f"{N(c)}\\cdot\\left(1+\\dfrac{{{N(Q(i, 100), 2)}}}{{12}}\\right)^{{12\\cdot{t}}}"),
              tres(m(f"{N(c)}\\cdot\\left(1+\\dfrac{{{N(Q(i, 100), 2)}}}{{12}}\\right)^{{12\\cdot{t}}}"),
                   [(m(f"{N(c)}\\cdot\\left(1+{N(Q(i, 100), 2)}\\right)^{{12\\cdot{t}}}"), "no divide la tasa por 12"),
                    (m(f"{N(c)}\\cdot\\left(1+\\dfrac{{{N(Q(i, 100), 2)}}}{{12}}\\right)^{{{t}}}"), "no multiplica los períodos por 12"),
                    (m(f"{N(c)}\\cdot\\left(1+{N(Q(i, 100), 2)}\\right)^{{{t}}}"), "ignora la capitalización mensual")]), "A", MO)


def pot2_cuadrado(r):
    a = r.choice([5, 7, 10, 12, 15, 18, 20, 30, 50, 60])
    return SM("11", f"Un cuadrado tiene ${a}$ cm$^2$ de área. ¿Qué expresión con exponente fraccionario da la medida de su lado?",
              m(f"{a}^{{\\frac{{1}}{{2}}}}"), op(f"{a}^{{\\frac{{1}}{{2}}}}", (f"{a}^{{2}}", "eleva al cuadrado"), (f"\\dfrac{{{a}}}{{2}}", "divide por 2"),
                                               (f"{a}^{{\\frac{{1}}{{4}}}}", "usa el número de lados como índice")), "M", MO)


def real_circ(r):
    d = r.choice([2, 3, 5, 6, 7, 8, 9, 11, 12, 14, 15, 20])
    return SM("13", f"Se quiere poner un borde decorativo a una mesa circular de ${d}$ dm de diámetro. ¿Qué expresión da el largo exacto del borde?",
              m(f"{d}\\pi"), op(f"{d}\\pi", (f"2\\cdot{d}\\pi", "usa el diámetro como radio"), (f"\\pi\\cdot{d}^2", "usa una fórmula de área"),
                                (f"3\\cdot{d}", "aproxima $\\pi$ por 3")), "M", MO)


def raiz_lado(r):
    a = r.choice([16, 25, 36, 49, 64, 81, 100, 121, 144, 169, 196, 225, 256, 289])
    return SM("11", f"Se quiere armar un cuadrado con ${a}$ baldosas cuadradas iguales. ¿Qué expresión da cuántas baldosas van en cada lado?",
              m(f"\\sqrt{{{a}}}"), op(f"\\sqrt{{{a}}}", (f"\\dfrac{{{a}}}{{4}}", "divide por los cuatro lados"), (f"\\dfrac{{{a}}}{{2}}", "divide por 2"),
                                      (f"{a}^2", "eleva al cuadrado")), "B", MO)

PLANTILLAS = {
    "7B-NUM-ENT": [ent_cuenta, ent_temp],
    "7B-NUM-DIV": [div_buses, div_reparto],
    "7B-NUM-FRAC": [frac_gasto, frac_resto],
    "7B-NUM-PORC": [porc_desc("13", "B"), porc_parte],
    "7B-NUM-POT": [pot_bacterias("12", "M"), pot_cientifica],
    "8B-NUM-ENT": [ent_buceo, ent_temp],
    "8B-NUM-RAC": [rac_cinta, frac_resto],
    "8B-NUM-POT": [pot_bacterias("11", "M")],
    "8B-NUM-RAIZ": [raiz_terreno, raiz_lado],
    "8B-NUM-PORC": [porc_iva, porc_sucesivo, porc_interes],
    "1M-NUM-RAC": [racm_jarra, frac_resto],
    "1M-NUM-POT": [potm_virus, potm_desint],
    "2M-NUM-REAL": [real_diag, real_circ],
    "2M-NUM-RAIZ": [raiz_escala, real_diag],
    "2M-NUM-POT": [pot2_lado, pot2_cuadrado],
    "2M-NUM-LOG": [log_tiempo, log_sonido],
    "3M-NUM-COMP": [comp_plano],
    "4M-NUM-FIN": [fin_comp, fin_mensual],
}
# subtemas: algunas plantillas compartidas usan un código que no existe en otro contenido
SUBTEMA = {("8B-NUM-ENT", "ent_temp"): "13", ("8B-NUM-RAC", "frac_resto"): "08", ("1M-NUM-RAC", "frac_resto"): "07",
           ("2M-NUM-RAIZ", "real_diag"): "13", ("7B-NUM-POT", "pot_cientifica"): "12"}
