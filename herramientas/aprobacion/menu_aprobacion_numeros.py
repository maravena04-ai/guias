"""Menú de aprobación de lo que falta en Números, con el mismo formato que los menús de Álgebra.

Tarjetas: los OA con oa_verificado: false (catálogo de subtemas), las secciones del banco con ejercicios sin
verificar y los ítems de los 18 contenidos (uno por subtema). Las decisiones quedan en la colección "decisiones"
del artifact y se aplican con herramientas/aprobacion/aplicar_aprobacion_numeros.py.

Uso (desde la raíz):  python3 herramientas/aprobacion/menu_aprobacion_numeros.py  -> salida/menu_aprobacion_numeros.html"""
import collections
import json
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # HERRAMIENTAS_EN_PATH: módulos de herramientas/

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from menu_aprobacion_algebra import ACT, web  # noqa: E402
from menu_items_algebra import item_html  # noqa: E402

LEAD = ("Lo que falta aprobar en Números para dejarlo igual que Álgebra: 5 OA con su catálogo de subtemas, las "
        "secciones del banco de 7° Enteros, 7° Divisibilidad y 8° Enteros, y los ítems de los 18 contenidos, una "
        "tarjeta por subtema con la alternativa correcta en color. Usa los filtros de arriba para ver un tipo a la "
        "vez. Comenta solo lo que quieras cambiar y aprueba el resto con el botón «Aprobar las pendientes que se ven».")


def main():
    cat = json.load(open("curriculo/numeros.json", encoding="utf-8"))
    G = []
    for c in cat["contenidos"]:
        doc = json.load(open(os.path.join(c["carpeta"], "ejercicios.json"), encoding="utf-8"))
        items = json.load(open(os.path.join(c["carpeta"], "items.json"), encoding="utf-8"))["items"]
        nom = {s["id"]: s["nombre"] for s in c["subtemas"]}
        ej = doc["ejercicios"]
        if not c.get("oa_verificado"):
            G.append({"id": f"{c['id']}-CAT", "tipo": "catalogo", "contenido": c["id"], "nivel": c["nivel"], "tema": c["titulo"],
                      "titulo": "OA y subtemas", "origen": "ficha", "oa_num": c["oa_numero"], "oa": c["oa_oficial"],
                      "nota": c.get("oa_nota", "") or c.get("nota", ""),
                      "subtemas": [f"{s['nombre']} ({sum(e['subtema'] == s['id'] for e in ej)})" for s in c["subtemas"]],
                      "borrador": "", "ids": []})
        for s in doc["banco"]["secciones"]:
            es = sorted([e for e in ej if e["seccion"] == s["n"]], key=lambda e: "BMA".index(e["dificultad"]))
            if not es or all(e["verificado"] for e in es):
                continue
            G.append({"id": f"{c['id']}-S{s['n']:02d}", "tipo": "seccion", "contenido": c["id"], "nivel": c["nivel"],
                      "tema": c["titulo"], "seccion": s["n"], "titulo": web(s["titulo"]), "origen": "ficha",
                      "actividad": ACT.get(s.get("actividad"), "Práctica"),
                      "subtemas": sorted({nom.get(e["subtema"], e["subtema"]) for e in es}),
                      "borrador": s["instruccion"], "dif": {d: sum(e["dificultad"] == d for e in es) for d in "BMA"},
                      "ejercicios": [[e["dificultad"], web(e["enunciado"]), web(e["solucion"])] for e in es],
                      "ids": [e["id"] for e in es]})
        por = collections.defaultdict(list)
        for i in items:
            por[i["subtema"]].append(i)
        for s in c["subtemas"]:
            its = sorted(por.get(s["id"], []), key=lambda i: ("BMA".index(i["dificultad"]), i["id"]))
            if not its or all(i.get("verificado") for i in its):
                continue
            G.append({"id": f"IT-{s['id']}", "tipo": "items", "contenido": c["id"], "nivel": c["nivel"], "tema": c["titulo"],
                      "titulo": "Ítems · " + web(s["nombre"]), "origen": "nueva", "n": len(its),
                      "dif": {d: sum(i["dificultad"] == d for i in its) for d in "BMA"}, "nuevos": 0,
                      "html": "".join(item_html(i) for i in its), "borrador": "", "ids": [i["id"] for i in its]})
    plantilla = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "menu_aprobacion_plantilla.html"), encoding="utf-8").read()
    datos = json.dumps(G, ensure_ascii=False).replace("</", "<\\/")
    pagina = (plantilla.replace("__NOMBRE__", "Aprobación de Números").replace("__TITULO__", "Aprobación de Números · lo que falta")
              .replace("__LEAD__", LEAD).replace("__DATOS__", datos)
              .replace('[["todas", "Todo"], ["ficha", "De las fichas"], ["nueva", "Nuevas"]]',
                       '[["todas", "Todo"], ["ficha", "OA y secciones del banco"], ["nueva", "Ítems"]]'))
    os.makedirs("salida", exist_ok=True)
    ruta = "salida/menu_aprobacion_numeros.html"
    open(ruta, "w", encoding="utf-8").write(pagina)
    t = collections.Counter(g["tipo"] for g in G)
    print(ruta, len(G), "tarjetas", dict(t), sum(g.get("n", 0) for g in G), "ítems", os.path.getsize(ruta) // 1024, "KB")


if __name__ == "__main__":
    main()
