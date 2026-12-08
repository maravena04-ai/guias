"""Figuras de transformaciones legibles en blanco y negro (pedido del docente, 07-12-2026).

Las guías se imprimen casi siempre en blanco y negro, así que una pregunta no puede depender de los colores
(«la figura azul», «la roja», «el triángulo naranjo»). Este script:

1. Cambia esas frases por nombres: la figura original es $F$ y su imagen es $F'$ (en ejercicios, ítems y teoría
   de 8B-GEO-ISO y 1M-GEO-HOM).
2. En cada figura que usan esas preguntas escribe $F$ dentro de la original y $F'$ dentro de la imagen, y dibuja la
   imagen con línea punteada (las de estilo img ya la traen desde plantillas/modopaes.sty).

Se puede correr de nuevo sin problema (no repite etiquetas). Si una fábrica rehace estas figuras o textos, hay que
volver a correrlo y después: figuras_svg.py y validar.py.
"""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_H = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)).split(_os.sep + "herramientas")[0], "herramientas")
if _H not in _sys.path:
    _sys.path.append(_H)
import rutas  # noqa: E402  (dónde vive cada figura: carpeta figuras/ de su unidad)
import glob
import json
import os
import re
import sys
from fractions import Fraction

RAIZ = os.path.abspath(__file__).split(os.sep + "herramientas" + os.sep)[0]
CARPETAS = ["contenido/geometria/8B/iso", "contenido/geometria/1M/hom"]
MARCA = "% blanco y negro: F y F'"

FRASES = [
    (r"la bandera azul en la roja", r"la bandera $F$ en la bandera $F'$"),
    (r"la figura azul en la roja", r"la figura $F$ en la figura $F'$"),
    (r"La figura roja es la imagen de la azul", r"La figura $F'$ es la imagen de la figura $F$"),
    (r"La figura roja es la traslación de la azul", r"La figura $F'$ es la traslación de la figura $F$"),
    (r"El triángulo naranjo es la imagen del triángulo azul", r"El triángulo $F'$ es la imagen del triángulo $F$"),
    (r"El triángulo naranjo es la imagen del azul", r"El triángulo $F'$ es la imagen del triángulo $F$"),
    (r"la bandera roja, simétrica de la azul", r"la bandera $F'$, simétrica de la bandera $F$"),
    (r"La azul tiene vértices", r"La bandera $F$ tiene vértices"),
    (r"¿la bandera roja tiene la misma orientación que la azul\?", r"¿la bandera $F'$ tiene la misma orientación que la bandera $F$?"),
]
COLOR = re.compile(r"\b(azul(es)?|roj[ao]s?|naranj[ao]s?)\b", re.I)


def cambia(s):
    for a, b in FRASES:
        s = re.sub(a, lambda m: b, s)
    return s


def recorre(o, f):
    if isinstance(o, dict):
        return {k: recorre(v, f) for k, v in o.items()}
    if isinstance(o, list):
        return [recorre(v, f) for v in o]
    if isinstance(o, str):
        return f(o)
    return o


def centro(pts):
    """Centro de gravedad del polígono (no el promedio de los vértices: en una bandera, el promedio cae sobre el
    asta y la etiqueta tapa una línea)."""
    n = len(pts)
    a = cx = cy = Fraction(0)
    for k in range(n):
        (x0, y0), (x1, y1) = pts[k], pts[(k + 1) % n]
        c = x0 * y1 - x1 * y0
        a += c
        cx += (x0 + x1) * c
        cy += (y0 + y1) * c
    if a == 0:
        return (sum(p[0] for p in pts) / n, sum(p[1] for p in pts) / n)
    return (cx / (3 * a), cy / (3 * a))


def num(x):
    x = Fraction(x).limit_denominator(100)
    return str(round(float(x), 2)).rstrip("0").rstrip(".") if x.denominator != 1 else str(x.numerator)


