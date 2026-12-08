"""1M-EST-DOS · Dos variables: ejercicios con tablas de doble entrada dibujadas, nubes de puntos y barras dobles."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from fractions import Fraction as Q

import est as E
from comun import NOMBRES, enun, plantilla, ro, sol
from datos_comun import N, tabla_tz

CASOS = [("Curso", ["1° A", "1° B"], "Deporte favorito", ["Fútbol", "Vóleibol", "Básquet"]),
         ("Nivel", ["1° medio", "2° medio"], "Transporte", ["Bus", "A pie", "Auto"]),
         ("Turno", ["Mañana", "Tarde"], "Taller", ["Música", "Robótica", "Teatro"]),
         ("Género", ["Mujeres", "Hombres"], "Lectura", ["Novela", "Cómic", "Ensayo"])]


def doble(r, mult=1, filas_tot=None):
    tf, fl, tc, cl = r.choice(CASOS)
    for _ in range(300):
        M = [[r.randint(2, 12) * mult for _ in cl] for _ in fl]
        if filas_tot is None or all(sum(f) in filas_tot for f in M):
            return tf, fl, tc, cl, M
    return None


def tabla_doble(fl, cl, M, totales=True, oculta=None):
    cab = [""] + cl + (["Total"] if totales else [])
    filas = []
    for i, f in enumerate(fl):
        fila = [f] + ["" if oculta == (i, j) else f"${v}$" for j, v in enumerate(M[i])]
        if totales:
            fila.append(f"${sum(M[i])}$")
        filas.append(fila)
    if totales:
        filas.append(["Total"] + [f"${sum(M[i][j] for i in range(len(fl)))}$" for j in range(len(cl))] + [f"${sum(map(sum, M))}$"])
    return tabla_tz(cab, filas, 1.75)


# ================================================================== 01 · Tabla de doble entrada
@plantilla("Leer una tabla de doble entrada", "Lee la tabla de doble entrada y responde.", habilidad="Representar")
def d01_leer(r, F, dif):
    tf, fl, tc, cl, M = doble(r)
    m = F(tabla_doble(fl, cl, M, totales=False))
    i, j = r.randrange(2), r.randrange(len(cl))
    col = sum(M[k][j] for k in range(2))
    return {"enunciado": enun(f"La tabla cruza «{tf.lower()}» con «{tc.lower()}».", m, [f"¿Cuántos de {fl[i]} eligieron {cl[j]}?",
            f"¿Cuántos eligieron {cl[j]} en total?", "¿Cuántas personas se encuestaron?"]),
            "solucion": sol(f"${ro(M[i][j])}$", f"${ro(col)}$", f"${ro(sum(map(sum, M)))}$"), "dificultad": "B"}


@plantilla("Celda que falta", "Usa los totales para encontrar el valor que falta en la tabla.", actividad="numero_que_falta", habilidad="Resolver problemas")
def d01_falta(r, F, dif):
    tf, fl, tc, cl, M = doble(r)
    i, j = r.randrange(2), r.randrange(len(cl))
    m = F(tabla_doble(fl, cl, M, oculta=(i, j)))
    return {"enunciado": enun("En la tabla falta un valor. Encuéntralo y explica cómo lo calculaste.", m),
            "solucion": f"Con el total de la fila: ${sum(M[i])}-{sum(M[i]) - M[i][j]}={ro(M[i][j])}$.", "dificultad": "B"}


@plantilla("Detecta el error: la suma de la tabla", "Revisa los totales de la tabla y explica el error.", actividad="detecta_el_error", habilidad="Argumentar")
def d01_error(r, F, dif):
    tf, fl, tc, cl, M = doble(r)
    m = F(tabla_doble(fl, cl, M))
    nom = r.choice(NOMBRES)
    mal = sum(map(sum, M)) + sum(M[0])
    return {"enunciado": enun(f"{nom} dice que en la encuesta participaron ${mal}$ personas: sumó toda la columna «Total» incluido el total de la fila «{fl[0]}» dos veces.", m,
            ["¿Cuántas personas participaron realmente?", "¿Qué número de la tabla lo muestra directamente?"]),
            "solucion": sol(f"${ro(sum(map(sum, M)))}$", f"{ro('la esquina inferior derecha')} (total general)"), "dificultad": "B"}


# ================================================================== 02 · Porcentajes en tablas de doble entrada
@plantilla("Porcentaje de una fila", "Calcula porcentajes respecto del total de una fila de la tabla.", habilidad="Resolver problemas")
def d02_fila(r, F, dif):
    d = doble(r, filas_tot=(20, 25, 40, 50))
    if not d:
        return None
    tf, fl, tc, cl, M = d
    m = F(tabla_doble(fl, cl, M))
    i, j = r.randrange(2), r.randrange(len(cl))
    return {"enunciado": enun(f"¿Qué porcentaje de {fl[i]} eligió {cl[j]}?", m),
            "solucion": f"$\\dfrac{{{M[i][j]}}}{{{sum(M[i])}}}\\cdot100={ro(N(Q(100 * M[i][j], sum(M[i]))) + '\\%')}$", "dificultad": "M"}


@plantilla("Porcentaje de fila o de columna", "Decide respecto de qué total se calcula cada porcentaje.", habilidad="Argumentar")
def d02_cual(r, F, dif):
    tf, fl, tc, cl, M = doble(r)
    m = F(tabla_doble(fl, cl, M))
    i, j = r.randrange(2), r.randrange(len(cl))
    col = sum(M[k][j] for k in range(2))
    return {"enunciado": enun("Observa la tabla.", m, [f"¿Qué porcentaje de {fl[i]} eligió {cl[j]}?", f"¿Qué porcentaje de los que eligieron {cl[j]} es de {fl[i]}?",
            "¿Por qué los resultados son distintos?"]),
            "solucion": sol(f"$\\dfrac{{{M[i][j]}}}{{{sum(M[i])}}}\\approx{ro(N(Q(100 * M[i][j], sum(M[i])), 1) + '\\%')}$",
                            f"$\\dfrac{{{M[i][j]}}}{{{col}}}\\approx{ro(N(Q(100 * M[i][j], col), 1) + '\\%')}$", f"se divide por {ro('totales distintos')} (fila y columna)"),
            "dificultad": "M"}


@plantilla("Comparar grupos con porcentajes", "Compara los dos grupos usando porcentajes y no cantidades.", habilidad="Argumentar")
def d02_comparar(r, F, dif):
    for _ in range(200):
        tf, fl, tc, cl, M = doble(r)
        j = r.randrange(len(cl))
        p0, p1 = Q(M[0][j], sum(M[0])), Q(M[1][j], sum(M[1]))
        if (M[0][j] > M[1][j]) != (p0 > p1) and p0 != p1:
            break
    else:
        return None
    m = F(tabla_doble(fl, cl, M))
    g = 0 if p0 > p1 else 1
    return {"enunciado": enun(f"¿En qué grupo es más popular {cl[j]}? Responde con porcentajes.", m),
            "solucion": f"{fl[0]}: $\\approx{N(100 * p0, 1)}\\%$; {fl[1]}: $\\approx{N(100 * p1, 1)}\\%$. Es más popular en {ro(fl[g])}, aunque tenga menos personas que lo eligieron.",
            "dificultad": "A"}


# ================================================================== 04 · Tendencia y relación entre variables
def nube_rel(r, tipo, n=10):
    pts = []
    for _ in range(n):
        x = r.randint(1, 10)
        if tipo == "positiva":
            y = x + r.randint(-1, 2)
        elif tipo == "negativa":
            y = 11 - x + r.randint(-2, 1)
        else:
            y = r.randint(1, 10)
        pts.append((x, max(0, min(11, y))))
    return pts


@plantilla("¿Qué relación muestra la nube?", "Describe la relación entre las variables de la nube de puntos.", habilidad="Representar")
def d04_relacion(r, F, dif):
    tipo = r.choice(["positiva", "negativa", "sin relación"])
    vs = {"positiva": ("Horas de estudio", "Nota (puntos)"), "negativa": ("Horas de pantalla", "Horas de sueño"), "sin relación": ("Número de calzado", "Nota (puntos)")}[tipo]
    m = F(E.nube(nube_rel(r, tipo), (0, 10), (0, 12), pasos=(2, 2), titulos=vs))
    desc = {"positiva": "cuando una aumenta, la otra tiende a aumentar", "negativa": "cuando una aumenta, la otra tiende a disminuir",
            "sin relación": "los puntos no siguen una tendencia"}[tipo]
    return {"enunciado": enun("Observa la nube de puntos.", m, ["¿La relación es positiva, negativa o no hay relación?", "Explica cómo lo ves en el gráfico."]),
            "solucion": sol(ro(tipo), desc), "dificultad": "B"}


@plantilla("Estimar con la línea de tendencia", "Usa la línea de tendencia para estimar un valor.", habilidad="Modelar")
def d04_estimar(r, F, dif):
    a = r.choice([2, 3, 4])
    b = r.choice([10, 20, 30])
    pts = [(x, a * x + b + r.choice([-4, -2, 0, 2, 4])) for x in range(1, 11)]
    x0 = r.choice([5, 6, 7, 8])
    m = F(E.nube(pts, (0, 12), (0, 80), pasos=(2, 10), titulos=("Semana", "Ventas"), recta=((0, b), (12, a * 12 + b))))
    return {"enunciado": enun("La línea segmentada es la tendencia de las ventas.", m, [f"Estima las ventas en la semana ${x0}$ con la línea.", "Estima las ventas en la semana $12$.",
            "¿La relación es positiva o negativa?"]),
            "solucion": sol(f"aprox. ${ro(a * x0 + b)}$", f"aprox. ${ro(a * 12 + b)}$", ro("positiva")), "dificultad": "M"}


# ================================================================== 06 · Problemas con dos variables
@plantilla("Problema con la tabla de doble entrada", "Resuelve el problema usando la tabla.", actividad="problema_rutinario", habilidad="Resolver problemas")
def d06_tabla(r, F, dif):
    tf, fl, tc, cl, M = doble(r)
    m = F(tabla_doble(fl, cl, M))
    j = r.randrange(len(cl))
    tot = sum(map(sum, M))
    col = sum(M[k][j] for k in range(2))
    return {"enunciado": enun(f"Se elige al azar a una persona de la encuesta.", m, [f"¿Cuál es la probabilidad de que haya elegido {cl[j]}?",
            f"Si es de {fl[0]}, ¿cuál es la probabilidad de que haya elegido {cl[j]}?"]),
            "solucion": sol(f"${ro(f'\\dfrac{{{col}}}{{{tot}}}')}$", f"${ro(f'\\dfrac{{{M[0][j]}}}{{{sum(M[0])}}}')}$"),
            "dificultad": "M"}


@plantilla("Dos grupos en una nube", "Compara los dos grupos de la nube de puntos.", actividad="problema_rutinario", habilidad="Argumentar")
def d06_nube(r, F, dif):
    p1 = [(x, x + r.randint(0, 2)) for x in r.sample(range(1, 11), 7)]
    p2 = [(x, x + r.randint(3, 5)) for x in r.sample(range(1, 9), 7)]
    m = F(E.nube(p1, (0, 12), (0, 14), pasos=(2, 2), titulos=("Horas de estudio", "Puntaje"), pts2=p2, ley=("Sin tutoría (círculo)", "Con tutoría (cuadrado)")))
    return {"enunciado": enun("La nube compara estudiantes con y sin tutoría.", m, ["¿Qué grupo tiende a tener más puntaje con las mismas horas de estudio?",
            "¿En ambos grupos la relación es positiva?"]),
            "solucion": sol(ro("con tutoría (cuadrados)"), f"{ro('sí')}: en ambos, a más horas, más puntaje"), "dificultad": "M"}


@plantilla("Detecta el error: relación y causa", "Explica por qué la conclusión no se deduce del gráfico.", actividad="detecta_el_error", habilidad="Argumentar")
def d06_causa(r, F, dif):
    pts = [(x, 2 * x + r.randint(-2, 2) + 4) for x in range(1, 11)]
    m = F(E.nube(pts, (0, 12), (0, 30), pasos=(2, 5), titulos=("Temperatura (°C)", "Helados vendidos")))
    nom = r.choice(NOMBRES)
    return {"enunciado": enun(f"{nom} concluye que vender más helados hace subir la temperatura, porque la nube muestra relación positiva.", m),
            "solucion": f"La nube muestra que las variables {ro('se relacionan')}, pero no cuál causa a cuál; aquí tiene sentido lo contrario: el calor aumenta las ventas.",
            "dificultad": "M"}


PLANTILLAS = {
    "01": [d01_leer, d01_falta, d01_error],
    "02": [d02_fila, d02_cual, d02_comparar],
    "04": [d04_relacion, d04_estimar],
    "06": [d06_tabla, d06_nube, d06_causa],
}
