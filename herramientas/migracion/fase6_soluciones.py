"""Tarea 6.2: calcula con el motor la solución de los ejercicios de ficha que son cálculos verificables
(enteros, fracciones, decimales, porcentajes, potencias de 10, divisibilidad) y la marca "solucion_origen": "motor".
No escribe soluciones de problemas, representaciones, justificaciones ni preguntas abiertas: quedan en null y se
listan en docs/PENDIENTES_SOLUCIONES_7B.md. Cada regla se aplica solo al subtema para el que fue escrita, y toda
expresión se evalúa con aritmética exacta (Fraction). Idempotente: no toca soluciones que ya existen.
Uso (desde la raíz):  python3 herramientas/migracion/fase6_soluciones.py"""
import glob
import json
import math
import re
import sys
from fractions import Fraction as Q

sys.path.insert(0, "herramientas/fabricas")
from mp import cientifica, dec, fr, mixto, num  # noqa: E402


# ------------------------------------------------------------------ evaluador de expresiones LaTeX
class NoSe(Exception):
    pass


def limpiar(s):
    s = s.strip().strip("$").strip()
    s = s.replace("{.}", "").replace("{,}", ".").replace("\\left", "").replace("\\right", "")
    s = re.sub(r"(?<=\d)\.(?=\d{3}(\D|$))", "", s)  # 1.001 -> 1001 (punto de miles sin llaves)
    s = s.replace(",", ".").replace("\\cdot", "*").replace("\\,", "").replace("\\ ", "").replace(" ", "")
    s = s.replace("[", "(").replace("]", ")")
    return s


def evaluar(s, x=None):
    """Evalúa una expresión LaTeX de 7°. x: valor para \\square."""
    s = limpiar(s)
    if x is not None:
        s = s.replace("\\square", "(X)")
    toks = re.findall(r"\\dfrac\{([^{}]*)\}\{([^{}]*)\}|(\d+(?:\.\d+)?)|(X)|(\\%)|([-+*:()|^{}])|(.)", s)
    pos = [0]

    def ver():
        return toks[pos[0]] if pos[0] < len(toks) else None

    def tomar():
        t = ver(); pos[0] += 1; return t

    def atomo():
        t = tomar()
        if t is None:
            raise NoSe("fin")
        if t[0]:
            v = Q(evaluar(t[0])) / Q(evaluar(t[1]))
        elif t[2]:
            v = Q(t[2])
            n = ver()
            if n and n[0]:  # número mixto: 1\dfrac{2}{3}
                tomar(); v += Q(evaluar(n[0])) / Q(evaluar(n[1]))
        elif t[3]:
            v = Q(x)
        elif t[5] == "(":
            v = suma()
            if tomar()[5] != ")":
                raise NoSe(")")
        elif t[5] == "|":
            v = abs(suma())
            if tomar()[5] != "|":
                raise NoSe("|")
        elif t[5] == "-":
            return -potencia()
        else:
            raise NoSe(str(t))
        return v

    def potencia():
        b = atomo()
        while ver() and ver()[4]:  # p\%
            tomar(); b = b / 100
        if ver() and ver()[5] == "^":
            tomar()
            if ver()[5] == "{":
                tomar(); e = suma(); tomar()
            else:
                e = Q(tomar()[2])
            if e.denominator != 1:
                raise NoSe("exp")
            b = b ** int(e)
        return b

    def producto():
        v = potencia()
        while ver() and ver()[5] in ("*", ":"):
            op = tomar()[5]
            w = potencia()
            v = v * w if op == "*" else v / w
        return v

    def suma():
        v = producto()
        while ver() and ver()[5] in ("+", "-"):
            op = tomar()[5]
            w = producto()
            v = v + w if op == "+" else v - w
        return v

    v = suma()
    if pos[0] != len(toks):
        raise NoSe("sobra: " + s)
    return v


def numero(t):
    return evaluar(t)


def D(q):  # decimal o entero chileno
    return "$" + dec(Q(q)) + "$"