def etiqueta_figura(cod):
    ruta = rutas.figura(cod, ".tex")
    t = open(ruta, encoding="utf-8").read()
    if MARCA in t:  # se vuelven a ubicar las etiquetas (por si cambió la figura)
        ls = t.split("\n")
        k = ls.index(MARCA)
        t = "\n".join(ls[:k] + ls[k + 3:])
    orig = imag = None
    lineas = t.split("\n")
    for k, l in enumerate(lineas):
        m = re.match(r"\s*\\draw\[([^\]]*)\]\s*((?:\(\s*-?[\d.]+\s*,\s*-?[\d.]+\s*\)\s*--\s*)+)cycle", l)
        if not m:
            continue
        est = m.group(1)
        pts = [(Fraction(a), Fraction(b)) for a, b in re.findall(r"\(\s*(-?[\d.]+)\s*,\s*(-?[\d.]+)\s*\)", m.group(2))]
        if re.match(r"fig\b", est) or "azul" in est:
            orig = orig or pts
        elif re.match(r"img\b", est) or "naranjo" in est or "rojo" in est:
            imag = imag or pts
            if "naranjo" in est and "dashed" not in est:  # la imagen se distingue sin color: línea punteada
                lineas[k] = l.replace("[" + est + "]", "[" + est + ", dashed]", 1)
    if not orig or not imag:
        print("  aviso: no encontré la figura original y su imagen en", cod)
        return False
    nodo = r"  \node[font=\small, inner sep=1pt, fill=white, fill opacity=0.75, text opacity=1] at ({},{}) {{{}}};"
    (x1, y1), (x2, y2) = centro(orig), centro(imag)
    extra = [MARCA, nodo.format(num(x1), num(y1), "$F$"), nodo.format(num(x2), num(y2), "$F'$")]
    fin = max(k for k, l in enumerate(lineas) if r"\end{tikzpicture}" in l)
    lineas[fin:fin] = extra
    open(ruta, "w", encoding="utf-8").write("\n".join(lineas))
    return True


def main():
    figs, n_txt = set(), 0
    for carpeta in CARPETAS:
        for ruta in sorted(glob.glob(os.path.join(RAIZ, carpeta, "*.json"))):
            raw = open(ruta, encoding="utf-8").read()
            d = json.loads(raw)
            nuevo = recorre(d, cambia)
            if nuevo != d:
                for a in re.findall(r"\$F'?\$[^\"]*?\[\[fig:([A-Z0-9-]+)\]\]", json.dumps(nuevo, ensure_ascii=False)):
                    figs.add(a)
                sangria = 1 if raw.startswith('{\n "') else 2
                open(ruta, "w", encoding="utf-8").write(json.dumps(nuevo, ensure_ascii=False, indent=sangria) + "\n")
                n_txt += 1
            # textos que ya dicen F y F' (de una corrida anterior): sus figuras también deben llevar las etiquetas
            for a in re.findall(r"\$F'?\$[^\"]*?\[\[fig:([A-Z0-9-]+)\]\]", json.dumps(nuevo, ensure_ascii=False)):
                figs.add(a)
            for m in COLOR.finditer(json.dumps(nuevo, ensure_ascii=False)):
                pass
    n_fig = sum(etiqueta_figura(c) for c in sorted(figs))
    print(f"archivos de contenido cambiados: {n_txt}; figuras con F y F' nuevas: {n_fig} (de {len(figs)})")
    # lo que aún nombre un color en una pregunta con figura queda a la vista para revisarlo a mano
    for carpeta in CARPETAS:
        for ruta in sorted(glob.glob(os.path.join(RAIZ, carpeta, "*.json"))):
            for m in re.finditer(r'"(enunciado|solucion|resolucion|instruccion)": "([^"]*)"', open(ruta, encoding="utf-8").read()):
                if COLOR.search(m.group(2)) and "[[fig:" in m.group(2):
                    print("  revisar:", os.path.relpath(ruta, RAIZ), m.group(2)[:100])


if __name__ == "__main__":
    sys.exit(main())
