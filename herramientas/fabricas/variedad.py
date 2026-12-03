"""variedad.py · Etapa 3 del plan de calidad: más variedad de ejercicios en cada temática (03-12-2026).

La medición del banco mostró que el 70 % de los ejercicios es práctica directa, que casi no hay «detecta el error»
ni desafíos y que los problemas en contexto están casi solo en la temática «Problemas» de cada unidad. Este script
agrega, por temática, ejercicios de otro tipo:

- «detecta el error»: el trabajo de un estudiante con un error típico (sumar numeradores y denominadores, confundir
  MCD con m.c.m., olvidar el signo…). Se pide encontrar el error y escribir el resultado correcto.
- problemas en contexto (rutinarios y no rutinarios), con situaciones cotidianas chilenas.
- desafíos: preguntas que piden razonar más allá del procedimiento.

Las plantillas están en variedad_<nivel>.py: cada una recibe un generador al azar y devuelve
(dificultad, actividad, habilidad, enunciado, solución, instrucción), con la respuesta calculada por código.
Lo agregado lleva "origen": "variedad", verificado: true y revision.estado «pendiente». No modifica ningún
ejercicio existente. Es idempotente: una temática que ya tiene ejercicios de origen «variedad» no recibe más.

Uso (desde la raíz):  python3 herramientas/fabricas/variedad.py 7B [8B ...] [--informe]
Después: python3 herramientas/figuras_svg.py (si hubo figuras) y python3 herramientas/validar.py"""
import collections
import glob
import importlib
import json
import os
import random
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
RAIZ = os.path.dirname(os.path.dirname(AQUI))
ORIGEN = "variedad"
POR_PLANTILLA = 1  # una por plantilla: varias copias de la misma plantilla volverían a ser «el mismo molde»


def norm(s):
    return re.sub(r"\s+|\\mbox|[{}$]", "", s)


def semilla(s):
    return sum((k + 1) * ord(c) for k, c in enumerate(s)) + 3


def escribir(f, d):
    with open(f, "w", encoding="utf-8") as fh:
        json.dump(d, fh, ensure_ascii=False, indent=1)
        fh.write("\n")


def agregar(nivel, informe=False):
    PLANTILLAS = importlib.import_module(f"variedad_{nivel.lower()}").PLANTILLAS
    total, por_act = 0, collections.Counter()
    for f in sorted(glob.glob(os.path.join(RAIZ, "contenido", "*", nivel, "*", "ejercicios.json"))):
        d = json.load(open(f, encoding="utf-8"))
        L = d["ejercicios"]
        subs = {e["subtema"] for e in L}
        hechos = {e["subtema"] for e in L if e.get("origen") == ORIGEN}
        vistos = {norm(e["enunciado"]) for e in L}
        nmax = max(int(m.group(1)) for e in L if (m := re.search(r"-E(\d+)$", e["id"])))
        nuevos = []
        for sub, plantillas in PLANTILLAS.items():
            if sub not in subs or sub in hechos:
                continue
            seccion = collections.Counter(e.get("seccion") for e in L if e["subtema"] == sub).most_common(1)[0][0]
            r = random.Random(semilla(sub))
            for p in plantillas:
                tomados, intentos = 0, 0
                while tomados < POR_PLANTILLA and intentos < 400:
                    intentos += 1
                    try:
                        c = p(r)
                    except (ValueError, ZeroDivisionError, StopIteration):
                        continue
                    if not c or norm(c[3]) in vistos:
                        continue
                    dif, act, hab, enun, sol, instr = c
                    vistos.add(norm(enun))
                    nmax += 1
                    tomados += 1
                    por_act[act] += 1
                    nuevos.append({
                        "id": f"{d['contenido']}-E{nmax:03d}", "subtema": sub, "actividad": act, "dificultad": dif,
                        "instruccion": instr, "instruccion_original": instr, "enunciado": enun, "solucion": sol,
                        "verificado": True, "seccion": seccion, "origen": ORIGEN, "habilidad": hab,
                        "habilidad_verificada": False, "revision": {"estado": "pendiente", "fecha": "", "obs": ""}})
                if tomados < POR_PLANTILLA:
                    print(f"  ! {sub} · {p.__name__}: solo {tomados}")
        if nuevos:
            total += len(nuevos)
            print(f"{d['contenido']}: +{len(nuevos)}")
            if not informe:
                d["ejercicios"] = L + nuevos
                escribir(f, d)
    print(f"Ejercicios nuevos en {nivel}: {total}  {dict(por_act)}")


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    for nv in args:
        agregar(nv, "--informe" in sys.argv)
