"""completar_20.py · Completa a 20 ejercicios cada temática y reemplaza preguntas ambiguas (auditoría 02-12-2026).

1. Ejercicios: la auditoría encontró 71 temáticas con menos de 20 ejercicios, así que una guía con 20 por temática
   no se podía armar. Este script agrega ejercicios nuevos (plantillas de completar_20_plantillas.py, datos al azar
   con semilla fija y respuesta calculada por código) hasta llegar a 20 en cada una, cuidando que haya al menos
   3 por nivel de dificultad. No modifica ningún ejercicio existente.
2. Ángulos (7B-GEO-ANG): 11 preguntas de sumas en grados y minutos tenían dos alternativas que valen lo mismo
   (por ejemplo $84^\\circ 90'$ y $85^\\circ 30'$). Con el visto bueno del docente se marcan «rechazado» (siguen en el
   banco como registro, pero no entran en guías, app ni juegos) y se agregan 11 preguntas nuevas en su lugar, con
   distractores que nunca equivalen a la respuesta.

Lo agregado lleva "origen": "completar_20", verificado: true y revision.estado «pendiente».
Es idempotente: si se vuelve a correr, lo que ya agregó cuenta para los 20 y se conserva tal cual (con su revisión).

Uso (desde la raíz):  python3 herramientas/fabricas/ampliacion/completar_20.py [--informe]
Después: python3 herramientas/validar.py"""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import collections
import glob
import json
import os
import random
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
RAIZ = os.path.abspath(__file__).split(os.sep + "herramientas" + os.sep)[0]
from completar_20_plantillas import PLANTILLAS  # noqa: E402

ORIGEN = "completar_20"
META, MIN_DIF = 20, 3
MEZCLA = {"B": 0.35, "M": 0.45, "A": 0.20}
ANG_AMBIGUAS = ["7B-GEO-ANG-SM09"] + [f"7B-GEO-ANG-SM{k}" for k in range(51, 61)]


def vivo(x):
    return (x.get("revision") or {}).get("estado") != "rechazado"


def norm(s):
    return re.sub(r"\s+|\\mbox|[{}$]", "", s)


def escribir(f, d):
    with open(f, "w", encoding="utf-8") as fh:
        json.dump(d, fh, ensure_ascii=False, indent=1)
        fh.write("\n")


def semilla(s):
    return sum((k + 1) * ord(c) for k, c in enumerate(s))


def completar_ejercicios(informe=False):
    total = 0
    for f in sorted(glob.glob(os.path.join(RAIZ, "contenido", "*", "*", "*", "ejercicios.json"))):
        d = json.load(open(f, encoding="utf-8"))
        L = d["ejercicios"]
        por = collections.defaultdict(list)
        for e in L:
            if vivo(e):
                por[e["subtema"]].append(e)
        vistos = {norm(e["enunciado"]) for e in L}
        nmax = max(int(m.group(1)) for e in L if (m := re.search(r"-E(\d+)$", e["id"])))
        nuevos = []
        for sub, plantillas in PLANTILLAS.items():
            if sub not in por:
                continue
            act = por[sub]
            cnt = collections.Counter(e["dificultad"] for e in act)
            falta = META - len(act)
            if falta <= 0 and min(cnt[k] for k in "BMA") >= MIN_DIF:
                continue
            instr = collections.Counter(e.get("instruccion") or e.get("instruccion_original") for e in act).most_common(1)[0][0]
            seccion = collections.Counter(e.get("seccion") for e in act).most_common(1)[0][0]
            r = random.Random(semilla(sub))
            cand, ya_c = collections.defaultdict(list), set()
            for k in range(1500):
                try:
                    c = plantillas[k % len(plantillas)](r)
                except (ValueError, ZeroDivisionError, StopIteration):
                    continue
                if not c or norm(c[3]) in vistos or norm(c[3]) in ya_c:
                    continue
                ya_c.add(norm(c[3]))
                cand[c[0]].append(c)
            elegidos = []
            while True:
                tot = len(act) + len(elegidos)
                ya = cnt + collections.Counter(c[0] for c in elegidos)
                bajo = [k for k in "BMA" if ya[k] < MIN_DIF and cand[k]]
                if not bajo and tot >= META:
                    break
                opciones = bajo or [k for k in "BMA" if cand[k]]
                if not opciones:
                    print(f"  ! {sub}: no alcanzan las plantillas ({tot})")
                    break
                k = max(opciones, key=lambda k: MEZCLA[k] * (tot + 1) - ya[k])
                elegidos.append(cand[k].pop(0))
            for c in elegidos:
                dif, actividad, hab, enun, sol = c[:5]
                nmax += 1
                vistos.add(norm(enun))
                nuevos.append({
                    "id": f"{d['contenido']}-E{nmax:03d}", "subtema": sub, "actividad": actividad, "dificultad": dif,
                    "instruccion": c[5] if len(c) > 5 else instr, "instruccion_original": c[5] if len(c) > 5 else instr,
                    "enunciado": enun, "solucion": sol, "verificado": True, "seccion": seccion, "origen": ORIGEN,
                    "habilidad": hab, "habilidad_verificada": False, "revision": {"estado": "pendiente", "fecha": "", "obs": ""}})
            if elegidos:
                ya = cnt + collections.Counter(c[0] for c in elegidos)
                print(f"{sub}: {len(act)} -> {len(act) + len(elegidos)}  ({dict(ya)})")
        if nuevos:
            total += len(nuevos)
            if not informe:
                d["ejercicios"] = L + nuevos
                escribir(f, d)
    print(f"Ejercicios nuevos: {total}")


