"""Menú de aprobación de la teoría de Álgebra: una tarjeta por cada bloque que completó
herramientas/fabricas/algebra_teoria_complemento.py, con lo nuevo marcado. Misma página y misma forma de guardar
decisiones que el menú del banco (colección "decisiones" del artifact de la teoría).

Uso (desde la raíz):  python3 herramientas/aprobacion/menu_teoria_algebra.py  -> salida/menu_teoria_algebra.html"""
import json
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # HERRAMIENTAS_EN_PATH: módulos de herramientas/

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from menu_aprobacion_algebra import web  # noqa: E402

NOMBRES = {"definicion": "Definición nueva", "recuadro": "Recuadro nuevo", "explicacion": "Explicación nueva",
           "resolucion": "Resolución nueva", "ejemplos": "Ejemplo nuevo"}
LEAD = ("Una tarjeta por cada bloque de teoría que completé: los que no tenían definición o recuadro, los que tenían "
        "un solo ejemplo y los problemas sin resolución. Lo marcado «Nuevo» es lo que agregué; el resto viene de tus "
        "fichas. Marca solo lo que quieres cambiar, con un comentario, y aprueba el resto con el botón «Aprobar las "
        "pendientes que se ven».")


def lineas(tex):
    return [tex] if "\\begin" in tex else [x for x in tex.split("\\\\") if x.strip()]


def main():
    cat = json.load(open("curriculo/algebra.json", encoding="utf-8"))
    G = []
    for c in cat["contenidos"]:
        teo = json.load(open(os.path.join(c["carpeta"], "teoria.json"), encoding="utf-8"))
        nom = {s["id"]: s["nombre"] for s in c["subtemas"]}
        for b in teo["bloques"]:
            ag = b.get("complemento")
            if not ag:
                continue
            caja = None
            if b.get("definicion"):
                caja = {"titulo": "Definición", "lineas": lineas(b["definicion"]), "nuevo": "definicion" in ag}
            elif b.get("recuadro"):
                caja = {"titulo": b["recuadro"]["titulo"], "lineas": lineas(b["recuadro"]["contenido"]), "nuevo": "recuadro" in ag}
            elif b.get("recordemos"):
                caja = {"titulo": "Recordemos", "lineas": lineas(b["recordemos"]), "nuevo": False}
            ej = []
            for i, e in enumerate(b["ejemplos"]):
                ej.append([web(e["enunciado"]), web(e.get("resolucion", "")), e.get("origen") == "complemento",
                           i == 0 and "resolucion" in ag])
            G.append({"id": b["subtema"], "tipo": "teoria", "contenido": c["id"], "nivel": c["nivel"], "tema": c["titulo"],
                      "titulo": web(b["titulo"]), "sub": nom.get(b["subtema"], ""), "origen": "nueva",
                      "agregado": [NOMBRES[k] + ("s" if k == "ejemplos" and sum(x[2] for x in ej) > 1 else "") for k in ag],
                      "explicacion": web(b.get("explicacion", "")), "exp_nueva": "explicacion" in ag,
                      "caja": caja, "ejemplos": ej, "borrador": "", "ids": []})
    plantilla = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "menu_aprobacion_plantilla.html"), encoding="utf-8").read()
    datos = json.dumps(G, ensure_ascii=False).replace("</", "<\\/")
    pagina = (plantilla.replace("__NOMBRE__", "Teoría de Álgebra").replace("__TITULO__", "Teoría de Álgebra · lo que completé").replace("__LEAD__", LEAD)
              .replace("__DATOS__", datos).replace('<div class="chips" id="fOrigen"', '<div class="chips" id="fOrigen" hidden'))
    os.makedirs("salida", exist_ok=True)
    ruta = "salida/menu_teoria_algebra.html"
    open(ruta, "w", encoding="utf-8").write(pagina)
    print(ruta, len(G), "tarjetas")


if __name__ == "__main__":
    main()
