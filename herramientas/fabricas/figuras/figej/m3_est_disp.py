"""3M-EST-DISP · Medidas de dispersión: ejercicios con diagramas de puntos, de caja, gráficos de barras y tablas."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math
from fractions import Fraction as Q

import est as E
from comun import NOMBRES, enun, plantilla, ro, sol
from datos_comun import N, barras, cajon, expandir, puntos, tabla_tz


def dat_entero(r, k=5, n=(6, 12), var_entera=False):
    """Valores consecutivos con frecuencias, de media entera (y varianza entera si se pide)."""
    for _ in range(2000):
        x0 = r.randint(1, 8)
        xs = list(range(x0, x0 + k))
        fs = [r.randint(0, 4) for _ in xs]
        if fs[0] == 0 or fs[-1] == 0 or not (n[0] <= sum(fs) <= n[1]):
            continue
        mu = E.media(xs, fs)
        if mu.denominator != 1:
            continue
        if var_entera and E.varianza(xs, fs).denominator != 1:
            continue
        return xs, fs
    return None


def dm(xs, fs):
    mu = E.media(xs, fs)
    return Q(sum(f * abs(x - mu) for x, f in zip(xs, fs)), sum(fs))


def desv_txt(xs, fs):
    v = E.varianza(xs, fs)
    return f"\\sigma=\\sqrt{{{N(v)}}}\\approx{N(math.sqrt(v))}"


# ================================================================== 01 · Rango y rango intercuartílico
@plantilla("Rango y RIQ desde el diagrama de caja", "Calcula el rango y el rango intercuartílico de cada grupo.", habilidad="Resolver problemas")
def d01_caja(r, F, dif):
    cs = []
    for _ in range(2):
        mn = r.randint(1, 5)
        q1 = mn + r.randint(1, 4)
        q2 = q1 + r.randint(1, 3)
        q3 = q2 + r.randint(1, 4)
        cs.append((mn, q1, q2, q3, min(20, q3 + r.randint(1, 5))))
    m = F(cajon(cs, 0, 20, 2, nombres=["A", "B"], titulo="Tiempo (min)"))
    a, b = cs
    return {"enunciado": enun("Los diagramas de caja muestran los tiempos de dos grupos.", m, ["Calcula el rango y el rango intercuartílico de cada grupo.",
            "¿Qué grupo tiene el 50 % central más disperso?".replace("%", "\\%")]),
            "solucion": sol(f"A: rango ${ro(a[4] - a[0])}$, RIQ ${ro(a[3] - a[1])}$; B: rango ${ro(b[4] - b[0])}$, RIQ ${ro(b[3] - b[1])}$",
                            ro("A" if a[3] - a[1] > b[3] - b[1] else ("B" if b[3] - b[1] > a[3] - a[1] else "tienen el mismo RIQ"))), "dificultad": "M"}


@plantilla("Rango desde el diagrama de puntos", "Calcula el rango y el rango intercuartílico de los datos del gráfico.", habilidad="Resolver problemas")
def d01_puntos(r, F, dif):
    d = dat_entero(r, k=6, n=(8, 15))
    if not d:
        return None
    xs, fs = d
    m = F(puntos(xs, fs, "Goles por partido"))
    q1, _, q3 = E.cuartiles(expandir(xs, fs))
    return {"enunciado": enun("Observa el diagrama de puntos.", m, ["¿Cuál es el rango?", "Calcula el rango intercuartílico."]),
            "solucion": sol(f"${xs[-1]}-{xs[0]}={ro(xs[-1] - xs[0])}$", f"${N(q3)}-{N(q1)}={ro(N(q3 - q1))}$"), "dificultad": "M"}


@plantilla("Rango con un dato atípico", "Compara cómo afecta un dato atípico al rango y al rango intercuartílico.", habilidad="Argumentar")
def d01_atipico(r, F, dif):
    mn = r.randint(2, 4)
    q1, q2, q3 = mn + 2, mn + 4, mn + 6
    mx = q3 + r.randint(8, 11)
    m = F(cajon([(mn, q1, q2, q3, mx)], 0, 22, 2, titulo="Ingreso diario (miles de pesos)"))
    return {"enunciado": enun(f"El máximo (${mx}$) es un dato muy alejado del resto.", m, ["Calcula el rango y el RIQ.", "¿Qué medida representa mejor la dispersión del grupo? ¿Por qué?"]),
            "solucion": sol(f"rango ${ro(mx - mn)}$, RIQ ${ro(q3 - q1)}$", f"{ro('el RIQ')}: no lo afecta el dato atípico"), "dificultad": "M"}


# ================================================================== 02 · Desviación media
@plantilla("Desviación media desde el diagrama de puntos", "Calcula la media y la desviación media de los datos.", habilidad="Resolver problemas")
def d02_puntos(r, F, dif):
    d = dat_entero(r, k=5, n=(5, 10))
    if not d:
        return None
    xs, fs = d
    m = F(puntos(xs, fs, "Hermanos"))
    mu = E.media(xs, fs)
    return {"enunciado": enun("Calcula la media y la desviación media de los datos.", m),
            "solucion": f"$\\bar x={ro(N(mu))}$; $DM=\\dfrac{{\\sum f\\,|x-\\bar x|}}{{n}}={ro(N(dm(xs, fs)))}$", "dificultad": "M"}


@plantilla("Desviación media desde las barras", "Usa las frecuencias del gráfico para calcular la desviación media.", habilidad="Resolver problemas")
def d02_barras(r, F, dif):
    d = dat_entero(r, k=5, n=(8, 14))
    if not d:
        return None
    xs, fs = d
    m = F(barras([str(x) for x in xs], fs, 1, ty="Días", tx="Lluvia (mm)"))
    mu = E.media(xs, fs)
    return {"enunciado": enun("El gráfico muestra la lluvia registrada en varios días.", m, ["Calcula la media.", "Calcula la desviación media."]),
            "solucion": sol(f"${ro(N(mu))}$", f"${ro(N(dm(xs, fs)))}$"), "dificultad": "M"}


@plantilla("Detecta el error: desviaciones sin valor absoluto", "Explica por qué el resultado no puede ser correcto y corrígelo.", actividad="detecta_el_error", habilidad="Argumentar")
def d02_error(r, F, dif):
    d = dat_entero(r, k=5, n=(5, 10))
    if not d:
        return None
    xs, fs = d
    m = F(puntos(xs, fs, "Mascotas"))
    nom = r.choice(NOMBRES)
    return {"enunciado": enun(f"{nom} sumó las desviaciones $x-\\bar x$ de todos los datos y obtuvo $0$, así que dice que la desviación media es $0$.", m),
            "solucion": f"Las desviaciones con signo siempre suman $0$; hay que usar valor absoluto: $DM={ro(N(dm(xs, fs)))}$.", "dificultad": "M"}


# ================================================================== 03 · Varianza
@plantilla("Varianza desde el diagrama de puntos", "Calcula la varianza de los datos del gráfico.", habilidad="Resolver problemas")
def d03_puntos(r, F, dif):
    d = dat_entero(r, k=5, n=(5, 10))
    if not d:
        return None
    xs, fs = d
    m = F(puntos(xs, fs, "Libros leídos"))
    return {"enunciado": enun("Calcula la media y la varianza de los datos.", m),
            "solucion": f"$\\bar x={N(E.media(xs, fs))}$; $\\sigma^2=\\dfrac{{\\sum f(x-\\bar x)^2}}{{n}}={ro(N(E.varianza(xs, fs)))}$", "dificultad": "M"}


@plantilla("¿Cuál tiene mayor varianza?", "Compara la dispersión de los gráficos sin calcular y luego comprueba.", habilidad="Argumentar")
def d03_comparar(r, F, dif):
    xs = [3, 4, 5, 6, 7]
    fa = r.choice([[1, 2, 4, 2, 1], [0, 3, 4, 3, 0], [1, 1, 6, 1, 1]])
    fb = r.choice([[3, 1, 2, 1, 3], [3, 2, 0, 2, 3], [4, 1, 0, 1, 4]])
    if r.random() < 0.5:
        fa, fb, ga = fb, fa, "B"
    else:
        ga = "A"
    g1, g2 = puntos(xs, fa, "Grupo A"), puntos(xs, fb, "Grupo B")
    b1, b2 = g1.split("\n", 1)[1].rsplit("\n", 1)[0], g2.split("\n", 1)[1].rsplit("\n", 1)[0]
    m = F(E.tikz([b1, "\\begin{scope}[shift={(6,0)}]", b2, "\\end{scope}"]))
    va, vb = E.varianza(xs, fa), E.varianza(xs, fb)
    return {"enunciado": enun("Los dos grupos tienen la misma media.", m, ["Sin calcular, ¿qué grupo tiene mayor varianza? ¿Por qué?", "Calcula ambas varianzas."]),
            "solucion": sol(f"{ro('el grupo B' if ga == 'A' else 'el grupo A')}: sus datos están más lejos del centro", f"A: ${ro(N(va))}$; B: ${ro(N(vb))}$"), "dificultad": "M"}


@plantilla("Varianza desde la tabla", "Completa la tabla con las desviaciones al cuadrado y calcula la varianza.", habilidad="Representar")
def d03_tabla(r, F, dif):
    d = dat_entero(r, k=4, n=(6, 12))
    if not d:
        return None
    xs, fs = d
    m = F(tabla_tz(["$x$", "$f$", "$x-\\bar x$", "$f(x-\\bar x)^2$"], [[f"${x}$", f"${f}$", "", ""] for x, f in zip(xs, fs)], 1.95))
    mu = E.media(xs, fs)
    return {"enunciado": enun(f"La media de los datos es ${N(mu)}$. Completa la tabla y calcula la varianza.", m),
            "solucion": f"$\\sum f(x-\\bar x)^2={N(E.varianza(xs, fs) * sum(fs))}$; $\\sigma^2=\\dfrac{{{N(E.varianza(xs, fs) * sum(fs))}}}{{{sum(fs)}}}={ro(N(E.varianza(xs, fs)))}$",
            "dificultad": "M"}


# ================================================================== 04 · Desviación estándar
@plantilla("Desviación estándar desde el diagrama de puntos", "Calcula la desviación estándar de los datos.", habilidad="Resolver problemas")
def d04_puntos(r, F, dif):
    d = dat_entero(r, k=5, n=(5, 12))
    if not d:
        return None
    xs, fs = d
    m = F(puntos(xs, fs, "Horas de sueño extra"))
    return {"enunciado": enun("Calcula la desviación estándar de los datos.", m),
            "solucion": f"$\\bar x={N(E.media(xs, fs))}$, $\\sigma^2={N(E.varianza(xs, fs))}$, ${ro(desv_txt(xs, fs))}$", "dificultad": "M"}


@plantilla("Datos a menos de una desviación", "Cuenta cuántos datos están a menos de una desviación estándar de la media.", habilidad="Representar")
def d04_banda(r, F, dif):
    d = dat_entero(r, k=6, n=(10, 16), var_entera=True)
    if not d:
        return None
    xs, fs = d
    mu, s = E.media(xs, fs), math.sqrt(E.varianza(xs, fs))
    m = F(puntos(xs, fs, "Puntaje"))
    k = sum(f for x, f in zip(xs, fs) if abs(x - mu) < s)
    return {"enunciado": enun(f"Los datos tienen media ${N(mu)}$ y desviación estándar ${N(s)}$.", m, ["¿Entre qué valores está el intervalo $\\bar x\\pm\\sigma$?",
            "¿Cuántos datos hay estrictamente dentro de ese intervalo?"]),
            "solucion": sol(f"${ro(f'({N(mu - s)};{N(mu + s)})')}$", f"${ro(k)}$ de ${sum(fs)}$"), "dificultad": "M"}


@plantilla("Sumar una constante", "Explica qué pasa con la media y la desviación estándar al cambiar los datos.", habilidad="Argumentar")
def d04_cambio(r, F, dif):
    d = dat_entero(r, k=5, n=(5, 10))
    if not d:
        return None
    xs, fs = d
    c = r.choice([2, 3, 5])
    m = F(puntos(xs, fs, "Nota en décimas"))
    return {"enunciado": enun(f"La media de estos datos es ${N(E.media(xs, fs))}$ y la desviación estándar es $\\approx{N(math.sqrt(E.varianza(xs, fs)))}$. Si a cada dato se le suman ${c}$ unidades:", m,
            ["¿Cuál es la nueva media?", "¿Cuál es la nueva desviación estándar? ¿Por qué?"]),
            "solucion": sol(f"${ro(N(E.media(xs, fs) + c))}$", f"{ro('la misma')}: todos los datos se corren igual y sus distancias a la media no cambian"), "dificultad": "M"}


# ================================================================== 05 · Dispersión en tablas de frecuencia
@plantilla("Desviación estándar desde las barras", "Usa las frecuencias del gráfico para calcular la desviación estándar.", habilidad="Resolver problemas")
def d05_barras(r, F, dif):
    d = dat_entero(r, k=5, n=(10, 20))
    if not d:
        return None
    xs, fs = d
    m = F(barras([str(x) for x in xs], fs, 1, ty="Familias", tx="Integrantes"))
    return {"enunciado": enun("Calcula la media y la desviación estándar del número de integrantes.", m),
            "solucion": f"$\\bar x={ro(N(E.media(xs, fs)))}$; $\\sigma^2={N(E.varianza(xs, fs))}$; ${ro(desv_txt(xs, fs))}$", "dificultad": "A"}


@plantilla("Varianza con la tabla de frecuencias", "Calcula la varianza con la fórmula $\\sigma^2=\\dfrac{\\sum f x^2}{n}-\\bar x^2$.", habilidad="Resolver problemas")
def d05_tabla(r, F, dif):
    d = dat_entero(r, k=4, n=(8, 14))
    if not d:
        return None
    xs, fs = d
    m = F(tabla_tz(["$x$", "$f$", "$fx$", "$fx^2$"], [[f"${x}$", f"${f}$", f"${f * x}$", f"${f * x * x}$"] for x, f in zip(xs, fs)], 1.3))
    n, sx2 = sum(fs), sum(f * x * x for x, f in zip(xs, fs))
    mu = E.media(xs, fs)
    return {"enunciado": enun("Usa la tabla para calcular la varianza.", m),
            "solucion": f"$\\bar x=\\dfrac{{{sum(f * x for x, f in zip(xs, fs))}}}{{{n}}}={N(mu)}$; $\\sigma^2=\\dfrac{{{sx2}}}{{{n}}}-{N(mu)}^2={ro(N(E.varianza(xs, fs)))}$",
            "dificultad": "A"}


@plantilla("Dispersión desde el diagrama de puntos con frecuencias", "Calcula el rango, la varianza y la desviación estándar.", habilidad="Resolver problemas")
def d05_puntos(r, F, dif):
    d = dat_entero(r, k=4, n=(8, 14), var_entera=True)
    if not d:
        return None
    xs, fs = d
    m = F(puntos(xs, fs, "Atrasos en el mes"))
    return {"enunciado": enun("Observa el diagrama de puntos.", m, ["¿Cuál es el rango?", "Calcula la varianza y la desviación estándar."]),
            "solucion": sol(f"${ro(xs[-1] - xs[0])}$", f"$\\sigma^2={ro(N(E.varianza(xs, fs)))}$, $\\sigma={ro(N(math.sqrt(E.varianza(xs, fs))))}$"), "dificultad": "M"}


# ================================================================== 06 · Coeficiente de variación y comparación
@plantilla("Coeficiente de variación con la tabla", "Calcula el coeficiente de variación de cada grupo y compara.", habilidad="Argumentar")
def d06_tabla(r, F, dif):
    a = (r.choice([40, 50, 60]), r.choice([4, 5, 6]))
    b = (r.choice([150, 200, 250]), r.choice([10, 15, 20]))
    if Q(a[1], a[0]) == Q(b[1], b[0]):
        return None
    m = F(tabla_tz(["", "Media", "Desv. estándar"], [["Perros (kg)", f"${a[0]}$", f"${a[1]}$"], ["Caballos (kg)", f"${b[0]}$", f"${b[1]}$"]], 2.6))
    ca, cb = Q(100 * a[1], a[0]), Q(100 * b[1], b[0])
    return {"enunciado": enun("¿Qué grupo tiene masas más dispersas en términos relativos?", m),
            "solucion": f"$CV_{{\\text{{perros}}}}={N(ca, 1)}\\%$; $CV_{{\\text{{caballos}}}}={N(cb, 1)}\\%$: más dispersos {ro('los perros' if ca > cb else 'los caballos')}.", "dificultad": "M"}


@plantilla("Comparar dos cursos con barras", "Calcula media, desviación estándar y coeficiente de variación de cada curso.", habilidad="Argumentar")
def d06_barras(r, F, dif):
    import est_graficos as G
    xs = [4, 5, 6, 7]
    fa = r.choice([[1, 3, 3, 1], [2, 2, 2, 2], [0, 4, 4, 0]])
    fb = r.choice([[3, 1, 1, 3], [4, 0, 0, 4], [2, 1, 3, 2]])
    if E.varianza(xs, fa) == E.varianza(xs, fb):
        return None
    m = F(G.barras_dobles([str(x) for x in xs], fa, fb, 1, ("3° A", "3° B"), titulo_y="Estudiantes"))
    sa, sb = math.sqrt(E.varianza(xs, fa)), math.sqrt(E.varianza(xs, fb))
    ma, mb = E.media(xs, fa), E.media(xs, fb)
    return {"enunciado": enun("El gráfico compara las notas de dos cursos (barra izquierda: 3° A; derecha: 3° B).", m, ["Calcula la media y la desviación estándar de cada curso.",
            "¿Qué curso es más homogéneo?"]),
            "solucion": sol(f"3° A: $\\bar x={N(ma)}$, $\\sigma\\approx{N(sa)}$; 3° B: $\\bar x={N(mb)}$, $\\sigma\\approx{N(sb)}$", ro("3° A" if sa / float(ma) < sb / float(mb) else "3° B")),
            "dificultad": "A"}


@plantilla("Detecta el error: comparar desviaciones de escalas distintas", "Explica el error en la comparación y corrígelo.", actividad="detecta_el_error", habilidad="Argumentar")
def d06_error(r, F, dif):
    a = (r.choice([2, 3]), Q(r.choice([2, 3]), 10))
    b = (r.choice([60, 80]), r.choice([3, 4]))
    m = F(tabla_tz(["", "Media", "Desv. estándar"], [["Carga (h)", f"${N(a[0])}$", f"${N(a[1])}$"], ["Batería (g)", f"${b[0]}$", f"${b[1]}$"]], 2.6))
    nom = r.choice(NOMBRES)
    ca, cb = Q(100) * a[1] / a[0], Q(100 * b[1], b[0])
    return {"enunciado": enun(f"{nom} dice que el peso varía más que el tiempo de carga porque su desviación estándar es mayor.", m),
            "solucion": f"Las variables tienen unidades y tamaños distintos; se comparan con el CV: tiempo ${N(ca, 1)}\\%$, peso ${N(cb, 1)}\\%$. Varía más {ro('el tiempo' if ca > cb else 'el peso')}.",
            "dificultad": "A"}


# ================================================================== 07 · Decisiones con media y dispersión
@plantilla("¿A qué jugador elegir?", "Usa la media y la dispersión de los gráficos para decidir.", actividad="problema_rutinario", habilidad="Argumentar")
def d07_jugador(r, F, dif):
    xs = [2, 3, 4, 5, 6]
    fa = [0, 2, 6, 2, 0]
    fb = r.choice([[3, 1, 2, 1, 3], [4, 1, 0, 1, 4]])
    g1, g2 = puntos(xs, fa, "Ana: puntos por partido"), puntos(xs, fb, "Bea: puntos por partido")
    b1, b2 = g1.split("\n", 1)[1].rsplit("\n", 1)[0], g2.split("\n", 1)[1].rsplit("\n", 1)[0]
    m = F(E.tikz([b1, "\\begin{scope}[shift={(6,0)}]", b2, "\\end{scope}"]))
    return {"enunciado": enun("Las dos jugadoras tienen la misma media de puntos. Se necesita a la más regular para la final.", m, ["Calcula la desviación estándar de cada una.", "¿A quién elegir?"]),
            "solucion": sol(f"Ana: $\\approx{N(math.sqrt(E.varianza(xs, fa)))}$; Bea: $\\approx{N(math.sqrt(E.varianza(xs, fb)))}$", f"{ro('a Ana')}: tiene menor dispersión"),
            "dificultad": "M"}


PLANTILLAS = {
    "01": [d01_caja, d01_puntos, d01_atipico],
    "02": [d02_puntos, d02_barras, d02_error],
    "03": [d03_puntos, d03_comparar, d03_tabla],
    "04": [d04_puntos, d04_banda, d04_cambio],
    "05": [d05_barras, d05_tabla, d05_puntos],
    "06": [d06_tabla, d06_barras, d06_error],
    "07": [d07_jugador],
}
