"""Regla 30 · 8B-NUM-ENT (multiplicación y división de enteros, 8° básico) y 8B-NUM-RAC (racionales)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from fractions import Fraction as F

from util import E, S


def p(n):
    return f"({n})" if n < 0 else str(n)


def neg(r, a=2, b=9):
    return -r.randint(a, b)


# 02 · negativo por negativo
def e2_patron(r):
    a = neg(r)
    return E("Completa el patrón multiplicando por números que disminuyen y explica qué ocurre con el signo.", f"${p(a)}\\cdot2,\\ {p(a)}\\cdot1,\\ {p(a)}\\cdot0,\\ {p(a)}\\cdot(-1),\\ {p(a)}\\cdot(-2)$",
             f"$\\ro{{{2 * a},\\ {a},\\ 0,\\ {-a},\\ {-2 * a}}}$: cada vez aumenta en ${-a}$, por eso se vuelven positivos.", "M", "Argumentar")


def e2_deuda(r):
    d, k = r.randint(2, 9) * 1000, r.randint(2, 6)
    return E("Interpreta la multiplicación en el contexto de las deudas y calcula.", f"Quitar ${k}$ deudas de $\\${d // 1000}{{.}}000$ cada una: $(-{k})\\cdot(-{d // 1000}{{.}}000)$",
             f"Quitar deudas aumenta el saldo: $\\ro{{+{k * d // 1000}{{.}}000}}$.", "A", "Argumentar")


def e2_video(r):
    v, t = r.randint(2, 6), r.randint(2, 5)
    return E("Interpreta la situación como producto de enteros y calcula la posición.", f"Un auto avanza hacia el oeste (negativo) a ${v}$ km/min. ¿Dónde estaba hace ${t}$ minutos respecto del punto actual?",
             f"$(-{v})\\cdot(-{t})=\\ro{{+{v * t}}}$ km: estaba ${v * t}$ km al este.", "A", "Modelar", "problema_no_rutinario")


def e2_regla(r):
    a, b = neg(r), neg(r)
    return E("Calcula el producto y explica la regla de los signos que usaste.", f"${p(a)}\\cdot{p(b)}$", f"$\\ro{{{a * b}}}$: negativo por negativo es positivo.", "B", "Argumentar")


def e2_compara(r):
    a, b = r.randint(2, 9), r.randint(2, 9)
    return E("Calcula ambos productos y explica por qué tienen el mismo valor.", f"${a}\\cdot{b}$ y $(-{a})\\cdot(-{b})$", f"Ambos valen $\\ro{{{a * b}}}$: cambiar el signo de los dos factores no cambia el producto.", "M", "Argumentar")


def e2_tabla(r):
    a = neg(r)
    return E("Completa la tabla de multiplicar del número negativo.", f"${p(a)}\\cdot x$ para $x=-3,\\ -2,\\ -1,\\ 0,\\ 1$", f"$\\ro{{{-3 * a},\\ {-2 * a},\\ {-a},\\ 0,\\ {a}}}$", "B", "Representar", "representacion")


def s2_patron(r):
    a = neg(r)
    return S(f"En el patrón ${p(a)}\\cdot1={a}$, ${p(a)}\\cdot0=0$, ${p(a)}\\cdot(-1)=\\square$, ¿qué número va en el recuadro?", f"${-a}$",
             [(f"${a}$", "repite el signo negativo"), (f"${a - 1}$", "resta 1"), ("$0$", "repite el anterior")], f"Cada paso aumenta en ${-a}$.", "M", "Argumentar")


def s2_deuda(r):
    k, d = r.randint(2, 6), r.randint(2, 9)
    return S(f"Si se eliminan ${k}$ deudas de ${d}$ mil pesos cada una, ¿cómo cambia el saldo?", f"Aumenta en ${k * d}$ mil",
             [(f"Disminuye en ${k * d}$ mil", "aplica mal la regla de los signos"), (f"Aumenta en ${k + d}$ mil", "suma en vez de multiplicar"), ("No cambia", "cree que quitar deudas no afecta")],
             f"$(-{k})\\cdot(-{d})=+{k * d}$.", "A", "Modelar")


def s2_igual(r):
    a, b = r.randint(2, 9), r.randint(2, 9)
    return S(f"¿Qué producto es igual a ${a}\\cdot{b}$?", f"$(-{a})\\cdot(-{b})$", [(f"$(-{a})\\cdot{b}$", "cambia solo el signo del primer factor"), (f"${a}\\cdot(-{b})$", "cambia solo el signo del segundo factor"), (f"$-({a}+{b})$", "suma")],
             "Cambiar el signo de ambos factores no cambia el producto.", "M")


def s2_tabla(r):
    a = neg(r)
    return S(f"¿Cuál es el valor de ${p(a)}\\cdot(-3)$?", f"${-3 * a}$", [(f"${3 * a}$", "olvida que dos negativos dan positivo"), (f"${a - 3}$", "suma"), (f"${-3 + a}$" if -3 + a != a - 3 else f"${a + 3}$", "suma con signos")],
             "Negativo por negativo es positivo.", "B")


def s2_reglas(r):
    return S("¿Qué afirmación sobre el producto de dos enteros es correcta?", "Si ambos son negativos, el producto es positivo",
             [("Si ambos son negativos, el producto es negativo", "aplica la regla de la suma"), ("El signo del producto es el del factor mayor", "usa la regla del valor absoluto mayor"), ("Si uno es negativo, el producto es positivo", "confunde la regla")],
             "Signos iguales: positivo; distintos: negativo.", "M", "Argumentar") if r.random() < 2 else None


# 03 · por 0, 1 y -1
def s3_menos1(r):
    a = r.randint(2, 50) * r.choice([1, -1])
    return S(f"¿Cuál es el resultado de $(-1)\\cdot{p(a)}$?", f"${-a}$", [(f"${a}$", "olvida cambiar el signo"), ("$-1$", "cree que da $-1$"), (f"${a - 1}$", "resta 1")], "Multiplicar por $-1$ da el opuesto.", "B")


def s3_cero(r):
    a, b = neg(r, 2, 30), r.randint(2, 30)
    return S(f"¿Cuál es el resultado de ${p(a)}\\cdot0\\cdot{b}$?", "$0$", [(f"${a * b}$", "ignora el cero"), (f"${a}$", "cree que el cero no cambia"), (f"${b}$", "cree que el cero anula el negativo")],
             "Cualquier producto con un factor $0$ es $0$.", "B")


def s3_potencia(r):
    n = r.randint(3, 12)
    return S(f"¿Cuál es el resultado de multiplicar ${n}$ veces el número $-1$?", "$1$" if n % 2 == 0 else "$-1$", [("$-1$" if n % 2 == 0 else "$1$", "cuenta mal los factores"), (f"$-{n}$", "suma"), ("$0$", "cree que se anulan")],
             f"Hay ${n}$ factores negativos: " + ("cantidad par, positivo." if n % 2 == 0 else "cantidad impar, negativo."), "M")


def s3_uno(r):
    a = neg(r, 2, 40)
    return S(f"¿Qué número multiplicado por ${p(a)}$ da ${a}$?", "$1$", [("$-1$", "confunde con el opuesto"), ("$0$", "cree que el cero conserva"), (f"${a}$", "repite el número")], "El $1$ es el neutro.", "B")


def s3_opuesto(r):
    a = r.randint(2, 30)
    return S(f"¿Por qué número hay que multiplicar ${a}$ para obtener $-{a}$?", "$-1$", [("$1$", "olvida el signo"), ("$0$", "cree que anula"), (f"$-{a}$", "multiplica por el número negativo")], "Multiplicar por $-1$ da el opuesto.", "B")


def s3_expr(r):
    a, b = r.randint(2, 9), r.randint(2, 9)
    return S(f"¿Cuál es el valor de $(-1)\\cdot{a}+0\\cdot(-{b})+1\\cdot(-{b})$?", f"${-a - b}$", [(f"${-a}$", "ignora el último término"), (f"${a - b}$", "olvida el signo del primero"), (f"${-a - 2 * b}$", "no anula el producto por cero")],
             f"$-{a}+0-{b}$.", "M")


def s3_cual(r):
    return S("¿Cuál de las siguientes igualdades es FALSA?", "$(-1)\\cdot(-1)=-1$", [("$0\\cdot(-5)=0$", "no lee la negación"), ("$1\\cdot(-7)=-7$", "no reconoce el neutro"), ("$(-1)\\cdot8=-8$", "no reconoce el opuesto")],
             "$(-1)\\cdot(-1)=1$.", "M", "Argumentar") if r.random() < 2 else None


def s3_x(r):
    a = r.randint(2, 20)
    return S(f"Si $x\\cdot(-1)={a}$, ¿cuánto vale $x$?", f"$-{a}$", [(f"${a}$", "olvida el signo"), ("$-1$", "repite el factor"), (f"${a - 1}$", "resta")], "Se busca el opuesto.", "M")


def e3_sin(r):
    n = r.randint(5, 12)
    return E("Sin calcular todo, indica el resultado y explica.", f"$(-1)^{{{n}}}$ escrito como ${n}$ factores $-1$", f"$\\ro{{{1 if n % 2 == 0 else -1}}}$: hay ${n}$ factores negativos ({'par' if n % 2 == 0 else 'impar'}).", "M", "Argumentar")


def e3_eq(r):
    a = r.randint(2, 30)
    return E("Encuentra el número que hace verdadera la igualdad.", f"$\\square\\cdot(-1)={a}$", f"$\\square=\\ro{{-{a}}}$", "B", "Resolver problemas", "numero_que_falta")


# 06 · relación multiplicación y división
def e6_escribe(r):
    a, b = neg(r), r.randint(2, 9)
    return E("Escribe las dos divisiones que se obtienen de la multiplicación.", f"${p(a)}\\cdot{b}={a * b}$", f"$\\ro{{{a * b}:{b}={a}}}$ y $\\ro{{{a * b}:{p(a)}={b}}}$", "B", "Representar")


def e6_comprueba(r):
    a, b = neg(r), neg(r)
    falso = r.random() < 0.5
    res = a * b // b if not falso else -a
    return E("Comprueba la división con una multiplicación y corrige si es necesario.", f"${a * b}:{p(b)}={res}$",
             f"${p(res)}\\cdot{p(b)}={res * b}$: " + ("\\ro{es correcta}." if res * b == a * b else f"no es correcta; el cociente es $\\ro{{{a}}}$."), "M", "Argumentar")


def e6_falta(r):
    a, b = neg(r), r.randint(2, 9)
    return E("Encuentra el dividendo usando la multiplicación.", f"$\\square:{p(-b)}={a}$", f"$\\square={a}\\cdot{p(-b)}=\\ro{{{-a * b}}}$", "M", "Resolver problemas", "numero_que_falta")


def s6_falta(r):
    a, b = neg(r), r.randint(2, 9)
    return S(f"¿Qué número dividido por ${p(-b)}$ da ${a}$?", f"${-a * b}$", [(f"${a * b}$", "olvida el signo"), (f"${a - b}$", "resta"), (f"${a}$", "repite el cociente")], f"${a}\\cdot{p(-b)}$.", "M")


def s6_div(r):
    a, b = neg(r), neg(r)
    return S(f"Si ${p(a)}\\cdot{p(b)}={a * b}$, ¿cuánto es ${a * b}:{p(a)}$?", f"${b}$", [(f"${-b}$", "cambia el signo"), (f"${a}$", "da el divisor"), (f"${a * b * a}$", "multiplica")], "La división deshace la multiplicación.", "B")


def s6_cero(r):
    return S("¿Por qué no se puede calcular $(-8):0$?", "Porque ningún número multiplicado por $0$ da $-8$", [("Porque el resultado es $0$", "confunde con $0:(-8)$"),
                                                                                                          ("Porque el resultado es $-8$", "cree que dividir por cero no cambia"), ("Porque los negativos no se dividen", "generaliza mal")],
             "La división por cero no está definida.", "A", "Argumentar") if r.random() < 2 else None


def s6_signo(r):
    a, b = r.randint(2, 9), r.randint(2, 9)
    return S(f"¿Cuál es el resultado de $({-a * b}):(-{b})$?", f"${a}$", [(f"${-a}$", "aplica mal la regla"), (f"${-a * b - b}$" if False else f"${a * b + b}$", "resta"), (f"$-{a * b * b}$", "multiplica")],
             "Negativo entre negativo es positivo.", "B")


def s6_verifica(r):
    a, b = neg(r), neg(r)
    return S(f"¿Qué multiplicación comprueba que ${a * b}:{p(b)}={a}$?", f"${p(a)}\\cdot{p(b)}={a * b}$", [(f"${a * b}\\cdot{p(b)}={a}$", "multiplica el dividendo"), (f"${p(a)}+{p(b)}={a * b}$", "suma"), (f"${p(-a)}\\cdot{p(b)}={a * b}$", "cambia el signo del cociente")],
             "Cociente por divisor es el dividendo.", "M", "Argumentar")


def s6_contexto(r):
    t, h = r.randint(2, 6), r.randint(2, 5)
    return S(f"La temperatura bajó ${t * h}$ grados en ${h}$ horas, a ritmo constante. ¿Cuál fue la variación por hora?", f"${-t}$ grados", [(f"${t}$ grados", "olvida que es una baja"), (f"${-t * h * h}$ grados", "multiplica"), (f"${-t * h + h}$ grados", "resta")],
             f"$({-t * h}):{h}={-t}$.", "M", "Modelar")


# 08 · múltiplos y divisores en Z
def e8_divisores(r):
    n = r.choice([8, 10, 12, 15, 18, 20])
    ds = [d for d in range(1, n + 1) if n % d == 0]
    return E("Escribe todos los divisores enteros (positivos y negativos) del número.", f"${-n}$", "$\\ro{\\pm" + ",\\ \\pm".join(map(str, ds)) + "}$", "M")


def e8_multiplos(r):
    n = r.randint(3, 9)
    return E("Escribe los múltiplos enteros del número entre $-30$ y $30$.", f"${n}$", "$\\ro{" + ",\\ ".join(str(k) for k in range(-30, 31) if k % n == 0) + "}$", "B")


def e8_pares(r):
    n = r.choice([-8, -10, -12, -15])
    pares = [(d, n // d) for d in range(1, -n + 1) if n % d == 0]
    return E("Escribe todos los pares de enteros (con el primero positivo) cuyo producto es el número.", f"${n}$", "$\\ro{" + ";\\ ".join(f"({a};\\,{b})" for a, b in pares) + "}$", "M")


def e8_suma(r):
    a, b = r.randint(2, 9), -r.randint(2, 9)
    return E("Encuentra dos enteros que cumplan las dos condiciones.", f"Producto ${a * b}$ y suma ${a + b}$", f"$\\ro{{{a}}}$ y $\\ro{{{b}}}$", "A", "Resolver problemas", "problema_no_rutinario")


def e8_cuantos(r):
    n = r.choice([6, 9, 12, 16])
    k = 2 * sum(1 for d in range(1, n + 1) if n % d == 0)
    return E("Cuenta los divisores enteros del número.", f"${n}$", f"$\\ro{{{k}}}$ divisores (positivos y negativos).", "B")


def e8_es(r):
    a, b = r.randint(2, 9), r.randint(2, 9) * r.choice([1, -1])
    m = a * b * r.choice([1, -1]) + r.choice([0, 0, 1])
    return E("Decide si el primer número es múltiplo del segundo y justifica.", f"¿Es ${m}$ múltiplo de ${p(-a)}$?",
             f"${m}:{p(-a)}$ " + (f"$={m // -a}$ exacta: \\ro{{sí}}." if m % a == 0 else "no es exacta: \\ro{no}."), "B", "Argumentar")


def s8_cuantos(r):
    n = r.choice([6, 9, 12, 16, 10])
    k = 2 * sum(1 for d in range(1, n + 1) if n % d == 0)
    return S(f"¿Cuántos divisores enteros tiene ${-n}$?", f"${k}$", [(f"${k // 2}$", "cuenta solo los positivos"), (f"${k - 2}$", "no cuenta $\\pm1$"), (f"${k + 2}$", "cuenta el cero")], "Se cuentan positivos y negativos.", "M")


def s8_par(r):
    a, b = r.randint(2, 9), -r.randint(2, 9)
    if a == -b:
        return None
    return S(f"¿Qué par de enteros tiene producto ${a * b}$ y suma ${a + b}$?", f"${a}$ y ${b}$", [(f"${-a}$ y ${-b}$", "invierte los signos"), (f"${a}$ y ${-b}$", "olvida el negativo"), (f"${a * b}$ y $1$", "usa el producto")],
             f"${a}\\cdot({b})={a * b}$ y ${a}+({b})={a + b}$.", "A")


def s8_multiplo(r):
    n = r.randint(3, 9)
    return S(f"¿Cuál de los siguientes números es múltiplo de ${-n}$?", f"${-n * r.randint(2, 6)}$", [(f"${-n * 2 + 1}$", "no comprueba la división"), (f"${n + 1}$", "suma 1"), (f"${-n - 2}$", "resta 2")],
             "Un múltiplo se obtiene multiplicando.", "B")


def s8_divisor(r):
    n = r.choice([12, 18, 20, 24])
    return S(f"¿Cuál de los siguientes números es divisor de ${-n}$?", f"${-(n // 2)}$", [(f"${n + 1}$", "elige uno mayor"), (f"${-(n // 2) - 1}$", "no comprueba"), (f"${2 * n}$", "da un múltiplo")],
             "La división debe ser exacta.", "M")


def s8_cero(r):
    return S("¿Cuál afirmación es correcta?", "El $0$ es múltiplo de todo entero", [("El $0$ es divisor de todo entero", "confunde divisor con múltiplo"), ("Los negativos no tienen divisores", "generaliza mal"), ("El $1$ no es divisor de $-5$", "olvida que $1$ divide a todos")],
             "$0=n\\cdot0$.", "A", "Argumentar") if r.random() < 2 else None


def s8_lista(r):
    n = r.choice([6, 10, 14])
    ds = [d for d in range(1, n + 1) if n % d == 0]
    return S(f"¿Cuál es el conjunto de divisores enteros de ${n}$?", "$\\{" + ",".join(f"\\pm{d}" for d in ds) + "\\}$",
             [("$\\{" + ",".join(map(str, ds)) + "\\}$", "olvida los negativos"), ("$\\{" + ",".join(f"\\pm{d}" for d in ds[1:]) + "\\}$", "olvida el $\\pm1$"), ("$\\{" + ",".join(f"\\pm{d}" for d in ds + [2 * n]) + "\\}$", "incluye un múltiplo")],
             "Positivos y negativos.", "M")


def s8_es(r):
    return S("¿Cuál par cumple que el primero es múltiplo del segundo?", "$-24$ y $6$", [("$-24$ y $5$", "no comprueba la división"), ("$6$ y $-24$", "invierte el orden"), ("$-24$ y $7$", "no comprueba")],
             "$-24:6=-4$, exacta.", "B") if r.random() < 2 else None


# 10 · signo menos delante de paréntesis
def s10_simple(r):
    a, b = r.randint(2, 15), r.randint(2, 15)
    return S(f"¿Cuál es el resultado de $-({a}-{b})$?", f"${b - a}$", [(f"${a - b}$", "no cambia los signos"), (f"${-a - b}$", "cambia solo el primero"), (f"${a + b}$", "cambia solo el segundo")], "Se cambian todos los signos.", "B")


def s10_tres(r):
    a, b, c = r.randint(2, 9), r.randint(2, 9), r.randint(2, 9)
    return S(f"¿Cuál es el resultado de $-({a}-{b}+{c})$?", f"${-a + b - c}$", [(f"${-a - b + c}$", "invierte mal los signos"), (f"${a - b + c}$", "no cambia los signos"), (f"${-a - b - c}$", "deja todo negativo")],
             "Cada término cambia de signo.", "M")


def s10_doble(r):
    a, b = r.randint(2, 9), r.randint(2, 9)
    return S(f"¿Cuál es el resultado de $-[-({a}-{b})]$?", f"${a - b}$", [(f"${b - a}$", "cambia una sola vez"), (f"${-a - b}$", "deja todo negativo"), (f"${a + b}$", "suma")], "Dos signos menos se anulan.", "M")


def s10_mult(r):
    a, b, c = r.randint(2, 9), r.randint(2, 9), r.randint(2, 5)
    return S(f"¿Cuál es el resultado de $-{c}\\cdot({a}-{b})$?", f"${-c * (a - b)}$", [(f"${c * (a - b)}$", "olvida el signo"), (f"${-c * a - b}$", "multiplica solo el primero"), (f"${-c * a + b}$" if -c * a + b != -c * (a - b) else f"${-c * a}$", "distribuye mal")],
             "Se multiplica cada término por el factor negativo.", "M")


def s10_expr(r):
    a, b, c = r.randint(2, 9), r.randint(2, 9), r.randint(2, 9)
    return S(f"¿Cuál es el resultado de ${a}-({b}-{c})$?", f"${a - b + c}$", [(f"${a - b - c}$", "no cambia el signo de dentro"), (f"${a + b - c}$", "cambia solo el primero"), (f"${-a + b - c}$", "cambia también el número de fuera")],
             f"${a}-{b}+{c}$.", "B")


def s10_equivalente(r):
    a, b = r.randint(2, 9), r.randint(2, 9)
    return S(f"¿Qué expresión es equivalente a $-({a}+{b})$?", f"$-{a}-{b}$", [(f"$-{a}+{b}$", "cambia solo el primero"), (f"${a}-{b}$", "cambia solo el segundo"), (f"${a}+{b}$", "no cambia")], "El signo menos cambia todos los signos.", "B")


def s10_error(r):
    return S("Al eliminar el paréntesis en $-(-3+7)$, un estudiante obtuvo $-3-7$. ¿Qué error cometió?", "No cambió el signo del $-3$", [("No cambió el signo del $7$", "no ve que sí lo cambió"), ("No cometió error", "no revisa"), ("Debía multiplicar $3$ por $7$", "confunde operaciones")],
             "Correcto: $3-7=-4$.", "A", "Argumentar") if r.random() < 2 else None


def s10_variable(r):
    a = r.randint(2, 9)
    return S(f"Si $x={a}$, ¿cuánto vale $-(x-{a + 3})$?", "$3$", [("$-3$", "no cambia el signo"), (f"${2 * a + 3}$", "suma"), (f"$-{2 * a + 3}$", "deja todo negativo")], f"$-({a}-{a + 3})=-(-3)=3$.", "M")


# 11 · promedio
def s11_temp(r):
    xs = [r.randint(-9, 5) for _ in range(4)]
    if sum(xs) % 4:
        return None
    m = sum(xs) // 4
    ab = sum(abs(x) for x in xs) // 4
    return S("Las temperaturas de cuatro días fueron $" + "$, $".join(map(str, xs)) + "$ grados. ¿Cuál es el promedio?", f"${m}$ grados",
             [(f"${ab}$ grados" if ab != m else f"${m + 1}$ grados", "ignora los signos"), (f"${sum(xs)}$ grados", "no divide"), (f"${-m if m else 1}$ grados", "cambia el signo")],
             f"Suma ${sum(xs)}$; dividido por $4$.", "M", "Modelar")


def s11_falta(r):
    a, b, m = r.randint(-9, -1), r.randint(-9, 9), r.randint(-4, 2)
    c = 3 * m - a - b
    return S(f"El promedio de ${a}$, ${b}$ y un tercer número es ${m}$. ¿Cuál es el tercer número?", f"${c}$", [(f"${m}$", "repite el promedio"), (f"${3 * m}$", "da la suma total"), (f"${-c}$" if c else "$1$", "cambia el signo")],
             f"La suma debe ser ${3 * m}$.", "A")


def s11_cero(r):
    a = r.randint(2, 9)
    return S(f"¿Cuál es el promedio de $-{a}$, $0$ y ${a}$?", "$0$", [(f"${a}$", "ignora el negativo"), (f"$-{a}$", "ignora el positivo"), (f"${2 * a // 3}$" if (2 * a // 3) else "$1$", "suma valores absolutos")], "Los opuestos se anulan.", "B")


def s11_signo(r):
    return S("Si el promedio de cinco números enteros es negativo, ¿qué se puede afirmar?", "Su suma es negativa", [("Todos son negativos", "generaliza a todos"), ("Al menos tres son negativos", "no es necesario"), ("Ninguno es positivo", "excluye los positivos sin razón")],
             "Promedio negativo implica suma negativa.", "A", "Argumentar") if r.random() < 2 else None


def s11_suma(r):
    xs = [r.randint(-12, 12) for _ in range(5)]
    if sum(xs) % 5:
        return None
    return S("¿Cuál es el promedio de $" + "$, $".join(map(str, xs)) + "$?", f"${sum(xs) // 5}$", [(f"${sum(xs)}$", "no divide"), (f"${sum(xs) // 5 + 1}$", "suma mal"), (f"${sum(abs(x) for x in xs) // 5}$" if sum(abs(x) for x in xs) // 5 != sum(xs) // 5 else "$2$", "ignora signos")],
             "Suma dividida por $5$.", "M")


def s11_mayor(r):
    return S("Las temperaturas de dos ciudades fueron: A: $-2$, $-6$, $1$; B: $-4$, $0$, $-5$. ¿Cuál tiene mayor promedio?", "La A", [("La B", "compara mal"), ("Son iguales", "no calcula"), ("No se puede saber", "cree que con negativos no se compara")],
             "A: $-\\dfrac{7}{3}$; B: $-3$.", "M", "Argumentar") if r.random() < 2 else None


# 12 · secuencias
def e12_regla(r):
    a, d = r.randint(-10, 10), -r.randint(2, 7)
    xs = [a + d * k for k in range(4)]
    return E("Escribe la regla de la secuencia y los dos términos siguientes.", ",\\ ".join(f"${x}$" for x in xs) + ",\\ \\dots", f"Se suma ${d}$: $\\ro{{{a + 4 * d},\\ {a + 5 * d}}}$", "B")


def e12_mult(r):
    a, k = r.choice([1, 2, 3]), r.choice([-2, -3])
    xs = [a * k ** j for j in range(4)]
    return E("Escribe la regla de la secuencia y el término siguiente.", ",\\ ".join(f"${x}$" for x in xs) + ",\\ \\dots", f"Se multiplica por ${k}$: $\\ro{{{a * k ** 4}}}$", "M")


def e12_general(r):
    a, d = r.randint(-5, 5), -r.randint(2, 5)
    return E("Escribe el término general $a_n$ de la secuencia y calcula el término $10$.", f"${a},\\ {a + d},\\ {a + 2 * d},\\ \\dots$",
             f"$a_n={a}+(n-1)\\cdot({d})$; $a_{{10}}=\\ro{{{a + 9 * d}}}$", "A", "Modelar")


def e12_posicion(r):
    a, d = r.randint(-5, 5), -r.randint(2, 5)
    n = r.randint(6, 15)
    v = a + (n - 1) * d
    return E("Encuentra qué lugar ocupa el número en la secuencia.", f"${a},\\ {a + d},\\ {a + 2 * d},\\ \\dots$; ¿qué lugar ocupa ${v}$?", f"Lugar $\\ro{{{n}}}$", "A", "Resolver problemas", "problema_no_rutinario")


def e12_crea(r):
    d = -r.randint(2, 6)
    return E("Crea una secuencia de cinco enteros que comience en $10$ y cuya regla sea la indicada.", f"Sumar ${d}$", f"$\\ro{{10,\\ {10 + d},\\ {10 + 2 * d},\\ {10 + 3 * d},\\ {10 + 4 * d}}}$", "B", "Representar")


def s12_sig(r):
    a, d = r.randint(-10, 10), -r.randint(2, 7)
    xs = [a + d * k for k in range(4)]
    return S("¿Cuál es el término que sigue en $" + ",\\ ".join(map(str, xs)) + ",\\ \\dots$?", f"${a + 4 * d}$", [(f"${a + 4 * d + 2 * abs(d)}$" if False else f"${a + 3 * d - d}$", "suma en vez de restar"), (f"${a + 5 * d}$", "salta un término"), (f"${-(a + 4 * d)}$" if a + 4 * d else "$1$", "cambia el signo")],
             f"Se suma ${d}$.", "B")


def s12_mult(r):
    a, k = r.choice([1, 2, 3]), r.choice([-2, -3])
    xs = [a * k ** j for j in range(4)]
    return S("¿Cuál es el término que sigue en $" + ",\\ ".join(map(str, xs)) + ",\\ \\dots$?", f"${a * k ** 4}$", [(f"${-a * k ** 4}$", "olvida el cambio de signo"), (f"${xs[-1] + (xs[-1] - xs[-2])}$", "suma la diferencia"), (f"${a * k ** 5}$", "salta un término")],
             f"Se multiplica por ${k}$.", "M")


def s12_regla(r):
    d = -r.randint(2, 6)
    return S(f"¿Qué regla tiene la secuencia $5,\\ {5 + d},\\ {5 + 2 * d},\\ {5 + 3 * d},\\ \\dots$?", f"Sumar ${d}$", [(f"Sumar ${-d}$", "no ve que disminuye"), (f"Multiplicar por ${d}$", "confunde suma con multiplicación"), ("Restar $5$", "usa el primer término")],
             "La diferencia es constante.", "B")


def s12_termino(r):
    a, d = r.randint(-5, 5), -r.randint(2, 5)
    return S(f"En la secuencia ${a},\\ {a + d},\\ {a + 2 * d},\\ \\dots$, ¿cuál es el término $10$?", f"${a + 9 * d}$", [(f"${a + 10 * d}$", "usa $n$ en vez de $n-1$"), (f"${10 * d}$", "olvida el primer término"), (f"${a - 9 * d}$", "cambia el signo de la diferencia")],
             f"$a_{{10}}={a}+9\\cdot({d})$.", "A")


def s12_lugar(r):
    a, d = r.randint(-5, 5), -r.randint(2, 5)
    n = r.randint(6, 12)
    return S(f"En la secuencia ${a},\\ {a + d},\\ {a + 2 * d},\\ \\dots$, ¿qué lugar ocupa ${a + (n - 1) * d}$?", f"${n}$", [(f"${n - 1}$", "olvida sumar 1"), (f"${n + 1}$", "suma 2"), (f"${abs(a + (n - 1) * d)}$", "da el valor")],
             "Se cuenta desde el primero.", "A")


def s12_juego(r):
    k = r.choice([-2, -3])
    return S(f"En un juego el puntaje empieza en $1$ y en cada ronda se multiplica por ${k}$. ¿Qué puntaje hay después de $4$ rondas?", f"${k ** 4}$", [(f"${-k ** 4}$", "olvida que par de negativos es positivo"), (f"${k * 4}$", "multiplica por 4"), (f"${k ** 3}$", "cuenta 3 rondas")],
             f"$({k})^4$.", "M", "Modelar")


def s12_cual(r):
    return S("¿Cuál de las siguientes secuencias tiene la regla «restar $4$»?", "$3,\\ -1,\\ -5,\\ -9$", [("$3,\\ 7,\\ 11,\\ 15$", "suma 4"), ("$-3,\\ 12,\\ -48$", "multiplica por $-4$"), ("$3,\\ -1,\\ -4,\\ -8$", "no es constante")],
             "Diferencia constante $-4$.", "B") if r.random() < 2 else None


def e4_signo(r):
    fs = [r.choice([-1, 1]) * r.randint(1, 9) for _ in range(5)]
    n = sum(1 for f in fs if f < 0)
    return E("Sin calcular el producto, indica su signo contando los factores negativos.", "$" + "\\cdot".join(p(f) for f in fs) + "$",
             f"${n}$ factores negativos: \\ro{{{'positivo' if n % 2 == 0 else 'negativo'}}}.", "B", "Argumentar")


def e4_falta(r):
    a, b = r.randint(2, 5), r.randint(2, 5)
    return E("Escribe el signo que debe tener el factor que falta para que el producto sea negativo.", f"$(-{a})\\cdot(-{b})\\cdot\\square$", "El factor debe ser \\ro{negativo}: dos negativos ya dan positivo.", "M", "Argumentar")


def s7_distrib(r):
    a, b, c = -r.randint(2, 9), r.randint(2, 9), -r.randint(2, 9)
    return S(f"¿Qué propiedad se usa en ${p(a)}\\cdot({b}+{p(c)})={p(a)}\\cdot{b}+{p(a)}\\cdot{p(c)}$?", "Distributiva", [("Asociativa", "confunde con agrupar"), ("Conmutativa", "confunde con cambiar el orden"), ("Elemento neutro", "cree que se multiplica por 1")],
             "El factor se distribuye sobre la suma.", "M", "Argumentar")


PLANTILLAS = {
    2: {"ej": [e2_regla, e2_tabla, e2_compara, e2_patron, e2_deuda, e2_video], "sm": [s2_tabla, s2_igual, s2_patron, s2_reglas, s2_deuda]},
    3: {"ej": [e3_eq, e3_sin], "sm": [s3_cero, s3_menos1, s3_uno, s3_opuesto, s3_x, s3_potencia, s3_expr, s3_cual]},
    4: {"ej": [e4_signo, e4_falta]},
    6: {"ej": [e6_escribe, e6_falta, e6_comprueba], "sm": [s6_div, s6_signo, s6_falta, s6_verifica, s6_contexto, s6_cero]},
    7: {"sm": [s7_distrib]},
    8: {"ej": [e8_multiplos, e8_cuantos, e8_divisores, e8_es, e8_pares, e8_suma], "sm": [s8_multiplo, s8_divisor, s8_cuantos, s8_lista, s8_es, s8_par, s8_cero]},
    10: {"sm": [s10_simple, s10_equivalente, s10_expr, s10_tres, s10_doble, s10_mult, s10_variable, s10_error]},
    11: {"sm": [s11_cero, s11_suma, s11_temp, s11_falta, s11_signo, s11_mayor]},
    12: {"ej": [e12_crea, e12_regla, e12_mult, e12_general, e12_posicion], "sm": [s12_regla, s12_sig, s12_cual, s12_mult, s12_termino, s12_lugar, s12_juego]},
}
