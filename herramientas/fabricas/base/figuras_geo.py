"""figuras_geo.py · Dibujos TikZ para «Construcción de figuras» (graficas_geometria.py).

F: figura por coordenadas. Los rótulos de vértices van hacia afuera de la figura, los de lados al lado del
segmento (lejos del centro) y los ángulos se marcan siempre por dentro (el orden de los lados se corrige solo).
Cuerpos: prisma, cubo, cilindro, pirámide, cono y esfera en perspectiva caballera, con aristas ocultas punteadas.
Plano cartesiano: plano(xr, yr, ...) usa graficos_teoria.graf."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import graficos_teoria as G  # noqa: E402

TRAZO = "uc,line width=1.1pt"


def _n(v):
    return f"{v:.3f}".rstrip("0").rstrip(".")


class F:
    def __init__(self, esc=0.8):
        self.esc = esc
        self.p = {}
        self.c = []
        self.rot = []  # (nombre, texto, dirección forzada)

    def pt(self, n, x, y, rot=None, dir=None):
        self.p[n] = (x, y)
        self.c.append(rf"\coordinate ({n}) at ({_n(x)},{_n(y)});")
        if rot is not False:
            self.rot.append((n, f"${rot or n}$", dir))
        return self

    def pts(self, **kw):
        for n, (x, y) in kw.items():
            self.pt(n, x, y)
        return self

    def _centro(self):
        xs = [v[0] for v in self.p.values()]
        ys = [v[1] for v in self.p.values()]
        return sum(xs) / len(xs), sum(ys) / len(ys)

    def poly(self, ns, fill="uc!8", st=TRAZO):
        self.c.append(rf"\draw[{st}" + (f",fill={fill}" if fill else "") + "] " + "--".join(f"({n})" for n in ns) + "--cycle;")
        return self

    def seg(self, a, b, lab=None, st=TRAZO, lado=1):
        self.c.append(rf"\draw[{st}] ({a})--({b});")
        if lab:
            (x1, y1), (x2, y2) = self.p[a], self.p[b]
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2
            dx, dy = x2 - x1, y2 - y1
            L = math.hypot(dx, dy) or 1
            nx, ny = -dy / L, dx / L
            cx, cy = self._centro()
            if (mx - cx) * nx + (my - cy) * ny < 0:
                nx, ny = -nx, -ny
            k = 0.32 / self.esc * lado
            self.c.append(rf"\node[font=\small] at ({_n(mx + k * nx)},{_n(my + k * ny)}) {{{lab}}};")
        return self

    def ang(self, a, v, b, lab=None, r=0.55, recto=False, st="naranjo,thick"):
        (ax, ay), (vx, vy), (bx, by) = self.p[a], self.p[v], self.p[b]
        if (ax - vx) * (by - vy) - (ay - vy) * (bx - vx) < 0:
            a, b = b, a
        rr = r / self.esc
        if recto:
            self.c.append(rf"\pic[draw={st.split(',')[0]},angle radius={_n(0.28 / self.esc)}cm] {{right angle={a}--{v}--{b}}};")
        else:
            q = f',"{{{lab}}}",angle eccentricity={_n(1 + 0.3 / r)}' if lab else ""
            self.c.append(rf"\pic[draw,{st},angle radius={_n(rr)}cm{q}] {{angle={a}--{v}--{b}}};")
        return self

    def circ(self, c, r, st=TRAZO, fill=None):
        self.c.append(rf"\draw[{st}" + (f",fill={fill}" if fill else "") + rf"] ({c}) circle ({_n(r)});")
        return self

    def dot(self, *ns):
        for n in ns:
            self.c.append(rf"\fill[tinta] ({n}) circle ({_n(0.06 / self.esc)});")
        return self

    def raw(self, t):
        self.c.append(t)
        return self

    def tex(self):
        cx, cy = self._centro()
        out = []
        for n, t, d in self.rot:
            x, y = self.p[n]
            if d:
                out.append(rf"\node[{d},inner sep=2pt] at ({n}) {{{t}}};")
                continue
            dx, dy = x - cx, y - cy
            L = math.hypot(dx, dy) or 1
            k = 0.3 / self.esc
            out.append(rf"\node at ({_n(x + k * dx / L)},{_n(y + k * dy / L)}) {{{t}}};")
        return (rf"\begin{{tikzpicture}}[scale={self.esc},font=\small,line join=round,line cap=round]"
                + "".join(self.c + out) + r"\end{tikzpicture}")


def fig(*cmds, esc=0.8):
    return rf"\begin{{tikzpicture}}[scale={esc},font=\small,line join=round,line cap=round]" + "".join(cmds) + r"\end{tikzpicture}"


# ------------------------------------------------------------------ figuras planas frecuentes
def triangulo(A, B, C, nombres="ABC", lados=(None, None, None), angs=(None, None, None), recto=None, esc=0.8,
              fill="uc!8"):
    """lados: (a=BC, b=CA, c=AB); angs: (en A, en B, en C); recto: vértice con ángulo recto."""
    a, b, c = nombres
    f = F(esc).pt(a, *A).pt(b, *B).pt(c, *C).poly([a, b, c], fill=fill)
    for (p, q), l in zip(((b, c), (c, a), (a, b)), lados):
        if l:
            f.seg(p, q, l)
    for (p, v, q), l in zip(((b, a, c), (a, b, c), (a, c, b)), angs):
        if l:
            f.ang(p, v, q, l)
    if recto:
        o = [n for n in nombres if n != recto]
        f.ang(o[0], recto, o[1], recto=True)
    return f


def poligono(coords, nombres=None, lados=None, esc=0.8, fill="uc!8"):
    nombres = nombres or "ABCDEFGH"[:len(coords)]
    f = F(esc)
    for n, p in zip(nombres, coords):
        f.pt(n, *p)
    f.poly(list(nombres), fill=fill)
    for i, l in enumerate(lados or []):
        if l:
            f.seg(nombres[i], nombres[(i + 1) % len(nombres)], l)
    return f


def regular(n, r=1.6, esc=0.8, nombres=None, rot=90, fill="uc!8"):
    pts = [(r * math.cos(math.radians(rot + 360 * k / n)), r * math.sin(math.radians(rot + 360 * k / n))) for k in range(n)]
    return poligono(pts, nombres or "ABCDEFGH"[:n], esc=esc, fill=fill)


# ------------------------------------------------------------------ cuerpos
D = (0.55, 0.35)  # fuga de la perspectiva caballera (por unidad de profundidad)


def prisma_rect(a, b, c, et=("", "", ""), esc=0.6):
    """Paralelepípedo de largo a, alto b, profundidad c. et: rótulos (largo, alto, profundidad)."""
    dx, dy = D[0] * c, D[1] * c
    v = {"A": (0, 0), "B": (a, 0), "C": (a, b), "Dd": (0, b), "E": (dx, dy), "Ff": (a + dx, dy), "G": (a + dx, b + dy),
         "H": (dx, b + dy)}
    t = [rf"\coordinate ({k}) at ({_n(x)},{_n(y)});" for k, (x, y) in v.items()]
    t.append(rf"\draw[{TRAZO},fill=uc!8] (A)--(B)--(C)--(Dd)--cycle;")
    t.append(rf"\draw[{TRAZO},fill=uc!14] (B)--(Ff)--(G)--(C)--cycle;")
    t.append(rf"\draw[{TRAZO},fill=uc!4] (Dd)--(C)--(G)--(H)--cycle;")
    t.append(r"\draw[uc,dashed] (A)--(E)--(Ff) (E)--(H);")
    if et[0]:
        t.append(rf"\node[below] at ($(A)!0.5!(B)$) {{{et[0]}}};")
    if et[1]:
        t.append(rf"\node[left] at ($(A)!0.5!(Dd)$) {{{et[1]}}};")
    if et[2]:
        t.append(rf"\node[below right] at ($(B)!0.5!(Ff)$) {{{et[2]}}};")
    return fig(*t, esc=esc)


def prisma_tri(base, alto, prof, et=("", "", ""), esc=0.6):
    dx, dy = D[0] * prof, D[1] * prof
    t = [rf"\coordinate (A) at (0,0);\coordinate (B) at ({base},0);\coordinate (C) at ({base / 2},{alto});",
         rf"\coordinate (A2) at ({_n(dx)},{_n(dy)});\coordinate (B2) at ({_n(base + dx)},{_n(dy)});"
         rf"\coordinate (C2) at ({_n(base / 2 + dx)},{_n(alto + dy)});",
         rf"\draw[{TRAZO},fill=uc!8] (A)--(B)--(C)--cycle;",
         rf"\draw[{TRAZO},fill=uc!14] (B)--(B2)--(C2)--(C)--cycle;",
         r"\draw[uc,dashed] (A)--(A2)--(B2) (A2)--(C2);"]
    if et[0]:
        t.append(rf"\node[below] at ($(A)!0.5!(B)$) {{{et[0]}}};")
    if et[1]:
        t.append(rf"\draw[gris,dashed] (C)--({base / 2},0) node[midway,left] {{{et[1]}}};")
    if et[2]:
        t.append(rf"\node[below right] at ($(B)!0.5!(B2)$) {{{et[2]}}};")
    return fig(*t, esc=esc)


def cilindro(r, h, et=("", ""), esc=0.6):
    e = 0.35 * r
    t = [rf"\draw[{TRAZO},fill=uc!8] (-{r},0)--(-{r},{h}) arc (180:360:{r} and {_n(e)})--({r},0) arc (0:-180:{r} and {_n(e)});",
         rf"\draw[{TRAZO},fill=uc!4] (0,{h}) ellipse ({r} and {_n(e)});",
         rf"\draw[uc,dashed] ({r},0) arc (0:180:{r} and {_n(e)});"]
    if et[0]:
        t.append(rf"\draw[naranjo,thick] (0,0)--({r},0) node[midway,below] {{{et[0]}}};\fill (0,0) circle (1.5pt);")
    if et[1]:
        t.append(rf"\node[right] at ({r},{h / 2}) {{{et[1]}}};")
    return fig(*t, esc=esc)


def cono(r, h, et=("", "", ""), esc=0.6):
    e = 0.35 * r
    t = [rf"\draw[{TRAZO},fill=uc!8] (-{r},0)--(0,{h})--({r},0) arc (0:-180:{r} and {_n(e)});",
         rf"\draw[uc,dashed] ({r},0) arc (0:180:{r} and {_n(e)});"]
    if et[0]:
        t.append(rf"\draw[naranjo,thick] (0,0)--({r},0) node[midway,below] {{{et[0]}}};\fill (0,0) circle (1.5pt);")
    if et[1]:
        t.append(rf"\draw[gris,dashed] (0,0)--(0,{h}) node[midway,left] {{{et[1]}}};")
    if et[2]:
        t.append(rf"\node[right] at ({r / 2 + 0.1},{h / 2}) {{{et[2]}}};")
    return fig(*t, esc=esc)


def piramide(a, h, et=("", "", ""), esc=0.6):
    dx, dy = D[0] * a, D[1] * a
    t = [rf"\coordinate (A) at (0,0);\coordinate (B) at ({a},0);\coordinate (C) at ({_n(a + dx)},{_n(dy)});"
         rf"\coordinate (Dd) at ({_n(dx)},{_n(dy)});\coordinate (V) at ({_n(a / 2 + dx / 2)},{h});"
         rf"\coordinate (O) at ({_n(a / 2 + dx / 2)},{_n(dy / 2)});",
         rf"\draw[{TRAZO},fill=uc!8] (A)--(B)--(V)--cycle;",
         rf"\draw[{TRAZO},fill=uc!14] (B)--(C)--(V)--cycle;",
         r"\draw[uc,dashed] (A)--(Dd)--(C) (Dd)--(V);"]
    if et[0]:
        t.append(rf"\node[below] at ($(A)!0.5!(B)$) {{{et[0]}}};")
    if et[1]:
        t.append(rf"\draw[gris,dashed] (V)--(O) node[pos=0.55,left] {{{et[1]}}};\fill (O) circle (1.5pt);")
    if et[2]:
        t.append(rf"\draw[naranjo,thick] (V)--($(A)!0.5!(B)$) node[pos=0.55,right] {{{et[2]}}};")
    return fig(*t, esc=esc)


def esfera(r, et="", esc=0.6):
    t = [rf"\draw[{TRAZO},fill=uc!8] (0,0) circle ({r});",
         rf"\draw[uc] (-{r},0) arc (180:360:{r} and {_n(0.3 * r)});",
         rf"\draw[uc,dashed] ({r},0) arc (0:180:{r} and {_n(0.3 * r)});",
         r"\fill (0,0) circle (1.5pt);"]
    if et:
        t.append(rf"\draw[naranjo,thick] (0,0)--({_n(r * 0.7)},{_n(r * 0.7)}) node[midway,above left] {{{et}}};")
    return fig(*t, esc=esc)


# ------------------------------------------------------------------ plano cartesiano
def plano(xr, yr, pts=(), extra="", u=None):
    u = u or min(0.6, 5.2 / (xr[1] - xr[0]), 5.2 / (yr[1] - yr[0]))
    """pts: [(x, y, rótulo, posición)]."""
    return G.graf([], xr, yr, list(pts), u=u, extra=extra)


def vec(x0, y0, x1, y1, lab="", col="uc", pos="midway,above"):
    return (rf"\draw[{col},line width=1.2pt,-{{Latex[length=2.2mm]}}] ({x0},{y0})--({x1},{y1})"
            + (rf" node[{pos},font=\small] {{{lab}}}" if lab else "") + ";")


def polic(coords, col="uc", fill="uc!10", st=""):
    return (rf"\draw[{col},line width=1.1pt,fill={fill}{st}] " + "--".join(f"({x},{y})" for x, y in coords) + "--cycle;")
