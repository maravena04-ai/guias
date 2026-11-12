"""amp_media1.py · Generadores de la ampliación de Álgebra para 1° medio."""
import math

import sympy as sp

from algebra_ampliacion import S
from amp_util import num, P, R, X, Y, SYM, ro, rom, nz, DEC, PES, J, pt, mcd

a, b, x, y = SYM["a"], SYM["b"], SYM["x"], SYM["y"]


def pa(e):
    return f"({P(e)})"


def prod(*fs):
    return "".join(pa(f) for f in fs)


def SQ(n):
    """sqrt(n) simplificada en LaTeX."""
    e = sp.sqrt(n)
    if e.is_integer:
        return str(e)
    c, rr = e.as_coeff_Mul()
    rad = int(rr ** 2)
    return (str(c) if c != 1 else "") + f"\\sqrt{{{rad}}}"


# ============================================================================ PRODUCTOS NOTABLES
def g_monomios(d, r):
    if d == "B":
        f1 = nz(r, -9, 9) * x ** r.randint(1, 4)
        f2 = nz(r, -9, 9) * x ** r.randint(1, 4)
        fs = [f1, f2]
    elif d == "M":
        fs = [nz(r, -6, 6) * a ** r.randint(0, 3) * b ** r.randint(0, 3) for _ in range(3)]
        if any(f.is_number for f in fs):
            return None
    else:
        fs = [sp.Rational(nz(r, -7, 7), r.choice([2, 3, 4, 5])) * a ** r.randint(1, 3) * b ** r.randint(1, 3) for _ in range(2)]
    return f"${prod(*fs)}$", rom(P(sp.Mul(*fs)))


def g_mono_poli(d, r):
    if d == "B":
        m = nz(r, -6, 6) * x
        pl = nz(r, 1, 7) * x + nz(r, -9, 9)
    elif d == "M":
        m = nz(r, -5, 5) * a * b ** r.randint(0, 1)
        pl = nz(r, -4, 4) * a ** 2 + nz(r, -5, 5) * a * b + nz(r, -4, 4) * b ** 2
    else:
        m = sp.Rational(nz(r, -5, 5), r.choice([2, 3, 4])) * x ** 2
        pl = sp.Rational(nz(r, -6, 6), r.choice([3, 5])) * x ** 2 + nz(r, -4, 4) * x + sp.Rational(nz(r, -3, 3), 2)
    if m.is_number:
        return None
    return f"${P(m)}({P(pl)})$", rom(P(sp.expand(m * pl)))


def g_binomios(d, r):
    if d == "B":
        f1, f2 = nz(r, 1, 4) * x + nz(r, -7, 7), nz(r, 1, 4) * x + nz(r, -7, 7)
        if sp.Poly(f1, x).LC() == 1 and sp.Poly(f2, x).LC() == 1:
            return None
    elif d == "M":
        f1 = nz(r, -5, 5) * a + nz(r, -5, 5) * b
        f2 = nz(r, -5, 5) * a + nz(r, -5, 5) * b
    else:
        f1 = nz(r, 1, 4) * x + nz(r, -5, 5)
        f2 = x ** 2 + nz(r, -4, 4) * x + nz(r, -5, 5)
    return f"${prod(f1, f2)}$", rom(P(sp.expand(f1 * f2)))


def g_cuad_bin(d, r):
    if d == "B":
        f = x + nz(r, -12, 12)
    elif d == "M":
        f = nz(r, 2, 7) * r.choice([x, a]) + nz(r, -9, 9)
    else:
        f = r.choice([sp.Rational(1, r.choice([2, 3])) * x + nz(r, -6, 6) * y, x ** 2 + nz(r, -7, 7),
                      nz(r, 2, 5) * a ** 2 + nz(r, -5, 5) * b])
    return f"$({P(f)})^2$", rom(P(sp.expand(f ** 2)))


def g_suma_dif(d, r):
    if d == "B":
        u, v = x, nz(r, 1, 15)
    elif d == "M":
        u, v = nz(r, 2, 8) * a, nz(r, 1, 9) * b
    else:
        u, v = r.choice([(x ** 2, nz(r, 1, 9)), (sp.Rational(nz(r, 1, 5), r.choice([2, 3, 4])) * x, nz(r, 1, 9) * y), (a * b, nz(r, 2, 12))])
    o = r.random() < 0.5
    txt = prod(u + v, u - v) if o else prod(u - v, u + v)
    return f"${txt}$", rom(P(sp.expand((u + v) * (u - v))))


def g_comun(d, r):
    p_, q_ = r.sample([v for v in range(-12, 13) if v != 0], 2)
    if d == "B":
        p_, q_ = r.sample(range(1, 10), 2)
        u = x
    elif d == "M":
        u = r.choice([x, 2 * x, 3 * a])
    else:
        u = r.choice([x ** 2, a * b, 4 * x ** 2, x * y])
    return f"${prod(u + p_, u + q_)}$", rom(P(sp.expand((u + p_) * (u + q_))))


def g_cubo(d, r):
    if d == "B":
        f = r.choice([x, a, y, SYM["m"]]) + r.randint(1, 4)
    elif d == "M":
        f = r.choice([x, a]) - r.randint(1, 5) if r.random() < 0.5 else nz(r, 2, 3) * x + r.randint(1, 4)
    else:
        f = nz(r, 2, 3) * x + nz(r, -3, 3) * y if r.random() < 0.5 else x ** 2 - nz(r, 1, 3)
    return f"$({P(f)})^3$", rom(P(sp.expand(f ** 3)))


