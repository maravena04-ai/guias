"""equilibrar_niveles.py · Agrega los niveles de dificultad que faltan en secciones que traían uno solo.

Las secciones originales de las fichas de Números traían muchas veces un solo nivel (solo B, solo M o solo A).
Para cada sección de MAPA, revisada a mano, se usa el generador que hace exactamente ese tipo de ejercicio y se
agregan POR_NIVEL ejercicios de cada nivel que falta, con la instrucción de la sección. Se dejan fuera las
secciones sin un generador equivalente: verdadero o falso, detecta el error, número que falta con otro formato,
desafíos, y las que numeran sus ejercicios en la instrucción («1 a 4 … 5 a 8»).

No toca lo existente: los nuevos van al final, "origen": "equilibrar", "verificado": false. Es idempotente.
Uso (desde la raíz):  python3 herramientas/fabricas/equilibrar_niveles.py"""
import collections
import json
import os
import random
import re
import sys
import zlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from algebra_ampliacion import RAIZ, _norm  # noqa: E402
from completar_secciones import todos_los_specs  # noqa: E402

ORIGEN = "equilibrar"
POR_NIVEL = 2
# (contenido, n° de sección): título del generador equivalente (del mismo subtema)
MAPA = {
    ("7B-NUM-FRAC", 1): "Representación de fracciones", ("7B-NUM-FRAC", 12): "Problemas con fracciones",
    ("7B-NUM-PORC", 4): "¿Qué porcentaje es?", ("7B-NUM-PORC", 9): "Problemas con porcentajes",
    ("7B-NUM-PORC", 11): "Más de $100\\%$ y menos de $1\\%$", ("7B-NUM-PORC", 13): "Porcentajes y proporciones",
    ("7B-NUM-POT", 2): "Descomposición", ("7B-NUM-POT", 3): "Multiplicación por potencias de 10",
    ("7B-NUM-POT", 6): "Problemas con potencias de 10",
    ("8B-NUM-RAC", 11): "Problemas con racionales",
    ("8B-NUM-POT", 1): "Cuadrados", ("8B-NUM-POT", 2): "Multiplicación iterada", ("8B-NUM-POT", 3): "Producto de igual base",
    ("8B-NUM-POT", 4): "División de igual base", ("8B-NUM-POT", 6): "Problemas con potencias",
    ("8B-NUM-POT", 8): "Multiplicación iterada", ("8B-NUM-POT", 9): "Producto de igual base",
    ("8B-NUM-POT", 10): "Producto de igual exponente", ("8B-NUM-POT", 13): "Cubos", ("8B-NUM-POT", 14): "Potencias y crecimiento",
    ("8B-NUM-RAIZ", 2): "Estimación de raíces", ("8B-NUM-RAIZ", 3): "Raíz de fracciones y decimales",
    ("8B-NUM-RAIZ", 4): "Operaciones combinadas con raíces", ("8B-NUM-RAIZ", 5): "Problemas con raíces",
    ("8B-NUM-RAIZ", 7): "Aproximación a la décima", ("8B-NUM-RAIZ", 8): "Raíz de fracciones y decimales",
    ("8B-NUM-RAIZ", 9): "Raíz de fracciones y decimales", ("8B-NUM-RAIZ", 12): "Raíces en geometría",
    ("8B-NUM-RAIZ", 14): "Raíces de números grandes", ("8B-NUM-RAIZ", 15): "Raíces en la recta numérica",
    ("8B-NUM-PORC", 1): "Aumentos porcentuales", ("8B-NUM-PORC", 2): "El porcentaje como factor",
    ("8B-NUM-PORC", 4): "Variación entre dos valores", ("8B-NUM-PORC", 7): "Valor inicial",
    ("8B-NUM-PORC", 9): "Problemas de variación porcentual", ("8B-NUM-PORC", 17): "Variaciones en tablas",
    ("1M-NUM-POT", 2): "Exponente negativo", ("1M-NUM-POT", 3): "Multiplicación de potencias",
    ("1M-NUM-POT", 5): "Reducción de expresiones", ("1M-NUM-POT", 6): "Crecimiento y decrecimiento",
    ("1M-NUM-POT", 18): "Reducción de expresiones",
    ("2M-NUM-REAL", 1): "Conjuntos numéricos", ("2M-NUM-REAL", 6): "Conjuntos numéricos", ("2M-NUM-REAL", 9): "Orden de reales",
    ("2M-NUM-REAL", 11): "Ubicación en la recta", ("2M-NUM-REAL", 12): "Problemas con reales",
    ("2M-NUM-REAL", 13): "Operaciones y clausura", ("2M-NUM-REAL", 16): "Densidad",
    ("2M-NUM-REAL", 18): "La irracionalidad de la raíz de 2",
    ("2M-NUM-RAIZ", 1): "Raíces enésimas", ("2M-NUM-RAIZ", 2): "Simplificación de raíces", ("2M-NUM-RAIZ", 3): "Producto de raíces",
    ("2M-NUM-RAIZ", 4): "Adición y sustracción de raíces", ("2M-NUM-RAIZ", 6): "Problemas con raíces",
    ("2M-NUM-RAIZ", 8): "Introducción de factores", ("2M-NUM-RAIZ", 9): "Producto de raíces",
    ("2M-NUM-RAIZ", 10): "Adición y sustracción de raíces", ("2M-NUM-RAIZ", 11): "Racionalización",
    ("2M-NUM-RAIZ", 14): "Raíces enésimas", ("2M-NUM-RAIZ", 15): "Productos con raíces", ("2M-NUM-RAIZ", 16): "Raíz de una raíz",
    ("2M-NUM-RAIZ", 18): "Estimación con raíces",
    ("2M-NUM-POT", 1): "Exponente racional", ("2M-NUM-POT", 9): "Ecuaciones", ("2M-NUM-POT", 16): "Potencia de potencia",
    ("2M-NUM-POT", 18): "Exponente racional",
    ("2M-NUM-LOG", 3): "Logaritmo de un cociente", ("2M-NUM-LOG", 5): "Problemas con logaritmos",
    ("2M-NUM-LOG", 7): "Potencias y logaritmos", ("2M-NUM-LOG", 8): "Logaritmo de una potencia", ("2M-NUM-LOG", 10): "Ecuaciones",
    ("2M-NUM-LOG", 11): "Problemas con logaritmos", ("2M-NUM-LOG", 15): "Fracciones y raíces",
    ("4M-NUM-FIN", 1): "Simple y compuesto", ("4M-NUM-FIN", 2): "Períodos de capitalización", ("4M-NUM-FIN", 4): "Cuotas fijas",
    ("4M-NUM-FIN", 10): "Interés simple", ("4M-NUM-FIN", 11): "Interés compuesto", ("4M-NUM-FIN", 20): "Índices económicos",
    ("4M-NUM-FIN", 21): "Costo de créditos",
}


