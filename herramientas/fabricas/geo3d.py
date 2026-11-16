"""geo3d.py · Cuerpos geométricos en perspectiva caballera para las fábricas de Geometría.

Proyección P(x, y, z) = (x + KX·z, y + KY·z): x a la derecha, y hacia arriba, z hacia el fondo. Una cara es visible si su
normal apunta hacia el observador; las aristas que solo tocan caras ocultas van punteadas. Las figuras llevan solo
nombres (a, b, c, h, r); las medidas van en el enunciado (docs/GEOMETRIA.md)."""
import math

from geo import _f

KX, KY = 0.42, 0.32
RAYO = (-KX, -KY, 1.0)  # dirección de la mirada


def pr(p):
    x, y, z = p
    return (x + KX * z, y + KY * z)


def c(p):
    x, y = pr(p)
    return f"({_f(x)},{_f(y)})"


def visible(n):
    return n[0] * RAYO[0] + n[1] * RAYO[1] + n[2] * RAYO[2] < -1e-9


def T(cuerpo, scale=0.7):
    return f"\\begin{{tikzpicture}}[geo, scale={_f(scale)}]\n{cuerpo}\n\\end{{tikzpicture}}"


def prisma_cmd(base, h, rotulos=None, relleno="azul!12", y0=0.0):
    """Prisma recto de base convexa (puntos (x, z) en sentido antihorario visto desde arriba) y altura h.
    rotulos: {('b', i): nombre} arista basal i (de i a i+1), ('h', i): arista vertical i."""
    rotulos = rotulos or {}
    n = len(base)
    B = [(x, y0, z) for x, z in base]
    A = [(x, y0 + h, z) for x, z in base]
    # normales exteriores de las caras laterales (base antihoraria vista desde arriba: (x,z) con z hacia el fondo)
    cx = sum(p[0] for p in base) / n
    cz = sum(p[1] for p in base) / n
    vis = []
    for i in range(n):
        (x1, z1), (x2, z2) = base[i], base[(i + 1) % n]
        nx, nz = (z2 - z1), -(x2 - x1)
        mx, mz = (x1 + x2) / 2 - cx, (z1 + z2) / 2 - cz
        if nx * mx + nz * mz < 0:
            nx, nz = -nx, -nz
        vis.append(visible((nx, 0, nz)))
    s = []
    # caras visibles rellenas
    for i in range(n):
        if vis[i]:
            j = (i + 1) % n
            s.append(f"\\fill[{relleno}] {c(B[i])} -- {c(B[j])} -- {c(A[j])} -- {c(A[i])} -- cycle;")
    s.append(f"\\fill[azul!5] " + " -- ".join(c(p) for p in A) + " -- cycle;")
    for i in range(n):
        j = (i + 1) % n
        s.append(f"\\draw{'' if vis[i] else '[oculta]'} {c(B[i])} -- {c(B[j])};")
        s.append(f"\\draw {c(A[i])} -- {c(A[j])};")
        v = vis[i] or vis[i - 1]
        s.append(f"\\draw{'' if v else '[oculta]'} {c(B[i])} -- {c(A[i])};")
    for (t, i), nom in rotulos.items():
        j = (i + 1) % n
        if t == "b":
            p, q = pr(B[i]), pr(B[j])
            mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
            ox, oy = mx - pr((cx, y0, cz))[0], my - pr((cx, y0, cz))[1]
            k = math.hypot(ox, oy) or 1
            s.append(f"\\node[font=\\small] at ({_f(mx + 0.32 * ox / k)},{_f(my + 0.32 * oy / k)}) {{${nom}$}};")
        else:
            p, q = pr(B[i]), pr(A[i])
            lado = "left" if p[0] < pr((cx, y0, cz))[0] else "right"
            s.append(f"\\node[font=\\small, {lado}] at ({_f((p[0] + q[0]) / 2)},{_f((p[1] + q[1]) / 2)}) {{${nom}$}};")
    return "\n".join(s)


