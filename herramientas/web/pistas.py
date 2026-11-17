"""pistas.py · Pistas progresivas para la app (etapa 2): dos por sección del banco, tomadas de la teoría.

    pista 1 «Recuerda»: la definición o el recuadro del subtema principal de la sección (si no hay, la primera
                        oración de la explicación).
    pista 2 «Mira un ejemplo»: el primer ejemplo resuelto de ese subtema, con su resolución o sus primeros pasos.

Escribe curriculo/app/pistas.json: {"<contenido>-Snn": {"subtema", "pistas": [{"tipo", "tex"}], "aprobada": bool}}.
Es la fuente editable: al volver a ejecutar solo agrega las secciones que faltan y no pisa lo que ya está (salvo
--rehacer). El texto queda en LaTeX, como el resto de los contenidos; la exportación lo pasa a HTML.

Uso (desde la raíz):  python3 herramientas/web/pistas.py [--rehacer]"""
import collections
import glob
import json
import os
import re
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RUTA = os.path.join(RAIZ, "curriculo", "app", "pistas.json")


def _oracion(t):
    m = re.match(r"(.+?[.:])(\s|$)", t.strip(), flags=re.S)
    return (m.group(1) if m else t).strip()


def _formula(t):
    return "$\\displaystyle " + " \\qquad ".join(x.strip() for x in t.split("\\\\") if x.strip()) + "$" if "\\begin" not in t else f"${t}$"


def pista_idea(b):
    if b.get("definicion"):
        return "Recuerda: " + _formula(b["definicion"])
    if b.get("recuadro"):
        return f"Recuerda ({b['recuadro'].get('titulo', '').strip().rstrip(':')}): " + _formula(b["recuadro"]["contenido"])
    if b.get("recordemos"):
        return "Recuerda: " + _formula(b["recordemos"])
    if b.get("explicacion"):
        return "Recuerda: " + _oracion(b["explicacion"])
    return None


def pista_ejemplo(b):
    for e in b.get("ejemplos", []):
        enun = e.get("enunciado", "").strip()
        if not enun or "[[fig:" in enun:
            continue
        if e.get("pasos"):
            res = " ".join(e["pasos"][:2])
        else:
            res = e.get("resolucion", "").strip()
        return "Mira un ejemplo: " + enun + (("\\\\ " + res) if res else "")
    return None


def generar(rehacer=False):
    previas = {} if rehacer or not os.path.exists(RUTA) else json.load(open(RUTA, encoding="utf-8"))
    out, nuevas = dict(previas), 0
    for eje in ("algebra", "numeros", "geometria", "datos"):
        cat = json.load(open(os.path.join(RAIZ, "curriculo", f"{eje}.json"), encoding="utf-8"))
        for c in cat["contenidos"]:
            teo = json.load(open(os.path.join(RAIZ, c["carpeta"], "teoria.json"), encoding="utf-8"))
            bloques = {b["subtema"]: b for b in teo["bloques"]}
            ej = json.load(open(os.path.join(RAIZ, c["carpeta"], "ejercicios.json"), encoding="utf-8"))
            por = collections.defaultdict(collections.Counter)
            for e in ej["ejercicios"]:
                por[e["seccion"]][e["subtema"]] += 1
            for s in ej["banco"]["secciones"]:
                clave = f"{c['id']}-S{s['n']:02d}"
                if clave in out or not por[s["n"]]:
                    continue
                sub = por[s["n"]].most_common(1)[0][0]
                b = bloques.get(sub)
                if not b:
                    continue
                ps = [p for p in ({"tipo": "idea", "tex": pista_idea(b)}, {"tipo": "ejemplo", "tex": pista_ejemplo(b)}) if p["tex"]]
                out[clave] = {"subtema": sub, "seccion": s["titulo"], "pistas": ps, "aprobada": False}
                nuevas += 1
    os.makedirs(os.path.dirname(RUTA), exist_ok=True)
    with open(RUTA, "w", encoding="utf-8") as f:
        json.dump(dict(sorted(out.items())), f, ensure_ascii=False, indent=1)
    return out, nuevas


if __name__ == "__main__":
    out, nuevas = generar("--rehacer" in sys.argv)
    n = collections.Counter(len(v["pistas"]) for v in out.values())
    print(f"secciones con pistas: {len(out)} (nuevas {nuevas}) · cantidad de pistas por sección: {dict(n)}")
