"""Compara los .tex que arma armar_guia.py (salida/<NIVEL>/) con los de las fábricas originales (salida/fabricas/).
Uso: python3 herramientas/armar_guia.py nivel 8B && python3 herramientas/migracion/comparar_niveles.py 8B [...]"""
import os
import sys

sys.path.insert(0, "herramientas/migracion")
from migrar import CONTENIDOS  # noqa: E402

for niv in sys.argv[1:]:
    for cod, (_, crudo, _) in CONTENIDOS.items():
        if cod[:2] != niv:
            continue
        for viejo in sorted(os.listdir("salida/fabricas")):
            if not viejo.endswith(".tex") or crudo not in viejo:
                continue
            tipo, resto = viejo.split("_", 1)
            if resto[:-4] not in (crudo, crudo + "_estudiante"):
                continue
            nuevo = f"salida/{niv}/{tipo}_{cod}{resto[len(crudo):]}"
            if not os.path.exists(nuevo):
                print("FALTA", nuevo, "<-", viejo)
            elif open(nuevo).read() != open("salida/fabricas/" + viejo).read():
                print("DISTINTO", nuevo, "<-", viejo)
            else:
                print("igual", nuevo)
