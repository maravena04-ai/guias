"""mod_dat.py · Preguntas de modelamiento de Datos y probabilidades (debilidad 3 de la auditoría, 06-12-2026).

Situaciones con encuestas, juegos de azar, notas y decisiones que se traducen a la expresión, la técnica de conteo
o el modelo de probabilidad adecuado. La correcta se arma con los datos; los distractores son errores típicos.
Lo usa modelar_argumentar.py."""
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
COLORES = ["rojas", "azules", "verdes", "amarillas", "blancas", "negras"]


def T(c, *d):
    return tres(m(c), [(m(a), e) for a, e in d])


# ------------------------------------------------------------------ 7B-EST-TABL / 7B-EST-MTC / 8B-EST-POS
def tabl_estima(r):
    P, n, k = r.choice([600, 800, 900, 1200, 1500]), r.choice([40, 50, 60, 80]), r.randint(8, 30)
    return SM("02", f"En un liceo de ${N(P)}$ estudiantes se encuestó a una muestra al azar de ${n}$, y ${k}$ dijeron que llegan en bicicleta. "
                    "¿Qué expresión estima cuántos estudiantes del liceo llegan en bicicleta?",
              m(f"\\dfrac{{{k}}}{{{n}}}\\cdot{N(P)}"), T(f"\\dfrac{{{k}}}{{{n}}}\\cdot{N(P)}", (f"\\dfrac{{{n}}}{{{k}}}\\cdot{N(P)}", "invierte la fracción de la muestra"),
                                                         (f"{k}\\cdot{N(P)}", "no divide por el tamaño de la muestra"), (f"{N(P)}-{k}", "resta en vez de usar la proporción")),
              "M", MO)


def tabl_circular(r):
    t, k = r.choice([20, 30, 36, 40, 60, 72]), r.randint(3, 15)
    return SM("06", f"En un gráfico circular se representan las respuestas de ${t}$ personas. ¿Qué expresión da el ángulo del sector de las ${k}$ personas que "
                    "eligieron fútbol?",
              m(f"\\dfrac{{{k}}}{{{t}}}\\cdot360^\\circ"), T(f"\\dfrac{{{k}}}{{{t}}}\\cdot360^\\circ", (f"\\dfrac{{{k}}}{{{t}}}\\cdot100^\\circ", "usa 100 en vez de 360°"),
                                                             (f"\\dfrac{{{t}}}{{{k}}}\\cdot360^\\circ", "invierte la fracción"), (f"{k}\\cdot360^\\circ", "no divide por el total")),
              "M", MO)


def mtc_nota(r):
    a, b, c = r.randint(40, 65), r.randint(40, 65), r.randint(40, 65)
    fa, fb, fc = (N(Q(v, 10), 1) for v in (a, b, c))
    return SM("07", f"Un estudiante tiene notas ${fa}$, ${fb}$ y ${fc}$, y le falta una cuarta. Si $x$ es esa nota, ¿qué ecuación indica la nota que necesita "
                    "para terminar con promedio $5{,}0$?",
              m(f"\\dfrac{{{fa}+{fb}+{fc}+x}}{{4}}=5{{,}}0"), T(f"\\dfrac{{{fa}+{fb}+{fc}+x}}{{4}}=5{{,}}0", (f"\\dfrac{{{fa}+{fb}+{fc}+x}}{{3}}=5{{,}}0", "divide por 3 notas"),
                                                                (f"\\dfrac{{{fa}+{fb}+{fc}}}{{3}}+x=5{{,}}0", "suma la nota al promedio de las otras"),
                                                                (f"{fa}+{fb}+{fc}+x=5{{,}}0", "olvida dividir")), "M", MO)


def mtc_atipico(r):
    return SM("06", r.choice(["En una empresa, casi todos ganan alrededor de $600{.}000$ pesos y el dueño gana $15{.}000{.}000$.",
                              "Los tiempos de un grupo en una carrera están entre $12$ y $16$ minutos, salvo uno que tardó $45$ minutos.",
                              "Las edades de los asistentes a un taller están entre $14$ y $17$ años, y la profesora tiene $62$."])
              + " ¿Qué medida representa mejor al grupo?",
              "La mediana", tres("La mediana", [("La media", "no considera que el dato atípico la desplaza"), ("El rango", "es una medida de dispersión"),
                                                ("El dato mayor", "elige el valor extremo")]), "M", MO)


