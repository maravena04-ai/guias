"""mod_alg.py · Preguntas de modelamiento de Álgebra (debilidad 3 de la auditoría, 06-12-2026).

Situaciones que se traducen a expresiones, ecuaciones, inecuaciones, sistemas y funciones. La correcta se arma
con los datos; los distractores son errores típicos de traducción. Lo usa modelar_argumentar.py."""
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
NOM = ["Sofía", "Benjamín", "Valentina", "Matías", "Florencia", "Tomás", "Antonia", "Joaquín", "Isidora", "Vicente",
       "Catalina", "Agustín", "Javiera", "Martín", "Fernanda", "Lucas"]
COSAS = [("cuadernos", "cuaderno"), ("lápices", "lápiz"), ("entradas", "entrada"), ("helados", "helado"), ("libros", "libro"),
         ("poleras", "polera"), ("cajas de leche", "caja de leche"), ("pasajes", "pasaje")]


def T(c, *d):
    return tres(m(c), [(m(a), e) for a, e in d])


# ------------------------------------------------------------------ 7B-ALG-EXPR
def expr_perimetro(r):
    a, b = r.randint(2, 9), r.randint(1, 9)
    return SM("07", f"El largo de un rectángulo mide ${a}$ cm más que su ancho $x$. ¿Qué expresión representa su perímetro?",
              m(f"4x+{2 * a}"), T(f"4x+{2 * a}", (f"2x+{a}", "suma un largo y un ancho"), (f"x(x+{a})", "calcula el área"),
                                  (f"4x+{a}", "suma el exceso una sola vez")), "M", MO)


def expr_compra(r):
    p, q, n = r.randint(3, 9) * 100, r.randint(10, 25) * 100, r.choice(NOM)
    (cp, cs), (dp, ds) = r.sample(COSAS, 2)
    return SM("07", f"{n} compra $x$ {cp} de ${N(p)}$ pesos cada uno y un {ds} de ${N(q)}$ pesos. ¿Qué expresión representa lo que paga?",
              m(f"{N(p)}x+{N(q)}"), T(f"{N(p)}x+{N(q)}", (f"{N(p)}+{N(q)}x", "multiplica la cantidad por el precio equivocado"),
                                      (f"({N(p)}+{N(q)})x", "multiplica ambos precios por la cantidad"), (f"{N(p + q)}x", "suma los precios y multiplica")),
              "M", MO)


# ------------------------------------------------------------------ 7B-ALG-PROP
def prop_directa(r):
    a, pa, b = r.choice([2, 3, 4, 5]), r.randint(3, 12) * 500, r.choice([7, 9, 11, 12, 15])
    (cp, cs) = r.choice(COSAS)
    return SM("07", f"Si ${a}$ {cp} cuestan ${N(pa)}$ pesos, ¿qué proporción permite calcular el precio $x$ de ${b}$ {cp}?",
              m(f"\\dfrac{{{a}}}{{{N(pa)}}}=\\dfrac{{{b}}}{{x}}"),
              T(f"\\dfrac{{{a}}}{{{N(pa)}}}=\\dfrac{{{b}}}{{x}}", (f"\\dfrac{{{a}}}{{{N(pa)}}}=\\dfrac{{x}}{{{b}}}", "cruza los datos al armar la proporción"),
                (f"{a}\\cdot{N(pa)}={b}\\cdot x", "plantea una proporcionalidad inversa"), (f"x={N(pa)}+{b - a}", "suma la diferencia de cantidades")), "M", MO)