def g_pascal(d, r):
    if d == "B":
        n = r.randint(3, 7)
        fila = [math.comb(n, k) for k in range(n + 1)]
        return f"Escribe la fila del triángulo de Pascal que da los coeficientes de $(a+b)^{n}$.", rom(",\\ ".join(map(str, fila)))
    if d == "M":
        f = x + nz(r, -3, 3)
        n = 4
        return f"Desarrolla $({P(f)})^{n}$ usando el triángulo de Pascal.", rom(P(sp.expand(f ** n)))
    n = r.choice([5, 6])
    c_ = nz(r, -2, 2)
    k = r.randint(1, n - 1)
    coef = math.comb(n, k) * c_ ** k
    return (f"Sin desarrollar todo, calcula el coeficiente del término en $x^{{{n - k}}}y^{{{k}}}$ de $({P(x + c_ * y)})^{n}$.",
            f"${math.comb(n, k)}\\cdot({c_})^{{{k}}}={ro(coef)}$")


def esp_pnot():
    return [
        S("01", "Multiplica monomios", "practica", "Multiplica los coeficientes y suma los exponentes de las potencias de igual base.", g_monomios, 2, 2),
        S("02", "Monomio por polinomio", "practica", "Aplica la propiedad distributiva.", g_mono_poli, 2, 1),
        S("03", "Multiplicación de binomios y trinomios", "practica", "Multiplica término a término y reduce.", g_binomios, 2, 1),
        S("04", "Desarrolla el cuadrado de binomio", "practica", "Usa $(a\\pm b)^2=a^2\\pm2ab+b^2$.", g_cuad_bin, 2, 2),
        S("05", "Suma por su diferencia", "practica", "Usa $(a+b)(a-b)=a^2-b^2$.", g_suma_dif, 2, 2),
        S("06", "Binomios con término común", "practica", "Usa $(x+a)(x+b)=x^2+(a+b)x+ab$.", g_comun, 2, 2),
        S("07", "Desarrolla el cubo de binomio", "practica", "Usa $(a\\pm b)^3=a^3\\pm3a^2b+3ab^2\\pm b^3$.", g_cubo, 2, 1),
        S("08", "Triángulo de Pascal", "practica", "Usa el triángulo de Pascal para obtener los coeficientes.", g_pascal, 1, 1),
    ]


# ============================================================================ FACTORIZACIÓN
def _primitivo(pl, vs):
    """True si los coeficientes de pl no tienen factor común y ninguna variable divide a todos los términos."""
    po = sp.Poly(pl, *vs)
    cs = [int(c) for c in po.coeffs()]
    if math.gcd(*cs) != 1 or len(cs) < 2:
        return False
    for i in range(len(vs)):
        if min(m[i] for m in po.monoms()) > 0:
            return False
    return True


def g_fc_mono(d, r):
    if d == "B":
        k = r.randint(2, 9)
        rest = nz(r, 1, 9) * x + nz(r, -9, 9)
        mono, vs = k, [x]
    elif d == "M":
        k = r.randint(2, 6)
        e = r.randint(1, 3)
        mono = k * x ** e
        rest = nz(r, 1, 7) * x ** r.randint(1, 2) + nz(r, -9, 9)
        vs = [x]
    else:
        k = r.randint(2, 6)
        mono = k * a * b ** r.randint(1, 2)
        rest = nz(r, 1, 5) * a + nz(r, -5, 5) * b + nz(r, -5, 5)
        vs = [a, b]
    if not _primitivo(rest, vs) or sp.Poly(rest, *vs).LC() < 0:
        return None
    return f"${P(sp.expand(mono * rest))}$", rom(f"{P(mono)}({P(rest)})")


def g_fc_poli(d, r):
    q = r.choice([x, a, y]) + nz(r, -7, 7)
    if d == "B":
        c1, c2 = r.sample(range(2, 10), 2)
        otra = 'y' if q.free_symbols != {y} else 'z'
        txt = f"{c1}({P(q)})+{otra}({P(q)})"
        return f"${txt}$", rom(f"({P(q)})({otra}+{c1})")
    if d == "M":
        c1 = nz(r, 2, 9)
        lt = 'm' if q.free_symbols != {SYM['m']} else 'n'
        return f"${lt}({P(q)})-{c1}({P(q)})$", rom(f"({P(q)})({lt}-{c1})")
    u, v = r.sample(["x", "y", "a", "b"], 2)
    p1, p2 = r.sample(["m", "n", "p"], 2)
    return (f"${p1}({u}-{v})+{p2}({v}-{u})$", f"${p1}({u}-{v})-{p2}({u}-{v})={ro(f'({u}-{v})({p1}-{p2})')}$")


def g_agrupa(d, r):
    if d == "B":
        f1 = x + y
        f2 = a + nz(r, 2, 9)
    elif d == "M":
        f1 = nz(r, 2, 5) * x + nz(r, -5, 5) * y
        f2 = a + nz(r, -6, 6) * b
        if not _primitivo(f1, [x, y]):
            return None
    else:
        f1 = x ** 2 + nz(r, 1, 9)
        f2 = x + nz(r, -7, 7)
    e = sp.expand(f1 * f2)
    if len(sp.Add.make_args(e)) != 4:
        return None
    return f"${P(e)}$", rom(prod(f2, f1) if d != "A" else prod(f1, f2))


