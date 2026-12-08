"""geo.py · Herramientas comunes de las fábricas de Geometría.

- G(v): medida de un ángulo (Fraction en grados) -> LaTeX sexagesimal: 58^\\circ, 52^\\circ 30', 12^\\circ 5' 30''.
- Fig: figura TikZ armada con coordenadas calculadas en Python, con el estándar de docs/GEOMETRIA.md:
  trazo negro (estilo geo), arcos delgados con el nombre dentro de la abertura (angx), vértices por fuera,
  medidas en el enunciado y no en la figura. Como las coordenadas salen de los mismos datos del enunciado,
  la figura siempre coincide con la solución.
- Figuras: registro de las figuras de un contenido (código <contenido>-Fnnn, sin repetir dibujos iguales);
  escribe figuras/<código>.tex. El .svg lo genera herramientas/figuras_svg.py.
- Figuras paramétricas: rectas paralelas con transversal, ángulos alrededor de un punto, rectas que se cortan,
  zigzag entre paralelas, triángulo con ángulo exterior, polígono a partir de sus ángulos y transportador."""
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
from fractions import Fraction as Q

RAIZ = os.path.abspath(__file__).split(os.sep + "herramientas" + os.sep)[0]


# ------------------------------------------------------------------ formato de medidas
def G(v):
    """Grados (int, Fraction o float exacto) -> 52^\\circ 30' (sin $)."""
    v = Q(v).limit_denominator(3600)
    s = "-" if v < 0 else ""
    v = abs(v)
    g = int(v)
    r = (v - g) * 60
    m = int(r)
    seg = (r - m) * 60
    out = f"{g}^\\circ"
    if m or seg:
        out += f" {m}'"
    if seg:
        out += f" {int(seg)}''"
    return s + out


def Gd(v):
    """Grados en forma decimal con coma: 52{,}5^\\circ."""
    v = Q(v)
    if v.denominator == 1:
        return f"{v.numerator}^\\circ"
    s = f"{float(v):.4f}".rstrip("0").rstrip(".")
    return s.replace(".", "{,}") + "^\\circ"


def g(v):
    """$G(v)$ con signos de dólar."""
    return f"${G(v)}$"


# ------------------------------------------------------------------ figura
def _f(x):
    s = f"{x:.3f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


class Fig:
    """Figura TikZ. Los puntos se guardan con sus coordenadas para poder orientar los arcos."""

    def __init__(self, scale=0.8):
        self.scale = scale
        self.P = {}
        self.cmd = []

    def pt(self, n, x, y, nombre=None, pos=None):
        """Coordenada n. nombre: rótulo del vértice (cursiva, por fuera); pos: ancla TikZ (below left, ...)."""
        self.P[n] = (x, y)
        self.cmd.append(f"\\coordinate ({n}) at ({_f(x)},{_f(y)});")
        if nombre:
            self.cmd.append(f"\\node[{pos or 'below'}, inner sep=2pt] at ({n}) {{${nombre}$}};")
        return n

    def polar(self, n, c, ang, r, nombre=None, pos=None):
        cx, cy = self.P[c]
        return self.pt(n, cx + r * math.cos(math.radians(ang)), cy + r * math.sin(math.radians(ang)), nombre, pos)

    def draw(self, s):
        self.cmd.append(s)

    def dir(self, v, p):
        (vx, vy), (px, py) = self.P[v], self.P[p]
        return math.degrees(math.atan2(py - vy, px - vx)) % 360

    def abertura(self, v, p1, p2):
        """Medida (grados) del ángulo convexo p1-v-p2."""
        d = (self.dir(v, p2) - self.dir(v, p1)) % 360
        return min(d, 360 - d)

    def arco(self, v, p1, p2, nombre="", r=None, recto=False):
        """Arco del ángulo convexo p1-v-p2 con su nombre dentro de la abertura. recto: marca de ángulo recto."""
        if recto:
            self.cmd.append(f"\\recto{{{p1}}}{{{v}}}{{{p2}}}")
            return
        a = self.abertura(v, p1, p2)
        if (self.dir(v, p2) - self.dir(v, p1)) % 360 > 180:
            p1, p2 = p2, p1
        if r is None:
            r = 6 if a >= 50 else (7.5 if a >= 35 else 9)
        lab = f', "${nombre}$"' if nombre else ""
        self.cmd.append(f"\\pic[angx={_f(r)}mm{lab}] {{angle={p1}--{v}--{p2}}};")

    def arco_reflejo(self, v, p1, p2, nombre="", r=5):
        """Arco del ángulo cóncavo (mayor que 180°) que va de p1 a p2 en sentido antihorario."""
        lab = f', "${nombre}$"' if nombre else ""
        if (self.dir(v, p2) - self.dir(v, p1)) % 360 < 180:
            p1, p2 = p2, p1
        self.cmd.append(f"\\pic[angx={_f(r)}mm{lab}] {{angle={p1}--{v}--{p2}}};")

    def texto(self, x, y, t, op="font=\\small"):
        self.cmd.append(f"\\node[{op}] at ({_f(x)},{_f(y)}) {{{t}}};")

    def tex(self, noescala=False):
        cuerpo = "\n".join("  " + c for c in self.cmd)
        s = f"\\begin{{tikzpicture}}[geo, scale={_f(self.scale)}]\n{cuerpo}\n\\end{{tikzpicture}}"
        return s + ("\\noescala" if noescala else "")


