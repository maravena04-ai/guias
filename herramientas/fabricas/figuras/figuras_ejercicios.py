"""figuras_ejercicios.py · Ejercicios de desarrollo con figura en las unidades de funciones (auditoría, 07-12-2026).

La regla 18 de docs/REGLAS_GUIAS.md pide que entre el 40 % y el 60 % de las preguntas de una guía de una unidad con
gráficos lleven figura. En las guías teórico-prácticas de funciones casi ningún ejercicio de desarrollo traía una
(entre 0 % y 3 % del banco), así que la guía avisaba «solo 8 de 114 preguntas traen figura».

Esta fábrica agrega, en cada temática, varias plantillas de ejercicios que se responden mirando una gráfica (leer
datos, reconocer la función, comparar curvas, interpretar un contexto). Cada plantilla tiene una redacción propia
(es otro «problema» para la regla 30) y se usa en pocas versiones con otros números. La respuesta la calcula el
código, por eso van con verificado: true; la revisión del docente queda pendiente. No modifica ningún ejercicio
existente: solo agrega ejercicios y secciones nuevas.

  herramientas/fabricas/figuras/figej/<contenido sin guiones>.py   (por ejemplo figej/b8_alg_afin.py para 8B-ALG-AFIN)

Cada módulo define PLANTILLAS = {número de subtema: [plantillas]}. Una plantilla es una función (r, F, dif) que
recibe un generador aleatorio, el registro de figuras F (F(tikz) devuelve la marca [[fig:...]]) y una dificultad
sugerida, y devuelve dict(enunciado, solucion, dificultad) o None si con esos números no sirve. El decorador
@plantilla de figej/comun.py le da el título de la sección, la instrucción, la actividad y la habilidad.

Lo agregado lleva "origen": "figuras_ejercicios", figuras <contenido>-Jnnn y revision.estado "pendiente". Es
idempotente: al volver a correr, rehace solo lo suyo y conserva la revisión del docente de lo que sale igual.

Uso (desde la raíz):  python3 herramientas/fabricas/figuras/figuras_ejercicios.py [CONTENIDO ...] [--informe]
Después: python3 herramientas/figuras_svg.py <contenido>-J ... y python3 herramientas/validar.py"""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import glob
import importlib
import json
import os
import random
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(__file__).split(os.sep + "herramientas" + os.sep)[0]
sys.path[:0] = [AQUI, os.path.join(AQUI, "figej"), os.path.join(RAIZ, "herramientas", "web")]
from forma import grupo  # noqa: E402
from graficos_complemento import RegP, firma  # noqa: E402

ORIGEN = "figuras_ejercicios"
LETRA = "J"
VERSIONES = 3          # versiones (otros números) de cada plantilla
CONTENIDOS = ["7B-GEO-TRI", "7B-GEO-ANG", "7B-GEO-AREA", "7B-GEO-CART", "7B-GEO-CIRC", "7B-GEO-SEC", "8B-GEO-ISO", "8B-GEO-PIT", "8B-GEO-PRIS", "1M-GEO-HOM", "1M-GEO-SEM", "1M-GEO-CONO", "2M-GEO-ESF", "2M-GEO-TRIG", "2M-GEO-VEC", "3M-GEO-CIRC", "4M-GEO-ANAL", "4M-GEO-FTRIG", "7B-EST-TABL", "7B-EST-MTC", "7B-EST-PROB", "8B-EST-COMB", "8B-EST-POS", "1M-EST-AGRU", "1M-EST-DOS", "1M-EST-PROB", "3M-EST-COND", "3M-EST-DISP", "4M-EST-NORM", "8B-ALG-FUN", "8B-ALG-AFIN", "1M-ALG-RECTA", "1M-ALG-SIST", "2M-ALG-FCUAD", "2M-ALG-INV",
              "2M-ALG-EXP", "3M-ALG-FEXP", "3M-ALG-LOG", "4M-ALG-POT"]
FIG = re.compile(r"\[\[fig:([^\]]+)\]\]")


def modulo(cod):
    n, e, c = cod.split("-")
    nombre = ("b" + n[0] if n.endswith("B") else "m" + n[0]) + f"_{e.lower()}_{c.lower()}"
    return importlib.import_module(nombre)


def catalogo(cod):
    for f in glob.glob(os.path.join(RAIZ, "curriculo", "*.json")):
        try:
            cat = json.load(open(f, encoding="utf-8"))
        except (json.JSONDecodeError, UnicodeDecodeError):
            continue
        for c in cat.get("contenidos", []) if isinstance(cat, dict) else []:
            if c.get("id") == cod:
                return c
    raise KeyError(cod)