def g_tcp(d, r):
    if d == "B":
        f = x + nz(r, -12, 12)
    elif d == "M":
        f = nz(r, 2, 7) * x + nz(r, -9, 9)
    else:
        f = r.choice([nz(r, 2, 5) * x + nz(r, -5, 5) * y, x ** 2 + nz(r, -8, 8), nz(r, 2, 5) * a * b + nz(r, -7, 7)])
    if sp.Poly(f, *sorted(f.free_symbols, key=str)).LC() < 0:
        f = -f
    co = [int(c) for c in sp.Poly(f, *sorted(f.free_symbols, key=str)).coeffs()]
    if math.gcd(*co) != 1:
        return None
    return f"${P(sp.expand(f ** 2))}$", rom(f"({P(f)})^2")


def g_dif_cuad(d, r):
    if d == "B":
        k = r.randint(1, 15)
        return f"${P(x ** 2 - k * k)}$", rom(f"(x+{k})(x-{k})")
    if d == "M":
        p_, q_ = r.randint(2, 9), r.randint(1, 9)
        if mcd(p_, q_) != 1:
            return None
        u, v = p_ * a, q_ * b
        return f"${P(u ** 2 - v ** 2)}$", rom(f"({P(u + v)})({P(u - v)})")
    t = r.choice([0, 1, 2])
    if t == 0:
        k = r.randint(1, 5)
        return f"${P(x ** 4 - k ** 4)}$", rom(f"(x^2+{k * k})(x+{k})(x-{k})")
    if t == 1:
        q_ = r.randint(1, 9)
        dd = r.choice([2, 3, 5])
        return (f"$\\dfrac{{x^2}}{{{dd * dd}}}-{q_ * q_}$", rom(f"\\left(\\dfrac{{x}}{{{dd}}}+{q_}\\right)\\left(\\dfrac{{x}}{{{dd}}}-{q_}\\right)"))
    k = nz(r, -6, 6)
    m = r.randint(1, 9)
    return (f"$({P(x + k)})^2-{m * m}$", f"$({P(x + k)}+{m})({P(x + k)}-{m})={ro(prod(x + k + m, x + k - m))}$")


def g_trin(d, r):
    if d == "B":
        p_, q_ = r.sample(range(1, 10), 2)
        u = x
    elif d == "M":
        p_, q_ = r.sample([v for v in range(-11, 12) if v != 0], 2)
        if p_ > 0 and q_ > 0:
            return None
        u = r.choice([x, a, SYM["m"]])
    else:
        p_, q_ = r.sample([v for v in range(-9, 10) if v != 0], 2)
        u = r.choice([x ** 2, x * y, a * b])
        if u == x * y:
            e = sp.expand((x + p_ * y) * (x + q_ * y))
            return f"${P(e)}$", rom(prod(x + p_ * y, x + q_ * y))
    e = sp.expand((u + p_) * (u + q_))
    return f"${P(e)}$", rom(prod(u + p_, u + q_))


def g_cubos(d, r):
    if d == "B":
        k = r.randint(1, 5)
        s = r.choice([1, -1])
        f, g = x + s * k, x ** 2 - s * k * x + k * k
        return f"${P(x ** 3 + s * k ** 3)}$", rom(prod(f, g))
    if d == "M":
        p_, q_ = r.randint(2, 5), r.randint(1, 5)
        s = r.choice([1, -1])
        f = p_ * x + s * q_
        g = sp.expand((p_ * x) ** 2 - s * p_ * q_ * x + q_ * q_)
        return f"${P(sp.expand((p_ * x) ** 3 + s * q_ ** 3))}$", rom(prod(f, g))
    p_, q_ = r.randint(1, 4), r.randint(1, 4)
    s = r.choice([1, -1])
    u, v = p_ * a, q_ * b
    if r.random() < 0.4:
        u = x ** 2
    f = u + s * v
    g = sp.expand(u ** 2 - s * u * v + v ** 2)
    return f"${P(sp.expand(u ** 3 + s * v ** 3))}$", rom(prod(f, g))


def g_axbxc(d, r):
    if d == "B":
        p_, q_ = r.choice([2, 3]), r.randint(1, 7)
        s_ = r.randint(1, 7)
        f1, f2 = p_ * x + q_, x + s_
    elif d == "M":
        p_, r_ = r.choice([(2, 1), (3, 1), (5, 1), (2, 3), (3, 2)])
        f1, f2 = p_ * x + nz(r, -7, 7), r_ * x + nz(r, -7, 7)
    else:
        p_, r_ = r.choice([(2, 3), (3, 4), (6, 1), (4, 3), (2, 5), (5, 3)])
        f1, f2 = p_ * x + nz(r, -5, 5) * y, r_ * x + nz(r, -5, 5) * y
    for f in (f1, f2):
        co = [int(c) for c in sp.Poly(f, *sorted(f.free_symbols, key=str)).coeffs()]
        if math.gcd(*co) != 1:
            return None
    return f"${P(sp.expand(f1 * f2))}$", rom(prod(f1, f2))


