"""nam_34.py · Generadores de la ampliación de Números para 3° y 4° medio (complejos y matemática financiera)."""
import math
from fractions import Fraction as Q

from algebra_ampliacion import S
from nam_util import num, fr, DEC, M, MB, PES, sqrt_simpl, raiz_tex


# ============================================================================ 3° COMPLEJOS
def _t(q, first):
    """Término real con signo."""
    q = Q(q)
    s = fr(q)
    return s if first or q < 0 else "+" + s


def CX(a, b):
    """a+bi en LaTeX (a, b racionales)."""
    a, b = Q(a), Q(b)
    if b == 0:
        return fr(a)
    if b == 1:
        bi = "i"
    elif b == -1:
        bi = "-i"
    elif b.denominator == 1:
        bi = f"{fr(b)}i"
    else:
        bi = f"{fr(b)}\\,i"
    if a == 0:
        return bi
    return fr(a) + (bi if bi.startswith("-") else "+" + bi)


def PX(a, b):
    """Complejo entre paréntesis si hace falta."""
    t = CX(a, b)
    return f"\\left({t}\\right)" if (Q(a) != 0 and Q(b) != 0) or t.startswith("-") else t


def mul(z, w):
    return (z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0])


def div(z, w):
    d = Q(w[0] ** 2 + w[1] ** 2)
    n = mul(z, (w[0], -w[1]))
    return (n[0] / d, n[1] / d)


def rz(r, lo=-6, hi=6, nz=True):
    while True:
        z = (r.randint(lo, hi), r.randint(lo, hi))
        if not nz or (z[0] and z[1]):
            return z


def MOD(a, b):
    n = a * a + b * b
    k = math.isqrt(n)
    if k * k == n:
        return num(k)
    p, q = sqrt_simpl(n)
    return raiz_tex(p, q)


def g_c_i(d, r):
    if d == "B":
        k = r.randint(2, 15)
        return MB(f"\\sqrt{{-{k * k}}}"), M(f"{k}i")
    if d == "M":
        k = r.choice([2, 3, 5, 7])
        c = r.randint(2, 5)
        return MB(f"\\sqrt{{-{c * c * k}}}"), M(f"{c}\\sqrt{{{k}}}\\,i")
    x, y = r.randint(2, 7), r.randint(2, 7)
    return MB(f"\\sqrt{{-{x * x}}}\\cdot\\sqrt{{-{y * y}}}"), M(f"{x}i\\cdot{y}i={x * y}i^2={-x * y}")


IP = {0: "1", 1: "i", 2: "-1", 3: "-i"}


def g_c_pot(d, r):
    n = {"B": r.randint(2, 8), "M": r.randint(9, 99), "A": r.randint(100, 999)}[d]
    if d == "A":
        m = r.randint(2, 50)
        return MB(f"i^{{{n}}}\\cdot i^{{{m}}}"), M(IP[(n + m) % 4])
    return MB(f"i^{{{n}}}"), M(IP[n % 4])


def g_c_bin(d, r):
    a, b = rz(r, -9, 9)
    if d == "B":
        return MB(f"z={CX(a, b)}"), M(f"\\mathrm{{Re}}(z)={a},\\ \\mathrm{{Im}}(z)={b}")
    if d == "M":
        c = r.randint(-9, 9)
        if c == 0:
            return None
        return (f"¿Para qué valor real de $k$ el complejo $(k{'+' if c > 0 else '-'}{abs(c)}){'+' if b > 0 else '-'}{CX(0, abs(b))}$ es imaginario puro?",
                M(f"k={-c}"))
    p, q = r.randint(-9, 9), r.randint(-9, 9)
    if p == 0 or q == 0:
        return None
    return (f"Encuentra $x$ e $y$ reales tales que $(x{'+' if p > 0 else '-'}{abs(p)})+(y{'-' if q > 0 else '+'}{abs(q)})i={CX(a, b)}$.",
            M(f"x={a - p},\\ y={b + q}"))


