"""Regla 30 · 2M-ALG-ECUAD (ecuación cuadrática, 2° medio)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math

from alg import cuad, pol
from util import E, S, num


def s1_coef(r):
    a, b, c = r.choice([2, 3, -1, 5]), r.randint(-6, 6), r.randint(-9, 9)
    if not b or not c:
        return None
    return S(f"Al escribir ${pol([(a, 'x^2')])}={pol([(-b, 'x'), (-c, '')])}$ en la forma $ax^2+bx+c=0$, los coeficientes son:", f"$a={a},\\ b={b},\\ c={c}$",
             [(f"$a={a},\\ b={-b},\\ c={-c}$", "no cambia los signos al pasar"), (f"$a={a},\\ b={c},\\ c={b}$", "intercambia $b$ y $c$"), (f"$a={-a},\\ b={b},\\ c={c}$", "cambia el signo de $a$")], "Se pasan todos los términos al lado izquierdo.", "M")


def e4_completa(r):
    p, q_ = r.randint(1, 5), r.randint(1, 4)
    # (x+p)^2 = q^2 -> x^2+2px + p^2-q^2 = 0
    c = p * p - q_ * q_
    return E("Resuelve completando el cuadrado de binomio.", f"${cuad(1, 2 * p, c)}=0$",
             f"$(x+{p})^2={q_ * q_}\\Rightarrow x+{p}=\\pm{q_}$: \\ro{{$x={-p + q_}$ o $x={-p - q_}$}}.", "M")


def s4_numero(r):
    b = r.choice([4, 6, 8, 10, 12, 14])
    return S(f"¿Qué número se debe sumar a $x^2+{b}x$ para obtener un cuadrado de binomio?", f"${b * b // 4}$",
             [(f"${b // 2}$", "no eleva al cuadrado"), (f"${b * b}$", "no divide por 2"), (f"${2 * b}$", "duplica")], f"$\\left(\\dfrac{{{b}}}{{2}}\\right)^2$.", "M")


def s4_forma(r):
    p, c = r.randint(1, 6), r.randint(-9, 9)
    return S(f"Al completar cuadrados en ${cuad(1, 2 * p, c)}=0$ se obtiene:", f"$(x+{p})^2={p * p - c}$",
             [(f"$(x+{p})^2={c}$", "no ajusta el término libre"), (f"$(x+{2 * p})^2={4 * p * p - c}$", "no divide por 2"), (f"$(x-{p})^2={p * p - c}$", "cambia el signo")], f"Se suma ${p * p}$ a ambos lados.", "A") if c != p * p - c else None


def s4_resta(r):
    p = r.randint(1, 6)
    return S(f"¿Cuál es el cuadrado de binomio que corresponde a $x^2-{2 * p}x+{p * p}$?", f"$(x-{p})^2$",
             [(f"$(x+{p})^2$", "cambia el signo"), (f"$(x-{2 * p})^2$", "no divide por 2"), (f"$(x-{p * p})^2$", "usa el término libre")], f"$(x-{p})^2=x^2-{2 * p}x+{p * p}$.", "B")


def s4_sol(r):
    p, q_ = r.randint(1, 5), r.randint(1, 5)
    return S(f"Si $(x+{p})^2={q_ * q_}$, ¿cuáles son las soluciones?", f"$x={q_ - p}$ y $x={-q_ - p}$",
             [(f"$x={q_ - p}$ solamente", "olvida la raíz negativa"), (f"$x={q_ * q_ - p}$ y $x={-q_ * q_ - p}$", "no saca la raíz"), (f"$x={q_ + p}$ y $x={-q_ + p}$", "cambia el signo de " + str(p))], "Se saca raíz y se despeja.", "M") if q_ != p else None


def s4_paso(r):
    p = r.randint(2, 6)
    return S(f"Para resolver $x^2+{2 * p}x=5$ completando cuadrados, ¿qué se suma a ambos lados?", f"${p * p}$",
             [(f"${2 * p}$", "suma el coeficiente de $x$"), (f"${4 * p * p}$", "no divide por 2"), ("$5$", "suma el término libre")], f"$\\left(\\dfrac{{{2 * p}}}{{2}}\\right)^2={p * p}$.", "M")


def s4_irracional(r):
    p, k = r.randint(1, 4), r.choice([2, 3, 5, 7])
    return S(f"Al resolver $(x-{p})^2={k}$, las soluciones son:", f"$x={p}\\pm\\sqrt{{{k}}}$",
             [(f"$x={p}\\pm{k}$", "no saca la raíz"), (f"$x=-{p}\\pm\\sqrt{{{k}}}$", "cambia el signo"), (f"$x=\\pm\\sqrt{{{k}}}$", "olvida sumar")], "Se saca raíz y se suma el número.", "M")


def s5_formula(r):
    x1, x2 = r.sample(range(-6, 7), 2); a = r.choice([1, 2])
    b, c = -a * (x1 + x2), a * x1 * x2
    return S(f"¿Cuáles son las soluciones de ${cuad(a, b, c)}=0$?", f"$x={x1}$ y $x={x2}$",
             [(f"$x={-x1}$ y $x={-x2}$", "cambia el signo de $-b$"), (f"$x={x1 + x2}$ y $x={x1 * x2}$", "confunde con suma y producto"), (f"$x={2 * x1}$ y $x={2 * x2}$", "olvida dividir por $2a$")], "Fórmula general.", "M") if x1 and x2 and len({x1, x2, -x1, -x2}) == 4 and x1 + x2 not in (x1, x2) else None


def s5_discriminante(r):
    a, b, c = 1, r.randint(-8, 8), r.randint(-9, 9)
    dsc = b * b - 4 * a * c
    return S(f"¿Cuál es el discriminante de ${cuad(a, b, c)}=0$?", f"${dsc}$",
             [(f"${b * b + 4 * c}$", "suma $4ac$"), (f"${b - 4 * c}$", "no eleva $b$"), (f"${-b * b - 4 * c}$", "cambia el signo de $b^2$")], "$\\Delta=b^2-4ac$.", "M") if len({dsc, b * b + 4 * c, b - 4 * c, -b * b - 4 * c}) == 4 else None


def s8_ecuacion(r):
    x1, x2 = r.sample(range(-7, 8), 2)
    if not x1 or not x2:
        return None
    return S(f"¿Qué ecuación tiene soluciones $x={x1}$ y $x={x2}$?", f"${cuad(1, -(x1 + x2), x1 * x2)}=0$",
             [(f"${cuad(1, x1 + x2, x1 * x2)}=0$", "usa la suma con el signo cambiado"), (f"${cuad(1, -(x1 * x2), x1 + x2)}=0$", "intercambia suma y producto"), (f"${cuad(1, x1 + x2, -x1 * x2)}=0$", "cambia ambos signos")], "$x^2-(x_1+x_2)x+x_1x_2=0$.", "M") if x1 + x2 and len({(x1 + x2), x1 * x2}) == 2 else None


def s8_suma(r):
    a, b, c = r.choice([1, 2, 3]), r.randint(-9, 9), r.randint(-9, 9)
    if not b:
        return None
    return S(f"Sin resolver, ¿cuánto suman las soluciones de ${cuad(a, b, c)}=0$?", f"${num(-b / a) if b % a == 0 else f'-\\dfrac{{{b}}}{{{a}}}' if b > 0 else f'\\dfrac{{{-b}}}{{{a}}}'}$",
             [(f"${num(b / a) if b % a == 0 else f'\\dfrac{{{b}}}{{{a}}}' if b > 0 else f'-\\dfrac{{{-b}}}{{{a}}}'}$", "olvida el signo"), (f"${num(c / a) if c % a == 0 else f'\\dfrac{{{c}}}{{{a}}}'}$", "da el producto"), (f"${-b}$" if a != 1 else f"${b + c}$", "olvida dividir por $a$" if a != 1 else "suma los coeficientes")],
             "$x_1+x_2=-\\dfrac{b}{a}$.", "A")


def s8_producto(r):
    a, b, c = r.choice([1, 2]), r.randint(-9, 9), r.choice([-8, -6, -4, -2, 2, 4, 6, 8])
    return S(f"Sin resolver, ¿cuál es el producto de las soluciones de ${cuad(a, b, c)}=0$?", f"${num(c // a)}$",
             [(f"${num(-c // a)}$", "agrega un signo"), (f"${num(-b / a) if b % a == 0 else -b}$", "da la suma"), (f"${c * a}$", "multiplica por $a$")], "$x_1\\cdot x_2=\\dfrac{c}{a}$.", "A") if b and len({c // a, -c // a, (-b / a) if b % a == 0 else -b, c * a}) == 4 else None


def s8_doble(r):
    k = r.randint(-6, 6)
    if not k:
        return None
    return S(f"¿Qué ecuación tiene a $x={k}$ como solución doble?", f"${cuad(1, -2 * k, k * k)}=0$",
             [(f"${cuad(1, 0, -k * k)}=0$", "da soluciones $\\pm" + str(abs(k)) + "$"), (f"${cuad(1, 2 * k, k * k)}=0$", "cambia el signo"), (f"${cuad(1, -k, k)}=0$", "no usa el cuadrado de binomio")], f"$(x-{k})^2=0$." if k > 0 else f"$(x+{-k})^2=0$.", "A")


def s8_racional(r):
    a, b = r.choice([(1, 2), (1, 3), (2, 3)]); s = r.choice([1, -1])
    return S(f"¿Qué ecuación con coeficientes enteros tiene soluciones $x={s * 2}$ y $x=\\dfrac{{{a}}}{{{b}}}$?", f"${cuad(b, -(2 * s * b + a), 2 * s * a)}=0$",
             [(f"${cuad(1, -(2 * s + a), 2 * s * a)}=0$", "olvida el denominador"), (f"${cuad(b, 2 * s * b + a, 2 * s * a)}=0$", "cambia el signo de la suma"), (f"${cuad(b, -(2 * s * b + a), -2 * s * a)}=0$", "cambia el signo del producto")], f"$(x-{s * 2})({b}x-{a})=0$." if s > 0 else f"$(x+2)({b}x-{a})=0$.", "A")


PLANTILLAS = {1: {"sm": [s1_coef]}, 4: {"ej": [e4_completa], "sm": [s4_numero, s4_forma, s4_resta, s4_sol, s4_paso, s4_irracional]},
              5: {"sm": [s5_formula, s5_discriminante]}, 8: {"sm": [s8_ecuacion, s8_suma, s8_producto, s8_doble, s8_racional]}}
