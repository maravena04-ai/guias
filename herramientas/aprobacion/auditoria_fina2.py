"""auditoria_fina2.py · Propuestas de la revisión fina de 8° básico a 4° medio (paso 2, 02-12-2026).

Igual que auditoria_fina.py: no cambia ningún archivo de contenido. Arma salida/revision/auditoria.json con las
propuestas (registro, problema, texto actual, texto propuesto y acción «corregir» o «rechazar»). Se revisan en la
página «Correcciones propuestas» y las aprobadas se aplican con aplicar_auditoria.py.

Los grupos llevan el prefijo «r2_» para no mezclarse con las decisiones de la primera revisión (7° y 1° medio).

Uso: python3 herramientas/aprobacion/auditoria_fina2.py"""
import collections
import json
import math
import os
import re
from fractions import Fraction

from auditoria_fina import RAIZ, cambiar, registros

PROBLEMA = {
    "r2_coma_vector": "Error de la revisión anterior: la coma que separa las dos coordenadas quedó como coma decimal "
                      "(«(4-7{,}2-1)» se lee «4 menos 7,2 menos 1»). Se separan las coordenadas otra vez.",
    "r2_punto": "Número escrito con punto decimal (inglés) en vez de coma.",
    "r2_moda": "Hay dos valores igual de probables (empate), pero la solución da solo uno.",
    "r2_parametro": "Con el valor pedido la ecuación no tiene soluciones reales, así que «el producto de las soluciones» "
                    "no tiene sentido en 2° medio. Se cambia el dato para que tenga dos soluciones reales.",
    "r2_redondeo": "La solución está calculada con fracciones exactas, pero el enunciado da valores redondeados: "
                   "quien usa los datos del enunciado obtiene otra cifra. Se ajusta la solución a los datos dados.",
    "r2_duplicada": "Es idéntica a otra pregunta del mismo contenido: puede salir dos veces en la misma guía.",
    "r2_uno": "Se escribe un «1» que sobra («$2^{1}$», «$1\\sqrt{3}$») o el sustantivo en plural con «1».",
    "r2_redundante": "La solución repite el mismo número dos veces («$\\frac{1}{8}=\\frac{1}{8}$»).",
    "r2_simplificar": "La respuesta correcta no está simplificada (por ejemplo $\\frac{30\\sqrt{3}}{3}$ en vez de $10\\sqrt{3}$).",
    "r2_instruccion": "La instrucción no corresponde al ejercicio: dice «resuelve el sistema», pero solo hay que calcular.",
}

RECHAZAR = {  # repetida → se conserva la primera
    "2M-ALG-INV-VF18": "2M-ALG-INV-VF06", "2M-GEO-VEC-VF13": "2M-GEO-VEC-VF03",
    "8B-NUM-ENT-VF13": "8B-NUM-ENT-VF11", "8B-NUM-PORC-E174": "8B-NUM-PORC-E130",
}

