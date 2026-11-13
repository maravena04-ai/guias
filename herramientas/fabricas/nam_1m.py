"""nam_1m.py · Generadores de la ampliación de Números para 1° medio."""
from fractions import Fraction as Q

from algebra_ampliacion import S
from nam_util import (num, fr, mixto, dec, tipo_decimal, Z, ZQ, DEC, DQ, PES, M, MB, mcd, a, F, P, C, FC)


def BQ(q):
    """Base racional entre paréntesis."""
    return f"\\left({fr(q)}\\right)" if Q(q).denominator != 1 or q < 0 else fr(q)


def _q(r, dmax=9, nmax=9, neg=True):
    q = Q(r.randint(1, nmax), r.randint(2, dmax))
    if q.denominator == 1:
        q = Q(q.numerator, q.numerator + 1)
    return -q if neg and r.random() < 0.5 else q


# ============================================================================ 1° RACIONALES
def g_m1_dens(d, r):
    p, q = sorted([_q(r), _q(r)])
    if p == q:
        return None
    if d == "B":
        m = (p + q) / 2
        return (f"Calcula el promedio entre ${fr(p)}$ y ${fr(q)}$. ¿Está entre ambos?", M(fr(m)) + "; sí.")
    if d == "M":
        m1, m2 = p + (q - p) / 3, p + 2 * (q - p) / 3
        return (f"Encuentra dos racionales entre ${fr(p)}$ y ${fr(q)}$.", "Por ejemplo " + M(fr(m1)) + " y " + M(fr(m2)) + ".")
    n = r.randint(3, 5)
    pts = [p + k * (q - p) / (n + 1) for k in range(1, n + 1)]
    return (f"Encuentra ${n}$ racionales entre ${fr(p)}$ y ${fr(q)}$ que estén a igual distancia entre sí.",
            M(",\\ ".join(fr(x) for x in pts)))


def g_m1_comb(d, r):
    p, q, s = _q(r, 6, 6), _q(r, 6, 6), _q(r, 6, 6)
    if d == "B":
        e = a(p) + a(q) * a(s)
    elif d == "M":
        e = a(p) - a(q) * C(a(s) - P(a(p)))
    else:
        e = C(a(p) - P(a(q) / a(s) - a(p))) / a(q)
    return MB(e.l), M(fr(e.v))


def g_m1_comp(d, r):
    k1, k2, k3 = r.randint(1, 5), r.randint(2, 5), r.randint(1, 4)
    try:
        if d == "B":
            e = FC(1, a(k1) + F(1, k2))
        elif d == "M":
            e = FC(1, a(k1) - FC(1, a(k2) + F(1, k3)))
        else:
            e = a(k1) + FC(1, a(k2) + FC(1, a(k3) + F(1, 2)))
    except ZeroDivisionError:
        return None
    return MB(e.l), M(fr(e.v))


def g_m1_rep(d, r):
    den = {"B": r.choice([2, 4, 5, 8, 20, 25]), "M": r.choice([3, 6, 9, 11, 12, 15]), "A": r.choice([7, 13, 22, 30, 45])}[d]
    q = Q(r.randint(1, 3 * den), den)
    if q.denominator != den:
        return None
    return MB(fr(q)), M(dec(q).replace(",", "{,}")) + f", {tipo_decimal(q)}"


def _per(q):
    return dec(q).replace(",", "{,}")


def g_m1_decfr(d, r):
    if d == "B":
        q = Q(r.randint(1, 999), r.choice([10, 100, 1000]))
        if q.denominator == 1:
            return None
        return MB(_per(q)), M(fr(q))
    den = r.choice([9, 99, 3, 11, 33]) if d == "M" else r.choice([90, 900, 990, 45, 18, 30])
    q = Q(r.randint(1, 5 * den), den)
    if tipo_decimal(q) == "finito":
        return None
    if d == "A" and r.random() < 0.4:
        q = -q
    return MB(_per(q)), M(fr(q))


def g_m1_operper(d, r):
    def pq(den_list):
        while True:
            q = Q(r.randint(1, 30), r.choice(den_list))
            if tipo_decimal(q) != "finito":
                return q
    x = pq([3, 9, 11])
    y = pq([3, 9, 6, 18]) if d != "B" else pq([3, 9])
    if d == "B":
        e = x + y
        return MB(f"{_per(x)}+{_per(y)}"), M(fr(e))
    if d == "M":
        k = Q(r.randint(2, 9), 2)
        return MB(f"{_per(x)}\\cdot {DQ(k)}"), M(fr(x * k))
    z = pq([9, 90])
    return MB(f"{_per(x)}\\cdot {_per(y)}-{_per(z)}"), M(fr(x * y - z))


