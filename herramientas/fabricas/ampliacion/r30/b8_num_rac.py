"""Regla 30 · 8B-NUM-RAC (números racionales, 8° básico)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from fractions import Fraction as F

from util import S, num


def t(q):
    q = F(q)
    if q.denominator == 1:
        return str(q.numerator)
    return f"{'-' if q < 0 else ''}\\dfrac{{{abs(q.numerator)}}}{{{q.denominator}}}"


def fq(r):
    d = r.choice([3, 4, 5, 6, 7, 8, 9])
    n = r.randint(1, d - 1)
    q = F(n, d)
    return -q if q.denominator == d else None


def s1_decimal(r):
    q = r.choice([F(-1, 4), F(-3, 5), F(-7, 8), F(-1, 20), F(-9, 4)])
    return S(f"¿Qué número decimal es igual a ${t(q)}$?", f"${num(float(q))}$", [(f"${num(-float(q))}$", "olvida el signo"), (f"$-{q.denominator}{{,}}{abs(q.numerator)}$", "invierte numerador y denominador"), (f"$-{abs(q.numerator)}{{,}}{q.denominator}$", "junta los términos con una coma")],
             f"${abs(q.numerator)}:{q.denominator}={num(-float(q))}$, con signo negativo.", "B")


def s1_formas(r):
    q = fq(r)
    if q is None:
        return None
    n, d = abs(q.numerator), q.denominator
    return S(f"¿Cuál de las siguientes expresiones NO es igual a ${t(q)}$?", f"$\\dfrac{{-{n}}}{{-{d}}}$",
             [(f"$\\dfrac{{-{n}}}{{{d}}}$", "no reconoce el signo en el numerador"), (f"$\\dfrac{{{n}}}{{-{d}}}$", "no reconoce el signo en el denominador"), (f"$-\\dfrac{{{2 * n}}}{{{2 * d}}}$", "no reconoce la fracción equivalente")],
             "Dos signos negativos en la fracción dan un número positivo.", "M", "Argumentar")


def s1_situacion(r):
    m = r.choice([F(3, 4), F(1, 2), F(5, 2)])
    return S(f"Un buzo desciende ${t(m)}$ de metro bajo el nivel del mar. ¿Qué número representa su posición?", f"${t(-m)}$",
             [(f"${t(m)}$", "olvida el signo"), (f"${t(-1 / m)}$", "invierte la fracción"), (f"${num(-float(m) * 10)}$", "multiplica por diez")], "Bajo el nivel del mar es negativo.", "B", "Representar")


def s1_cual(r):
    return S("¿Cuál de los siguientes números es racional pero no entero?", "$-\\dfrac{7}{2}$", [("$-\\dfrac{8}{2}$", "no simplifica"), ("$-5$", "elige un entero"), ("$\\dfrac{0}{3}$", "no ve que es cero")],
             "$-\\dfrac{7}{2}=-3{,}5$ no es entero.", "M", "Argumentar") if r.random() < 2 else None


def s1_orden(r):
    a, b = r.choice([(F(-1, 2), F(-1, 3)), (F(-3, 4), F(-2, 3)), (F(-5, 6), F(-4, 5))])
    return S(f"¿Cuál es mayor, ${t(a)}$ o ${t(b)}$?", f"${t(max(a, b))}$", [(f"${t(min(a, b))}$", "compara como si fueran positivos"), ("Son iguales", "no compara"), ("No se pueden comparar", "cree que los negativos no se comparan")],
             "Entre negativos, es mayor el más cercano a cero.", "M", "Argumentar")


def s3_inv(r):
    q = fq(r)
    if q is None:
        return None
    return S(f"¿Cuál es el inverso multiplicativo de ${t(q)}$?", f"${t(1 / q)}$", [(f"${t(-1 / q)}$", "cambia el signo"), (f"${t(-q)}$", "da el opuesto"), (f"${t(q)}$", "repite el número")],
             f"${t(q)}\\cdot{t(1 / q)}=1$.", "B")


def s3_abs(r):
    q = fq(r)
    if q is None:
        return None
    return S(f"¿Cuál es el valor de $\\left|{t(q)}\\right|+{f'\\left({t(q)}\\right)' if q < 0 else t(q)}$?", "$0$", [(f"${t(2 * q)}$", "no aplica el valor absoluto"), (f"${t(-2 * q)}$", "cambia ambos signos"), (f"${t(1 / q)}$", "usa el inverso")],
             "El valor absoluto y el número negativo se anulan.", "M")


def s3_producto(r):
    q = fq(r)
    if q is None:
        return None
    return S(f"¿Cuál es el producto de ${t(q)}$ por su inverso multiplicativo?", "$1$", [("$-1$", "cambia el signo"), ("$0$", "confunde con el opuesto"), (f"${t(q * q)}$", "eleva al cuadrado")],
             "Un número por su inverso da $1$.", "B")


def s3_opuesto_inv(r):
    q = fq(r)
    if q is None:
        return None
    return S(f"¿Cuál es el opuesto del inverso de ${t(q)}$?", f"${t(-1 / q)}$", [(f"${t(1 / q)}$", "da solo el inverso"), (f"${t(-q)}$", "da solo el opuesto"), (f"${t(q)}$", "cree que se anulan")],
             "Primero el inverso, luego el opuesto.", "A")


def s7_comb(r):
    a, b, c = F(-1, 2), F(r.randint(1, 3), 4), F(-r.randint(1, 2), 3)
    return S(f"¿Cuál es el resultado de ${t(a)}+{t(b)}\\cdot\\left({t(c)}\\right)$?", f"${t(a + b * c)}$", [(f"${t((a + b) * c)}$", "suma antes de multiplicar"), (f"${t(a - b * c)}$", "se equivoca en el signo"), (f"${t(a + b + c)}$", "suma todo")],
             "La multiplicación va antes de la suma.", "M")


def s7_div(r):
    a, b = F(r.randint(1, 3), 4), F(-r.randint(1, 3), 2)
    return S(f"¿Cuál es el resultado de $1-{t(a)}:\\left({t(b)}\\right)$?", f"${t(1 - a / b)}$", [(f"${t((1 - a) / b)}$", "resta antes de dividir"), (f"${t(1 + a / b)}$", "se equivoca en el signo"), (f"${t(1 - a * b)}$", "multiplica")],
             "La división va antes de la resta.", "A")


def s7_parentesis(r):
    a, b, c = F(-1, 3), F(1, 2), F(-6)
    return S(f"¿Cuál es el resultado de $\\left({t(a)}+{t(b)}\\right)\\cdot({t(c)})$?", f"${t((a + b) * c)}$", [(f"${t(a + b * c)}$", "multiplica solo el segundo"), (f"${t(-(a + b) * c)}$", "olvida un signo"), (f"${t(a * c + b)}$", "multiplica solo el primero")],
             "Primero el paréntesis.", "M") if r.random() < 2 else None


def s7_potencia(r):
    q = F(-1, r.choice([2, 3]))
    return S(f"¿Cuál es el resultado de $\\left({t(q)}\\right)^2-{t(q)}$?", f"${t(q * q - q)}$", [(f"${t(-q * q - q)}$", "eleva con signo negativo"), (f"${t(q * q + q)}$", "suma el número"), (f"${t(2 * q - q)}$", "multiplica por 2 en vez de elevar")],
             "El cuadrado de un negativo es positivo.", "A")


PLANTILLAS = {
    1: {"sm": [s1_decimal, s1_situacion, s1_formas, s1_orden, s1_cual]},
    3: {"sm": [s3_inv, s3_producto, s3_abs, s3_opuesto_inv]},
    7: {"sm": [s7_comb, s7_parentesis, s7_div, s7_potencia]},
}