def F(q):
    return "$" + fr(Q(q)) + "$"


def usa_decimal(e):
    return "," in e


def resolver_cuadrado(izq, der):
    """Ecuación lineal con \\square: devuelve el valor que la cumple (comprobado por sustitución)."""
    lado = lambda x: evaluar(izq, x) - evaluar(der, x)  # noqa: E731
    f0, f1 = lado(0), lado(1)
    if f1 == f0:
        raise NoSe("no lineal")
    x = -f0 / (f1 - f0)
    if lado(x) != 0:
        raise NoSe("no comprueba")
    return x


def primos_hasta(n):
    return [p for p in range(2, n + 1) if all(p % d for d in range(2, int(p ** 0.5) + 1))]


def es_primo(n):
    return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))


def factores(n):
    out, d = {}, 2
    while n > 1:
        while n % d == 0:
            out[d] = out.get(d, 0) + 1; n //= d
        d += 1
    return "\\cdot".join(f"{p}^{{{e}}}" if e > 1 else str(p) for p, e in out.items())


def mcm(*xs):
    r = 1
    for x in xs:
        r = r * x // math.gcd(r, x)
    return r


def mcd(*xs):
    r = 0
    for x in xs:
        r = math.gcd(r, x)
    return r


def lista_nums(t):
    return [int(evaluar(m)) for m in re.findall(r"\$([^$]*)\$", t)]


def comparar(e):
    m = re.fullmatch(r"(.*)\\ \\square\\ (.*)", e.replace("$", "").strip())
    if not m:
        raise NoSe("cmp")
    a, b = evaluar(pct_de(m.group(1))), evaluar(pct_de(m.group(2)))
    s = "<" if a < b else (">" if a > b else "=")
    return f"${m.group(1)}{s}{m.group(2)}$"


def pct_de(t):
    """'20\\% de 90' -> '20\\%*90' (porcentaje de una cantidad como producto)."""
    return re.sub(r"\$?\s*de\s*\$?", "*", t)


