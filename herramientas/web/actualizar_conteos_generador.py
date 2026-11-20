"""Actualiza los conteos del diseñador de guías (web/prototipo) a partir de los datos de contenido/.

Por cada subtema recalcula B, M, A (ejercicios.json) y sm, vf, tp (items.json) en catalogo.json, y vuelve a
incrustar el catálogo en generador.html (la plantilla con __CATALOGO__ ya reemplazado). No toca nada más.

Uso (desde la raíz): python3 herramientas/web/actualizar_conteos_generador.py
"""
import collections
import glob
import json
import os
import re

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PROTO = os.path.join(RAIZ, "web", "prototipo")
SIGLA = {"seleccion_multiple": "sm", "verdadero_falso": "vf", "terminos_pareados": "tp"}


def conteos():
    cnt = collections.defaultdict(collections.Counter)
    for f in glob.glob(os.path.join(RAIZ, "contenido", "*", "*", "*", "items.json")):
        for i in json.load(open(f, encoding="utf-8"))["items"]:
            cnt[i["subtema"]][SIGLA[i["tipo"]]] += 1
    for f in glob.glob(os.path.join(RAIZ, "contenido", "*", "*", "*", "ejercicios.json")):
        for e in json.load(open(f, encoding="utf-8"))["ejercicios"]:
            cnt[e["subtema"]][e["dificultad"]] += 1
    return cnt


def main():
    ruta_cat = os.path.join(PROTO, "catalogo.json")
    cat = json.load(open(ruta_cat, encoding="utf-8"))
    cnt = conteos()
    cambios = []
    for c in cat:
        for s in c["s"]:
            for k in ("B", "M", "A", "sm", "vf", "tp"):
                nuevo = cnt[s["id"]][k]
                if s.get(k) != nuevo:
                    cambios.append(f"{s['id']} {k}: {s.get(k)} -> {nuevo}")
                    s[k] = nuevo
    texto = json.dumps(cat, ensure_ascii=False, separators=(",", ":"))
    with open(ruta_cat, "w", encoding="utf-8") as f:
        f.write(texto)
    ruta_html = os.path.join(PROTO, "generador.html")
    html = open(ruta_html, encoding="utf-8").read()
    html, n = re.subn(r"^const CAT = .*;$", lambda m: f"const CAT = {texto};", html, count=1, flags=re.M)
    assert n == 1, "no se encontró la línea const CAT en generador.html"
    with open(ruta_html, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"{len(cambios)} conteos actualizados")
    for x in cambios:
        print("  " + x)


if __name__ == "__main__":
    main()
