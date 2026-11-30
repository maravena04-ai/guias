"""Figuras de los ítems de alternativas de Geometría de I° medio (ver figuras_items_geo.py)."""
import math

import geo3d
from geo import Fig, _f
from figuras_items_geo_7b import T, nuevo_tri, vert, lados3
from figuras_items_geo_8b import extruir

FIGURAS = {}


def fig(id_):
    def reg(f):
        FIGURAS[id_] = f()
        return f
    return reg


# ================================================================== 1M-GEO-SEM
def tales_tri(t, alfa=62, beta=48, base=4.6, nombres=True):
    """Triángulo ABC con DE paralelo a BC; D en AB a la fracción t desde A. A arriba, BC abajo."""
    F = Fig(0.8)
    B, C, A = vert(alfa, beta, base)       # B y C en la base, A arriba
    F.pt("B", *B, "B", "below left")
    F.pt("C", *C, "C", "below right")
    F.pt("A", *A, "A", "above")
    F.pt("D", A[0] + t * (B[0] - A[0]), A[1] + t * (B[1] - A[1]), "D", "left")
    F.pt("E", A[0] + t * (C[0] - A[0]), A[1] + t * (C[1] - A[1]), "E", "right")
    F.draw("\\draw (A) -- (B) -- (C) -- cycle; \\draw (D) -- (E);")
    return F


fig("1M-GEO-SEM-SM05")(lambda: tales_tri(0.4).tex())
fig("1M-GEO-SEM-SM28")(lambda: tales_tri(1 / 3).tex())
fig("1M-GEO-SEM-SM29")(lambda: tales_tri(0.4).tex())
fig("1M-GEO-SEM-SM30")(lambda: tales_tri(0.25).tex())
fig("1M-GEO-SEM-SM52")(lambda: tales_tri(0.45).tex())


@fig("1M-GEO-SEM-SM31")
def _paralela_media():
    F = tales_tri(0.5)
    F.draw("\\draw[fill=azul!15] (A) -- (D) -- (E) -- cycle; \\draw[l1] (A) -- (D); \\draw[l1] (D) -- (B);"
           " \\draw[l1] (A) -- (E); \\draw[l1] (E) -- (C);")
    return F.tex()


def tales_rectas(s1, s2, nombres=("a", "b", "c", "d"), rectas=True):
    """Tres paralelas horizontales que cortan dos transversales; en la izquierda segmentos s1, en la derecha s2
    (la inclinación de cada transversal hace que sus segmentos midan en proporción a los datos)."""
    t1 = s1[0] + s1[1]
    k = 3.0 / t1
    y = [0, -s1[0] * k, -t1 * k]
    m1 = 0.35
    f1 = math.hypot(1, m1)
    k2 = (s2[0] + s2[1]) / t1
    m2 = math.sqrt(max((f1 * k2) ** 2 - 1, 0))
    pl = [(0.6 + m1 * yy, yy) for yy in y]
    pr = [(3.0 - m2 * yy, yy) for yy in y]
    xmin = min(p[0] for p in pl) - 0.6
    xmax = max(p[0] for p in pr) + 0.6
    s = []
    for i, yy in enumerate(y):
        s.append(f"\\draw[paralela=0.95] ({_f(xmin)},{_f(yy)}) -- ({_f(xmax)},{_f(yy)})" + (f" node[right] {{$L_{i + 1}$}};" if rectas else ";"))
    for p in (pl, pr):
        ext0 = (p[0][0] + (p[0][0] - p[2][0]) * 0.12, p[0][1] + (p[0][1] - p[2][1]) * 0.12)
        ext1 = (p[2][0] + (p[2][0] - p[0][0]) * 0.12, p[2][1] + (p[2][1] - p[0][1]) * 0.12)
        s.append(f"\\draw ({_f(ext0[0])},{_f(ext0[1])}) -- ({_f(ext1[0])},{_f(ext1[1])});")
        for x, yy in p:
            s.append(f"\\fill ({_f(x)},{_f(yy)}) circle (1.3pt);")
    for (p, q, nm, lado) in ((pl[0], pl[1], nombres[0], "left"), (pl[1], pl[2], nombres[1], "left"),
                             (pr[0], pr[1], nombres[2], "right"), (pr[1], pr[2], nombres[3], "right")):
        if nm:
            s.append(f"\\node[{lado}, inner sep=3pt] at ({_f((p[0] + q[0]) / 2)},{_f((p[1] + q[1]) / 2)}) {{${nm}$}};")
    return T("\n".join(s), 0.8)