FORMATO_AJENO = re.compile(r"error|compañer|\\bdice\\b|escribió|verdader|\\\\square|¿es correcto|¿tiene razón", re.I)


def ajeno(enunciado, solucion, actividad):
    """El generador, en algunos niveles, cambia de formato (detecta el error, verdadero o falso, número que falta).
    En una sección que no es de ese formato, ese ejercicio no sirve."""
    if actividad in ("detecta_el_error", "numero_que_falta"):
        return False
    return bool(FORMATO_AJENO.search(enunciado)) or bool(re.match(r"\s*\$?\\?(textbf\{)?[VF][\s:.\}$]", solucion))


def main():
    specs = todos_los_specs()["numeros"]
    cat = json.load(open(os.path.join(RAIZ, "curriculo", "numeros.json"), encoding="utf-8"))
    tot, avisos = collections.Counter(), []
    for c in cat["contenidos"]:
        pedidos = {n: t for (cod, n), t in MAPA.items() if cod == c["id"]}
        if not pedidos:
            continue
        ruta = os.path.join(RAIZ, c["carpeta"], "ejercicios.json")
        doc = json.load(open(ruta, encoding="utf-8"))
        ej = [e for e in doc["ejercicios"] if e.get("origen") != ORIGEN]
        vistos = {_norm(e["enunciado"]) for e in ej}
        sp = specs[c["id"]]()
        for x in sp:
            x.sub = x.sub if x.sub.startswith(c["id"]) else f"{c['id']}-{x.sub}"
        sig = max(int(e["id"].rsplit("-E", 1)[1]) for e in ej) + 1
        secs = {s["n"]: s for s in doc["banco"]["secciones"]}
        nuevos = []
        for n, titulo in sorted(pedidos.items()):
            s = secs[n]
            propios = [e for e in ej if e["seccion"] == n]
            sub = collections.Counter(e["subtema"] for e in propios).most_common(1)[0][0]
            x = next((y for y in sp if y.titulo == titulo and y.sub == sub), None)
            if x is None:
                avisos.append(f"{c['id']} S{n:02d}: no hay generador «{titulo}» en {sub}")
                continue
            tiene = {e["dificultad"] for e in propios}
            faltan = [d for d in "BMA" if d not in tiene and d in x.difs]
            rng = random.Random(zlib.crc32(f"{c['id']}|{n}|{ORIGEN}".encode()))
            for d in faltan:
                hechos = 0
                for _ in range(200):
                    if hechos == POR_NIVEL:
                        break
                    r = x.gen(d, rng)
                    if r is None or _norm(r[0]) in vistos or ajeno(r[0], r[1], propios[0]["actividad"]):
                        continue
                    vistos.add(_norm(r[0]))
                    instr = s.get("instruccion") or ""
                    nuevos.append({"id": f"{c['id']}-E{sig:03d}", "subtema": sub, "actividad": propios[0]["actividad"],
                                   "dificultad": d, "instruccion": instr, "instruccion_original": instr, "enunciado": r[0],
                                   "solucion": r[1], "verificado": False, "seccion": n, "origen": ORIGEN})
                    sig += 1
                    hechos += 1
                tot["ejercicios"] += hechos
                if hechos < POR_NIVEL:
                    avisos.append(f"{c['id']} S{n:02d}: solo {hechos} de nivel {d}")
            tot["secciones"] += 1
        doc["ejercicios"] = ej + nuevos
        with open(ruta, "w", encoding="utf-8") as f:
            json.dump(doc, f, ensure_ascii=False, indent=1)
            f.write("\n")
    print(dict(tot))
    for a in avisos:
        print("  aviso:", a)


if __name__ == "__main__":
    main()
