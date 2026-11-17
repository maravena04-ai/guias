"""Datos y Azar 7.º básico: tablas y gráficos (7B-EST-TABL), tendencia central (7B-EST-MTC) y probabilidad (7B-EST-PROB).

Fuentes: fichas del docente «Tablas de frecuencia», «Tipos de gráficos», «Medidas de tendencia central - Datos no
agrupados» y «Ficha de trabajo N°1» (probabilidad clásica). El muestreo (OA 14) y la ley de los grandes números se
redactaron aparte. Cada generador recibe la dificultad y un random.Random y CALCULA la respuesta; los gráficos se
dibujan con los mismos datos del enunciado (el gráfico es el dato).
Uso (desde la raíz):  python3 herramientas/fabricas/est_7b.py  y luego  python3 herramientas/figuras_svg.py"""
import os
import sys
from fractions import Fraction as Q

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from algebra_ampliacion import S  # noqa: E402
from amp_geo_util import reg  # noqa: E402
from est import (FR, M, N, PC, R, barras, barras_h, circular, con_fig, datos_txt, figm, histograma, lineas,  # noqa: E402
                 media, mediana, modas, nuevo, puntos, registrar_catalogo, ruleta as ruleta_fig, serie, tabla, tabla_frec, arbol)

CATEG = {
    "el deporte favorito": ["Fútbol", "Básquetbol", "Vóleibol", "Tenis", "Natación"],
    "la fruta favorita": ["Manzana", "Plátano", "Naranja", "Uva", "Frutilla"],
    "el medio de transporte para ir al colegio": ["Micro", "Metro", "Auto", "Bicicleta", "A pie"],
    "la mascota que tienen en casa": ["Perro", "Gato", "Pez", "Ave", "Ninguna"],
    "el género musical favorito": ["Pop", "Rock", "Reggaetón", "Cumbia", "Urbano"],
    "la asignatura favorita": ["Matemática", "Lenguaje", "Historia", "Ciencias", "Artes"],
}
NUMER = {
    "el número de hermanos": (0, 4), "el número de mascotas": (0, 4), "la cantidad de libros leídos en el mes": (0, 5),
    "la cantidad de goles por partido": (0, 5), "las horas de deporte a la semana": (1, 6), "el número de calzado": (35, 40),
}
def de_(t):
    """«de» + artículo: del deporte, de la fruta."""
    return "del " + t[3:] if t.startswith("el ") else "de " + t


GRUPOS = ["un curso de 7° básico", "los estudiantes de un taller", "un grupo de vecinos", "un club deportivo", "un curso de 8° básico"]
COMUNAS = ["Temuco", "Padre Las Casas", "Villarrica", "Pucón", "Angol", "Lautaro"]


def sec(K, titulo, sub, act, instr, lista, cols=1, cols_sol=1, hab=None):
    K.seccion(titulo, sub, act, instr, lista, cols=cols, cols_sol=cols_sol, hab=hab)