class Figuras:
    """Registro de las figuras de un contenido: mismo dibujo -> mismo código."""

    def __init__(self, cod):
        self.cod = cod
        self.fuentes = {}

    def __call__(self, tikz):
        for k, v in self.fuentes.items():
            if v == tikz:
                return k
        k = f"{self.cod}-F{len(self.fuentes) + 1:03d}"
        self.fuentes[k] = tikz
        return k

    def m(self, tikz):
        """Marca [[fig:...]] lista para el texto."""
        return f"[[fig:{self(tikz)}]]"

    def fila(self, tikzs):
        """Varias figuras lado a lado (ilustraciones de la teoría), centradas."""
        return self.m("\\begin{center}" + "\\qquad\n".join(tikzs) + "\\end{center}")

    def escribir(self):
        d = rutas.dir_figuras(self.cod, crear=True)
        for f in os.listdir(d):  # borra las figuras antiguas de este contenido
            if f.startswith(self.cod + "-F"):
                os.remove(os.path.join(d, f))
        for k, v in self.fuentes.items():
            with open(os.path.join(d, k + ".tex"), "w", encoding="utf-8") as fh:
                fh.write((v if v.startswith("\\begin{center}") else "\\begin{center}" + v + "\\end{center}") + "\n")
        print(f"{self.cod}: {len(self.fuentes)} figuras")


# ------------------------------------------------------------------ figuras paramétricas
def paralelas(theta, arcos=None, numeros=False, scale=0.8):
    """L1 (arriba) y L2 (abajo) paralelas cortadas por la transversal T, que forma theta con la dirección derecha.
    Posiciones como en la ficha: 1 a 4 en L1 y 5 a 8 en L2 (1 arriba-derecha, 2 arriba-izquierda,
    3 abajo-izquierda, 4 abajo-derecha). arcos: {posición: nombre}. numeros: rotula las 8 posiciones."""
    F = Fig(scale)
    h, c = 2.0, 2.6
    t = math.radians(theta)
    ct = math.cos(t) / math.sin(t)
    F.draw(f"\\draw[paralela=0.93] (-0.3,{_f(h)}) -- (5.5,{_f(h)}) node[right] {{$L_1$}};")
    F.draw("\\draw[paralela=0.93] (-0.3,0) -- (5.5,0) node[right] {$L_2$};")
    F.pt("Q", c + h / 2 * ct, h)
    F.pt("P", c - h / 2 * ct, 0)
    e = 0.85
    F.pt("T1", c + (h / 2 + e) * ct, h + e)
    F.pt("T0", c - (h / 2 + e) * ct, -e)
    F.draw("\\draw (T0) -- (T1) node[above] {$T$};")
    for v, base in (("Q", 0), ("P", 4)):
        x, y = F.P[v]
        F.pt(v + "r", x + 1, y)
        F.pt(v + "l", x - 1, y)
        F.pt(v + "u", x + math.cos(t), y + math.sin(t))
        F.pt(v + "d", x - math.cos(t), y - math.sin(t))
        rayos = {1: (v + "r", v + "u"), 2: (v + "u", v + "l"), 3: (v + "l", v + "d"), 4: (v + "d", v + "r")}
        bis = {1: theta / 2, 2: (theta + 180) / 2, 3: 180 + theta / 2, 4: 270 + theta / 2}
        for k in range(1, 5):
            if numeros:
                rr = 0.42 if k in (1, 3) else 0.38
                a = math.radians(bis[k])
                F.texto(x + rr * math.cos(a), y + rr * math.sin(a), f"${base + k}$", "font=\\small")
            if arcos and base + k in arcos:
                F.arco(v, *rayos[k], arcos[base + k])
    return F.tex()


