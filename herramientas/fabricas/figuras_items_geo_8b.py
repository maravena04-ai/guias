"""Figuras de los ítems de alternativas de Geometría de 8° básico (ver figuras_items_geo.py)."""
import math

import geo3d
from geo import Fig, _f
from figuras_items_geo_7b import T, nuevo_tri, regular, vert, medio, _plano_pts, _rombo, _trapecio

FIGURAS = {}


def fig(id_):
    def reg(f):
        FIGURAS[id_] = f()
        return f
    return reg


# ------------------------------------------------------------------ cuerpos: extrusión de una cara frontal
def extruir(poly, d, k=1.0, relleno="azul!12", extra=""):
    """Prisma recto cuya cara frontal es el polígono poly (puntos (x, y), antihorario) y profundidad d hacia el fondo."""
    P = [(x * k, y * k, 0.0) for x, y in poly]
    Q = [(x * k, y * k, d * k) for x, y in poly]
    n = len(poly)
    vis = []
    for i in range(n):
        (x1, y1, _), (x2, y2, _) = P[i], P[(i + 1) % n]
        nx, ny = (y2 - y1), -(x2 - x1)          # normal exterior para polígono antihorario
        vis.append(geo3d.visible((nx, ny, 0)))
    c = geo3d.c
    s = []
    for i in range(n):
        if vis[i]:
            j = (i + 1) % n
            s.append(f"\\fill[{relleno}] {c(P[i])} -- {c(P[j])} -- {c(Q[j])} -- {c(Q[i])} -- cycle;")
    s.append(f"\\fill[azul!5] " + " -- ".join(c(p) for p in P) + " -- cycle;")
    for i in range(n):
        j = (i + 1) % n
        s.append(f"\\draw {c(P[i])} -- {c(P[j])};")
        s.append(f"\\draw{'' if vis[i] else '[oculta]'} {c(Q[i])} -- {c(Q[j])};")
        s.append(f"\\draw{'' if (vis[i] or vis[i - 1]) else '[oculta]'} {c(P[i])} -- {c(Q[i])};")
    if extra:
        s.append(extra)
    return "\n".join(s)


def caja(L, H, P, k=0.3, sc=0.7):
    return geo3d.T(extruir([(0, 0), (L, 0), (L, H), (0, H)], P, k), sc)


def cilindro(r, h, k=0.25, nom_r="", nom_h=""):
    return geo3d.T(geo3d.cilindro_cmd(r * k, h * k, nom_r=nom_r, nom_h=nom_h), 0.7)


# ================================================================== 8B-GEO-ISO
fig("8B-GEO-ISO-SM11")(lambda: regular(4, r=1.4))
fig("8B-GEO-ISO-SM40")(lambda: regular(6, r=1.4))
fig("8B-GEO-ISO-SM46")(lambda: regular(3, r=1.5))
fig("8B-GEO-ISO-SM50")(lambda: regular(5, r=1.4))
fig("8B-GEO-ISO-SM47")(lambda: T("\\draw (0,0) rectangle (3.6,2);"))
fig("8B-GEO-ISO-SM21")(lambda: _plano_pts([(0, 0), (2, 0), (0, 3)], (-4, 2), (0, 4)))


@fig("8B-GEO-ISO-SM29")
def _billar():
    return _plano_pts([(1, 2), (5, 2)], (0, 6), (-2, 3), cerrar=False).replace(
        "\\end{tikzpicture}", "\\node[above left] at (1,2) {$A$}; \\node[above right] at (5,2) {$B$};\n\\end{tikzpicture}")


@fig("8B-GEO-ISO-SM38")
def _reloj_min():
    s = ["\\draw[line width=1pt] (0,0) circle (1.5);"]
    for k in range(12):
        a = 90 - 30 * k
        s.append(f"\\draw ({a}:1.35) -- ({a}:1.5);")
        s.append(f"\\node[font=\\footnotesize] at ({a}:1.12) {{{12 if k == 0 else k}}};")
    s.append("\\draw[line width=1.2pt, -{Latex[length=2mm]}] (0,0) -- (90:0.95);")
    s.append("\\draw[thin, dashed, -{Latex[length=2mm]}] (0,0) -- (0:0.95);")
    s.append("\\draw[thin, -{Latex[length=1.6mm]}] (80:0.55) arc (80:10:0.55);")
    s.append("\\fill (0,0) circle (1.5pt);")
    return T("\n".join(s))