PUNTUALES = {  # id: {campo: texto nuevo}
    "1M-GEO-HOM-SM96": ("r2_punto", {"alternativas": ["$(-2,1)$", "$(5,-4)$", "$(-1,0)$", "$(-3{,}5;\\ 2{,}5)$"]}),
    "4M-NUM-FIN-E035": ("r2_punto", {"enunciado": "Si $1$ UF $=\\$\\,39{.}000$, ¿cuántos pesos son $0{,}5$ UF?"}),
    "2M-ALG-ECUAD-E127": ("r2_parametro", {
        "enunciado": "Determina $p$ en $3x^2-3x+(2p+4)=0$ para que el producto de las soluciones sea $-6$.",
        "solucion": "$\\dfrac{2p+4}{3}=-6$: $\\ro{p=-11}$ (la ecuación queda $3x^2-3x-18=0$, con soluciones $3$ y $-2$)."}),
    "4M-EST-BIN-E242": ("r2_moda", {
        "solucion": "$P(X=3)=P(X=4)=\\frac{80}{243}\\approx0{,}3292$: \\ro{son igual de probables}."}),
    "2M-GEO-TRIG-E150": ("r2_simplificar", {
        "enunciado": "Si $\\alpha$ es agudo y $\\operatorname{sen}\\alpha=\\dfrac{1}{3}$, calcula $\\cos\\alpha$ y $\\tan\\alpha$ dibujando un triángulo rectángulo.",
        "solucion": "Adyacente $\\sqrt{9-1}=2\\sqrt{2}$: $\\cos\\alpha=\\ro{\\dfrac{2\\sqrt{2}}{3}}$ y $\\tan\\alpha=\\ro{\\dfrac{1}{2\\sqrt{2}}}$"}),
    "2M-GEO-TRIG-E151": ("r2_simplificar", {
        "enunciado": "Si $\\alpha$ es agudo y $\\operatorname{sen}\\alpha=\\dfrac{2}{5}$, calcula $\\cos\\alpha$ y $\\tan\\alpha$ dibujando un triángulo rectángulo.",
        "solucion": "Adyacente $\\sqrt{25-4}=\\sqrt{21}$: $\\cos\\alpha=\\ro{\\dfrac{\\sqrt{21}}{5}}$ y $\\tan\\alpha=\\ro{\\dfrac{2}{\\sqrt{21}}}$"}),
    "2M-GEO-TRIG-E152": ("r2_simplificar", {
        "enunciado": "Si $\\alpha$ es agudo y $\\operatorname{sen}\\alpha=\\dfrac{1}{4}$, calcula $\\cos\\alpha$ y $\\tan\\alpha$ dibujando un triángulo rectángulo.",
        "solucion": "Adyacente $\\sqrt{16-1}=\\sqrt{15}$: $\\cos\\alpha=\\ro{\\dfrac{\\sqrt{15}}{4}}$ y $\\tan\\alpha=\\ro{\\dfrac{1}{\\sqrt{15}}}$"}),
    "2M-GEO-TRIG-E156": ("r2_simplificar", {
        "enunciado": "Si $\\alpha$ es agudo y $\\operatorname{sen}\\alpha=\\dfrac{1}{2}$, calcula $\\cos\\alpha$ y $\\tan\\alpha$ dibujando un triángulo rectángulo.",
        "solucion": "Adyacente $\\sqrt{4-1}=\\sqrt{3}$: $\\cos\\alpha=\\ro{\\dfrac{\\sqrt{3}}{2}}$ y $\\tan\\alpha=\\ro{\\dfrac{1}{\\sqrt{3}}}$"}),
    "2M-NUM-RAIZ-SM98": ("r2_uno", {"alternativas": ["$\\dfrac{\\sqrt{3}}{9}$", "$\\dfrac{1}{3}$", "$\\sqrt{3}$", "$\\dfrac{\\sqrt{3}}{3}$"]}),
}

PLURAL = {"éxitos": "éxito", "unidades": "unidad", "horas": "hora", "años": "año"}
INSTR_VEC = "Multiplica cada vector por su número y luego suma o resta componente a componente."


def coma_vector(s):
    """(8-3{,}11-9) → (8-3,\\ 11-9): par de coordenadas cuya coma quedó como coma decimal."""
    return re.sub(r"\((-?\d+[-+]\d+)\{,\}(\d+[-+]\d+)\)", r"(\1,\\ \2)", s)


def sin_uno(s, raices=False):
    """«$1$ años» → «$1$ año»; con raices=True además \\sqrt[3]{2^{1}} → \\sqrt[3]{2} y \\dfrac{2^{1}}{3} → \\dfrac{2}{3}.
    En potencias de 7° a 1° medio el exponente 1 se deja: ahí es parte de lo que se enseña."""
    if raices:
        s = re.sub(r"(\\sqrt(?:\[\d+\])?\{|\\dfrac\{)([a-z0-9]+)\^\{1\}\}", r"\1\2}", s)
    return re.sub(r"(?<!\$ y )\$1\$ (" + "|".join(PLURAL) + r")\b", lambda m: "$1$ " + PLURAL[m.group(1)], s)


def sin_redundancia(s):
    s = re.sub(r"\$([^$=]{1,40})=\\ro\{\1\}\$", r"$\\ro{\1}$", s)
    return re.sub(r"=\s*(\\d?frac\{\d+\}\{\d+\})=\\ro\{\1\}", r"=\\ro{\1}", s)


