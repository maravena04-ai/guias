"""Agrupa los ejercicios del banco de un nivel para redactar y aprobar instrucciones: un grupo = ejercicios de una
misma sección con la misma actividad y tipo de tarea (la instrucción no depende del subtema). Los problemas y los enunciados que ya son una pregunta
completa forman un solo grupo por sección y actividad. Escribe herramientas/migracion/grupos_<NIVEL>.json.
Uso: python3 herramientas/migracion/grupos_instruccion.py 7B"""
import collections
import glob
import json
import re
import sys

PROBLEMAS = {"problema_rutinario", "problema_no_rutinario", "desafio"}


def tarea(e):
    t = re.sub(r"^(\\desafio|\\mbox\{|\s|¿|¡)+", "", e["enunciado"])
    if e["actividad"] == "detecta_el_error":
        return "error"
    if e["actividad"] in PROBLEMAS:
        return "problema"
    if t.startswith("$") or t.startswith("\\") or t.startswith("[[fig"):
        return "expresión"
    m = re.match(r"([A-Za-zÁÉÍÓÚáéíóúñÑ]+)", t)
    w = m.group(1).lower() if m else ""
    if e["enunciado"].lstrip().startswith("¿"):
        return "pregunta"
    if re.search(r"(a|e|í)$", w) or w in ("descompón", "completa", "ordena", "une"):
        return w
    return "pregunta"


def main():
    niv = sys.argv[1]
    grupos = []
    for ruta in sorted(glob.glob(f"contenido/numeros/{niv}/*/ejercicios.json")):
        d = json.load(open(ruta))
        if not d["banco"]:
            continue
        cod = d["contenido"]
        cat = {s["id"]: s["nombre"] for c in json.load(open("curriculo/numeros.json"))["contenidos"] if c["id"] == cod for s in c["subtemas"]}
        for s in d["banco"]["secciones"]:
            g = collections.OrderedDict()
            for e in d["ejercicios"]:
                if e["seccion"] == s["n"]:
                    g.setdefault((e["actividad"], tarea(e)), []).append(e)
            for k, ((act, ta), lista) in enumerate(g.items(), 1):
                subs = list(dict.fromkeys(e["subtema"] for e in lista))
                grupos.append(dict(id=f"{cod}-S{s['n']:02d}-G{k}", contenido=cod, seccion=s["n"], titulo=s["titulo"],
                                   subtemas=[dict(id=x, nombre=cat[x]) for x in subs], actividad=act, tarea=ta,
                                   original=s["instruccion"], ejercicios=[e["id"] for e in lista],
                                   muestras=[dict(id=e["id"], enunciado=e["enunciado"], solucion=e["solucion"]) for e in lista[:3]],
                                   ejercicios_texto={e["id"]: e["enunciado"] for e in lista},
                                   borrador="", ayuda=""))
    json.dump(grupos, open(f"herramientas/migracion/grupos_{niv}.json", "w"), ensure_ascii=False, indent=1)
    print(len(grupos), "grupos;", sum(len(g["ejercicios"]) for g in grupos), "ejercicios")


if __name__ == "__main__":
    main()