# ================================================================== 8B-GEO-PIT
def rect_tri(a, b, k, nombres=("a", "b", "c"), vert_nom=None, sc=0.8):
    """Triángulo rectángulo con catetos a (horizontal) y b (vertical); ángulo recto abajo a la izquierda."""
    F = Fig(sc)
    vn = vert_nom or (None, None, None)
    F.pt("C", 0, 0, vn[0], "below left")
    F.pt("A", a * k, 0, vn[1], "below right")
    F.pt("B", 0, b * k, vn[2], "above left")
    F.draw("\\draw (C) -- (A) -- (B) -- cycle;")
    F.arco("C", "A", "B", recto=True)
    if nombres[0]:
        F.draw(f"\\path (C) -- node[below, inner sep=3pt] {{${nombres[0]}$}} (A);")
    if nombres[1]:
        F.draw(f"\\path (C) -- node[left, inner sep=3pt] {{${nombres[1]}$}} (B);")
    if nombres[2]:
        F.draw(f"\\path (A) -- node[above right, inner sep=2pt] {{${nombres[2]}$}} (B);")
    return F


fig("8B-GEO-PIT-SM01")(lambda: rect_tri(4, 3, 0.8).tex())
fig("8B-GEO-PIT-SM02")(lambda: rect_tri(8, 6, 0.4, (None, None, None)).tex())
fig("8B-GEO-PIT-SM04")(lambda: rect_tri(12, 5, 0.3, (None, None, None)).tex())
fig("8B-GEO-PIT-SM18")(lambda: rect_tri(12, 9, 0.28, (None, None, None)).tex())


@fig("8B-GEO-PIT-SM14")
def _cuadrados_lados():
    # catetos 3 (horizontal) y 4 (vertical), hipotenusa 5
    s = ["\\draw[fill=azul!10] (0,0) -- (3,0) -- (3,-3) -- (0,-3) -- cycle;",
         "\\draw[fill=azul!10] (0,0) -- (0,4) -- (-4,4) -- (-4,0) -- cycle;",
         "\\draw[fill=azul!10] (3,0) -- (0,4) -- (4,7) -- (7,3) -- cycle;",
         "\\draw[line width=1.2pt, fill=white] (0,0) -- (3,0) -- (0,4) -- cycle;",
         "\\draw[thin] (0.3,0) -- (0.3,0.3) -- (0,0.3);"]
    return T("\n".join(s), 0.38)


@fig("8B-GEO-PIT-SM07")
def _diag_cuadrado():
    return T("\\draw (0,0) rectangle (2,2); \\draw[dashed] (0,0) -- (2,2) node[midway, above left] {$d$};")


FIGURAS["8B-GEO-PIT-SM34"] = FIGURAS["8B-GEO-PIT-SM07"]
FIGURAS["8B-GEO-PIT-SM36"] = FIGURAS["8B-GEO-PIT-SM07"]
fig("8B-GEO-PIT-SM39")(lambda: T("\\draw (0,0) rectangle (3.6,1.5); \\draw[dashed] (0,0) -- (3.6,1.5) node[midway, above left] {$d$};"))


def _equilatero(nom_lado="a", nom_h="h"):
    F = nuevo_tri(*vert(60, 60, 3.6))
    medio(F, "H", "A", "B")
    F.draw(f"\\draw[dashed] (C) -- (H) node[midway, right] {{${nom_h}$}};")
    F.arco("H", "C", "B", recto=True)
    if nom_lado:
        F.draw(f"\\med{{A}}{{B}}{{${nom_lado}$}} \\med{{C}}{{A}}{{${nom_lado}$}} \\med{{B}}{{C}}{{${nom_lado}$}}")
    else:
        F.draw("\\draw[l1] (A) -- (B); \\draw[l1] (B) -- (C); \\draw[l1] (C) -- (A);")
    return F.tex()


