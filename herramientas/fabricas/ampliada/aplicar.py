"""Escribe la teoría ampliada de los módulos de esta carpeta en el teoria_ampliada.json de cada contenido.

Cada módulo define CONTENIDO, CARPETA y B = {subtema: bloque}. Se fusiona con lo que ya hay (por ejemplo, las
figuras de datos_graficos_7b.py): las claves del módulo reemplazan a las del archivo; las demás se conservan.
Uso (desde la raíz):  python3 herramientas/fabricas/ampliada/aplicar.py [módulo ...]"""
import glob
import importlib.util
import json
import os
import sys

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
NOTA = ("Teoría ampliada para la guía teórico-práctica: explicación desarrollada, pasos, ejemplos resueltos con el "
        "razonamiento escrito, error frecuente y consejo. Se suma a teoria.json, no lo reemplaza.")


def aplicar(ruta):
    spec = importlib.util.spec_from_file_location("m", ruta)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    teo = json.load(open(os.path.join(RAIZ, m.CARPETA, "teoria.json"), encoding="utf-8"))
    subs = [b["subtema"] for b in (teo["bloques"] if "bloques" in teo else teo)]
    falta = [s for s in m.B if s not in subs]
    assert not falta, f"{m.CONTENIDO}: subtemas que no están en teoria.json: {falta}"
    f = os.path.join(RAIZ, m.CARPETA, "teoria_ampliada.json")
    d = json.load(open(f, encoding="utf-8")) if os.path.exists(f) else {"contenido": m.CONTENIDO, "bloques": []}
    d["nota"] = NOTA
    prev = {b["subtema"]: b for b in d["bloques"]}
    for s, b in m.B.items():
        prev[s] = dict(prev.get(s, {"subtema": s}), **b)
    d["bloques"] = [prev[s] for s in subs if s in prev]
    json.dump(d, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{m.CONTENIDO}: {len(m.B)} temas con teoría ampliada")


if __name__ == "__main__":
    rutas = sys.argv[1:] or sorted(glob.glob(os.path.join(os.path.dirname(__file__), "*.py")))
    for r in rutas:
        if os.path.basename(r) not in ("aplicar.py", "__init__.py"):
            aplicar(r)
