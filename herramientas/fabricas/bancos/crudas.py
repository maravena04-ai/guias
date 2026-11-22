"""Convierte en cadenas crudas (r"...") las cadenas con barra invertida de los módulos de bancos.

Uso: python3 herramientas/fabricas/bancos/crudas.py archivo.py [...]"""
import io
import sys
import tokenize

for ruta in sys.argv[1:]:
    src = open(ruta, encoding="utf-8").read()
    toks = list(tokenize.generate_tokens(io.StringIO(src).readline))
    lineas = src.splitlines(keepends=True)
    cambios = []
    for t in toks:
        if t.type == tokenize.STRING and t.string[0] in "\"'" and "\\" in t.string and "\\\\" not in t.string:
            cambios.append(t.start)
    for (fila, col) in sorted(cambios, reverse=True):
        l = lineas[fila - 1]
        lineas[fila - 1] = l[:col] + "r" + l[col:]
    open(ruta, "w", encoding="utf-8").write("".join(lineas))
    print(ruta, len(cambios), "cadenas convertidas")