def medida_pos(theta, pos):
    """Medida del ángulo en la posición pos (1..8) si la transversal forma theta."""
    return theta if pos % 2 else 180 - theta


def theta_para(medida, pos):
    """Inclinación de la transversal para que el ángulo en pos mida 'medida'."""
    return medida if pos % 2 else 180 - medida


def rayos(dirs, arcos, nombres=None, linea=None, rectos=(), scale=0.8, largo=2.2, vertice="O"):
    """Rayos desde O en las direcciones dirs (grados). arcos: [(i, j, nombre)] entre los rayos i y j.
    nombres: rótulo del extremo de cada rayo (o None). linea: pares de rayos que se dibujan como una recta."""
    F = Fig(scale)
    F.pt("O", 0, 0)
    for i, d in enumerate(dirs):
        F.polar(f"R{i}", "O", d, largo)
    for i, d in enumerate(dirs):
        F.draw(f"\\draw (O) -- (R{i});")
        if nombres and nombres[i]:
            F.polar(f"N{i}", "O", d, largo + 0.32)
            F.draw(f"\\node at (N{i}) {{${nombres[i]}$}};")
    F.draw(f"\\fill (O) circle (1.3pt); \\node[below, inner sep=3pt] at (O) {{${vertice}$}};" if vertice else "")
    for i, j, n in arcos:
        F.arco("O", f"R{i}", f"R{j}", n)
    for i, j in rectos:
        F.arco("O", f"R{i}", f"R{j}", recto=True)
    return F.tex()


def zigzag(alfa, beta, lado="der", nombres=("\\alpha", "\\beta", "x"), scale=0.8):
    """Punto P entre L1 y L2 unido con A en L1 y B en L2. alfa: ángulo en A con L1; beta: en B con L2.
    El ángulo en P mide alfa+beta. lado: P a la derecha ('der') o a la izquierda ('izq') de A y B."""
    F = Fig(scale)
    h, py = 2.2, 1.1
    F.draw(f"\\draw[paralela=0.93] (-0.3,{_f(h)}) -- (5,{_f(h)}) node[right] {{$L_1$}};")
    F.draw("\\draw[paralela=0.93] (-0.3,0) -- (5,0) node[right] {$L_2$};")
    ta, tb = math.tan(math.radians(alfa)), math.tan(math.radians(beta))
    if lado == "der":
        px = 3.9
        F.pt("P", px, py, "P", "right")
        F.pt("A", px - (h - py) / ta, h, "A", "above")
        F.pt("B", px - py / tb, 0, "B", "below")
        F.pt("Ar", px + 0.8, h)
        F.pt("Br", px + 0.8, 0)
        F.draw("\\draw (A) -- (P) -- (B);")
        F.arco("A", "P", "Ar", nombres[0])
        F.arco("B", "Br", "P", nombres[1])
    else:
        px = 0.6
        F.pt("P", px, py, "P", "left")
        F.pt("A", px + (h - py) / ta, h, "A", "above")
        F.pt("B", px + py / tb, 0, "B", "below")
        F.pt("Ar", -0.3, h)
        F.pt("Br", -0.3, 0)
        F.draw("\\draw (A) -- (P) -- (B);")
        F.arco("A", "Ar", "P", nombres[0])
        F.arco("B", "P", "Br", nombres[1])
    F.arco("P", "A", "B", nombres[2])
    return F.tex()


