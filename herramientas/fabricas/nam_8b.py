"""nam_8b.py · Generadores de la ampliación de Números para 8° básico."""
from fractions import Fraction as Q

from algebra_ampliacion import S
from nam_util import (num, fr, mixto, Z, ZQ, DEC, DQ, PES, M, MB, divisores, fact_tex, mcd, lista, a, F, P, C,
                      factores)

# ============================================================================ 8° ENTEROS: MULTIPLICACIÓN Y DIVISIÓN


def nz(r, lo, hi):
    while True:
        v = r.randint(lo, hi)
        if v:
            return v


def g_e8_mult(d, r):
    if d == "B":
        x, y = nz(r, -12, 12), nz(r, -12, 12)
        if x > 0 and y > 0:
            return None
        return MB(f"{Z(x)}\\cdot {Z(y)}"), M(num(x * y))
    if d == "M":
        x, y = nz(r, -40, -11), nz(r, -15, 15)
        return MB(f"{Z(x)}\\cdot {Z(y)}"), M(num(x * y))
    x, y = nz(r, -12, 12), nz(r, -12, 12)
    return MB(f"\\square\\cdot {Z(y)}={num(x * y)}"), M(num(x))


def g_e8_patron(d, r):
    b = nz(r, -9, -2)
    if d == "B":
        return (f"Completa el patrón: $2\\cdot{Z(b)}={num(2 * b)}$, \\ $1\\cdot{Z(b)}={num(b)}$, \\ $0\\cdot{Z(b)}=\\square$, "
                f"\\ $(-1)\\cdot{Z(b)}=\\square$", M("0") + " y " + M(num(-b)))
    if d == "M":
        return (f"Completa el patrón y explica la regla: $3\\cdot{Z(b)}={num(3 * b)}$, \\ $2\\cdot{Z(b)}={num(2 * b)}$, "
                f"\\ $1\\cdot{Z(b)}=\\square$, \\ $0\\cdot{Z(b)}=\\square$, \\ $(-1)\\cdot{Z(b)}=\\square$, \\ "
                f"$(-2)\\cdot{Z(b)}=\\square$",
                M(f"{num(b)},\\ 0,\\ {num(-b)},\\ {num(-2 * b)}") + f": el producto aumenta en ${-b}$ cada vez.")
    c = r.randint(2, 9)
    return (f"Usa que ${Z(b)}\\cdot{c}+{Z(b)}\\cdot{Z(-c)}={Z(b)}\\cdot 0=0$ para explicar cuánto vale ${Z(b)}\\cdot{Z(-c)}$.",
            f"${Z(b)}\\cdot{c}={num(b * c)}$; para que la suma dé $0$, ${Z(b)}\\cdot{Z(-c)}$ debe ser ${num(-b * c)}$.")


def g_e8_01(d, r):
    x = nz(r, -99, 99)
    if d == "B":
        k = r.choice([0, 1, -1])
        return MB(f"{Z(k)}\\cdot {Z(x)}"), M(num(k * x))
    if d == "M":
        y = nz(r, -50, 50)
        return MB(f"(-1)\\cdot {Z(x)}\\cdot {Z(y)}"), M(num(-x * y))
    n = r.randint(10, 51)
    return (f"¿Cuánto vale $(-1)^{{{n}}}$? ¿Y $(-1)\\cdot(-1)\\cdot\\ldots\\cdot(-1)$ con ${n + 1}$ factores?",
            M(num((-1) ** n)) + " y " + M(num((-1) ** (n + 1))))


def g_e8_signo(d, r):
    n = {"B": 3, "M": 4, "A": 5}[d]
    v = [nz(r, -6, 6) for _ in range(n)]
    p = 1
    for x in v:
        p *= x
    if d != "A" and min(v) > 0:
        return None
    if d == "A":
        k = r.randint(5, 30)
        return (f"Sin calcular, ¿qué signo tiene un producto de ${k}$ factores negativos y ${r.randint(2, 9)}$ positivos?",
                ("Positivo" if k % 2 == 0 else "Negativo") + f": hay ${k}$ factores negativos, cantidad "
                + ("par." if k % 2 == 0 else "impar."))
    return MB("\\cdot ".join(Z(x) for x in v)), M(num(p))


def g_e8_div(d, r):
    q, y = nz(r, -15, 15), nz(r, -12, 12)
    x = q * y
    if d == "B":
        return MB(f"{Z(x)}:{Z(y)}"), M(num(q))
    if d == "M":
        q, y = nz(r, -25, 25), nz(r, -25, -6)
        return MB(f"{Z(q * y)}:{Z(y)}"), M(num(q))
    return MB(f"{Z(x)}:\\square={num(q)}"), M(num(y))


def g_e8_reldiv(d, r):
    q, y = nz(r, -12, 12), nz(r, -12, 12)
    x = q * y
    if d == "B":
        return f"Escribe la división que corresponde a ${Z(y)}\\cdot {Z(q)}={num(x)}$.", M(f"{Z(x)}:{Z(y)}={num(q)}")
    if d == "M":
        return (f"Comprueba, usando una multiplicación, que ${Z(x)}:{Z(y)}={num(q)}$.", M(f"{Z(y)}\\cdot {Z(q)}={num(x)}"))
    return (f"¿Es cierto que ${Z(x)}:{Z(y)}={num(-q)}$? Comprueba con una multiplicación.",
            f"No: ${Z(y)}\\cdot {Z(-q)}={num(-x)}\\neq {num(x)}$. El cociente es ${num(q)}$.")


def g_e8_prop(d, r):
    x, y, z = nz(r, -9, 9), nz(r, -9, 9), nz(r, -9, 9)
    if d == "B":
        return (f"Calcula ${Z(x)}\\cdot {Z(y)}$ y ${Z(y)}\\cdot {Z(x)}$. ¿Qué propiedad se verifica?",
                f"Ambos dan ${num(x * y)}$: propiedad conmutativa.")
    if d == "M":
        return (f"Calcula $[{Z(x)}\\cdot {Z(y)}]\\cdot {Z(z)}$ y ${Z(x)}\\cdot[{Z(y)}\\cdot {Z(z)}]$. ¿Qué propiedad se verifica?",
                f"Ambos dan ${num(x * y * z)}$: propiedad asociativa.")
    return (f"Calcula ${Z(x)}\\cdot[{Z(y)}+{Z(z)}]$ y ${Z(x)}\\cdot{Z(y)}+{Z(x)}\\cdot{Z(z)}$. ¿Qué propiedad se verifica?",
            f"Ambos dan ${num(x * (y + z))}$: propiedad distributiva.")


def g_e8_divis(d, r):
    n = r.choice([6, 8, 10, 12, 14, 15, 16, 18, 20])
    if d == "B":
        return f"Escribe todos los divisores enteros de ${-n}$.", M(lista([f"\\pm{x}" for x in divisores(n)]))
    if d == "M":
        k = r.randint(2, 9)
        return (f"¿Es ${num(-n * k)}$ múltiplo de ${num(-n)}$? Justifica con una multiplicación.",
                f"Sí: $({num(-n)})\\cdot {k}={num(-n * k)}$.")
    x, y = nz(r, -9, 9), nz(r, -9, 9)
    return (f"Encuentra dos números enteros cuyo producto sea ${num(x * y)}$ y cuya suma sea ${num(x + y)}$.",
            M(num(x)) + " y " + M(num(y)) + ".")


