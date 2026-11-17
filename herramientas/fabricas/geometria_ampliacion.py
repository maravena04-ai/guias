"""geometria_ampliacion.py · Triplica los bancos de ejercicios de Geometría (7° básico a 4° medio).

Se ejecuta DESPUÉS de las fábricas geo_*.py, igual que algebra_ampliacion.py: toma el ejercicios.json de cada
contenido y le agrega secciones nuevas al final, marcadas con "origen": "ampliacion" (los ejercicios aprobados no se
tocan; los nuevos llevan códigos nuevos y verificado: false). Es idempotente.

Los generadores (amp_geo_basica.py, amp_geo_media.py) eligen datos al azar con semilla fija y CALCULAN la respuesta.
Muchos ejercicios llevan figura: en cuadrícula y plano cartesiano la figura es el dato; en el resto la figura lleva
solo nombres y las medidas van en el enunciado (docs/GEOMETRIA.md). Las figuras usan el código <contenido>-Gnnn.
Meta: el triple de los ejercicios que trae la fábrica de cada contenido.

Uso (desde la raíz):  python3 herramientas/fabricas/geometria_ampliacion.py [COD ...]
                      python3 herramientas/figuras_svg.py"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from algebra_ampliacion import ORIGEN, ampliar  # noqa: E402
from amp_geo_util import REGS, RAIZ, lim  # noqa: E402

FACTOR = 3
TOPE = 12  # ejercicios por plantilla y dificultad, salvo que el generador traiga su propio lim()


def main():
    import amp_geo_basica
    import amp_geo_media
    todo = {}
    for mod in (amp_geo_basica, amp_geo_media):
        todo.update(mod.SPECS)
    cat = {c["id"]: c for c in json.load(open(os.path.join(RAIZ, "curriculo", "geometria.json"), encoding="utf-8"))["contenidos"]}
    pedidos = sys.argv[1:] or list(todo)
    total = 0
    for cod in pedidos:
        carpeta = cat[cod]["carpeta"]
        doc = json.load(open(os.path.join(RAIZ, carpeta, "ejercicios.json"), encoding="utf-8"))
        base = sum(e.get("origen") != ORIGEN for e in doc["ejercicios"])
        specs = todo[cod]()
        for sp_ in specs:
            if not getattr(sp_.gen, "limitado", False):
                sp_.gen = lim(sp_.gen, TOPE)
        meta = FACTOR * base
        n = ampliar(cod, specs, total=meta, catalogo="geometria", habilidad=True)
        total += n
        if base + n < meta:
            print(f"   FALTAN {meta - base - n} para la meta {meta}")
        print(f"   figuras nuevas: {REGS[cod].escribir(carpeta)}")
    print("Total agregado:", total)


if __name__ == "__main__":
    main()