def guardar(ruta, d):
    with open(ruta, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
        f.write("\n")


def armar(cod, informe=False):
    cat = catalogo(cod)
    orden = {s["id"]: k for k, s in enumerate(cat["subtemas"])}
    ruta = os.path.join(RAIZ, cat["carpeta"], "ejercicios.json")
    de = json.load(open(ruta, encoding="utf-8"))
    base = [e for e in de["ejercicios"] if e.get("origen") != ORIGEN]
    previas = {e["id"]: e for e in de["ejercicios"] if e.get("origen") == ORIGEN}
    secs = [s for s in de["banco"]["secciones"] if s.get("origen") != ORIGEN]
    plant = modulo(cod).PLANTILLAS
    if informe:
        n = sum(len(v) for v in plant.values())
        print(f"{cod:14} {len(plant)} temáticas · {n} plantillas")
        return
    r = random.Random(f"{ORIGEN}-{cod}")
    F = RegP(cod, LETRA)
    vistos = {firma(e["enunciado"], None) for e in base}
    n_id = max(int(e["id"][-3:]) for e in base)
    n_sec = max(s["n"] for s in secs)
    nuevos, nuevas_secs = [], []
    for sub in sorted(plant, key=lambda s: orden[f"{cod}-{s}"]):
        for k, fn in enumerate(plant[sub]):
            hechos, intentos = [], 0
            difs = ["B", "M", "A"]
            difs = difs[k % 3:] + difs[:k % 3]
            while len(hechos) < VERSIONES and intentos < 300:
                intentos += 1
                x = fn(r, F, difs[len(hechos) % 3])
                if not x:
                    continue
                f = firma(x["enunciado"], F)
                if f in vistos:
                    continue
                assert "[[fig:" in x["enunciado"], (cod, fn.__name__)
                vistos.add(f)
                hechos.append(x)
            if len(hechos) < 2:
                print(f"  aviso: {cod} {fn.__name__} solo dio {len(hechos)} versión(es)")
            if not hechos:
                continue
            n_sec += 1
            nuevas_secs.append({"n": n_sec, "titulo": fn.titulo, "instruccion": fn.instruccion, "columnas": 1,
                                "columnas_solucion": 1, "nota": "", "subtema": f"{cod}-{sub}", "actividad": fn.actividad,
                                "origen": ORIGEN})
            for x in sorted(hechos, key=lambda x: "BMA".index(x["dificultad"])):
                n_id += 1
                assert n_id <= 999, f"{cod}: los ids E tienen tres dígitos"
                e = {"id": f"{cod}-E{n_id:03d}", "subtema": f"{cod}-{sub}", "actividad": fn.actividad,
                     "dificultad": x["dificultad"], "instruccion": fn.instruccion, "instruccion_original": fn.instruccion,
                     "enunciado": x["enunciado"], "solucion": x["solucion"], "verificado": True, "seccion": n_sec,
                     "habilidad": fn.habilidad, "habilidad_verificada": False,
                     "revision": {"estado": "pendiente", "fecha": "", "obs": ""}, "origen": ORIGEN,
                     "plantilla": fn.__name__}
                ant = previas.get(e["id"])
                if ant and all(ant.get(c) == e[c] for c in ("instruccion", "enunciado", "solucion")):
                    e["revision"] = ant["revision"]
                nuevos.append(e)
    # cada sección nueva va después de la última sección de su temática; cada ejercicio, después del último de su
    # temática (los números de sección e id de lo existente no cambian)
    for s in nuevas_secs:
        pos = max([i for i, t in enumerate(secs) if t.get("subtema") == s["subtema"]] or [len(secs) - 1])
        secs.insert(pos + 1, s)
    todos = list(base)
    for e in nuevos:
        pos = max([i for i, t in enumerate(todos) if t["subtema"] == e["subtema"]] or [len(todos) - 1])
        todos.insert(pos + 1, e)
    de["ejercicios"], de["banco"]["secciones"] = todos, secs
    guardar(ruta, de)
    usadas = {k for e in nuevos for k in FIG.findall(e["enunciado"] + e["solucion"])}
    F.escribir(usadas)
    grupos = {grupo(cod, e) for e in nuevos}
    print(f"{cod:14} +{len(nuevos)} ejercicios con figura en {len(nuevas_secs)} secciones · {len(grupos)} problemas "
          f"distintos · {len(usadas)} figuras")


def main():
    solo = [a for a in sys.argv[1:] if not a.startswith("-")]
    for cod in CONTENIDOS:
        if solo and cod not in solo:
            continue
        try:
            modulo(cod)
        except ModuleNotFoundError:
            print(f"{cod:14} (sin plantillas todavía)")
            continue
        armar(cod, "--informe" in sys.argv)


if __name__ == "__main__":
    main()
