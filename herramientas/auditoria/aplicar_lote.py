"""Aplica un lote de la auditoría: las propuestas aprobadas y el cambio de estado de revisión.
Uso:  python3 herramientas/auditoria/aplicar_lote.py salida/auditoria/lote2.json <carpeta_decisiones> <fecha> CONT1 CONT2 ...
- Cada propuesta «aprobada» reemplaza su campo por la propuesta (se comprueba que el valor actual no cambió).
  Con `ruta` = [archivo, claves...] apunta a ejercicios, ítems o teoría; sin `ruta`, al campo del ejercicio (lote 1).
- Los ejercicios e ítems de los contenidos indicados en «pendiente» pasan a «revisado»."""
import glob
import json
import sys

sys.path.insert(0, "herramientas")
import latex as L  # noqa: E402

lote, carpeta, fecha, conts = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:]
P = json.load(open(lote))
dec = {}
for f in glob.glob(carpeta + "/**/*.json", recursive=True):
    d = json.load(open(f))
    d = d.get("data", d)
    dec[d["propuesta"]] = d
cat = {c["id"]: c for c in L.catalogo_completo(".")["contenidos"]}


def padre(x, ruta):
    for k in ruta[:-1]:
        if isinstance(x, list) and isinstance(k, str):
            x = next(e for e in x if e.get("id") == k or e.get("subtema") == k)
        else:
            x = x[k]
    return x


cuenta = dict(aplicadas=0, rechazadas=0, comentario=0, pendientes=0, revisado=0)
for cod in conts:
    D = {}
    for f in ("ejercicios", "items", "teoria"):
        try:
            D[f] = json.load(open(f"{cat[cod]['carpeta']}/{f}.json"))
        except FileNotFoundError:
            pass
    for p in P:
        if p.get("contenido", cod) != cod or ("ruta" not in p and not any(e["id"] == p["ejercicio"] for e in D["ejercicios"]["ejercicios"])):
            continue
        d = dec.get(p["id"])
        if not d:
            cuenta["pendientes"] += 1
            continue
        if d["estado"] == "aprobada":
            if "ruta" in p:
                obj, k = padre(D[p["ruta"][0]], p["ruta"][1:]), p["ruta"][-1]
            else:
                obj, k = next(e for e in D["ejercicios"]["ejercicios"] if e["id"] == p["ejercicio"]), p["campo"]
            assert obj[k] == p["actual"], f"{p['id']}: el valor actual cambió"
            obj[k] = p["propuesta"]
            cuenta["aplicadas"] += 1
        elif d["estado"] == "rechazada":
            cuenta["rechazadas"] += 1
        else:
            cuenta["comentario"] += 1
            print("COMENTARIO", p["id"], d.get("comentario"))
    for f, clave in (("ejercicios", "ejercicios"), ("items", "items")):
        for e in D.get(f, {}).get(clave, []):
            if e.get("revision", {}).get("estado") == "pendiente":
                e["revision"] = {"estado": "revisado", "fecha": fecha, "obs": "Auditoría lote: solución verificada (programa o revisión manual)."}
                cuenta["revisado"] += 1
    for f, data in D.items():
        ruta = f"{cat[cod]['carpeta']}/{f}.json"
        json.dump(data, open(ruta, "w"), ensure_ascii=False, indent=1)
        open(ruta, "a").write("\n")
print(cuenta)
