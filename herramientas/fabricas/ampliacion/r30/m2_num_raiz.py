"""Regla 30 · 2M-NUM-RAIZ, 2M-NUM-POT y 2M-NUM-LOG (raíces, exponente racional y logaritmos, 2° medio)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math
from fractions import Fraction as F

from util import E, S, num


def t(q):
    q = F(q)
    if q.denominator == 1:
        return str(q.numerator)
    return f"{'-' if q < 0 else ''}\\dfrac{{{abs(q.numerator)}}}{{{q.denominator}}}"


def raiz(n, rad):
    return f"\\sqrt{{{rad}}}" if n == 2 else f"\\sqrt[{n}]{{{rad}}}"


def cuad_libre(k):
    """k = a²·b con b libre de cuadrados."""
    a = 1
    for d in range(2, int(k ** 0.5) + 1):
        while k % (d * d) == 0:
            k //= d * d
            a *= d
    return a, k


# ================================================================== 2M-NUM-RAIZ
def s1_cubica(r):
    b = r.randint(2, 6) * r.choice([1, -1])
    return S(f"¿Cuál es el valor de ${raiz(3, b ** 3)}$?", f"${b}$", [(f"${-b}$", "cambia el signo"), (f"${t(F(b ** 3, 3))}$", "divide por el índice"), ("No existe", "cree que no hay raíz cúbica de negativos" if b < 0 else "cree que no es exacta")],
             f"${b}^3={b ** 3}$.", "B")


def s1_cuarta(r):
    b = r.randint(2, 4)
    return S(f"¿Cuál es el valor de ${raiz(4, b ** 4)}$?", f"${b}$", [(f"${b ** 2}$", "saca raíz cuadrada"), (f"${b ** 4 // 4}$", "divide por 4"), (f"${b + 1}$", "estima mal")], f"${b}^4={b ** 4}$.", "M")


def s1_par_neg(r):
    return S("¿Cuál de las siguientes raíces NO es un número real?", "$\\sqrt[4]{-16}$", [("$\\sqrt[3]{-8}$", "cree que todo radicando negativo es imposible"), ("$\\sqrt[5]{-1}$", "no ve que el índice es impar"), ("$\\sqrt{16}$", "no lee la negación")],
             "Índice par con radicando negativo no tiene raíz real.", "A", "Argumentar") if r.random() < 2 else None


def s1_frac(r):
    a, b = r.randint(1, 3), r.randint(2, 5)
    return S(f"¿Cuál es el valor de ${raiz(3, chr(92) + 'dfrac{' + str(a ** 3) + '}{' + str(b ** 3) + '}')}$?", f"$\\dfrac{{{a}}}{{{b}}}$", [(f"$\\dfrac{{{a ** 3}}}{{{b}}}$", "saca raíz solo al denominador"), (f"$\\dfrac{{{a}}}{{{b ** 3}}}$", "saca raíz solo al numerador"), (f"$\\dfrac{{{a ** 3}}}{{{3 * b ** 3}}}$", "divide por el índice")],
             "Raíz del numerador y del denominador.", "M") if a != b else None


def s1_suma(r):
    a, b = r.randint(2, 4), r.randint(2, 3)
    return S(f"¿Cuál es el valor de ${raiz(3, a ** 3)}+{raiz(4, b ** 4)}$?", f"${a + b}$", [(f"${raiz(7, a ** 3 + b ** 4)}$", "suma índices y radicandos"), (f"${a * b}$", "multiplica"), (f"${a ** 3 + b ** 4}$", "no saca raíz")], "", "M")


def s1_vol(r):
    a = r.randint(2, 7)
    return S(f"Un cubo tiene ${a ** 3}$ cm$^3$ de volumen. ¿Cuánto mide su arista?", f"${a}$ cm", [(f"${t(F(a ** 3, 3))}$ cm", "divide por 3"), (f"${a * a}$ cm", "da el área de una cara"), (f"${a + 1}$ cm", "estima mal")], "", "B", "Modelar")


def e2_par(r):
    a = r.randint(2, 9)
    return E("Calcula la raíz de la potencia y justifica el signo del resultado.", f"$\\sqrt{{(-{a})^2}}$", f"$\\sqrt{{{a * a}}}=\\ro{{{a}}}$: la raíz cuadrada es positiva.", "M", "Argumentar")


def e2_simplifica(r):
    b, e, n = r.randint(2, 5), r.choice([6, 8, 9, 12]), r.choice([2, 3])
    if e % n:
        return None
    return E("Simplifica la raíz de la potencia dividiendo el exponente por el índice.", f"${raiz(n, f'{b}^{{{e}}}')}$", f"$\\ro{{{b}^{{{e // n}}}}}$", "B")


def e2_letra(r):
    e, n = r.choice([(6, 3), (8, 4), (10, 5), (4, 2)])
    return E("Simplifica la expresión (considera $x$ positivo).", f"${raiz(n, f'x^{{{e}}}')}$", f"$\\ro{{x^{{{e // n}}}}}$", "M")


def e2_parcial(r):
    b, e, n = r.choice([2, 3]), r.choice([5, 7]), r.choice([2, 3])
    q, rr = divmod(e, n)
    return E("Extrae de la raíz todo lo que se pueda.", f"${raiz(n, f'{b}^{{{e}}}')}$", f"$\\ro{{{b}^{{{q}}}{raiz(n, f'{b}^{{{rr}}}' if rr > 1 else b)}}}$", "A")


def e2_compara(r):
    b = r.randint(2, 6)
    return E("Compara las expresiones y explica.", f"$\\sqrt{{{b}^2}}$ y $(\\sqrt{{{b}}})^2$", f"Ambas valen $\\ro{{{b}}}$ si la base es positiva.", "M", "Argumentar")


def s2_simplifica(r):
    b, e, n = r.randint(2, 5), r.choice([6, 12]), r.choice([2, 3])
    return S(f"¿Cuál es la forma simplificada de ${raiz(n, f'{b}^{{{e}}}')}$?", f"${b}^{{{e // n}}}$", [(f"${b}^{{{e * n}}}$", "multiplica exponente e índice"), (f"${b}^{{{e - n}}}$", "resta"), (f"${b // n if b % n == 0 else b * n}^{{{e}}}$", "divide la base")],
             "Se divide el exponente por el índice.", "M")


def s2_par(r):
    a = r.randint(2, 9)
    return S(f"¿Cuál es el valor de $\\sqrt{{(-{a})^2}}$?", f"${a}$", [(f"$-{a}$", "conserva el signo"), (f"${a * a}$", "no saca raíz"), ("No existe", "cree que el radicando es negativo")], "", "M")


def e4_valor(r):
    a, b = r.choice([(72, 2), (50, 2), (54, 2), (80, 5), (98, 2)])
    return E("Calcula la división de raíces de igual índice.", f"$\\dfrac{{\\sqrt{{{a}}}}}{{\\sqrt{{{b}}}}}$", f"$\\sqrt{{{a // b}}}=\\ro{{{math.isqrt(a // b)}}}$", "B")


def e4_cubica(r):
    a, b = r.choice([(54, 2), (250, 2), (24, 3), (128, 2)])
    return E("Calcula la división de raíces cúbicas.", f"$\\dfrac{{{raiz(3, a)}}}{{{raiz(3, b)}}}$", f"${raiz(3, a // b)}=\\ro{{{round((a // b) ** (1 / 3))}}}$", "M")


def e4_frac(r):
    a, b = r.choice([(9, 25), (16, 49), (4, 81)])
    return E("Escribe la raíz de la fracción como cociente de raíces y calcula.", f"$\\sqrt{{\\dfrac{{{a}}}{{{b}}}}}$", f"$\\dfrac{{\\sqrt{{{a}}}}}{{\\sqrt{{{b}}}}}=\\ro{{\\dfrac{{{math.isqrt(a)}}}{{{math.isqrt(b)}}}}}$", "B")


def e4_simplifica(r):
    a, b = r.choice([(24, 3), (90, 5), (60, 3), (75, 3)])
    k = a // b
    c, d = cuad_libre(k)
    return E("Divide las raíces y simplifica el resultado.", f"$\\dfrac{{\\sqrt{{{a}}}}}{{\\sqrt{{{b}}}}}$", f"$\\sqrt{{{k}}}=\\ro{{{c}\\sqrt{{{d}}}}}$" if d > 1 else f"$\\ro{{{c}}}$", "M")


def e4_letra(r):
    e1, e2 = r.choice([(5, 1), (7, 3), (9, 1)])
    return E("Divide las raíces (considera $x$ positivo).", f"$\\dfrac{{\\sqrt{{x^{{{e1}}}}}}}{{\\sqrt{{x^{{{e2}}}}}}}$", f"$\\sqrt{{x^{{{e1 - e2}}}}}=\\ro{{x^{{{(e1 - e2) // 2}}}}}$", "A")


def e4_error(r):
    return E("Revisa el cálculo y corrígelo.", "Matías escribió $\\dfrac{\\sqrt{18}}{\\sqrt{2}}=\\sqrt{16}=4$.", "Restó los radicandos: se dividen, $\\sqrt{9}=\\ro{3}$.", "M", "Argumentar", "detecta_el_error") if r.random() < 2 else None


def e4_contexto(r):
    a, b = r.choice([(72, 2), (48, 3), (200, 2)])
    return E("Calcula cuántas veces cabe el segmento menor en el mayor.", f"Segmentos de $\\sqrt{{{a}}}$ cm y $\\sqrt{{{b}}}$ cm", f"$\\sqrt{{{a // b}}}=\\ro{{{math.isqrt(a // b)}}}$ veces", "M", "Modelar", "problema_rutinario")


def e4_cuarta(r):
    return E("Calcula la división de raíces cuartas.", "$\\dfrac{\\sqrt[4]{48}}{\\sqrt[4]{3}}$", "$\\sqrt[4]{16}=\\ro{2}$", "M") if r.random() < 2 else None


def s4_valor(r):
    a, b = r.choice([(72, 2), (50, 2), (80, 5), (98, 2)])
    return S(f"¿Cuál es el valor de $\\dfrac{{\\sqrt{{{a}}}}}{{\\sqrt{{{b}}}}}$?", f"${math.isqrt(a // b)}$", [(f"$\\sqrt{{{a - b}}}$", "resta los radicandos"), (f"${a // b}$", "no saca raíz"), (f"${t(F(math.isqrt(a // b), 2))}$", "divide por 2")],
             f"$\\sqrt{{{a // b}}}$.", "M")


def s4_frac(r):
    a, b = r.choice([(9, 25), (16, 49)])
    return S(f"¿Cuál es el valor de $\\sqrt{{\\dfrac{{{a}}}{{{b}}}}}$?", f"$\\dfrac{{{math.isqrt(a)}}}{{{math.isqrt(b)}}}$", [(f"$\\dfrac{{{a}}}{{{math.isqrt(b)}}}$", "saca raíz solo abajo"), (f"$\\dfrac{{{math.isqrt(a)}}}{{{b}}}$", "saca raíz solo arriba"), (f"$\\dfrac{{{a // 2 if a % 2 == 0 else a}}}{{{b}}}$", "divide por 2")],
             "", "B")


def s4_cubica(r):
    return S("¿Cuál es el valor de $\\dfrac{\\sqrt[3]{54}}{\\sqrt[3]{2}}$?", "$3$", [("$\\sqrt[3]{52}$", "resta"), ("$27$", "no saca raíz"), ("$9$", "saca raíz cuadrada")], "$\\sqrt[3]{27}=3$.", "M") if r.random() < 2 else None


def s4_letra(r):
    return S("¿Cuál es el resultado de $\\dfrac{\\sqrt{x^7}}{\\sqrt{x^3}}$ con $x>0$?", "$x^2$", [("$x^4$", "no saca raíz"), ("$\\sqrt{x^{10}}$", "suma los exponentes"), ("$x^{\\frac{7}{3}}$", "divide los exponentes")], "$\\sqrt{x^4}=x^2$.", "A") if r.random() < 2 else None


def e6_intro(r):
    a, b = r.randint(2, 6), r.choice([2, 3, 5, 7])
    return E("Introduce el factor dentro de la raíz.", f"${a}\\sqrt{{{b}}}$", f"$\\sqrt{{{a * a}\\cdot{b}}}=\\ro{{\\sqrt{{{a * a * b}}}}}$", "B")


def e6_cubica(r):
    a, b = r.randint(2, 4), r.choice([2, 3, 5])
    return E("Introduce el factor dentro de la raíz cúbica.", f"${a}{raiz(3, b)}$", f"$\\ro{{{raiz(3, a ** 3 * b)}}}$", "M")


def e6_compara(r):
    a, b, c, d = 2, 7, 3, 3
    a, b = r.choice([(2, 7), (3, 3), (4, 2), (2, 5)])
    c, d = r.choice([(3, 2), (2, 6), (5, 1)])
    v1, v2 = a * a * b, c * c * d
    if v1 == v2:
        return None
    return E("Compara las expresiones introduciendo los factores en las raíces.", f"${a}\\sqrt{{{b}}}$ y ${c}\\sqrt{{{d}}}$", f"$\\sqrt{{{v1}}}$ y $\\sqrt{{{v2}}}$: es mayor \\ro{{${a}\\sqrt{{{b}}}$}}." if v1 > v2 else f"$\\sqrt{{{v1}}}$ y $\\sqrt{{{v2}}}$: es mayor \\ro{{${c}\\sqrt{{{d}}}$}}.", "M", "Argumentar")


def e6_letra(r):
    b = r.choice([2, 3, 5])
    return E("Introduce el factor dentro de la raíz (considera $x$ positivo).", f"$x\\sqrt{{{b}x}}$", f"$\\ro{{\\sqrt{{{b}x^3}}}}$", "A")


def e6_error(r):
    return E("Revisa el cálculo y corrígelo.", "Antonia escribió $3\\sqrt{2}=\\sqrt{6}$.", "Debe elevar el factor al cuadrado: $\\sqrt{9\\cdot2}=\\ro{\\sqrt{18}}$.", "M", "Argumentar", "detecta_el_error") if r.random() < 2 else None


def e6_ordena(r):
    return E("Ordena de menor a mayor introduciendo los factores en las raíces.", "$2\\sqrt{5}$, $3\\sqrt{2}$, $\\sqrt{19}$", "$\\sqrt{18}<\\sqrt{19}<\\sqrt{20}$: $\\ro{3\\sqrt{2}<\\sqrt{19}<2\\sqrt{5}}$", "A", "Argumentar") if r.random() < 2 else None


def s6_intro(r):
    a, b = r.randint(2, 6), r.choice([2, 3, 5])
    return S(f"¿Qué raíz es igual a ${a}\\sqrt{{{b}}}$?", f"$\\sqrt{{{a * a * b}}}$", [(f"$\\sqrt{{{a * b}}}$", "no eleva el factor"), (f"$\\sqrt{{{a + b}}}$", "suma"), (f"$\\sqrt{{{a * a + b}}}$", "suma el cuadrado")], "", "M")


def s6_cubica(r):
    a, b = r.randint(2, 3), r.choice([2, 3])
    return S(f"¿Qué raíz es igual a ${a}{raiz(3, b)}$?", f"${raiz(3, a ** 3 * b)}$", [(f"${raiz(3, a * a * b)}$", "eleva al cuadrado"), (f"${raiz(3, a * b)}$", "no eleva"), (f"${raiz(3, a ** 3 + b)}$", "suma")], "Se eleva el factor al índice.", "M")


def s6_compara(r):
    return S("¿Cuál es mayor, $2\\sqrt{7}$ o $3\\sqrt{3}$?", "$2\\sqrt{7}$", [("$3\\sqrt{3}$", "compara solo los factores"), ("Son iguales", "no calcula"), ("No se puede saber", "no introduce factores")], "$\\sqrt{28}>\\sqrt{27}$.", "A", "Argumentar") if r.random() < 2 else None


def s6_error(r):
    return S("¿Cuál igualdad es correcta?", "$5\\sqrt{2}=\\sqrt{50}$", [("$5\\sqrt{2}=\\sqrt{10}$", "no eleva el factor"), ("$5\\sqrt{2}=\\sqrt{7}$", "suma"), ("$5\\sqrt{2}=\\sqrt{27}$", "suma el cuadrado")], "", "M", "Argumentar") if r.random() < 2 else None


def s6_letra(r):
    return S("¿Qué expresión es igual a $x\\sqrt{x}$ con $x>0$?", "$\\sqrt{x^3}$", [("$\\sqrt{x^2}$", "pierde un factor"), ("$\\sqrt{2x}$", "suma"), ("$x^2$", "multiplica exponentes")], "", "A") if r.random() < 2 else None


def s_resto_raiz(r):
    a = r.choice([2, 3, 5])
    return S(f"¿Cuál es el resultado de $\\sqrt{{{a}}}\\cdot\\sqrt{{{a}}}\\cdot\\sqrt{{{a}}}$?", f"${a}\\sqrt{{{a}}}$", [(f"${a ** 3}$", "eleva al cubo sin raíz"), (f"$\\sqrt{{{3 * a}}}$", "suma los radicandos"), (f"$3\\sqrt{{{a}}}$", "suma las raíces")], "", "M")


def s9_raiz_raiz(r):
    n, m = r.choice([(2, 2), (2, 3), (3, 2)])
    return S(f"¿Cuál es la forma simplificada de ${raiz(n, raiz(m, 'x'))}$?", f"${raiz(n * m, 'x')}$", [(f"${raiz(n + m, 'x')}$", "suma los índices"), (f"${raiz(max(n, m), 'x')}$", "conserva un índice"), (f"$x^{{{n * m}}}$", "convierte en potencia")], "Se multiplican los índices.", "M")


def s12_est(r):
    a, b = r.choice([(10, 17), (5, 26), (8, 15)])
    return S(f"¿Cuál es la mejor estimación de $\\sqrt{{{a}}}+\\sqrt{{{b}}}$?", f"${num(round(math.sqrt(a) + math.sqrt(b), 1))}$", [(f"${num(round(math.sqrt(a + b), 1))}$", "suma los radicandos"), (f"${math.isqrt(a) + math.isqrt(b)}$", "trunca cada raíz"), (f"${num(round(math.sqrt(a) * math.sqrt(b), 1))}$", "multiplica")],
             "Se aproxima cada raíz.", "M")


def e12_est(r):
    a = r.choice([20, 30, 40, 60])
    return E("Estima el valor a la décima y explica tu estimación.", f"$2\\sqrt{{{a}}}$", f"$\\sqrt{{{a}}}\\approx{num(round(math.sqrt(a), 1))}$: $\\ro{{{num(round(2 * math.sqrt(a), 1))}}}$", "M", "Argumentar")


def e2_extra(r):
    b = r.randint(2, 5)
    return E("Calcula la raíz cúbica de la potencia de base negativa.", f"${raiz(3, f'(-{b})^3')}$", f"$\\ro{{-{b}}}$", "B")


def s8_binomio(r):
    a = r.choice([2, 3, 5])
    return S(f"¿Cuál es el resultado de $(1+\\sqrt{{{a}}})(1-\\sqrt{{{a}}})$?", f"${1 - a}$", [(f"${1 + a}$", "se equivoca en el signo"), (f"$1-\\sqrt{{{a}}}$", "multiplica solo un término"), (f"$1-{2 * a}$" if False else f"$-{2 * a}$", "duplica")],
             f"Suma por diferencia: $1-{a}$.", "A")


def s8_dist(r):
    a, b = r.choice([(2, 3), (3, 5), (2, 5)])
    return S(f"¿Cuál es el resultado de $\\sqrt{{{a}}}(\\sqrt{{{a}}}+\\sqrt{{{b}}})$?", f"${a}+\\sqrt{{{a * b}}}$", [(f"${a}+\\sqrt{{{b}}}$", "multiplica solo el primer término"), (f"$\\sqrt{{{a * a + a * b}}}$", "junta todo en una raíz"), (f"${a * b}$", "multiplica sin raíz")],
             "Propiedad distributiva.", "M")


def s9_distinto(r):
    return S("¿Cuál es el resultado de $\\sqrt{2}\\cdot\\sqrt[3]{2}$ escrito como una sola raíz?", "$\\sqrt[6]{32}$", [("$\\sqrt[5]{4}$", "suma índices y multiplica radicandos"), ("$\\sqrt[6]{4}$", "multiplica índices sin ajustar exponentes"), ("$\\sqrt[3]{4}$", "conserva un índice")],
             "$2^{\\frac{1}{2}+\\frac{1}{3}}=2^{\\frac{5}{6}}$.", "A")


def p6_extra(r):
    b = r.choice([9, 25, 4])
    return E("Calcula la potencia escribiéndola como raíz.", f"${b}^{{\\frac{{3}}{{2}}}}$", f"$(\\sqrt{{{b}}})^3=\\ro{{{math.isqrt(b) ** 3}}}$", "M")


PL_RAIZ = {
    1: {"sm": [s1_vol, s1_cubica, s1_cuarta, s1_suma, s1_frac, s1_par_neg]},
    2: {"ej": [e2_simplifica, e2_extra, e2_par, e2_letra, e2_compara, e2_parcial], "sm": [s2_simplifica, s2_par]},
    3: {"sm": [s_resto_raiz]},
    4: {"ej": [e4_valor, e4_frac, e4_cubica, e4_simplifica, e4_contexto, e4_letra, e4_cuarta, e4_error], "sm": [s4_valor, s4_frac, s4_cubica, s4_letra]},
    6: {"ej": [e6_intro, e6_cubica, e6_compara, e6_letra, e6_error, e6_ordena], "sm": [s6_intro, s6_cubica, s6_compara, s6_error, s6_letra]},
    8: {"sm": [s8_dist, s8_binomio, s_resto_raiz]},
    9: {"sm": [s9_raiz_raiz, s9_distinto]},
    12: {"ej": [e12_est], "sm": [s12_est]},
}


# ================================================================== 2M-NUM-POT
def p1_valor(r):
    b, n = r.randint(2, 5), r.choice([3, 4, 5])
    return E("Calcula la raíz enésima y comprueba elevando.", f"${raiz(n, b ** n)}$", f"$\\ro{{{b}}}$, porque ${b}^{n}={b ** n}$", "B")


def p1_neg(r):
    b, n = r.randint(2, 4), r.choice([3, 5])
    return E("Calcula la raíz de índice impar de un número negativo.", f"${raiz(n, -b ** n)}$", f"$\\ro{{-{b}}}$", "M")


def p1_existe(r):
    n = r.choice([2, 4, 6])
    return E("Decide si la raíz existe en los reales y justifica.", f"${raiz(n, -r.randint(2, 30))}$", "\\ro{No existe}: índice par y radicando negativo.", "M", "Argumentar")


def p1_falta(r):
    b, n = r.randint(2, 4), r.choice([3, 4])
    return E("Encuentra el radicando que falta.", f"${raiz(n, chr(92) + 'square')}={b}$", f"$\\square=\\ro{{{b ** n}}}$", "B", "Resolver problemas", "numero_que_falta")


def p1_frac(r):
    a, b, n = r.randint(1, 2), r.randint(3, 5), 3
    return E("Calcula la raíz de la fracción.", f"${raiz(n, chr(92) + 'dfrac{' + str(a ** n) + '}{' + str(b ** n) + '}')}$", f"$\\ro{{\\dfrac{{{a}}}{{{b}}}}}$", "M")


def p1_dec(r):
    return E("Calcula la raíz del decimal.", "$\\sqrt[3]{0{,}008}$", "$\\ro{0{,}2}$", "M") if r.random() < 2 else None


def ps1_valor(r):
    b, n = r.randint(2, 4), r.choice([4, 5])
    return S(f"¿Cuál es el valor de ${raiz(n, b ** n)}$?", f"${b}$", [(f"${t(F(b ** n, n))}$", "divide por el índice"), (f"${b ** (n - 1)}$", "resta 1 al exponente"), (f"${b + 1}$", "estima mal")], "", "B")


def ps1_neg(r):
    b = r.randint(2, 4)
    return S(f"¿Cuál es el valor de ${raiz(5, -b ** 5)}$?", f"$-{b}$", [(f"${b}$", "olvida el signo"), ("No existe", "cree que no hay raíz de negativos"), (f"$-{t(F(b ** 5, 5))}$", "divide por el índice")], "Índice impar.", "M")


def ps1_falta(r):
    b, n = r.randint(2, 4), r.choice([3, 4])
    return S(f"¿Qué número cumple ${raiz(n, 'x')}={b}$?", f"${b ** n}$", [(f"${b * n}$", "multiplica"), (f"${b ** (n - 1)}$", "eleva a uno menos"), (f"${b + n}$", "suma")], "", "M")


def ps1_existe(r):
    return S("¿Cuál de las siguientes raíces no existe en los reales?", "$\\sqrt[6]{-64}$", [("$\\sqrt[3]{-64}$", "cree que todo negativo es imposible"), ("$\\sqrt[6]{64}$", "no lee el signo"), ("$\\sqrt[5]{-32}$", "no ve el índice impar")], "", "A", "Argumentar") if r.random() < 2 else None


def ps1_frac(r):
    return S("¿Cuál es el valor de $\\sqrt[4]{\\dfrac{16}{81}}$?", "$\\dfrac{2}{3}$", [("$\\dfrac{4}{9}$", "saca raíz cuadrada"), ("$\\dfrac{16}{3}$", "saca raíz solo abajo"), ("$\\dfrac{4}{81}$", "divide por 4")], "", "M") if r.random() < 2 else None


def p2_valor(r):
    b, n = r.randint(2, 6), r.choice([2, 3])
    return E("Calcula la potencia de exponente fraccionario unitario escribiéndola como raíz.", f"${b ** n}^{{\\frac{{1}}{{{n}}}}}$", f"${raiz(n, b ** n)}=\\ro{{{b}}}$", "B", "Representar")


def p2_raiz(r):
    b, n = r.randint(2, 9), r.choice([2, 3, 4, 5])
    return E("Escribe la potencia como raíz.", f"${b}^{{\\frac{{1}}{{{n}}}}}$", f"$\\ro{{{raiz(n, b)}}}$", "B", "Representar")


def p2_pot(r):
    b, n = r.randint(2, 9), r.choice([3, 4, 5, 7])
    return E("Escribe la raíz como potencia de exponente fraccionario.", f"${raiz(n, b)}$", f"$\\ro{{{b}^{{\\frac{{1}}{{{n}}}}}}}$", "B", "Representar")


def p2_frac(r):
    a, b = r.choice([(4, 9), (1, 16), (8, 27)])
    n = 2 if a in (4, 1) else 3
    return E("Calcula la potencia de base fraccionaria.", f"$\\left(\\dfrac{{{a}}}{{{b}}}\\right)^{{\\frac{{1}}{{{n}}}}}$", f"$\\ro{{\\dfrac{{{round(a ** (1 / n))}}}{{{round(b ** (1 / n))}}}}}$", "M")


def p2_neg(r):
    b = r.randint(2, 4)
    return E("Calcula la potencia de base negativa con exponente $\\frac{1}{3}$.", f"$(-{b ** 3})^{{\\frac{{1}}{{3}}}}$", f"$\\ro{{-{b}}}$", "M")


def p2_existe(r):
    return E("Decide si la potencia es un número real y justifica.", "$(-16)^{\\frac{1}{2}}$", "Equivale a $\\sqrt{-16}$: \\ro{no es real}.", "A", "Argumentar") if r.random() < 2 else None


def p2_dec(r):
    d = r.choice([0.25, 0.04, 0.81])
    return E("Calcula la potencia.", f"${num(d)}^{{\\frac{{1}}{{2}}}}$", f"$\\ro{{{num(round(math.sqrt(d), 2))}}}$", "M")


def p2_suma(r):
    a, b = r.randint(2, 5), r.randint(2, 4)
    return E("Calcula el valor de la expresión.", f"${a * a}^{{\\frac{{1}}{{2}}}}+{b ** 3}^{{\\frac{{1}}{{3}}}}$", f"${a}+{b}=\\ro{{{a + b}}}$", "M")


def p2_contexto(r):
    a = r.randint(3, 9)
    return E("Calcula el lado del cuadrado usando un exponente fraccionario.", f"Área $A={a * a}$ m$^2$; lado $A^{{\\frac{{1}}{{2}}}}$", f"$\\ro{{{a}}}$ m", "B", "Modelar", "problema_rutinario")


def p2_error(r):
    return E("Revisa el cálculo y corrígelo.", "Benjamín escribió $16^{\\frac{1}{2}}=8$.", "Exponente $\\frac{1}{2}$ es raíz cuadrada, no mitad: $\\ro{4}$.", "M", "Argumentar", "detecta_el_error") if r.random() < 2 else None


def p2_compara(r):
    return E("Compara las expresiones y justifica.", "$64^{\\frac{1}{2}}$ y $64^{\\frac{1}{3}}$", "$8$ y $4$: \\ro{la primera es mayor}.", "M", "Argumentar") if r.random() < 2 else None


def ps2_valor(r):
    b, n = r.randint(2, 6), r.choice([2, 3])
    return S(f"¿Cuál es el valor de ${b ** n}^{{\\frac{{1}}{{{n}}}}}$?", f"${b}$", [(f"${t(F(b ** n, n))}$", "divide por el denominador"), (f"${b ** n}$", "ignora el exponente"), (f"${t(F(1, b ** n))}$", "invierte")], "", "B")


def ps2_raiz(r):
    b, n = r.randint(2, 9), r.choice([3, 4, 5])
    return S(f"¿Qué raíz es igual a ${b}^{{\\frac{{1}}{{{n}}}}}$?", f"${raiz(n, b)}$", [(f"$\\dfrac{{{b}}}{{{n}}}$", "divide"), (f"${raiz(b, n)}$", "intercambia base e índice"), (f"${b}^{{{n}}}$", "eleva")], "", "B", "Representar")


def ps2_error(r):
    return S("¿Cuál es el valor de $16^{\\frac{1}{2}}$?", "$4$", [("$8$", "divide por 2"), ("$32$", "multiplica por 2"), ("$256$", "eleva al cuadrado")], "", "B") if r.random() < 2 else None


def ps2_neg(r):
    b = r.randint(2, 4)
    return S(f"¿Cuál es el valor de $(-{b ** 3})^{{\\frac{{1}}{{3}}}}$?", f"$-{b}$", [(f"${b}$", "olvida el signo"), ("No es real", "cree que no hay raíz de negativos"), (f"$-{t(F(b ** 3, 3))}$", "divide por 3")], "", "M")


def ps2_suma(r):
    return S("¿Cuál es el valor de $25^{\\frac{1}{2}}+8^{\\frac{1}{3}}$?", "$7$", [("$33^{\\frac{5}{6}}$", "suma bases y exponentes"), ("$10$", "multiplica"), ("$15{,}5$", "divide por los denominadores")], "$5+2$.", "M") if r.random() < 2 else None


def ps2_contexto(r):
    a = r.randint(3, 9)
    return S(f"Un cubo tiene volumen $V={a ** 3}$ cm$^3$. ¿Cuánto vale $V^{{\\frac{{1}}{{3}}}}$?", f"${a}$", [(f"${t(F(a ** 3, 3))}$", "divide por 3"), (f"${a * a}$", "saca raíz cuadrada"), (f"${a ** 3}$", "ignora el exponente")], "Es la arista.", "M", "Modelar")


def p4_valor(r):
    b, n = r.randint(2, 5), r.choice([2, 3])
    return E("Calcula la potencia de exponente racional negativo.", f"${b ** n}^{{-\\frac{{1}}{{{n}}}}}$", f"$\\dfrac{{1}}{{{raiz(n, b ** n)}}}=\\ro{{\\dfrac{{1}}{{{b}}}}}$", "M")


def p4_frac(r):
    a, b = r.choice([(4, 9), (1, 4), (8, 27)])
    n = 2 if a in (4, 1) else 3
    return E("Calcula la potencia de base fraccionaria y exponente negativo.", f"$\\left(\\dfrac{{{a}}}{{{b}}}\\right)^{{-\\frac{{1}}{{{n}}}}}$", f"$\\ro{{\\dfrac{{{round(b ** (1 / n))}}}{{{round(a ** (1 / n))}}}}}$", "A")


def p4_dos(r):
    b = r.choice([4, 9, 25])
    return E("Calcula la potencia.", f"${b}^{{-\\frac{{3}}{{2}}}}$", f"$\\dfrac{{1}}{{{math.isqrt(b)}^3}}=\\ro{{\\dfrac{{1}}{{{math.isqrt(b) ** 3}}}}}$", "A")


def p4_error(r):
    return E("Revisa el cálculo y corrígelo.", "Valentina escribió $9^{-\\frac{1}{2}}=-3$.", "El exponente negativo invierte, no cambia el signo: $\\ro{\\dfrac{1}{3}}$.", "M", "Argumentar", "detecta_el_error") if r.random() < 2 else None


def p4_signo(r):
    return E("Explica por qué $8^{-\\frac{1}{3}}$ es positivo.", "$8^{-\\frac{1}{3}}$", "Es $\\dfrac{1}{\\sqrt[3]{8}}=\\ro{\\dfrac{1}{2}}$, un número positivo.", "M", "Argumentar") if r.random() < 2 else None


def p4_raiz(r):
    b, n = r.randint(2, 9), r.choice([2, 3])
    return E("Escribe la potencia como fracción con raíz.", f"${b}^{{-\\frac{{1}}{{{n}}}}}$", f"$\\ro{{\\dfrac{{1}}{{{raiz(n, b)}}}}}$", "B", "Representar")


def p6_raiz(r):
    b, m, n = r.randint(2, 9), r.choice([2, 3, 5]), r.choice([3, 4, 7])
    if m == n or math.gcd(m, n) > 1:
        return None
    return E("Escribe la potencia como raíz.", f"${b}^{{\\frac{{{m}}}{{{n}}}}}$", f"$\\ro{{{raiz(n, f'{b}^{{{m}}}')}}}$", "B", "Representar")


def p6_valor(r):
    b, m, n = r.choice([(8, 2, 3), (27, 2, 3), (16, 3, 4), (4, 3, 2), (32, 2, 5)])
    v = round(b ** (m / n))
    return E("Calcula la potencia escribiéndola como raíz.", f"${b}^{{\\frac{{{m}}}{{{n}}}}}$", f"${raiz(n, b)}^{{{m}}}=\\ro{{{v}}}$", "M")


def p6_letra(r):
    m, n = r.choice([(3, 4), (2, 5), (5, 3)])
    return E("Escribe la potencia como raíz (considera $x$ positivo).", f"$x^{{\\frac{{{m}}}{{{n}}}}}$", f"$\\ro{{{raiz(n, f'x^{{{m}}}')}}}$", "B", "Representar")


def p6_orden(r):
    return E("Calcula ambas expresiones y explica por qué dan lo mismo.", "$\\sqrt[3]{8^2}$ y $(\\sqrt[3]{8})^2$", "$\\sqrt[3]{64}=4$ y $2^2=4$: \\ro{el orden de raíz y potencia no altera}.", "A", "Argumentar") if r.random() < 2 else None


def p6_error(r):
    return E("Revisa el cálculo y corrígelo.", "Lucas escribió $5^{\\frac{2}{3}}=\\sqrt[2]{5^3}$.", "El denominador es el índice: $\\ro{\\sqrt[3]{5^2}}$.", "M", "Argumentar", "detecta_el_error") if r.random() < 2 else None


def p6_contexto(r):
    return E("Calcula el área de una cara de un cubo de volumen $V=27$ cm$^3$ usando $V^{\\frac{2}{3}}$.", "$27^{\\frac{2}{3}}$", "$\\sqrt[3]{27}^2=\\ro{9}$ cm$^2$", "A", "Modelar", "problema_no_rutinario") if r.random() < 2 else None


def p6_dec(r):
    return E("Calcula la potencia.", "$0{,}25^{\\frac{3}{2}}$", "$(\\sqrt{0{,}25})^3=0{,}5^3=\\ro{0{,}125}$", "A") if r.random() < 2 else None


def p6_neg(r):
    return E("Calcula la potencia de base negativa.", "$(-8)^{\\frac{2}{3}}$", "$(\\sqrt[3]{-8})^2=(-2)^2=\\ro{4}$", "A") if r.random() < 2 else None


def p6_frac(r):
    return E("Calcula la potencia de base fraccionaria.", "$\\left(\\dfrac{8}{27}\\right)^{\\frac{2}{3}}$", "$\\left(\\dfrac{2}{3}\\right)^2=\\ro{\\dfrac{4}{9}}$", "A") if r.random() < 2 else None


def ps5_pot(r):
    b, m, n = r.randint(2, 9), r.choice([2, 3]), r.choice([5, 7])
    return S(f"¿Qué potencia es igual a ${raiz(n, f'{b}^{{{m}}}')}$?", f"${b}^{{\\frac{{{m}}}{{{n}}}}}$", [(f"${b}^{{\\frac{{{n}}}{{{m}}}}}$", "invierte la fracción"), (f"${b}^{{{m * n}}}$", "multiplica"), (f"${b}^{{{m + n}}}$", "suma")], "El índice va en el denominador.", "M", "Representar")


def ps5_letra(r):
    n = r.choice([3, 4, 5])
    return S(f"¿Qué potencia es igual a ${raiz(n, 'x^2')}$ con $x>0$?", f"$x^{{\\frac{{2}}{{{n}}}}}$", [(f"$x^{{\\frac{{{n}}}{{2}}}}$", "invierte"), (f"$x^{{{2 * n}}}$", "multiplica"), (f"$x^{{{n - 2}}}$", "resta")], "", "M", "Representar")


def ps5_raiz_cuad(r):
    return S("¿Qué potencia es igual a $\\sqrt{x}$?", "$x^{\\frac{1}{2}}$", [("$x^2$", "confunde raíz con cuadrado"), ("$\\dfrac{x}{2}$", "divide"), ("$x^{-2}$", "invierte y cambia signo")], "", "B", "Representar") if r.random() < 2 else None


def ps5_prod(r):
    return S("¿Qué potencia es igual a $\\sqrt{x}\\cdot\\sqrt[3]{x}$?", "$x^{\\frac{5}{6}}$", [("$x^{\\frac{1}{5}}$", "suma los índices"), ("$x^{\\frac{1}{6}}$", "multiplica los índices"), ("$x^{\\frac{2}{5}}$", "suma numeradores y denominadores")], "$\\frac{1}{2}+\\frac{1}{3}=\\frac{5}{6}$.", "A") if r.random() < 2 else None


def ps5_valor(r):
    return S("¿Cuál es el valor de $\\sqrt[3]{x^6}$ escrito como potencia, si $x=2$?", "$4$", [("$8$", "eleva a 3"), ("$2$", "divide 6 por 3 y olvida elevar"), ("$64$", "no saca raíz")], "$x^2=4$.", "M") if r.random() < 2 else None


def p7_prod(r):
    a, b = r.choice([(F(1, 2), F(1, 3)), (F(2, 3), F(1, 6)), (F(1, 4), F(3, 4))])
    return S(f"¿Cuál es el resultado de $x^{{{t(a)}}}\\cdot x^{{{t(b)}}}$?", f"$x^{{{t(a + b)}}}$", [(f"$x^{{{t(a * b)}}}$", "multiplica exponentes"), (f"$x^{{{t(F(a.numerator + b.numerator, a.denominator + b.denominator))}}}$", "suma numeradores y denominadores"), (f"$2x^{{{t(a + b)}}}$", "suma las bases")],
             "Se suman los exponentes.", "M")


def p7_div(r):
    return S("¿Cuál es el resultado de $x^{\\frac{3}{4}}:x^{\\frac{1}{4}}$?", "$x^{\\frac{1}{2}}$", [("$x^{\\frac{3}{16}}$", "multiplica"), ("$x^3$", "divide los exponentes"), ("$x^{1}$", "suma")], "", "M") if r.random() < 2 else None


def p7_valor(r):
    return S("¿Cuál es el valor de $4^{\\frac{1}{2}}\\cdot4^{\\frac{1}{2}}$?", "$4$", [("$16$", "multiplica las bases"), ("$2$", "calcula una sola raíz"), ("$\\sqrt{2}$", "multiplica exponentes")], "$4^1=4$.", "B") if r.random() < 2 else None


def p8_pot(r):
    m, n = r.choice([(F(2, 3), 3), (F(1, 2), 4), (F(3, 4), 2)])
    return S(f"¿Cuál es el resultado de $\\left(x^{{{t(m)}}}\\right)^{{{n}}}$?", f"$x^{{{t(m * n)}}}$", [(f"$x^{{{t(m + n)}}}$", "suma"), (f"$x^{{{t(m / n)}}}$", "divide"), (f"$x^{{{t(m)}}}$", "olvida el exponente exterior")], "Se multiplican los exponentes.", "M")


def p8_raiz(r):
    return S("¿Cuál es el valor de $\\sqrt{\\sqrt{81}}$?", "$3$", [("$9$", "saca una sola raíz"), ("$27$", "divide por 3"), ("$\\sqrt{9}$", "no termina")], "$81^{\\frac{1}{4}}=3$.", "M") if r.random() < 2 else None


def p8_valor(r):
    return S("¿Cuál es el valor de $\\left(8^{\\frac{1}{3}}\\right)^2$?", "$4$", [("$64$", "eleva 8 al cuadrado"), ("$2$", "olvida el cuadrado"), ("$\\dfrac{2}{3}$", "multiplica exponentes sin base")], "", "B") if r.random() < 2 else None


def p8_letra(r):
    return S("¿Cuál es la forma simplificada de $\\sqrt[3]{\\sqrt{x}}$?", "$x^{\\frac{1}{6}}$", [("$x^{\\frac{1}{5}}$", "suma índices"), ("$x^{\\frac{3}{2}}$", "invierte"), ("$x^{\\frac{2}{3}}$", "invierte un índice")], "", "A") if r.random() < 2 else None


def p8_cuarta(r):
    return S("¿Cuál es el valor de $\\left(16^{\\frac{1}{4}}\\right)^3$?", "$8$", [("$12$", "multiplica 4 por 3"), ("$2$", "olvida el cubo"), ("$48$", "multiplica 16 por 3")], "$2^3$.", "M") if r.random() < 2 else None


def p9_orden(r):
    return S("¿Cuál es el orden de menor a mayor de $8^{\\frac{1}{3}}$, $9^{\\frac{1}{2}}$ y $16^{\\frac{1}{4}}$?", "$8^{\\frac{1}{3}}=16^{\\frac{1}{4}}<9^{\\frac{1}{2}}$",
             [("$8^{\\frac{1}{3}}<9^{\\frac{1}{2}}<16^{\\frac{1}{4}}$", "ordena por la base"), ("$16^{\\frac{1}{4}}<8^{\\frac{1}{3}}<9^{\\frac{1}{2}}$", "cree que $2$ y $2$ son distintos"), ("$9^{\\frac{1}{2}}<8^{\\frac{1}{3}}<16^{\\frac{1}{4}}$", "invierte el orden")],
             "Valen $2$, $3$ y $2$.", "M", "Argumentar") if r.random() < 2 else None


def p9_entre(r):
    a = r.choice([10, 20, 30, 50])
    return S(f"¿Entre qué enteros está ${a}^{{\\frac{{1}}{{2}}}}$?", f"${math.isqrt(a)}$ y ${math.isqrt(a) + 1}$", [(f"${a // 2}$ y ${a // 2 + 1}$", "divide por 2"), (f"${math.isqrt(a) + 1}$ y ${math.isqrt(a) + 2}$", "estima de más"), (f"${math.isqrt(a) - 1}$ y ${math.isqrt(a)}$", "estima de menos")],
             "", "M", "Representar")


def p9_mayor(r):
    return S("¿Cuál es mayor, $2^{\\frac{1}{2}}$ o $3^{\\frac{1}{3}}$?", "$3^{\\frac{1}{3}}$", [("$2^{\\frac{1}{2}}$", "compara exponentes"), ("Son iguales", "no calcula"), ("No se puede saber", "no eleva a 6")], "Elevando a $6$: $8<9$.", "A", "Argumentar") if r.random() < 2 else None


def p9_uno(r):
    return S("¿Cuál de los siguientes números es menor que $1$?", "$\\left(\\dfrac{1}{4}\\right)^{\\frac{1}{2}}$", [("$4^{\\frac{1}{2}}$", "no compara"), ("$1^{\\frac{1}{3}}$", "es igual a 1"), ("$9^{\\frac{1}{2}}$", "no calcula")], "", "M") if r.random() < 2 else None


def p9_recta(r):
    return S("En la recta numérica, ¿qué número está entre $2$ y $3$?", "$5^{\\frac{1}{2}}$", [("$9^{\\frac{1}{2}}$", "da el borde"), ("$3^{\\frac{1}{2}}$", "estima de menos"), ("$10^{\\frac{1}{2}}$", "estima de más")], "$\\sqrt5\\approx2{,}2$.", "M", "Representar") if r.random() < 2 else None


def p9_ord_e(r):
    return E("Ordena de menor a mayor calculando o estimando cada potencia.", "$27^{\\frac{1}{3}}$, $10^{\\frac{1}{2}}$, $2^{\\frac{3}{2}}$", "$2{,}8<3<3{,}2$: $\\ro{2^{\\frac{3}{2}}<27^{\\frac{1}{3}}<10^{\\frac{1}{2}}}$", "A", "Argumentar") if r.random() < 2 else None


def p9_e(r):
    a = r.choice([5, 12, 40])
    return E("Indica entre qué enteros está la potencia.", f"${a}^{{\\frac{{1}}{{2}}}}$", f"Entre $\\ro{{{math.isqrt(a)}}}$ y $\\ro{{{math.isqrt(a) + 1}}}$", "B", "Representar")


def p10_ec(r):
    b, n = r.randint(2, 5), r.choice([2, 3])
    return E("Resuelve la ecuación elevando ambos lados.", f"$x^{{\\frac{{1}}{{{n}}}}}={b}$", f"$x={b}^{n}=\\ro{{{b ** n}}}$", "M")


def p10_ec2(r):
    b = r.choice([2, 3])
    return E("Resuelve la ecuación.", f"$x^{{\\frac{{2}}{{3}}}}={b * b}$", f"$x=({b * b})^{{\\frac{{3}}{{2}}}}=\\ro{{{b ** 3}}}$ (positiva)", "A")


def p10_ec3(r):
    b, n = r.randint(2, 4), r.choice([3, 4])
    return E("Resuelve la ecuación; la solución es positiva.", f"$x^{{{n}}}={b ** n}$", f"$x={raiz(n, b ** n)}=\\ro{{{b}}}$", "B")


def p10_ec4(r):
    return E("Resuelve la ecuación.", "$2x^{\\frac{1}{2}}=10$", "$x^{\\frac{1}{2}}=5$, $x=\\ro{25}$", "M") if r.random() < 2 else None


def p10_ec5(r):
    return E("Resuelve la ecuación.", "$x^{\\frac{1}{3}}+1=4$", "$x^{\\frac{1}{3}}=3$, $x=\\ro{27}$", "M") if r.random() < 2 else None


def p10_ec6(r):
    return E("Explica por qué la ecuación no tiene solución real.", "$x^{\\frac{1}{2}}=-3$", "La raíz cuadrada no es negativa: \\ro{no hay solución}.", "A", "Argumentar") if r.random() < 2 else None


def p10_ec7(r):
    return E("Resuelve la ecuación.", "$x^{-\\frac{1}{2}}=\\dfrac{1}{3}$", "$\\dfrac{1}{\\sqrt{x}}=\\dfrac{1}{3}$: $x=\\ro{9}$", "A") if r.random() < 2 else None


def p10_ec8(r):
    return E("Resuelve el problema planteando una ecuación con exponente fraccionario.", "La arista de un cubo es $V^{\\frac{1}{3}}=5$ cm. ¿Cuál es su volumen?", "$V=5^3=\\ro{125}$ cm$^3$", "M", "Modelar", "problema_rutinario") if r.random() < 2 else None


def ps10_ec(r):
    b, n = r.randint(2, 5), r.choice([2, 3])
    return S(f"¿Cuál es la solución de $x^{{\\frac{{1}}{{{n}}}}}={b}$?", f"${b ** n}$", [(f"${b * n}$", "multiplica"), (f"${t(F(b, n))}$", "divide"), (f"${raiz(n, b)}$", "saca raíz")], "Se eleva a $n$.", "M")


def ps10_ec2(r):
    return S("¿Cuál es la solución de $x^{\\frac{2}{3}}=9$, con $x>0$?", "$27$", [("$6$", "multiplica por $\\frac{2}{3}$"), ("$\\sqrt[3]{81}$", "eleva a $\\frac{3}{2}$ mal"), ("$3$", "saca raíz cuadrada")], "$x=9^{\\frac{3}{2}}=27$.", "A") if r.random() < 2 else None


def ps10_ec3(r):
    return S("¿Cuál es la solución de $3x^{\\frac{1}{2}}=12$?", "$16$", [("$4$", "olvida elevar"), ("$2$", "saca raíz"), ("$144$", "eleva sin dividir")], "$x^{\\frac{1}{2}}=4$.", "M") if r.random() < 2 else None


def ps10_ec4(r):
    return S("¿Qué ecuación no tiene solución real?", "$x^{\\frac{1}{2}}=-4$", [("$x^{\\frac{1}{3}}=-4$", "cree que la raíz cúbica no da negativos"), ("$x^2=4$", "no lee"), ("$x^{\\frac{1}{2}}=4$", "no lee el signo")], "", "A", "Argumentar") if r.random() < 2 else None


PL_POT = {
    1: {"ej": [p1_valor, p1_falta, p1_neg, p1_frac, p1_existe, p1_dec], "sm": [ps1_valor, ps1_neg, ps1_falta, ps1_existe, ps1_frac]},
    2: {"ej": [p2_raiz, p2_pot, p2_valor, p2_contexto, p2_suma, p2_dec, p2_frac, p2_neg, p2_existe, p2_error, p2_compara], "sm": [ps2_valor, ps2_raiz, ps2_error, ps2_neg, ps2_suma, ps2_contexto]},
    3: {"sm": [p7_valor, p8_valor]},
    4: {"ej": [p4_raiz, p4_valor, p4_frac, p4_dos, p4_signo, p4_error]},
    5: {"sm": [ps5_raiz_cuad, ps5_pot, ps5_letra, ps5_valor, ps5_prod]},
    6: {"ej": [p6_extra, p6_raiz, p6_letra, p6_valor, p6_orden, p6_error, p6_contexto, p6_dec, p6_neg, p6_frac]},
    7: {"sm": [p7_prod, p7_div, p7_valor]},
    8: {"ej": [p9_e], "sm": [p8_pot, p8_raiz, p8_valor, p8_letra, p8_cuarta]},
    9: {"ej": [p9_e, p9_ord_e], "sm": [p9_entre, p9_recta, p9_uno, p9_orden, p9_mayor]},
    10: {"ej": [p10_ec, p10_ec3, p10_ec2, p10_ec4, p10_ec5, p10_ec6, p10_ec7, p10_ec8], "sm": [ps10_ec, ps10_ec3, ps10_ec2, ps10_ec4]},
}


# ================================================================== 2M-NUM-LOG
def l1_forma(r):
    b, e = r.randint(2, 5), r.randint(2, 5)
    return S(f"¿Qué igualdad es equivalente a ${b}^{e}={b ** e}$?", f"$\\log_{{{b}}}{b ** e}={e}$", [(f"$\\log_{{{e}}}{b ** e}={b}$", "intercambia base y exponente"), (f"$\\log_{{{b ** e}}}{b}={e}$", "intercambia base y argumento"), (f"$\\log_{{{b}}}{e}={b ** e}$", "intercambia exponente y argumento")],
             "$b^e=x\\Leftrightarrow\\log_b x=e$.", "M", "Representar")


def l3_frac(r):
    b, e = r.randint(2, 5), r.randint(1, 3)
    return S(f"¿Cuál es el valor de $\\log_{{{b}}}\\dfrac{{1}}{{{b ** e}}}$?", f"$-{e}$", [(f"${e}$", "olvida el signo"), (f"$\\dfrac{{1}}{{{e}}}$", "invierte"), (f"${b ** e}$", "da el denominador")], f"${b}^{{-{e}}}=\\dfrac{{1}}{{{b ** e}}}$.", "M")


def l3_raiz(r):
    b = r.randint(2, 7)
    return S(f"¿Cuál es el valor de $\\log_{{{b}}}\\sqrt{{{b}}}$?", "$\\dfrac{1}{2}$", [("$2$", "invierte"), ("$-\\dfrac{1}{2}$", "cambia el signo"), (f"${b}$", "da la base")], "$\\sqrt{b}=b^{\\frac{1}{2}}$.", "M")


def l3_e(r):
    b, e = r.randint(2, 5), r.randint(1, 3)
    return E("Calcula el logaritmo de la fracción escribiéndola como potencia de la base.", f"$\\log_{{{b}}}\\dfrac{{1}}{{{b ** e}}}$", f"$\\ro{{-{e}}}$", "M")


def l3_e2(r):
    b, n = r.randint(2, 5), r.choice([2, 3])
    return E("Calcula el logaritmo de la raíz.", f"$\\log_{{{b}}}{raiz(n, b)}$", f"$\\ro{{\\dfrac{{1}}{{{n}}}}}$", "M")


def l3_e3(r):
    return E("Calcula el logaritmo.", "$\\log_{\\frac{1}{2}}8$", "$\\left(\\dfrac{1}{2}\\right)^{-3}=8$: $\\ro{-3}$", "A") if r.random() < 2 else None


def l3_e4(r):
    return E("Calcula el logaritmo.", "$\\log_{4}2$", "$4^{\\frac{1}{2}}=2$: $\\ro{\\dfrac{1}{2}}$", "M") if r.random() < 2 else None


def l3_e5(r):
    return E("Calcula el logaritmo.", "$\\log_{9}\\dfrac{1}{3}$", "$9^{-\\frac{1}{2}}=\\dfrac{1}{3}$: $\\ro{-\\dfrac{1}{2}}$", "A") if r.random() < 2 else None


def l4_e(r):
    b = r.randint(2, 9)
    return E("Calcula y justifica con la definición.", f"$\\log_{{{b}}}1$ y $\\log_{{{b}}}{b}$", f"$\\ro{{0}}$ y $\\ro{{1}}$: ${b}^0=1$ y ${b}^1={b}$.", "B", "Argumentar")


def l4_e2(r):
    return E("Explica por qué no existe el logaritmo.", f"$\\log_{{{r.randint(2, 9)}}}(-{r.randint(2, 20)})$", "Ninguna potencia de base positiva da un número negativo: \\ro{no existe}.", "M", "Argumentar")


def l4_e3(r):
    return E("Explica por qué la base del logaritmo no puede ser $1$.", "$\\log_1 5$", "$1^x=1$ para todo $x$: \\ro{nunca da $5$}.", "A", "Argumentar") if r.random() < 2 else None


def l4_e4(r):
    return E("Decide si existe el logaritmo y justifica.", "$\\log_2 0$", "Ninguna potencia de $2$ da $0$: \\ro{no existe}.", "M", "Argumentar") if r.random() < 2 else None


def l4_e5(r):
    b, e = r.randint(2, 6), r.randint(2, 6)
    return E("Calcula usando la propiedad $\\log_b b^x=x$.", f"$\\log_{{{b}}}{b}^{{{e}}}$", f"$\\ro{{{e}}}$", "B")


def l4_e6(r):
    b, x = r.randint(2, 6), r.randint(2, 9)
    return E("Calcula usando la propiedad $b^{\\log_b x}=x$.", f"${b}^{{\\log_{{{b}}}{x}}}$", f"$\\ro{{{x}}}$", "M")


def l4_e7(r):
    return E("Decide qué condiciones debe cumplir $x$ para que exista $\\log_3(x-2)$.", "$\\log_3(x-2)$", "$x-2>0$: $\\ro{x>2}$", "A", "Argumentar") if r.random() < 2 else None


def l4_e8(r):
    return E("Calcula el logaritmo.", "$\\log_5 5+\\log_5 1$", "$1+0=\\ro{1}$", "B") if r.random() < 2 else None


def l4_e9(r):
    return E("Explica por qué la base del logaritmo no puede ser negativa.", "$\\log_{-2}8$", "Las potencias de base negativa alternan signo y no están definidas para todo exponente: \\ro{no se usa}.", "A", "Argumentar") if r.random() < 2 else None


def ls4(r):
    return S("¿Cuál de los siguientes logaritmos no existe?", "$\\log_3(-9)$", [("$\\log_3 1$", "cree que da error"), ("$\\log_3\\dfrac{1}{9}$", "cree que las fracciones no tienen logaritmo"), ("$\\log_{\\frac{1}{3}}9$", "cree que la base no puede ser fracción")], "", "M", "Argumentar") if r.random() < 2 else None


def ls4b(r):
    b, x = r.randint(2, 6), r.randint(2, 9)
    return S(f"¿Cuál es el valor de ${b}^{{\\log_{{{b}}}{x}}}$?", f"${x}$", [(f"${b}$", "da la base"), (f"${b ** x}$", "eleva"), ("$1$", "cree que se anula")], "", "M")


def l5_e(r):
    n = r.randint(1, 6)
    return E("Calcula el logaritmo decimal.", f"$\\log {num(10 ** n)}$", f"$\\ro{{{n}}}$", "B")


def l5_e2(r):
    n = r.randint(1, 4)
    return E("Calcula el logaritmo decimal del decimal.", f"$\\log 0{{,}}{'0' * (n - 1)}1$", f"$\\ro{{-{n}}}$", "M")


def l5_e3(r):
    a = r.choice([20, 50, 300, 5000, 2])
    lo = len(str(a)) - 1
    return E("Indica entre qué enteros está el logaritmo decimal y justifica.", f"$\\log {num(a)}$", f"Entre $\\ro{{{lo}}}$ y $\\ro{{{lo + 1}}}$, porque $10^{{{lo}}}\\leq{num(a)}<10^{{{lo + 1}}}$.", "M", "Argumentar")


def l5_e4(r):
    a = r.choice([2, 3, 5, 7])
    return E("Usa la calculadora para aproximar a la centésima.", f"$\\log {a}$", f"$\\ro{{{num(round(math.log10(a), 2))}}}$", "B")


def l5_e5(r):
    return E("Calcula usando que $\\log 2\\approx0{,}30$.", "$\\log 20$", "$\\log2+\\log10\\approx\\ro{1{,}30}$", "M") if r.random() < 2 else None


def l5_e6(r):
    n = r.randint(2, 5)
    return E("Encuentra el número cuyo logaritmo decimal es el dado.", f"$\\log x={n}$", f"$x=\\ro{{{num(10 ** n)}}}$", "B")


def l5_e7(r):
    return E("Calcula el pH de una solución con $[H^+]=10^{-4}$ usando $pH=-\\log[H^+]$.", "$[H^+]=10^{-4}$", "$pH=\\ro{4}$", "M", "Modelar", "problema_rutinario") if r.random() < 2 else None


def l5_e8(r):
    return E("Compara y explica sin calculadora.", "$\\log 500$ y $\\log 50$", "Se diferencian en $\\ro{1}$: $500=50\\cdot10$.", "A", "Argumentar") if r.random() < 2 else None


def l5_e9(r):
    return E("Calcula el número de cifras de $2^{20}$ usando $\\log2\\approx0{,}301$.", "$\\log 2^{20}=20\\log2$", "$6{,}02$: tiene $\\ro{7}$ cifras.", "A", "Modelar", "problema_no_rutinario") if r.random() < 2 else None


def ls5(r):
    n = r.randint(2, 5)
    return S(f"¿Cuál es el valor de $\\log 0{{,}}{'0' * (n - 1)}1$?", f"$-{n}$", [(f"${n}$", "olvida el signo"), (f"$-{n - 1}$", "cuenta los ceros"), ("$0$", "cree que da cero")], "", "M")


def ls5b(r):
    a = r.choice([20, 50, 300])
    lo = len(str(a)) - 1
    return S(f"¿Entre qué enteros está $\\log {a}$?", f"${lo}$ y ${lo + 1}$", [(f"${lo + 1}$ y ${lo + 2}$", "cuenta las cifras"), (f"${a // 10}$ y ${a // 10 + 1}$", "divide por 10"), ("$0$ y $1$", "cree que siempre es menor que 1")], "", "M")


def ls5c(r):
    return S("Si $\\log x=3$, ¿cuánto vale $x$?", "$1{.}000$", [("$30$", "multiplica"), ("$3$", "repite"), ("$0{,}001$", "usa exponente negativo")], "$10^3$.", "B") if r.random() < 2 else None


def ls5d(r):
    return S("Si $\\log 2\\approx0{,}30$, ¿cuánto vale aproximadamente $\\log 200$?", "$2{,}30$", [("$0{,}60$", "multiplica por 2"), ("$30$", "multiplica por 100"), ("$60$", "multiplica todo")], "$\\log2+\\log100$.", "A") if r.random() < 2 else None


def l6_e(r):
    b, x, y = r.choice([(2, 4, 8), (3, 9, 3), (10, 20, 5), (2, 16, 2)])
    return E("Usa la propiedad del logaritmo de un producto y calcula.", f"$\\log_{{{b}}}{x}+\\log_{{{b}}}{y}$", f"$\\log_{{{b}}}{x * y}=\\ro{{{round(math.log(x * y, b))}}}$", "M")


def l6_e2(r):
    b, x, y = r.choice([(2, 3, 5), (3, 2, 7), (5, 4, 6)])
    return E("Expande el logaritmo del producto como suma.", f"$\\log_{{{b}}}({x}\\cdot{y})$", f"$\\ro{{\\log_{{{b}}}{x}+\\log_{{{b}}}{y}}}$", "B", "Representar")


def l6_e3(r):
    return E("Usa $\\log2\\approx0{,}30$ y $\\log3\\approx0{,}48$ para aproximar.", "$\\log 6$", "$0{,}30+0{,}48=\\ro{0{,}78}$", "M") if r.random() < 2 else None


def l6_e4(r):
    return E("Revisa la afirmación y corrígela.", "Tomás dice que $\\log(2+3)=\\log2+\\log3$.", "La propiedad vale para el producto: $\\log2+\\log3=\\log6$, \\ro{no} $\\log5$.", "A", "Argumentar", "detecta_el_error") if r.random() < 2 else None


def l6_e5(r):
    return E("Expande el logaritmo (con $x,y>0$).", "$\\log_2(8xy)$", "$\\ro{3+\\log_2x+\\log_2y}$", "M", "Representar") if r.random() < 2 else None


def l6_e6(r):
    return E("Reduce a un solo logaritmo y calcula.", "$\\log 25+\\log 4$", "$\\log100=\\ro{2}$", "M") if r.random() < 2 else None


def l6_e7(r):
    return E("Reduce a un solo logaritmo y calcula.", "$\\log_6 4+\\log_6 9$", "$\\log_6 36=\\ro{2}$", "M") if r.random() < 2 else None


def l6_e8(r):
    return E("Usa $\\log2\\approx0{,}30$ para aproximar.", "$\\log 8$", "$3\\log2\\approx\\ro{0{,}90}$", "M") if r.random() < 2 else None


def l6_e9(r):
    return E("Calcula usando la propiedad del producto.", "$\\log_3 27+\\log_3 3$", "$3+1=\\ro{4}$", "B") if r.random() < 2 else None


def l6_e10(r):
    return E("Explica por qué $\\log(10x)=1+\\log x$.", "$x>0$", "$\\log10+\\log x=\\ro{1+\\log x}$.", "A", "Argumentar") if r.random() < 2 else None


def l6_e11(r):
    return E("Reduce a un solo logaritmo y calcula.", "$\\log_2 6+\\log_2\\dfrac{4}{3}$", "$\\log_2 8=\\ro{3}$", "A") if r.random() < 2 else None


def l6_e12(r):
    return E("Reduce a un solo logaritmo y calcula.", "$\\log 5+\\log 20$", "$\\log100=\\ro{2}$", "B") if r.random() < 2 else None


def ls6(r):
    return S("¿Cuál es el valor de $\\log 25+\\log 4$?", "$2$", [("$\\log 29$", "suma los argumentos"), ("$29$", "suma sin logaritmo"), ("$100$", "no aplica el logaritmo")], "$\\log100$.", "M") if r.random() < 2 else None


def ls6b(r):
    return S("Si $\\log2\\approx0{,}3$ y $\\log3\\approx0{,}48$, ¿cuánto vale aproximadamente $\\log6$?", "$0{,}78$", [("$0{,}144$", "multiplica"), ("$0{,}18$", "resta"), ("$1{,}56$", "duplica")], "", "M") if r.random() < 2 else None


def l8_e(r):
    b, e, n = r.choice([(2, 3, 5), (3, 2, 4), (10, 3, 2)])
    return E("Usa la propiedad del logaritmo de una potencia y calcula.", f"$\\log_{{{b}}}{b ** e}^{{{n}}}$", f"${n}\\cdot\\log_{{{b}}}{b ** e}={n}\\cdot{e}=\\ro{{{n * e}}}$", "M")


def l8_e2(r):
    return E("Expande usando la propiedad de la raíz (con $x>0$).", "$\\log_3\\sqrt{x}$", "$\\ro{\\dfrac{1}{2}\\log_3 x}$", "M", "Representar") if r.random() < 2 else None


def l8_e3(r):
    return E("Calcula usando $\\log2\\approx0{,}30$.", "$\\log\\sqrt{2}$", "$\\dfrac{1}{2}\\cdot0{,}30=\\ro{0{,}15}$", "M") if r.random() < 2 else None


def l8_e4(r):
    return E("Revisa el cálculo y corrígelo.", "Sofía escribió $\\log 3^2=(\\log3)^2$.", "La propiedad dice $\\log 3^2=\\ro{2\\log3}$.", "A", "Argumentar", "detecta_el_error") if r.random() < 2 else None


def l8_e5(r):
    return E("Calcula el logaritmo de la raíz cúbica.", "$\\log_2\\sqrt[3]{16}$", "$\\dfrac{1}{3}\\cdot4=\\ro{\\dfrac{4}{3}}$", "A") if r.random() < 2 else None


def ls8(r):
    return S("¿Cuál es el valor de $\\log_2 8^3$?", "$9$", [("$24$", "multiplica 8 por 3"), ("$27$", "eleva 3 al cubo"), ("$6$", "suma 3 y 3")], "$3\\cdot3$.", "M") if r.random() < 2 else None


def ls8b(r):
    return S("¿Qué expresión es igual a $\\log\\sqrt{x}$ con $x>0$?", "$\\dfrac{1}{2}\\log x$", [("$\\sqrt{\\log x}$", "saca raíz al logaritmo"), ("$2\\log x$", "invierte"), ("$\\log\\dfrac{x}{2}$", "divide el argumento")], "", "M") if r.random() < 2 else None


def ls8c(r):
    return S("Si $\\log 3\\approx0{,}48$, ¿cuánto vale aproximadamente $\\log 9$?", "$0{,}96$", [("$0{,}2304$", "eleva al cuadrado"), ("$1{,}44$", "multiplica por 3"), ("$0{,}24$", "divide por 2")], "$2\\log3$.", "M") if r.random() < 2 else None


def ls9(r):
    return S("¿Cuál es el valor de $\\log_2 32-\\log_2 4$?", "$3$", [("$\\log_2 28$", "resta los argumentos"), ("$1$", "resta mal"), ("$8$", "divide sin logaritmo")], "$\\log_2 8$.", "M") if r.random() < 2 else None


def ls10(r):
    return S("¿Qué expresión es igual a $\\log_4 8$?", "$\\dfrac{\\log 8}{\\log 4}$", [("$\\dfrac{\\log 4}{\\log 8}$", "invierte"), ("$\\log 2$", "divide argumentos"), ("$\\log 8-\\log 4$", "resta")], "Cambio de base.", "M") if r.random() < 2 else None


def ls10b(r):
    return S("¿Cuál es el valor de $\\log_4 8$?", "$\\dfrac{3}{2}$", [("$2$", "divide 8 por 4"), ("$\\dfrac{2}{3}$", "invierte"), ("$4$", "resta")], "$\\dfrac{3}{2}$ por cambio a base $2$.", "A") if r.random() < 2 else None


def ls11(r):
    return S("¿Cuál es la solución de $2^x=32$?", "$5$", [("$16$", "divide por 2"), ("$30$", "resta"), ("$6$", "cuenta mal")], "$2^5=32$.", "B") if r.random() < 2 else None


def l1_valor(r):
    b, e = r.randint(2, 5), r.randint(2, 5)
    return S(f"¿Cuál es el valor de $\\log_{{{b}}}{b ** e}$?", f"${e}$", [(f"${b ** e // b}$" if b ** e // b != e else f"${e + 1}$", "divide por la base"), (f"${b}$", "da la base"), (f"${b ** e}$", "da el argumento")], "", "B")


def l1_forma2(r):
    b, e = r.randint(2, 5), r.randint(2, 4)
    return S(f"¿Qué potencia es equivalente a $\\log_{{{b}}}{b ** e}={e}$?", f"${b}^{e}={b ** e}$", [(f"${e}^{b}={b ** e}$", "intercambia base y exponente"), (f"${b ** e}^{e}={b}$", "intercambia"), (f"${b}^{{{b ** e}}}={e}$", "confunde")], "", "M", "Representar")


def l1_falta(r):
    b, e = r.randint(2, 5), r.randint(2, 4)
    return S(f"Si $\\log_{{{b}}}x={e}$, ¿cuánto vale $x$?", f"${b ** e}$", [(f"${b * e}$", "multiplica"), (f"${e ** b}$", "intercambia"), (f"${b + e}$", "suma")], "", "M")


def l1_base(r):
    b, e = r.randint(2, 5), r.randint(2, 3)
    return S(f"Si $\\log_{{x}}{b ** e}={e}$, ¿cuánto vale $x$?", f"${b}$", [(f"${b ** e // e if (b ** e) % e == 0 else b * e}$", "divide o multiplica"), (f"${b ** e}$", "da el argumento"), (f"${e}$", "da el exponente")], "", "A")


PL_LOG = {
    1: {"sm": [l1_valor, l1_forma, l1_forma2, l1_falta, l1_base]},
    3: {"ej": [l3_e, l3_e2, l3_e3, l3_e4, l3_e5], "sm": [l3_frac, l3_raiz]},
    4: {"ej": [l4_e, l4_e5, l4_e6, l4_e2, l4_e3, l4_e4, l4_e7, l4_e8, l4_e9], "sm": [ls4, ls4b]},
    5: {"ej": [l5_e, l5_e6, l5_e2, l5_e3, l5_e4, l5_e5, l5_e7, l5_e8, l5_e9], "sm": [ls5, ls5b, ls5c, ls5d]},
    6: {"ej": [l6_e2, l6_e, l6_e3, l6_e4, l6_e5, l6_e6, l6_e7, l6_e8, l6_e9, l6_e10, l6_e11, l6_e12], "sm": [ls6, ls6b]},
    8: {"ej": [l8_e, l8_e2, l8_e3, l8_e4, l8_e5], "sm": [ls8, ls8b, ls8c]},
    9: {"sm": [ls9]},
    10: {"sm": [ls10, ls10b]},
    11: {"sm": [ls11]},
}

PLANTILLAS = PL_RAIZ