def pos_cajon(r):
    return SM("05", r.choice(["Se quiere comparar los puntajes de dos cursos mostrando la mediana, los cuartiles y los extremos.",
                              "Se quiere mostrar en un solo gráfico dónde está la mitad central de las estaturas de dos grupos.",
                              "Se quiere comparar la dispersión de los tiempos de dos equipos usando cuartiles."])
              + " ¿Qué representación es la más adecuada?",
              "Un diagrama de cajón", tres("Un diagrama de cajón", [("Un gráfico circular", "sirve para partes de un todo"),
                                                                    ("Un gráfico de líneas", "sirve para cambios en el tiempo"), ("Una tabla de doble entrada", "cruza dos variables cualitativas")]),
              "M", MO)


def pos_percentil(r):
    n, k = r.choice([40, 50, 60, 80, 100, 120]), r.choice([10, 20, 25, 30, 75, 80, 90])
    return SM("02", f"Se ordenan de menor a mayor los puntajes de ${n}$ estudiantes. ¿Qué expresión da la posición del percentil ${k}$?",
              m(f"\\dfrac{{{k}}}{{100}}\\cdot{n}"), T(f"\\dfrac{{{k}}}{{100}}\\cdot{n}", (f"\\dfrac{{{k}}}{{{n}}}\\cdot100", "invierte los datos"),
                                                      (f"{k}+{n}", "suma el percentil y la cantidad de datos"), (f"\\dfrac{{{n}}}{{{k}}}", "divide la cantidad por el percentil")),
              "M", MO)


# ------------------------------------------------------------------ probabilidad
def prob_bolsa(sub, nivel):
    def g(r):
        a, b, c = r.randint(2, 9), r.randint(2, 9), r.randint(1, 6)
        c1, c2, c3 = r.sample(COLORES, 3)
        return SM(sub, f"Una bolsa tiene ${a}$ bolitas {c1}, ${b}$ {c2} y ${c}$ {c3}. ¿Qué expresión da la probabilidad de sacar al azar una bolita {c1}?",
                  m(f"\\dfrac{{{a}}}{{{a}+{b}+{c}}}"), T(f"\\dfrac{{{a}}}{{{a}+{b}+{c}}}", (f"\\dfrac{{{a}}}{{{b}+{c}}}", "divide por las otras bolitas"),
                                                         (f"\\dfrac{{1}}{{3}}", "considera que los tres colores son igual de probables"), (f"\\dfrac{{{a}+{b}+{c}}}{{{a}}}", "invierte la fracción")),
                  nivel, MO)
    g.__name__ = "prob_bolsa"
    return g


def prob_dos(sub, nivel):
    def g(r):
        p, q = r.choice([Q(1, 2), Q(1, 3), Q(2, 5), Q(3, 4), Q(1, 4)]), r.choice([Q(1, 2), Q(2, 3), Q(3, 5), Q(1, 5)])
        return SM(sub, f"La probabilidad de que llueva el sábado es ${FR(p)}$ y, sin relación con eso, la de que un equipo gane su partido es ${FR(q)}$. "
                       "¿Qué expresión da la probabilidad de que llueva y el equipo gane?",
                  m(f"{FR(p)}\\cdot{FR(q)}"), T(f"{FR(p)}\\cdot{FR(q)}", (f"{FR(p)}+{FR(q)}", "suma en vez de multiplicar"),
                                                (f"{FR(p)}+{FR(q)}-{FR(p)}\\cdot{FR(q)}", "calcula la probabilidad de que ocurra al menos uno"), (f"1-{FR(p)}\\cdot{FR(q)}", "calcula el complemento")),
                  nivel, MO)
    g.__name__ = "prob_dos"
    return g


def prob_almenos(sub, nivel):
    def g(r):
        p, n = r.choice([Q(1, 6), Q(1, 4), Q(1, 2), Q(1, 3), Q(1, 10)]), r.randint(3, 6)
        return SM(sub, f"Un juego se gana con probabilidad ${FR(p)}$ en cada intento, de forma independiente. ¿Qué expresión da la probabilidad de ganar al menos "
                       f"una vez en ${n}$ intentos?",
                  m(f"1-\\left(1-{FR(p)}\\right)^{{{n}}}"), T(f"1-\\left(1-{FR(p)}\\right)^{{{n}}}", (f"{n}\\cdot{FR(p)}", "suma las probabilidades de cada intento"),
                                                              (f"\\left({FR(p)}\\right)^{{{n}}}", "calcula ganar todas las veces"), (f"\\left(1-{FR(p)}\\right)^{{{n}}}", "calcula no ganar nunca")),
                  nivel, MO)
    g.__name__ = "prob_almenos"
    return g