fig("8B-GEO-PIT-SM08")(lambda: _equilatero())
fig("8B-GEO-PIT-SM35")(lambda: _equilatero(None))
fig("8B-GEO-PIT-SM37")(lambda: _equilatero(None))
fig("8B-GEO-PIT-SM09")(lambda: _rombo(16, 12))
fig("8B-GEO-PIT-SM40")(lambda: _rombo(24, 10).replace("scale=0.32", "scale=0.2"))
fig("8B-GEO-PIT-SM41")(lambda: _trapecio(16, 10, 4))


@fig("8B-GEO-PIT-SM10")
def _diag_cubo():
    return geo3d.T(extruir([(0, 0), (2, 0), (2, 2), (0, 2)], 2, extra="\\draw[dashed] (0,0) -- " + geo3d.c((2, 2, 2)) + ";"), 0.8)


@fig("8B-GEO-PIT-SM42")
def _diag_caja():
    return geo3d.T(extruir([(0, 0), (12, 0), (12, 3), (0, 3)], 4, 0.25,
                           extra="\\draw[dashed] (0,0) -- " + geo3d.c((3, 0.75, 1)) + ";"), 0.8)


@fig("8B-GEO-PIT-SM44")
def _cono():
    return geo3d.T(geo3d.cono_cmd(6 * 0.22, 8 * 0.22, nom_r="", nom_h="", nom_g=""), 0.8)


def _pared_escalera(base, alto, cosa="escalera"):
    k = 2.6 / max(base, alto)
    x, y = base * k, alto * k
    s = [f"\\fill[gray!15] (-0.25,-0.05) rectangle (0,{_f(y + 0.4)}); \\draw (0,-0.05) -- (0,{_f(y + 0.4)});",
         f"\\draw (-0.4,0) -- ({_f(x + 0.6)},0);",
         f"\\draw[line width=1.6pt] ({_f(x)},0) -- (0,{_f(y)});",
         "\\draw[thin] (0.2,0) -- (0.2,0.2) -- (0,0.2);"]
    return T("\n".join(s))


fig("8B-GEO-PIT-SM11")(lambda: _pared_escalera(2.5, 6))


@fig("8B-GEO-PIT-SM12")
def _arbol():
    # quiebre a 6 m; la parte caída (10 m) llega a 8 m de la base
    k = 0.22
    return T(f"\\draw (-0.5,0) -- ({_f(9 * k)},0);\n\\draw[line width=2pt] (0,0) -- (0,{_f(6 * k)});\n"
             f"\\draw[line width=1.4pt] (0,{_f(6 * k)}) -- ({_f(8 * k)},0);\n"
             f"\\draw[dotted] (0,{_f(6 * k)}) -- (0,{_f(16 * k)});\n\\draw[thin] (0.18,0) -- (0.18,0.18) -- (0,0.18);")




def _poste(base, alto):
    k = 2.6 / max(base, alto)
    return T(f"\\draw (-0.4,0) -- ({_f(base * k + 0.5)},0);\n\\draw[line width=2.2pt] (0,0) -- (0,{_f(alto * k)});\n"
             f"\\draw ({_f(base * k)},0) -- (0,{_f(alto * k)});\n\\draw[thin] (0.2,0) -- (0.2,0.2) -- (0,0.2);")


fig("8B-GEO-PIT-SM47")(lambda: _poste(6, 8))


@fig("8B-GEO-PIT-SM45")
def _tele():
    return T("\\draw[line width=1.4pt, rounded corners=1pt] (0,0) rectangle (3.2,2.4);\n"
             "\\draw[dashed] (0,0) -- (3.2,2.4);\n\\draw (1.4,0) -- (1.2,-0.35) -- (2,-0.35) -- (1.8,0);")