def prop_inversa(r):
    a, d = r.choice([3, 4, 5, 6, 8]), r.choice([10, 12, 15, 18, 20, 24])
    b = r.choice([x for x in (2, 4, 5, 6, 10, 12) if x != a])
    return SM("07", f"${a}$ pintores pintan una casa en ${d}$ días. Si todos trabajan al mismo ritmo, ¿qué ecuación permite calcular los días $x$ "
                    f"que tardan ${b}$ pintores?",
              m(f"{a}\\cdot{d}={b}\\cdot x"),
              T(f"{a}\\cdot{d}={b}\\cdot x", (f"\\dfrac{{{a}}}{{{d}}}=\\dfrac{{{b}}}{{x}}", "la trata como proporcionalidad directa"),
                (f"x={d}+{a - b}" if a > b else f"x={d}-{b - a}", "suma o resta la diferencia de pintores"), (f"{a}\\cdot x={b}\\cdot{d}", "intercambia los datos")),
              "M", MO)


# ------------------------------------------------------------------ 8B-ALG-ECU
def ecu_edades(r):
    k, s = r.choice([2, 3, 4]), r.randint(30, 80)
    n = r.choice(NOM)
    return SM("05", f"La edad de la mamá de {n} es ${k}$ veces la edad de {n}. Juntas suman ${s}$ años. Si $x$ es la edad de {n}, "
                    "¿qué ecuación representa la situación?",
              m(f"x+{k}x={s}"), T(f"x+{k}x={s}", (f"{k}x={s}", "olvida la edad de uno de los dos"), (f"x+{k}={s}", "suma en vez de multiplicar"),
                                  (f"x+\\dfrac{{x}}{{{k}}}={s}", "divide en vez de multiplicar")), "M", MO)


def ecu_consecutivos(r):
    s = r.choice([3, 4]) * r.randint(10, 40) + 3
    return SM("05", f"La suma de tres números enteros consecutivos es ${s}$. Si $n$ es el menor, ¿qué ecuación representa la situación?",
              m(f"n+(n+1)+(n+2)={s}"), T(f"n+(n+1)+(n+2)={s}", (f"3n={s}", "olvida que los números son distintos"),
                                         (f"n+2n+3n={s}", "multiplica en vez de sumar 1"), (f"n+(n+2)+(n+4)={s}", "usa números pares consecutivos")), "M", MO)


# ------------------------------------------------------------------ 8B-ALG-INEC
def inec_ascensor(r):
    M, p, c = r.choice([450, 500, 600, 800]), r.choice([70, 75, 80, 90]), r.choice([20, 25, 30, 40])
    return SM("05", f"Un ascensor soporta a lo más ${M}$ kg. Sube un operario de ${p}$ kg con $x$ cajas de ${c}$ kg cada una. "
                    "¿Qué inecuación representa la situación?",
              m(f"{p}+{c}x\\le{M}"), T(f"{p}+{c}x\\le{M}", (f"{p}+{c}x\\ge{M}", "invierte el sentido de «a lo más»"),
                                       (f"{c}x\\le{M}", "olvida el peso del operario"), (f"{p}x+{c}\\le{M}", "multiplica el peso equivocado")), "M", MO)


def inec_nota(r):
    a, b = r.randint(40, 55), r.randint(45, 60)
    return SM("05", f"Las dos primeras notas de un estudiante son ${N(Q(a, 10), 1)}$ y ${N(Q(b, 10), 1)}$. ¿Qué inecuación indica la tercera nota $x$ "
                    "que necesita para que el promedio sea al menos $5{,}0$?",
              m(f"\\dfrac{{{N(Q(a, 10), 1)}+{N(Q(b, 10), 1)}+x}}{{3}}\\ge5{{,}}0"),
              T(f"\\dfrac{{{N(Q(a, 10), 1)}+{N(Q(b, 10), 1)}+x}}{{3}}\\ge5{{,}}0",
                (f"\\dfrac{{{N(Q(a, 10), 1)}+{N(Q(b, 10), 1)}+x}}{{3}}\\le5{{,}}0", "invierte el sentido de «al menos»"),
                (f"{N(Q(a, 10), 1)}+{N(Q(b, 10), 1)}+x\\ge5{{,}}0", "olvida dividir por la cantidad de notas"),
                (f"\\dfrac{{{N(Q(a, 10), 1)}+{N(Q(b, 10), 1)}}}{{2}}+x\\ge5{{,}}0", "promedia solo dos notas")), "M", MO)