def g_combinada(d, r):
    if d == "B":
        k, m = r.randint(2, 6), r.randint(1, 9)
        return f"${P(k * x ** 2 - k * m * m)}$", f"${k}(x^2-{m * m})={ro(f'{k}(x+{m})(x-{m})')}$"
    if d == "M":
        t = r.choice([0, 1])
        k, m = r.randint(2, 5), nz(r, -7, 7)
        if t == 0:
            return f"${P(sp.expand(k * (x + m) ** 2))}$", f"${k}({P(sp.expand((x + m) ** 2))})={ro(f'{k}({P(x + m)})^2')}$"
        p_, q_ = r.sample([v for v in range(-8, 9) if v != 0], 2)
        e = sp.expand(k * x * (x + p_) * (x + q_))
        return f"${P(e)}$", rom(f"{k}x{prod(x + p_, x + q_)}")
    t = r.choice([0, 1, 2])
    if t == 0:
        k = r.randint(1, 3)
        return f"${P(sp.expand(x ** 4 - k ** 4))}$", rom(f"(x^2+{k * k})(x+{k})(x-{k})")
    if t == 1:
        p_ = nz(r, -6, 6)
        q_ = r.randint(1, 5)
        e = sp.expand((x + p_) * (x ** 2 - q_ * q_))
        return f"${P(e)}$", rom(prod(x + p_, x + q_, x - q_))
    k, m = r.randint(2, 5), r.randint(1, 4)
    e = sp.expand(k * x ** 3 - k * m ** 3)
    return f"${P(e)}$", rom(f"{k}{prod(x - m, x ** 2 + m * x + m * m)}")


def esp_fact():
    return [
        S("01", "Factor común monomio", "practica", "Factoriza extrayendo el máximo factor común.", g_fc_mono, 2, 2),
        S("02", "Factor común polinomio", "practica", "Factoriza extrayendo el binomio común.", g_fc_poli, 2, 2),
        S("03", "Factoriza por agrupación", "practica", "Agrupa los términos de a dos, extrae factor común y factoriza.", g_agrupa, 2, 2),
        S("04", "Trinomio cuadrado perfecto", "practica", "Factoriza como cuadrado de binomio.", g_tcp, 2, 2),
        S("05", "Diferencia de cuadrados", "practica", "Factoriza como suma por diferencia (hasta donde se pueda).", g_dif_cuad, 2, 2),
        S("06", "Trinomio de la forma $x^2+bx+c$", "practica", "Busca dos números cuyo producto sea $c$ y cuya suma sea $b$.", g_trin, 2, 2),
        S("07", "Suma y diferencia de cubos", "practica", "Usa $a^3\\pm b^3=(a\\pm b)(a^2\\mp ab+b^2)$.", g_cubos, 2, 1),
        S("08", "Trinomio de la forma $ax^2+bx+c$", "practica", "Factoriza el trinomio.", g_axbxc, 2, 2),
        S("09", "Factorización completa", "practica", "Factoriza completamente (extrae primero el factor común, si lo hay).", g_combinada, 2, 1),
    ]


# ============================================================================ ECUACIÓN DE LA RECTA
def general(A_, B_, C_):
    """Ax+By+C=0 con A>0 (o B>0 si A=0) y coeficientes enteros primitivos."""
    A_, B_, C_ = sp.Rational(A_), sp.Rational(B_), sp.Rational(C_)
    L = sp.ilcm(A_.q, B_.q, C_.q)
    A_, B_, C_ = int(A_ * L), int(B_ * L), int(C_ * L)
    g = math.gcd(A_, B_, C_)
    A_, B_, C_ = A_ // g, B_ // g, C_ // g
    if A_ < 0 or (A_ == 0 and B_ < 0):
        A_, B_, C_ = -A_, -B_, -C_
    return f"{P(A_ * X + B_ * Y + C_, [X, Y])}=0"


def expl(m, n):
    return f"y={P(sp.Rational(m) * X + sp.Rational(n))}"


def g_plano(d, r):
    if d == "B":
        p_, q_ = nz(r, -9, 9), nz(r, -9, 9)
        c = {(1, 1): "primer", (-1, 1): "segundo", (-1, -1): "tercer", (1, -1): "cuarto"}[(1 if p_ > 0 else -1, 1 if q_ > 0 else -1)]
        return f"¿En qué cuadrante está el punto ${pt(p_, q_)}$?", f"En el {ro(c + ' cuadrante')}."
    if d == "M":
        x1, y1, x2, y2 = (nz(r, -9, 9, ()) for _ in range(4))
        return (f"Calcula el punto medio del segmento de extremos $A{pt(x1, y1)}$ y $B{pt(x2, y2)}$.",
                f"$M={ro(pt(sp.Rational(x1 + x2, 2), sp.Rational(y1 + y2, 2)))}$")
    x1, y1, mx, my = (nz(r, -8, 8, ()) for _ in range(4))
    return (f"$M{pt(mx, my)}$ es el punto medio de $AB$ y $A{pt(x1, y1)}$. Determina las coordenadas de $B$.",
            f"$B={ro(pt(2 * mx - x1, 2 * my - y1))}$")


TRIPLES = [(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 15, 17), (9, 12, 15)]


def g_dist(d, r):
    x1, y1 = nz(r, -6, 6, ()), nz(r, -6, 6, ())
    if d == "B":
        p_, q_, h = r.choice(TRIPLES)
        if r.random() < 0.5:
            p_, q_ = q_, p_
        x2, y2 = x1 + r.choice([1, -1]) * p_, y1 + r.choice([1, -1]) * q_
        return f"$A{pt(x1, y1)}$ y $B{pt(x2, y2)}$", f"$d=\\sqrt{{{p_ * p_}+{q_ * q_}}}={ro(h)}$"
    if d == "M":
        dx, dy = nz(r, -7, 7), nz(r, -7, 7)
        s = dx * dx + dy * dy
        if sp.sqrt(s).is_integer:
            return None
        return f"$A{pt(x1, y1)}$ y $B{pt(x1 + dx, y1 + dy)}$", f"$d=\\sqrt{{{dx * dx}+{dy * dy}}}={ro(SQ(s))}$"
    p_, q_, h = r.choice(TRIPLES)
    k1, k2 = y1 + q_, y1 - q_
    return (f"Determina los valores de $k$ para que la distancia entre $A{pt(x1, y1)}$ y $B({x1 + p_},k)$ sea ${h}$.",
            f"${p_ * p_}+({P(SYM['k'] - y1)})^2={h * h}$: $k={ro(k1)}$ o $k={ro(k2)}$")