def _rumbo(dx, dy, k, rosa=True):
    s = [f"\\fill (0,0) circle (1.8pt); \\draw[-{{Latex[length=2mm]}}] (0,0) -- ({_f(dx * k)},0);",
         f"\\draw[-{{Latex[length=2mm]}}] ({_f(dx * k)},0) -- ({_f(dx * k)},{_f(dy * k)});",
         f"\\draw[dashed] (0,0) -- ({_f(dx * k)},{_f(dy * k)});",
         f"\\draw[thin] ({_f(dx * k - 0.2 * (1 if dx > 0 else -1))},0) -- ({_f(dx * k - 0.2 * (1 if dx > 0 else -1))},{_f(0.2 * (1 if dy > 0 else -1))}) -- ({_f(dx * k)},{_f(0.2 * (1 if dy > 0 else -1))});"]
    if rosa:
        s.append("\\begin{scope}[shift={(-0.9,0.6)}, scale=0.35]\\draw[thin] (0,-1) -- (0,1) (-1,0) -- (1,0);"
                 "\\node[font=\\scriptsize, above] at (0,1) {N};\\end{scope}")
    return T("\n".join(s))


fig("8B-GEO-PIT-SM46")(lambda: _rumbo(12, -5, 0.22))


@fig("8B-GEO-PIT-SM50")
def _aviones():
    k = 0.0065
    return T(f"\\fill (0,0) circle (1.8pt);\n\\draw[-{{Latex[length=2mm]}}] (0,0) -- (0,{_f(300 * k)});\n"
             f"\\draw[-{{Latex[length=2mm]}}] (0,0) -- ({_f(-400 * k)},0);\n\\draw[dashed] ({_f(-400 * k)},0) -- (0,{_f(300 * k)});\n"
             "\\draw[thin] (-0.2,0) -- (-0.2,0.2) -- (0,0.2);\n"
             f"\\begin{{scope}}[shift={{(0.8,0.6)}}, scale=0.35]\\draw[thin] (0,-1) -- (0,1) (-1,0) -- (1,0);"
             "\\node[font=\\scriptsize, above] at (0,1) {N};\\end{scope}")


@fig("8B-GEO-PIT-SM48")
def _rampa():
    k = 0.45
    return T(f"\\draw[fill=gray!15] (0,0) -- ({_f(7 * k)},0) -- ({_f(7 * k)},{_f(1 * k)}) -- cycle;\n"
             f"\\draw[thin] ({_f(7 * k - 0.2)},0) -- ({_f(7 * k - 0.2)},0.2) -- ({_f(7 * k)},0.2);")


@fig("8B-GEO-PIT-SM49")
def _cancha():
    k = 0.025
    return T(f"\\draw[fill=green!8] (0,0) rectangle ({_f(120 * k)},{_f(90 * k)});\n"
             f"\\draw[dashed, -{{Latex[length=2mm]}}] (0,0) -- ({_f(120 * k)},{_f(90 * k)});\n"
             f"\\draw[line width=1.2pt, -{{Latex[length=2mm]}}] (0,-0.12) -- ({_f(120 * k + 0.12)},-0.12) -- ({_f(120 * k + 0.12)},{_f(90 * k)});")


fig("8B-GEO-PIT-SM43")(lambda: _plano_pts([(1, 2), (4, 6)], (0, 5), (0, 6), cerrar=False))


# ================================================================== 8B-GEO-PRIS
fig("8B-GEO-PRIS-SM03")(lambda: caja(5, 5, 5, 0.4))
fig("8B-GEO-PRIS-SM31")(lambda: caja(4, 4, 4, 0.5))
fig("8B-GEO-PRIS-SM06")(lambda: caja(10, 6, 4, 0.3))
fig("8B-GEO-PRIS-SM20")(lambda: caja(4, 2, 3, 0.6))
fig("8B-GEO-PRIS-SM32")(lambda: caja(30, 12, 20, 0.11))
fig("8B-GEO-PRIS-SM53")(lambda: caja(20, 5, 10, 0.15))
fig("8B-GEO-PRIS-SM13")(lambda: caja(8, 1.2, 4, 0.4))
def _agua(L, H, P, k):
    c = geo3d.c
    return (f"\\fill[azul!25, opacity=0.6] {c((0, 0, 0))} -- {c((L * k, 0, 0))} -- {c((L * k, H * k, 0))} -- {c((0, H * k, 0))} -- cycle;\n"
            f"\\fill[azul!15, opacity=0.6] {c((L * k, 0, 0))} -- {c((L * k, 0, P * k))} -- {c((L * k, H * k, P * k))} -- {c((L * k, H * k, 0))} -- cycle;\n"
            f"\\draw[thin] {c((0, H * k, 0))} -- {c((L * k, H * k, 0))} -- {c((L * k, H * k, P * k))};")


