"""graf.py · Gráficos TikZ simples para las plantillas de r30 (líneas, nube de puntos), legibles en blanco y negro."""


import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
def linea(etiquetas, valores, paso, unidad="", alto=3.6):
    """Gráfico de líneas: una etiqueta por punto, eje vertical de 0 a max con marcas cada `paso`."""
    tope = paso * (-(-max(valores) // paso))
    k = alto / tope
    ancho = 0.95 * len(etiquetas)
    t = ["\\begin{tikzpicture}[geo, scale=1, font=\\footnotesize]"]
    v = 0
    while v <= tope:
        y = round(v * k, 3)
        if v:
            t.append(f"  \\draw[gray!30, very thin] (0,{y}) -- ({ancho},{y});")
        t.append(f"  \\draw (-0.07,{y}) -- (0,{y}) node[left, inner sep=2pt] {{${v}$}};")
        v += paso
    t.append(f"  \\draw[-{{Latex[length=1.8mm]}}] (0,0) -- (0,{round(alto + 0.45, 2)});")
    if unidad:
        t.append(f"  \\node[above right, inner sep=2pt] at (-0.3,{round(alto + 0.5, 2)}) {{{unidad}}};")
    pts = []
    for i, (e, val) in enumerate(zip(etiquetas, valores)):
        x = round(0.475 + 0.95 * i, 3)
        t.append(f"  \\draw ({x},0.07) -- ({x},-0.07) node[below, inner sep=2pt] {{{e}}};")
        pts.append(f"({x},{round(val * k, 3)})")
    t.append("  \\draw[line width=1.1pt] " + " -- ".join(pts) + ";")
    t += [f"  \\fill {q} circle (1.8pt);" for q in pts]
    t.append(f"  \\draw[-{{Latex[length=1.8mm]}}] (0,0) -- ({round(ancho + 0.35, 2)},0);")
    t.append("\\end{tikzpicture}")
    return "\n".join(t)


def nube(puntos, xmax, ymax, xpaso, ypaso, xlab, ylab, puntos2=None):
    """Nube de puntos en una cuadrícula. puntos2 (opcional) se dibuja con cuadrados (segundo grupo)."""
    sx, sy = 5.0 / xmax, 3.6 / ymax
    t = ["\\begin{tikzpicture}[geo, scale=1, font=\\footnotesize]"]
    x = 0
    while x <= xmax:
        X = round(x * sx, 3)
        if x:
            t.append(f"  \\draw[gray!30, very thin] ({X},0) -- ({X},3.6);")
        t.append(f"  \\draw ({X},0.07) -- ({X},-0.07) node[below, inner sep=2pt] {{${x}$}};")
        x += xpaso
    y = ypaso
    while y <= ymax:
        Y = round(y * sy, 3)
        t.append(f"  \\draw[gray!30, very thin] (0,{Y}) -- (5,{Y});")
        t.append(f"  \\draw (-0.07,{Y}) -- (0,{Y}) node[left, inner sep=2pt] {{${y}$}};")
        y += ypaso
    t.append("  \\draw[-{Latex[length=1.8mm]}] (0,0) -- (5.4,0) node[below left, inner sep=2pt, yshift=-12pt] {" + xlab + "};")
    t.append("  \\draw[-{Latex[length=1.8mm]}] (0,0) -- (0,4.0) node[above right, inner sep=2pt] {" + ylab + "};")
    for a, b in puntos:
        t.append(f"  \\fill ({round(a * sx, 3)},{round(b * sy, 3)}) circle (2pt);")
    for a, b in puntos2 or []:
        X, Y = round(a * sx, 3), round(b * sy, 3)
        t.append(f"  \\draw[thick] ({round(X - 0.07, 3)},{round(Y - 0.07, 3)}) rectangle ({round(X + 0.07, 3)},{round(Y + 0.07, 3)});")
    t.append("\\end{tikzpicture}")
    return "\n".join(t)