def triangulo(alfa, beta, nombres=("\\alpha", "\\beta", "\\gamma"), exterior=None, nombre_ext="x",
              vertices=("A", "B", "C"), paralela=False, base=4.0, scale=0.8, marcas=None, lados=None, recto=None):
    """Triángulo ABC con ángulo alfa en A y beta en B (AB horizontal). nombres: rótulos de los ángulos
    interiores (None para no marcar). exterior: 'B' o 'C' marca el ángulo exterior en ese vértice.
    paralela: dibuja L1 por C paralela a AB (L2)."""
    F = Fig(scale)
    gamma = 180 - alfa - beta
    t = base * math.sin(math.radians(beta)) / math.sin(math.radians(alfa + beta))
    cx, cy = t * math.cos(math.radians(alfa)), t * math.sin(math.radians(alfa))
    F.pt("A", 0, 0, vertices[0], "below left")
    F.pt("B", base, 0, vertices[1], "below right" if exterior != "B" else "below")
    F.pt("C", cx, cy, vertices[2], "above left" if (paralela or exterior == "C") else "above")
    if paralela:
        lo, hi = min(-0.4, cx - 1.2), max(base + 0.6, cx + 1.4)
        F.draw(f"\\draw[paralela=0.95] ({_f(lo)},{_f(cy)}) -- ({_f(hi)},{_f(cy)}) node[right] {{$L_1$}};")
        F.draw(f"\\draw[paralela=0.95] ({_f(lo)},0) -- ({_f(hi)},0) node[right] {{$L_2$}};")
    F.draw("\\draw (A) -- (B) -- (C) -- cycle;")
    for lado, estilo in (marcas or {}).items():
        F.draw(f"\\draw[{estilo}] ({lado[0]}) -- ({lado[1]});")
    for lado, texto in (lados or {}).items():
        F.draw(f"\\med{{{lado[0]}}}{{{lado[1]}}}{{${texto}$}}")
    for v, p1, p2, n in (("A", "B", "C", nombres[0]), ("B", "C", "A", nombres[1]), ("C", "A", "B", nombres[2])):
        if recto == v:
            F.arco(v, p1, p2, recto=True)
        elif n:
            F.arco(v, p1, p2, n)
    if exterior == "B":
        F.pt("D", base + 1.3, 0)
        F.draw("\\draw (B) -- (D);")
        F.arco("B", "D", "C", nombre_ext)
    elif exterior == "C":
        F.polar("D", "C", alfa, 1.2)
        F.draw("\\draw (C) -- (D);")
        F.arco("C", "D", "B", nombre_ext)
    elif exterior == "A":
        F.pt("D", -1.3, 0)
        F.draw("\\draw (A) -- (D);")
        F.arco("A", "C", "D", nombre_ext)
    _ = gamma
    return F.tex()