def g_pend(d, r):
    if d == "B":
        m = nz(r, -5, 5)
        x1, y1 = nz(r, -6, 6, ()), nz(r, -6, 6, ())
        dx = nz(r, 1, 4)
        return f"$A{pt(x1, y1)}$ y $B{pt(x1 + dx, y1 + m * dx)}$", f"$m={ro(m)}$"
    if d == "M":
        x1, y1, x2, y2 = (nz(r, -9, 9, ()) for _ in range(4))
        if x1 == x2 or sp.Rational(y2 - y1, x2 - x1).q == 1:
            return None
        return f"$A{pt(x1, y1)}$ y $B{pt(x2, y2)}$", f"$m={ro(R(sp.Rational(y2 - y1, x2 - x1)))}$"
    m = nz(r, -4, 4)
    x1, x2 = r.sample(range(-6, 7), 2)
    y2 = nz(r, -9, 9)
    k = y2 - m * (x2 - x1)
    return (f"La pendiente de la recta que pasa por $A({x1},k)$ y $B{pt(x2, y2)}$ es ${m}$. Calcula $k$.",
            f"$\\dfrac{{{y2}-k}}{{{x2 - x1}}}={m}$: $k={ro(k)}$")


def g_explicita(d, r):
    if d == "B":
        m, n = nz(r, -7, 7), nz(r, -9, 9)
        return f"Identifica pendiente y coeficiente de posición de ${expl(m, n)}$.", f"$m={ro(m)}$, $n={ro(n)}$"
    if d == "M":
        A_, B_, C_ = nz(r, -6, 6), nz(r, -6, 6), nz(r, -12, 12)
        m, n = sp.Rational(-A_, B_), sp.Rational(C_, B_)
        return f"Escribe en forma explícita ${P(A_ * X + B_ * Y, [X, Y])}={C_}$ e indica $m$ y $n$.", f"${ro(expl(m, n))}$; $m={R(m)}$, $n={R(n)}$"
    p_, q_, h, k = nz(r, 2, 5), nz(r, 2, 5), nz(r, -5, 5), nz(r, -5, 5)
    m = sp.Rational(q_, p_)
    n = k - m * h
    return (f"Escribe en forma explícita: ${p_}({P(Y - k)})={q_}({P(X - h)})$.", f"${ro(expl(m, n))}$")


def g_ptopend(d, r):
    x1, y1 = nz(r, -6, 6, ()), nz(r, -6, 6, ())
    if d == "B":
        m = nz(r, -5, 5)
        return f"$m={m}$, punto ${pt(x1, y1)}$", f"$y-({y1})={m}(x-({x1}))$; ${ro(expl(m, y1 - m * x1))}$"
    if d == "M":
        m = sp.Rational(nz(r, -5, 5), r.choice([2, 3, 4]))
        if m.q == 1:
            return None
        return f"$m={R(m)}$, punto ${pt(x1, y1)}$", f"${ro(expl(m, y1 - m * x1))}$"
    m0, n0 = nz(r, -4, 4), nz(r, -6, 6)
    if r.random() < 0.5:
        m = m0
        return (f"Recta paralela a ${expl(m0, n0)}$ que pasa por ${pt(x1, y1)}$.", f"$m={m}$: ${ro(expl(m, y1 - m * x1))}$")
    m = sp.Rational(-1, m0)
    return (f"Recta perpendicular a ${expl(m0, n0)}$ que pasa por ${pt(x1, y1)}$.", f"$m={R(m)}$: ${ro(expl(m, y1 - m * x1))}$")


def g_dos_puntos(d, r):
    if d == "B":
        m, n = nz(r, -5, 5), nz(r, -9, 9)
        x2 = nz(r, -5, 5)
        return f"$A{pt(0, n)}$ y $B{pt(x2, m * x2 + n)}$", f"$m={m}$; ${ro(expl(m, n))}$"
    if d == "M":
        m, n = nz(r, -5, 5), nz(r, -9, 9)
    else:
        m, n = sp.Rational(nz(r, -7, 7), r.choice([2, 3, 4])), sp.Rational(nz(r, -9, 9), r.choice([1, 2, 3]))
        if m.q == 1:
            return None
    x1, x2 = r.sample([v for v in range(-6, 7) if v != 0], 2)
    y1, y2 = sp.Rational(m * x1 + n), sp.Rational(m * x2 + n)
    if y1.q != 1 or y2.q != 1:
        return None
    return f"$A{pt(x1, y1)}$ y $B{pt(x2, y2)}$", f"$m={R(m)}$; ${ro(expl(m, n))}$"


