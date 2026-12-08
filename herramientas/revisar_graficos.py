"""revisar_graficos.py · Revisa los gráficos de funciones dibujados con TikZ (regla 45 de docs/REGLAS_GUIAS.md).

Revisión de la guía de 2° medio de álgebra (08-12-2026): parábolas de las que solo se veía un trocito en el borde,
gráficos con dos paneles iguales y curvas f y h con el mismo trazo. Este módulo mira el .tex de una figura:

- encuadre: cada curva debe verse en un largo de al menos el 50 % del lado menor del plano;
- paneles: dos paneles (I, II, …) de una misma figura no pueden tener las mismas curvas;
- trazos: dos curvas con nombre en la leyenda no pueden tener el mismo trazo (continuo, segmentado, punteado).

Uso (desde la raíz):  python3 herramientas/revisar_graficos.py [CONTENIDO ...]   (informe de las figuras con problemas)
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rutas  # noqa: E402

_CLIP = re.compile(r"\\begin\{scope\}\\clip \(([-\d.]+),([-\d.]+)\) rectangle \(([-\d.]+),([-\d.]+)\);(.*?)\\end\{scope\}", re.S)
_CURVA = re.compile(r"\\draw\[([^\]]*)\]\s*((?:\([-\d.]+,[-\d.]+\)\s*--\s*){5,}\([-\d.]+,[-\d.]+\))")
_PAR = re.compile(r"\(([-\d.]+),([-\d.]+)\)")
VISIBLE_MIN = 0.5


def _trazo(st):
    return "segmentado" if "dashed" in st else ("punteado" if "dash pattern" in st or "dotted" in st else "continuo")


def _visible(pts, x0, y0, x1, y1):
    vis = 0.0
    for (a1, b1), (a2, b2) in zip(pts, pts[1:]):
        largo = ((a2 - a1) ** 2 + (b2 - b1) ** 2) ** 0.5
        for k in range(10):
            u = (k + 0.5) / 10
            a, b = a1 + (a2 - a1) * u, b1 + (b2 - b1) * u
            if x0 <= a <= x1 and y0 <= b <= y1:
                vis += largo / 10
    return vis / max(1e-9, min(x1 - x0, y1 - y0))


def problemas(tex):
    """Lista de problemas del gráfico (vacía si está bien)."""
    out = []
    if "\\clip" not in tex:
        return out
    paneles = re.split(r"\\begin\{scope\}\[shift=", tex)
    firmas = []
    for pnl in paneles:
        curvas = []
        for m in _CLIP.finditer(pnl):
            x0, y0, x1, y1 = map(float, m.groups()[:4])
            vis = {}  # por trazo: las ramas de una misma curva (hipérbola) se suman
            for d in _CURVA.finditer(m.group(5)):
                st = d.group(1)
                if "gris" in st or "gray" in st:
                    continue
                pts = [(float(a), float(b)) for a, b in _PAR.findall(d.group(2))]
                curvas.append(d.group(2))
                vis[st] = vis.get(st, 0) + _visible(pts, x0, y0, x1, y1)
            for v in vis.values():
                if v < VISIBLE_MIN:
                    out.append(f"curva casi fuera del plano (se ve {v:.0%} del lado menor)")
        if curvas:
            firmas.append(tuple(curvas))
        # trazos de la leyenda: un nombre por curva con nombre, en orden
        ley = re.findall(r"\\textcolor\{[^}]*\}\{((?:\\rule\[[^\]]*\]\{[^}]*\}\{[^}]*\}(?:\\hspace\{[^}]*\})?)+)\}\\,", pnl)
        if len(ley) >= 2 and len(set(ley)) < len(ley):
            out.append("dos curvas de la leyenda con la misma muestra de trazo")
    if len(firmas) != len(set(firmas)):
        out.append("dos paneles con las mismas curvas")
    return out


_SVG_TAM = re.compile(r'<svg[^>]*\swidth="([\d.]+)(?:pt)?"[^>]*\sheight="([\d.]+)(?:pt)?"')


def tamano(cod, tex):
    """Problemas de tamaño de cualquier figura (también geometría y estadística), mirando su SVG: tan ancha que al
    caber en la columna la letra queda ilegible, o tan alta que ocupa media página."""
    out = []
    try:
        svg = open(rutas.figura(cod, ".svg", crear=False), encoding="utf-8", errors="ignore").read(800)
    except (OSError, TypeError):
        return out
    m = _SVG_TAM.search(svg)
    if not m:
        return out
    w, h = float(m.group(1)), float(m.group(2))
    chica = re.search(r"\\tiny|\\scriptsize", tex)
    if w > 440 or (w > 330 and chica):
        out.append(f"muy ancha ({w:.0f} pt): al caber en la columna la letra queda ilegible")
    if h > 330:
        out.append(f"muy alta ({h:.0f} pt)")
    return out


def main():
    solo = [a for a in sys.argv[1:] if not a.startswith("-")]
    n = 0
    for f in rutas.figuras(".tex"):
        cod = os.path.basename(f)[:-4]
        if solo and not any(cod.startswith(s) for s in solo):
            continue
        t = open(f, encoding="utf-8", errors="ignore").read()
        p = problemas(t) + tamano(cod, t)
        if p:
            n += 1
            print(cod, "|", "; ".join(sorted(set(p))))
    print(f"{n} figuras con problemas")


if __name__ == "__main__":
    main()