fig("8B-GEO-PRIS-SM52")(lambda: geo3d.T(extruir([(0, 0), (50, 0), (50, 40), (0, 40)], 30, 0.07, relleno="white",
                                                     extra=_agua(50, 30, 30, 0.07)), 0.7))


fig("8B-GEO-PRIS-SM08")(lambda: geo3d.T(extruir([(0, 0), (4, 0), (0, 3)], 10, 0.3), 0.7))
fig("8B-GEO-PRIS-SM22")(lambda: geo3d.T(extruir([(0, 0), (4, 0), (0, 3)], 10, 0.3), 0.7))
fig("8B-GEO-PRIS-SM38")(lambda: geo3d.T(extruir([(0, 0), (6, 0), (2, 4)], 10, 0.3,
                                                     extra="\\draw[dashed] (0.6,0) -- (0.6,1.2);"), 0.7))
fig("8B-GEO-PRIS-SM41")(lambda: geo3d.T(extruir([(0, 0), (3, 0), (1.5, 2)], 4, 0.7), 0.7))
fig("8B-GEO-PRIS-SM40")(lambda: geo3d.T(extruir([(0, 30), (10, 0), (50, 0), (60, 30)][::-1][::-1], 100, 0.03), 0.7))
fig("8B-GEO-PRIS-SM42")(lambda: geo3d.prisma_regular(6, "", "", R=1.1, H=1.8))
fig("8B-GEO-PRIS-SM10")(lambda: cilindro(5, 8))
fig("8B-GEO-PRIS-SM23")(lambda: cilindro(3, 10, 0.25))
fig("8B-GEO-PRIS-SM43")(lambda: cilindro(2, 10, 0.25))
fig("8B-GEO-PRIS-SM44")(lambda: cilindro(4, 12, 0.2))
fig("8B-GEO-PRIS-SM46")(lambda: cilindro(2, 1.5, 0.7))


@fig("8B-GEO-PRIS-SM47")
def _dos_cilindros():
    k = 0.3
    return geo3d.T(geo3d.cilindro_cmd(4 * k, 2 * k, nom_r="", nom_h="") + "\n"
                   + geo3d.cilindro_cmd(2 * k, 8 * k, x0=3.0, nom_r="", nom_h="")
                   + "\n\\node[below=4pt] at (0,-0.4) {A}; \\node[below=4pt] at (3,-0.2) {B};", 0.7)


fig("8B-GEO-PRIS-SM48")(lambda: geo3d.T(extruir([(0, 0), (3, 0), (3, 6), (0, 6)], 3, 0.4,
                                                     extra="\\draw (0,1.2) -- (1.2,1.2) -- " + geo3d.c((1.2, 1.2, 1.2)) + ";"), 0.7))
fig("8B-GEO-PRIS-SM49")(lambda: geo3d.T(extruir([(0, 0), (6, 0), (6, 2), (2, 2), (2, 4), (0, 4)], 3, 0.4), 0.7))
fig("8B-GEO-PRIS-SM50")(lambda: geo3d.T(extruir([(0, 0), (6, 0), (6, 6), (0, 6)], 6, 0.4,
                                                     extra="\\draw[fill=white] (1.2,1.2) circle (0.4);"), 0.7))
fig("8B-GEO-PRIS-SM51")(lambda: geo3d.T(extruir([(0, 0), (10, 0), (10, 10), (5, 14), (0, 10)], 10, 0.22,
                                                     extra="\\draw (0,2.2) -- (2.2,2.2) -- " + geo3d.c((2.2, 2.2, 2.2)) + ";"), 0.7))
fig("8B-GEO-PRIS-SM24")(lambda: caja(4, 2.5, 3, 0.5))
