"""Regla 30 · 1M-NUM-POT (potencias de base racional y exponente entero) y 1M-NUM-RAC (decimales)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from fractions import Fraction as F

from util import E, S, num


def t(q):
    q = F(q)
    if q.denominator == 1:
        return str(q.numerator)
    return f"{'-' if q < 0 else ''}\\dfrac{{{abs(q.numerator)}}}{{{q.denominator}}}"


def p(n):
    return f"({n})" if n < 0 else str(n)


# 01 · base entera
def e1_signo(r):
    b, e = -r.randint(2, 6), r.randint(2, 7)
    return E("Sin calcular, indica el signo de la potencia y justifica.", f"${p(b)}^{e}$", f"\\ro{{{'Positivo' if e % 2 == 0 else 'Negativo'}}}: exponente {'par' if e % 2 == 0 else 'impar'}.", "B", "Argumentar")


def e1_compara(r):
    b, e = r.randint(2, 5), r.choice([2, 4])
    return E("Calcula ambas expresiones y explica la diferencia.", f"$(-{b})^{e}$ y $-{b}^{e}$", f"${b ** e}$ y $-{b ** e}$: \\ro{{en la segunda el signo no está elevado}}.", "M", "Argumentar")


def e1_cubo(r):
    b = -r.randint(2, 9)
    return E("Calcula el cubo del número entero.", f"${p(b)}^3$", f"$\\ro{{{b ** 3}}}$", "B")


def e1_suma(r):
    a, b = r.randint(2, 4), r.randint(2, 4)
    return E("Calcula el valor de la expresión.", f"$(-{a})^2+(-{b})^3$", f"${a * a}+({-b ** 3})=\\ro{{{a * a - b ** 3}}}$", "M")


def e1_falta(r):
    b, e = -r.randint(2, 5), r.choice([3, 5])
    return E("Encuentra la base entera que falta.", f"$\\square^{e}={b ** e}$", f"$\\square=\\ro{{{b}}}$", "M", "Resolver problemas", "numero_que_falta")


def e1_expr(r):
    b = -r.randint(2, 4)
    return E("Calcula el valor de la expresión con potencias de base negativa.", f"${p(b)}^2\\cdot{p(b)}^3$", f"${b ** 2}\\cdot({b ** 3})=\\ro{{{b ** 5}}}$", "M")


def e1_menos1(r):
    n = r.randint(10, 50)
    return E("Calcula y explica.", f"$(-1)^{{{n}}}+(-1)^{{{n + 1}}}$", "Uno vale $1$ y el otro $-1$: \\ro{0}.", "A", "Argumentar")


def s1_signo(r):
    b, e = -r.randint(2, 6), r.randint(3, 7)
    return S(f"¿Qué signo tiene ${p(b)}^{e}$?", "Positivo" if e % 2 == 0 else "Negativo", [("Negativo" if e % 2 == 0 else "Positivo", "invierte la regla"), ("Depende de la base", "no usa el exponente"), ("No tiene signo", "confunde")],
             "Base negativa: exponente par da positivo; impar, negativo.", "B")


def s1_menos(r):
    b, e = r.randint(2, 5), r.choice([2, 4])
    return S(f"¿Cuál es el valor de $-{b}^{e}$?", f"$-{b ** e}$", [(f"${b ** e}$", "eleva también el signo"), (f"$-{b * e}$", "multiplica base por exponente"), (f"${-b}^{e}$" if False else f"${(b * e)}$", "multiplica sin signo")],
             "El signo no está elevado.", "M")


def s1_suma(r):
    a, b = r.randint(2, 4), r.randint(2, 4)
    return S(f"¿Cuál es el valor de $(-{a})^2+(-{b})^3$?", f"${a * a - b ** 3}$", [(f"${a * a + b ** 3}$", "olvida el signo del cubo"), (f"${-a * a - b ** 3}$", "pone negativo el cuadrado"), (f"${-2 * a - 3 * b}$", "multiplica por el exponente")],
             "", "M")


def s1_falta(r):
    b = -r.randint(2, 5)
    return S(f"¿Qué número cumple $x^3={b ** 3}$?", f"${b}$", [(f"${-b}$", "olvida el signo"), (f"${b ** 3 // 3}$", "divide por 3"), ("No existe", "cree que no hay cubos negativos")], "El cubo de un negativo es negativo.", "M")


# 02 · base racional
def s2_valor(r):
    q = F(-r.randint(1, 3), r.randint(2, 5))
    if q.denominator == 1:
        return None
    e = r.choice([2, 3])
    return S(f"¿Cuál es el valor de $\\left({t(q)}\\right)^{e}$?", f"${t(q ** e)}$", [(f"${t(-(q ** e))}$", "se equivoca en el signo"), (f"${t(F(q.numerator ** e, q.denominator))}$", "eleva solo el numerador"), (f"${t(q * e)}$", "multiplica por el exponente")],
             "Se elevan numerador y denominador.", "M")


def s2_compara(r):
    q = F(r.randint(1, 3), r.randint(4, 7))
    return S(f"Si ${t(q)}$ se eleva al cuadrado, ¿cómo es el resultado comparado con ${t(q)}$?", "Menor", [("Mayor", "cree que elevar siempre agranda"), ("Igual", "no calcula"), ("Negativo", "confunde el signo")],
             f"${t(q * q)}<{t(q)}$: una fracción entre $0$ y $1$ disminuye al elevarla.", "A", "Argumentar")


def s2_area(r):
    q = F(r.randint(1, 4), r.randint(5, 9))
    return S(f"¿Cuál es el área de un cuadrado de lado ${t(q)}$ m?", f"${t(q * q)}$ m$^2$", [(f"${t(2 * q)}$ m$^2$", "multiplica por 2"), (f"${t(4 * q)}$ m$^2$", "calcula el perímetro"), (f"$\\dfrac{{{q.numerator ** 2}}}{{{q.denominator}}}$ m$^2$", "eleva solo el numerador")],
             "", "B", "Modelar")


def s2_neg(r):
    q = F(-1, r.randint(2, 4))
    return S(f"¿Cuál es el valor de $-\\left({t(-q)}\\right)^2$?", f"${t(-(q * q))}$", [(f"${t(q * q)}$", "eleva también el signo"), (f"${t(2 * q)}$", "multiplica por 2"), (f"${t(q)}$", "no eleva")],
             "El signo menos queda fuera.", "A")


def s2_cubo(r):
    q = F(r.randint(1, 3), r.choice([2, 3, 4]))
    if q.denominator == 1:
        return None
    return S(f"¿Cuál es el volumen de un cubo de arista ${t(q)}$ cm?", f"${t(q ** 3)}$ cm$^3$", [(f"${t(3 * q)}$ cm$^3$", "multiplica por 3"), (f"${t(q * q)}$ cm$^3$", "eleva al cuadrado"), (f"$\\dfrac{{{q.numerator ** 3}}}{{{q.denominator}}}$ cm$^3$", "eleva solo el numerador")],
             "", "M", "Modelar")


def s2_mayor(r):
    return S("¿Cuál de las siguientes potencias es mayor que $1$?", "$\\left(\\dfrac{3}{2}\\right)^2$", [("$\\left(\\dfrac{2}{3}\\right)^2$", "no compara con 1"), ("$\\left(\\dfrac{1}{2}\\right)^3$", "elige el mayor exponente"), ("$\\left(-\\dfrac{1}{2}\\right)^2$", "cree que el signo agranda")],
             "Base mayor que $1$.", "M", "Argumentar") if r.random() < 2 else None


def s2_falta(r):
    q = F(r.randint(1, 3), r.randint(4, 7))
    return S(f"¿Qué fracción elevada al cuadrado da ${t(q * q)}$?", f"${t(q)}$", [(f"${t(q * q * 2)}$" if (q * q * 2) < 1 else f"${t(q / 2)}$", "divide o multiplica por 2"), (f"$\\dfrac{{{q.numerator}}}{{{q.denominator ** 2}}}$", "saca raíz solo del numerador"), (f"${t(1 / q)}$", "invierte")],
             "", "M")


# 03 · base decimal
def e3_valor(r):
    d, e = r.choice([0.3, 0.5, 1.2, 0.04, 2.5, 0.1]), r.choice([2, 3])
    return E("Calcula la potencia de base decimal.", f"${num(d)}^{e}$", f"$\\ro{{{num(round(d ** e, 8))}}}$", "B")


def e3_fraccion(r):
    d = r.choice([0.5, 0.2, 0.25, 0.4])
    e = r.choice([2, 3])
    q = F(d).limit_denominator(100)
    return E("Escribe la base como fracción y calcula la potencia.", f"${num(d)}^{e}$", f"$\\left({t(q)}\\right)^{e}=\\ro{{{t(q ** e)}}}$", "M", "Representar")


def e3_cifras(r):
    d, e = r.choice([0.3, 0.02, 0.15]), r.choice([2, 3])
    dec = len(str(d).split('.')[1]) * e
    return E("Indica cuántas cifras decimales tiene el resultado sin calcularlo y luego verifica.", f"${num(d)}^{e}$", f"\\ro{{{dec} cifras}}: ${num(round(d ** e, 8))}$", "M", "Argumentar")


def e3_area(r):
    l = r.choice([1.5, 2.5, 0.8, 1.2])
    return E("Calcula el área del cuadrado.", f"Lado ${num(l)}$ m", f"${num(l)}^2=\\ro{{{num(round(l * l, 4))}}}$ m$^2$", "B", "Modelar", "problema_rutinario")


def e3_compara(r):
    d = r.choice([0.5, 0.8, 0.3])
    return E("Compara las potencias y explica por qué una base menor que $1$ disminuye al elevarla.", f"${num(d)}^2$ y ${num(d)}^3$", f"${num(round(d * d, 4))}>{num(round(d ** 3, 4))}$: \\ro{{cada factor menor que $1$ achica}}.", "A", "Argumentar")


def e3_neg(r):
    d = r.choice([0.2, 0.5, 0.1])
    return E("Calcula la potencia de base decimal negativa.", f"$(-{num(d)})^3$", f"$\\ro{{-{num(round(d ** 3, 6))}}}$", "M")


def e3_vol(r):
    a = r.choice([0.5, 1.5, 0.2])
    return E("Calcula el volumen del cubo.", f"Arista ${num(a)}$ m", f"$\\ro{{{num(round(a ** 3, 6))}}}$ m$^3$", "M", "Modelar", "problema_rutinario")


def e3_error(r):
    return E("Revisa el cálculo y corrígelo.", "Martina escribió $0{,}3^2=0{,}9$.", "$0{,}3\\cdot0{,}3=\\ro{0{,}09}$: multiplicó $0{,}3$ por $3$.", "M", "Argumentar", "detecta_el_error") if r.random() < 2 else None


def e3_porc(r):
    return E("Calcula y expresa como porcentaje.", "$0{,}5^2$", "$0{,}25=\\ro{25\\%}$", "B", "Representar") if r.random() < 2 else None


def s3_valor(r):
    d = r.choice([0.3, 0.5, 0.04, 0.2])
    return S(f"¿Cuál es el valor de ${num(d)}^2$?", f"${num(round(d * d, 6))}$", [(f"${num(round(d * 2, 4))}$", "multiplica por 2"), (f"${num(round(d * d * 10, 6))}$", "corre mal la coma"), (f"${num(round(d * d / 10, 6))}$", "agrega un cero de más")],
             f"${num(d)}\\cdot{num(d)}$.", "B")


def s3_area(r):
    l = r.choice([1.5, 2.5, 0.8])
    return S(f"¿Cuál es el área de un cuadrado de ${num(l)}$ m de lado?", f"${num(round(l * l, 4))}$ m$^2$", [(f"${num(2 * l)}$ m$^2$", "multiplica por 2"), (f"${num(4 * l)}$ m$^2$", "calcula el perímetro"), (f"${num(round(l * l / 10, 4))}$ m$^2$", "corre mal la coma")],
             "", "B", "Modelar")


def s3_neg(r):
    d = r.choice([0.2, 0.5])
    return S(f"¿Cuál es el valor de $(-{num(d)})^3$?", f"$-{num(round(d ** 3, 6))}$", [(f"${num(round(d ** 3, 6))}$", "olvida el signo"), (f"$-{num(round(3 * d, 4))}$", "multiplica por 3"), (f"$-{num(round(d * d, 4))}$", "eleva al cuadrado")],
             "", "M")


def s3_compara(r):
    return S("¿Cuál es mayor, $0{,}5^2$ o $0{,}5^3$?", "$0{,}5^2$", [("$0{,}5^3$", "cree que mayor exponente da mayor valor"), ("Son iguales", "no calcula"), ("No se puede saber", "no compara")],
             "$0{,}25>0{,}125$.", "M", "Argumentar") if r.random() < 2 else None


def s3_cifras(r):
    return S("¿Cuántas cifras decimales tiene $0{,}02^3$?", "$6$", [("$3$", "cuenta una cifra por factor"), ("$2$", "cuenta las de la base"), ("$5$", "cuenta mal")], "$0{,}000008$.", "A") if r.random() < 2 else None


# 04 · exponente cero
def e4_expr(r):
    a, b = r.randint(2, 9), r.randint(2, 9)
    return E("Calcula el valor de la expresión con exponente cero.", f"${a}^0+(-{b})^0-{a}\\cdot{b}^0$", f"$1+1-{a}=\\ro{{{2 - a}}}$", "M")


def e4_porque(r):
    b, e = r.randint(2, 9), r.randint(2, 6)
    return E("Usa la división de potencias de igual base para justificar el valor de la potencia.", f"${b}^{e}:{b}^{e}$", f"${b}^{{{e}-{e}}}={b}^0$ y también vale $1$: $\\ro{{{b}^0=1}}$.", "A", "Argumentar")


def e4_frac(r):
    q = F(r.randint(2, 9), r.randint(10, 15))
    return E("Calcula la potencia con exponente cero de la fracción.", f"$\\left({t(q)}\\right)^0$", "$\\ro{1}$", "B")


def e4_signo(r):
    b = r.randint(2, 9)
    return E("Calcula ambas expresiones y explica la diferencia.", f"$(-{b})^0$ y $-{b}^0$", "$1$ y $-1$: \\ro{en la segunda el signo no está elevado}.", "M", "Argumentar")


def e4_suma(r):
    n = r.randint(3, 8)
    return E("Calcula la suma de las potencias.", " + ".join(f"${k}^0$" for k in range(2, 2 + n)), f"$\\ro{{{n}}}$", "B")


def e4_cero(r):
    return E("Explica por qué la expresión $0^0$ no se define en este nivel.", "$0^0$", "La regla $a^0=1$ exige $a\\neq0$: \\ro{no se define}.", "A", "Argumentar") if r.random() < 2 else None


def e4_decimal(r):
    d = r.choice([0.5, 1.25, 3.7])
    return E("Calcula la potencia.", f"$({num(d)})^0+{num(d)}^1$", f"$1+{num(d)}=\\ro{{{num(1 + d)}}}$", "B")


def e4_error(r):
    return E("Revisa el cálculo y corrígelo.", "Vicente escribió $5^0=0$.", "Todo número distinto de cero elevado a $0$ vale $\\ro{1}$.", "M", "Argumentar", "detecta_el_error") if r.random() < 2 else None


def s4_expr(r):
    a, b = r.randint(2, 9), r.randint(2, 9)
    return S(f"¿Cuál es el valor de ${a}^0+(-{b})^0$?", "$2$", [("$0$", "cree que $a^0=0$"), (f"${a - b}$", "deja las bases"), ("$1$", "cree que el negativo da $0$")], "Cada potencia vale $1$.", "B")


def s4_signo(r):
    b = r.randint(2, 9)
    return S(f"¿Cuál es el valor de $-{b}^0$?", "$-1$", [("$1$", "eleva el signo"), ("$0$", "cree que da cero"), (f"$-{b}$", "no aplica el exponente")], "El signo queda fuera.", "M")


def s4_porque(r):
    return S("¿Qué justifica que $7^0=1$?", "$\\dfrac{7^3}{7^3}=7^{0}$ y también vale $1$", [("$7\\cdot0=0$", "multiplica"), ("$7-7=0$", "resta"), ("El cero no cambia los números", "da una razón falsa")],
             "", "A", "Argumentar") if r.random() < 2 else None


def s4_mult(r):
    a, b = r.randint(2, 9), r.randint(2, 9)
    return S(f"¿Cuál es el valor de ${a}\\cdot{b}^0$?", f"${a}$", [("$0$", "cree que $b^0=0$"), (f"${a * b}$", "ignora el exponente"), ("$1$", "eleva todo a cero")], "", "B")


def s4_frac(r):
    return S("¿Cuál es el valor de $\\left(-\\dfrac{3}{4}\\right)^0$?", "$1$", [("$-1$", "conserva el signo"), ("$0$", "cree que da cero"), ("$-\\dfrac{3}{4}$", "no aplica el exponente")], "", "B") if r.random() < 2 else None


def s4_suma(r):
    return S("¿Cuál es el valor de $10^0+10^1+10^2$?", "$111$", [("$110$", "cree que $10^0=0$"), ("$120$", "suma 10 por cada término"), ("$3$", "suma los exponentes")], "$1+10+100$.", "M") if r.random() < 2 else None


# 06-07 · multiplicación y división
def s6_valor(r):
    b, a, c = r.randint(2, 3), r.randint(4, 6), -r.randint(1, 3)
    return S(f"¿Cuál es el valor de ${b}^{{{a}}}\\cdot{b}^{{{c}}}$?", f"${b ** (a + c)}$", [(f"${b}^{{{a * c}}}$", "multiplica los exponentes"), (f"${b ** (a - c)}$", "resta los exponentes"), (f"${(b * b) ** (a + c)}$", "multiplica las bases")],
             f"${b}^{{{a + c}}}$.", "M")


def s6_falta(r):
    b, a, c = r.randint(2, 9), r.randint(3, 7), r.randint(2, 5)
    return S(f"¿Qué exponente falta en ${b}^{{{a}}}\\cdot{b}^{{\\square}}={b}^{{{a + c}}}$?", f"${c}$", [(f"${a + c}$", "repite el resultado"), (f"${a * c}$", "multiplica"), (f"${a + 2 * c}$", "suma de más")], "", "M")


def s6_neg(r):
    a = r.randint(2, 5)
    return S(f"¿Cuál es el resultado de $x^{{{a}}}\\cdot x^{{-{a}}}$?", "$1$", [("$0$", "resta los valores"), (f"$x^{{{2 * a}}}$", "suma sin signo"), (f"$x^{{-{a * a}}}$", "multiplica exponentes")], "$x^0=1$.", "A")


def s6_tres(r):
    a, b, c = r.randint(2, 6), -r.randint(1, 4), r.randint(1, 4)
    return S(f"¿Cuál es el resultado de $a^{{{a}}}\\cdot a^{{{b}}}\\cdot a^{{{c}}}$?", f"$a^{{{a + b + c}}}$", [(f"$a^{{{a * b * c}}}$", "multiplica los exponentes"), (f"$a^{{{a - b + c}}}$", "cambia un signo"), (f"$3a^{{{a + b + c}}}$", "suma las bases")],
             "Se suman los exponentes.", "M")


def s6_error(r):
    return S("¿En cuál igualdad se aplicó correctamente la multiplicación de potencias?", "$2^3\\cdot2^{-1}=2^2$", [("$2^3\\cdot2^{-1}=2^{-3}$", "multiplica exponentes"), ("$2^3\\cdot2^{-1}=4^2$", "multiplica las bases"), ("$2^3\\cdot2^{-1}=2^4$", "ignora el signo")],
             "$3+(-1)=2$.", "M", "Argumentar") if r.random() < 2 else None


def e7_frac(r):
    b, a, c = r.randint(2, 5), r.randint(1, 3), r.randint(4, 6)
    return E("Calcula la división de potencias; el resultado tiene exponente negativo.", f"${b}^{{{a}}}:{b}^{{{c}}}$", f"${b}^{{{a - c}}}=\\ro{{{t(F(1, b ** (c - a)))}}}$", "M")


def e7_expr(r):
    b = r.randint(2, 4)
    return E("Simplifica y calcula.", f"$\\dfrac{{{b}^5\\cdot{b}^{{-2}}}}{{{b}^2}}$", f"${b}^{{1}}=\\ro{{{b}}}$", "A")


def e7_error(r):
    return E("Revisa el cálculo y corrígelo.", "Isidora escribió $3^6:3^2=3^3$.", "Dividió los exponentes: se restan, $\\ro{3^4}$.", "M", "Argumentar", "detecta_el_error") if r.random() < 2 else None


def e7_contexto(r):
    a, b = r.randint(8, 12), r.randint(3, 5)
    return E("Resuelve con división de potencias.", f"Un disco de $2^{{{a}}}$ MB se divide en archivos de $2^{{{b}}}$ MB. ¿Cuántos archivos son?", f"$2^{{{a - b}}}=\\ro{{{2 ** (a - b)}}}$", "M", "Modelar", "problema_rutinario")


def e7_neg(r):
    b, a, c = r.randint(2, 5), -r.randint(1, 3), r.randint(1, 3)
    return E("Calcula la división de potencias con exponentes enteros.", f"${b}^{{{a}}}:{b}^{{{c}}}$", f"${b}^{{{a - c}}}=\\ro{{{t(F(1, b ** (c - a)))}}}$", "A")


def s7_frac(r):
    b, a, c = r.randint(2, 5), r.randint(1, 3), r.randint(4, 6)
    return S(f"¿Cuál es el valor de ${b}^{{{a}}}:{b}^{{{c}}}$?", f"${t(F(1, b ** (c - a)))}$", [(f"${b ** (c - a)}$", "resta al revés"), (f"$-{b ** (c - a)}$", "cree que el exponente negativo da negativo"), (f"${t(F(a, c))}$", "divide los exponentes")],
             "", "M")


def s7_contexto(r):
    a, b = r.randint(8, 12), r.randint(3, 5)
    return S(f"Un archivo de $2^{{{a}}}$ KB se divide en partes de $2^{{{b}}}$ KB. ¿Cuántas partes son?", f"$2^{{{a - b}}}$", [(f"$2^{{{a + b}}}$", "suma"), (f"$1^{{{a - b}}}$", "divide las bases"), (f"$2^{{{a // b}}}$" if a // b != a - b else f"$2^{{{a * b}}}$", "divide los exponentes")],
             "", "M", "Modelar")


def s7_neg(r):
    return S("¿Cuál es el resultado de $5^{-2}:5^{-3}$?", "$5$", [("$5^{-5}$", "suma los exponentes"), ("$5^{-1}$", "resta al revés"), ("$5^6$", "multiplica los exponentes")], "$-2-(-3)=1$.", "A") if r.random() < 2 else None


# 10 · notación científica
def s10_peq(r):
    a, e = r.choice([3.2, 4.5, 7.1, 1.8]), r.randint(3, 7)
    n = a * 10 ** (-e)
    return S(f"¿Cómo se escribe ${num(round(n, 12))}$ en notación científica?", f"${num(a)}\\cdot10^{{-{e}}}$", [(f"${num(a)}\\cdot10^{{{e}}}$", "olvida el signo del exponente"), (f"${num(a)}\\cdot10^{{-{e - 1}}}$", "cuenta un lugar menos"), (f"${num(a * 10)}\\cdot10^{{-{e + 1}}}$", "deja el coeficiente mayor que 10")],
             "Se corre la coma hasta la primera cifra no nula.", "M")


def s10_prod(r):
    a, b, e, f = r.randint(2, 4), r.randint(2, 3), r.randint(2, 6), -r.randint(1, 5)
    return S(f"¿Cuál es el resultado de $({a}\\cdot10^{{{e}}})\\cdot({b}\\cdot10^{{{f}}})$?", f"${a * b}\\cdot10^{{{e + f}}}$", [(f"${a * b}\\cdot10^{{{e * f}}}$", "multiplica exponentes"), (f"${a + b}\\cdot10^{{{e + f}}}$", "suma coeficientes"), (f"${a * b}\\cdot10^{{{e - f}}}$", "resta exponentes")],
             "", "M")


def s10_compara(r):
    return S("¿Cuál de los siguientes números es el menor?", "$5\\cdot10^{-4}$", [("$2\\cdot10^{-3}$", "compara solo coeficientes"), ("$9\\cdot10^{-4}$", "compara mal coeficientes"), ("$1\\cdot10^{-2}$", "cree que menor coeficiente es menor")],
             "Manda el exponente más negativo.", "A", "Argumentar") if r.random() < 2 else None


def s10_estandar(r):
    a, e = r.choice([2.5, 6.02, 1.4]), r.randint(3, 5)
    return S(f"¿Cuál es la forma estándar de ${num(a)}\\cdot10^{{-{e}}}$?", f"${num(round(a * 10 ** (-e), 10))}$", [(f"${num(round(a * 10 ** (-e + 1), 10))}$", "corre un lugar menos"), (f"${num(round(a * 10 ** e))}$", "ignora el signo"), (f"${num(round(a * 10 ** (-e - 1), 12))}$", "corre un lugar más")],
             "", "M")


# 13 · problemas
def e13_doblar(r):
    n = r.randint(4, 8)
    return E("Resuelve usando potencias.", f"Una hoja de $0{{,}}1$ mm se dobla por la mitad ${n}$ veces. ¿Qué grosor tiene el doblez?", f"$0{{,}}1\\cdot2^{{{n}}}=\\ro{{{num(round(0.1 * 2 ** n, 2))}}}$ mm", "M", "Modelar", "problema_rutinario")


def e13_bact(r):
    c, h = r.choice([(100, 5), (50, 6), (200, 4)])
    return E("Resuelve usando potencias de base $2$.", f"Una colonia de ${c}$ bacterias se duplica cada hora. ¿Cuántas hay después de ${h}$ horas?", f"${c}\\cdot2^{h}=\\ro{{{num(c * 2 ** h)}}}$", "M", "Modelar", "problema_rutinario")


def e13_mitad(r):
    c, h = r.choice([(6400, 4), (3200, 5), (1000, 3)])
    return E("Resuelve usando potencias de base $\\dfrac{1}{2}$.", f"Una sustancia de ${num(c)}$ mg se reduce a la mitad cada día. ¿Cuánto queda después de ${h}$ días?", f"${num(c)}\\cdot\\left(\\dfrac{{1}}{{2}}\\right)^{h}=\\ro{{{num(c / 2 ** h)}}}$ mg", "M", "Modelar", "problema_rutinario")


def e13_cadena(r):
    n = r.randint(4, 6)
    return E("Resuelve usando potencias.", f"Un mensaje se envía a $3$ personas, cada una lo reenvía a otras $3$, y así ${n}$ veces. ¿Cuántas personas lo reciben en la última ronda?", f"$3^{n}=\\ro{{{3 ** n}}}$", "M", "Modelar", "problema_rutinario")


def e13_memoria(r):
    a, b = r.choice([(30, 20), (40, 30), (20, 10)])
    return E("Resuelve dividiendo potencias de base $2$.", f"Un disco de $2^{{{a}}}$ bytes guarda archivos de $2^{{{b}}}$ bytes. ¿Cuántos archivos caben?", f"$2^{{{a - b}}}=\\ro{{{num(2 ** (a - b))}}}$", "A", "Modelar", "problema_no_rutinario")


def e13_distancia(r):
    return E("Resuelve con notación científica.", "La luz recorre $3\\cdot10^5$ km por segundo. ¿Cuántos km recorre en $5\\cdot10^2$ segundos?", "$15\\cdot10^7=\\ro{1{,}5\\cdot10^8}$ km", "A", "Modelar", "problema_no_rutinario") if r.random() < 2 else None


def e13_cuadrado(r):
    n = r.randint(3, 5)
    return E("Resuelve usando potencias.", f"Un cuadrado de papel se corta en $4$ cuadrados iguales, y cada uno de nuevo en $4$, ${n}$ veces. ¿Cuántos cuadrados hay al final?", f"$4^{n}=\\ro{{{4 ** n}}}$", "M", "Modelar", "problema_rutinario")


def s13_bact(r):
    c, h = r.choice([(100, 5), (50, 6), (200, 4)])
    return S(f"Una colonia de ${c}$ bacterias se duplica cada hora. ¿Cuántas hay después de ${h}$ horas?", f"${num(c * 2 ** h)}$", [(f"${num(c * 2 * h)}$", "multiplica por $2h$"), (f"${num(c + 2 ** h)}$", "suma"), (f"${num(c * 2 ** (h - 1))}$", "cuenta una hora menos")],
             f"${c}\\cdot2^{h}$.", "M", "Modelar")


def s13_mitad(r):
    c, h = r.choice([(6400, 4), (3200, 5)])
    return S(f"Una muestra de ${num(c)}$ g se reduce a la mitad cada año. ¿Cuánto queda después de ${h}$ años?", f"${num(c // 2 ** h)}$ g", [(f"${num(c // (2 * h))}$ g", "divide por $2h$"), (f"${num(c - 2 ** h)}$ g", "resta"), (f"${num(c // 2 ** (h - 1))}$ g", "cuenta un año menos")],
             "", "M", "Modelar")


def s13_doblar(r):
    n = r.randint(4, 7)
    return S(f"Una hoja se dobla por la mitad ${n}$ veces. ¿Cuántas capas hay?", f"${2 ** n}$", [(f"${2 * n}$", "multiplica por 2"), (f"${n ** 2}$", "eleva al revés"), (f"${2 ** (n - 1)}$", "cuenta un doblez menos")], "", "B", "Modelar")


def s13_cadena(r):
    n = r.randint(4, 6)
    return S(f"Un mensaje se reenvía a $3$ personas en cada ronda. ¿Cuántas lo reciben en la ronda ${n}$?", f"${3 ** n}$", [(f"${3 * n}$", "multiplica"), (f"${n ** 3}$", "intercambia base y exponente"), (f"${3 ** (n - 1)}$", "cuenta una ronda menos")], "", "M", "Modelar")


def s13_luz(r):
    return S("La luz recorre $3\\cdot10^5$ km/s. ¿Cuántos km recorre en $2\\cdot10^3$ s?", "$6\\cdot10^8$", [("$6\\cdot10^{15}$", "multiplica exponentes"), ("$5\\cdot10^8$", "suma coeficientes"), ("$6\\cdot10^2$", "resta exponentes")], "", "A", "Modelar") if r.random() < 2 else None


# 1M-NUM-RAC
def e4_periodo(r):
    q = r.choice([F(1, 3), F(2, 9), F(5, 11), F(1, 6), F(7, 12), F(4, 15)])
    d = f"{float(q):.6f}"
    return E("Escribe la fracción como decimal e indica si es periódico o semiperiódico.", f"${t(q)}$", f"$\\ro{{{num(round(float(q), 4))}\\dots}}$: " + ("periódico." if q.denominator in (3, 9, 11) else "semiperiódico."), "M")


def e4_clasifica(r):
    q = r.choice([F(3, 8), F(5, 12), F(7, 9), F(9, 20), F(2, 7)])
    tipo = "finito" if all(p_ in (2, 5) for p_ in [d for d in range(2, q.denominator + 1) if q.denominator % d == 0 and all(d % k for k in range(2, d))]) else "infinito periódico"
    return E("Sin dividir, decide si la expresión decimal es finita o infinita observando el denominador.", f"${t(q)}$", f"\\ro{{{tipo.capitalize()}}}: depende de los factores primos del denominador.", "A", "Argumentar")


def s4_tipo(r):
    q = r.choice([F(5, 12), F(1, 6), F(7, 15)])
    return S(f"¿Qué tipo de expresión decimal tiene ${t(q)}$?", "Infinita semiperiódica", [("Finita", "no revisa el denominador"), ("Infinita periódica pura", "no ve el anteperiodo"), ("Irracional", "confunde con irracional")],
             "El denominador tiene factores $2$ o $5$ y otros.", "M")


def s4_periodo(r):
    return S("¿Cuál es el período de $\\dfrac{5}{11}$?", "$45$", [("$5$", "toma el numerador"), ("$11$", "toma el denominador"), ("$4$", "toma solo una cifra")], "$0{,}\\overline{45}$.", "M") if r.random() < 2 else None


def s4_finito(r):
    return S("¿Cuál de las siguientes fracciones tiene expresión decimal finita?", "$\\dfrac{7}{40}$", [("$\\dfrac{7}{30}$", "no ve el factor 3 de 30"), ("$\\dfrac{1}{3}$", "no revisa el denominador"), ("$\\dfrac{5}{12}$", "no ve el factor 3 de 12")],
             "$40=2^3\\cdot5$.", "A", "Argumentar") if r.random() < 2 else None


def s4_div(r):
    q = r.choice([F(2, 9), F(4, 11), F(1, 7)])
    return S(f"¿Cuál es la expresión decimal de ${t(q)}$?", {F(2, 9): "$0{,}\\overline{2}$", F(4, 11): "$0{,}\\overline{36}$", F(1, 7): "$0{,}\\overline{142857}$"}[q],
             [("$0{,}" + str(q.numerator) + str(q.denominator) + "$", "junta numerador y denominador"), ("$0{,}" + str(q.denominator) + "$", "usa el denominador"), ("$" + num(round(float(q), 2)) + "$", "trunca sin período")],
             "", "M")


def s6_suma(r):
    return S("¿Cuál es el resultado de $0{,}\\overline{3}+0{,}\\overline{6}$?", "$1$", [("$0{,}\\overline{9}$" if False else "$0{,}9$", "suma solo una cifra"), ("$0{,}\\overline{36}$", "junta los períodos"), ("$1{,}\\overline{1}$", "lleva mal la reserva")],
             "$\\dfrac{1}{3}+\\dfrac{2}{3}=1$.", "M") if r.random() < 2 else None


def s6_frac(r):
    return S("¿Qué fracción es $0{,}\\overline{12}$?", "$\\dfrac{4}{33}$", [("$\\dfrac{12}{100}$", "lo trata como finito"), ("$\\dfrac{12}{90}$", "usa un solo 9"), ("$\\dfrac{1}{12}$", "invierte")], "$\\dfrac{12}{99}=\\dfrac{4}{33}$.", "A") if r.random() < 2 else None


PLANTILLAS = {
    1: {"ej": [e1_cubo, e1_signo, e1_compara, e1_suma, e1_falta, e1_expr, e1_menos1], "sm": [s1_signo, s1_menos, s1_suma, s1_falta]},
    2: {"sm": [s2_area, s2_valor, s2_cubo, s2_compara, s2_neg, s2_mayor, s2_falta]},
    3: {"ej": [e3_valor, e3_area, e3_fraccion, e3_neg, e3_vol, e3_cifras, e3_compara, e3_error, e3_porc], "sm": [s3_valor, s3_area, s3_neg, s3_compara, s3_cifras]},
    4: {"ej": [e4_frac, e4_suma, e4_decimal, e4_expr, e4_signo, e4_porque, e4_cero, e4_error], "sm": [s4_mult, s4_expr, s4_signo, s4_frac, s4_suma, s4_porque]},
    6: {"sm": [s6_valor, s6_falta, s6_tres, s6_neg, s6_error]},
    7: {"ej": [e7_frac, e7_contexto, e7_expr, e7_neg, e7_error], "sm": [s7_frac, s7_contexto, s7_neg]},
    10: {"sm": [s10_peq, s10_estandar, s10_prod, s10_compara]},
    13: {"ej": [e13_doblar, e13_bact, e13_mitad, e13_cadena, e13_cuadrado, e13_memoria, e13_distancia], "sm": [s13_doblar, s13_bact, s13_mitad, s13_cadena, s13_luz]},
}
