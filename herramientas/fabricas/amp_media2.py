"""amp_media2.py · Generadores de la ampliación de Álgebra para 2° medio."""
import math

import sympy as sp

from algebra_ampliacion import S
from algebra_2m_cuad import RZ, raices, FORM, SOLS, VERT, REC, CANON, PTO
from amp_util import num, P, R, X, SYM, ro, rom, nz, DEC, PES, J, pt

x, k = X, SYM["k"]
Rt = sp.Rational


def EQ0(A_, B_, C_):
    return P(A_ * x ** 2 + B_ * x + C_) + "=0"


def F(A_, B_, C_, nom="f"):
    return f"{nom}(x)={P(A_ * x ** 2 + B_ * x + C_)}"


def de_raices(r1, r2, lead=1):
    """Coeficientes enteros primitivos de la ecuación con raíces r1, r2."""
    r1, r2 = Rt(r1), Rt(r2)
    L = sp.ilcm(r1.q, r2.q) * lead
    e = sp.expand(L * (x - r1) * (x - r2))
    A_, B_, C_ = (int(c) for c in sp.Poly(e, x).all_coeffs())
    g = math.gcd(A_, B_, C_)
    return A_ // g, B_ // g, C_ // g


# ============================================================================ ECUACIÓN CUADRÁTICA
def g_coefs(d, r):
    if d == "B":
        A_, B_, C_ = nz(r, -6, 6), nz(r, -9, 9), nz(r, -9, 9)
        izq, der = A_ * x ** 2 + C_, -B_ * x
        txt = f"{P(izq)}={P(der)}"
    elif d == "M":
        p_, q_, c_ = nz(r, -6, 6), nz(r, -6, 6), nz(r, -9, 9)
        txt = f"({P(x + p_)})({P(x + q_)})={c_}"
        A_, B_, C_ = 1, p_ + q_, p_ * q_ - c_
    else:
        p_, q_, c_ = nz(r, 2, 4), nz(r, -5, 5), nz(r, -4, 4)
        txt = f"({P(p_ * x + q_)})^2=x({P(x + c_)})"
        A_, B_, C_ = p_ * p_ - 1, 2 * p_ * q_ - c_, q_ * q_
    if A_ < 0:
        A_, B_, C_ = -A_, -B_, -C_
    return f"${txt}$", f"${ro(EQ0(A_, B_, C_))}$: $a={A_}$, $b={B_}$, $c={C_}$"


def g_incompl(d, r):
    if d == "B":
        q_ = r.randint(1, 12)
        a_ = r.choice([1, 1, 2, 3])
        return f"${EQ0(a_, 0, -a_ * q_ * q_)}$", f"$x={ro(f'\\pm {q_}')}$"
    if d == "M":
        a_, b_ = nz(r, -6, 6), nz(r, -15, 15)
        r2 = Rt(-b_, a_)
        return f"${EQ0(a_, b_, 0)}$", f"$x({P(a_ * x + b_)})=0$: $x_1={ro(0)}$, $x_2={ro(R(r2))}$"
    p_, q_ = r.randint(1, 9), r.choice([2, 3, 4, 5, 6, 7])
    if math.gcd(p_, q_) != 1:
        return None
    if r.random() < 0.5:
        return f"${EQ0(q_ * q_, 0, -p_ * p_)}$", f"$x={ro(f'\\pm {R(Rt(p_, q_))}')}$"
    c_ = r.choice([2, 3, 5, 6, 7, 10, 11])
    return f"${EQ0(q_, 0, -q_ * c_)}$", f"$x={ro(f'\\pm\\sqrt{{{c_}}}')}$"


def g_factoriza(d, r):
    if d == "B":
        r1, r2 = r.sample([v for v in range(-9, 10) if v != 0], 2)
        A_, B_, C_ = de_raices(r1, r2)
        return f"${EQ0(A_, B_, C_)}$", f"$({P(x - r1)})({P(x - r2)})=0$: {SOLS(A_, B_, C_)}"
    if d == "M":
        r1 = nz(r, -6, 6)
        r2 = Rt(nz(r, -5, 5), r.choice([2, 3, 5]))
        if r2.q == 1:
            return None
        A_, B_, C_ = de_raices(r1, r2)
        return f"${EQ0(A_, B_, C_)}$", SOLS(A_, B_, C_)
    r1, r2 = r.sample([v for v in range(-8, 9) if v != 0], 2)
    while r1 + r2 == 0:                       # si no, queda x(x)=K
        r1, r2 = r.sample([v for v in range(-8, 9) if v != 0], 2)
    c_ = nz(r, -6, 6)
    # x(x + c) = K  con raíces r1, r2:  x^2 - (r1+r2)x + r1 r2 = 0
    cc = -(r1 + r2)
    K = -r1 * r2
    return f"$x({P(x + cc)})={K}$", f"${EQ0(1, cc, -K)}$: {SOLS(1, cc, -K)}"


def g_complet(d, r):
    if d == "B":
        h, q_ = nz(r, -8, 8), r.randint(1, 9)
        return f"$({P(x - h)})^2={q_ * q_}$", f"$x{'-' if h > 0 else '+'}{abs(h)}=\\pm{q_}$: $x_1={ro(h - q_)}$, $x_2={ro(h + q_)}$"
    if d == "M":
        h = nz(r, -6, 6)
        c_ = r.choice([2, 3, 5, 6, 7, 10])
        B_, C_ = -2 * h, h * h - c_
        return f"${EQ0(1, B_, C_)}$", f"$({P(x - h)})^2={c_}$: $x={ro(f'{h}\\pm\\sqrt{{{c_}}}')}$"
    a_ = r.choice([2, 3])
    h = nz(r, -5, 5)
    q_ = r.randint(1, 6)
    B_, C_ = -2 * a_ * h, a_ * (h * h - q_ * q_)
    return f"${EQ0(a_, B_, C_)}$", f"Divide por ${a_}$: $({P(x - h)})^2={q_ * q_}$: $x_1={ro(h - q_)}$, $x_2={ro(h + q_)}$"