def g_e8_comb(d, r):
    x, y, z, w = nz(r, -9, 9), nz(r, -9, 9), nz(r, -9, 9), nz(r, -6, 6)
    if d == "B":
        e = a(x) * a(y) + a(z)
    elif d == "M":
        e = a(x) * P(a(y) - a(z)) + a(w)
    else:
        q = x * w
        e = C(a(q) + a(y)) * a(z) - a(q) / a(w)
    return MB(e.l.replace("\\left(", "(").replace("\\right)", ")").replace("\\left[", "[").replace("\\right]", "]")), M(num(int(e.v)))


def g_e8_menos(d, r):
    x, y, z = nz(r, -15, 15), nz(r, -15, 15), nz(r, -6, 6)
    if d == "B":
        return MB(f"-({num(x)}{'+' if y > 0 else ''}{num(y)})"), M(num(-(x + y)))
    if d == "M":
        return MB(f"-({num(x)}{'+' if y > 0 else ''}{num(y)})\\cdot {Z(z)}"), M(num(-(x + y) * z))
    return MB(f"{num(z)}-[{num(x)}-({num(y)}{'+' if z > 0 else ''}{num(z)})]"), M(num(z - (x - (y + z))))


def g_e8_prom(d, r):
    n = {"B": 3, "M": 4, "A": 5}[d]
    v = [r.randint(-12, 8) for _ in range(n)]
    s = sum(v)
    if s % n:
        return None
    if d == "A":
        falta = s - sum(v[:-1])
        return (f"El promedio de ${n}$ temperaturas es ${num(s // n)}\\,^\\circ$C. Cuatro de ellas son "
                + ", ".join(f"${num(x)}$" for x in v[:-1]) + ". ¿Cuál es la quinta?", M(f"{n}\\cdot{Z(s // n)}-({num(sum(v[:-1]))})={num(falta)}")
                + "\\,$^\\circ$C")
    return ("Calcula el promedio de: " + ",\\ ".join(f"${num(x)}$" for x in v) + ".", M(f"{Z(s)}:{n}={num(s // n)}"))


def g_e8_sec(d, r):
    a0 = nz(r, -10, 10)
    if d == "B":
        k = nz(r, -7, 7)
        v = [a0 + i * k for i in range(4)]
        return ("Escribe los dos términos siguientes: " + ",\\ ".join(f"${num(x)}$" for x in v) + ",\\ \\dots",
                M(f"{num(a0 + 4 * k)},\\ {num(a0 + 5 * k)}") + f" (se suma ${num(k)}$).")
    if d == "M":
        k = r.choice([-2, -3])
        a0 = r.choice([1, -1, 2, -2])
        v = [a0 * k ** i for i in range(4)]
        return ("Escribe el término siguiente: " + ",\\ ".join(f"${num(x)}$" for x in v) + ",\\ \\dots",
                M(num(a0 * k ** 4)) + f" (se multiplica por ${k}$).")
    k, s_ = r.choice([-2, -3]), r.choice([1, -1, 2])
    v = [0]
    for _ in range(5):
        v.append(v[-1] * k + s_)
    return (f"Ana parte con $0$ puntos. En cada ronda su puntaje se multiplica por ${k}$ y luego se le suma ${num(s_)}$. "
            "¿Cuántos puntos tiene después de $5$ rondas?", M("\\to".join(num(x) for x in v)) + f": ${num(v[-1])}$ puntos.")


def g_e8_prob(d, r):
    if d == "B":
        k, t = r.randint(2, 6), r.randint(3, 10)
        return (f"La temperatura baja ${k}\\,^\\circ$C cada hora durante ${t}$ horas. ¿Cuál es la variación total?",
                M(f"{t}\\cdot(-{k})={-k * t}\\,^\\circ\\text{{C}}"))
    if d == "M":
        b, m, c, i = r.choice([3, 4, 5]), r.choice([1, 2]), r.randint(8, 20), r.randint(3, 15)
        return (f"En una prueba cada respuesta correcta suma ${b}$ puntos y cada incorrecta resta ${m}$. Sofía tuvo ${c}$ "
                f"correctas y ${i}$ incorrectas. ¿Cuántos puntos obtuvo?", M(f"{c}\\cdot{b}+{i}\\cdot(-{m})={c * b - i * m}") + " puntos")
    t0, k, n = r.randint(2, 15), r.randint(2, 4), r.randint(4, 9)
    return (f"Un congelador está a ${t0}\\,^\\circ$C y su temperatura baja ${k}\\,^\\circ$C cada $10$ minutos. ¿Qué "
            f"temperatura tendrá después de ${n * 10}$ minutos?", M(f"{t0}+{n}\\cdot(-{k})={num(t0 - n * k)}\\,^\\circ\\text{{C}}"))


IE8 = "Calcula el producto o el cociente de los números enteros."


def ent8():
    return [
        S("01", "Multiplicación de enteros", "practica", "Calcula el producto o encuentra el factor que falta.", g_e8_mult, 3, 3),
        S("02", "Negativo por negativo", "representacion", "Completa el patrón o explica, según se pida.", g_e8_patron, 1, 1),
        S("03", "Por 0, por 1 y por $-1$", "practica", "Calcula el producto o responde la pregunta.", g_e8_01, 2, 2),
        S("04", "Signo de un producto", "practica", "Calcula el producto o determina su signo sin calcular.", g_e8_signo, 2, 2),
        S("05", "División de enteros", "practica", "Calcula el cociente o encuentra el divisor que falta.", g_e8_div, 3, 3),
        S("06", "Multiplicación y división", "practica", "Relaciona la multiplicación y la división como se pide.",
          g_e8_reldiv, 1, 1),
        S("07", "Propiedades de la multiplicación", "practica", "Calcula como se indica y escribe qué propiedad se "
          "verifica.", g_e8_prop, 1, 1),
        S("08", "Múltiplos y divisores en Z", "practica", "Responde la pregunta y justifica.", g_e8_divis, 1, 1),
        S("09", "Operaciones combinadas", "practica", "Calcula el resultado de la expresión respetando la prioridad de "
          "las operaciones.", g_e8_comb, 2, 3),
        S("10", "El signo menos delante del paréntesis", "practica", "Calcula el resultado de la expresión respetando "
          "la prioridad de las operaciones.", g_e8_menos, 2, 3),
        S("11", "Promedio de enteros", "problema_rutinario", "Calcula el promedio o el dato que falta.", g_e8_prom, 1, 1),
        S("12", "Secuencias con enteros", "practica", "Encuentra la regla de la secuencia y responde lo que se pide.",
          g_e8_sec, 1, 1),
        S("13", "Problemas con enteros", "problema_rutinario", "Escribe la operación con números enteros que resuelve "
          "el problema, calcula y responde con una oración completa.", g_e8_prob, 1, 1),
    ]


# ============================================================================ 8° RACIONALES
def _q(r, dmax=9, nmax=12, neg=True):
    q = Q(r.randint(1, nmax), r.randint(2, dmax))
    if q.denominator == 1:
        q = Q(q.numerator, q.numerator + 1)
    return -q if neg and r.random() < 0.5 else q


