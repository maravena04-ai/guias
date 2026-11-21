"""Lote 3 de la auditoría (D10): el resto de 7° básico.
- 7B-NUM-ENT y 7B-NUM-DIV: ejercicios ya revisados en el lote 1; aquí se auditan ítems y teoría.
- 7B-NUM-PORC y 7B-NUM-POT: ejercicios (verificar.py + revisión manual de los no calculables y de las figuras), ítems y teoría.
Errores encontrados: 7B-NUM-POT-SM31 (el número escrito no corresponde a la clave), teoría de POT (dos soluciones)
y teoría de PORC (una solución). El resto: dificultad, currículo, claridad, soluciones faltantes de la teoría y formato.
Escribe salida/auditoria/lote3.json."""
import json
import os
import re

CARP = {"7B-NUM-ENT": "7B/enteros", "7B-NUM-DIV": "7B/divisibilidad", "7B-NUM-PORC": "7B/porcentajes", "7B-NUM-POT": "7B/potencias"}
D = {c: {f: json.load(open(f"contenido/numeros/{p}/{f}.json")) for f in ("ejercicios", "items", "teoria")} for c, p in CARP.items()}
P = []


def ir(cont, ruta):
    x = D[cont][ruta[0]]
    for k in ruta[1:]:
        if isinstance(x, list) and isinstance(k, str):
            x = next(e for e in x if e.get("id") == k or e.get("subtema") == k)
        else:
            x = x[k]
    return x


def prop(cont, pid, ruta, nueva, tipo, motivo, ref, enun="", sol=""):
    P.append(dict(id=pid, ejercicio=ref, contenido=cont, ruta=ruta, campo=str(ruta[-1]), tipo=tipo,
                  actual=ir(cont, ruta), propuesta=nueva, enunciado=enun, solucion=sol, motivo=motivo))


def item(cont, i, campo, nueva, tipo, motivo):
    it = ir(cont, ["items", "items", cont + "-" + i])
    sol = "Clave " + it["clave"] if "clave" in it else ("Verdadero" if it.get("valor") else "Falso") if "valor" in it else ""
    ruta = ["items", "items", cont + "-" + i] + (campo if isinstance(campo, list) else [campo])
    prop(cont, f"{cont}-{i}-{'-'.join(map(str, ruta[3:]))}", ruta, nueva, tipo, motivo, f"{cont}-{i}", it["enunciado"], sol)


def ejer(cont, i, nueva, motivo):
    e = ir(cont, ["ejercicios", "ejercicios", cont + "-" + i])
    prop(cont, f"{cont}-{i}-dif", ["ejercicios", "ejercicios", cont + "-" + i, "dificultad"], nueva, "dificultad", motivo,
         f"{cont}-{i}", e["enunciado"], e["solucion"])


def teo(cont, sub, k, nueva, tipo="solucion", motivo="La práctica de la teoría no tiene solución; se calculó.", campo="solucion"):
    r = ["teoria", "bloques", f"{cont}-{sub}", "ejercicios", "lista", k]
    prop(cont, f"{cont}-T{sub}-{k}-{campo}", r + [campo], nueva, tipo, motivo, f"{cont} · teoría {int(sub)}, práctica {k + 1}",
         ir(cont, r)["enunciado"])


# ---------- Errores matemáticos ----------
C = "7B-NUM-POT"
item(C, "SM31", "enunciado", ir(C, ["items", "items", C + "-SM31", "enunciado"]).replace("000{.}000$ kg", "000{.}000{.}000$ kg"),
     "correccion", "Error: el número escrito tiene $22$ cifras, es decir $5{,}97\\cdot10^{21}$, pero la clave D es $5{,}97\\cdot10^{24}$ "
     "(el valor real de la masa de la Tierra). Se agrega un grupo de tres ceros para que el número sea $5{,}97\\cdot10^{24}$.")
