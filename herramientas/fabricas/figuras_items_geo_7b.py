"""Figuras de los ítems de alternativas de Geometría de 7° básico (ver figuras_items_geo.py)."""
import math

from geo import Fig, _f, paralelas, poligono, rayos, triangulo

FIGURAS = {}


def fig(id_):
    def reg(f):
        FIGURAS[id_] = f()
        return f
    return reg


def T(cuerpo, scale=0.8):
    return f"\\begin{{tikzpicture}}[geo, scale={_f(scale)}]\n{cuerpo}\n\\end{{tikzpicture}}"


# ------------------------------------------------------------------ utilidades
def puntos_recta(nombres, sep=1.3, flechas=True):
    n = len(nombres)
    s = [f"\\draw[{'<->' if flechas else ''}] (-0.6,0) -- ({_f(sep * (n - 1) + 0.6)},0);"]
    for i, nm in enumerate(nombres):
        s.append(f"\\fill ({_f(sep * i)},0) circle (1.6pt);")
        if nm:
            s.append(f"\\node[below, inner sep=4pt] at ({_f(sep * i)},0) {{${nm}$}};")
    return T("\n".join(s))


def reloj(h, m, scale=0.7):
    """Reloj análogo con las manecillas en h:m (la horaria avanza con los minutos)."""
    ah = 90 - 30 * (h % 12) - m / 2
    am = 90 - 6 * m
    s = ["\\draw[line width=1pt, fill=gray!6] (0,0) circle (1.8);"]
    for k in range(12):
        a = math.radians(90 - 30 * k)
        s.append(f"\\draw[thick] ({_f(1.8 * math.cos(a))},{_f(1.8 * math.sin(a))}) -- "
                 f"({_f(1.55 * math.cos(a))},{_f(1.55 * math.sin(a))});")
        s.append(f"\\node[font=\\scriptsize] at ({_f(1.3 * math.cos(a))},{_f(1.3 * math.sin(a))}) {{{12 if k == 0 else k}}};")
    s.append(f"\\draw[line width=2pt, -{{Latex[length=2mm]}}] (0,0) -- ({_f(0.85 * math.cos(math.radians(ah)))},"
             f"{_f(0.85 * math.sin(math.radians(ah)))});")
    s.append(f"\\draw[line width=1.2pt, -{{Latex[length=2mm]}}] (0,0) -- ({_f(1.3 * math.cos(math.radians(am)))},"
             f"{_f(1.3 * math.sin(math.radians(am)))});")
    s.append("\\fill (0,0) circle (2pt);")
    return T("\n".join(s), scale)


def regular(n, r=1.5, nombres=None, exterior=False, interior=None, scale=0.8):
    F = Fig(scale)
    rot = -90 - 180 / n
    for k in range(n):
        a = math.radians(rot + 360 * k / n)
        F.pt(f"V{k}", r * math.cos(a), r * math.sin(a), nombres[k] if nombres else None)
    F.draw("\\draw " + " -- ".join(f"(V{k})" for k in range(n)) + " -- cycle;")
    if interior is not None:
        F.arco("V1", "V2", "V0", interior)
    if exterior:
        (x0, y0), (x1, y1) = F.P["V0"], F.P["V1"]
        F.pt("E", x1 + 0.9 * (x1 - x0) / math.hypot(x1 - x0, y1 - y0), y1 + 0.9 * (y1 - y0) / math.hypot(x1 - x0, y1 - y0))
        F.draw("\\draw[dashed] (V1) -- (E);")
        F.arco("V1", "E", "V2", exterior if isinstance(exterior, str) else "")
    return F.tex()


# ================================================================== 7B-GEO-ANG
fig("7B-GEO-ANG-SM02")(lambda: puntos_recta("ABCD"))
fig("7B-GEO-ANG-SM03")(lambda: puntos_recta([None] * 5, sep=1.0))
fig("7B-GEO-ANG-SM12")(lambda: rayos([0, 117, 180], [(1, 2, "\\alpha"), (0, 1, "")], vertice=None))
fig("7B-GEO-ANG-SM13")(lambda: rayos([15, 100, 195, 280], [(0, 1, "7x-20^\\circ"), (2, 3, "4x+25^\\circ")], vertice=None,
                                     largo=2.4))
fig("7B-GEO-ANG-SM14")(lambda: rayos([0, 80, 140, 180], [(0, 1, "2x"), (1, 2, "x+20^\\circ"), (2, 3, "x")], vertice=None,
                                     largo=2.4))