def g_m1_prob(d, r):
    if d == "B":
        tot = r.choice([24, 30, 36, 60, 120])
        p = r.choice([Q(1, 2), Q(1, 3), Q(1, 4), Q(1, 6), Q(2, 3), Q(3, 4)])
        if (tot * p).denominator != 1:
            return None
        return (f"Un estanque de ${tot}$ L está lleno hasta sus ${fr(p)}$. ¿Cuántos litros contiene?",
                M(f"{fr(p)}\\cdot {tot}={num(int(tot * p))}") + " L")
    if d == "M":
        p, q = r.choice([Q(1, 6), Q(1, 4), Q(1, 3), Q(1, 5)]), r.choice([Q(1, 2), Q(2, 3), Q(3, 4)])
        if q <= p:
            return None
        x = r.choice([16, 20, 24, 30, 48, 60, 64])
        cap = x / (q - p)
        if cap.denominator != 1:
            return None
        return (f"Un estanque contiene ${fr(p)}$ de su capacidad. Si se agregan ${x}$ L, llega a ${fr(q)}$. ¿Cuál es su capacidad?",
                M(f"{fr(q - p)}\\to{x}") + " L, capacidad " + M(num(int(cap))) + " L")
    t1, t2 = r.choice([(3, 6), (4, 12), (2, 6), (6, 12), (3, 4), (4, 6)])
    t = Q(1) / (Q(1, t1) - Q(1, t2))
    return (f"Una llave llena un estanque en ${t1}$ h y un desagüe lo vacía en ${t2}$ h. Si se abren ambos con el estanque "
            "vacío, ¿en cuánto tiempo se llena?", M(f"\\dfrac{{1}}{{{t1}}}-\\dfrac{{1}}{{{t2}}}={fr(1 / t)}") + ": "
            + M(fr(t)) + " h")


def rac1m():
    return [
        S("01", "Densidad de los racionales", "practica", "Encuentra los números racionales que se piden entre los dos "
          "dados.", g_m1_dens, 1, 1),
        S("02", "Operaciones combinadas", "practica", "Calcula el resultado resolviendo desde los paréntesis más "
          "interiores y exprésalo como fracción irreductible.", g_m1_comb, 2, 3),
        S("03", "Fracciones compuestas", "practica", "Calcula el valor de la fracción compuesta, resolviendo desde la "
          "fracción más interior, y exprésalo como fracción irreductible.", g_m1_comp, 2, 3),
        S("04", "Representación decimal", "practica", "Escribe la fracción como decimal y clasifícalo en finito, "
          "periódico o semiperiódico.", g_m1_rep, 2, 2),
        S("05", "Decimal a fracción", "practica", "Escribe el número decimal como fracción irreductible.", g_m1_decfr, 3, 3),
        S("06", "Operatoria con periódicos", "practica", "Transforma cada decimal a fracción, calcula y expresa el "
          "resultado como fracción irreductible.", g_m1_operper, 2, 2),
        S("07", "Problemas con racionales", "problema_rutinario", "Plantea una ecuación o una operación, resuelve, "
          "comprueba y responde con una oración completa.", g_m1_prob, 1, 1),
    ]


# ============================================================================ 1° POTENCIAS
def g_p1_ent(d, r):
    b = r.choice([-2, -3, -4, -5, -6, -10])
    n = r.randint(2, 5)
    if d == "B":
        return MB(f"({b})^{{{n}}}"), M(num(b ** n))
    if d == "M":
        return (f"Calcula $({b})^{{{n}}}$ y ${b}^{{{n}}}$. ¿Son iguales?",
                M(num(b ** n)) + " y " + M(num(-(abs(b) ** n))) + (": iguales." if b ** n == -(abs(b) ** n) else ": distintos."))
    n = r.randint(20, 99)
    return (f"Sin calcular, indica el signo de $({b})^{{{n}}}$ y de $-({b})^{{{n}}}$.",
            ("Positivo y negativo" if n % 2 == 0 else "Negativo y positivo") + f" (exponente {'par' if n % 2 == 0 else 'impar'}).")