def g_r8_escr(d, r):
    q = _q(r)
    if d == "B":
        return f"Escribe ${fr(q)}$ de otras dos formas equivalentes (con el signo en el numerador y en el denominador).", (
            M(f"\\dfrac{{{q.numerator}}}{{{q.denominator}}}=\\dfrac{{{-q.numerator}}}{{{-q.denominator}}}") if q < 0 else
            M(f"\\dfrac{{-{q.numerator}}}{{-{q.denominator}}}=\\dfrac{{{q.numerator}}}{{{q.denominator}}}"))
    if d == "M":
        x = Q(r.randint(-99, -1), r.choice([10, 100]))
        return f"Escribe ${DQ(x)}$ como fracción irreductible.", M(fr(x))
    p, q2 = sorted([_q(r), _q(r)])
    if p == q2:
        return None
    return (f"¿Cuál de los números ${fr(q2)}$ y ${fr(p)}$ está más a la izquierda en la recta numérica? Justifica.",
            M(fr(p)) + f", porque ${fr(p)}<{fr(q2)}$.")


def g_r8_orden(d, r):
    v = []
    while len(v) < 4:
        q = _q(r, 9, 9)
        if q not in v:
            v.append(q)
    return ("Ordena de menor a mayor: " + ",\\ ".join(f"${fr(q)}$" for q in v) + ".", M("<".join(fr(q) for q in sorted(v))))


def g_r8_mult(d, r):
    v = [_q(r, 7, 7) for _ in range(4)]
    e = a(v[0]) * a(v[1]) * a(v[2]) * a(v[3])
    return MB(e.l), M(fr(e.v))


def g_r8_opinv(d, r):
    q = _q(r)
    if d == "B":
        return f"Opuesto, inverso multiplicativo y valor absoluto de ${fr(q)}$", M(fr(-q)) + "; \\ " + M(fr(1 / q)) + "; \\ " + M(fr(abs(q)))
    if d == "M":
        x = Q(r.randint(-45, 45), 10)
        if x == 0 or x.denominator == 1:
            return None
        return f"Opuesto e inverso multiplicativo de ${DQ(x)}$", M(DQ(-x)) + "; \\ " + M(fr(1 / x))
    p = _q(r)
    return (f"Calcula: $-\\left({fr(p)}\\right)+\\left({fr(p)}\\right)^{{-1}}\\cdot {ZQ(p)}$",
            M(f"{fr(-p)}+1={fr(-p + 1)}"))


def g_r8_comb(d, r):
    p, q, s = _q(r, 6, 6), _q(r, 6, 6), _q(r, 6, 6)
    if d == "B":
        e = a(p) * a(q) + a(s)
    elif d == "M":
        e = a(p) - a(q) * P(a(s) - a(p))
    else:
        if s == 0:
            return None
        e = C(a(p) + a(q)) / a(s) - a(q) * a(p)
    return MB(e.l), M(fr(e.v))


def g_r8_prob(d, r):
    if d == "B":
        x, n = Q(r.randint(2, 15), 10), r.randint(3, 8)
        return (f"La temperatura bajó ${DQ(x)}\\,^\\circ$C cada hora durante ${n}$ horas. ¿Cuál fue la variación total?",
                M(f"{n}\\cdot(-{DQ(x)})={DQ(-x * n)}\\,^\\circ\\text{{C}}"))
    if d == "M":
        p, q = _q(r, 8, 7, False), _q(r, 8, 7)
        if p == 0:
            return None
        return (f"El producto de dos números racionales es ${fr(p * q)}$. Si uno de ellos es ${fr(p)}$, ¿cuál es el otro?",
                M(f"{fr(p * q)}:{ZQ(p)}={fr(q)}"))
    L = Q(r.choice([3, 5, 7]), 2)
    v, k = Q(1, r.choice([4, 5, 8])), r.randint(2, 5)
    resto = L - k * v
    if resto <= 0:
        return None
    return (f"Una botella tiene ${DQ(L)}$ L de jugo. Se sirven ${k}$ vasos de ${fr(v)}$ L cada uno. ¿Qué fracción de la "
            "botella queda?", M(f"\\left({fr(L)}-{k}\\cdot{fr(v)}\\right):{fr(L)}={fr(resto / L)}"))


def rac8():
    return [
        S("01", "Racionales negativos", "practica", "Escribe el número como se pide o responde la pregunta.", g_r8_escr, 1, 1),
        S("02", "Orden de racionales", "practica", "Ordena los números racionales de menor a mayor.", g_r8_orden, 1, 1,
          difs="A"),
        S("05", "Producto de varios racionales", "practica", "Calcula el producto y exprésalo como fracción irreductible.",
          g_r8_mult, 2, 3, difs="A"),
        S("03", "Opuesto, inverso y valor absoluto", "practica", "Escribe o calcula lo que se pide.", g_r8_opinv, 1, 1),
        S("07", "Operaciones combinadas", "practica", "Calcula el resultado respetando la prioridad de las operaciones y "
          "exprésalo como fracción irreductible.", g_r8_comb, 2, 3),
        S("08", "Problemas con racionales", "problema_rutinario", "Escribe la operación con números racionales que "
          "resuelve el problema, calcula y responde con una oración completa.", g_r8_prob, 1, 1),
    ]


# ============================================================================ 8° POTENCIAS
def g_p8_iter(d, r):
    b, n = r.randint(2, 9), r.randint(2, 6)
    if d == "B":
        return f"Escribe como potencia: ${'\\cdot '.join([str(b)] * n)}$", M(f"{b}^{{{n}}}")
    if d == "M":
        b, n = r.choice([(2, r.randint(4, 10)), (3, r.randint(3, 6)), (5, r.randint(2, 5)), (7, r.randint(2, 4))])
        return f"Escribe ${num(b ** n)}$ como potencia de base ${b}$.", M(f"{b}^{{{n}}}")
    return (f"Un compañero escribió ${b}^{{{n}}}={b * n}$. Explica el error y calcula el valor correcto.",
            f"La potencia no es ${b}\\cdot {n}$: ${b}^{{{n}}}={'\\cdot '.join([str(b)] * n)}={num(b ** n)}$.")


def g_p8_cuad(d, r):
    if d == "B":
        n = r.randint(11, 25)
        return MB(f"{n}^2"), M(num(n * n))
    if d == "M":
        n = r.randint(5, 40)
        u = r.choice(["cm", "m"])
        return f"Un cuadrado tiene lado ${n}$ {u}. ¿Cuál es su área?", M(num(n * n)) + f" {u}$^2$"
    n = r.randint(4, 15)
    return (f"El área de un cuadrado es ${num(n * n)}$ cm$^2$. Si su lado se duplica, ¿cuál es la nueva área?",
            M(f"{2 * n}^2={num(4 * n * n)}") + " cm$^2$ (se multiplica por $4$).")


def g_p8_cubo(d, r):
    if d == "B":
        n = r.randint(2, 12)
        return MB(f"{n}^3"), M(num(n ** 3))
    if d == "M":
        n = r.randint(2, 20)
        return f"Un cubo tiene arista ${n}$ cm. ¿Cuál es su volumen?", M(num(n ** 3)) + " cm$^3$"
    n = r.randint(2, 9)
    return (f"Un cubo tiene volumen ${num(n ** 3)}$ cm$^3$. ¿Cuánto mide su arista y cuál es el área de una cara?",
            f"Arista ${n}$ cm; área ${n * n}$ cm$^2$.")


