"""Regla 30 · 1M-ALG-FACT (factorización, 1° medio)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from alg import pol, cuad
from util import E, S


def s2_comun(r):
    a, b = r.randint(-5, 5), r.randint(2, 7); c, d = r.randint(2, 6), r.randint(2, 6)
    if not a:
        return None
    f = f"(x{'+' if a > 0 else '-'}{abs(a)})"
    return S(f"¿Cuál es la factorización de ${c}a{f}-{d}b{f}$?", f"${f}({c}a-{d}b)$",
             [(f"${f}({c}a+{d}b)$", "cambia el signo"), (f"${c * d}ab{f}$", "multiplica los factores"), (f"$({c}a-{d}b)$", "pierde el factor común")], "Se extrae el binomio común.", "M") if b else None


def s2_comun2(r):
    k = r.randint(2, 6); a = r.randint(1, 6)
    return S(f"¿Cuál es la factorización de $m(x+{a})+n(x+{a})+{k}(x+{a})$?", f"$(x+{a})(m+n+{k})$",
             [(f"$(x+{a})(m+n)+{k}$", "deja un término afuera"), (f"$(x+{a})^3(m+n+{k})$", "eleva el factor común"), (f"$mn{k}(x+{a})$", "multiplica los coeficientes")], "Se extrae $(x+" + str(a) + ")$.", "M")


def s2_signo(r):
    a, b = r.randint(1, 6), r.randint(1, 6)
    return S(f"¿A qué es igual $x(a-b)-y(b-a)$?", "$(a-b)(x+y)$",
             [("$(a-b)(x-y)$", "no cambia el signo al invertir el binomio"), ("$(b-a)(x+y)$", "extrae el binomio equivocado"), ("$(a-b)xy$", "multiplica")], "$-(b-a)=(a-b)$.", "A") if a + b else None


def s3_agrupa(r):
    a, b = r.randint(1, 6), r.randint(1, 6)
    return S(f"¿Cuál es la factorización de ${pol([(1, 'x^3'), (a, 'x^2'), (b, 'x'), (a * b, '')])}$?", f"$(x+{a})(x^2+{b})$",
             [(f"$(x+{b})(x^2+{a})$", "intercambia los números"), (f"$(x+{a})(x+{b})$", "olvida el cuadrado"), (f"$x^2(x+{a})+{b}$", "no termina de factorizar")], f"$x^2(x+{a})+{b}(x+{a})$.", "M") if a != b else None


def s3_agrupa2(r):
    a, b = r.randint(2, 6), r.randint(2, 6)
    return S(f"¿Cuál es la factorización de ${a}mx+{a}my+{b}x+{b}y$?", f"$(x+y)({a}m+{b})$",
             [(f"$(x+y)({a}m+{b}m)$", "pone $m$ en ambos términos"), (f"${a * b}m(x+y)$", "multiplica los coeficientes"), (f"$(x+y)+({a}m+{b})$", "suma en vez de multiplicar")], f"${a}m(x+y)+{b}(x+y)$.", "M") if a != b else None


def s3_agrupa_resta(r):
    a, b = r.randint(2, 6), r.randint(2, 6)
    return S(f"¿Cuál es la factorización de $ax-{b}a+{a}x-{a * b}$?", f"$(x-{b})(a+{a})$",
             [(f"$(x+{b})(a+{a})$", "pierde un signo"), (f"$(x-{b})(a-{a})$", "cambia el otro signo"), (f"$a(x-{b})+{a}x$", "no agrupa bien")], f"$a(x-{b})+{a}(x-{b})$.", "A")


def s3_cual(r):
    return S("Para factorizar por agrupación un polinomio de cuatro términos se debe:", "agrupar de a dos, extraer el factor común de cada grupo y luego el binomio común",
             [("sumar todos los coeficientes", "no conoce el método"), ("buscar dos números que sumen y multipliquen", "lo confunde con el trinomio"), ("sacar la raíz de cada término", "lo confunde con cuadrados")], "Se busca un binomio que se repita.", "B") if r else None


def e5_dif(r):
    a, b = r.randint(2, 9), r.randint(1, 9)
    return E("Factoriza como diferencia de cuadrados y comprueba multiplicando.", f"${a * a}x^2-{b * b}y^2$",
             f"$({a}x+{b}y)({a}x-{b}y)$. Comprobación: ${a * a}x^2-{b * b}y^2$. ✓", "M")


def s7_suma(r):
    a = r.randint(2, 5)
    return S(f"¿Cuál es la factorización de $x^3+{a ** 3}$?", f"$(x+{a})(x^2-{a}x+{a * a})$",
             [(f"$(x+{a})(x^2+{a}x+{a * a})$", "usa el signo de la diferencia"), (f"$(x+{a})^3$", "lo confunde con un cubo de binomio"), (f"$(x-{a})(x^2+{a}x+{a * a})$", "factoriza una diferencia")], "$a^3+b^3=(a+b)(a^2-ab+b^2)$.", "M")


def s7_dif(r):
    a = r.randint(2, 5)
    return S(f"¿Cuál es la factorización de ${'8' if a == 2 else a ** 3}-x^3$?", f"$({a}-x)({a * a}+{a}x+x^2)$",
             [(f"$({a}-x)({a * a}-{a}x+x^2)$", "usa el signo de la suma"), (f"$({a}-x)^3$", "lo confunde con un cubo de binomio"), (f"$({a}+x)({a * a}-{a}x+x^2)$", "factoriza una suma")], "$a^3-b^3=(a-b)(a^2+ab+b^2)$.", "M")


def s7_reconoce(r):
    a = r.randint(2, 4)
    return S(f"¿Cuál de estas expresiones es una suma de cubos?", f"$x^3+{a ** 3}$",
             [(f"$x^2+{a * a}$", "la confunde con suma de cuadrados"), (f"$x^3+{a ** 3 + 1}$", "no revisa que sea cubo perfecto"), (f"$x^3-{a ** 3}$", "no mira el signo")], f"${a ** 3}={a}^3$.", "B")


def e8_trinomio(r):
    a = r.choice([2, 3, 5]); p, q_ = r.choice([1, 2, 3]), r.choice([1, 2, 3, 4])
    # (a x + p)(x + q)
    return E("Factoriza el trinomio de la forma $ax^2+bx+c$.", f"${cuad(a, a * q_ + p, p * q_)}$",
             f"$({a}x+{p})(x+{q_})$.", "A")


def e8_trinomio2(r):
    a, c_ = r.choice([2, 3]), r.choice([2, 3]); p, q_ = r.choice([1, -1, 2]), r.choice([1, -2, 3])
    # (a x + p)(c x + q)
    A, B, C = a * c_, a * q_ + c_ * p, p * q_
    if B == 0:
        return None
    return E("Factoriza el trinomio multiplicando y dividiendo por el coeficiente de $x^2$.", f"${cuad(A, B, C)}$",
             f"$({pol([(a, 'x'), (p, '')])})({pol([(c_, 'x'), (q_, '')])})$.", "A")


def e8_comprueba(r):
    a, p, q_ = r.choice([2, 3]), r.randint(1, 4), r.randint(1, 4)
    return E("Comprueba multiplicando si la factorización es correcta; si no lo es, corrígela.", f"${cuad(a, a * q_ + p, p * q_)}=({a}x+{q_})(x+{p})$",
             f"$({a}x+{q_})(x+{p})={cuad(a, a * p + q_, p * q_)}$" + (": es correcta." if a * p + q_ == a * q_ + p else f", no coincide. La correcta es $({a}x+{p})(x+{q_})$."), "A", "Argumentar")


def s8_trinomio(r):
    a, p, q_ = r.choice([2, 3]), r.randint(1, 4), r.randint(1, 4)
    if p == q_:
        return None
    return S(f"¿Qué producto de binomios es igual a ${cuad(a, a * q_ + p, p * q_)}$?", f"$({a}x+{p})(x+{q_})$",
             [(f"$({a}x+{q_})(x+{p})$", "ubica mal los números"), (f"$(x+{p})(x+{q_})$", "olvida el coeficiente"), (f"${a}(x+{p})(x+{q_})$", "saca el coeficiente como factor común")], "Se comprueba multiplicando.", "A")


PLANTILLAS = {2: {"sm": [s2_comun, s2_comun2, s2_signo]}, 3: {"sm": [s3_agrupa, s3_agrupa2, s3_agrupa_resta, s3_cual]}, 5: {"ej": [e5_dif]},
              7: {"sm": [s7_suma, s7_dif, s7_reconoce]}, 8: {"ej": [e8_trinomio, e8_trinomio2, e8_comprueba], "sm": [s8_trinomio]}}