def g_p1_rac(d, r):
    q = _q(r, 7, 6)
    n = {"B": 2, "M": 3, "A": r.randint(2, 4)}[d]
    if d == "A":
        p = _q(r, 5, 4)
        e_v = q ** n * p ** 2
        return MB(f"{BQ(q)}^{{{n}}}\\cdot {BQ(p)}^{{2}}"), M(fr(e_v))
    return MB(f"{BQ(q)}^{{{n}}}"), M(fr(q ** n))


def g_p1_dec(d, r):
    x = Q(r.randint(1, 9), 10) if d == "B" else Q(r.randint(11, 25), 10)
    if d == "A":
        x = -Q(r.randint(1, 9), 10)
    n = 2 if d == "B" else r.randint(2, 3)
    return MB(f"({DQ(x)})^{{{n}}}"), M(DQ(x ** n))


def g_p1_cero(d, r):
    q = _q(r, 9, 9)
    if d == "B":
        return MB(f"{BQ(q)}^0"), M("1")
    if d == "M":
        k = r.randint(2, 9)
        return MB(f"{k}^0+{k}^1-\\left({fr(q)}\\right)^0"), M(num(k))
    k = r.randint(2, 9)
    return (f"Explica por qué ${k}^0=1$ usando la división ${k}^3:{k}^3$.",
            f"${k}^3:{k}^3={k}^{{3-3}}={k}^0$ y también ${k ** 3}:{k ** 3}=1$; por lo tanto ${k}^0=1$.")


def g_p1_neg(d, r):
    if d == "B":
        b, n = r.randint(2, 6), r.randint(1, 4)
        return MB(f"{b}^{{-{n}}}"), M(fr(Q(1, b ** n)))
    if d == "M":
        q, n = _q(r, 6, 5, False), r.randint(1, 3)
        return MB(f"\\left({fr(q)}\\right)^{{-{n}}}"), M(fr(q ** -n))
    q, n = _q(r, 5, 4), r.randint(2, 3)
    return MB(f"{BQ(q)}^{{-{n}}}"), M(fr(q ** -n))


def g_p1_mult(d, r):
    b = r.randint(2, 5)
    m, n = r.randint(-5, 5), r.randint(-5, 5)
    if d == "B":
        return MB(f"{b}^{{{m}}}\\cdot{b}^{{{n}}}"), M(f"{b}^{{{m + n}}}={fr(Q(b) ** (m + n))}")
    k = r.randint(-3, 3)
    if d == "M":
        return MB(f"\\dfrac{{{b}^{{{m}}}\\cdot{b}^{{{n}}}}}{{{b}^{{{k}}}}}"), M(f"{b}^{{{m + n - k}}}={fr(Q(b) ** (m + n - k))}")
    b2 = b * b
    return MB(f"\\dfrac{{{b2}^{{{m}}}\\cdot{b}^{{{n}}}}}{{{b}^{{{k}}}}}"), M(f"{b}^{{{2 * m + n - k}}}={fr(Q(b) ** (2 * m + n - k))}")


def g_p1_div(d, r):
    b = r.randint(2, 5)
    m, n = r.randint(-5, 5), r.randint(-5, 5)
    if d == "B":
        return MB(f"{b}^{{{m}}}:{b}^{{{n}}}"), M(f"{b}^{{{m - n}}}={fr(Q(b) ** (m - n))}")
    k = r.randint(-3, 3)
    if d == "M":
        return MB(f"{b}^{{{m}}}\\cdot{b}^{{{k}}}:{b}^{{{n}}}"), M(f"{b}^{{{m + k - n}}}={fr(Q(b) ** (m + k - n))}")
    q = _q(r, 5, 4, False)
    return (MB(f"\\left({fr(q)}\\right)^{{{m}}}:\\left({fr(q)}\\right)^{{{n}}}"),
            M(f"\\left({fr(q)}\\right)^{{{m - n}}}={fr(q ** (m - n))}"))


def g_p1_pp(d, r):
    b, m, n = r.randint(2, 5), r.randint(-3, 3), r.randint(-3, 3)
    if m * n == 0 or abs(m * n) > 6:
        return None
    if d == "B":
        return MB(f"({b}^{{{m}}})^{{{n}}}"), M(f"{b}^{{{m * n}}}={fr(Q(b) ** (m * n))}")
    q = _q(r, 5, 4, False)
    if d == "M":
        return MB(f"\\left[\\left({fr(q)}\\right)^{{{m}}}\\right]^{{{n}}}"), M(fr(q ** (m * n)))
    k = r.randint(-2, 2)
    return (MB(f"\\left[\\left({fr(q)}\\right)^{{{m}}}\\right]^{{{n}}}\\cdot\\left({fr(1 / q)}\\right)^{{{k}}}"),
            M(fr(q ** (m * n - k))))