fig("1M-GEO-SEM-SM06")(lambda: tales_rectas((3, 5), (4.5, 7.5)))
fig("1M-GEO-SEM-SM33")(lambda: tales_rectas((2, 5), (4, 10), ("", "", "", "x"), rectas=False))
fig("1M-GEO-SEM-SM34")(lambda: tales_rectas((6, 9), (8, 12), ("", "", "", ""), rectas=False))
fig("1M-GEO-SEM-SM36")(lambda: tales_rectas((80, 120), (100, 150), ("", "", "", ""), rectas=False))


def euclides(p, q, nombres, k=None):
    """Triángulo rectángulo en C con hipotenusa AB horizontal; D pie de la altura. p = DB (proyección de a = BC), q = AD."""
    k = k or 5.0 / (p + q)
    h = math.sqrt(p * q)
    F = Fig(0.8)
    F.pt("A", 0, 0, "A", "below left")
    F.pt("B", (p + q) * k, 0, "B", "below right")
    F.pt("C", q * k, h * k, "C", "above")
    F.pt("D", q * k, 0, "D", "below")
    F.draw("\\draw (A) -- (B) -- (C) -- cycle; \\draw[dashed] (C) -- (D);")
    F.arco("C", "A", "B", recto=True)
    F.arco("D", "C", "B", recto=True)
    lab = {"a": ("C", "B", "above right"), "b": ("A", "C", "above left"), "h": ("C", "D", "left"),
           "p": ("D", "B", "below"), "q": ("A", "D", "below"), "c": None}
    for n in nombres:
        if n == "c":
            F.draw(f"\\draw[thin, |-|] (0,-0.85) -- ({_f((p + q) * k)},-0.85) node[midway, fill=white, inner sep=1pt] {{$c$}};")
            continue
        u, v, pos = lab[n]
        F.draw(f"\\path ({u}) -- node[{pos}, inner sep={'1' if n == 'h' else '3'}pt] {{${n}$}} ({v});")
    return F.tex()


fig("1M-GEO-SEM-SM07")(lambda: euclides(16, 9, "pqh"))
fig("1M-GEO-SEM-SM08")(lambda: euclides(6.4, 3.6, "acp"))
fig("1M-GEO-SEM-SM39")(lambda: euclides(9, 4, ""))
fig("1M-GEO-SEM-SM40")(lambda: euclides(16, 9, ""))
fig("1M-GEO-SEM-SM41")(lambda: euclides(6.4, 3.6, ""))
fig("1M-GEO-SEM-SM42")(lambda: euclides(16, 9, ""))
fig("1M-GEO-SEM-SM43")(lambda: euclides(10, 8, ""))


def sombras(h1, s1, h2, s2, k):
    """Objeto pequeño (persona/poste) y grande (edificio/árbol) con sus sombras y los rayos del sol."""
    x2 = s1 * k + 1.2
    s = [f"\\draw (-0.3,0) -- ({_f(x2 + s2 * k + 0.4)},0);",
         f"\\draw[line width=2pt] (0,0) -- (0,{_f(h1 * k)});",
         f"\\draw[dashed] (0,{_f(h1 * k)}) -- ({_f(s1 * k)},0);",
         f"\\draw[line width=1.4pt] (0,0) -- ({_f(s1 * k)},0);",
         f"\\draw[fill=gray!20] ({_f(x2 - 0.25)},0) rectangle ({_f(x2)},{_f(h2 * k)});",
         f"\\draw[dashed] ({_f(x2)},{_f(h2 * k)}) -- ({_f(x2 + s2 * k)},0);",
         f"\\draw[line width=1.4pt] ({_f(x2)},0) -- ({_f(x2 + s2 * k)},0);"]
    return T("\n".join(s))


fig("1M-GEO-SEM-SM09")(lambda: sombras(3, 4.5, 18, 27, 0.1))
fig("1M-GEO-SEM-SM45")(lambda: sombras(1.6, 2, 12, 15, 0.15))
fig("1M-GEO-SEM-SM48")(lambda: sombras(4, 3, 20, 15, 0.12))


