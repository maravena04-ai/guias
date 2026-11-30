"""Menú de aprobación de los ejercicios que agregó completar_secciones.py (origen "completar").

Una tarjeta por sección completada, en los dos ejes, con solo los ejercicios nuevos. La instrucción es la de la
sección (ya aprobada); se puede editar como en los otros menús. Las decisiones quedan en la colección "decisiones";
se aplican con  python3 herramientas/aprobacion/aplicar_aprobacion_numeros.py <decisiones.json>.

Con el argumento «equilibrar» hace el menú de equilibrar_niveles.py (origen "equilibrar").
Uso (desde la raíz):  python3 herramientas/aprobacion/menu_completar.py [equilibrar]  -> salida/menu_<origen>.html"""
import collections
import json
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # HERRAMIENTAS_EN_PATH: módulos de herramientas/

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from menu_aprobacion_algebra import web  # noqa: E402
from menu_numeros_nuevo import ACT  # noqa: E402

LEAD = ("Ejercicios nuevos para las secciones que tenían 5 o menos, o un solo nivel de dificultad, así el generador "
        "tiene variedad y puede graduar dentro de cada sección. Cada tarjeta muestra solo lo que agregué; la sección "
        "conserva su instrucción y sus ejercicios ya aprobados. Comenta solo lo que quieras cambiar y aprueba el resto "
        "con «Aprobar las pendientes que se ven».")


LEAD_EQ = ("Ejercicios nuevos para que las secciones que traían un solo nivel (solo básicos, solo medios o solo "
           "avanzados) tengan también los otros, hechos con el generador del mismo tipo de ejercicio y con la instrucción "
           "de la sección. Cada tarjeta muestra solo lo agregado. Comenta solo lo que quieras cambiar y aprueba el resto "
           "con «Aprobar las pendientes que se ven».")


def main():
    origen = sys.argv[1] if len(sys.argv) > 1 else "completar"
    G = []
    for eje in ("algebra", "numeros"):
        for c in json.load(open(f"curriculo/{eje}.json", encoding="utf-8"))["contenidos"]:
            nom = {s["id"]: s["nombre"] for s in c["subtemas"]}
            doc = json.load(open(os.path.join(c["carpeta"], "ejercicios.json"), encoding="utf-8"))
            for s in doc["banco"]["secciones"]:
                todos = [e for e in doc["ejercicios"] if e["seccion"] == s["n"]]
                es = sorted([e for e in todos if e.get("origen") == origen], key=lambda e: "BMA".index(e["dificultad"]))
                if not es:
                    continue
                antes = collections.Counter(e["dificultad"] for e in todos if e.get("origen") != origen)
                G.append({"contenido": c["id"], "nivel": c["nivel"], "tema": c["titulo"], "id": f"{c['id']}-S{s['n']:02d}",
                          "tipo": "seccion", "seccion": s["n"], "titulo": web(s["titulo"]), "origen": eje,
                          "actividad": ACT.get(s.get("actividad") or todos[0].get("actividad"), "Práctica"),
                          "subtemas": sorted({nom.get(e["subtema"], e["subtema"]) for e in es})
                          + [f"tenía {sum(antes.values())} ({', '.join(f'{d} {antes[d]}' for d in 'BMA' if antes[d])})"],
                          "borrador": s["instruccion"], "dif": {d: sum(e["dificultad"] == d for e in es) for d in "BMA"},
                          "ejercicios": [[e["dificultad"], web(e["enunciado"]), web(e["solucion"])] for e in es],
                          "ids": [e["id"] for e in es]})
    plantilla = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "menu_aprobacion_plantilla.html"), encoding="utf-8").read()
    ori = '[["todas", "Todo"], ["ficha", "De las fichas"], ["nueva", "Nuevas"]]'
    assert ori in plantilla
    datos = json.dumps(G, ensure_ascii=False).replace("</", "<\\/")
    pagina = (plantilla.replace("__NOMBRE__", "Secciones completadas" if origen == "completar" else "Niveles equilibrados")
              .replace("__TITULO__", "Banco · secciones completadas" if origen == "completar" else "Banco · niveles equilibrados")
              .replace("__LEAD__", LEAD if origen == "completar" else LEAD_EQ).replace("__DATOS__", datos)
              .replace(ori, '[["todas", "Todo"], ["algebra", "Álgebra"], ["numeros", "Números"]]'))
    ruta = f"salida/menu_{origen}.html"
    open(ruta, "w", encoding="utf-8").write(pagina)
    print(ruta, len(G), "tarjetas", sum(len(g["ids"]) for g in G), "ejercicios", os.path.getsize(ruta) // 1024, "KB")


if __name__ == "__main__":
    main()