# ------------------------------------------------------------------ 8B-ALG-AFIN / 8B-ALG-FUN
def afin_taxi(r):
    b, mm = r.randint(3, 9) * 100, r.randint(4, 12) * 100
    return SM("08", f"Un taxi cobra ${N(b)}$ pesos al subir y ${N(mm)}$ pesos por cada kilómetro. ¿Qué función da el cobro $C$ por $x$ kilómetros?",
              m(f"C(x)={N(mm)}x+{N(b)}"), T(f"C(x)={N(mm)}x+{N(b)}", (f"C(x)={N(b)}x+{N(mm)}", "intercambia el cargo fijo y el valor por kilómetro"),
                                            (f"C(x)={N(b + mm)}x", "suma los valores y multiplica"), (f"C(x)={N(mm)}x", "olvida el cargo fijo")), "M", MO)


def afin_vela(r):
    h, v = r.choice([18, 20, 24, 30, 36]), r.choice([2, 3, 4])
    return SM("08", f"Una vela mide ${h}$ cm y se acorta ${v}$ cm por cada hora encendida. ¿Qué función da su altura $h$ después de $t$ horas?",
              m(f"h(t)={h}-{v}t"), T(f"h(t)={h}-{v}t", (f"h(t)={h}+{v}t", "modela que la vela crece"), (f"h(t)={v}-{h}t", "intercambia los datos"),
                                     (f"h(t)={h}t-{v}", "multiplica la altura inicial por el tiempo")), "M", MO)


def fun_tabla(r):
    p = r.randint(3, 15) * 100
    (cp, cs) = r.choice(COSAS)
    return SM("05", f"Cada {cs} cuesta ${N(p)}$ pesos. ¿Qué función relaciona la cantidad $x$ de {cp} con el precio total $P$?",
              m(f"P(x)={N(p)}x"), T(f"P(x)={N(p)}x", (f"P(x)=x+{N(p)}", "suma el precio en vez de multiplicar"),
                                    (f"P(x)=\\dfrac{{x}}{{{N(p)}}}", "divide la cantidad por el precio"), (f"P(x)=\\dfrac{{{N(p)}}}{{x}}", "divide el precio por la cantidad")), "B", MO)


# ------------------------------------------------------------------ 1M-ALG-PNOT / 1M-ALG-FACT
def pnot_area(r):
    a = r.randint(2, 9)
    return SM("04", f"A un terreno cuadrado de lado $x$ metros se le agregan ${a}$ m a cada lado, y sigue siendo cuadrado. ¿Qué expresión "
                    "representa el área del terreno nuevo?",
              m(f"x^2+{2 * a}x+{a * a}"), T(f"x^2+{2 * a}x+{a * a}", (f"x^2+{a * a}", "olvida el doble producto"), (f"x^2+{a}x+{a * a}", "no duplica el término central"),
                                            (f"x^2+{2 * a}x", "olvida el cuadrado del segundo término")), "M", MO)


def pnot_marco(r):
    a = r.randint(1, 5)
    return SM("05", f"Un cuadrado de lado $x$ cm se transforma en un rectángulo: a un lado se le suman ${a}$ cm y al otro se le restan ${a}$ cm. "
                    "¿Qué expresión representa el área del rectángulo?",
              m(f"x^2-{a * a}"), T(f"x^2-{a * a}", (f"x^2+{a * a}", "se equivoca en el signo"), (f"x^2-{2 * a}x+{a * a}", "usa un cuadrado de binomio"),
                                   (f"x^2", "cree que el área no cambia")), "M", MO)


