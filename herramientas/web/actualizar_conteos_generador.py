"""Actualiza los conteos del diseñador de guías (web/prototipo) a partir de los datos de contenido/.

Copia el número y el texto de cada OA desde curriculo/. Por cada subtema recalcula B, M, A y pr (problemas: rutinarios, no rutinarios y desafíos) de ejercicios.json y
sm, vf, tp de items.json en catalogo.json. Luego arma generador.html desde generador_plantilla.html: reemplaza
__CATALOGO__ por el catálogo y __PREVIAS__ por las imágenes de muestra que ya tenía generador.html.

Uso (desde la raíz): python3 herramientas/web/actualizar_conteos_generador.py
"""
import collections
import glob
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from forma import MAX_POR_GRUPO, grupo  # noqa: E402

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PROTO = os.path.join(RAIZ, "web", "prototipo")
PROBLEMAS = {"problema_rutinario", "problema_no_rutinario", "desafio"}
SIGLA = {"seleccion_multiple": "sm", "verdadero_falso": "vf", "terminos_pareados": "tp"}


def conteos():
    """Disponibles por subtema según la regla 30: de cada grupo de casi clones (forma.py) cuentan a lo más 2, porque
    una guía no repite un mismo problema más de 2 veces."""
    grupos = collections.defaultdict(collections.Counter)  # subtema -> (clave, grupo) -> cantidad
    for f in glob.glob(os.path.join(RAIZ, "contenido", "*", "*", "*", "items.json")):
        d = json.load(open(f, encoding="utf-8"))
        for i in d["items"]:
            if (i.get("revision") or {}).get("estado") != "rechazado":
                grupos[i["subtema"]][(SIGLA[i["tipo"]], grupo(d["contenido"], i))] += 1
    for f in glob.glob(os.path.join(RAIZ, "contenido", "*", "*", "*", "ejercicios.json")):
        d = json.load(open(f, encoding="utf-8"))
        for e in d["ejercicios"]:
            if (e.get("revision") or {}).get("estado") != "rechazado":
                g = grupo(d["contenido"], e)
                grupos[e["subtema"]][(e["dificultad"], g)] += 1
                if e.get("actividad") in PROBLEMAS:
                    grupos[e["subtema"]][("pr", g)] += 1
    cnt = collections.defaultdict(collections.Counter)
    for sub, gs in grupos.items():
        for (k, _), n in gs.items():
            cnt[sub][k] += min(MAX_POR_GRUPO, n)
    return cnt


def main():
    ruta_cat = os.path.join(PROTO, "catalogo.json")
    cat = json.load(open(ruta_cat, encoding="utf-8"))
    cnt = conteos()
    cambios = []
    orden_cur = {}  # orden de las temáticas en curriculo/ (el diseñador las muestra en ese orden: regla 42)
    oficial = {}  # número y texto de cada OA desde curriculo/ (el catálogo del diseñador los copia)
    for f in glob.glob(os.path.join(RAIZ, "curriculo", "*.json")):
        try:
            d = json.load(open(f, encoding="utf-8"))
        except (json.JSONDecodeError, UnicodeDecodeError):
            continue
        for cc in (d.get("contenidos", []) if isinstance(d, dict) else []):
            if isinstance(cc, dict) and cc.get("oa_numero"):
                oficial[cc["id"]] = (cc["oa_numero"], cc.get("oa_oficial", ""))
            if isinstance(cc, dict) and cc.get("subtemas"):
                orden_cur[cc["id"]] = [x["id"] for x in cc["subtemas"]]
    for c in cat:
        if c["id"] in oficial and (c.get("oa"), c.get("oat")) != oficial[c["id"]]:
            cambios.append(f"{c['id']} OA: {c.get('oa')} -> {oficial[c['id']][0]}")
            c["oa"], c["oat"] = oficial[c["id"]]
        if c["id"] in orden_cur:
            pos = {x: i for i, x in enumerate(orden_cur[c["id"]])}
            nuevo_orden = sorted(c["s"], key=lambda s_: pos.get(s_["id"], 999))
            if [x["id"] for x in nuevo_orden] != [x["id"] for x in c["s"]]:
                cambios.append(f"{c['id']}: orden de las temáticas")
                c["s"] = nuevo_orden
        for s in c["s"]:
            for k in ("B", "M", "A", "pr", "sm", "vf", "tp"):
                nuevo = cnt[s["id"]][k]
                if s.get(k) != nuevo:
                    cambios.append(f"{s['id']} {k}: {s.get(k)} -> {nuevo}")
                    s[k] = nuevo
    texto = json.dumps(cat, ensure_ascii=False, separators=(",", ":"))
    with open(ruta_cat, "w", encoding="utf-8") as f:
        f.write(texto)
    ruta_html = os.path.join(PROTO, "generador.html")
    previo = open(ruta_html, encoding="utf-8").read()
    m = re.search(r"^const PREV = (.*);$", previo, flags=re.M)
    assert m, "no se encontró const PREV en generador.html"
    plantilla = open(os.path.join(PROTO, "generador_plantilla.html"), encoding="utf-8").read()
    assert plantilla.count("__CATALOGO__") == 1 and plantilla.count("__PREVIAS__") == 1
    html = plantilla.replace("__CATALOGO__", texto).replace("__PREVIAS__", m.group(1))
    with open(ruta_html, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"{len(cambios)} conteos actualizados")
    for x in cambios:
        print("  " + x)


if __name__ == "__main__":
    main()