def g_c_plano(d, r):
    a, b = rz(r)
    cuad = {(1, 1): "I", (-1, 1): "II", (-1, -1): "III", (1, -1): "IV"}
    if d == "B":
        return (f"¿Qué punto del plano complejo representa $z={CX(a, b)}$ y en qué cuadrante está?",
                f"$({a},{b})$, {cuad[(1 if a > 0 else -1, 1 if b > 0 else -1)]} cuadrante.")
    if d == "M":
        return (f"Escribe el complejo que corresponde al punto $({a},{b})$ y el de su simétrico respecto del eje real.",
                M(CX(a, b)) + " y " + M(CX(a, -b)) + " (el conjugado).")
    return (f"Representa $z={CX(a, b)}$ e $iz$. ¿Qué transformación produce multiplicar por $i$?",
            M(f"iz={CX(-b, a)}") + f": rotación de $90^\\circ$ en sentido antihorario, de $({a},{b})$ a $({-b},{a})$.")


def g_c_suma(d, r):
    z, w = rz(r), rz(r)
    if d == "B":
        return MB(f"{PX(*z)}+{PX(*w)}"), M(CX(z[0] + w[0], z[1] + w[1]))
    if d == "M":
        u = rz(r)
        return (MB(f"{PX(*z)}+{PX(*w)}-{PX(*u)}"), M(CX(z[0] + w[0] - u[0], z[1] + w[1] - u[1])))
    k = r.randint(2, 4)
    return MB(f"{k}{PX(*z)}-{PX(*w)}"), M(CX(k * z[0] - w[0], k * z[1] - w[1]))


def g_c_escalar(d, r):
    z = rz(r)
    if d == "B":
        k = r.choice([-3, -2, 2, 3, 4])
        return MB(f"{k}\\cdot{PX(*z)}"), M(CX(k * z[0], k * z[1]))
    if d == "M":
        return MB(f"i\\cdot{PX(*z)}"), M(CX(-z[1], z[0]))
    return MB(f"i^{{2}}\\cdot{PX(*z)}"), M(CX(-z[0], -z[1])) + ": rotación de $180^\\circ$ (el opuesto)."


def g_c_mult(d, r):
    z, w = rz(r, -5, 5), rz(r, -5, 5)
    if d == "B":
        p = mul(z, w)
        return MB(f"{PX(*z)}\\cdot{PX(*w)}"), M(CX(*p))
    if d == "M":
        p = mul(z, z)
        return MB(f"{PX(*z)}^{{2}}"), M(CX(*p))
    z = rz(r, -2, 2)
    p = mul(mul(z, z), z)
    return MB(f"{PX(*z)}^{{3}}"), M(CX(*p))


def g_c_conj(d, r):
    z, w = rz(r), rz(r)
    if d == "B":
        return MB(f"\\overline{{{CX(*z)}}}"), M(CX(z[0], -z[1]))
    if d == "M":
        return (f"Calcula $z+\\bar z$ y $z-\\bar z$ para $z={CX(*z)}$.", M(f"{2 * z[0]}") + " y " + M(CX(0, 2 * z[1])))
    return (f"Comprueba que $\\overline{{z\\cdot w}}=\\bar z\\cdot\\bar w$ con $z={CX(*z)}$ y $w={CX(*w)}$.",
            f"Ambos dan ${CX(*mul((z[0], -z[1]), (w[0], -w[1])))}$.")


def g_c_mod(d, r):
    if d == "B":
        a, b = r.choice([(3, 4), (6, 8), (5, 12), (8, 6), (4, 3), (12, 5), (0, 7), (9, 12)])
        a, b = a * r.choice([1, -1]), b * r.choice([1, -1])
        return MB(f"|{CX(a, b)}|"), M(MOD(a, b))
    z = rz(r)
    if d == "M":
        return (f"$z={CX(*z)}$: calcula $\\bar z$, $|z|$ y $z\\cdot\\bar z$.",
                M(f"\\bar z={CX(z[0], -z[1])}") + "; " + M(f"|z|={MOD(*z)}") + "; " + M(f"z\\bar z={z[0] ** 2 + z[1] ** 2}"))
    w = rz(r)
    p = mul(z, w)
    return (f"Comprueba que $|z\\cdot w|=|z|\\cdot|w|$ con $z={CX(*z)}$ y $w={CX(*w)}$.",
            M(f"|{CX(*p)}|=\\sqrt{{{p[0] ** 2 + p[1] ** 2}}}") + " y " + M(f"\\sqrt{{{z[0] ** 2 + z[1] ** 2}}}\\cdot\\sqrt{{{w[0] ** 2 + w[1] ** 2}}}")
            + ": son iguales.")