def prob_cond(r):
    a, b, c, d = r.randint(10, 40), r.randint(10, 40), r.randint(10, 40), r.randint(10, 40)
    return SM("07", f"En un curso, ${a}$ mujeres y ${b}$ hombres practican deporte, y ${c}$ mujeres y ${d}$ hombres no practican. Se elige al azar a alguien "
                    "que practica deporte. ¿Qué expresión da la probabilidad de que sea mujer?",
              m(f"\\dfrac{{{a}}}{{{a}+{b}}}"), T(f"\\dfrac{{{a}}}{{{a}+{b}}}", (f"\\dfrac{{{a}}}{{{a}+{c}}}", "condiciona por ser mujer en vez de practicar deporte"),
                                                 (f"\\dfrac{{{a}}}{{{a}+{b}+{c}+{d}}}", "divide por el total del curso"), (f"\\dfrac{{{a}+{c}}}{{{a}+{b}+{c}+{d}}}", "calcula la probabilidad de ser mujer")),
              "M", MO)


def prob_bayes(r):
    pa, da, db = r.choice([55, 60, 65, 70]), r.choice([2, 3, 4, 5]), r.choice([1, 2, 6, 8])
    pb = 100 - pa
    A, B = N(Q(pa, 100), 2), N(Q(pb, 100), 2)
    a, b = N(Q(da, 100), 2), N(Q(db, 100), 2)
    return SM("05", f"La máquina A fabrica el ${pa}\\%$ de las piezas, con un ${da}\\%$ de defectuosas, y la máquina B el resto, con un ${db}\\%$ de defectuosas. "
                    "¿Qué expresión da la probabilidad de que una pieza elegida al azar sea defectuosa?",
              m(f"{A}\\cdot{a}+{B}\\cdot{b}"), T(f"{A}\\cdot{a}+{B}\\cdot{b}", (f"{a}+{b}", "suma los porcentajes de defectuosas"),
                                                 (f"{A}\\cdot{a}\\cdot{B}\\cdot{b}", "multiplica todo"), (f"\\dfrac{{{a}+{b}}}{{2}}", "promedia los porcentajes")), "A", MO)


# ------------------------------------------------------------------ conteo
def comb_tecnica(r):
    casos = [("elegir presidente, secretario y tesorero entre $n$ socios", "Variación (importa el orden)", "Combinación (no importa el orden)"),
             ("elegir $3$ delegados iguales entre $n$ estudiantes", "Combinación (no importa el orden)", "Variación (importa el orden)"),
             ("ordenar $n$ libros distintos en un estante", "Permutación", "Combinación (no importa el orden)"),
             ("formar claves de $4$ dígitos distintos", "Variación (importa el orden)", "Combinación (no importa el orden)"),
             ("elegir $5$ cartas de un mazo", "Combinación (no importa el orden)", "Permutación"),
             ("sentar a $n$ personas en una fila", "Permutación", "Variación (importa el orden)")]
    sit, c, d1 = r.choice(casos)
    otras = [x for x in ("Variación (importa el orden)", "Combinación (no importa el orden)", "Permutación", "Principio aditivo (sumar casos)")
             if x not in (c, d1)]
    return SM("06", f"¿Qué técnica de conteo modela la situación de {sit}?", c,
              tres(c, [(d1, "no distingue si importa el orden"), (otras[0], "elige una técnica que no corresponde"), (otras[1], "elige una técnica que no corresponde")]),
              "M", MO)


def comb_menu(r):
    a, b, c = r.randint(2, 5), r.randint(2, 6), r.randint(2, 4)
    return SM("03", f"Un menú ofrece ${a}$ entradas, ${b}$ platos de fondo y ${c}$ postres. ¿Qué expresión da la cantidad de menús distintos con una "
                    "opción de cada tipo?",
              m(f"{a}\\cdot{b}\\cdot{c}"), T(f"{a}\\cdot{b}\\cdot{c}", (f"{a}+{b}+{c}", "suma las opciones"), (f"\\binom{{{a + b + c}}}{{3}}", "elige 3 platos cualesquiera"),
                                             (f"({a}+{b})\\cdot{c}", "suma dos etapas que van juntas")), "M", MO)