def g_general(d, r):
    if d == "B":
        m, n = nz(r, -6, 6), nz(r, -9, 9)
        return f"Escribe en forma general: ${expl(m, n)}$.", f"${ro(general(m, -1, n))}$"
    if d == "M":
        m, n = sp.Rational(nz(r, -5, 5), r.choice([2, 3, 4, 5])), sp.Rational(nz(r, -9, 9), r.choice([1, 2, 3]))
        if m.q == 1:
            return None
        return f"Escribe en forma general: ${expl(m, n)}$.", f"${ro(general(m, -1, n))}$"
    x1, y1, x2, y2 = (nz(r, -7, 7, ()) for _ in range(4))
    if x1 == x2 or y1 == y2:
        return None
    A_, B_ = y2 - y1, x1 - x2
    C_ = -(A_ * x1 + B_ * y1)
    return f"Escribe en forma general la recta que pasa por ${pt(x1, y1)}$ y ${pt(x2, y2)}$.", f"${ro(general(A_, B_, C_))}$"


def g_hv(d, r):
    p_, q_ = nz(r, -9, 9), nz(r, -9, 9)
    if d == "B":
        t = r.choice(["horizontal", "paralela al eje $X$"])
        return f"Escribe la ecuación de la recta {t} que pasa por ${pt(p_, q_)}$.", f"${ro(f'y={q_}')}$"
    if d == "M":
        t = r.choice(["vertical", "paralela al eje $Y$", "perpendicular al eje $X$"])
        return f"Escribe la ecuación de la recta {t} que pasa por ${pt(p_, q_)}$.", f"${ro(f'x={p_}')}$"
    x1, x2 = sorted(r.sample(range(-8, 9), 2))
    y1, y2 = sorted(r.sample(range(-8, 9), 2))
    return (f"Calcula el área del rectángulo limitado por las rectas $x={x1}$, $x={x2}$, $y={y1}$ e $y={y2}$.",
            f"${x2 - x1}\\cdot{y2 - y1}={ro(( x2 - x1) * (y2 - y1))}$ u$^2$")


def g_graf(d, r):
    if d == "B":
        m, n = nz(r, -5, 5), nz(r, -9, 9)
        p_ = nz(r, -5, 5)
        q_ = m * p_ + n + r.choice([0, 0, 1, -1])
        si = q_ == m * p_ + n
        return (f"¿Pertenece el punto ${pt(p_, q_)}$ a la recta ${expl(m, n)}$?",
                f"${m}\\cdot({p_}){'+' if n > 0 else '-'}{abs(n)}={m * p_ + n}$: {ro('Sí') if si else ro('No')}.")
    if d == "M":
        A_, B_ = nz(r, 1, 6), nz(r, -6, 6)
        k = sp.ilcm(A_, abs(B_)) * nz(r, -2, 2)
        return (f"Calcula las intersecciones con los ejes de ${P(A_ * X + B_ * Y, [X, Y])}={k}$ para graficarla.",
                f"Eje $X$: ${ro(pt(sp.Rational(k, A_), 0))}$; eje $Y$: ${ro(pt(0, sp.Rational(k, B_)))}$.")
    m, n = nz(r, -5, 5), nz(r, -9, 9)
    q_ = nz(r, -12, 12)
    p_ = sp.Rational(q_ - n, m)
    return (f"El punto $P(a,{q_})$ pertenece a la recta ${expl(m, n)}$. Calcula $a$.", f"${q_}={P(m * a + n)}$: $a={ro(R(p_))}$")


def esp_recta():
    return [
        S("01", "Puntos en el plano", "practica", "Responde usando las coordenadas.", g_plano, 1, 1),
        S("02", "Distancia entre puntos", "practica", "Calcula la distancia entre los puntos (o el valor pedido).", g_dist, 1, 1),
        S("03", "Calcula la pendiente", "practica", "Calcula la pendiente $m=\\dfrac{y_2-y_1}{x_2-x_1}$ (o el valor pedido).", g_pend, 2, 2),
        S("04", "Forma explícita", "representacion", "Trabaja con la forma explícita $y=mx+n$.", g_explicita, 1, 1),
        S("05", "Punto y pendiente", "practica", "Construye la ecuación de la recta y escríbela en forma explícita.", g_ptopend, 1, 1),
        S("06", "Recta por dos puntos", "practica", "Calcula la pendiente y escribe la ecuación de la recta en forma explícita.", g_dos_puntos, 2, 2),
        S("07", "Forma general", "representacion", "Escribe en la forma $Ax+By+C=0$ con coeficientes enteros y $A>0$.", g_general, 1, 1),
        S("08", "Rectas horizontales y verticales", "practica", "Responde usando rectas paralelas a los ejes.", g_hv, 1, 1),
        S("09", "Puntos de la recta y gráfico", "representacion", "Responde para poder graficar la recta.", g_graf, 1, 1),
    ]


# ============================================================================ SISTEMAS DE ECUACIONES
def sist(e1, e2):
    return f"$\\begin{{cases}}{e1}\\\\{e2}\\end{{cases}}$"


def lin(A_, B_, C_):
    return f"{P(A_ * X + B_ * Y, [X, Y])}={R(C_)}"


def sol_xy(s, t):
    return f"$\\ro{{(x,y)={pt(s, t)}}}$"


def _sis(r, d):
    """Sistema con solución entera única: coeficientes según dificultad."""
    s, t = nz(r, -6, 6, ()), nz(r, -6, 6, ())
    while True:
        rng_ = {"B": 3, "M": 5, "A": 7}[d]
        A1, B1, A2, B2 = (nz(r, -rng_, rng_) for _ in range(4))
        if A1 * B2 - A2 * B1 != 0:
            return (A1, B1, A1 * s + B1 * t), (A2, B2, A2 * s + B2 * t), s, t