def g_c_div(d, r):
    w = rz(r, -4, 4)
    q = rz(r, -4, 4)
    if d == "B":
        k = r.choice([1, 2, 3])
        z = (k * (w[0] ** 2 + w[1] ** 2), 0)
        return MB(f"\\dfrac{{{z[0]}}}{{{CX(*w)}}}"), M(CX(*div(z, w)))
    z = mul(q, w)
    if d == "M":
        return MB(f"\\dfrac{{{CX(*z)}}}{{{CX(*w)}}}"), M(CX(*q))
    z = rz(r, -5, 5)
    return MB(f"\\dfrac{{{CX(*z)}}}{{{CX(*w)}}}"), M(CX(*div(z, w)))


def g_c_inv(d, r):
    z = rz(r, -4, 4)
    n = z[0] ** 2 + z[1] ** 2
    if d == "B":
        return MB(f"\\left({CX(*z)}\\right)^{{-1}}"), M(CX(Q(z[0], n), Q(-z[1], n)))
    if d == "M":
        return (f"Calcula el inverso multiplicativo de $z={CX(*z)}$ y comprueba que $z\\cdot z^{{-1}}=1$.",
                M(f"z^{{-1}}={CX(Q(z[0], n), Q(-z[1], n))}"))
    k = r.randint(2, 5)
    return (f"¿Qué complejos $z$ cumplen $z^{{-1}}=\\dfrac{{\\bar z}}{{{k * k}}}$? Da dos ejemplos.",
            f"Los de módulo ${k}$, porque $z^{{-1}}=\\dfrac{{\\bar z}}{{|z|^2}}$; por ejemplo ${k}$ y ${k}i$.")


def g_c_ec(d, r):
    w, q = rz(r, -4, 4), rz(r, -4, 4)
    z = mul(w, q)
    if d == "B":
        u = rz(r)
        return MB(f"z+{PX(*u)}={CX(*z)}"), M(f"z={CX(z[0] - u[0], z[1] - u[1])}")
    if d == "M":
        return MB(f"{PX(*w)}\\,z={CX(*z)}"), M(f"z={CX(*q)}")
    x, y = r.randint(-5, 5), r.randint(-5, 5)
    k = r.choice([2, 3])
    # z + k*conj(z) = (1+k)x + (1-k)y i
    return MB(f"z+{k}\\bar z={CX((1 + k) * x, (1 - k) * y)}"), M(f"z={CX(x, y)}")


def g_c_cuad(d, r):
    if d == "B":
        k = r.randint(1, 12)
        return MB(f"x^2+{k * k}=0"), M(f"x=\\pm{k}i" if k > 1 else "x=\\pm i")
    a, b = r.randint(-5, 5), r.randint(1, 5)
    # (x-a)^2 + b^2 = 0 -> x^2 -2a x + a^2+b^2
    B, C = -2 * a, a * a + b * b
    lin = "" if B == 0 else (f"{B:+d}x".replace("+1x", "+x").replace("-1x", "-x"))
    sol = M(f"x={CX(a, b)}\\ \\text{{y}}\\ x={CX(a, -b)}")
    if d == "M":
        return MB(f"x^2{lin}+{C}=0"), sol
    return MB(f"2x^2{'' if B == 0 else f'{2 * B:+d}x'}+{2 * C}=0"), sol


def g_c_prob(d, r):
    if d == "B":
        z1, z2 = rz(r, 1, 8), rz(r, -5, 5)
        s = (z1[0] + z2[0], z1[1] + z2[1])
        return (f"Dos impedancias $Z_1={CX(*z1)}$ y $Z_2={CX(*z2)}$ (en ohm) están en serie (se suman). ¿Cuál es la impedancia total?",
                M(f"Z={CX(*s)}") + " ohm")
    if d == "M":
        n = r.randint(10, 400)
        return (f"Calcula $i+i^2+i^3+\\dots+i^{{{n}}}$.", M(CX(*_suma_i(n))))
    z = rz(r, -4, 4)
    return (f"Encuentra un complejo $w$ tal que $w^2={CX(*mul(z, z))}$.", M(f"w={CX(*z)}") + " (o su opuesto).")