def comb_comision(r):
    n, k = r.randint(6, 15), r.choice([2, 3, 4])
    return SM("07", f"De un grupo de ${n}$ personas se elige al azar una comisión de ${k}$ integrantes. Ana está en el grupo. ¿Qué expresión da la probabilidad "
                    "de que Ana quede en la comisión?",
              m(f"\\dfrac{{\\binom{{{n - 1}}}{{{k - 1}}}}}{{\\binom{{{n}}}{{{k}}}}}"),
              T(f"\\dfrac{{\\binom{{{n - 1}}}{{{k - 1}}}}}{{\\binom{{{n}}}{{{k}}}}}", (f"\\dfrac{{1}}{{\\binom{{{n}}}{{{k}}}}}", "cuenta una sola comisión favorable"),
                (f"\\dfrac{{1}}{{{n}}}", "olvida que se eligen varios"), (f"\\dfrac{{\\binom{{{n - 1}}}{{{k}}}}}{{\\binom{{{n}}}{{{k}}}}}", "cuenta las comisiones sin Ana")), "A", MO)


# ------------------------------------------------------------------ variables aleatorias, binomial, normal
def vad_juego(r):
    g, p, n = r.choice([500, 1000, 2000, 3000]), r.choice([200, 300, 500, 1000]), r.choice([4, 5, 6, 8, 10])
    return SM("06", f"En un juego se paga ${N(p)}$ pesos por jugar y se gana un premio de ${N(g)}$ pesos con probabilidad $\\dfrac{{1}}{{{n}}}$. ¿Qué expresión da "
                    "la ganancia esperada por juego?",
              m(f"\\dfrac{{1}}{{{n}}}\\cdot{N(g)}-{N(p)}"), T(f"\\dfrac{{1}}{{{n}}}\\cdot{N(g)}-{N(p)}", (f"{N(g)}-{N(p)}", "no pondera por la probabilidad"),
                                                              (f"\\dfrac{{1}}{{{n}}}\\cdot({N(g)}-{N(p)})", "paga la entrada solo cuando gana"), (f"\\dfrac{{{N(g)}}}{{{n}}}+{N(p)}", "suma el costo")),
              "M", MO)


def bin_tiros(r):
    n, k, p = r.randint(5, 10), r.randint(2, 4), r.choice([Q(1, 2), Q(1, 3), Q(2, 5), Q(3, 4), Q(1, 4)])
    q = 1 - p
    return SM("03", f"Un jugador acierta un tiro libre con probabilidad ${FR(p)}$, de forma independiente. ¿Qué expresión da la probabilidad de que acierte "
                    f"exactamente ${k}$ de ${n}$ tiros?",
              m(f"\\binom{{{n}}}{{{k}}}\\left({FR(p)}\\right)^{{{k}}}\\left({FR(q)}\\right)^{{{n - k}}}"),
              T(f"\\binom{{{n}}}{{{k}}}\\left({FR(p)}\\right)^{{{k}}}\\left({FR(q)}\\right)^{{{n - k}}}",
                (f"\\left({FR(p)}\\right)^{{{k}}}\\left({FR(q)}\\right)^{{{n - k}}}", "olvida el coeficiente binomial"),
                (f"\\binom{{{n}}}{{{k}}}\\left({FR(p)}\\right)^{{{n - k}}}\\left({FR(q)}\\right)^{{{k}}}", "intercambia los exponentes"),
                (f"{k}\\cdot{FR(p)}", "multiplica los aciertos por la probabilidad")), "M", MO)


