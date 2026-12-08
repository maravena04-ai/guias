"""Regla 30 · 8B-ALG-OPER (operatoria algebraica, 8° básico): ejercicios y alternativas con formas nuevas."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from polis import lin, mono, mul, par, suma, tex  # noqa: E402
from util import E, S  # noqa: E402

X = mono(1, 1)


def nz(r, a, b):
    v = 0
    while v == 0:
        v = r.randint(a, b)
    return v


# ================================================================== 01 · monomios
def e1_tres(r):
    a, b, c = nz(r, 2, 5), nz(r, 2, 4), nz(r, 2, 3)
    m1, m2, m3 = mono(a, r.randint(1, 3)), mono(b, r.randint(1, 2)), mono(c, 1)
    return E("Multiplica los tres monomios.", f"${tex(m1)}\\cdot {tex(m2)}\\cdot {tex(m3)}$", f"$\\ro{{{tex(mul(m1, m2, m3))}}}$", "M")


def e1_dos_letras(r):
    m1 = mono(nz(r, 2, 6), r.randint(1, 3), r.randint(1, 3))
    m2 = mono(nz(r, -6, -2), r.randint(1, 2), r.randint(1, 2))
    return E("Multiplica los monomios; suma los exponentes de cada letra por separado.", f"${tex(m1)}\\cdot{par(m2)}$",
             f"$\\ro{{{tex(mul(m1, m2))}}}$", "M")


def e1_cuadrado(r):
    a, e = r.randint(2, 7), r.randint(1, 4)
    m1 = mono(a, e)
    return E("Calcula el cuadrado del monomio multiplicándolo por sí mismo.", f"$({tex(m1)})^2$", f"${tex(m1)}\\cdot {tex(m1)}=\\ro{{{tex(mul(m1, m1))}}}$", "B")


def e1_falta_coef(r):
    a, b, e1, e2 = r.randint(2, 6), r.randint(2, 6), r.randint(1, 4), r.randint(1, 4)
    return E("Encuentra el monomio que falta y explica cómo lo obtuviste.", f"$\\square\\cdot {tex(mono(a, e1))}={tex(mono(a * b, e1 + e2))}$",
             f"$\\square=\\ro{{{tex(mono(b, e2))}}}$: ${a * b}:{a}={b}$ y ${e1 + e2}-{e1}={e2}$.", "A", "Argumentar", "numero_que_falta")


def e1_area(r):
    a, b = r.randint(2, 6), r.randint(2, 6)
    return E("Escribe el área del rectángulo como un monomio.", f"Un rectángulo mide ${a}x^2$ de largo y ${b}x$ de ancho.",
             f"$A={a}x^2\\cdot{b}x=\\ro{{{a * b}x^3}}$", "B", "Representar", "representacion")


def s1_tres(r):
    a, b, c = r.randint(2, 4), r.randint(2, 4), r.randint(2, 3)
    return S(f"¿Cuál es el resultado de ${a}x\\cdot{b}x^2\\cdot{c}x^3$?", f"${a * b * c}x^6$",
             [(f"${a + b + c}x^6$", "suma los coeficientes"), (f"${a * b * c}x^5$", "suma mal los exponentes"), (f"${a * b * c}x^7$", "cuenta un exponente de más")],
             f"${a}\\cdot{b}\\cdot{c}={a * b * c}$ y $1+2+3=6$.", "M")


def s1_cuadrado(r):
    a, e = r.randint(2, 7), r.randint(2, 4)
    return S(f"¿Cuál es el resultado de $({a}x^{e})^2$?", f"${a * a}x^{{{2 * e}}}$",
             [(f"${2 * a}x^{{{2 * e}}}$", "duplica el coeficiente en vez de elevarlo"), (f"${a * a}x^{{{e + 2}}}$", "suma $2$ al exponente"),
              (f"${a}x^{{{2 * e}}}$", "no eleva el coeficiente")], f"$({a}x^{e})^2={a}x^{e}\\cdot{a}x^{e}={a * a}x^{{{2 * e}}}$.", "M")


def s1_area(r):
    a, b = r.randint(2, 6), r.randint(2, 6)
    return S(f"Un rectángulo mide ${a}x^2$ de largo y ${b}x$ de ancho. ¿Cuál es su área?", f"${a * b}x^3$",
             [(f"${a + b}x^3$", "suma los coeficientes"), (f"${a * b}x^2$", "no suma los exponentes"), (f"${2 * a}x^2+{2 * b}x$", "calcula el perímetro")],
             f"$A={a}x^2\\cdot{b}x={a * b}x^3$.", "B", "Representar")


# ================================================================== 02 · monomio por polinomio
def e2_resta(r):
    a, b, c, d = nz(r, 2, 5), r.randint(1, 6), r.randint(1, 6), r.randint(1, 6)
    p = suma(mul(mono(a, 1), lin(b, c)), esc(-1, mul(mono(d), lin(1, 2))))
    return E("Aplica la propiedad distributiva en cada producto y reduce los términos semejantes.", f"${a}x({b}x+{c})-{d}(x+2)$",
             f"$\\ro{{{tex(p)}}}$", "A")


def esc(k, p):
    return {e: k * c for e, c in p.items() if k * c}


def e2_trinomio(r):
    a = nz(r, 2, 4)
    q = suma(mono(r.randint(1, 5), 2), mono(nz(r, -5, 5), 1), mono(nz(r, -9, 9)))
    return E("Multiplica el monomio por cada término del trinomio.", f"${tex(mono(a, 2))}{par(q)}$", f"$\\ro{{{tex(mul(mono(a, 2), q))}}}$", "M")


def e2_negativo(r):
    b, c = r.randint(2, 9), r.randint(2, 9)
    return E("Elimina el paréntesis precedido de un signo menos y escribe el resultado.", f"$-(x^2-{b}x+{c})$", f"$\\ro{{-x^2+{b}x-{c}}}$", "B")


def e2_dos_letras(r):
    a, b, c = r.randint(2, 6), r.randint(2, 6), r.randint(2, 6)
    return E("Aplica la propiedad distributiva.", f"${a}xy({b}x-{c}y)$", f"$\\ro{{{a * b}x^2y-{a * c}xy^2}}$", "M")


def e2_comprueba(r):
    a, b, c = r.randint(2, 5), r.randint(2, 6), r.randint(2, 6)
    v = r.randint(1, 3)
    return E("Comprueba la igualdad reemplazando $x$ por el valor indicado en ambos lados.", f"${a}x({b}x+{c})={a * b}x^2+{a * c}x$, con $x={v}$",
             f"Izquierda: ${a}\\cdot{v}\\cdot{b * v + c}={a * v * (b * v + c)}$. Derecha: ${a * b * v * v}+{a * c * v}={a * b * v * v + a * c * v}$. \\ro{{Se cumple}}.",
             "M", "Argumentar")


def s2_menos(r):
    b, c = r.randint(2, 9), r.randint(2, 9)
    return S(f"¿Qué expresión es igual a $-(x^2-{b}x+{c})$?", f"$-x^2+{b}x-{c}$",
             [(f"$-x^2-{b}x+{c}$", "cambia solo el primer signo"), (f"$x^2+{b}x-{c}$", "no cambia el signo del primer término"),
              (f"$-x^2+{b}x+{c}$", "olvida cambiar el último signo")], "El signo menos cambia el signo de cada término.", "B")


def s2_dos_letras(r):
    a, b, c = r.randint(2, 6), r.randint(2, 6), r.randint(2, 6)
    return S(f"¿Cuál es el resultado de ${a}xy({b}x-{c}y)$?", f"${a * b}x^2y-{a * c}xy^2$",
             [(f"${a * b}x^2y-{c}y$", "multiplica solo el primer término"), (f"${a * b}xy-{a * c}xy$", "no suma los exponentes"),
              (f"${a * b}x^2y+{a * c}xy^2$", "se equivoca en el signo")], f"${a}xy\\cdot{b}x={a * b}x^2y$ y ${a}xy\\cdot(-{c}y)=-{a * c}xy^2$.", "M")


def s2_reduce(r):
    a, b = r.randint(2, 5), r.randint(2, 5)
    return S(f"¿Cuál es el resultado de ${a}(x+1)+{b}(x-1)$?", f"${a + b}x+{a - b}$" if a != b else f"${a + b}x$",
             [(f"${a + b}x+{a + b}$", "no cambia el signo del segundo producto"), (f"${a * b}x+{a - b}$" if a != b else f"${a * b}x$", "multiplica los coeficientes"),
              (f"${a + b}x+2$", "suma los números sin multiplicar")], f"${a}x+{a}+{b}x-{b}$.", "A")


# ================================================================== 03 · binomios
def e3_diferencia(r):
    a = r.randint(2, 9)
    return E("Multiplica los binomios y observa qué ocurre con los términos en $x$.", f"$(x+{a})(x-{a})$",
             f"$x^2-{a}x+{a}x-{a * a}=\\ro{{x^2-{a * a}}}$", "M")


def e3_cuadrado(r):
    a = r.randint(2, 9)
    return E("Calcula el cuadrado del binomio multiplicándolo por sí mismo.", f"$(x-{a})^2$", f"$\\ro{{x^2-{2 * a}x+{a * a}}}$", "M")


def e3_coef(r):
    a, b, c, d = r.randint(2, 4), nz(r, -5, 5), r.randint(2, 4), nz(r, -5, 5)
    return E("Multiplica los binomios y reduce.", f"$({a}x{b:+d})({c}x{d:+d})$", f"$\\ro{{{tex(mul(lin(a, b), lin(c, d)))}}}$", "A")


def e3_dos_letras(r):
    a, b = r.randint(1, 5), r.randint(1, 5)
    return E("Multiplica los binomios.", f"$(x+{a}y)(x+{b}y)$", f"$\\ro{{x^2+{a + b}xy+{a * b}y^2}}$", "M")


def e3_area_valor(r):
    a, b, v = r.randint(1, 6), r.randint(1, 6), r.randint(1, 5)
    return E("Desarrolla el producto y calcula su valor para el valor de $x$ indicado.", f"$(x+{a})(x+{b})$, con $x={v}$",
             f"$x^2+{a + b}x+{a * b}$; con $x={v}$: $\\ro{{{(v + a) * (v + b)}}}$.", "B")


def s3_diferencia(r):
    a = r.randint(2, 9)
    return S(f"¿A qué expresión es igual el producto $(x+{a})(x-{a})$?", f"$x^2-{a * a}$",
             [(f"$x^2+{a * a}$", "se equivoca en el signo del producto"), (f"$x^2-{2 * a}x-{a * a}$", "no cancela los términos en $x$"),
              (f"$x^2-{2 * a}$", "multiplica mal los números")], f"$x^2-{a}x+{a}x-{a * a}=x^2-{a * a}$.", "M")


def s3_cuadrado(r):
    a = r.randint(2, 9)
    return S(f"¿Cuál es el resultado de $(x+{a})^2$?", f"$x^2+{2 * a}x+{a * a}$",
             [(f"$x^2+{a * a}$", "olvida el doble producto"), (f"$x^2+{a}x+{a * a}$", "cuenta un solo producto cruzado"),
              (f"$2x+{2 * a}$", "multiplica por $2$ en vez de elevar")], f"$(x+{a})(x+{a})=x^2+{a}x+{a}x+{a * a}$.", "M")


def s3_coef(r):
    a, b = r.randint(2, 4), r.randint(1, 5)
    p = mul(lin(a, b), lin(1, -b))
    return S(f"¿Cuál es el resultado de $({a}x+{b})(x-{b})$?", f"${tex(p)}$",
             [(f"${a}x^2-{b * b}$", "olvida los productos cruzados"), (f"${tex(mul(lin(a, b), lin(1, b)))}$", "cambia el signo del segundo binomio"),
              (f"${a}x^2{a * b - b:+d}x+{b * b}$".replace("+-", "-"), "se equivoca en el signo del producto de los números")],
             f"${a}x^2-{a * b}x+{b}x-{b * b}$.", "A")


# ================================================================== 04 · modelo de área
def e4_cuadrado(r):
    a = r.randint(2, 8)
    return E("Dibuja el cuadrado dividido en cuatro partes, escribe el área de cada una y el área total.", f"Un terreno cuadrado mide $x+{a}$ m de lado.",
             f"Partes $x^2$, ${a}x$, ${a}x$ y ${a * a}$. Total $\\ro{{x^2+{2 * a}x+{a * a}}}$.", "B", "Representar", "representacion")


def e4_coef(r):
    a, b = r.randint(2, 4), r.randint(1, 6)
    return E("Escribe el área del rectángulo como producto y como polinomio, separando las partes del modelo.",
             f"Un rectángulo de lados ${a}x$ y $x+{b}$.", f"Partes ${a}x^2$ y ${a * b}x$. Total $\\ro{{{a}x^2+{a * b}x}}$.", "B", "Representar", "representacion")


def e4_lados(r):
    a, b = r.randint(1, 7), r.randint(1, 7)
    if a == b:
        return None
    return E("Encuentra los lados del rectángulo formado por las cuatro partes indicadas.",
             f"Partes de áreas $x^2$, ${a}x$, ${b}x$ y ${a * b}$.", f"Lados $\\ro{{x+{a}}}$ y $\\ro{{x+{b}}}$.", "M", "Representar")


def e4_resta(r):
    a, b = r.randint(2, 6), r.randint(1, 4)
    return E("Escribe el área de la parte sombreada: un rectángulo grande al que se le quita uno pequeño.",
             f"Rectángulo grande de lados $x+{a}$ y $x$; rectángulo pequeño (quitado) de lados ${b}$ y $x$.",
             f"$x(x+{a})-{b}x=\\ro{{x^2+{a - b}x}}$" if a != b else f"$\\ro{{x^2}}$", "A", "Representar")


def e4_valor(r):
    a, b, v = r.randint(1, 6), r.randint(1, 6), r.randint(2, 6)
    return E("Calcula el área del rectángulo de dos maneras (producto de los lados y polinomio) para el valor de $x$ indicado.",
             f"Lados $x+{a}$ y $x+{b}$, con $x={v}$", f"$({v}+{a})({v}+{b})={(v + a) * (v + b)}$ y ${v * v}+{(a + b) * v}+{a * b}={(v + a) * (v + b)}$: \\ro{{{(v + a) * (v + b)}}}.",
             "M", "Argumentar")


def e4_franja(r):
    a = r.randint(1, 5)
    return E("Escribe el área total como polinomio.", f"A un cuadrado de lado $x$ se le agrega una franja de ancho ${a}$ en dos lados contiguos, formando un cuadrado mayor.",
             f"Lado $x+{a}$: $\\ro{{x^2+{2 * a}x+{a * a}}}$.", "A", "Modelar", "problema_no_rutinario")


def s4_lados(r):
    a, b = r.randint(1, 7), r.randint(1, 7)
    if a == b:
        return None
    return S(f"Un rectángulo está formado por las partes $x^2$, ${a}x$, ${b}x$ y ${a * b}$. ¿Cuál es su área como producto?", f"$(x+{a})(x+{b})$",
             [(f"$(x+{a + b})(x+{a * b})$", "usa la suma y el producto como lados"), (f"$(x+{a * b})(x+1)$", "usa el término libre como un lado"),
              (f"$x(x+{a + b})$", "olvida el rectángulo pequeño")], f"$(x+{a})(x+{b})=x^2+{a + b}x+{a * b}$.", "M", "Representar")


def s4_cuadrado(r):
    a = r.randint(2, 8)
    return S(f"¿Cuántos rectángulos de área ${a}x$ aparecen al dividir un cuadrado de lado $x+{a}$?", "$2$",
             [("$1$", "olvida que el lado se divide en ambas direcciones"), ("$4$", "cuenta todas las partes"), (f"${a}$", "confunde el número con la cantidad de partes")],
             f"Partes $x^2$, ${a}x$, ${a}x$ y ${a * a}$.", "M", "Representar")


def s4_valor(r):
    a, b, v = r.randint(1, 6), r.randint(1, 6), r.randint(2, 6)
    return S(f"¿Cuál es el área de un rectángulo de lados $x+{a}$ y $x+{b}$ cuando $x={v}$?", f"${(v + a) * (v + b)}$",
             [(f"${v * v + a * b}$", "olvida los rectángulos interiores"), (f"${2 * v + a + b}$", "suma los lados"), (f"${v * v + (a + b) * v}$", "olvida la parte de los números")],
             f"$({v}+{a})({v}+{b})={(v + a) * (v + b)}$.", "B")


# ================================================================== 05 · volumen
def e5_cubo_lado(r):
    a = r.randint(1, 4)
    return E("Escribe el volumen del cubo como polinomio.", f"Un cubo de arista $x+{a}$.",
             f"$(x+{a})^3=(x^2+{2 * a}x+{a * a})(x+{a})=\\ro{{{tex(mul(lin(1, a), lin(1, a), lin(1, a)))}}}$", "A")


def e5_base(r):
    a, h = r.randint(1, 5), r.randint(2, 6)
    return E("Calcula el volumen como el área de la base por la altura.", f"Base rectangular de lados $x$ y $x+{a}$; altura ${h}$.",
             f"$V=x(x+{a})\\cdot{h}=\\ro{{{h}x^2+{h * a}x}}$", "M", "Modelar")


def e5_valor(r):
    a, b, v = r.randint(1, 4), r.randint(1, 4), r.randint(2, 5)
    return E("Calcula el volumen para el valor de $x$ indicado.", f"Caja de aristas $x$, $x+{a}$ y ${b}$, con $x={v}$ cm.",
             f"$V={v}\\cdot{v + a}\\cdot{b}=\\ro{{{v * (v + a) * b}}}$ cm$^3$.", "B")


def e5_compara(r):
    a = r.randint(2, 4)
    return E("Compara los volúmenes y explica cuál es mayor para todo $x$ positivo.", f"Caja A: aristas $x$, $x$ y ${a}$. Caja B: aristas $x$, $x$ y ${a + 1}$.",
             f"$V_A={a}x^2$ y $V_B={a + 1}x^2$: \\ro{{B es mayor}} en $x^2$.", "A", "Argumentar")


def e5_cubo(r):
    a = r.randint(2, 5)
    return E("Escribe el volumen y el área de una cara del cubo.", f"Cubo de arista ${a}x$.", f"Volumen $\\ro{{{a ** 3}x^3}}$; cara $\\ro{{{a * a}x^2}}$.", "B")


def s5_base(r):
    a, h = r.randint(1, 5), r.randint(2, 6)
    return S(f"Una caja tiene base de lados $x$ y $x+{a}$ y altura ${h}$. ¿Cuál es su volumen?", f"${h}x^2+{h * a}x$",
             [(f"$x^2+{a}x+{h}$", "suma la altura en vez de multiplicar"), (f"${h}x^2+{a}x$", "multiplica la altura solo por un término"),
              (f"$2x+{a + h}$", "suma las aristas")], f"$x(x+{a})\\cdot{h}$.", "M", "Modelar")


def s5_valor(r):
    a, b, v = r.randint(1, 4), r.randint(2, 4), r.randint(2, 5)
    return S(f"¿Cuál es el volumen de una caja de aristas $x$, $x+{a}$ y ${b}$ cuando $x={v}$?", f"${v * (v + a) * b}$",
             [(f"${v + v + a + b}$", "suma las aristas"), (f"${v * (v + a)}$", "olvida la tercera arista"), (f"${v * v * b + a}$", "suma el número en vez de multiplicar")],
             f"${v}\\cdot{v + a}\\cdot{b}$.", "B")


def s5_cubo(r):
    a = r.randint(1, 3)
    return S(f"¿Cuál es el volumen de un cubo de arista $x+{a}$?", f"${tex(mul(lin(1, a), lin(1, a), lin(1, a)))}$",
             [(f"$x^3+{a ** 3}$", "eleva cada término por separado"), (f"$x^3+{3 * a}x+{a ** 3}$", "olvida el término en $x^2$"),
              (f"$3x+{3 * a}$", "multiplica por $3$ en vez de elevar")], "Se multiplica $(x+a)$ tres veces.", "A")


# ================================================================== 06 · factor común
def e6_tres(r):
    g = r.randint(2, 5)
    a, b, c = r.randint(1, 5), r.randint(1, 5), r.randint(1, 5)
    q = suma(mono(a, 2), mono(b, 1), mono(c))
    if g in (a, b, c) and False:
        return None
    from math import gcd
    if gcd(gcd(a, b), c) != 1:
        return None
    return E("Factoriza extrayendo el mayor factor común.", f"${tex(mul(mono(g), q))}$", f"$\\ro{{{g}({tex(q)})}}$", "B")


def e6_x2(r):
    from math import gcd
    g = r.randint(2, 6)
    a, b = r.randint(1, 6), r.randint(1, 6)
    if gcd(a, b) != 1:
        return None
    q = suma(mono(a, 1), mono(b))
    return E("Factoriza extrayendo el mayor factor común, incluida la potencia de $x$.", f"${tex(mul(mono(g, 2), q))}$",
             f"$\\ro{{{g}x^2({tex(q)})}}$", "M")


def e6_dos_letras(r):
    from math import gcd
    g = r.randint(2, 5)
    a, b = r.randint(1, 5), r.randint(1, 5)
    if gcd(a, b) != 1:
        return None
    return E("Factoriza extrayendo el mayor factor común.", f"${g * a}x^2y+{g * b}xy^2$", f"$\\ro{{{g}xy({a}x+{b}y)}}$", "M")


def e6_negativo(r):
    from math import gcd
    g, a, b = r.randint(2, 6), r.randint(1, 6), r.randint(1, 6)
    if gcd(a, b) != 1:
        return None
    return E("Factoriza extrayendo el mayor factor común con signo negativo.", f"$-{g * a}x-{g * b}$", f"$\\ro{{-{g}({a}x+{b})}}$" if a != 1 else f"$\\ro{{-{g}(x+{b})}}$", "A")


def e6_binomio(r):
    a, b = r.randint(2, 6), r.randint(1, 6)
    return E("Factoriza extrayendo el binomio que se repite.", f"${a}(x+{b})+x(x+{b})$", f"$\\ro{{(x+{b})(x+{a})}}$", "A", "Argumentar")


def e6_comprueba(r):
    g, a, b = r.randint(2, 6), r.randint(2, 6), r.randint(1, 6)
    return E("Comprueba la factorización multiplicando y decide si está completa.", f"${g * a}x^2+{g * b}x={g}(" + f"{a}x^2+{b}x)$",
             f"Al multiplicar resulta la expresión, pero \\ro{{no está completa}}: falta extraer $x$, ${g}x({a}x+{b})$.", "M", "Argumentar", "detecta_el_error")


def e6_area(r):
    from math import gcd
    g, a = r.randint(2, 6), r.randint(1, 6)
    if gcd(g, a) == g:
        return None
    return E("El área de un rectángulo es la expresión dada y uno de sus lados es ${g}x$. Encuentra el otro lado factorizando.".replace("${g}", f"${g}"),
             f"Área ${g}x^2+{g * a}x$", f"${g}x(x+{a})$: el otro lado es $\\ro{{x+{a}}}$.", "M", "Modelar", "problema_rutinario")


def s6_tres(r):
    from math import gcd
    g = r.randint(2, 5)
    a, b, c = r.randint(1, 5), r.randint(1, 5), r.randint(1, 5)
    if gcd(gcd(a, b), c) != 1:
        return None
    q = suma(mono(a, 2), mono(b, 1), mono(c))
    return S(f"¿Cuál es la factorización de ${tex(mul(mono(g), q))}$?", f"${g}({tex(q)})$",
             [(f"${g}x({tex(suma(mono(a, 1), mono(b)))})+{g * c}$", "extrae $x$ de un término que no la tiene"), (f"${g}({tex(suma(mono(a, 2), mono(b, 1), mono(c * g)))})$", "no divide el último término"),
              (f"$x({tex(mul(mono(g), suma(mono(a, 1), mono(b))))})+{g * c}$", "factoriza solo una parte")], f"Se divide cada término por ${g}$.", "M")


def s6_dos_letras(r):
    from math import gcd
    g, a, b = r.randint(2, 5), r.randint(1, 5), r.randint(1, 5)
    if gcd(a, b) != 1:
        return None
    return S(f"¿Cuál es la factorización completa de ${g * a}x^2y+{g * b}xy^2$?", f"${g}xy({a}x+{b}y)$".replace("(1x", "(x").replace("+1y", "+y"),
             [(f"${g}x({a}xy+{b}y^2)$".replace("(1x", "(x").replace("+1y", "+y"), "no extrae la $y$ común"), (f"$xy({g * a}x+{g * b}y)$", f"no extrae el factor ${g}$"),
              (f"${g}xy({a}x+{b}y^2)$".replace("(1x", "(x").replace("+1y", "+y"), "no divide bien el segundo término")], f"Factor común ${g}xy$.", "M")


def s6_binomio(r):
    a, b = r.randint(2, 6), r.randint(1, 6)
    if a == b:
        return None
    return S(f"¿Cuál es la factorización de ${a}(x+{b})+x(x+{b})$?", f"$(x+{b})(x+{a})$",
             [(f"$(x+{b})({a}x)$", "multiplica en vez de sumar los factores"), (f"${a}x(x+{b})$", "junta los factores que no son comunes"),
              (f"$(x+{b})^2$", "cree que los dos factores son iguales")], f"El factor común es $(x+{b})$.", "A")


def s6_area(r):
    g, a = r.randint(2, 6), r.randint(1, 6)
    if a % g == 0:
        return None
    return S(f"Un rectángulo tiene área ${g}x^2+{g * a}x$ y uno de sus lados mide ${g}x$. ¿Cuánto mide el otro?", f"$x+{a}$",
             [(f"$x+{g * a}$", "no divide el segundo término"), (f"${g}x+{a}$", "no divide el primer término"), (f"$x^2+{a}x$", "divide solo por el número")],
             f"${g}x^2+{g * a}x={g}x(x+{a})$.", "M", "Modelar")


# ================================================================== 07 · trinomios
def e7_negativo(r):
    a, b = r.sample(range(1, 9), 2)
    p = mul(lin(1, -a), lin(1, -b))
    return E("Factoriza el trinomio buscando dos números negativos de producto y suma adecuados.", f"${tex(p)}$", f"$\\ro{{(x-{a})(x-{b})}}$", "M")


def e7_mixto(r):
    a, b = r.randint(1, 9), r.randint(1, 9)
    if a == b:
        return None
    p = mul(lin(1, a), lin(1, -b))
    if len(p) < 3:
        return None
    return E("Factoriza el trinomio; el término libre es negativo, así que los números tienen signos distintos.", f"${tex(p)}$",
             f"$\\ro{{(x+{a})(x-{b})}}$", "A")


def e7_pares(r):
    p = r.choice([12, 18, 20, 24, 30, 36])
    pares = [(u, p // u) for u in range(1, p + 1) if p % u == 0 and u <= p // u]
    u, v = r.choice(pares)
    return E("Escribe todos los pares de números naturales cuyo producto es el término libre y elige el que factoriza el trinomio.",
             f"Trinomio $x^2+{u + v}x+{p}$; término libre ${p}$.", "Pares: " + ", ".join(f"${a}\\cdot{b}$" for a, b in pares) + f". Suma ${u + v}$: $\\ro{{(x+{u})(x+{v})}}$.", "M", "Argumentar")


def e7_falta(r):
    a, b = r.sample(range(1, 9), 2)
    return E("Encuentra el número que falta para que la factorización sea correcta.", f"$x^2+{a + b}x+{a * b}=(x+{a})(x+\\square)$",
             f"$\\square=\\ro{{{b}}}$, porque ${a}\\cdot{b}={a * b}$ y ${a}+{b}={a + b}$.", "B", "Resolver problemas", "numero_que_falta")


def e7_comprueba(r):
    a, b = r.sample(range(1, 9), 2)
    c = b + 1
    return E("Revisa la factorización del estudiante multiplicando y corrígela si es necesario.", f"Gabriela escribió $x^2+{a + b}x+{a * b}=(x+{a})(x+{c})$.",
             f"$(x+{a})(x+{c})=x^2+{a + c}x+{a * c}$: no coincide. Lo correcto es $\\ro{{(x+{a})(x+{b})}}$.", "A", "Argumentar", "detecta_el_error")


def e7_lados(r):
    a, b = r.sample(range(1, 9), 2)
    return E("El trinomio es el área de un rectángulo. Encuentra sus lados y su perímetro.", f"Área $x^2+{a + b}x+{a * b}$",
             f"Lados $x+{a}$ y $x+{b}$; perímetro $\\ro{{4x+{2 * (a + b)}}}$.", "A", "Modelar", "problema_no_rutinario")


def e7_cuadrado(r):
    a = r.randint(2, 9)
    return E("Escribe el trinomio como el cuadrado de un binomio completando el recuadro.", f"$x^2+{2 * a}x+{a * a}=(\\square)^2$", f"$\\square=\\ro{{x+{a}}}$", "M")


def e7_valor(r):
    a, b = r.sample(range(1, 7), 2)
    v = r.randint(1, 5)
    return E("Factoriza y usa la factorización para calcular el valor de la expresión para el valor indicado.", f"$x^2+{a + b}x+{a * b}$, con $x={v}$",
             f"$(x+{a})(x+{b})$; $({v}+{a})({v}+{b})=\\ro{{{(v + a) * (v + b)}}}$.", "B")


def s7_negativo(r):
    a, b = r.sample(range(1, 9), 2)
    p = mul(lin(1, -a), lin(1, -b))
    return S(f"¿Cuál es la factorización de ${tex(p)}$?", f"$(x-{a})(x-{b})$",
             [(f"$(x+{a})(x+{b})$", "olvida que el término en $x$ es negativo"), (f"$(x+{a})(x-{b})$", "da un producto negativo"),
              (f"$(x-{a + b})(x-{a * b})$", "usa la suma y el producto como números")], f"$(-{a})(-{b})={a * b}$ y $-{a}-{b}=-{a + b}$.", "M")


def s7_cuadrado(r):
    a = r.randint(2, 9)
    return S(f"¿Qué binomio elevado al cuadrado es igual a $x^2+{2 * a}x+{a * a}$?", f"$x+{a}$",
             [(f"$x+{2 * a}$", "usa el coeficiente de $x$"), (f"$x-{a}$", "se equivoca en el signo"), (f"$x+{a * a}$", "usa el término libre")],
             f"${a}\\cdot{a}={a * a}$ y ${a}+{a}={2 * a}$.", "M")


def s7_falta(r):
    a, b = r.sample(range(1, 9), 2)
    return S(f"Si $x^2+{a + b}x+{a * b}=(x+{a})(x+k)$, ¿cuánto vale $k$?", f"${b}$",
             [(f"${a * b}$", "usa el término libre"), (f"${a + b}$", "usa el coeficiente de $x$"), (f"${a * b - a}$", "resta en vez de dividir")],
             f"${a}\\cdot k={a * b}$, $k={b}$.", "B")


def s7_mixto(r):
    a, b = r.randint(2, 9), r.randint(1, 9)
    if a <= b:
        return None
    p = mul(lin(1, a), lin(1, -b))
    return S(f"¿Cuál es la factorización de ${tex(p)}$?", f"$(x+{a})(x-{b})$",
             [(f"$(x-{a})(x+{b})$", "intercambia los signos"), (f"$(x+{a})(x+{b})$", "olvida el signo del término libre"), (f"$(x-{a})(x-{b})$", "usa dos negativos")],
             f"${a}\\cdot(-{b})=-{a * b}$ y ${a}-{b}={a - b}$.", "A")


# ================================================================== 08 · problemas
def e8_marco(r):
    a = r.randint(1, 4)
    return E("Escribe el área del marco (la parte entre los dos rectángulos) como polinomio.",
             f"Una foto cuadrada de lado $x$ tiene un marco de ancho ${a}$ alrededor.", f"$(x+{2 * a})^2-x^2=\\ro{{{4 * a}x+{4 * a * a}}}$", "A", "Modelar", "problema_no_rutinario")


def e8_jardin(r):
    a, b = r.randint(2, 6), r.randint(1, 4)
    return E("Escribe el área del jardín como polinomio y calcúlala para $x=5$ m.", f"Un jardín rectangular mide $x+{a}$ m de largo y $x-{b}$ m de ancho.",
             f"$x^2+{a - b}x-{a * b}$; con $x=5$: $\\ro{{{(5 + a) * (5 - b)}}}$ m$^2$.".replace("+-", "-").replace("+0x", ""), "M", "Modelar", "problema_rutinario")


def e8_perimetro(r):
    a, b = r.randint(1, 6), r.randint(1, 6)
    return E("Escribe el perímetro y el área del rectángulo como polinomios.", f"Un rectángulo de lados $x+{a}$ y $2x+{b}$.",
             f"Perímetro $\\ro{{6x+{2 * (a + b)}}}$; área $\\ro{{{tex(mul(lin(1, a), lin(2, b)))}}}$.", "M", "Modelar", "problema_rutinario")


def e8_caja(r):
    a = r.randint(1, 3)
    return E("Escribe el volumen de la caja como polinomio.", f"Se recortan cuadrados de lado ${a}$ en las esquinas de una lámina cuadrada de lado $x$ y se doblan los bordes.",
             f"Base de lado $x-{2 * a}$ y altura ${a}$: $V={a}(x-{2 * a})^2=\\ro{{{tex(mul(mono(a), lin(1, -2 * a), lin(1, -2 * a)))}}}$.", "A", "Modelar", "desafio")


def e8_aumento(r):
    a = r.randint(1, 5)
    return E("Escribe cuánto aumenta el área del rectángulo si su largo aumenta en las unidades indicadas.", f"Rectángulo de lados $x$ y $x+2$; el largo aumenta en ${a}$.",
             f"$x(x+{2 + a})-x(x+2)=\\ro{{{a}x}}$" if a > 1 else "$x(x+3)-x(x+2)=\\ro{x}$", "M", "Argumentar", "problema_rutinario")


def s8_marco(r):
    a = r.randint(1, 4)
    return S(f"Una foto cuadrada de lado $x$ tiene un marco de ancho ${a}$ alrededor. ¿Cuál es el área del marco?", f"${4 * a}x+{4 * a * a}$",
             [(f"${2 * a}x+{a * a}$", "agrega el marco en un solo lado"), (f"$x^2+{4 * a}x+{4 * a * a}$", "da el área total, no la del marco"),
              (f"${4 * a}x$", "olvida las esquinas")], f"$(x+{2 * a})^2-x^2$.", "A", "Modelar")


def s8_perim(r):
    a, b = r.randint(1, 6), r.randint(1, 6)
    return S(f"¿Cuál es el perímetro de un rectángulo de lados $x+{a}$ y $2x+{b}$?", f"$6x+{2 * (a + b)}$",
             [(f"$3x+{a + b}$", "suma los lados una sola vez"), (f"${tex(mul(lin(1, a), lin(2, b)))}$", "calcula el área"), (f"$6x+{a + b}$", "duplica solo los términos en $x$")],
             f"$2(x+{a})+2(2x+{b})$.", "M", "Modelar")


def s8_jardin(r):
    a, b = r.randint(2, 6), r.randint(1, 4)
    return S(f"Un terreno mide $x+{a}$ m por $x-{b}$ m. ¿Cuál es su área cuando $x=8$?", f"${(8 + a) * (8 - b)}$ m$^2$",
             [(f"${64 - a * b}$ m$^2$", "olvida los productos cruzados"), (f"${2 * (16 + a - b)}$ m$^2$", "calcula el perímetro"), (f"${(8 + a) * (8 + b)}$ m$^2$", "cambia el signo de un lado")],
             f"$({8 + a})({8 - b})={(8 + a) * (8 - b)}$.", "M", "Modelar")


def e5_dos_x(r):
    a = r.randint(1, 5)
    return E("Escribe el volumen de la caja como polinomio.", f"Caja de aristas $2x$, $x$ y $x+{a}$.", f"$2x^2(x+{a})=\\ro{{2x^3+{2 * a}x^2}}$", "M")


def s3_resta(r):
    a, b = r.randint(1, 6), r.randint(1, 6)
    return S(f"¿Cuál es el resultado de $(x+{a})(x+{b})-x^2$?", f"${a + b}x+{a * b}$",
             [(f"${a * b}$", "olvida los productos cruzados"), (f"$2x^2+{a + b}x+{a * b}$", "suma $x^2$ en vez de restarlo"), (f"${a + b}x$", "olvida el producto de los números")],
             f"$x^2+{a + b}x+{a * b}-x^2$.", "A")


def e7_ordena(r):
    a, b = r.sample(range(1, 9), 2)
    return E("Ordena el trinomio de mayor a menor grado y factorízalo.", f"${a * b}+x^2+{a + b}x$", f"$x^2+{a + b}x+{a * b}=\\ro{{(x+{a})(x+{b})}}$", "M")


def e7_dos_letras(r):
    a, b = r.sample(range(1, 7), 2)
    return E("Factoriza el trinomio con dos letras.", f"$x^2+{a + b}xy+{a * b}y^2$", f"$\\ro{{(x+{a}y)(x+{b}y)}}$", "A")


def s7_ordena(r):
    a, b = r.sample(range(1, 9), 2)
    return S(f"¿Cuál es la factorización de ${a * b}+{a + b}x+x^2$?", f"$(x+{a})(x+{b})$",
             [(f"$({a * b}+x)(x+1)$", "usa el primer número como uno de los factores"), (f"$(x+{a + b})(x+{a * b})$", "usa la suma y el producto"), (f"$x(x+{a + b})+{a * b}$", "no termina de factorizar")],
             f"Se ordena: $x^2+{a + b}x+{a * b}$.", "M")


def s7_lados(r):
    a, b = r.sample(range(1, 9), 2)
    return S(f"El área de un rectángulo es $x^2+{a + b}x+{a * b}$. ¿Cuál es su perímetro?", f"$4x+{2 * (a + b)}$",
             [(f"$2x+{a + b}$", "suma los lados una sola vez"), (f"$4x+{a * b}$", "usa el producto en vez de la suma"), (f"$x^2+{a + b}x+{a * b}$", "da el área")],
             f"Lados $x+{a}$ y $x+{b}$.", "A", "Modelar")


PLANTILLAS = {
    1: {"ej": [e1_cuadrado, e1_area, e1_tres, e1_dos_letras, e1_falta_coef], "sm": [s1_area, s1_cuadrado, s1_tres]},
    2: {"ej": [e2_negativo, e2_trinomio, e2_dos_letras, e2_comprueba, e2_resta], "sm": [s2_menos, s2_dos_letras, s2_reduce]},
    3: {"ej": [e3_area_valor, e3_diferencia, e3_cuadrado, e3_dos_letras, e3_coef], "sm": [s3_diferencia, s3_cuadrado, s3_coef, s3_resta]},
    4: {"ej": [e4_cuadrado, e4_coef, e4_lados, e4_valor, e4_resta, e4_franja], "sm": [s4_valor, s4_lados, s4_cuadrado]},
    5: {"ej": [e5_valor, e5_cubo, e5_base, e5_compara, e5_cubo_lado, e5_dos_x], "sm": [s5_valor, s5_base, s5_cubo]},
    6: {"ej": [e6_tres, e6_x2, e6_dos_letras, e6_area, e6_comprueba, e6_negativo, e6_binomio], "sm": [s6_tres, s6_dos_letras, s6_area, s6_binomio]},
    7: {"ej": [e7_falta, e7_valor, e7_cuadrado, e7_negativo, e7_pares, e7_mixto, e7_comprueba, e7_lados, e7_ordena, e7_dos_letras], "sm": [s7_falta, s7_cuadrado, s7_negativo, s7_mixto, s7_ordena, s7_lados]},
    8: {"ej": [e8_jardin, e8_perimetro, e8_aumento, e8_marco, e8_caja], "sm": [s8_perim, s8_jardin, s8_marco]},
}
