"""revision.py · Lista de revisión del docente y aplicación de sus decisiones (mejora 1, 08-12-2026).

Los errores de las guías los seguía encontrando el docente al leerlas. Este script ordena lo que falta revisar
para que lo más riesgoso se revise primero, y después aplica al banco lo que el docente decidió.

Prioridad (1 = revisar primero):
  1. preguntas pendientes con figura hechas por las fábricas nuevas (figuras_ejercicios, graficos_complemento,
     fcuad_tabla_oferta) o con una figura que revisar_graficos.py marca: son las que más errores han tenido;
  2. preguntas de alternativas pendientes: el estudiante las contesta sin ver el desarrollo;
  3. el resto de lo pendiente.

Uso (desde la raíz):
  python3 herramientas/revision.py --exportar 1M 2M        → salida/revision/revision_1M_2M.csv
  python3 herramientas/revision.py --aplicar archivo.csv   → aplica las columnas «decision» (aprobado, rechazado o
                                                             vacío) y «observacion»; las huellas de lo aprobado se
                                                             congelan después con herramientas/huellas.py
Después de aplicar: python3 herramientas/validar.py
"""
import csv
import datetime
import glob
import json
import os
import re
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "herramientas"))

NUEVAS = {"figuras_ejercicios", "graficos_complemento", "fcuad_tabla_oferta"}
COLUMNAS = ["prioridad", "motivo", "id", "nivel", "contenido", "tematica", "tipo", "dificultad", "instruccion",
            "enunciado", "alternativas", "respuesta", "decision", "observacion"]


def _archivos():
    return sorted(glob.glob(os.path.join(RAIZ, "contenido", "*", "*", "*", "ejercicios.json")) +
                  glob.glob(os.path.join(RAIZ, "contenido", "*", "*", "*", "items.json")))


def _limpio(t):
    t = re.sub(r"(?:\\\\)?\[\[fig:([^\]]+)\]\]", lambda m: f" [figura {m.group(1)}] ", str(t or ""))
    return re.sub(r"\s+", " ", t).strip()


def exportar(niveles):
    import armar_guia as A
    import revisar_graficos as RG
    import rutas
    nombres = A.nombres_subtemas()
    malas = set()
    for f in rutas.figuras(".tex"):
        cod = os.path.basename(f)[:-4]
        if niveles and cod[:2] not in niveles:
            continue
        t = open(f, encoding="utf-8", errors="ignore").read()
        if RG.problemas(t) or RG.tamano(cod, t):
            malas.add(cod)
    filas = []
    for f in _archivos():
        d = json.load(open(f, encoding="utf-8"))
        for r in d.get("ejercicios", []) + d.get("items", []):
            if niveles and r["id"][:2] not in niveles:
                continue
            if (r.get("revision") or {}).get("estado", "pendiente") != "pendiente":
                continue
            texto = json.dumps([r.get("enunciado"), r.get("alternativas")], ensure_ascii=False)
            figs = set(re.findall(r"\[\[fig:([^\]]+)\]\]", texto))
            if figs & malas:
                pr, mot = 1, "figura marcada por el revisor de gráficos"
            elif figs and r.get("origen") in NUEVAS:
                pr, mot = 1, "figura de una fábrica nueva"
            elif r.get("alternativas"):
                pr, mot = 2, "alternativas"
            else:
                pr, mot = 3, "desarrollo"
            alts = r.get("alternativas") or []
            if alts:
                resp = f"{r.get('clave', '')}" + (f" · {r.get('justificacion', '')}" if r.get("justificacion") else "")
            else:
                resp = r.get("solucion", "")
            filas.append({"prioridad": pr, "motivo": mot, "id": r["id"], "nivel": r["id"][:2],
                          "contenido": r["subtema"].rsplit("-", 1)[0], "tematica": nombres.get(r["subtema"], r["subtema"]),
                          "tipo": r.get("tipo", "desarrollo"), "dificultad": r.get("dificultad", ""),
                          "instruccion": _limpio(r.get("instruccion", "")), "enunciado": _limpio(r.get("enunciado")),
                          "alternativas": " | ".join(f"{'ABCDE'[k]}) {_limpio(a)}" for k, a in enumerate(alts)),
                          "respuesta": _limpio(resp), "decision": "", "observacion": ""})
    filas.sort(key=lambda x: (x["prioridad"], x["nivel"], x["contenido"], x["id"]))
    out = os.path.join(RAIZ, "salida", "revision")
    os.makedirs(out, exist_ok=True)
    ruta = os.path.join(out, f"revision_{'_'.join(niveles) or 'todo'}.csv")
    with open(ruta, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=COLUMNAS)
        w.writeheader()
        w.writerows(filas)
    por = {p: sum(1 for x in filas if x["prioridad"] == p) for p in (1, 2, 3)}
    print(f"{len(filas)} preguntas pendientes → {os.path.relpath(ruta, RAIZ)} (prioridad 1: {por[1]}, 2: {por[2]}, 3: {por[3]})")
    return ruta


def aplicar(ruta):
    dec = {}
    with open(ruta, encoding="utf-8-sig", newline="") as fh:
        for fila in csv.DictReader(fh):
            v = (fila.get("decision") or "").strip().lower()
            if v in ("aprobado", "aprobada", "sí", "si", "ok"):
                dec[fila["id"]] = ("aprobado", fila.get("observacion", ""))
            elif v in ("rechazado", "rechazada", "no"):
                dec[fila["id"]] = ("rechazado", fila.get("observacion", ""))
    hoy = datetime.date.today().isoformat()
    n = 0
    for f in _archivos():
        raw = open(f, encoding="utf-8").read()
        d = json.loads(raw)
        cambio = False
        for r in d.get("ejercicios", []) + d.get("items", []):
            if r["id"] in dec:
                est, obs = dec[r["id"]]
                r["revision"] = {"estado": est, "fecha": hoy, "obs": obs.strip()}
                cambio = True
                n += 1
        if cambio:
            with open(f, "w", encoding="utf-8") as fh:
                json.dump(d, fh, ensure_ascii=False, indent=1 if raw.startswith('{\n "') else 2)
                fh.write("\n")
    print(f"{n} decisiones aplicadas ({sum(1 for v in dec.values() if v[0] == 'aprobado')} aprobadas, "
          f"{sum(1 for v in dec.values() if v[0] == 'rechazado')} rechazadas)")


def main():
    if "--aplicar" in sys.argv:
        aplicar(sys.argv[sys.argv.index("--aplicar") + 1])
    else:
        exportar([a for a in sys.argv[1:] if not a.startswith("-")])


if __name__ == "__main__":
    main()
