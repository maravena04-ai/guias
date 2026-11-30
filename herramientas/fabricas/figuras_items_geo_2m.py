"""Figuras de los ítems de alternativas de Geometría de II° medio (ver figuras_items_geo.py)."""
import math

import geo3d
from geo import Fig, _f
from figuras_items_geo_7b import T

FIGURAS = {}


def fig(id_):
    def reg(f):
        FIGURAS[id_] = f()
        return f
    return reg


FL = "-{Latex[length=2.2mm]}"


# ================================================================== 2M-GEO-VEC
def vectores(vs, xr, yr, sc=0.5, rejilla=True):
    """vs: lista de (x0, y0, x1, y1, nombre, pos, estilo)."""
    s = []
    if rejilla:
        s.append(f"\\draw[gray!30, very thin] ({xr[0] - 0.4},{yr[0] - 0.4}) grid ({xr[1] + 0.4},{yr[1] + 0.4});")
        s.append(f"\\draw[{FL}, thick] ({xr[0] - 0.6},0) -- ({xr[1] + 0.7},0) node[right] {{$x$}};")
        s.append(f"\\draw[{FL}, thick] (0,{yr[0] - 0.6}) -- (0,{yr[1] + 0.7}) node[above] {{$y$}};")
    for x0, y0, x1, y1, nm, pos, st in vs:
        s.append(f"\\draw[{FL}, line width=1.3pt, {st}] ({x0},{y0}) -- ({x1},{y1})"
                 + (f" node[midway, {pos}] {{${nm}$}};" if nm else ";"))
    return T("\n".join(s), sc)


fig("2M-GEO-VEC-SM09")(lambda: vectores([(0, 0, 5, 2, "\\vec F_1", "below right", ""), (0, 0, -1, 4, "\\vec F_2", "left", "")],
                                        (-2, 5), (0, 4)))
fig("2M-GEO-VEC-SM51")(lambda: vectores([(0, 0, 3, 4, "\\vec F_1", "right", ""), (0, 0, -1, 2, "\\vec F_2", "left", "")],
                                        (-2, 4), (0, 4)))
fig("2M-GEO-VEC-SM25")(lambda: vectores([(0, 0, 1, 4, "", "", ""), (1, 4, 4, 2, "", "", ""), (4, 2, 2, 3, "", "", "")],
                                        (0, 4), (0, 4)).replace("\\end{tikzpicture}",
    "\\node[below left] at (0,0) {$A$}; \\node[above] at (1,4) {$B$}; \\node[right] at (4,2) {$C$}; \\node[above left] at (2,3) {$D$};\n\\end{tikzpicture}"))
fig("2M-GEO-VEC-SM26")(lambda: vectores([(0, 0, 6, 0, "", "", ""), (6, 0, 6, 8, "", "", ""), (0, 0, 6, 8, "", "", "dashed, thin, -")],
                                        (0, 6), (0, 8), sc=0.3))
fig("2M-GEO-VEC-SM32")(lambda: vectores([(0, 0, 5, 0, "\\vec u", "below", ""), (0, 0, 1, 3, "\\vec v", "left", ""),
                                         (5, 0, 6, 3, "", "", "thin, dashed, -"), (1, 3, 6, 3, "", "", "thin, dashed, -")],
                                        (0, 6), (0, 3)))
fig("2M-GEO-VEC-SM53")(lambda: vectores([(0, 0, 0, 4, "\\text{bote}", "left", ""), (0, 0, 3, 0, "\\text{corriente}", "below", ""),
                                         (0, 4, 3, 4, "", "", "thin, dashed, -"), (3, 0, 3, 4, "", "", "thin, dashed, -")],
                                        (0, 3), (0, 4), sc=0.55, rejilla=False))


