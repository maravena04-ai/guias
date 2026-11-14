"""completar_secciones.py · Completa las secciones cortas o de un solo nivel, para el generador de guías.

Para cada sección del banco que tiene un generador (las de la ampliación y las originales cuyo título y subtema
coinciden con uno), agrega ejercicios nuevos a esa misma sección, con su instrucción:
  1. si le falta un nivel de dificultad que el generador sabe hacer, agrega 2 de ese nivel;
  2. si tiene menos de MINIMO ejercicios, la completa hasta MINIMO, eligiendo el nivel que menos tiene.
No toca ningún ejercicio existente ni sus ids: los nuevos van al final, con ids a continuación del mayor,
"origen": "completar" y "verificado": false (pasan por el menú de aprobación). Es idempotente: primero quita lo que
agregó la vez anterior. Las secciones sin generador (desafíos, problemas escritos a mano) no se tocan.

Uso (desde la raíz):  python3 herramientas/fabricas/completar_secciones.py [COD ...]"""
import collections
import json
import os
import random
import sys
import zlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from algebra_ampliacion import RAIZ, _norm, habilidad_ejercicio  # noqa: E402

ORIGEN = "completar"
MINIMO = 8
POR_NIVEL_FALTANTE = 2


def todos_los_specs():
    import amp_basica
    import amp_media1
    import amp_media2
    import amp_media34
    from numeros_ampliacion import specs as specs_numeros
    alg = {}
    for m in (amp_basica, amp_media1, amp_media2, amp_media34):
        alg.update(m.SPECS)
    return {"algebra": alg, "numeros": specs_numeros()}


def completar(cod, eje, fabrica):
    cat = json.load(open(os.path.join(RAIZ, "curriculo", f"{eje}.json"), encoding="utf-8"))
    ent = next(c for c in cat["contenidos"] if c["id"] == cod)
    ruta = os.path.join(RAIZ, ent["carpeta"], "ejercicios.json")
    doc = json.load(open(ruta, encoding="utf-8"))
    ej = [e for e in doc["ejercicios"] if e.get("origen") != ORIGEN]
    vistos = {_norm(e["enunciado"]) for e in ej}
    specs = fabrica()
    for x in specs:
        x.sub = x.sub if x.sub.startswith(cod) else f"{cod}-{x.sub}"
    por_clave = {(x.sub, x.titulo): x for x in specs}
    sig = max(int(e["id"].rsplit("-E", 1)[1]) for e in ej) + 1
    nuevos, resumen = [], collections.Counter()
    for s in doc["banco"]["secciones"]:
        propios = [e for e in ej if e["seccion"] == s["n"]]
        if not propios:
            continue
        sub = s.get("subtema") or collections.Counter(e["subtema"] for e in propios).most_common(1)[0][0]
        x = por_clave.get((sub, s["titulo"]))
        if x is None:
            continue
        cnt = collections.Counter(e["dificultad"] for e in propios)
        pedir = []
        for d in x.difs:
            if cnt[d] == 0:
                pedir += [d] * POR_NIVEL_FALTANTE
                cnt[d] += POR_NIVEL_FALTANTE
        n = len(propios) + len(pedir)
        while n < MINIMO:
            d = min(x.difs, key=lambda d: (cnt[d], "MBA".index(d)))
            pedir.append(d)
            cnt[d] += 1
            n += 1
        if not pedir:
            continue
        rng = random.Random(zlib.crc32(f"{cod}|{s['titulo']}|{s['n']}|{ORIGEN}".encode()))
        hechos = []
        for d in sorted(pedir, key="BMA".index):
            for _ in range(120):
                r = x.gen(d, rng)
                if r is None or _norm(r[0]) in vistos:
                    continue
                vistos.add(_norm(r[0]))
                hechos.append((d, r[0], r[1]))
                break
        for d, e, sol in hechos:
            instr = s.get("instruccion") or x.instruccion
            act = s.get("actividad") or propios[0].get("actividad") or x.actividad
            reg = {"id": f"{cod}-E{sig:03d}", "subtema": sub, "actividad": act, "dificultad": d,
                   "instruccion": instr, "instruccion_original": instr, "enunciado": e, "solucion": sol,
                   "verificado": False, "seccion": s["n"], "origen": ORIGEN}
            if eje == "algebra":
                reg["habilidad"] = x.hab or habilidad_ejercicio(reg)
                reg["habilidad_verificada"] = False
            nuevos.append(reg)
            sig += 1
        resumen["secciones"] += 1
        resumen["ejercicios"] += len(hechos)
        resumen["sin_lograr"] += len(pedir) - len(hechos)
    doc["ejercicios"] = ej + nuevos
    with open(ruta, "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False, indent=1)
        f.write("\n")
    if resumen["secciones"]:
        print(f"{cod}: {resumen['secciones']} secciones, +{resumen['ejercicios']} ejercicios"
              + (f" ({resumen['sin_lograr']} no se pudieron generar)" if resumen["sin_lograr"] else ""))
    return resumen


if __name__ == "__main__":
    S = todos_los_specs()
    pedidos = sys.argv[1:]
    tot = collections.Counter()
    for eje, fabs in S.items():
        for cod, fab in fabs.items():
            if pedidos and cod not in pedidos:
                continue
            tot += completar(cod, eje, fab)
    print("Total:", dict(tot))