fig("7B-GEO-ANG-SM22")(lambda: regular(6))
fig("7B-GEO-ANG-SM23")(lambda: regular(5, interior=""))
fig("7B-GEO-ANG-SM25")(lambda: poligono([36, 108, 144, 72], ["x", "3x", "4x", "2x"], scale=0.6))
fig("7B-GEO-ANG-SM26")(lambda: reloj(4, 0))
fig("7B-GEO-ANG-SM27")(lambda: reloj(3, 30))
fig("7B-GEO-ANG-SM37")(lambda: rayos([0, 60, 180], [(0, 1, "x+20^\\circ"), (1, 2, "3x")], vertice=None, scale=1.1, largo=2.6))
fig("7B-GEO-ANG-SM38")(lambda: rayos([0, 70, 180, 250], [(0, 1, "")], vertice=None))
fig("7B-GEO-ANG-SM43")(lambda: paralelas(60, {4: "2x", 5: "x"}))
fig("7B-GEO-ANG-SM44")(lambda: regular(8))
fig("7B-GEO-ANG-SM45")(lambda: regular(6, exterior=True))
fig("7B-GEO-ANG-SM50")(lambda: reloj(9, 0))


@fig("7B-GEO-ANG-SM28")
def _espejo():
    s = ["\\fill[pattern=north east lines, pattern color=gray] (-2.6,-0.25) rectangle (2.6,0);",
         "\\draw[line width=1.2pt] (-2.6,0) -- (2.6,0) node[right] {espejo};",
         "\\coordinate (O) at (0,0); \\coordinate (I) at ({-2.4*cos(35)},{2.4*sin(35)});",
         "\\coordinate (R) at ({2.4*cos(35)},{2.4*sin(35)}); \\coordinate (Mi) at (-2,0); \\coordinate (Md) at (2,0);",
         "\\draw[-{Latex[length=2.2mm]}] (I) -- ($(I)!0.55!(O)$); \\draw (I) -- (O);",
         "\\draw[-{Latex[length=2.2mm]}] (O) -- (R);",
         "\\pic[angx=9mm] {angle=I--O--Mi}; \\pic[angx=9mm] {angle=Md--O--R};"]
    return T("\n".join(s))


@fig("7B-GEO-ANG-SM49")
def _rampa():
    s = ["\\draw[line width=1.2pt] (-0.5,0) -- (5,0); \\draw[line width=1.2pt] (4.2,0) -- (4.2,2.4) node[above] {pared};",
         "\\node[below] at (1,0) {suelo};",
         "\\coordinate (S) at (0.6,0); \\coordinate (P) at (4.2,{3.6*tan(18)}); \\coordinate (F) at (4.2,0);",
         "\\coordinate (X) at (5,0); \\coordinate (U) at (4.2,2.4);",
         "\\draw[line width=1pt] (S) -- (P);",
         "\\recto{S}{F}{U}",
         "\\pic[angx=12mm] {angle=F--S--P};"]
    return T("\n".join(s))


# ================================================================== utilidades de triángulos
def vert(alfa, beta, base=4.0):
    """Coordenadas de A, B, C con ángulo alfa en A y beta en B (AB horizontal)."""
    t = base * math.sin(math.radians(beta)) / math.sin(math.radians(alfa + beta))
    return (0, 0), (base, 0), (t * math.cos(math.radians(alfa)), t * math.sin(math.radians(alfa)))


def lados3(a, b, c, base=None):
    """Coordenadas de A, B, C con lados a=BC, b=CA, c=AB (escala para que c mida 'base')."""
    k = (base or 4.0) / c
    a, b, c = a * k, b * k, c * k
    x = (b * b + c * c - a * a) / (2 * c)
    return (0, 0), (c, 0), (x, math.sqrt(max(b * b - x * x, 0)))


def nuevo_tri(A, B, C, nombres=("A", "B", "C"), scale=0.8):
    F = Fig(scale)
    F.pt("A", *A, nombres[0], "below left")
    F.pt("B", *B, nombres[1], "below right")
    F.pt("C", *C, nombres[2], "above")
    F.draw("\\draw (A) -- (B) -- (C) -- cycle;")
    return F


def medio(F, n, p, q, nombre=None, pos="below"):
    (x1, y1), (x2, y2) = F.P[p], F.P[q]
    return F.pt(n, (x1 + x2) / 2, (y1 + y2) / 2, nombre, pos)


def pie(F, n, v, p, q, nombre=None, pos="below"):
    """Pie de la perpendicular desde v a la recta pq."""
    (vx, vy), (px, py), (qx, qy) = F.P[v], F.P[p], F.P[q]
    dx, dy = qx - px, qy - py
    t = ((vx - px) * dx + (vy - py) * dy) / (dx * dx + dy * dy)
    return F.pt(n, px + t * dx, py + t * dy, nombre, pos)


def incentro(F, n="I", nombre="I", pos="below"):
    (ax, ay), (bx, by), (cx, cy) = F.P["A"], F.P["B"], F.P["C"]
    a = math.hypot(bx - cx, by - cy)
    b = math.hypot(ax - cx, ay - cy)
    c = math.hypot(ax - bx, ay - by)
    s = a + b + c
    x, y = (a * ax + b * bx + c * cx) / s, (a * ay + b * by + c * cy) / s
    F.pt(n, x, y, nombre, pos)
    return x, y, abs((bx - ax) * (cy - ay) - (cx - ax) * (by - ay)) / s