def g_formula(d, r):
    if d == "B":
        r1, r2 = r.sample([v for v in range(-9, 10) if v != 0], 2)
        A_, B_, C_ = de_raices(r1, r2)
    elif d == "M":
        A_, B_, C_ = nz(r, 1, 3), nz(r, -9, 9), nz(r, -9, 9)
        D = B_ * B_ - 4 * A_ * C_
        if D <= 0 or sp.sqrt(D).is_integer:
            return None
    else:
        r1 = Rt(nz(r, -7, 7), r.choice([2, 3, 4]))
        r2 = Rt(nz(r, -7, 7), r.choice([1, 2, 3, 5]))
        if r1 == r2 or r1.q == 1:
            return None
        A_, B_, C_ = de_raices(r1, r2)
    D = B_ * B_ - 4 * A_ * C_
    return f"${EQ0(A_, B_, C_)}$", f"$\\Delta={D}$: {SOLS(A_, B_, C_)}"


def g_discr(d, r):
    if d == "B":
        A_, B_, C_ = nz(r, -4, 4), nz(r, -9, 9), nz(r, -9, 9)
        txt = EQ0(A_, B_, C_)
    elif d == "M":
        A_ = nz(r, 1, 4)
        h = nz(r, -5, 5)
        t = r.choice([-1, 0, 1])
        B_, C_ = -2 * A_ * h, A_ * h * h + t * r.randint(1, 4)
        txt = EQ0(A_, B_, C_)
    else:
        p_, q_ = nz(r, -5, 5), nz(r, -9, 9)
        A_, B_, C_ = 1, p_, -q_
        txt = f"x({P(x + p_)})={q_}"
        if r.random() < 0.5:
            A_, B_, C_ = 1, -2 * p_, p_ * p_ + q_
            txt = f"({P(x - p_)})^2={-q_}"
    D = B_ * B_ - 4 * A_ * C_
    nat = "dos soluciones reales distintas" if D > 0 else ("una solución real (doble)" if D == 0 else "no tiene soluciones reales")
    return f"${txt}$", f"$\\Delta={D}$: {ro(nat)}."


def g_sumaprod(d, r):
    if d == "B":
        A_, B_, C_ = 1, nz(r, -12, 12), nz(r, -20, 20)
    else:
        A_, B_, C_ = nz(r, 2, 6), nz(r, -12, 12), nz(r, -12, 12)
    if B_ * B_ - 4 * A_ * C_ < 0:
        return None
    s, p_ = Rt(-B_, A_), Rt(C_, A_)
    if d != "A":
        return f"${EQ0(A_, B_, C_)}$", f"$x_1+x_2={ro(R(s))}$; $x_1\\cdot x_2={ro(R(p_))}$"
    t = r.choice([0, 1])
    if t == 0:
        return (f"Sin resolver ${EQ0(A_, B_, C_)}$, calcula $\\dfrac{{1}}{{x_1}}+\\dfrac{{1}}{{x_2}}$.",
                f"$\\dfrac{{x_1+x_2}}{{x_1x_2}}={ro(R(s / p_))}$")
    return (f"Sin resolver ${EQ0(A_, B_, C_)}$, calcula $x_1^2+x_2^2$.",
            f"$(x_1+x_2)^2-2x_1x_2={ro(R(s * s - 2 * p_))}$")


def g_desde(d, r):
    if d == "B":
        r1, r2 = r.sample([v for v in range(-9, 10)], 2)
        A_, B_, C_ = de_raices(r1, r2)
        return f"$x_1={r1}$ y $x_2={r2}$", f"${ro(EQ0(A_, B_, C_))}$"
    if d == "M":
        r1, r2 = Rt(nz(r, -7, 7), r.choice([2, 3])), nz(r, -6, 6)
        if r1.q == 1:
            return None
        A_, B_, C_ = de_raices(r1, r2)
        return f"$x_1={R(r1)}$ y $x_2={r2}$", f"${ro(EQ0(A_, B_, C_))}$ (con coeficientes enteros)"
    p_, c_ = nz(r, -5, 5), r.choice([2, 3, 5, 6, 7])
    q_ = r.randint(1, 2)
    B_, C_ = -2 * p_, p_ * p_ - q_ * q_ * c_
    rad = f"{'' if q_ == 1 else q_}\\sqrt{{{c_}}}"
    return f"$x_1={p_}+{rad}$ y $x_2={p_}-{rad}$", f"$s={2 * p_}$, $p={C_}$: ${ro(EQ0(1, B_, C_))}$"


def g_param_c(d, r):
    if d == "B":
        s0 = nz(r, -5, 5)
        C_ = nz(r, -12, 12)
        kk = Rt(-(s0 * s0) - C_, s0)
        if kk.q != 1:
            return None
        return (f"Determina $k$ para que $x={s0}$ sea solución de $x^2+kx{'+' if C_ > 0 else '-'}{abs(C_)}=0$.",
                f"${s0 * s0}{'+' if s0 > 0 else '-'}{abs(s0) if abs(s0) != 1 else ''}k{'+' if C_ > 0 else '-'}{abs(C_)}=0$: $k={ro(R(kk))}$")
    if d == "M":
        q_ = r.randint(1, 9)
        a_ = r.choice([1, 1, 4, 9])
        return (f"Determina los valores de $k$ para que ${P(a_ * x ** 2)}+kx+{q_ * q_}=0$ tenga una solución doble.",
                f"$\\Delta=k^2-{4 * a_ * q_ * q_}=0$: $k={ro(f'\\pm {2 * q_ * int(math.isqrt(a_))}')}$")
    t = r.choice([0, 1])
    B_ = nz(r, -9, 9)
    if t == 0:
        lim = Rt(B_ * B_, 4)
        return (f"¿Para qué valores de $k$ la ecuación ${P(x ** 2 + B_ * x)}+k=0$ tiene dos soluciones reales distintas?",
                f"$\\Delta={B_ * B_}-4k>0$: $\\ro{{k<{R(lim)}}}$")
    p_ = nz(r, -6, 6)
    return (f"En $x^2+({P(k + B_)})x-{abs(p_) * 2}=0$, ¿cuánto debe valer $k$ para que la suma de las soluciones sea ${p_}$?",
            f"$-(k{'+' if B_ > 0 else '-'}{abs(B_)})={p_}$: $k={ro(-p_ - B_)}$")