item(C, "SM31", ["alternativas", 1], "$5{,}97\\cdot10^{22}$ kg", "correccion",
     "Con el número corregido, el distractor «cuenta solo los ceros» pasa a ser $10^{22}$ (el número tiene $22$ ceros).")
teo(C, "07", 2, "$4{.}500$", "correccion", "Error: $0{,}045\\cdot10^5=4{.}500$ (la coma avanza $5$ lugares).")
teo(C, "07", 9, "$7{.}777$", "correccion", "Error: $7{,}777\\cdot10^3=7{.}777$ (la coma avanza $3$ lugares).")
teo("7B-NUM-PORC", "02", 9, "$37{,}5\\%$", "correccion", "Error de separador: $0{,}375=37{,}5\\%$, no $37{.}500\\%$.")

# ---------- Currículo (7°: potencias de base 10 con exponente natural) ----------
item(C, "SM12", "alternativas", ["$\\dfrac{6}{10^{3}}$", "$6\\cdot10^{3}$", "$\\dfrac{6}{10^{2}}$", "$6$"], "curricular",
     "El OA de 7° trabaja exponentes naturales; $10^{-3}$ es de 1° medio. Se escribe el valor como $\\dfrac{6}{10^3}$, con los mismos errores en los distractores.")
item(C, "SM21", ["alternativas", 3], "$10^5$", "curricular", "El distractor $10^{-4}$ usa un exponente negativo, que no es de 7°.")
item(C, "SM21", ["errores", "D"], "cuenta un lugar de más", "curricular", "Explicación del nuevo distractor $10^5$.")

# ---------- Ítems repetidos y claridad ----------
C = "7B-NUM-ENT"
item(C, "SM07", "enunciado", "¿Cuántos números enteros hay estrictamente entre $-6$ y $2$?", "claridad",
     "SM07 repite la pregunta de SM04 (enteros entre $-4$ y $3$). Se cambian los números; los distractores siguen los mismos errores.")
item(C, "SM07", "alternativas", ["$8$", "$9$", "$7$", "$6$"], "claridad",
     "Nuevas alternativas: A $2-(-6)=8$ (distancia), B $9$ (incluye ambos extremos), C $7$ (correcta), D $6$ (olvida el $0$).")
item("7B-NUM-DIV", "TP02", "enunciado", "Une cada criterio de divisibilidad con el número al que corresponde.", "claridad",
     "«Termina en 0» también hace divisible por $5$, así que con la redacción actual la fila 5 tiene dos respuestas. Hablar de «criterio» deja una sola.")
prop("7B-NUM-PORC", "7B-NUM-PORC-T05-definicion", ["teoria", "bloques", "7B-NUM-PORC-05", "definicion"],
     "p\\%\\text{ de }C=\\dfrac{p}{100}\\cdot C", "claridad",
     "La parte «$=0{,}0p\\ldots\\cdot C$» no es correcta en general (para $p=30$ sería $0{,}030$). Se deja la fórmula con la fracción.",
     "7B-NUM-PORC · teoría 5, definición")

# ---------- Dificultad (B un paso; M dos pasos u operación inversa; A razonamiento o no rutinario) ----------
for c, i, m in (("7B-NUM-ENT", "SM25", "Reemplazar y hacer una resta: un procedimiento directo de dos pasos."),
                ("7B-NUM-ENT", "SM34", "Una resta en contexto ($287-212$)."),
                ("7B-NUM-ENT", "VF16", "Una resta con negativos en contexto."),
                ("7B-NUM-DIV", "SM07", "Listar divisores y sumarlos: dos pasos."),
                ("7B-NUM-DIV", "SM15", "Aplicar tres criterios conocidos a cuatro números: procedimiento directo."),
                ("7B-NUM-PORC", "SM16", "Un cálculo directo, como SM15, que es M."),
                ("7B-NUM-PORC", "VF13", "Un cálculo directo ($10\\%$ de $360^\\circ$)."),
                ("7B-NUM-POT", "VF11", "Aplicar la regla de la división con igual exponente.")):
    item(c, i, "dificultad", "M", "dificultad", m)