def g_p8_compara(d, r):
    if d == "B":
        b1, b2, n = r.randint(2, 9), r.randint(2, 9), r.randint(2, 5)
        if b1 == b2:
            return None
        s = "<" if b1 < b2 else ">"
        return MB(f"{b1}^{{{n}}}\\ \\square\\ {b2}^{{{n}}}"), M(f"{b1}^{{{n}}}{s}{b2}^{{{n}}}")
    if d == "M":
        b, m, n = r.randint(2, 9), r.randint(2, 7), r.randint(2, 7)
        if m == n:
            return None
        s = "<" if m < n else ">"
        return MB(f"{b}^{{{m}}}\\ \\square\\ {b}^{{{n}}}"), M(f"{b}^{{{m}}}{s}{b}^{{{n}}}")
    b1, n1, b2, n2 = r.randint(2, 6), r.randint(2, 5), r.randint(2, 6), r.randint(2, 5)
    if b1 == b2 or n1 == n2:
        return None
    v1, v2 = b1 ** n1, b2 ** n2
    s = "<" if v1 < v2 else (">" if v1 > v2 else "=")
    return MB(f"{b1}^{{{n1}}}\\ \\square\\ {b2}^{{{n2}}}"), M(f"{num(v1)}{s}{num(v2)}")


def g_p8_mib(d, r):
    b, m, n = r.randint(2, 5), r.randint(1, 4), r.randint(1, 4)
    if d == "B":
        return f"${b}^{{{m}}}\\cdot{b}^{{{n}}}$", M(f"{b}^{{{m + n}}}={num(b ** (m + n))}")
    if d == "M":
        k = r.randint(1, 3)
        return MB(f"{b}^{{{m}}}\\cdot{b}^{{\\square}}\\cdot{b}^{{{k}}}={b}^{{{m + n + k}}}"), M(str(n))
    ok = r.random() < 0.5
    der = m + n if ok else m * n
    if not ok and m * n == m + n:
        return None
    return f"${b}^{{{m}}}\\cdot{b}^{{{n}}}={b}^{{{der}}}$", ("V" if ok else f"F: es ${b}^{{{m + n}}}$; los exponentes se suman.")


def g_p8_mie(d, r):
    x, y, n = r.randint(2, 6), r.randint(2, 5), r.randint(2, 3)
    if d == "B":
        return f"${x}^{{{n}}}\\cdot{y}^{{{n}}}$", M(f"{x * y}^{{{n}}}={num((x * y) ** n)}")
    if d == "M":
        return f"$2^{{{n}}}\\cdot{x}^{{{n}}}\\cdot 5^{{{n}}}$", M(f"{10 * x}^{{{n}}}={num((10 * x) ** n)}")
    ok = r.random() < 0.5
    der = x * y if ok else x + y
    return f"${x}^{{{n}}}\\cdot{y}^{{{n}}}={der}^{{{n}}}$", ("V" if ok else f"F: es ${x * y}^{{{n}}}$; se multiplican las bases.")


def g_p8_dib(d, r):
    b, m, n = r.randint(2, 6), r.randint(4, 9), r.randint(1, 3)
    if d == "B":
        return f"${b}^{{{m}}}:{b}^{{{n}}}$", M(f"{b}^{{{m - n}}}={num(b ** (m - n))}")
    if d == "M":
        k = r.randint(1, 3)
        return MB(f"{b}^{{{m}}}\\cdot{b}^{{{k}}}:{b}^{{{n}}}"), M(f"{b}^{{{m + k - n}}}={num(b ** (m + k - n))}")
    ok = r.random() < 0.5
    der = m - n if ok else Q(m, n)
    if not ok and (der.denominator != 1 or der == m - n):
        return None
    return f"${b}^{{{m}}}:{b}^{{{n}}}={b}^{{{der}}}$", ("V" if ok else f"F: es ${b}^{{{m - n}}}$; los exponentes se restan.")


def g_p8_die(d, r):
    q, y, n = r.randint(2, 6), r.randint(2, 6), r.randint(2, 3)
    x = q * y
    if d == "B":
        return f"${x}^{{{n}}}:{y}^{{{n}}}$", M(f"{q}^{{{n}}}={num(q ** n)}")
    if d == "M":
        return MB(f"\\dfrac{{{x}^{{{n}}}}}{{{y}^{{{n}}}}}"), M(f"{q}^{{{n}}}={num(q ** n)}")
    ok = r.random() < 0.5
    der = q if ok else x - y
    if not ok and der == q:
        return None
    return f"${x}^{{{n}}}:{y}^{{{n}}}={der}^{{{n}}}$", ("V" if ok else f"F: es ${q}^{{{n}}}$; se dividen las bases.")


def g_p8_comb(d, r):
    b1, b2, n1, n2 = r.randint(2, 6), r.randint(2, 6), r.randint(2, 3), r.randint(2, 3)
    if d == "B":
        return MB(f"{b1}^{{{n1}}}+{b2}^{{{n2}}}"), M(num(b1 ** n1 + b2 ** n2))
    k = r.randint(2, 5)
    if d == "M":
        return MB(f"{b1}^{{{n1}}}-{k}\\cdot {b2}^{{{n2}}}"), M(num(b1 ** n1 - k * b2 ** n2))
    return MB(f"({b1}+{b2})^{{{n1}}}-{b1}^{{{n1}}}-{b2}^{{{n1}}}"), M(num((b1 + b2) ** n1 - b1 ** n1 - b2 ** n1))


def g_p8_crec(d, r):
    k, n = r.randint(2, 5), r.randint(2, 6)
    if d == "B":
        return (f"Una bacteria se divide en ${k}$ cada hora. Si al inicio hay $1$, ¿cuántas hay después de ${n}$ horas?",
                M(f"{k}^{{{n}}}={num(k ** n)}"))
    if d == "M":
        return (f"En un diagrama de árbol, cada rama se divide en ${k}$ ramas nuevas. ¿Cuántas ramas hay en la etapa ${n}$?",
                M(f"{k}^{{{n}}}={num(k ** n)}"))
    c = r.choice([10, 50, 100, 200])
    return (f"Un cultivo de ${c}$ bacterias se multiplica por ${k}$ cada hora. ¿Cuántas habrá después de ${n}$ horas?",
            M(f"{c}\\cdot{k}^{{{n}}}={num(c * k ** n)}"))


def g_p8_prob(d, r):
    if d == "B":
        n = r.randint(12, 60)
        return f"Una baldosa cuadrada mide ${n}$ cm de lado. ¿Cuál es su área?", M(f"{n}^2={num(n * n)}") + " cm$^2$"
    if d == "M":
        n = r.randint(3, 9)
        return (f"Un cubo grande está formado por cubitos, con ${n}$ cubitos por arista. ¿Cuántos cubitos tiene en total?",
                M(f"{n}^3={num(n ** 3)}") + " cubitos")
    n = r.randint(3, 8)
    return (f"Una caja cúbica tiene arista ${n}$ dm. ¿Cuántos litros caben? ($1$ dm$^3=1$ L.) ¿Y si la arista fuera el "
            "doble?", M(f"{n}^3={num(n ** 3)}") + " L; con el doble, " + M(f"{2 * n}^3={num(8 * n ** 3)}") + " L ($8$ veces más).")


