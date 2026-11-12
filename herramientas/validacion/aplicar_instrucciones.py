"""Pasa a los JSON las instrucciones que el docente aprobó (o editó) en la página de validación.
Entrada: carpeta con las decisiones exportadas de la página (un JSON por grupo, colección "decisiones").
Solo se aplican estado "aprobada" o "editada"; "rehacer" se lista para un nuevo borrador.
Uso: python3 herramientas/validacion/aplicar_instrucciones.py <carpeta_decisiones>"""
import glob
import json
import os
import re
import sys


sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from formulas_ayuda import F  # noqa: E402


def latex(t):
    """Texto escrito en la página -> formato de los campos (texto con fórmulas entre $...$)."""
    if t in F:
        return F[t]
    if not t or "$" in t:
        return t
    t = re.sub(r"(?<!\\)%", lambda m: "\\%", t)
    t = re.sub(r"\s*°", lambda m: "$^\\circ$", t)
    return re.sub(r"[<>]", lambda m: "$" + m.group(0) + "$", t)


dec = []
for f in sorted(glob.glob(os.path.join(sys.argv[1], "**", "*.json"), recursive=True)):
    d = json.load(open(f))
    dec.append(d.get("data", d))
por_ej = {}
rehacer = []
for d in dec:
    if d["estado"] in ("aprobada", "editada"):
        for e in d["ejercicios"]:
            por_ej[e] = (latex(d["instruccion"]), latex(d.get("ayuda", "")))
    elif d["estado"] == "rehacer":
        rehacer.append((d["grupo"], d.get("comentario", "")))
n = 0
for ruta in glob.glob("contenido/numeros/*/*/ejercicios.json"):
    data = json.load(open(ruta))
    cambio = False
    for e in data["ejercicios"]:
        if e["id"] in por_ej:
            ins, ay = por_ej[e["id"]]
            if e.get("instruccion") != ins or e.get("ayuda", "") != ay:
                e["instruccion"] = ins
                if ay:
                    e["ayuda"] = ay
                else:
                    e.pop("ayuda", None)
                cambio = True
                n += 1
    if cambio:
        json.dump(data, open(ruta, "w"), ensure_ascii=False, indent=1)
print(f"{n} ejercicios actualizados; {len(rehacer)} grupos para rehacer")
for g, c in rehacer:
    print(" rehacer", g, "·", c)
