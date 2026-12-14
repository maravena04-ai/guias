"""forma.py · Huella de la estructura de un enunciado, para detectar casi clones.

Dos preguntas o ejercicios de la misma sección (o del mismo subtema, en los ítems) con la misma forma son el mismo
problema con otros números, letras o nombres. Regla 30 de docs/REGLAS_GUIAS.md (pedido del docente, 07-12-2026):
en una guía, un mismo problema aparece a lo más 2 veces (MAX_POR_GRUPO). El generador de guías primero usa uno de
cada grupo y solo si no alcanzan agrega un segundo; en la versión B cambia cada ejercicio por un hermano de su grupo."""
import hashlib
import re

MAX_POR_GRUPO = 2

# Nombres de personas que usan los enunciados: «Ana compra 3…» y «Pedro compra 5…» son el mismo problema.
NOMBRES = set("""Agustín Agustina Alonso Amanda Ana Andrés Antonia Antonio Bárbara Beto Benja Benjamín Bruno Camila Carla Carlos
Catalina Clemente Constanza Cristóbal Daniela Diego Elena Emilia Ernesto Ester Eva Felipe Fernanda Florencia Francisca
Gabriel Gabriela Gaspar Héctor Hugo Ignacio Inés Isidora Iván Javier Javiera Jorge José Josefa Juan Julieta Kai Laura
Lautaro Leo Lía Lucas Luis Luna Marcela María Martín Martina Mateo Matías Maximiliano Nicolás Óscar Pablo Paula Pedro
Pía Raúl Renata Rocío Rodrigo Rosa Sara Sebastián Simón Sofía Tamara Teodoro Tomás Trinidad Valentina Vicente Ximena""".split())
RE_NOMBRE = re.compile(r"\b(" + "|".join(sorted(NOMBRES, key=len, reverse=True)) + r")\b")


def forma(t):
    """Huella de la forma del enunciado (números, letras sueltas y nombres de personas reemplazados)."""
    f = re.sub(r"\d+(\{[.,]\}\d+)*", "#", t)
    f = RE_NOMBRE.sub("N", f)
    f = re.sub(r"\b[a-z]\b", "v", f)
    f = re.sub(r"\b[A-Z]\b", "V", f)
    return hashlib.sha1(f.encode("utf-8")).hexdigest()[:8]


def grupo(cont, e):
    """Grupo de casi clones: <contenido>-S<sección>-<forma>. Los ítems no tienen sección: se usa su subtema."""
    if e.get("molde"):  # mismo problema con otra redacción o en otra sección: el campo molde los junta (revisión de 8°, 14-12-2026)
        return f"{cont}-M-{e['molde']}"
    if "seccion" in e:  # ejercicio: la instrucción es parte del problema («$12$ y $18$» con «calcula el MCD» o «el m.c.m.»)
        ins = e.get("instruccion") or e.get("instruccion_original") or ""
        return f"{cont}-S{e['seccion']:02d}-{forma(ins + '|' + e['enunciado'])}"
    return f"{e['subtema']}-{forma(e['enunciado'])}"


def capacidad(registros, cont):
    """Cuántos registros caben en una guía respetando la regla 30 (a lo más MAX_POR_GRUPO por grupo)."""
    c = {}
    for e in registros:
        g = grupo(cont, e)
        c[g] = c.get(g, 0) + 1
    return sum(min(MAX_POR_GRUPO, v) for v in c.values())
