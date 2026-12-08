"""Regla 30 · 1M-ALG-PNOT (productos notables, 1° medio)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math

from alg import pol
from util import E, S


def s1_mono(r):
    a, b = r.randint(2, 6), r.randint(-6, 6); m, n = r.randint(1, 4), r.randint(1, 4)
    if not b:
        return None
    return S(f"¿Cuál es el resultado de $({a}x^{{{m}}}y)\\cdot({b}xy^{{{n}}})$?", f"${a * b}x^{{{m + 1}}}y^{{{n + 1}}}$",
             [(f"${a + b}x^{{{m + 1}}}y^{{{n + 1}}}$", "suma los coeficientes"), (f"${a * b}x^{{{m}}}y^{{{n}}}$", "no suma los exponentes"), (f"${a * b}x^{{{m * 1}}}y^{{{n + 1}}}$" if m != m + 1 else "", "olvida un exponente")], "Se multiplican coeficientes y se suman exponentes de igual base.", "M") if a + b != a * b else None


def s1_cuadrado(r):
    a, m = r.randint(2, 5), r.randint(2, 4)
    return S(f"¿Cuál es el resultado de $({a}x^{{{m}}})^2$?", f"${a * a}x^{{{2 * m}}}$",
             [(f"${2 * a}x^{{{2 * m}}}$", "multiplica el coeficiente por 2"), (f"${a * a}x^{{{m + 2}}}$", "suma 2 al exponente"), (f"${a}x^{{{2 * m}}}$", "no eleva el coeficiente")], "Se elevan coeficiente y parte literal.", "M")


def s2_distrib(r):
    a, b, c = r.randint(2, 5), r.randint(1, 6), r.randint(1, 6)
    return S(f"¿Cuál es el resultado de $-{a}x(x^2-{b}x+{c})$?", f"${pol([(-a, 'x^3'), (a * b, 'x^2'), (-a * c, 'x')])}$",
             [(f"${pol([(-a, 'x^3'), (-a * b, 'x^2'), (-a * c, 'x')])}$", "no cambia los signos"), (f"${pol([(-a, 'x^2'), (a * b, 'x'), (-a * c, '')])}$", "no suma los exponentes"), (f"${pol([(-a, 'x^3'), (-b, 'x'), (c, '')])}$", "multiplica solo el primer término")], "Se multiplica cada término, cuidando los signos.", "M")


def e7_cubo(r):
    a, b = r.randint(1, 3), r.randint(1, 4); s = r.choice([1, -1])
    t = pol([(a ** 3, "x^3"), (3 * a * a * b * s, "x^2"), (3 * a * b * b, "x"), (b ** 3 * s, "")])
    return E("Desarrolla el cubo de binomio.", f"$({pol([(a, 'x'), (s * b, '')])})^3$", f"${t}$.", "M")


def e7_numerico(r):
    a = r.choice([11, 21, 101, 19, 99])
    base, d = (a - 1, 1) if a % 10 == 1 else (a + 1, -1)
    return E("Calcula usando el cubo de binomio, sin calculadora.", f"${a}^3$",
             f"$({base}{'+' if d > 0 else '-'}1)^3={base}^3{'+' if d > 0 else '-'}3\\cdot{base}^2+3\\cdot{base}{'+' if d > 0 else '-'}1=\\ro{{{a ** 3}}}$.", "A")


def e7_terminos(r):
    a, b = r.randint(1, 3), r.randint(2, 5)
    return E("Escribe el término pedido del desarrollo del cubo de binomio.", f"El término con $x$ en $({pol([(a, 'x'), (b, '')])})^3$.",
             f"$3\\cdot({a}x)\\cdot{b}^2=\\ro{{{3 * a * b * b}x}}$.", "M")


def e8_pascal(r):
    n = r.randint(4, 6); a = r.randint(1, 3)
    co = [math.comb(n, k) * a ** k for k in range(n + 1)]
    t = pol([(co[k], f"x^{{{n - k}}}" if n - k > 1 else ("x" if n - k == 1 else "")) for k in range(n + 1)])
    return E("Desarrolla usando la fila correspondiente del triángulo de Pascal.", f"$(x+{a})^{n}$", f"${t}$.", "A")


def s8_coef(r):
    n, k = r.randint(4, 7), r.randint(1, 3)
    return S(f"En el desarrollo de $(a+b)^{n}$, ¿cuál es el coeficiente de $a^{{{n - k}}}b^{{{k}}}$?", f"${math.comb(n, k)}$",
             [(f"${n * k}$", "multiplica"), (f"${math.comb(n, k + 1)}$", "lee el número siguiente de la fila"), (f"${n}$", "usa el exponente")], f"Fila ${n}$ del triángulo de Pascal.", "M") if len({math.comb(n, k), n * k, math.comb(n, k + 1), n}) == 4 else None


def s8_terminos(r):
    n = r.randint(4, 9)
    return S(f"¿Cuántos términos tiene el desarrollo de $(x+y)^{{{n}}}$?", f"${n + 1}$",
             [(f"${n}$", "olvida un término"), (f"${2 * n}$", "duplica"), (f"${2 ** n}$", "suma de la fila")], f"Hay ${n}+1$ términos.", "B") if len({n + 1, n, 2 * n, 2 ** n}) == 4 else None


def s8_suma(r):
    n = r.randint(3, 7)
    return S(f"¿Cuánto suman los coeficientes del desarrollo de $(x+y)^{{{n}}}$?", f"${2 ** n}$",
             [(f"${n + 1}$", "cuenta los términos"), (f"${n * n}$", "eleva al cuadrado"), (f"${2 * n}$", "multiplica por 2")], f"Se reemplaza $x=y=1$: $2^{{{n}}}$.", "A") if len({2 ** n, n + 1, n * n, 2 * n}) == 4 else None


def s8_signo(r):
    n = r.choice([3, 4, 5])
    return S(f"En el desarrollo de $(x-1)^{n}$, ¿cómo son los signos de los términos?", "Se alternan: $+,-,+,-,\\ldots$",
             [("Todos positivos", "ignora el signo"), ("Todos negativos", "aplica el signo a todo"), ("Solo el último es negativo", "aplica el signo solo al final")], "Las potencias de $-1$ se alternan.", "M")


PLANTILLAS = {1: {"sm": [s1_mono, s1_cuadrado]}, 2: {"sm": [s2_distrib]}, 7: {"ej": [e7_cubo, e7_numerico, e7_terminos]},
              8: {"ej": [e8_pascal], "sm": [s8_coef, s8_terminos, s8_suma, s8_signo]}}
