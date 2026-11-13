"""verificar.py · Recalcula de forma independiente las soluciones que se pueden calcular (auditoría D07).

Reconoce expresiones aritméticas (enteros, fracciones, decimales con coma, paréntesis, corchetes, ·, :, potencias),
divisibilidad (múltiplos, divisores, primos, factorización, MCD y m.c.m.) y compara con el número de la solución.
No modifica nada: escribe un informe JSON con, por ejercicio, estado ok | difiere | no_calculable.
Uso (desde la raíz):  python3 herramientas/auditoria/verificar.py 7B-NUM-ENT 7B-NUM-DIV 8B-NUM-ENT [--salida archivo.json]"""
import json
import math
import re
import sys
from fractions import Fraction as Q

sys.path.insert(0, "herramientas")
import latex as L  # noqa: E402


def limpiar(s):
    s = s.replace("\\mbox{", "").replace("\\left", "").replace("\\right", "").replace("\\,", "").replace("\\;", "")
    s = re.sub(r"(?<=\d),(?=\d)", ".", s.replace("{,}", "."))  # coma decimal con o sin {,}
    s = s.replace("\\ ", " ").replace("{.}", "").replace("\\cdot", "*").replace("\\times", "*")
    s = s.replace("\\div", "/").replace(":", "/").replace("[", "(").replace("]", ")").replace("\\{", "(").replace("\\}", ")")
    s = re.sub(r"(\d+)\s*\\[dt]?frac\{(\d+)\}\{(\d+)\}", r"((\1)+(\2)/(\3))", s)  # número mixto
    s = re.sub(r"\\[dt]?frac\{([^{}]+)\}\{([^{}]+)\}", r"((\1)/(\2))", s)
    s = re.sub(r"\^\{([^{}]+)\}", r"**(\1)", s)
    s = re.sub(r"\^(\d)", r"**\1", s)
    return s


EXPR = re.compile(r"^[\d\s+\-*/().]+$")


def evaluar(expr):
    e = limpiar(expr).strip().rstrip("=").strip()
    if not e or not EXPR.match(e) or not re.search(r"\d", e):
        return None
    e = re.sub(r"(\d+(?:\.\d+)?)", lambda m: f"Q('{m.group(1)}')", e)
    e = re.sub(r"\)\s*\(", ")*(", e)
    try:
        return eval(e, {"Q": Q, "__builtins__": {}})
    except Exception:
        return None


def numeros(s):
    """Números que aparecen en la solución (enteros, decimales, fracciones \\dfrac{a}{b})."""
    t = re.sub(r"(?<=\d),(?=\d)", ".", s.replace("{.}", "").replace("{,}", "."))
    out = []
    for m in re.finditer(r"(-?)(\d+)\\[dt]?frac\{(\d+)\}\{(\d+)\}", t):  # número mixto
        out.append((int(m.group(2)) + Q(int(m.group(3)), int(m.group(4)))) * (-1 if m.group(1) else 1))
    t = re.sub(r"-?\d+\\[dt]?frac\{\d+\}\{\d+\}", " ", t)
    for m in re.finditer(r"(-?)\\[dt]?frac\{(\d+)\}\{(\d+)\}", t):
        out.append(Q(int(m.group(2)), int(m.group(3))) * (-1 if m.group(1) else 1))
    t = re.sub(r"\\[dt]?frac\{\d+\}\{\d+\}", " ", t)
    t = re.sub(r"\^\{?\d+\}?", " ", t)
    for m in re.finditer(r"(?<![\w.])-?\d+(?:\.\d+)?", t):
        out.append(Q(m.group(0)))
    return out


def es_primo(n):
    return n > 1 and all(n % p for p in range(2, int(n ** .5) + 1))


def factorizar(n):
    f, p = {}, 2
    while n > 1:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 1
    return f


