"""completar_20_plantillas.py · Plantillas de ejercicios para completar_20.py.

Cada plantilla recibe un generador al azar (r) y devuelve (dificultad, actividad, habilidad, enunciado, solución)
con la respuesta calculada por código. La instrucción se toma del banco (la más usada en la temática), salvo que la
plantilla traiga la suya como sexto valor."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math
from fractions import Fraction as F

# ------------------------------------------------------------------ formato chileno
def n(x):
    """Entero con punto de miles: 12{.}000."""
    s = f"{abs(int(x)):,}".replace(",", "{.}")
    return ("-" if x < 0 else "") + s


def d(x, k=2):
    """Decimal con coma, sin ceros sobrantes: 0{,}25."""
    s = f"{x:.{k}f}".rstrip("0").rstrip(".")
    ent, _, dec = s.partition(".")
    ent = n(int(ent)) if ent not in ("-0",) else "-0"
    return ent + ("{,}" + dec if dec else "")


def fr(q, signo_fuera=True):
    q = F(q)
    if q.denominator == 1:
        return n(q.numerator)
    s = "-" if q < 0 else ""
    return f"{s}\\dfrac{{{abs(q.numerator)}}}{{{q.denominator}}}"


def par(x):
    """Entero entre paréntesis si es negativo."""
    return f"({n(x)})" if x < 0 else n(x)


def cplx(a, b):
    """a+bi en forma binomial."""
    if b == 0:
        return n(a)
    bi = ("" if abs(b) == 1 else n(abs(b))) + "i"
    if a == 0:
        return ("-" if b < 0 else "") + bi
    return f"{n(a)}{'-' if b < 0 else '+'}{bi}"


def primos_hasta(m):
    return [p for p in range(2, m + 1) if all(p % q for q in range(2, int(p ** .5) + 1))]


def fact(m):
    out, p = {}, 2
    while m > 1:
        while m % p == 0:
            out[p] = out.get(p, 0) + 1
            m //= p
        p += 1
    return out


def fact_tex(m):
    return "\\cdot ".join(f"{p}^{{{e}}}" if e > 1 else f"{p}" for p, e in sorted(fact(m).items()))


def nz(r, a, b):
    """Entero no nulo al azar en [a, b]."""
    while True:
        x = r.randint(a, b)
        if x:
            return x


RO = lambda s: f"\\ro{{{s}}}"
M = lambda s: f"${s}$"

# ------------------------------------------------------------------ 1M · Datos y azar
def dos06_b(r):
    tot = r.choice([20, 25, 30, 40, 50])
    a = r.randint(4, tot // 2); b = tot - a
    mujeres = r.randint(3, tot - 3)
    return ("B", "problema_rutinario", "Modelar",
            f"En un curso de ${tot}$ estudiantes, ${mujeres}$ son mujeres. ¿Cuántos son hombres? Completa la fila de totales de la tabla de doble entrada.",
            f"${tot}-{mujeres}={RO(tot - mujeres)}$ hombres.")


def dos06_b2(r):
    f1, f2 = r.randint(5, 15), r.randint(5, 15)
    c1 = r.randint(2, f1 - 1)
    return ("B", "problema_rutinario", "Modelar",
            f"En una tabla de doble entrada, la fila «Sí» suma ${f1}$ y la fila «No» suma ${f2}$. ¿Cuál es el total general? Si la celda «Sí y Mujer» tiene ${c1}$, ¿cuánto tiene «Sí y Hombre»?",
            f"Total: ${RO(f1 + f2)}$; «Sí y Hombre»: ${f1}-{c1}={RO(f1 - c1)}$.")


def dos06_m(r):
    p1 = r.choice([40, 50, 60, 70, 80]); p2 = r.choice([10, 20, 25, 30, 50])
    v = F(p1 * p2, 100)
    return ("M", "problema_rutinario", "Modelar",
            f"En un colegio, el ${p1}\\%$ de los estudiantes viaja en bus y, de ellos, el ${p2}\\%$ vive a más de $5$ km. ¿Qué porcentaje del colegio viaja en bus y vive a más de $5$ km?",
            f"${d(p1/100)}\\cdot{d(p2/100)}={RO(d(float(v), 1) + '\\%')}$")


def dos06_a(r):
    a, b, c, e = (r.randint(5, 30) for _ in range(4))
    pa, pb = F(a, a + b), F(c, c + e)
    if pa == pb:
        return None
    mayor = "Primer ciclo" if pa > pb else "Segundo ciclo"
    return ("A", "problema_rutinario", "Modelar",
            f"En el primer ciclo, ${a}$ estudiantes prefieren fruta y ${b}$ prefieren galletas; en el segundo ciclo, ${c}$ prefieren fruta y ${e}$ galletas. ¿En qué ciclo es mayor el porcentaje que prefiere fruta?",
            f"Primer ciclo: ${d(float(pa) * 100, 1)}\\%$; segundo ciclo: ${d(float(pb) * 100, 1)}\\%$. Mayor en {RO(mayor)}.")


def prob07(r):
    p = r.choice([F(1, 2), F(1, 3), F(1, 4), F(2, 5), F(3, 10)]); q = r.choice([F(1, 2), F(2, 3), F(3, 4), F(3, 5)])
    k = r.randint(0, 2)
    if k == 0:
        return ("M", "problema_rutinario", "Modelar",
                f"La probabilidad de que un bus llegue atrasado es ${fr(p)}$ y la de que llueva es ${fr(q)}$, de forma independiente. ¿Cuál es la probabilidad de que llueva y el bus llegue atrasado?",
                f"${fr(p)}\\cdot{fr(q)}={RO(fr(p * q))}$")
    if k == 1:
        return ("B", "problema_rutinario", "Modelar",
                f"Se lanza un dado. ¿Cuál es la probabilidad de obtener un ${r.randint(1, 3)}$ o un número mayor que ${(m := r.randint(4, 5))}$?",
                f"$\\dfrac{{1}}{{6}}+\\dfrac{{{6 - m}}}{{6}}={RO(fr(F(7 - m, 6)))}$")
    return ("A", "problema_rutinario", "Modelar",
            f"La probabilidad de aprobar Matemática es ${fr(q)}$ y la de aprobar Lenguaje es ${fr(p)}$, de forma independiente. ¿Cuál es la probabilidad de aprobar al menos una de las dos?",
            f"$1-\\left(1-{fr(q)}\\right)\\left(1-{fr(p)}\\right)={RO(fr(1 - (1 - q) * (1 - p)))}$")


# ------------------------------------------------------------------ 1M · Potencias
def pot01(r):
    b = r.choice([-2, -3, -4, -5, -6, -7, -10]); e = r.randint(2, 5)
    k = r.randint(0, 2)
    if k == 0:
        return ("B", "practica", "Resolver problemas", f"Calcula ${par(b)}^{{{e}}}$.", f"${RO(n(b ** e))}$")
    if k == 1:
        return ("M", "practica", "Argumentar", f"Calcula ${par(b)}^{{{e}}}$ y $-{abs(b)}^{{{e}}}$. ¿Son iguales?",
                f"${n(b ** e)}$ y ${n(-abs(b) ** e)}$: {RO('iguales' if b ** e == -abs(b) ** e else 'distintos')}.")
    e2 = r.randint(30, 99)
    return ("A", "practica", "Resolver problemas", f"Sin calcular, indica el signo de ${par(b)}^{{{e2}}}$ y de $-{par(b)}^{{{e2}}}$.",
            f"{RO('Positivo y negativo' if e2 % 2 == 0 else 'Negativo y positivo')} (exponente {'par' if e2 % 2 == 0 else 'impar'}).")


def pot03(r):
    b = r.choice([0.2, 0.3, 0.5, 1.1, 1.2, 1.5, 0.4, 2.5, 0.7, 0.6]) * r.choice([1, -1]); e = r.choice([2, 2, 3])
    dif = "B" if e == 2 and b > 0 else ("M" if e == 2 else "A")
    base = f"({d(b)})"
    return (dif, "practica", "Resolver problemas", f"\\mbox{{${base}^{{{e}}}$}}", f"${RO(d(round(b ** e, 6), 6))}$")


def pot04(r):
    a, b = r.randint(2, 9), r.randint(2, 9)
    if a == b or math.gcd(a, b) > 1:
        return None
    k = r.randint(0, 2)
    if k == 0:
        return ("B", "practica", "Resolver problemas", f"\\mbox{{$\\left(-\\dfrac{{{a}}}{{{b}}}\\right)^0$}}", f"${RO(1)}$")
    if k == 1:
        c = r.randint(2, 6)
        return ("M", "practica", "Resolver problemas", f"\\mbox{{${c}^0+{c}^1-\\left(\\dfrac{{{a}}}{{{b}}}\\right)^0$}}", f"${RO(c)}$")
    return ("A", "practica", "Argumentar", f"Explica por qué ${a}^0=1$ usando la división de potencias ${a}^{{{b}}}:{a}^{{{b}}}$.",
            f"${a}^{{{b}}}:{a}^{{{b}}}={a}^{{{b}-{b}}}={a}^0$ y también es ${RO('1')}$ (un número dividido por sí mismo).")


def pot07(r):
    b = r.randint(2, 5); m, k = r.randint(2, 8), r.randint(1, 7)
    if r.random() < .5:
        e = m - k
        return ("B" if e > 0 else "M", "practica", "Resolver problemas", f"\\mbox{{${b}^{{{m}}}:{b}^{{{k}}}$}}",
                f"${b}^{{{e}}}={RO(fr(F(b) ** e))}$")
    p, q = r.choice([(1, 2), (2, 3), (1, 3), (3, 4), (2, 5)])
    m, k = r.randint(-2, 2), r.randint(-2, 2)
    if m == k:
        return None
    e = m - k
    return ("A", "practica", "Resolver problemas", f"\\mbox{{$\\left(\\dfrac{{{p}}}{{{q}}}\\right)^{{{m}}}:\\left(\\dfrac{{{p}}}{{{q}}}\\right)^{{{k}}}$}}",
            f"$\\left(\\dfrac{{{p}}}{{{q}}}\\right)^{{{e}}}={RO(fr(F(p, q) ** e))}$")


def pot13(r):
    k = r.randint(0, 2)
    if k == 0:
        a, e = r.choice([2, 3, 4]), r.randint(3, 8)
        return ("M", "problema_rutinario", "Modelar",
                f"Una colonia de bacterias se multiplica por ${a}$ cada hora. Si al inicio hay $1$ bacteria, ¿cuántas hay después de ${e}$ horas? Escribe la respuesta como potencia y calcula su valor.",
                f"${a}^{{{e}}}={RO(n(a ** e))}$ bacterias.")
    if k == 1:
        t, e = r.choice([2, 3, 5]), r.randint(3, 6)
        return ("B", "problema_rutinario", "Modelar",
                f"Un mensaje se reenvía: cada persona lo manda a ${t}$ personas nuevas. ¿Cuántas personas lo reciben en la ronda número ${e}$?",
                f"${t}^{{{e}}}={RO(n(t ** e))}$ personas.")
    c, f, e = r.choice([1000, 2000, 4000, 8000]), r.choice([F(1, 2), F(3, 4)]), r.randint(2, 3)
    v = c * f ** e
    return ("A", "problema_rutinario", "Modelar",
            f"Un auto vale $\\$\\,{n(c)}{{.}}000$ y cada año su valor se multiplica por ${fr(f)}$. ¿Cuánto vale después de ${e}$ años?",
            f"${n(c)}{{.}}000\\cdot\\left({fr(f)}\\right)^{{{e}}}={RO('\\$\\,' + n(int(v * 1000)))}$")


# ------------------------------------------------------------------ 2M · Álgebra
def ecuad01(r):
    k = r.randint(0, 2)
    if k == 0:
        a, b, c = nz(r, -5, 5), r.randint(-9, 9), r.randint(-9, 9)
        t = f"{'' if a == 1 else '-' if a == -1 else a}x^2" + (f"{b:+d}x" if b else "") + (f"{c:+d}" if c else "")
        return ("B", "representacion", "Representar", f"${t}=0$", f"${RO('a=' + str(a))}$, ${RO('b=' + str(b))}$, ${RO('c=' + str(c))}$",
                "Identifica los coeficientes $a$, $b$ y $c$ de la ecuación cuadrática.")
    p, q, s = r.randint(1, 7), r.randint(1, 7), r.randint(1, 9)
    if k == 1:
        b, c = -(p + q), p * q - s
        return ("M", "representacion", "Representar", f"$(x-{p})(x-{q})={s}$",
                f"${RO('x^2' + f'{b:+d}x' + (f'{c:+d}' if c else '') + '=0')}$: $a=1$, $b={b}$, $c={c}$")
    a, b, c = 2, 2 * q - p, -(p * q) - s  # (x+q)(2x-p)=s -> 2x^2+(2q-p)x-pq-s=0
    tb = f"{b:+d}x" if b else ""
    return ("A", "representacion", "Representar", f"$(x+{q})(2x-{p})={s}$",
            f"${RO('2x^2' + tb + f'{c:+d}=0')}$: $a=2$, $b={b}$, $c={c}$")


def fcuad09(r):
    a = r.choice([F(1, 2), F(1, 3), F(1, 5), F(2, 3), 2, 3, 4, 5, F(5, 2), F(3, 2)]) * r.choice([1, -1])
    if r.random() < .6:
        t = "dilatación (se abre más)" if abs(a) < 1 else "contracción (se cierra)"
        return ("B" if a > 0 else "M", "representacion", "Representar", f"$f(x)={fr(a)}x^2$", f"{RO(t)}; $|a|={fr(abs(a))}$.",
                "Compara la parábola con $f(x)=x^2$: indica si se dilata (abre más) o se contrae (abre menos).")
    b = r.choice([F(1, 4), F(3, 4), F(7, 2), 6, F(4, 3)]) * r.choice([1, -1])
    if abs(a) == abs(b):
        return None
    ancha = "f" if abs(a) < abs(b) else "g"
    return ("A", "representacion", "Representar",
            f"¿Cuál parábola es más ancha: $f(x)={fr(a)}x^2$ o $g(x)={fr(b)}x^2$? Justifica.",
            f"${RO(ancha)}$: tiene menor $|a|$.", "Compara la abertura de las parábolas.")


# ------------------------------------------------------------------ 2M · Logaritmos
def log04(r):
    b = r.choice([2, 3, 5, 7, 10]); k = r.randint(0, 3)
    if k == 0:
        return ("B", "practica", "Resolver problemas", f"\\mbox{{$\\log_{{{b}}} 1$}}", f"${RO(0)}$ (porque ${b}^0=1$)")
    if k == 1:
        return ("B", "practica", "Resolver problemas", f"\\mbox{{$\\log_{{{b}}} {b}$}}", f"${RO(1)}$ (porque ${b}^1={b}$)")
    if k == 2:
        x = r.randint(1, 30)
        return ("M", "practica", "Argumentar", f"¿Existe $\\log_{{{b}}}(-{x})$? Explica.",
                f"{RO('No')}: ninguna potencia de ${b}$ da un número negativo.")
    e = r.randint(2, 9)
    return ("A", "practica", "Resolver problemas", f"\\mbox{{${b}^{{\\log_{{{b}}} {e}}}$}}", f"${RO(e)}$")


def log05(r):
    k = r.randint(0, 2)
    if k == 0:
        e = r.randint(-3, 6)
        v = n(10 ** e) if e >= 0 else d(10 ** e, 4)
        return ("B", "practica", "Resolver problemas", f"\\mbox{{$\\log {v}$}}", f"${RO(e)}$")
    x = r.randint(2, 99999)
    if x in (10, 100, 1000, 10000):
        return None
    m = len(str(x)) - 1
    return ("M", "practica", "Resolver problemas", f"¿Entre qué enteros consecutivos está $\\log {n(x)}$?", f"${RO(f'{m}<\\log {n(x)}<{m + 1}')}$")


def log06(r):
    b = r.choice([2, 3, 5]); p, q = r.randint(1, 4), r.randint(1, 4)
    k = r.randint(0, 2)
    if k == 0:
        return ("B", "practica", "Resolver problemas", f"\\mbox{{$\\log_{{{b}}} {n(b ** p)}+\\log_{{{b}}} {n(b ** q)}$}}",
                f"$\\log_{{{b}}} {n(b ** (p + q))}={RO(p + q)}$")
    if k == 1:
        v = r.choice("axy")
        return ("M", "practica", "Resolver problemas", f"Escribe como suma de logaritmos: $\\log_{{{b}}}({n(b ** p)}\\cdot {v})$",
                f"${RO(f'{p}+\\log_{{{b}}} {v}')}$")
    m = r.choice([2, 4, 5, 8]); c = 10 ** r.randint(2, 3) // m
    return ("A", "practica", "Resolver problemas", f"\\mbox{{$\\log {m}+\\log {n(c)}$}}", f"$\\log {n(m * c)}={RO(len(str(m * c)) - 1)}$")


def log08(r):
    b = r.choice([2, 3, 10]); e = r.randint(2, 5); k = r.randint(0, 2)
    if k == 0:
        p = r.randint(1, 3)
        return ("B", "practica", "Resolver problemas", f"\\mbox{{$\\log_{{{b}}} {n(b ** p)}^{{{e}}}$}}", f"${e}\\cdot{p}={RO(e * p)}$")
    if k == 1:
        p = r.choice([e, 2 * e])
        return ("M", "practica", "Resolver problemas", f"\\mbox{{$\\log_{{{b}}}\\sqrt{'' if e == 2 else f'[{e}]'}{{{n(b ** p)}}}$}}", f"$\\dfrac{{{p}}}{{{e}}}={RO(fr(F(p, e)))}$")
    q = r.randint(2, 4)
    return ("A", "practica", "Resolver problemas", f"Escribe con un solo coeficiente: $\\log_{{{b}}} a^{{{e}}}+\\log_{{{b}}}\\sqrt[{q}]{{a}}$",
            f"${RO(fr(e + F(1, q)) + f'\\log_{{{b}}} a')}$")


# ------------------------------------------------------------------ 2M · Potencias y raíces
def pot02(r):
    k = r.randint(0, 2)
    if k == 0:
        e = r.choice([2, 3]); x = r.randint(2, 9)
        return ("B", "practica", "Resolver problemas", f"\\mbox{{${n(x ** e)}^{{\\frac{{1}}{{{e}}}}}$}}", f"${RO(x)}$")
    if k == 1:
        e = r.choice([2, 3]); p, q = r.randint(1, 6), r.randint(2, 7)
        if math.gcd(p, q) > 1:
            return None
        return ("M", "practica", "Resolver problemas", f"\\mbox{{$\\left(\\dfrac{{{p ** e}}}{{{q ** e}}}\\right)^{{\\frac{{1}}{{{e}}}}}$}}", f"${RO(fr(F(p, q)))}$")
    x = r.randint(2, 5)
    return ("A", "practica", "Argumentar", f"Explica por qué ${x ** 4}^{{\\frac{{1}}{{4}}}}={x}$ usando la potencia de una potencia.",
            f"$\\left({x ** 4}^{{\\frac{{1}}{{4}}}}\\right)^{{4}}={x ** 4}^{{1}}={x ** 4}$, y el número positivo que elevado a $4$ da ${x ** 4}$ es ${RO(x)}$.")


def pot06(r):
    b = r.choice(["2", "3", "5", "7", "a", "x"]); p, q = r.randint(1, 4), r.randint(2, 5)
    if p >= q or math.gcd(p, q) > 1:
        return None
    k = r.randint(0, 2)
    rad = lambda pp, qq: (f"\\sqrt{{{b}^{{{pp}}}}}" if qq == 2 and pp > 1 else f"\\sqrt{{{b}}}" if qq == 2 else
                          f"\\sqrt[{qq}]{{{b}}}" if pp == 1 else f"\\sqrt[{qq}]{{{b}^{{{pp}}}}}")
    if k == 0:
        return ("B", "practica", "Resolver problemas", f"\\mbox{{${b}^{{\\frac{{{p}}}{{{q}}}}}$}}", f"${RO(rad(p, q))}$")
    if k == 1:
        m = r.randint(2, 3)
        return ("M", "practica", "Resolver problemas", f"\\mbox{{${b}^{{\\frac{{{p * m}}}{{{q * m}}}}}$}}", f"${RO(rad(p, q))}$")
    return ("A", "practica", "Resolver problemas", f"\\mbox{{${b}^{{-\\frac{{{p}}}{{{q}}}}}$}}", f"${RO('\\dfrac{1}{' + rad(p, q) + '}')}$")


def raiz04(r):
    k = r.randint(0, 2)
    if k == 0:
        a, x = r.choice([2, 3, 5]), r.randint(2, 9)
        return ("B", "practica", "Resolver problemas", f"\\mbox{{$\\dfrac{{\\sqrt{{{a * x * x}}}}}{{\\sqrt{{{a}}}}}$}}", f"${RO(x)}$")
    if k == 1:
        a, x = r.choice([2, 3, 4]), r.randint(2, 6)
        return ("M", "practica", "Resolver problemas", f"\\mbox{{$\\dfrac{{\\sqrt[3]{{{a * x ** 3}}}}}{{\\sqrt[3]{{{a}}}}}$}}", f"${RO(x)}$")
    a, x, c = r.choice([2, 3, 5]), r.randint(2, 6), r.randint(2, 6)
    return ("A", "practica", "Resolver problemas", f"\\mbox{{$\\dfrac{{{c}\\sqrt{{{a * x * x}}}}}{{\\sqrt{{{a}}}}}$}}", f"${c}\\cdot{x}={RO(c * x)}$")


# ------------------------------------------------------------------ 2M · Reales
def real03(r):
    k = r.randint(0, 2)
    if k == 0:
        x = r.choice([2, 3, 5, 6, 7, 8, 10, 11, 12, 13, 15])
        return ("B", "practica", "Resolver problemas", f"¿$\\sqrt{{{x}}}$ es racional o irracional?",
                f"{RO('Irracional')}: ${x}$ no es un cuadrado perfecto.")
    if k == 1:
        p, q = r.randint(2, 15), r.randint(2, 12)
        if math.gcd(p, q) > 1:
            return None
        return ("M", "practica", "Resolver problemas", f"¿$\\sqrt{{\\dfrac{{{p * p}}}{{{q * q}}}}}$ es racional o irracional?",
                f"{RO('Racional')}: es ${fr(F(p, q))}$.")
    x = r.choice([2, 3, 5]); c = r.randint(2, 9)
    return ("A", "practica", "Argumentar", f"¿${c}+\\sqrt{{{x}}}$ es racional o irracional? Justifica.",
            f"{RO('Irracional')}: si fuera racional, $\\sqrt{{{x}}}$ también lo sería (resta de racionales).")


def real08(r):
    k = r.randint(0, 2)
    m = r.randint(2, 15)
    if k == 0:
        return ("B", "representacion", "Representar",
                f"En la espiral de raíces, ¿cuánto mide la hipotenusa del triángulo cuyos catetos son $\\sqrt{{{m}}}$ y $1$?",
                f"$\\sqrt{{{m}+1}}={RO(f'\\sqrt{{{m + 1}}}' + (f'={int((m + 1) ** .5)}' if int((m + 1) ** .5) ** 2 == m + 1 else ''))}$", "Responde sobre la espiral de raíces (de Teodoro).")
    if k == 1:
        a, b = r.randint(1, 4), r.randint(1, 4)
        if int((a * a + b * b) ** .5) ** 2 == a * a + b * b:
            return None
        return ("M", "representacion", "Representar", f"$\\sqrt{{{a * a + b * b}}}$", f"${RO(f'{min(a, b)}\\text{{ y }}{max(a, b)}')}$",
                "Escribe los catetos enteros que permiten construir el segmento con el teorema de Pitágoras.")
    t = r.randint(10, 30)
    rac = [i for i in range(2, t + 2) if int(i ** .5) ** 2 == i]
    return ("A", "representacion", "Representar",
            f"En la espiral de raíces, las hipotenusas de los primeros ${t}$ triángulos son $\\sqrt{{2}},\\sqrt{{3}},\\dots,\\sqrt{{{t + 1}}}$. ¿Cuántas son números enteros?",
            f"${RO(len(rac))}$: " + ", ".join(f"$\\sqrt{{{i}}}={int(i ** .5)}$" for i in rac), "Responde sobre la espiral de raíces (de Teodoro).")


def real12(r):
    k = r.randint(0, 2)
    if k == 0:
        x = r.choice([2, 3, 5, 6, 7, 8, 10]); a = round(x ** .5, 1)
        return ("B", "practica", "Resolver problemas", f"Error absoluto al usar $\\sqrt{{{x}}}\\approx{d(a, 1)}$.", f"$\\approx{RO(d(abs(x ** .5 - a), 3))}$")
    if k == 1:
        rr = r.randint(2, 12)
        return ("M", "practica", "Resolver problemas", f"Calcula el perímetro de una circunferencia de radio ${rr}$ cm usando $\\pi\\approx3{{,}}14$ y su error absoluto.",
                f"${d(2 * 3.14 * rr)}$ cm; error $\\approx{RO(d(abs(2 * math.pi * rr - 2 * 3.14 * rr), 3))}$ cm")
    rr = r.randint(2, 12)
    return ("A", "practica", "Resolver problemas", f"Calcula el área de un círculo de radio ${rr}$ cm usando $\\pi\\approx3$ y el error relativo (en porcentaje).",
            f"${3 * rr * rr}$ cm$^2$; error relativo $\\approx{RO(d(abs(math.pi - 3) / math.pi * 100, 1) + '\\%')}$")


# ------------------------------------------------------------------ 3M · Complejos
def comp04(r):
    a, b = nz(r, -6, 6), nz(r, -6, 6)
    if r.random() < .5:
        return ("B", "representacion", "Representar", f"Escribe el complejo que corresponde al punto $({a},{b})$ y el de su simétrico respecto del eje real.",
                f"${RO(cplx(a, b))}$ y ${RO(cplx(a, -b))}$ (el conjugado).")
    return ("M", "representacion", "Representar", f"Representa $z={cplx(a, b)}$ y su opuesto. ¿En qué cuadrantes quedan?",
            f"$-z={cplx(-a, -b)}$; $z$ en el cuadrante {RO(cuad(a, b))} y $-z$ en el {RO(cuad(-a, -b))}.")


def cuad(a, b):
    return {(1, 1): "I", (-1, 1): "II", (-1, -1): "III", (1, -1): "IV"}[(1 if a > 0 else -1, 1 if b > 0 else -1)]


def comp06(r):
    c = nz(r, -5, 5); a, b = nz(r, -6, 6), nz(r, -6, 6)
    if r.random() < .5:
        return ("B", "practica", "Resolver problemas", f"\\mbox{{${par(c)}\\cdot\\left({cplx(a, b)}\\right)$}}", f"${RO(cplx(c * a, c * b))}$")
    return ("M", "practica", "Resolver problemas", f"\\mbox{{$i\\cdot\\left({cplx(a, b)}\\right)$}}", f"${RO(cplx(-b, a))}$")


def comp07(r):
    a, b, c, e = (nz(r, -4, 4) for _ in range(4))
    if r.random() < .6:
        return ("M", "practica", "Resolver problemas", f"$({cplx(a, b)})({cplx(c, e)})$", f"${RO(cplx(a * c - b * e, a * e + b * c))}$")
    return ("A", "practica", "Resolver problemas", f"$({cplx(a, b)})^{{2}}$", f"${RO(cplx(a * a - b * b, 2 * a * b))}$")


def comp08(r):
    a, b = nz(r, -7, 7), nz(r, -7, 7); k = r.randint(0, 2)
    if k == 0:
        return ("B", "practica", "Resolver problemas", f"\\mbox{{$\\overline{{{cplx(a, b)}}}$}}", f"${RO(cplx(a, -b))}$")
    if k == 1:
        return ("M", "practica", "Resolver problemas", f"Calcula $z\\cdot\\bar z$ para $z={cplx(a, b)}$.", f"${par(a)}^2+{par(b)}^2={RO(a * a + b * b)}$")
    return ("A", "practica", "Resolver problemas", f"Calcula $z+\\bar z$ y $z-\\bar z$ para $z={cplx(a, b)}$.", f"${RO(n(2 * a))}$ y ${RO(cplx(0, 2 * b))}$")


def comp12(r):
    a, b = nz(r, -5, 5), nz(r, -5, 5)
    k = r.randint(0, 2)
    if k == 0:
        c, e = nz(r, -6, 6), nz(r, -6, 6)
        return ("B", "practica", "Resolver problemas", f"\\mbox{{$z+({cplx(c, e)})={cplx(a + c, b + e)}$}}", f"$z={RO(cplx(a, b))}$")
    if k == 1:
        c, e = nz(r, -4, 4), nz(r, -4, 4)
        return ("M", "practica", "Resolver problemas", f"\\mbox{{$\\left({cplx(c, e)}\\right)\\,z={cplx(a * c - b * e, a * e + b * c)}$}}", f"$z={RO(cplx(a, b))}$")
    return ("A", "practica", "Resolver problemas", f"\\mbox{{$z+2\\bar z={cplx(3 * a, -b)}$}}", f"$z={RO(cplx(a, b))}$")


def comp13(r):
    p, q = r.randint(-5, 5), r.randint(1, 6); a = r.choice([1, 1, 2])
    b, c = -2 * p * a, a * (p * p + q * q)
    t = (f"{'' if a == 1 else a}x^2" + (f"{b:+d}x" if b else "") + f"{c:+d}=0")
    dif = "M" if p == 0 else "A"
    return (dif, "practica", "Resolver problemas", f"\\mbox{{${t}$}}", f"${RO(f'x={cplx(p, q)}\\ \\text{{y}}\\ x={cplx(p, -q)}')}$")


def comp14(r):
    k = r.randint(0, 2)
    if k == 0:
        m = r.randint(5, 60)
        s = [1, 1j, -1, -1j]; v = sum(s[e % 4] for e in range(1, m + 1))
        return ("M", "problema_rutinario", "Modelar", f"Calcula $i+i^2+i^3+\\dots+i^{{{m}}}$.", f"${RO(cplx(int(v.real), int(v.imag)))}$")
    if k == 1:
        a, b = r.randint(1, 4), r.randint(1, 4)
        return ("A", "problema_rutinario", "Modelar", f"Encuentra un complejo $z$ tal que $z^2={cplx(a * a - b * b, 2 * a * b)}$.",
                f"$z={RO(cplx(a, b))}$ (o su opuesto).")
    a, b = nz(r, -5, 5), nz(r, -5, 5)
    return ("B", "problema_rutinario", "Modelar", f"Un punto está en $z={cplx(a, b)}$ y se traslada sumándole $3-2i$. ¿Dónde queda?",
            f"${RO(cplx(a + 3, b - 2))}$")


# ------------------------------------------------------------------ 4M
def bin01(r):
    k = r.randint(0, 2)
    if k == 0:
        p = r.choice([F(1, 6), F(1, 2), F(1, 4), F(3, 10), F(2, 5)])
        return ("B", "practica", "Resolver problemas", f"Si la probabilidad de éxito de un experimento de Bernoulli es $p={fr(p)}$, ¿cuánto vale $q$?",
                f"$q=1-{fr(p)}={RO(fr(1 - p))}$")
    if k == 1:
        p = r.choice([F(1, 5), F(3, 5), F(3, 4), F(9, 10), F(1, 3)])
        return ("M", "practica", "Resolver problemas", f"Una variable de Bernoulli tiene $p={fr(p)}$. Calcula $E(X)$ y $V(X)$.",
                f"$E(X)={RO(fr(p))}$; $V(X)=pq={RO(fr(p * (1 - p)))}$")
    caras = r.choice([("Se lanza una moneda $8$ veces y se cuentan las caras.", "Sí", "ensayos independientes con igual $p$"),
                      ("Se sacan $4$ cartas sin devolverlas de un mazo y se cuentan los corazones.", "No", "sin reposición $p$ cambia"),
                      ("Se pregunta a $20$ personas al azar (con reposición) si usan lentes.", "Sí", "ensayos independientes con igual $p$"),
                      ("Se lanza un dado hasta que sale un $6$ y se cuenta cuántos lanzamientos hubo.", "No", "el número de ensayos no está fijo")])
    return ("A", "practica", "Argumentar", f"¿Es binomial la variable descrita? Justifica. {caras[0]}", f"{RO(caras[1])}: {caras[2]}.")


def fin07(r):
    t = r.choice([2, 3, 4, 6, 8, 9, 12])
    if r.random() < .5:
        return ("B", "practica", "Resolver problemas", f"Regla del 72: estima en cuántos años se duplica un capital al ${t}\\%$ anual.", f"$72:{t}={RO(n(72 // t) if 72 % t == 0 else d(72 / t, 1))}$ años")
    t = r.choice([1.5, 2.5, 3, 4, 5, 6, 7])
    y = math.log(2) / math.log(1 + t / 100)
    return ("M", "practica", "Resolver problemas", f"¿En cuántos años se duplica un capital al ${d(t, 1)}\\%$ anual compuesto? Usa logaritmos.",
            f"$t=\\dfrac{{\\log2}}{{\\log{d(1 + t / 100, 3)}}}\\approx{RO(d(y, 1))}$ años")


def fin14(r):
    m, a = r.choice([0.5, 0.6, 0.7, 0.8, 0.9]), r.choice([6, 7, 8, 9, 10, 11])
    tm = (1 + m / 100) ** 12 - 1
    if abs(tm * 100 - a) < 0.15:
        return None
    gana = "X" if tm * 100 > a else "Y"
    return ("A", "problema_rutinario", "Modelar", f"Banco X: ${d(m, 1)}\\%$ mensual. Banco Y: ${a}\\%$ anual. Para un ahorro, ¿cuál rinde más en un año (compuesto)?",
            f"X: ${d(1 + m / 100, 3)}^{{12}}-1\\approx{d(tm * 100, 2)}\\%$. Rinde más {RO(gana)}.")


def fin14b(r):
    c, t = r.choice([500, 800, 1200, 1500, 2000]), r.choice([0.3, 0.4, 0.5, 0.6])
    return ("B", "problema_rutinario", "Modelar", f"Depósito a plazo: $\\$\\,{n(c)}{{.}}000$ a $30$ días al ${d(t, 1)}\\%$ mensual. ¿Cuánto gana?",
            f"${n(c)}{{.}}000\\cdot{d(t / 100, 3)}={RO('\\$\\,' + n(round(c * 1000 * t / 100)))}$")


# ------------------------------------------------------------------ 7B · Probabilidad
def p701(r):
    k = r.randint(0, 2)
    if k == 0:
        ev, s = r.choice([("obtener un número par", "2,4,6"), ("obtener un número primo", "2,3,5"), ("obtener un múltiplo de $3$", "3,6"),
                          ("obtener un número mayor que $4$", "5,6"), ("obtener un número menor que $3$", "1,2"), ("obtener un divisor de $4$", "1,2,4")])
        return ("B", "practica", "Representar", f"Al lanzar un dado común, escribe el evento «{ev}» como conjunto.", f"${RO('\\{' + s + '\\}')}$")
    if k == 1:
        m = r.randint(2, 4)
        return ("M", "practica", "Representar", f"Se lanzan una moneda y un dado de ${m * 2}$ caras. ¿Cuántos resultados tiene el espacio muestral?",
                f"$2\\cdot{m * 2}={RO(4 * m)}$ resultados.")
    ev, c = r.choice([("obtener un número mayor que $6$", "imposible"), ("obtener un número menor que $7$", "seguro"), ("obtener un $3$", "posible"),
                      ("obtener un número entre $1$ y $6$ (incluidos)", "seguro"), ("obtener un $0$", "imposible")])
    return ("A", "practica", "Representar", f"Al lanzar un dado común, clasifica el evento «{ev}» como seguro, posible o imposible, y justifica.",
            f"{RO(c)}.")


def p705(r):
    s = r.randint(3, 11); casos = sum(1 for a in range(1, 7) for b in range(1, 7) if a + b == s)
    if r.random() < .5:
        return ("M", "representacion", "Representar", f"Se lanzan dos dados y se suman los puntos. Haz la tabla y calcula la probabilidad de que la suma sea ${s}$.",
                f"${casos}$ casos de $36$: $P={RO(fr(F(casos, 36)))}$")
    m = r.choice([("al menos un sello", 3), ("dos caras", 1), ("una cara y un sello", 2)])
    return ("B", "representacion", "Representar", f"Se lanzan dos monedas. Dibuja el diagrama de árbol y calcula la probabilidad de obtener {m[0]}.",
            f"$P={RO(fr(F(m[1], 4)))}$")


def p707(r):
    a = r.randint(1, 5); b = 6 - a
    if r.random() < .5:
        ana, ben = F(a, 6), F(6 - a, 6)
        res = "es justo" if ana == ben else ("no es justo: favorece a Ana" if ana > ben else "no es justo: favorece a Benja")
        return ("M", "problema_rutinario", "Argumentar",
                f"Ana y Benja juegan con un dado: Ana gana si sale un número menor o igual que ${a}$ y Benja en otro caso. ¿Es justo el juego? Justifica con las probabilidades.",
                f"$P(\\text{{Ana}})={fr(ana)}$ y $P(\\text{{Benja}})={fr(ben)}$: {RO(res)}.")
    rojas, azules = r.randint(1, 8), r.randint(1, 8)
    res = "es justo" if rojas == azules else "no es justo"
    return ("A", "problema_rutinario", "Argumentar",
            f"Una bolsa tiene ${rojas}$ bolitas rojas y ${azules}$ azules. Ana gana si sale roja y Benja si sale azul. ¿Es justo? ¿Cuántas bolitas agregarías para que lo sea?",
            f"$P(\\text{{Ana}})={fr(F(rojas, rojas + azules))}$: {RO(res)}" + ("." if rojas == azules else
            f"; agregar ${abs(rojas - azules)}$ bolita{'s' if abs(rojas - azules) > 1 else ''} {'azul' if rojas > azules else 'roja'}{'es' if abs(rojas - azules) > 1 else ''}."))


# ------------------------------------------------------------------ 7B · Divisibilidad
def div02(r):
    k = r.randint(0, 2)
    if k == 0:
        a, b = r.randint(10, 999), r.randint(10, 999)
        return ("B", "practica", "Resolver problemas", f"Sin calcular, indica si ${a}+{b}$ es par o impar.",
                f"{RO('Par' if (a + b) % 2 == 0 else 'Impar')}: {'par' if a % 2 == 0 else 'impar'} $+$ {'par' if b % 2 == 0 else 'impar'}.")
    if k == 1:
        a, b = r.randint(10, 99), r.randint(10, 99)
        return ("M", "practica", "Resolver problemas", f"Sin calcular, indica si ${a}\\cdot{b}$ es par o impar.",
                f"{RO('Par' if (a * b) % 2 == 0 else 'Impar')}: " + ("hay un factor par." if (a * b) % 2 == 0 else "ambos factores son impares."))
    m, c = r.randint(2, 9), r.randint(1, 9); np_ = r.choice(["par", "impar"])
    v = (m * (2 if np_ == "par" else 1) + c) % 2
    return ("A", "practica", "Argumentar", f"Si $n$ es un número {np_}, ¿${m}n+{c}$ es par o impar? Justifica.",
            f"{RO('Par' if v == 0 else 'Impar')}: ${m}n$ es {'par' if (m * (2 if np_ == 'par' else 1)) % 2 == 0 else 'impar'} y ${c}$ es {'par' if c % 2 == 0 else 'impar'}.")


def div03(r):
    x = r.randint(1000, 99999); k = r.random()
    ds = [q for q in (2, 3, 5, 9, 10) if x % q == 0]
    if k < .5:
        return ("M", "practica", "Resolver problemas", f"¿Por cuáles de los números $2$, $3$, $5$, $9$, $10$ es divisible ${n(x)}$?",
                f"{RO('Por ' + ', '.join(f'${q}$' for q in ds) if ds else 'Por ninguno')}.")
    q = r.choice([3, 9]); base = r.randint(100, 999) * 10
    dig = [c for c in range(10) if (base + c * 0) and (sum(map(int, str(base)[:-1])) + c) % q == 0]
    t = str(base)[:-1]
    return ("A", "practica", "Resolver problemas", f"¿Qué dígitos pueden ir en el recuadro para que ${t}\\square$ sea divisible por ${q}$?",
            f"${RO(',\\ '.join(map(str, dig)))}$")


def div04(r):
    x = r.randint(1000, 99999)
    ds = [q for q in (4, 6, 8) if x % q == 0]
    if r.random() < .6:
        return ("M", "practica", "Resolver problemas", f"¿Por cuáles de los números $4$, $6$, $8$ es divisible ${n(x)}$?",
                f"{RO('Por ' + ', '.join(f'${q}$' for q in ds) if ds else 'Por ninguno')}.")
    q = r.choice([4, 6]); a, b = r.randint(1, 9), r.randint(10, 99)
    dig = [c for c in range(10) if int(f"{a}{c}{b}") % q == 0]
    if not dig:
        return None
    return ("A", "practica", "Resolver problemas", f"¿Qué dígitos pueden ir en el recuadro para que ${a}\\square{b}$ sea divisible por ${q}$?",
            f"${RO(',\\ '.join(map(str, dig))) }$")


def div05(r):
    k = r.randint(0, 2)
    if k == 0:
        x = r.randint(11, 97)
        pr = all(x % q for q in range(2, int(x ** .5) + 1))
        return ("B", "practica", "Argumentar", f"¿Es ${x}$ primo o compuesto? Justifica.",
                f"{RO('Primo')}: sus únicos divisores son $1$ y ${x}$." if pr else
                f"{RO('Compuesto')}: es divisible por ${min(q for q in range(2, x) if x % q == 0)}$.")
    x = r.choice([a * b for a in (2, 3, 4, 5, 6, 8, 9, 12) for b in (5, 6, 7, 9, 10, 11, 14, 15)])
    return ("M", "practica", "Resolver problemas", f"Descompón ${n(x)}$ en factores primos.", f"${n(x)}={RO(fact_tex(x))}$",
            "Clasifica el número o descomponlo en factores primos, según se pida.")


def div06(r):
    a = r.choice([10, 20, 30, 40, 50, 60, 70, 80, 100, 110, 120]); b = a + r.choice([20, 30, 40])
    ps = [p for p in primos_hasta(b) if p > a]
    if r.random() < .7:
        return ("M", "practica", "Resolver problemas", f"¿Cuántos números primos hay entre ${a}$ y ${b}$? Escríbelos.",
                f"${RO(len(ps))}$: " + ",\\ ".join(f"${p}$" for p in ps).replace("$,\\ $", ",\\ "))
    m = r.choice([60, 90, 130, 150, 200, 250, 300])
    hasta = [p for p in primos_hasta(m) if p * p <= m]; sig = next(p for p in primos_hasta(400) if p * p > m)
    return ("A", "practica", "Argumentar", f"Para encontrar con la criba todos los primos hasta ${m}$, ¿los múltiplos de qué primos basta tachar? Explica.",
            f"Los de {RO(', '.join(f'${p}$' for p in hasta))}: el siguiente primo, ${sig}$, cumple ${sig}^2={sig * sig}>{m}$.")


def div07(r):
    if r.random() < .5:
        a, b = r.randint(3, 15), r.randint(3, 15)
        if a == b:
            return None
        l = a * b // math.gcd(a, b)
        return ("M", "practica", "Resolver problemas", f"Escribe los tres primeros múltiplos comunes de ${a}$ y ${b}$. ¿Cuál es el menor?",
                f"${l},\\ {2 * l},\\ {3 * l}$; el menor es ${RO(l)}$.")
    g = r.choice([2, 3, 4, 6, 12]); a, b, c = (g * x for x in r.sample([2, 3, 5, 7], 3))
    dv = [x for x in range(1, g + 1) if g % x == 0]
    return ("A", "practica", "Resolver problemas", f"Escribe los divisores comunes de ${a}$, ${b}$ y ${c}$.", f"${RO(',\\ '.join(map(str, dv)))}$")


def div09(r):
    a, b = r.randint(12, 120), r.randint(12, 120)
    if a == b:
        return None
    g, l = math.gcd(a, b), a * b // math.gcd(a, b)
    dif = "B" if max(a, b) < 40 else ("M" if max(a, b) < 90 else "A")
    return (dif, "practica", "Resolver problemas", f"Descompón en factores primos y calcula el MCD y el m.c.m. de ${a}$ y ${b}$.",
            f"${a}={fact_tex(a)}$; ${b}={fact_tex(b)}$. MCD $={RO(n(g))}$; m.c.m. $={RO(n(l))}$.")


def div10(r):
    a, b = r.randint(4, 40), r.randint(4, 40)
    if a == b:
        return None
    g = math.gcd(a, b)
    if r.random() < .6:
        return ("B", "practica", "Argumentar", f"¿Son ${a}$ y ${b}$ primos entre sí? Justifica.",
                f"{RO('Sí')}: su MCD es $1$." if g == 1 else f"{RO('No')}: su MCD es ${g}$.")
    if g != 1:
        return None
    return ("M", "practica", "Resolver problemas", f"${a}$ y ${b}$ son primos entre sí. Calcula su m.c.m. sin descomponer.", f"${a}\\cdot{b}={RO(n(a * b))}$")


def div11(r):
    a, b = r.randint(4, 30), r.randint(4, 30)
    if a == b or math.gcd(a, b) == 1:
        return None
    if r.random() < .5:
        return ("M", "problema_rutinario", "Modelar",
                f"Un piso rectangular de ${a}$ dm por ${b}$ dm se cubre con baldosas cuadradas iguales, lo más grandes posible. ¿Cuánto mide el lado de cada baldosa?",
                f"Se reparte: MCD$({a},{b})={math.gcd(a, b)}$: {RO(f'${math.gcd(a, b)}$ dm')}.")
    return ("M", "problema_rutinario", "Modelar",
            f"Dos luces parpadean cada ${a}$ y cada ${b}$ segundos. Si ahora parpadean juntas, ¿en cuántos segundos vuelven a parpadear juntas?",
            f"Se repite: m.c.m.$({a},{b})={RO(a * b // math.gcd(a, b))}$ s.")


def div12(r):
    k = r.randint(0, 2)
    if k == 0:
        x = r.choice([12, 18, 20, 24, 28, 30, 40, 45, 48])
        dv = [i for i in range(1, x + 1) if x % i == 0]
        return ("M", "problema_rutinario", "Modelar", f"Se quieren repartir ${x}$ lápices en cajas con la misma cantidad, sin que sobren. ¿De cuántas maneras se puede hacer?",
                f"De ${RO(len(dv))}$ maneras (los divisores de ${x}$): " + ",\\ ".join(f"${i}$" for i in dv) + " cajas.")
    if k == 1:
        a, b = r.choice([(3, 4), (4, 6), (5, 6), (3, 5), (6, 8), (4, 5)])
        l = a * b // math.gcd(a, b)
        return ("A", "problema_no_rutinario", "Modelar", f"Al ordenar unas fichas en grupos de ${a}$ o de ${b}$ siempre sobran $2$. ¿Cuál es la menor cantidad posible de fichas mayor que $2$?",
                f"m.c.m.$({a},{b})={l}$ y sobran $2$: {RO(f'${l + 2}$ fichas')}.")
    a, b, c = r.choice([(2, 3, 4), (2, 3, 5), (3, 4, 6), (2, 5, 6), (4, 6, 9)])
    l = math.lcm(a, b, c); lo = l * r.randint(1, 3)
    return ("B", "problema_no_rutinario", "Modelar", f"Un grupo se puede ordenar en filas de ${a}$, de ${b}$ o de ${c}$ sin que sobre nadie. Si son entre ${lo - 5}$ y ${lo + l - 6}$, ¿cuántos son?",
            f"Múltiplo común de ${a}$, ${b}$ y ${c}$: m.c.m. $={l}$; son {RO(f'${lo}$')}.")


# ------------------------------------------------------------------ 7B · Enteros
def ent01(r):
    k = r.randint(0, 2)
    if k == 0:
        x = r.randint(2, 40) * 1000; t = r.choice(["un retiro", "una deuda", "un depósito", "un ahorro"])
        sg = "-" if t in ("un retiro", "una deuda") else "+"
        return ("B", "representacion", "Representar", f"Representa con un número entero: {t} de $\\$\\,{n(x)}$.", f"${RO(sg + n(x))}$")
    if k == 1:
        t = r.randint(-15, -1); s = r.randint(3, 20)
        return ("M", "practica", "Resolver problemas", f"La temperatura era de ${t}\\,^\\circ$C y subió ${s}\\,^\\circ$C. ¿Cuál es la temperatura ahora?",
                f"${t}+{s}={RO(n(t + s))}\\,^\\circ$C")
    a = r.randint(100, 900); b = r.randint(20, 200)
    return ("A", "representacion", "Argumentar", f"Un buzo está a ${b}$ m bajo el nivel del mar y un avión a ${n(a)}$ m sobre él. Represéntalos con enteros y calcula la distancia entre ellos.",
            f"$-{b}$ y $+{n(a)}$; distancia ${n(a)}-(-{b})={RO(n(a + b))}$ m.")


def ent04(r):
    a, b = r.randint(-30, 30), r.randint(-30, 30)
    if a == b:
        return None
    k = r.randint(0, 2)
    if k == 0:
        return ("M", "practica", "Resolver problemas", f"¿Cuál es la distancia entre ${a}$ y ${b}$ en la recta numérica?", f"$|{b}-{par(a)}|={RO(abs(a - b))}$")
    if k == 1:
        t = r.randint(2, 12)
        return ("A", "practica", "Resolver problemas", f"¿Qué números enteros están a ${t}$ unidades de distancia de ${a}$?", f"${RO(n(a - t))}$ y ${RO(n(a + t))}$")
    return ("B", "practica", "Resolver problemas", f"¿Cuál es la distancia entre ${-abs(a)}$ y $0$?", f"${RO(abs(a))}$")


def ent06(r):
    a, b = r.randint(-9, 9), nz(r, -9, 9)
    lado = lambda x: f"${abs(x)}$ a la {'derecha' if x > 0 else 'izquierda'}"
    if r.random() < .6:
        dif = "B" if a >= 0 and b > 0 else "M"
        return (dif, "representacion", "Representar", f"\\mbox{{${n(a)}+{par(b)}$}}", f"Desde ${a}$: {lado(b)}. Llega a ${RO(a + b)}$.")
    c = nz(r, -9, 9)
    return ("A", "representacion", "Representar", f"\\mbox{{${n(a)}+{par(b)}+{par(c)}$}}", f"Desde ${a}$: {lado(b)}, luego {lado(c)}. Llega a ${RO(a + b + c)}$.")


def ent07(r):
    a, b, c = nz(r, -25, 25), nz(r, -25, 25), nz(r, -25, 25); k = r.randint(0, 2)
    if k == 0:
        return ("B", "practica", "Resolver problemas", f"Calcula ${par(a)}+{par(b)}$ y ${par(b)}+{par(a)}$. ¿Qué propiedad de la adición se verifica?",
                f"Ambos dan ${n(a + b)}$: {RO('propiedad conmutativa')}.")
    if k == 1:
        return ("M", "practica", "Resolver problemas", f"Calcula $[{par(a)}+{par(b)}]+{par(c)}$ y ${par(a)}+[{par(b)}+{par(c)}]$. ¿Qué propiedad se verifica?",
                f"${n(a + b)}+{par(c)}={n(a + b + c)}$ y ${par(a)}+{par(b + c)}={n(a + b + c)}$: {RO('propiedad asociativa')}.")
    return ("A", "practica", "Resolver problemas", f"Encuentra el número que falta y nombra la propiedad: ${par(a)}+\\square=0$",
            f"${RO(n(-a))}$: {RO('elemento inverso aditivo (opuesto)')}.")


def ent09(r):
    a, b = r.randint(-60, 60) * 1000, r.randint(-60, 60) * 1000
    if a == b:
        return None
    if r.random() < .5:
        v = b - a
        return ("M", "problema_rutinario", "Modelar", f"El saldo de una cuenta pasó de ${n(a)}$ pesos a ${n(b)}$ pesos. ¿Cuál fue la variación?",
                f"${n(b)}-{par(a)}={RO(('+' if v > 0 else '') + n(v))}$ pesos")
    t1, t2 = r.randint(-20, 5), r.randint(-5, 30)
    return ("A" if t1 < 0 else "B", "problema_rutinario", "Modelar", f"En una ciudad la mínima fue ${t1}\\,^\\circ$C y la máxima ${t2}\\,^\\circ$C. ¿Cuál fue la diferencia de temperatura?",
            f"${t2}-{par(t1)}={RO(t2 - t1)}\\,^\\circ$C")


def ent10(r):
    m = r.randint(4, 6); ts = [nz(r, -25, 25) for _ in range(m)]
    ops = [r.choice(["+", "-"]) for _ in range(m - 1)]
    exp = n(ts[0]); val = ts[0]
    for o, t in zip(ops, ts[1:]):
        exp += f"{o}{par(t)}"; val += t if o == "+" else -t
    return ("M" if m < 6 else "A", "practica", "Resolver problemas", f"\\mbox{{${exp}$}}", f"${RO(n(val))}$")


def ent12(r):
    a, x = nz(r, -40, 40), nz(r, -40, 40)
    k = r.randint(0, 2)
    if k == 0:
        return ("B", "numero_que_falta", "Resolver problemas", f"\\mbox{{${n(a)}+\\square={n(a + x)}$}}", f"${RO(n(x))}$")
    if k == 1:
        return ("A", "numero_que_falta", "Resolver problemas", f"\\mbox{{$\\square-{par(a)}={n(x - a)}$}}", f"${RO(n(x))}$")
    return ("A", "numero_que_falta", "Resolver problemas", f"\\mbox{{${n(a)}-\\square={n(a - x)}$}}", f"${RO(n(x))}$")


# ------------------------------------------------------------------ 7B · Fracciones
def frac03(r):
    p, q = r.randint(1, 11), r.randint(2, 13)
    if p >= q or math.gcd(p, q) > 1:
        return None
    m = r.randint(2, 12)
    dif = "B" if m < 6 else ("M" if m < 10 else "A")
    return (dif, "practica", "Resolver problemas", f"Simplifica al máximo $\\dfrac{{{p * m}}}{{{q * m}}}$.", f"${RO(fr(F(p, q)))}$")


def frac06(r):
    q = r.randint(3, 9); a = r.randint(1, q - 1); b = a + 1
    k = r.randint(0, 2)
    if k == 0:
        fs = sorted(r.sample(range(1, q * 2), 3))
        return ("B", "representacion", "Representar", "Ubica en una misma recta numérica: " + ",\\ ".join(f"$\\dfrac{{{x}}}{{{q}}}$" for x in fs) + ".",
                f"Cada unidad en ${q}$ partes iguales: marcas {RO(', '.join(f'${x}$' for x in fs))} desde $0$.")
    if k == 1:
        return ("A", "representacion", "Representar", f"¿Qué fracción está justo a mitad de camino entre $\\dfrac{{{a}}}{{{q}}}$ y $\\dfrac{{{b}}}{{{q}}}$ en la recta numérica?",
                f"${RO(fr(F(a + b, 2 * q)))}$")
    m = r.randint(1, 3); x = r.randint(1, q - 1)
    return ("M", "representacion", "Representar", f"¿Entre qué números enteros consecutivos está $\\dfrac{{{m * q + x}}}{{{q}}}$ en la recta numérica?",
            f"Entre ${RO(m)}$ y ${RO(m + 1)}$ (es ${m}\\tfrac{{{x}}}{{{q}}}$).")


def frac09(r):
    a, b, c, e = r.randint(1, 9), r.randint(2, 9), r.randint(1, 9), r.randint(2, 9)
    if F(a, b) == 1 or F(c, e) == 1:
        return None
    if r.random() < .5:
        x, y = F(a, b), F(c, e)
        return ("A", "practica", "Resolver problemas", f"Calcula $\\left({fr(x)}:{fr(y)}\\right):2$",
                f"${RO(fr(x / y / 2))}$")
    x, y = F(a, b), F(c, e)
    return ("A", "problema_rutinario", "Resolver problemas", f"¿Cuántas botellas de ${fr(y)}$ litro se llenan con ${fr(x * 6)}$ litros? Resuelve con una división de fracciones.",
            f"${fr(x * 6)}:{fr(y)}={RO(fr(x * 6 / y))}$", "Resuelve el problema con una división de fracciones.")


# ------------------------------------------------------------------ 7B · Porcentajes
def porc03(r):
    p = r.choice([50, 25, 10, 20, 1]); base = r.randint(2, 99) * {50: 2, 25: 4, 10: 10, 20: 5, 1: 100}[p]
    k = r.randint(0, 2)
    if k == 0:
        return ("B", "calculo_mental", "Resolver problemas", f"Calcula mentalmente el ${p}\\%$ de ${n(base)}$.", f"${RO(n(base * p // 100))}$")
    if k == 1:
        if p not in (10, 20):
            return None
        return ("M", "calculo_mental", "Resolver problemas", f"Calcula mentalmente el ${p * 3 if p in (10, 20) else p}\\%$ de ${n(base)}$ usando el ${p}\\%$.",
                f"${p}\\%$ es ${n(base * p // 100)}$" + (f"; por $3$: ${RO(n(base * p * 3 // 100))}$" if p in (10, 20) else f": ${RO(n(base * p // 100))}$"))
    v = base * p // 100
    return ("A", "calculo_mental", "Resolver problemas", f"Si el ${p}\\%$ de un número es ${n(v)}$, ¿cuál es el número?", f"${n(v)}\\cdot{100 // p}={RO(n(base))}$")


def porc10(r):
    a, b = r.randint(10, 40), r.randint(10, 40)
    x, y = r.randint(3, a - 2), r.randint(3, b - 2)
    if F(x, a) == F(y, b):
        return None
    pa, pb = x / a * 100, y / b * 100
    dif = "A" if not (100 % a == 0 and 100 % b == 0) else "M"
    return (dif, "practica", "Resolver problemas", f"En el curso A, ${x}$ de ${a}$ estudiantes practican deporte; en el curso B, ${y}$ de ${b}$. ¿Qué curso tiene mayor porcentaje?",
            f"A: ${d(pa, 1)}\\%$; B: ${d(pb, 1)}\\%$. Mayor en {RO('A' if pa > pb else 'B')}.")


def porc10b(r):
    p, q = r.randint(1, 9), r.choice([2, 4, 5, 10, 20, 25]); c = r.randint(5, 95)
    if p >= q or math.gcd(p, q) > 1 or F(p, q) * 100 == c:
        return None
    v = float(F(p, q)) * 100
    return ("B", "practica", "Resolver problemas", f"¿Qué es mayor: $\\dfrac{{{p}}}{{{q}}}$ o el ${c}\\%$?",
            f"$\\dfrac{{{p}}}{{{q}}}={d(v, 1)}\\%$: es mayor {RO(f'$\\dfrac{{{p}}}{{{q}}}$' if v > c else f'el ${c}\\%$')}.")


def porc11(r):
    if r.random() < .5:
        p = r.choice([5, 10, 15, 20, 25, 30, 35, 40, 45, 60, 75, 12.5, 37.5, 2.5])
        return ("M", "representacion", "Representar", f"¿Cuántos grados mide el sector de un gráfico circular que representa el ${d(p, 1)}\\%$?",
                f"$\\dfrac{{{d(p, 1)}}}{{100}}\\cdot360={RO(d(p * 3.6, 1) + '^\\circ')}$")
    g = r.choice([18, 36, 54, 72, 90, 108, 144, 162, 180, 198, 216, 252, 270, 288, 324])
    return ("B" if g in (90, 180, 270) else "A", "practica", "Resolver problemas", f"Un sector de un gráfico circular mide ${g}^\\circ$. ¿Qué porcentaje representa?",
            f"$\\dfrac{{{g}}}{{360}}\\cdot 100={RO(d(g / 3.6, 1) + '\\%')}$")


# ------------------------------------------------------------------ 7B · Potencias de base 10
def p7pot01(r):
    e = r.randint(2, 9)
    if r.random() < .5:
        return ("B", "practica", "Resolver problemas", f"En $10^{{{e}}}$, ¿cuál es la base, cuál el exponente y cuál el valor?",
                f"Base $10$, exponente ${e}$, valor ${RO(n(10 ** e))}$.")
    return ("M", "practica", "Resolver problemas", "Escribe como potencia de $10$: $" + "\\cdot ".join(["10"] * e) + "$", f"${RO(f'10^{{{e}}}')}$")


def p7pot03(r):
    e = r.randint(1, 7); k = r.randint(0, 2)
    if k == 0:
        return ("B", "practica", "Resolver problemas", f"\\mbox{{$10^0+10^{{{e}}}$}}", f"${RO(n(1 + 10 ** e))}$")
    if k == 1:
        c = r.randint(2, 9)
        return ("M", "practica", "Resolver problemas", f"\\mbox{{${c}\\cdot10^0\\cdot10^{{{e}}}$}}", f"${RO(n(c * 10 ** e))}$")
    c = r.randint(2, 9)
    return ("A", "practica", "Resolver problemas", f"\\mbox{{${c}\\cdot10^{{\\square}}+1\\cdot10^0={n(c * 10 ** e + 1)}$}}", f"${RO(e)}$",
            "Calcula el resultado o completa el patrón.")


def p7pot06(r):
    m = r.randint(3, 6); ds = [r.randint(1, 9)] + [r.choice([0, 0, r.randint(1, 9)]) for _ in range(m)]
    if sum(1 for c in ds if c) < 3:
        return None
    num = int("".join(map(str, ds))); L = len(ds) - 1
    t = "+".join(f"{c}\\cdot10^{{{L - i}}}" for i, c in enumerate(ds) if c)
    return ("B" if m == 3 else "M", "practica", "Resolver problemas", f"Compón: ${t}$", f"${RO(n(num))}$")


def p7pot11(r):
    a, b = r.randint(11, 99) / 10, r.randint(11, 99) / 10; e, f = r.randint(3, 12), r.randint(3, 12)
    va, vb = a * 10 ** e, b * 10 ** f
    if va == vb:
        return None
    if r.random() < .6:
        return ("B" if e != f else "M", "practica", "Resolver problemas", f"\\mbox{{${d(a, 1)}\\cdot10^{{{e}}}\\ \\square\\ {d(b, 1)}\\cdot10^{{{f}}}$}}",
                f"${RO('<' if va < vb else '>')}$")
    xs = [(r.randint(11, 99) / 10, r.randint(3, 12)) for _ in range(3)] + [(a, e)]
    if len({x * 10 ** y for x, y in xs}) < 4:
        return None
    t = lambda x: f"{d(x[0], 1)}\\cdot10^{{{x[1]}}}"
    return ("A", "practica", "Resolver problemas", "Ordena de menor a mayor: " + ",\\ ".join(f"${t(x)}$" for x in xs) + ".",
            f"${RO('<'.join(t(x) for x in sorted(xs, key=lambda x: x[0] * 10 ** x[1])))}$")


# ------------------------------------------------------------------ 8B · Enteros
def e8_02(r):
    b = r.randint(2, 9)
    if r.random() < .6:
        return ("M", "representacion", "Argumentar",
                f"Completa el patrón y explica la regla: $2\\cdot(-{b})={-2 * b}$, \\ $1\\cdot(-{b})=\\square$, \\ $0\\cdot(-{b})=\\square$, \\ $(-1)\\cdot(-{b})=\\square$, \\ $(-2)\\cdot(-{b})=\\square$",
                f"${RO(f'{-b},\\ 0,\\ {b},\\ {2 * b}')}$: el producto aumenta en ${b}$ cada vez.")
    a = r.randint(2, 9)
    return ("A", "representacion", "Argumentar", f"Usa que $(-{a})\\cdot{b}+(-{a})\\cdot(-{b})=(-{a})\\cdot 0=0$ para explicar cuánto vale $(-{a})\\cdot(-{b})$.",
            f"$(-{a})\\cdot{b}={-a * b}$; para que la suma dé $0$, $(-{a})\\cdot(-{b})$ debe ser ${RO(a * b)}$.")


def e8_03(r):
    x = nz(r, -99, 99); k = r.randint(0, 2)
    if k == 0:
        c = r.choice([0, 1, -1])
        return ("B", "practica", "Resolver problemas", f"\\mbox{{${par(c)}\\cdot {par(x)}$}}", f"${RO(n(c * x))}$")
    fs = [nz(r, -6, 6) for _ in range(r.randint(3, 4))] + [-1]
    r.shuffle(fs); v = math.prod(fs)
    return ("M", "practica", "Resolver problemas", "\\mbox{$" + "\\cdot ".join(par(f) for f in fs) + "$}", f"${RO(n(v))}$")


def e8_04(r):
    neg, pos = r.randint(1, 40), r.randint(2, 10)
    if r.random() < .6:
        return ("B", "practica", "Argumentar", f"Un producto tiene ${neg}$ factores negativos y ${pos}$ positivos (ninguno es cero). ¿Qué signo tiene el resultado? Justifica.",
                f"{RO('Positivo' if neg % 2 == 0 else 'Negativo')}: la cantidad de factores negativos (${neg}$) es {'par' if neg % 2 == 0 else 'impar'}.",
                "Responde sobre el signo o la propiedad que se pregunta y justifica tu respuesta.")
    e = r.randint(2, 15)
    return ("A", "practica", "Resolver problemas", f"Sin calcular, ¿qué signo tiene $(-1)^{{{e}}}\\cdot(-3)^{{{e + 1}}}$?",
            f"{RO('Positivo' if (2 * e + 1) % 2 == 0 else 'Negativo')}: hay ${2 * e + 1}$ factores negativos.", "Calcula el producto o determina su signo sin calcular.")


def e8_06(r):
    a, b = nz(r, -12, 12), nz(r, -12, 12)
    if abs(a) < 2 or abs(b) < 2:
        return None
    if r.random() < .5:
        return ("B", "practica", "Resolver problemas", f"Escribe una división que corresponda a ${par(a)}\\cdot {par(b)}={n(a * b)}$.", f"${RO(f'{n(a * b)}:{par(a)}={n(b)}')}$")
    return ("M", "practica", "Resolver problemas", f"Comprueba, usando una multiplicación, que ${par(a * b)}:{par(a)}={n(b)}$.", f"${RO(f'{par(a)}\\cdot {par(b)}={n(a * b)}')}$")


def e8_07(r):
    a, b, c = nz(r, -9, 9), nz(r, -9, 9), nz(r, -9, 9); k = r.randint(0, 2)
    if min(abs(a), abs(b), abs(c)) < 2:
        return None
    if k == 0:
        return ("B", "practica", "Resolver problemas", f"Calcula ${par(a)}\\cdot{par(b)}$ y ${par(b)}\\cdot{par(a)}$. ¿Qué propiedad se verifica?",
                f"Ambos dan ${n(a * b)}$: {RO('propiedad conmutativa')}.", "Calcula como se indica y escribe qué propiedad de la multiplicación se verifica.")
    if k == 1:
        return ("M", "practica", "Resolver problemas", f"Calcula $[{par(a)}\\cdot {par(b)}]\\cdot{par(c)}$ y ${par(a)}\\cdot[{par(b)}\\cdot{par(c)}]$. ¿Qué propiedad se verifica?",
                f"Ambos dan ${n(a * b * c)}$: {RO('propiedad asociativa')}.")
    return ("A", "practica", "Resolver problemas", f"Calcula ${par(a)}\\cdot[{par(b)}+{par(c)}]$ y ${par(a)}\\cdot{par(b)}+{par(a)}\\cdot{par(c)}$. ¿Qué propiedad se verifica?",
            f"Ambos dan ${n(a * (b + c))}$: {RO('propiedad distributiva')}.", "Calcula como se indica y escribe qué propiedad se verifica.")


def e8_08(r):
    a, k = nz(r, -15, 15), nz(r, -9, 9)
    if abs(a) == 1 or abs(k) == 1:
        return None
    if r.random() < .6:
        return ("M", "practica", "Argumentar", f"¿Es ${n(a * k)}$ múltiplo de ${n(a)}$? Justifica con una multiplicación.", f"{RO('Sí')}: ${par(a)}\\cdot {par(k)}={n(a * k)}$.")
    x = r.choice([6, 8, 10, 15, 18, 20])
    dv = [i for i in range(1, x + 1) if x % i == 0]
    return ("B", "practica", "Resolver problemas", f"Escribe todos los divisores enteros de $-{x}$.", f"${RO(',\\ '.join(f'\\pm{i}' for i in dv))}$")


def e8_10(r):
    a, b, c = nz(r, -15, 15), nz(r, -15, 15), nz(r, -9, 9)
    if r.random() < .5:
        return ("M", "practica", "Resolver problemas", f"\\mbox{{$-({n(a)}+{par(b)})\\cdot {par(c)}$}}", f"${RO(n(-(a + b) * c))}$")
    e = nz(r, -9, 9)
    return ("A", "practica", "Resolver problemas", f"\\mbox{{${n(c)}-[{par(a)}-({n(b)}+{par(e)})]$}}", f"${RO(n(c - (a - (b + e))))}$")


def e8_11(r):
    m = r.randint(3, 6); xs = [r.randint(-12, 8) for _ in range(m)]
    s = sum(xs)
    if s % m:
        xs[-1] -= s % m; s = sum(xs)
    if r.random() < .5:
        return ("B" if m <= 4 else "M", "problema_rutinario", "Modelar", "Calcula el promedio de: " + ",\\ ".join(f"${x}$" for x in xs) + ".", f"$({s}):{m}={RO(s // m)}$")
    return ("A", "problema_rutinario", "Modelar", f"Las temperaturas mínimas de {m} días fueron " + ", ".join(f"${x}$" for x in xs) + " $^\\circ$C. Calcula la temperatura mínima promedio.",
            f"$({s}):{m}={RO(s // m)}\\,^\\circ$C", "Escribe la operación con números enteros que resuelve el problema, calcula y responde con una oración completa.")


def e8_12(r):
    a, d_ = r.randint(-20, 20), nz(r, -9, 9)
    if r.random() < .6:
        t = [a + d_ * i for i in range(4)]
        return ("B", "practica", "Resolver problemas", "Escribe los dos términos siguientes: " + ",\\ ".join(f"${x}$" for x in t) + ",\\ \\dots",
                f"${RO(f'{a + 4 * d_},\\ {a + 5 * d_}')}$ (se suma ${d_}$).")
    a, m = nz(r, -4, 4), r.choice([-2, -3])
    t = [a * m ** i for i in range(4)]
    return ("M", "practica", "Resolver problemas", "Escribe el término siguiente: " + ",\\ ".join(f"${x}$" for x in t) + ",\\ \\dots", f"${RO(n(a * m ** 4))}$ (se multiplica por ${m}$).")


# ------------------------------------------------------------------ 8B · Porcentaje, potencias, raíces
def p8porc04(r):
    p = r.choice([0.5, 1, 2, 2.5, 3, 4, 5, 8, 12, 15, 20, 25, 30, 40, 60, 150, 200])
    up = r.random() < .5 or p >= 100
    f = 1 + p / 100 if up else 1 - p / 100
    dif = "B" if p in (10, 20, 25, 30, 40, 5) else ("A" if p >= 100 or p < 1 else "M")
    return (dif, "practica", "Resolver problemas", f"Factor ${d(f, 3)}$", f"{RO(('aumento' if up else 'disminución') + f' de ${d(p, 1)}\\%$')}")


def p8pot02(r):
    x = r.randint(11, 40); k = r.randint(0, 2)
    if k == 0:
        return ("B", "practica", "Resolver problemas", f"\\mbox{{${x}^2$}}", f"${RO(n(x * x))}$")
    if k == 1:
        return ("M", "practica", "Resolver problemas", f"Un cuadrado tiene lado ${x}$ cm. ¿Cuál es su área?", f"${RO(n(x * x))}$ cm$^2$")
    m = r.choice([2, 3])
    return ("A", "practica", "Resolver problemas", f"El área de un cuadrado es ${n(x * x)}$ cm$^2$. Si su lado se multiplica por ${m}$, ¿cuál es la nueva área?",
            f"${m * x}^2={RO(n((m * x) ** 2))}$ cm$^2$ (se multiplica por ${m * m}$).")


def p8raiz02(r):
    x = r.randint(6, 30); k = r.randint(0, 2)
    if k == 0:
        return ("B", "problema_rutinario", "Modelar", f"Un cuadrado tiene área ${n(x * x)}$ cm$^2$. ¿Cuánto mide su lado?", f"$\\sqrt{{{n(x * x)}}}={RO(x)}$ cm")
    if k == 1:
        return ("M", "problema_rutinario", "Modelar", f"Con ${n(x * x)}$ baldosas cuadradas iguales se quiere armar un cuadrado. ¿Cuántas baldosas van en cada lado?",
                f"$\\sqrt{{{n(x * x)}}}={RO(x)}$ baldosas")
    s = r.randint(1, 2 * x)
    return ("A", "problema_rutinario", "Modelar", f"¿Se puede armar un cuadrado completo con ${n(x * x + s)}$ baldosas? Si no, ¿cuántas sobran al armar el más grande posible?",
            f"{RO('No')}: el más grande es de ${x}\\times{x}={n(x * x)}$; sobran ${RO(s)}$.")


PLANTILLAS = {
    "1M-EST-DOS-06": [dos06_b, dos06_b2, dos06_m, dos06_a],
    "1M-EST-PROB-07": [prob07],
    "1M-NUM-POT-01": [pot01], "1M-NUM-POT-03": [pot03], "1M-NUM-POT-04": [pot04], "1M-NUM-POT-07": [pot07], "1M-NUM-POT-13": [pot13],
    "2M-ALG-ECUAD-01": [ecuad01], "2M-ALG-FCUAD-09": [fcuad09],
    "2M-NUM-LOG-04": [log04], "2M-NUM-LOG-05": [log05], "2M-NUM-LOG-06": [log06], "2M-NUM-LOG-08": [log08],
    "2M-NUM-POT-02": [pot02], "2M-NUM-POT-06": [pot06], "2M-NUM-RAIZ-04": [raiz04],
    "2M-NUM-REAL-03": [real03], "2M-NUM-REAL-08": [real08], "2M-NUM-REAL-12": [real12],
    "3M-NUM-COMP-04": [comp04], "3M-NUM-COMP-06": [comp06], "3M-NUM-COMP-07": [comp07], "3M-NUM-COMP-08": [comp08],
    "3M-NUM-COMP-12": [comp12], "3M-NUM-COMP-13": [comp13], "3M-NUM-COMP-14": [comp14],
    "4M-EST-BIN-01": [bin01], "4M-NUM-FIN-07": [fin07], "4M-NUM-FIN-14": [fin14, fin14b],
    "7B-EST-PROB-01": [p701], "7B-EST-PROB-05": [p705], "7B-EST-PROB-07": [p707],
    "7B-NUM-DIV-02": [div02], "7B-NUM-DIV-03": [div03], "7B-NUM-DIV-04": [div04], "7B-NUM-DIV-05": [div05], "7B-NUM-DIV-06": [div06],
    "7B-NUM-DIV-07": [div07], "7B-NUM-DIV-09": [div09], "7B-NUM-DIV-10": [div10], "7B-NUM-DIV-11": [div11], "7B-NUM-DIV-12": [div12],
    "7B-NUM-ENT-01": [ent01], "7B-NUM-ENT-04": [ent04], "7B-NUM-ENT-06": [ent06], "7B-NUM-ENT-07": [ent07], "7B-NUM-ENT-09": [ent09],
    "7B-NUM-ENT-10": [ent10], "7B-NUM-ENT-12": [ent12],
    "7B-NUM-FRAC-03": [frac03], "7B-NUM-FRAC-06": [frac06], "7B-NUM-FRAC-09": [frac09],
    "7B-NUM-PORC-03": [porc03], "7B-NUM-PORC-10": [porc10, porc10b], "7B-NUM-PORC-11": [porc11],
    "7B-NUM-POT-01": [p7pot01], "7B-NUM-POT-03": [p7pot03], "7B-NUM-POT-06": [p7pot06], "7B-NUM-POT-11": [p7pot11],
    "8B-NUM-ENT-02": [e8_02], "8B-NUM-ENT-03": [e8_03], "8B-NUM-ENT-04": [e8_04], "8B-NUM-ENT-06": [e8_06], "8B-NUM-ENT-07": [e8_07],
    "8B-NUM-ENT-08": [e8_08], "8B-NUM-ENT-10": [e8_10], "8B-NUM-ENT-11": [e8_11], "8B-NUM-ENT-12": [e8_12],
    "8B-NUM-PORC-04": [p8porc04], "8B-NUM-POT-02": [p8pot02], "8B-NUM-RAIZ-02": [p8raiz02],
}
