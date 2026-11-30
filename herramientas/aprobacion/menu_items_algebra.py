"""Menú de aprobación de los ítems de Álgebra (selección múltiple, verdadero o falso y términos pareados):
una tarjeta por subtema con todos sus ítems, la clave marcada y los ítems nuevos señalados. Misma página y misma
forma de guardar decisiones que los otros menús (colección "decisiones" del artifact de los ítems).

Uso (desde la raíz):  python3 herramientas/aprobacion/menu_items_algebra.py  -> salida/menu_items_algebra.html"""
import collections
import json
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # HERRAMIENTAS_EN_PATH: módulos de herramientas/

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from menu_aprobacion_algebra import web  # noqa: E402

TIPO = {"seleccion_multiple": "Selección múltiple", "verdadero_falso": "Verdadero o falso", "terminos_pareados": "Términos pareados"}
LEAD = ("Una tarjeta por subtema con todos sus ítems: la alternativa correcta va en color y los ítems nuevos van "
        "marcados. Agregué 37 ítems para equilibrar la dificultad en 1M Factorización, Productos notables y Sistemas, "
        "3M Función exponencial y 4M Funciones potencia. Comenta solo lo que quieras cambiar (indica el ítem) y aprueba "
        "el resto con el botón «Aprobar las pendientes que se ven».")


def item_html(i):
    nuevo = '<span class="tag nueva">Nuevo</span> ' if i.get("origen") == "complemento" else ""
    cab = f'<span class="d">{i["dificultad"]}</span>{nuevo}<span class="icod">{i["id"][-4:]} · {TIPO[i["tipo"]]}</span><br>{web(i["enunciado"])}'
    if i["tipo"] == "seleccion_multiple":
        alts = "".join(f'<li class="{"k" if "ABCDE"[j] == i["clave"] else ""}">{web(a)}</li>' for j, a in enumerate(i["alternativas"]))
        err = " · ".join(f"{k}: {web(v)}" for k, v in sorted(i.get("errores", {}).items()))
        cuerpo = f'<ol class="alts">{alts}</ol>' + (f'<span class="sol">Distractores: {err}</span>' if err else "")
    elif i["tipo"] == "verdadero_falso":
        cuerpo = (f'<span class="sol">Respuesta: <span class="r">{"Verdadero" if i["valor"] else "Falso"}</span>'
                  + (f'. {web(i.get("justificacion", ""))}' if i.get("justificacion") else "") + "</span>")
    else:
        a = "".join(f"<div>{k + 1}. {web(x)}</div>" for k, x in enumerate(i["columna_a"]))
        b = "".join(f"<div>{chr(97 + k)}) {web(x)}</div>" for k, x in enumerate(i["columna_b"]))
        pares = ", ".join(f"{k}–{v}" for k, v in sorted(i["pares"].items(), key=lambda kv: int(kv[0])))
        cuerpo = f'<div class="pares"><div>{a}</div><div>{b}</div></div><span class="sol">Pares: <span class="r">{pares}</span></span>'
    return f"<li>{cab}{cuerpo}</li>"


def main():
    cat = json.load(open("curriculo/algebra.json", encoding="utf-8"))
    G = []
    for c in cat["contenidos"]:
        items = json.load(open(os.path.join(c["carpeta"], "items.json"), encoding="utf-8"))["items"]
        por = collections.defaultdict(list)
        for i in items:
            por[i["subtema"]].append(i)
        for s in c["subtemas"]:
            its = sorted(por.get(s["id"], []), key=lambda i: ("BMA".index(i["dificultad"]), i["id"]))
            if not its:
                continue
            G.append({"id": s["id"], "tipo": "items", "contenido": c["id"], "nivel": c["nivel"], "tema": c["titulo"],
                      "titulo": web(s["nombre"]), "origen": "nueva" if any(i.get("origen") == "complemento" for i in its) else "ficha",
                      "n": len(its), "dif": {d: sum(i["dificultad"] == d for i in its) for d in "BMA"},
                      "nuevos": sum(i.get("origen") == "complemento" for i in its),
                      "html": "".join(item_html(i) for i in its), "borrador": "", "ids": [i["id"] for i in its]})
    plantilla = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "menu_aprobacion_plantilla.html"), encoding="utf-8").read()
    datos = json.dumps(G, ensure_ascii=False).replace("</", "<\\/")
    pagina = (plantilla.replace("__NOMBRE__", "Ítems de Álgebra").replace("__TITULO__", "Ítems de Álgebra · 7° básico a 4° medio")
              .replace("__LEAD__", LEAD).replace("__DATOS__", datos))
    os.makedirs("salida", exist_ok=True)
    ruta = "salida/menu_items_algebra.html"
    open(ruta, "w", encoding="utf-8").write(pagina)
    print(ruta, len(G), "tarjetas", sum(g["n"] for g in G), "ítems")


if __name__ == "__main__":
    main()
