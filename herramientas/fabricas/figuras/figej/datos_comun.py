"""datos_comun.py · Dibujos de Datos y azar para las plantillas de figuras_ejercicios.py.

Usa los gráficos ya probados de est.py y est_graficos.py (sin valores sobre las barras, datos que caen en la
rejilla, leyenda fuera del gráfico) y agrega una urna y un diagrama de Venn. Las figuras se leen en blanco y negro:
los grupos se distinguen por forma o rótulo, no solo por color (regla 31)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math
from fractions import Fraction as Q

import est as E
import est_graficos as G
from est import FR, N, PC, tikz

NOMBRES_CURSO = ["7° A", "7° B", "Curso A", "Curso B"]


def fr(q):
    q = Q(q)
    return str(q.numerator) if q.denominator == 1 else f"\\dfrac{{{q.numerator}}}{{{q.denominator}}}"


def puntos(vals, fs, titulo=""):
    return E.puntos(vals, fs, ancho=max(4.5, 0.75 * len(vals)), titulo=titulo)


def barras(cats, vals, paso, ty="Frecuencia", tx=None, vmin=0):
    return G.barras(cats, vals, paso, titulo_y=ty, titulo_x=tx, vmin=vmin)


def histograma(lims, fs, paso, tx="", poligono=False):
    return G.histograma(lims, fs, paso, titulo_x=tx, poligono=poligono)


def cajon(cajas, lo, hi, paso, nombres=None, titulo=""):
    return E.cajon(cajas, lo, hi, paso, ancho=6.0, nombres=nombres, titulo=titulo)


def arbol(niveles, finales=None):
    return E.arbol(niveles, finales=finales)


def normal(mu, sigma, a=None, b=None, zs=False, marcas=None):
    return E.normal(mu, sigma, a, b, zs=zs, marcas=marcas)


def ruleta(nombres):
    cols = ["azul", "naranjo", "verde", "morado", "turquesa", "rojo", "azul", "naranjo"]
    return E.ruleta([cols[i % len(cols)] for i in range(len(nombres))], nombres=[f"${x}$" if not str(x).startswith("$") else x for x in nombres])


def nube(pts, xr, yr, pasos, titulos):
    return E.nube(pts, xr, yr, pasos=pasos, titulos=titulos)


def venn(na, nb, nab, nfuera, ta="A", tb="B"):
    s = ["\\draw (-2.2,-1.4) rectangle (2.2,1.4);", "\\draw[fill=azul!15, fill opacity=0.8] (-0.55,0) circle (1.05);",
         "\\draw[fill=naranjo!15, fill opacity=0.8] (0.55,0) circle (1.05);", "\\draw (-0.55,0) circle (1.05) (0.55,0) circle (1.05);",
         f"\\node at (-1.0,0) {{${na}$}};", f"\\node at (0,0) {{${nab}$}};", f"\\node at (1.0,0) {{${nb}$}};",
         f"\\node at (1.8,-1.1) {{${nfuera}$}};", f"\\node at (-1.25,1.2) {{{ta}}};", f"\\node at (1.25,1.2) {{{tb}}};"]
    return tikz(s)


def urna(cuentas):
    """Urna con bolitas rotuladas por su color (letra), para leer en blanco y negro. cuentas: [(letra, n, color)]."""
    s = ["\\draw[thick] (-1.6,1.9) -- (-1.6,0) arc[start angle=180, end angle=360, x radius=1.6, y radius=0.5] -- (1.6,1.9);"]
    bolas = [(l, c) for l, n_, c in cuentas for _ in range(n_)]
    por_fila = 6
    for i, (l, c) in enumerate(bolas):
        x = -1.25 + 0.5 * (i % por_fila)
        y = 0.05 + 0.48 * (i // por_fila)
        s.append(f"\\draw[fill={c}!45] ({x:.2f},{y:.2f}) circle (0.21); \\node[font=\\scriptsize] at ({x:.2f},{y:.2f}) {{{l}}};")
    ley = ", ".join(f"{l}: {nombre}" for l, _, nombre in [(l, n_, c) for l, n_, c in cuentas])
    return tikz(s), ley


def tabla_tz(cab, filas, ancho_col=1.5):
    """Tabla dibujada en TikZ (cuenta como figura): cab = encabezados, filas = listas de textos."""
    nf, nc = len(filas) + 1, len(cab)
    s = []
    for j, t in enumerate(cab):
        s.append(f"\\node[font=\\bfseries\\small] at ({ancho_col * (j + 0.5):.2f},{-0.25:.2f}) {{{t}}};")
    for i, fila in enumerate(filas):
        for j, t in enumerate(fila):
            s.append(f"\\node[font=\\small] at ({ancho_col * (j + 0.5):.2f},{-0.25 - 0.5 * (i + 1):.2f}) {{{t}}};")
    W, H = ancho_col * nc, 0.5 * nf
    s.append(f"\\draw (0,0) rectangle ({W:.2f},{-H:.2f});")
    for i in range(1, nf):
        s.append(f"\\draw{'[thick]' if i == 1 else ''} (0,{-0.5 * i:.2f}) -- ({W:.2f},{-0.5 * i:.2f});")
    for j in range(1, nc):
        s.append(f"\\draw (0+{ancho_col * j:.2f},0) -- ({ancho_col * j:.2f},{-H:.2f});")
    return tikz(s)


def media(xs, fs=None):
    return E.media(xs, fs)


def mediana(xs):
    return E.mediana(xs)


def expandir(xs, fs):
    return E.expandir(xs, fs)
