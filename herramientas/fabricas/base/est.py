"""est.py · Herramientas comunes de las fábricas de Datos y Azar (eje EST, 7° básico a 4° medio).

- Formato: N (número con coma decimal y punto de miles), PC (porcentaje), FR (fracción irreducible), R / M (rojo).
- Datos: media, mediana, moda, cuartiles (método de la mediana de cada mitad, el de las fichas del docente),
  percentiles por posición (n+1)p/100 con interpolación, varianza y desviación estándar poblacional.
- tabla(): tabla en modo matemático ($\\begin{array}...$), que KaTeX muestra igual en la web y en la app.
- Gráficos en TikZ, calculados con los mismos datos del enunciado (el gráfico es el dato, como el plano
  cartesiano en Geometría): barras (simples, horizontales y dobles), circular, histograma con polígono,
  líneas, diagrama de puntos, diagrama de cajón (uno o varios), nube de puntos (uno o dos colores),
  diagrama de árbol, bastones de una distribución, tabla de Galton y curva normal con área sombreada.
- Contenido(...) es la misma clase de Álgebra y Geometría; registrar_catalogo() escribe en curriculo/datos.json."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import json
import math
import re
import os
import sys
from fractions import Fraction as Q

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from algebra_2m import Contenido  # noqa: E402,F401
from geo import RAIZ, Figuras, _f  # noqa: E402,F401
from mp import fr, num  # noqa: E402,F401

COLORES = ["azul", "naranjo", "verde", "morado", "turquesa", "rojo"]


# ------------------------------------------------------------------ formato
def N(v, k=2):
    """Número con coma decimal ({,}) y punto de miles ({.}), sin ceros sobrantes."""
    if isinstance(v, Q) and v.denominator == 1:
        v = int(v)
    v = round(float(v), k)
    if abs(v - round(v)) < 1e-9:
        return num(int(round(v)))
    neg = v < 0
    s = f"{abs(v):.{k}f}".rstrip("0")
    ent, fra = s.split(".")
    return ("-" if neg else "") + num(int(ent)) + "{,}" + fra


def PC(v, k=2):
    """Porcentaje: 12{,}5\\%."""
    return N(v, k) + "\\%"


def FR(q):
    """Fracción irreducible en LaTeX (\\dfrac)."""
    q = Q(q)
    if q.denominator == 1:
        return str(q.numerator)
    s = "-" if q < 0 else ""
    return f"{s}\\dfrac{{{abs(q.numerator)}}}{{{q.denominator}}}"


def R(t):
    if isinstance(t, int) and not isinstance(t, bool):
        t = N(t)
    return f"\\ro{{{t}}}"


def M(t):
    return "$" + R(t) + "$"


def lista(xs):
    """1, 2, 3 y 4 (en modo texto con cada número entre $)."""
    xs = [f"${N(x)}$" if not isinstance(x, str) else x for x in xs]
    return ", ".join(xs[:-1]) + " y " + xs[-1] if len(xs) > 1 else xs[0]


def datos_txt(xs):
    """Datos separados por punto y coma, cada uno en su fórmula para que la línea pueda cortarse: $3$; $5$; $7$."""
    return "; ".join(f"${N(x)}$" for x in xs)


# ------------------------------------------------------------------ medidas
def media(xs, fs=None):
    if fs is None:
        return Q(sum(Q(x) for x in xs), len(xs))
    return Q(sum(Q(x) * f for x, f in zip(xs, fs)), sum(fs))


def mediana(xs):
    s = sorted(Q(x) for x in xs)
    n = len(s)
    return s[n // 2] if n % 2 else (s[n // 2 - 1] + s[n // 2]) / 2


def modas(xs):
    from collections import Counter
    c = Counter(xs)
    m = max(c.values())
    return sorted(k for k, v in c.items() if v == m), m


def cuartiles(xs):
    """Q1, Q2, Q3 con la posición i(n+1)/4 e interpolación, el método de las fichas del docente."""
    return percentil(xs, 25), percentil(xs, 50), percentil(xs, 75)


def posicion(n, i, k):
    """Posición i(n+1)/k de la medida (Fraction)."""
    return Q(i * (n + 1), k)


def percentil(xs, p):
    """Percentil por la posición (n+1)p/100 con interpolación lineal (Fraction exacta)."""
    s = sorted(Q(x) for x in xs)
    n = len(s)
    pos = Q(n + 1) * Q(p) / 100
    if pos <= 1:
        return s[0]
    if pos >= n:
        return s[-1]
    k = int(pos)
    return s[k - 1] + (pos - k) * (s[k] - s[k - 1])


def expandir(xs, fs):
    out = []
    for x, f in zip(xs, fs):
        out += [x] * f
    return out


def varianza(xs, fs=None):
    """Varianza poblacional (se divide por n), la que usan las fichas y la PAES."""
    if fs is None:
        fs = [1] * len(xs)
    m = media(xs, fs)
    return Q(sum(f * (Q(x) - m) ** 2 for x, f in zip(xs, fs)), sum(fs))


def desv(xs, fs=None):
    return math.sqrt(varianza(xs, fs))


# ------------------------------------------------------------------ tablas
def tabla(cab, filas, cols=None, linea_total=False):
    """Tabla en modo matemático. cab y filas: textos (se envuelven en \\text{} si no empiezan con $ o \\).
    linea_total: separa la última fila con una línea."""
    def celda(x):
        if isinstance(x, (int, float, Q)):
            return N(x)
        x = str(x)
        if x.startswith("$") and x.endswith("$"):
            return x[1:-1]
        if re.search(r"[A-Za-záéíóúñÁÉÍÓÚÑ]", re.sub(r"\\[A-Za-z]+", "", x)) and not x.startswith("\\text"):
            return f"\\text{{{x}}}"
        return x
    k = len(cab)
    cols = cols or "|" + "|".join("c" * k) + "|"
    out = ["\\begin{array}{" + cols + "}\\hline ", " & ".join(celda(c) for c in cab) + "\\\\\\hline "]
    for i, f in enumerate(filas):
        sep = "\\\\\\hline " if (i == len(filas) - 1 or (linea_total and i == len(filas) - 2)) else "\\\\"
        fila = " & ".join(celda(c) for c in f)
        out.append(("{}" + fila if fila.startswith("[") else fila) + sep)
    return " $" + "".join(out) + "\\end{array}$"


def tabla_frec(xs, fs, nombre="x_i", extra=(), total=True):
    """Tabla de frecuencias con columnas extra: 'F' (acumulada), 'fr', 'fr%', 'Fr', 'Fr%'; los valores van en blanco
    si extra trae ('fr', None)."""
    n = sum(fs)
    cab = [f"${nombre}$", "$f_i$"]
    cols = [list(xs), list(fs)]
    acum = 0
    F = []
    for f in fs:
        acum += f
        F.append(acum)
    calc = {"F": ("$F_i$", F), "fr": ("$fr_i$", [N(Q(f, n), 3) for f in fs]),
            "fr%": ("$fr_i\\%$", [PC(Q(100 * f, n)) for f in fs]),
            "Fr%": ("$Fr_i\\%$", [PC(Q(100 * a, n)) for a in F])}
    for e in extra:
        c, v = calc[e]
        cab.append(c)
        cols.append(v)
    filas = [list(r) for r in zip(*cols)]
    if total:
        filas.append(["Total", n] + [""] * len(extra))
    return tabla(cab, filas, linea_total=total)


# ------------------------------------------------------------------ gráficos
def tikz(cuerpo, scale=1):
    if isinstance(cuerpo, (list, tuple)):
        cuerpo = "\n".join("  " + c for c in cuerpo)
    return f"\\begin{{tikzpicture}}[geo, scale={_f(scale)}, font=\\footnotesize]\n{cuerpo}\n\\end{{tikzpicture}}"


def paso_eje(vmax, marcas=6):
    """Paso 'redondo' para el eje vertical (1, 2, 5, 10, 20, 25, 50, ...)."""
    for p in (1, 2, 5, 10, 20, 25, 50, 100, 200, 250, 500, 1000, 2000, 2500, 5000, 10000):
        if vmax / p <= marcas:
            return p
    return 10 ** int(math.log10(vmax))


def _eje_y(vmax, alto, paso=None, titulo=None, x0=0, ancho=6, rejilla=True, fmt=N):
    paso = paso or paso_eje(vmax)
    top = math.ceil(vmax / paso) * paso
    k = alto / top
    s = []
    v = 0
    while v <= top + 1e-9:
        y = v * k
        if rejilla and v:
            s.append(f"\\draw[gray!30, very thin] ({_f(x0)},{_f(y)}) -- ({_f(x0 + ancho)},{_f(y)});")
        s.append(f"\\draw ({_f(x0 - 0.07)},{_f(y)}) -- ({_f(x0)},{_f(y)}) node[left, inner sep=2pt] {{${fmt(v)}$}};")
        v += paso
    s.append(f"\\draw[-{{Latex[length=1.8mm]}}] ({_f(x0)},0) -- ({_f(x0)},{_f(alto + 0.4)});")
    if titulo:
        s.append(f"\\node[above, inner sep=2pt] at ({_f(x0)},{_f(alto + 0.4)}) {{{titulo}}};")
    return k, s


def barras(cats, vals, titulo_y="Frecuencia", titulo_x=None, ancho=6.0, alto=3.6, paso=None, color="azul",
           etiquetas=False, rotar=False, vmax=None):
    """Gráfico de barras verticales. cats: rótulos (texto); vals: alturas."""
    n = len(cats)
    k, s = _eje_y(vmax or max(vals), alto, paso, titulo_y, ancho=ancho)
    w = ancho / n
    for i, (c, v) in enumerate(zip(cats, vals)):
        x = w * i + w * 0.2
        s.append(f"\\fill[{color}!55, draw={color}!80!black] ({_f(x)},0) rectangle ({_f(x + w * 0.6)},{_f(v * k)});")
        if etiquetas:
            s.append(f"\\node[above, inner sep=1pt] at ({_f(x + w * 0.3)},{_f(v * k)}) {{${N(v)}$}};")
        rot = ", rotate=35, anchor=north east" if rotar else ", below"
        s.append(f"\\node[inner sep=2pt{rot}] at ({_f(x + w * 0.3)},0) {{{c}}};")
    s.append(f"\\draw[-{{Latex[length=1.8mm]}}] (0,0) -- ({_f(ancho + 0.3)},0);")
    if titulo_x:
        s.append(f"\\node[below, inner sep=2pt] at ({_f(ancho / 2)},{-0.9 if rotar else -0.45}) {{{titulo_x}}};")
    return tikz(s)


def barras_h(cats, vals, titulo_x="Frecuencia", ancho=5.5, alto=3.2, paso=None, color="verde"):
    n = len(cats)
    paso = paso or paso_eje(max(vals))
    top = math.ceil(max(vals) / paso) * paso
    k = ancho / top
    h = alto / n
    s = []
    v = 0
    while v <= top + 1e-9:
        x = v * k
        if v:
            s.append(f"\\draw[gray!30, very thin] ({_f(x)},0) -- ({_f(x)},{_f(alto)});")
        s.append(f"\\draw ({_f(x)},-0.07) -- ({_f(x)},0) node[below, inner sep=2pt] {{${N(v)}$}};")
        v += paso
    for i, (c, v) in enumerate(zip(cats, vals)):
        y = alto - h * (i + 1) + h * 0.2
        s.append(f"\\fill[{color}!55, draw={color}!80!black] (0,{_f(y)}) rectangle ({_f(v * k)},{_f(y + h * 0.6)});")
        s.append(f"\\node[left, inner sep=2pt] at (0,{_f(y + h * 0.3)}) {{{c}}};")
    s.append(f"\\draw[-{{Latex[length=1.8mm]}}] (0,0) -- ({_f(ancho + 0.3)},0) node[right] {{{titulo_x}}};")
    s.append(f"\\draw (0,0) -- (0,{_f(alto)});")
    return tikz(s)


def barras_dobles(cats, v1, v2, ley=("Grupo 1", "Grupo 2"), titulo_y="Frecuencia", ancho=6.0, alto=3.4, paso=None):
    n = len(cats)
    k, s = _eje_y(max(v1 + v2), alto, paso, titulo_y, ancho=ancho)
    w = ancho / n
    for i, c in enumerate(cats):
        x = w * i + w * 0.15
        s.append(f"\\fill[azul!55, draw=azul!80!black] ({_f(x)},0) rectangle ({_f(x + w * 0.35)},{_f(v1[i] * k)});")
        s.append(f"\\fill[naranjo!55, draw=naranjo!80!black] ({_f(x + w * 0.35)},0) rectangle ({_f(x + w * 0.7)},{_f(v2[i] * k)});")
        s.append(f"\\node[below, inner sep=2pt] at ({_f(x + w * 0.35)},0) {{{c}}};")
    s.append(f"\\draw[-{{Latex[length=1.8mm]}}] (0,0) -- ({_f(ancho + 0.3)},0);")
    s.append(f"\\fill[azul!55] ({_f(ancho - 1.9)},{_f(alto + 0.3)}) rectangle +(0.25,0.2); "
             f"\\node[right] at ({_f(ancho - 1.6)},{_f(alto + 0.4)}) {{{ley[0]}}};")
    s.append(f"\\fill[naranjo!55] ({_f(ancho - 1.9)},{_f(alto - 0.05)}) rectangle +(0.25,0.2); "
             f"\\node[right] at ({_f(ancho - 1.6)},{_f(alto + 0.05)}) {{{ley[1]}}};")
    return tikz(s)


def circular(cats, vals, radio=1.5, mostrar="pct", grados=False):
    """Gráfico circular. vals: frecuencias (se convierten a porcentaje). mostrar: 'pct', 'val' o None.
    Los rótulos de categoría van en una leyenda a la derecha."""
    tot = sum(vals)
    s = []
    a = 90.0
    for i, (c, v) in enumerate(zip(cats, vals)):
        ang = 360.0 * v / tot
        col = COLORES[i % len(COLORES)]
        if ang >= 359.99:
            s.append(f"\\fill[{col}!50, draw=white, line width=0.8pt] (0,0) circle ({_f(radio)});")
        else:
            s.append(f"\\fill[{col}!50, draw=white, line width=0.8pt] (0,0) -- ({_f(a)}:{_f(radio)}) "
                     f"arc[start angle={_f(a)}, end angle={_f(a - ang)}, radius={_f(radio)}] -- cycle;")
        m = a - ang / 2
        if mostrar and ang > 14:
            t = PC(Q(100 * v, tot), 1) if mostrar == "pct" else (N(ang, 1) + "^\\circ" if grados else N(v))
            s.append(f"\\node at ({_f(m)}:{_f(radio * 0.62)}) {{${t}$}};")
        y = radio - 0.45 * i
        s.append(f"\\fill[{col}!50] ({_f(radio + 0.5)},{_f(y - 0.1)}) rectangle +(0.25,0.22); "
                 f"\\node[right] at ({_f(radio + 0.8)},{_f(y)}) {{{c}}};")
        a -= ang
    s.append(f"\\draw[line width=0.6pt] (0,0) circle ({_f(radio)});")
    return tikz(s)


def histograma(lims, fs, titulo_x="", titulo_y="Frecuencia", poligono=False, solo_poligono=False, ancho=6.0,
               alto=3.4, paso=None, ojiva=False):
    """lims: [l0, l1, ..., lk] límites de los k intervalos (de igual amplitud); fs: k frecuencias.
    ojiva: dibuja el polígono de frecuencias acumuladas (fs se acumulan)."""
    k_ = len(fs)
    vals = fs
    if ojiva:
        vals, a = [], 0
        for f in fs:
            a += f
            vals.append(a)
    k, s = _eje_y(max(vals), alto, paso, titulo_y, ancho=ancho)
    w = ancho / (k_ + 1)
    x0 = w / 2
    for i, l in enumerate(lims):
        s.append(f"\\node[below, inner sep=2pt] at ({_f(x0 + w * i)},0) {{${N(l)}$}};")
    if not solo_poligono and not ojiva:
        for i, f in enumerate(fs):
            s.append(f"\\fill[azul!45, draw=azul!80!black] ({_f(x0 + w * i)},0) rectangle ({_f(x0 + w * (i + 1))},{_f(f * k)});")
    if poligono or solo_poligono:
        pts = [(x0 - w / 2, 0)] + [(x0 + w * (i + 0.5), f * k) for i, f in enumerate(fs)] + [(x0 + w * (k_ + 0.5), 0)]
        s.append("\\draw[rojo, line width=1pt] " + " -- ".join(f"({_f(x)},{_f(y)})" for x, y in pts) + ";")
        s += [f"\\fill[rojo] ({_f(x)},{_f(y)}) circle (1.6pt);" for x, y in pts[1:-1]]
    if ojiva:
        pts = [(x0, 0)] + [(x0 + w * (i + 1), v * k) for i, v in enumerate(vals)]
        s.append("\\draw[verde!70!black, line width=1pt] " + " -- ".join(f"({_f(x)},{_f(y)})" for x, y in pts) + ";")
        s += [f"\\fill[verde!70!black] ({_f(x)},{_f(y)}) circle (1.6pt);" for x, y in pts]
    s.append(f"\\draw[-{{Latex[length=1.8mm]}}] (0,0) -- ({_f(ancho + 0.3)},0);")
    if titulo_x:
        s.append(f"\\node[below, inner sep=2pt] at ({_f(ancho / 2)},-0.45) {{{titulo_x}}};")
    return tikz(s)


def lineas(cats, vals, titulo_y="", ancho=6.0, alto=3.2, paso=None, series=None, ley=None, vmin=0):
    """Gráfico de líneas. series: lista de listas de valores (varias líneas); si no, vals."""
    series = series or [vals]
    vmax = max(max(v) for v in series)
    k, s = _eje_y(vmax - vmin, alto, paso, titulo_y, ancho=ancho, fmt=lambda v: N(v + vmin))
    n = len(cats)
    w = ancho / n
    for i, c in enumerate(cats):
        s.append(f"\\node[below, inner sep=2pt] at ({_f(w * (i + 0.5))},0) {{{c}}};")
    for j, vs in enumerate(series):
        col = ["rojo", "azul", "verde"][j % 3]
        pts = [(w * (i + 0.5), (v - vmin) * k) for i, v in enumerate(vs)]
        s.append(f"\\draw[{col}, line width=1pt] " + " -- ".join(f"({_f(x)},{_f(y)})" for x, y in pts) + ";")
        s += [f"\\fill[{col}] ({_f(x)},{_f(y)}) circle (1.7pt);" for x, y in pts]
        if ley:
            s.append(f"\\draw[{col}, line width=1pt] ({_f(ancho - 1.9)},{_f(alto + 0.45 - 0.4 * j)}) -- +(0.35,0) "
                     f"node[right, black] {{{ley[j]}}};")
    s.append(f"\\draw[-{{Latex[length=1.8mm]}}] (0,0) -- ({_f(ancho + 0.3)},0);")
    return tikz(s)


def puntos(vals, fs, ancho=6.0, titulo=""):
    """Diagrama de puntos: una columna de puntos sobre cada valor."""
    n = len(vals)
    w = ancho / n
    s = [f"\\draw[-{{Latex[length=1.8mm]}}] (0,0) -- ({_f(ancho + 0.3)},0);"]
    for i, (v, f) in enumerate(zip(vals, fs)):
        x = w * (i + 0.5)
        s.append(f"\\draw ({_f(x)},0.07) -- ({_f(x)},-0.07) node[below, inner sep=2pt] {{${N(v)}$}};")
        for j in range(f):
            s.append(f"\\fill[azul] ({_f(x)},{_f(0.25 + 0.28 * j)}) circle (0.11);")
    if titulo:
        s.append(f"\\node[below, inner sep=2pt] at ({_f(ancho / 2)},-0.45) {{{titulo}}};")
    return tikz(s)


def cajon(cajas, lo, hi, paso, ancho=6.5, nombres=None, titulo=""):
    """Diagramas de cajón horizontales sobre un mismo eje. cajas: [(min, Q1, Q2, Q3, max)]."""
    k = ancho / (hi - lo)
    X = lambda v: (float(v) - lo) * k  # noqa: E731
    s = [f"\\draw (0,0) -- ({_f(ancho)},0);"]
    v = lo
    while v <= hi + 1e-9:
        s.append(f"\\draw ({_f(X(v))},0.07) -- ({_f(X(v))},-0.07) node[below, inner sep=2pt] {{${N(v)}$}};")
        v += paso
    for j, (mn, q1, q2, q3, mx) in enumerate(cajas):
        y = 0.75 + 0.95 * (len(cajas) - 1 - j)
        col = ["azul", "naranjo", "verde"][j % 3]
        s.append(f"\\draw ({_f(X(mn))},{_f(y)}) -- ({_f(X(q1))},{_f(y)}) ({_f(X(q3))},{_f(y)}) -- ({_f(X(mx))},{_f(y)});")
        s.append(f"\\draw ({_f(X(mn))},{_f(y - 0.15)}) -- ({_f(X(mn))},{_f(y + 0.15)}) ({_f(X(mx))},{_f(y - 0.15)}) -- ({_f(X(mx))},{_f(y + 0.15)});")
        s.append(f"\\draw[fill={col}!35] ({_f(X(q1))},{_f(y - 0.3)}) rectangle ({_f(X(q3))},{_f(y + 0.3)});")
        s.append(f"\\draw[line width=1.3pt] ({_f(X(q2))},{_f(y - 0.3)}) -- ({_f(X(q2))},{_f(y + 0.3)});")
        if nombres:
            s.append(f"\\node[left, inner sep=3pt] at (0,{_f(y)}) {{{nombres[j]}}};")
    if titulo:
        s.append(f"\\node[below, inner sep=2pt] at ({_f(ancho / 2)},-0.45) {{{titulo}}};")
    return tikz(s)


def nube(pts, xr, yr, pasos=(1, 1), titulos=("", ""), pts2=None, recta=None, ancho=5.5, alto=3.8, ley=None):
    """Nube de puntos. xr, yr: (min, max) de los ejes; pts2: segundo grupo (otro color); recta: ((x1,y1),(x2,y2))."""
    kx = ancho / (xr[1] - xr[0])
    ky = alto / (yr[1] - yr[0])
    X = lambda v: (float(v) - xr[0]) * kx  # noqa: E731
    Y = lambda v: (float(v) - yr[0]) * ky  # noqa: E731
    s = []
    v = xr[0]
    while v <= xr[1] + 1e-9:
        s.append(f"\\draw[gray!25, very thin] ({_f(X(v))},0) -- ({_f(X(v))},{_f(alto)});")
        s.append(f"\\node[below, inner sep=2pt] at ({_f(X(v))},0) {{${N(v)}$}};")
        v += pasos[0]
    v = yr[0]
    while v <= yr[1] + 1e-9:
        s.append(f"\\draw[gray!25, very thin] (0,{_f(Y(v))}) -- ({_f(ancho)},{_f(Y(v))});")
        s.append(f"\\node[left, inner sep=2pt] at (0,{_f(Y(v))}) {{${N(v)}$}};")
        v += pasos[1]
    s.append(f"\\draw[-{{Latex[length=1.8mm]}}] (0,0) -- ({_f(ancho + 0.3)},0) node[below left, inner sep=1pt, yshift=-12pt] {{{titulos[0]}}};")
    s.append(f"\\draw[-{{Latex[length=1.8mm]}}] (0,0) -- (0,{_f(alto + 0.3)}) node[above, inner sep=2pt] {{{titulos[1]}}};")
    for x, y in pts:
        s.append(f"\\fill[azul] ({_f(X(x))},{_f(Y(y))}) circle (0.075);")
    for x, y in pts2 or []:
        s.append(f"\\fill[naranjo] ({_f(X(x))},{_f(Y(y))}) +(-0.08,-0.08) rectangle +(0.08,0.08);")
    if recta:
        (x1, y1), (x2, y2) = recta
        s.append(f"\\draw[rojo, dashed, line width=0.9pt] ({_f(X(x1))},{_f(Y(y1))}) -- ({_f(X(x2))},{_f(Y(y2))});")
    if ley:
        s.append(f"\\fill[azul] ({_f(ancho - 1.6)},{_f(alto + 0.5)}) circle (0.075) node[right, black] {{{ley[0]}}};")
        s.append(f"\\fill[naranjo] ({_f(ancho - 1.6)},{_f(alto + 0.1)}) +(-0.08,-0.08) rectangle +(0.08,0.08); "
                 f"\\node[right] at ({_f(ancho - 1.55)},{_f(alto + 0.1)}) {{{ley[1]}}};")
    return tikz(s)


def arbol(niveles, ancho=4.2, alto=None, finales=None):
    """Diagrama de árbol horizontal. niveles: lista de niveles; cada nivel es una lista de ramas
    [(rótulo del nodo, probabilidad o '')] que se repite bajo cada nodo del nivel anterior,
    o una lista de listas (una por nodo del nivel anterior) si las ramas cambian (extracción sin reposición).
    finales: textos a la derecha de cada hoja."""
    hojas = 1
    for nv in niveles:
        hojas *= len(nv[0]) if isinstance(nv[0], list) else len(nv)
    fr_ = any(("frac" in str(p) or "{,}" in str(p)) for nv in niveles for g in (nv if isinstance(nv[0], list) else [nv]) for _, p in g)
    alto = alto or max(1.6, (1.1 if fr_ else 0.55) * hojas)
    if fr_ and ancho == 4.2:
        ancho = 6.0
    dx = ancho / len(niveles)
    s = ["\\node[circle, fill, inner sep=1.2pt] (r) at (0,0) {};"]
    nodos = [("r", 0.0, alto, 0.0)]  # nombre, y, alto disponible, ...
    for li, nv in enumerate(niveles):
        nuevos = []
        for pi, (pn, py, ph, _) in enumerate(nodos):
            ramas = nv[pi] if isinstance(nv[0], list) else nv
            m = len(ramas)
            for j, (rot, p) in enumerate(ramas):
                hy = ph / m
                y = py + ph / 2 - hy * (j + 0.5)
                nm = f"n{li}_{pi}_{j}"
                s.append(f"\\node[inner sep=2pt] ({nm}) at ({_f(dx * (li + 1))},{_f(y)}) {{{rot}}};")
                lab = f" node[midway, {'above' if y >= py else 'below'}, sloped, inner sep=1pt, font=\\scriptsize] {{{p}}}" if p != "" else ""
                s.append(f"\\draw ({pn}) -- ({nm}){lab};")
                nuevos.append((nm, y, hy, 0))
        nodos = nuevos
    if finales:
        for (nm, y, _, _), t in zip(nodos, finales):
            s.append(f"\\node[right, inner sep=4pt, font=\\scriptsize] at ({nm}.east) {{{t}}};")
    return tikz(s)


def bastones(xs, ps, titulo_y="$P(X=x)$", titulo_x="$x$", ancho=5.5, alto=3.0, paso=None, fmt=None, color="azul"):
    """Gráfico de una distribución discreta (bastones). ps: probabilidades (Fraction o float)."""
    fmt = fmt or (lambda v: N(v, 2))
    vmax = float(max(ps))
    paso = paso or next((p for p in (0.05, 0.1, 0.2, 0.25, 0.5) if vmax / p <= 6), 1)
    k, s = _eje_y(vmax, alto, paso, titulo_y, ancho=ancho, fmt=fmt)
    n = len(xs)
    w = ancho / n
    for i, (x, p) in enumerate(zip(xs, ps)):
        cx = w * (i + 0.5)
        s.append(f"\\draw[{color}, line width=3pt] ({_f(cx)},0) -- ({_f(cx)},{_f(float(p) * k)});")
        s.append(f"\\node[below, inner sep=2pt] at ({_f(cx)},0) {{${N(x)}$}};")
    s.append(f"\\draw[-{{Latex[length=1.8mm]}}] (0,0) -- ({_f(ancho + 0.3)},0) node[right] {{{titulo_x}}};")
    return tikz(s)


def escalera(xs, Fs, titulo_y="$F(x)$", titulo_x="$x$", ancho=5.5, alto=2.8, fmt=None):
    """Gráfico de la función de distribución acumulada F(x) de una variable discreta (escalones)."""
    fmt = fmt or (lambda v: N(v, 2))
    k, s = _eje_y(1.0, alto, 0.25, titulo_y, ancho=ancho, fmt=fmt)
    n = len(xs)
    w = ancho / (n + 1)
    px = [w * (i + 0.5) for i in range(n)]
    for i, (x, F) in enumerate(zip(xs, Fs)):
        x1 = px[i + 1] if i + 1 < n else ancho
        y = float(F) * k
        s.append(f"\\draw[azul, thick] ({_f(px[i])},{_f(y)}) -- ({_f(x1)},{_f(y)});")
        s.append(f"\\fill[azul] ({_f(px[i])},{_f(y)}) circle (1.6pt);")
        if i + 1 < n:
            s.append(f"\\draw[azul, fill=white] ({_f(x1)},{_f(y)}) circle (1.6pt);")
        s.append(f"\\node[below, inner sep=2pt] at ({_f(px[i])},0) {{${N(x)}$}};")
    s.append(f"\\draw[-{{Latex[length=1.8mm]}}] (0,0) -- ({_f(ancho + 0.3)},0) node[right] {{{titulo_x}}};")
    return tikz(s)


def galton(filas=4, camino=None):
    """Tabla de Galton de 'filas' filas de clavos; camino: lista de 'I'/'D' que se dibuja en rojo."""
    s = []
    d = 0.6
    for i in range(filas):
        for j in range(i + 1):
            s.append(f"\\fill ({_f((j - i / 2) * d)},{_f(-i * d)}) circle (0.07);")
    for j in range(filas + 1):
        x = (j - filas / 2) * d
        s.append(f"\\draw[gray] ({_f(x - d / 2)},{_f(-filas * d - 0.05)}) -- ({_f(x - d / 2)},{_f(-filas * d - 0.9)});")
        s.append(f"\\node[font=\\scriptsize] at ({_f(x)},{_f(-filas * d - 1.15)}) {{${j}$}};")
    xl = (filas / 2) * d + d / 2
    s.append(f"\\draw[gray] ({_f(xl)},{_f(-filas * d - 0.05)}) -- ({_f(xl)},{_f(-filas * d - 0.9)});")
    s.append(f"\\draw[gray] ({_f(-xl)},{_f(-filas * d - 0.9)}) -- ({_f(xl)},{_f(-filas * d - 0.9)});")
    s.append(f"\\fill[rojo] (0,{_f(d * 0.6)}) circle (0.1);")
    if camino:
        x, y = 0.0, d * 0.6
        pts = [(x, y)]
        for i, c in enumerate(camino):
            x += (d / 2) * (1 if c == "D" else -1)
            y = -i * d - d * 0.45
            pts.append((x, y))
        pts.append((x, -filas * d - 0.5))
        s.append("\\draw[rojo, thick, ->] " + " -- ".join(f"({_f(a)},{_f(b)})" for a, b in pts) + ";")
    return tikz(s)


def phi(z):
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))


def normal(mu=0, sigma=1, a=None, b=None, rotulos=None, ancho=6.0, alto=2.4, marcas=None, zs=False):
    """Curva normal con el área entre a y b sombreada (a o b pueden ser None: cola). marcas: valores a rotular
    en el eje (por defecto mu-3s ... mu+3s); zs: rótulos en unidades z."""
    lo, hi = -3.6, 3.6
    kx = ancho / (hi - lo)
    f = lambda z: math.exp(-z * z / 2)  # noqa: E731
    X = lambda z: (z - lo) * kx  # noqa: E731
    s = []
    if a is not None or b is not None:
        za = max(lo, (a - mu) / sigma) if a is not None else lo
        zb = min(hi, (b - mu) / sigma) if b is not None else hi
        pts = [(za + (zb - za) * i / 40) for i in range(41)]
        s.append("\\fill[naranjo!45] " + f"({_f(X(za))},0) -- " + " -- ".join(f"({_f(X(z))},{_f(alto * f(z))})" for z in pts)
                 + f" -- ({_f(X(zb))},0) -- cycle;")
    curva = [(lo + (hi - lo) * i / 80) for i in range(81)]
    s.append("\\draw[azul, line width=1pt] " + " -- ".join(f"({_f(X(z))},{_f(alto * f(z))})" for z in curva) + ";")
    s.append(f"\\draw[-{{Latex[length=1.8mm]}}] (0,0) -- ({_f(ancho + 0.2)},0);")
    marcas = marcas if marcas is not None else [-3, -2, -1, 0, 1, 2, 3]
    for z in marcas:
        t = (f"{N(z)}" if zs else N(mu + z * sigma))
        s.append(f"\\draw ({_f(X(z))},0.07) -- ({_f(X(z))},-0.07) node[below, inner sep=2pt] {{${t}$}};")
    s.append(f"\\draw[gray, dashed] ({_f(X(0))},0) -- ({_f(X(0))},{_f(alto)});")
    for z, t in (rotulos or []):
        s.append(f"\\node[above, inner sep=1pt] at ({_f(X(z))},{_f(alto * f(z) + 0.05)}) {{{t}}};")
    return tikz(s)


# ------------------------------------------------------------------ catálogo
def registrar_catalogo(cod, cambios):
    ruta = os.path.join(RAIZ, "curriculo", "datos.json")
    cat = json.load(open(ruta, encoding="utf-8"))
    for c in cat["contenidos"]:
        if c["id"] == cod:
            c.update(cambios)
    with open(ruta, "w", encoding="utf-8") as f:
        json.dump(cat, f, ensure_ascii=False, indent=1)
        f.write("\n")


def nuevo(cod, titulo, tema_corto, subtitulo, oa):
    """Contenido + registro de figuras -Fnnn, con la carpeta del catálogo."""
    cat = json.load(open(os.path.join(RAIZ, "curriculo", "datos.json"), encoding="utf-8"))
    c = next(x for x in cat["contenidos"] if x["id"] == cod)
    registrar_catalogo(cod, {"estado": "migrado"})
    return Contenido(cod, c["carpeta"], titulo, tema_corto, subtitulo, oa), Figuras(cod)


# ------------------------------------------------------------------ series de ejercicios generados
def serie(gen, plan, semilla, vistos=None):
    """Ejercicios de un generador gen(d, rng) -> (enunciado, solución) | None, según el plan de dificultades
    ("BBBMMA"), con semilla fija y sin enunciados repetidos."""
    import random
    rng = random.Random(semilla)
    vistos = set() if vistos is None else vistos
    out = []
    for d in plan:
        for _ in range(200):
            r = gen(d, rng)
            if r is None or r[0] in vistos:
                continue
            vistos.add(r[0])
            out.append((d, r[0], r[1]))
            break
    return out


def figm(F, t):
    """Marca [[fig:...]] con el registro de la fábrica (Figuras, -Fnnn) o de la ampliación (Reg, -Gnnn)."""
    return F.m(t) if hasattr(F, "m") else F.solo(t)


def con_fig(F, texto, t):
    return f"{texto}\\\\{figm(F, t)}"


def ruleta(colores, radio=1.3, nombres=None):
    """Ruleta de sectores iguales; colores: un color por sector (en orden). nombres: rótulo dentro de cada sector."""
    k = len(colores)
    s = []
    for i, c in enumerate(colores):
        a0, a1 = 90 - 360 * i / k, 90 - 360 * (i + 1) / k
        s.append(f"\\fill[{c}!50, draw=white, line width=1pt] (0,0) -- ({_f(a0)}:{_f(radio)}) "
                 f"arc[start angle={_f(a0)}, end angle={_f(a1)}, radius={_f(radio)}] -- cycle;")
        if nombres:
            s.append(f"\\node at ({_f((a0 + a1) / 2)}:{_f(radio * 0.62)}) {{{nombres[i]}}};")
    s.append(f"\\draw[line width=0.6pt] (0,0) circle ({_f(radio)});")
    s.append(f"\\draw[-{{Latex[length=2mm]}}, line width=1.2pt] (0,0) -- (30:{_f(radio * 0.75)});")
    s.append("\\fill (0,0) circle (0.06);")
    return tikz(s)


def medida_pos(xs, i, k, simbolo):
    """(valor, explicación) de la medida de posición i/k de los datos (posición i(n+1)/k con interpolación).
    simbolo: 'Q_1', 'P_{30}', 'D_4'..."""
    s = sorted(Q(x) for x in xs)
    n = len(s)
    p = posicion(n, i, k)
    v = percentil(xs, Q(100 * i, k))
    pos = f"$\\text{{posición}}={i}\\cdot\\dfrac{{{n}+1}}{{{k}}}={N(p, 2)}$" if i != 1 else f"$\\text{{posición}}=\\dfrac{{{n}+1}}{{{k}}}={N(p, 2)}$"
    if p.denominator == 1 or p < 1 or p >= n:
        return v, f"{pos}: ${simbolo}={R(N(v, 2))}$"
    a = int(p)
    fr_ = p - a
    return v, (f"{pos}: entre el dato ${a}$ (${N(s[a - 1])}$) y el ${a + 1}$ (${N(s[a])}$); "
               f"${simbolo}={N(s[a - 1])}+{N(fr_, 2)}\\cdot({N(s[a])}-{N(s[a - 1])})={R(N(v, 2))}$")
