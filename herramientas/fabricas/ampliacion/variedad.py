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

Además agrega preguntas de alternativas (plantillas en variedad_<nivel>_sm.py) de tres tipos: «¿en qué paso está
el error?», problemas en contexto con distractores sacados de errores típicos, y afirmaciones I, II y III. Cada
plantilla devuelve (dificultad, habilidad, enunciado, correcta, [(distractor, error), ×3]); el orden de las
alternativas se sortea con semilla fija.

Uso (desde la raíz):  python3 herramientas/fabricas/ampliacion/variedad.py 7B [8B ...] [--informe]
Después: python3 herramientas/figuras_svg.py (si hubo figuras) y python3 herramientas/validar.py"""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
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
RAIZ = os.path.abspath(__file__).split(os.sep + "herramientas" + os.sep)[0]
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
                    if not c or not c[3] or not c[4] or norm(c[3]) in vistos:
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


def agregar_items(nivel, informe=False):
    try:
        PLANTILLAS = importlib.import_module(f"variedad_{nivel.lower()}_sm").PLANTILLAS
    except ModuleNotFoundError:
        return
    total = 0
    for f in sorted(glob.glob(os.path.join(RAIZ, "contenido", "*", nivel, "*", "items.json"))):
        d = json.load(open(f, encoding="utf-8"))
        L = d["items"]
        subs = {x["subtema"] for x in L}
        hechos = {x["subtema"] for x in L if x.get("origen") == ORIGEN}
        vistos = {norm(x["enunciado"]) for x in L}
        nums = [int(m.group(1)) for x in L if (m := re.search(r"-SM(\d+)$", x["id"]))]
        nmax = max(nums) if nums else 0
        nuevos = []
        for sub, plantillas in PLANTILLAS.items():
            if sub not in subs or sub in hechos:
                continue
            r = random.Random(semilla(sub + "SM"))
            for p in plantillas:
                for _ in range(400):
                    try:
                        c = p(r)
                    except (ValueError, ZeroDivisionError, StopIteration):
                        continue
                    if not c or norm(c[2]) in vistos:
                        continue
                    if len(c) == 6:  # orden fijo: (dif, hab, enunciado, alternativas, índice correcta, {índice: error})
                        dif, hab, enun, alts, ci, errs = c
                    else:
                        dif, hab, enun, ok, malas = c
                        alts = [ok] + [m[0] for m in malas]
                    if len({norm(a) for a in alts}) < 4:
                        continue
                    break
                else:
                    print(f"  ! {sub} · {p.__name__}: sin pregunta")
                    continue
                vistos.add(norm(enun))
                letras = "ABCD"
                if len(c) == 6:
                    alternativas, clave = alts, letras[ci]
                    errores = {letras[k]: v for k, v in errs.items()}
                else:
                    orden = list(range(4))
                    r.shuffle(orden)
                    alternativas = [alts[k] for k in orden]
                    clave = letras[orden.index(0)]
                    errores = {letras[orden.index(k + 1)]: malas[k][1] for k in range(3)}
                nmax += 1
                nuevos.append({
                    "id": f"{d['contenido']}-SM{nmax}", "subtema": sub, "tipo": "seleccion_multiple", "dificultad": dif,
                    "enunciado": enun, "alternativas": alternativas, "clave": clave,
                    "errores": dict(sorted(errores.items())), "habilidad": hab, "habilidad_verificada": False,
                    "verificado": True, "revision": {"estado": "pendiente", "fecha": "", "obs": ""}, "origen": ORIGEN})
        if nuevos:
            total += len(nuevos)
            print(f"{d['contenido']}: +{len(nuevos)} alternativas")
            if not informe:
                d["items"] = L + nuevos
                escribir(f, d)
    print(f"Alternativas nuevas en {nivel}: {total}")


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    for nv in args:
        agregar(nv, "--informe" in sys.argv)
        agregar_items(nv, "--informe" in sys.argv)
