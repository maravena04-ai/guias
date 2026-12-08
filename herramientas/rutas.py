"""rutas.py · Dónde vive cada cosa de una unidad: todo junto en contenido/<eje>/<nivel>/<unidad>/.

Cada unidad tiene en su carpeta sus datos (teoria.json, ejercicios.json, items.json, graficas.json) y sus figuras en
figuras/<código>.tex (TikZ, la fuente) y figuras/<código>.svg (para la web y la app). El código de una figura empieza
con el de su contenido (7B-GEO-ANG-F001 es de 7B-GEO-ANG), y con eso se encuentra su carpeta en el catálogo.

Uso:  from rutas import figura, figuras, carpeta
      figura("7B-GEO-ANG-F001", ".svg")  -> ruta del archivo (exista o no)
      figuras(".tex")                    -> todas las figuras .tex del repositorio
      figuras(".tex", "7B-GEO-ANG")      -> las de un contenido
"""
import functools
import glob
import json
import os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


@functools.lru_cache(maxsize=1)
def _carpetas():
    out = {}
    for f in glob.glob(os.path.join(RAIZ, "curriculo", "*.json")):
        try:
            d = json.load(open(f, encoding="utf-8"))
        except (json.JSONDecodeError, UnicodeDecodeError):
            continue
        if isinstance(d, dict):
            for c in d.get("contenidos", []):
                if isinstance(c, dict) and c.get("carpeta"):
                    out[c["id"]] = c["carpeta"]
    return out


def contenido_de(clave):
    """7B-GEO-ANG-F001 -> 7B-GEO-ANG."""
    return "-".join(clave.split("-")[:3])


def carpeta(cod):
    """Carpeta absoluta del contenido (contenido/<eje>/<nivel>/<unidad>)."""
    c = _carpetas().get(contenido_de(cod))
    if c is None:
        raise KeyError(f"{cod}: el contenido no está en el catálogo (curriculo/*.json)")
    return os.path.join(RAIZ, c)


def dir_figuras(cod, crear=False):
    d = os.path.join(carpeta(cod), "figuras")
    if crear:
        os.makedirs(d, exist_ok=True)
    return d


def figura(clave, ext=".tex", crear=True):
    """Ruta de la figura <clave><ext> en la carpeta de su unidad (crea la carpeta figuras/ si falta)."""
    return os.path.join(dir_figuras(clave, crear), clave + ext)


def figuras(ext=".tex", cod=None, patron="*"):
    """Archivos de figuras: de todo el repositorio o de un contenido; patron filtra el nombre (p. ej. '7B-GEO-ANG-Z*')."""
    base = os.path.join(dir_figuras(cod), patron + ext) if cod else os.path.join(RAIZ, "contenido", "*", "*", "*", "figuras", patron + ext)
    return sorted(glob.glob(base))
