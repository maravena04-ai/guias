"""instrucciones.py · Revisión de instrucciones del banco de desarrollo (regla 25 de docs/REGLAS_GUIAS.md).

Revisión del 03-12-2026 (pedido del docente: «instrucciones raras o fuera de contexto»). Una instrucción debe decir
qué hacer y calzar con todos los ejercicios de su grupo. Muchas eran solo una fórmula o una pista de teoría
(«El eje es la simetral de…», «$V=A_B\\cdot h$»), y en otras el verbo no calzaba con lo que preguntan los ejercicios.

Las propuestas están en instrucciones_propuestas.json (una por grupo: contenido + instrucción actual), redactadas a
mano mirando los ejercicios de cada grupo:
  r3_instruccion  la instrucción era una fórmula o una pista, no una tarea;
  r3_calce        la instrucción no calzaba con los ejercicios del grupo.
La pista útil se conserva dentro de la nueva instrucción («Calcula … usando …», «Recuerda: …»).

Uso:
  python3 herramientas/aprobacion/instrucciones.py --pagina
      arma salida/revision/instrucciones.json para la página «Correcciones propuestas» (grupo|k por propuesta).
  python3 herramientas/aprobacion/instrucciones.py --aplicar decisiones.json [--prueba]
      aplica las propuestas que el docente aprobó (estado «aplicar» o «editar», con su texto en valores.instruccion),
      solo en los ejercicios cuya instrucción sigue igual a la que vio, y lista las huellas que hay que liberar.
"""
import datetime
import glob
import hashlib
import json
import os
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PROP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "instrucciones_propuestas.json")
PROBLEMA = {"r3_instruccion": "La instrucción es una fórmula o una pista, no dice qué hacer.",
            "r3_calce": "La instrucción no calza con lo que piden los ejercicios del grupo."}


def clave(p):
    """Identificador estable de una propuesta: contenido + huella corta de la instrucción actual."""
    return p["cont"] + "-I" + hashlib.sha1(p["antes"].encode("utf-8")).hexdigest()[:8]


def pagina():
    props = json.load(open(PROP, encoding="utf-8"))
    out = []
    for p in props:
        muestra = "\\\\".join(f"{k}. {m}" for k, m in enumerate(p["muestra"], 1))
        out.append({"k": clave(p), "grupo": p["grupo"], "archivo": "", "accion": "corregir",
                    "problema": f"{PROBLEMA[p['grupo']]} La usan {len(p['ids'])} ejercicios de {p['cont']}.",
                    "enunciado": f"Ejemplos del grupo:\\\\{muestra}", "alternativas": None, "clave": None,
                    "solucion": None, "cambios": {"instruccion": [p["antes"], p["despues"]]}})
    os.makedirs(os.path.join(RAIZ, "salida", "revision"), exist_ok=True)
    dest = os.path.join(RAIZ, "salida", "revision", "instrucciones.json")
    json.dump(out, open(dest, "w", encoding="utf-8"), ensure_ascii=False)
    print(f"{len(out)} propuestas → {os.path.relpath(dest, RAIZ)}")


def aplicar(archivo, prueba):
    props = {clave(p): p for p in json.load(open(PROP, encoding="utf-8"))}
    dec = json.load(open(archivo, encoding="utf-8"))
    dec = dec.values() if isinstance(dec, dict) else dec
    nuevas = {}
    for d in dec:
        k = str(d.get("k", "")).split("|")[-1]
        p = props.get(k)
        if not p or d.get("estado") not in ("aplicar", "editar"):
            continue
        texto = (d.get("valores") or {}).get("instruccion") if d["estado"] == "editar" else None
        nuevas[k] = (p, texto or p["despues"])
    hoy = datetime.date.today().isoformat()
    por_id = {i: (p, t) for p, t in nuevas.values() for i in p["ids"]}
    cambiados, saltados = [], []
    for f in sorted(glob.glob(os.path.join(RAIZ, "contenido", "*", "*", "*", "ejercicios.json"))):
        d = json.load(open(f, encoding="utf-8"))
        L = d["ejercicios"] if isinstance(d, dict) else d
        toco = False
        for e in L:
            if e["id"] not in por_id:
                continue
            p, texto = por_id[e["id"]]
            if (e.get("instruccion") or "") != p["antes"]:
                saltados.append(e["id"])
                continue
            e["instruccion"] = texto
            rev = e.setdefault("revision", {"estado": "pendiente", "fecha": "", "obs": ""})
            rev["obs"] = (rev.get("obs", "") + f" Instrucción reescrita en la revisión de instrucciones ({hoy}).").strip()
            cambiados.append(e["id"])
            toco = True
        if toco and not prueba:
            with open(f, "w", encoding="utf-8") as fh:
                json.dump(d, fh, ensure_ascii=False, indent=1)
                fh.write("\n")
    print(f"{len(nuevas)} instrucciones aprobadas; {len(cambiados)} ejercicios cambiados, {len(saltados)} saltados"
          + (" (prueba: no se escribió nada)" if prueba else ""))
    if saltados:
        print("  saltados (la instrucción cambió desde la propuesta): " + " ".join(saltados[:20]) + (" …" if len(saltados) > 20 else ""))
    if cambiados and not prueba:
        lista = os.path.join(RAIZ, "salida", "revision", "instrucciones_liberar.txt")
        open(lista, "w").write(" ".join(cambiados) + "\n")
        print(f"Huellas que hay que liberar: {len(cambiados)} códigos en {os.path.relpath(lista, RAIZ)}")


if __name__ == "__main__":
    if "--pagina" in sys.argv:
        pagina()
    elif "--aplicar" in sys.argv and len(sys.argv) > sys.argv.index("--aplicar") + 1:
        aplicar(sys.argv[sys.argv.index("--aplicar") + 1], "--prueba" in sys.argv)
    else:
        sys.exit(__doc__)
