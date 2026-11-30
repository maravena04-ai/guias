"""Menú de aprobación de la etapa 2 para la app: catálogo de errores y pistas.

- Una tarjeta por código del catálogo (herramientas/web/errores.py): nombre, mensaje para el estudiante, cuántos
  distractores quedaron con ese código y ejemplos reales (ítem, alternativa y frase del error).
- Una tarjeta por contenido con las pistas de sus secciones (curriculo/app/pistas.json).
Las decisiones quedan en la colección "decisiones" del artifact.

Uso (desde la raíz):  python3 herramientas/aprobacion/menu_app_etapa2.py  -> salida/menu_app_etapa2.html"""
import collections
import html
import json
import os
import random
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # HERRAMIENTAS_EN_PATH: módulos de herramientas/

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "web"))
from menu_aprobacion_algebra import web  # noqa: E402
from errores import CATALOGO, clasificar  # noqa: E402

LEAD = ("Dos cosas para aprobar. El <b>catálogo de errores</b>: cada distractor de los ítems quedó con un código, y "
        "la app mostrará el mensaje del código junto a la frase propia del ítem; revisa que el nombre y el mensaje "
        "sirvan y que los ejemplos calcen. Las <b>pistas</b>: dos por sección (la idea y un ejemplo resuelto), "
        "tomadas de tu teoría. Comenta solo lo que quieras cambiar y aprueba el resto con «Aprobar las pendientes que se ven».")
NIV = {"7B": "7° básico", "8B": "8° básico", "1M": "1° medio", "2M": "2° medio", "3M": "3° medio", "4M": "4° medio"}


def main():
    random.seed(7)
    G, ejemplos = [], collections.defaultdict(list)
    cats = {eje: json.load(open(f"curriculo/{eje}.json", encoding="utf-8")) for eje in ("algebra", "numeros")}
    for eje, cat in cats.items():
        for c in cat["contenidos"]:
            for i in json.load(open(os.path.join(c["carpeta"], "items.json"), encoding="utf-8"))["items"]:
                for letra, frase in (i.get("errores") or {}).items():
                    alt = i["alternativas"]["ABCD".index(letra)] if i.get("alternativas") and letra in "ABCD" else ""
                    ejemplos[clasificar(frase, c["id"])].append((i["id"], i["enunciado"], alt, frase))
    total = sum(len(v) for v in ejemplos.values())
    for cod, v in sorted(CATALOGO.items(), key=lambda kv: (kv[1]["grupo"], kv[0])):
        ej = ejemplos.get(cod, [])
        muestra = random.sample(ej, min(8, len(ej)))
        filas = "".join(f'<li>{web(e)} <span class="sol">Alternativa: {web(a)} · error: <i>{web(f)}</i> · {i}</span></li>'
                        for i, e, a, f in muestra)
        G.append({"id": f"ERR-{cod}", "tipo": "libre", "contenido": "ERRORES", "nivel": "", "tema": "Catálogo de errores",
                  "titulo": html.escape(v["nombre"]), "sub": f"{cod} · {v['grupo']}", "origen": "errores",
                  "etiquetas": [f"{len(ej)} distractores ({100 * len(ej) / total:.1f} %)"],
                  "html": f'<span class="lbl">Mensaje para el estudiante</span><p>{web(v["mensaje"])}</p>'
                          f'<span class="lbl">Ejemplos</span><ol class="ej">{filas}</ol>',
                  "borrador": v["mensaje"], "ids": []})
    pistas = json.load(open("curriculo/app/pistas.json", encoding="utf-8"))
    for eje, cat in cats.items():
        for c in cat["contenidos"]:
            secs = [(k, p) for k, p in pistas.items() if k.startswith(c["id"] + "-S")]
            if not secs:
                continue
            filas = "".join(f'<li><b>{web(p["seccion"])}</b><span class="sol">{web(p["pistas"][0]["tex"])}</span>'
                            + "".join(f'<span class="sol">{web(x["tex"])}</span>' for x in p["pistas"][1:]) + "</li>"
                            for k, p in secs)
            G.append({"id": f"PIS-{c['id']}", "tipo": "libre", "contenido": c["id"], "nivel": c["nivel"], "tema": c["titulo"],
                      "titulo": "Pistas · " + web(c["titulo"]), "sub": NIV.get(c["nivel"], c["nivel"]), "origen": "pistas",
                      "etiquetas": [f"{len(secs)} secciones"], "html": f'<ol class="ej">{filas}</ol>',
                      "borrador": "", "ids": [k for k, _ in secs]})
    plantilla = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "menu_aprobacion_plantilla.html"), encoding="utf-8").read()
    ori = '[["todas", "Todo"], ["ficha", "De las fichas"], ["nueva", "Nuevas"]]'
    assert ori in plantilla
    datos = json.dumps(G, ensure_ascii=False).replace("</", "<\\/")
    pagina = (plantilla.replace("__NOMBRE__", "Errores y pistas").replace("__TITULO__", "App · catálogo de errores y pistas")
              .replace("__LEAD__", LEAD).replace("__DATOS__", datos)
              .replace(ori, '[["todas", "Todo"], ["errores", "Catálogo de errores"], ["pistas", "Pistas"]]'))
    os.makedirs("salida", exist_ok=True)
    ruta = "salida/menu_app_etapa2.html"
    open(ruta, "w", encoding="utf-8").write(pagina)
    print(ruta, len(G), "tarjetas", collections.Counter(g["origen"] for g in G), os.path.getsize(ruta) // 1024, "KB")


if __name__ == "__main__":
    main()
