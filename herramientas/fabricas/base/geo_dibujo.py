"""Ayudas para dibujar en TikZ las figuras de geometría de evaluaciones_docente (estándar de docs/GEOMETRIA.md).

Las coordenadas se calculan con las medidas del enunciado (la figura respeta la proporción) y los rótulos se
ubican hacia afuera de la figura, a una distancia fija del trazo, para que ningún vértice ni ángulo se superponga.
Todas las funciones devuelven texto TikZ; tz() lo envuelve en un tikzpicture con el estilo geo.
"""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math
import re


def n(x):
    """Número corto para TikZ."""
    s = f"{x:.3f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def pt(p):
    return f"({n(p[0])},{n(p[1])})"


def polar(ang, r=1.0, c=(0.0, 0.0)):
    a = math.radians(ang)
    return (c[0] + r * math.cos(a), c[1] + r * math.sin(a))


def tz(cuerpo, scale=1.0, extra=""):
    if isinstance(cuerpo, (list, tuple)):
        cuerpo = "\n".join(cuerpo)
    if scale < 0.6:  # la marca de ángulo recto se achica con la escala: se dibuja con su tamaño corregido
        d = n(0.22 / scale)
        cuerpo = re.sub(r"\\recto\{(\w+)\}\{(\w+)\}\{(\w+)\};?",
                        lambda m: (f"\\path ($({m[2]})!{d}cm!({m[1]})$) coordinate (rr1) ($({m[2]})!{d}cm!({m[3]})$) "
                                   f"coordinate (rr2); \\draw[thin] (rr1) -- ($(rr1)+(rr2)-({m[2]})$) -- (rr2);"), cuerpo)
    op = f"geo, scale={n(scale)}" + (", " + extra if extra else "")
    return f"\\begin{{tikzpicture}}[{op}]\n{cuerpo}\n\\end{{tikzpicture}}"


def coord(**pts):
    return " ".join(f"\\coordinate ({k}) at {pt(v)};" for k, v in pts.items())


def rot(nombre, p, desde, d=0.3, texto=None):
    """Rótulo del punto p, alejado d unidades en la dirección desde -> p (hacia afuera)."""
    dx, dy = p[0] - desde[0], p[1] - desde[1]
    L = math.hypot(dx, dy) or 1.0
    q = (p[0] + d * dx / L, p[1] + d * dy / L)
    return f"\\node[inner sep=1pt] at {pt(q)} {{${texto if texto is not None else nombre}$}};"


def rot_dir(p, ang, d=0.3, texto=""):
    """Rótulo en una dirección dada (grados)."""
    q = polar(ang, d, p)
    return f"\\node[inner sep=1pt] at {pt(q)} {{{texto}}};"


def centro(*ps):
    return (sum(p[0] for p in ps) / len(ps), sum(p[1] for p in ps) / len(ps))


def vertices(pts, d=0.3, desde=None):
    """Rótulos de un polígono {nombre: punto}, hacia afuera desde su centro."""
    c = desde or centro(*pts.values())
    return " ".join(rot(k, p, c, d) for k, p in pts.items())


def poligono(nombres, estilo=""):
    return f"\\draw[{estilo}] " + " -- ".join(f"({x})" for x in nombres) + " -- cycle;"


def seg(a, b, estilo=""):
    return f"\\draw[{estilo}] ({a}) -- ({b});"


def angulo(A, B, C, pts, texto="", estilo="angx", radio=None):
    """Arco del ángulo ABC (el menor de 180°), con su rótulo dentro de la abertura."""
    a = math.atan2(pts[A][1] - pts[B][1], pts[A][0] - pts[B][0])
    c = math.atan2(pts[C][1] - pts[B][1], pts[C][0] - pts[B][0])
    if (c - a) % (2 * math.pi) > math.pi:  # TikZ recorre de A a C en sentido antihorario
        A, C = C, A
    op = estilo + (f"={radio}" if radio else "")
    et = f', "${texto}$"' if texto else ""
    return f"\\pic[{op}{et}] {{angle = {A}--{B}--{C}}};"


def recto(A, B, C):
    return f"\\recto{{{A}}}{{{B}}}{{{C}}};"


def punto(p):
    return f"\\fill {pt(p)} circle (1.3pt);"


# ------------------------------------------------------------------ cuerpos en perspectiva caballera
KX, KY = 0.5, 0.35  # desplazamiento de la profundidad


def bloque(x0, y0, l, p, h, ocultas=True, relleno=None):
    """Paralelepípedo: cara frontal l x h, profundidad p."""
    dx, dy = KX * p, KY * p
    A, B, C, D = (x0, y0), (x0 + l, y0), (x0 + l, y0 + h), (x0, y0 + h)
    E, F, G = (x0 + l + dx, y0 + dy), (x0 + l + dx, y0 + h + dy), (x0 + dx, y0 + h + dy)
    H = (x0 + dx, y0 + dy)
    out = []
    if relleno:
        out.append(f"\\fill[{relleno}] {pt(A)} -- {pt(B)} -- {pt(E)} -- {pt(F)} -- {pt(G)} -- {pt(D)} -- cycle;")
    if ocultas:
        out.append(f"\\draw[oculta] {pt(A)} -- {pt(H)} -- {pt(E)} {pt(H)} -- {pt(G)};")
    out.append(f"\\draw {pt(A)} -- {pt(B)} -- {pt(C)} -- {pt(D)} -- cycle;")
    out.append(f"\\draw {pt(B)} -- {pt(E)} -- {pt(F)} -- {pt(G)} -- {pt(D)} {pt(C)} -- {pt(F)};")
    return "\n".join(out)