def pot8():
    return [
        S("01", "Multiplicación iterada", "practica", "Escribe como potencia o explica el error, según se pida.", g_p8_iter, 1, 1),
        S("02", "Cuadrados", "practica", "Calcula el cuadrado o resuelve el problema de área.", g_p8_cuad, 1, 1),
        S("03", "Cubos", "practica", "Calcula el cubo o resuelve el problema de volumen.", g_p8_cubo, 1, 1),
        S("04", "Comparación de potencias", "practica", "Completa con $<$, $>$ o $=$.", g_p8_compara, 3, 3),
        S("05", "Producto de igual base", "practica", "Escribe como una sola potencia, completa o indica si es verdadera "
          "(V) o falsa (F) y justifica.", g_p8_mib, 2, 2),
        S("06", "Producto de igual exponente", "practica", "Escribe como una sola potencia y calcula, o indica si es "
          "verdadera (V) o falsa (F) y justifica.", g_p8_mie, 2, 2),
        S("07", "División de igual base", "practica", "Escribe como una sola potencia y calcula, o indica si es "
          "verdadera (V) o falsa (F) y justifica.", g_p8_dib, 2, 2),
        S("08", "División de igual exponente", "practica", "Escribe como una sola potencia y calcula, o indica si es "
          "verdadera (V) o falsa (F) y justifica.", g_p8_die, 2, 2),
        S("09", "Operaciones combinadas", "practica", "Calcula el resultado respetando la prioridad de las operaciones.",
          g_p8_comb, 2, 3),
        S("10", "Potencias y crecimiento", "problema_rutinario", "Resuelve usando potencias y responde con una oración "
          "completa.", g_p8_crec, 1, 1),
        S("11", "Problemas con potencias", "problema_rutinario", "Resuelve el problema usando potencias y responde con una "
          "oración completa.", g_p8_prob, 1, 1),
    ]


# ============================================================================ 8° RAÍZ CUADRADA
def g_r_perf(d, r):
    if d == "B":
        n = r.randint(10, 400)
        k = int(n ** 0.5)
        return (f"¿Es ${n}$ un cuadrado perfecto? Justifica.",
                f"Sí: ${n}={k}^2$." if k * k == n else f"No: ${k}^2={k * k}<{n}<{(k + 1) ** 2}={k + 1}^2$.")
    if d == "M":
        lo = r.randint(10, 300)
        hi = lo + r.randint(40, 120)
        c = [k * k for k in range(1, 40) if lo <= k * k <= hi]
        if not c:
            return None
        return f"Escribe los cuadrados perfectos entre ${lo}$ y ${hi}$.", M(lista(c))
    n = r.choice([12, 18, 20, 27, 28, 45, 48, 50, 75])
    m = sqrt_free(n)
    return (f"¿Por qué número natural, el menor posible, hay que multiplicar ${n}$ para obtener un cuadrado perfecto?",
            M(str(m)) + f": ${n}\\cdot {m}={n * m}={int((n * m) ** 0.5)}^2$.")


def sqrt_free(n):
    f = factores(n)
    m = 1
    for p, e in f.items():
        if e % 2:
            m *= p
    return m


def g_r_lado(d, r):
    k = r.randint(3, 30)
    if d == "B":
        return f"Un cuadrado tiene área ${num(k * k)}$ cm$^2$. ¿Cuánto mide su lado?", M(f"\\sqrt{{{num(k * k)}}}={k}") + " cm"
    if d == "M":
        return (f"Con ${num(k * k)}$ baldosas cuadradas iguales se quiere armar un cuadrado. ¿Cuántas baldosas van en cada lado?",
                M(f"\\sqrt{{{num(k * k)}}}={k}") + " baldosas")
    n = k * k + r.randint(1, 2 * k)
    return (f"¿Se puede armar un cuadrado completo con ${n}$ baldosas? Si no, ¿cuántas sobran al armar el más grande posible?",
            f"No: el más grande es de ${k}\\times{k}={k * k}$; sobran ${n - k * k}$.")


def g_r_inv(d, r):
    k = r.randint(2, 20)
    if d == "B":
        return MB(f"\\sqrt{{{k * k}}}"), M(str(k))
    if d == "M":
        return (f"Si ${k}^2={k * k}$, ¿cuánto es $\\sqrt{{{k * k}}}$? ¿Y $\\left(\\sqrt{{{k * k}}}\\right)^2$?",
                M(str(k)) + " y " + M(str(k * k)))
    return (f"Un compañero escribió $\\sqrt{{{k * k}}}=\\pm{k}$. Explica el error.",
            f"$\\sqrt{{{k * k}}}={k}$: la raíz cuadrada de un número es el número \\textbf{{no negativo}} que al cuadrado da ese número.")


def g_r_gran(d, r):
    k = {"B": r.randint(20, 40) * 10, "M": r.randint(12, 60), "A": r.randint(30, 99)}[d]
    if d == "B":
        return f"Calcula $\\sqrt{{{num(k * k)}}}$.", M(str(k))
    n = k * k
    return f"Calcula $\\sqrt{{{num(n)}}}$ descomponiendo en factores primos.", M(f"\\sqrt{{{fact_tex(n)}}}={k}")


def g_r_est(d, r):
    n = r.randint(2, 200) if d != "A" else r.randint(200, 999)
    k = int(n ** 0.5)
    if k * k == n:
        return None
    if d == "M":
        mas = k + 1 if (k + 1) ** 2 - n < n - k * k else k
        return (f"¿Entre qué naturales consecutivos está $\\sqrt{{{n}}}$? ¿A cuál está más cerca?",
                M(f"{k}<\\sqrt{{{n}}}<{k + 1}") + f"; más cerca de ${mas}$.")
    return MB(f"\\sqrt{{{n}}}"), M(f"{k}<\\sqrt{{{n}}}<{k + 1}")


def g_r_dec(d, r):
    n = r.randint(2, 150)
    k = int(n ** 0.5)
    if k * k == n:
        return None
    t = max(x for x in range(10 * k, 10 * k + 11) if x * x <= 100 * n)
    lo, hi = Q(t, 10), Q(t + 1, 10)
    best = lo if n - lo * lo <= hi * hi - n else hi
    if d == "B":
        return (f"Encierra $\\sqrt{{{n}}}$ entre dos décimas consecutivas.", M(f"{DQ(lo)}<\\sqrt{{{n}}}<{DQ(hi)}"))
    if d == "M":
        return (MB(f"\\sqrt{{{n}}}"), M(f"{DQ(lo)}^2={DQ(lo * lo)}") + ", " + M(f"{DQ(hi)}^2={DQ(hi * hi)}")
                + "; " + M(f"\\sqrt{{{n}}}\\approx{DQ(best)}"))
    w = r.choice([lo, hi]) + Q(r.choice([-2, 2]), 10)
    if w == best:
        return None
    return (f"Un compañero dice que $\\sqrt{{{n}}}\\approx{DQ(w)}$. ¿Es correcto? Comprueba elevando al cuadrado.",
            f"No: ${DQ(w)}^2={DQ(w * w)}$. Como ${DQ(lo)}^2={DQ(lo * lo)}$ y ${DQ(hi)}^2={DQ(hi * hi)}$, "
            f"$\\sqrt{{{n}}}\\approx{DQ(best)}$.")