def baricentro(F, n="G", nombre="G", pos="right"):
    xs = [F.P[k][0] for k in "ABC"]
    ys = [F.P[k][1] for k in "ABC"]
    return F.pt(n, sum(xs) / 3, sum(ys) / 3, nombre, pos)


def iso(base_ang, base=4.0, nombres=("A", "B", "C"), marcas=True, arcos=(None, None, None), scale=0.8):
    A, B, C = vert(base_ang, base_ang, base)
    F = nuevo_tri(A, B, C, nombres, scale)
    if marcas:
        F.draw("\\draw[l1] (A) -- (C); \\draw[l1] (B) -- (C);")
    for v, p1, p2, nm in (("A", "B", "C", arcos[0]), ("B", "C", "A", arcos[1]), ("C", "A", "B", arcos[2])):
        if nm is not None:
            F.arco(v, p1, p2, nm)
    return F


# ================================================================== 7B-GEO-TRI
fig("7B-GEO-TRI-SM01")(lambda: nuevo_tri(*vert(62, 50)).tex())
fig("7B-GEO-TRI-SM02")(lambda: iso(58).tex())
fig("7B-GEO-TRI-SM05")(lambda: triangulo(48, 67))
fig("7B-GEO-TRI-SM08")(lambda: iso(38, base=4.6, arcos=("", "", None)).tex())
fig("7B-GEO-TRI-SM27")(lambda: triangulo(60, 30, nombres=("2x", "x", "3x"), base=6, scale=0.7))
fig("7B-GEO-TRI-SM29")(lambda: triangulo(60, 40, nombres=("2x", "x+10^\\circ", "3x-10^\\circ"), base=4.6))
fig("7B-GEO-TRI-SM32")(lambda: iso(65, arcos=(None, None, "")).tex())


def _tri_lados():
    F = nuevo_tri(*lados3(7, 10, 9))
    F.draw("\\med{B}{C}{$a$} \\med{C}{A}{$b$} \\med{A}{B}{$c$}")
    return F.tex()


def _tri_exteriores():
    # interiores 80 (A), 60 (B), 40 (C); exteriores 100, 120, 140 = x, x+20, x+40
    F = nuevo_tri(*vert(80, 60, 3.6), ("A", "B", ""), scale=0.75)
    F.texto(F.P["C"][0] - 0.3, F.P["C"][1] + 0.05, "$C$")
    (ax, ay), (bx, by), (cx, cy) = F.P["A"], F.P["B"], F.P["C"]
    F.pt("A2", ax - 1.2, ay)            # prolongación de BA más allá de A
    F.pt("B2", bx + 1.2 * (bx - cx) / math.hypot(bx - cx, by - cy), by + 1.2 * (by - cy) / math.hypot(bx - cx, by - cy))
    F.pt("C2", cx + 1.2 * (cx - ax) / math.hypot(cx - ax, cy - ay), cy + 1.2 * (cy - ay) / math.hypot(cx - ax, cy - ay))
    F.draw("\\draw (A) -- (A2); \\draw (B) -- (B2); \\draw (C) -- (C2);")
    F.arco("A", "C", "A2", "x")
    F.arco("B", "A", "B2", "x+20^\\circ")
    F.arco("C", "B", "C2", "x+40^\\circ")
    return F.tex()


def _techo():
    F = Fig(0.8)
    A, B, C = vert(35, 35, 5)
    F.pt("A", *A)
    F.pt("B", *B)
    F.pt("C", *C)
    F.draw("\\fill[gray!12] (A) rectangle (5,-1.6); \\draw (A) rectangle (5,-1.6);")
    F.draw("\\draw[line width=1.1pt, fill=gray!20] (A) -- (B) -- (C) -- cycle;")
    F.pt("D", -0.9, 0)
    F.draw("\\draw[dashed] (D) -- (A);")
    F.arco("C", "A", "B", "")
    return F.tex()


def _casa():
    F = Fig(0.8)
    F.pt("K", 0, 0, "\\text{casa}", "below")
    F.pt("S", 3, 0, "\\text{colegio}", "below")
    F.pt("M", 5 * math.cos(math.radians(70)), 5 * math.sin(math.radians(70)), "\\text{mercado}", "above")
    F.draw("\\draw (K) -- (S); \\draw (K) -- (M); \\draw[dashed] (S) -- (M);")
    F.draw("\\fill (K) circle (1.8pt); \\fill (S) circle (1.8pt); \\fill (M) circle (1.8pt);")
    return F.tex()