def g_p1_red(d, r):
    if d == "B":
        q, n = _q(r, 4, 3, False), r.randint(1, 2)
        b = r.randint(2, 4)
        return MB(f"\\left({fr(q)}\\right)^{{-{n}}}+{b}^{{-1}}"), M(fr(q ** -n + Q(1, b)))
    if d == "M":
        b, m, n, k = r.randint(2, 3), r.randint(-4, 4), r.randint(-4, 4), r.randint(1, 3)
        return MB(f"\\dfrac{{{b}^{{{m}}}\\cdot{b * b}^{{{n}}}}}{{({b}^{{{k}}})^{{2}}}}"), M(fr(Q(b) ** (m + 2 * n - 2 * k)))
    b, n = r.choice([2, 3, 5]), r.randint(-5, -1)
    return MB(f"{b}^x={fr(Q(b) ** n)}"), M(f"x={n}")


def _nc(q):
    q = Q(q)
    s = "-" if q < 0 else ""
    q = abs(q)
    n = 0
    while q >= 10:
        q /= 10
        n += 1
    while q < 1:
        q *= 10
        n -= 1
    return f"{s}{DQ(q)}\\cdot10^{{{n}}}"


def g_p1_nc(d, r):
    if d == "B":
        q = Q(r.randint(11, 99), 10 ** r.randint(4, 8))
        return f"Escribe en notación científica: ${DQ(q)}$", M(_nc(q))
    x, y = Q(r.randint(11, 99), 10), Q(r.randint(11, 99), 10)
    m, n = r.randint(-8, 6), r.randint(-8, 6)
    if d == "M":
        return MB(f"({DQ(x)}\\cdot10^{{{m}}})\\cdot({DQ(y)}\\cdot10^{{{n}}})"), M(_nc(x * y * Q(10) ** (m + n)))
    z, k = Q(r.randint(11, 99), 10), r.randint(-6, 6)
    v = x * y / z
    den = v.denominator
    while den % 2 == 0:
        den //= 2
    while den % 5 == 0:
        den //= 5
    if den != 1 or len(DQ(v).replace("{,}", "")) > 6:
        return None
    return (MB(f"\\dfrac{{({DQ(x)}\\cdot10^{{{m}}})({DQ(y)}\\cdot10^{{{n}}})}}{{{DQ(z)}\\cdot10^{{{k}}}}}"),
            M(_nc(v * Q(10) ** (m + n - k))))


def g_p1_opnc(d, r):
    x, m = Q(r.randint(11, 99), 10), r.choice([-6, -5, -4, -3, -2, 2, 3, 4, 5, 6, 7, 8])
    if d == "B":
        y, n = Q(r.randint(11, 99), 10), m
        return MB(f"{DQ(x)}\\cdot10^{{{m}}}+{DQ(y)}\\cdot10^{{{n}}}"), M(_nc((x + y) * Q(10) ** m))
    if d == "M":
        k = r.randint(2, 3)
        return MB(f"({DQ(x)}\\cdot10^{{{m}}})^{{{k}}}"), M(_nc(x ** k * Q(10) ** (m * k)))
    y, n = Q(r.randint(11, 99), 10), m - 1
    return MB(f"{DQ(x)}\\cdot10^{{{m}}}-{DQ(y)}\\cdot10^{{{n}}}"), M(_nc(x * Q(10) ** m - y * Q(10) ** n))


def g_p1_crec(d, r):
    if d == "B":
        c, k, n = r.choice([100, 500, 1000, 5000]), 2, r.randint(3, 8)
        return (f"Una población de ${num(c)}$ insectos se duplica cada semana. ¿Cuántos hay en ${n}$ semanas?",
                M(f"{num(c)}\\cdot2^{{{n}}}={num(c * 2 ** n)}"))
    if d == "M":
        c, n = r.choice([800, 1600, 3200, 6400]), r.randint(2, 5)
        v = Q(c, 2 ** n)
        return (f"Un medicamento pierde la mitad de su efecto cada $6$ horas. Si una dosis tiene ${num(c)}$ mg activos, "
                f"¿cuántos quedan después de ${6 * n}$ horas?", M(f"{num(c)}\\cdot\\left(\\dfrac{{1}}{{2}}\\right)^{{{n}}}={DQ(v) if v.denominator in (1, 2, 4, 5, 8) else fr(v)}") + " mg")
    lim = r.choice([1000, 100, 500])
    n = 1
    while 2 ** n <= lim:
        n += 1
    return (f"Un papel se corta por la mitad una y otra vez. ¿Después de cuántos cortes cada trozo es menor que "
            f"$\\dfrac{{1}}{{{num(lim)}}}$ del papel original?", f"${n}$ cortes: $2^{{{n}}}={num(2 ** n)}>{num(lim)}$ y "
            f"$2^{{{n - 1}}}={num(2 ** (n - 1))}\\le {num(lim)}$.")