def g_r_recta(d, r):
    if d == "B":
        n = r.randint(2, 99)
        k = int(n ** 0.5)
        if k * k == n:
            return None
        return (f"¿Entre qué números naturales se ubica $\\sqrt{{{n}}}$ en la recta numérica?", M(f"{k}<\\sqrt{{{n}}}<{k + 1}"))
    v = r.sample(range(2, 80), 3)
    k = r.randint(2, 9)
    items = [(x, f"\\sqrt{{{x}}}") for x in v] + [(k * k, str(k))]
    if len({x for x, _ in items}) < 4:
        return None
    r.shuffle(items)
    txt = ",\\ ".join(t for _, t in items)
    srt = "<".join(t for _, t in sorted(items))
    if d == "M":
        return f"Ordena de menor a mayor: ${txt}$", M(srt)
    n = r.randint(10, 99)
    kk = int(n ** 0.5)
    if kk * kk == n:
        return None
    ok = r.random() < 0.5
    lo = kk if ok else kk - 1
    return (f"$\\sqrt{{{n}}}$ está entre ${lo}$ y ${lo + 1}$.",
            "V" if ok else f"F: está entre ${kk}$ y ${kk + 1}$, porque ${kk}^2={kk * kk}<{n}<{(kk + 1) ** 2}$.")


def g_r_frac(d, r):
    a_, b_ = r.randint(1, 12), r.randint(2, 15)
    if mcd(a_, b_) != 1:
        return None
    if d == "B":
        return MB(f"\\sqrt{{\\dfrac{{{a_ * a_}}}{{{b_ * b_}}}}}"), M(f"\\dfrac{{{a_}}}{{{b_}}}")
    if d == "M":
        x = Q(r.randint(1, 30), 10) if r.random() < 0.6 else Q(r.randint(1, 30), 100)
        return MB(f"\\sqrt{{{DQ(x * x)}}}"), M(DQ(x))
    x = Q(r.randint(2, 9), 10)
    return (f"Un compañero escribió $\\sqrt{{{DQ(x * x * 10)}}}={DQ(x)}$. Explica el error.",
            f"${DQ(x)}^2={DQ(x * x)}$, no ${DQ(x * x * 10)}$: $\\sqrt{{{DQ(x * x)}}}={DQ(x)}$.")


def g_r_prop(d, r):
    x, y = r.randint(2, 12), r.randint(2, 12)
    if d == "B":
        return MB(f"\\sqrt{{\\square}}={x * y}"), M(num((x * y) ** 2))
    if d == "M":
        return (f"Calcula $\\sqrt{{{x * x}\\cdot{y * y}}}$ y $\\sqrt{{{x * x}}}\\cdot\\sqrt{{{y * y}}}$. ¿Qué observas?",
                f"Ambos dan ${x * y}$: la raíz de un producto es el producto de las raíces.")
    return (f"$\\sqrt{{{x * x}}}+\\sqrt{{{y * y}}}=\\sqrt{{{x * x + y * y}}}$",
            f"F: ${x}+{y}={x + y}$ y $\\sqrt{{{x * x + y * y}}}\\neq{x + y}$" if (x + y) ** 2 != x * x + y * y else "V")


def g_r_comb(d, r):
    x, y, z = r.randint(2, 12), r.randint(2, 12), r.randint(2, 5)
    if d == "B":
        return MB(f"\\sqrt{{{x * x}}}+\\sqrt{{{y * y}}}"), M(str(x + y))
    if d == "M":
        return MB(f"{z}\\cdot\\sqrt{{{x * x}}}-2^{{{z}}}"), M(num(z * x - 2 ** z))
    p, q = r.choice([(3, 4), (5, 12), (6, 8), (8, 15), (9, 12), (7, 24)])
    return MB(f"\\sqrt{{{p}^2+{q}^2}}-\\sqrt{{{x * x}}}"), M(num(int((p * p + q * q) ** 0.5) - x))


def g_r_geo(d, r):
    if d == "B":
        x = Q(r.randint(11, 40), 10)
        return f"Un cuadrado tiene área ${DQ(x * x)}$ m$^2$. ¿Cuánto mide su lado?", M(DQ(x)) + " m"
    if d == "M":
        k = r.randint(4, 25)
        return (f"Un cuadrado tiene área ${k * k}$ cm$^2$. ¿Cuál es su perímetro?", f"Lado ${k}$ cm; perímetro ${4 * k}$ cm.")
    k = r.randint(4, 15)
    return (f"Un compañero dice: «si el área de un cuadrado es ${k * k}$ cm$^2$, su perímetro es ${k * k}$ cm». Explica el "
            "error.", f"El lado es $\\sqrt{{{k * k}}}={k}$ cm, así que el perímetro es ${4 * k}$ cm.")


def g_r_prob(d, r):
    k = r.randint(8, 40)
    if d == "B":
        return (f"Un terreno cuadrado tiene ${num(k * k)}$ m$^2$. ¿Cuántos metros de malla se necesitan para cercarlo?",
                f"Lado ${k}$ m; perímetro ${4 * k}$ m.")
    if d == "M":
        b = r.choice([20, 25, 50])
        n = k * 100 // b if (k * 100) % b == 0 else None
        if not n:
            return None
        return (f"Un patio cuadrado de ${num(k * k)}$ m$^2$ se cubre con baldosas cuadradas de ${b}$ cm de lado. ¿Cuántas "
                "baldosas van en cada lado?", M(f"{k}\\text{{ m}}:{DQ(Q(b, 100))}\\text{{ m}}={n}") + " baldosas")
    c = r.randint(5, 20)
    return (f"Un huerto cuadrado tiene ${num(c * c)}$ m$^2$ y se quiere ampliar a un cuadrado de ${num(4 * c * c)}$ m$^2$. "
            "¿Cuántos metros aumenta cada lado?", M(f"\\sqrt{{{num(4 * c * c)}}}-\\sqrt{{{num(c * c)}}}={2 * c}-{c}={c}") + " m")


def raiz8():
    return [
        S("01", "Cuadrados perfectos", "practica", "Responde la pregunta y justifica tu respuesta.", g_r_perf, 1, 1),
        S("02", "La raíz como lado de un cuadrado", "problema_rutinario", "Resuelve usando la raíz cuadrada y escribe "
          "la unidad.", g_r_lado, 1, 1),
        S("03", "Operación inversa", "practica", "Calcula la raíz cuadrada exacta o responde lo que se pide.", g_r_inv, 3, 3),
        S("04", "Raíces de números grandes", "practica", "Calcula la raíz cuadrada exacta.", g_r_gran, 2, 2),
        S("05", "Estimación de raíces", "practica", "Indica entre qué números naturales consecutivos está la raíz "
          "cuadrada.", g_r_est, 3, 3),
        S("06", "Aproximación a la décima", "practica", "Aproxima la raíz cuadrada a la décima y comprueba elevando al "
          "cuadrado.", g_r_dec, 1, 1),
        S("07", "Raíces en la recta numérica", "practica", "Ubica, ordena o indica si es verdadero (V) o falso (F) y "
          "justifica.", g_r_recta, 1, 1),
        S("08", "Raíz de fracciones y decimales", "practica", "Calcula la raíz cuadrada o explica el error.", g_r_frac, 3, 3),
        S("09", "Propiedades de la raíz", "practica", "Completa, calcula o indica si es verdadero (V) o falso (F) y "
          "justifica.", g_r_prop, 1, 1),
        S("10", "Operaciones combinadas con raíces", "practica", "Calcula el valor de la expresión.", g_r_comb, 2, 2),
        S("11", "Raíces en geometría", "problema_rutinario", "Resuelve el problema geométrico y escribe el resultado con "
          "su unidad.", g_r_geo, 1, 1),
        S("12", "Problemas con raíces", "problema_rutinario", "Resuelve el problema usando raíces cuadradas y responde "
          "con una oración completa.", g_r_prob, 1, 1),
    ]


