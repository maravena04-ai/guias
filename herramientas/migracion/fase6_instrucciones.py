"""Tarea 6.1: agrega instruccion (vacía) e instruccion_original (la de su sección) a cada ejercicio de 7°.
No copia la instrucción a instruccion: el docente aprueba cada una. Idempotente."""
import glob
import json

total = 0
for ruta in sorted(glob.glob("contenido/numeros/7B/*/ejercicios.json")):
    d = json.load(open(ruta))
    instr = {s["n"]: s["instruccion"] for s in (d["banco"] or {}).get("secciones", [])}
    nuevos = []
    for e in d["ejercicios"]:
        n = {}
        for k, v in e.items():
            if k == "enunciado":
                n["instruccion"] = e.get("instruccion", "")
                n["instruccion_original"] = instr.get(e["seccion"], "")
            if k not in ("instruccion", "instruccion_original"):
                n[k] = v
        nuevos.append(n)
        total += 1
    d["ejercicios"] = nuevos
    json.dump(d, open(ruta, "w"), ensure_ascii=False, indent=1)
print(total, "ejercicios con instruccion e instruccion_original")
