"""Tarea 6.1: genera docs/PENDIENTES_INSTRUCCIONES_7B.md (una fila por sección y, en las secciones que mezclan
tareas, una fila por grupo). Los grupos se forman por subtema, actividad y primera palabra del enunciado."""
import collections
import glob
import json
import re

CRITERIO = """## Criterio de instrucción completa (definido por el docente)

Cada instrucción debe cumplir las cinco condiciones:

1. **Una acción concreta**: qué debe hacer el estudiante (calcula, escribe, ordena, representa, explica).
2. **Sobre qué**: el objeto de la acción (el producto de las fracciones, el porcentaje indicado de la cantidad).
3. **Cómo entregar la respuesta**: la forma del resultado (como fracción irreductible, como número mixto, con su unidad, con una oración, mostrando el procedimiento).
4. **Se entiende sola**: no depende de la posición ("en los seis primeros", "1 a 6") ni del título de la sección, porque la app saca los ejercicios de su sección.
5. **No es solo una ayuda**: una estrategia o un recordatorio ("Recuerda que…", "Usa el m.c.m.") va en el campo aparte `ayuda`.

Ejemplo: "Calcula." no sirve; "Calcula el porcentaje indicado de la cantidad y escribe el resultado con su unidad." sí.
"""


def verbo(e):
    t = re.sub(r"^[¿¡\\s]+", "", e)
    m = re.match(r"([A-Za-zÁÉÍÓÚáéíóúñÑ]+)", t)
    return m.group(1).capitalize() if m and not t.startswith("\\") and not t.startswith("$") else "(solo fórmula)"


def celda(t, n=70):
    t = t.replace("|", "\\|").replace("\n", " ")
    return t if len(t) <= n else t[:n] + "…"


filas, mezcla, total_sec = [], 0, 0
for ruta in sorted(glob.glob("contenido/numeros/7B/*/ejercicios.json")):
    d = json.load(open(ruta))
    cod = d["contenido"]
    for s in d["banco"]["secciones"]:
        total_sec += 1
        ejs = [e for e in d["ejercicios"] if e["seccion"] == s["n"]]
        g = collections.OrderedDict()
        for e in ejs:
            g.setdefault((e["subtema"], e["actividad"], verbo(e["enunciado"])), []).append(e)
        if len(g) > 1:
            mezcla += 1
        for k, ((sub, act, vb), lista) in enumerate(g.items(), 1):
            grupo = f"{k} de {len(g)}: {sub[-2:]}, {act}, {vb}" if len(g) > 1 else "única"
            ej = " ⟂ ".join(celda(e["enunciado"], 55) for e in lista[:2])
            filas.append(f"| {cod} | {s['n']} | {celda(s['titulo'], 45)} | {grupo} | {celda(s['instruccion'] or '(sin instrucción)', 80)} "
                         f"| {len(lista)} ({lista[0]['id'][-4:]}–{lista[-1]['id'][-4:]}) | {ej} |  |")

out = ["# Instrucciones pendientes · 7° básico (tarea 6.1)", "",
       f"{total_sec} secciones de banco; {mezcla} mezclan tareas distintas y aparecen en varias filas (una por grupo).",
       "Completa la última columna. Se cargará tal cual en el campo `instruccion` de cada ejercicio del grupo.",
       "Si quieres agregar una ayuda (estrategia o recordatorio), escríbela después de «Ayuda:».", "", CRITERIO, "",
       "## Tabla", "",
       "| Contenido | Sección | Título | Grupo (subtema, actividad, verbo) | Instrucción actual | Ejercicios | 2 ejemplos | Instrucción nueva |",
       "|---|---|---|---|---|---|---|---|"] + filas
open("docs/PENDIENTES_INSTRUCCIONES_7B.md", "w").write("\n".join(out) + "\n")
print(total_sec, "secciones,", mezcla, "mezclan tareas,", len(filas), "filas")