# ------------------------------------------------------------------ reglas por subtema
def regla(sub, e):
    t = e.strip()
    solo = re.fullmatch(r"\$([^$]*)\$", t)
    expr = solo.group(1) if solo else None
    if "\\square" in t and solo and "=" in expr and sub not in ("7B-NUM-POT-06",):
        izq, der = expr.split("=")
        x = resolver_cuadrado(izq, der)
        return "$" + (dec(x) if usa_decimal(expr) else fr(x)) + "$"
    if sub in ("7B-NUM-ENT-02", "7B-NUM-FRAC-04", "7B-NUM-PORC-10", "7B-NUM-POT-11") and "\\square" in t:
        return comparar(t)
    if sub == "7B-NUM-ENT-03" and solo:
        v = evaluar(expr)
        return f"Opuesto: ${num(-v)}$; valor absoluto: ${num(abs(v))}$"
    if sub == "7B-NUM-ENT-04":
        m = re.fullmatch(r"\$(-?\d+)\$ y \$(-?\d+)\$", t)
        if m:
            return f"${abs(int(m.group(1)) - int(m.group(2)))}$"
        m = re.fullmatch(r"Enteros a distancia \$(\d+)\$ de \$(-?\d+)\$", t)
        if m:
            d, c = int(m.group(1)), int(m.group(2))
            return f"${c - d}$ y ${c + d}$"
    if sub == "7B-NUM-ENT-09":
        m = re.fullmatch(r"De \$(-?\d+)\\,\^\\circ\$C a \$(-?\d+)\\,\^\\circ\$C", t)
        if m:
            v = int(m.group(2)) - int(m.group(1))
            return f"${'+' if v > 0 else ''}{v}\\,^\\circ$C ({'aumento' if v > 0 else 'disminución'})"
    if sub == "7B-NUM-ENT-08":
        m = re.fullmatch(r"Resta \$(-?\d+)\$ de \$(-?\d+)\$", t)
        if m:
            a, b = int(m.group(1)), int(m.group(2))
            return f"${b}-({a})={b - a}$"
    if sub == "7B-NUM-FRAC-02":
        m = re.fullmatch(r"\$\\dfrac\{(\d+)\}\{(\d+)\}\$ por \$(\d+)\$", t)
        if m:
            a, b, k = map(int, m.groups())
            return f"$\\dfrac{{{a * k}}}{{{b * k}}}$"
        m = re.fullmatch(r"\$\\dfrac\{(\d+)\}\{(\d+)\}\$ a denominador \$(\d+)\$", t)
        if m:
            a, b, d = map(int, m.groups())
            if d % b == 0:
                return f"$\\dfrac{{{a * d // b}}}{{{d}}}$"
    if sub == "7B-NUM-FRAC-03" and solo:
        return F(evaluar(expr))
    if sub == "7B-NUM-FRAC-05" and solo:
        v = evaluar(expr)
        return "$" + (fr(v) if re.match(r"\d+\\dfrac", expr) else mixto(v)) + "$"
    if sub == "7B-NUM-FRAC-08":
        m = re.fullmatch(r"(.*)=\$", t)
        if m:
            v = evaluar(pct_de(m.group(1).replace("\\$", "")))
            return "$" + ("\\$\\," if "\\$" in t else "") + fr(v) + "$"
    if sub == "7B-NUM-FRAC-10":
        m = re.fullmatch(r"\$([^$]*)\$ a (decimal|fracción)", t)
        if m:
            v = evaluar(m.group(1))
            return D(v) if m.group(2) == "decimal" else F(v)
        if "\\square" in t:
            return comparar(t)
    if sub == "7B-NUM-PORC-02" and solo:
        v = evaluar(expr)
        if "\\%" in expr:
            return f"${fr(v)}={dec(v)}$"
        return f"${dec(v * 100)}\\%$"
    if sub in ("7B-NUM-PORC-03", "7B-NUM-PORC-04", "7B-NUM-PORC-05", "7B-NUM-PORC-06", "7B-NUM-PORC-09"):
        m = re.fullmatch(r"\$([\d{},]+)\\%\$ de \$([\d{},.]+)\$", t)
        if m:
            return D(evaluar(m.group(1)) / 100 * evaluar(m.group(2)))
        m = re.fullmatch(r"\$x\$ es el \$([\d{},]+)\\%\$ de \$([\d{},.]+)\$", t)
        if m:
            return "$x=" + dec(evaluar(m.group(1)) / 100 * evaluar(m.group(2))) + "$"
        m = re.fullmatch(r"\$([\d{},.]+)\$ es el \$([\d{},]+)\\%\$ de \$x\$", t)
        if m:
            return "$x=" + dec(evaluar(m.group(1)) * 100 / evaluar(m.group(2))) + "$"
    if sub == "7B-NUM-PORC-07":
        m = re.fullmatch(r"\$([\d{},.]+)\$ de \$([\d{},.]+)\$", t)
        if m:
            return "$" + dec(evaluar(m.group(1)) / evaluar(m.group(2)) * 100) + "\\%$"
    if sub == "7B-NUM-PORC-08":
        m = re.fullmatch(r"\$([\d{},]+)\\%\$ es \$([\d{},.]+)\$", t)
        if m:
            return D(evaluar(m.group(2)) * 100 / evaluar(m.group(1)))
    if sub == "7B-NUM-PORC-11":
        m = re.fullmatch(r"Grados de \$([\d{},]+)\\%\$", t)
        if m:
            return "$" + dec(evaluar(m.group(1)) / 100 * 360) + "^\\circ$"
        m = re.fullmatch(r"\\% de \$(\d+)\^\\circ\$", t)
        if m:
            return "$" + dec(Q(int(m.group(1)), 360) * 100) + "\\%$"
    if sub == "7B-NUM-PORC-12":
        m = re.fullmatch(r"\$\\\$\\,([\d{}.]+)\$ con (?:\$([\d]+)\\%\$ de descuento|alza de \$(\d+)\\%\$)", t)
        if m:
            p = evaluar(m.group(1))
            v = p * (1 - Q(int(m.group(2)), 100)) if m.group(2) else p * (1 + Q(int(m.group(3)), 100))
            return "$\\$\\," + dec(v) + "$"
    if sub in ("7B-NUM-POT-02",) and solo:
        v = evaluar(expr)
        if "^" in expr:
            return "$" + num(int(v)) + "$"
        k = round(math.log10(v))
        if Q(10) ** k == v:
            return f"$10^{{{k}}}$"
    if sub in ("7B-NUM-POT-03", "7B-NUM-POT-06", "7B-NUM-POT-07", "7B-NUM-POT-08") and solo and "\\square" not in expr:
        return D(evaluar(expr))
    if sub == "7B-NUM-POT-09" and solo:
        v = evaluar(expr)
        k = round(math.log10(v))
        if Q(10) ** k == v:
            return f"$10^{{{k}}}$"
    if sub == "7B-NUM-POT-10" and solo:
        return "$" + cientifica(evaluar(expr)) + "$"
    if sub == "7B-NUM-POT-11" and solo and "\\square" not in expr:
        return D(evaluar(expr))
    if sub == "7B-NUM-POT-05" and solo:
        v = int(evaluar(expr))
        s = str(v)
        return "$" + "+".join(f"{c}\\cdot10^{{{len(s) - 1 - i}}}" for i, c in enumerate(s) if c != "0") + "$"
    if sub == "7B-NUM-POT-04" and solo:
        m = re.search(r"\\underline\{(\d)\}", expr)
        resto = re.sub(r"\\underline\{(\d)\}", r"\1", expr).replace("{.}", "")
        idx = re.sub(r"\\underline\{(\d)\}", "U", expr).replace("{.}", "").index("U")
        k = len(resto) - 1 - idx
        return f"${m.group(1)}\\cdot10^{{{k}}}={num(int(m.group(1)) * 10 ** k)}$"
    # divisibilidad
    if sub == "7B-NUM-DIV-01":
        m = re.fullmatch(r"Seis primeros múltiplos de \$(\d+)\$", t)
        if m:
            n = int(m.group(1)); return "$" + ",\\ ".join(str(n * k) for k in range(1, 7)) + "$"
        m = re.fullmatch(r"Divisores de \$([\d{}.]+)\$", t)
        if m:
            n = int(evaluar(m.group(1))); return "$" + ",\\ ".join(str(d) for d in range(1, n + 1) if n % d == 0) + "$"
    if sub == "7B-NUM-DIV-02" and solo and "\\dots" not in expr:
        return "par" if evaluar(expr) % 2 == 0 else "impar"
    if sub in ("7B-NUM-DIV-03", "7B-NUM-DIV-04") and solo:
        n = int(evaluar(expr))
        ds = (2, 3, 5, 9, 10) if sub.endswith("03") else (4, 6, 8)
        si = [str(d) for d in ds if n % d == 0]
        return "Divisible por " + (", ".join(f"${d}$" for d in si) if si else "ninguno")
    if sub == "7B-NUM-DIV-05":
        if solo:
            n = int(evaluar(expr)); return f"${num(n)}={factores(n)}$"
        m = re.fullmatch(r"Clasifica: (.*)", t)
        if m:
            ns = lista_nums(m.group(1)) or [int(x) for x in re.findall(r"\d+", m.group(1))]
            return "; ".join(f"${n}$ {'primo' if es_primo(n) else 'compuesto ($' + factores(n) + '$)'}" for n in ns)
        m = re.fullmatch(r"Primos menores que \$(\d+)\$", t)
        if m:
            return "$" + ",\\ ".join(map(str, primos_hasta(int(m.group(1)) - 1))) + "$"
    if sub == "7B-NUM-DIV-06":
        m = re.fullmatch(r"Primos entre \$(\d+)\$ y \$(\d+)\$", t)
        if m:
            a, b = int(m.group(1)), int(m.group(2))
            return "$" + ",\\ ".join(str(p) for p in primos_hasta(b) if p > a) + "$"
        m = re.fullmatch(r"¿Cuántos primos hay menores que \$(\d+)\$\?", t)
        if m:
            return f"${len(primos_hasta(int(m.group(1)) - 1))}$"
        m = re.fullmatch(r"¿Es primo \$(\d+)\$\?", t)
        if m:
            n = int(m.group(1))
            return "Sí" if es_primo(n) else f"No: ${n}={factores(n)}$"
    if sub in ("7B-NUM-DIV-07", "7B-NUM-DIV-08", "7B-NUM-DIV-09", "7B-NUM-DIV-10"):
        ns = [int(evaluar(x)) for x in re.findall(r"\$([^$]*)\$", t)]
        if len(ns) >= 2 and re.fullmatch(r"(\$[^$]*\$(, | y ))+\$[^$]*\$", t):
            a, b = mcd(*ns), mcm(*ns)
            if sub.endswith("07"):
                comunes = [d for d in range(1, min(ns) + 1) if all(n % d == 0 for n in ns)]
                return ("Divisores comunes: $" + ",\\ ".join(map(str, comunes)) + "$; primeros múltiplos comunes: $"
                        + ",\\ ".join(str(b * k) for k in range(1, 4)) + "$")
            if sub.endswith("10"):
                return ("Sí son" if a == 1 else f"No son (MCD $={a}$)") + f" primos entre sí; m.c.m. $={b}$"
            return f"MCD $={a}$, m.c.m. $={num(b)}$"
    raise NoSe("sin regla")


