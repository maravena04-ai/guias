"""Preguntas de alternativas tomadas de las evaluaciones y fichas de marcelo (ejes Números, Álgebra y Geometría).

Cada pregunta se ajustó a 4 alternativas, se corrigió cuando la original tenía un error (anotado en "nota") y se
clasificó por contenido, subtema, dificultad y habilidad. La respuesta se comprueba con código (cálculo numérico) antes de
escribirla. Se guardan con "origen": "evaluaciones_docente", códigos SM201 en adelante y revision.estado pendiente.

Las fábricas (graficos_complemento.py y ampliacion_120.py) no cuentan estas preguntas, así que volver a correrlas
no cambia nada de lo que se agregó aquí.

Uso:  python3 herramientas/fabricas/evaluaciones/evaluaciones_docente.py      (idempotente: reemplaza solo lo de este origen)
"""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_H = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)).split(_os.sep + "herramientas")[0], "herramientas")
if _H not in _sys.path:
    _sys.path.append(_H)
import rutas  # noqa: E402  (dónde vive cada figura: carpeta figuras/ de su unidad)
import collections
import json
import os
import sys

import math
import random
from fractions import Fraction

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from evaluaciones_docente_datos import FIGS, PREGUNTAS  # noqa: E402
import evaluaciones_docente_alg1  # noqa: E402,F401  (agregan sus preguntas a PREGUNTAS al importarse)
import evaluaciones_docente_alg2  # noqa: E402,F401
import evaluaciones_docente_alg3  # noqa: E402,F401
import evaluaciones_docente_alg4  # noqa: E402,F401
import evaluaciones_docente_geo1  # noqa: E402,F401
import evaluaciones_docente_geo2  # noqa: E402,F401
import evaluaciones_docente_geo3  # noqa: E402,F401
import evaluaciones_docente_dat1  # noqa: E402,F401

RAIZ = os.path.abspath(__file__).split(os.sep + "herramientas" + os.sep)[0]
ORIGEN = "evaluaciones_docente"
PRIMER_ID = 201
LETRAS = "abcdhkmnpqrstuvwxyz"


def _root(x, n):
    x = float(x)
    return -((-x) ** (1 / n)) if x < 0 and n % 2 else x ** (1 / n)


def _log(x, b=10):
    return math.log(float(x)) / math.log(float(b))


BASE = {"sqrt": lambda x: math.sqrt(float(x)), "root": _root, "log": _log, "R": Fraction, "Abs": abs, "pi": math.pi,
        "math_floor": math.floor, "math_ceil": math.ceil, "round": round,
        "__builtins__": {}}
PRUEBAS = [{c: 1.3 + 0.7 * k + 0.37 * j for j, c in enumerate(LETRAS)} for k in range(3)]


def valores(e):
    """Valor numérico de una expresión (en las letras se prueban tres juegos de valores positivos)."""
    return [float(eval(e, dict(BASE, **p))) for p in PRUEBAS]


def iguales(u, v):
    return all(math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-30) for a, b in zip(u, v))


def verificar(q):
    """Comprueba la clave: con 'v' (valor de cada alternativa) y 'ans' (cálculo del enunciado), solo la clave
    coincide y no hay dos alternativas con el mismo valor; con 'ok', una condición calculada aparte. Las marcadas
    'manual' (afirmaciones conceptuales) se revisaron a mano y quedan con verificado: false."""
    if "ok" in q and not q["ok"]:
        raise AssertionError(f"{q['en'][:60]}: la condición de verificación falla")
    if q.get("v"):
        vals = [valores(x) for x in q["v"]]
        ans = valores(q["ans"])
        for k, x in enumerate(vals):
            assert iguales(x, ans) == (k == q["k"]), f"{q['en'][:70]} | alternativa {'ABCD'[k]}"
        for i in range(4):
            for j in range(i + 1, 4):
                assert not iguales(vals[i], vals[j]), f"{q['en'][:70]} | alternativas {'ABCD'[i]}={'ABCD'[j]}"
    assert len(q["alts"]) == 4 and len(set(q["alts"])) == 4, q["en"][:60]
    assert len(q["err"]) == 4 and not q["err"][q["k"]] and all(q["err"][i] for i in range(4) if i != q["k"])
    return bool(q.get("v") or "ok" in q) and not q.get("manual")


def carpeta_de(cod):
    for raiz, _, archivos in os.walk(f"{RAIZ}/contenido"):
        if "items.json" in archivos:
            with open(f"{raiz}/items.json", encoding="utf-8") as f:
                if json.load(f)["contenido"] == cod:
                    return raiz
    raise KeyError(cod)


TIPOS = {"seleccion_multiple": 0, "verdadero_falso": 1, "terminos_pareados": 2}
# Dentro de cada grupo (tipo, subtema, dificultad) el orden es el que dejan las fábricas al correr en su orden:
# originales y fábricas antiguas, luego estas preguntas, luego graficos_complemento y al final ampliacion_120.
RANGO_ORIGEN = {ORIGEN: 1, "graficos_complemento": 2, "ampliacion_120": 3, "equilibrio_geo": 4}


