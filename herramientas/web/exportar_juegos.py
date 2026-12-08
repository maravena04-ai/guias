#!/usr/bin/env python3
"""Exporta los ítems de selección múltiple para los juegos (duelo y sala de juegos) (web/juegos/).

Lee la exportación de la app (salida/app/<eje>.json, que escribe exportar_app.py) y escribe:

  web/juegos/datos/indice.json        niveles -> contenidos (eje, título, cantidad de ítems)
  web/juegos/datos/items_<NIVEL>.json  una lista de ítems por nivel, uno por línea
  web/juegos/fig/<CONTENIDO>.json      las figuras (SVG) que usan los ítems de ese contenido, comprimidas
                                      (gzip en base64, como la vista previa del generador): la página carga
                                      solo las del contenido que muestra (antes iban 2.700 archivos sueltos)

No crea contenido: solo copia ítems que ya existen y están verificados.

Uso:
    python3 herramientas/web/exportar_app.py
    python3 herramientas/web/exportar_juegos.py
"""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_H = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)).split(_os.sep + "herramientas")[0], "herramientas")
if _H not in _sys.path:
    _sys.path.append(_H)
import rutas  # noqa: E402  (dónde vive cada figura: carpeta figuras/ de su unidad)
import base64
import gzip
import json
import re
import shutil
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
APP = RAIZ / "salida" / "app"
DESTINO = RAIZ / "web" / "juegos"
EJES = [("numeros", "Números"), ("algebra", "Álgebra"), ("geometria", "Geometría"), ("datos", "Datos y azar")]
NIVELES = ["7B", "8B", "1M", "2M", "3M", "4M"]
FIG = re.compile(r'<figure data-fig="([A-Za-z0-9_.-]+)"></figure>')


def con_figura(html, usadas, cont):
    """La figura queda como <img data-fig data-c>: la página pone la imagen desde fig/<contenido>.json."""
    def cambiar(m):
        usadas.setdefault(cont, set()).add(m.group(1))
        return f'<figure><img data-fig="{m.group(1)}" data-c="{cont}" alt="Figura"></figure>'
    return FIG.sub(cambiar, html)


def svg_limpio(t):
    t = re.sub(r"<\?xml[^>]*>\s*", "", t)
    return re.sub(r">\s+<", "><", t).strip()


def main():
    if not (APP / "algebra.json").exists():
        raise SystemExit("Falta salida/app/: corre antes herramientas/web/exportar_app.py")
    datos = DESTINO / "datos"
    datos.mkdir(parents=True, exist_ok=True)
    indice = {nivel: [] for nivel in NIVELES}
    items = {nivel: [] for nivel in NIVELES}
    usadas = {}
    for eje, nombre_eje in EJES:
        exportado = json.loads((APP / f"{eje}.json").read_text(encoding="utf-8"))
        for c in exportado["contenidos"]:
            sm = [i for i in c["items"] if i["tipo"] == "seleccion_multiple" and i.get("verificado")
                  and len(i["alternativas"]) == 4 and i.get("clave") in "ABCD"]
            if not sm:
                continue
            indice[c["nivel"]].append({"id": c["id"], "eje": nombre_eje, "titulo": c["titulo"], "n": len(sm)})
            for i in sm:
                items[c["nivel"]].append({
                    "id": i["id"],
                    "c": c["id"],
                    "s": i["subtema"],
                    "d": i["dificultad"],
                    "e": con_figura(i["enunciado"], usadas, c["id"]),
                    "a": [con_figura(a, usadas, c["id"]) for a in i["alternativas"]],
                    "k": "ABCD".index(i["clave"]),
                })
    for nivel, lista in items.items():
        texto = "[\n" + ",\n".join(json.dumps(i, ensure_ascii=False) for i in lista) + "\n]\n"
        (datos / f"items_{nivel}.json").write_text(texto, encoding="utf-8")
    (datos / "indice.json").write_text(json.dumps(indice, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    figdir = DESTINO / "fig"
    if figdir.exists():
        shutil.rmtree(figdir)
    figdir.mkdir()
    nfig = 0
    for cont, codigos in sorted(usadas.items()):
        svgs = {k: svg_limpio(open(rutas.figura(k, ".svg"), encoding="utf-8").read()) for k in sorted(codigos)}
        gz = gzip.compress(json.dumps(svgs, ensure_ascii=False, separators=(",", ":")).encode("utf-8"), 9, mtime=0)
        (figdir / f"{cont}.json").write_text(json.dumps({"c": cont, "gz": base64.b64encode(gz).decode()}) + "\n", encoding="utf-8")
        nfig += len(codigos)
    total = sum(len(v) for v in items.values())
    print(f"{total} ítems en {sum(len(v) for v in indice.values())} contenidos; {nfig} figuras en {len(usadas)} archivos")


if __name__ == "__main__":
    main()
