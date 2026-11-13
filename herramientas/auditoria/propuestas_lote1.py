"""Lote 1 de la auditoría (D10): los 275 ejercicios pendientes de 7B-NUM-ENT, 7B-NUM-DIV y 8B-NUM-ENT.

Resultado de verificar.py + revisión manual de los 108 no calculables y de las 22 figuras con solución:
0 errores matemáticos. Las propuestas son de claridad y de calibración de dificultad.
Criterio de dificultad (común para todo el banco):
  B  un paso, procedimiento directo;
  M  dos pasos, operación inversa o interpretar una situación;
  A  varios pasos, razonamiento, generalización o problema no rutinario.
Escribe salida/auditoria/lote1.json (lista de propuestas) para la página de aprobación."""
import json
import os
import re

E = {}
for f in ("7B/enteros", "7B/divisibilidad", "8B/enteros"):
    for e in json.load(open(f"contenido/numeros/{f}/ejercicios.json"))["ejercicios"]:
        E[e["id"]] = e

P = []


def dif(i, nueva, motivo):
    e = E[i]
    P.append(dict(id=f"{i}-dif", ejercicio=i, tipo="dificultad", campo="dificultad", actual=e["dificultad"], propuesta=nueva,
                  enunciado=e["enunciado"], solucion=e["solucion"], motivo=motivo))


for i in ("7B-NUM-ENT-E032", "7B-NUM-ENT-E033", "7B-NUM-ENT-E034", "7B-NUM-ENT-E035"):
    dif(i, "M", "Número que falta en una adición: una operación inversa, no es de nivel avanzado.")
dif("7B-NUM-ENT-E048", "M", "Una operación inversa (resta) con comprobación.")
dif("7B-NUM-ENT-E049", "B", "El propio enunciado da la operación $7-(-5)$: es un cálculo directo.")
dif("7B-NUM-ENT-E121", "M", "Una operación inversa (antecesor de $-14$).")
dif("7B-NUM-ENT-E122", "M", "Una operación inversa (sucesor de $9$).")
dif("7B-NUM-ENT-E123", "B", "Dos valores absolutos y una suma: procedimiento directo.")
dif("7B-NUM-ENT-E124", "B", "Dos valores absolutos y una resta: procedimiento directo.")
dif("7B-NUM-ENT-E125", "M", "Compara dos expresiones parecidas; requiere interpretar los signos.")
for i in ("8B-NUM-ENT-E017", "8B-NUM-ENT-E018", "8B-NUM-ENT-E019", "8B-NUM-ENT-E020", "8B-NUM-ENT-E036"):
    dif(i, "M", "Factor o divisor que falta: una operación inversa, no es de nivel avanzado.")
dif("8B-NUM-ENT-E094", "A", "Buscar tres consecutivos con producto $-24$ exige tanteo y razonar el signo: no es básico.")
dif("8B-NUM-ENT-E095", "M", "Exige combinar dos condiciones (producto y suma).")
dif("8B-NUM-ENT-E096", "A", "Plantea $-2x^2=-18$ y descubre dos soluciones: razonamiento no rutinario.")

for i in [f"7B-NUM-ENT-E{n}" for n in range(101, 112)]:
    e = E[i]
    nueva = re.sub(r"\b[a-d]\)\s*", "", e["solucion"]).replace(" \\; ", ", ").replace("\\;", ",")
    nueva = re.sub(r",\s*,", ",", nueva).strip(" ,")
    P.append(dict(id=f"{i}-sol", ejercicio=i, tipo="claridad", campo="solucion", actual=e["solucion"], propuesta=nueva,
                  enunciado=e["enunciado"], solucion=e["solucion"],
                  motivo="La solución usa letras a), b), c), d) que el enunciado no tiene: se listan en el mismo orden, como en 7B-NUM-ENT-E003."))

MILES = re.compile(r"(?<=\d)\.(?=\d{3}(?!\d))")
for i, e in E.items():
    cambios = {}
    for campo in ("enunciado", "solucion"):
        t = e[campo]
        # solo dentro de $...$ se usa {.}; fuera de math, el punto de miles queda igual
        partes = re.split(r"(?<!\\)\$", t)
        for k in range(1, len(partes), 2):
            partes[k] = MILES.sub("{.}", partes[k])
        nuevo = "$".join(partes)
        if nuevo != t:
            cambios[campo] = nuevo
    for campo, nuevo in cambios.items():
        P.append(dict(id=f"{i}-{campo}-miles", ejercicio=i, tipo="formato", campo=campo, actual=e[campo], propuesta=nuevo,
                      enunciado=e["enunciado"], solucion=e["solucion"],
                      motivo="Separador de miles dentro de una fórmula: el banco usa {.} para que el punto no se lea como decimal."))

os.makedirs("salida/auditoria", exist_ok=True)
json.dump(P, open("salida/auditoria/lote1.json", "w"), ensure_ascii=False, indent=1)
import collections
print(len(P), collections.Counter(p["tipo"] for p in P))