@fig("1M-GEO-SEM-SM46")
def _espejo():
    k = 0.3
    return T(f"\\draw (-0.3,0) -- ({_f(12 * k + 0.5)},0);\n\\draw[line width=2pt] (0,0) -- (0,{_f(1.5 * k)});\n"
             f"\\fill (0,{_f(1.5 * k)}) circle (1.6pt);\n"
             f"\\draw[fill=gray!20] ({_f(12 * k)},0) rectangle ({_f(12 * k + 0.4)},{_f(7.5 * k)});\n"
             f"\\draw[dashed] (0,{_f(1.5 * k)}) -- ({_f(2 * k)},0) -- ({_f(12 * k)},{_f(7.5 * k)});\n"
             f"\\draw[line width=2pt] ({_f(2 * k - 0.15)},0) -- ({_f(2 * k + 0.15)},0);\n"
             f"\\node[below, font=\\footnotesize] at ({_f(2 * k)},0) {{espejo}};")


@fig("1M-GEO-SEM-SM14")
def _dos_semejantes():
    A, B, C = lados3(7, 5.5, 6, base=2.4)
    s = 1.5
    F = Fig(0.8)
    F.pt("A", *A, "A", "below left")
    F.pt("B", *B, "B", "below right")
    F.pt("C", *C, "C", "above")
    F.pt("P", A[0] * s + 3.4, A[1] * s, "P", "below left")
    F.pt("Q", B[0] * s + 3.4, B[1] * s, "Q", "below right")
    F.pt("R", C[0] * s + 3.4, C[1] * s, "R", "above")
    F.draw("\\draw (A) -- (B) -- (C) -- cycle; \\draw (P) -- (Q) -- (R) -- cycle;")
    return F.tex()


@fig("1M-GEO-SEM-SM12")
def _rectangulos():
    return T("\\draw (0,0) rectangle (4,6); \\draw (5.5,0) rectangle (15.5,15);", 0.2)


# ================================================================== 1M-GEO-HOM
def homotecia_recta(op, opp, nombres=("O", "P", "P'"), k=0.5):
    s = [f"\\draw[thin] (-0.4,0) -- ({_f(max(op, opp) * k + 0.6)},0);"]
    for x, n in ((0, nombres[0]), (op * k, nombres[1]), (opp * k, nombres[2])):
        s.append(f"\\fill ({_f(x)},0) circle (1.6pt); \\node[below, inner sep=4pt] at ({_f(x)},0) {{${n}$}};")
    return T("\n".join(s))


fig("1M-GEO-HOM-SM18")(lambda: homotecia_recta(4, 12, k=0.35))
fig("1M-GEO-HOM-SM20")(lambda: homotecia_recta(6, 2, k=0.6))


@fig("1M-GEO-HOM-SM42")
def _proyector():
    k = 0.55
    return T(f"\\fill (0,0) circle (1.8pt); \\node[left] at (0,0) {{$O$}};\n"
             f"\\draw[line width=1.6pt] ({_f(2 * k)},-0.25) -- ({_f(2 * k)},0.25);\n"
             f"\\draw[line width=1.6pt] ({_f(6 * k)},-0.75) -- ({_f(6 * k)},0.75);\n"
             f"\\draw[dashed] (0,0) -- ({_f(6 * k)},0.75); \\draw[dashed] (0,0) -- ({_f(6 * k)},-0.75);\n"
             f"\\node[above, font=\\footnotesize] at ({_f(2 * k)},0.3) {{diapositiva}};\n"
             f"\\node[below, font=\\footnotesize] at ({_f(6 * k)},-0.8) {{pantalla}};")


# ================================================================== 1M-GEO-CONO
def piramide_cuad(altura=True, apotema=False, sc=0.7):
    return geo3d.piramide(4, nom_b="", altura="{}" if altura else None, apotema="{}" if apotema else None, scale=sc)


fig("1M-GEO-CONO-SM03")(lambda: geo3d.piramide(4, "", "{}", "{}", R=1.5 * 1.0, H=2.0))
fig("1M-GEO-CONO-SM14")(lambda: geo3d.piramide(4, "", "{}", "{}", R=1.5, H=1.4))
fig("1M-GEO-CONO-SM15")(lambda: geo3d.piramide(4, "", "{}", "{}", R=1.5, H=2.6))
fig("1M-GEO-CONO-SM17")(lambda: geo3d.piramide(4, "", "{}", None, R=1.4, H=2.4))
fig("1M-GEO-CONO-SM18")(lambda: geo3d.piramide(4, "", None, "{}", R=1.8, H=1.5))


def cono(r, h, k, altura=True, radio=True, gen=False):
    return geo3d.T(geo3d.cono_cmd(r * k, h * k, nom_r="{}" if radio else "", nom_h="{}" if altura else "",
                                  nom_g=""), 0.7)


