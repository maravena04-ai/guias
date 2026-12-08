"""aplicar_todo.py · Pasa al banco las decisiones de la página «Revisión de todo lo pendiente» (06-12-2026).

Las decisiones vienen de la colección "decisiones" del artifact (Claude las descarga con db_list a un archivo JSON:
una lista de objetos o una línea JSON por decisión). Cada una es {k, estado: "aprobada" | "rechazada" | "",
comentario, fecha}. Según la clave:

  <id de ítem>        items.json: revision aprobado / rechazado / comentario en obs (igual que aplicar_revision.py)
  <id de ejercicio>   ejercicios.json: lo mismo
  DEF|<clave>         lecturas_formulas.json: revision en esa definición y en las idénticas (misma firma)
  DIF|<id>            aprobada: dificultad_revision.estado = "confirmada"; rechazada: vuelve a la dificultad anterior
                      (estado "rechazada"); dificultad.py ya no mueve ninguna de las dos
  HAB|<contenido>     aprobada: habilidad_verificada = true en todo el contenido (habilidades.py ya no la cambia)

Solo cambia lo que está pendiente; lo ya aprobado no se toca.
Uso (desde la raíz):  python3 herramientas/aprobacion/aplicar_todo.py decisiones.json [--simular]"""
import collections
import glob
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from aplicar_revision import leer  # noqa: E402
from revision_todo import grupo_def  # noqa: E402

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def revision(rev, x):
    fecha = (x.get("fecha") or "")[:10]
    com = (x.get("comentario") or "").strip()
    if x.get("estado") == "aprobada":
        return {"estado": "aprobado", "fecha": fecha, "obs": "Aprobada por el docente en la página de revisión." + (f" Comentario: {com}" if com else "")}, "aprobado"
    if x.get("estado") == "rechazada":
        return {"estado": "rechazado", "fecha": fecha, "obs": com or "Rechazada por el docente."}, "rechazado"
    if com:
        return dict(rev, obs=f"Comentario del docente: {com}"), "comentario"
    return None, None


def guardar(p, d, simular):
    if not simular:
        with open(p, "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=1)
            f.write("\n")


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    dec, simular = leer(sys.argv[1]), "--simular" in sys.argv
    cuenta = collections.Counter()
    for p in sorted(glob.glob(os.path.join(RAIZ, "contenido", "*", "*", "*", "*.json"))):
        if not p.endswith(("items.json", "ejercicios.json")):
            continue
        clave = "items" if p.endswith("items.json") else "ejercicios"
        d = json.load(open(p, encoding="utf-8"))
        cod, cambio = d["contenido"], False
        hab = dec.get("HAB|" + cod)
        for r in d[clave]:
            x = dec.get(r["id"])
            if x and (r.get("revision") or {}).get("estado") == "pendiente":
                nueva, tipo = revision(r.get("revision") or {}, x)
                if nueva:
                    r["revision"] = nueva
                    cuenta[f"{clave} {tipo}"] += 1
                    cambio = True
            x = dec.get("DIF|" + r["id"])
            rv = r.get("dificultad_revision") or {}
            if x and rv.get("estado") == "revisada" and x.get("estado"):
                if x["estado"] == "aprobada":
                    r["dificultad_revision"] = dict(rv, estado="confirmada")
                else:
                    r["dificultad"] = rv["anterior"]
                    r["dificultad_revision"] = dict(rv, estado="rechazada", obs=(x.get("comentario") or "").strip())
                cuenta[f"dificultad {x['estado']}"] += 1
                cambio = True
            if hab and hab.get("estado") == "aprobada" and clave == "items" and not r.get("habilidad_verificada"):
                r["habilidad_verificada"] = True
                r.setdefault("habilidad_revision", {})["estado"] = "confirmada"
                cuenta["habilidad confirmada"] += 1
                cambio = True
        if hab and hab.get("estado") == "rechazada" and clave == "items":
            cuenta["habilidad rechazada (tema)"] += 1
            print(f"  Habilidades de {cod} rechazadas: {(hab.get('comentario') or '').strip() or 'sin comentario'}")
        if cambio:
            guardar(p, d, simular)
    pl = os.path.join(RAIZ, "herramientas", "fabricas", "habilidades", "lecturas_formulas.json")
    L = json.load(open(pl, encoding="utf-8"))
    firmas = {}
    for k, v in L.items():
        x = dec.get("DEF|" + k)
        if x:
            firmas[grupo_def(v)] = x
    cambio = False
    for k, v in L.items():
        x = firmas.get(grupo_def(v))
        if x and (v.get("revision") or {}).get("estado") not in ("aprobado", "rechazado"):
            nueva, tipo = revision(v.get("revision") or {"estado": "pendiente"}, x)
            if nueva:
                v["revision"] = nueva
                cuenta[f"definiciones {tipo}"] += 1
                cambio = True
    if cambio:
        guardar(pl, L, simular)
    print(("(simulación) " if simular else "") + ", ".join(f"{k}: {n}" for k, n in sorted(cuenta.items())) or "Sin cambios")


if __name__ == "__main__":
    main()