def _suma_i(n):
    s = [0, 0]
    for k in range(1, n % 4 + 1):
        v = {1: (0, 1), 2: (-1, 0), 3: (0, -1), 0: (1, 0)}[k % 4]
        s[0] += v[0]
        s[1] += v[1]
    return tuple(s)


IC = "Calcula y escribe el resultado en forma binomial $a+bi$."


def comp3m():
    return [
        S("01", "La unidad imaginaria", "practica", "Escribe usando la unidad imaginaria $i$ y simplifica.", g_c_i, 3, 3),
        S("02", "Potencias de i", "practica", "Calcula la potencia de $i$ y escribe el resultado como $1$, $-1$, $i$ o $-i$.",
          g_c_pot, 3, 3),
        S("03", "Forma binomial", "practica", "Escribe la parte real y la imaginaria, o encuentra los valores que cumplen la "
          "condición.", g_c_bin, 1, 1),
        S("04", "Plano complejo", "representacion", "Representa o identifica el complejo en el plano complejo y responde.",
          g_c_plano, 1, 1),
        S("05", "Adición y sustracción", "practica", IC, g_c_suma, 2, 2),
        S("06", "Producto por un real y por i", "practica", IC, g_c_escalar, 2, 2),
        S("07", "Multiplicación", "practica", IC, g_c_mult, 2, 2),
        S("08", "Conjugado", "practica", "Calcula o comprueba lo que se pide con el conjugado.", g_c_conj, 1, 1),
        S("09", "Módulo", "practica", "Calcula el módulo o lo que se pide.", g_c_mod, 1, 1),
        S("10", "División", "practica", "Calcula el cociente y escribe el resultado en forma binomial $a+bi$.", g_c_div, 2, 2),
        S("11", "Inverso multiplicativo", "practica", "Calcula el inverso multiplicativo o responde.", g_c_inv, 1, 1),
        S("12", "Ecuaciones con complejos", "practica", "Resuelve la ecuación en el conjunto de los números complejos.",
          g_c_ec, 2, 2),
        S("13", "Ecuaciones cuadráticas", "practica", "Resuelve la ecuación en el conjunto de los números complejos.",
          g_c_cuad, 2, 2),
        S("14", "Problemas con complejos", "problema_rutinario", "Resuelve el problema y explica cómo llegaste a la respuesta.",
          g_c_prob, 1, 1),
    ]


# ============================================================================ 4° MATEMÁTICA FINANCIERA
def PS(v):
    return PES(round(v))


def P_(p):
    return DEC(p, 2) + "\\%"


def g_f_fact(d, r):
    c = r.randint(10, 99) * 10000
    if d == "B":
        p = r.choice([2.5, 3, 4.2, 5.2, 6, 8])
        s = r.choice([1, -1])
        return (f"${PS(c)}$ con variación de ${'+' if s > 0 else '-'}{P_(p)}$", M(f"{PS(c)}\\cdot{DEC(1 + s * p / 100, 3)}={PS(c * (1 + s * p / 100))}"))
    if d == "M":
        p1, p2 = r.choice([10, 20, 30]), r.choice([5, 10, 15])
        f = (1 - p1 / 100) * (1 - p2 / 100)
        return (f"${PS(c)}$ con descuentos sucesivos de ${p1}\\%$ y ${p2}\\%$: precio final y descuento total equivalente.",
                f"${PS(c * f)}$; ${P_((1 - f) * 100)}$")
    uf = r.choice([37500, 38200, 39000, 39500])
    k = r.randint(2, 40)
    return MB(f"{k}\\ \\text{{UF}}=\\square") + f" si $1$ UF $={PS(uf)}$", M(PS(k * uf))


def g_f_simple(d, r):
    c, i, t = r.randint(1, 20) * 100000, r.choice([3, 4, 5, 6, 8]), r.randint(2, 6)
    m = c * (1 + i * t / 100)
    if d == "B":
        return (f"Interés simple: ${PS(c)}$, ${i}\\%$ anual, ${t}$ años.", f"$I={PS(c * i * t / 100)}$; $M={PS(m)}$")
    if d == "M":
        return (f"¿Cuántos años se necesitan para que ${PS(c)}$ al ${i}\\%$ anual simple generen ${PS(c * i * t / 100)}$ de interés?",
                M(f"t=\\dfrac{{{num(round(c * i * t / 100))}}}{{{num(c)}\\cdot{DEC(i / 100, 2)}}}={t}") + " años")
    return MB(f"C(1+{DEC(i / 100, 2)}\\cdot{t})={PS(m)}\\Rightarrow C=\\square"), M(PS(c))