def g_p1_prob(d, r):
    if d == "B":
        g, n = r.choice([Q(1, 10), Q(1, 5)]), r.randint(3, 7)
        return (f"Una hoja de ${DQ(g)}$ mm de grosor se dobla por la mitad ${n}$ veces. ¿Qué grosor tiene?",
                M(f"{DQ(g)}\\cdot2^{{{n}}}={DQ(g * 2 ** n)}") + " mm")
    if d == "M":
        m = r.choice([1, 2, 5])
        k = r.randint(4, 9)
        return (f"Una bacteria mide ${m}\\cdot10^{{-{k}}}$ m. ¿Cuántas bacterias puestas en fila caben en ${m}$ mm?",
                M(f"\\dfrac{{{m}\\cdot10^{{-3}}}}{{{m}\\cdot10^{{-{k}}}}}=10^{{{k - 3}}}"))
    c, f, n = r.choice([1000, 2000, 5000]), r.choice([Q(3, 2), Q(2, 3), Q(5, 4), Q(4, 5)]), r.randint(2, 3)
    v = c * f ** n
    t = "aumenta" if f > 1 else "disminuye"
    return (f"Una cantidad de ${num(c)}$ se multiplica por ${fr(f)}$ cada año. ¿Cuánto vale después de ${n}$ años? ¿{t.capitalize()}?",
            M(f"{num(c)}\\cdot\\left({fr(f)}\\right)^{{{n}}}={fr(v) if v.denominator != 1 else num(int(v))}") + f"; {t}.")


def pot1m():
    return [
        S("01", "Potencias de base entera", "practica", "Calcula la potencia o responde la pregunta.", g_p1_ent, 2, 2),
        S("02", "Potencias de base racional", "practica", "Calcula el valor y exprésalo como fracción irreductible.",
          g_p1_rac, 3, 3),
        S("03", "Potencias de base decimal", "practica", "Calcula el valor de la potencia.", g_p1_dec, 3, 3),
        S("04", "Exponente cero", "practica", "Calcula el valor de la expresión o explica.", g_p1_cero, 2, 2),
        S("05", "Exponente negativo", "practica", "Calcula el valor de la potencia de exponente negativo y exprésalo como "
          "fracción irreductible.", g_p1_neg, 3, 3),
        S("06", "Multiplicación de potencias", "practica", "Reduce la expresión a una sola potencia y calcula su valor.",
          g_p1_mult, 2, 2),
        S("07", "División de potencias", "practica", "Reduce la expresión a una sola potencia y calcula su valor.",
          g_p1_div, 2, 2),
        S("08", "Potencia de una potencia", "practica", "Reduce la expresión usando las propiedades de las potencias y "
          "calcula su valor.", g_p1_pp, 2, 2),
        S("09", "Reducción de expresiones", "practica", "Calcula el resultado o encuentra el valor de $x$.", g_p1_red, 2, 2),
        S("10", "Notación científica", "practica", "Escribe en notación científica o calcula y expresa el resultado en "
          "notación científica.", g_p1_nc, 1, 1),
        S("11", "Operaciones en notación científica", "practica", "Calcula y expresa el resultado en notación "
          "científica.", g_p1_opnc, 2, 2),
        S("12", "Crecimiento y decrecimiento", "problema_rutinario", "Resuelve el problema de crecimiento o "
          "decrecimiento usando potencias y responde con una oración completa.", g_p1_crec, 1, 1),
        S("13", "Problemas con potencias", "problema_rutinario", "Resuelve el problema usando potencias y responde con una "
          "oración completa.", g_p1_prob, 1, 1),
    ]


SPECS = {"1M-NUM-RAC": rac1m, "1M-NUM-POT": pot1m}
