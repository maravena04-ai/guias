"""Lote 2 de la auditoría (D10): piloto completo en 7B-NUM-FRAC (ejercicios, ítems y teoría).

Revisión hecha:
- 212 ejercicios: 88 verificados por programa y 124 a mano (incluidas las 10 figuras de E001-E008, E075, E076): 0 errores.
- 58 ítems: clave única, distractores, justificación V/F y pareados recalculados; figuras F014, F023-F026 revisadas: 0 errores.
- Teoría: 13 bloques, ejemplos y ejercicios de práctica recalculados: 1 error (0,125 a fracción).
Propuestas: corrección, dificultad (criterio común), formato de coma decimal {,} y soluciones faltantes de la teoría.
Cada propuesta lleva `ruta` = [archivo, claves...]; en una lista, un texto elige el elemento con ese id o subtema.
Escribe salida/auditoria/lote2.json."""
import json
import os
import re

CONT, DIR = "7B-NUM-FRAC", "contenido/numeros/7B/fracciones/"
D = {f: json.load(open(DIR + f + ".json")) for f in ("ejercicios", "items", "teoria")}
P = []


def ir(ruta):
    x = D[ruta[0]]
    for k in ruta[1:]:
        if isinstance(x, list) and isinstance(k, str):
            x = next(e for e in x if e.get("id") == k or e.get("subtema") == k)
        else:
            x = x[k]
    return x


def prop(pid, ruta, nueva, tipo, motivo, ref, enun="", sol=""):
    P.append(dict(id=pid, ejercicio=ref, contenido=CONT, ruta=ruta, campo=str(ruta[-1]), tipo=tipo,
                  actual=ir(ruta), propuesta=nueva, enunciado=enun, solucion=sol, motivo=motivo))


EJ = {e["id"]: e for e in D["ejercicios"]["ejercicios"]}
IT = {i["id"]: i for i in D["items"]["items"]}

# 1. Corrección (único error encontrado)
b10 = ir(["teoria", "bloques", "7B-NUM-FRAC-10", "ejercicios", "lista", 5])
prop("T10-5-sol", ["teoria", "bloques", "7B-NUM-FRAC-10", "ejercicios", "lista", 5, "solucion"], "$\\dfrac{1}{8}$", "correccion",
     "Error: $0{,}125=\\dfrac{125}{1000}=\\dfrac{1}{8}$. La solución dice solo $125$.", "Teoría 10, práctica 6", b10["enunciado"])

# 2. Dificultad (B: un paso directo; M: dos pasos u operación inversa; A: razonamiento o no rutinario)
DIF = {
    "7B-NUM-FRAC-E116": "Producto de tres fracciones: el mismo procedimiento que E110, que es M.",
    "7B-NUM-FRAC-E117": "Dos pasos (paréntesis y producto), igual que E181, que es M.",
    "7B-NUM-FRAC-E136": "Dos divisiones encadenadas: dos pasos del mismo procedimiento.",
    "7B-NUM-FRAC-E139": "Factor que falta: una operación inversa (división).",
    "7B-NUM-FRAC-E140": "Dividendo que falta: una operación inversa (multiplicación).",
    "7B-NUM-FRAC-E172": "Dos multiplicaciones de decimales, sin otra dificultad.",
    "7B-NUM-FRAC-E208": "Fracción de una fracción y resta: dos pasos, como E203 (M).",
}
for i, m in DIF.items():
    e = EJ[i]
    prop(i + "-dif", ["ejercicios", "ejercicios", i, "dificultad"], "M", "dificultad", m, i, e["enunciado"], e["solucion"])
DIFI = {
    "7B-NUM-FRAC-SM10": "Restar dos fracciones y comparar: dos pasos.",
    "7B-NUM-FRAC-SM22": "Fracción de una fracción: una multiplicación y simplificar.",
    "7B-NUM-FRAC-SM26": "Pasar a fracción impropia y dividir: dos pasos, como E198 (M).",
    "7B-NUM-FRAC-VF05": "Calcular una fracción y comparar con otra: dos pasos.",
    "7B-NUM-FRAC-VF10": "Detectar un error frecuente con un cálculo directo.",
}
for i, m in DIFI.items():
    it = IT[i]
    sol = "Clave " + it["clave"] if "clave" in it else ("Verdadero" if it.get("valor") else "Falso")
    prop(i + "-dif", ["items", "items", i, "dificultad"], "M", "dificultad", m, i, it["enunciado"], sol)