def g_f_comp(d, r):
    c, i, t = r.randint(1, 20) * 100000, r.choice([2, 3, 4, 5, 6]), r.randint(2, 5)
    m = c * (1 + i / 100) ** t
    if d == "B":
        return (f"Interés compuesto: ${PS(c)}$ al ${i}\\%$ anual durante ${t}$ años. ¿Monto final?",
                M(f"{PS(c)}\\cdot{DEC(1 + i / 100, 2)}^{{{t}}}\\approx{PS(m)}"))
    if d == "M":
        return (f"¿Cuánto interés genera ${PS(c)}$ al ${i}\\%$ anual compuesto en ${t}$ años?", M(f"\\approx{PS(m - c)}"))
    t = 2
    m = c * (1 + i / 100) ** t
    if abs(m - round(m)) > 1e-6:
        return None
    return MB(f"C\\cdot{DEC(1 + i / 100, 2)}^{{2}}={PS(m)}\\Rightarrow C=\\square"), M(PS(c))


def g_f_sc(d, r):
    c, i, t = r.randint(1, 20) * 100000, r.choice([4, 5, 6, 8, 10]), r.randint(2, 6)
    ms, mc = c * (1 + i * t / 100), c * (1 + i / 100) ** t
    if d == "B":
        return (f"${PS(c)}$ al ${i}\\%$ anual por ${t}$ años: compara el monto con interés simple y compuesto.",
                f"Simple ${PS(ms)}$; compuesto ${PS(mc)}$")
    if d == "M":
        return (f"¿Cuánto más se gana con interés compuesto que con simple al invertir ${PS(c)}$ al ${i}\\%$ anual por ${t}$ años?",
                M(f"\\approx{PS(mc - ms)}"))
    t2 = r.randint(2, 4)
    ms2, mc2 = c * (1 + i * t2 / 100), c * (1 + i / 100) ** t2
    return (f"Con ${PS(c)}$ al ${i}\\%$ anual, ¿cuánto crece la diferencia entre interés compuesto y simple al pasar de "
            f"${t2}$ a ${t2 * 3}$ años? ¿Qué explica ese cambio?",
            f"De $\\approx{PS(mc2 - ms2)}$ a $\\approx{PS(c * (1 + i / 100) ** (3 * t2) - c * (1 + i * 3 * t2 / 100))}$: "
            "en el compuesto los intereses también generan intereses (crecimiento exponencial).")


def g_f_per(d, r):
    c, i, t = r.randint(1, 20) * 100000, r.choice([6, 8, 12]), r.randint(1, 3)
    k, nom = r.choice([(12, "mensual"), (4, "trimestral"), (2, "semestral")])
    m = c * (1 + i / 100 / k) ** (k * t)
    if d == "B":
        return (f"Una tasa de ${i}\\%$ anual capitalizable {nom}, ¿qué tasa se aplica en cada período?", M(P_(i / k)))
    if d == "M":
        return (f"${PS(c)}$ a una tasa anual de ${i}\\%$ capitalizable {nom} durante ${t}$ años. ¿Cuántos períodos hay y cuál es el monto?",
                f"${k * t}$ períodos; ${PS(m)}$")
    m1 = c * (1 + i / 100) ** t
    return (f"${PS(c)}$ al ${i}\\%$ anual por ${t}$ años: compara capitalización anual con capitalización {nom}.",
            f"Anual ${PS(m1)}$; {nom} ${PS(m)}$: rinde más la {nom}.")


