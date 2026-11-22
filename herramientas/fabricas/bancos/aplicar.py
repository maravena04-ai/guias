"""Ampliación de bancos de ítems (alternativas, verdadero o falso y términos pareados).

Cada módulo de esta carpeta define CARPETA (ruta de contenido/...) e ITEMS, una lista de tuplas creadas con
S(...), V(...) y T(...). Al aplicar, se eliminan los ítems agregados antes por esta herramienta (origen
"ampliacion_bancos") y se vuelven a agregar, de modo que aplicar es idempotente.

  S(subtema, dif, habilidad, enunciado, correcta, (distractor, error), (distractor, error), (distractor, error))
  V(subtema, dif, afirmacion, valor, justificacion)
  T(subtema, dif, instruccion, [(columna A, columna B), ...], sobrantes=())

El subtema se escribe con su número final ("01", "02", ...). La clave se ubica en la letra menos usada del banco
para mantener las claves equilibradas, y la columna B de los pareados se ordena de forma determinista.

Uso: python3 herramientas/fabricas/bancos/aplicar.py modulo [modulo ...]   (sin argumentos: todos)
"""
import collections
import glob
import importlib
import json
import os
import random
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
ORIGEN = "ampliacion_bancos"
HABS = {"R": "Resolver problemas", "P": "Representar", "M": "Modelar", "A": "Argumentar"}
REV = {"estado": "pendiente", "fecha": "", "obs": ""}


def S(sub, dif, hab, enunciado, correcta, d1, d2, d3):
    return ("SM", sub, dif, HABS.get(hab, hab), enunciado, correcta, [d1, d2, d3])


def V(sub, dif, afirmacion, valor, justificacion):
    return ("VF", sub, dif, afirmacion, valor, justificacion)


def T(sub, dif, instr, pares, sobrantes=()):
    return ("TP", sub, dif, instr, pares, list(sobrantes))


def aplicar(nombre):
    mod = importlib.import_module(nombre)
    ruta = os.path.join(RAIZ, mod.CARPETA, "items.json")
    doc = json.load(open(ruta, encoding="utf-8"))
    cod = doc["contenido"]
    base = [i for i in doc["items"] if i.get("origen") != ORIGEN]
    usados = collections.Counter(i["id"][len(cod) + 1:len(cod) + 3] for i in base)
    nums = {t: max([int(i["id"][-2:]) for i in base if i["id"][len(cod) + 1:len(cod) + 3] == t] or [0]) for t in ("SM", "VF", "TP")}
    claves = collections.Counter(i["clave"] for i in base if i["tipo"] == "seleccion_multiple")
    rng = random.Random(cod)
    nuevos = []
    for it in mod.ITEMS:
        t, sub, dif = it[0], f"{cod}-{it[1]}", it[2]
        assert dif in "BMA", it
        nums[t] += 1
        assert nums[t] <= 99, f"{cod}: más de 99 ítems {t}"
        iid = f"{cod}-{t}{nums[t]:02d}"
        if t == "SM":
            _, _, _, hab, enun, corr, dist = it
            assert hab in HABS.values(), it
            textos = [corr] + [d[0] for d in dist]
            assert len(set(textos)) == 4, ("alternativas repetidas", enun, textos)
            k = min("ABCD", key=lambda L: (claves[L], rng.random()))
            claves[k] += 1
            pos = "ABCD".index(k)
            alts = [d[0] for d in dist]
            alts.insert(pos, corr)
            errores = {}
            j = 0
            for L in "ABCD":
                if L != k:
                    errores[L] = dist[j][1]
                    j += 1
            nuevos.append(dict(id=iid, subtema=sub, tipo="seleccion_multiple", dificultad=dif, enunciado=enun,
                               alternativas=alts, clave=k, errores=errores, habilidad=hab, habilidad_verificada=False,
                               verificado=True, revision=dict(REV), origen=ORIGEN))
        elif t == "VF":
            _, _, _, af, val, just = it
            assert isinstance(val, bool), it
            nuevos.append(dict(id=iid, subtema=sub, tipo="verdadero_falso", dificultad=dif, enunciado=af, valor=val,
                               justificacion=just, habilidad="Argumentar", habilidad_verificada=False, verificado=True,
                               revision=dict(REV), origen=ORIGEN))
        else:
            _, _, _, instr, pares, sobr = it
            b = [p[1] for p in pares] + sobr
            assert len(set(b)) == len(b), ("columna B repetida", instr)
            orden = b[:]
            rng.shuffle(orden)
            pr = {str(n + 1): chr(97 + orden.index(p[1])) for n, p in enumerate(pares)}
            nuevos.append(dict(id=iid, subtema=sub, tipo="terminos_pareados", dificultad=dif, enunciado=instr,
                               columna_a=[p[0] for p in pares], columna_b=orden, pares=pr, habilidad="Representar",
                               habilidad_verificada=False, verificado=True, revision=dict(REV), origen=ORIGEN))
    subtemas = {s for s in (i["subtema"] for i in base)}
    teo = json.load(open(os.path.join(RAIZ, mod.CARPETA, "teoria.json"), encoding="utf-8"))
    validos = {b["subtema"] for b in teo["bloques"]} | subtemas
    malos = [i["id"] for i in nuevos if i["subtema"] not in validos]
    assert not malos, ("subtema inexistente", malos)
    for i in nuevos:
        for v in json.dumps(i, ensure_ascii=False):
            assert v not in "\a\b\f\v\r\t", ("carácter de control", i["id"])
    doc["items"] = base + nuevos
    with open(ruta, "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False, indent=1)
        f.write("\n")
    c = collections.Counter(i["tipo"] for i in doc["items"])
    print(f"{cod}: +{len(nuevos)}  SM {c['seleccion_multiple']}  VF {c['verdadero_falso']}  TP {c['terminos_pareados']}"
          f"  claves {dict(sorted(claves.items()))}")


if __name__ == "__main__":
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    nombres = sys.argv[1:] or sorted(os.path.basename(p)[:-3] for p in glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "*.py"))
                                     if not p.endswith(("aplicar.py", "__init__.py")))
    for n in nombres:
        aplicar(n)