# 3. Soluciones faltantes en la práctica de la teoría
SOL = {
    ("7B-NUM-FRAC-01", 0): "$\\dfrac{5}{8}$", ("7B-NUM-FRAC-01", 1): "$\\dfrac{3}{10}$", ("7B-NUM-FRAC-01", 2): "$\\dfrac{2}{3}$",
    ("7B-NUM-FRAC-01", 3): "$\\dfrac{5}{6}$", ("7B-NUM-FRAC-01", 4): "$\\dfrac{15}{60}=\\dfrac{1}{4}$",
    ("7B-NUM-FRAC-01", 5): "$\\dfrac{4}{12}=\\dfrac{1}{3}$", ("7B-NUM-FRAC-01", 6): "$\\dfrac{200}{1{.}000}=\\dfrac{1}{5}$",
    ("7B-NUM-FRAC-01", 7): "$\\dfrac{18}{30}=\\dfrac{3}{5}$",
    ("7B-NUM-FRAC-04", 6): "$\\dfrac{3}{5}<\\dfrac{2}{3}<\\dfrac{7}{10}$", ("7B-NUM-FRAC-04", 7): "$\\dfrac{7}{6}<\\dfrac{5}{4}<\\dfrac{4}{3}$",
    ("7B-NUM-FRAC-08", 8): "$\\$\\,18{.}000$", ("7B-NUM-FRAC-09", 8): "$6$",
    ("7B-NUM-FRAC-13", 0): "$4{.}800$ L", ("7B-NUM-FRAC-13", 1): "$\\dfrac{1}{2}$ L", ("7B-NUM-FRAC-13", 2): "$37{,}5$ km",
    ("7B-NUM-FRAC-13", 3): "$\\$\\,9{.}000$", ("7B-NUM-FRAC-13", 4): "$51$ novenos", ("7B-NUM-FRAC-13", 5): "$6$ trozos",
    ("7B-NUM-FRAC-13", 6): "$192$ L", ("7B-NUM-FRAC-13", 7): "$\\dfrac{1}{5}$ de la pizza",
    ("7B-NUM-FRAC-13", 8): "$\\$\\,6{.}000$", ("7B-NUM-FRAC-13", 9): "En el km $312{,}5$ y en el km $625$",
}
for (s, k), v in SOL.items():
    r = ["teoria", "bloques", s, "ejercicios", "lista", k]
    prop(f"T{s[-2:]}-{k}-sol", r + ["solucion"], v, "solucion",
         "La práctica de la teoría no tiene solución; se calculó (figuras revisadas: F003 $5/8$, F004 $3/10$, F005 $2/3$, F006 $5/6$).",
         f"Teoría {int(s[-2:])}, práctica {k + 1}", ir(r)["enunciado"])

# 4. Formato: coma decimal dentro de una fórmula sin {,}
COMA = re.compile(r"(?<=\d),(?=\d|\\overline)")


def fmt(t):
    if not isinstance(t, str):
        return t
    partes = re.split(r"(?<!\\)\$", t)
    for k in range(1, len(partes), 2):
        partes[k] = COMA.sub("{,}", partes[k])
    return "$".join(partes)


def recorrer(x, ruta, ref):
    if isinstance(x, str):
        n = fmt(x)
        if n != x:
            yield ruta, n, ref
    elif isinstance(x, dict):
        for k, v in x.items():
            yield from recorrer(v, ruta + [k], x.get("id", ref))
    elif isinstance(x, list):
        for k, v in enumerate(x):
            sel = v.get("id") or v.get("subtema") if isinstance(v, dict) and (v.get("id") or v.get("subtema")) else k
            yield from recorrer(v, ruta + [sel], ref)


for f in ("ejercicios", "items", "teoria"):
    for ruta, n, ref in recorrer(D[f], [f], ""):
        if any(p["ruta"] == ruta for p in P):
            continue
        ref = ref or "Teoría " + str(int(ruta[2][-2:])) if f == "teoria" else ref
        prop("F-" + "-".join(str(r) for r in ruta[2:]), ruta, n, "formato",
             "Coma decimal dentro de una fórmula: sin {,} LaTeX la imprime con un espacio ($3,45$ se ve «3, 45»).", ref)

os.makedirs("salida/auditoria", exist_ok=True)
json.dump(P, open("salida/auditoria/lote2.json", "w"), ensure_ascii=False, indent=1)
import collections  # noqa: E402
print(len(P), collections.Counter(p["tipo"] for p in P))
