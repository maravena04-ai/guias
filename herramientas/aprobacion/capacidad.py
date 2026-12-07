"""capacidad.py · Informe de la regla 30: por temática, cuántos ejercicios y alternativas caben en una guía sin repetir
un mismo problema más de 2 veces, y cuántos faltan para llegar a 20 ejercicios y 10 alternativas.

Uso (desde la raíz): python3 herramientas/aprobacion/capacidad.py [--contenido COD] [--json salida/capacidad.json]"""
import argparse
import json
import os
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path[:0] = [os.path.join(RAIZ, "herramientas"), os.path.join(RAIZ, "herramientas", "web")]
from forma import capacidad  # noqa: E402
from latex import catalogo_completo  # noqa: E402

META_EJ, META_SM = 20, 10


def vivo(r):
    return (r.get("revision") or {}).get("estado") != "rechazado"


def informe(solo=None):
    out = []
    for c in catalogo_completo(RAIZ)["contenidos"]:
        if not c.get("carpeta") or (solo and c["id"] != solo):
            continue
        d = os.path.join(RAIZ, c["carpeta"])
        if not os.path.exists(os.path.join(d, "items.json")):
            continue
        it = json.load(open(os.path.join(d, "items.json"), encoding="utf-8"))["items"]
        ej = json.load(open(os.path.join(d, "ejercicios.json"), encoding="utf-8"))["ejercicios"]
        for s in c["subtemas"]:
            ce = capacidad([e for e in ej if e["subtema"] == s["id"] and vivo(e)], c["id"])
            cs = capacidad([i for i in it if i["subtema"] == s["id"] and i["tipo"] == "seleccion_multiple" and vivo(i)], c["id"])
            out.append({"contenido": c["id"], "subtema": s["id"], "nombre": s["nombre"], "ej": ce, "sm": cs,
                        "faltan_ej": max(0, META_EJ - ce), "faltan_sm": max(0, META_SM - cs)})
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--contenido")
    ap.add_argument("--json")
    a = ap.parse_args()
    inf = informe(a.contenido)
    por = {}
    for x in inf:
        p = por.setdefault(x["contenido"], [0, 0, 0])
        p[0] += x["faltan_ej"] > 0 or x["faltan_sm"] > 0
        p[1] += x["faltan_ej"]
        p[2] += x["faltan_sm"]
    for c, (n, fe, fs) in por.items():
        if n:
            print(f"{c:14s} temáticas cortas {n:2d} · faltan {fe:3d} ejercicios y {fs:3d} alternativas")
    print(f"TOTAL: faltan {sum(v[1] for v in por.values())} ejercicios y {sum(v[2] for v in por.values())} alternativas")
    if a.contenido:
        for x in inf:
            if x["faltan_ej"] or x["faltan_sm"]:
                print(f"  {x['subtema']:16s} {x['nombre'][:40]:40s} ej {x['ej']:2d} (+{x['faltan_ej']})  sm {x['sm']:2d} (+{x['faltan_sm']})")
    if a.json:
        json.dump(inf, open(a.json, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
