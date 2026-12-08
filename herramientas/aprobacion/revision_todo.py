"""revision_todo.py · Datos de la página «Revisión de preguntas» con TODO lo que el docente debe revisar (06-12-2026).

Amplía revision_preguntas.py. Una tarjeta por cosa que espera el visto bueno del docente, en cinco secciones:

  Preguntas     ítems de items.json con revision.estado = "pendiente" (incluye las nuevas de Modelar y Argumentar)
  Ejercicios    ejercicios de ejercicios.json con revision.estado = "pendiente"
  Definiciones  la frase que define cada fórmula y la lectura de sus símbolos (lecturas_formulas.json)
  Dificultad    preguntas y ejercicios a los que dificultad.py les cambió el nivel (con el nivel anterior)
  Habilidades   un resumen por contenido de la habilidad revisada por criterio (habilidades.py)

Cada tarjeta lleva "sec" y una clave "k" única: el id para preguntas y ejercicios, "DEF|<clave>", "DIF|<id>" y
"HAB|<contenido>" para el resto. La página guarda las decisiones en su colección "decisiones"; aplicar_todo.py las
pasa al banco.

Uso (desde la raíz):  python3 herramientas/aprobacion/revision_todo.py
  -> salida/revision/plantillas.json y salida/revision/figuras/<contenido>.json"""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_H = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)).split(_os.sep + "herramientas")[0], "herramientas")
if _H not in _sys.path:
    _sys.path.append(_H)
import rutas  # noqa: E402  (dónde vive cada figura: carpeta figuras/ de su unidad)
import base64
import collections
import glob
import json
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from revision_preguntas import DEST, EJE, FIG, NIV, ORDEN_NIV, RAIZ, catalogo, tarjeta, texto  # noqa: E402

DIF = {"B": "Básica", "M": "Media", "A": "Avanzada"}
ORIGEN_EJ = {"modelar_argumentar": "Modelar y argumentar (nuevo)", "figuras_ejercicios": "Con figura (nuevo, 07-12-2026)", "ampliacion": "Ampliación", "variedad": "Variedad",
             "completar": "Completar", "equilibrar": "Equilibrar"}
SECS = ["Preguntas", "Ejercicios", "Definiciones", "Dificultad", "Habilidades"]


def base_tarjeta(cod, nom, k, sec):
    return {"k": k, "sec": sec, "cod": cod, "niv": NIV.get(cod[:2], cod[:2]), "eje": EJE.get(cod.split("-")[1], ""),
            "tema": nom.get(cod, cod), "n": 1}


def grupo_def(v):
    """Definiciones iguales (misma fórmula, frase y lectura) se revisan juntas; aplicar_todo.py usa la misma firma."""
    return json.dumps([v.get("formula"), v.get("concepto"), v.get("lectura")], ensure_ascii=False)


def corto(t, n=220):
    t = texto(t)
    t = FIG.sub(" ", t).strip()
    return t if len(t) <= n else t[:n].rsplit(" ", 1)[0] + "…"