# ================================================================== 2M-GEO-TRIG
def rect(op, ady, nombres="ABC", lados=("a", "b", "c"), alfa="\\alpha", beta=None, k=None, sc=0.8):
    """Triángulo rectángulo en el tercer vértice: A abajo a la izquierda (ángulo alfa), C abajo a la derecha (recto),
    B arriba de C. op = BC (opuesto a alfa), ady = AC."""
    k = k or 4.2 / max(op, ady)
    nombres = nombres or "   "
    F = Fig(sc)
    F.pt("A", 0, 0, nombres[0].strip() or None, "below left")
    F.pt("C", ady * k, 0, nombres[2].strip() or None, "below right")
    F.pt("B", ady * k, op * k, nombres[1].strip() or None, "above right")
    F.draw("\\draw (A) -- (C) -- (B) -- cycle;")
    F.arco("C", "A", "B", recto=True)
    if alfa is not None:
        F.arco("A", "C", "B", alfa)
    if beta is not None:
        F.arco("B", "A", "C", beta)
    if lados:
        a, b, c = lados
        if a:
            F.draw(f"\\path (C) -- node[right, inner sep=3pt] {{${a}$}} (B);")
        if b:
            F.draw(f"\\path (A) -- node[below, inner sep=3pt] {{${b}$}} (C);")
        if c:
            F.draw(f"\\path (A) -- node[above left, inner sep=2pt] {{${c}$}} (B);")
    return F.tex()


fig("2M-GEO-TRIG-SM01")(lambda: rect(3, 4))
fig("2M-GEO-TRIG-SM02")(lambda: rect(3, 4))
fig("2M-GEO-TRIG-SM06")(lambda: rect(6 * math.sqrt(3), 6))
fig("2M-GEO-TRIG-SM12")(lambda: rect(3, 4, nombres="PQR", lados=None, alfa=None))
fig("2M-GEO-TRIG-SM13")(lambda: rect(5, 7, nombres="", lados=None, beta="\\beta"))
fig("2M-GEO-TRIG-SM05")(lambda: rect(1, math.sqrt(3), nombres="", lados=None, alfa=""))
fig("2M-GEO-TRIG-SM28")(lambda: rect(1, math.sqrt(3), nombres="", lados=("", "", ""), alfa="\\alpha"))
fig("2M-GEO-TRIG-SM24")(lambda: rect(math.sqrt(3), 1, nombres="", lados=None, alfa=""))
fig("2M-GEO-TRIG-SM16")(lambda: rect(6, 8, nombres="", lados=None))
fig("2M-GEO-TRIG-SM17")(lambda: rect(8, 15, nombres="", lados=None))
fig("2M-GEO-TRIG-SM29")(lambda: rect(14, 20, nombres="", lados=None))
fig("2M-GEO-TRIG-SM33")(lambda: rect(5 * math.sqrt(3), 5, nombres="", lados=None))
fig("2M-GEO-TRIG-SM34")(lambda: rect(4, math.sqrt(48), nombres="", lados=None))
fig("2M-GEO-TRIG-SM36")(lambda: rect(5, 5 * math.sqrt(3), nombres="", lados=None))


def escena(alto, base, angulo_en="base", nombre="", objeto="edificio", ojos=0.0, k=None, deprecion=False):
    """Escena de elevación: objeto vertical de altura 'alto' a distancia 'base' del observador; arco en el observador."""
    k = k or 3.6 / max(alto, base)
    F = Fig(0.8)
    F.pt("O", 0, 0)
    F.pt("P", base * k, 0)
    F.pt("Q", base * k, alto * k)
    F.draw(f"\\draw (-0.3,0) -- ({_f(base * k + 0.5)},0);")
    if objeto == "edificio":
        F.draw(f"\\draw[fill=gray!20] ({_f(base * k)},0) rectangle ({_f(base * k + 0.45)},{_f(alto * k)});")
    elif objeto == "arbol":
        F.draw(f"\\draw[line width=2pt] (P) -- ({_f(base * k)},{_f(alto * k * 0.6)});"
               f"\\draw[fill=gray!25] ({_f(base * k)},{_f(alto * k * 0.8)}) circle ({_f(alto * k * 0.22)});")
    else:
        F.draw("\\draw[line width=2pt] (P) -- (Q);")
    F.draw("\\draw[dashed] (O) -- (Q); \\fill (O) circle (1.5pt);")
    F.arco("O", "P", "Q", nombre)
    if objeto != "arbol":
        F.arco("P", "Q", "O", recto=True)
    return F.tex()


