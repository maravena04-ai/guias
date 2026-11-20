"""Gráficos TikZ para teoría ampliada. Los rótulos nunca se montan sobre las curvas: las marcas de los ejes que
chocan con una curva se omiten, los rótulos de puntos buscan la posición libre y las fórmulas van en una leyenda."""
import math, re

def _py(e):
    e = e.replace(r"(\x)", "(x)").replace(r"\x", "x").replace("^", "**")
    e = re.sub(r"\bsqrt\(", "math.sqrt(", e)
    g = {"math": math, "ln": math.log, "log10": math.log10, "log2": math.log2, "exp": math.exp, "abs": abs}
    return lambda x: eval(e, dict(g, x=x))

def _muestras(fs, x0, x1):
    pts = []
    for e, st, dom in fs:
        f = _py(e); a, b = dom or (x0, x1)
        n = 400
        for i in range(n + 1):
            x = a + (b - a) * i / n
            try:
                pts.append((x, f(x)))
            except (ValueError, ZeroDivisionError, OverflowError, TypeError):
                pass
    return pts

def _choca(pts, bx0, bx1, by0, by1):
    return any(bx0 <= x <= bx1 and by0 <= y <= by1 for x, y in pts)

POS = {"above right": (0.15, 0.15, 1, 1), "above left": (-0.15, 0.15, -1, 1), "below right": (0.15, -0.15, 1, -1),
       "below left": (-0.15, -0.15, -1, -1), "right": (0.2, 0, 1, 0), "left": (-0.2, 0, -1, 0),
       "above": (0, 0.2, 0, 1), "below": (0, -0.2, 0, -1)}

def _ancho(tx):  # ancho aproximado del rótulo, en cm
    limpio = re.sub(r"\\[a-zA-Z]+|[${}^_]", "", tx)
    return 0.15 * len(limpio) + 0.1

def graf(fs, xr, yr, pts=(), u=0.5, uy=None, xt=1, yt=1, extra="", lab=()):
    """fs: [(expr con (\\x), estilo, (x0,x1) o None)]; pts: [(x,y,texto,posición preferida)];
    lab: [(x,y,texto,estilo)]: con «=» va a la leyenda, si no se dibuja en (x,y)."""
    uy = uy or u
    x0, x1 = xr; y0, y1 = yr
    curva = [(x, y) for x, y in _muestras(fs, x0, x1) if y0 <= y <= y1]
    hx, hy = 1 / u, 1 / uy  # 1 cm en unidades del gráfico
    t = [rf"\begin{{tikzpicture}}[x={u}cm,y={uy}cm,font=\scriptsize]"]
    t.append(rf"\draw[gray!22,very thin,xstep={xt},ystep={yt}] ({x0},{y0}) grid ({x1},{y1});")
    t.append(rf"\draw[-latex] ({x0},0)--({x1}+{0.35*hx:.2f},0) node[right]{{$x$}}; \draw[-latex] (0,{y0})--(0,{y1}+{0.35*hy:.2f}) node[above]{{$y$}};")
    t.append(rf"\begin{{scope}}\clip ({x0},{y0}) rectangle ({x1},{y1});")
    for e, st, dom in fs:
        a, b = dom or (x0, x1)
        t.append(rf"\draw[{st},domain={a}:{b},samples=120,smooth] plot (\x,{{{e}}});")
    t.append(r"\end{scope}")
    t.append(extra)
    marcas = [(px, py) for px, py, *_ in pts]
    for v in range(math.ceil(x0), math.floor(x1) + 1, xt):
        if v == 0 or not x0 < v < x1:
            continue
        caja = (v - 0.22 * hx, v + 0.22 * hx, -0.42 * hy, 0.02 * hy)
        libre = not _choca(curva + marcas, *caja)
        t.append(rf"\draw ({v},2pt)--({v},-2pt)" + (rf" node[below,inner sep=1pt,font=\tiny]{{${v}$}};" if libre else ";"))
    for v in range(math.ceil(y0), math.floor(y1) + 1):
        if v == 0 or v % yt or not y0 < v < y1:
            continue
        caja = (-0.45 * hx, 0.02 * hx, v - 0.16 * hy, v + 0.16 * hy)
        libre = not _choca(curva + marcas, *caja)
        t.append(rf"\draw (2pt,{v})--(-2pt,{v})" + (rf" node[left,inner sep=1pt,font=\tiny]{{${v}$}};" if libre else ";"))
    for px, py, tx, pos in pts:
        t.append(rf"\fill[tinta] ({px},{py}) circle (2.1pt);")
        if not tx:
            continue
        w, h = _ancho(tx) * hx, 0.38 * hy
        orden = [pos] + [p for p in POS if p != pos] if pos in POS else list(POS)
        def costo(p):
            dx, dy, sx, sy = POS[p]
            cx = px + dx * hx + (w / 2) * sx
            cy = py + dy * hy + (h / 2) * sy
            bx0, bx1, by0, by1 = cx - w / 2, cx + w / 2, cy - h / 2, cy + h / 2
            choques = sum(1 for x, y in curva if bx0 <= x <= bx1 and by0 <= y <= by1)
            fuera = (bx0 < x0 - 0.5 * hx) + (bx1 > x1 + hx) + (by0 < y0) + (by1 > y1)
            ejes = (bx0 < 0 < bx1) + (by0 < 0 < by1)
            return (choques, fuera, ejes, orden.index(p))
        elegido = min(orden, key=costo)
        t.append(rf"\node[{elegido},inner sep=1.5pt] at ({px},{py}) {{{tx}}};")
    ley = [(tx, st) for x, y, tx, st in lab if "=" in tx]
    for x, y, tx, st in lab:
        if "=" not in tx:
            t.append(rf"\node[{st},inner sep=1pt] at ({x},{y}) {{{tx}}};")
    if ley:
        items = r"\quad ".join(rf"\textcolor{{{st.split(',')[0]}}}{{\rule[0.55ex]{{1.2em}}{{1.2pt}}}}\,{tx}" for tx, st in ley)
        t.append(rf"\node[below=3pt,font=\scriptsize] at (current bounding box.south) {{{items}}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)

def paneles(lista):
    w = 0.96 / len(lista)
    return r"\par\noindent" + r"\hfill".join(
        rf"\begin{{minipage}}[b]{{{w:.2f}\linewidth}}\centering {g}\\[2pt]{{\small {p}}}\end{{minipage}}" for g, p in lista) + r"\par"

M = "uc,line width=1.1pt"
R = "gris,line width=0.8pt,dashed"