def moda_binomial(r):
    """Ejercicios «valor más probable» de B(n;p) con dos modas: la solución debe dar las dos."""
    en, so = r.get("enunciado", ""), r.get("solucion") or ""
    m = re.search(r"B\((\d+);\\,(?:\\dfrac\{(\d+)\}\{(\d+)\}|(\d+)\{,\}(\d+))\)", en)
    if not m or "más probable" not in en or "¿es más probable" in en:
        return None
    n = int(m.group(1))
    p = Fraction(int(m.group(2)), int(m.group(3))) if m.group(2) else Fraction(m.group(4) + "." + m.group(5))
    pr = [math.comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(n + 1)]
    modas = [k for k in range(n + 1) if pr[k] == max(pr)]
    if len(modas) < 2:
        return None
    a, b = modas
    nuevo = re.sub(r"Moda \$\\ro\{\d+\}\$", f"Modas $\\\\ro{{{a}}}$ y $\\\\ro{{{b}}}$ (empatan)", so)
    nuevo = re.sub(r"^\$X=\\ro\{\d+\}\$$", f"$X=\\\\ro{{{a}}}$ y $X=\\\\ro{{{b}}}$ (empatan)", nuevo)
    return {"solucion": (so, nuevo)} if nuevo != so else None


def redondeo(r):
    """Varianza con E(X) y E(X²) redondeados en el enunciado: la solución se calcula con esos mismos datos."""
    m = re.search(r"E\(X\)=([\d{},]+)\$ y \$E\(X\^2\)=([\d{},]+)", r.get("enunciado", ""))
    so = r.get("solucion") or ""
    mm = re.search(r"\\approx\\ro\{([\d{},]+)\}", so)
    if not m or not mm:
        return None
    from decimal import Decimal, ROUND_HALF_UP
    e, e2 = (Decimal(v.replace("{,}", ".")) for v in m.groups())
    v = (e2 - e * e).quantize(Decimal("0.001"), rounding=ROUND_HALF_UP)
    txt = f"{v}".rstrip("0").rstrip(".").replace(".", "{,}")
    if txt == mm.group(1):
        return None
    return {"solucion": (so, so.replace(mm.group(0), "\\approx\\ro{" + txt + "}"))}


def principal():
    props = []
    for f, r in registros():
        i = r["id"]
        base = {"k": i, "archivo": f, "enunciado": r.get("enunciado", ""), "alternativas": r.get("alternativas"),
                "clave": r.get("clave"), "solucion": r.get("solucion")}

        def agrega(grupo, ch, accion="corregir", problema=None):
            props.append(dict(base, grupo=grupo, problema=problema or PROBLEMA[grupo], accion=accion, cambios=ch))

        if "-VEC-" in i or "-CART-" in i:
            ch = cambiar(r, coma_vector)
            if ch:
                agrega("r2_coma_vector", ch)
        if i in PUNTUALES:
            g, nuevos = PUNTUALES[i]
            agrega(g, {k: (r.get(k), v) for k, v in nuevos.items()})
        if i in RECHAZAR:
            agrega("r2_duplicada", {}, "rechazar", PROBLEMA["r2_duplicada"] + f" Se conserva {RECHAZAR[i]}.")
        if "-BIN-" not in i and i not in PUNTUALES:
            ch = cambiar(r, lambda t: sin_uno(t, raices=i.startswith("2M-NUM-POT")))
            ch.pop("solucion", None)  # en las soluciones «5^{1}» muestra el paso: se deja
            if ch:
                agrega("r2_uno", ch)
        if "-BIN-" in i:
            ch = cambiar(r, lambda s: re.sub(r"\$1\$ éxitos\b", "$1$ éxito", s))
            if ch:
                agrega("r2_uno", ch)
        ch = {k: v for k, v in cambiar(r, sin_redundancia).items() if k == "solucion"}
        if ch:
            agrega("r2_redundante", ch)
        ch = moda_binomial(r)
        if ch:
            agrega("r2_moda", ch)
        if "-VAD-" in i:
            ch = redondeo(r)
            if ch:
                agrega("r2_redondeo", ch)
        if r.get("plantilla") == "tg_elevacion":
            alts = r.get("alternativas") or []
            nuevas = [a.replace("\\dfrac{30\\sqrt{3}}{3}", "10\\sqrt{3}") for a in alts]
            if nuevas != alts:
                agrega("r2_simplificar", {"alternativas": (alts, nuevas)})
        if re.fullmatch(r"2M-GEO-VEC-E2(7[7-9]|8[0-8])", i) and r.get("instruccion", "").startswith("Iguala"):
            agrega("r2_instruccion", {"instruccion": (r["instruccion"], INSTR_VEC)})
    dest = os.path.join(RAIZ, "salida", "revision", "auditoria.json")
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    json.dump(props, open(dest, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{len(props)} propuestas → {os.path.relpath(dest, RAIZ)}")
    for g, n in collections.Counter(p["grupo"] for p in props).most_common():
        print(f"  {g}: {n}")


if __name__ == "__main__":
    principal()