fig("2M-GEO-TRIG-SM08")(lambda: escena(30, 30))
fig("2M-GEO-TRIG-SM46")(lambda: escena(20, 20, objeto="arbol"))
fig("2M-GEO-TRIG-SM37")(lambda: escena(6, 6 * math.sqrt(3), objeto="poste"))


@fig("2M-GEO-TRIG-SM47")
def _depresion():
    k = 3.0 / 30
    d = 30 / math.sqrt(3)
    F = Fig(0.8)
    F.pt("T", 0, 30 * k)
    F.pt("H", 1.8, 30 * k)
    F.pt("X", d * k, 0)
    F.draw(f"\\draw[fill=gray!20] (-0.45,0) rectangle (0,{_f(30 * k)}); \\draw (-0.8,0) -- ({_f(d * k + 0.8)},0);")
    F.draw("\\draw[dashed] (T) -- (H); \\draw[dashed] (T) -- (X); \\fill (X) circle (1.8pt);")
    F.arco("T", "H", "X", "")
    return F.tex()


@fig("2M-GEO-TRIG-SM21")
def _escalera_muro():
    k = 0.8
    return T(f"\\fill[gray!15] (-0.25,0) rectangle (0,{_f(4 * k + 0.4)}); \\draw (0,0) -- (0,{_f(4 * k + 0.4)});\n"
             f"\\draw (-0.3,0) -- ({_f(3 * k + 0.6)},0); \\draw[line width=1.6pt] ({_f(3 * k)},0) -- (0,{_f(4 * k)});\n"
             f"\\coordinate (O) at ({_f(3 * k)},0); \\coordinate (P) at (0,{_f(4 * k)}); \\coordinate (Q) at (0,0);\n"
             "\\pic[angx=6mm] {angle=P--O--Q}; \\draw[thin] (0.2,0) -- (0.2,0.2) -- (0,0.2);")


@fig("2M-GEO-TRIG-SM30")
def _volantin():
    a = math.radians(40)
    L = 3.6
    x, y = L * math.cos(a), L * math.sin(a)
    return T(f"\\draw (-0.3,0) -- ({_f(x + 0.6)},0); \\fill (0,0) circle (1.5pt);\n"
             f"\\draw (0,0) -- ({_f(x)},{_f(y)});\n\\draw[dashed] ({_f(x)},{_f(y)}) -- ({_f(x)},0);\n"
             f"\\draw[fill=gray!25] ({_f(x)},{_f(y + 0.35)}) -- ({_f(x + 0.22)},{_f(y)}) -- ({_f(x)},{_f(y - 0.3)}) -- ({_f(x - 0.22)},{_f(y)}) -- cycle;\n"
             f"\\coordinate (O) at (0,0); \\coordinate (P) at (1,0); \\coordinate (Q) at ({_f(x)},{_f(y)});\n"
             "\\pic[angx=7mm] {angle=P--O--Q};\n"
             f"\\draw[thin] ({_f(x - 0.2)},0) -- ({_f(x - 0.2)},0.2) -- ({_f(x)},0.2);")


@fig("2M-GEO-TRIG-SM32")
def _rampa10():
    a = math.radians(10)
    L = 5.0
    x, y = L * math.cos(a), L * math.sin(a)
    return T(f"\\draw[fill=gray!15] (0,0) -- ({_f(x)},0) -- ({_f(x)},{_f(y)}) -- cycle;\n"
             f"\\coordinate (O) at (0,0); \\coordinate (P) at (1,0); \\coordinate (Q) at ({_f(x)},{_f(y)});\n"
             "\\pic[angx=12mm] {angle=P--O--Q};\n"
             f"\\draw[thin] ({_f(x - 0.2)},0) -- ({_f(x - 0.2)},0.2) -- ({_f(x)},0.2);")