def ordenar(cod, items):
    """Orden del banco: tipo (alternativas, V o F, pareados), subtema según el catálogo y dificultad B, M, A."""
    orden = {}
    for f in ("numeros", "algebra", "geometria", "datos"):
        with open(f"{RAIZ}/curriculo/{f}.json", encoding="utf-8") as fh:
            for c in json.load(fh)["contenidos"]:
                if c["id"] == cod:
                    orden = {s["id"]: k for k, s in enumerate(c["subtemas"])}
    pos = {i["id"]: k for k, i in enumerate(items)}
    return sorted(items, key=lambda i: (TIPOS.get(i["tipo"], 9), orden.get(i["subtema"], 99),
                                        "BMA".index(i.get("dificultad", "M")), RANGO_ORIGEN.get(i.get("origen"), 0),
                                        pos[i["id"]]))


def escribir_figuras():
    """Escribe figuras/<contenido>-DOCnnn.tex (quita las de este origen que ya no se usan) y genera los .svg."""
    import re
    import subprocess
    patron = re.compile(r"^[0-9][BM]-[A-Z]+-[A-Z]+-DOC\d{3}\.(tex|svg)$")
    for p in rutas.figuras(".tex") + rutas.figuras(".svg"):
        f = os.path.basename(p)
        if patron.match(f) and f.rsplit(".", 1)[0] not in FIGS:
            os.remove(p)
    cambiadas = []
    for k, tz in FIGS.items():
        texto = "\\begin{center}" + tz + "\\end{center}\n"
        ruta = rutas.figura(k, ".tex", crear=True)
        if not (os.path.exists(ruta) and open(ruta, encoding="utf-8").read() == texto and os.path.exists(rutas.figura(k, ".svg"))):
            with open(ruta, "w", encoding="utf-8") as fh:
                fh.write(texto)
            cambiadas.append(k)
    if cambiadas:
        subprocess.run([sys.executable, f"{RAIZ}/herramientas/figuras_svg.py", *cambiadas], check=True)
    print(f"Figuras propias: {len(FIGS)} ({len(cambiadas)} nuevas o cambiadas)")


def main():
    escribir_figuras()
    por_cod = collections.defaultdict(list)
    for q in PREGUNTAS:
        q["verificado"] = verificar(q)
        por_cod[q["cod"]].append(q)
    total = 0
    for cod, qs in sorted(por_cod.items()):
        ruta = f"{carpeta_de(cod)}/items.json"
        with open(ruta, encoding="utf-8") as f:
            di = json.load(f)
        resto = [i for i in di["items"] if i.get("origen") != ORIGEN]
        # La revisión del docente se conserva si la pregunta no cambió (mismo enunciado, alternativas y clave).
        previas = {i["id"]: i for i in di["items"] if i.get("origen") == ORIGEN}
        # equilibrio_geo.py corre después: sus preguntas no cuentan, para que las claves de aquí no cambien
        claves = collections.Counter(i["clave"] for i in resto if i["tipo"] == "seleccion_multiple"
                                     and i.get("origen") != "equilibrio_geo")
        nuevos = []
        for n, q in enumerate(qs):
            alts, err, k = list(q["alts"]), list(q["err"]), q["k"]
            if not q.get("fijo"):  # reparte las claves: mueve la correcta a la letra menos usada
                meta = min("ABCD", key=lambda L: (claves[L], L))
                j = "ABCD".index(meta)
                alts[k], alts[j] = alts[j], alts[k]
                err[k], err[j] = err[j], err[k]
                k = j
            claves["ABCD"[k]] += 1
            item = {"id": f"{cod}-SM{PRIMER_ID + n}", "subtema": f"{cod}-{q['sub']}", "tipo": "seleccion_multiple",
                    "dificultad": q["dif"], "enunciado": q["en"], "alternativas": alts, "clave": "ABCD"[k],
                    "errores": {"ABCD"[i]: err[i] for i in range(4) if i != k},
                    "habilidad": q["hab"], "habilidad_verificada": False, "verificado": q["verificado"],
                    "revision": {"estado": "pendiente", "fecha": "", "obs": q.get("nota", "")},
                    "origen": ORIGEN, "fuente": q["fuente"]}
            antes = previas.get(item["id"])
            if antes and all(antes.get(c) == item[c] for c in ("enunciado", "alternativas", "clave")):
                item["revision"] = antes["revision"]
            nuevos.append(item)
        di["items"] = ordenar(cod, resto + nuevos)
        with open(ruta, "w", encoding="utf-8") as f:
            json.dump(di, f, ensure_ascii=False, indent=1)
            f.write("\n")
        total += len(nuevos)
        print(f"{cod}: {len(nuevos)} preguntas")
    print(f"Total: {total} preguntas de las evaluaciones del docente")


if __name__ == "__main__":
    main()