def fact_lados(r):
    a, b = r.sample(range(1, 9), 2)
    s, p = a + b, a * b
    return SM("06", f"Un rectángulo tiene área $x^2+{s}x+{p}$ cm$^2$ y sus lados miden $x$ más un número entero. ¿Qué expresiones representan sus lados?",
              m(f"(x+{a})\\text{{ y }}(x+{b})"), T(f"(x+{a})\\text{{ y }}(x+{b})", (f"(x+{s})\\text{{ y }}(x+{p})" if p != s else f"(x+{s})\\text{{ y }}(x+1)", "usa la suma y el producto como términos"),
                                                (f"(x-{a})\\text{{ y }}(x-{b})", "se equivoca en los signos"), (f"x\\text{{ y }}(x+{s})", "saca factor común sin que exista")),
              "M", MO)


# ------------------------------------------------------------------ 1M-ALG-SIST
def sist_entradas(r):
    pa, pn = r.choice([3000, 3500, 4000, 5000]), r.choice([1500, 2000, 2500])
    t = r.randint(30, 90)
    a = r.randint(5, t - 5)
    din = pa * a + pn * (t - a)
    return SM("07", f"Se vendieron ${t}$ entradas: las de adulto a ${N(pa)}$ pesos y las de niño a ${N(pn)}$ pesos, y se recaudaron ${N(din)}$ pesos. "
                    "Si $x$ son las de adulto e $y$ las de niño, ¿qué sistema representa la situación?",
              m(f"\\begin{{cases}}x+y={t}\\\\{N(pa)}x+{N(pn)}y={N(din)}\\end{{cases}}"),
              T(f"\\begin{{cases}}x+y={t}\\\\{N(pa)}x+{N(pn)}y={N(din)}\\end{{cases}}",
                (f"\\begin{{cases}}x+y={N(din)}\\\\{N(pa)}x+{N(pn)}y={t}\\end{{cases}}", "intercambia el total de entradas y el dinero"),
                (f"\\begin{{cases}}x+y={t}\\\\{N(pn)}x+{N(pa)}y={N(din)}\\end{{cases}}", "intercambia los precios"),
                (f"\\begin{{cases}}x-y={t}\\\\{N(pa)}x+{N(pn)}y={N(din)}\\end{{cases}}", "resta en vez de sumar las entradas")), "M", MO)


# ------------------------------------------------------------------ 1M-ALG-RECTA
def recta_plan(r):
    c, v = r.randint(5, 20) * 1000, r.randint(2, 9) * 100
    return SM("04", f"Un plan de telefonía cobra ${N(c)}$ pesos fijos al mes más ${N(v)}$ pesos por cada GB adicional. Si $x$ son los GB adicionales "
                    "e $y$ el cobro mensual, ¿qué ecuación de la recta representa el plan?",
              m(f"y={N(v)}x+{N(c)}"), T(f"y={N(v)}x+{N(c)}", (f"y={N(c)}x+{N(v)}", "intercambia pendiente y coeficiente de posición"),
                                        (f"y={N(v)}x", "olvida el cobro fijo"), (f"y={N(c + v)}x", "suma los valores como pendiente")), "M", MO)


def recta_dos(r):
    x1, y1 = r.randint(1, 4), r.randint(1, 9) * 1000
    dx, mm = r.randint(1, 4), r.randint(1, 5) * 500
    x2, y2 = x1 + dx, y1 + mm * dx
    return SM("06", f"Un arriendo de bicicletas cuesta ${N(y1)}$ pesos por ${x1}$ hora(s) y ${N(y2)}$ pesos por ${x2}$ horas, con un cobro que crece de forma "
                    "constante. ¿Qué pendiente tiene la recta que modela el cobro según las horas?",
              m(f"\\dfrac{{{N(y2)}-{N(y1)}}}{{{x2}-{x1}}}"),
              T(f"\\dfrac{{{N(y2)}-{N(y1)}}}{{{x2}-{x1}}}", (f"\\dfrac{{{x2}-{x1}}}{{{N(y2)}-{N(y1)}}}", "invierte el cociente"),
                (f"\\dfrac{{{N(y2)}}}{{{x2}}}", "divide un solo punto"), (f"{N(y2)}-{N(y1)}", "olvida dividir por la diferencia de horas")), "M", MO)