def g_f_tasas(d, r):
    i = r.choice([0.3, 0.4, 0.5, 0.6, 0.8, 1, 1.2, 1.5])
    if d == "B":
        return (f"Tasa mensual de ${DEC(i, 1)}\\%$: ¿tasa anual equivalente con interés simple?", M(P_(12 * i)))
    ea = ((1 + i / 100) ** 12 - 1) * 100
    if d == "M":
        return (f"Tasa mensual de ${DEC(i, 1)}\\%$: ¿tasa anual equivalente con interés compuesto? Redondea a la centésima.",
                M(f"{DEC(1 + i / 100, 3)}^{{12}}-1\\approx{P_(ea)}"))
    a = r.choice([6, 8, 10, 12])
    im = ((1 + a / 100) ** (1 / 12) - 1) * 100
    return (f"¿Qué tasa mensual compuesta equivale a ${a}\\%$ anual? Redondea a la centésima.",
            M(f"{DEC(1 + a / 100, 2)}^{{\\frac{{1}}{{12}}}}-1\\approx{P_(im)}"))


def g_f_log(d, r):
    i = r.choice([2, 3, 4, 5, 6, 8, 9, 12])
    if d == "B":
        return (f"Regla del 72: estima en cuántos años se duplica un capital al ${i}\\%$ anual.", M(f"72:{i}={DEC(72 / i, 1)}") + " años")
    t = math.log(2) / math.log(1 + i / 100)
    if d == "M":
        return (f"¿En cuántos años se duplica un capital al ${i}\\%$ anual compuesto? Usa logaritmos.",
                M(f"t=\\dfrac{{\\log2}}{{\\log{DEC(1 + i / 100, 2)}}}\\approx{DEC(t, 1)}") + " años")
    k = r.choice([3, 4])
    t = math.log(k) / math.log(1 + i / 100)
    return (f"¿En cuántos años se {'triplica' if k == 3 else 'cuadruplica'} un capital al ${i}\\%$ anual compuesto?",
            M(f"t=\\dfrac{{\\log{k}}}{{\\log{DEC(1 + i / 100, 2)}}}\\approx{DEC(t, 1)}") + " años")


def g_f_vp(d, r):
    m, i, t = r.randint(2, 50) * 100000, r.choice([3, 4, 5, 6]), r.randint(1, 5)
    vp = m / (1 + i / 100) ** t
    if d == "B":
        return (f"Valor presente de ${PS(m)}$ a recibir en ${t}$ años al ${i}\\%$ anual.", M(f"\\approx{PS(vp)}"))
    if d == "M":
        hoy = round(vp * r.choice([0.95, 1.05]), -3)
        mejor = "recibir hoy" if hoy > vp else "esperar"
        return (f"¿Qué conviene: recibir ${PS(hoy)}$ hoy o ${PS(m)}$ en ${t}$ años, si el dinero rinde ${i}\\%$ anual?",
                f"Valor presente de lo futuro $\\approx{PS(vp)}$: conviene {mejor}.")
    k = r.choice([2, 3])
    t = r.choice([8, 10, 12, 15])
    tasa = (k ** (1 / t) - 1) * 100
    return (f"¿Qué tasa anual compuesta {'duplica' if k == 2 else 'triplica'} un capital en ${t}$ años?",
            M(f"{k}^{{\\frac{{1}}{{{t}}}}}-1\\approx{P_(tasa)}"))


def g_f_ahorro(d, r):
    a, i, n = r.randint(1, 10) * 10000, r.choice([0.3, 0.4, 0.5, 0.6]), r.choice([12, 24, 36])
    j = i / 100
    vf = a * ((1 + j) ** n - 1) / j
    if d == "B":
        return (f"Si depositas ${PS(a)}$ al mes durante ${n}$ meses sin intereses, ¿cuánto juntas?", M(PS(a * n)))
    if d == "M":
        return (f"Depósitos mensuales de ${PS(a)}$ al ${DEC(i, 1)}\\%$ por período durante ${n}$ períodos. ¿Monto acumulado?",
                M(f"\\approx{PS(vf)}"))
    meta = r.randint(5, 30) * 100000
    dep = meta * j / ((1 + j) ** n - 1)
    return (f"¿Cuánto hay que depositar cada mes al ${DEC(i, 1)}\\%$ mensual para juntar ${PS(meta)}$ en ${n}$ meses?",
            M(f"\\approx{PS(dep)}"))


