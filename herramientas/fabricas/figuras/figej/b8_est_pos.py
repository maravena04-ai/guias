"""8B-EST-POS · Medidas de posición: ejercicios con diagramas de puntos, de caja y gráficos de barras."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from fractions import Fraction as Q

from comun import NOMBRES, enun, plantilla, ro, sol
from datos_comun import N, barras, cajon, expandir, puntos
from est import cuartiles, percentil


def dat(r, k=6, n=(11, 25)):
    for _ in range(300):
        x0 = r.randint(1, 5)
        xs = list(range(x0, x0 + k))
        fs = [r.randint(1, 5) for _ in xs]
        if n[0] <= sum(fs) <= n[1]:
            return xs, fs
    return None


def caja_dat(r, lo=0, hi=20):
    mn = r.randint(lo + 1, lo + 4)
    q1 = mn + r.randint(1, 4)
    q2 = q1 + r.randint(1, 3)
    q3 = q2 + r.randint(1, 4)
    mx = min(hi, q3 + r.randint(1, 5))
    return (mn, q1, q2, q3, mx)


# ================================================================== 01 · Cuartiles
@plantilla("Cuartiles desde un diagrama de puntos", "Ordena los datos del diagrama y calcula los cuartiles.", actividad="practica", habilidad="Resolver problemas")
def q01_puntos(r, F, dif):
    d = dat(r)
    if not d:
        return None
    xs, fs = d
    m = F(puntos(xs, fs, "Puntaje"))
    q1, q2, q3 = cuartiles(expandir(xs, fs))
    return {"enunciado": enun("Observa el diagrama de puntos.", m, ["¿Cuántos datos hay?", "Calcula $Q_1$, $Q_2$ y $Q_3$."]),
            "solucion": sol(f"${ro(sum(fs))}$", f"$Q_1={ro(N(q1))}$, $Q_2={ro(N(q2))}$, $Q_3={ro(N(q3))}$"), "dificultad": "M"}


@plantilla("Leer un diagrama de caja", "Lee en el diagrama de caja el mínimo, los cuartiles y el máximo.")
def q01_caja(r, F, dif):
    c = caja_dat(r)
    m = F(cajon([c], 0, 20, 2, titulo="Minutos de lectura diaria"))
    return {"enunciado": enun("Observa el diagrama de caja.", m, ["Escribe el mínimo, $Q_1$, la mediana, $Q_3$ y el máximo.", "¿Qué porcentaje de los datos está entre $Q_1$ y $Q_3$?"]),
            "solucion": sol(f"${ro(', '.join(map(str, c)))}$", ro("50\\%")), "dificultad": "B"}


@plantilla("Rango intercuartílico", "Calcula el rango intercuartílico de cada grupo y compáralos.", habilidad="Argumentar")
def q01_riq(r, F, dif):
    a, b = caja_dat(r), caja_dat(r)
    if a[3] - a[1] == b[3] - b[1]:
        return None
    m = F(cajon([a, b], 0, 20, 2, nombres=["A", "B"], titulo="Puntaje"))
    ra, rb = a[3] - a[1], b[3] - b[1]
    return {"enunciado": enun("Los diagramas muestran los puntajes de los grupos A y B.", m, ["Calcula el rango intercuartílico de cada grupo.",
            "¿Qué grupo tiene el $50\\%$ central más concentrado?"]),
            "solucion": sol(f"A: ${a[3]}-{a[1]}={ro(ra)}$; B: ${b[3]}-{b[1]}={ro(rb)}$", ro("A" if ra < rb else "B")), "dificultad": "M"}


# ================================================================== 02 · Percentiles
@plantilla("Percentil desde un diagrama de puntos", "Calcula el percentil pedido con los datos del diagrama.", actividad="practica", habilidad="Resolver problemas")
def q02_puntos(r, F, dif):
    d = dat(r, n=(19, 19)) or dat(r, n=(9, 9))
    if not d:
        return None
    xs, fs = d
    p = r.choice([10, 20, 30, 40, 60, 70, 80, 90])
    m = F(puntos(xs, fs, "Edad (años)"))
    v = percentil(expandir(xs, fs), p)
    n = sum(fs)
    return {"enunciado": enun(f"Calcula el percentil ${p}$ de los datos.", m),
            "solucion": f"Posición $\\dfrac{{{p}({n}+1)}}{{100}}={N(Q(p * (n + 1), 100))}$: $P_{{{p}}}={ro(N(v))}$.", "dificultad": "M"}


@plantilla("Interpretar un percentil", "Explica qué significa el percentil marcado en el gráfico.", habilidad="Argumentar")
def q02_interpreta(r, F, dif):
    p = r.choice([25, 75, 90])
    v = r.choice([120, 135, 150])
    m = F(cajon([(v - 30, v - 15 if p != 25 else v, v - 5, v if p == 75 else v + 10, v + 20)] if p != 90 else [(v - 40, v - 25, v - 15, v - 8, v + 5)],
                v - 50, v + 30, 10, titulo="Puntaje"))
    nom = r.choice(NOMBRES)
    return {"enunciado": enun(f"El puntaje de {nom} es ${v}$ y corresponde al percentil ${p}$ del grupo del diagrama.", m, [f"¿Qué porcentaje del grupo obtuvo ${v}$ puntos o menos?",
            "¿Qué porcentaje obtuvo más?"]),
            "solucion": sol(f"aprox. el ${ro(f'{p}\\%')}$", f"aprox. el ${ro(f'{100 - p}\\%')}$"), "dificultad": "B" if dif == "B" else "M"}


@plantilla("Percentil en un gráfico de barras", "Usa las frecuencias acumuladas del gráfico para encontrar el percentil.", habilidad="Resolver problemas")
def q02_barras(r, F, dif):
    xs = [1, 2, 3, 4, 5]
    for _ in range(100):
        fs = [r.randint(1, 8) * 2 for _ in xs]
        if sum(fs) in (20, 40):
            break
    else:
        return None
    m = F(barras([str(x) for x in xs], fs, 2, ty="Estudiantes", tx="Horas de deporte semanal"))
    p = r.choice([25, 50, 75])
    v = percentil(expandir(xs, fs), p)
    return {"enunciado": enun(f"Encuentra el percentil ${p}$ de las horas de deporte del gráfico.", m),
            "solucion": f"Con ${sum(fs)}$ datos ordenados, $P_{{{p}}}={ro(N(v))}$.", "dificultad": "A"}


# ================================================================== 03 · Posición en tablas de frecuencia
@plantilla("Mediana y cuartiles desde las barras", "Usa las frecuencias del gráfico para ubicar la mediana y los cuartiles.", habilidad="Resolver problemas")
def q03_barras(r, F, dif):
    d = dat(r, k=5, n=(15, 31))
    if not d:
        return None
    xs, fs = d
    m = F(barras([str(x) for x in xs], fs, 1, ty="Familias", tx="Integrantes"))
    q1, q2, q3 = cuartiles(expandir(xs, fs))
    return {"enunciado": enun("El gráfico muestra el número de integrantes de algunas familias.", m, ["¿Cuál es la mediana?", "¿Cuáles son $Q_1$ y $Q_3$?"]),
            "solucion": sol(f"${ro(N(q2))}$", f"$Q_1={ro(N(q1))}$, $Q_3={ro(N(q3))}$"), "dificultad": "M"}


@plantilla("Frecuencia acumulada y posición", "Usa la frecuencia acumulada para decidir en qué valor está el dato pedido.", habilidad="Resolver problemas")
def q03_pos(r, F, dif):
    d = dat(r, k=5, n=(20, 30))
    if not d:
        return None
    xs, fs = d
    m = F(barras([str(x) for x in xs], fs, 1, ty="Estudiantes", tx="Nota"))
    k = r.randint(3, sum(fs) - 2)
    acc = 0
    for x, f in zip(xs, fs):
        acc += f
        if acc >= k:
            v = x
            break
    return {"enunciado": enun(f"Si se ordenan las notas de menor a mayor, ¿qué nota ocupa el lugar ${k}$?", m),
            "solucion": f"Sumando frecuencias (acumuladas) se llega al lugar ${k}$ en la nota ${ro(v)}$.", "dificultad": "M"}


@plantilla("Detecta el error: la mediana en el eje", "Explica el error al leer la mediana y corrígelo.", actividad="detecta_el_error", habilidad="Argumentar")
def q03_error(r, F, dif):
    d = dat(r, k=5, n=(15, 25))
    if not d:
        return None
    xs, fs = d
    md = mediana_ = cuartiles(expandir(xs, fs))[1]
    mal = fs[len(fs) // 2]
    if mal == md:
        return None
    m = F(barras([str(x) for x in xs], fs, 1, ty="Personas", tx="Mascotas"))
    nom = r.choice(NOMBRES)
    return {"enunciado": enun(f"{nom} dice que la mediana es ${mal}$, la altura de la barra del medio del eje vertical.", m),
            "solucion": f"La mediana es un valor de la variable (eje horizontal), el del centro de los datos ordenados: ${ro(N(md))}$.", "dificultad": "M"}


# ================================================================== 06 · Gráficos: elección y manipulaciones
@plantilla("Eje que no parte en cero", "Explica cómo el gráfico exagera la diferencia y calcula la diferencia real.", actividad="detecta_el_error", habilidad="Argumentar")
def q06_eje(r, F, dif):
    base = r.choice([40, 50, 60])
    a, b = base + 2, base + r.choice([6, 8, 10])
    m = F(barras(["2025", "2026"], [a, b], 2, ty="Socios", vmin=base))
    return {"enunciado": enun("Un club publicó este gráfico diciendo que sus socios se multiplicaron.", m, ["¿Por qué el gráfico engaña?", "¿En qué porcentaje aumentaron realmente?"]),
            "solucion": sol(f"el eje vertical {ro(f'parte en {base}')}, no en $0$", f"de ${a}$ a ${b}$: ${ro(N(Q(100 * (b - a), a), 1) + '\\%')}$"), "dificultad": "M"}


@plantilla("¿Caja o barras?", "Decide qué gráfico conviene para la pregunta y justifica.", habilidad="Argumentar")
def q06_elegir(r, F, dif):
    a, b = caja_dat(r), caja_dat(r)
    m = F(cajon([a, b], 0, 20, 2, nombres=["7° A", "7° B"], titulo="Horas de pantalla semanal"))
    return {"enunciado": enun("El diagrama de caja compara dos cursos.", m, ["¿Qué curso tiene mayor mediana?", "¿Se puede saber con este gráfico cuántos estudiantes tiene cada curso?"]),
            "solucion": sol(ro("7° A" if a[2] > b[2] else ("7° B" if b[2] > a[2] else "tienen la misma")), f"{ro('no')}: el diagrama de caja muestra posiciones, no cantidades"),
            "dificultad": "M"}


@plantilla("Escalas distintas", "Compara los dos gráficos y explica por qué parecen distintos.", habilidad="Argumentar")
def q06_escalas(r, F, dif):
    import est
    import est_graficos as G
    vals = [r.choice([10, 12, 14]), r.choice([16, 18, 20])]
    g1 = G.barras(["Ene", "Feb"], vals, 4, titulo_y="Ventas")
    g2 = G.barras(["Ene", "Feb"], vals, 2, titulo_y="Ventas", vmin=vals[0] - 4)
    b1, b2 = g1.split("\n", 1)[1].rsplit("\n", 1)[0], g2.split("\n", 1)[1].rsplit("\n", 1)[0]
    m = F(est.tikz(["\\node[font=\\bfseries] at (0,4.6) {I};", b1, "\\begin{scope}[shift={(6.6,0)}]\\node[font=\\bfseries] at (0,4.6) {II};", b2, "\\end{scope}"], scale=0.75))
    return {"enunciado": enun("Los gráficos I y II muestran las mismas ventas.", m, ["¿Por qué en II la diferencia parece mayor?", "¿Cuál representa mejor la diferencia?"]),
            "solucion": sol(f"en II el eje {ro(f'parte en {vals[0] - 4}')}", f"{ro('el gráfico I')}, cuyo eje parte en $0$"), "dificultad": "M"}


PLANTILLAS = {
    "01": [q01_puntos, q01_caja, q01_riq],
    "02": [q02_puntos, q02_interpreta, q02_barras],
    "03": [q03_barras, q03_pos, q03_error],
    "06": [q06_eje, q06_elegir, q06_escalas],
}