def poligono(interiores, nombres, vertices=None, scale=0.6, lados=None):
    """Polígono convexo con los ángulos interiores dados (en orden antihorario desde el vértice de abajo a la
    izquierda). nombres: rótulo de cada ángulo (None: sin arco). Los dos últimos lados se calculan para cerrar."""
    n = len(interiores)
    assert abs(sum(interiores) - 180 * (n - 2)) < 1e-9
    dirs = [0.0]
    for k in range(1, n):
        dirs.append(dirs[-1] + 180 - interiores[k])
    u = [(math.cos(math.radians(d)), math.sin(math.radians(d))) for d in dirs]
    candidatos = [lados] if lados else [[4.0] + [3.2] * (n - 3), [4.5] + [2.6] * (n - 3), [5.0] + [2.2] * (n - 3),
                                         [3.6] + [3.6] * (n - 3), [5.2, 3.0] + [2.0] * max(0, n - 4)]
    for L in candidatos:
        L = list(L)[: n - 2]
        sx = sum(l * u[k][0] for k, l in enumerate(L))
        sy = sum(l * u[k][1] for k, l in enumerate(L))
        (a1, b1), (a2, b2) = u[n - 2], u[n - 1]
        det = a1 * b2 - a2 * b1
        p = (-sx * b2 + sy * a2) / det
        q = (-a1 * sy + b1 * sx) / det
        if p > 1.2 and q > 1.2:
            L += [p, q]
            break
    else:
        raise ValueError("no se pudo cerrar el polígono")
    F = Fig(scale)
    vertices = vertices or [None] * n
    x = y = 0.0
    pts = []
    for k in range(n):
        pts.append((x, y))
        x += L[k] * u[k][0]
        y += L[k] * u[k][1]
    cx = sum(p[0] for p in pts) / n
    cy = sum(p[1] for p in pts) / n
    for k, (px, py) in enumerate(pts):
        a = math.degrees(math.atan2(py - cy, px - cx))
        pos = ["right", "above right", "above", "above left", "left", "below left", "below", "below right"][
            int(((a + 22.5) % 360) // 45)]
        F.pt(f"V{k}", px, py, vertices[k], pos)
    F.draw("\\draw " + " -- ".join(f"(V{k})" for k in range(n)) + " -- cycle;")
    for k in range(n):
        if nombres[k]:
            F.arco(f"V{k}", f"V{(k + 1) % n}", f"V{(k - 1) % n}", nombres[k])
    return F.tex()


def transportador(a1, a2, scale=0.75):
    """Transportador con dos rayos en las direcciones a1 y a2 (múltiplos de 5). La figura es el dato."""
    r = 2.4
    s = [f"\\begin{{tikzpicture}}[geo, scale={_f(scale)}]",
         f"  \\fill[gray!8] ({r},0) arc (0:180:{r}) -- cycle;",
         f"  \\draw[thin] (-{r},0) -- ({r},0); \\draw[thin] ({r},0) arc (0:180:{r});",
         f"  \\foreach \\a in {{0,10,...,180}} \\draw[thin] (\\a:{r - 0.22}) -- (\\a:{r});",
         f"  \\foreach \\a in {{5,15,...,175}} \\draw[thin] (\\a:{r - 0.12}) -- (\\a:{r});",
         f"  \\foreach \\a in {{0,30,...,180}} \\node[font=\\scriptsize] at (\\a:{r + 0.3}) {{$\\a$}};",
         f"  \\draw[-{{Latex[length=2mm]}}, line width=1pt] (0,0) -- ({a1}:{r});",
         f"  \\draw[-{{Latex[length=2mm]}}, line width=1pt] (0,0) -- ({a2}:{r});",
         "  \\fill (0,0) circle (1.4pt);",
         "\\end{tikzpicture}"]
    return "\n".join(s)


def pareja(criterio, scale=0.7):
    """Dos triángulos ABC y DEF (DEF es el reflejo de ABC) con las marcas de un criterio de congruencia:
    'LAL', 'ALA', 'LLL', 'LLA' (ángulo opuesto al lado mayor) o 'AAA' (el segundo, más pequeño)."""
    F = Fig(scale)
    A, B, C = (0, 0), (2.8, 0), (0.9, 1.8)
    k = 0.7 if criterio == "AAA" else 1.0
    ox = 7.6
    D, E, Fp = (ox, 0), (ox - 2.8 * k, 0), (ox - 0.9 * k, 1.8 * k)
    for n, p, pos in (("A", A, "below left"), ("B", B, "below right"), ("C", C, "above"),
                      ("D", D, "below right"), ("E", E, "below left"), ("F", Fp, "above")):
        F.pt(n, p[0], p[1], n, pos)
    F.draw("\\draw (A) -- (B) -- (C) -- cycle; \\draw (D) -- (E) -- (F) -- cycle;")
    lados = {"LAL": [("AB", "DE", "l1"), ("AC", "DF", "l2")], "ALA": [("AB", "DE", "l1")],
             "LLL": [("AB", "DE", "l1"), ("BC", "EF", "l2"), ("CA", "FD", "l3")],
             "LLA": [("AB", "DE", "l1"), ("AC", "DF", "l2")], "AAA": []}[criterio]
    angs = {"LAL": [("A", "D", 1)], "ALA": [("A", "D", 1), ("B", "E", 2)], "LLL": [],
            "LLA": [("C", "F", 1)], "AAA": [("A", "D", 1), ("B", "E", 2), ("C", "F", 3)]}[criterio]
    for l1, l2, est in lados:
        F.draw(f"\\draw[{est}] ({l1[0]}) -- ({l1[1]}); \\draw[{est}] ({l2[0]}) -- ({l2[1]});")
    otros = {"A": ("B", "C"), "B": ("C", "A"), "C": ("A", "B"), "D": ("E", "F"), "E": ("F", "D"), "F": ("D", "E")}
    for v1, v2, n in angs:
        for v in (v1, v2):
            for j in range(n):
                F.arco(v, *otros[v], "", r=4 + 1.3 * j)
    return F.tex()
