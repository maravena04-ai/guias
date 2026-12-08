#!/usr/bin/env python3
"""Ajuste de la mezcla de dificultad por criterio (debilidad 2 de la auditoría, 06-12-2026).

La dificultad B/M/A del banco es una estimación de las fábricas: no está medida con estudiantes. En 40 contenidos
la mezcla de ítems se alejaba de la meta 35 % B / 45 % M / 20 % A (regla 9), casi siempre por exceso de M.

Este script NO inventa datos: dentro de cada contenido que está fuera de la meta, ordena las preguntas por un
puntaje de complejidad (largo, operaciones, fracciones, decimales, negativos, potencias, contexto, pasos
encadenados, varias preguntas, habilidad Modelar/Argumentar, pasos de la solución), normalizado por tipo de
pregunta, y mueve un nivel solo las más extremas del nivel que sobra (la M más simple pasa a B, la M más compleja
pasa a A, etc.) hasta quedar a menos de 8 puntos de la meta. Así cambia lo mínimo.

Cada registro movido queda con dificultad_revision = {estado: "revisada", criterio, fecha, anterior}. La
dificultad no forma parte de la huella. La medición real con estudiantes se hace con herramientas/calibrar.py.
Es idempotente: siempre parte de la dificultad anterior.

Uso: python3 herramientas/fabricas/habilidades/dificultad.py [--informe]
"""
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
import statistics
import sys
import re

RAIZ = os.path.abspath(__file__).split(os.sep + "herramientas" + os.sep)[0]
META = {"B": 0.35, "M": 0.45, "A": 0.20}
TOL = 0.08
FECHA = "2026-12-06"
CRITERIO = "puntaje de complejidad dentro del contenido (fabricas/habilidades/dificultad.py)"

def limpio(s): return re.sub(r'\[\[fig:[^\]]*\]\]','',str(s or ''))
def feats(x):
    e=limpio(x.get('enunciado',''))
    extra=' '.join(str(v) for k in ('columna_a','pares','afirmaciones') for v in ([x.get(k)] if x.get(k) else []))
    alts=' '.join(str(a) for a in (x.get('alternativas') or []))
    e=e+' '+limpio(extra)+' '+limpio(alts)[:200]
    math=' '.join(re.findall(r'\$([^$]*)\$',e))
    f={}
    f['len']=len(re.sub(r'\$[^$]*\$','M',e))
    f['nmath']=len(re.findall(r'\$',e))//2
    f['ops']=len(re.findall(r'[+\-\\cdot:×÷=<>]|\\cdot|\\frac|\\dfrac|\^|\\sqrt|\\log',math))
    f['frac']=len(re.findall(r'\\d?frac',math))
    f['dec']=len(re.findall(r'\d\{,\}\d',math))
    f['neg']=len(re.findall(r'(^|[(\s=+])-\d',math))
    f['pot']=len(re.findall(r'\^',math))
    f['ctx']=1 if re.search(r'[A-ZÁÉÍÓÚ][a-záéíóú]+ (tiene|compr|pag|vend|gast|recorr|ahorr)|\b(tienda|precio|kg|km|litros|pesos|\$\\,|personas|estudiantes|curso)\b',e) else 0
    f['multi']=len(re.findall(r'\b(luego|después|además|y luego|primero|finalmente|y se|mientras)\b',e,re.I))
    f['preg']=e.count('?')
    f['fig']=1 if '[[fig:' in str(x.get('enunciado','')) else 0
    f['sol']=len(str(x.get('solucion','')))
    f['pasos']=str(x.get('solucion','')).count('\\\\')+str(x.get('solucion','')).count('=')
    f['hab']={'Argumentar':1,'Modelar':1}.get(x.get('habilidad'),0)
    return f
def score(x):
    f=feats(x)
    s=(min(f['len'],250)/50 + min(f['ops'],20)*0.25 + f['frac']*0.4 + f['dec']*0.2 + f['neg']*0.2 + f['pot']*0.2
       + f['ctx']*0.6 + f['multi']*0.8 + (f['preg']-1>0)*0.8 + f['hab']*0.8 + min(f['pasos'],12)*0.3)
    return s
import statistics, collections
def scores_rel(L):
    """Puntaje de complejidad normalizado por tipo de pregunta dentro del contenido (z-score)."""
    por=collections.defaultdict(list)
    for x in L: por[x.get('tipo','ej')].append(x)
    out={}
    for t,G in por.items():
        v=[score(x) for x in G]; m=statistics.mean(v); sd=statistics.pstdev(v) or 1
        for x,s in zip(G,v): out[x['id']]=(s-m)/sd
    return out


def original(x):
    return (x.get("dificultad_revision") or {}).get("anterior", x["dificultad"])


def decidida(x):
    """Lo que el docente confirmó o rechazó en la página de revisión no se vuelve a mover."""
    return (x.get("dificultad_revision") or {}).get("estado") in ("confirmada", "rechazada")


def plan(L):
    t = len(L)
    sc = scores_rel(L)
    lab = {x["id"]: (x["dificultad"] if decidida(x) else original(x)) for x in L}
    orig = dict(lab)
    fijas = {x["id"] for x in L if decidida(x)}
    orden = "BMA"
    for _ in range(t):
        c = collections.Counter(lab.values())
        o = {k: c[k] / t - META[k] for k in META}
        if all(abs(v) <= TOL for v in o.values()):
            break
        exc = max(o, key=o.get)
        fal = min(o, key=o.get)
        paso = orden[orden.index(exc) + (1 if orden.index(fal) > orden.index(exc) else -1)]
        cand = [i for i in lab if lab[i] == exc and lab[i] == orig[i] and i not in fijas]  # cada pregunta se mueve un solo nivel
        if not cand:
            break
        sube = orden.index(paso) > orden.index(exc)
        i = (max if sube else min)(cand, key=lambda i: sc[i])
        lab[i] = paso
    return lab


def main():
    informe = "--informe" in sys.argv
    cambios = collections.Counter()
    for nom in ("items", "ejercicios"):
        for p in sorted(glob.glob(os.path.join(RAIZ, "contenido", "*", "*", "*", f"{nom}.json"))):
            d = json.load(open(p, encoding="utf-8"))
            lab = plan(d[nom])
            mod = False
            for x in d[nom]:
                if decidida(x):
                    continue
                ant = original(x)
                nuevo = lab[x["id"]]
                if nuevo != ant:
                    cambios[(nom, ant, nuevo)] += 1
                    rv = {"estado": "revisada", "criterio": CRITERIO, "fecha": FECHA, "anterior": ant}
                    if x["dificultad"] != nuevo or x.get("dificultad_revision") != rv:
                        x["dificultad"] = nuevo
                        x["dificultad_revision"] = rv
                        mod = True
                elif "dificultad_revision" in x or x["dificultad"] != ant:
                    x["dificultad"] = ant
                    x.pop("dificultad_revision", None)
                    mod = True
            if mod and not informe:
                with open(p, "w", encoding="utf-8") as f:
                    json.dump(d, f, ensure_ascii=False, indent=1)
                    f.write("\n")
    print(f"{sum(cambios.values())} registros cambian de dificultad")
    for (nom, a, b), n in sorted(cambios.items()):
        print(f"  {nom}: {a} → {b}: {n}")


if __name__ == "__main__":
    main()
