"""Regla 30 · 3M-NUM-COMP (números complejos, 3° medio)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from fractions import Fraction as F

from util import E, S, num


def q(x):
    x = F(x)
    if x.denominator == 1:
        return num(x.numerator)
    return f"{'-' if x < 0 else ''}\\dfrac{{{abs(x.numerator)}}}{{{x.denominator}}}"


def z(a, b):
    """a+bi en LaTeX (a, b racionales)."""
    a, b = F(a), F(b)
    if b == 0:
        return q(a)
    bi = ("" if abs(b) == 1 else q(abs(b))) + "i"
    if a == 0:
        return ("-" if b < 0 else "") + bi
    return f"{q(a)}{'-' if b < 0 else '+'}{bi}"


def par(a, b):
    return f"\\left({z(a, b)}\\right)"


def nz(r, lo=-9, hi=9):
    while True:
        a, b = r.randint(lo, hi), r.randint(lo, hi)
        if a and b:
            return a, b


def mul(x, y):
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])


IPOT = {0: (1, 0), 1: (0, 1), 2: (-1, 0), 3: (0, -1)}


# ================================================================== 01 unidad imaginaria
def e1_suma_raices(r):
    a, b = r.sample([4, 9, 16, 25, 36, 49, 64, 81, 100], 2)
    return E("Calcula usando la unidad imaginaria $i$ y escribe el resultado en la forma $bi$.",
             f"$\\sqrt{{-{a}}}+\\sqrt{{-{b}}}$", f"${int(a ** .5)}i+{int(b ** .5)}i=\\ro{{{int(a ** .5) + int(b ** .5)}i}}$.", "B")


def e1_no_exacta(r):
    k = r.choice([2, 3, 5, 6, 7, 10]); c = r.choice([1, 4, 9])
    return E("Escribe la raíz usando la unidad imaginaria $i$ (simplifica la raíz si se puede).",
             f"$\\sqrt{{-{k * c}}}$", f"$\\sqrt{{-{k * c}}}=\\sqrt{{{k * c}}}\\,i=\\ro{{{'' if c == 1 else int(c ** .5)}\\sqrt{{{k}}}\\,i}}$.", "M")


def e1_ecuacion(r):
    a = r.choice([4, 9, 16, 25, 36, 49])
    return E("Resuelve la ecuación en los números complejos usando la unidad imaginaria.", f"$x^2=-{a}$",
             f"$x=\\pm\\sqrt{{-{a}}}=\\ro{{\\pm{int(a ** .5)}i}}$.", "M")


def e1_producto(r):
    a, b = r.sample([4, 9, 16, 25], 2)
    return E("Calcula el producto escribiendo primero cada raíz con la unidad imaginaria $i$.",
             f"$\\sqrt{{-{a}}}\\cdot\\sqrt{{-{b}}}$", f"${int(a ** .5)}i\\cdot{int(b ** .5)}i={int(a ** .5) * int(b ** .5)}i^2=\\ro{{-{int(a ** .5) * int(b ** .5)}}}$. (No es $\\sqrt{{{a * b}}}$.)", "A", "Argumentar")


def e1_comprueba(r):
    a = r.randint(2, 9)
    return E("Comprueba que el número es solución de la ecuación.", f"$x={a}i$ en $x^2+{a * a}=0$",
             f"$({a}i)^2+{a * a}={a * a}i^2+{a * a}=-{a * a}+{a * a}=0$. ✓", "B", "Argumentar")


def e1_resta2(r):
    a, b = r.sample([4, 9, 16, 25, 36, 49, 64], 2); k = r.randint(2, 5)
    res = k * int(a ** .5) - int(b ** .5)
    return E("Calcula usando la unidad imaginaria $i$ y escribe el resultado en la forma $bi$.",
             f"${k}\\sqrt{{-{a}}}-\\sqrt{{-{b}}}$", f"${k}\\cdot{int(a ** .5)}i-{int(b ** .5)}i=\\ro{{{z(0, res)}}}$.", "M") if res else None


def s1_raiz(r):
    a = r.choice([4, 9, 16, 25, 36, 49, 64, 81])
    s = int(a ** .5)
    return S(f"¿A qué es igual $\\sqrt{{-{a}}}$?", f"${s}i$",
             [(f"$-{s}$", "saca la raíz y pone el signo afuera"), (f"${a}i$", "no saca la raíz"), (f"$-{s}i$", "agrega un signo")], f"$\\sqrt{{-{a}}}=\\sqrt{{{a}}}\\cdot\\sqrt{{-1}}={s}i$.", "B")


def s1_producto(r):
    a, b = r.sample([4, 9, 16, 25], 2); p = int(a ** .5) * int(b ** .5)
    return S(f"¿Cuál es el valor de $\\sqrt{{-{a}}}\\cdot\\sqrt{{-{b}}}$?", f"${-p}$",
             [(f"${p}$", "multiplica los radicandos como si fueran positivos"), (f"${p}i$", "olvida que $i^2=-1$"), (f"$-{p}i$", "deja la $i$")], f"${int(a ** .5)}i\\cdot{int(b ** .5)}i={p}i^2=-{p}$.", "A")


def s1_ecuacion(r):
    a = r.choice([4, 9, 16, 25, 36])
    s = int(a ** .5)
    return S(f"¿Cuáles son las soluciones de $x^2=-{a}$?", f"${s}i$ y $-{s}i$",
             [(f"${s}$ y $-{s}$", "olvida el signo negativo"), (f"Solo ${s}i$", "olvida la solución negativa"), ("No tiene solución", "no usa los complejos")], f"$x=\\pm\\sqrt{{-{a}}}=\\pm{s}i$.", "M")


def s1_i2(r):
    k = r.randint(2, 9)
    return S(f"¿Cuál es el valor de ${k}i^2$?", f"${-k}$", [(f"${k}$", "cree que $i^2=1$"), (f"${k * k}$", "eleva también el coeficiente"), (f"${-k}i$", "deja la $i$")], f"$i^2=-1$, así ${k}i^2=-{k}$.", "B")


# ================================================================== 02 potencias de i
def e2_potencia(r):
    n = r.randint(10, 99)
    v = IPOT[n % 4]
    return E("Calcula la potencia de $i$ usando el resto de dividir el exponente por $4$.", f"$i^{{{n}}}$",
             f"${n}={4 * (n // 4)}+{n % 4}$, así $i^{{{n}}}=i^{{{n % 4}}}=\\ro{{{z(*v)}}}$.", "M")


def e2_suma(r):
    n = r.randint(10, 60)
    v = [IPOT[(n + k) % 4] for k in range(4)]
    return E("Calcula la suma de potencias de $i$.", f"$i^{{{n}}}+i^{{{n + 1}}}+i^{{{n + 2}}}+i^{{{n + 3}}}$",
             "Cuatro potencias consecutivas de $i$ suman $\\ro{0}$: " + "+".join(f"\\left({z(*x)}\\right)" for x in v).join("$$") + ".", "A", "Argumentar")


def e2_producto(r):
    a, b = r.randint(5, 40), r.randint(5, 40)
    v = IPOT[(a + b) % 4]
    return E("Calcula el producto de potencias de $i$.", f"$i^{{{a}}}\\cdot i^{{{b}}}$",
             f"$i^{{{a + b}}}$ y ${a + b}$ deja resto ${(a + b) % 4}$ al dividir por $4$: \\ro{{${z(*v)}$}}.", "M")


def e2_negativa(r):
    n = r.randint(1, 7)
    v = IPOT[(-n) % 4]
    return E("Calcula la potencia de $i$ con exponente negativo (recuerda que $i^{-1}=\\dfrac{1}{i}=-i$).", f"$i^{{-{n}}}$",
             f"$i^{{-{n}}}=i^{{{(-n) % 4}}}=\\ro{{{z(*v)}}}$, porque $i^4=1$.", "A")


def e2_coef(r):
    k, n = r.randint(2, 9), r.randint(5, 50)
    v = IPOT[n % 4]
    return E("Calcula y escribe el resultado en la forma $a+bi$.", f"${k}i^{{{n}}}$", f"$i^{{{n}}}={z(*v)}$, así ${k}i^{{{n}}}=\\ro{{{z(k * v[0], k * v[1])}}}$.", "M")


def e2_resta(r):
    a, b = r.randint(5, 50), r.randint(5, 50)
    va, vb = IPOT[a % 4], IPOT[b % 4]
    return E("Calcula y escribe el resultado en la forma $a+bi$.", f"$i^{{{a}}}-i^{{{b}}}$",
             f"$i^{{{a}}}={z(*va)}$ e $i^{{{b}}}={z(*vb)}$: \\ro{{${z(va[0] - vb[0], va[1] - vb[1])}$}}.", "M")


def e2_exponente(r):
    k = r.choice([1, 2, 3])
    v = IPOT[k]
    return E("Encuentra tres exponentes distintos $n$, mayores que $10$, que cumplan la igualdad.", f"$i^n={z(*v)}$",
             f"$n$ debe dejar resto ${k}$ al dividir por $4$: por ejemplo ${12 + k}$, ${16 + k}$ y ${20 + k}$.", "M", "Argumentar")


def s2_pot(r):
    n = r.randint(20, 99); v = IPOT[n % 4]
    otros = [IPOT[k] for k in range(4) if IPOT[k] != v]
    err = ["usa mal el resto", "divide por 2 en vez de 4", "cuenta el ciclo desde 1"]
    return S(f"Al simplificar $i^{{{n}}}$ se obtiene:", f"${z(*v)}$", [(f"${z(*o)}$", e) for o, e in zip(otros, err)], f"${n}$ deja resto ${n % 4}$ al dividir por $4$.", "M")


def s2_suma4(r):
    n = r.randint(5, 40)
    return S(f"¿Cuál es el valor de $i^{{{n}}}+i^{{{n + 1}}}+i^{{{n + 2}}}+i^{{{n + 3}}}$?", "$0$",
             [("$4$", "cree que cada potencia vale 1"), ("$4i$", "suma los exponentes como si fueran $i$"), ("$-1$", "toma solo una potencia")], "Las cuatro potencias del ciclo suman 0.", "A", "Argumentar")


def s2_prod(r):
    a, b = r.randint(5, 30), r.randint(5, 30); v = IPOT[(a + b) % 4]
    otros = [IPOT[k] for k in range(4) if IPOT[k] != v]
    return S(f"¿Cuál es el valor de $i^{{{a}}}\\cdot i^{{{b}}}$?", f"${z(*v)}$", [(f"${z(*o)}$", e) for o, e in zip(otros, ["multiplica los exponentes", "usa el resto de uno solo", "se equivoca en el ciclo"])],
             f"$i^{{{a + b}}}$ y ${a + b}$ deja resto ${(a + b) % 4}$.", "M")


# ================================================================== 03 forma binomial e igualdad
def s3_partes(r):
    a, b = nz(r)
    return S(f"¿Cuál es la parte imaginaria de $z={z(a, b)}$?", f"${b}$",
             [(f"${z(0, b)}$", "incluye la $i$"), (f"${a}$", "da la parte real"), (f"${-b}$", "cambia el signo")], "La parte imaginaria es el número que acompaña a $i$, sin la $i$.", "B")


def s3_igualdad(r):
    a, b = nz(r); c, d = nz(r, -5, 5)
    # (x+c) + (y+d)i = a + bi
    return S(f"Si $(x{'+' if c > 0 else '-'}{abs(c)})+(y{'+' if d > 0 else '-'}{abs(d)})i={z(a, b)}$, con $x$ e $y$ reales, ¿cuánto vale $x+y$?", f"${a - c + b - d}$",
             [(f"${a + c + b + d}$", "suma en vez de restar"), (f"${a + b}$", "no despeja"), (f"${a - c - (b - d)}$", "resta las soluciones")],
             f"$x={a - c}$, $y={b - d}$.", "M") if len({a - c + b - d, a + c + b + d, a + b, a - c - (b - d)}) == 4 else None


def s3_real(r):
    a, b = nz(r)
    return S(f"¿Para qué valor de $k$ el número $z={a}+(k{'-' if b > 0 else '+'}{abs(b)})i$ es un número real?", f"$k={b}$",
             [(f"$k={-b}$", "cambia el signo"), (f"$k={a}$", "usa la parte real"), ("$k=0$", "anula $k$ y no el paréntesis")], "La parte imaginaria debe ser 0.", "M") if a != b and a != -b else None


def s3_imag_puro(r):
    a, b = nz(r)
    return S(f"¿Para qué valor de $m$ el número $z=(m{'-' if a > 0 else '+'}{abs(a)})+{b}i$ es imaginario puro?", f"$m={a}$",
             [(f"$m={-a}$", "cambia el signo"), (f"$m={b}$", "usa la parte imaginaria"), ("$m=0$", "anula $m$")], "La parte real debe ser 0.", "M") if a != b and a != -b else None


# ================================================================== 04 plano complejo
def s4_cuadrante(r):
    a, b = nz(r)
    c = {(1, 1): "I", (-1, 1): "II", (-1, -1): "III", (1, -1): "IV"}[(1 if a > 0 else -1, 1 if b > 0 else -1)]
    otros = [x for x in ["I", "II", "III", "IV"] if x != c]
    return S(f"¿En qué cuadrante del plano complejo está $z={z(a, b)}$?", f"Cuadrante {c}",
             [(f"Cuadrante {o}", e) for o, e in zip(otros, ["confunde los ejes", "cambia un signo", "cuenta los cuadrantes al revés"])], f"Parte real ${a}$ y parte imaginaria ${b}$.", "B", "Representar")


def s4_punto(r):
    a, b = nz(r)
    return S(f"¿Qué punto del plano representa al número $z={z(a, b)}$?", f"$({a},{b})$",
             [(f"$({b},{a})$", "invierte las coordenadas"), (f"$({a},{-b})$", "da el conjugado"), (f"$({-a},{b})$", "cambia el signo de la parte real")], "La parte real va en el eje horizontal y la imaginaria en el vertical.", "B", "Representar") if abs(a) != abs(b) else None


# ================================================================== 06 por un real y por i
def s6_real(r):
    k = r.choice([-4, -3, -2, 2, 3, 4, 5]); a, b = nz(r, -6, 6)
    return S(f"¿Cuál es el resultado de ${k}{par(a, b)}$?", f"${z(k * a, k * b)}$",
             [(f"${z(k * a, b)}$", "multiplica solo la parte real"), (f"${z(a, k * b)}$", "multiplica solo la parte imaginaria"), (f"${z(k + a, k + b)}$", "suma en vez de multiplicar")], "Se multiplica cada parte.", "B") if k + a != k * a or k + b != k * b else None


def s6_por_i(r):
    a, b = nz(r, -7, 7)
    return S(f"¿Cuál es el resultado de $i{par(a, b)}$?", f"${z(-b, a)}$",
             [(f"${z(b, a)}$", "olvida que $i^2=-1$"), (f"${z(-a, b)}$", "cambia el signo equivocado"), (f"${z(a, -b)}$", "da el conjugado")], f"$i\\cdot{par(a, b)}={z(0, a)}+({q(b)})i^2={z(-b, a)}$.", "M") if len({(-b, a), (b, a), (-a, b), (a, -b)}) == 4 else None


def s6_rota(r):
    a, b = nz(r, -6, 6)
    return S(f"Multiplicar $z={z(a, b)}$ por $i$ en el plano complejo equivale a:", "rotar $z$ en $90^\\circ$ en sentido antihorario",
             [("reflejar $z$ en el eje real", "lo confunde con el conjugado"), ("rotar $z$ en $180^\\circ$", "lo confunde con multiplicar por $-1$"), ("trasladar $z$ una unidad hacia arriba", "lo confunde con sumar $i$")],
             f"$i\\cdot{par(a, b)}={z(-b, a)}$: el punto gira $90^\\circ$.", "A", "Representar")


def s6_i2(r):
    a, b = nz(r, -6, 6); k = r.randint(2, 4)
    return S(f"¿Cuál es el resultado de ${k}i{par(a, b)}$?", f"${z(-k * b, k * a)}$",
             [(f"${z(k * b, k * a)}$", "olvida que $i^2=-1$"), (f"${z(-b, a)}$", "olvida el factor real"), (f"${z(k * a, k * b)}$", "olvida la $i$")], "Se multiplica por el real y por $i$.", "M") if len({(-k * b, k * a), (k * b, k * a), (-b, a), (k * a, k * b)}) == 4 else None


# ================================================================== 08 conjugado
def s8_conj(r):
    a, b = nz(r)
    return S(f"¿Cuál es el conjugado de $z={z(a, b)}$?", f"${z(a, -b)}$",
             [(f"${z(-a, b)}$", "cambia el signo de la parte real"), (f"${z(-a, -b)}$", "da el opuesto"), (f"${z(b, a)}$", "intercambia las partes")], "Se cambia solo el signo de la parte imaginaria.", "B") if abs(a) != abs(b) else None


def s8_producto(r):
    a, b = nz(r, -7, 7)
    return S(f"Si $z={z(a, b)}$, ¿cuánto vale $z\\cdot\\overline{{z}}$?", f"${a * a + b * b}$",
             [(f"${a * a - b * b}$", "resta los cuadrados"), (f"${z(a * a, b * b)}$", "deja la $i$"), (f"${(a + b) ** 2}$", "suma antes de elevar")], f"$z\\cdot\\overline{{z}}=a^2+b^2={a * a}+{b * b}$.", "M") if len({a * a + b * b, a * a - b * b, (a + b) ** 2}) == 3 else None


def s8_suma(r):
    a, b = nz(r)
    return S(f"Si $z={z(a, b)}$, ¿cuánto vale $z+\\overline{{z}}$?", f"${2 * a}$",
             [(f"${z(0, 2 * b)}$", "suma las partes imaginarias"), (f"${z(2 * a, 2 * b)}$", "no conjuga"), ("$0$", "cree que se anula todo")], "$z+\\overline z=2a$.", "M") if b else None


def s8_resta(r):
    a, b = nz(r)
    return S(f"Si $z={z(a, b)}$, ¿cuánto vale $z-\\overline{{z}}$?", f"${z(0, 2 * b)}$",
             [(f"${2 * a}$", "resta las partes reales"), ("$0$", "cree que se anula todo"), (f"${z(0, -2 * b)}$", "resta al revés")], "$z-\\overline z=2bi$.", "M")


def s8_conj_op(r):
    a, b = nz(r, -5, 5); c, d = nz(r, -5, 5)
    s = (a + c, b + d)
    if s[1] == 0:
        return None
    return S(f"Si $z={z(a, b)}$ y $w={z(c, d)}$, ¿cuál es $\\overline{{z+w}}$?", f"${z(s[0], -s[1])}$",
             [(f"${z(*s)}$", "no conjuga"), (f"${z(-s[0], s[1])}$", "cambia el signo de la parte real"), (f"${z(-s[0], -s[1])}$", "da el opuesto")], "Se suma y luego se cambia el signo de la parte imaginaria.", "M")


# ================================================================== 11 inverso
def inverso(a, b):
    n = a * a + b * b
    return F(a, n), F(-b, n)


def s11_inv(r):
    a, b = nz(r, -4, 4)
    n = a * a + b * b
    ia, ib = inverso(a, b)
    return S(f"¿Cuál es el inverso multiplicativo de $z={z(a, b)}$?", f"$\\dfrac{{{z(a, -b)}}}{{{n}}}$",
             [(f"$\\dfrac{{{z(a, b)}}}{{{n}}}$", "no conjuga el numerador"), (f"${z(a, -b)}$", "olvida dividir por el módulo al cuadrado"), (f"$\\dfrac{{1}}{{{a}}}+\\dfrac{{1}}{{{b}}}i$", "invierte cada parte por separado")],
             f"$\\dfrac{{1}}{{z}}=\\dfrac{{\\overline z}}{{z\\overline z}}=\\dfrac{{{z(a, -b)}}}{{{n}}}$.", "A") if ia and ib else None


def s11_inv_i(r):
    k = r.randint(2, 9)
    return S(f"¿Cuál es el inverso multiplicativo de ${k}i$?", f"$-\\dfrac{{1}}{{{k}}}i$",
             [(f"$\\dfrac{{1}}{{{k}}}i$", "olvida que $\\dfrac{1}{i}=-i$"), (f"$-{k}i$", "da el opuesto"), (f"$\\dfrac{{1}}{{{k}}}$", "pierde la $i$")], f"$\\dfrac{{1}}{{{k}i}}=\\dfrac{{-i}}{{{k}}}$.", "M")


def s11_comprueba(r):
    a, b = nz(r, -4, 4); n = a * a + b * b
    return S(f"¿Por cuál número hay que multiplicar a $z={z(a, b)}$ para obtener $1$?", f"$\\dfrac{{{z(a, -b)}}}{{{n}}}$",
             [(f"${z(-a, -b)}$", "da el opuesto"), (f"${z(a, -b)}$", "da solo el conjugado"), (f"$\\dfrac{{1}}{{{n}}}$", "olvida el conjugado")], "Es el inverso multiplicativo.", "A")


def s11_modulo(r):
    a, b = nz(r, -4, 4); n = a * a + b * b
    return S(f"Para calcular el inverso de $z={z(a, b)}$ se divide su conjugado por:", f"${n}$",
             [(f"${a + b}$", "suma las partes"), (f"${a * a - b * b}$", "resta los cuadrados"), (f"$\\sqrt{{{n}}}$", "usa el módulo sin elevar al cuadrado")], f"$z\\cdot\\overline z=({a})^2+({b})^2={n}$.", "M") if len({n, a + b, a * a - b * b}) == 3 and int(n ** .5) ** 2 != n else None


# ================================================================== 12 ecuaciones
def s12_suma(r):
    a, b = nz(r); c, d = nz(r)
    return S(f"Si $z+{par(c, d)}={z(a, b)}$, ¿cuánto vale $z$?", f"${z(a - c, b - d)}$",
             [(f"${z(a + c, b + d)}$", "suma en vez de restar"), (f"${z(a - c, b + d)}$", "resta solo la parte real"), (f"${z(c - a, d - b)}$", "resta al revés")], "Se despeja restando.", "M") if b != d and a != c and len({(a - c, b - d), (a + c, b + d), (a - c, b + d), (c - a, d - b)}) == 4 else None


def s12_por_k(r):
    k = r.randint(2, 5); a, b = nz(r, -5, 5)
    return S(f"Si ${k}z={z(k * a, k * b)}$, ¿cuánto vale $z$?", f"${z(a, b)}$",
             [(f"${z(k * k * a, k * k * b)}$", "multiplica en vez de dividir"), (f"${z(a, k * b)}$", "divide solo la parte real"), (f"${z(k * a - k, k * b - k)}$", "resta en vez de dividir")], f"Se divide cada parte por ${k}$.", "M")


def s12_por_i(r):
    a, b = nz(r, -7, 7)
    # i z = a + bi -> z = (a+bi)/i = b - a i
    return S(f"Si $i\\cdot z={z(a, b)}$, ¿cuánto vale $z$?", f"${z(b, -a)}$",
             [(f"${z(-b, a)}$", "multiplica por $i$ en vez de dividir"), (f"${z(b, a)}$", "olvida un signo"), (f"${z(a, -b)}$", "toma el conjugado")], f"$z=\\dfrac{{{z(a, b)}}}{{i}}={z(b, -a)}$.", "A") if len({(b, -a), (-b, a), (b, a), (a, -b)}) == 4 else None


# ================================================================== 13 cuadráticas
def e13_completa(r):
    p, qq = r.randint(-5, 5), r.randint(1, 5)
    b, c = -2 * p, p * p + qq * qq
    return E("Resuelve la ecuación cuadrática en los números complejos usando la fórmula general.",
             f"$x^2{'+' if b > 0 else '-'}{abs(b)}x+{c}=0$" if b else f"$x^2+{c}=0$",
             f"$\\Delta={b * b}-{4 * c}={b * b - 4 * c}$. $x=\\dfrac{{{-b}\\pm{2 * qq}i}}{{2}}$: \\ro{{$x={z(p, qq)}$ y $x={z(p, -qq)}$}}.", "A")


def e13_delta(r):
    a, b, c = 1, r.randint(-6, 6), r.randint(1, 20)
    d = b * b - 4 * a * c
    t = "dos soluciones reales distintas" if d > 0 else ("una solución real (doble)" if d == 0 else "dos soluciones complejas conjugadas")
    return E("Calcula el discriminante e indica qué tipo de soluciones tiene la ecuación, sin resolverla.",
             f"$x^2{'+' if b >= 0 else '-'}{abs(b)}x+{c}=0$", f"$\\Delta={b * b}-{4 * c}={d}$: \\ro{{{t}}}.", "M", "Argumentar")


def e13_forma(r):
    p, qq = r.choice([-4, -3, -2, -1, 1, 2, 3, 4]), r.randint(1, 5)
    return E("Escribe una ecuación cuadrática con coeficientes reales que tenga la solución dada (y su conjugada).",
             f"$x={z(p, qq)}$", f"La otra solución es ${z(p, -qq)}$. Suma ${2 * p}$, producto ${p * p + qq * qq}$: $x^2{'-' if 2 * p >= 0 else '+'}{abs(2 * p)}x+{p * p + qq * qq}=0$.", "A", "Argumentar")


def e13_coef(r):
    a, k = r.randint(2, 4), r.choice([1, 4, 9, 16])
    return E("Resuelve la ecuación en los números complejos.", f"${a}x^2+{a * k}=0$",
             f"$x^2=-{k}$, así \\ro{{$x=\\pm {int(k ** .5) if k > 1 else ''}i$}}.", "M")


def s13_sol(r):
    p, qq = r.randint(-4, 4), r.randint(1, 4)
    b, c = -2 * p, p * p + qq * qq
    eq = f"x^2{'+' if b > 0 else '-'}{abs(b)}x+{c}=0" if b else f"x^2+{c}=0"
    return S(f"¿Cuáles son las soluciones de ${eq}$?", f"${z(p, qq)}$ y ${z(p, -qq)}$",
             [(f"${z(-p, qq)}$ y ${z(-p, -qq)}$", "cambia el signo de $-b$"), (f"${z(p, 2 * qq)}$ y ${z(p, -2 * qq)}$", "olvida dividir por 2"), (f"${p + qq}$ y ${p - qq}$", "olvida la $i$")],
             f"$\\Delta={b * b - 4 * c}$; $x=\\dfrac{{{-b}\\pm{2 * qq}i}}{{2}}$.", "A") if p != 0 else None


def s13_delta(r):
    b, c = r.randint(-5, 5), r.randint(5, 20)
    d = b * b - 4 * c
    if d >= 0:
        return None
    return S(f"¿Qué tipo de soluciones tiene $x^2{'+' if b >= 0 else '-'}{abs(b)}x+{c}=0$?", "Dos soluciones complejas conjugadas",
             [("Dos soluciones reales distintas", "calcula mal el discriminante"), ("Una solución real doble", "cree que $\\Delta=0$"), ("No tiene soluciones", "olvida los números complejos")], f"$\\Delta={d}<0$.", "M")


def s13_conj(r):
    p, qq = r.randint(-5, 5), r.randint(1, 5)
    return S(f"Una ecuación cuadrática con coeficientes reales tiene la solución ${z(p, qq)}$. ¿Cuál es la otra?", f"${z(p, -qq)}$",
             [(f"${z(-p, qq)}$", "cambia el signo de la parte real"), (f"${z(-p, -qq)}$", "da el opuesto"), (f"${p}$", "elimina la parte imaginaria")], "Las soluciones complejas vienen en pares conjugados.", "M") if p else None


def s13_suma(r):
    p, qq = r.randint(-5, 5), r.randint(1, 5)
    if not p:
        return None
    return S(f"Si las soluciones de una ecuación son ${z(p, qq)}$ y ${z(p, -qq)}$, ¿cuánto vale su producto?", f"${p * p + qq * qq}$",
             [(f"${p * p - qq * qq}$", "resta los cuadrados"), (f"${2 * p}$", "da la suma"), (f"${z(p * p, qq * qq)}$", "deja la $i$")], f"$({z(p, qq)})({z(p, -qq)})={p}^2+{qq}^2$.", "A") if len({p * p + qq * qq, p * p - qq * qq, 2 * p}) == 3 else None


PLANTILLAS = {
    1: {"ej": [e1_suma_raices, e1_no_exacta, e1_ecuacion, e1_producto, e1_comprueba, e1_resta2], "sm": [s1_raiz, s1_producto, s1_ecuacion, s1_i2]},
    2: {"ej": [e2_potencia, e2_suma, e2_producto, e2_negativa, e2_coef, e2_resta, e2_exponente], "sm": [s2_pot, s2_suma4, s2_prod]},
    3: {"sm": [s3_partes, s3_igualdad, s3_real, s3_imag_puro]},
    4: {"sm": [s4_cuadrante, s4_punto]},
    6: {"sm": [s6_real, s6_por_i, s6_rota, s6_i2]},
    8: {"sm": [s8_conj, s8_producto, s8_suma, s8_resta, s8_conj_op]},
    11: {"sm": [s11_inv, s11_inv_i, s11_comprueba, s11_modulo]},
    12: {"sm": [s12_suma, s12_por_k, s12_por_i]},
    13: {"ej": [e13_completa, e13_delta, e13_forma, e13_coef], "sm": [s13_sol, s13_delta, s13_conj, s13_suma]},
}