def g_f_cuota(d, r):
    c, i, n = r.randint(2, 30) * 100000, r.choice([1, 1.5, 2, 2.5]), r.choice([6, 12, 18, 24])
    j = i / 100
    cuota = round(c * j / (1 - (1 + j) ** -n))
    if d == "B":
        return (f"Un crédito se paga en ${n}$ cuotas de ${PS(cuota)}$. ¿Cuánto se paga en total?", M(PS(cuota * n)))
    if d == "M":
        return (f"Crédito de ${PS(c)}$ al ${DEC(i, 1)}\\%$ mensual en ${n}$ cuotas fijas. ¿Valor de la cuota?", M(f"\\approx{PS(cuota)}"))
    return (f"Crédito de ${PS(c)}$ al ${DEC(i, 1)}\\%$ mensual en ${n}$ cuotas fijas. ¿Cuota, total pagado e intereses?",
            f"Cuota $\\approx{PS(cuota)}$; total $\\approx{PS(cuota * n)}$; intereses $\\approx{PS(cuota * n - c)}$")


def g_f_costo(d, r):
    c, n = r.randint(3, 20) * 100000, r.choice([6, 10, 12])
    q = round(c * r.uniform(1.05, 1.3) / n, -3)
    if d == "B":
        return (f"Crédito de ${PS(c)}$ en ${n}$ cuotas de ${PS(q)}$: costo total e intereses.", f"${PS(q * n)}$; intereses ${PS(q * n - c)}$")
    q2, n2 = round(c * r.uniform(1.05, 1.3) / (n * 2), -3), n * 2
    t1, t2 = q * n, q2 * n2
    if d == "M":
        mejor = "la primera" if t1 < t2 else "la segunda"
        return (f"Para un crédito de ${PS(c)}$: ${n}$ cuotas de ${PS(q)}$ o ${n2}$ cuotas de ${PS(q2)}$. ¿Cuál tiene menor costo total?",
                f"${PS(t1)}$ vs ${PS(t2)}$: {mejor}.")
    p = (t1 - c) / c * 100
    return (f"Un crédito de ${PS(c)}$ se paga en ${n}$ cuotas de ${PS(q)}$. ¿Qué porcentaje del monto pedido son los intereses?",
            M(f"\\dfrac{{{num(round(t1 - c))}}}{{{num(c)}}}\\cdot100\\approx{P_(p)}"))


def g_f_ipc(d, r):
    p = r.randint(2, 50) * 1000
    inf = r.choice([3, 4, 5, 6, 7])
    if d == "B":
        return (f"Un producto costaba ${PS(p)}$ y la inflación anual fue ${inf}\\%$. ¿Cuánto cuesta un año después?",
                M(PS(p * (1 + inf / 100))))
    if d == "M":
        m, n = r.choice([0.3, 0.4, 0.5, 0.6]), r.choice([3, 6, 12])
        acc = ((1 + m / 100) ** n - 1) * 100
        return (f"El IPC subió ${DEC(m, 1)}\\%$ cada mes durante ${n}$ meses. ¿Inflación acumulada?",
                M(f"{DEC(1 + m / 100, 3)}^{{{n}}}-1\\approx{P_(acc)}"))
    s = r.choice([2, 3, 4, 6, 8])
    real = ((1 + s / 100) / (1 + inf / 100) - 1) * 100
    if s == inf:
        return None
    return (f"Si tu sueldo sube ${s}\\%$ y la inflación es ${inf}\\%$, ¿ganaste o perdiste poder adquisitivo? ¿Cuánto?",
            ("Ganaste" if real > 0 else "Perdiste") + f": $\\dfrac{{{DEC(1 + s / 100, 2)}}}{{{DEC(1 + inf / 100, 2)}}}-1\\approx{P_(real)}$")


def g_f_real(d, r):
    i, inf = r.choice([5, 6, 7, 8, 9]), r.choice([2, 3, 4, 5])
    real = ((1 + i / 100) / (1 + inf / 100) - 1) * 100
    if d == "B":
        return (f"Rentabilidad real aproximada (nominal menos inflación) de un ahorro al ${i}\\%$ con inflación de ${inf}\\%$.",
                M(f"\\approx{i - inf}\\%"))
    if d == "M":
        return (f"Rentabilidad real de un ahorro al ${i}\\%$ con inflación de ${inf}\\%$.", M(f"\\approx{P_(real)}"))
    uf0 = r.choice([37000, 38000, 39000])
    uf1 = round(uf0 * (1 + inf / 100))
    return (f"La UF pasó de ${PS(uf0)}$ a ${PS(uf1)}$ en un año. ¿Cuál fue la variación? ¿Qué significa para un crédito en UF?",
            f"$\\approx{P_((uf1 - uf0) / uf0 * 100)}$: la deuda en pesos sube en esa proporción.")


