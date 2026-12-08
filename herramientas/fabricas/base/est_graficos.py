"""est_graficos.py · Gráficos de Datos y Azar para leer e interpretar (bancos con gráficos de 7° básico).

Regla del docente (19-11-2026): ningún texto tapa o entorpece la información del gráfico.
- Los rótulos de categoría y las marcas del eje van fuera del área de las barras, líneas y sectores.
- La leyenda va siempre fuera del área del gráfico, a la derecha.
- Las barras no llevan su valor encima (el estudiante lo lee en el eje): el eje tiene rejilla y los datos son
  múltiplos del paso, así que cada valor cae justo en una línea de la rejilla.
- El eje vertical deja una línea libre sobre el valor más alto, para que la barra no toque la flecha ni el título.
- En el gráfico circular el porcentaje va dentro del sector solo si el sector mide al menos 36° (10 %).
Todos devuelven el código TikZ (estilo geo, como est.py)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_H = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)).split(_os.sep + "herramientas")[0], "herramientas")
if _H not in _sys.path:
    _sys.path.append(_H)
import rutas  # noqa: E402  (dónde vive cada figura: carpeta figuras/ de su unidad)
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from est import COLORES, N, tikz  # noqa: E402
from geo import RAIZ, _f  # noqa: E402

FLECHA = "-{Latex[length=1.8mm]}"


def techo(vmax, paso):
    """Último valor del eje: múltiplo del paso estrictamente mayor que el máximo (deja una línea libre)."""
    return (int(vmax // paso) + 1) * paso


def _eje_y(top, paso, alto, ancho, titulo, vmin=0, x0=0.0):
    """Rejilla, marcas y flecha del eje vertical entre vmin y top. Devuelve (cm por unidad, órdenes, alto usado):
    si hay muchas marcas, el eje se alarga para que entre dos números queden al menos 0,36 cm."""
    alto = max(alto, 0.36 * (top - vmin) / paso)
    k = alto / (top - vmin)
    s = []
    v = vmin
    while v <= top + 1e-9:
        y = (v - vmin) * k
        if v != vmin:
            s.append(f"\\draw[gray!30, very thin] ({_f(x0)},{_f(y)}) -- ({_f(x0 + ancho)},{_f(y)});")
        s.append(f"\\draw ({_f(x0 - 0.07)},{_f(y)}) -- ({_f(x0)},{_f(y)}) node[left, inner sep=2pt] {{${N(v)}$}};")
        v += paso
    s.append(f"\\draw[{FLECHA}] ({_f(x0)},0) -- ({_f(x0)},{_f(alto + 0.45)});")
    if titulo:
        s.append(f"\\node[above right, inner sep=2pt] at ({_f(x0 - 0.3)},{_f(alto + 0.5)}) {{{titulo}}};")
    return k, s, alto


def _eje_x(ancho, titulo, baja=0.55):
    s = [f"\\draw[{FLECHA}] (0,0) -- ({_f(ancho + 0.35)},0);"]
    if titulo:
        s.append(f"\\node[below, inner sep=2pt] at ({_f(ancho / 2)},{_f(-baja)}) {{{titulo}}};")
    return s


def ancho_cats(cats, minimo=5.0, por=1.35):
    largo = max(len(c) for c in cats)
    return max(minimo, len(cats) * max(por, 0.17 * largo + 0.35))


def barras(cats, vals, paso, titulo_y="Frecuencia", titulo_x=None, ancho=None, alto=3.2, color="azul", vmin=0,
           top=None):
    """Barras verticales sin rótulos de valor. vmin > 0 dibuja un eje que no parte de cero (gráfico engañoso)."""
    n = len(cats)
    ancho = ancho or ancho_cats(cats)
    top = top or techo(max(vals), paso)
    k, s, alto = _eje_y(top, paso, alto, ancho, titulo_y, vmin)
    w = ancho / n
    for i, (c, v) in enumerate(zip(cats, vals)):
        x = w * i + w * 0.2
        s.append(f"\\fill[{color}!55, draw={color}!80!black] ({_f(x)},0) rectangle ({_f(x + w * 0.6)},{_f((v - vmin) * k)});")
        s.append(f"\\node[below, inner sep=3pt] at ({_f(x + w * 0.3)},0) {{{c}}};")
    return tikz(s + _eje_x(ancho, titulo_x))


def barras_h(cats, vals, paso, titulo_x="Frecuencia", ancho=5.4, color="verde"):
    """Barras horizontales: rótulos de categoría a la izquierda, escala abajo."""
    n = len(cats)
    h = 0.62
    alto = n * h
    top = techo(max(vals), paso)
    k = ancho / top
    s = []
    v = 0
    while v <= top + 1e-9:
        x = v * k
        if v:
            s.append(f"\\draw[gray!30, very thin] ({_f(x)},0) -- ({_f(x)},{_f(alto)});")
        s.append(f"\\draw ({_f(x)},-0.07) -- ({_f(x)},0) node[below, inner sep=2pt] {{${N(v)}$}};")
        v += paso
    for i, (c, v) in enumerate(zip(cats, vals)):
        y = alto - h * (i + 1) + h * 0.18
        s.append(f"\\fill[{color}!55, draw={color}!80!black] (0,{_f(y)}) rectangle ({_f(v * k)},{_f(y + h * 0.64)});")
        s.append(f"\\node[left, inner sep=3pt] at (0,{_f(y + h * 0.32)}) {{{c}}};")
    s.append(f"\\draw[{FLECHA}] (0,0) -- ({_f(ancho + 0.35)},0);")
    s.append(f"\\draw (0,0) -- (0,{_f(alto + 0.1)});")
    s.append(f"\\node[below, inner sep=2pt] at ({_f(ancho / 2)},-0.5) {{{titulo_x}}};")
    return tikz(s)


def _leyenda(x, y, items, linea=False):
    """Leyenda fuera del gráfico: items = [(color, texto)], de arriba hacia abajo desde y."""
    s = []
    for j, (col, t) in enumerate(items):
        yy = y - 0.5 * j
        if linea:
            s.append(f"\\draw[{col}, line width=1pt] ({_f(x)},{_f(yy)}) -- +(0.4,0);")
            s.append(f"\\fill[{col}] ({_f(x + 0.2)},{_f(yy)}) circle (1.6pt);")
            s.append(f"\\node[right, inner sep=2pt] at ({_f(x + 0.45)},{_f(yy)}) {{{t}}};")
        else:
            s.append(f"\\fill[{col}!55, draw={col}!80!black] ({_f(x)},{_f(yy - 0.11)}) rectangle +(0.28,0.22);")
            s.append(f"\\node[right, inner sep=2pt] at ({_f(x + 0.32)},{_f(yy)}) {{{t}}};")
    return s


def barras_dobles(cats, v1, v2, paso, ley, titulo_y="Frecuencia", ancho=None, alto=3.2):
    n = len(cats)
    ancho = ancho or ancho_cats(cats, minimo=5.0, por=1.5)
    top = techo(max(v1 + v2), paso)
    k, s, alto = _eje_y(top, paso, alto, ancho, titulo_y)
    w = ancho / n
    for i, c in enumerate(cats):
        x = w * i + w * 0.14
        s.append(f"\\fill[azul!55, draw=azul!80!black] ({_f(x)},0) rectangle ({_f(x + w * 0.36)},{_f(v1[i] * k)});")
        s.append(f"\\fill[naranjo!55, draw=naranjo!80!black] ({_f(x + w * 0.36)},0) rectangle ({_f(x + w * 0.72)},{_f(v2[i] * k)});")
        s.append(f"\\node[below, inner sep=3pt] at ({_f(x + w * 0.36)},0) {{{c}}};")
    s += _eje_x(ancho, None)
    s += _leyenda(ancho + 0.7, alto * 0.75, [("azul", ley[0]), ("naranjo", ley[1])])
    return tikz(s)


def circular(cats, pcts, radio=1.7, mostrar=True):
    """Gráfico circular con porcentajes (enteros, múltiplos de 5 y al menos 10 %) dentro de cada sector y la
    leyenda a la derecha. mostrar=False deja los sectores sin porcentaje."""
    assert abs(sum(pcts) - 100) < 1e-9
    s = []
    a = 90.0
    for i, (c, p) in enumerate(zip(cats, pcts)):
        ang = 3.6 * p
        col = COLORES[i % len(COLORES)]
        s.append(f"\\fill[{col}!50, draw=white, line width=1pt] (0,0) -- ({_f(a)}:{_f(radio)}) "
                 f"arc[start angle={_f(a)}, end angle={_f(a - ang)}, radius={_f(radio)}] -- cycle;")
        if mostrar and ang >= 36 - 1e-9:
            s.append(f"\\node at ({_f(a - ang / 2)}:{_f(radio * 0.64)}) {{${N(p)}\\%$}};")
        a -= ang
    s.append(f"\\draw[line width=0.6pt] (0,0) circle ({_f(radio)});")
    n = len(cats)
    s += _leyenda(radio + 0.6, 0.25 * (n - 1), [(COLORES[i % len(COLORES)], c) for i, c in enumerate(cats)])
    return tikz(s)


def lineas(cats, series, paso, titulo_y="", ley=None, ancho=None, alto=3.0, vmin=0):
    """Una o más series; puntos marcados y sin rótulos sobre la línea. Leyenda a la derecha, fuera del gráfico."""
    n = len(cats)
    ancho = ancho or max(5.0, 0.95 * n)
    top = techo(max(max(v) for v in series), paso)
    k, s, alto = _eje_y(top, paso, alto, ancho, titulo_y, vmin)
    w = ancho / n
    for i, c in enumerate(cats):
        s.append(f"\\draw ({_f(w * (i + 0.5))},0.07) -- ({_f(w * (i + 0.5))},-0.07) node[below, inner sep=2pt] {{{c}}};")
    cols = ["rojo", "azul", "verde"]
    for j, vs in enumerate(series):
        pts = [(w * (i + 0.5), (v - vmin) * k) for i, v in enumerate(vs)]
        s.append(f"\\draw[{cols[j]}, line width=1.1pt] " + " -- ".join(f"({_f(x)},{_f(y)})" for x, y in pts) + ";")
        s += [f"\\fill[{cols[j]}] ({_f(x)},{_f(y)}) circle (1.8pt);" for x, y in pts]
    s += _eje_x(ancho, None)
    if ley:
        s += _leyenda(ancho + 0.7, alto * 0.75, [(cols[j], t) for j, t in enumerate(ley)], linea=True)
    return tikz(s)


def histograma(lims, fs, paso, titulo_x="", titulo_y="Frecuencia", poligono=False, barras_=True, ancho=None, alto=3.0):
    """Histograma de intervalos iguales; poligono=True agrega el polígono de frecuencias (une las marcas de clase y
    baja al eje medio intervalo antes y después). barras_=False deja solo el polígono."""
    k_ = len(fs)
    ancho = ancho or max(5.2, 1.0 * (k_ + 1))
    top = techo(max(fs), paso)
    k, s, alto = _eje_y(top, paso, alto, ancho, titulo_y)
    w = ancho / (k_ + 1)
    x0 = w / 2
    for i, l in enumerate(lims):
        s.append(f"\\draw ({_f(x0 + w * i)},0.07) -- ({_f(x0 + w * i)},-0.07) node[below, inner sep=2pt] {{${N(l)}$}};")
    if barras_:
        for i, f in enumerate(fs):
            s.append(f"\\fill[azul!45, draw=azul!80!black] ({_f(x0 + w * i)},0) rectangle ({_f(x0 + w * (i + 1))},{_f(f * k)});")
    if poligono:
        pts = [(x0 - w / 2, 0)] + [(x0 + w * (i + 0.5), f * k) for i, f in enumerate(fs)] + [(x0 + w * (k_ + 0.5), 0)]
        s.append("\\draw[rojo, line width=1.1pt] " + " -- ".join(f"({_f(x)},{_f(y)})" for x, y in pts) + ";")
        s += [f"\\fill[rojo] ({_f(x)},{_f(y)}) circle (1.8pt);" for x, y in pts[1:-1]]
    return tikz(s + _eje_x(ancho, titulo_x))


def _icono(x, y, mitad=False, r=0.17, col="morado"):
    if mitad:
        return (f"\\fill[{col}!70] ({_f(x)},{_f(y + r)}) arc[start angle=90, end angle=270, radius={_f(r)}] -- cycle; "
                f"\\draw[{col}!80!black, thin] ({_f(x)},{_f(y + r)}) arc[start angle=90, end angle=270, radius={_f(r)}] -- cycle;")
    return f"\\fill[{col}!70, draw={col}!80!black, thin] ({_f(x)},{_f(y)}) circle ({_f(r)});"


def pictograma(cats, vals, unidad, nombre="estudiantes"):
    """Cada círculo vale `unidad`; medio círculo, la mitad. Los valores son múltiplos de unidad/2.
    Rótulos a la izquierda, clave debajo (fuera de las filas de íconos)."""
    assert all((2 * v) % unidad == 0 for v in vals)
    s = []
    n = len(cats)
    h = 0.55
    for i, (c, v) in enumerate(zip(cats, vals)):
        y = (n - 1 - i) * h
        s.append(f"\\node[left, inner sep=3pt] at (-0.1,{_f(y)}) {{{c}}};")
        enteros, medio = divmod(2 * v // unidad, 2)
        for j in range(enteros):
            s.append(_icono(0.25 + 0.45 * j, y))
        if medio:
            s.append(_icono(0.25 + 0.45 * enteros, y, mitad=True))
    s.append(f"\\draw[gray!60] (-0.05,-0.35) -- (-0.05,{_f((n - 1) * h + 0.35)});")
    yk = -0.8
    s.append(_icono(0.25, yk))
    s.append(f"\\node[right, inner sep=2pt] at (0.48,{_f(yk)}) {{$={N(unidad)}$ {nombre}}};")
    return tikz(s)


def cuatro(figs, titulos=("I", "II", "III", "IV"), dx=5.4, dy=4.9, ancho=3.6, alto=2.9):
    """Cuatro (o dos) gráficos pequeños en filas de dos, cada uno con su rótulo centrado sobre el gráfico,
    por encima de la flecha del eje (no toca marcas ni barras). ancho y alto: los de cada gráfico."""
    out = []
    for i, f in enumerate(figs):
        cuerpo = f.split("\n", 1)[1].rsplit("\n", 1)[0]
        x, y = (i % 2) * dx, -(i // 2) * dy
        out.append(f"\\begin{{scope}}[shift={{({_f(x)},{_f(y)})}}]\n"
                   f"\\node[font=\\bfseries\\small] at ({_f(ancho / 2)},{_f(alto + 0.85)}) {{{titulos[i]}}};\n"
                   f"{cuerpo}\n\\end{{scope}}")
    return tikz(out, scale=0.82)


def mini_barras(cats, vals, paso, top):
    """Barras pequeñas para cuatro(): mismo eje en los cuatro (top fijo)."""
    return barras(cats, vals, paso, titulo_y=None, ancho=3.6, alto=2.6, top=top)


class Reg:
    """Figuras de esta ampliación: código <contenido>-Hnnn (no choca con -F de la fábrica ni -G de la ampliación)."""

    def __init__(self, cod):
        self.cod = cod
        self.fuentes = {}
        self.ix = {}

    def __call__(self, tz):
        k = self.ix.get(tz)
        if k is None:
            k = f"{self.cod}-H{len(self.fuentes) + 1:03d}"
            self.fuentes[k] = tz
            self.ix[tz] = k
        return f"[[fig:{k}]]"

    def escribir(self):
        d = rutas.dir_figuras(self.cod, crear=True)
        for f in os.listdir(d):
            if f.startswith(self.cod + "-H"):
                os.remove(os.path.join(d, f))
        for k, v in self.fuentes.items():
            with open(os.path.join(d, k + ".tex"), "w", encoding="utf-8") as fh:
                fh.write("\\begin{center}" + v + "\\end{center}\n")
        return len(self.fuentes)


def redondo(x):
    return math.isclose(x, round(x))