def norm_z(r):
    mu, s, x = r.choice([500, 60, 170, 100]), None, None
    s = {500: 100, 60: 8, 170: 7, 100: 15}[mu]
    x = mu + r.choice([-2, -1, 1, 2]) * s + r.choice([0, s // 2])
    ctx = {500: "Los puntajes de una prueba", 60: "Las masas de un grupo de perros (kg)", 170: "Las estaturas de un grupo (cm)", 100: "Los resultados de un test"}[mu]
    return SM("05", f"{ctx} siguen una distribución normal de media ${mu}$ y desviación estándar ${s}$. ¿Qué expresión estandariza el valor ${x}$?",
              m(f"\\dfrac{{{x}-{mu}}}{{{s}}}"), T(f"\\dfrac{{{x}-{mu}}}{{{s}}}", (f"\\dfrac{{{mu}-{x}}}{{{s}}}", "resta en el orden contrario"),
                                                  (f"\\dfrac{{{x}-{mu}}}{{{s * s}}}", "divide por la varianza"), (f"\\dfrac{{{x}}}{{{s}}}-{mu}", "resta la media después de dividir")),
              "M", MO)


# ------------------------------------------------------------------ dispersión y dos variables
def disp_regular(r):
    a, b = r.randint(2, 6), r.randint(7, 12)
    return SM("07", f"Dos máquinas llenan bolsas con la misma media. La A tiene desviación estándar ${a}$ g y la B, ${b}$ g. Para elegir la más regular, "
                    "¿qué criterio corresponde usar?",
              f"Elegir la de menor desviación estándar: la A",
              tres("Elegir la de menor desviación estándar: la A", [("Elegir la de mayor desviación estándar: la B", "confunde regularidad con dispersión"),
                                                                     ("Comparar las medias, porque son distintas", "no lee que las medias son iguales"),
                                                                     ("No se puede decidir sin conocer el rango", "cree que el rango es indispensable")]), "M", MO)


def dos_recta(r):
    mm, b, x = r.choice([2, 3, 4, 5]), r.randint(5, 30), r.randint(10, 30)
    return SM("06", f"La recta de tendencia entre la temperatura $x$ (°C) y las ventas de helados $y$ es $y={mm}x+{b}$. ¿Qué expresión estima las ventas "
                    f"un día de ${x}$ °C?",
              m(f"{mm}\\cdot{x}+{b}"), T(f"{mm}\\cdot{x}+{b}", (f"{mm}+{x}\\cdot{b}", "multiplica el dato equivocado"), (f"\\dfrac{{{x}-{b}}}{{{mm}}}", "despeja $x$ en vez de evaluar"),
                                         (f"{mm}\\cdot{x}", "olvida el coeficiente de posición")), "M", MO)


def agru_media(r):
    m1, m2, m3 = r.choice([(5, 15, 25), (10, 30, 50), (2, 6, 10)])
    f1, f2, f3 = r.randint(2, 9), r.randint(2, 9), r.randint(2, 9)
    return SM("03", f"Una tabla agrupa datos en tres intervalos con marcas de clase ${m1}$, ${m2}$ y ${m3}$ y frecuencias ${f1}$, ${f2}$ y ${f3}$. ¿Qué expresión "
                    "da la media?",
              m(f"\\dfrac{{{m1}\\cdot{f1}+{m2}\\cdot{f2}+{m3}\\cdot{f3}}}{{{f1}+{f2}+{f3}}}"),
              T(f"\\dfrac{{{m1}\\cdot{f1}+{m2}\\cdot{f2}+{m3}\\cdot{f3}}}{{{f1}+{f2}+{f3}}}", (f"\\dfrac{{{m1}+{m2}+{m3}}}{{3}}", "promedia las marcas sin frecuencias"),
                (f"\\dfrac{{{m1}\\cdot{f1}+{m2}\\cdot{f2}+{m3}\\cdot{f3}}}{{3}}", "divide por la cantidad de intervalos"), (f"\\dfrac{{{f1}+{f2}+{f3}}}{{3}}", "promedia las frecuencias")),
              "M", MO)


PLANTILLAS = {
    "7B-EST-TABL": [tabl_estima, tabl_circular],
    "7B-EST-MTC": [mtc_nota, mtc_atipico],
    "7B-EST-PROB": [prob_bolsa("07", "B")],
    "8B-EST-POS": [pos_percentil, pos_cajon],
    "8B-EST-COMB": [comb_menu, prob_dos("05", "M")],
    "1M-EST-PROB": [prob_dos("07", "M"), prob_almenos("07", "A")],
    "1M-EST-DOS": [dos_recta, prob_cond],
    "1M-EST-AGRU": [agru_media],
    "2M-EST-COMB": [comb_tecnica, comb_comision],
    "2M-EST-VAD": [vad_juego],
    "3M-EST-DISP": [disp_regular],
    "3M-EST-COND": [prob_cond, prob_bayes],
    "4M-EST-BIN": [bin_tiros, prob_almenos("06", "M")],
    "4M-EST-NORM": [norm_z],
}
SUBTEMA = {("1M-EST-DOS", "prob_cond"): "06", ("3M-EST-COND", "prob_cond"): "01"}
