"""amp_geo_util.py · Utilidades de los generadores de geometria_ampliacion.py.

- Reg(cod): registro de las figuras de la ampliación de un contenido. Usa el código <contenido>-Gnnn (no -Fnnn),
  para que la fábrica del contenido, que borra y reescribe sus figuras -Fnnn, no las toque. Mismo dibujo -> mismo
  código. escribir() guarda solo las figuras que quedaron citadas en ejercicios.json.
- Formato: R (rojo), M ($\\ro{..}$), N (número con coma decimal), g (grados sexagesimales con $).
- Figuras simples que se reutilizan en varios niveles: puntos en una recta, triángulo por coordenadas,
  polígono por coordenadas (con o sin cuadrícula) y rayos desde un punto."""
import json
import math
import os
import re
import sys
from fractions import Fraction as Q  # noqa: F401

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from amp_util import DEC  # noqa: E402
from geo import RAIZ, G, Fig, _f  # noqa: E402,F401

SEN = "\\operatorname{sen}"
LETRAS = "ABCDEFGHIJKLMNPQRSTUVW"


def R(t):
    return f"\\ro{{{t}}}"


def M(t):
    return "$" + R(t) + "$"


def N(v, k=2):
    return DEC(v, k)


def g(v):
    return f"${G(v)}$"


def lim(gen, n):
    """El generador entrega a lo más n ejercicios de cada dificultad (para que una misma plantilla no se repita
    demasiado: el resto del subtema lo cubren los otros generadores)."""
    usados = {}

    def f(d, rng):
        if usados.get(d, 0) >= n:
            return None
        r = gen(d, rng)
        if r is not None:
            usados[d] = usados.get(d, 0) + 1
        return r
    f.limitado = True
    return f


class Reg:
    def __init__(self, cod):
        self.cod = cod
        self.fuentes = {}
        self.ix = {}

    def __call__(self, tikz):
        k = self.ix.get(tikz)
        if k is None:
            k = f"{self.cod}-G{len(self.fuentes) + 1:03d}"
            self.fuentes[k] = tikz
            self.ix[tikz] = k
        return k

    def con(self, texto, tikz):
        """Enunciado seguido de su figura (salto de línea y marca [[fig:...]])."""
        return f"{texto}\\\\[[fig:{self(tikz)}]]"

    def solo(self, tikz):
        return f"[[fig:{self(tikz)}]]"

    def escribir(self, carpeta):
        doc = json.load(open(os.path.join(RAIZ, carpeta, "ejercicios.json"), encoding="utf-8"))
        usadas = set()
        for e in doc["ejercicios"]:
            usadas |= set(re.findall(r"\[\[fig:([A-Z0-9-]+)\]\]", e["enunciado"] + e["solucion"]))
        d = os.path.join(RAIZ, "figuras")
        quedan = {k: "\\begin{center}" + v + "\\end{center}\n" for k, v in self.fuentes.items() if k in usadas}
        for f in os.listdir(d):
            if f.startswith(self.cod + "-G") and f.rsplit(".", 1)[0] not in quedan:
                os.remove(os.path.join(d, f))
        n = 0
        for k, txt in quedan.items():
            ruta = os.path.join(d, k + ".tex")
            if not (os.path.exists(ruta) and open(ruta, encoding="utf-8").read() == txt):
                with open(ruta, "w", encoding="utf-8") as fh:
                    fh.write(txt)
            n += 1
        return n


# ------------------------------------------------------------------ figuras simples
def tikz(cuerpo, scale=0.8):
    if isinstance(cuerpo, (list, tuple)):
        cuerpo = "\n".join("  " + c for c in cuerpo)
    return f"\\begin{{tikzpicture}}[geo, scale={_f(scale)}]\n{cuerpo}\n\\end{{tikzpicture}}"


