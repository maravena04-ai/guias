"""7B-EST-TABL · Tablas y gráficos: ejercicios con gráfico en las temáticas que no tenían (población y muestra,
muestreo, tablas de frecuencias, frecuencias acumuladas y elegir gráficos). Usa los gráficos de est_graficos.py:
sin valores sobre las barras (se leen en la rejilla) y con datos múltiplos del paso."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from fractions import Fraction as Q

from comun import NOMBRES, enun, plantilla, ro, sol
from est import N, PC, tikz
from est_graficos import barras, circular, histograma, lineas, pictograma


def dat_cat(r, k=4, paso=2, total=None):
    for _ in range(300):
        vals = [paso * r.randint(1, 7) for _ in range(k)]
        if len(set(vals)) == k and (total is None or sum(vals) == total):
            return vals
    return None


TEMAS = [("Deporte favorito", ["Fútbol", "Básquetbol", "Vóleibol", "Tenis", "Natación"]),
         ("Fruta preferida", ["Manzana", "Plátano", "Naranja", "Pera", "Uva"]),
         ("Medio de transporte", ["Bus", "Auto", "A pie", "Bicicleta", "Metro"]),
         ("Mascota", ["Perro", "Gato", "Pez", "Ave", "Ninguna"])]


def tema(r, k=4):
    t, cats = r.choice(TEMAS)
    return t, r.sample(cats, k)


# ================================================================== 01 · Población, muestra y tipos de variables
@plantilla("Población, muestra y variable de una encuesta", "Lee el gráfico de la encuesta e identifica la población, la muestra y la variable.")
def x01_encuesta(r, F, dif):
    t, cats = tema(r)
    vals = dat_cat(r, 4, 2)
    n = sum(vals)
    pob = r.choice([300, 450, 600, 820])
    m = F(barras(cats, vals, 2, titulo_y="Estudiantes", titulo_x=t))
    return {"enunciado": enun(f"En un colegio de ${N(pob)}$ estudiantes se encuestó a algunos de ellos. El gráfico muestra los resultados.", m,
                              ["¿Cuál es la población?", "¿Cuántos estudiantes forman la muestra?", "¿Cuál es la variable y de qué tipo es?"]),
            "solucion": sol(f"los {ro(f'${N(pob)}$ estudiantes del colegio')}", f"${ro(n)}$ (la suma de las barras)",
                            f"{ro(t.lower())}: variable {ro('cualitativa')}"),
            "dificultad": "B" if dif == "B" else "M"}


@plantilla("¿Cualitativa o cuantitativa?", "Indica qué tipo de variable muestra cada gráfico y justifica.", habilidad="Argumentar")
def x01_tipos(r, F, dif):
    t, cats = tema(r, 3)
    v1 = dat_cat(r, 3, 2)
    ks = sorted(r.sample(range(0, 6), 4))
    v2 = dat_cat(r, 4, 2)
    var2 = r.choice([("Hermanos", "N° de hermanos"), ("Libros leídos", "N° de libros"), ("Mascotas", "N° de mascotas")])
    f1 = barras(cats, v1, 2, titulo_y="Estudiantes", titulo_x=t)
    f2 = barras([str(k) for k in ks], v2, 2, titulo_y="Estudiantes", titulo_x=var2[1])
    b1, b2 = f1.split("\n", 1)[1].rsplit("\n", 1)[0], f2.split("\n", 1)[1].rsplit("\n", 1)[0]
    m = F(tikz([f"\\node[font=\\bfseries] at (0,4.6) {{I}};", b1, f"\\begin{{scope}}[shift={{(0,-5.6)}}]\\node[font=\\bfseries] at (0,4.6) {{II}};", b2,
                "\\end{scope}"], scale=0.8))
    return {"enunciado": enun("Observa los gráficos I y II de dos encuestas al mismo curso.", m, ["¿Qué variable muestra cada gráfico?",
            "Clasifica cada variable como cualitativa o cuantitativa (discreta o continua)."]),
            "solucion": sol(f"I: {ro(t.lower())}; II: {ro(var2[1].replace('N° de', 'número de'))}",
                            f"I: {ro('cualitativa')}; II: {ro('cuantitativa discreta')} (se cuenta)"),
            "dificultad": "M"}


@plantilla("Población y muestra en un diagrama", "Lee el diagrama e identifica la población, la muestra y la fracción encuestada.")
def x01_diagrama(r, F, dif):
    pob = r.choice([200, 400, 500, 800, 1000])
    mu = r.choice([20, 25, 40, 50, 100])
    if mu >= pob:
        return None
    lugar = r.choice(["una comuna", "un liceo", "una empresa", "un club deportivo"])
    s = ["\\draw[thick] (0,0) ellipse (2.6 and 1.5);", f"\\node at (-1.2,0.9) {{Población: ${N(pob)}$}};",
         "\\draw[thick, dashed, fill=gray!15] (0.9,-0.3) ellipse (1.0 and 0.65);", f"\\node at (0.9,-0.3) {{Muestra: ${mu}$}};"]
    m = F(tikz(s))
    return {"enunciado": enun(f"El diagrama representa un estudio en {lugar}.", m, ["¿Qué diferencia hay entre la población y la muestra?",
            "¿Qué porcentaje de la población se encuestó?"]),
            "solucion": sol("la población es el grupo completo que se quiere estudiar; la muestra, la parte que se encuesta",
                            f"$\\dfrac{{{mu}}}{{{N(pob)}}}\\cdot 100={ro(PC(Q(100 * mu, pob)))}$"),
            "dificultad": "B"}


# ================================================================== 02 · Muestreo y estimación de porcentajes
@plantilla("Estimar con una muestra", "Usa el gráfico de la muestra para estimar cuántos hay en la población.", habilidad="Resolver problemas")
def x02_estimar(r, F, dif):
    t, cats = tema(r)
    vals = dat_cat(r, 4, 5, total=r.choice([40, 50]))
    if not vals:
        return None
    n = sum(vals)
    pob = r.choice([400, 600, 800, 1000, 1200])
    i = r.randrange(4)
    m = F(barras(cats, vals, 5, titulo_y="Personas", titulo_x=t))
    return {"enunciado": enun(f"Se encuestó a una muestra de ${n}$ personas de una población de ${N(pob)}$. El gráfico muestra los resultados.", m,
                              [f"¿Qué porcentaje de la muestra eligió «{cats[i]}»?", "Estima cuántas personas de la población lo elegirían."]),
            "solucion": sol(f"$\\dfrac{{{vals[i]}}}{{{n}}}\\cdot100={ro(PC(Q(100 * vals[i], n)))}$",
                            f"${PC(Q(100 * vals[i], n))}$ de ${N(pob)}$ $\\approx{ro(N(Q(vals[i] * pob, n), 0))}$ personas"),
            "dificultad": "M"}


@plantilla("Estimar con un gráfico circular", "Usa los porcentajes de la muestra para estimar en la población.", habilidad="Resolver problemas")
def x02_circular(r, F, dif):
    t, cats = tema(r)
    for _ in range(100):
        p = [5 * r.randint(2, 9) for _ in range(3)]
        if sum(p) < 90 and len(set(p)) == 3:
            p.append(100 - sum(p))
            if p[-1] >= 10 and len(set(p)) == 4:
                break
    else:
        return None
    pob = r.choice([200, 400, 600, 800])
    i = r.randrange(4)
    m = F(circular(cats, p))
    return {"enunciado": enun(f"El gráfico muestra los resultados de una muestra sobre «{t.lower()}». La población es de ${pob}$ estudiantes.", m,
                              [f"¿Cuántos estudiantes de la población se estima que prefieren «{cats[i]}»?", "¿Por qué el resultado es solo una estimación?"]),
            "solucion": sol(f"${p[i]}\\%$ de ${pob}$ $={ro(N(Q(p[i] * pob, 100)))}$", "porque se basa en una muestra y no en toda la población"),
            "dificultad": "M"}


@plantilla("Detecta el error: muestra no representativa", "Explica qué problema tiene la muestra del gráfico.", actividad="detecta_el_error",
           habilidad="Argumentar")
def x02_sesgo(r, F, dif):
    grupo, lugar, tema_ = r.choice([("8 estudiantes del taller de fútbol", "el colegio", "deporte favorito"),
                                    ("10 personas a la salida de un gimnasio", "la comuna", "hace ejercicio cada semana"),
                                    ("12 estudiantes del club de lectura", "el liceo", "libros leídos al mes")])
    vals = dat_cat(r, 3, 1)
    cats = ["Mucho", "Algo", "Nada"]
    m = F(barras(cats, vals, 1, titulo_y="Personas", titulo_x=tema_.capitalize()))
    nom = r.choice(NOMBRES)
    return {"enunciado": enun(f"{nom} encuestó a {grupo} y con el gráfico concluyó cómo es todo {lugar}.", m),
            "solucion": f"La muestra {ro('no es representativa')}: es pequeña y se eligió en un grupo con un interés particular, así que "
                        "sus resultados no se pueden extender a toda la población.", "dificultad": "M"}


# ================================================================== 03 · Tabla de frecuencias absolutas y relativas
@plantilla("Del gráfico de barras a la tabla", "Construye la tabla de frecuencias absolutas y relativas a partir del gráfico.", actividad="practica",
           habilidad="Representar")
def x03_barras(r, F, dif):
    t, cats = tema(r)
    vals = dat_cat(r, 4, 2, total=r.choice([20, 40]))
    if not vals:
        return None
    n = sum(vals)
    m = F(barras(cats, vals, 2, titulo_y="Frecuencia", titulo_x=t))
    return {"enunciado": enun("Construye una tabla con la frecuencia absoluta $f_i$ y la frecuencia relativa $fr_i$ (en fracción y en porcentaje) de cada categoría.", m),
            "solucion": "; ".join(f"{c}: $f={ro(v)}$, $fr={ro(PC(Q(100 * v, n)))}$" for c, v in zip(cats, vals)) + f". Total: ${n}$.",
            "dificultad": "M"}


@plantilla("Del pictograma a la tabla", "Lee el pictograma y completa las frecuencias.", actividad="practica", habilidad="Representar")
def x03_picto(r, F, dif):
    t, cats = tema(r)
    u = r.choice([2, 4, 10])
    vals = [u * r.randint(1, 6) + (u // 2 if r.random() < 0.3 else 0) for _ in range(4)]
    if len(set(vals)) < 4:
        return None
    n = sum(vals)
    m = F(pictograma(cats, vals, u))
    return {"enunciado": enun(f"El pictograma muestra los resultados de una encuesta sobre «{t.lower()}».", m, ["Escribe la frecuencia absoluta de cada categoría.",
            "¿Cuántos estudiantes respondieron?", f"¿Qué fracción eligió «{cats[0]}»?"]),
            "solucion": sol(", ".join(f"{c}: ${ro(v)}$" for c, v in zip(cats, vals)), f"${ro(n)}$",
                            f"$\\dfrac{{{vals[0]}}}{{{n}}}={ro(f'\\dfrac{{{Q(vals[0], n).numerator}}}{{{Q(vals[0], n).denominator}}}')}$"),
            "dificultad": "B" if u != 10 or dif == "B" else "M"}


@plantilla("Diagrama de puntos y tabla", "Cuenta los puntos del diagrama y construye la tabla de frecuencias.", actividad="practica", habilidad="Representar")
def x03_puntos(r, F, dif):
    xs = list(range(r.choice([0, 1]), 6))
    fs = [r.randint(1, 6) for _ in xs]
    s = [f"\\draw[-{{Latex[length=1.8mm]}}] (-0.3,0) -- ({n_(len(xs) * 0.8)},0);"]
    for i, (x, f) in enumerate(zip(xs, fs)):
        s.append(f"\\node[below] at ({n_(i * 0.8 + 0.2)},0) {{${x}$}};")
        for j in range(f):
            s.append(f"\\fill ({n_(i * 0.8 + 0.2)},{n_(0.3 + 0.3 * j)}) circle (2.4pt);")
    s.append(f"\\node[below] at ({n_(len(xs) * 0.4)},-0.5) {{Goles por partido}};")
    m = F(tikz(s))
    nt = sum(fs)
    return {"enunciado": enun("Cada punto representa un partido de un equipo y la cantidad de goles que marcó.", m, ["Construye la tabla de frecuencias absolutas.",
            "¿Cuántos partidos jugó?", "¿En qué porcentaje de los partidos marcó más de 2 goles?"]),
            "solucion": sol(", ".join(f"${x}$: ${ro(f)}$" for x, f in zip(xs, fs)), f"${ro(nt)}$",
                            f"$\\dfrac{{{sum(f for x, f in zip(xs, fs) if x > 2)}}}{{{nt}}}\\cdot100\\approx{ro(PC(Q(100 * sum(f for x, f in zip(xs, fs) if x > 2), nt), 1))}$"),
            "dificultad": "M"}


def n_(x):
    return f"{x:.2f}".rstrip("0").rstrip(".")


# ================================================================== 04 · Frecuencias acumuladas y porcentuales
@plantilla("Frecuencias acumuladas desde el gráfico", "Calcula las frecuencias acumuladas a partir del gráfico.", actividad="practica",
           habilidad="Resolver problemas")
def x04_acum(r, F, dif):
    notas = ["3", "4", "5", "6", "7"]
    vals = dat_cat(r, 5, 2)
    if not vals:
        return None
    acum, F_ = 0, []
    for v in vals:
        acum += v
        F_.append(acum)
    m = F(barras(notas, vals, 2, titulo_y="Estudiantes", titulo_x="Nota (redondeada)"))
    return {"enunciado": enun("El gráfico muestra las notas de un curso en una prueba.", m, ["Calcula la frecuencia acumulada $F_i$ de cada nota.",
            "¿Cuántos estudiantes obtuvieron nota $5$ o menos?"]),
            "solucion": sol(", ".join(f"${x}$: ${ro(f)}$" for x, f in zip(notas, F_)), f"$F_3={ro(F_[2])}$"),
            "dificultad": "M"}


@plantilla("Porcentaje acumulado", "Usa el gráfico para calcular porcentajes acumulados y responder.", habilidad="Resolver problemas")
def x04_pct(r, F, dif):
    cats = ["0", "1", "2", "3", "4"]
    vals = dat_cat(r, 5, 2, total=r.choice([20, 40]))
    if not vals:
        return None
    n = sum(vals)
    m = F(barras(cats, vals, 2, titulo_y="Familias", titulo_x="N° de mascotas"))
    menos2 = vals[0] + vals[1]
    return {"enunciado": enun(f"Se encuestó a ${n}$ familias sobre su número de mascotas.", m, ["¿Qué porcentaje tiene a lo más una mascota?",
            "¿Qué porcentaje tiene dos o más?"]),
            "solucion": sol(f"$\\dfrac{{{menos2}}}{{{n}}}\\cdot100={ro(PC(Q(100 * menos2, n)))}$", f"${ro(PC(Q(100 * (n - menos2), n)))}$"),
            "dificultad": "M"}


@plantilla("Acumulada en un histograma", "Lee el histograma y calcula las frecuencias acumuladas por intervalo.", actividad="practica",
           habilidad="Resolver problemas")
def x04_hist(r, F, dif):
    lims = [140, 145, 150, 155, 160, 165]
    fs = dat_cat(r, 5, 2)
    if not fs:
        return None
    m = F(histograma(lims, fs, 2, titulo_x="Estatura (cm)"))
    acum, F_ = 0, []
    for v in fs:
        acum += v
        F_.append(acum)
    return {"enunciado": enun("El histograma muestra las estaturas de un curso.", m, ["Escribe la frecuencia acumulada de cada intervalo.",
            "¿Cuántos estudiantes miden menos de $155$ cm?"]),
            "solucion": sol(", ".join(f"$[{a},{b}[$: ${ro(f)}$" for a, b, f in zip(lims, lims[1:], F_)), f"${ro(F_[2])}$"),
            "dificultad": "A" if dif == "A" else "M"}


# ================================================================== 09 · Elegir e interpretar gráficos
@plantilla("Detecta el gráfico engañoso", "Explica por qué el gráfico puede engañar y qué conclusión correcta se obtiene.", actividad="detecta_el_error",
           habilidad="Argumentar")
def x09_enganoso(r, F, dif):
    base = r.choice([80, 90, 100])
    v1, v2 = base + r.choice([2, 4]), base + r.choice([8, 10, 12])
    cats = [r.choice(["Marca A", "Tienda A", "Plan A"]), r.choice(["Marca B", "Tienda B", "Plan B"])]
    m = F(barras(cats, [v1, v2], 2, titulo_y="Ventas", vmin=base))
    nom = r.choice(NOMBRES)
    return {"enunciado": enun(f"{nom} dice que «{cats[1]}» vende varias veces lo que vende «{cats[0]}», mirando la altura de las barras.", m),
            "solucion": f"El eje vertical {ro(f'parte en {base}')} y no en $0$: la diferencia real es ${v1}$ contra ${v2}$, "
                        f"apenas ${v2 - v1}$ unidades ({PC(Q(100 * (v2 - v1), v1), 1)} más).", "dificultad": "M"}


@plantilla("¿Qué gráfico conviene?", "Compara los dos gráficos de los mismos datos y elige el más adecuado para la pregunta.", habilidad="Argumentar")
def x09_elegir(r, F, dif):
    t, cats = tema(r, 4)
    p = [40, 30, 20, 10] if r.random() < 0.5 else [35, 25, 25, 15]
    r.shuffle(p)
    pob = 40
    vals = [x * pob // 100 for x in p]
    if any(x * pob % 100 for x in p):
        return None
    f1 = barras(cats, vals, 2, titulo_y="Estudiantes")
    f2 = circular(cats, p)
    b1, b2 = f1.split("\n", 1)[1].rsplit("\n", 1)[0], f2.split("\n", 1)[1].rsplit("\n", 1)[0]
    m = F(tikz([f"\\node[font=\\bfseries] at (0,4.6) {{I}};", b1, "\\begin{scope}[shift={(2,-3.4)}]\\node[font=\\bfseries] at (-2,1.9) {II};", b2, "\\end{scope}"],
               scale=0.8))
    return {"enunciado": enun(f"Los gráficos I y II muestran la misma encuesta a ${pob}$ estudiantes.", m, ["¿Cuál conviene para saber cuántos estudiantes eligió cada opción?",
            "¿Cuál conviene para comparar cada opción con el total?"]),
            "solucion": sol(f"{ro('el de barras (I)')}: se lee la cantidad en el eje", f"{ro('el circular (II)')}: muestra la parte del total"),
            "dificultad": "M"}


@plantilla("Interpreta un gráfico de líneas", "Lee el gráfico de líneas y describe la tendencia.", habilidad="Representar")
def x09_lineas(r, F, dif):
    meses = ["Mar", "Abr", "May", "Jun", "Jul", "Ago"]
    v = [r.randint(2, 6) * 5]
    for _ in range(5):
        v.append(max(5, min(60, v[-1] + 5 * r.choice([-2, -1, 1, 2, 3]))))
    m = F(lineas(meses, [v], 5, titulo_y="Préstamos"))
    i = max(range(1, 6), key=lambda k: v[k] - v[k - 1])
    return {"enunciado": enun("El gráfico muestra los libros prestados por la biblioteca cada mes.", m, ["¿En qué mes hubo más préstamos?",
            "¿Entre qué meses aumentaron más?", "¿Cuántos libros se prestaron en total?"]),
            "solucion": sol(f"{ro(meses[v.index(max(v))])} (${max(v)}$)", f"entre {ro(meses[i - 1] + ' y ' + meses[i])} (${v[i] - v[i - 1]}$ más)",
                            f"${ro(sum(v))}$"),
            "dificultad": "B" if dif == "B" else "M"}


PLANTILLAS = {
    "01": [x01_encuesta, x01_tipos, x01_diagrama],
    "02": [x02_estimar, x02_circular, x02_sesgo],
    "03": [x03_barras, x03_picto, x03_puntos],
    "04": [x04_acum, x04_pct, x04_hist],
    "09": [x09_enganoso, x09_elegir, x09_lineas],
}