# ------------------------------------------------------------------ 2M-ALG-ECUAD / 2M-ALG-FCUAD
def ecuad_area(r):
    a, x = r.randint(2, 6), r.randint(4, 12)
    A = x * (x + a)
    return SM("10", f"El largo de un rectángulo mide ${a}$ m más que su ancho $x$ y su área es ${A}$ m$^2$. ¿Qué ecuación permite calcular $x$?",
              m(f"x^2+{a}x-{A}=0"), T(f"x^2+{a}x-{A}=0", (f"x^2+{a}x+{A}=0", "pasa el área con el signo equivocado"),
                                      (f"4x+{2 * a}={A}", "usa el perímetro en vez del área"), (f"x^2+{a}={A}", "olvida multiplicar el exceso por $x$")), "M", MO)


def fcuad_lanz(r):
    v, h = r.choice([10, 15, 20, 25, 30]), r.randint(0, 5)
    return SM("11", f"Se lanza una pelota hacia arriba desde ${h}$ m de altura con velocidad inicial ${v}$ m/s. Si la altura es "
                    "$h(t)=-5t^2+v_0t+h_0$, ¿qué función modela este lanzamiento?",
              m(f"h(t)=-5t^2+{v}t+{h}" if h else f"h(t)=-5t^2+{v}t"),
              T(f"h(t)=-5t^2+{v}t+{h}" if h else f"h(t)=-5t^2+{v}t",
                (f"h(t)=-5t^2+{h}t+{v}" if h else f"h(t)=-5t^2+{v}", "intercambia la velocidad y la altura inicial"),
                (f"h(t)=5t^2+{v}t+{h}" if h else f"h(t)=5t^2+{v}t", "olvida el signo negativo del término cuadrático"),
                (f"h(t)=-5t+{v}t^2+{h}" if h else f"h(t)=-5t+{v}t^2", "intercambia los exponentes")), "M", MO)


def fcuad_cerco(r):
    L = r.choice([20, 24, 30, 36, 40, 60])
    return SM("11", f"Con ${L}$ m de malla se cerca un terreno rectangular. Si un lado mide $x$ m, ¿qué función da el área del terreno?",
              m(f"A(x)=x({L // 2}-x)"), T(f"A(x)=x({L // 2}-x)", (f"A(x)=x({L}-x)", "no divide el perímetro por 2"),
                                          (f"A(x)=2x+2({L // 2}-x)", "calcula el perímetro"), (f"A(x)=x^2-{L}", "resta el perímetro al cuadrado")), "A", MO)


# ------------------------------------------------------------------ 2M-ALG-INV
def inv_temp(r):
    return SM("07", "La temperatura en grados Fahrenheit se obtiene con $F(c)=1{,}8c+32$. ¿Qué función entrega los grados Celsius "
                    "a partir de los grados Fahrenheit?",
              m("C(f)=\\dfrac{f-32}{1{,}8}"), T("C(f)=\\dfrac{f-32}{1{,}8}", ("C(f)=\\dfrac{f}{1{,}8}-32", "resta 32 después de dividir"),
                                                ("C(f)=1{,}8f-32", "invierte solo la suma"), ("C(f)=\\dfrac{1}{1{,}8f+32}", "confunde inversa con recíproco")), "M", MO)


def inv_taxi(r):
    b, mm = r.randint(3, 9) * 100, r.randint(4, 12) * 100
    return SM("07", f"Un taxi cobra $C(x)={N(mm)}x+{N(b)}$ pesos por $x$ km. ¿Qué función entrega los kilómetros recorridos según el cobro $c$?",
              m(f"x(c)=\\dfrac{{c-{N(b)}}}{{{N(mm)}}}"),
              T(f"x(c)=\\dfrac{{c-{N(b)}}}{{{N(mm)}}}", (f"x(c)=\\dfrac{{c}}{{{N(mm)}}}-{N(b)}", "resta el cargo fijo después de dividir"),
                (f"x(c)=\\dfrac{{c+{N(b)}}}{{{N(mm)}}}", "suma el cargo fijo"), (f"x(c)={N(mm)}c-{N(b)}", "invierte solo la suma")), "M", MO)