item("7B-NUM-ENT", "VF03", "dificultad", "B", "dificultad", "Reconocer dos enteros consecutivos: un paso.")
item("7B-NUM-PORC", "SM07", "dificultad", "B", "dificultad", "Un paso (correr la coma dos lugares), como SM04, que es B.")
for i in ("E086", "E143", "E148", "E149"):
    ejer("7B-NUM-PORC", i, "M", "Dos pasos directos (calcular y restar o sumar); el subtema conserva sus desafíos de nivel A.")
for i in ("E091", "E092", "E093", "E094", "E095", "E096"):
    ejer("7B-NUM-POT", i, "M", "Multiplicar los factores y sumar exponentes: dos pasos. El subtema conserva E133 y E134 como A.")

# ---------- Soluciones faltantes de la práctica de la teoría ----------
S = {
    "7B-NUM-ENT": {"01": ["$-8$", "$+12{.}000$", "$-300$", "$+2{.}500$", "$-90$", "$-6$", "$-4{.}500$", "$0$"],
                   "02": {8: "$-9<-2<0<5<7$", 9: "$7>0>-2>-15>-20$"},
                   "07": {6: "Conmutativa", 7: "Asociativa"}, "08": {9: "$10$"},
                   "09": {4: "$+11{.}000$ (aumento)", 5: "$-10$ pisos (disminución)", 6: "$-150$ m (disminución)", 7: "$-25$ puntos (disminución)"},
                   "13": ["Subió $11^\\circ$C: $8-(-3)=11$.", "$15{.}000-22{.}000=-7{.}000$: saldo $-\\$\\,7{.}000$.", "$3-5+2-4=-4$: piso $-4$.",
                          "$6{.}893-(-8{.}065)=14{.}958$ m", "$287-212=75$ años"]},
    "7B-NUM-DIV": {"01": {8: "De $9$ maneras, una por cada divisor de $36$.", 9: "Sí: $0=7\\cdot0$."},
                   "02": {4: "impar ($55$)", 6: "No: siempre es par.", 7: "par"},
                   "03": {6: "$0$, $3$, $6$ o $9$", 7: "$b=2$ ($5+2+3+8=18$)"},
                   "04": {6: "$2$ ($572$)", 7: "Sí; al revés no: $12$ es divisible por $4$ y no por $8$."},
                   "05": {6: "Primos: $29$, $61$. Compuestos: $51=3\\cdot17$, $57=3\\cdot19$, $91=7\\cdot13$.", 8: "No: tiene un solo divisor."},
                   "06": {5: "Por ejemplo, $17+23$ (también $3+37$ y $11+29$).", 6: "$(3,5)$, $(5,7)$, $(11,13)$, $(17,19)$, $(29,31)$, $(41,43)$",
                          7: "Todo otro número par es divisible por $2$, así que tiene más de dos divisores."},
                   "10": {6: "Sí: su MCD es $1$.", 7: "No: ambos son divisibles por $2$."},
                   "11": ["MCD: $10$ m", "m.c.m.: cada $18$ s", "m.c.m.: $60$ alumnos", "MCD: $6$ grupos ($3$ niñas y $4$ niños)",
                          "m.c.m.: cada $60$ años", "MCD: $60$ cm"],
                   "12": ["$12$ cm", "A los $40$ s", "$12$ paquetes, con $4$ lápices y $5$ gomas cada uno", "$6$ m"]},
    "7B-NUM-PORC": {"01": {0: "$25\\%$", 1: "$60\\%$", 2: "$7\\%$", 3: "$99\\%$", 4: "$70\\%$", 5: "$50\\%$"},
                    "09": {8: "$30$"}, "10": {6: "$55\\%<0{,}58<0{,}6<\\dfrac{5}{8}$", 7: "$\\dfrac{3}{20}<\\dfrac{1}{5}<22\\%<0{,}25$"},
                    "11": {8: "$25\\%$: $90^\\circ$"},
                    "13": ["$9$", "$80\\%$", "$900$", "$25\\%$", "$126^\\circ$", "$900$ L", "$660$ mm", "$150$"]},
    "7B-NUM-POT": {"01": ["Base $10$, exponente $7$", "Base $10$, exponente $2$", "Base $10$, exponente $12$", "$10^3$", "$10^5$", "$10^9$",
                          "$10^1$", "diez elevado a cuatro", "diez elevado a diez", "diez elevado a seis"],
                   "02": {9: "$10^5$"}, "03": {8: "$0$", 9: "No: $10^0=1$."}, "06": {8: "$2$", 9: "$2\\cdot10^3$"},
                   "11": {9: "$9{,}9\\cdot10^5<5\\cdot10^6<1{,}2\\cdot10^7$"},
                   "12": ["$3\\cdot10^5$ km", "$4\\cdot10^6$ asientos", "$3{,}2\\cdot10^6$ palabras", "Venus $<$ Marte $<$ Júpiter",
                          "$8{,}4\\cdot10^6$ y $1{,}7\\cdot10^5$", "$10^7$ kg, es decir, $10^4$ t", "$10^8$ veces", "$5\\cdot10^4$"]},
}
for c, bloques in S.items():
    for sub, sols in bloques.items():
        for k, v in (sols.items() if isinstance(sols, dict) else enumerate(sols)):
            assert not ir(c, ["teoria", "bloques", f"{c}-{sub}", "ejercicios", "lista", k]).get("solucion"), (c, sub, k)
            teo(c, sub, k, v)