def caja(a="a", b="b", c_="c", L=3.0, H=1.6, P=1.8, scale=0.7):
    """Paralelepípedo de largo L, alto H y fondo P con nombres en tres aristas."""
    base = [(0, 0), (L, 0), (L, P), (0, P)]
    rot = {}
    if a:
        rot[("b", 0)] = a
    if b:
        rot[("b", 1)] = b
    if c_:
        rot[("h", 0)] = c_
    return T(prisma_cmd(base, H, rot), scale)


def cubo(a="a", L=2.0, scale=0.7):
    return caja(a, "", "", L, L, L, scale)


def prisma_regular(n, nom_lado="a", nom_h="h", R=1.2, H=2.4, giro=None, scale=0.7):
    giro = -90 + 180 / n if giro is None else giro
    base = [(R * math.cos(math.radians(giro + 360 * k / n)), R * math.sin(math.radians(giro + 360 * k / n)) * 1.0) for k in range(n)]
    return T(prisma_cmd(base, H, {("b", 0): nom_lado, ("h", 1): nom_h}), scale)


def prisma_base(base, H, rot, scale=0.7):
    return T(prisma_cmd(base, H, rot), scale)


def cilindro_cmd(r=1.0, h=2.2, x0=0.0, y0=0.0, nom_r="r", nom_h="h", relleno="azul!12"):
    """Cilindro recto con bases elípticas (la mitad trasera de la base inferior, punteada)."""
    ry = r * 0.35
    s = [f"\\fill[{relleno}] ({_f(x0 - r)},{_f(y0)}) -- ({_f(x0 - r)},{_f(y0 + h)}) arc (180:360:{_f(r)} and {_f(ry)}) -- ({_f(x0 + r)},{_f(y0)}) arc (0:-180:{_f(r)} and {_f(ry)}) -- cycle;",
         f"\\filldraw[fill=azul!5] ({_f(x0)},{_f(y0 + h)}) ellipse ({_f(r)} and {_f(ry)});",
         f"\\draw ({_f(x0 - r)},{_f(y0)}) -- ({_f(x0 - r)},{_f(y0 + h)}) ({_f(x0 + r)},{_f(y0)}) -- ({_f(x0 + r)},{_f(y0 + h)});",
         f"\\draw ({_f(x0 - r)},{_f(y0)}) arc (180:360:{_f(r)} and {_f(ry)}); \\draw[oculta] ({_f(x0 + r)},{_f(y0)}) arc (0:180:{_f(r)} and {_f(ry)});",
         f"\\fill ({_f(x0)},{_f(y0 + h)}) circle (1.1pt);"]
    if nom_r:
        s.append(f"\\draw[thin] ({_f(x0)},{_f(y0 + h)}) -- node[above, font=\\small, inner sep=1.5pt] {{${nom_r}$}} ({_f(x0 + r)},{_f(y0 + h)});")
    if nom_h:
        s.append(f"\\node[font=\\small, right] at ({_f(x0 + r)},{_f(y0 + h / 2)}) {{${nom_h}$}};")
    return "\n".join(s)


def cilindro(nom_r="r", nom_h="h", r=1.0, h=2.2, scale=0.7):
    return T(cilindro_cmd(r, h, nom_r=nom_r, nom_h=nom_h), scale)


def red(celdas, lado=0.6, scale=0.8):
    """Red plana formada por cuadrados (celdas (col, fila))."""
    s = []
    for x, y in celdas:
        s.append(f"\\draw[fig] ({_f(x * lado)},{_f(y * lado)}) rectangle ++({_f(lado)},{_f(lado)});")
    return T("\n".join(s), scale)


