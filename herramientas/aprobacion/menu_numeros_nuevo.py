"""Menú de aprobación de lo nuevo en Números (completar Números como Álgebra).

Tres tipos de tarjeta, con el mismo formato que los menús de Álgebra:
- Teoría: un bloque por subtema que completó herramientas/fabricas/numeros_teoria_complemento.py, con lo nuevo marcado.
- Banco: las secciones nuevas de la ampliación (herramientas/fabricas/numeros_ampliacion.py), con sus ejercicios.
- Ítems: los ítems de dificultad baja que agregó herramientas/fabricas/numeros_items_complemento.py, uno por subtema.
Solo entra lo que no está verificado. Las decisiones quedan en la colección "decisiones" del artifact y se aplican con
herramientas/aprobacion/aplicar_aprobacion_numeros.py curriculo/aprobaciones/numeros_nuevo.json.

Uso (desde la raíz):  python3 herramientas/aprobacion/menu_numeros_nuevo.py  -> salida/menu_numeros_nuevo.html"""
import collections
import json
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # HERRAMIENTAS_EN_PATH: módulos de herramientas/

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from menu_aprobacion_algebra import ACT, web  # noqa: E402
from menu_items_algebra import item_html  # noqa: E402
from menu_teoria_algebra import NOMBRES, lineas  # noqa: E402

LEAD = ("Solo lo nuevo de Números, para dejarlo igual que Álgebra: la teoría que completé (definiciones, recuadros y "
        "segundos ejemplos), las secciones nuevas del banco para llegar a 210 ejercicios por contenido y los ítems de "
        "dificultad baja que equilibran la mezcla. Usa los filtros de arriba para ver un tipo a la vez. Comenta solo lo "
        "que quieras cambiar y aprueba el resto con el botón «Aprobar las pendientes que se ven».")


def resol(e):
    if e.get("pasos"):
        return " ".join(f"{k}. {web(p)}" for k, p in enumerate(e["pasos"], 1))
    return web(e.get("resolucion", ""))


def main():
    cat = json.load(open("curriculo/numeros.json", encoding="utf-8"))
    G = []
    for c in cat["contenidos"]:
        nom = {s["id"]: s["nombre"] for s in c["subtemas"]}
        base = {"contenido": c["id"], "nivel": c["nivel"], "tema": c["titulo"], "borrador": ""}
        teo = json.load(open(os.path.join(c["carpeta"], "teoria.json"), encoding="utf-8"))
        for b in teo["bloques"]:
            ag = b.get("complemento")
            if not ag:
                continue
            caja = None
            if b.get("definicion"):
                caja = {"titulo": "Definición", "lineas": lineas(b["definicion"]), "nuevo": "definicion" in ag}
            elif b.get("recuadro"):
                caja = {"titulo": b["recuadro"]["titulo"], "lineas": lineas(b["recuadro"]["contenido"]), "nuevo": "recuadro" in ag}
            ej = [[web(e["enunciado"]), resol(e), e.get("origen") == "complemento", False] for e in b["ejemplos"]]
            G.append({**base, "id": b["subtema"], "tipo": "teoria", "titulo": web(b["titulo"]), "sub": nom.get(b["subtema"], ""),
                      "origen": "teoria", "agregado": [NOMBRES[k] + ("s" if k == "ejemplos" and sum(x[2] for x in ej) > 1 else "")
                                                       for k in ag],
                      "explicacion": web(b.get("explicacion", "")), "exp_nueva": "explicacion" in ag,
                      "caja": caja, "ejemplos": ej, "ids": []})
        doc = json.load(open(os.path.join(c["carpeta"], "ejercicios.json"), encoding="utf-8"))
        ej = doc["ejercicios"]
        for s in doc["banco"]["secciones"]:
            es = sorted([e for e in ej if e["seccion"] == s["n"] and not e["verificado"]], key=lambda e: "BMA".index(e["dificultad"]))
            if not es:
                continue
            G.append({**base, "id": f"{c['id']}-S{s['n']:02d}", "tipo": "seccion", "seccion": s["n"], "titulo": web(s["titulo"]),
                      "origen": "banco", "actividad": ACT.get(s.get("actividad"), "Práctica"),
                      "subtemas": sorted({nom.get(e["subtema"], e["subtema"]) for e in es}),
                      "borrador": s["instruccion"], "dif": {d: sum(e["dificultad"] == d for e in es) for d in "BMA"},
                      "ejercicios": [[e["dificultad"], web(e["enunciado"]), web(e["solucion"])] for e in es],
                      "ids": [e["id"] for e in es]})
        items = json.load(open(os.path.join(c["carpeta"], "items.json"), encoding="utf-8"))["items"]
        por = collections.defaultdict(list)
        for i in items:
            if not i.get("verificado"):
                por[i["subtema"]].append(i)
        for s in c["subtemas"]:
            its = sorted(por.get(s["id"], []), key=lambda i: ("BMA".index(i["dificultad"]), i["id"]))
            if not its:
                continue
            G.append({**base, "id": f"IT-{s['id']}", "tipo": "items", "titulo": "Ítems · " + web(s["nombre"]), "origen": "items",
                      "n": len(its), "dif": {d: sum(i["dificultad"] == d for i in its) for d in "BMA"}, "nuevos": len(its),
                      "html": "".join(item_html(i) for i in its), "ids": [i["id"] for i in its]})
    plantilla = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "menu_aprobacion_plantilla.html"), encoding="utf-8").read()
    datos = json.dumps(G, ensure_ascii=False).replace("</", "<\\/")
    ori = '[["todas", "Todo"], ["ficha", "De las fichas"], ["nueva", "Nuevas"]]'
    assert ori in plantilla
    pagina = (plantilla.replace("__NOMBRE__", "Números: lo nuevo").replace("__TITULO__", "Números · lo nuevo para aprobar")
              .replace("__LEAD__", LEAD).replace("__DATOS__", datos)
              .replace(ori, '[["todas", "Todo"], ["teoria", "Teoría"], ["banco", "Banco"], ["items", "Ítems"]]'))
    os.makedirs("salida", exist_ok=True)
    ruta = "salida/menu_numeros_nuevo.html"
    open(ruta, "w", encoding="utf-8").write(pagina)
    t = collections.Counter(g["tipo"] for g in G)
    print(ruta, len(G), "tarjetas", dict(t), sum(len(g["ids"]) for g in G if g["tipo"] == "seccion"), "ejercicios",
          sum(g.get("n", 0) for g in G), "ítems", os.path.getsize(ruta) // 1024, "KB")


if __name__ == "__main__":
    main()
