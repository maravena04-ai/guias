"""Actualiza los conteos del diseñador de guías (web/prototipo) a partir de los datos de contenido/.

Por cada subtema recalcula B, M, A y pr (problemas: rutinarios, no rutinarios y desafíos) de ejercicios.json y
sm, vf, tp de items.json en catalogo.json. Luego arma generador.html desde generador_plantilla.html: reemplaza
__CATALOGO__ por el catálogo y __PREVIAS__ por las imágenes de muestra que ya tenía generador.html.

Uso (desde la raíz): python3 herramientas/web/actualizar_conteos_generador.py
"""
import collections
import glob
import json
import os
import re

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PROTO = os.path.join(RAIZ, "web", "prototipo")
PROBLEMAS = {"problema_rutinario", "problema_no_rutinario", "desafio"}
SIGLA = {"seleccion_multiple": "sm", "verdadero_falso": "vf", "terminos_pareados": "tp"}


def conteos():
    cnt = collections.defaultdict(collections.Counter)
    for f in glob.glob(os.path.join(RAIZ, "contenido", "*", "*", "*", "items.json")):
        for i in json.load(open(f, encoding="utf-8"))["items"]:
            cnt[i["subtema"]][SIGLA[i["tipo"]]] += 1
    for f in glob.glob(os.path.join(RAIZ, "contenido", "*", "*", "*", "ejercicios.json")):
        for e in json.load(open(f, encoding="utf-8"))["ejercicios"]:
            cnt[e["subtema"]][e["dificultad"]] += 1
            cnt[e["subtema"]]["pr"] += e.get("actividad") in PROBLEMAS
    return cnt


def main():
    ruta_cat = os.path.join(PROTO, "catalogo.json")
    cat = json.load(open(ruta_cat, encoding="utf-8"))
    cnt = conteos()
    cambios = []
    for c in cat:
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