# ------------------------------------------------------------------ 3M-ALG-LOG / 4M-ALG-POT
def log_ph(r):
    e = r.randint(2, 11)
    return SM("08", f"El pH de una solución es $-\\log[H^+]$. Si la concentración es $[H^+]=10^{{-{e}}}$, ¿qué expresión da su pH?",
              m(f"-\\log\\left(10^{{-{e}}}\\right)"), T(f"-\\log\\left(10^{{-{e}}}\\right)", (f"\\log\\left(-10^{{-{e}}}\\right)", "mete el signo dentro del logaritmo"),
                                                       (f"-10^{{-{e}}}", "olvida el logaritmo"), (f"\\log\\left(10^{{{e}}}\\right)\\cdot(-1)^{{{e}}}", "usa el signo del exponente como potencia")),
              "M", MO)


def log_tiempo(r):
    c, i, k = r.randint(1, 9) * 100000, r.choice([4, 5, 6, 8]), r.choice([2, 3])
    return SM("08", f"Un capital de ${N(c)}$ pesos crece al ${i}\\%$ anual compuesto. ¿Qué expresión da los años necesarios para que se multiplique por ${k}$?",
              m(f"\\dfrac{{\\log {k}}}{{\\log {N(Q(100 + i, 100), 2)}}}"),
              T(f"\\dfrac{{\\log {k}}}{{\\log {N(Q(100 + i, 100), 2)}}}", (f"\\dfrac{{\\log {N(Q(100 + i, 100), 2)}}}{{\\log {k}}}", "invierte el cociente"),
                (f"\\log\\left(\\dfrac{{{k}}}{{{N(Q(100 + i, 100), 2)}}}\\right)", "divide antes de aplicar el logaritmo"),
                (f"\\dfrac{{{k}}}{{{N(Q(i, 100), 2)}}}", "divide sin logaritmos")), "A", MO)


def pot_volumen(r):
    return SM("08", r.choice(["Un cubo tiene arista $x$ cm.", "Se fabrican cajas cúbicas de arista $x$ cm."]) + " ¿Qué función potencia modela su volumen "
                    "según la arista?",
              m("V(x)=x^3"), T("V(x)=x^3", ("V(x)=3x", "multiplica por 3 en vez de elevar"), ("V(x)=6x^2", "calcula el área total"), ("V(x)=x^2", "calcula el área de una cara")),
              "B", MO)


def pot_luz(r):
    k = r.choice([100, 200, 360, 500, 800])
    return SM("08", f"La intensidad de la luz de una ampolleta disminuye con el cuadrado de la distancia $d$. A $1$ m la intensidad es ${k}$. "
                    "¿Qué función modela la intensidad?",
              m(f"I(d)=\\dfrac{{{k}}}{{d^2}}"), T(f"I(d)=\\dfrac{{{k}}}{{d^2}}", (f"I(d)={k}d^2", "modela que aumenta con la distancia"),
                                                  (f"I(d)=\\dfrac{{{k}}}{{2d}}", "divide por el doble en vez del cuadrado"), (f"I(d)={k}-d^2", "resta el cuadrado")), "M", MO)