@fig("2M-GEO-TRIG-SM39")
def _avion():
    a = math.radians(30)
    L = 4.0
    x, y = L * math.cos(a), L * math.sin(a)
    return T(f"\\draw (-0.3,0) -- ({_f(x + 0.5)},0);\n\\draw[{FL}, line width=1.2pt] (0,0) -- ({_f(x)},{_f(y)});\n"
             f"\\draw[dashed] ({_f(x)},{_f(y)}) -- ({_f(x)},0);\n"
             f"\\coordinate (O) at (0,0); \\coordinate (P) at (1,0); \\coordinate (Q) at ({_f(x)},{_f(y)});\n"
             "\\pic[angx=7mm] {angle=P--O--Q};\n"
             f"\\draw[thin] ({_f(x - 0.2)},0) -- ({_f(x - 0.2)},0.2) -- ({_f(x)},0.2);")


def _fuerza(ang, horizontal=True):
    a = math.radians(ang)
    L = 3.0
    x, y = L * math.cos(a), L * math.sin(a)
    return T(f"\\draw[thin] (-0.3,0) -- (3.4,0);\n\\draw[{FL}, line width=1.4pt] (0,0) -- ({_f(x)},{_f(y)}) node[above] {{$\\vec F$}};\n"
             f"\\draw[dashed] ({_f(x)},{_f(y)}) -- ({_f(x)},0);\n"
             f"\\coordinate (O) at (0,0); \\coordinate (P) at (1,0); \\coordinate (Q) at ({_f(x)},{_f(y)});\n"
             "\\pic[angx=6mm] {angle=P--O--Q}; \\fill (0,0) circle (1.5pt);")


fig("2M-GEO-TRIG-SM48")(lambda: _fuerza(60))
fig("2M-GEO-TRIG-SM09")(lambda: _fuerza(30).replace("\\vec F", "\\vec v"))
fig("2M-GEO-TRIG-SM51")(lambda: _fuerza(30).replace("node[above] {$\\vec F$}", "")
                        + "")


@fig("2M-GEO-TRIG-SM49")
def _dos_observadores():
    h = 3.0
    x1, x2 = h / math.tan(math.radians(30)), h / math.tan(math.radians(60))
    F = Fig(0.6)
    F.pt("T", 0, h)
    F.pt("Bt", 0, 0)
    F.pt("A", -x1, 0, "A", "below")
    F.pt("B", -x2, 0, "B", "below")
    F.draw(f"\\draw ({_f(-x1 - 0.4)},0) -- (0.6,0); \\draw[line width=2pt] (Bt) -- (T);")
    F.draw("\\draw[dashed] (A) -- (T); \\draw[dashed] (B) -- (T); \\fill (A) circle (1.6pt); \\fill (B) circle (1.6pt);")
    F.arco("A", "Bt", "T", "")
    F.arco("B", "Bt", "T", "")
    return F.tex()


FIGURAS["2M-GEO-TRIG-SM50"] = FIGURAS["2M-GEO-TRIG-SM49"].replace("{$A$}", "{}").replace("{$B$}", "{}")


# ================================================================== 2M-GEO-ESF
def esfera_cmd(r, x0=0.0, y0=0.0, radio=True, ecuador=True):
    s = [f"\\shade[ball color=azul!12, opacity=0.6] ({_f(x0)},{_f(y0)}) circle ({_f(r)});",
         f"\\draw ({_f(x0)},{_f(y0)}) circle ({_f(r)});"]
    if ecuador:
        s.append(f"\\draw ({_f(x0 - r)},{_f(y0)}) arc (180:360:{_f(r)} and {_f(r * 0.3)});")
        s.append(f"\\draw[oculta] ({_f(x0 + r)},{_f(y0)}) arc (0:180:{_f(r)} and {_f(r * 0.3)});")
    if radio:
        s.append(f"\\fill ({_f(x0)},{_f(y0)}) circle (1.2pt); \\draw[thin] ({_f(x0)},{_f(y0)}) -- ({_f(x0 + r)},{_f(y0)});")
    return "\n".join(s)