fig("1M-GEO-CONO-SM04")(lambda: cono(6, 8, 0.25))
fig("1M-GEO-CONO-SM07")(lambda: cono(6, 8, 0.25))
fig("1M-GEO-CONO-SM08")(lambda: cono(3, 4, 0.5))
fig("1M-GEO-CONO-SM25")(lambda: cono(5, 12, 0.2))
fig("1M-GEO-CONO-SM26")(lambda: cono(8, 15, 0.17))
fig("1M-GEO-CONO-SM32")(lambda: cono(9, 12, 0.17))
fig("1M-GEO-CONO-SM36")(lambda: cono(6, 5, 0.3))
fig("1M-GEO-CONO-SM37")(lambda: cono(3, 4, 0.5))
fig("1M-GEO-CONO-SM33")(lambda: cono(8, math.sqrt(400 - 64), 0.13, altura=False))


@fig("1M-GEO-CONO-SM38")
def _vaso():
    k = 0.28
    r, h = 4 * k, 9 * k
    return T(f"\\fill[azul!12] ({_f(-r)},{_f(h)}) -- (0,0) -- ({_f(r)},{_f(h)}) arc (0:-180:{_f(r)} and {_f(r * 0.35)});\n"
             f"\\draw ({_f(-r)},{_f(h)}) -- (0,0) -- ({_f(r)},{_f(h)});\n"
             f"\\draw[fill=azul!5] (0,{_f(h)}) ellipse ({_f(r)} and {_f(r * 0.35)});\n"
             f"\\draw[dashed] (0,0) -- (0,{_f(h)}); \\draw[thin] (0,{_f(h)}) -- ({_f(r)},{_f(h)});", 0.7)


def silo(r, hc, hk, k, sc=0.7):
    return geo3d.T(geo3d.cilindro_cmd(r * k, hc * k, nom_r="", nom_h="") + "\n"
                   + geo3d.cono_cmd(r * k, hk * k, y0=hc * k, nom_r="", nom_h="", nom_g=""), sc)


fig("1M-GEO-CONO-SM10")(lambda: silo(3, 10, 4, 0.18))
fig("1M-GEO-CONO-SM43")(lambda: silo(3, 2, 4, 0.3))
@fig("1M-GEO-CONO-SM44")
def _cil_menos_cono():
    k = 0.35
    r, h = 3 * k, 6 * k
    return geo3d.T(geo3d.cilindro_cmd(r, h, nom_r="", nom_h="") + "\n"
                   + f"\\draw[dashed] ({_f(-r)},{_f(h)}) -- (0,0) -- ({_f(r)},{_f(h)});", 0.7)


@fig("1M-GEO-CONO-SM46")
def _trompo():
    k = 0.35
    r, h1, h2 = 3 * k, 4 * k, 2 * k
    return T(f"\\fill[azul!12] ({_f(-r)},0) -- (0,{_f(h1)}) -- ({_f(r)},0) -- (0,{_f(-h2)}) -- cycle;\n"
             f"\\draw ({_f(-r)},0) -- (0,{_f(h1)}) -- ({_f(r)},0) -- (0,{_f(-h2)}) -- cycle;\n"
             f"\\draw[dashed] (0,0) ellipse ({_f(r)} and {_f(r * 0.35)});", 0.7)


@fig("1M-GEO-CONO-SM47")
def _casa_piramide():
    k = 0.35
    L = 6 * k
    c = geo3d.c
    V = (L / 2, L + 4 * k, L / 2)
    top = [(0, L, 0), (L, L, 0), (L, L, L), (0, L, L)]
    extra = "\n".join(f"\\draw{'[oculta]' if i == 3 else ''} {c(p)} -- {c(V)};" for i, p in enumerate(top))
    return geo3d.T(extruir([(0, 0), (6, 0), (6, 6), (0, 6)], 6, k, extra=extra), 0.7)


@fig("1M-GEO-CONO-SM45")
def _embudo_vaso():
    k = 0.2
    return geo3d.T(f"\\begin{{scope}}[yscale=-1, shift={{(0,-{_f(10 * k)})}}]" + geo3d.cono_cmd(6 * k, 10 * k, nom_r="", nom_h="", nom_g="") + "\\end{scope}\n"
                   + geo3d.cilindro_cmd(4 * k, 6 * k, x0=3.2, nom_r="", nom_h=""), 0.7)
