"""aplicar_auditoria.py · Aplica las correcciones de la revisión fina que el docente aprobó.

Entrada:
- salida/revision/auditoria.json (lo arma auditoria_fina.py);
- un JSON con las decisiones de la página «Correcciones propuestas»: lista de {k: "grupo|ID", estado: "aplicar"|"no"}.

Para cada propuesta con estado «aplicar»:
- «corregir»: cambia los campos propuestos, solo si el texto actual sigue igual al que vio el docente;
- «rechazar»: deja revision.estado en «rechazado» (el registro queda en el banco, pero no entra en guías, app ni juegos).
En ambos casos anota en revision.obs qué se hizo y la fecha.

Al terminar lista los códigos cuyo texto cambió: esas huellas hay que liberarlas (lo hace el docente) con
    python3 herramientas/huellas.py --liberar ID ...

Uso: python3 herramientas/aprobacion/aplicar_auditoria.py decisiones.json [--prueba]"""
import collections
import datetime
import json
import os
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    prueba = "--prueba" in sys.argv
    props = {f"{p['grupo']}|{p['k']}": p for p in json.load(open(os.path.join(RAIZ, "salida", "revision", "auditoria.json"), encoding="utf-8"))}
    dec = json.load(open(sys.argv[1], encoding="utf-8"))
    dec = dec.values() if isinstance(dec, dict) else dec
    elegidas = [props[d["k"]] for d in dec if d.get("estado") == "aplicar" and d.get("k") in props]
    hoy = datetime.date.today().isoformat()
    por_archivo = collections.defaultdict(list)
    for p in elegidas:
        por_archivo[p["archivo"]].append(p)
    cambiados, rechazados, saltados = set(), set(), []
    for arch, ps in por_archivo.items():
        f = os.path.join(RAIZ, arch)
        d = json.load(open(f, encoding="utf-8"))
        L = d.get("items") or d.get("ejercicios")
        idx = {r["id"]: r for r in L}
        for p in ps:
            r = idx.get(p["k"])
            if r is None:
                saltados.append((p["k"], "no existe"))
                continue
            rev = r.setdefault("revision", {"estado": "pendiente", "fecha": "", "obs": ""})
            if p["accion"] == "rechazar":
                rev.update(estado="rechazado", fecha=hoy, obs=f"Rechazada en la revisión fina: {p['problema']}")
                rechazados.add(p["k"])
                continue
            ok = all((r.get(c) or "") == (a or "") for c, (a, _) in p["cambios"].items())
            if not ok:
                saltados.append((p["k"], "el texto cambió desde la propuesta"))
                continue
            for c, (_, b) in p["cambios"].items():
                r[c] = b
            nota = f"Corregida en la revisión fina ({hoy}): {p['problema']}"
            rev["obs"] = (rev.get("obs", "") + " " + nota).strip()
            cambiados.add(p["k"])
        if not prueba:
            with open(f, "w", encoding="utf-8") as fh:
                json.dump(d, fh, ensure_ascii=False, indent=1)
                fh.write("\n")
    print(f"{len(cambiados)} registros corregidos, {len(rechazados)} rechazados, {len(saltados)} saltados"
          + (" (prueba: no se escribió nada)" if prueba else ""))
    for k, motivo in saltados:
        print(f"  saltado {k}: {motivo}")
    if cambiados:
        print("\nHuellas que hay que liberar (lo corre el docente):")
        print("python3 herramientas/huellas.py --liberar " + " ".join(sorted(cambiados)))


if __name__ == "__main__":
    main()