fig("7B-GEO-TRI-SM19")(lambda: _tri_lados())
fig("7B-GEO-TRI-SM31")(lambda: _tri_exteriores())
fig("7B-GEO-TRI-SM36")(lambda: _techo())
fig("7B-GEO-TRI-SM41")(lambda: _casa())


# ================================================================== 7B-GEO-SEC
def _segmento(nombres, ticks=True):
    s = ["\\draw (0,0) -- (4,0);"]
    for x, nm in zip((0, 2, 4), nombres):
        s.append(f"\\fill ({x},0) circle (1.6pt); \\node[below, inner sep=4pt] at ({x},0) {{${nm}$}};")
    if ticks:
        s.append("\\draw[l1] (0,0) -- (2,0); \\draw[l1] (2,0) -- (4,0);")
    return T("\n".join(s))


fig("7B-GEO-SEC-SM01")(lambda: _segmento("PMQ"))
fig("7B-GEO-SEC-SM21")(lambda: _segmento("AMB"))


def _altura(lado="b", etiqueta="h_b", lados=None, alfa=58, beta=70):
    F = nuevo_tri(*vert(alfa, beta, 4.4))
    v, p, q = {"b": ("B", "C", "A"), "a": ("A", "B", "C"), "c": ("C", "A", "B")}[lado]
    pie(F, "H", v, p, q)
    F.draw(f"\\draw[dashed] ({v}) -- (H) node[midway, auto=left, inner sep=2pt, text=black] {{${etiqueta}$}};")
    F.arco("H", v, q, recto=True)
    for l, t in (lados or {}).items():
        F.draw(f"\\med{{{l[0]}}}{{{l[1]}}}{{${t}$}}")
    return F.tex()


fig("7B-GEO-SEC-SM05")(lambda: _altura("b", "h_b", {"CA": "b"}))
fig("7B-GEO-SEC-SM31")(lambda: _altura("a", "h_a", {"BC": "a", "CA": "b"}, alfa=64, beta=58))


@fig("7B-GEO-SEC-SM07")
def _circunscrita_rect():
    F = Fig(0.8)
    F.pt("A", -2, 0, "A", "left")
    F.pt("B", 2, 0, "B", "right")
    F.pt("C", 2 * math.cos(math.radians(120)), 2 * math.sin(math.radians(120)), "C", "above left")
    F.draw("\\draw (0,0) circle (2); \\draw (A) -- (B) -- (C) -- cycle; \\fill (0,0) circle (1.5pt);")
    F.arco("C", "A", "B", recto=True)
    return F.tex()


FIGURAS["7B-GEO-SEC-SM35"] = FIGURAS["7B-GEO-SEC-SM07"]


def _angulo_aib(alfa, beta):
    F = nuevo_tri(*vert(alfa, beta, 4.6))
    incentro(F, pos="above")
    F.draw("\\draw[dashed] (A) -- (I); \\draw[dashed] (B) -- (I);")
    F.arco("C", "A", "B", "\\gamma", r=4.5)
    F.arco("I", "A", "B", "")
    return F.tex()


fig("7B-GEO-SEC-SM08")(lambda: _angulo_aib(56, 44))
fig("7B-GEO-SEC-SM38")(lambda: _angulo_aib(68, 62))


def _transversal(v="B", etq=None):
    F = nuevo_tri(*vert(60, 55, 4.6))
    otros = {"A": ("B", "C", "M_a"), "B": ("C", "A", "M_b"), "C": ("A", "B", "M_c")}[v]
    pos = {"A": "above right", "B": "above left", "C": "below"}[v]
    medio(F, "M", otros[0], otros[1], otros[2], pos)
    baricentro(F)
    F.draw(f"\\draw[dashed] ({v}) -- (M); \\fill (G) circle (1.5pt); \\fill (M) circle (1.5pt);")
    for (p, q), t in (etq or {}).items():
        F.draw(f"\\cota[0.3cm]{{{p}}}{{{q}}}{{${t}$}}")
    return F.tex()


fig("7B-GEO-SEC-SM10")(lambda: _transversal("B"))
fig("7B-GEO-SEC-SM42")(lambda: _transversal("C"))
@fig("7B-GEO-SEC-SM12")
def _sm12():
    F = nuevo_tri(*vert(62, 50, 5), scale=0.85)
    medio(F, "M", "B", "C", "M_a", "above right")
    baricentro(F, pos="above left")
    F.draw("\\draw[dashed] (A) -- (M); \\fill (G) circle (1.5pt); \\fill (M) circle (1.5pt);")
    F.draw("\\path (A) -- node[below right, inner sep=1pt, font=\\small] {$3x-1$} (G);")
    F.draw("\\path (G) -- node[below right, inner sep=1pt, font=\\small] {$x+2$} (M);")
    return F.tex()


