"""Menú de aprobación de Álgebra (página web con decisiones guardadas), igual al de las instrucciones de Números.

Una tarjeta por contenido (OA y catálogo de subtemas) y una por cada sección del banco (de las fichas o generada).
En cada sección: instrucción editable, ejercicios con solución, Aprobar o Pedir que se rehaga con comentario.
Las decisiones quedan en la base de datos del artifact (colección "decisiones") y se leen después desde Claude.

Uso (desde la raíz):  python3 herramientas/menu_aprobacion_algebra.py  -> salida/menu_aprobacion_algebra.html"""
import html
import json
import os

NIV = {"7B": "7° básico", "8B": "8° básico", "1M": "1° medio", "2M": "2° medio", "3M": "3° medio", "4M": "4° medio"}
ACT = {"practica": "Práctica", "representacion": "Representación", "calculo_mental": "Cálculo mental",
       "numero_que_falta": "Número que falta", "detecta_el_error": "Detecta el error",
       "problema_rutinario": "Problema rutinario", "problema_no_rutinario": "Problema no rutinario", "desafio": "Desafío"}


def web(t):
    """LaTeX de los JSON -> HTML para MathJax: \\ro{} fuera de $...$ pasa a <span class=r>; se escapan < > &."""
    t = t or ""
    out, i, mat = [], 0, False
    while i < len(t):
        ch = t[i]
        if ch == "\\" and i + 1 < len(t) and t[i + 1] == "$":
            out.append("\\$")
            i += 2
            continue
        if ch == "$":
            mat = not mat
            out.append("$")
            i += 1
            continue
        if not mat and t.startswith("\\ro{", i):
            j, dep = i + 4, 1
            while j < len(t) and dep:
                dep += {"{": 1, "}": -1}.get(t[j], 0)
                j += 1
            out.append('<span class="r">' + web(t[i + 4:j - 1]) + "</span>")
            i = j
            continue
        out.append(html.escape(ch, quote=False))
        i += 1
    return "".join(out)


def main():
    cat = json.load(open("curriculo/algebra.json", encoding="utf-8"))
    G = []
    for c in cat["contenidos"]:
        doc = json.load(open(os.path.join(c["carpeta"], "ejercicios.json"), encoding="utf-8"))
        nom = {s["id"]: s["nombre"] for s in c["subtemas"]}
        ej = doc["ejercicios"]
        G.append({"id": f"{c['id']}-CAT", "tipo": "catalogo", "contenido": c["id"], "nivel": c["nivel"], "tema": c["titulo"],
                  "titulo": "OA y subtemas", "origen": "ficha",
                  "oa_num": c["oa_numero"], "oa": c["oa_oficial"],
                  "nota": c.get("oa_nota", ""),
                  "subtemas": [f"{s['nombre']} ({sum(e['subtema'] == s['id'] for e in ej)})" for s in c["subtemas"]],
                  "borrador": "", "ids": []})
        for s in doc["banco"]["secciones"]:
            es = sorted([e for e in ej if e["seccion"] == s["n"]], key=lambda e: "BMA".index(e["dificultad"]))
            if not es:
                continue
            nueva = s.get("origen") == "ampliacion"
            G.append({"id": f"{c['id']}-S{s['n']:02d}", "tipo": "seccion", "contenido": c["id"], "nivel": c["nivel"],
                      "tema": c["titulo"], "seccion": s["n"], "titulo": web(s["titulo"]),
                      "origen": "nueva" if nueva else "ficha", "actividad": ACT[s["actividad"]],
                      "subtemas": sorted({nom[e["subtema"]] for e in es}),
                      "borrador": s["instruccion"],
                      "dif": {d: sum(e["dificultad"] == d for e in es) for d in "BMA"},
                      "ejercicios": [[e["dificultad"], web(e["enunciado"]), web(e["solucion"])] for e in es],
                      "ids": [e["id"] for e in es]})
    plantilla = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "menu_aprobacion_plantilla.html"), encoding="utf-8").read()
    datos = json.dumps(G, ensure_ascii=False).replace("</", "<\\/")
    os.makedirs("salida", exist_ok=True)
    ruta = "salida/menu_aprobacion_algebra.html"
    open(ruta, "w", encoding="utf-8").write(plantilla.replace("__DATOS__", datos))
    print(ruta, len(G), "tarjetas", sum(len(g["ids"]) for g in G), "ejercicios")


if __name__ == "__main__":
    main()
