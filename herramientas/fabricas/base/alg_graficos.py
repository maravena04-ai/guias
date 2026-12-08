"""alg_graficos.py · Gráficas de funciones para los bancos de Álgebra (encargo del docente, 20-11-2026).

Mismas reglas que los gráficos de Datos y Azar (est_graficos.py): ningún texto tapa o entorpece la información.
- La curva se dibuja solo dentro de la cuadrícula (recorte); los nombres de los ejes van fuera de ella.
- Las marcas de los ejes cuyo número chocaría con una curva o con un punto destacado se dibujan sin número.
- Los rótulos de los puntos buscan la posición libre (sin curva, sin ejes y dentro del dibujo).
- Las fórmulas y los nombres de las curvas nunca van sobre el gráfico: van en una leyenda debajo, fuera del área.
- Los puntos que el estudiante debe leer caen en la cuadrícula (coordenadas enteras o múltiplos del paso).
Las curvas se muestrean en Python y se dibujan como polilíneas (sirve igual para log, exponenciales y 1/x).
Todo devuelve el cuerpo TikZ como lista de líneas (para combinar en paneles) o la figura completa con figura()."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from geo import _f  # noqa: E402

FLECHA = "-{Latex[length=1.6mm]}"
COLORES = ["azul", "rojo", "verde", "naranjo", "morado"]
POS = {"above right": (0.12, 0.12, 1, 1), "above left": (-0.12, 0.12, -1, 1), "below right": (0.12, -0.12, 1, -1),
       "below left": (-0.12, -0.12, -1, -1), "right": (0.16, 0, 1, 0), "left": (-0.16, 0, -1, 0),
       "above": (0, 0.16, 0, 1), "below": (0, -0.16, 0, -1)}


def _ancho_txt(tx):
    """Ancho aproximado (cm) de un rótulo en \\scriptsize."""
    limpio = re.sub(r"\\dfrac|\\frac", "", tx)
    limpio = re.sub(r"\\[a-zA-Z]+|[${}^_\\]", "", limpio)
    return 0.13 * len(limpio) + 0.12


class Curva:
    """f: función de x (puede lanzar o devolver None/nan fuera del dominio). dom: (a, b) para restringir.
    extremos: [(x, cerrado)] puntos extremos con círculo lleno (True) o vacío (False). estilo: color u opciones TikZ.
    nombre: texto de la leyenda (None = sin leyenda). discreta: lista de x donde se dibuja solo el punto."""

    def __init__(self, f, color="azul", dom=None, nombre=None, extremos=(), grosor=1.1, punteada=False, discreta=None):
        self.f, self.color, self.dom, self.nombre = f, color, dom, nombre
        self.extremos, self.grosor, self.punteada, self.discreta = list(extremos), grosor, punteada, discreta


# Trazos de una curva. En blanco y negro (regla 31) dos curvas con nombre se distinguen por el trazo, nunca por el color
# ni por el grosor (revisión de la guía de 2° medio, 08-12-2026: f y h eran dos líneas azules continuas).
_TRAZO = {False: "", None: "", True: ", dashed", "dashed": ", dashed", "dotted": ", dash pattern=on 1.2pt off 1.8pt"}
_MUESTRA = {"": r"\rule[0.55ex]{1.1em}{1.1pt}",
            ", dashed": r"\rule[0.55ex]{0.3em}{1.1pt}\hspace{0.1em}\rule[0.55ex]{0.3em}{1.1pt}\hspace{0.1em}\rule[0.55ex]{0.3em}{1.1pt}",
            ", dash pattern=on 1.2pt off 1.8pt": r"\rule[0.55ex]{0.12em}{1.1pt}" + r"\hspace{0.13em}\rule[0.55ex]{0.12em}{1.1pt}" * 4}


def _trazos_distintos(curvas):
    """Si dos curvas con nombre tienen el mismo trazo, la segunda pasa al siguiente libre (continuo, segmentado,
    punteado)."""
    usados = []
    for c in curvas:
        if not c.nombre:
            continue
        t = _TRAZO.get(c.punteada, ", dashed" if c.punteada else "")
        if t in usados:
            for nuevo in (False, "dashed", "dotted"):
                if _TRAZO[nuevo] not in usados:
                    c.punteada = nuevo
                    t = _TRAZO[nuevo]
                    break
        usados.append(t)


def _eval(f, x):
    try:
        y = f(x)
    except (ValueError, ZeroDivisionError, OverflowError):
        return None
    if y is None or isinstance(y, complex) or math.isnan(y) or math.isinf(y):
        return None
    return float(y)


def _tramos(c, x0, x1, y0, y1, n=240):
    """Polilíneas de la curva dentro de [x0,x1], cortadas donde la función no existe o salta (asíntotas)."""
    a, b = c.dom or (x0, x1)
    a, b = max(a, x0 - 0.5), min(b, x1 + 0.5)
    if a >= b:
        return []
    h = y1 - y0
    tramos, act, prev = [], [], None
    for i in range(n + 1):
        x = a + (b - a) * i / n
        y = _eval(c.f, x)
        if y is None or abs(y) > 1e4:
            if len(act) > 1:
                tramos.append(act)
            act, prev = [], None
            continue
        if prev is not None and abs(y - prev) > 2 * h:
            if len(act) > 1:
                tramos.append(act)
            act = []
        # se recorta con margen (el clip de TikZ corta el resto)
        act.append((x, max(min(y, y1 + h), y0 - h)))
        prev = y
    if len(act) > 1:
        tramos.append(act)
    return tramos


class Plano:
    """Plano cartesiano con cuadrícula. xr, yr: rangos (deben contener el 0 salvo en contexto=True, primer cuadrante).
    ux, uy: cm por unidad. paso: (px, py) de la cuadrícula; marcas: (mx, my) cada cuántas unidades va un número.
    titulos: (eje x, eje y) para gráficos en contexto (si no, «x» e «y»)."""

    def __init__(self, xr, yr, ux=None, uy=None, ancho=5.0, alto=None, paso=(1, 1), marcas=None, titulos=None, fmt=None,
                 ymarcas=None, xmarcas=None, xfmt=None, xabajo=False):
        self.x0, self.x1 = xr
        self.y0, self.y1 = yr
        self.ux = ux or ancho / (self.x1 - self.x0)
        self.uy = uy or ((alto / (self.y1 - self.y0)) if alto else self.ux)
        self.paso = paso
        self.marcas = marcas or paso
        self.titulos = titulos
        self.ymarcas, self.xmarcas = ymarcas, xmarcas  # listas explícitas de valores con número (si no, cada «marcas»)
        self.fmt = fmt or (lambda v: _num(v))
        self.xfmt = xfmt or self.fmt  # números del eje x con otro formato (por ejemplo, múltiplos de pi)
        self.xabajo = xabajo  # números del eje x bajo la cuadrícula (curvas que cruzan el eje en cada marca)
        self.curvas, self.puntos, self.asintotas, self.segmentos, self.extra = [], [], [], [], []
        self.ocupado = []  # puntos (x, y) en unidades del gráfico que los rótulos deben evitar

    # ---- contenido
    def curva(self, f, **kw):
        c = Curva(f, **kw)
        self.curvas.append(c)
        return self

    def punto(self, x, y, rotulo=None, pos=None, color="tinta", abierto=False):
        self.puntos.append((x, y, rotulo, pos, color, abierto))
        return self

    def asintota(self, x=None, y=None):
        self.asintotas.append((x, y))
        return self

    def segmento(self, p, q, estilo="gris, dashed, thin"):
        self.segmentos.append((p, q, estilo))
        return self

    # ---- dibujo
    def X(self, x):
        return (x - self.x0) * self.ux

    def Y(self, y):
        return (y - self.y0) * self.uy

    def P(self, x, y):
        return f"({_f(self.X(x))},{_f(self.Y(y))})"

    def _muestras(self):
        pts = []
        for c in self.curvas:
            if c.discreta is not None:
                pts += [(x, y) for x in c.discreta if (y := _eval(c.f, x)) is not None]
                continue
            for t in _tramos(c, self.x0, self.x1, self.y0, self.y1, n=300):
                pts += [p for p in t if self.y0 <= p[1] <= self.y1]
        for x, y in self.asintotas:
            if x is not None:
                pts += [(x, self.y0 + (self.y1 - self.y0) * k / 40) for k in range(41)]
            if y is not None:
                pts += [(self.x0 + (self.x1 - self.x0) * k / 40, y) for k in range(41)]
        for (ax, ay), (bx, by), _ in self.segmentos:
            pts += [(ax + (bx - ax) * k / 20, ay + (by - ay) * k / 20) for k in range(21)]
        return pts + [(p[0], p[1]) for p in self.puntos]

    def _choca(self, pts, bx0, bx1, by0, by1):
        """Caja en cm (relativa al origen del dibujo)."""
        for x, y in pts:
            X, Y = self.X(x), self.Y(y)
            if bx0 <= X <= bx1 and by0 <= Y <= by1:
                return True
        return False

    def cuerpo(self):
        _trazos_distintos(self.curvas)
        s = []
        W, H = self.X(self.x1), self.Y(self.y1)
        px, py = self.paso
        # cuadrícula
        s.append(f"\\begin{{scope}}\\clip (0,0) rectangle ({_f(W)},{_f(H)});")
        v = math.ceil(self.x0 / px - 1e-9) * px
        while v <= self.x1 + 1e-9:
            s.append(f"\\draw[gray!28, very thin] ({_f(self.X(v))},0) -- ({_f(self.X(v))},{_f(H)});")
            v += px
        v = math.ceil(self.y0 / py - 1e-9) * py
        while v <= self.y1 + 1e-9:
            s.append(f"\\draw[gray!28, very thin] (0,{_f(self.Y(v))}) -- ({_f(W)},{_f(self.Y(v))});")
            v += py
        s.append("\\end{scope}")
        # ejes (el eje pasa por 0 si está en el rango; si no, por el borde)
        ex = 0 if self.y0 <= 0 <= self.y1 else self.y0
        ey = 0 if self.x0 <= 0 <= self.x1 else self.x0
        s.append(f"\\draw[{FLECHA}, thin] (0,{_f(self.Y(ex))}) -- ({_f(W + 0.35)},{_f(self.Y(ex))});")
        s.append(f"\\draw[{FLECHA}, thin] ({_f(self.X(ey))},0) -- ({_f(self.X(ey))},{_f(H + 0.35)});")
        tx, ty = self.titulos or ("$x$", "$y$")
        if self.titulos:
            s.append(f"\\node[below, inner sep=2pt] at ({_f(W / 2)},{_f(self.Y(ex) - 0.42)}) {{{tx}}};")
            s.append(f"\\node[above right, inner sep=2pt] at ({_f(self.X(ey) - 0.3)},{_f(H + 0.38)}) {{{ty}}};")
        else:
            s.append(f"\\node[right, inner sep=1.5pt] at ({_f(W + 0.35)},{_f(self.Y(ex))}) {{{tx}}};")
            s.append(f"\\node[above, inner sep=1.5pt] at ({_f(self.X(ey))},{_f(H + 0.35)}) {{{ty}}};")
        # asíntotas y segmentos auxiliares (debajo de las curvas)
        s.append(f"\\begin{{scope}}\\clip (0,0) rectangle ({_f(W)},{_f(H)});")
        for x, y in self.asintotas:
            if x is not None:
                s.append(f"\\draw[gris, dashed, thin] {self.P(x, self.y0)} -- {self.P(x, self.y1)};")
            if y is not None:
                s.append(f"\\draw[gris, dashed, thin] {self.P(self.x0, y)} -- {self.P(self.x1, y)};")
        for p, q, st in self.segmentos:
            s.append(f"\\draw[{st}] {self.P(*p)} -- {self.P(*q)};")
        # curvas
        for c in self.curvas:
            if c.discreta is not None:
                continue
            st = f"{c.color}, line width={c.grosor}pt, line join=round" + _TRAZO.get(c.punteada, ", dashed" if c.punteada else "")
            for t in _tramos(c, self.x0, self.x1, self.y0, self.y1):
                s.append(f"\\draw[{st}] " + " -- ".join(self.P(x, y) for x, y in t) + ";")
        s.append("\\end{scope}")
        for c in self.curvas:
            for x, cerrado in c.extremos:
                y = _eval(c.f, x)
                if y is not None and self.y0 <= y <= self.y1:
                    s.append(f"\\draw[{c.color}, fill={'' + c.color if cerrado else 'white'}, line width=0.8pt] {self.P(x, y)} circle (2.2pt);")
            if c.discreta is not None:
                for x in c.discreta:
                    y = _eval(c.f, x)
                    if y is not None and self.y0 <= y <= self.y1:
                        s.append(f"\\fill[{c.color}] {self.P(x, y)} circle (2.3pt);")
        muestras = self._muestras()
        # números de los ejes: se omiten si chocan con una curva o un punto
        mx, my = self.marcas

        def valores(v0, v1, m, lista):
            if lista is not None:
                return [v for v in lista if v0 <= v <= v1 + 1e-9]
            out, v = [], math.ceil(v0 / m - 1e-9) * m
            while v <= v1 + 1e-9:
                out.append(v)
                v += m
            return out
        for v in valores(self.x0, self.x1, mx, self.xmarcas):
            if abs(v - ey) > 1e-9 and self.x0 < v < self.x1 + 1e-9:
                X, Y = self.X(v), self.Y(ex)
                w = _ancho_txt(self.xfmt(v))
                libre = self.titulos is not None or not self._choca(muestras, X - w / 2 - 0.02, X + w / 2 + 0.02, Y - 0.36, Y + 0.02)
                if self.xabajo:
                    s.append(f"\\draw ({_f(X)},{_f(Y + 0.06)}) -- ({_f(X)},{_f(Y - 0.06)});")
                    s.append(f"\\node[below, inner sep=2pt] at ({_f(X)},{_f(self.Y(self.y0))}) {{${self.xfmt(v)}$}};")
                    continue
                s.append(f"\\draw ({_f(X)},{_f(Y + 0.06)}) -- ({_f(X)},{_f(Y - 0.06)})"
                         + (f" node[below, inner sep=1.5pt] {{${self.xfmt(v)}$}};" if libre else ";"))
        for v in valores(self.y0, self.y1, my, self.ymarcas):
            if abs(v - ex) > 1e-9 and self.y0 < v < self.y1 + 1e-9:
                X, Y = self.X(ey), self.Y(v)
                w = _ancho_txt(self.fmt(v))
                libre = self.titulos is not None or not self._choca(muestras, X - w - 0.06, X + 0.02, Y - 0.15, Y + 0.15)
                s.append(f"\\draw ({_f(X + 0.06)},{_f(Y)}) -- ({_f(X - 0.06)},{_f(Y)})"
                         + (f" node[left, inner sep=1.5pt] {{${self.fmt(v)}$}};" if libre else ";"))
        if self.x0 <= 0 <= self.x1 and self.y0 <= 0 <= self.y1 and self.titulos is None:
            libre = not self._choca(muestras, self.X(0) - 0.3, self.X(0), self.Y(0) - 0.32, self.Y(0))
            if libre:
                s.append(f"\\node[below left, inner sep=1.5pt] at {self.P(0, 0)} {{$0$}};")
        elif self.titulos is not None and self.x0 == 0 and self.y0 == 0:
            s.append(f"\\node[below left, inner sep=1.5pt] at (0,0) {{$0$}};")
        # puntos destacados con su rótulo en la posición libre
        for x, y, rot, pos, color, abierto in self.puntos:
            if abierto:
                s.append(f"\\draw[{color}, fill=white, line width=0.8pt] {self.P(x, y)} circle (2.2pt);")
            else:
                s.append(f"\\fill[{color}] {self.P(x, y)} circle (2.3pt);")
            if rot:
                s.append(f"\\node[{self._pos_libre(x, y, rot, pos, muestras)}, inner sep=1.5pt] at {self.P(x, y)} {{{rot}}};")
        s += self.extra
        return s

    def _pos_libre(self, px, py, tx, pref, muestras):
        w, h = _ancho_txt(tx), 0.34
        W, H = self.X(self.x1), self.Y(self.y1)
        orden = ([pref] if pref in POS else []) + [p for p in POS if p != pref]
        X, Y = self.X(px), self.Y(py)
        otros = [m for m in muestras if (m[0], m[1]) != (px, py)]
        ex = self.Y(0) if self.y0 <= 0 <= self.y1 else 0
        ey = self.X(0) if self.x0 <= 0 <= self.x1 else 0

        def costo(p):
            dx, dy, sx, sy = POS[p]
            cx = X + dx + (w / 2) * sx
            cy = Y + dy + (h / 2) * sy
            b = (cx - w / 2, cx + w / 2, cy - h / 2, cy + h / 2)
            choques = sum(1 for x, y in otros if b[0] <= self.X(x) <= b[1] and b[2] <= self.Y(y) <= b[3])
            fuera = (b[0] < -0.1) + (b[1] > W + 0.1) + (b[2] < -0.1) + (b[3] > H + 0.1)
            ejes = (b[0] < ey < b[1]) + (b[2] < ex < b[3])
            return (choques, ejes, fuera, orden.index(p))
        return min(orden, key=costo)

    def leyenda(self):
        items = [(c.nombre, c.color, c.punteada) for c in self.curvas if c.nombre]
        if not items:
            return []
        txt = r"\quad ".join(f"\\textcolor{{{col}}}{{{_MUESTRA[_TRAZO.get(pu, ', dashed' if pu else '')]}}}\\,{n}" for n, col, pu in items)
        y = self.Y(0 if self.y0 <= 0 <= self.y1 else self.y0)
        baja = (0.55 if self.titulos is None else 0.95) + (0.4 if self.xabajo else 0)
        return [f"\\node[below, inner sep=2pt] at ({_f(self.X(self.x1) / 2)},{_f(min(0, y) - baja)}) {{{txt}}};"]

    def figura(self, escala=1):
        return tikz(self.cuerpo() + self.leyenda(), escala)

    def dims(self):
        return self.X(self.x1), self.Y(self.y1)


def tikz(lineas, escala=1):
    cuerpo = "\n".join("  " + c for c in lineas)
    return f"\\begin{{tikzpicture}}[scale={_f(escala)}, font=\\scriptsize]\n{cuerpo}\n\\end{{tikzpicture}}"


def paneles(planos, titulos=("I", "II", "III", "IV"), sep=0.9):
    """Dos o cuatro planos del mismo tamaño en filas de dos, cada uno con su número romano arriba, fuera del dibujo."""
    W = max(p.dims()[0] for p in planos)
    H = max(p.dims()[1] for p in planos)
    out = []
    for i, p in enumerate(planos):
        x, y = (i % 2) * (W + sep + 0.35), -(i // 2) * (H + sep + 0.55)
        cuerpo = "\n".join(p.cuerpo() + p.leyenda())
        out.append(f"\\begin{{scope}}[shift={{({_f(x)},{_f(y)})}}]\n"
                   f"\\node[font=\\bfseries\\small, anchor=south] at ({_f(-0.35)},{_f(H + 0.15)}) {{{titulos[i]}}};\n"
                   f"{cuerpo}\n\\end{{scope}}")
    return tikz(out)


# ------------------------------------------------------------------ números y expresiones en LaTeX
def _num(v):
    """Número para un eje: entero sin decimales, decimal con coma."""
    if abs(v - round(v)) < 1e-9:
        return str(int(round(v)))
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return s.replace(".", "{,}")
