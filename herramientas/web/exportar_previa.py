"""exportar_previa.py · Datos de la vista previa real del generador web (web/prototipo/previa/).

La vista previa arma la guía en el navegador con las preguntas reales del banco. Para eso necesita, por contenido,
los ítems, los ejercicios, la teoría y las figuras (SVG) que esos textos citan. Este script los escribe comprimidos,
uno por contenido (previa/<contenido>.json), y deja junto a ellos KaTeX (fórmulas) con sus fuentes incrustadas.
Es material generado: no va a Git (ver .gitignore) y se vuelve a crear con este script.

Uso (desde la raíz):  python3 herramientas/web/exportar_previa.py
Requiere KaTeX en /opt/npm-tools/node_modules/katex (o la ruta de la variable KATEX).
"""
import base64
import glob
import gzip
import json
import os
import re

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DEST = os.path.join(RAIZ, "web", "prototipo", "previa")
KATEX = os.environ.get("KATEX", "/opt/npm-tools/node_modules/katex/dist")
FIG = re.compile(r"\[\[fig:([A-Za-z0-9-]+)\]\]")

CAMPOS_ITEM = ("id", "subtema", "tipo", "dificultad", "enunciado", "alternativas", "clave", "valor", "justificacion",
               "columna_a", "columna_b", "pares", "habilidad")
CAMPOS_EJ = ("id", "subtema", "actividad", "dificultad", "instruccion", "instruccion_original", "enunciado", "solucion",
             "figura", "ayuda", "seccion")
CAMPOS_TEO = ("subtema", "titulo", "explicacion", "definicion", "recordemos", "recuadro", "importante", "observacion",
              "ejemplos", "ilustracion")


def recorta(d, campos):
    return {k: d[k] for k in campos if d.get(k) not in (None, "", [])}


def svg_limpio(t):
    t = re.sub(r"<\?xml[^>]*>\s*", "", t)
    return re.sub(r">\s+<", "><", t).strip()


def main():
    os.makedirs(DEST, exist_ok=True)
    total, nfig = 0, 0
    for f in sorted(glob.glob(os.path.join(RAIZ, "contenido", "*", "*", "*", "items.json"))):
        d = os.path.dirname(f)
        its = json.load(open(f, encoding="utf-8"))
        cod = its["contenido"]
        datos = {"c": cod, "items": [recorta(i, CAMPOS_ITEM) for i in its["items"]
                                     if i.get("revision", {}).get("estado") != "rechazado"]}
        if os.path.exists(os.path.join(d, "ejercicios.json")):
            ej = json.load(open(os.path.join(d, "ejercicios.json"), encoding="utf-8"))
            datos["ej"] = [recorta(e, CAMPOS_EJ) for e in ej["ejercicios"]]
        if os.path.exists(os.path.join(d, "teoria.json")):
            te = json.load(open(os.path.join(d, "teoria.json"), encoding="utf-8"))
            datos["teo"] = [recorta(b, CAMPOS_TEO) for b in te["bloques"]]
        texto = json.dumps(datos, ensure_ascii=False)
        svg = {}
        for k in sorted(set(FIG.findall(texto))):
            ruta = os.path.join(RAIZ, "figuras", k + ".svg")
            if os.path.exists(ruta):
                svg[k] = svg_limpio(open(ruta, encoding="utf-8").read())
        datos["svg"] = svg
        nfig += len(svg)
        # comprimido y en base64 dentro de un .json (el servidor de artefactos solo sirve tipos de texto conocidos)
        b = gzip.compress(json.dumps(datos, ensure_ascii=False, separators=(",", ":")).encode(), 9, mtime=0)
        texto = json.dumps({"gz": base64.b64encode(b).decode()})
        open(os.path.join(DEST, cod + ".json"), "w", encoding="utf-8").write(texto)
        total += len(texto)
    # KaTeX: el script tal cual y la hoja de estilo con las fuentes woff2 incrustadas (la página no puede cargarlas)
    open(os.path.join(DEST, "katex.min.js"), "w", encoding="utf-8").write(open(os.path.join(KATEX, "katex.min.js"), encoding="utf-8").read())
    css = open(os.path.join(KATEX, "katex.min.css"), encoding="utf-8").read()

    def fuente(m):
        ruta = os.path.join(KATEX, m.group(1))
        return "url(data:font/woff2;base64," + base64.b64encode(open(ruta, "rb").read()).decode() + ") format(\"woff2\")"
    css = re.sub(r"url\((fonts/[^)]+\.woff2)\) format\(\"woff2\"\)", fuente, css)
    css = re.sub(r",\s*url\(fonts/[^)]+\.(woff|ttf)\) format\(\"(woff|truetype)\"\)", "", css)
    open(os.path.join(DEST, "katex.css"), "w", encoding="utf-8").write(css)
    print(f"{len(glob.glob(os.path.join(DEST, '*.json')))} contenidos, {nfig} figuras, {total / 1e6:.1f} MB comprimidos")


if __name__ == "__main__":
    main()