def g_prob_cuad(d, r):
    if d == "B":
        n = r.randint(2, 15)
        if r.random() < 0.5:
            return (f"El área de un cuadrado es ${n * n}$ cm$^2$. Plantea una ecuación y calcula la medida de su lado.",
                    f"$x^2={n * n}$: lado $\\ro{{{n}}}$ cm (la solución negativa no sirve).")
        return (f"La suma de un número natural y su cuadrado es ${n + n * n}$. ¿Cuál es el número?",
                f"$x^2+x-{n + n * n}=0$: $x={ro(n)}$ (se descarta $x={-n - 1}$).")
    if d == "M":
        w, e_ = r.randint(3, 12), r.randint(1, 8)
        return (f"El largo de un rectángulo mide ${e_}$ cm más que su ancho y su área es ${w * (w + e_)}$ cm$^2$. Calcula sus dimensiones.",
                f"$x(x+{e_})={w * (w + e_)}$: ancho $\\ro{{{w}}}$ cm y largo $\\ro{{{w + e_}}}$ cm.")
    t = r.choice([0, 1])
    if t == 0:
        n = r.randint(3, 20)
        return (f"El producto de dos números naturales consecutivos es ${n * (n + 1)}$. ¿Cuáles son?",
                f"$x(x+1)={n * (n + 1)}$: $\\ro{{{n}}}$ y $\\ro{{{n + 1}}}$.")
    v = r.choice([10, 15, 20, 25, 30])
    t1 = r.randint(1, v // 5 - 1)
    hh = v * t1 - 5 * t1 * t1
    t2 = Rt(v, 5) - t1
    return (f"La altura de una pelota es $h(t)={v}t-5t^2$ (metros, $t$ en segundos). ¿En qué instantes está a ${hh}$ m de altura?",
            f"$5t^2-{v}t+{hh}=0$: $t={ro(min(t1, t2))}$ s y $t={ro(max(t1, t2))}$ s." if t1 != t2 else f"$t={ro(t1)}$ s (altura máxima).")


def esp_ecuad():
    return [
        S("01", "Forma general y coeficientes", "representacion", "Escribe la ecuación en la forma $ax^2+bx+c=0$ (con $a>0$) e identifica $a$, $b$ y $c$.", g_coefs, 1, 1),
        S("02", "Ecuaciones incompletas", "practica", "Resuelve la ecuación cuadrática incompleta.", g_incompl, 2, 2),
        S("03", "Resuelve factorizando", "practica", "Escribe en la forma $ax^2+bx+c=0$, factoriza y resuelve.", g_factoriza, 2, 1),
        S("04", "Completa el cuadrado", "practica", "Resuelve completando el cuadrado de binomio.", g_complet, 1, 1),
        S("05", "Fórmula general", "practica", "Resuelve con la fórmula $x=\\dfrac{-b\\pm\\sqrt{b^2-4ac}}{2a}$.", g_formula, 2, 1),
        S("06", "Naturaleza de las soluciones", "practica", "Calcula el discriminante y decide cuántas soluciones reales tiene la ecuación, sin resolverla.", g_discr, 2, 1, "Argumentar"),
        S("07", "Suma y producto de las soluciones", "practica", "Usa $x_1+x_2=-\\dfrac{b}{a}$ y $x_1\\cdot x_2=\\dfrac{c}{a}$.", g_sumaprod, 1, 1),
        S("08", "Ecuación a partir de sus soluciones", "practica", "Escribe una ecuación cuadrática con coeficientes enteros que tenga esas soluciones.", g_desde, 2, 1),
        S("09", "Ecuaciones con parámetro", "numero_que_falta", "Determina el valor del parámetro que cumple la condición.", g_param_c, 1, 1),
        S("10", "Problemas con ecuaciones cuadráticas", "problema_rutinario", "Plantea una ecuación cuadrática, resuélvela y responde.", g_prob_cuad, 1, 1, "Modelar"),
    ]


# ============================================================================ FUNCIÓN CUADRÁTICA
def coefs(r, d):
    if d == "B":
        return nz(r, -3, 3), 2 * nz(r, -4, 4), nz(r, -9, 9)
    if d == "M":
        return nz(r, -4, 4), nz(r, -9, 9), nz(r, -9, 9)
    return Rt(nz(r, -5, 5), r.choice([1, 2, 3])), nz(r, -8, 8), nz(r, -9, 9)


def g_concav(d, r):
    if d == "B":
        A_, B_, C_ = coefs(r, "M")
        return f"${F(A_, B_, C_)}$", f"$a={A_}$: {ro('cóncava hacia arriba' if A_ > 0 else 'cóncava hacia abajo')}."
    if d == "M":
        A_, B_, C_ = coefs(r, "M")
        txt = f"f(x)={J(str(C_), P(B_ * x), P(A_ * x ** 2))}"
        return f"${txt}$", f"$a={A_}$: {ro('cóncava hacia arriba' if A_ > 0 else 'cóncava hacia abajo')}."
    c_ = nz(r, -6, 6)
    s_ = r.choice(["arriba", "abajo"])
    rel = ">" if s_ == "arriba" else "<"
    return (f"¿Para qué valores de $k$ la función $f(x)=({P(k + c_)})x^2+3x-1$ es cóncava hacia {s_}?",
            f"$k{'+' if c_ > 0 else '-'}{abs(c_)}{rel}0$: $\\ro{{k{rel}{-c_}}}$")


def g_inty(d, r):
    if d == "B":
        A_, B_, C_ = coefs(r, "M")
        return f"${F(A_, B_, C_)}$", f"${ro(PTO(0, C_))}$"
    if d == "M":
        p_, q_ = nz(r, -7, 7), nz(r, -7, 7)
        a_ = r.choice([1, -1, 2, -2, 3])
        return f"$f(x)={'' if a_ == 1 else ('-' if a_ == -1 else a_)}({P(x + p_)})({P(x + q_)})$", f"$f(0)={a_ * p_ * q_}$: ${ro(PTO(0, a_ * p_ * q_))}$"
    a_, h, kk = nz(r, -3, 3), nz(r, -5, 5), nz(r, -9, 9)
    return (f"$f(x)={'' if a_ == 1 else ('-' if a_ == -1 else a_)}({P(x - h)})^2{'+' if kk > 0 else '-'}{abs(kk)}$",
            f"$f(0)={a_ * h * h + kk}$: ${ro(PTO(0, a_ * h * h + kk))}$")


def g_intx(d, r):
    if d == "B":
        r1, r2 = r.sample([v for v in range(-8, 9) if v != 0], 2)
        A_, B_, C_ = 1, -(r1 + r2), r1 * r2
    elif d == "M":
        r1, r2 = nz(r, -6, 6), Rt(nz(r, -7, 7), r.choice([2, 3]))
        if r2.q == 1:
            return None
        A_, B_, C_ = de_raices(r1, r2)
        if r.random() < 0.5:
            A_, B_, C_ = -A_, -B_, -C_
    else:
        A_, B_, C_ = nz(r, -3, 3), nz(r, -8, 8), nz(r, -8, 8)
        D = B_ * B_ - 4 * A_ * C_
        if D > 0 and sp.sqrt(D).is_integer:
            return None
    rs, D = raices(A_, B_, C_)
    if not rs:
        return f"${F(A_, B_, C_)}$", f"$\\Delta={D}<0$: {ro('no corta al eje $X$')}."
    if len(rs) == 1:
        return f"${F(A_, B_, C_)}$", f"Solo lo toca en ${ro(PTO(rs[0], 0))}$."
    return f"${F(A_, B_, C_)}$", f"${ro(PTO(rs[0], 0))}$ y ${ro(PTO(rs[1], 0))}$"


def g_discgraf(d, r):
    if d == "A":
        q_ = r.randint(1, 8)
        return (f"Determina $k$ para que la parábola $f(x)=x^2+kx+{q_ * q_}$ sea tangente al eje $X$ (lo toque en un solo punto).",
                f"$\\Delta=k^2-{4 * q_ * q_}=0$: $k={ro(f'\\pm {2 * q_}')}$")
    A_, B_, C_ = coefs(r, d)
    if d == "M":
        h = nz(r, -4, 4)
        A_ = nz(r, -3, 3)
        B_, C_ = -2 * A_ * h, A_ * h * h + r.choice([0, 0, 1, -1]) * r.randint(1, 5)
    D = B_ * B_ - 4 * A_ * C_
    t = "corta al eje $X$ en dos puntos" if D > 0 else ("toca al eje $X$ en un solo punto" if D == 0 else "no corta al eje $X$")
    return f"${F(A_, B_, C_)}$", f"$\\Delta={D}$: {ro(t)}."


def g_vertice(d, r):
    if d == "A":
        h, kk = nz(r, -5, 5), nz(r, -9, 9)
        a_ = nz(r, -3, 3)
        return (f"La parábola $f(x)={P(a_ * x ** 2)}+bx+c$ tiene vértice ${PTO(h, kk)}$. Calcula $b$ y $c$.",
                f"$-\\dfrac{{b}}{{{2 * a_}}}={h}$: $b={ro(-2 * a_ * h)}$; $f({h})={kk}$: $c={ro(a_ * h * h + kk)}$")
    A_, B_, C_ = coefs(r, d)
    h, kk = VERT(A_, B_, C_)
    return f"${F(A_, B_, C_)}$", f"$x_v={R(h)}$: $V={ro(PTO(h, kk))}$"


def g_eje(d, r):
    if d == "B":
        A_, B_, C_ = coefs(r, "B")
        return f"${F(A_, B_, C_)}$", f"${ro(f'x={R(Rt(-B_, 2 * A_))}')}$"
    if d == "M":
        p_, q_ = r.sample(range(-9, 10), 2)
        return (f"Una parábola corta al eje $X$ en $x={p_}$ y $x={q_}$. ¿Cuál es su eje de simetría?",
                f"${ro(f'x={R(Rt(p_ + q_, 2))}')}$ (punto medio de las raíces).")
    p_, q_ = r.sample(range(-9, 10), 2)
    v = nz(r, -9, 9)
    return (f"Para una función cuadrática se sabe que $f({p_})=f({q_})={v}$. ¿Cuál es su eje de simetría?",
            f"${ro(f'x={R(Rt(p_ + q_, 2))}')}$ (puntos con igual imagen son simétricos).")


def g_maxmin(d, r):
    if d != "A":
        A_, B_, C_ = coefs(r, d)
        h, kk = VERT(A_, B_, C_)
        t = "Mínimo" if A_ > 0 else "Máximo"
        return f"${F(A_, B_, C_)}$", f"{ro(t)} ${ro(R(kk))}$, en $x={R(h)}$."
    p_ = r.choice([20, 24, 30, 36, 40, 48, 60])
    s_ = p_ // 2
    return (f"Con ${p_}$ m de cerca se quiere encerrar un terreno rectangular. Si $x$ es el ancho, el área es $A(x)=x({s_}-x)$. ¿Cuál es el área máxima?",
            f"Vértice en $x={R(Rt(s_, 2))}$: área máxima ${ro(R(Rt(s_ * s_, 4)))}$ m$^2$.")


def g_domrec(d, r):
    if d == "A":
        a_, h, kk = nz(r, -3, 3), nz(r, -5, 5), nz(r, -9, 9)
        txt = f"f(x)={'' if a_ == 1 else ('-' if a_ == -1 else a_)}({P(x - h)})^2{'+' if kk > 0 else '-'}{abs(kk)}"
        rec = f"\\left[{kk},\\,+\\infty\\right[" if a_ > 0 else f"\\left]-\\infty,\\,{kk}\\right]"
        return f"${txt}$", f"Dom $=\\mathbb{{R}}$; Rec $={ro(rec)}$"
    A_, B_, C_ = coefs(r, d)
    return f"${F(A_, B_, C_)}$", f"Dom $=\\mathbb{{R}}$; Rec $={ro(REC(A_, B_, C_))}$"


def g_dilat(d, r):
    if d == "B":
        a_ = r.choice([2, 3, 4, 5, Rt(1, 2), Rt(1, 3), Rt(1, 4)])
        t = "más angosta" if a_ > 1 else "más ancha"
        return (f"Compara la gráfica de $f(x)={P(a_ * x ** 2)}$ con la de $y=x^2$.", f"Es {ro(t)}.")
    if d == "M":
        a_ = r.choice([-2, -3, -Rt(1, 2), -Rt(1, 3), -4])
        t = "más angosta" if abs(a_) > 1 else "más ancha"
        return (f"Describe la gráfica de $f(x)={P(a_ * x ** 2)}$ respecto de $y=x^2$.",
                f"Se refleja respecto del eje $X$ (abre hacia abajo) y es {ro(t)}.")
    vals = r.sample([Rt(1, 3), Rt(1, 2), 2, 3, -4, -Rt(3, 2), 5, -Rt(1, 4)], 3)
    noms = ["f", "g", "h"]
    orden = sorted(zip(vals, noms), key=lambda t: abs(t[0]))
    lst = ",\\ ".join(f"{n_}(x)={P(v * x ** 2)}" for v, n_ in zip(vals, noms))
    return (f"Ordena de la más ancha a la más angosta: ${lst}$.", rom(",\\ ".join(n_ for _, n_ in orden)))


def g_canon(d, r):
    if d == "A":
        a_, h, kk = nz(r, -3, 3), nz(r, -5, 5), nz(r, -9, 9)
        e = sp.expand(a_ * (x - h) ** 2 + kk)
        return (f"Escribe en la forma $f(x)=ax^2+bx+c$: $f(x)={'' if a_ == 1 else ('-' if a_ == -1 else a_)}({P(x - h)})^2{'+' if kk > 0 else '-'}{abs(kk)}$.",
                f"${ro(f'f(x)={P(e)}')}$")
    A_, B_, C_ = coefs(r, "B") if d == "B" else (nz(r, -3, 3), nz(r, -8, 8), nz(r, -9, 9))
    if d == "B":
        A_ = 1
    h, kk = VERT(A_, B_, C_)
    return f"${F(A_, B_, C_)}$", f"${ro(f'f(x)={CANON(A_, B_, C_)}')}$; vértice ${PTO(h, kk)}$"


def g_analisis(d, r):
    if d == "B":
        p_, q_ = r.sample([v for v in range(-6, 7) if v != 0], 2)
        A_, B_, C_ = 1, -(p_ + q_), p_ * q_
    elif d == "M":
        p_, q_ = r.sample([v for v in range(-6, 7) if v != 0], 2)
        a_ = r.choice([-1, 2, -2])
        A_, B_, C_ = a_, -a_ * (p_ + q_), a_ * p_ * q_
    else:
        v0 = r.choice([10, 20, 30, 40])
        h0 = r.choice([0, 5, 15, 25])
        tv = Rt(v0, 10)
        hm = h0 + v0 * tv - 5 * tv * tv
        return (f"Se lanza un objeto hacia arriba y su altura es $h(t)=-5t^2+{v0}t{'+' + str(h0) if h0 else ''}$ (metros, $t$ en segundos). ¿Cuándo alcanza la altura máxima y cuál es esa altura?",
                f"$t_v=\\dfrac{{{v0}}}{{10}}={R(tv)}$ s; altura máxima ${ro(R(hm))}$ m.")
    rs, D = raices(A_, B_, C_)
    h, kk = VERT(A_, B_, C_)
    return (f"${F(A_, B_, C_)}$",
            f"{'Abre hacia arriba' if A_ > 0 else 'Abre hacia abajo'}; corta al eje $X$ en ${PTO(rs[0], 0)}$ y ${PTO(rs[1], 0)}$; al eje $Y$ en ${PTO(0, C_)}$; vértice ${ro(PTO(h, kk))}$; eje $x={R(h)}$.")


def esp_fcuad():
    return [
        S("01", "Concavidad", "practica", "Determina la concavidad de la parábola (o el valor pedido).", g_concav, 2, 2),
        S("02", "Corte con el eje Y", "practica", "Determina el punto donde la parábola corta al eje $Y$.", g_inty, 2, 2),
        S("03", "Cortes con el eje X", "practica", "Determina los puntos donde la parábola corta al eje $X$.", g_intx, 2, 1),
        S("04", "Discriminante y gráfica", "practica", "Usa el discriminante para decidir cuántas veces la parábola corta al eje $X$.", g_discgraf, 2, 1, "Argumentar"),
        S("05", "Vértice de la parábola", "practica", "Calcula el vértice $V\\left(-\\dfrac{b}{2a},\\,f\\left(-\\dfrac{b}{2a}\\right)\\right)$ (o el valor pedido).", g_vertice, 2, 1),
        S("06", "Eje de simetría", "practica", "Determina el eje de simetría de la parábola.", g_eje, 2, 2),
        S("07", "Máximo o mínimo", "practica", "Indica si la función tiene máximo o mínimo y calcula ese valor.", g_maxmin, 2, 1),
        S("08", "Dominio y recorrido", "practica", "Determina el dominio y el recorrido de la función.", g_domrec, 2, 1),
        S("09", "Abertura de la parábola", "representacion", "Compara la abertura de las parábolas.", g_dilat, 1, 1),
        S("10", "Forma canónica", "representacion", "Cambia la forma de escribir la función.", g_canon, 2, 1),
        S("11", "Análisis completo", "practica", "Analiza la función: concavidad, cortes con los ejes, vértice y eje de simetría.", g_analisis, 1, 1),
    ]


# ============================================================================ FUNCIÓN INVERSA
def afin(r, d):
    if d == "B":
        return nz(r, 2, 6), nz(r, -9, 9)
    if d == "M":
        return nz(r, -7, 7, (0, 1)), nz(r, -9, 9)
    return Rt(nz(r, -5, 5), r.choice([2, 3, 4])), Rt(nz(r, -7, 7), r.choice([1, 2]))


def g_maquina(d, r):
    m, n = nz(r, 2, 6), nz(r, -9, 9)
    op = f"multiplica por ${m}$ y luego {'suma' if n > 0 else 'resta'} ${abs(n)}$"
    if d == "B":
        v = nz(r, -6, 9)
        return f"Una máquina {op}. ¿Qué sale si entra ${v}$?", rom(m * v + n)
    if d == "M":
        v = nz(r, -6, 9)
        return f"Una máquina {op}. Si salió ${m * v + n}$, ¿qué número entró?", rom(v)
    return (f"Una máquina {op}. Describe la máquina inversa y escribe su regla.",
            f"{'Resta' if n > 0 else 'Suma'} ${abs(n)}$ y luego divide por ${m}$: ${ro(f'f^{{-1}}(x)=\\dfrac{{{P(x - n)}}}{{{m}}}')}$")


def g_tabla_inv(d, r):
    m, n = afin(r, "B" if d == "B" else "M")
    xs = sorted(r.sample(range(-4, 6), 4))
    ys = [m * v + n for v in xs]
    if d == "B":
        ps = ",".join(f"({a_},{b_})" for a_, b_ in zip(xs, ys))
        inv = ",".join(f"({b_},{a_})" for a_, b_ in zip(xs, ys))
        return f"$f$ contiene los pares ${ps}$. Escribe los pares de $f^{{-1}}$.", rom(inv)
    if d == "M":
        return (f"Para $f(x)={P(m * x + n)}$, completa la tabla de $f^{{-1}}$ para $x={',\\ '.join(map(str, ys))}$.",
                rom(",\\ ".join(f"f^{{-1}}({b_})={a_}" for a_, b_ in zip(xs, ys))))
    v = r.sample(range(1, 9), 3)
    ps = [(v[0], v[2]), (v[1], v[2]), (v[2], v[0])]
    return (f"$f=\\{{{','.join(f'({a_},{b_})' for a_, b_ in ps)}\\}}$. ¿Es la relación inversa una función? Justifica.",
            ro("No") + f": en la inversa, ${v[2]}$ se relaciona con ${v[0]}$ y con ${v[1]}$ ($f$ no es inyectiva).")


def g_graf_inv(d, r):
    if d == "B":
        p_, q_ = r.sample([v for v in range(-9, 10) if v != 0], 2)
        return f"El punto ${pt(p_, q_)}$ pertenece a la gráfica de $f$. ¿Qué punto pertenece a la gráfica de $f^{{-1}}$?", rom(pt(q_, p_))
    m, n = afin(r, "M")
    if d == "M":
        return (f"La recta $f(x)={P(m * x + n)}$ corta al eje $Y$ en ${pt(0, n)}$. ¿Dónde corta la gráfica de $f^{{-1}}$ al eje $X$?", rom(pt(n, 0)))
    if m == 1:
        return None
    xp = Rt(n, 1 - m)
    return (f"¿En qué punto se cortan las gráficas de $f(x)={P(m * x + n)}$ y de su inversa?",
            f"Sobre la recta $y=x$: ${P(m * x + n)}=x$, punto ${ro(pt(xp, xp))}$")


def inv_txt(m, n, nom="f"):
    mi, ni = 1 / Rt(m), -Rt(n) / Rt(m)
    return f"{nom}^{{-1}}(x)={P(mi * x + ni)}"


def g_inv_lin(d, r):
    m, n = afin(r, d)
    if d == "B" and r.random() < 0.4:
        m = 1
    nom = r.choice(["f", "g", "h"])
    return f"${nom}(x)={P(m * x + n)}$", rom(inv_txt(m, n, nom))


def g_compr(d, r):
    m, n = nz(r, 2, 6), nz(r, -9, 9)
    f = f"f(x)={P(m * x + n)}"
    if d == "B":
        return (f"Comprueba que $g(x)=\\dfrac{{{P(x - n)}}}{{{m}}}$ es la inversa de ${f}$ calculando $f(g(x))$.",
                f"$f(g(x))={m}\\cdot\\dfrac{{{P(x - n)}}}{{{m}}}{'+' if n > 0 else '-'}{abs(n)}={ro('x')}$: {ro('sí es la inversa')}.")
    if d == "M":
        return (f"¿Es $g(x)=\\dfrac{{{P(x + n)}}}{{{m}}}$ la inversa de ${f}$? Justifica calculando $f(g(x))$.",
                f"$f(g(x))={ro(P(x + 2 * n))}\\neq x$: {ro('no es la inversa')}.")
    c_ = nz(r, -9, 9)
    return (f"Determina $a$ para que $g(x)=\\dfrac{{{P(x - c_)}}}{{{m}}}$ sea la inversa de $f(x)={m}x+a$.",
            f"$f(g(x))={P(x - c_)}+a=x$: $a={ro(c_)}$")


def g_inv_cuad(d, r):
    if d == "B":
        a_ = r.choice([1, 2, 3, 4])
        if a_ == 1:
            return "$f(x)=x^2$, con $x\\ge0$", rom("f^{-1}(x)=\\sqrt{x},\\ x\\ge0")
        return f"$f(x)={a_}x^2$, con $x\\ge0$", rom(f"f^{{-1}}(x)=\\sqrt{{\\dfrac{{x}}{{{a_}}}}},\\ x\\ge0")
    if d == "M":
        kk = nz(r, -9, 9)
        return (f"$f(x)={P(x ** 2 + kk)}$, con $x\\ge0$",
                rom(f"f^{{-1}}(x)=\\sqrt{{{P(x - kk)}}},\\ x\\ge{kk}"))
    h, kk = nz(r, -6, 6), nz(r, -9, 9)
    return (f"$f(x)=({P(x - h)})^2{'+' if kk > 0 else '-'}{abs(kk)}$, con $x\\ge{h}$",
            rom(f"f^{{-1}}(x)={'' if h == 0 else str(h) + '+'}\\sqrt{{{P(x - kk)}}},\\ x\\ge{kk}"))


def g_inv_prob(d, r):
    if d == "B":
        c_ = r.choice([-10, 0, 15, 20, 25, 30, 35, 40, 100])
        f_ = Rt(9, 5) * c_ + 32
        return (f"La función $F(C)=\\dfrac{{9}}{{5}}C+32$ convierte grados Celsius en Fahrenheit. Escribe la función inversa y úsala para convertir ${R(f_)}$ °F a Celsius.",
                f"$C(F)=\\dfrac{{5}}{{9}}(F-32)$; ${R(f_)}$ °F $={ro(c_)}$ °C.")
    if d == "M":
        fijo, km = r.choice([(500, 800), (400, 750), (650, 900)])
        kms = r.randint(3, 20)
        tot = fijo + km * kms
        return (f"Un taxi cobra $C(x)={num(km)}x+{fijo}$ pesos por $x$ km. Escribe $C^{{-1}}$ e interprétala para un cobro de ${PES(tot)}$.",
                f"$C^{{-1}}(y)=\\dfrac{{y-{fijo}}}{{{num(km)}}}$: un cobro de ${PES(tot)}$ corresponde a $\\ro{{{kms}}}$ km.")
    tasa = r.choice([850, 900, 950, 920])
    com = r.choice([1000, 1500, 2000])
    usd = r.randint(20, 300)
    tot = tasa * usd + com
    return (f"Una casa de cambio entrega $x$ dólares por $P(x)={tasa}x+{num(com)}$ pesos (incluye comisión). Escribe $P^{{-1}}$ y calcula cuántos dólares se obtienen con ${PES(tot)}$.",
            f"$P^{{-1}}(y)=\\dfrac{{y-{num(com)}}}{{{tasa}}}$: $\\ro{{{usd}}}$ dólares.")


def g_img_inv(d, r):
    if d == "B":
        m, n = afin(r, "B")
        v = nz(r, -6, 6)
        return f"Si $f(x)={P(m * x + n)}$, calcula $f({v})$ y $f^{{-1}}({m * v + n})$.", f"$f({v})={ro(m * v + n)}$; $f^{{-1}}({m * v + n})={ro(v)}$"
    if d == "M":
        m, n = afin(r, "A")
        y0 = nz(r, -9, 9)
        return f"Si $f(x)={P(m * x + n)}$, calcula $f^{{-1}}({y0})$.", f"$f^{{-1}}({y0})={ro(R((y0 - n) / m))}$"
    h, kk = nz(r, -4, 4), nz(r, -9, 9)
    q_ = r.randint(1, 6)
    return (f"$f(x)=({P(x - h)})^2{'+' if kk > 0 else '-'}{abs(kk)}$ con $x\\ge{h}$. Calcula la preimagen de ${kk + q_ * q_}$.",
            f"$({P(x - h)})^2={q_ * q_}$, ${P(x - h)}={q_}$: $x={ro(h + q_)}$ (la otra no está en el dominio).")


def esp_inv():
    return [
        S("01", "Máquinas y su inversa", "practica", "Responde usando la máquina y su inversa.", g_maquina, 1, 1),
        S("02", "Pares y tablas de la inversa", "representacion", "Responde usando que $f^{-1}$ intercambia los pares $(x,y)$ de $f$.", g_tabla_inv, 1, 1),
        S("03", "Gráfica de la inversa", "representacion", "Usa que la gráfica de $f^{-1}$ es la reflexión de la de $f$ respecto de $y=x$.", g_graf_inv, 1, 1),
        S("04", "Inversa de funciones afines", "practica", "Determina la función inversa: escribe $y=f(x)$, despeja $x$ e intercambia las variables.", g_inv_lin, 2, 2),
        S("05", "Comprueba la inversa", "practica", "Usa que $g$ es la inversa de $f$ si $f(g(x))=x$.", g_compr, 1, 1, "Argumentar"),
        S("06", "Inversa de funciones cuadráticas restringidas", "practica", "Determina la función inversa e indica su dominio.", g_inv_cuad, 1, 1),
        S("07", "Problemas con la función inversa", "problema_rutinario", "Escribe la función inversa y úsala para responder.", g_inv_prob, 1, 1, "Modelar"),
        S("08", "Imágenes y preimágenes con la inversa", "practica", "Calcula lo pedido.", g_img_inv, 1, 1),
    ]


# ============================================================================ CAMBIO PORCENTUAL CONSTANTE
def pct(v):
    return DEC(v, 2) + "\\%"


def fac(p_, sube):
    return 1 + p_ / 100 if sube else 1 - p_ / 100


def g_factor(d, r):
    p_ = r.choice([2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 25, 30, 40, 2.5, 1.5, 7.5])
    if d == "B":
        return f"Escribe el factor de cambio de un aumento del ${pct(p_)}$.", rom(DEC(fac(p_, True), 4))
    if d == "M":
        return f"Escribe el factor de cambio de una disminución del ${pct(p_)}$.", rom(DEC(fac(p_, False), 4))
    f_ = r.choice([1.07, 0.85, 1.125, 0.92, 1.3, 0.6, 1.015, 0.975])
    t = "aumento" if f_ > 1 else "disminución"
    return f"¿Qué cambio porcentual corresponde al factor ${DEC(f_, 4)}$?", f"{ro(t.capitalize())} del ${ro(pct(abs(f_ - 1) * 100))}$."


def g_repetido(d, r):
    c_ = r.choice([1000, 2000, 5000, 8000, 10000, 20000, 50000])
    p_ = r.choice([5, 10, 20, 25]) if d == "B" else r.choice([3, 4, 6, 8, 12, 15])
    n = r.randint(2, 3) if d == "B" else r.randint(3, 6)
    if d == "A":
        p1, p2 = r.choice([10, 20, 25, 30]), r.choice([10, 20, 25, 30])
        f_ = fac(p1, True) * fac(p2, False)
        t = "aumento" if f_ > 1 else "disminución"
        return (f"Un precio sube un ${p1}\\%$ y luego baja un ${p2}\\%$. ¿Qué cambio porcentual único equivale a los dos?",
                f"${DEC(fac(p1, True), 2)}\\cdot{DEC(fac(p2, False), 2)}={DEC(f_, 4)}$: {ro(t)} del ${ro(pct(abs(f_ - 1) * 100))}$." if abs(f_ - 1) > 1e-9 else
                f"${DEC(fac(p1, True), 2)}\\cdot{DEC(fac(p2, False), 2)}=1$: {ro('ningún cambio')}.")
    sube = r.random() < 0.5
    v = c_ * fac(p_, sube) ** n
    return (f"Una cantidad de ${num(c_)}$ {'aumenta' if sube else 'disminuye'} un ${p_}\\%$ cada año. ¿Cuánto vale al cabo de ${n}$ años?",
            f"${num(c_)}\\cdot{DEC(fac(p_, sube), 2)}^{{{n}}}{'=' if abs(v - round(v, 2)) < 1e-9 else '\\approx'}{ro(DEC(v, 2))}$")


def g_recursiva(d, r):
    a0 = r.choice([100, 200, 400, 500, 800, 1000])
    p_ = r.choice([5, 10, 20, 25, 50])
    sube = r.random() < 0.6
    f_ = fac(p_, sube)
    if d == "B":
        return (f"La sucesión cumple $a_0={a0}$ y $a_{{n+1}}={DEC(f_, 2)}\\cdot a_n$. Calcula $a_1$ y $a_2$.",
                f"$a_1={ro(DEC(a0 * f_))}$, $a_2={ro(DEC(a0 * f_ * f_))}$")
    if d == "M":
        return (f"Una cantidad parte en ${a0}$ y {'aumenta' if sube else 'disminuye'} un ${p_}\\%$ por período. Escribe la forma recursiva y la forma explícita.",
                f"${ro(f'a_{{n+1}}={DEC(f_, 2)}\\cdot a_n')}$, $a_0={a0}$; ${ro(f'a_n={a0}\\cdot{DEC(f_, 2)}^n')}$")
    vals = [a0 * f_ ** i for i in range(4)]
    return (f"Los primeros términos de una sucesión son ${',\\ '.join(DEC(v, 4) for v in vals)}$. ¿Qué cambio porcentual constante tiene? Escribe su forma recursiva.",
            f"Factor ${DEC(f_, 2)}$: {ro(('aumento' if sube else 'disminución') + ' del ' + '$' + str(p_) + '\\%$')}; $a_{{n+1}}={DEC(f_, 2)}\\cdot a_n$.")


def g_interes(d, r):
    c_ = r.choice([100000, 200000, 500000, 1000000])
    i_ = r.choice([2, 3, 4, 5, 6])
    n = r.randint(2, 3) if d == "B" else r.randint(4, 8)
    m = c_ * (1 + i_ / 100) ** n
    if d != "A":
        return (f"Se depositan ${PES(c_)}$ al ${i_}\\%$ de interés compuesto anual. ¿Cuánto hay al cabo de ${n}$ años?",
                f"${num(c_)}\\cdot{DEC(1 + i_ / 100, 2)}^{{{n}}}\\approx{ro(PES(m))}$")
    simple = c_ * (1 + i_ * n / 100)
    return (f"Se depositan ${PES(c_)}$ por ${n}$ años al ${i_}\\%$ anual. Compara el monto final con interés simple y con interés compuesto.",
            f"Simple: ${PES(simple)}$; compuesto: ${PES(m)}$ (aprox.). El compuesto da ${ro(PES(m - simple))}$ más.")


def g_crec(d, r):
    A0 = r.choice([50, 100, 200, 300, 500, 1000])
    b_ = r.choice([1.02, 1.05, 1.1, 1.25, 0.9, 0.8, 0.95, 0.75, 1.5, 0.5])
    t = "crecimiento" if b_ > 1 else "decrecimiento"
    if d == "B":
        return f"$f(t)={A0}\\cdot{DEC(b_, 2)}^t$. ¿Es un modelo de crecimiento o de decrecimiento?", f"{ro(t.capitalize())} (base ${DEC(b_, 2)}$ {'mayor' if b_ > 1 else 'menor'} que $1$)."
    if d == "M":
        return (f"$f(t)={A0}\\cdot{DEC(b_, 2)}^t$. ¿Qué cambio porcentual tiene por período y cuál es el valor inicial?",
                f"{ro(('Aumento' if b_ > 1 else 'Disminución') + ' del ' + '$' + pct(abs(b_ - 1) * 100) + '$')}; valor inicial ${ro(A0)}$.")
    n = r.randint(2, 5)
    return (f"$f(t)={A0}\\cdot{DEC(b_, 2)}^t$. Calcula $f({n})$ y el cambio porcentual total en esos ${n}$ períodos.",
            f"$f({n})\\approx{ro(DEC(A0 * b_ ** n, 2))}$; cambio total $\\approx{ro(pct(round((b_ ** n - 1) * 100, 2)))}$.")


def g_prob_exp(d, r):
    if d == "B":
        p0 = r.choice([1000, 2000, 5000])
        n = r.randint(2, 3)
        return (f"Una colonia de ${num(p0)}$ bacterias se duplica cada hora. ¿Cuántas hay después de ${n}$ horas?",
                f"${num(p0)}\\cdot2^{{{n}}}={ro(num(p0 * 2 ** n))}$ bacterias.")
    if d == "M":
        v0 = r.choice([8000000, 10000000, 12000000, 15000000])
        p_ = r.choice([10, 12, 15, 20])
        n = r.randint(2, 5)
        v = v0 * (1 - p_ / 100) ** n
        if r.random() < 0.5:
            m0 = r.choice([200, 400, 500, 800])
            return (f"Un medicamento se elimina del cuerpo a razón de un ${p_ + 10}\\%$ por hora. Si se ingieren ${m0}$ mg, ¿cuántos mg quedan después de ${n}$ horas?",
                    f"${m0}\\cdot{DEC(1 - (p_ + 10) / 100, 2)}^{{{n}}}\\approx{ro(DEC(m0 * (1 - (p_ + 10) / 100) ** n, 2))}$ mg")
        return (f"Un auto de ${PES(v0)}$ pierde un ${p_}\\%$ de su valor cada año. ¿Cuánto vale después de ${n}$ años?",
                f"${num(v0)}\\cdot{DEC(1 - p_ / 100, 2)}^{{{n}}}\\approx{ro(PES(v))}$")
    p0 = r.choice([10000, 20000, 50000])
    p_ = r.choice([5, 8, 10, 12, 15])
    n = 0
    while (1 + p_ / 100) ** n < 2:
        n += 1
    return (f"Una ciudad de ${num(p0)}$ habitantes crece un ${p_}\\%$ anual. ¿Después de cuántos años completos supera por primera vez el doble de su población?",
            f"${DEC(1 + p_ / 100, 2)}^{{{n - 1}}}\\approx{DEC((1 + p_ / 100) ** (n - 1), 3)}<2$ y ${DEC(1 + p_ / 100, 2)}^{{{n}}}\\approx{DEC((1 + p_ / 100) ** n, 3)}>2$: $\\ro{{{n}}}$ años.")


def esp_exp():
    return [
        S("01", "Factor de cambio", "practica", "Relaciona el cambio porcentual con su factor de cambio.", g_factor, 2, 2),
        S("02", "Cambio porcentual repetido", "practica", "Calcula multiplicando por el factor de cambio tantas veces como períodos haya.", g_repetido, 1, 1),
        S("03", "Forma recursiva y explícita", "representacion", "Trabaja con la forma recursiva $a_{n+1}=b\\cdot a_n$ y la explícita $a_n=a_0\\cdot b^n$.", g_recursiva, 1, 1),
        S("04", "Interés compuesto", "practica", "Usa $C_n=C_0(1+i)^n$ y redondea al peso.", g_interes, 1, 1),
        S("05", "Crecimiento y decrecimiento", "practica", "Analiza el modelo $f(t)=A\\cdot b^t$.", g_crec, 1, 1),
        S("06", "Problemas de cambio porcentual", "problema_rutinario", "Resuelve el problema usando el cambio porcentual constante.", g_prob_exp, 1, 1, "Modelar"),
    ]


SPECS = {"2M-ALG-ECUAD": esp_ecuad, "2M-ALG-FCUAD": esp_fcuad, "2M-ALG-INV": esp_inv, "2M-ALG-EXP": esp_exp}