def semiesfera_cmd(r, x0=0.0, y0=0.0, abajo=False):
    """Semiesfera con la base plana en y0 (cúpula hacia arriba, o hacia abajo si abajo=True)."""
    a0, a1 = (180, 360) if abajo else (0, 180)
    return (f"\\shade[ball color=azul!12, opacity=0.6] ({_f(x0 + r)},{_f(y0)}) arc ({a0 if not abajo else 360}:{a1 if not abajo else 180}:{_f(r)}) -- cycle;\n"
            f"\\draw ({_f(x0 - r)},{_f(y0)}) arc ({180 if not abajo else 180}:{0 if not abajo else 360}:{_f(r)});\n"
            f"\\draw[fill=azul!5] ({_f(x0)},{_f(y0)}) ellipse ({_f(r)} and {_f(r * 0.3)});")


fig("2M-GEO-ESF-SM03")(lambda: T(semiesfera_cmd(1.4), 0.8))
fig("2M-GEO-ESF-SM23")(lambda: T(semiesfera_cmd(1.4), 0.8))
fig("2M-GEO-ESF-SM22")(lambda: T("\\draw (-2,0) -- (2,0);\n" + semiesfera_cmd(1.5).split("\n")[0] + "\n"
                                 + semiesfera_cmd(1.5).split("\n")[1] + "\n\\draw[oculta] (0,0) ellipse (1.5 and 0.45);", 0.8))
fig("2M-GEO-ESF-SM32")(lambda: T("\\draw[fill=azul!20] (0,0) ellipse (1.5 and 0.45);\n"
                                 "\\draw (-1.5,0) arc (180:360:1.5);", 0.8))


def inscrita(r=1.0):
    return geo3d.T(geo3d.cilindro_cmd(r, 2 * r, y0=-r, nom_r="", nom_h="") + "\n" + esfera_cmd(r, radio=False), 0.8)


fig("2M-GEO-ESF-SM05")(lambda: inscrita())
fig("2M-GEO-ESF-SM28")(lambda: inscrita())
fig("2M-GEO-ESF-SM30")(lambda: inscrita())


def seccion(R, d, k):
    """Esfera de radio R cortada por un plano horizontal a distancia d del centro (vista de frente)."""
    R, d = R * k, d * k
    s = math.sqrt(R * R - d * d)
    return T(f"\\draw ({_f(0)},0) circle ({_f(R)});\n"
             f"\\draw[fill=azul!15] (0,{_f(d)}) ellipse ({_f(s)} and {_f(s * 0.25)});\n"
             f"\\fill (0,0) circle (1.3pt); \\draw[dashed] (0,0) -- (0,{_f(d)}); \\draw[dashed] (0,0) -- ({_f(s)},{_f(d)});\n"
             f"\\draw[thin] (0,{_f(d)}) -- ({_f(s)},{_f(d)});\n"
             f"\\draw[thin] (0.15,{_f(d)}) -- (0.15,{_f(d - 0.15)}) -- (0,{_f(d - 0.15)});", 0.8)


fig("2M-GEO-ESF-SM12")(lambda: seccion(13, 5, 0.12))
fig("2M-GEO-ESF-SM13")(lambda: seccion(5, 3, 0.32))
fig("2M-GEO-ESF-SM15")(lambda: seccion(20, 16, 0.08))


def silo_semi(r, h, k):
    r, h = r * k, h * k
    return geo3d.T(geo3d.cilindro_cmd(r, h, nom_r="", nom_h="") + "\n"
                   + f"\\shade[ball color=azul!12, opacity=0.6] ({_f(r)},{_f(h)}) arc (0:180:{_f(r)}) -- cycle;\n"
                   + f"\\draw ({_f(-r)},{_f(h)}) arc (180:0:{_f(r)});", 0.8)