# ------------------------------------------------------------------ 2M-ALG-EXP / 3M-ALG-FEXP (ya tienen Modelar; plantilla de respaldo)
def exp_auto(r):
    v, p, t = r.randint(5, 20) * 1000000, r.choice([10, 12, 15, 20]), r.randint(2, 8)
    return SM("06", f"Un auto de ${N(v)}$ pesos pierde el ${p}\\%$ de su valor cada año. ¿Qué expresión da su valor después de ${t}$ años?",
              m(f"{N(v)}\\cdot{N(Q(100 - p, 100), 2)}^{{{t}}}"),
              T(f"{N(v)}\\cdot{N(Q(100 - p, 100), 2)}^{{{t}}}", (f"{N(v)}\\cdot{N(Q(p, 100), 2)}^{{{t}}}", "usa el porcentaje que pierde como factor"),
                (f"{N(v)}\\cdot\\left(1-{N(Q(p, 100), 2)}\\cdot{t}\\right)", "resta siempre el mismo monto"), (f"{N(v)}\\cdot{N(Q(100 + p, 100), 2)}^{{{t}}}", "modela un aumento")),
              "M", MO)


def pot_contextos(r):
    ctx = r.choice([("el área de un cuadrado de lado $x$", "A(x)=x^2", ("A(x)=4x", "calcula el perímetro"), ("A(x)=2x", "multiplica por 2 en vez de elevar"), ("A(x)=x^3", "eleva al cubo")),
                    ("el volumen de una esfera de radio $x$", "V(x)=\\dfrac{4}{3}\\pi x^3", ("V(x)=4\\pi x^2", "calcula el área"), ("V(x)=\\dfrac{4}{3}\\pi x^2", "eleva al cuadrado"), ("V(x)=\\pi x^3", "olvida el factor 4/3")),
                    ("el área de un círculo de radio $x$", "A(x)=\\pi x^2", ("A(x)=2\\pi x", "calcula la longitud"), ("A(x)=\\pi^2x", "eleva el número equivocado"), ("A(x)=(\\pi x)^2", "eleva también $\\pi$")),
                    ("la distancia que recorre en $x$ segundos un objeto que cae desde el reposo (con $g\\approx9{,}8$ m/s$^2$)", "d(x)=4{,}9x^2", ("d(x)=9{,}8x", "usa una relación lineal"), ("d(x)=9{,}8x^2", "no divide $g$ por 2"), ("d(x)=4{,}9x", "olvida el cuadrado")),
                    ("el área total de un cubo de arista $x$", "A(x)=6x^2", ("A(x)=x^3", "calcula el volumen"), ("A(x)=6x", "olvida elevar"), ("A(x)=4x^2", "cuenta solo cuatro caras")),
                    ("el área de un triángulo equilátero de lado $x$", "A(x)=\\dfrac{\\sqrt{3}}{4}x^2", ("A(x)=\\dfrac{x^2}{2}", "usa la mitad del cuadrado"), ("A(x)=3x", "calcula el perímetro"), ("A(x)=\\dfrac{\\sqrt{3}}{2}x", "calcula la altura"))])
    t, c, *d = ctx
    return SM("08", f"¿Qué función potencia modela {t}?", m(c), T(c, *d), "M", MO)

PLANTILLAS = {
    "7B-ALG-EXPR": [expr_perimetro, expr_compra],
    "7B-ALG-PROP": [prop_directa, prop_inversa],
    "8B-ALG-ECU": [ecu_edades, ecu_consecutivos],
    "8B-ALG-INEC": [inec_ascensor, inec_nota],
    "8B-ALG-AFIN": [afin_taxi, afin_vela],
    "8B-ALG-FUN": [fun_tabla, afin_taxi],
    "1M-ALG-PNOT": [pnot_area, pnot_marco],
    "1M-ALG-FACT": [fact_lados],
    "1M-ALG-SIST": [sist_entradas],
    "1M-ALG-RECTA": [recta_plan, recta_dos],
    "2M-ALG-ECUAD": [ecuad_area],
    "2M-ALG-FCUAD": [fcuad_lanz, fcuad_cerco],
    "2M-ALG-INV": [inv_taxi, inv_temp],
    "2M-ALG-EXP": [exp_auto],
    "3M-ALG-LOG": [log_ph, log_tiempo],
    "4M-ALG-POT": [pot_luz, pot_volumen, pot_contextos],
}
SUBTEMA = {("8B-ALG-FUN", "afin_taxi"): "05"}