def _medial(sombra=False, mediana=None, lado=None):
    F = nuevo_tri(*vert(62, 52, 4.6))
    nom = mediana or ()
    medio(F, "Ma", "B", "C", "M_a" if "Ma" in nom else None, "right")
    medio(F, "Mb", "C", "A", "M_b" if "Mb" in nom else None, "left")
    medio(F, "Mc", "A", "B", "M_c" if "Mc" in nom else None, "below")
    if sombra:
        F.draw("\\draw[fill=azul!15] (Ma) -- (Mb) -- (Mc) -- cycle;")
    if mediana:
        F.draw(f"\\draw[line width=1.6pt] ({mediana[0]}) -- ({mediana[1]});")
    if lado:
        F.draw(f"\\med{{{lado[0]}}}{{{lado[1]}}}{{${lado[2]}$}}")
    return F.tex()


fig("7B-GEO-SEC-SM13")(lambda: _medial(mediana=("Ma", "Mb"), lado=("A", "B", "c")))
fig("7B-GEO-SEC-SM14")(lambda: _medial(sombra=True))
fig("7B-GEO-SEC-SM46")(lambda: _medial(sombra=True))
fig("7B-GEO-SEC-SM45")(lambda: _medial(mediana=("Mb", "Mc"), lado=("C", "B", "a")))


@fig("7B-GEO-SEC-SM17")
def _inscrita_rect():
    F = nuevo_tri((0, 0), (4, 0), (0, 3), scale=0.85)
    F.arco("A", "B", "C", recto=True)
    x, y, r = incentro(F, nombre=None)
    F.draw(f"\\draw ({_f(x)},{_f(y)}) circle ({_f(r)}); \\fill (I) circle (1.4pt);")
    F.draw(f"\\draw[dashed] (I) -- ({_f(x)},0) node[midway, right, text=black] {{$r$}};")
    return F.tex()


@fig("7B-GEO-SEC-SM18")
def _alt_bis():
    F = nuevo_tri(*vert(70, 40, 4.8))
    pie(F, "H", "C", "A", "B", "H", "below")
    (ax, ay), (bx, by), (cx, cy) = F.P["A"], F.P["B"], F.P["C"]
    a, b = math.hypot(bx - cx, by - cy), math.hypot(ax - cx, ay - cy)
    t = b / (a + b)
    F.pt("D", ax + t * (bx - ax), 0, "D", "below")
    F.draw("\\draw[dashed] (C) -- (H); \\draw[dashed] (C) -- (D);")
    F.arco("H", "C", "B", recto=True)
    F.arco("A", "B", "C", "\\alpha")
    F.arco("B", "C", "A", "\\beta")
    F.arco("C", "H", "D", "", r=11)
    return F.tex()


@fig("7B-GEO-SEC-SM32")
def _equilatero_altura():
    F = nuevo_tri(*vert(60, 60, 4))
    medio(F, "H", "A", "B")
    F.draw("\\draw[dashed] (C) -- (H) node[midway, right, text=black] {$h$};")
    F.draw("\\draw[l1] (A) -- (B); \\draw[l1] (B) -- (C); \\draw[l1] (C) -- (A);")
    F.arco("H", "C", "B", recto=True)
    return F.tex()


def _plano_tri(pts, xr, yr):
    s = [f"\\draw[gray!30, very thin] ({xr[0] - 0.4},{yr[0] - 0.4}) grid ({xr[1] + 0.4},{yr[1] + 0.4});",
         f"\\draw[-{{Latex[length=2mm]}}, thick] ({xr[0] - 0.6},0) -- ({xr[1] + 0.7},0) node[right] {{$x$}};",
         f"\\draw[-{{Latex[length=2mm]}}, thick] (0,{yr[0] - 0.6}) -- (0,{yr[1] + 0.7}) node[above] {{$y$}};",
         "\\draw[line width=1pt, fill=azul!12, fill opacity=0.6] " + " -- ".join(f"({x},{y})" for _, x, y, _ in pts) + " -- cycle;"]
    for n, x, y, pos in pts:
        s.append(f"\\fill ({x},{y}) circle (2.2pt); \\node[{pos}] at ({x},{y}) {{${n}$}};")
    return T("\n".join(s), 0.45)


fig("7B-GEO-SEC-SM11")(lambda: _plano_tri([("A", 0, 0, "below left"), ("B", 9, 0, "below right"), ("C", 3, 6, "above")],
                                          (0, 9), (0, 6)))
fig("7B-GEO-SEC-SM43")(lambda: _plano_tri([("A", 1, 2, "below left"), ("B", 5, 2, "below right"), ("C", 3, 8, "above")],
                                          (0, 6), (0, 8)))


# ================================================================== 7B-GEO-AREA
S = 0.32  # escala común: 1 unidad del enunciado = 0,32 cm del dibujo (las proporciones quedan fieles)