def divisibilidad(e, sol):
    """Devuelve (ok, esperado) o None si no reconoce el ejercicio."""
    en = e["enunciado"]
    ns = [int(x.replace("{.}", "")) for x in re.findall(r"\$(\d+(?:\{\.\}\d+)?)\$", en)]
    sn = [int(x) for x in re.findall(r"\d+", sol.replace("{.}", ""))]
    m = re.search(r"(\w+) primeros múltiplos de \$(\d+)\$", en)
    if m:
        k = {"tres": 3, "cuatro": 4, "cinco": 5, "seis": 6, "siete": 7, "ocho": 8, "diez": 10}.get(m.group(1))
        if k:
            esp = [int(m.group(2)) * i for i in range(1, k + 1)]
            return sn == esp, esp
    m = re.search(r"todos los divisores de \$(\d+)\$", en)
    if m:
        n = int(m.group(1))
        esp = [d for d in range(1, n + 1) if n % d == 0]
        return sn == esp, esp
    m = re.search(r"primos menores que \$(\d+)\$", en)
    if m:
        esp = [p for p in range(2, int(m.group(1))) if es_primo(p)]
        return sn == esp, esp
    m = re.search(r"Descompón \$(\d+(?:\{\.\}\d+)?)\$", en)
    if m:
        n = int(m.group(1).replace("{.}", ""))
        f = factorizar(n)
        prod = 1
        for b, k in re.findall(r"(\d+)(?:\^\{?(\d+)\}?)?", sol.split("=", 1)[-1]):
            prod *= int(b) ** int(k or 1)
        ok = prod == n and all(es_primo(int(b)) for b, _ in re.findall(r"(\d+)(?:\^\{?(\d+)\}?)?", sol.split("=", 1)[-1]))
        return ok, f
    if "MCD" in en and ("m.c.m" in en or "mcm" in en) and len(ns) >= 2 and "Comprueba" not in en:
        g = ns[0]
        l = ns[0]
        for x in ns[1:]:
            g, l = math.gcd(g, x), l * x // math.gcd(l, x)
        mg = re.search(r"MCD\s*\$?\s*=\s*(\d+)", sol.replace("{.}", ""))
        ml = re.search(r"m\.c\.m\.\s*\$?\s*=\s*(\d+)", sol.replace("{.}", ""))
        if mg and ml:
            return int(mg.group(1)) == g and int(ml.group(1)) == l, f"MCD {g}, m.c.m. {l}"
    return None


def verificar(e):
    en, sol = e["enunciado"], e["solucion"] or ""
    r = None if "10^" in sol else divisibilidad(e, sol)  # «Descompón» en potencias de 10 no es factorización
    if r is not None:
        return ("ok" if r[0] else "difiere"), str(r[1])
    m = re.fullmatch(r"\s*(?:\\mbox\{)?\$(.+?)\$\}?\s*", en, re.S)
    if m and "square" not in m.group(1):
        v = evaluar(m.group(1))
        if v is not None:
            ns = numeros(sol)
            vs = evaluar(re.split(r"=", sol.strip().strip("$"))[-1])  # la solución como expresión (p. ej. 8\cdot10^{8})
            return ("ok" if (ns and ns[-1] == v) or vs == v else "difiere"), str(v)
    m = re.search(r"\$([^$]*\d[^$]*)=\s*(-?\d[^$]*)\$", sol)  # la solución trae su propia cuenta: a op b = c
    if m:
        v = evaluar(m.group(1))
        ns = numeros(m.group(2))
        if v is not None and ns:
            pct = "\\%" in m.group(2) and ns[0] / 100 == v
            return ("ok" if ns[0] == v or pct else "difiere"), f"{v} (cuenta de la solución)"
    return "no_calculable", ""


def main():
    sal = sys.argv[sys.argv.index("--salida") + 1] if "--salida" in sys.argv else None
    cods = [a for a in sys.argv[1:] if not a.startswith("--") and a != sal]
    sal = sys.argv[sys.argv.index("--salida") + 1] if "--salida" in sys.argv else None
    cat = {c["id"]: c for c in L.catalogo_completo(".")["contenidos"]}
    inf = []
    for cod in cods:
        ej = L.cargar(cat[cod]["carpeta"] + "/ejercicios.json")["ejercicios"]
        for e in ej:
            est, esp = verificar(e)
            inf.append(dict(id=e["id"], estado=est, esperado=esp, enunciado=e["enunciado"], solucion=e["solucion"]))
    import collections
    print(collections.Counter(x["estado"] for x in inf))
    for x in inf:
        if x["estado"] == "difiere":
            print("DIFIERE", x["id"], "|", x["enunciado"][:90], "| sol:", x["solucion"][:60], "| esperado:", x["esperado"])
    if sal:
        json.dump(inf, open(sal, "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
