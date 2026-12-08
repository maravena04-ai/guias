"""1M-EST-AGRU · Datos agrupados en intervalos: ejercicios con histogramas, ojivas y tablas dibujadas."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from fractions import Fraction as Q

from comun import NOMBRES, enun, plantilla, ro, sol
from datos_comun import N, histograma, tabla_tz, tikz

TEMAS = [("Tiempo de traslado (min)", 0, 10), ("Estatura (cm)", 140, 5), ("Masa (kg)", 40, 5), ("Puntaje", 20, 10), ("Edad (años)", 20, 10)]


def grupos(r, k=None, n=None):
    tx, a0, w = r.choice(TEMAS)
    k = k or r.choice([4, 5])
    for _ in range(400):
        fs = [r.randint(1, 9) for _ in range(k)]
        if n is None or sum(fs) in n:
            return tx, a0, w, fs
    return tx, a0, w, fs


def lims(a0, w, k):
    return [a0 + w * i for i in range(k + 1)]


def marcas(a0, w, k):
    return [Q(2 * a0 + w * (2 * i + 1), 2) for i in range(k)]


def intervalo(a0, w, i):
    return f"[{a0 + w * i},{a0 + w * (i + 1)})"


def cuantil(a0, w, fs, pos):
    """Valor en la posición pos (p·n) por interpolación dentro del intervalo; devuelve (valor, i, F_anterior)."""
    acc = 0
    for i, f in enumerate(fs):
        if acc + f >= pos:
            return a0 + w * i + Q(pos - acc, f) * w, i, acc
        acc += f


def hist(r_, a0, w, fs, tx, pol=False):
    return histograma(lims(a0, w, len(fs)), fs, 2 if max(fs) > 6 else 1, tx=tx, poligono=pol)


def tabla_int(a0, w, fs, extra=None, faltan=()):
    cab = ["Intervalo", "$f$"] + ([extra[0]] if extra else [])
    filas = []
    for i, f in enumerate(fs):
        fila = [f"${intervalo(a0, w, i)}$", "" if i in faltan else f"${f}$"]
        if extra:
            fila.append(extra[1][i])
        filas.append(fila)
    return tabla_tz(cab, filas, 1.7)


# ================================================================== 01 · Intervalos, amplitud y marca de clase
@plantilla("Leer un histograma", "Lee en el histograma la amplitud, las marcas de clase y las frecuencias.", habilidad="Representar")
def a01_leer(r, F, dif):
    tx, a0, w, fs = grupos(r)
    m = F(hist(r, a0, w, fs, tx))
    i = r.randrange(len(fs))
    return {"enunciado": enun("Observa el histograma.", m, ["¿Cuál es la amplitud de los intervalos?", f"¿Cuál es la marca de clase del intervalo ${intervalo(a0, w, i)}$?",
            f"¿Cuántos datos hay en ese intervalo?"]),
            "solucion": sol(f"${ro(w)}$", f"${ro(N(marcas(a0, w, len(fs))[i]))}$", f"${ro(fs[i])}$"), "dificultad": "B"}


@plantilla("Marcas de clase en el polígono", "Escribe las marcas de clase donde se apoya el polígono de frecuencias.", habilidad="Representar")
def a01_poligono(r, F, dif):
    tx, a0, w, fs = grupos(r)
    m = F(hist(r, a0, w, fs, tx, pol=True))
    mc = marcas(a0, w, len(fs))
    return {"enunciado": enun("El polígono de frecuencias (línea con puntos) une puntos ubicados sobre las marcas de clase.", m,
            ["Escribe todas las marcas de clase.", "¿Cuántos datos hay en total?"]),
            "solucion": sol(f"${ro('; '.join(N(x) for x in mc))}$", f"${ro(sum(fs))}$"), "dificultad": "B" if dif == "B" else "M"}


@plantilla("Detecta el error: la marca de clase", "Explica el error y escribe la marca de clase correcta.", actividad="detecta_el_error", habilidad="Argumentar")
def a01_error(r, F, dif):
    tx, a0, w, fs = grupos(r)
    m = F(hist(r, a0, w, fs, tx))
    i = r.randrange(1, len(fs))
    nom = r.choice(NOMBRES)
    return {"enunciado": enun(f"{nom} dice que la marca de clase del intervalo ${intervalo(a0, w, i)}$ es ${a0 + w * i}$, porque es donde empieza la barra.", m),
            "solucion": f"La marca de clase es el punto medio del intervalo: $\\dfrac{{{a0 + w * i}+{a0 + w * (i + 1)}}}{{2}}={ro(N(marcas(a0, w, len(fs))[i]))}$.",
            "dificultad": "B"}


# ================================================================== 02 · Tabla de frecuencias con datos agrupados
@plantilla("Del histograma a la tabla", "Construye la tabla de frecuencias a partir del histograma.", habilidad="Representar")
def a02_tabla(r, F, dif):
    tx, a0, w, fs = grupos(r)
    m = F(hist(r, a0, w, fs, tx))
    i = r.randrange(1, len(fs))
    Fi = sum(fs[:i + 1])
    return {"enunciado": enun("Con el histograma, arma la tabla con frecuencia absoluta y acumulada.", m,
            [f"¿Cuál es la frecuencia acumulada del intervalo ${intervalo(a0, w, i)}$?", f"¿Cuántos datos son menores que ${a0 + w * (i + 1)}$?"]),
            "solucion": sol(f"$F={ro(Fi)}$", f"${ro(Fi)}$"), "dificultad": "B" if dif == "B" else "M"}


@plantilla("Porcentaje desde el histograma", "Calcula frecuencias relativas porcentuales con el histograma.", habilidad="Resolver problemas")
def a02_relativa(r, F, dif):
    tx, a0, w, fs = grupos(r, n=(20, 25, 40, 50))
    n = sum(fs)
    m = F(hist(r, a0, w, fs, tx))
    i = r.randrange(len(fs))
    j = r.randrange(1, len(fs))
    return {"enunciado": enun(f"El histograma muestra ${n}$ datos.", m, [f"¿Qué porcentaje de los datos está en ${intervalo(a0, w, i)}$?",
            f"¿Qué porcentaje es menor que ${a0 + w * j}$?"]),
            "solucion": sol(f"${ro(N(Q(100 * fs[i], n)) + '\\%')}$", f"${ro(N(Q(100 * sum(fs[:j]), n)) + '\\%')}$"), "dificultad": "M"}


@plantilla("Frecuencia que falta", "Encuentra la frecuencia que falta en la tabla.", actividad="numero_que_falta", habilidad="Resolver problemas")
def a02_falta(r, F, dif):
    tx, a0, w, fs = grupos(r)
    i = r.randrange(len(fs))
    m = F(tabla_int(a0, w, fs, faltan=(i,)))
    return {"enunciado": enun(f"La tabla resume ${sum(fs)}$ datos de «{tx.split(' (')[0].lower()}». ¿Qué frecuencia falta?", m),
            "solucion": f"${sum(fs)}-{sum(fs) - fs[i]}={ro(fs[i])}$", "dificultad": "B"}


# ================================================================== 03 · Media de datos agrupados
def suma_mf(a0, w, fs):
    mc = marcas(a0, w, len(fs))
    return "+".join(f"{N(x)}\\cdot{f}" for x, f in zip(mc, fs)), sum(x * f for x, f in zip(mc, fs))


@plantilla("Media desde el histograma", "Calcula la media de los datos agrupados con las marcas de clase.", habilidad="Resolver problemas")
def a03_hist(r, F, dif):
    tx, a0, w, fs = grupos(r, k=4)
    m = F(hist(r, a0, w, fs, tx))
    t, s = suma_mf(a0, w, fs)
    return {"enunciado": enun("Calcula la media de los datos del histograma.", m),
            "solucion": f"$\\bar x=\\dfrac{{{t}}}{{{sum(fs)}}}\\approx{ro(N(s / sum(fs)))}$", "dificultad": "M"}


@plantilla("Media desde la tabla", "Completa la columna de marcas de clase y calcula la media.", habilidad="Resolver problemas")
def a03_tabla(r, F, dif):
    tx, a0, w, fs = grupos(r)
    m = F(tabla_int(a0, w, fs, extra=("$m_i$", [""] * len(fs))))
    t, s = suma_mf(a0, w, fs)
    return {"enunciado": enun(f"La tabla resume datos de «{tx.split(' (')[0].lower()}». Completa las marcas de clase $m_i$ y calcula la media.", m),
            "solucion": f"$\\bar x=\\dfrac{{{t}}}{{{sum(fs)}}}\\approx{ro(N(s / sum(fs)))}$", "dificultad": "M"}


@plantilla("Detecta el error: media sin ponderar", "Explica el error en el cálculo de la media y corrígelo.", actividad="detecta_el_error", habilidad="Argumentar")
def a03_error(r, F, dif):
    tx, a0, w, fs = grupos(r, k=4)
    if len(set(fs)) == 1:
        return None
    m = F(hist(r, a0, w, fs, tx))
    mc = marcas(a0, w, len(fs))
    mal = sum(mc) / len(mc)
    t, s = suma_mf(a0, w, fs)
    if abs(mal - s / sum(fs)) < 0.05:
        return None
    nom = r.choice(NOMBRES)
    return {"enunciado": enun(f"{nom} calculó la media sumando las ${len(fs)}$ marcas de clase y dividiendo por ${len(fs)}$: obtuvo ${N(mal)}$.", m),
            "solucion": f"Cada marca debe multiplicarse por su frecuencia: $\\bar x=\\dfrac{{{t}}}{{{sum(fs)}}}\\approx{ro(N(s / sum(fs)))}$.", "dificultad": "M"}


# ================================================================== 04 · Moda y mediana de datos agrupados
@plantilla("Intervalo modal y mediano", "Identifica en el histograma el intervalo modal y el intervalo donde está la mediana.")
def a04_intervalos(r, F, dif):
    tx, a0, w, fs = grupos(r)
    if fs.count(max(fs)) > 1:
        return None
    m = F(hist(r, a0, w, fs, tx))
    n = sum(fs)
    _, i, _ = cuantil(a0, w, fs, Q(n, 2))
    im = fs.index(max(fs))
    return {"enunciado": enun("Observa el histograma.", m, ["¿Cuál es el intervalo modal?", "¿En qué intervalo está la mediana?"]),
            "solucion": sol(f"${ro(intervalo(a0, w, im))}$", f"$\\dfrac{{n}}{{2}}={N(Q(n, 2))}$: ${ro(intervalo(a0, w, i))}$"), "dificultad": "M"}


@plantilla("Mediana de datos agrupados", "Calcula la mediana con la fórmula de interpolación.", habilidad="Resolver problemas")
def a04_mediana(r, F, dif):
    tx, a0, w, fs = grupos(r)
    m = F(hist(r, a0, w, fs, tx))
    n = sum(fs)
    v, i, acc = cuantil(a0, w, fs, Q(n, 2))
    return {"enunciado": enun("Calcula la mediana de los datos del histograma.", m),
            "solucion": f"$\\dfrac{{n}}{{2}}={N(Q(n, 2))}$: intervalo ${intervalo(a0, w, i)}$; $Me={a0 + w * i}+\\dfrac{{{N(Q(n, 2))}-{acc}}}{{{fs[i]}}}\\cdot{w}\\approx{ro(N(v))}$",
            "dificultad": "A"}


@plantilla("Detecta el error: el intervalo mediano", "Explica el error y encuentra el intervalo correcto.", actividad="detecta_el_error", habilidad="Argumentar")
def a04_error(r, F, dif):
    tx, a0, w, fs = grupos(r, k=5)
    n = sum(fs)
    _, i, _ = cuantil(a0, w, fs, Q(n, 2))
    if i == 2:
        return None
    m = F(hist(r, a0, w, fs, tx))
    nom = r.choice(NOMBRES)
    return {"enunciado": enun(f"{nom} dice que la mediana está en ${intervalo(a0, w, 2)}$, porque es el intervalo del centro del eje.", m),
            "solucion": f"La mediana depende de las frecuencias, no de la posición en el eje: el dato central (lugar $\\tfrac{{{n}}}{{2}}$) está en ${ro(intervalo(a0, w, i))}$.",
            "dificultad": "M"}


# ================================================================== 05 · Cuartiles y percentiles de datos agrupados
@plantilla("Primer cuartil desde el histograma", "Calcula el cuartil pedido con la fórmula de interpolación.", habilidad="Resolver problemas")
def a05_cuartil(r, F, dif):
    tx, a0, w, fs = grupos(r, n=(20, 24, 28, 32, 36, 40))
    m = F(hist(r, a0, w, fs, tx))
    n = sum(fs)
    k = r.choice([1, 3])
    v, i, acc = cuantil(a0, w, fs, Q(k * n, 4))
    return {"enunciado": enun(f"Calcula $Q_{k}$ de los datos del histograma.", m),
            "solucion": f"$\\dfrac{{{k}n}}{{4}}={N(Q(k * n, 4))}$: intervalo ${intervalo(a0, w, i)}$; $Q_{k}={a0 + w * i}+\\dfrac{{{N(Q(k * n, 4))}-{acc}}}{{{fs[i]}}}\\cdot{w}\\approx{ro(N(v))}$",
            "dificultad": "A"}


@plantilla("Percentil desde la tabla", "Calcula el percentil pedido con los datos de la tabla.", habilidad="Resolver problemas")
def a05_percentil(r, F, dif):
    tx, a0, w, fs = grupos(r, n=(20, 25, 40, 50))
    n = sum(fs)
    p = r.choice([10, 20, 30, 40, 60, 70, 80, 90])
    v, i, acc = cuantil(a0, w, fs, Q(p * n, 100))
    acum = []
    s = 0
    for f in fs:
        s += f
        acum.append(f"${s}$")
    m = F(tabla_int(a0, w, fs, extra=("$F$", acum)))
    return {"enunciado": enun(f"Calcula el percentil ${p}$ de los datos de la tabla.", m),
            "solucion": f"$\\dfrac{{{p}\\cdot{n}}}{{100}}={N(Q(p * n, 100))}$: intervalo ${intervalo(a0, w, i)}$; $P_{{{p}}}\\approx{ro(N(v))}$", "dificultad": "A"}


def ojiva(a0, w, fs, tx):
    n = sum(fs)
    k = len(fs)
    W, H = 5.6, 3.2
    s = []
    for j in range(0, 101, 25):
        y = H * j / 100
        s.append(f"\\draw[gray!30, very thin] (0,{y:.2f}) -- ({W:.2f},{y:.2f}); \\node[left, font=\\small] at (0,{y:.2f}) {{${j}\\%$}};")
    for i in range(k + 1):
        x = W * i / k
        s.append(f"\\draw ({x:.2f},0.07) -- ({x:.2f},-0.07) node[below, font=\\small] {{${a0 + w * i}$}};")
    acc, pts = 0, [(0, 0)]
    for i, f in enumerate(fs):
        acc += f
        pts.append((W * (i + 1) / k, H * acc / n))
    s.append("\\draw[azul, line width=1.1pt] " + " -- ".join(f"({x:.2f},{y:.2f})" for x, y in pts) + ";")
    s += [f"\\fill[azul] ({x:.2f},{y:.2f}) circle (1.8pt);" for x, y in pts]
    s.append(f"\\draw[-latex] (0,0) -- ({W + 0.3:.2f},0) node[below left, yshift=-12pt, font=\\small] {{{tx}}};")
    s.append(f"\\draw[-latex] (0,0) -- (0,{H + 0.3:.2f}) node[above, font=\\small] {{Porcentaje acumulado}};")
    return tikz(s)


@plantilla("Leer una ojiva", "Lee en la ojiva los porcentajes acumulados pedidos.", habilidad="Representar")
def a05_ojiva(r, F, dif):
    tx, a0, w = r.choice(TEMAS)
    pcts = r.choice([[10, 25, 30, 25, 10], [5, 20, 25, 25, 25], [25, 25, 25, 15, 10], [10, 15, 25, 30, 20], [20, 30, 25, 15, 10]])
    fs = [p // 5 for p in pcts]
    m = F(ojiva(a0, w, fs, tx))
    j = r.randint(1, 4)
    acc = sum(pcts[:j])
    me = next(i for i in range(6) if sum(pcts[:i]) >= 50)
    exacta = sum(pcts[:me]) == 50
    return {"enunciado": enun("La ojiva muestra el porcentaje acumulado de los datos.", m, [f"¿Qué porcentaje de los datos es menor que ${a0 + w * j}$?",
            f"¿Qué porcentaje es mayor o igual que ${a0 + w * j}$?", "¿En qué intervalo está la mediana?"]),
            "solucion": sol(f"${ro(f'{acc}\\%')}$", f"${ro(f'{100 - acc}\\%')}$",
                            f"la ojiva llega a $50\\%$ " + (f"justo en ${ro(a0 + w * me)}$" if exacta else f"en ${ro(intervalo(a0, w, me - 1))}$")),
            "dificultad": "M"}


PLANTILLAS = {
    "01": [a01_leer, a01_poligono, a01_error],
    "02": [a02_tabla, a02_relativa, a02_falta],
    "03": [a03_hist, a03_tabla, a03_error],
    "04": [a04_intervalos, a04_mediana, a04_error],
    "05": [a05_cuartil, a05_percentil, a05_ojiva],
}
