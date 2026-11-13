"""Aplica un lote de la auditoría: las propuestas aprobadas y el cambio de estado de revisión.
Uso:  python3 herramientas/auditoria/aplicar_lote.py salida/auditoria/lote1.json <carpeta_decisiones> <fecha> CONT1 CONT2 ...
- Cada propuesta con estado «aprobada» reemplaza su campo por la propuesta (se comprueba que el valor actual no cambió).
- Los ejercicios de los contenidos indicados que estén en «pendiente» pasan a «revisado» (solución verificada)."""
import glob
import json
import sys

sys.path.insert(0, "herramientas")
import latex as L  # noqa: E402

lote, carpeta, fecha, conts = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:]
P = {p["id"]: p for p in json.load(open(lote))}
dec = {}
for f in glob.glob(carpeta + "/**/*.json", recursive=True):
    d = json.load(open(f))
    d = d.get("data", d)
    dec[d["propuesta"]] = d
cat = {c["id"]: c for c in L.catalogo_completo(".")["contenidos"]}
aplicadas = rech = coment = rev = 0
for cod in conts:
    ruta = cat[cod]["carpeta"] + "/ejercicios.json"
    data = json.load(open(ruta))
    for e in data["ejercicios"]:
        for pid, p in P.items():
            if p["ejercicio"] != e["id"] or pid not in dec:
                continue
            est = dec[pid]["estado"]
            if est == "aprobada":
                assert e[p["campo"]] == p["actual"], f"{pid}: el valor actual cambió"
                e[p["campo"]] = p["propuesta"]
                aplicadas += 1
            elif est == "rechazada":
                rech += 1
            else:
                coment += 1
                print("COMENTARIO", pid, dec[pid].get("comentario"))
        if e["revision"]["estado"] == "pendiente":
            e["revision"] = {"estado": "revisado", "fecha": fecha, "obs": "Auditoría lote: solución verificada (programa o revisión manual)."}
            rev += 1
    json.dump(data, open(ruta, "w"), ensure_ascii=False, indent=1)
    open(ruta, "a").write("\n")
print(f"{aplicadas} correcciones aplicadas, {rech} rechazadas, {coment} con comentario; {rev} ejercicios pasan a revisado")