def main():
    os.makedirs(DEST, exist_ok=True)
    nom = catalogo()
    out, figs = [], {}

    def figura(c):
        if c.get("fig") and c["fig"] not in figs:
            ruta = rutas.figura(c["fig"], ".svg")
            if os.path.exists(ruta):
                figs[c["fig"]] = base64.b64encode(open(ruta, "rb").read()).decode()

    hab_por = collections.defaultdict(lambda: collections.defaultdict(list))
    for f in sorted(glob.glob(os.path.join(RAIZ, "contenido", "*", "*", "*", "items.json"))):
        d = json.load(open(f, encoding="utf-8"))
        cod = d["contenido"]
        de = json.load(open(os.path.join(os.path.dirname(f), "ejercicios.json"), encoding="utf-8"))
        # 1. preguntas pendientes
        for it in d["items"]:
            hab_por[cod][it.get("habilidad")].append(it)
            if (it.get("revision") or {}).get("estado") == "pendiente":
                c = tarjeta(it, cod, nom)
                c["sec"] = "Preguntas"
                c["nuevo"] = it.get("origen") == "modelar_argumentar"
                if c["nuevo"]:
                    c["ej"] = "Modelar y argumentar (nuevo) · " + it["id"]
                out.append(c)
                figura(c)
        # 2. ejercicios pendientes
        for e in de["ejercicios"]:
            if (e.get("revision") or {}).get("estado") != "pendiente":
                continue
            c = base_tarjeta(cod, nom, e["id"], "Ejercicios")
            en = texto(e["enunciado"])
            fs = FIG.findall(en)
            c.update({"sub": nom.get(e.get("subtema"), e.get("subtema")), "dif": e.get("dificultad"), "hab": e.get("habilidad"),
                      "ins": texto(e.get("instruccion", "")), "en": FIG.sub(" ", en).strip(), "sol": texto(e.get("solucion", "")),
                      "fig": fs[0] if fs else None, "tipo": "Ejercicio", "nuevo": e.get("origen") == "modelar_argumentar",
                      "fn": e.get("origen") == "figuras_ejercicios",
                      "ej": ORIGEN_EJ.get(e.get("origen") if isinstance(e.get("origen"), str) else "", "Banco") + " · " + e["id"]})
            out.append(c)
            figura(c)
        # 4. cambios de dificultad
        for reg, tipo in [(x, "Pregunta") for x in d["items"]] + [(x, "Ejercicio") for x in de["ejercicios"]]:
            rv = reg.get("dificultad_revision") or {}
            if rv.get("estado") != "revisada":
                continue
            c = base_tarjeta(cod, nom, "DIF|" + reg["id"], "Dificultad")
            c.update({"sub": nom.get(reg.get("subtema"), reg.get("subtema")), "tipo": tipo, "en": corto(reg["enunciado"]),
                      "antes": DIF.get(rv.get("anterior"), rv.get("anterior")), "ahora": DIF.get(reg["dificultad"], reg["dificultad"]),
                      "ej": reg["id"]})
            out.append(c)
    # 3. definiciones de las fórmulas
    lect = json.load(open(os.path.join(RAIZ, "herramientas", "fabricas", "habilidades", "lecturas_formulas.json"), encoding="utf-8"))
    vistos_def = set()
    for k, v in lect.items():
        if (v.get("revision") or {}).get("estado") in ("aprobado", "rechazado"):
            continue
        firma = grupo_def(v)
        if firma in vistos_def:  # la misma definición en dos lugares (recuadro y «En resumen»): una sola tarjeta
            continue
        vistos_def.add(firma)
        sub = k.split("|")[0]
        cod = "-".join(sub.split("-")[:3])
        c = base_tarjeta(cod, nom, "DEF|" + k, "Definiciones")
        c.update({"sub": nom.get(sub, sub), "tit": texto(v.get("titulo", "")), "con": texto(v.get("concepto", "")),
                  "formula": v.get("formula", ""), "lec": [texto(x) for x in v.get("lectura") or []], "ej": k})
        out.append(c)
    # 5. habilidades por contenido
    r = random.Random(7)
    for cod, por in hab_por.items():
        if all(x.get("habilidad_verificada") for v in por.values() for x in v):
            continue  # el docente ya confirmó la habilidad de todo el contenido
        c = base_tarjeta(cod, nom, "HAB|" + cod, "Habilidades")
        tot = sum(len(v) for v in por.values())
        cambios = sum(1 for v in por.values() for x in v if "anterior" in (x.get("habilidad_revision") or {}))
        c["cuentas"] = [[h, len(por[h])] for h in ("Resolver problemas", "Representar", "Modelar", "Argumentar") if por.get(h)]
        c["ejemplos"] = [[h, corto(x["enunciado"], 160)] for h in ("Resolver problemas", "Representar", "Modelar", "Argumentar")
                         for x in r.sample(por.get(h, []), min(2, len(por.get(h, []))))]
        c["en"] = f"{tot} preguntas de alternativas; a {cambios} se les corrigió la habilidad."
        c["ej"] = cod
        out.append(c)
    orden_sec = {s: i for i, s in enumerate(SECS)}
    out.sort(key=lambda c: (orden_sec[c["sec"]], not c.get("doc"), ORDEN_NIV.index(c["cod"][:2]) if c["cod"][:2] in ORDEN_NIV else 9,
                            c["cod"], c["k"]))
    json.dump(out, open(os.path.join(DEST, "plantillas.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    os.makedirs(os.path.join(DEST, "figuras"), exist_ok=True)
    por_cont = {}
    for c in out:
        if c.get("fig") in figs:
            por_cont.setdefault(c["cod"], {})[c["fig"]] = figs[c["fig"]]
    for cod, fs in por_cont.items():
        json.dump(fs, open(os.path.join(DEST, "figuras", cod + ".json"), "w", encoding="utf-8"), separators=(",", ":"))
    cuenta = collections.Counter(c["sec"] for c in out)
    print(", ".join(f"{s}: {cuenta[s]}" for s in SECS), f"· {len(figs)} figuras -> salida/revision/")


if __name__ == "__main__":
    main()
