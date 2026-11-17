"""datos_ampliacion.py · Triplica los bancos de ejercicios de Datos y Azar (7° básico a 4° medio).

Se ejecuta DESPUÉS de las fábricas est_*.py, igual que geometria_ampliacion.py: toma el ejercicios.json de cada
contenido y le agrega secciones nuevas al final, marcadas con "origen": "ampliacion" (lo de la fábrica no se toca;
los nuevos llevan códigos nuevos y verificado: false). Es idempotente. El motor es algebra_ampliacion.ampliar.

Los generadores (los mismos de cada fábrica y algunos propios) eligen datos al azar con semilla fija y CALCULAN la
respuesta. Los gráficos y diagramas de la ampliación usan el código <contenido>-Gnnn.
Meta: el triple de los ejercicios que trae la fábrica de cada contenido.

Uso (desde la raíz):  python3 herramientas/fabricas/datos_ampliacion.py [COD ...]
                      python3 herramientas/figuras_svg.py"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from algebra_ampliacion import ORIGEN, ampliar  # noqa: E402
from amp_geo_util import REGS, RAIZ, lim  # noqa: E402
from est_extra import EXTRA  # noqa: E402

FACTOR = 3
TOPE = 10  # ejercicios por plantilla y dificultad


def main():
    import importlib
    todo = {}
    for m in ("est_7b", "est_8b", "est_1m", "est_2m", "est_3m", "est_4m"):
        try:
            todo.update(importlib.import_module(m).SPECS)
        except ModuleNotFoundError:
            pass
    cat = {c["id"]: c for c in json.load(open(os.path.join(RAIZ, "curriculo", "datos.json"), encoding="utf-8"))["contenidos"]}
    pedidos = sys.argv[1:] or list(todo)
    total = 0
    for cod in pedidos:
        carpeta = cat[cod]["carpeta"]
        doc = json.load(open(os.path.join(RAIZ, carpeta, "ejercicios.json"), encoding="utf-8"))
        base = sum(e.get("origen") != ORIGEN for e in doc["ejercicios"])
        specs = todo[cod]() + (EXTRA[cod]() if cod in EXTRA else [])
        for sp_ in specs:
            if not getattr(sp_.gen, "limitado", False):
                sp_.gen = lim(sp_.gen, TOPE)
        meta = FACTOR * base
        n = ampliar(cod, specs, total=meta, catalogo="datos", habilidad=True)
        total += n
        if base + n < meta:
            print(f"   FALTAN {meta - base - n} para la meta {meta}")
        print(f"   figuras nuevas: {REGS[cod].escribir(carpeta)}")
    print("Total agregado:", total)


if __name__ == "__main__":
    main()
