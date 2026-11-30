"""Figuras de los ítems de alternativas de Geometría de III° y IV° medio (ver figuras_items_geo.py)."""
import math

from geo import Fig, _f
from figuras_items_geo_7b import T, _plano_pts

FIGURAS = {}
R = 1.6


def fig(id_):
    def reg(f):
        FIGURAS[id_] = f()
        return f
    return reg


def circ(sc=0.8, centro=True, nombre_centro="O"):
    F = Fig(sc)
    F.pt("O", 0, 0, nombre_centro if centro else None, "below")
    F.draw(f"\\draw (O) circle ({R});")
    if centro:
        F.draw("\\fill (O) circle (1.3pt);")
    return F


def en(F, n, ang, nombre=None, r=R):
    a = math.radians(ang)
    pos = ["right", "above right", "above", "above left", "left", "below left", "below", "below right"][int(((ang % 360) + 22.5) // 45) % 8]
    F.pt(n, r * math.cos(a), r * math.sin(a), nombre, pos)
    F.draw(f"\\fill ({n}) circle (1.2pt);") if nombre else None
    return n


# ================================================================== 3M-GEO-CIRC
@fig("3M-GEO-CIRC-SM02")
def _centro_inscrito():
    F = circ()
    en(F, "A", 215, "A")
    en(F, "B", 325, "B")
    en(F, "C", 100, "C")
    F.draw("\\draw (O) -- (A); \\draw (O) -- (B); \\draw (C) -- (A); \\draw (C) -- (B);")
    F.arco("O", "A", "B", "", r=5)
    F.arco("C", "A", "B", "", r=6)
    return F.tex()


FIGURAS["3M-GEO-CIRC-SM17"] = FIGURAS["3M-GEO-CIRC-SM02"]
FIGURAS["3M-GEO-CIRC-SM18"] = FIGURAS["3M-GEO-CIRC-SM02"]


def cuerdas(angs, nombres="ABCD", segs=None, arco=False):
    """Dos cuerdas AC y BD que se cortan en P. angs: posiciones angulares de A, B, C, D."""
    F = circ(centro=False)
    for n, a in zip(nombres, angs):
        en(F, n, a, n)
    (ax, ay), (bx, by), (cx, cy), (dx, dy) = (F.P[n] for n in nombres)
    # intersección de AC y BD
    den = (ax - cx) * (by - dy) - (ay - cy) * (bx - dx)
    t = ((ax - bx) * (by - dy) - (ay - by) * (bx - dx)) / den
    F.pt("P", ax + t * (cx - ax), ay + t * (cy - ay), "P", "below")
    A_, B_, C_, D_ = nombres
    F.draw(f"\\draw ({A_}) -- ({C_}); \\draw ({B_}) -- ({D_}); \\fill (P) circle (1.2pt);")
    if segs:
        for (p, q), nm in segs.items():
            F.draw(f"\\path ({p}) -- node[fill=white, inner sep=1pt, font=\\small] {{${nm}$}} ({q});")
    if arco:
        F.arco("P", A_, B_, "")
    return F.tex()


fig("3M-GEO-CIRC-SM04")(lambda: cuerdas([150, 40, 300, 215], arco=True))
fig("3M-GEO-CIRC-SM25")(lambda: cuerdas([150, 40, 300, 215], arco=True))
fig("3M-GEO-CIRC-SM28")(lambda: cuerdas([150, 40, 300, 215], arco=True))
fig("3M-GEO-CIRC-SM07")(lambda: cuerdas([160, 50, 315, 230], segs={("A", "P"): "a", ("P", "C"): "b", ("B", "P"): "c", ("P", "D"): "d"}))
fig("3M-GEO-CIRC-SM37")(lambda: cuerdas([160, 50, 315, 230]))
fig("3M-GEO-CIRC-SM40")(lambda: cuerdas([160, 50, 315, 230]))


def exterior(tangente=False, nombres=True, etiquetas=None, arco=False):
    """Punto P exterior a la derecha. Con tangente: P-T tangente y P-A-B secante; si no, dos secantes P-A-B y P-C-D."""
    F = circ(centro=tangente)
    F.pt("P", 3.6, 0, "P", "right")
    d = 3.6
    if tangente:
        ang = math.degrees(math.acos(R / d))
        en(F, "T", ang, "T" if nombres else None)
        F.draw("\\draw (P) -- (T);")
    # secante inferior por los puntos a -25° y -125° aproximadamente (recta desde P)
    def secante(n1, n2, dirang):
        u = (math.cos(math.radians(dirang)), math.sin(math.radians(dirang)))
        # P + s u en la circunferencia: |P + s u|^2 = R^2
        b = 2 * (d * u[0])
        c = d * d - R * R
        s1 = (-b - math.sqrt(b * b - 4 * c)) / 2
        s2 = (-b + math.sqrt(b * b - 4 * c)) / 2
        s1, s2 = sorted((s1, s2))
        F.pt(n1, d + s1 * u[0], s1 * u[1], n1 if nombres else None, "above" if u[1] > 0 else "below")
        F.pt(n2, d + s2 * u[0], s2 * u[1], n2 if nombres else None, "above left" if u[1] > 0 else "below left")
        F.draw(f"\\draw (P) -- ({n2}); \\fill ({n1}) circle (1.2pt); \\fill ({n2}) circle (1.2pt);")
    secante("A", "B", 190)
    if not tangente:
        secante("C", "D", 165)
    if etiquetas:
        for (p, q), nm in etiquetas.items():
            F.draw(f"\\path ({p}) -- node[{'above' if q != 'B' else 'below'}, inner sep=2pt, font=\\small] {{${nm}$}} ({q});")
    if arco:
        F.arco("P", "A", "C", "")
    return F.tex()


fig("3M-GEO-CIRC-SM05")(lambda: exterior(arco=True))
fig("3M-GEO-CIRC-SM26")(lambda: exterior(arco=True, nombres=False))
fig("3M-GEO-CIRC-SM39")(lambda: exterior())
fig("3M-GEO-CIRC-SM08")(lambda: exterior(tangente=True, etiquetas={("P", "T"): "t"}))
fig("3M-GEO-CIRC-SM38")(lambda: exterior(tangente=True))
fig("3M-GEO-CIRC-SM41")(lambda: exterior(tangente=True))


def dos_tangentes(d=3.4, nombres=True, arco=False):
    F = circ()
    F.pt("P", d, 0, "P", "right")
    ang = math.degrees(math.acos(R / d))
    en(F, "A", ang, "A" if nombres else None)
    en(F, "B", -ang, "B" if nombres else None)
    F.draw("\\draw (P) -- (A); \\draw (P) -- (B); \\draw[thin] (O) -- (A);")
    F.arco("A", "O", "P", recto=True)
    if arco:
        F.arco("P", "B", "A", "")
    return F.tex()


fig("3M-GEO-CIRC-SM15")(lambda: dos_tangentes())
fig("3M-GEO-CIRC-SM27")(lambda: dos_tangentes(R / math.sin(math.radians(20)) * 1.0, arco=True).replace("scale=0.8", "scale=0.55"))


@fig("3M-GEO-CIRC-SM12")
def _tangente_p():
    F = circ()
    d = R * 10 / 6
    F.pt("P", d, 0, "P", "right")
    ang = math.degrees(math.acos(R / d))
    en(F, "T", ang, "T")
    F.draw("\\draw (P) -- (T); \\draw[dashed] (O) -- (P); \\draw (O) -- (T);")
    F.arco("T", "O", "P", recto=True)
    return F.tex()


def cuerda_distancia(r, c):
    k = R / r
    F = circ()
    h = math.sqrt(r * r - (c / 2) ** 2) * k
    x = c / 2 * k
    F.pt("A", -x, -h)
    F.pt("B", x, -h)
    F.pt("M", 0, -h)
    F.draw("\\draw (A) -- (B); \\fill (A) circle (1.2pt); \\fill (B) circle (1.2pt); \\draw[dashed] (O) -- (M); \\draw[dashed] (O) -- (B);")
    F.arco("M", "O", "B", recto=True)
    return F.tex()


fig("3M-GEO-CIRC-SM13")(lambda: cuerda_distancia(13, 24))
fig("3M-GEO-CIRC-SM14")(lambda: cuerda_distancia(10, 12))


def arco_puente(luz, flecha, k):
    r = (luz ** 2 / 4 + flecha ** 2) / (2 * flecha)
    a = math.degrees(math.asin(luz / 2 / r))
    return T(f"\\draw (-{_f(luz / 2 * k + 0.4)},0) -- ({_f(luz / 2 * k + 0.4)},0);\n"
             f"\\draw[line width=1.3pt] ({_f(-luz / 2 * k)},0) arc ({_f(180 - (90 - a) - 0)}:{_f(90 - a)}:{_f(r * k)});".replace(
                 f"arc ({_f(180 - (90 - a) - 0)}:{_f(90 - a)}", f"arc ({_f(90 + a)}:{_f(90 - a)}")
             + f"\n\\draw[dashed] (0,0) -- (0,{_f(flecha * k)});\n\\draw[thin] (0.15,0) -- (0.15,0.15) -- (0,0.15);", 0.8)


fig("3M-GEO-CIRC-SM09")(lambda: arco_puente(24, 6, 0.15))
fig("3M-GEO-CIRC-SM43")(lambda: arco_puente(16, 4, 0.22))


@fig("3M-GEO-CIRC-SM45")
def _tunel():
    k = 0.4
    h = 4
    return T(f"\\draw (-2.4,0) -- (2.4,0); \\draw[line width=1.3pt] (2,0) arc (0:180:2);\n"
             f"\\fill (0,0) circle (1.3pt); \\draw[dashed] ({_f(3 * k)},0) -- ({_f(3 * k)},{_f(h * k)});\n"
             f"\\draw[thin] ({_f(3 * k - 0.15)},0) -- ({_f(3 * k - 0.15)},0.15) -- ({_f(3 * k)},0.15);", 0.8)


@fig("3M-GEO-CIRC-SM16")
def _rueda():
    k = 0.04
    r, d = 30 * k, 40 * k
    return T(f"\\draw (-0.5,0) -- ({_f(d + 0.5)},0); \\draw[line width=1.2pt] (0,{_f(r)}) circle ({_f(r)});\n"
             f"\\fill (0,{_f(r)}) circle (1.3pt); \\draw[dashed] (0,{_f(r)}) -- (0,0); \\draw[dashed] (0,{_f(r)}) -- ({_f(d)},0);\n"
             f"\\fill ({_f(d)},0) circle (1.4pt); \\draw[thin] (0.15,0) -- (0.15,0.15) -- (0,0.15);", 0.8)


@fig("3M-GEO-CIRC-SM19")
def _diametro():
    F = circ()
    en(F, "A", 180, "A")
    en(F, "B", 0, "B")
    en(F, "C", 130, "C")
    F.draw("\\draw (A) -- (B); \\draw (A) -- (C) -- (B);")
    F.arco("A", "B", "C", "")
    return F.tex()


@fig("3M-GEO-CIRC-SM03")
def _rect_inscrito():
    F = circ()
    a = math.degrees(math.atan2(6, 8)) * 2
    en(F, "A", 180, "A")
    en(F, "B", 0, "B")
    en(F, "C", 180 - a, "C")
    F.draw("\\draw (A) -- (B) -- (C) -- cycle;")
    F.arco("C", "A", "B", recto=True)
    return F.tex()


FIGURAS["3M-GEO-CIRC-SM20"] = FIGURAS["3M-GEO-CIRC-SM03"]


@fig("3M-GEO-CIRC-SM21")
def _dos_inscritos():
    F = circ(centro=False)
    en(F, "A", 210, "A")
    en(F, "B", 330, "B")
    en(F, "C", 70, "C")
    en(F, "D", 125, "D")
    F.draw("\\draw (A) -- (C) -- (B); \\draw (A) -- (D) -- (B);")
    F.arco("C", "A", "B", "4x", r=7)
    F.arco("D", "A", "B", "x+48^\\circ", r=9)
    return F.tex()


def cuadrilatero(angs=(200, 300, 30, 120), marcas=None):
    F = circ(centro=False)
    for n, a in zip("ABCD", angs):
        en(F, n, a, n)
    F.draw("\\draw (A) -- (B) -- (C) -- (D) -- cycle;")
    for v, (p, q, nm) in (marcas or {}).items():
        F.arco(v, p, q, nm)
    return F.tex()


fig("3M-GEO-CIRC-SM06")(lambda: cuadrilatero(marcas={"A": ("B", "D", "")}))
fig("3M-GEO-CIRC-SM31")(lambda: cuadrilatero(marcas={"B": ("C", "A", "")}))
fig("3M-GEO-CIRC-SM33")(lambda: cuadrilatero(marcas={"A": ("B", "D", "3x"), "C": ("D", "B", "2x+20^\\circ")}))
fig("3M-GEO-CIRC-SM35")(lambda: cuadrilatero((205, 335, 50, 130), marcas={"A": ("B", "D", "")}))


def semiinscrito():
    F = circ()
    en(F, "T", 270, "T")
    F.pt("X", 2.4, -R)
    F.pt("Xl", -1.6, -R)
    en(F, "A", 25, "A")
    F.draw("\\draw (Xl) -- (X); \\draw (T) -- (A);")
    F.arco("T", "X", "A", "")
    return F.tex()


fig("3M-GEO-CIRC-SM24")(semiinscrito)
fig("3M-GEO-CIRC-SM50")(semiinscrito)


@fig("3M-GEO-CIRC-SM46")
def _poleas():
    k = 0.2
    r1, r2, d = 3 * k, 8 * k, 13 * k
    # tangente exterior común (superior)
    a = math.acos((r2 - r1) / d)  # ángulo desde el eje de los centros, medido en el centro mayor hacia arriba
    p1 = (r1 * math.cos(math.pi - (math.pi - a)), r1 * math.sin(a))
    x1, y1 = r1 * math.cos(math.pi - a), r1 * math.sin(math.pi - a)
    x2, y2 = d + r2 * math.cos(math.pi - a), r2 * math.sin(math.pi - a)
    x1b, y1b = r1 * math.cos(math.pi - a), -r1 * math.sin(math.pi - a)
    x2b, y2b = d + r2 * math.cos(math.pi - a), -r2 * math.sin(math.pi - a)
    _ = p1
    return T(f"\\draw (0,0) circle ({_f(r1)}); \\draw ({_f(d)},0) circle ({_f(r2)});\n"
             f"\\fill (0,0) circle (1.2pt); \\fill ({_f(d)},0) circle (1.2pt); \\draw[dashed] (0,0) -- ({_f(d)},0);\n"
             f"\\draw[line width=1.2pt] ({_f(x1)},{_f(y1)}) -- ({_f(x2)},{_f(y2)});\n"
             f"\\draw[line width=1.2pt] ({_f(x1b)},{_f(y1b)}) -- ({_f(x2b)},{_f(y2b)});", 0.8)


@fig("3M-GEO-CIRC-SM47")
def _reloj_inscrito():
    s = ["\\draw[line width=1pt] (0,0) circle (1.5);"]
    for k in range(12):
        a = 90 - 30 * k
        s.append(f"\\node[font=\\footnotesize] at ({a}:1.78) {{{12 if k == 0 else k}}};")
        s.append(f"\\fill ({a}:1.5) circle (0.9pt);")
    s.append("\\coordinate (D) at (90:1.5); \\coordinate (T) at (0:1.5); \\coordinate (C) at (-60:1.5);")
    s.append("\\draw (D) -- (T); \\draw (D) -- (C); \\pic[angx=9mm] {angle=C--D--T};")
    return T("\n".join(s))


# ================================================================== 4M-GEO-ANAL
fig("4M-GEO-ANAL-SM05")(lambda: _plano_pts([(0, 0), (8, 0), (3, 6)], (0, 8), (0, 6), sc=0.4))
fig("4M-GEO-ANAL-SM25")(lambda: _plano_pts([(0, 0), (10, 0), (4, 7)], (0, 10), (0, 7), sc=0.35))
fig("4M-GEO-ANAL-SM27")(lambda: _plano_pts([(1, 1), (4, 2), (2, 5)], (0, 4), (0, 5)))
fig("4M-GEO-ANAL-SM28")(lambda: _plano_pts([(0, 0), (6, 0), (6, 4), (2, 4)], (0, 6), (0, 4)))
fig("4M-GEO-ANAL-SM47")(lambda: _plano_pts([(2, 1), (8, 1), (5, 6)], (0, 8), (0, 6), sc=0.4))
fig("4M-GEO-ANAL-SM41")(lambda: _plano_pts([(1, 1), (4, 5), (9, 5)], (0, 9), (0, 5), cerrar=False, sc=0.4).replace(
    "\\end{tikzpicture}", "\\draw[line width=1pt] (1,1) -- (4,5) -- (9,5);\n\\end{tikzpicture}"))


@fig("4M-GEO-ANAL-SM49")
def _faro():
    return T("\\draw[gray!30, very thin] (-11,-11) grid (11,11);\n"
             "\\draw[-{Latex[length=2mm]}, thick] (-11.5,0) -- (11.8,0) node[right] {$x$};\n"
             "\\draw[-{Latex[length=2mm]}, thick] (0,-11.5) -- (0,11.8) node[above] {$y$};\n"
             "\\draw[fill=azul!12, fill opacity=0.6] (0,0) circle (10);\n"
             "\\draw[line width=1pt] (-11,8) -- (11,8) node[right] {$y=8$};\n\\fill (0,0) circle (4pt);", 0.17)
