"""arreglar_rotulos.py · Rótulos que se tapan en planos cartesianos (regla 45, mejora del 08-12-2026).

En las figuras con plano cartesiano (geometría, vectores, isometrías…) el rótulo de un punto (A, B, C…) podía caer
encima de un número del eje («A» sobre el «−4»). Cuando eso pasa se quita ese número del eje: el punto importa más
y los demás números siguen marcando la escala.

`arreglar(tex)` devuelve el .tex corregido; figuras_ejercicios.py lo aplica al escribir sus figuras y este script lo
aplica a las figuras ya escritas.

Uso (desde la raíz):  python3 herramientas/fabricas/figuras/arreglar_rotulos.py [--escribir]
Después: python3 herramientas/figuras_svg.py
"""
import os
import re
import sys

RAIZ = os.path.abspath(__file__).split(os.sep + "herramientas" + os.sep)[0]
sys.path.insert(0, os.path.join(RAIZ, "herramientas"))

MARCA = re.compile(r"\\node\[(below|left), font=\\tiny, inner sep=1pt\] at \(([-\d.]+),([-\d.]+)\) \{\$[^$]*\$\};\n?")
ROTULO = re.compile(r"\\node\[font=\\scriptsize\] at \(([-\d.]+),([-\d.]+)\) \{\$[A-Za-z]'?(?:_\{?\d\}?)?'?\$\};")
DIST = 0.42


def arreglar(tex):
    rot = [(float(x), float(y)) for x, y in ROTULO.findall(tex)]
    if not rot:
        return tex

    def tapada(m):
        lado, x, y = m.group(1), float(m.group(2)), float(m.group(3))
        px, py = (x, y - 0.28) if lado == "below" else (x - 0.3, y)
        return "" if any(abs(px - a) < DIST and abs(py - b) < DIST * 0.8 for a, b in rot) else m.group(0)
    return MARCA.sub(tapada, tex)


def main():
    import rutas
    escribir = "--escribir" in sys.argv
    n = 0
    for f in rutas.figuras(".tex"):
        t = open(f, encoding="utf-8").read()
        nuevo = arreglar(t)
        if nuevo != t:
            n += 1
            if escribir:
                open(f, "w", encoding="utf-8").write(nuevo)
    print(f"figuras con números del eje tapados por un rótulo: {n}" + ("" if escribir else " (sin escribir)"))


if __name__ == "__main__":
    main()