def g_f_prob(d, r):
    if d == "B":
        c, i = r.randint(5, 50) * 100000, r.choice([0.3, 0.4, 0.5])
        return (f"Depósito a plazo: ${PS(c)}$ a $30$ días al ${DEC(i, 1)}\\%$ mensual. ¿Ganancia?", M(PS(c * i / 100)))
    if d == "M":
        a_, pa, pb = r.randint(8, 20) * 10000, r.choice([20, 25, 30]), r.choice([10, 15])
        b_ = round(a_ * r.uniform(0.8, 0.95), -3)
        fa, fb = a_ * (1 - pa / 100), b_ * (1 - pb / 100)
        if fa == fb:
            return None
        return (f"El mismo televisor cuesta ${PS(a_)}$ en la tienda A, con ${pa}\\%$ de descuento, y ${PS(b_)}$ en la tienda B, "
                f"con ${pb}\\%$ de descuento. ¿Cuál conviene?",
                f"A: ${PS(fa)}$; B: ${PS(fb)}$. Conviene {'A' if fa < fb else 'B'}.")
    im, ia = r.choice([0.6, 0.7, 0.8, 0.9]), r.choice([8, 9, 10, 11])
    ea = ((1 + im / 100) ** 12 - 1) * 100
    return (f"Banco X: ${DEC(im, 1)}\\%$ mensual. Banco Y: ${ia}\\%$ anual. Para un ahorro, ¿cuál rinde más en un año (compuesto)?",
            f"X: ${DEC(1 + im / 100, 3)}^{{12}}-1\\approx{P_(ea)}$. Rinde más {'X' if ea > ia else 'Y'}.")


def fin4m():
    return [
        S("01", "Factores de variación", "practica", "Calcula lo que se pide usando factores de variación.", g_f_fact, 1, 1),
        S("02", "Interés simple", "practica", "Calcula lo que se pide con interés simple.", g_f_simple, 1, 1),
        S("03", "Interés compuesto", "practica", "Calcula lo que se pide con interés compuesto.", g_f_comp, 1, 1),
        S("04", "Simple y compuesto", "practica", "Compara el interés simple y el compuesto.", g_f_sc, 1, 1),
        S("05", "Períodos de capitalización", "practica", "Calcula con la capitalización indicada.", g_f_per, 1, 1),
        S("06", "Tasas equivalentes", "practica", "Calcula la tasa equivalente que se pide.", g_f_tasas, 1, 1),
        S("07", "Tiempo con logaritmos", "practica", "Calcula el tiempo pedido, mostrando tus cálculos.", g_f_log, 1, 1),
        S("08", "Valor presente", "practica", "Calcula el valor presente o la tasa y, si se pregunta, decide qué conviene.",
          g_f_vp, 1, 1),
        S("09", "Ahorro periódico", "practica", "Calcula el monto ahorrado o el depósito necesario.", g_f_ahorro, 1, 1),
        S("10", "Cuotas fijas", "practica", "Calcula la cuota fija del crédito o lo que se pide sobre el costo total.",
          g_f_cuota, 1, 1),
        S("11", "Costo de créditos", "practica", "Calcula el costo total del crédito y compara las alternativas.", g_f_costo, 1, 1),
        S("12", "Inflación, IPC y UF", "practica", "Responde la pregunta sobre inflación, IPC o UF, mostrando tus cálculos.",
          g_f_ipc, 1, 1),
        S("13", "Índices económicos", "practica", "Calcula la rentabilidad real o la variación del índice que se pide.", g_f_real, 1, 1),
        S("14", "Problemas financieros", "problema_rutinario", "Compara las alternativas con cálculos, decide cuál conviene "
          "y fundamenta tu decisión.", g_f_prob, 1, 1),
    ]


SPECS = {"3M-NUM-COMP": comp3m, "4M-NUM-FIN": fin4m}