def _rect(x, y, w, h, op=""):
    return f"\\draw[{op}] ({_f(x)},{_f(y)}) rectangle ({_f(x + w)},{_f(y + h)});"


@fig("7B-GEO-AREA-SM04")
def _tres_cuadrados():
    return T("\n".join(_rect(4 * k, 0, 4, 4) for k in range(3)), S)


def _paralelogramo(b, h, d, altura=True):
    s = [f"\\draw (0,0) -- ({_f(b)},0) -- ({_f(b + d)},{_f(h)}) -- ({_f(d)},{_f(h)}) -- cycle;"]
    if altura:
        s.append(f"\\draw[dashed] ({_f(d)},{_f(h)}) -- ({_f(d)},0); \\recto{{0,0}}{{{_f(d)},0}}{{{_f(d)},{_f(h)}}}")
    return T("\n".join(s), S)


fig("7B-GEO-AREA-SM06")(lambda: _paralelogramo(9, 4, 3))
fig("7B-GEO-AREA-SM31")(lambda: _paralelogramo(9, 8, 3))


@fig("7B-GEO-AREA-SM33")
def _rect_a_paralelogramo():
    return T("\\draw (0,0) rectangle (6,4);\n"
             "\\draw (9,0) -- (15,0) -- (17.83,2.83) -- (11.83,2.83) -- cycle;\n"
             "\\draw[-{Latex[length=2mm]}, thin] (6.6,2) -- (8.4,2);", 0.38)


def _triangulo_bh(b, h, x, medial=False, rect=False):
    s = [f"\\draw (0,0) -- ({_f(b)},0) -- ({_f(x)},{_f(h)}) -- cycle;"]
    if not rect:
        s.append(f"\\draw[dashed] ({_f(x)},{_f(h)}) -- ({_f(x)},0); \\recto{{0,0}}{{{_f(x)},0}}{{{_f(x)},{_f(h)}}}")
    else:
        s.append(f"\\recto{{{_f(b)},0}}{{0,0}}{{0,{_f(h)}}}")
    if medial:
        s.append(f"\\draw[fill=azul!15] ({_f(x / 2)},{_f(h / 2)}) -- ({_f((b + x) / 2)},{_f(h / 2)}) -- ({_f(x)},{_f(h)}) -- cycle;")
    return T("\n".join(s), S)


fig("7B-GEO-AREA-SM08")(lambda: _triangulo_bh(10, 6, 3.5))
fig("7B-GEO-AREA-SM34")(lambda: _triangulo_bh(9, 6, 0, rect=True))
fig("7B-GEO-AREA-SM37")(lambda: _triangulo_bh(12, 8, 4.5, medial=True))
fig("7B-GEO-AREA-SM36")(lambda: _triangulo_bh(3, 5, 0, rect=True).replace("scale=0.32", "scale=0.55"))


def _rombo(d1, d2):
    a, b = d1 / 2, d2 / 2
    return T(f"\\draw (-{_f(a)},0) -- (0,-{_f(b)}) -- ({_f(a)},0) -- (0,{_f(b)}) -- cycle;\n"
             f"\\draw[dashed] (-{_f(a)},0) -- ({_f(a)},0); \\draw[dashed] (0,-{_f(b)}) -- (0,{_f(b)});\n"
             f"\\recto{{{_f(a)},0}}{{0,0}}{{0,{_f(b)}}}", S)


fig("7B-GEO-AREA-SM10")(lambda: _rombo(10, 6))
fig("7B-GEO-AREA-SM39")(lambda: _rombo(12, 8))


def _trapecio(B, b, h, x=None):
    x = (B - b) / 2 if x is None else x
    return T(f"\\draw (0,0) -- ({_f(B)},0) -- ({_f(x + b)},{_f(h)}) -- ({_f(x)},{_f(h)}) -- cycle;\n"
             f"\\draw[dashed] ({_f(x)},{_f(h)}) -- ({_f(x)},0); \\recto{{0,0}}{{{_f(x)},0}}{{{_f(x)},{_f(h)}}}", S)


fig("7B-GEO-AREA-SM11")(lambda: _trapecio(13, 7, 6))
fig("7B-GEO-AREA-SM38")(lambda: _trapecio(12, 8, 5))
fig("7B-GEO-AREA-SM40")(lambda: _trapecio(60, 40, 30).replace("scale=0.32", "scale=0.075"))
fig("7B-GEO-AREA-SM41")(lambda: _trapecio(20, 10, 6, x=3).replace("scale=0.32", "scale=0.22"))