def red_cilindro(scale=0.6):
    return T("\\draw[fig] (0,0) rectangle (4.4,1.8); \\draw[fig] (2.2,2.5) circle (0.7); \\draw[fig] (2.2,-0.7) circle (0.7);\n"
             "\\node[font=\\small, below] at (1.1,1.8) {$2\\pi r$}; \\node[font=\\small, right] at (4.4,0.9) {$h$};\n"
             "\\draw[thin] (2.2,2.5) -- node[above, font=\\small, inner sep=1pt] {$r$} (2.9,2.5);", scale)


def red_prisma_tri(scale=0.55):
    """Red de un prisma triangular: rectángulo lateral de tres caras y dos triángulos."""
    return T("\\draw[fig] (0,0) rectangle (6,2); \\draw (2,0) -- (2,2) (4,0) -- (4,2);\n"
             "\\draw[fig] (2,2) -- (4,2) -- (3,3.6) -- cycle; \\draw[fig] (2,0) -- (4,0) -- (3,-1.6) -- cycle;\n"
             "\\node[font=\\small, right] at (6,1) {$h$};", scale)


def _cruz(u, v):
    return (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])


def piramide_cmd(base, H, rotulos=None, altura=None, apotema=None, relleno="azul!12"):
    """Pirámide recta de base convexa (puntos (x, z)) y cúspide sobre el centroide a altura H.
    rotulos: {('b', i): nombre} arista basal i; ('l', i): arista lateral i. altura: nombre de h (punteada, con ángulo recto).
    apotema: nombre de la apotema de la cara 0 (punteada)."""
    rotulos = rotulos or {}
    n = len(base)
    cx = sum(p[0] for p in base) / n
    cz = sum(p[1] for p in base) / n
    B = [(x, 0.0, z) for x, z in base]
    V = (cx, H, cz)
    vis = []
    for i in range(n):
        p, q = B[i], B[(i + 1) % n]
        nrm = _cruz(tuple(q[k] - p[k] for k in range(3)), tuple(V[k] - p[k] for k in range(3)))
        mx, mz = (p[0] + q[0]) / 2 - cx, (p[2] + q[2]) / 2 - cz
        if nrm[0] * mx + nrm[2] * mz < 0:
            nrm = tuple(-t for t in nrm)
        vis.append(visible(nrm))
    s = []
    for i in range(n):
        if vis[i]:
            s.append(f"\\fill[{relleno}] {c(B[i])} -- {c(B[(i + 1) % n])} -- {c(V)} -- cycle;")
    for i in range(n):
        j = (i + 1) % n
        s.append(f"\\draw{'' if vis[i] else '[oculta]'} {c(B[i])} -- {c(B[j])};")
        s.append(f"\\draw{'' if (vis[i] or vis[i - 1]) else '[oculta]'} {c(B[i])} -- {c(V)};")
    O = (cx, 0.0, cz)
    if altura:
        s.append(f"\\draw[aux] {c(V)} -- {c(O)}; \\fill {c(O)} circle (1pt);")
        x, y = pr(((cx * 2 + V[0]) / 3, H / 3, cz))
        s.append(f"\\node[font=\\small, left, naranjo] at ({_f(x)},{_f(y)}) {{${altura}$}};")
    if apotema:
        p, q = B[0], B[1]
        M = ((p[0] + q[0]) / 2, 0.0, (p[2] + q[2]) / 2)
        s.append(f"\\draw[aux] {c(V)} -- {c(M)};")
        x, y = pr(((M[0] * 2 + V[0]) / 3, H / 3, (M[2] * 2 + V[2]) / 3))
        s.append(f"\\node[font=\\small, right, naranjo] at ({_f(x)},{_f(y)}) {{${apotema}$}};")
        if altura:
            s.append(f"\\draw[aux] {c(O)} -- {c(M)};")
    po = pr(O)
    for (t, i), nom in rotulos.items():
        j = (i + 1) % n
        if t == "b":
            p, q = pr(B[i]), pr(B[j])
        else:
            p, q = pr(B[i]), pr(V)
        mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
        ox, oy = mx - po[0], (my - po[1]) if t == "b" else 0
        k = math.hypot(ox, oy) or 1
        s.append(f"\\node[font=\\small] at ({_f(mx + 0.32 * ox / k)},{_f(my + 0.32 * oy / k)}) {{${nom}$}};")
    return "\n".join(s)