def g_es_sol(d, r):
    (A1, B1, C1), (A2, B2, C2), s, t = _sis(r, "B" if d == "B" else "M")
    if d == "A":
        s, t = nz(r, -5, 5), nz(r, -5, 5)
        k1, k2 = nz(r, -5, 5), nz(r, -5, 5)
        av, bv = nz(r, -5, 5), nz(r, -5, 5)
        e1 = f"ax{'+' if k1 > 0 else '-'}{abs(k1) if abs(k1) != 1 else ''}y={av * s + k1 * t}"
        e2 = f"{P(k2 * X)}+by={k2 * s + bv * t}"
        return (f"El par ${pt(s, t)}$ es solución de " + sist(e1, e2) + ". Calcula $a$ y $b$.",
                f"$a={ro(av)}$, $b={ro(bv)}$")
    ps, pt_ = (s, t) if r.random() < 0.5 else (s + nz(r, -2, 2), t)
    es = (ps, pt_) == (s, t)
    return (f"¿Es ${pt(ps, pt_)}$ solución de " + sist(lin(A1, B1, C1), lin(A2, B2, C2)) + "?",
            (ro("Sí") + ": cumple ambas ecuaciones.") if es else (ro("No") + ": no cumple al menos una de las ecuaciones."))


def g_clasif(d, r):
    A1, B1 = nz(r, -5, 5), nz(r, -5, 5)
    C1 = nz(r, -9, 9)
    k = nz(r, -3, 3, (0, 1))
    t = r.choice(["unica", "sin", "inf"]) if d != "B" else "unica"
    if t == "unica":
        A2, B2 = nz(r, -5, 5), nz(r, -5, 5)
        if A1 * B2 == A2 * B1:
            return None
        C2 = nz(r, -9, 9)
        res = "Tiene " + ro("una única solución") + " (las pendientes son distintas)."
    elif t == "sin":
        A2, B2, C2 = k * A1, k * B1, k * C1 + nz(r, -3, 3)
        res = ro("No tiene solución") + " (rectas paralelas distintas)."
    else:
        A2, B2, C2 = k * A1, k * B1, k * C1
        res = "Tiene " + ro("infinitas soluciones") + " (rectas coincidentes)."
    if d == "A" and t == "unica":
        return None
    return sist(lin(A1, B1, C1), lin(A2, B2, C2)), res


def g_param(d, r):
    if d == "B":
        s, t = nz(r, -5, 5), nz(r, -5, 5)
        B1, C2 = nz(r, -5, 5), nz(r, -5, 5)
        k = nz(r, -5, 5)
        return (f"Calcula $k$ para que ${pt(s, t)}$ sea solución de $kx{'+' if B1 > 0 else '-'}{abs(B1) if abs(B1) != 1 else ''}y={k * s + B1 * t}$.",
                f"$k\\cdot({s}){'+' if B1 > 0 else '-'}{abs(B1)}\\cdot({t})={k * s + B1 * t}$: $k={ro(k)}$") if s != 0 else None
    A2, B2 = nz(r, -4, 4), nz(r, -4, 4)
    m = nz(r, -3, 3, (0,))
    B1 = m * B2
    k = m * A2
    if d == "M":
        C1, C2 = nz(r, -9, 9), nz(r, -9, 9)
        if C1 == m * C2:
            return None
        return (f"¿Para qué valor de $k$ el sistema " + sist(f"kx{'+' if B1 > 0 else '-'}{abs(B1) if abs(B1) != 1 else ''}y={C1}", lin(A2, B2, C2)) + " no tiene solución?",
                f"$k={ro(k)}$ (rectas paralelas).")
    C2 = nz(r, -9, 9)
    return ("Calcula $k$ y $c$ para que el sistema " + sist(f"kx{'+' if B1 > 0 else '-'}{abs(B1) if abs(B1) != 1 else ''}y=c", lin(A2, B2, C2)) + " tenga infinitas soluciones.",
            f"$k={ro(k)}$ y $c={ro(m * C2)}$")


def g_sust(d, r):
    s, t = nz(r, -6, 6, ()), nz(r, -6, 6, ())
    if d == "B":
        m, n = nz(r, -4, 4), 0
        n = t - m * s
        A_, B_ = nz(r, -5, 5), nz(r, -5, 5)
        if A_ + B_ * m == 0:
            return None
        return sist(f"y={P(m * X + n)}", lin(A_, B_, A_ * s + B_ * t)), sol_xy(s, t)
    if d == "M":
        B1 = nz(r, -5, 5)
        A2, B2 = nz(r, -5, 5), nz(r, -5, 5)
        if B2 - A2 * B1 == 0:
            return None
        return sist(lin(1, B1, s + B1 * t), lin(A2, B2, A2 * s + B2 * t)), sol_xy(s, t)
    (A1, B1, C1), (A2, B2, C2), s, t = _sis(r, "M")
    s, t = sp.Rational(nz(r, -7, 7), 2), sp.Rational(nz(r, -5, 5), r.choice([1, 3]))
    A1 = 1
    if A2 * B1 == B2:
        return None
    return sist(lin(1, B1, s + B1 * t), lin(A2, B2, A2 * s + B2 * t)), sol_xy(s, t)