def _apotema(n):
    F = Fig(0.8)
    r = 1.6
    rot = -90 - 180 / n
    for k in range(n):
        F.polar(f"V{k}", "O", rot + 360 * k / n, r) if False else None
    F.pt("O", 0, 0)
    for k in range(n):
        a = math.radians(rot + 360 * k / n)
        F.pt(f"V{k}", r * math.cos(a), r * math.sin(a))
    F.draw("\\draw " + " -- ".join(f"(V{k})" for k in range(n)) + " -- cycle; \\fill (O) circle (1.4pt);")
    F.pt("M", 0, -r * math.cos(math.pi / n))
    F.draw("\\draw[dashed] (O) -- (M) node[midway, right, inner sep=2pt] {$a$};")
    F.arco("M", "O", "V1", recto=True)
    return F.tex()


fig("7B-GEO-AREA-SM12")(lambda: _apotema(5))
fig("7B-GEO-AREA-SM42")(lambda: _apotema(6))


@fig("7B-GEO-AREA-SM14")
def _jardin():
    return T("\\draw[fill=gray!15] (0,0) rectangle (15,8);\n\\draw[fill=white] (6,2.5) rectangle (12,5.5);\n"
             "\\node[font=\\footnotesize] at (9,4) {piscina};", 0.27)


@fig("7B-GEO-AREA-SM32")
def _pared():
    return T("\\draw[fill=gray!15] (0,0) rectangle (5,2.4);\n\\draw[fill=white] (1.8,0.8) rectangle (3.3,1.8);\n"
             "\\draw (2.55,0.8) -- (2.55,1.8);", 0.9)


@fig("7B-GEO-AREA-SM44")
def _ele():
    return T("\\draw[fill=gray!15] (0,0) -- (8,0) -- (8,3) -- (3,3) -- (3,8) -- (0,8) -- cycle;\n"
             "\\draw[dashed] (0,3) -- (3,3);", S)


@fig("7B-GEO-AREA-SM45")
def _marco():
    return T("\\draw[fill=gray!15, even odd rule] (0,0) rectangle (30,30) (5,5) rectangle (25,25);", 0.1)


@fig("7B-GEO-AREA-SM46")
def _recorte():
    return T("\\draw[fill=gray!15] (0,0) -- (6,0) -- (10,3) -- (10,6) -- (0,6) -- cycle;\n"
             "\\draw[dashed] (6,0) -- (10,0) -- (10,3);", S)


# ================================================================== 7B-GEO-CIRC
def _sector(ang, r=1.6, sombra=True, cuerda=False, radio="r"):
    s = []
    rel = "azul!15" if sombra else "white"
    if cuerda:
        s.append(f"\\draw (0,0) circle ({r});")
        s.append(f"\\draw[fill={rel}] ({r},0) arc (0:{ang}:{r}) -- cycle;")
        s.append(f"\\draw (0,0) -- ({r},0); \\draw (0,0) -- ({ang}:{r});")
    else:
        s.append(f"\\draw (0,0) circle ({r});")
        s.append(f"\\draw[fill={rel}] (0,0) -- ({r},0) arc (0:{ang}:{r}) -- cycle;")
    s.append("\\fill (0,0) circle (1.4pt);")
    s.append(f"\\coordinate (O) at (0,0); \\coordinate (P1) at ({r},0); \\coordinate (P2) at ({ang}:{r});")
    if ang == 90:
        s.append("\\recto{P1}{O}{P2}")
    else:
        s.append("\\pic[angx=4mm] {angle=P1--O--P2};")
    if radio:
        s.append(f"\\node[below, inner sep=2pt] at ({r / 2},0) {{${radio}$}};")
    return T("\n".join(s))


fig("7B-GEO-CIRC-SM08")(lambda: _sector(120))
fig("7B-GEO-CIRC-SM37")(lambda: _sector(45))
fig("7B-GEO-CIRC-SM39")(lambda: _sector(60, radio="r"))
fig("7B-GEO-CIRC-SM11")(lambda: _sector(90, cuerda=True))


def _corona(R, r, sc):
    return T(f"\\draw[fill=azul!15, even odd rule] (0,0) circle ({R}) (0,0) circle ({r});\n"
             f"\\fill (0,0) circle (1.4pt); \\draw (0,0) -- ({R},0);", sc)


fig("7B-GEO-CIRC-SM10")(lambda: _corona(5, 3, 0.32))
fig("7B-GEO-CIRC-SM40")(lambda: _corona(6, 4, 0.27))
fig("7B-GEO-CIRC-SM41")(lambda: _corona(6, 1, 0.27))
fig("7B-GEO-CIRC-SM43")(lambda: _corona(4, 3, 0.4).replace("fill=azul!15", "fill=gray!20"))


@fig("7B-GEO-CIRC-SM42")
def _trapecio_circular():
    return T("\\draw[fill=azul!15] (2,0) -- (4,0) arc (0:90:4) -- (0,2) arc (90:0:2) -- cycle;\n"
             "\\draw[thin] (0,0) -- (2,0); \\draw[thin] (0,0) -- (0,2); \\fill (0,0) circle (1.4pt);\n"
             "\\recto{2,0}{0,0}{0,2}", 0.4)