def cubo_macizo(x0, y0, a=1.0):
    """Cubo sin aristas ocultas, para apilar (se dibuja de atrás hacia adelante)."""
    dx, dy = KX * a, KY * a
    A, B, C, D = (x0, y0), (x0 + a, y0), (x0 + a, y0 + a), (x0, y0 + a)
    E, F, G = (x0 + a + dx, y0 + dy), (x0 + a + dx, y0 + a + dy), (x0 + dx, y0 + a + dy)
    return (f"\\filldraw[fill=white] {pt(A)} -- {pt(B)} -- {pt(C)} -- {pt(D)} -- cycle;\n"
            f"\\filldraw[fill=azul!10] {pt(D)} -- {pt(C)} -- {pt(F)} -- {pt(G)} -- cycle;\n"
            f"\\filldraw[fill=azul!22] {pt(B)} -- {pt(E)} -- {pt(F)} -- {pt(C)} -- cycle;")


def cilindro(cx, y0, r, h, k=0.3):
    """Cilindro recto: base inferior en y0, elipses de semiejes r y k*r."""
    e = k * r
    return "\n".join([
        f"\\draw ({n(cx)},{n(y0 + h)}) ellipse ({n(r)} and {n(e)});",
        f"\\draw ({n(cx - r)},{n(y0)}) -- ({n(cx - r)},{n(y0 + h)}) ({n(cx + r)},{n(y0)}) -- ({n(cx + r)},{n(y0 + h)});",
        f"\\draw ({n(cx - r)},{n(y0)}) arc (180:360:{n(r)} and {n(e)});",
        f"\\draw[oculta] ({n(cx + r)},{n(y0)}) arc (0:180:{n(r)} and {n(e)});"])


def cono(cx, y0, r, h, k=0.3, base_oculta=True):
    e = k * r
    out = [f"\\draw ({n(cx - r)},{n(y0)}) -- ({n(cx)},{n(y0 + h)}) -- ({n(cx + r)},{n(y0)});",
           f"\\draw ({n(cx - r)},{n(y0)}) arc (180:360:{n(r)} and {n(e)});"]
    out.append(f"\\draw[{'oculta' if base_oculta else ''}] ({n(cx + r)},{n(y0)}) arc (0:180:{n(r)} and {n(e)});")
    return "\n".join(out)


# ------------------------------------------------------------------ cuadrícula con celdas (isometrías)
def cuadricula(celdas, lim=5, estilo="fig", otras=(), estilo2="img", ejes=True, numeros=False):
    """Plano de -lim a lim con celdas unitarias pintadas (esquina inferior izquierda de cada celda)."""
    out = [f"\\draw[gray!30, very thin] (-{lim},-{lim}) grid ({lim},{lim});"]
    for (x, y) in celdas:
        out.append(f"\\filldraw[{estilo}] ({x},{y}) rectangle ++(1,1);")
    for (x, y) in otras:
        out.append(f"\\filldraw[{estilo2}] ({x},{y}) rectangle ++(1,1);")
    if ejes:
        out.append(f"\\draw[-{{Latex[length=1.6mm]}}, thick] (-{lim + 0.3},0) -- ({lim + 0.5},0);")
        out.append(f"\\draw[-{{Latex[length=1.6mm]}}, thick] (0,-{lim + 0.3}) -- (0,{lim + 0.5});")
    if numeros:
        for i in range(-lim, lim + 1):
            if i:
                out.append(f"\\node[below, font=\\tiny, inner sep=1pt] at ({i},0) {{${i}$}};")
                out.append(f"\\node[left, font=\\tiny, inner sep=1pt] at (0,{i}) {{${i}$}};")
    return "\n".join(out)


def paneles_cuadricula(original, opciones, lim=5, s_orig=0.2, s_op=0.16, titulos=("I", "II", "III", "IV")):
    """La figura original arriba y cuatro opciones (I a IV) en dos filas, todas con la misma cuadrícula."""
    W = 2 * lim * s_op
    out = [f"\\begin{{scope}}[scale={n(s_orig)}, shift={{({n((2 * W + 1.0) / 2 / s_orig)},0)}}]",
           cuadricula(original, lim), "\\end{scope}"]
    y0 = -(lim * s_orig + 0.75 + lim * s_op)
    for i, c in enumerate(opciones):
        cx = (i % 2) * (W + 1.0) + W / 2
        cy = y0 - (i // 2) * (W + 0.75)
        out.append(f"\\node[font=\\bfseries\\small, anchor=south] at ({n(cx - W / 2 - 0.1)},{n(cy + W / 2 + 0.02)}) {{{titulos[i]}}};")
        out.append(f"\\begin{{scope}}[shift={{({n(cx)},{n(cy)})}}, scale={n(s_op)}]")
        out.append(cuadricula(c, lim))
        out.append("\\end{scope}")
    return tz(out)
