"""aplicar_revision.py · Pasa al banco las decisiones del docente en la página «Revisión de preguntas».

La página guarda una decisión por pregunta en su colección "decisiones": {k: id, estado: "aprobada" | "rechazada" |
"", comentario, fecha}. Claude las descarga (db_list del artifact) a un archivo JSON (lista de esos objetos, o una
línea JSON por decisión) y este script las aplica a items.json:
  - aprobada  -> revision = {estado: "aprobado", fecha, obs}
  - rechazada -> revision = {estado: "rechazado", fecha, obs: comentario} (la vista previa y las guías no la usan)
  - solo comentario -> sigue "pendiente", con el comentario en obs, para corregirla
Solo toca preguntas que estén pendientes; lo ya aprobado no se cambia (huellas, regla 13).

Uso (desde la raíz):  python3 herramientas/aprobacion/aplicar_revision.py decisiones.json [--simular]"""
import glob
import json
import os
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def leer(ruta):
    t = open(ruta, encoding="utf-8").read().strip()
    try:
        d = json.loads(t)
        lista = d if isinstance(d, list) else list(d.values())
    except json.JSONDecodeError:
        lista = [json.loads(x) for x in t.splitlines() if x.strip()]
    return {x["k"]: x for x in (y.get("data", y) for y in lista) if isinstance(x, dict) and x.get("k")}


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    dec, simular = leer(sys.argv[1]), "--simular" in sys.argv
    cuenta = {"aprobado": 0, "rechazado": 0, "comentario": 0}
    for f in sorted(glob.glob(os.path.join(RAIZ, "contenido", "*", "*", "*", "items.json"))):
        d = json.load(open(f, encoding="utf-8"))
        cambio = False
        for it in d["items"]:
            x = dec.get(it["id"])
            rev = it.get("revision") or {}
            if not x or rev.get("estado") != "pendiente":
                continue
            fecha = (x.get("fecha") or "")[:10]
            com = (x.get("comentario") or "").strip()
            if x.get("estado") == "aprobada":
                it["revision"] = {"estado": "aprobado", "fecha": fecha,
                                  "obs": "Aprobada por el docente en la página de revisión." + (f" Comentario: {com}" if com else "")}
                cuenta["aprobado"] += 1
            elif x.get("estado") == "rechazada":
                it["revision"] = {"estado": "rechazado", "fecha": fecha, "obs": com or "Rechazada por el docente."}
                cuenta["rechazado"] += 1
            elif com:
                it["revision"] = dict(rev, obs=f"Comentario del docente: {com}")
                cuenta["comentario"] += 1
            else:
                continue
            cambio = True
        if cambio and not simular:
            json.dump(d, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
            open(f, "a", encoding="utf-8").write("\n")
    print(("(simulación) " if simular else "") + f"{cuenta['aprobado']} aprobadas, {cuenta['rechazado']} rechazadas, "
          f"{cuenta['comentario']} con comentario para corregir")


if __name__ == "__main__":
    main()