@fig("7B-GEO-CIRC-SM12")
def _cuadrado_inscrito():
    return T("\\draw[fill=azul!15] (-2,-2) rectangle (2,2);\n\\draw[fill=white] (0,0) circle (2);", 0.4)


FIGURAS["7B-GEO-CIRC-SM44"] = T("\\draw (-2,-2) rectangle (2,2);\n\\draw (0,0) circle (2); \\fill (0,0) circle (1.4pt);"
                                "\n\\draw (0,0) -- (2,0) node[midway, above] {$r$};", 0.4)


@fig("7B-GEO-CIRC-SM13")
def _cuarto():
    return T("\\draw[fill=azul!15] (0,0) rectangle (6,6);\n\\draw[fill=white] (0,0) -- (6,0) arc (0:90:6) -- cycle;\n"
             "\\draw (0,0) rectangle (6,6);\n"
             "\\node[below left] at (0,0) {$A$}; \\node[below right] at (6,0) {$B$};"
             "\\node[above right] at (6,6) {$C$}; \\node[above left] at (0,6) {$D$};", 0.3)


@fig("7B-GEO-CIRC-SM45")
def _semicirculo():
    return T("\\draw[fill=azul!15] (-2,0) arc (180:0:2) -- cycle; \\fill (0,0) circle (1.4pt);", 0.5)


@fig("7B-GEO-CIRC-SM46")
def _dos_circulos():
    return T("\\draw[fill=azul!15] (0,0) circle (6);\n\\draw[fill=white] (-3,0) circle (3); \\draw[fill=white] (3,0) circle (3);",
             0.25)


@fig("7B-GEO-CIRC-SM47")
def _rect_semicirculos():
    return T("\\draw[fill=azul!15] (0,0) rectangle (10,4);\n"
             "\\draw[fill=white] (0,0) arc (-90:90:2) -- cycle; \\draw[fill=white] (10,0) arc (270:90:2) -- cycle;\n"
             "\\draw (0,0) rectangle (10,4);", 0.3)


@fig("7B-GEO-CIRC-SM38")
def _pizza():
    return T("\\draw[fill=gray!12] (0,0) circle (1.5);\n" + "\n".join(f"\\draw (0,0) -- ({45 * k}:1.5);" for k in range(8))
             + "\n\\draw[fill=azul!20] (0,0) -- (1.5,0) arc (0:45:1.5) -- cycle;")


@fig("7B-GEO-CIRC-SM50")
def _mantel():
    return T("\\draw[fill=gray!12] (0,0) circle (0.8);\n\\draw[fill=azul!15, even odd rule] (0,0) circle (0.8) (0,0) circle (0.6);"
             "\n\\node[font=\\footnotesize] at (0,0) {mesa};", 1.4)


# ================================================================== 7B-GEO-CART
def _plano_pts(pts, xr, yr, cerrar=True, sc=0.45):
    s = [f"\\draw[gray!30, very thin] ({xr[0] - 0.4},{yr[0] - 0.4}) grid ({xr[1] + 0.4},{yr[1] + 0.4});",
         f"\\draw[-{{Latex[length=2mm]}}, thick] ({xr[0] - 0.6},0) -- ({xr[1] + 0.7},0) node[right] {{$x$}};",
         f"\\draw[-{{Latex[length=2mm]}}, thick] (0,{yr[0] - 0.6}) -- (0,{yr[1] + 0.7}) node[above] {{$y$}};"]
    if cerrar:
        s.append("\\draw[line width=1pt, fill=azul!12, fill opacity=0.6] " + " -- ".join(f"({x},{y})" for x, y in pts) + " -- cycle;")
    for x, y in pts:
        s.append(f"\\fill ({x},{y}) circle (2.2pt);")
    return T("\n".join(s), sc)


fig("7B-GEO-CART-SM11")(lambda: _plano_pts([(1, 1), (7, 1), (4, 5)], (0, 7), (0, 5)))
fig("7B-GEO-CART-SM38")(lambda: _plano_pts([(0, 0), (6, 0), (0, 4)], (0, 6), (0, 4)))
fig("7B-GEO-CART-SM39")(lambda: _plano_pts([(0, 0), (5, 0), (7, 3), (2, 3)], (0, 7), (0, 3)))
fig("7B-GEO-CART-SM36")(lambda: _plano_pts([(1, 1), (6, 1), (6, 4), (1, 4)], (0, 6), (0, 4)))
fig("7B-GEO-CART-SM50")(lambda: _plano_pts([(-2, -1), (3, -1), (3, 2), (-2, 2)], (-2, 3), (-1, 2)))
fig("7B-GEO-CART-SM13")(lambda: _plano_pts([(-3, -1), (5, -1), (5, 4), (-3, 4)], (-3, 5), (-1, 4), sc=0.4))