# ---------- Formato: coma decimal {,} y punto de miles {.} dentro de fórmulas ----------
COMA = re.compile(r"(?<=\d),(?=\d|\\overline)")
MILES = re.compile(r"(?<=\d)\.(?=\d{3}(?!\d))")


def fmt(t):
    partes = re.split(r"(?<!\\)\$", t)
    for k in range(1, len(partes), 2):
        lista = re.search(r"\d,\d+,\d", partes[k]) or re.search(r"[(\[{]\s*\d+,\d+\s*\\?[)\]}]", partes[k])
        partes[k] = MILES.sub("{.}", partes[k] if lista else COMA.sub("{,}", partes[k]))  # en una lista la coma separa
    return "$".join(partes)


def recorrer(x, ruta):
    if isinstance(x, str):
        if fmt(x) != x:
            yield ruta, fmt(x)
    elif isinstance(x, dict):
        for k, v in x.items():
            yield from recorrer(v, ruta + [k])
    elif isinstance(x, list):
        for k, v in enumerate(x):
            sel = (v.get("id") or v.get("subtema") or k) if isinstance(v, dict) else k
            yield from recorrer(v, ruta + [sel])


for c in CARP:
    for f in ("ejercicios", "items", "teoria"):
        for ruta, n in recorrer(D[c][f], [f]):
            if any(p["contenido"] == c and p["ruta"][:len(ruta)] == ruta for p in P):
                continue  # ya hay una propuesta sobre ese campo
            ref = ruta[2] if f != "teoria" else f"{c} · teoría"
            prop(c, "F-" + "-".join(str(r) for r in ruta[2:]) if f != "teoria" else f"F-{c}-" + "-".join(str(r) for r in ruta[2:]),
                 ruta, n, "formato", "Coma decimal o punto de miles dentro de una fórmula: el banco usa {,} y {.} para que LaTeX no deje un espacio.", ref)

os.makedirs("salida/auditoria", exist_ok=True)
json.dump(P, open("salida/auditoria/lote3.json", "w"), ensure_ascii=False, indent=1)
import collections  # noqa: E402
print(len(P), collections.Counter(p["tipo"] for p in P), collections.Counter(p["contenido"] for p in P))
assert len({p["id"] for p in P}) == len(P), "ids repetidos"
