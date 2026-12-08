"""7B-EST-MTC · Medidas de tendencia central: ejercicios que se responden leyendo un gráfico."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from fractions import Fraction as Q

from comun import NOMBRES, enun, plantilla, ro, sol
from datos_comun import N, barras, cajon, expandir, fr, media, mediana, puntos
from est import modas

TEMAS = [("Goles por partido", "partidos"), ("Hermanos por estudiante", "estudiantes"), ("Libros leídos en el mes", "estudiantes"),
         ("Horas de sueño", "personas"), ("Mascotas por familia", "familias")]


def dat(r, k=5, total=None, media_entera=False):
    for _ in range(400):
        x0 = r.choice([0, 1, 2, 3, 4, 5])
        xs = list(range(x0, x0 + k))
        fs = [r.randint(1, 6) for _ in xs]
        if total and sum(fs) != total:
            continue
        if media_entera and media(xs, fs).denominator != 1:
            continue
        if len(modas(expandir(xs, fs))[0]) == 1:
            return xs, fs
    return None


def tema(r):
    return r.choice(TEMAS)


# ================================================================== 01 · Media aritmética
@plantilla("Media desde un diagrama de puntos", "Calcula la media de los datos del diagrama de puntos.", actividad="practica", habilidad="Resolver problemas")
def m01_puntos(r, F, dif):
    d = dat(r, media_entera=True)
    if not d:
        return None
    xs, fs = d
    t, quien = tema(r)
    m = F(puntos(xs, fs, t))
    n = sum(fs)
    s = sum(x * f for x, f in zip(xs, fs))
    return {"enunciado": enun(f"Cada punto representa a uno de los {quien} encuestados.", m, ["¿Cuántos datos hay?", "Calcula la media."]),
            "solucion": sol(f"${ro(n)}$", f"$\\dfrac{{{s}}}{{{n}}}={ro(N(media(xs, fs)))}$"), "dificultad": "M"}


@plantilla("Media desde un gráfico de barras", "Lee las frecuencias en el gráfico y calcula la media.", actividad="practica", habilidad="Resolver problemas")
def m01_barras(r, F, dif):
    d = dat(r, k=4, media_entera=True)
    if not d:
        return None
    xs, fs = d
    t, quien = tema(r)
    m = F(barras([str(x) for x in xs], fs, 1, ty=quien.capitalize(), tx=t))
    s = sum(x * f for x, f in zip(xs, fs))
    return {"enunciado": enun("El gráfico muestra los resultados de una encuesta.", m, ["Calcula la media.", "¿La media es uno de los valores del gráfico?"]),
            "solucion": sol(f"$\\dfrac{{{' + '.join(f'{x}\\cdot{f}' for x, f in zip(xs, fs))}}}{{{sum(fs)}}}=\\dfrac{{{s}}}{{{sum(fs)}}}={ro(N(media(xs, fs)))}$",
                            ro("sí" if media(xs, fs) in xs else "no")), "dificultad": "M"}


@plantilla("El dato que falta para la media", "Encuentra la altura de la barra que falta usando la media dada.", actividad="numero_que_falta",
           habilidad="Resolver problemas")
def m01_falta(r, F, dif):
    notas = [4, 5, 6, 7]
    for _ in range(300):
        fs = [r.randint(1, 6) for _ in notas]
        if media(notas, fs).denominator == 1 or media(notas, fs) * 2 % 1 == 0:
            break
    k = r.randrange(4)
    m_ = media(notas, fs)
    vis = [f if i != k else 0 for i, f in enumerate(fs)]
    m = F(barras([str(x) for x in notas], vis, 1, ty="Estudiantes", tx="Nota"))
    return {"enunciado": enun(f"El gráfico muestra las notas de un grupo, pero falta la barra de la nota ${notas[k]}$. La media del grupo es ${N(m_)}$. "
                              f"¿Cuántos estudiantes obtuvieron un ${notas[k]}$?", m),
            "solucion": f"Si son $x$: $\\dfrac{{{sum(n * f for n, f in zip(notas, vis))}+{notas[k]}x}}{{{sum(vis)}+x}}={N(m_)}$, así que $x={ro(fs[k])}$.",
            "dificultad": "A"}


# ================================================================== 02 · Mediana
@plantilla("Mediana desde un diagrama de puntos", "Ordena los datos del diagrama y encuentra la mediana.", actividad="practica", habilidad="Resolver problemas")
def m02_puntos(r, F, dif):
    d = dat(r)
    if not d:
        return None
    xs, fs = d
    t, quien = tema(r)
    m = F(puntos(xs, fs, t))
    n = sum(fs)
    return {"enunciado": enun("Observa el diagrama de puntos.", m, ["¿Cuántos datos hay? ¿Es par o impar?", "¿En qué posición está la mediana?", "¿Cuál es la mediana?"]),
            "solucion": sol(f"${ro(n)}$, {'par' if n % 2 == 0 else 'impar'}",
                            f"posición ${ro(N(Q(n + 1, 2)))}$" + (" (promedio de dos datos)" if n % 2 == 0 else ""), f"${ro(N(mediana(expandir(xs, fs))))}$"),
            "dificultad": "M" if n % 2 == 0 else "B"}


@plantilla("Mediana desde un gráfico de barras", "Usa las frecuencias del gráfico para encontrar la mediana.", habilidad="Resolver problemas")
def m02_barras(r, F, dif):
    d = dat(r, k=4)
    if not d:
        return None
    xs, fs = d
    t, quien = tema(r)
    m = F(barras([str(x) for x in xs], fs, 1, ty=quien.capitalize(), tx=t))
    return {"enunciado": enun("Encuentra la mediana de los datos del gráfico.", m),
            "solucion": f"Hay ${sum(fs)}$ datos; ordenados, la mediana es ${ro(N(mediana(expandir(xs, fs))))}$.", "dificultad": "M"}


@plantilla("Detecta el error: mediana sin ordenar", "Explica el error al calcular la mediana y corrígelo.", actividad="detecta_el_error", habilidad="Argumentar")
def m02_error(r, F, dif):
    d = dat(r, k=5)
    if not d:
        return None
    xs, fs = d
    if sum(fs) % 2 == 0:
        return None
    t, quien = tema(r)
    m = F(puntos(xs, fs, t))
    nom = r.choice(NOMBRES)
    mal = xs[len(xs) // 2]
    bien = mediana(expandir(xs, fs))
    if mal == bien:
        return None
    return {"enunciado": enun(f"{nom} dice que la mediana es ${mal}$ porque es el valor del centro del eje.", m),
            "solucion": f"La mediana es el dato del centro de los datos ordenados, no del eje. Con ${sum(fs)}$ datos es el de la posición "
                        f"${(sum(fs) + 1) // 2}$: ${ro(N(bien))}$.", "dificultad": "M"}


# ================================================================== 03 · Moda
@plantilla("Moda en un gráfico de barras", "Lee la moda en el gráfico y explica qué significa.")
def m03_barras(r, F, dif):
    cats = r.sample(["Rojo", "Azul", "Verde", "Negro", "Blanco"], 4)
    vals = [2 * r.randint(1, 7) for _ in cats]
    if vals.count(max(vals)) > 1:
        return None
    m = F(barras(cats, vals, 2, ty="Estudiantes", tx="Color favorito"))
    return {"enunciado": enun("El gráfico muestra el color favorito de un curso.", m, ["¿Cuál es la moda?", "¿Se puede calcular la media de estos datos? ¿Por qué?"]),
            "solucion": sol(ro(cats[vals.index(max(vals))]), f"{ro('no')}: la variable es cualitativa (colores), no se pueden sumar"), "dificultad": "B"}


@plantilla("Moda en un diagrama de puntos", "Lee en el diagrama la moda y su frecuencia.")
def m03_puntos(r, F, dif):
    d = dat(r)
    if not d:
        return None
    xs, fs = d
    t, _ = tema(r)
    m = F(puntos(xs, fs, t))
    mo = modas(expandir(xs, fs))
    return {"enunciado": enun("Observa el diagrama de puntos.", m, ["¿Cuál es la moda?", "¿Cuántas veces se repite?"]),
            "solucion": sol(f"${ro(mo[0][0])}$", f"${ro(mo[1])}$ veces"), "dificultad": "B"}


@plantilla("Dos modas", "Decide si los datos tienen una o dos modas y justifica.", habilidad="Argumentar")
def m03_bimodal(r, F, dif):
    xs = list(range(1, 6))
    for _ in range(100):
        fs = [r.randint(1, 5) for _ in xs]
        mx = max(fs)
        if fs.count(mx) == 2:
            break
    else:
        return None
    m = F(puntos(xs, fs, "Puntaje"))
    mo = [x for x, f in zip(xs, fs) if f == mx]
    return {"enunciado": enun("¿Cuál es la moda de estos datos? Explica.", m),
            "solucion": f"Hay {ro('dos modas')}: ${ro(mo[0])}$ y ${ro(mo[1])}$, que se repiten ${mx}$ veces cada una (datos bimodales).", "dificultad": "M"}


# ================================================================== 04 · Rango
@plantilla("Rango desde un diagrama de puntos", "Calcula el rango de los datos del diagrama.", actividad="practica", habilidad="Resolver problemas")
def m04_puntos(r, F, dif):
    xs = sorted(r.sample(range(0, 15), 6))
    fs = [r.randint(1, 4) for _ in xs]
    m = F(puntos(xs, fs, "Puntos"))
    return {"enunciado": enun("Observa el diagrama.", m, ["¿Cuál es el dato mayor y el menor?", "Calcula el rango."]),
            "solucion": sol(f"${ro(xs[-1])}$ y ${ro(xs[0])}$", f"${xs[-1]}-{xs[0]}={ro(xs[-1] - xs[0])}$"), "dificultad": "B"}


@plantilla("Compara rangos", "Compara el rango de los dos cursos usando los diagramas de caja.", habilidad="Argumentar")
def m04_compara(r, F, dif):
    cajas = []
    for _ in range(2):
        mn = r.randint(2, 4)
        q1 = mn + r.randint(1, 2)
        q2 = q1 + r.randint(0, 1)
        q3 = q2 + r.randint(1, 2)
        mx = min(10, q3 + r.randint(1, 3))
        cajas.append((mn, q1, q2, q3, mx))
    if cajas[0][4] - cajas[0][0] == cajas[1][4] - cajas[1][0]:
        return None
    m = F(cajon(cajas, 0, 10, 1, nombres=["A", "B"], titulo="Puntaje"))
    ra, rb = cajas[0][4] - cajas[0][0], cajas[1][4] - cajas[1][0]
    return {"enunciado": enun("Los diagramas muestran los puntajes de los cursos A y B: los extremos de cada línea son el menor y el mayor puntaje.", m,
                              ["Calcula el rango de cada curso.", "¿Qué curso tiene los puntajes más dispersos?"]),
            "solucion": sol(f"A: ${ro(ra)}$; B: ${ro(rb)}$", ro("A" if ra > rb else "B")), "dificultad": "M"}


@plantilla("El dato que falta para un rango", "Encuentra qué valores puede tener el dato que falta para que el rango sea el indicado.", actividad="numero_que_falta",
           habilidad="Resolver problemas")
def m04_falta(r, F, dif):
    xs = sorted(r.sample(range(3, 12), 5))
    fs = [r.randint(1, 3) for _ in xs]
    rg = xs[-1] - xs[0] + r.choice([2, 3])
    m = F(puntos(xs, fs, "Edad (años)"))
    return {"enunciado": enun(f"Falta agregar una edad al diagrama. Con ella, el rango pasa a ser ${rg}$. ¿Qué edad puede ser?", m),
            "solucion": f"Debe ser menor que el mínimo o mayor que el máximo: ${ro(xs[-1] - rg)}$ o ${ro(xs[0] + rg)}$." if xs[-1] - rg >= 0 else
                        f"Debe ser mayor que el máximo: ${ro(xs[0] + rg)}$.", "dificultad": "A"}


# ================================================================== 06 · Datos atípicos y elección de la medida
@plantilla("Un dato atípico", "Identifica el dato atípico y explica cómo afecta a la media y a la mediana.", habilidad="Argumentar")
def m06_atipico(r, F, dif):
    xs = [2, 3, 4, 5]
    fs = [r.randint(2, 4) for _ in xs]
    at = r.choice([12, 14, 15])
    xs2, fs2 = xs + [at], fs + [1]
    m = F(puntos(xs2, fs2, "Horas de estudio semanal"))
    me_con, me_sin = media(xs2, fs2), media(xs, fs)
    return {"enunciado": enun("Observa el diagrama de puntos.", m, ["¿Cuál es el dato atípico?", "Calcula la media con y sin ese dato.",
            "¿Qué medida representa mejor al grupo, la media o la mediana?"]),
            "solucion": sol(f"${ro(at)}$", f"con: ${ro(N(me_con))}$; sin: ${ro(N(me_sin))}$", f"{ro('la mediana')} (${N(mediana(expandir(xs2, fs2)))}$): no la afecta el atípico"),
            "dificultad": "A" if dif == "A" else "M"}


@plantilla("¿Qué medida conviene?", "Decide qué medida de tendencia central conviene informar y justifica.", habilidad="Argumentar")
def m06_conviene(r, F, dif):
    sueldos = [5, 6, 7, 8]
    fs = [r.randint(2, 5) for _ in sueldos]
    jefe = r.choice([30, 40])
    m = F(puntos(sueldos + [jefe], fs + [1], "Sueldo (cientos de miles de pesos)"))
    me = media(sueldos + [jefe], fs + [1])
    md = mediana(expandir(sueldos + [jefe], fs + [1]))
    return {"enunciado": enun("El diagrama muestra los sueldos de una empresa pequeña.", m, ["Calcula la media y la mediana.", "¿Cuál describe mejor el sueldo típico?"]),
            "solucion": sol(f"media ${ro(N(me, 1))}$; mediana ${ro(N(md))}$", f"{ro('la mediana')}: el sueldo de ${jefe}$ sube la media"), "dificultad": "M"}


@plantilla("Detecta el error: el atípico y la moda", "Explica el error del razonamiento.", actividad="detecta_el_error", habilidad="Argumentar")
def m06_error(r, F, dif):
    xs = [1, 2, 3, 4]
    fs = [r.randint(2, 5) for _ in xs]
    if fs.count(max(fs)) > 1:
        return None
    at = r.choice([10, 11, 12])
    m = F(puntos(xs + [at], fs + [1], "Tiempo de traslado (min)"))
    nom = r.choice(NOMBRES)
    return {"enunciado": enun(f"{nom} dice que el dato ${at}$ hace que cambie la moda.", m),
            "solucion": f"Un dato que aparece una sola vez no cambia la moda: sigue siendo ${ro(xs[fs.index(max(fs))])}$ (la más repetida). "
                        "El atípico sí afecta a la media.", "dificultad": "M"}


# ================================================================== 07 · Comparar poblaciones y problemas
@plantilla("Compara dos cursos", "Compara los dos cursos con la media y el rango.", habilidad="Argumentar")
def m07_dos(r, F, dif):
    xs = [3, 4, 5, 6, 7]
    a = [r.randint(1, 5) for _ in xs]
    b = [r.randint(1, 5) for _ in xs]
    import datos_comun as DC
    import est_graficos as G
    m = F(G.barras_dobles([str(x) for x in xs], a, b, 1, ("Curso A", "Curso B"), titulo_y="Estudiantes"))
    ma, mb = media(xs, a), media(xs, b)
    if ma == mb:
        return None
    return {"enunciado": enun("El gráfico compara las notas de dos cursos (barras izquierdas: curso A; derechas: curso B).", m,
                              ["Calcula la media de cada curso.", "¿Qué curso tuvo mejor rendimiento según la media?"]),
            "solucion": sol(f"A: ${ro(N(ma, 2))}$; B: ${ro(N(mb, 2))}$", ro("A" if ma > mb else "B")), "dificultad": "M"}


@plantilla("Problema con la media", "Resuelve el problema usando el gráfico.", actividad="problema_rutinario", habilidad="Resolver problemas")
def m07_meta(r, F, dif):
    dias = ["L", "M", "Mi", "J"]
    vals = [r.choice([2, 3, 4, 5, 6]) * 1000 for _ in dias]
    meta = r.choice([4000, 5000])
    falta = meta * 5 - sum(vals)
    if falta <= 0:
        return None
    m = F(barras(dias, vals, 1000, ty="Pesos ahorrados", tx="Día"))
    return {"enunciado": enun(f"El gráfico muestra lo que ahorró un estudiante de lunes a jueves. ¿Cuánto debe ahorrar el viernes para que el promedio diario sea ${meta}$ pesos?", m),
            "solucion": f"En 5 días debe juntar $5\\cdot{meta}={meta * 5}$; ya tiene ${sum(vals)}$. Le faltan ${ro(falta)}$ pesos.", "dificultad": "M"}


@plantilla("Elige al deportista", "Usa las medidas de tendencia central para decidir y justifica.", actividad="problema_no_rutinario", habilidad="Argumentar")
def m07_elegir(r, F, dif):
    import est_graficos as G
    jug = ["P1", "P2", "P3", "P4", "P5"]
    a = [r.choice([2, 4, 6]) for _ in jug]
    b = [r.choice([0, 2, 8, 10]) for _ in jug]
    if max(b) - min(b) <= max(a) - min(a):
        return None
    m = F(G.barras_dobles(jug, a, b, 2, ("Ana", "Bea"), titulo_y="Puntos"))
    ma, mb = media(a), media(b)
    return {"enunciado": enun("El gráfico muestra los puntos de dos jugadoras en cinco partidos (barra izquierda: Ana; derecha: Bea).", m,
                              ["Calcula la media de cada una.", "¿Quién es más regular? ¿A quién elegirías y por qué?"]),
            "solucion": sol(f"Ana: ${ro(N(ma))}$; Bea: ${ro(N(mb))}$", f"{ro('Ana')} es más regular (sus puntos varían menos); la elección depende de si se busca regularidad o el mejor promedio"),
            "dificultad": "A"}


PLANTILLAS = {
    "01": [m01_puntos, m01_barras, m01_falta],
    "02": [m02_puntos, m02_barras, m02_error],
    "03": [m03_barras, m03_puntos, m03_bimodal],
    "04": [m04_puntos, m04_compara, m04_falta],
    "06": [m06_atipico, m06_conviene, m06_error],
    "07": [m07_dos, m07_meta, m07_elegir],
}
