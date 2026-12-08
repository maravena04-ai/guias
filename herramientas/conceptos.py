"""conceptos.py · Lista automática de conceptos para el orden académico (regla 42, mejora del 08-12-2026).

Antes la regla 42 revisaba solo una lista de conceptos escrita a mano (tangente, vector, volumen…). Ahora la lista
sale de los nombres de todas las temáticas: una palabra del nombre de una temática es un concepto si casi siempre
(80 % o más de las veces) que aparece en un enunciado del banco, ese enunciado es de un contenido que la enseña.
Así quedan fuera las palabras de todos los días («cantidad», «datos») y entran las técnicas («histograma»,
«discriminante», «percentil»). La lista escrita a mano de secuencia.py se mantiene y se suma a esta.

Uso (desde la raíz):  python3 herramientas/conceptos.py      (reescribe curriculo/conceptos_auto.json)
Correrlo de nuevo cuando se agreguen temáticas o contenidos.
"""
import collections
import glob
import json
import os
import re
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "herramientas"))
import armar_guia as A  # noqa: E402
import secuencia as S  # noqa: E402

SALIDA = os.path.join(RAIZ, "curriculo", "conceptos_auto.json")
MIN_VECES, MIN_CONCENTRACION = 5, 0.8
# palabras de nombres de temáticas que no son materia (genéricas o con otro sentido en un enunciado)
GENERICAS = set("""problema problemas calculo elemento propiedade propiedad aplicacione aplicacion figura cuerpo angulo
triangulo numero ecuacione ecuacion relacion concepto introduccion basica basico notable situacione modelo
representacion grafica tabla lectura dato medida unidad general otros sistema operacione operacion interpretacion
construccion escala mediante entre contexto valor valore forma usando calcular funcion media simple fija presente
comune numerica tecnica variable secuencia mixto relativa absoluta orientacion paseo cajon sombra espejo compa
perfecto factore cuota credito espiral gravedad decimal clase espacio anual principio cambio factor razon intervalo
rango circular corona""".split())


def palabras(t):
    t = re.sub(r"\$[^$]*\$", " ", S._sin_tilde(t or ""))
    return {S._singular(w) for w in re.findall(r"[a-zñ]{5,}", t)}


def calcular():
    ns = A.nombres_subtemas()
    nombres = {s: palabras(n) for s, n in ns.items()}
    por_cont = collections.defaultdict(set)
    for s, ws in nombres.items():
        por_cont[s.rsplit("-", 1)[0]] |= ws
    cand = set().union(*nombres.values()) - GENERICAS
    tot, den = collections.Counter(), collections.Counter()
    for f in glob.glob(os.path.join(RAIZ, "contenido", "*", "*", "*", "ejercicios.json")) + \
            glob.glob(os.path.join(RAIZ, "contenido", "*", "*", "*", "items.json")):
        d = json.load(open(f, encoding="utf-8"))
        for r in d.get("ejercicios", []) + d.get("items", []):
            ws = palabras(r.get("enunciado", "")) & cand
            cont = r["subtema"].rsplit("-", 1)[0]
            for w in ws:
                tot[w] += 1
                den[w] += w in por_cont[cont]
    return sorted(w for w in cand if tot[w] >= MIN_VECES and den[w] / tot[w] >= MIN_CONCENTRACION)


def main():
    lista = calcular()
    with open(SALIDA, "w", encoding="utf-8") as f:
        json.dump({"nota": "Generado por herramientas/conceptos.py (regla 42). No editar a mano.", "conceptos": lista},
                  f, ensure_ascii=False, indent=1)
        f.write("\n")
    print(f"{len(lista)} conceptos en curriculo/conceptos_auto.json")


if __name__ == "__main__":
    main()
