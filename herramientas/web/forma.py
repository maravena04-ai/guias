"""forma.py · Huella de la estructura de un enunciado, para detectar casi clones.

Dos ejercicios de la misma sección con la misma forma son el mismo ejercicio con otros números (o letras): el
generador de guías usa a lo más uno por guía y, en la versión B, cambia cada ejercicio por un hermano de su grupo."""
import hashlib
import re


def forma(t):
    """Huella de la forma del enunciado (números y letras sueltas reemplazados)."""
    f = re.sub(r"\d+(\{[.,]\}\d+)*", "#", t)
    f = re.sub(r"\b[a-z]\b", "v", f)
    return hashlib.sha1(f.encode("utf-8")).hexdigest()[:8]


def grupo(cont, e):
    """Grupo de casi clones: <contenido>-S<sección>-<forma>. Los ítems no tienen sección: se usa su subtema."""
    if "seccion" in e:
        return f"{cont}-S{e['seccion']:02d}-{forma(e['enunciado'])}"
    return f"{e['subtema']}-{forma(e['enunciado'])}"
