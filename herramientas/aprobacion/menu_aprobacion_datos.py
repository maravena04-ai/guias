"""Menú de aprobación de Datos y Azar (misma página y misma forma de guardar decisiones que Números y Álgebra).

Una sola página por contenido migrado de curriculo/datos.json, con cuatro tipos de tarjeta:
  - OA y subtemas (catálogo);
  - teoría: una tarjeta por subtema, con la explicación, la figura, el recuadro y los ejemplos;
  - banco: una tarjeta por sección, con la instrucción editable y los ejercicios con su figura y su solución;
  - ítems: una tarjeta por subtema.
Las figuras se muestran desde figuras/<código>.svg (comprimidas dentro de la página). Las secciones de la
ampliación salen como «Nuevas». Las decisiones quedan en la colección "decisiones" del artifact.

Uso (desde la raíz):  python3 herramientas/aprobacion/menu_aprobacion_datos.py [7B-EST-TABL ...]  -> salida/menu_aprobacion_datos.html"""
import collections
import json
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # HERRAMIENTAS_EN_PATH: módulos de herramientas/

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import menu_aprobacion_algebra  # noqa: E402
from menu_aprobacion_algebra import web, ACT  # noqa: E402
from menu_items_algebra import item_html  # noqa: E402
from menu_teoria_algebra import lineas  # noqa: E402

LEAD = ("Datos y Azar (Probabilidad y estadística) al mismo modelo de Números, Álgebra y Geometría: 14 contenidos de 7° básico "
        "a 4° medio. Para cada contenido hay una tarjeta del OA, una por cada bloque de teoría, una por cada sección del banco de "
        "ejercicios y una por cada grupo de ítems. Los gráficos se calculan con los mismos datos del enunciado: el gráfico es el dato. "
        "Marca solo lo que quieres cambiar, con un comentario, y aprueba el resto con el botón «Aprobar las pendientes que se ven». "
        "Las secciones «Nuevas» son las de la ampliación: el filtro de arriba las separa.")


def main():
    cat = json.load(open("curriculo/datos.json", encoding="utf-8"))
    pedir = set(sys.argv[1:])
    menu_aprobacion_algebra.EMPAQUE = {}  # miles de figuras: van comprimidas y se citan con data-fig
    G = []
    for c in cat["contenidos"]:
        if c.get("estado") != "migrado" or (pedir and c["id"] not in pedir):
            continue
        d = c["carpeta"]
        teo = json.load(open(os.path.join(d, "teoria.json"), encoding="utf-8"))
        doc = json.load(open(os.path.join(d, "ejercicios.json"), encoding="utf-8"))
        items = json.load(open(os.path.join(d, "items.json"), encoding="utf-8"))["items"]
        nom = {s["id"]: s["nombre"] for s in c["subtemas"]}
        ej = doc["ejercicios"]
        base = {"contenido": c["id"], "nivel": c["nivel"], "tema": c["titulo"]}
        G.append(dict(base, id=f"{c['id']}-CAT", tipo="catalogo", titulo="OA y subtemas", origen="ficha",
                      oa_num=c["oa_numero"], oa=c["oa_oficial"], nota=c.get("oa_nota", ""),
                      subtemas=[f"{s['nombre']} ({sum(e['subtema'] == s['id'] for e in ej)})" for s in c["subtemas"]],
                      borrador="", ids=[]))
        for b in teo["bloques"]:
            caja = None
            if b.get("definicion"):
                caja = {"titulo": "Definición", "lineas": lineas(b["definicion"]), "nuevo": False}
            elif b.get("recuadro"):
                caja = {"titulo": b["recuadro"]["titulo"], "lineas": lineas(b["recuadro"]["contenido"]), "nuevo": False}
            extra = "".join(f'<div class="expl"><b>¡Importante!</b> {web(x)}</div>' for x in b.get("importante", []))
            extra += "".join(f'<div class="expl"><b>Observación:</b> {web(x)}</div>' for x in b.get("observacion", []))
            fig = f'<div>{web(b["ilustracion"])}</div>' if b.get("ilustracion") else ""
            G.append(dict(base, id=f"{b['subtema']}-T", tipo="teoria", titulo="Teoría: " + web(b["titulo"]),
                          sub=nom.get(b["subtema"], ""), origen="ficha", agregado=[],
                          explicacion=web(b["explicacion"]) + fig + extra, exp_nueva=False, caja=caja,
                          ejemplos=[[web(e["enunciado"]), web(e.get("resolucion", "")), False, False] for e in b["ejemplos"]],
                          borrador="", ids=[]))
        for s in doc["banco"]["secciones"]:
            es = sorted([e for e in ej if e["seccion"] == s["n"]], key=lambda e: "BMA".index(e["dificultad"]))
            if not es:
                continue
            G.append(dict(base, id=f"{c['id']}-S{s['n']:02d}", tipo="seccion", seccion=s["n"], titulo=web(s["titulo"]),
                          origen="nueva" if s.get("origen") == "ampliacion" else "ficha", actividad=ACT[s["actividad"]], subtemas=sorted({nom[e["subtema"]] for e in es}),
                          borrador=s["instruccion"], dif={k: sum(e["dificultad"] == k for e in es) for k in "BMA"},
                          ejercicios=[[e["dificultad"], web(e["enunciado"]), web(e["solucion"])] for e in es],
                          ids=[e["id"] for e in es]))
        por = collections.defaultdict(list)
        for i in items:
            por[i["subtema"]].append(i)
        for s in c["subtemas"]:
            its = sorted(por.get(s["id"], []), key=lambda i: ("BMA".index(i["dificultad"]), i["id"]))
            if its:
                G.append(dict(base, id=f"{s['id']}-I", tipo="items", titulo="Ítems: " + web(s["nombre"]), origen="ficha",
                              n=len(its), dif={k: sum(i["dificultad"] == k for i in its) for k in "BMA"}, nuevos=0,
                              html="".join(item_html(i) for i in its), borrador="", ids=[i["id"] for i in its]))
    plantilla = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "menu_aprobacion_plantilla.html"), encoding="utf-8").read()
    datos = json.dumps(G, ensure_ascii=False).replace("</", "<\\/")
    pagina = (plantilla.replace("__NOMBRE__", "Aprobación de Datos y Azar").replace("__TITULO__", "Aprobación de Datos y Azar")
              .replace("__LEAD__", LEAD).replace("__DATOS__", datos)
              .replace("__FIGURAS__", json.dumps(menu_aprobacion_algebra.EMPAQUE)))
    os.makedirs("salida", exist_ok=True)
    ruta = "salida/menu_aprobacion_datos.html"
    open(ruta, "w", encoding="utf-8").write(pagina)
    print(ruta, len(G), "tarjetas", sum(len(g["ids"]) for g in G), "ejercicios e ítems")


if __name__ == "__main__":
    main()