# ============================================================================ 8° VARIACIONES PORCENTUALES
def _p(r, lst):
    return r.choice(lst)


def g_v_factor(d, r):
    if d == "B":
        p, c = r.choice([3, 4, 6, 8, 12, 15, 35]), r.randint(2, 90) * 100
        return f"Escribe el factor y calcula: ${p}\\%$ de ${num(c)}$", M(f"{DQ(Q(p, 100))}\\cdot {num(c)}={DEC(c * p / 100)}")
    if d == "M":
        p = r.choice([5, 8, 12, 15, 18, 25, 30, 40])
        t = r.choice(["aumentar", "disminuir"])
        f = Q(100 + p, 100) if t == "aumentar" else Q(100 - p, 100)
        return f"¿Por qué número se multiplica para {t} en un ${p}\\%$?", M(DQ(f))
    p1, p2 = r.choice([10, 20, 25]), r.choice([10, 20, 50])
    f = Q(100 + p1, 100) * Q(100 - p2, 100)
    return (f"Escribe el factor único que equivale a aumentar un ${p1}\\%$ y luego disminuir un ${p2}\\%$.",
            M(f"{DQ(Q(100 + p1, 100))}\\cdot {DQ(Q(100 - p2, 100))}={DQ(f)}"))


def g_v_aum(d, r):
    c = r.randint(5, 99) * 1000
    p = {"B": r.choice([10, 20, 50]), "M": r.choice([5, 15, 25, 35]), "A": r.choice([12, 18, 2.5, 7.5])}[d]
    v = c * (100 + p) / 100
    if v != int(v):
        return None
    if d == "A":
        return f"Aumenta ${PES(c)}$ en un ${DEC(p, 1)}\\%$ usando el factor.", M(f"{PES(c)}\\cdot{DEC(1 + p / 100, 3)}={PES(v)}")
    return f"Aumenta ${PES(c)}$ en un ${p}\\%$.", M(PES(v))


def g_v_dism(d, r):
    c = r.randint(5, 99) * 1000
    p = {"B": r.choice([10, 20, 50]), "M": r.choice([5, 15, 25, 35]), "A": r.choice([12, 18, 2.5, 7.5])}[d]
    v = c * (100 - p) / 100
    if v != int(v):
        return None
    if d == "A":
        return f"Disminuye ${PES(c)}$ en un ${DEC(p, 1)}\\%$ usando el factor.", M(f"{PES(c)}\\cdot{DEC(1 - p / 100, 3)}={PES(v)}")
    return f"Disminuye ${PES(c)}$ en un ${p}\\%$.", M(PES(v))


def g_v_fp(d, r):
    if d == "B":
        p = r.choice([5, 10, 15, 20, 30, 45, 60])
        s = r.choice([1, -1])
        f = Q(100 + s * p, 100)
        return f"Factor ${DQ(f)}$", f"{'aumento' if s > 0 else 'disminución'} de ${p}\\%$"
    if d == "M":
        p = r.choice([Q(25, 10), Q(75, 10), Q(125, 10), Q(5, 10), Q(35, 10)])
        s = r.choice([1, -1])
        f = 1 + s * p / 100
        return f"Factor ${DQ(f)}$", f"{'aumento' if s > 0 else 'disminución'} de ${DQ(p)}\\%$"
    f = r.choice([Q(2), Q(3), Q(5, 2), Q(1, 2), Q(1, 4)])
    p = (f - 1) * 100
    return (f"¿Qué variación porcentual corresponde a multiplicar por ${DQ(f)}$?",
            f"{'aumento' if p > 0 else 'disminución'} de ${num(abs(int(p)))}\\%$")


def g_v_var(d, r):
    a0 = r.randint(2, 99) * 10
    p = {"B": r.choice([10, 20, 50, -10, -50]), "M": r.choice([15, 25, 40, -20, -25, -35]),
         "A": r.choice([12, 35, -12, -45, 150])}[d]
    b = a0 * (100 + p) / 100
    if b != int(b):
        return None
    return (f"Un valor pasó de ${num(a0)}$ a ${num(int(b))}$. ¿Cuál fue la variación porcentual?",
            M(f"\\dfrac{{{num(int(b))}-{num(a0)}}}{{{num(a0)}}}\\cdot 100={'+' if p > 0 else ''}{p}\\%"))


def g_v_ini(d, r):
    c = r.randint(5, 99) * 1000
    p = {"B": r.choice([10, 20, 50]), "M": r.choice([5, 15, 25]), "A": r.choice([12, 35, 8])}[d]
    t = r.choice(["aumento", "descuento"])
    f = Q(100 + p, 100) if t == "aumento" else Q(100 - p, 100)
    v = c * f
    if v.denominator != 1:
        return None
    return (f"Después de un {t} de ${p}\\%$ un producto cuesta ${PES(int(v))}$. ¿Cuánto costaba antes?",
            M(f"{PES(int(v))}:{DQ(f)}={PES(c)}"))


