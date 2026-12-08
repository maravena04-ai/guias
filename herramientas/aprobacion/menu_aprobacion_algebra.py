"""Menú de aprobación de Álgebra (página web con decisiones guardadas), igual al de las instrucciones de Números.

Una tarjeta por contenido (OA y catálogo de subtemas) y una por cada sección del banco (de las fichas o generada).
En cada sección: instrucción editable, ejercicios con solución, Aprobar o Pedir que se rehaga con comentario.
Las decisiones quedan en la base de datos del artifact (colección "decisiones") y se leen después desde Claude.

Uso (desde la raíz):  python3 herramientas/aprobacion/menu_aprobacion_algebra.py  -> salida/menu_aprobacion_algebra.html"""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_H = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)).split(_os.sep + "herramientas")[0], "herramientas")
if _H not in _sys.path:
    _sys.path.append(_H)
import rutas  # noqa: E402  (dónde vive cada figura: carpeta figuras/ de su unidad)
import base64
import gzip
import html
import json
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # HERRAMIENTAS_EN_PATH: módulos de herramientas/

NIV = {"7B": "7° básico", "8B": "8° básico", "1M": "1° medio", "2M": "2° medio", "3M": "3° medio", "4M": "4° medio"}
ACT = {"practica": "Práctica", "representacion": "Representación", "calculo_mental": "Cálculo mental",
       "numero_que_falta": "Número que falta", "detecta_el_error": "Detecta el error",
       "problema_rutinario": "Problema rutinario", "problema_no_rutinario": "Problema no rutinario", "desafio": "Desafío"}
LEAD = 'Una tarjeta por contenido (OA y subtemas) y una por cada sección del banco. En cada sección revisa la instrucción y los ejercicios con su solución y corrige la instrucción si hace falta. Marca solo lo que quieres cambiar o rehacer; el resto lo apruebas de una vez con el botón «Aprobar las pendientes que se ven», que respeta los filtros. Si algo está mal, pide que se rehaga y escribe qué cambiar. Las secciones marcadas «Nueva» son las de la ampliación: todos sus ejercicios salen del mismo modelo.'
# Comandos de texto (fuera de $...$) que MathJax no procesa: se pasan a HTML.
TEXTO = {"\\ro": ('<span class="r">', "</span>"), "\\textbf": ("<b>", "</b>"), "\\textit": ("<i>", "</i>"),
         "\\emph": ("<i>", "</i>"), "\\underline": ("<u>", "</u>")}


# Si es un dict, figura_img guarda ahí cada SVG comprimido con gzip (en base64) y la imagen solo lo cita con data-fig:
# la página lo descomprime al mostrar la tarjeta. Sirve cuando hay miles de figuras (Geometría) y la página no cabe.
EMPAQUE = None


def figura_img(cod):
    """Figura del repositorio (figuras/<código>.svg) como imagen incrustada; si falta el SVG, se nombra."""
    ruta = rutas.figura(cod, ".svg")
    if not os.path.exists(ruta):
        return f"<em>(figura {html.escape(cod)})</em>"
    if EMPAQUE is not None:
        if cod not in EMPAQUE:
            EMPAQUE[cod] = base64.b64encode(gzip.compress(open(ruta, "rb").read(), 9, mtime=0)).decode()
        return f'<img class="fig" alt="Figura {html.escape(cod)}" data-fig="{html.escape(cod)}">'
    datos = base64.b64encode(open(ruta, "rb").read()).decode()
    return f'<img class="fig" alt="Figura {html.escape(cod)}" src="data:image/svg+xml;base64,{datos}">'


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
        if not mat and t.startswith("[[fig:", i):
            j = t.index("]]", i)
            out.append(figura_img(t[i + 6:j]))
            i = j + 2
            continue
        if not mat and t.startswith("\\\\", i):  # salto de línea de LaTeX
            out.append("<br>")
            i += 2
            continue
        if not mat and t.startswith("\\checkmark", i):
            out.append("✓")
            i += len("\\checkmark")
            continue
        cmd = next((c for c in TEXTO if t.startswith(c + "{", i)), None) if not mat else None
        if cmd:
            k = i + len(cmd) + 1
            j, dep = k, 1
            while j < len(t) and dep:
                dep += {"{": 1, "}": -1}.get(t[j], 0)
                j += 1
            a, b = TEXTO[cmd]
            out.append(a + web(t[k:j - 1]) + b)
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
    pagina = (plantilla.replace("__NOMBRE__", "Aprobación de Álgebra").replace("__TITULO__", "Aprobación de Álgebra · 7° básico a 4° medio")
              .replace("__LEAD__", LEAD).replace("__DATOS__", datos))
    open(ruta, "w", encoding="utf-8").write(pagina)
    print(ruta, len(G), "tarjetas", sum(len(g["ids"]) for g in G), "ejercicios")


if __name__ == "__main__":
    main()