def piramide(n=4, nom_b="a", altura="h", apotema=None, lateral=None, R=1.5, H=2.8, scale=0.7):
    giro = -90 + 180 / n
    base = [(R * math.cos(math.radians(giro + 360 * k / n)), R * math.sin(math.radians(giro + 360 * k / n))) for k in range(n)]
    rot = {("b", 0): nom_b} if nom_b else {}
    if lateral:
        rot[("l", 1)] = lateral
    return T(piramide_cmd(base, H, rot, altura, apotema), scale)


def cono_cmd(r=1.2, h=2.6, x0=0.0, y0=0.0, nom_r="r", nom_h="h", nom_g="g", relleno="azul!12"):
    ry = r * 0.35
    s = [f"\\fill[{relleno}] ({_f(x0 - r)},{_f(y0)}) -- ({_f(x0)},{_f(y0 + h)}) -- ({_f(x0 + r)},{_f(y0)}) arc (0:-180:{_f(r)} and {_f(ry)}) -- cycle;",
         f"\\draw ({_f(x0 - r)},{_f(y0)}) -- ({_f(x0)},{_f(y0 + h)}) -- ({_f(x0 + r)},{_f(y0)});",
         f"\\draw ({_f(x0 - r)},{_f(y0)}) arc (180:360:{_f(r)} and {_f(ry)}); \\draw[oculta] ({_f(x0 + r)},{_f(y0)}) arc (0:180:{_f(r)} and {_f(ry)});",
         f"\\fill ({_f(x0)},{_f(y0)}) circle (1.1pt);"]
    if nom_h:
        s.append(f"\\draw[aux] ({_f(x0)},{_f(y0)}) -- node[left, font=\\small] {{${nom_h}$}} ({_f(x0)},{_f(y0 + h)});")
        s.append(f"\\draw[thin] ({_f(x0 + 0.18)},{_f(y0)}) -- ({_f(x0 + 0.18)},{_f(y0 + 0.18)}) -- ({_f(x0)},{_f(y0 + 0.18)});")
    if nom_r:
        s.append(f"\\draw[thin] ({_f(x0)},{_f(y0)}) -- node[below, font=\\small, inner sep=1.5pt] {{${nom_r}$}} ({_f(x0 + r)},{_f(y0)});")
    if nom_g:
        s.append(f"\\node[font=\\small, right] at ({_f(x0 + r / 2)},{_f(y0 + h / 2)}) {{${nom_g}$}};")
    return "\n".join(s)


def cono(nom_r="r", nom_h="h", nom_g="g", r=1.2, h=2.6, scale=0.7):
    return T(cono_cmd(r, h, nom_r=nom_r, nom_h=nom_h, nom_g=nom_g), scale)


def red_cono(ang=216, scale=0.55):
    """Red del cono: sector de radio g y ángulo ang, con el círculo de la base tangente al arco."""
    g = 2.6
    r = g * ang / 360
    a0 = 270 - ang / 2
    a1 = a0 + ang
    return T(f"\\filldraw[fig] (0,0) -- ({_f(a0)}:{_f(g)}) arc ({_f(a0)}:{_f(a1)}:{_f(g)}) -- cycle;\n"
             f"\\filldraw[fig] (0,{_f(-g - r)}) circle ({_f(r)});\n"
             f"\\path (0,0) -- node[above left, font=\\small] {{$g$}} ({_f(a0)}:{_f(g)});\n"
             f"\\draw[thin] (0,{_f(-g - r)}) -- node[above, font=\\small, inner sep=1pt] {{$r$}} ({_f(r)},{_f(-g - r)});", scale)