def g_v_iva(d, r):
    n = r.randint(1, 90) * 1000
    if d == "B":
        if n * 19 % 100:
            return None
        return f"Calcula el IVA ($19\\%$) de un producto de ${PES(n)}$ neto.", M(PES(n * 19 // 100))
    t = n * 119 // 100
    if n * 119 % 100:
        return None
    if d == "M":
        return f"Un producto cuesta ${PES(n)}$ sin IVA. ¿Cuál es su precio con IVA ($19\\%$)?", M(f"{PES(n)}\\cdot 1{{,}}19={PES(t)}")
    return (f"Un producto cuesta ${PES(t)}$ con IVA incluido ($19\\%$). ¿Cuál es su precio neto y cuánto es el IVA?",
            f"Neto ${PES(n)}$; IVA ${PES(t - n)}$")


def g_v_suc(d, r):
    c = r.randint(1, 20) * 10000
    p1, p2 = r.choice([10, 20, 25, 30]), r.choice([10, 20, 25, 50])
    s1, s2 = r.choice([1, -1]), r.choice([1, -1])
    f = Q(100 + s1 * p1, 100) * Q(100 + s2 * p2, 100)
    v = c * f
    if v.denominator != 1:
        return None
    w = lambda s: "sube" if s > 0 else "baja"
    if d == "B":
        return (f"Un precio de ${PES(c)}$ {w(s1)} un ${p1}\\%$. ¿Cuál es el nuevo precio?", M(PES(c * Q(100 + s1 * p1, 100))))
    tot = (f - 1) * 100
    if d == "M":
        return (f"Un precio de ${PES(c)}$ {w(s1)} un ${p1}\\%$ y luego {w(s2)} un ${p2}\\%$. ¿Cuál es el precio final?",
                M(f"{PES(c)}\\cdot{DQ(Q(100 + s1 * p1, 100))}\\cdot{DQ(Q(100 + s2 * p2, 100))}={PES(int(v))}"))
    return (f"Un precio {w(s1)} un ${p1}\\%$ y luego {w(s2)} un ${p2}\\%$. ¿Cuál es la variación porcentual total?",
            M(f"{DQ(Q(100 + s1 * p1, 100))}\\cdot{DQ(Q(100 + s2 * p2, 100))}={DQ(f)}") + f": {'aumento' if tot > 0 else 'disminución'} "
            f"de ${DQ(abs(tot))}\\%$" if tot != 0 else "Sin variación.")


def g_v_simple(d, r):
    c, i, t = r.randint(1, 50) * 10000, r.choice([2, 3, 4, 5, 6]), r.randint(1, 5)
    I = c * i * t // 100
    if d == "B":
        return (f"Calcula el interés simple de ${PES(c)}$ al ${i}\\%$ anual durante ${t}$ años.",
                M(f"I={PES(c)}\\cdot{DQ(Q(i, 100))}\\cdot{t}={PES(I)}"))
    if d == "M":
        return (f"Calcula el interés simple y el monto final de ${PES(c)}$ al ${i}\\%$ anual durante ${t}$ años.",
                f"$I={PES(I)}$; monto ${PES(c + I)}$")
    return (f"¿Qué capital genera ${PES(I)}$ de interés en ${t}$ años al ${i}\\%$ anual simple?",
            M(f"{PES(I)}:({DQ(Q(i, 100))}\\cdot{t})={PES(c)}"))


def g_v_comp(d, r):
    c, i, t = r.randint(1, 20) * 100000, r.choice([2, 5, 10]), r.randint(2, 3)
    m = c * Q(100 + i, 100) ** t
    if m.denominator != 1:
        return None
    if d == "B":
        return (f"Se ahorran ${PES(c)}$ al ${i}\\%$ anual. ¿Cuánto hay después de $1$ año?", M(PES(c * (100 + i) // 100)))
    if d == "M":
        return (f"Se ahorran ${PES(c)}$ al ${i}\\%$ anual y los intereses se dejan en la cuenta. ¿Cuánto hay a los ${t}$ "
                "años?", M(f"{PES(c)}\\cdot{DQ(Q(100 + i, 100))}^{{{t}}}={PES(int(m))}"))
    s = c + c * i * t // 100
    return (f"Se ahorran ${PES(c)}$ al ${i}\\%$ anual durante ${t}$ años. ¿Cuánto más se gana si los intereses se dejan "
            "en la cuenta que si se retiran cada año?", f"${PES(int(m))}-{PES(s)}={PES(int(m) - s)}$")


def g_v_tabla(d, r):
    v = [r.randint(8, 30) * 10]
    for _ in range(2):
        p = r.choice([10, 20, 25, -10, -20])
        nv = v[-1] * (100 + p) / 100
        if nv != int(nv):
            return None
        v.append(int(nv))
    an = 2022
    if d == "B":
        p = (v[1] - v[0]) * 100 / v[0]
        return (f"Las ventas fueron ${v[0]}$ en {an} y ${v[1]}$ en {an + 1}. ¿Cuál fue la variación porcentual?",
                M(f"{'+' if p > 0 else ''}{DEC(p, 1)}\\%"))
    if d == "M":
        p = (v[2] - v[1]) * 100 / v[1]
        return ("Una tabla muestra los socios de un club: " + ", ".join(f"{an + k}: ${x}$" for k, x in enumerate(v))
                + f". Calcula la variación porcentual de {an + 1} a {an + 2}.", M(f"{'+' if p > 0 else ''}{DEC(p, 1)}\\%"))
    p = (v[2] - v[0]) * 100 / v[0]
    p1, p2 = (v[1] - v[0]) * 100 / v[0], (v[2] - v[1]) * 100 / v[1]
    return ("Socios de un club: " + ", ".join(f"{an + k}: ${x}$" for k, x in enumerate(v))
            + f". ¿La variación de {an} a {an + 2} es la suma de las dos variaciones anuales?",
            f"No: anuales ${DEC(p1, 1)}\\%$ y ${DEC(p2, 1)}\\%$; total ${DEC(p, 1)}\\%$.")


def g_v_prob(d, r):
    c = r.randint(2, 8) * 5000 if d == "B" else r.randint(4, 40) * 5000
    if d == "B":
        p = r.choice([10, 20, 30])
        return (f"Una polera de ${PES(c)}$ tiene ${p}\\%$ de descuento. ¿Cuánto se paga?", M(PES(c * (100 - p) // 100)))
    if d == "M":
        p1, p2 = r.choice([10, 20]), r.choice([5, 10])
        v = c * Q(100 - p1, 100) * Q(100 - p2, 100)
        if v.denominator != 1:
            return None
        return (f"Un artículo de ${PES(c)}$ tiene ${p1}\\%$ de descuento y además un cupón de ${p2}\\%$ sobre el precio "
                "rebajado. ¿Cuánto se paga?", M(PES(int(v))))
    p = r.choice([20, 25, 50, 10])
    rec = Q(100, 100 - p) - 1
    return (f"Un precio baja un ${p}\\%$. ¿Qué porcentaje debe subir para recuperar su valor original?",
            M(f"\\dfrac{{100}}{{{100 - p}}}-1={DEC(float(rec) * 100, 2)}\\%"))


def porc8():
    return [
        S("01", "El porcentaje como factor", "practica", "Escribe el factor y calcula lo que se pide.", g_v_factor, 1, 1),
        S("02", "Aumentos porcentuales", "practica", "Calcula el valor final después del aumento porcentual.", g_v_aum, 2, 2),
        S("03", "Disminuciones porcentuales", "practica", "Calcula el valor final después de la disminución porcentual.",
          g_v_dism, 2, 2),
        S("04", "Del factor al porcentaje", "practica", "Escribe la variación porcentual que representa el factor.",
          g_v_fp, 2, 2),
        S("05", "Variación entre dos valores", "practica", "Calcula la variación porcentual entre el valor inicial y el "
          "final.", g_v_var, 1, 1),
        S("06", "Valor inicial", "practica", "Calcula el valor original antes de la variación porcentual.", g_v_ini, 1, 1),
        S("07", "IVA", "practica", "Calcula lo que se pide sobre el precio y el IVA, y escribe el resultado en pesos.",
          g_v_iva, 1, 1),
        S("08", "Variaciones sucesivas", "practica", "Calcula el resultado de las variaciones y responde lo que se "
          "pregunta.", g_v_suc, 1, 1),
        S("09", "Interés simple", "practica", "Calcula lo que se pide con interés simple.", g_v_simple, 1, 1),
        S("10", "Interés anual del ahorro", "practica", "Calcula el monto del ahorro, dejando o no los intereses en la "
          "cuenta, según se indique.", g_v_comp, 1, 1),
        S("11", "Variaciones en tablas", "practica", "Calcula la variación porcentual a partir de los datos.", g_v_tabla, 1, 1),
        S("12", "Problemas de variación porcentual", "problema_rutinario", "Resuelve el problema y responde con una "
          "oración completa.", g_v_prob, 1, 1),
    ]


SPECS = {"8B-NUM-ENT": ent8, "8B-NUM-RAC": rac8, "8B-NUM-POT": pot8, "8B-NUM-RAIZ": raiz8, "8B-NUM-PORC": porc8}