fig("2M-GEO-ESF-SM08")(lambda: silo_semi(3, 8, 0.25))
fig("2M-GEO-ESF-SM43")(lambda: silo_semi(2, 5, 0.35))


@fig("2M-GEO-ESF-SM45")
def _helado():
    k = 0.3
    r, h = 3 * k, 8 * k
    return T(f"\\fill[gray!20] ({_f(-r)},0) -- (0,{_f(-h)}) -- ({_f(r)},0) -- cycle;\n"
             f"\\draw ({_f(-r)},0) -- (0,{_f(-h)}) -- ({_f(r)},0);\n"
             f"\\shade[ball color=azul!12, opacity=0.7] ({_f(r)},0) arc (0:180:{_f(r)}) -- cycle;\n"
             f"\\draw ({_f(-r)},0) arc (180:0:{_f(r)});\n\\draw ({_f(-r)},0) arc (180:360:{_f(r)} and {_f(r * 0.3)});"
             f"\\draw[oculta] ({_f(r)},0) arc (0:180:{_f(r)} and {_f(r * 0.3)});", 0.8)


@fig("2M-GEO-ESF-SM34")
def _helado_cono():
    k = 0.25
    r, h = 3 * k, 10 * k
    return T(esfera_cmd(r, 0, 0.3, radio=False) + "\n"
             + f"\\begin{{scope}}[shift={{(2.2,0)}}]\\fill[gray!15] ({_f(-r)},{_f(h / 2)}) -- (0,{_f(-h / 2)}) -- ({_f(r)},{_f(h / 2)}) -- cycle;\n"
             f"\\draw ({_f(-r)},{_f(h / 2)}) -- (0,{_f(-h / 2)}) -- ({_f(r)},{_f(h / 2)});\n"
             f"\\draw[fill=white] (0,{_f(h / 2)}) ellipse ({_f(r)} and {_f(r * 0.3)});\\end{{scope}}", 0.8)


@fig("2M-GEO-ESF-SM46")
def _vaso_bolita():
    k = 0.2
    r, h = 6 * k, 12 * k
    return geo3d.T(geo3d.cilindro_cmd(r, h, nom_r="", nom_h="", relleno="white") + "\n"
                   + f"\\fill[azul!15, opacity=0.7] ({_f(-r)},0) rectangle ({_f(r)},{_f(h * 0.55)});\n"
                   + f"\\draw[thin] ({_f(-r)},{_f(h * 0.55)}) arc (180:360:{_f(r)} and {_f(r * 0.35)});\n"
                   + esfera_cmd(3 * k, 0, 3 * k + 0.05, radio=False, ecuador=False), 0.8)


def capsula(r, L, k):
    r, L = r * k, L * k
    return T(f"\\draw[fill=azul!12] ({_f(-L / 2)},{_f(-r)}) -- ({_f(L / 2)},{_f(-r)}) arc (-90:90:{_f(r)}) -- ({_f(-L / 2)},{_f(r)}) arc (90:270:{_f(r)}) -- cycle;\n"
             f"\\draw[oculta] ({_f(-L / 2)},0) ellipse ({_f(r * 0.3)} and {_f(r)}); \\draw[oculta] ({_f(L / 2)},0) ellipse ({_f(r * 0.3)} and {_f(r)});", 0.8)


fig("2M-GEO-ESF-SM48")(lambda: capsula(1, 4, 0.6))
fig("2M-GEO-ESF-SM49")(lambda: capsula(1, 4, 0.6))
fig("2M-GEO-ESF-SM04")(lambda: T(esfera_cmd(1.4), 0.8))
fig("2M-GEO-ESF-SM44")(lambda: T(esfera_cmd(0.9, radio=False) + "\n\\begin{scope}[shift={(2.6,-0.9)}]"
                                 + geo3d.cilindro_cmd(0.9, 1.2, nom_r="", nom_h="") + "\\end{scope}", 0.8))