def g_igual(d, r):
    s, t = nz(r, -6, 6, ()), nz(r, -6, 6, ())
    if d == "B":
        m1, m2 = r.sample([v for v in range(-5, 6) if v != 0], 2)
        return sist(f"y={P(m1 * X + t - m1 * s)}", f"y={P(m2 * X + t - m2 * s)}"), sol_xy(s, t)
    if d == "M":
        b1, b2 = r.sample([v for v in range(-5, 6) if v != 0], 2)
        return sist(lin(1, -b1, s - b1 * t), lin(1, -b2, s - b2 * t)), sol_xy(s, t)
    m1, m2 = r.sample([sp.Rational(v, 2) for v in range(-7, 8, 2)], 2)
    return sist(f"y={P(m1 * X + t - m1 * s)}", f"y={P(m2 * X + t - m2 * s)}"), sol_xy(s, t)


def g_reduc(d, r):
    s, t = nz(r, -6, 6, ()), nz(r, -6, 6, ())
    if d == "B":
        A_, B_ = nz(r, 1, 5), nz(r, 1, 5)
        A2 = nz(r, -5, 5)
        if A2 == -A_ or A2 == A_:
            return None
        return sist(lin(A_, B_, A_ * s + B_ * t), lin(A2, -B_, A2 * s - B_ * t)), sol_xy(s, t)
    (A1, B1, C1), (A2, B2, C2), s, t = _sis(r, d)
    if d == "M" and not (A1 % A2 == 0 or B1 % B2 == 0 or A2 % A1 == 0 or B2 % B1 == 0):
        return None
    if d == "A" and (abs(A1) == 1 or abs(B1) == 1 or abs(A2) == 1 or abs(B2) == 1):
        return None
    return sist(lin(A1, B1, C1), lin(A2, B2, C2)), sol_xy(s, t)


def g_sis_prob(d, r):
    if d == "B":
        p_, q_ = sorted(r.sample(range(3, 60), 2))
        return (f"La suma de dos números es ${p_ + q_}$ y su diferencia es ${q_ - p_}$. ¿Cuáles son los números?",
                f"$\\begin{{cases}}x+y={p_ + q_}\\\\x-y={q_ - p_}\\end{{cases}}$: $\\ro{{{q_}}}$ y $\\ro{{{p_}}}$.")
    if d == "M":
        pa_, pn = r.choice([(3500, 2000), (4000, 2500), (5000, 3000), (3000, 1500)])
        na, nn = r.randint(10, 60), r.randint(10, 60)
        tot = pa_ * na + pn * nn
        return (f"Se vendieron ${na + nn}$ entradas: las de adulto a ${PES(pa_)}$ y las de niño a ${PES(pn)}$. Si se recaudaron ${PES(tot)}$, ¿cuántas entradas de cada tipo se vendieron?",
                f"$\\begin{{cases}}x+y={na + nn}\\\\{num(pa_)}x+{num(pn)}y={num(tot)}\\end{{cases}}$: $\\ro{{{na}}}$ de adulto y $\\ro{{{nn}}}$ de niño.")
    t = r.choice([0, 1])
    if t == 0:
        dec_, uni = r.randint(1, 9), r.randint(1, 9)
        if dec_ == uni:
            return None
        n1 = 10 * dec_ + uni
        n2 = 10 * uni + dec_
        return (f"Las cifras de un número de dos cifras suman ${dec_ + uni}$. Si se invierte el orden de las cifras, el número {'aumenta' if n2 > n1 else 'disminuye'} en ${abs(n2 - n1)}$. ¿Cuál es el número?",
                f"$\\begin{{cases}}x+y={dec_ + uni}\\\\(10y+x)-(10x+y)={n2 - n1}\\end{{cases}}$: el número es $\\ro{{{n1}}}$.")
    m1, m2 = r.choice([(100, 500), (50, 100), (10, 50)])
    c1, c2 = r.randint(5, 30), r.randint(5, 30)
    return (f"En una alcancía hay ${c1 + c2}$ monedas, unas de ${PES(m1)}$ y otras de ${PES(m2)}$, que suman ${PES(m1 * c1 + m2 * c2)}$. ¿Cuántas monedas hay de cada tipo?",
            f"$\\begin{{cases}}x+y={c1 + c2}\\\\{m1}x+{m2}y={num(m1 * c1 + m2 * c2)}\\end{{cases}}$: $\\ro{{{c1}}}$ de ${PES(m1)}$ y $\\ro{{{c2}}}$ de ${PES(m2)}$.")


def esp_sist():
    return [
        S("01", "¿Es solución del sistema?", "practica", "Responde reemplazando los valores en ambas ecuaciones.", g_es_sol, 1, 1, "Argumentar"),
        S("02", "Clasifica el sistema", "practica", "Determina si el sistema tiene una, ninguna o infinitas soluciones, sin resolverlo.", g_clasif, 2, 1, "Argumentar"),
        S("03", "Sistemas con parámetro", "numero_que_falta", "Determina el valor del parámetro que cumple la condición.", g_param, 1, 1),
        S("04", "Método de sustitución", "practica", "Resuelve usando el método de sustitución.", g_sust, 2, 2),
        S("05", "Método de igualación", "practica", "Resuelve usando el método de igualación.", g_igual, 2, 2),
        S("06", "Método de reducción", "practica", "Resuelve usando el método de reducción.", g_reduc, 2, 2),
        S("07", "Problemas con sistemas", "problema_rutinario",
          "Plantea un sistema de dos ecuaciones con dos incógnitas, resuélvelo y responde.", g_sis_prob, 1, 1, "Modelar"),
    ]


SPECS = {"1M-ALG-PNOT": esp_pnot, "1M-ALG-FACT": esp_fact, "1M-ALG-RECTA": esp_recta, "1M-ALG-SIST": esp_sist}