def main():
    calc, pend, muestras = 0, {}, []
    for ruta in sorted(glob.glob("contenido/numeros/7B/*/teoria.json")):
        d = json.load(open(ruta))
        for b in d["bloques"]:
            for e in b["ejercicios"]["lista"]:
                if e.get("solucion") is not None:
                    continue
                try:
                    s = regla(b["subtema"], e["enunciado"])
                except (NoSe, ValueError, ZeroDivisionError, IndexError, AttributeError, TypeError):
                    s = None
                if s is None:
                    pend.setdefault(d["contenido"], {}).setdefault((b["subtema"], b["titulo"], b["ejercicios"]["instruccion"]), []).append(e["enunciado"])
                else:
                    e["solucion"], e["solucion_origen"] = s, "motor"
                    calc += 1
                    muestras.append((b["subtema"], e["enunciado"], s))
        json.dump(d, open(ruta, "w"), ensure_ascii=False, indent=1)
    n_pend = sum(len(v) for c in pend.values() for v in c.values())
    out = ["# Soluciones pendientes de los ejercicios de ficha · 7° básico (tarea 6.2)", "",
           f"El motor calculó {calc} soluciones (marcadas `\"solucion_origen\": \"motor\"`). Quedan {n_pend} sin solución:",
           "problemas, representaciones, justificaciones, preguntas abiertas o cálculos que el motor no puede comprobar.",
           "Se escriben en `contenido/numeros/7B/<tema>/teoria.json`, campo `solucion` del ejercicio.", ""]
    for c, subs in pend.items():
        out.append(f"## {c}\n")
        for (sub, tit, instr), es in subs.items():
            out.append(f"**{sub} · {tit}** ({len(es)}){' · instrucción: ' + instr if instr else ''}\n")
            out += [f"- {x}" for x in es]
            out.append("")
    open("docs/PENDIENTES_SOLUCIONES_7B.md", "w").write("\n".join(out) + "\n")
    json.dump(muestras, open("salida/muestras_soluciones.json", "w"), ensure_ascii=False, indent=0)
    print(f"{calc} soluciones calculadas, {n_pend} pendientes")


if __name__ == "__main__":
    main()