def frecs(r, k, n_min, n_max):
    """k frecuencias positivas cuya suma está entre n_min y n_max."""
    for intento in range(2000):
        fs = [r.randint(1, max(2, n_max // k + 3)) for _ in range(k)]
        if n_min <= sum(fs) <= n_max and len(set(fs)) >= min(k - 1, 3 if intento > 200 else k - 1):
            return fs
    return fs


def frecs_total(r, k, total):
    """k frecuencias positivas que suman exactamente 'total'."""
    for intento in range(500):
        cortes = sorted(r.sample(range(1, total), k - 1))
        fs = [b - a for a, b in zip([0] + cortes, cortes + [total])]
        if len(set(fs)) >= min(k - 1, 3 if intento > 50 else k - 1):
            return fs
    return fs


# ====================================================================================== 7B-EST-TABL
TIPOS_VAR = [
    ("el color de ojos", "cualitativa nominal"), ("el deporte favorito", "cualitativa nominal"),
    ("la comuna donde vive", "cualitativa nominal"), ("el tipo de sangre", "cualitativa nominal"),
    ("la marca de celular", "cualitativa nominal"), ("el medio de transporte que usa", "cualitativa nominal"),
    ("el nivel de satisfacción con un servicio (malo, regular, bueno, excelente)", "cualitativa ordinal"),
    ("el curso (7° básico, 8° básico, 1° medio)", "cualitativa ordinal"),
    ("la talla de polera (S, M, L, XL)", "cualitativa ordinal"), ("el lugar de llegada en una carrera", "cualitativa ordinal"),
    ("el nivel de picante de una comida (bajo, medio, alto)", "cualitativa ordinal"),
    ("el número de hermanos", "cuantitativa discreta"), ("la cantidad de goles en un partido", "cuantitativa discreta"),
    ("el número de libros leídos en el año", "cuantitativa discreta"), ("la cantidad de mensajes enviados en un día", "cuantitativa discreta"),
    ("el número de personas que viven en una casa", "cuantitativa discreta"),
    ("la estatura en metros", "cuantitativa continua"), ("la masa corporal en kilogramos", "cuantitativa continua"),
    ("el tiempo que tarda en llegar al colegio", "cuantitativa continua"), ("la temperatura máxima del día", "cuantitativa continua"),
    ("la cantidad de agua consumida en litros", "cuantitativa continua"),
]


def gens_tabl(F):
    fig = lambda t: figm(F, t)  # noqa: E731

    def tipo_variable(d, r):
        v, t = r.choice(TIPOS_VAR)
        if d == "B":
            return f"Clasifica como cualitativa o cuantitativa la variable: {v}.", R(t.split()[0]) + "."
        if d == "M":
            return f"Clasifica la variable «{v}» como cualitativa (nominal u ordinal) o cuantitativa (discreta o continua).", R(t) + "."
        v2, t2 = r.choice([x for x in TIPOS_VAR if x[1] != t])
        return (f"En una encuesta se pregunta {v} y {v2}. Clasifica ambas variables y explica la diferencia.",
                f"{v.capitalize()}: {R(t)}; {v2}: {R(t2)}. " + (
                    "Una cuenta (valores aislados) y la otra mide (cualquier valor de un intervalo)." if {t.split()[-1], t2.split()[-1]} == {"discreta", "continua"}
                    else "Las cualitativas describen cualidades; las cuantitativas toman valores numéricos."))

    def muestreo(d, r):
        N_ = r.choice([300, 400, 450, 500, 600, 800, 900, 1200, 1500, 2000])
        n = r.choice([20, 25, 40, 50, 60, 80, 100])
        k = r.randint(max(1, n // 10), n - n // 5)
        p = Q(100 * k, n)
        cosa = r.choice(["prefiere el fútbol", "llega al colegio en micro", "tiene mascota", "lee al menos un libro al mes",
                         "usa bicicleta", "prefiere la playa en vacaciones"])
        lugar = r.choice(["un colegio", "una comuna", "un club", "un liceo"])
        if d == "B":
            return (f"En una muestra de ${n}$ estudiantes de {lugar}, ${k}$ {cosa.replace('prefiere', 'prefieren').replace('llega', 'llegan').replace('tiene', 'tienen').replace('lee', 'leen').replace('usa', 'usan')}. "
                    f"¿Qué porcentaje de la muestra cumple esa característica?",
                    f"$\\dfrac{{{k}}}{{{n}}}\\cdot100={R(PC(p))}$")
        if d == "M":
            est = p * N_ / 100
            return (f"{lugar.capitalize()} tiene ${N(N_)}$ estudiantes. En una muestra al azar de ${n}$, ${k}$ dicen que {cosa}. "
                    f"Estima cuántos estudiantes de {lugar} {cosa}.",
                    f"${PC(p)}$ de ${N(N_)}$: $\\approx{R(N(round(est)))}$ estudiantes")
        n2 = r.choice([x for x in (20, 25, 40, 50, 80, 100) if x != n])
        k2 = r.randint(max(1, n2 // 10), n2 - n2 // 5)
        pt = Q(100 * (k + k2), n + n2)
        return (f"Para estimar cuántos de los ${N(N_)}$ estudiantes de {lugar} {cosa}, dos cursos hicieron muestreos: "
                f"el primero encontró ${k}$ de ${n}$ y el segundo ${k2}$ de ${n2}$. Junta ambas muestras y estima el total.",
                f"$\\dfrac{{{k + k2}}}{{{n + n2}}}\\approx{PC(pt, 1)}$; estimación: $\\approx{R(N(round(pt * N_ / 100)))}$ estudiantes")

    def construir_tabla(d, r):
        var, (lo, hi) = r.choice(list(NUMER.items()))
        xs = list(range(lo, hi + 1))
        n = {"B": 15, "M": 20, "A": 25}[d] + r.choice([0, 5])
        fs = frecs_total(r, len(xs), n)
        datos = [x for x, f in zip(xs, fs) for _ in range(f)]
        r.shuffle(datos)
        g = r.choice(GRUPOS)
        extra = {"B": (), "M": ("fr%",), "A": ("F", "fr%")}[d]
        pide = {"B": "la tabla de frecuencias absolutas", "M": "la tabla de frecuencias absolutas y relativas porcentuales",
                "A": "la tabla con frecuencia absoluta, absoluta acumulada y relativa porcentual"}[d]
        return (f"Se registró {var} de {g}: {datos_txt(datos)}. Construye {pide}.",
                tabla_frec(xs, fs, "x_i", extra))

    def completar_tabla(d, r):
        cats = r.choice(list(CATEG.values()))[:4]
        n = r.choice([20, 25, 40, 50])
        fs = frecs_total(r, 4, n)
        i = r.randrange(4)
        if d == "B":
            filas = [[c, ("$x$" if j == i else f)] for j, (c, f) in enumerate(zip(cats, fs))] + [["Total", n]]
            return (f"Encuentra la frecuencia $x$ que falta en la tabla.\\\\{tabla(['Categoría', '$f_i$'], filas, linea_total=True)}",
                    f"$x={n}-{sum(fs) - fs[i]}={R(fs[i])}$")
        if d == "M":
            filas = [[c, f, ("$x$" if j == i else N(Q(f, n), 2))] for j, (c, f) in enumerate(zip(cats, fs))] + [["Total", n, 1]]
            return (f"Calcula la frecuencia relativa $x$ que falta.\\\\{tabla(['Categoría', '$f_i$', '$fr_i$'], filas, linea_total=True)}",
                    f"$x=\\dfrac{{{fs[i]}}}{{{n}}}={R(N(Q(fs[i], n), 3))}$")
        # A: solo relativas y el total; se pide la absoluta
        filas = [[c, ("$x$" if j == i else "")] + [PC(Q(100 * f, n))] for j, (c, f) in enumerate(zip(cats, fs))]
        return (f"En una encuesta a ${n}$ personas se obtuvo la tabla. Calcula $x$, la frecuencia absoluta de «{cats[i]}».\\\\"
                f"{tabla(['Categoría', '$f_i$', '$fr_i\\%$'], filas)}",
                f"$x={PC(Q(100 * fs[i], n))}\\cdot{n}={R(fs[i])}$")

    def acumuladas(d, r):
        var, (lo, hi) = r.choice(list(NUMER.items()))
        xs = list(range(lo, hi + 1))
        n = r.choice([20, 25, 40, 50])
        fs = frecs_total(r, len(xs), n)
        t = tabla_frec(xs, fs, "x_i")
        k = r.randrange(1, len(xs) - 1)
        F = sum(fs[:k + 1])
        if d == "B":
            return (f"La tabla muestra {var} de ${n}$ estudiantes. ¿Cuántos tienen a lo más ${xs[k]}$?\\\\{t}",
                    f"$F={'+'.join(str(f) for f in fs[:k + 1])}={R(F)}$")
        if d == "M":
            return (f"La tabla muestra {var} de ${n}$ estudiantes. ¿Qué porcentaje tiene más de ${xs[k]}$?\\\\{t}",
                    f"$\\dfrac{{{n - F}}}{{{n}}}\\cdot100={R(PC(Q(100 * (n - F), n)))}$")
        j = r.randrange(0, k)
        m = sum(fs[j + 1:k + 1])
        return (f"La tabla muestra {var} de ${n}$ estudiantes. Completa la columna de frecuencia relativa porcentual acumulada "
                f"y responde: ¿qué porcentaje tiene más de ${xs[j]}$ y a lo más ${xs[k]}$?\\\\{t}",
                f"$Fr\\%$: {', '.join('$' + PC(Q(100 * sum(fs[:i + 1]), n)) + '$' for i in range(len(xs)))}. "
                f"Entre ambos: $\\dfrac{{{m}}}{{{n}}}\\cdot100={R(PC(Q(100 * m, n)))}$")

    def leer_barras(d, r):
        nombre, cats = r.choice(list(CATEG.items()))
        k = 4 if d == "B" else 5
        cats = cats[:k]
        fs = frecs(r, k, 20, 45)
        while len(set(fs)) < k:
            fs = frecs(r, k, 20, 45)
        g = barras(cats, fs, "Estudiantes", rotar=k == 5)
        n = sum(fs)
        i, j = r.sample(range(k), 2)
        if d == "B":
            mx = cats[fs.index(max(fs))]
            return (f"El gráfico muestra {nombre} de un curso. ¿Cuál es la categoría más frecuente y cuántos estudiantes la eligieron?\\\\{fig(g)}",
                    f"{R(mx)}, con ${R(max(fs))}$ estudiantes")
        if d == "M":
            return (f"El gráfico muestra {nombre} de un curso. ¿Cuántos estudiantes respondieron en total y cuántos más eligieron «{cats[i]}» que «{cats[j]}»?\\\\{fig(g)}",
                    f"Total ${R(n)}$; diferencia ${fs[i]}-{fs[j]}={R(fs[i] - fs[j])}$" if fs[i] >= fs[j] else
                    f"Total ${R(n)}$; «{cats[i]}» tiene ${R(fs[j] - fs[i])}$ estudiantes menos que «{cats[j]}»")
        return (f"El gráfico muestra {nombre} de un curso. ¿Qué porcentaje del curso eligió «{cats[i]}» o «{cats[j]}»? Aproxima a la décima.\\\\{fig(g)}",
                f"$\\dfrac{{{fs[i]}+{fs[j]}}}{{{n}}}\\cdot100\\approx{R(PC(Q(100 * (fs[i] + fs[j]), n), 1))}$")

    def construir_barras(d, r):
        nombre, cats = r.choice(list(CATEG.items()))
        k = {"B": 3, "M": 4, "A": 5}[d]
        cats = cats[:k]
        fs = frecs(r, k, 12, 35)
        filas = [[c, f] for c, f in zip(cats, fs)]
        g = barras(cats, fs, "Frecuencia", rotar=k == 5, etiquetas=True)
        return (f"Construye un gráfico de barras con la tabla {de_(nombre)} de un grupo.\\\\{tabla(['Categoría', '$f_i$'], filas)}",
                f"Una barra por categoría, de altura igual a su frecuencia:\\\\{fig(g)}")

    def angulos_circ(d, r):
        nombre, cats = r.choice(list(CATEG.items()))
        k = {"B": 3, "M": 4, "A": 5}[d]
        n = r.choice([20, 24, 30, 36, 40, 45, 60, 72, 90, 120]) if d != "A" else r.choice([24, 36, 40, 45, 60, 72])
        while True:
            fs = frecs_total(r, k, n)
            if d == "A" or all((360 * f) % n == 0 for f in fs):
                break
        cats = cats[:k]
        filas = [[c, f] for c, f in zip(cats, fs)]
        t = tabla(["Categoría", "$f_i$"], filas)
        if d == "B":
            i = r.randrange(k)
            return (f"En un gráfico circular {de_(nombre)} de ${n}$ personas, ¿cuánto mide el ángulo del sector «{cats[i]}»?\\\\{t}",
                    f"$\\dfrac{{{fs[i]}}}{{{n}}}\\cdot360^\\circ={R(N(Q(360 * fs[i], n)) + '^\\circ')}$")
        angs = [Q(360 * f, n) for f in fs]
        g = circular(cats, fs)
        return (f"Calcula el ángulo de cada sector y construye el gráfico circular {de_(nombre)} de ${n}$ personas.\\\\{t}",
                "Ángulos: " + ", ".join(f"{c} ${R(N(a, 1) + '^\\circ')}$" for c, a in zip(cats, angs)) + f".\\\\{fig(g)}")

    def leer_circular(d, r):
        nombre, cats = r.choice(list(CATEG.items()))
        k = 4 if d != "A" else 5
        cats = cats[:k]
        n = r.choice([200, 400, 500, 800, 1000, 1200]) if d != "B" else r.choice([20, 40, 50, 100])
        while True:
            pc = frecs_total(r, k, 20)  # porcentajes múltiplos de 5
            pc = [5 * p for p in pc]
            if all(p * n % 100 == 0 for p in pc):
                break
        g = circular(cats, pc)
        i = r.randrange(k)
        if d == "B":
            return (f"El gráfico circular muestra {nombre} de ${n}$ personas. ¿Cuántas personas eligieron «{cats[i]}»?\\\\{fig(g)}",
                    f"${pc[i]}\\%$ de ${n}$: ${R(N(pc[i] * n // 100))}$")
        if d == "M":
            j = r.choice([x for x in range(k) if x != i])
            return (f"El gráfico circular muestra {nombre} de ${N(n)}$ personas. ¿Cuántas personas más eligieron «{cats[i]}» que «{cats[j]}»? Si es negativo, indica cuántas menos.\\\\{fig(g)}",
                    f"$({pc[i]}-{pc[j]})\\%$ de ${N(n)}$: ${R(N((pc[i] - pc[j]) * n // 100))}$")
        x = pc[i] * n // 100
        return (f"En el gráfico circular {de_(nombre)} de un grupo, «{cats[i]}» corresponde a ${N(x)}$ personas. ¿Cuántas personas tiene el grupo y cuánto mide el ángulo de ese sector?\\\\{fig(g)}",
                f"${N(x)}$ es el ${pc[i]}\\%$: total ${R(N(n))}$; ángulo ${R(N(Q(360 * pc[i], 100), 1) + '^\\circ')}$")

    def leer_histograma(d, r):
        a = r.choice([5, 10, 2, 4])
        l0 = r.choice({5: [40, 50, 145], 10: [0, 20, 30, 140], 2: [10, 20], 4: [0, 12]}[a])
        k = 5
        lims = [l0 + a * i for i in range(k + 1)]
        fs = frecs(r, k, 25, 50)
        var = {5: "la masa (kg)" if l0 < 100 else "la estatura (cm)", 10: "el puntaje" if l0 < 100 else "la estatura (cm)", 2: "el tiempo (min)", 4: "la edad (años)"}[a]
        g = histograma(lims, fs, titulo_x=var.capitalize(), titulo_y="Personas")
        n = sum(fs)
        i = r.randrange(k)
        if d == "B":
            return (f"El histograma muestra {var} de un grupo. ¿Cuántas personas hay en el intervalo $[{N(lims[i])},{N(lims[i + 1])})$?\\\\{fig(g)}",
                    f"${R(fs[i])}$ personas")
        if d == "M":
            return (f"El histograma muestra {var} de un grupo. ¿Cuántas personas tienen un valor menor que ${N(lims[i + 1])}$ y qué porcentaje del total son? Aproxima a la décima.\\\\{fig(g)}",
                    f"${'+'.join(str(f) for f in fs[:i + 1])}={R(sum(fs[:i + 1]))}$; ${R(PC(Q(100 * sum(fs[:i + 1]), n), 1))}$ de ${n}$")
        mc = [N(Q(lims[j] + lims[j + 1], 2)) for j in range(k)]
        return (f"El histograma muestra {var} de un grupo. Escribe la marca de clase de cada intervalo y describe cómo se construye el polígono de frecuencias.\\\\{fig(g)}",
                f"Marcas de clase: {', '.join('$' + m + '$' for m in mc)}. El polígono une los puntos (marca de clase, frecuencia) "
                f"y se cierra en el eje en la marca anterior a la primera y la posterior a la última.\\\\{fig(histograma(lims, fs, titulo_x=var.capitalize(), titulo_y='Personas', poligono=True))}")

    def leer_lineas(d, r):
        meses = ["Ene", "Feb", "Mar", "Abr", "May", "Jun"]
        tipo = r.choice(["temp", "ventas", "visitas"])
        if tipo == "temp":
            base = r.randint(8, 14)
            vals = [base + r.randint(-3, 6) for _ in meses]
            ty, u = "Temperatura ($^\\circ$C)", "^\\circ\\text{C}"
            que = f"la temperatura media de cada mes en {r.choice(COMUNAS)}"
        elif tipo == "ventas":
            vals = [r.randint(2, 12) * 10 for _ in meses]
            ty, u = "Unidades", "\\text{ unidades}"
            que = "las ventas mensuales de una tienda"
        else:
            vals = [r.randint(10, 60) * 5 for _ in meses]
            ty, u = "Visitas", "\\text{ visitas}"
            que = "las visitas a un museo"
        if len(set(vals)) < 5:
            return None
        g = lineas(meses, vals, ty)
        sub = [vals[i + 1] - vals[i] for i in range(5)]
        if d == "B":
            i = vals.index(max(vals))
            return (f"El gráfico muestra {que}. ¿En qué mes se alcanzó el valor más alto y cuál fue?\\\\{fig(g)}",
                    f"En {R(meses[i])}: ${R(N(max(vals)))}{u}$")
        if d == "M":
            i = sub.index(max(sub))
            if max(sub) <= 0:
                return None
            return (f"El gráfico muestra {que}. ¿Entre qué meses consecutivos hubo el mayor aumento y de cuánto fue?\\\\{fig(g)}",
                    f"Entre {R(meses[i])} y {R(meses[i + 1])}: ${R(N(max(sub)))}{u}$")
        return (f"El gráfico muestra {que}. Calcula el promedio de los seis meses y señala en qué meses el valor estuvo sobre el promedio.\\\\{fig(g)}",
                f"Promedio $\\dfrac{{{N(sum(vals))}}}{{6}}\\approx{R(N(Q(sum(vals), 6), 1))}$; sobre él: " +
                ", ".join(R(m) for m, v in zip(meses, vals) if v > Q(sum(vals), 6)) + ".")

    def elegir_grafico(d, r):
        casos = [("la cantidad de estudiantes que prefiere cada deporte", "de barras", "compara frecuencias de categorías"),
                 ("la distribución del presupuesto familiar en porcentajes", "circular", "muestra partes de un todo"),
                 ("la temperatura de una ciudad durante una semana", "de líneas", "muestra la variación en el tiempo"),
                 ("las estaturas de 40 estudiantes agrupadas en intervalos", "histograma", "la variable es continua y está agrupada"),
                 ("la evolución de la población de Chile desde 1990", "de líneas", "muestra una tendencia en el tiempo"),
                 ("el porcentaje de votos de cada candidato en una elección", "circular", "las partes forman el $100\\%$"),
                 ("la cantidad de libros prestados por mes en dos bibliotecas", "de líneas o de barras dobles", "compara dos series en el tiempo"),
                 ("el medio de transporte que usan los trabajadores de una empresa", "de barras", "la variable es cualitativa"),
                 ("los tiempos de 30 corredores en una maratón", "histograma", "la variable es continua")]
        c, g, why = r.choice(casos)
        if d == "B":
            return f"¿Qué gráfico es más adecuado para representar {c}?", f"Gráfico {R(g)}: {why}."
        if d == "M":
            return (f"Un estudiante representó {c} con un gráfico que no es el más adecuado. ¿Qué gráfico recomendarías y por qué?",
                    f"Gráfico {R(g)}, porque {why}.")
        return None

    return dict(tipo_variable=tipo_variable, muestreo=muestreo, construir_tabla=construir_tabla, completar_tabla=completar_tabla,
                acumuladas=acumuladas, leer_barras=leer_barras, construir_barras=construir_barras, angulos_circ=angulos_circ,
                leer_circular=leer_circular, leer_histograma=leer_histograma, leer_lineas=leer_lineas, elegir_grafico=elegir_grafico)


def tabl():
    COD = "7B-EST-TABL"
    s = lambda k: f"{COD}-{k:02d}"  # noqa: E731
    K, F = nuevo(COD, "Tablas de frecuencia y gráficos", "Tablas y gráficos (OA 15)",
                 "Población y muestra, variables, muestreo, tablas de frecuencias y gráficos de barras, circular, histograma y líneas", "OA 15")
    G = gens_tabl(F)
    v = set()

    # 1. Población, muestra y variables
    L = serie(G["tipo_variable"], "BBBBMMMMMA", 11, v)
    L += [("B", "Para conocer la fruta favorita de los ${1.200}$ estudiantes de un liceo se encuesta a ${80}$ de ellos. Identifica la población y la muestra.",
           "Población: " + R("los ${1.200}$ estudiantes") + "; muestra: " + R("los $80$ encuestados") + "."),
          ("M", "Un canal de televisión quiere saber qué programa prefieren los chilenos y pregunta solo a quienes llaman al programa. ¿La muestra es representativa? Explica.",
           R("No") + ": solo responden quienes ven el canal y se animan a llamar; la muestra está sesgada."),
          ("M", "¿Por qué muchas veces se estudia una muestra y no la población completa?",
           "Porque es más " + R("rápido y barato") + ", y a veces la población es muy grande o el estudio destruye lo observado."),
          ("A", "Para estimar el tiempo que los estudiantes dedican a estudiar, se encuesta a los $30$ estudiantes de la biblioteca a la hora de almuerzo. Explica por qué la muestra no es adecuada y propone una mejor.",
           "Quienes están en la biblioteca probablemente estudian más: " + R("sesgo") + ". Mejor elegir estudiantes " + R("al azar") + " de todos los cursos."),
          ("A", "Da un ejemplo de variable cuantitativa discreta y uno de continua sobre tu curso, y explica cuál es la diferencia.",
           "Discreta: " + R("número de hermanos") + " (se cuenta); continua: " + R("estatura") + " (se mide y admite decimales).")]
    sec(K, "Población, muestra y variables", s(1), "practica", "Identifica la población, la muestra o el tipo de variable, según corresponda.", L, hab="Representar")

    # 2. Muestreo
    L = serie(G["muestreo"], "BBBBMMMMMAAA", 12, v)
    L += [("M", "En una muestra de $50$ hogares de una comuna, $18$ tienen bicicleta. ¿Se puede asegurar que exactamente el $36\\%$ de los hogares de la comuna tiene bicicleta?",
           R("No") + ": es una estimación; otra muestra podría dar un porcentaje algo distinto."),
          ("A", "Dos muestras de la misma población, de $20$ y de $200$ personas, dan $40\\%$ y $47\\%$ para una característica. ¿Cuál estimación es más confiable? Explica.",
           "La de " + R("$200$ personas") + ": las muestras más grandes y al azar suelen estimar mejor.")]
    sec(K, "Muestreo y estimación de porcentajes", s(2), "problema_rutinario",
        "Calcula el porcentaje en la muestra y úsalo para estimar en la población.", L, hab="Modelar")

    # 3. Tablas
    L = serie(G["construir_tabla"], "BBBMMA", 13, v) + serie(G["completar_tabla"], "BBBMMMMAA", 14, v)
    sec(K, "Tabla de frecuencias absolutas y relativas", s(3), "practica",
        "Cuenta cuántas veces aparece cada valor y escribe las frecuencias en la tabla.", L, hab="Representar")

    # 4. Acumuladas
    L = serie(G["acumuladas"], "BBBBMMMMMAAA", 15, v)
    sec(K, "Frecuencias acumuladas y porcentuales", s(4), "practica",
        "Usa la frecuencia acumulada para responder cuántos datos hay hasta un valor.", L)

    # 5. Barras
    L = serie(G["leer_barras"], "BBBMMMMAA", 16, v) + serie(G["construir_barras"], "BMA", 17, v)
    sec(K, "Gráfico de barras", s(5), "representacion", "Lee la altura de cada barra en el eje vertical.", L, hab="Representar")

    # 6. Circular
    L = serie(G["angulos_circ"], "BBBMMA", 18, v) + serie(G["leer_circular"], "BBMMMAA", 19, v)
    sec(K, "Gráfico circular", s(6), "representacion",
        "El ángulo de cada sector es la frecuencia relativa multiplicada por $360^\\circ$.", L, hab="Representar")

    # 7. Histograma
    L = serie(G["leer_histograma"], "BBBBMMMMMAA", 20, v)
    sec(K, "Histograma y polígono de frecuencias", s(7), "representacion",
        "Lee en el eje horizontal los intervalos y en el vertical la frecuencia de cada uno.", L, hab="Representar")

    # 8. Líneas
    L = serie(G["leer_lineas"], "BBBMMMMAA", 21, v)
    sec(K, "Gráfico de líneas", s(8), "representacion", "Lee cada punto del gráfico y compara meses consecutivos.", L, hab="Representar")

    # 9. Elegir e interpretar
    L = serie(G["elegir_grafico"], "BBBBMMM", 22, v)
    L += [("A", "Un gráfico de barras muestra las ventas de dos tiendas, pero el eje vertical parte en $90$ y no en $0$. Una tienda vendió $95$ y la otra $100$. ¿Por qué el gráfico puede engañar?",
           "La barra de $100$ se ve " + R("el doble de alta") + " que la de $95$, aunque la diferencia es de solo un $5\\%$."),
          ("A", "En un gráfico circular los porcentajes son $35\\%$, $30\\%$, $25\\%$ y $15\\%$. ¿Qué error tiene?", "Suman $105\\%$: " + R("deben sumar $100\\%$") + "."),
          ("A", "¿Se puede construir un gráfico de líneas con el color favorito de un curso? Explica.",
           R("No es adecuado") + ": el gráfico de líneas une valores ordenados (en general en el tiempo) y los colores no tienen orden."),
          ("M", "¿Qué ventaja tiene una tabla de frecuencias sobre la lista de datos sin ordenar?",
           "Resume los datos: se ve " + R("cuántas veces aparece cada valor") + " sin contar uno por uno.")]
    sec(K, "Elegir e interpretar gráficos", s(9), "problema_rutinario",
        "Elige el gráfico según el tipo de variable y lo que se quiere mostrar, y justifica.", L, hab="Argumentar")

    # Teoría
    K.bloque(s(1), "Población, muestra y tipos de variables",
             "La \\textbf{estadística} recolecta, organiza, analiza e interpreta datos. La \\textbf{población} es el conjunto completo que se quiere estudiar y la \\textbf{muestra} es una parte de ella que se observa. Una \\textbf{variable} es la característica que se estudia: es \\textbf{cualitativa} si describe una cualidad (nominal, sin orden; ordinal, con orden) y \\textbf{cuantitativa} si toma valores numéricos (discreta, si se cuenta; continua, si se mide).",
             definicion="\\text{Muestra}\\subseteq\\text{Población}",
             ejemplos=[("Se encuesta a $80$ de los ${1.200}$ estudiantes de un liceo.", "Población: los ${1.200}$; muestra: \\ro{los $80$}."),
                       ("Variable: talla de polera (S, M, L).", "\\ro{Cualitativa ordinal}."),
                       ("Variable: número de hermanos.", "\\ro{Cuantitativa discreta}.")],
             importante=["Una muestra debe elegirse \\textbf{al azar} para que represente a la población; si solo se pregunta a un grupo particular, queda sesgada."],
             n_ej=6, cols=1)
    K.bloque(s(2), "Muestreo y estimación de porcentajes",
             "Con una muestra al azar se puede \\textbf{estimar} el porcentaje de una característica en la población: se calcula el porcentaje en la muestra y se supone que en la población es parecido. Es una estimación: otra muestra podría dar un valor algo distinto, y las muestras más grandes suelen estimar mejor.",
             definicion="\\%\\text{ estimado}=\\dfrac{\\text{casos en la muestra}}{\\text{tamaño de la muestra}}\\cdot100",
             ejemplos=[("En $40$ estudiantes al azar, $14$ usan micro. El colegio tiene $600$.", "$\\dfrac{14}{40}=35\\%$; se estiman $0{,}35\\cdot600=\\ro{210}$."),
                       ("Muestras de $20$ y $200$ dan $40\\%$ y $47\\%$.", "Es más confiable la de \\ro{$200$}.")],
             n_ej=4, cols=1)
    K.bloque(s(3), "Tabla de frecuencias absolutas y relativas",
             "La \\textbf{frecuencia absoluta} $f_i$ es la cantidad de veces que aparece un valor. La \\textbf{frecuencia relativa} $fr_i$ es la parte del total que representa: se divide por el total de datos $n$. Las frecuencias absolutas suman $n$ y las relativas suman $1$.",
             definicion="fr_i=\\dfrac{f_i}{n}\\qquad \\sum f_i=n\\qquad \\sum fr_i=1",
             ejemplos=[("Hermanos de $20$ estudiantes: $0$ (4), $1$ (7), $2$ (6), $3$ (3).", "$fr_1=\\dfrac{7}{20}=\\ro{0{,}35}$."),
                       ("Si $f_i=9$ y $n=36$.", "$fr_i=\\ro{0{,}25}$.")],
             ilustracion=F.fila([puntos([0, 1, 2, 3], [4, 7, 6, 3], titulo="Hermanos")]),
             n_ej=6, cols=1)
    K.bloque(s(4), "Frecuencias acumuladas y porcentuales",
             "La \\textbf{frecuencia absoluta acumulada} $F_i$ suma las frecuencias hasta ese valor: responde «¿cuántos hay hasta aquí?». La \\textbf{frecuencia relativa porcentual} es $fr_i\\cdot100$, y la acumulada porcentual suma esos porcentajes.",
             definicion="F_i=f_1+f_2+\\cdots+f_i\\qquad fr_i\\%=fr_i\\cdot100",
             ejemplos=[("Con $f=4,\\ 7,\\ 6,\\ 3$.", "$F=4,\\ 11,\\ 17,\\ \\ro{20}$: la última es el total."),
                       ("¿Cuántos tienen a lo más $1$ hermano?", "$F_2=\\ro{11}$."),
                       ("¿Qué porcentaje tiene más de $1$?", "$\\dfrac{9}{20}=\\ro{45\\%}$.")],
             observacion=["«A lo más $k$» incluye a $k$; «más de $k$» no lo incluye: se calcula como total menos $F$ hasta $k$."],
             n_ej=6, cols=1)
    K.bloque(s(5), "Gráfico de barras",
             "El \\textbf{gráfico de barras} representa cada categoría o valor con una barra cuya altura es su frecuencia. Las barras tienen el mismo ancho y van separadas. Sirve para comparar frecuencias de variables cualitativas o cuantitativas discretas.",
             definicion="\\text{altura de la barra}=f_i",
             ejemplos=[("Barras: Fútbol $12$, Tenis $5$, Vóleibol $8$.", "Más frecuente: \\ro{Fútbol}; total \\ro{$25$}."),
                       ("¿Cuántos más prefieren fútbol que tenis?", "$12-5=\\ro{7}$.")],
             ilustracion=F.fila([barras(["Fútbol", "Tenis", "Vóleibol"], [12, 5, 8], "Estudiantes", etiquetas=True)]),
             importante=["El eje vertical de un gráfico de barras debe partir en $0$; si no, las diferencias se ven exageradas."],
             n_ej=6, cols=1)
    K.bloque(s(6), "Gráfico circular",
             "El \\textbf{gráfico circular} muestra cómo se reparte un total: cada sector es proporcional a la frecuencia relativa. El ángulo del sector es la frecuencia relativa por $360^\\circ$ y los porcentajes suman $100\\%$.",
             definicion="\\text{ángulo}=\\dfrac{f_i}{n}\\cdot360^\\circ",
             ejemplos=[("$9$ de $36$ personas prefieren el gato.", "$\\dfrac{9}{36}\\cdot360^\\circ=\\ro{90^\\circ}$."),
                       ("Un sector de $25\\%$ en una encuesta a $400$.", "$\\ro{100}$ personas.")],
             ilustracion=F.fila([circular(["Perro", "Gato", "Pez", "Ninguna"], [15, 9, 3, 9])]),
             n_ej=6, cols=1)
    K.bloque(s(7), "Histograma y polígono de frecuencias",
             "Cuando la variable es continua, los datos se agrupan en \\textbf{intervalos} de igual amplitud. El \\textbf{histograma} dibuja un rectángulo por intervalo, sin espacios entre ellos. El \\textbf{polígono de frecuencias} une los puntos medios superiores de los rectángulos (marca de clase, frecuencia).",
             definicion="\\text{marca de clase}=\\dfrac{\\text{límite inferior}+\\text{límite superior}}{2}",
             ejemplos=[("Intervalo $[150,155)$.", "Marca de clase $\\ro{152{,}5}$."),
                       ("Frecuencias $3,\\ 8,\\ 12,\\ 5$.", "Total $\\ro{28}$ personas.")],
             ilustracion=F.fila([histograma([145, 150, 155, 160, 165], [3, 8, 12, 5], "Estatura (cm)", "Personas", poligono=True)]),
             observacion=["En $[150,155)$ el corchete incluye el $150$ y el paréntesis deja fuera el $155$, que pertenece al intervalo siguiente."],
             n_ej=6, cols=1)
    K.bloque(s(8), "Gráfico de líneas",
             "El \\textbf{gráfico de líneas} une con segmentos los valores de una variable a lo largo del tiempo. Permite ver si aumenta, disminuye o se mantiene, y comparar períodos.",
             definicion="\\text{variación}=\\text{valor final}-\\text{valor inicial}",
             ejemplos=[("Temperatura: $12^\\circ$ en marzo y $9^\\circ$ en abril.", "Bajó $\\ro{3^\\circ}$."),
                       ("Ventas: $40$, $55$, $70$.", "Aumentan $\\ro{15}$ por mes.")],
             ilustracion=F.fila([lineas(["Ene", "Feb", "Mar", "Abr"], [18, 17, 12, 9], "Temperatura ($^\\circ$C)")]),
             n_ej=6, cols=1)
    K.bloque(s(9), "Elegir e interpretar gráficos",
             "Cada gráfico sirve para algo: \\textbf{barras} para comparar categorías, \\textbf{circular} para partes de un todo, \\textbf{histograma} para variables continuas agrupadas y \\textbf{líneas} para la variación en el tiempo. Al leer un gráfico, revisa el título, los ejes, la escala y si el eje parte en $0$.",
             recuadro={"titulo": "Recordemos", "contenido": "\\text{barras: comparar}\\quad\\text{circular: partes de un todo}\\\\\\text{histograma: intervalos}\\quad\\text{líneas: tiempo}"},
             ejemplos=[("Presupuesto familiar en porcentajes.", "Gráfico \\ro{circular}."),
                       ("Temperatura durante una semana.", "Gráfico \\ro{de líneas}.")],
             importante=["Un eje vertical que no parte en $0$ exagera las diferencias: es una de las formas más comunes de manipular un gráfico."],
             n_ej=6, cols=1)

    # Ítems
    K.sm(s(1), "B", "¿Cuál de estas variables es cuantitativa continua?", "La estatura de un estudiante",
         [("El número de hermanos", "confunde discreta con continua"), ("El color de ojos", "confunde cualitativa con cuantitativa"),
          ("La talla de polera (S, M, L)", "confunde ordinal con cuantitativa")], hab="Representar")
    K.vf(s(1), "B", "La muestra es una parte de la población.", True, "La población es el conjunto completo y la muestra, una parte de ella.")
    K.vf(s(1), "M", "El nivel de satisfacción (malo, regular, bueno) es una variable cuantitativa.", False, "Es cualitativa ordinal: tiene orden, pero no es un número.")
    K.sm(s(2), "M", "En una muestra de $40$ estudiantes, $14$ llegan en micro. Si el colegio tiene $600$ estudiantes, ¿cuántos se estima que llegan en micro?", "$210$",
         [("$14$", "no extrapola a la población"), ("$35$", "da el porcentaje como cantidad"), ("$560$", "resta en vez de multiplicar")], hab="Modelar")
    K.vf(s(2), "M", "Una muestra elegida al azar asegura obtener exactamente el porcentaje de la población.", False, "Da una estimación; distintas muestras dan valores algo distintos.")
    K.sm(s(3), "B", "En $25$ datos, el valor $3$ aparece $5$ veces. Su frecuencia relativa es:", "$0{,}2$",
         [("$5$", "da la frecuencia absoluta"), ("$0{,}5$", "divide por $10$"), ("$20$", "da el porcentaje sin el símbolo")], hab="Resolver problemas")
    K.vf(s(3), "B", "La suma de las frecuencias relativas de una tabla es $1$.", True, "Cada $fr_i=\\dfrac{f_i}{n}$ y $\\sum f_i=n$.")
    K.sm(s(4), "M", "Con frecuencias $4$, $7$, $6$ y $3$ para $0$, $1$, $2$ y $3$ hermanos, ¿cuántos estudiantes tienen a lo más $2$ hermanos?", "$17$",
         [("$6$", "da solo la frecuencia de $2$"), ("$9$", "cuenta los que tienen $2$ o más"), ("$13$", "suma desde $1$ hasta $2$")], hab="Resolver problemas")
    K.sm(s(4), "A", "Con frecuencias $4$, $7$, $6$ y $3$ para $0$, $1$, $2$ y $3$ hermanos, ¿qué porcentaje tiene más de $1$ hermano?", "$45\\%$",
         [("$55\\%$", "calcula «a lo más $1$»"), ("$30\\%$", "considera solo el valor $2$"), ("$9\\%$", "no divide por el total")], hab="Resolver problemas")
    K.sm(s(5), "B", "En un gráfico de barras, la altura de cada barra representa:", "la frecuencia de la categoría",
         [("el ancho del intervalo", "confunde con histograma"), ("el porcentaje del ángulo", "confunde con el circular"), ("el orden de la categoría", "no lee el eje vertical")], hab="Representar")
    K.vf(s(5), "M", "En un gráfico de barras el eje vertical debe partir en $0$ para no exagerar las diferencias.", True, "Si parte más arriba, las barras se ven proporcionalmente distintas a lo que son.")
    K.sm(s(6), "M", "En una encuesta a $36$ personas, $9$ prefieren el gato. El ángulo de ese sector en un gráfico circular mide:", "$90^\\circ$",
         [("$9^\\circ$", "usa la frecuencia como ángulo"), ("$25^\\circ$", "usa el porcentaje como ángulo"), ("$40^\\circ$", "divide $360$ por $9$")], hab="Resolver problemas")
    K.sm(s(6), "A", "En un gráfico circular, un sector de $72^\\circ$ representa a $30$ personas. ¿Cuántas personas fueron encuestadas?", "$150$",
         [("$72$", "confunde ángulo con personas"), ("$108$", "suma $30$ al ángulo"), ("$360$", "da el ángulo total")], hab="Resolver problemas")
    K.vf(s(6), "B", "En un gráfico circular los porcentajes de los sectores suman $100\\%$.", True, "Los sectores forman el círculo completo.")
    K.sm(s(7), "M", "La marca de clase del intervalo $[40,50)$ es:", "$45$",
         [("$10$", "da la amplitud"), ("$40$", "da el límite inferior"), ("$90$", "suma los límites sin dividir")], hab="Resolver problemas")
    K.vf(s(7), "M", "En un histograma los rectángulos van separados, como en el gráfico de barras.", False, "Van juntos, porque los intervalos son consecutivos.")
    K.sm(s(8), "B", "¿Qué gráfico es el más adecuado para mostrar la temperatura de una ciudad durante una semana?", "De líneas",
         [("Circular", "lo usa para partes de un todo"), ("Histograma", "lo usa para intervalos"), ("De barras dobles", "compara dos grupos")], hab="Representar")
    K.sm(s(9), "A", "Las ventas de dos tiendas son $95$ y $100$, y en un gráfico de barras la segunda barra se ve el doble de alta que la primera. Esto ocurre porque:", "el eje vertical no parte en $0$",
         [("la segunda tienda vendió el doble", "cree lo que ve sin leer la escala"), ("las barras tienen distinto ancho", "busca otra causa"), ("se usó un gráfico circular", "confunde los gráficos")], hab="Argumentar")
    K.vf(s(9), "A", "Un gráfico de líneas es adecuado para el color favorito de un curso.", False, "Los colores no tienen orden; corresponde un gráfico de barras o circular.")
    K.tp(s(9), "B", "Relaciona cada gráfico con su uso principal.",
         [("de barras", "comparar categorías"), ("circular", "partes de un todo"), ("histograma", "variable continua en intervalos"), ("de líneas", "variación en el tiempo")], ["ordenar de mayor a menor"])
    K.tp(s(1), "M", "Relaciona cada variable con su tipo.",
         [("color de ojos", "cualitativa nominal"), ("talla de polera", "cualitativa ordinal"), ("número de hermanos", "cuantitativa discreta"), ("estatura", "cuantitativa continua")], [])

    ficha = {"numero": 1, "titulo": "Tablas de frecuencia y gráficos",
             "oa": {"numero": "15", "texto": "Representar datos obtenidos en una muestra mediante tablas de frecuencias absolutas y relativas, utilizando gráficos apropiados, de manera manual y/o con software educativo."},
             "objetivo": "Organizar datos de una muestra en tablas de frecuencias y representarlos con el gráfico adecuado a la variable y a la pregunta.",
             "indicadores": ["Distinguen población y muestra, y clasifican variables.", "Estiman porcentajes de una población con una muestra.",
                             "Construyen tablas de frecuencias absolutas, relativas y acumuladas.", "Leen y construyen gráficos de barras y circulares.",
                             "Leen histogramas, polígonos de frecuencias y gráficos de líneas.", "Eligen el gráfico adecuado y detectan errores."],
             "definicion": "Una tabla de frecuencias registra cuántas veces aparece cada valor ($f_i$) y qué parte del total representa ($fr_i=\\dfrac{f_i}{n}$).",
             "ejemplo": "Si en $20$ estudiantes $7$ tienen un hermano, $f=7$ y $fr=\\dfrac{7}{20}=0{,}35=35\\%$.", "figuras": []}
    K.escribir(ficha)
    F.escribir()
    registrar_catalogo(COD, {"oa_oficial": ficha["oa"]["texto"]})


def amp_tabl():
    F = reg("7B-EST-TABL")
    G = gens_tabl(F)
    return [
        S("01", "Clasificar variables", "practica", "Clasifica la variable según el tipo de valores que toma.", G["tipo_variable"]),
        S("02", "Estimar con una muestra", "problema_rutinario", "Usa el porcentaje de la muestra para estimar en la población.", G["muestreo"]),
        S("03", "Construir tablas de frecuencias", "representacion", "Ordena los datos y cuenta la frecuencia de cada valor.", G["construir_tabla"]),
        S("03", "Completar tablas", "numero_que_falta", "Usa que las frecuencias suman el total.", G["completar_tabla"]),
        S("04", "Responder con frecuencias acumuladas", "practica", "Suma las frecuencias hasta el valor pedido.", G["acumuladas"]),
        S("05", "Leer gráficos de barras", "representacion", "Lee cada barra en el eje vertical antes de calcular.", G["leer_barras"]),
        S("05", "Construir gráficos de barras", "representacion", "Dibuja una barra por categoría con altura igual a su frecuencia.", G["construir_barras"]),
        S("06", "Ángulos del gráfico circular", "practica", "Multiplica la frecuencia relativa por $360^\\circ$.", G["angulos_circ"]),
        S("06", "Leer gráficos circulares", "representacion", "Calcula el porcentaje del total que indica cada sector.", G["leer_circular"]),
        S("07", "Leer histogramas", "representacion", "Lee la frecuencia de cada intervalo en el eje vertical.", G["leer_histograma"]),
        S("08", "Leer gráficos de líneas", "representacion", "Compara los valores de meses consecutivos.", G["leer_lineas"]),
        S("09", "Elegir el gráfico", "problema_rutinario", "Decide qué gráfico muestra mejor la información y justifica.", G["elegir_grafico"], difs="BM"),
    ]


# ====================================================================================== 7B-EST-MTC
def gens_mtc(F):
    fig = lambda t: figm(F, t)  # noqa: E731

    def lista_datos(d, r, n=None):
        if d == "B":
            n = n or r.randint(5, 7)
            return [r.randint(1, 20) for _ in range(n)]
        if d == "M":
            n = n or r.randint(6, 9)
            return [r.randint(10, 60) for _ in range(n)]
        n = n or r.randint(7, 10)
        return [Q(r.randint(20, 70), 10) for _ in range(n)]

    def calc_media(d, r):
        xs = lista_datos(d, r)
        m = media(xs)
        if d != "A" and m.denominator not in (1, 2, 4, 5, 10):
            return None
        ctx = {"B": "goles anotados por un equipo en sus partidos", "M": "minutos que tardan unos estudiantes en llegar al colegio",
               "A": "notas de un estudiante en Matemática"}[d]
        if d == "A" and not all(1 <= x <= 7 for x in xs):
            return None
        return (f"Calcula la media aritmética de los datos, que corresponden a {ctx}: {datos_txt(xs)}.",
                f"$\\bar x=\\dfrac{{{N(sum(xs))}}}{{{len(xs)}}}" + ("=" if m.denominator in (1, 2, 4, 5, 10, 20) else "\\approx") + f"{R(N(m, 2))}$")

    def calc_mediana(d, r):
        n = {"B": r.choice([5, 7, 9]), "M": r.choice([6, 8, 10]), "A": r.choice([8, 10, 12])}[d]
        xs = lista_datos("B" if d == "B" else "M", r, n) if d != "A" else [Q(r.randint(30, 70), 10) for _ in range(n)]
        s = sorted(xs)
        me = mediana(xs)
        if n % 2:
            exp = f"el dato central (posición ${(n + 1) // 2}$)"
        else:
            exp = f"el promedio de ${N(s[n // 2 - 1])}$ y ${N(s[n // 2])}$"
        return (f"Calcula la mediana de los datos {datos_txt(xs)}.",
                f"Ordenados: {datos_txt(s)}; la mediana es {exp}: $Me={R(N(me))}$")

    def calc_moda(d, r):
        if d == "A":
            nombre, cats = r.choice(list(CATEG.items()))
            fs = [r.randint(2, 9) for _ in cats]
            mo, f = modas([c for c, k in zip(cats, fs) for _ in range(k)])
            t = tabla(["Respuesta", "$f_i$"], [[c, k] for c, k in zip(cats, fs)])
            return (f"La tabla muestra {nombre} de un grupo. ¿Cuál es la moda? ¿Se puede calcular la media de esta variable? Explica.\\\\{t}",
                    f"$Mo=$ {', '.join(R(x) for x in mo)}. " + R("No se puede calcular la media") + ": la variable es cualitativa.")
        n = r.randint(7, 11)
        xs = [r.randint(1, 8) for _ in range(n)]
        if d == "B":
            mo, f = modas(xs)
            if len(mo) != 1:
                return None
            return f"Encuentra la moda de los datos {datos_txt(xs)}.", f"$Mo={R(mo[0])}$ (aparece ${f}$ veces)"
        mo, f = modas(xs)
        if f == 1:
            return f"Encuentra la moda de los datos {datos_txt(xs)}.", R("No hay moda") + ": todos aparecen una vez."
        if len(mo) == 1:
            return None
        return (f"Encuentra la moda de los datos {datos_txt(xs)}.",
                f"{R('Bimodal' if len(mo) == 2 else 'Multimodal')}: $Mo=" + "$ y $".join(R(x) for x in mo) + f"$ (aparecen ${f}$ veces)")

    def calc_rango(d, r):
        if d == "B":
            xs = [r.randint(5, 40) for _ in range(r.randint(6, 8))]
            return f"Calcula el rango de los datos {datos_txt(xs)}.", f"$R={max(xs)}-{min(xs)}={R(max(xs) - min(xs))}$"
        if d == "M":
            xs = [r.randint(-8, 22) for _ in range(7)]
            ciudad = r.choice(COMUNAS + ["Punta Arenas", "Calama"])
            return (f"Las temperaturas mínimas de una semana en {ciudad} fueron, en $^\\circ$C, {datos_txt(xs)}. Calcula el rango.",
                    f"$R={max(xs)}-({min(xs)})={R(max(xs) - min(xs))}^\\circ\\text{{C}}$" if min(xs) < 0 else f"$R={max(xs)}-{min(xs)}={R(max(xs) - min(xs))}^\\circ\\text{{C}}$")
        a = [r.randint(40, 70) for _ in range(6)]
        b = [r.randint(50, 60) for _ in range(6)]
        if max(a) - min(a) <= max(b) - min(b):
            return None
        return (f"Los puntajes de dos estudiantes en seis pruebas fueron: Ana {datos_txt(a)} y Benja {datos_txt(b)}. Calcula el rango de cada uno. ¿Quién es más regular?",
                f"Ana: ${R(max(a) - min(a))}$; Benja: ${R(max(b) - min(b))}$. Es más regular " + R("Benja") + " (menor rango).")

    def tabla_medidas(d, r):
        var, (lo, hi) = r.choice(list(NUMER.items()))
        xs = list(range(lo, hi + 1))
        n = r.choice([20, 25, 30, 40])
        fs = frecs_total(r, len(xs), n)
        t = tabla_frec(xs, fs, "x_i")
        m = media(xs, fs)
        mo, _ = modas([x for x, f in zip(xs, fs) for _ in range(f)])
        me = mediana([x for x, f in zip(xs, fs) for _ in range(f)])
        if d == "B":
            return (f"La tabla muestra {var} de ${n}$ estudiantes. Encuentra la moda.\\\\{t}",
                    "$Mo=" + "$ y $".join(R(x) for x in mo) + "$ (mayor frecuencia)")
        if d == "M":
            num_ = "+".join(f"{x}\\cdot{f}" for x, f in zip(xs, fs))
            return (f"La tabla muestra {var} de ${n}$ estudiantes. Calcula la media.\\\\{t}",
                    f"$\\bar x=\\dfrac{{{num_}}}{{{n}}}=\\dfrac{{{N(sum(x * f for x, f in zip(xs, fs)))}}}{{{n}}}" + ("=" if (m * 100).denominator == 1 else "\\approx") + f"{R(N(m))}$")
        return (f"La tabla muestra {var} de ${n}$ estudiantes. Calcula la mediana usando la frecuencia acumulada.\\\\{t}",
                f"Posiciones centrales ${n // 2}$ y ${n // 2 + 1}$: $Me={R(N(me))}$")

    def atipico(d, r):
        xs = [r.randint(10, 20) for _ in range(r.randint(5, 7))]
        out = r.choice([60, 75, 90, 120])
        m1, m2 = media(xs), media(xs + [out])
        if d == "B":
            return (f"A los datos {datos_txt(xs)} se agrega el dato ${out}$. ¿Cuánto cambia la media?",
                    f"De ${N(m1, 2)}$ a ${N(m2, 2)}$: aumenta en $\\approx{R(N(m2 - m1, 2))}$")
        me1, me2 = mediana(xs), mediana(xs + [out])
        if d == "M":
            return (f"A los datos {datos_txt(xs)} se agrega el dato ${out}$. Calcula la media y la mediana antes y después. ¿Cuál cambia más?",
                    f"Media: ${N(m1)}\\to{N(m2)}$; mediana: ${N(me1)}\\to{N(me2)}$. Cambia más la " + R("media") + ".")
        sal = [r.choice([400, 450, 500, 550, 600]) * 1000 for _ in range(5)] + [r.choice([3, 4, 5]) * 1000000]
        mm, mme = media(sal), mediana(sal)
        return (f"Los sueldos mensuales de seis trabajadores de una pyme son, en pesos, {', '.join('$\\$' + N(x) + '$' for x in sal)}. "
                f"¿Qué medida representa mejor el sueldo típico: la media o la mediana? Calcula ambas.",
                f"Media $\\$" + N(round(mm)) + "$; mediana $\\$" + N(mme) + "$. Representa mejor la " + R("mediana") + ": el sueldo del dueño es atípico.")

    def media_falta(d, r):
        if d == "B":
            n = r.choice([3, 4])
            xs = [Q(r.randint(30, 65), 10) for _ in range(n)]
            obj = Q(r.choice([45, 50, 55]), 10)
            x = obj * (n + 1) - sum(xs)
            if not (1 <= x <= 7) or x.denominator not in (1, 10):
                return None
            return (f"Un estudiante tiene las notas {datos_txt(xs)}. ¿Qué nota necesita en la próxima prueba para terminar con promedio ${N(obj)}$?",
                    f"$x={N(obj)}\\cdot{n + 1}-{N(sum(xs))}={R(N(x))}$")
        if d == "M":
            n = r.randint(5, 8)
            m = r.randint(12, 30)
            k = r.randint(5, 20)
            return (f"El promedio de ${n}$ números es ${m}$. Si se agrega el número ${k + m}$, ¿cuál es el nuevo promedio?",
                    f"Suma ${n * m}+{k + m}={n * m + k + m}$; promedio $\\dfrac{{{n * m + k + m}}}{{{n + 1}}}" + ("=" if (n * m + k + m) % (n + 1) == 0 else "\\approx") + f"{R(N(Q(n * m + k + m, n + 1), 2))}$")
        a, b = r.randint(20, 35), r.randint(20, 35)
        ma, mb = Q(r.randint(48, 62), 10), Q(r.randint(48, 62), 10)
        mt = (a * ma + b * mb) / (a + b)
        return (f"El 7° A tiene ${a}$ estudiantes con promedio ${N(ma)}$ y el 7° B ${b}$ estudiantes con promedio ${N(mb)}$. ¿Cuál es el promedio de los dos cursos juntos?",
                f"$\\dfrac{{{a}\\cdot{N(ma)}+{b}\\cdot{N(mb)}}}{{{a + b}}}\\approx{R(N(mt, 2))}$ (no es el promedio de los promedios)")

    def comparar(d, r):
        a = [r.randint(40, 70) for _ in range(7)]
        b = [r.randint(40, 70) for _ in range(7)]
        ma, mb = media(a), media(b)
        if ma == mb:
            return None
        if d == "B":
            return (f"Dos equipos de básquetbol anotaron estos puntos en siete partidos: Equipo A {datos_txt(a)}; Equipo B {datos_txt(b)}. ¿Qué equipo tiene mayor promedio?",
                    f"A: ${N(ma, 2)}$; B: ${N(mb, 2)}$. Mayor promedio: " + R("A" if ma > mb else "B") + ".")
        mea, meb = mediana(a), mediana(b)
        if d == "M":
            return (f"Compara con la media y la mediana los puntajes de dos cursos en un test: 7° A {datos_txt(a)}; 7° B {datos_txt(b)}.",
                    f"7° A: $\\bar x\\approx{R(N(ma, 1))}$, $Me={R(N(mea))}$. 7° B: $\\bar x\\approx{R(N(mb, 1))}$, $Me={R(N(meb))}$.")
        return None

    def diagrama_puntos(d, r):
        xs = list(range(r.randint(0, 3), r.randint(0, 3) + 5))
        fs = [r.randint(1, 6) for _ in xs]
        g = puntos(xs, fs, titulo="Número de mascotas")
        datos = [x for x, f in zip(xs, fs) for _ in range(f)]
        m, me = media(datos), mediana(datos)
        mo, _ = modas(datos)
        if len(mo) > 1:
            return None
        if d == "B":
            return (f"El diagrama de puntos muestra el número de mascotas de un grupo de familias. Encuentra la moda y el rango.\\\\{fig(g)}",
                    f"$Mo={R(mo[0])}$; $R={max(xs)}-{min(xs)}={R(max(xs) - min(xs))}$")
        if d == "M":
            return (f"El diagrama de puntos muestra el número de mascotas de un grupo de familias. Calcula la mediana.\\\\{fig(g)}",
                    f"$n={len(datos)}$: $Me={R(N(me))}$")
        return (f"El diagrama de puntos muestra el número de mascotas de un grupo de familias. Calcula la media y compárala con la mediana.\\\\{fig(g)}",
                f"$\\bar x\\approx{R(N(m, 2))}$ y $Me={R(N(me))}$")

    return dict(calc_media=calc_media, calc_mediana=calc_mediana, calc_moda=calc_moda, calc_rango=calc_rango, tabla_medidas=tabla_medidas,
                atipico=atipico, media_falta=media_falta, comparar=comparar, diagrama_puntos=diagrama_puntos)


def mtc():
    COD = "7B-EST-MTC"
    s = lambda k: f"{COD}-{k:02d}"  # noqa: E731
    K, F = nuevo(COD, "Medidas de tendencia central y rango", "Tendencia central (OA 16)",
                 "Media, mediana, moda y rango de datos no agrupados; datos atípicos y comparación de poblaciones", "OA 16")
    G = gens_mtc(F)
    v = set()
    L = serie(G["calc_media"], "BBBBBMMMMMMAAA", 31, v)
    L += [("M", "La media de cinco números es $8$. ¿Cuánto suman los cinco?", "$5\\cdot8=" + R(40) + "$"),
          ("A", "Explica por qué la media de $2$, $4$ y $9$ no es uno de los datos. ¿Puede la media ser mayor que todos los datos?",
           "La media es un valor de equilibrio, no tiene por qué ser un dato; " + R("nunca supera al mayor") + " ni es menor que el menor.")]
    sec(K, "Media aritmética", s(1), "practica", "Suma todos los datos y divide por la cantidad de datos.", L)
    L = serie(G["calc_mediana"], "BBBBMMMMMAA", 32, v)
    L += [("A", "Un conjunto tiene $15$ datos ordenados. ¿En qué posición está la mediana? ¿Y si tuviera $16$?",
           "Con $15$: posición " + R("$8$") + "; con $16$: el promedio de las posiciones " + R("$8$ y $9$") + ".")]
    sec(K, "Mediana", s(2), "practica", "Ordena los datos de menor a mayor y busca el valor central.", L)
    L = serie(G["calc_moda"], "BBBBBMMMMAA", 33, v)
    sec(K, "Moda", s(3), "practica", "Busca el valor que más se repite; puede haber más de una moda o ninguna.", L)
    L = serie(G["calc_rango"], "BBBBMMMMAA", 34, v)
    sec(K, "Rango", s(4), "practica", "Resta el menor dato al mayor dato.", L)
    L = serie(G["tabla_medidas"], "BBBMMMMMAAA", 35, v) + serie(G["diagrama_puntos"], "BMA", 36, v)
    sec(K, "Medidas en tablas de frecuencia", s(5), "practica", "Usa las frecuencias: multiplica cada valor por su frecuencia para la media y usa la acumulada para la mediana.", L)
    L = serie(G["atipico"], "BBMMMMAAA", 37, v)
    L += [("M", "¿Qué medida usarías para el talle de zapatilla que más se vende en una tienda: media, mediana o moda?", "La " + R("moda") + ": interesa el valor más frecuente."),
          ("A", "En un curso, la media de las notas es $5{,}8$ y la mediana $6{,}2$. ¿Qué indica que la media sea menor que la mediana?",
           "Que hay " + R("algunas notas bajas") + " que bajan la media; la mitad del curso tiene $6{,}2$ o más.")]
    sec(K, "Datos atípicos y elección de la medida", s(6), "problema_rutinario", "Calcula las medidas y decide cuál representa mejor a los datos, justificando.", L, hab="Argumentar")
    L = serie(G["media_falta"], "BBBBMMMMAAA", 38, v) + serie(G["comparar"], "BBMM", 39, v)
    sec(K, "Comparar poblaciones y problemas", s(7), "problema_rutinario", "Plantea qué medida necesitas y calcúlala con los datos del problema.", L, hab="Modelar")

    K.bloque(s(1), "Media aritmética",
             "La \\textbf{media aritmética} o promedio es la suma de todos los datos dividida por la cantidad de datos. Es el valor que tendría cada dato si todos fueran iguales («repartir en partes iguales»).",
             definicion="\\bar x=\\dfrac{x_1+x_2+\\cdots+x_n}{n}",
             ejemplos=[("Datos $4$, $7$, $5$, $8$.", "$\\bar x=\\dfrac{24}{4}=\\ro{6}$."),
                       ("Notas $5{,}5$, $6{,}0$ y $4{,}8$.", "$\\bar x=\\dfrac{16{,}3}{3}\\approx\\ro{5{,}43}$.")],
             importante=["La media se ve muy afectada por los datos extremos (atípicos)."], n_ej=6, cols=1)
    K.bloque(s(2), "Mediana",
             "La \\textbf{mediana} es el valor central de los datos ordenados: deja la mitad de los datos a cada lado. Si la cantidad de datos es par, es el promedio de los dos centrales.",
             definicion="n\\text{ impar: } Me=x_{\\frac{n+1}{2}}\\qquad n\\text{ par: } Me=\\dfrac{x_{\\frac{n}{2}}+x_{\\frac{n}{2}+1}}{2}",
             ejemplos=[("$3$, $9$, $4$, $7$, $5$.", "Ordenados $3,4,5,7,9$: $Me=\\ro{5}$."),
                       ("$12$, $8$, $15$, $10$.", "Ordenados $8,10,12,15$: $Me=\\dfrac{10+12}{2}=\\ro{11}$.")],
             importante=["Antes de buscar la mediana hay que \\textbf{ordenar} los datos."], n_ej=6, cols=1)
    K.bloque(s(3), "Moda",
             "La \\textbf{moda} es el dato que más se repite. Un conjunto puede tener una moda, dos (bimodal), varias o ninguna (si todos se repiten igual). Es la única medida de tendencia central que sirve para variables cualitativas.",
             definicion="Mo=\\text{dato de mayor frecuencia}",
             ejemplos=[("$2$, $5$, $5$, $7$, $5$, $2$.", "$Mo=\\ro{5}$."),
                       ("$1$, $1$, $3$, $3$, $6$.", "Bimodal: $\\ro{1}$ y $\\ro{3}$.")],
             observacion=["Si todos los datos aparecen la misma cantidad de veces, no hay moda."], n_ej=6, cols=1)
    K.bloque(s(4), "Rango",
             "El \\textbf{rango} es la diferencia entre el dato mayor y el menor. No es una medida de tendencia central: indica cuán \\textbf{dispersos} están los datos. Un rango pequeño indica datos parecidos entre sí.",
             definicion="R=x_{\\text{máx}}-x_{\\text{mín}}",
             ejemplos=[("$12$, $5$, $20$, $9$.", "$R=20-5=\\ro{15}$."),
                       ("Temperaturas $-3^\\circ$ y $14^\\circ$.", "$R=14-(-3)=\\ro{17^\\circ}$.")],
             n_ej=6, cols=1)
    K.bloque(s(5), "Medidas en tablas de frecuencia",
             "Si los datos están en una tabla, la media se calcula multiplicando cada valor por su frecuencia; la moda es el valor de mayor frecuencia y la mediana se ubica con la frecuencia acumulada.",
             definicion="\\bar x=\\dfrac{\\sum x_i\\cdot f_i}{n}",
             ejemplos=[("$x$: $0,1,2,3$ con $f$: $4,7,6,3$.", "$\\bar x=\\dfrac{0+7+12+9}{20}=\\ro{1{,}4}$; $Mo=\\ro{1}$."),
                       ("Mediana con $n=20$.", "Posiciones $10$ y $11$; $F$: $4, 11$: $Me=\\ro{1}$.")],
             ilustracion=F.fila([puntos([0, 1, 2, 3], [4, 7, 6, 3], titulo="Hermanos")]), n_ej=6, cols=1)
    K.bloque(s(6), "Datos atípicos y elección de la medida",
             "Un \\textbf{dato atípico} es muy distinto de los demás. Cambia mucho la media y poco la mediana. Por eso, con datos atípicos (sueldos, precios de casas) se prefiere la mediana; para variables cualitativas o «lo más vendido», la moda.",
             recuadro={"titulo": "Recordemos", "contenido": "\\text{media: sensible a atípicos}\\\\\\text{mediana: resistente a atípicos}\\\\\\text{moda: única para cualitativas}"},
             ejemplos=[("$10$, $12$, $11$, $13$ y se agrega $60$.", "Media $11{,}5\\to\\ro{21{,}2}$; mediana $11{,}5\\to\\ro{12}$."),
                       ("Talla de zapatilla más vendida.", "La \\ro{moda}.")],
             importante=["El promedio de dos cursos de distinto tamaño no es el promedio de sus promedios: hay que ponderar por la cantidad de estudiantes."],
             n_ej=6, cols=1)
    K.bloque(s(7), "Comparar poblaciones y problemas",
             "Para comparar dos grupos se usan sus medidas de tendencia central (cuál es mayor) y su rango (cuál es más regular). Si se conoce la media y la cantidad de datos, se conoce la suma: así se resuelven problemas de «nota que falta».",
             definicion="\\text{suma}=\\bar x\\cdot n",
             ejemplos=[("Notas $5{,}0$, $4{,}5$ y $6{,}0$; ¿qué nota da promedio $5{,}5$?", "$5{,}5\\cdot4-15{,}5=\\ro{6{,}5}$."),
                       ("Media $12$ en $5$ datos.", "La suma es $\\ro{60}$.")],
             n_ej=6, cols=1)

    K.sm(s(1), "B", "La media de $4$, $7$, $5$ y $8$ es:", "$6$",
         [("$24$", "no divide por la cantidad de datos"), ("$6{,}5$", "calcula la mediana"), ("$4$", "calcula el rango")])
    K.sm(s(1), "M", "La media de cinco números es $8$. ¿Cuánto suman?", "$40$", [("$8$", "confunde la media con la suma"), ("$13$", "suma $5$ y $8$"), ("$1{,}6$", "divide en vez de multiplicar")])
    K.vf(s(1), "M", "La media de un conjunto siempre es uno de los datos.", False, "La media de $2$, $4$ y $9$ es $5$, que no es un dato.")
    K.sm(s(2), "B", "La mediana de $3$, $9$, $4$, $7$ y $5$ es:", "$5$",
         [("$4$", "no ordena los datos"), ("$5{,}6$", "calcula la media"), ("$6$", "da el rango")])
    K.sm(s(2), "M", "La mediana de $12$, $8$, $15$ y $10$ es:", "$11$",
         [("$11{,}25$", "calcula la media"), ("$10$", "toma solo uno de los centrales"), ("$23{,}5$", "suma los centrales sin ordenar ni dividir")])
    K.vf(s(2), "B", "Para calcular la mediana hay que ordenar los datos.", True, "La mediana es el valor central de los datos ordenados.")
    K.sm(s(3), "B", "La moda de $2$, $5$, $5$, $7$, $5$ y $2$ es:", "$5$", [("$2$", "elige el que aparece primero"), ("$3$", "cuenta las veces"), ("$4{,}33$", "calcula la media")])
    K.vf(s(3), "M", "La moda es la única medida de tendencia central que se puede usar con variables cualitativas.", True, "Con categorías no se puede sumar ni ordenar siempre.")
    K.sm(s(4), "M", "Las temperaturas mínimas de una semana fueron $-3^\\circ$, $2^\\circ$, $5^\\circ$, $8^\\circ$ y $14^\\circ$. El rango es:", "$17^\\circ$",
         [("$11^\\circ$", "resta $14-3$ sin considerar el signo"), ("$5{,}2^\\circ$", "calcula la media"), ("$14^\\circ$", "da el máximo")])
    K.sm(s(5), "M", "Valores $0$, $1$, $2$, $3$ con frecuencias $4$, $7$, $6$ y $3$. La media es:", "$1{,}4$",
         [("$1{,}5$", "promedia los valores sin frecuencias"), ("$5$", "promedia las frecuencias"), ("$28$", "no divide por $n$")])
    K.sm(s(5), "A", "Valores $0$, $1$, $2$, $3$ con frecuencias $4$, $7$, $6$ y $3$. La mediana es:", "$1$",
         [("$1{,}5$", "toma el centro de los valores"), ("$6{,}5$", "toma el centro de las frecuencias"), ("$2$", "usa la frecuencia mayor")])
    K.sm(s(6), "M", "A los datos $10$, $12$, $11$ y $13$ se agrega $60$. ¿Qué ocurre?", "La media cambia mucho más que la mediana",
         [("La mediana cambia más que la media", "invierte el efecto"), ("Ninguna cambia", "cree que un dato no influye"), ("La moda pasa a ser $60$", "confunde con la moda")], hab="Argumentar")
    K.vf(s(6), "A", "Para describir el sueldo típico de una empresa con un sueldo muy alto conviene usar la mediana.", True, "La mediana no se ve afectada por el dato atípico.")
    K.sm(s(7), "M", "Un estudiante tiene notas $5{,}0$, $4{,}5$ y $6{,}0$. ¿Qué nota necesita en la cuarta prueba para tener promedio $5{,}5$?", "$6{,}5$",
         [("$5{,}5$", "repite el promedio buscado"), ("$7{,}0$", "redondea a la nota máxima"), ("$5{,}2$", "promedia las notas que tiene")], hab="Modelar")
    K.sm(s(7), "A", "Un curso de $20$ estudiantes tiene promedio $5{,}0$ y otro de $30$ tiene promedio $6{,}0$. El promedio de todos es:", "$5{,}6$",
         [("$5{,}5$", "promedia los promedios"), ("$5{,}4$", "pondera al revés"), ("$11{,}0$", "suma los promedios")], hab="Modelar")
    K.vf(s(7), "M", "Si dos cursos tienen la misma media, entonces tienen los mismos datos.", False, "Distintos datos pueden tener la misma media.")
    K.tp(s(4), "B", "Relaciona cada medida con su definición.",
         [("media", "suma de los datos dividida por $n$"), ("mediana", "valor central de los datos ordenados"), ("moda", "dato que más se repite"), ("rango", "mayor menos menor")], ["dato de menor frecuencia"])
    K.tp(s(6), "M", "Relaciona cada situación con la medida más adecuada.",
         [("sueldos con uno muy alto", "mediana"), ("color de auto más vendido", "moda"), ("notas sin atípicos", "media")], ["rango"])
    ficha = {"numero": 2, "titulo": "Medidas de tendencia central y rango",
             "oa": {"numero": "16", "texto": "Mostrar que comprenden las medidas de tendencia central y el rango: determinando las medidas de tendencia central para realizar inferencias sobre la población; determinando la medida de tendencia central adecuada para responder un problema planteado; utilizándolos para comparar dos poblaciones; determinando el efecto de un dato que es muy diferente a los otros."},
             "objetivo": "Calcular e interpretar la media, la mediana, la moda y el rango, eligiendo la medida adecuada para describir y comparar conjuntos de datos.",
             "indicadores": ["Calculan la media, la mediana y la moda de datos no agrupados.", "Calculan el rango.", "Calculan las medidas desde tablas de frecuencia.",
                             "Explican el efecto de un dato atípico.", "Eligen la medida adecuada a la situación.", "Comparan poblaciones y resuelven problemas."],
             "definicion": "Las medidas de tendencia central (media, mediana y moda) resumen un conjunto de datos en un valor representativo.",
             "ejemplo": "En $4$, $7$, $5$, $8$, $7$: media $6{,}2$, mediana $7$, moda $7$ y rango $4$.", "figuras": []}
    K.escribir(ficha)
    F.escribir()


def amp_mtc():
    F = reg("7B-EST-MTC")
    G = gens_mtc(F)
    return [
        S("01", "Calcular promedios", "practica", "Divide la suma de los datos por la cantidad de datos.", G["calc_media"]),
        S("02", "Encontrar la mediana", "practica", "Ordena y ubica el valor central.", G["calc_mediana"]),
        S("03", "Encontrar la moda", "practica", "Cuenta cuántas veces aparece cada dato.", G["calc_moda"]),
        S("04", "Calcular el rango", "practica", "Resta el menor al mayor dato.", G["calc_rango"]),
        S("05", "Medidas desde una tabla", "practica", "Usa las frecuencias de la tabla.", G["tabla_medidas"]),
        S("05", "Medidas en un diagrama de puntos", "representacion", "Cada punto es un dato.", G["diagrama_puntos"]),
        S("06", "Efecto de un dato atípico", "problema_rutinario", "Compara las medidas con y sin el dato atípico.", G["atipico"]),
        S("07", "Problemas con el promedio", "problema_rutinario", "Usa que la suma de los datos es la media por la cantidad.", G["media_falta"]),
        S("07", "Comparar dos grupos", "problema_rutinario", "Calcula la misma medida en ambos grupos y compara.", G["comparar"], difs="BM"),
    ]


# ====================================================================================== 7B-EST-PROB
def gens_prob(F):
    fig = lambda t: figm(F, t)  # noqa: E731
    COLS = ["rojas", "azules", "verdes", "amarillas", "blancas"]

    def espacio(d, r):
        exps = [("lanzar un dado común", "\\{1,2,3,4,5,6\\}", 6), ("lanzar una moneda", "\\{\\text{cara},\\text{sello}\\}", 2),
                ("girar una ruleta con los números del $1$ al $8$", "\\{1,2,\\ldots,8\\}", 8),
                ("lanzar dos monedas", "\\{CC,CS,SC,SS\\}", 4),
                ("sacar una bolita de una urna con bolitas roja, azul y verde", "\\{R,A,V\\}", 3)]
        e, es, n = r.choice(exps)
        if d == "B":
            return f"Escribe el espacio muestral del experimento: {e}.", f"$\\Omega={R(es)}$, con ${n}$ resultados"
        if d == "M":
            ev = r.choice([("obtener un número par", "\\{2,4,6\\}"), ("obtener un número mayor que $4$", "\\{5,6\\}"),
                           ("obtener un múltiplo de $3$", "\\{3,6\\}"), ("obtener un número primo", "\\{2,3,5\\}"),
                           ("obtener un divisor de $6$", "\\{1,2,3,6\\}")])
            return f"Al lanzar un dado común, escribe el evento «{ev[0]}» como conjunto.", f"${R(ev[1])}$"
        ev = r.choice([("obtener $7$", "imposible"), ("obtener un número menor que $7$", "seguro"), ("obtener un $3$", "aleatorio (posible)"),
                       ("obtener un número natural", "seguro"), ("obtener un número negativo", "imposible")])
        return f"Al lanzar un dado común, clasifica el evento «{ev[0]}» como seguro, posible o imposible, y justifica.", R(ev[1]) + "."

    def experimental(d, r):
        n = r.choice([20, 25, 40, 50, 80, 100, 200])
        k = r.randint(n // 6, n // 2)
        exp = r.choice([("se lanzó una chinche", "cayó con la punta hacia arriba"), ("se lanzó un vaso plástico", "cayó de pie"),
                        ("se lanzó un dado", "salió un $6$"), ("se sacó una carta con reposición", "salió un corazón"),
                        ("se lanzó una tapa de bebida", "quedó boca arriba")])
        if d == "B":
            return (f"En un experimento {exp[0]} ${n}$ veces y {exp[1]} ${k}$ veces. ¿Cuál es la frecuencia relativa de ese resultado?",
                    f"$\\dfrac{{{k}}}{{{n}}}={R(N(Q(k, n), 3))}$")
        if d == "M":
            N_ = r.choice([500, 1000, 2000])
            return (f"En un experimento {exp[0]} ${n}$ veces y {exp[1]} ${k}$ veces. Si se repite ${N(N_)}$ veces, ¿cuántas veces se espera ese resultado?",
                    f"$\\dfrac{{{k}}}{{{n}}}\\cdot{N(N_)}\\approx{R(N(round(Q(k * N_, n))))}$")
        n = r.choice([24, 30, 36, 40])
        caras = [r.randint(1, 6) for _ in range(n)]
        ev, cond, p = r.choice([("un $6$", lambda x: x == 6, Q(1, 6)), ("un número par", lambda x: x % 2 == 0, Q(1, 2)),
                                ("un número mayor que $4$", lambda x: x > 4, Q(1, 3)), ("un $1$ o un $2$", lambda x: x <= 2, Q(1, 3)),
                                ("un múltiplo de $3$", lambda x: x % 3 == 0, Q(1, 3))])
        f6 = sum(cond(x) for x in caras)
        return (f"Se lanzó un dado ${n}$ veces y se obtuvo {datos_txt(caras)}. Calcula la frecuencia relativa de obtener {ev} y compárala con la probabilidad teórica.",
                f"$\\dfrac{{{f6}}}{{{n}}}\\approx{R(N(Q(f6, n), 3))}$; teórica ${FR(p)}\\approx{N(p, 3)}$. " +
                ("Están cerca." if abs(Q(f6, n) - p) < Q(1, 15) else "Difieren: con pocos lanzamientos es normal."))

    def laplace(d, r):
        if d == "B":
            cs = r.sample(COLS, 3)
            ns = [r.randint(2, 9) for _ in cs]
            i = r.randrange(3)
            tot = sum(ns)
            return (f"Una urna tiene {', '.join(f'${n}$ bolitas {c}' for n, c in zip(ns[:-1], cs[:-1]))} y ${ns[-1]}$ {cs[-1]}. Se saca una al azar. ¿Cuál es la probabilidad de que sea {cs[i][:-1]}?",
                    f"$P=\\dfrac{{{ns[i]}}}{{{tot}}}" + (f"={R(FR(Q(ns[i], tot)))}$" if Q(ns[i], tot).denominator != tot else f"={R(FR(Q(ns[i], tot)))}$"))
        if d == "M":
            ev = r.choice([("un número par", 3), ("un número mayor que $4$", 2), ("un múltiplo de $3$", 2), ("un número primo", 3),
                           ("un número menor que $3$", 2), ("un divisor de $12$", 5)])
            return (f"Se lanza un dado común. ¿Cuál es la probabilidad de obtener {ev[0]}?",
                    f"$P=\\dfrac{{{ev[1]}}}{{6}}={R(FR(Q(ev[1], 6)))}$")
        n = r.choice([10, 12, 15, 20, 25, 30])
        cond = r.choice([("un múltiplo de $3$", lambda x: x % 3 == 0), ("un número primo", lambda x: x > 1 and all(x % k for k in range(2, x))),
                         ("un número par mayor que $5$", lambda x: x % 2 == 0 and x > 5), ("un cuadrado perfecto", lambda x: int(x ** .5) ** 2 == x),
                         ("un múltiplo de $4$ o de $5$", lambda x: x % 4 == 0 or x % 5 == 0)])
        fav = [x for x in range(1, n + 1) if cond[1](x)]
        return (f"Se elige al azar una tarjeta numerada del $1$ al ${n}$. ¿Cuál es la probabilidad de obtener {cond[0]}?",
                f"Favorables: $\\{{{','.join(map(str, fav))}\\}}$, ${len(fav)}$ casos: $P=\\dfrac{{{len(fav)}}}{{{n}}}={R(FR(Q(len(fav), n)))}$")

    def formas(d, r):
        q = Q(r.choice([1, 1, 2, 3, 3, 7, 9]), r.choice([4, 5, 8, 10, 20, 25]))
        if q >= 1:
            return None
        if d == "B":
            return f"Escribe la probabilidad ${FR(q)}$ como número decimal y como porcentaje.", f"${R(N(q, 3))}$ y ${R(PC(100 * q))}$"
        if d == "M":
            p = r.choice([5, 12, 15, 35, 40, 64, 75, 80, 90])
            return (f"La probabilidad de lluvia para mañana es de ${p}\\%$. ¿Cuál es la probabilidad de que no llueva? Exprésala como fracción irreducible.",
                    f"$100\\%-{p}\\%={100 - p}\\%={R(FR(Q(100 - p, 100)))}$")
        a, b = Q(r.randint(1, 9), 10), Q(r.randint(1, 4), 5)
        if a == b:
            return None
        return (f"Ordena de menos probable a más probable: un evento A con probabilidad ${N(a)}$, uno B con ${FR(b)}$ y uno C con ${PC(55)}$.",
                ", ".join(R(x) for _, x in sorted([(a, "A"), (b, "B"), (Q(55, 100), "C")])) + f" (${N(a)}$, ${N(b)}$, $0{{,}}55$)")

    def arbol_tabla(d, r):
        if d == "B":
            g = arbol([[("$C$", ""), ("$S$", "")], [("$C$", ""), ("$S$", "")]], finales=["$CC$", "$CS$", "$SC$", "$SS$"])
            ev = r.choice([("obtener dos caras", 1), ("obtener exactamente una cara", 2), ("obtener al menos una cara", 3), ("no obtener caras", 1)])
            return (f"Se lanzan dos monedas. Usa el diagrama de árbol para calcular la probabilidad de {ev[0]}.\\\\{fig(g)}",
                    f"$P=\\dfrac{{{ev[1]}}}{{4}}={R(FR(Q(ev[1], 4)))}$")
        if d == "M":
            s = r.randint(3, 11)
            k = 6 - abs(7 - s)
            t = tabla(["$+$", "1", "2", "3", "4", "5", "6"], [[i] + [i + j for j in range(1, 7)] for i in range(1, 7)])
            return (f"Se lanzan dos dados y se suman los puntos. Con la tabla, calcula la probabilidad de que la suma sea ${s}$.\\\\{t}",
                    f"${k}$ casos de $36$: $P=\\dfrac{{{k}}}{{36}}={R(FR(Q(k, 36)))}$")
        cond = r.choice([("la suma sea mayor que $8$", lambda a, b: a + b > 8), ("los dos dados muestren el mismo número", lambda a, b: a == b),
                         ("el producto sea par", lambda a, b: a * b % 2 == 0), ("la diferencia sea $2$", lambda a, b: abs(a - b) == 2),
                         ("al menos un dado muestre $6$", lambda a, b: a == 6 or b == 6)])
        k = sum(cond[1](a, b) for a in range(1, 7) for b in range(1, 7))
        return (f"Se lanzan dos dados. Calcula la probabilidad de que {cond[0]}.", f"${k}$ casos de $36$: $P={R(FR(Q(k, 36)))}$")

    def grandes(d, r):
        p = r.choice([Q(1, 2), Q(1, 6), Q(1, 4), Q(1, 3)])
        exp = {Q(1, 2): ("una moneda", "cara"), Q(1, 6): ("un dado", "un $6$"), Q(1, 4): ("una ruleta de cuatro colores iguales", "rojo"),
               Q(1, 3): ("una ruleta de tres colores iguales", "azul")}[p]
        ns = [10, 100, 1000, 10000]
        ks = [round(n * float(p) + r.randint(-1, 1) * max(1, n ** 0.5) * r.random()) for n in ns]
        ks[0] = r.randint(1, 9)
        t = tabla(["Lanzamientos", "Veces " + exp[1].replace("$", ""), "Frecuencia relativa"], [[N(n), N(k), N(Q(k, n), 4)] for n, k in zip(ns, ks)])
        if d == "B":
            return (f"Se lanzó {exp[0]} muchas veces. ¿Cuál es la probabilidad teórica de obtener {exp[1]}?", f"$P={R(FR(p))}$")
        if d == "M":
            return (f"Se lanzó {exp[0]} varias veces y se anotó cuántas veces salió {exp[1]}. ¿A qué valor se acercan las frecuencias relativas a medida que aumentan los lanzamientos?\\\\{t}",
                    f"A la probabilidad teórica ${R(FR(p))}\\approx{N(p, 3)}$ (ley de los grandes números)")
        return (f"Un estudiante lanzó {exp[0]} $10$ veces y obtuvo {exp[1]} ${ks[0]}$ veces. Dice que la probabilidad es $\\dfrac{{{ks[0]}}}{{10}}$. ¿Tiene razón? Explica.",
                f"{R('No')}: con pocos lanzamientos la frecuencia relativa puede alejarse de la probabilidad teórica ${FR(p)}$; al repetir muchas veces se acerca.")

    def ruleta(d, r):
        k = r.choice([4, 5, 6, 8])
        cs = ["Rojo", "Azul", "Verde"]
        tikzc = {"Rojo": "rojo", "Azul": "azul", "Verde": "verde"}
        partes = [r.randint(1, 3) for _ in cs]
        while sum(partes) != k:
            partes = [r.randint(1, 4) for _ in cs]
        sect = [c for c, p in zip(cs, partes) for _ in range(p)]
        r.shuffle(sect)
        g = ruleta_fig([tikzc[c] for c in sect], nombres=[c[0] for c in sect])
        i = r.randrange(3)
        if d == "B":
            return (f"La ruleta está dividida en ${k}$ sectores iguales (R: rojo, A: azul, V: verde). ¿Cuál es la probabilidad de que la flecha se detenga en {cs[i].lower()}?\\\\{fig(g)}",
                    f"$P=\\dfrac{{{partes[i]}}}{{{k}}}={R(FR(Q(partes[i], k)))}$")
        n = r.choice([40, 60, 80, 120])
        return (f"La ruleta está dividida en ${k}$ sectores iguales (R: rojo, A: azul, V: verde) y se gira ${n}$ veces. ¿Cuántas veces se espera que caiga en {cs[i].lower()}?\\\\{fig(g)}",
                f"$\\dfrac{{{partes[i]}}}{{{k}}}\\cdot{n}={R(N(Q(partes[i] * n, k), 1))}$ veces")

    def cartas(d, r):
        evs = {"B": [("un as", 4), ("un corazón", 13), ("una carta roja", 26), ("un rey", 4), ("un trébol", 13)],
               "M": [("una figura (J, Q o K)", 12), ("un número par (del $2$ al $10$)", 20), ("un as o un rey", 8), ("un corazón que no sea figura", 10)],
               "A": [("una carta roja o un as", 28), ("un corazón o una figura", 22), ("una carta negra mayor que $7$ (del $8$ al $10$)", 6), ("un trébol o un rey", 16)]}
        ev, k = r.choice(evs[d])
        return (f"Se saca una carta al azar de un naipe inglés de $52$ cartas (cuatro pintas de $13$ cartas: as, $2$ a $10$, J, Q y K). ¿Cuál es la probabilidad de obtener {ev}?",
                f"$P=\\dfrac{{{k}}}{{52}}={R(FR(Q(k, 52)))}$")

    def esperadas(d, r):
        if d == "B":
            n = r.choice([30, 60, 90, 120, 180])
            ev, p = r.choice([("un $3$", Q(1, 6)), ("un número par", Q(1, 2)), ("un número menor que $3$", Q(1, 3))])
            return f"Se lanza un dado ${n}$ veces. ¿Cuántas veces se espera obtener {ev}?", f"${FR(p)}\\cdot{n}={R(N(p * n))}$"
        if d == "M":
            a, b = r.randint(2, 6), r.randint(3, 9)
            n = (a + b) * r.choice([5, 10, 20])
            return (f"Una urna tiene ${a}$ bolitas blancas y ${b}$ negras. Se saca una, se anota el color y se devuelve, ${n}$ veces. ¿Cuántas veces se espera sacar blanca?",
                    f"$\\dfrac{{{a}}}{{{a + b}}}\\cdot{n}={R(N(Q(a * n, a + b)))}$")
        n = r.choice([200, 400, 600, 800])
        p = r.choice([5, 8, 12, 15, 20])
        return (f"La probabilidad de que una ampolleta salga defectuosa es ${p}\\%$. En un lote de ${n}$ ampolletas, ¿cuántas se espera que funcionen?",
                f"${100 - p}\\%$ de ${n}$: ${R(N((100 - p) * n // 100))}$")

    def urna_falta(d, r):
        a, b = r.randint(2, 7), r.randint(2, 9)
        if d == "B":
            return (f"Una bolsa tiene ${a}$ caramelos de menta y ${b}$ de frutilla. ¿Cuál es la probabilidad de no sacar uno de menta?",
                    f"$P=\\dfrac{{{b}}}{{{a + b}}}{'=' + R(FR(Q(b, a + b))) if Q(b, a + b).denominator != a + b else ''}$" if Q(b, a + b).denominator != a + b else f"$P={R(FR(Q(b, a + b)))}$")
        if d == "M":
            k = r.choice([2, 3, 4, 5])
            tot = a * k
            if tot <= a:
                return None
            return (f"En una bolsa hay ${a}$ dulces de menta y algunos de frutilla. La probabilidad de sacar menta es $\\dfrac{{1}}{{{k}}}$. ¿Cuántos dulces de frutilla hay?",
                    f"Total ${a}\\cdot{k}={tot}$: frutilla ${R(tot - a)}$")
        if a >= b:
            return None
        return (f"Una urna tiene ${a}$ bolitas rojas y ${b}$ azules. ¿Cuántas bolitas rojas hay que agregar para que la probabilidad de sacar roja sea $\\dfrac12$?",
                f"Deben quedar ${b}$ rojas: agregar ${R(b - a)}$")

    def justo(d, r):
        juegos = [("dos monedas", "salen iguales", "salen distintas", Q(2, 4), Q(2, 4)),
                  ("un dado", "sale par", "sale impar", Q(1, 2), Q(1, 2)),
                  ("un dado", "sale un número mayor que $4$", "sale un número menor que $3$", Q(2, 6), Q(2, 6)),
                  ("un dado", "sale $1$ o $2$", "sale un número mayor que $2$", Q(2, 6), Q(4, 6)),
                  ("dos dados", "la suma es $7$", "la suma es $6$ u $8$", Q(6, 36), Q(10, 36)),
                  ("dos dados", "la suma es par", "la suma es impar", Q(18, 36), Q(18, 36)),
                  ("dos dados", "sale al menos un $6$", "la suma es mayor que $9$", Q(11, 36), Q(6, 36)),
                  ("dos monedas", "salen dos caras", "sale al menos un sello", Q(1, 4), Q(3, 4))]
        j = r.choice(juegos[:4] if d == "B" else juegos[2:] if d == "M" else juegos[4:])
        res = "es justo" if j[3] == j[4] else ("no es justo: favorece a Ana" if j[3] > j[4] else "no es justo: favorece a Benja")
        return (f"Ana y Benja juegan con {j[0]}: Ana gana si {j[1]} y Benja si {j[2]}. ¿Es justo el juego? Justifica con las probabilidades.",
                f"$P(\\text{{Ana}})={FR(j[3])}$ y $P(\\text{{Benja}})={FR(j[4])}$: {R(res)}.")

    return dict(espacio=espacio, experimental=experimental, laplace=laplace, formas=formas, arbol_tabla=arbol_tabla, grandes=grandes, ruleta=ruleta,
                cartas=cartas, esperadas=esperadas, urna_falta=urna_falta, justo=justo)


def prob():
    COD = "7B-EST-PROB"
    s = lambda k: f"{COD}-{k:02d}"  # noqa: E731
    K, F = nuevo(COD, "Probabilidad experimental y teórica", "Probabilidad (OA 17 y 18)",
                 "Experimentos aleatorios, frecuencia relativa, regla de Laplace, árboles y tablas, y ley de los grandes números", "OA 17 y OA 18")
    G = gens_prob(F)
    v = set()
    L = serie(G["espacio"], "BBBBBMMMMMAAA", 41, v)
    L += [("B", "¿Cuál de estos experimentos es aleatorio: soltar una piedra para ver si cae, o lanzar un dado para ver qué número sale?", "Lanzar el " + R("dado") + ": no se sabe el resultado antes."),
          ("M", "Da un ejemplo de evento seguro y uno imposible al sacar una bolita de una urna que solo tiene bolitas rojas y azules.",
           "Seguro: " + R("sacar roja o azul") + "; imposible: " + R("sacar verde") + ".")]
    sec(K, "Experimentos, espacio muestral y eventos", s(1), "practica", "Escribe todos los resultados posibles del experimento y los que cumplen el evento.", L, hab="Representar")
    L = serie(G["experimental"], "BBBBBMMMMMAA", 42, v)
    sec(K, "Probabilidad experimental", s(2), "practica", "Divide las veces que ocurrió el evento por la cantidad de repeticiones.", L)
    L = serie(G["laplace"], "BBBBBMMMMMAAAA", 43, v) + serie(G["ruleta"], "BBMM", 44, v)
    sec(K, "Regla de Laplace", s(3), "practica", "Divide los casos favorables por los casos posibles (todos igualmente probables).", L)
    L = serie(G["formas"], "BBBBMMMMAAA", 45, v)
    L += [("B", "¿Puede una probabilidad ser $1{,}2$ o $-0{,}3$? Explica.", R("No") + ": toda probabilidad está entre $0$ y $1$ (entre $0\\%$ y $100\\%$).")]
    sec(K, "Fracción, decimal y porcentaje", s(4), "practica", "Expresa la probabilidad en la forma pedida; recuerda que está entre $0$ y $1$.", L)
    L = serie(G["arbol_tabla"], "BBBBMMMMMAAAA", 46, v)
    sec(K, "Diagramas de árbol y tablas", s(5), "representacion", "Usa el árbol o la tabla para contar todos los casos posibles y los favorables.", L, hab="Representar")
    L = serie(G["grandes"], "BBMMMMMAAA", 47, v)
    sec(K, "Frecuencia relativa y probabilidad teórica", s(6), "problema_rutinario", "Compara la frecuencia relativa con la probabilidad teórica y considera cuántas veces se repitió.", L, hab="Argumentar")
    L = [("B", "En una rifa se venden $200$ números y compras $5$. ¿Cuál es la probabilidad de ganar?", "$\\dfrac{5}{200}=" + R("\\dfrac{1}{40}") + "=2{,}5\\%$"),
         ("B", "En un curso hay $18$ mujeres y $12$ hombres. Se elige un delegado al azar. ¿Cuál es la probabilidad de que sea mujer?", "$\\dfrac{18}{30}=" + R("\\dfrac{3}{5}") + "$"),
         ("M", "Un juego paga si sale un número mayor que $4$ al lanzar un dado. ¿Es más probable ganar o perder?", "$P(\\text{ganar})=\\dfrac{2}{6}=\\dfrac13$: es más probable " + R("perder") + "."),
         ("M", "En una bolsa hay $4$ dulces de menta y algunos de frutilla. La probabilidad de sacar menta es $\\dfrac{1}{3}$. ¿Cuántos son de frutilla?", "Total $12$: " + R("$8$ de frutilla")),
         ("M", "Se lanza un dado $60$ veces. ¿Cuántas veces se espera obtener un número par?", "$\\dfrac12\\cdot60=" + R(30) + "$"),
         ("A", "Ana y Benja juegan con dos monedas: Ana gana si salen iguales y Benja si salen distintas. ¿Es justo el juego?", R("Sí") + ": cada uno tiene $\\dfrac{2}{4}=\\dfrac12$."),
         ("A", "Con dos dados, Carla gana si la suma es $7$ y Diego si es $6$ u $8$. ¿Quién tiene más probabilidad de ganar?", "Carla $\\dfrac{6}{36}$; Diego $\\dfrac{10}{36}$: " + R("Diego") + "."),
         ("A", "Una urna tiene $3$ bolitas rojas y $5$ azules. ¿Cuántas rojas hay que agregar para que la probabilidad de sacar roja sea $\\dfrac12$?", R("$2$") + " rojas ($5$ y $5$)."),
         ("B", "La probabilidad de que un semáforo esté en verde al llegar es $0{,}4$. ¿Cuál es la probabilidad de que no esté en verde?", "$1-0{,}4=" + R("0{,}6") + "$"),
         ("M", "En una tómbola hay $50$ números y $15$ tienen premio. ¿Qué porcentaje de probabilidad hay de ganar un premio?", "$\\dfrac{15}{50}=" + R("30\\%") + "$")]
    sec(K, "Problemas de probabilidad", s(7), "problema_rutinario", "Identifica los casos posibles y favorables, y calcula la probabilidad.", L, hab="Modelar")

    g2 = arbol([[("$C$", "$\\frac12$"), ("$S$", "$\\frac12$")], [("$C$", "$\\frac12$"), ("$S$", "$\\frac12$")]], finales=["$CC$", "$CS$", "$SC$", "$SS$"])
    K.bloque(s(1), "Experimentos aleatorios, espacio muestral y eventos",
             "Un \\textbf{experimento aleatorio} es aquel cuyo resultado no se puede predecir, aunque se conocen todos los resultados posibles. El \\textbf{espacio muestral} $\\Omega$ es el conjunto de todos los resultados, y un \\textbf{evento} es una parte de él. Un evento es \\textbf{seguro} si siempre ocurre e \\textbf{imposible} si nunca ocurre.",
             definicion="\\Omega_{\\text{dado}}=\\{1,2,3,4,5,6\\}",
             ejemplos=[("Evento «obtener par» al lanzar un dado.", "$A=\\ro{\\{2,4,6\\}}$."),
                       ("«Obtener $7$» con un dado.", "Evento \\ro{imposible}.")], n_ej=6, cols=1)
    K.bloque(s(2), "Probabilidad experimental",
             "Si se repite un experimento muchas veces, la \\textbf{frecuencia relativa} de un evento (veces que ocurrió dividido por las repeticiones) es una estimación de su probabilidad. Sirve cuando los resultados no son igualmente probables, como al lanzar una chinche.",
             definicion="P(A)\\approx fr(A)=\\dfrac{\\text{veces que ocurre }A}{\\text{repeticiones}}",
             ejemplos=[("Una chinche cae con la punta arriba $12$ de $40$ veces.", "$fr=\\dfrac{12}{40}=\\ro{0{,}3}$."),
                       ("¿Cuántas veces en $500$ lanzamientos?", "$0{,}3\\cdot500=\\ro{150}$.")], n_ej=6, cols=1)
    K.bloque(s(3), "Probabilidad teórica: regla de Laplace",
             "Si todos los resultados de un experimento tienen la misma posibilidad, la probabilidad de un evento es la cantidad de casos favorables dividida por la cantidad de casos posibles.",
             definicion="P(A)=\\dfrac{\\text{casos favorables}}{\\text{casos posibles}}",
             ejemplos=[("Urna con $3$ rojas y $5$ azules.", "$P(\\text{roja})=\\ro{\\dfrac38}$."),
                       ("Dado: número primo.", "$\\{2,3,5\\}$: $P=\\ro{\\dfrac12}$.")],
             importante=["La regla de Laplace solo vale si los resultados son \\textbf{igualmente probables}."],
             ilustracion=F.fila([ruleta_fig(["rojo", "azul", "rojo", "verde"], nombres=["R", "A", "R", "V"])]), n_ej=6, cols=1)
    K.bloque(s(4), "Probabilidad como fracción, decimal y porcentaje",
             "Una probabilidad se puede escribir como fracción, decimal o porcentaje, y siempre está entre $0$ (imposible) y $1$ (seguro). La probabilidad de que un evento \\textbf{no} ocurra es $1$ menos la probabilidad de que ocurra.",
             definicion="0\\le P(A)\\le1\\qquad P(\\text{no }A)=1-P(A)",
             ejemplos=[("$P=\\dfrac38$.", "$=\\ro{0{,}375}=\\ro{37{,}5\\%}$."),
                       ("Lluvia: $35\\%$.", "No llueve: $\\ro{65\\%}$.")], n_ej=6, cols=1)
    K.bloque(s(5), "Diagramas de árbol y tablas",
             "Cuando el experimento tiene dos etapas (dos monedas, dos dados), un \\textbf{diagrama de árbol} o una \\textbf{tabla de doble entrada} permite escribir todos los resultados sin olvidar ninguno.",
             definicion="\\text{dos monedas: }4\\text{ resultados}\\qquad\\text{dos dados: }36\\text{ resultados}",
             ejemplos=[("Dos monedas: al menos una cara.", "$\\{CC,CS,SC\\}$: $\\ro{\\dfrac34}$."),
                       ("Dos dados: suma $7$.", "$6$ casos: $\\ro{\\dfrac16}$.")],
             ilustracion=F.fila([g2]), n_ej=6, cols=1)
    K.bloque(s(6), "Frecuencia relativa y probabilidad teórica",
             "Al repetir un experimento muchas veces, la frecuencia relativa de un evento se acerca cada vez más a su probabilidad teórica: es la \\textbf{ley de los grandes números}. Con pocas repeticiones, la frecuencia relativa puede ser muy distinta.",
             definicion="n\\to\\text{grande}\\ \\Rightarrow\\ fr(A)\\to P(A)",
             ejemplos=[("Moneda: $7$ caras en $10$ lanzamientos.", "$fr=0{,}7$, lejos de $\\ro{0{,}5}$, y es normal."),
                       ("$5{.}012$ caras en ${10.000}$.", "$fr\\approx\\ro{0{,}50}$.")],
             observacion=["Que salgan varias caras seguidas no hace más probable un sello en el siguiente lanzamiento: la moneda «no tiene memoria»."],
             n_ej=6, cols=1)
    K.bloque(s(7), "Problemas de probabilidad",
             "Para resolver un problema: identifica el experimento, cuenta los casos posibles (con lista, árbol o tabla), cuenta los favorables y calcula la probabilidad. Un juego es \\textbf{justo} si todos los jugadores tienen la misma probabilidad de ganar.",
             definicion="\\text{veces esperadas}=P(A)\\cdot\\text{repeticiones}",
             ejemplos=[("Rifa de $200$ números; compro $5$.", "$P=\\ro{2{,}5\\%}$."),
                       ("Dado $60$ veces: ¿cuántos pares?", "$\\ro{30}$.")], n_ej=6, cols=1)

    K.sm(s(1), "B", "El espacio muestral al lanzar dos monedas tiene:", "$4$ resultados",
         [("$2$ resultados", "considera una sola moneda"), ("$3$ resultados", "no distingue $CS$ de $SC$"), ("$6$ resultados", "confunde con el dado")], hab="Representar")
    K.vf(s(1), "B", "Obtener un número menor que $7$ al lanzar un dado común es un evento seguro.", True, "Todos los resultados posibles son menores que $7$.")
    K.sm(s(2), "M", "Una chinche se lanzó $40$ veces y cayó con la punta arriba $12$ veces. ¿Cuántas veces se espera ese resultado en $500$ lanzamientos?", "$150$",
         [("$12$", "no extrapola"), ("$30$", "da el porcentaje"), ("$250$", "supone probabilidad $\\frac12$")], hab="Modelar")
    K.sm(s(3), "B", "Una urna tiene $3$ bolitas rojas y $5$ azules. La probabilidad de sacar una roja es:", "$\\dfrac38$",
         [("$\\dfrac35$", "divide rojas por azules"), ("$\\dfrac58$", "calcula la de azul"), ("$\\dfrac13$", "usa $1$ de $3$ colores")])
    K.sm(s(3), "M", "Al lanzar un dado, la probabilidad de obtener un número primo es:", "$\\dfrac12$",
         [("$\\dfrac23$", "cuenta el $1$ como primo"), ("$\\dfrac13$", "olvida el $2$"), ("$\\dfrac16$", "cuenta un solo caso")])
    K.vf(s(3), "M", "Si una chinche puede caer de dos formas, la probabilidad de cada una es $\\dfrac12$.", False, "Las dos formas no son igualmente probables; Laplace no aplica.")
    K.sm(s(4), "B", "La probabilidad $\\dfrac38$ escrita como porcentaje es:", "$37{,}5\\%$",
         [("$38\\%$", "junta los números"), ("$3{,}8\\%$", "corre mal la coma"), ("$0{,}375\\%$", "no multiplica por $100$")])
    K.vf(s(4), "B", "Una probabilidad puede ser mayor que $1$.", False, "Toda probabilidad está entre $0$ y $1$.")
    K.sm(s(4), "M", "La probabilidad de lluvia es $35\\%$. La de que no llueva es:", "$0{,}65$",
         [("$0{,}35$", "repite la probabilidad dada"), ("$65$", "omite el porcentaje"), ("$1{,}35$", "suma en vez de restar")])
    K.sm(s(5), "M", "Al lanzar dos monedas, la probabilidad de obtener al menos una cara es:", "$\\dfrac34$",
         [("$\\dfrac12$", "considera una moneda"), ("$\\dfrac14$", "cuenta solo $CC$"), ("$\\dfrac23$", "usa $3$ resultados posibles")])
    K.sm(s(5), "A", "Al lanzar dos dados, la probabilidad de que la suma sea $7$ es:", "$\\dfrac16$",
         [("$\\dfrac{7}{36}$", "usa la suma como casos favorables"), ("$\\dfrac{1}{11}$", "cuenta $11$ sumas posibles"), ("$\\dfrac{1}{12}$", "cuenta solo $3$ pares")])
    K.vf(s(6), "M", "Si una moneda salió cara cinco veces seguidas, es más probable que la próxima sea sello.", False, "Cada lanzamiento es independiente: sigue siendo $\\frac12$.")
    K.vf(s(6), "B", "Al aumentar las repeticiones, la frecuencia relativa se acerca a la probabilidad teórica.", True, "Es la ley de los grandes números.")
    K.sm(s(6), "A", "Una moneda se lanza $10$ veces y sale cara $7$ veces. Se puede afirmar que:", "es normal; con más lanzamientos la frecuencia se acercará a $0{,}5$",
         [("la moneda está cargada", "concluye con pocos datos"), ("la probabilidad de cara es $0{,}7$", "confunde frecuencia con probabilidad"), ("el próximo será sello", "cree en la «memoria» de la moneda")], hab="Argumentar")
    K.sm(s(7), "M", "Se lanza un dado $60$ veces. ¿Cuántas veces se espera obtener un número par?", "$30$",
         [("$10$", "usa $\\frac16$"), ("$3$", "cuenta los pares del dado"), ("$20$", "usa $\\frac13$")], hab="Modelar")
    K.sm(s(7), "A", "Con dos dados, Carla gana si la suma es $7$ y Diego si es $6$ u $8$. ¿Qué se puede afirmar?", "Diego tiene más probabilidad de ganar",
         [("Carla tiene más probabilidad", "compara $7$ con $6$ y $8$ por separado"), ("El juego es justo", "no cuenta los casos"), ("Nadie puede ganar", "no entiende el juego")], hab="Argumentar")
    K.tp(s(4), "B", "Relaciona cada probabilidad con su porcentaje.", [("$\\dfrac14$", "$25\\%$"), ("$\\dfrac15$", "$20\\%$"), ("$0{,}6$", "$60\\%$"), ("$\\dfrac38$", "$37{,}5\\%$")], ["$38\\%$"])
    K.tp(s(1), "M", "Relaciona cada evento al lanzar un dado con su clasificación.",
         [("obtener $7$", "imposible"), ("obtener un número natural", "seguro"), ("obtener un $4$", "posible")], ["cierto e imposible"])
    ficha = {"numero": 3, "titulo": "Probabilidad experimental y teórica",
             "oa": {"numero": "17 y 18", "texto": "Explicar las probabilidades de eventos obtenidos por medio de experimentos de manera manual y/o con software educativo: estimándolas de manera intuitiva; utilizando frecuencias relativas; relacionándolas con razones, fracciones o porcentaje. Comparar las frecuencias relativas de un evento obtenidas al repetir un experimento de forma manual y/o con software educativo, con la probabilidad obtenida de manera teórica, usando diagramas de árbol, tablas o gráficos."},
             "objetivo": "Estimar probabilidades con frecuencias relativas, calcularlas con la regla de Laplace y comparar ambas al aumentar las repeticiones.",
             "indicadores": ["Describen el espacio muestral y los eventos de un experimento.", "Estiman probabilidades con frecuencias relativas.",
                             "Calculan probabilidades con la regla de Laplace.", "Expresan probabilidades como fracción, decimal y porcentaje.",
                             "Usan árboles y tablas para contar casos.", "Comparan la frecuencia relativa con la probabilidad teórica.", "Resuelven problemas y juegos de azar."],
             "definicion": "La probabilidad de un evento mide qué tan posible es que ocurra: es un número entre $0$ y $1$.",
             "ejemplo": "Al lanzar un dado, $P(\\text{par})=\\dfrac36=\\dfrac12=50\\%$.", "figuras": []}
    K.escribir(ficha)
    F.escribir()


def amp_prob():
    F = reg("7B-EST-PROB")
    G = gens_prob(F)
    return [
        S("01", "Espacio muestral y eventos", "representacion", "Escribe los resultados como conjunto.", G["espacio"]),
        S("02", "Estimar con frecuencias relativas", "practica", "Usa la frecuencia relativa como estimación de la probabilidad.", G["experimental"]),
        S("03", "Casos favorables y posibles", "practica", "Aplica la regla de Laplace.", G["laplace"]),
        S("03", "Probabilidad en ruletas", "representacion", "Cuenta los sectores iguales de cada color.", G["ruleta"], difs="BM"),
        S("04", "Escribir probabilidades", "practica", "Pasa de fracción a decimal y a porcentaje.", G["formas"]),
        S("05", "Árboles y tablas de dos experimentos", "representacion", "Cuenta los casos en el árbol o en la tabla.", G["arbol_tabla"]),
        S("06", "Ley de los grandes números", "problema_rutinario", "Compara la frecuencia relativa con la probabilidad teórica.", G["grandes"]),
        S("03", "Probabilidad con naipes", "practica", "Cuenta las cartas favorables entre las $52$.", G["cartas"]),
        S("04", "Complemento y cantidades", "numero_que_falta", "Usa que la probabilidad es casos favorables sobre casos posibles.", G["urna_falta"]),
        S("06", "Resultados esperados", "practica", "Multiplica la probabilidad por la cantidad de repeticiones.", G["esperadas"]),
        S("07", "Juegos justos", "problema_rutinario", "Un juego es justo si todos tienen la misma probabilidad de ganar.", G["justo"]),
    ]


SPECS = {"7B-EST-TABL": amp_tabl, "7B-EST-MTC": amp_mtc, "7B-EST-PROB": amp_prob}

if __name__ == "__main__":
    tabl()
    mtc()
    prob()