# ------------------------------------------------------------------ ángulos en grados y minutos
def g(m):
    return f"${m // 60}^\\circ\\,{m % 60}'$"


def angulos(informe=False):
    f = os.path.join(RAIZ, "contenido", "geometria", "7B", "ang", "items.json")
    d = json.load(open(f, encoding="utf-8"))
    L = d["items"]
    por_id = {i["id"]: i for i in L}
    hechos = [i for i in L if i.get("origen") == ORIGEN]
    for i_ in ANG_AMBIGUAS:
        it = por_id[i_]
        if it["revision"].get("estado") != "rechazado":
            it["revision"] = {"estado": "rechazado", "fecha": "2026-12-02",
                              "obs": "Dos alternativas valen lo mismo (minutos sin convertir); reemplazada por una pregunta "
                                     "nueva de completar_20 (decisión del docente, auditoría 02-12-2026)."}
    r = random.Random(20261202)
    nmax = max(int(m.group(1)) for i in L if (m := re.search(r"-SM(\d+)$", i["id"])))
    vistos = {norm(i["enunciado"]) for i in L}
    nuevos = []
    while len(hechos) + len(nuevos) < len(ANG_AMBIGUAS):
        a, b = r.randint(10 * 60, 80 * 60), r.randint(10 * 60, 80 * 60)
        if a % 60 + b % 60 < 62 or a % 60 == 0 or b % 60 == 0:
            continue  # que haya que convertir 60' en 1° y que la suma no termine en 0' o 1'
        s = a + b
        sin_llevar = s - 60                       # suma bien los minutos pero no agrega el grado
        de_mas = s + 60                           # agrega dos grados
        resta = (a // 60 + b // 60) * 60 + abs(a % 60 - b % 60)  # resta los minutos
        alts = [s, sin_llevar, de_mas, resta]
        if len(set(alts)) < 4:
            continue
        enun = f"¿Cuál es el resultado de {g(a)[:-1]}+{g(b)[1:]}?"
        if norm(enun) in vistos:
            continue
        orden = list(range(4))
        r.shuffle(orden)
        L4 = "ABCD"
        err = {1: "convierte $60'$ en $1^\\circ$ pero no suma ese grado", 2: "agrega un grado de más",
               3: "resta los minutos en vez de sumarlos"}
        nmax += 1
        vistos.add(norm(enun))
        nuevos.append({
            "id": f"7B-GEO-ANG-SM{nmax}", "subtema": "7B-GEO-ANG-03", "tipo": "seleccion_multiple", "dificultad": "M",
            "enunciado": enun, "alternativas": [g(alts[k]) for k in orden], "clave": L4[orden.index(0)],
            "errores": {L4[p]: err[k] for p, k in enumerate(orden) if k}, "habilidad": "Resolver problemas",
            "habilidad_verificada": False, "verificado": True, "revision": {"estado": "pendiente", "fecha": "", "obs": ""},
            "origen": ORIGEN})
    print(f"Ángulos: {len(ANG_AMBIGUAS)} rechazadas; {len(nuevos)} preguntas nuevas")
    if not informe:
        d["items"] = L + nuevos
        escribir(f, d)


if __name__ == "__main__":
    inf = "--informe" in sys.argv
    angulos(inf)
    completar_ejercicios(inf)
