"""nam_util.py · Utilidades de los generadores de la ampliación de Números (numeros_ampliacion.py).

Cada generador recibe la dificultad (B, M o A) y un random.Random, y devuelve (enunciado, solución) con
la respuesta CALCULADA, o None si los parámetros no sirven (el motor vuelve a sortear)."""
import math
import os
import sys
from fractions import Fraction as Q

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mp import num, fr, mixto, dec, tipo_decimal, cientifica, a, F, P, C, FC, D  # noqa: E402,F401


def Z(v):
    """Entero con paréntesis si es negativo: (-5)."""
    return f"({num(v)})" if v < 0 else num(v)


def ZQ(q):
    """Racional con paréntesis si es negativo."""
    q = Q(q)
    return f"\\left({fr(q)}\\right)" if q < 0 else fr(q)


def DEC(v, k=2):
    """Número -> texto con coma decimal {,} y punto de miles {.}, sin ceros sobrantes."""
    v = round(float(v), k)
    if abs(v - round(v)) < 1e-9:
        return num(int(round(v)))
    neg = v < 0
    s = f"{abs(v):.{k}f}".rstrip("0")
    ent, fra = s.split(".")
    return ("-" if neg else "") + num(int(ent)) + "{,}" + fra


def DQ(q):
    """Fracción con desarrollo decimal finito -> decimal con {,}."""
    q = Q(q)
    ent, ante, per, sg = _info(q)
    assert not per, q
    return f"{sg}{num(ent)}" + (f"{{,}}{ante}" if ante else "")


def _info(q):
    from mp import decimal_info
    return decimal_info(q)


def PES(v):
    """Pesos chilenos: \\$\\,12{.}000."""
    return "\\$\\," + num(int(round(v)))


def M(t):
    return f"${t}$"


def MB(t):
    """Expresión suelta, sin cortes de línea: \\mbox{$...$}."""
    return f"\\mbox{{${t}$}}"


def divisores(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def es_primo(n):
    return n > 1 and all(n % p for p in range(2, int(n ** 0.5) + 1))


def factores(n):
    """{primo: exponente}"""
    f, p = {}, 2
    while n > 1:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 1
    return f


def fact_tex(n):
    f = factores(n)
    return "\\cdot ".join(f"{p}^{{{e}}}" if e > 1 else f"{p}" for p, e in sorted(f.items()))


def mcd(*v):
    g = 0
    for x in v:
        g = math.gcd(g, x)
    return g


def mcm(*v):
    m = 1
    for x in v:
        m = m * x // math.gcd(m, x)
    return m


def lista(v, sep=",\\ "):
    return sep.join(num(x) if isinstance(x, int) else str(x) for x in v)


def sqrt_simpl(n):
    """n -> (a, b) con sqrt(n) = a*sqrt(b), b libre de cuadrados."""
    a_, b_ = 1, n
    k = 2
    while k * k <= b_:
        while b_ % (k * k) == 0:
            b_ //= k * k
            a_ *= k
        k += 1
    return a_, b_


def raiz_tex(a_, b_, idx=2):
    """a*raiz_idx(b) en LaTeX."""
    r = "\\sqrt{%d}" % b_ if idx == 2 else "\\sqrt[%d]{%d}" % (idx, b_)
    if b_ == 1:
        return num(a_)
    if a_ == 1:
        return r
    if a_ == -1:
        return "-" + r
    return f"{a_}{r}"