def recta_puntos(nombres, xs, scale=0.8, flechas=True, cotas=None):
    """Recta con puntos (nombre debajo). cotas: [(i, j, texto)] cota sobre la recta entre los puntos i y j."""
    s = [f"\\draw[{'<->' if flechas else ''}] ({_f(xs[0] - 0.7)},0) -- ({_f(xs[-1] + 0.7)},0);"]
    for n, x in zip(nombres, xs):
        s.append(f"\\fill ({_f(x)},0) circle (1.5pt) node[below=2pt] {{${n}$}};")
    for k, (i, j, t) in enumerate(cotas or []):
        y = 0.35 + 0.42 * (k % 2)
        s.append(f"\\draw[thin, |<->|] ({_f(xs[i])},{_f(y)}) -- node[above, font=\\small, inner sep=1pt] {{{t}}} ({_f(xs[j])},{_f(y)});")
    return tikz(s, scale)


def poli(pts, nombres=None, scale=0.6, estilo="fig", lados=None, angulos=None, rectos=(), marcas=None, extra=()):
    """Polígono por coordenadas. nombres: rótulo de cada vértice (por fuera, según el centro). lados: {i: texto} rótulo
    del lado i -> i+1 (por fuera, \\med). angulos: {i: nombre} arco del ángulo interior en i. rectos: vértices con
    marca de ángulo recto. marcas: {i: 'l1'} marca de igualdad en el lado i."""
    n = len(pts)
    F = Fig(scale)
    cx = sum(p[0] for p in pts) / n
    cy = sum(p[1] for p in pts) / n
    for k, (x, y) in enumerate(pts):
        nom = nombres[k] if nombres else None
        a = math.degrees(math.atan2(y - cy, x - cx))
        pos = ["right", "above right", "above", "above left", "left", "below left", "below", "below right"][
            int(((a + 22.5) % 360) // 45) % 8]
        F.pt(f"V{k}", x, y, nom, pos)
    # orientación antihoraria para que \med quede por fuera
    area2 = sum(pts[i][0] * pts[(i + 1) % n][1] - pts[(i + 1) % n][0] * pts[i][1] for i in range(n))
    F.draw(f"\\draw[{estilo}] " + " -- ".join(f"(V{k})" for k in range(n)) + " -- cycle;")
    for i, est in (marcas or {}).items():
        F.draw(f"\\draw[{est}] (V{i}) -- (V{(i + 1) % n});")
    for i, t in (lados or {}).items():
        p, q = (f"V{i}", f"V{(i + 1) % n}") if area2 > 0 else (f"V{(i + 1) % n}", f"V{i}")
        F.draw(f"\\med{{{p}}}{{{q}}}{{{t}}}")
    for i in rectos:
        F.arco(f"V{i}", f"V{(i + 1) % n}", f"V{(i - 1) % n}", recto=True)
    for i, nom in (angulos or {}).items():
        F.arco(f"V{i}", f"V{(i + 1) % n}", f"V{(i - 1) % n}", nom)
    for e in extra:
        F.draw(e)
    return F.tex()


def malla(w, h, polis=(), huecos=(), puntos=(), scale=0.45, x0=0, y0=0, sombra=()):
    """Cuadrícula de w x h con polígonos en los nodos. La figura es el dato."""
    s = [f"\\draw[gray!35, very thin] ({x0},{y0}) grid ({x0 + w},{y0 + h});"]
    for p in polis:
        s.append("\\draw[fig] " + " -- ".join(f"({_f(x)},{_f(y)})" for x, y in p) + " -- cycle;")
    for p in sombra:
        s.append("\\draw[line width=0.8pt, somb] " + " -- ".join(f"({_f(x)},{_f(y)})" for x, y in p) + " -- cycle;")
    for p in huecos:
        s.append("\\draw[line width=0.8pt, fill=white] " + " -- ".join(f"({_f(x)},{_f(y)})" for x, y in p) + " -- cycle;")
    for n, (x, y), pos in puntos:
        s.append(f"\\fill ({_f(x)},{_f(y)}) circle (2pt) node[{pos}, inner sep=1.5pt, font=\\small] {{${n}$}};")
    return tikz(s, scale)


def plano(xm, xM, ym, yM, puntos=(), polis=(), segs=(), circs=(), vecs=(), imag=(), scale=0.45, ejes_extra=()):
    """Plano cartesiano con cuadrícula. puntos: [(nombre, (x, y), pos)]; vecs: [(origen, extremo, nombre)]."""
    s = [f"\\plano{{{xm}}}{{{xM}}}{{{ym}}}{{{yM}}}"]
    for e in ejes_extra:
        s.append(f"\\draw[aux, thick] {e};")
    for p in polis:
        s.append("\\draw[fig, fill opacity=0.6] " + " -- ".join(f"({_f(x)},{_f(y)})" for x, y in p) + " -- cycle;")
    for p in imag:
        s.append("\\draw[img, fill opacity=0.6] " + " -- ".join(f"({_f(x)},{_f(y)})" for x, y in p) + " -- cycle;")
    for (h, k), r in circs:
        s.append(f"\\draw[line width=0.9pt, azul] ({_f(h)},{_f(k)}) circle ({_f(r)});")
    for (x1, y1), (x2, y2) in segs:
        s.append(f"\\draw[line width=0.9pt] ({_f(x1)},{_f(y1)}) -- ({_f(x2)},{_f(y2)});")
    for o, e, n in vecs:
        lab = f" node[midway, above left, font=\\small, inner sep=1pt] {{$\\vec{{{n}}}$}}" if n else ""
        s.append(f"\\draw[vec] ({_f(o[0])},{_f(o[1])}) -- ({_f(e[0])},{_f(e[1])}){lab};")
    for n, (x, y), pos in puntos:
        s.append(f"\\fill ({_f(x)},{_f(y)}) circle (3pt) node[{pos}, inner sep=1.5pt, font=\\small, fill=white, "
                 f"fill opacity=0.8, text opacity=1] {{${n}$}};")
    return tikz(s, scale)


def caja_plano(pts, margen=1):
    """Límites enteros del plano que contiene los puntos (incluye siempre el origen)."""
    xs = [p[0] for p in pts] + [0]
    ys = [p[1] for p in pts] + [0]
    return (math.floor(min(xs)) - margen, math.ceil(max(xs)) + margen,
            math.floor(min(ys)) - margen, math.ceil(max(ys)) + margen)


def pos_fuera(p, centro):
    a = math.degrees(math.atan2(p[1] - centro[1], p[0] - centro[0]))
    return ["right", "above right", "above", "above left", "left", "below left", "below", "below right"][
        int(((a + 22.5) % 360) // 45) % 8]


def cp(p):
    return f"({N(p[0])},{N(p[1])})".replace("{,}", "{,}")


def tri_angulos(alfa, beta, base=4.0):
    """Coordenadas de un triángulo con ángulo alfa en A=(0,0) y beta en B=(base,0)."""
    t = base * math.sin(math.radians(beta)) / math.sin(math.radians(alfa + beta))
    return [(0, 0), (base, 0), (t * math.cos(math.radians(alfa)), t * math.sin(math.radians(alfa)))]


def tri_lados(a, b, c, escala=None, largo=4.0):
    """Triángulo con lados BC=a, CA=b, AB=c (AB horizontal). Devuelve A, B, C."""
    k = escala or largo / max(a, b, c)
    cx = (b * b + c * c - a * a) / (2 * c)
    cy = math.sqrt(max(b * b - cx * cx, 0))
    return [(0, 0), (c * k, 0), (cx * k, cy * k)]


REGS = {}


def reg(cod):
    """Registro nuevo de figuras para el contenido (uno por ejecución)."""
    REGS[cod] = Reg(cod)
    return REGS[cod]
