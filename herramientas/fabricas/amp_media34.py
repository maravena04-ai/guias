"""amp_media34.py · Generadores de la ampliación de Álgebra para 3° y 4° medio."""
import math

import sympy as sp

from algebra_ampliacion import S
from amp_util import num, P, R, X, SYM, ro, rom, nz, DEC, PES, J, pt

x = X
Rt = sp.Rational
BASES = [2, 3, 4, 5, 10]


def POTS(b):
    """Exponentes razonables para potencias de b."""
    return {2: range(-4, 8), 3: range(-3, 6), 4: range(-3, 5), 5: range(-3, 5), 10: range(-4, 7)}[b]


def lg(b, arg):
    return f"\\log_{{{b}}}{arg}" if b != 10 else f"\\log {arg}"


def arg_pot(b, n):
    """b^n como número (entero o fracción)."""
    return R(Rt(b) ** n)


def sh(v, var="x"):
    """x - v con signo correcto."""
    return P(SYM[var] - v)


def kk_txt(kk):
    return "" if kk == 0 else (f"+{kk}" if kk > 0 else f"{kk}")


# ============================================================================ 3° FUNCIÓN EXPONENCIAL
def g_exp_eval(d, r):
    if d == "B":
        b_ = r.choice([2, 3, 4, 5])
        n = r.randint(-2, 4)
        return f"Si $f(x)={b_}^x$, calcula $f({n})$.", f"$f({n})={b_}^{{{n}}}={ro(R(Rt(b_) ** n))}$"
    if d == "M":
        b_ = r.choice([Rt(1, 2), Rt(1, 3), Rt(2, 3), Rt(3, 2)])
        n = r.choice([-3, -2, -1, 2, 3])
        bt = f"\\left({R(b_)}\\right)"
        return f"Si $f(x)={bt}^x$, calcula $f({n})$.", f"$f({n})={ro(R(b_ ** n))}$"
    b_ = r.choice([2, 3, 4, 5, 6, 7])
    n = r.choice([2, 3])
    a_ = r.choice([1, 2, 3, 5])
    return (f"La función $f(x)={'' if a_ == 1 else str(a_) + '\\cdot '}b^x$ (con $b>0$) cumple $f({n})={a_ * b_ ** n}$. Calcula $b$ y $f(1)$.",
            f"$b^{n}={b_ ** n}$: $b={ro(b_)}$; $f(1)={ro(a_ * b_)}$")


def g_exp_graf(d, r):
    if d == "B":
        b_ = Rt(r.choice([2, 3, 5, Rt(1, 2), Rt(1, 3), Rt(3, 4), Rt(5, 2), Rt(2, 5)]))
        bt = R(b_) if b_.q == 1 else f"\\left({R(b_)}\\right)"
        t = "creciente" if b_ > 1 else "decreciente"
        return f"$f(x)={bt}^x$. ¿Es creciente o decreciente? Justifica.", f"{ro(t.capitalize())}: la base es {'mayor' if b_ > 1 else 'menor'} que $1$."
    b_ = r.choice([2, 3, 4, 5])
    kk = nz(r, -9, 9)
    if d == "M":
        return (f"Determina la asíntota horizontal y el recorrido de $f(x)={b_}^x{kk_txt(kk)}$.",
                f"Asíntota ${ro(f'y={kk}')}$; recorrido ${ro(f'\\left]{kk},\\,+\\infty\\right[')}$")
    a_ = nz(r, -4, -1)
    return (f"Determina la asíntota horizontal, el recorrido y la monotonía de $f(x)={a_}\\cdot{b_}^x{kk_txt(kk)}$.",
            f"Asíntota $y={kk}$; recorrido ${ro(f'\\left]-\\infty,\\,{kk}\\right[')}$; {ro('decreciente')} (el factor negativo invierte).")


def g_exp_transf(d, r):
    b_ = r.choice([2, 3, 4, 5])
    h, kk = nz(r, -5, 5), nz(r, -8, 8)
    a_ = r.choice([1, 2, 3, -1, -2])
    if d == "B":
        return (f"En $f(x)={'' if a_ == 1 else ('-' if a_ == -1 else str(a_) + '\\cdot ')}{b_}^{{{sh(h)}}}{kk_txt(kk)}$, identifica $A$, $b$, $h$ y $k$ de $f(x)=A\\cdot b^{{x-h}}+k$.",
                f"$A={ro(a_)}$, $b={ro(b_)}$, $h={ro(h)}$, $k={ro(kk)}$")
    if d == "M":
        return (f"Describe las traslaciones que llevan $y={b_}^x$ a $f(x)={b_}^{{{sh(h)}}}{kk_txt(kk)}$.",
                f"{ro(f'${abs(h)}$ unidades a la ' + ('derecha' if h > 0 else 'izquierda'))} y {ro(f'${abs(kk)}$ unidades hacia ' + ('arriba' if kk > 0 else 'abajo'))}.")
    y0 = a_ * Rt(b_) ** (-h) + kk
    rec = f"\\left]{kk},\\,+\\infty\\right[" if a_ > 0 else f"\\left]-\\infty,\\,{kk}\\right["
    return (f"$f(x)={'' if a_ == 1 else ('-' if a_ == -1 else str(a_) + '\\cdot ')}{b_}^{{{sh(h)}}}{kk_txt(kk)}$. Determina asíntota, recorrido e intersección con el eje $y$.",
            f"Asíntota ${ro(f'y={kk}')}$; recorrido ${ro(rec)}$; corta al eje $y$ en ${ro(pt(0, y0))}$")


def g_exp_ec(d, r):
    if d == "B":
        b_ = r.choice([2, 3, 5, 10])
        n = r.randint(2, 6) if b_ != 10 else r.randint(2, 5)
        return f"${b_}^x={num(b_ ** n)}$", f"$x={ro(n)}$"
    if d == "M":
        b_ = r.choice([2, 3])
        p_, q_ = r.randint(1, 3), r.randint(1, 3)
        c_ = nz(r, -3, 3)
        n = r.randint(1, 4)
        # (b^p)^(x+c) = (b^q)^n
        x0 = Rt(q_ * n - p_ * c_, p_)
        return f"${b_ ** p_}^{{{P(x + c_)}}}={b_ ** q_}^{{{n}}}$", f"${b_}^{{{P(p_ * (x + c_))}}}={b_}^{{{q_ * n}}}$: $x={ro(R(x0))}$"
    t = r.choice([0, 1])
    if t == 0:
        b_ = r.choice([2, 3])
        p_, q_ = r.sample([1, 2, 3], 2)
        c_ = nz(r, -3, 3)
        # (b^p)^x = (b^q)^(x+c)  -> p x = q (x + c)
        x0 = Rt(q_ * c_, p_ - q_)
        return f"${b_ ** p_}^{{x}}={b_ ** q_}^{{{P(x + c_)}}}$", f"${P(p_ * x)}={q_}({P(x + c_)})$: $x={ro(R(x0))}$"
    b_ = r.choice([2, 3])
    m1, m2 = r.sample(range(0, 4), 2)
    s_, p_ = b_ ** m1 + b_ ** m2, b_ ** (m1 + m2)
    return (f"${b_}^{{2x}}-{s_}\\cdot{b_}^x+{p_}=0$",
            f"Con $u={b_}^x$: $u^2-{s_}u+{p_}=0$, $u={b_ ** m1}$ o $u={b_ ** m2}$: $x={ro(min(m1, m2))}$ o $x={ro(max(m1, m2))}$")


def g_exp_modelo(d, r):
    A0 = r.choice([2, 3, 4, 5, 10, 20, 50, 100])
    b_ = Rt(r.choice([2, 3, 4, 5, Rt(1, 2), Rt(1, 3)]))

    def f(t):
        return A0 * b_ ** t
    bt = R(b_) if b_.q == 1 else f"\\left({R(b_)}\\right)"
    if d == "B":
        return (f"Determina $f(x)=A\\cdot b^x$ si $f(0)={A0}$ y $f(1)={R(f(1))}$.", f"${ro(f'f(x)={A0}\\cdot{bt}^x')}$")
    if d == "M":
        t1 = r.randint(1, 2)
        return (f"Determina $f(x)=A\\cdot b^x$ si $f({t1})={R(f(t1))}$ y $f({t1 + 1})={R(f(t1 + 1))}$.",
                f"$b=\\dfrac{{f({t1 + 1})}}{{f({t1})}}={R(b_)}$, $A={A0}$: ${ro(f'f(x)={A0}\\cdot{bt}^x')}$")
    if b_ < 1:
        return None
    return (f"Determina $f(x)=A\\cdot b^x$ (con $b>0$) si $f(1)={R(f(1))}$ y $f(3)={R(f(3))}$.",
            f"$b^2=\\dfrac{{f(3)}}{{f(1)}}={R(b_ ** 2)}$, $b={R(b_)}$, $A={A0}$: ${ro(f'f(x)={A0}\\cdot{bt}^x')}$")


def g_exp_pct(d, r):
    A0 = r.choice([500, 1000, 2000, 5000, 12000])
    p_ = r.choice([3, 4, 5, 6, 8, 10, 12, 15, 20])
    sube = r.random() < 0.5
    bb = 1 + p_ / 100 if sube else 1 - p_ / 100
    if d == "B":
        return (f"Una cantidad inicial de ${num(A0)}$ {'crece' if sube else 'decrece'} un ${p_}\\%$ por año. Escribe el modelo $f(t)$.",
                f"${ro(f'f(t)={num(A0)}\\cdot{DEC(bb, 2)}^t')}$")
    if d == "M":
        t = r.randint(3, 8)
        return (f"Una cantidad inicial de ${num(A0)}$ {'crece' if sube else 'decrece'} un ${p_}\\%$ por año. ¿Cuánto vale después de ${t}$ años?",
                f"${num(A0)}\\cdot{DEC(bb, 2)}^{{{t}}}\\approx{ro(DEC(A0 * bb ** t, 2))}$")
    t = r.randint(2, 4)
    return (f"El modelo $f(t)={num(A0)}\\cdot{DEC(bb, 2)}^t$ describe una cantidad. ¿Qué porcentaje cambia por año y qué porcentaje total cambia en ${t}$ años?",
            f"{ro(('Aumenta' if sube else 'Disminuye') + ' un $' + str(p_) + '\\%$')} por año; en ${t}$ años, ${DEC(bb, 2)}^{{{t}}}\\approx{DEC(bb ** t, 4)}$: {ro(('aumento' if sube else 'disminución') + ' de $' + DEC(abs(bb ** t - 1) * 100, 2) + '\\%$')}.")


def g_exp_vida(d, r):
    if d == "B":
        m0 = r.choice([80, 160, 200, 320, 400, 640])
        T = r.choice([2, 3, 5, 8, 10])
        n = r.randint(2, 4)
        return (f"Una sustancia radiactiva tiene una vida media de ${T}$ años. Si hay ${m0}$ g, ¿cuántos gramos quedan después de ${T * n}$ años?",
                f"${n}$ vidas medias: ${m0}\\cdot\\left(\\dfrac{{1}}{{2}}\\right)^{{{n}}}={ro(R(Rt(m0, 2 ** n)))}$ g")
    if d == "M":
        N0 = r.choice([100, 300, 500, 1000])
        T = r.choice([2, 3, 4, 6])
        t = T * r.randint(2, 5)
        return (f"Una población de ${num(N0)}$ bacterias se duplica cada ${T}$ horas: $N(t)={num(N0)}\\cdot2^{{t/{T}}}$. ¿Cuántas hay a las ${t}$ horas?",
                f"$N({t})={num(N0)}\\cdot2^{{{t // T}}}={ro(num(N0 * 2 ** (t // T)))}$")
    C0 = r.choice([1000, 5000, 10000])
    rr = r.choice([0.02, 0.03, 0.04, 0.05, 0.06])
    t = r.choice([5, 10, 15, 20])
    v = C0 * math.exp(rr * t)
    return (f"Con crecimiento continuo, $C(t)={num(C0)}\\cdot e^{{{DEC(rr, 2)}t}}$. Calcula $C({t})$ (usa $e\\approx2{{,}}718$ o la calculadora).",
            f"$C({t})={num(C0)}\\cdot e^{{{DEC(rr * t, 2)}}}\\approx{ro(DEC(v, 2))}$")


def esp_fexp():
    return [
        S("01", "Evalúa la función exponencial", "practica", "Calcula lo pedido.", g_exp_eval, 2, 2),
        S("02", "Monotonía, asíntota y recorrido", "practica", "Responde a partir de la expresión de la función.", g_exp_graf, 1, 1),
        S("03", "Parámetros y transformaciones", "practica", "Usa la forma $f(x)=A\\cdot b^{x-h}+k$.", g_exp_transf, 1, 1),
        S("04", "Ecuaciones exponenciales", "practica", "Resuelve igualando las bases (o con un cambio de variable).", g_exp_ec, 2, 1),
        S("05", "Reconstruye el modelo", "practica", "Determina $A$ y $b$ del modelo $f(x)=A\\cdot b^x$.", g_exp_modelo, 1, 1),
        S("06", "Crecimiento y decrecimiento porcentual", "problema_rutinario", "Modela con $f(t)=A(1\\pm r)^t$ y responde.", g_exp_pct, 1, 1, "Modelar"),
        S("07", "Vida media, duplicación y base $e$", "problema_rutinario", "Modela la situación y responde.", g_exp_vida, 1, 1, "Modelar"),
    ]


# ============================================================================ 3° FUNCIÓN LOGARÍTMICA
def g_log_conc(d, r):
    if d == "B":
        b_ = r.choice(BASES)
        n = r.randint(0, 5) if b_ != 10 else r.randint(0, 6)
        return f"${lg(b_, num(b_ ** n))}$", f"${b_}^{{{n}}}={num(b_ ** n)}$: ${ro(n)}$"
    if d == "M":
        t = r.choice([0, 1])
        b_ = r.choice([2, 3, 4, 5, 9, 10])
        if t == 0:
            n = r.randint(1, 4)
            return f"${lg(b_, f'\\dfrac{{1}}{{{num(b_ ** n)}}}')}$", f"${ro(-n)}$"
        q_ = r.choice([2, 3])
        base = b_ ** q_
        return f"${lg(base, b_)}$", f"${base}^{{1/{q_}}}={b_}$: ${ro(R(Rt(1, q_)))}$"
    c_ = r.randint(3, 9)
    h = r.randint(0, 3)
    return (f"¿Para qué valores de $x$ está definido $\\log_{{x{'-' + str(h) if h else ''}}}({c_}-x)$?",
            f"Base: $x-{h}>0$ y $x-{h}\\neq1$; argumento: $x<{c_}$: ${ro(f'{h}<x<{c_}')}$ con ${ro(f'x\\neq{h + 1}')}$" if h else
            f"Base: $x>0$ y $x\\neq1$; argumento: $x<{c_}$: ${ro(f'0<x<{c_}')}$ con ${ro('x\\neq1')}$")


def g_log_basica(d, r):
    b_ = r.choice([2, 3, 5])
    if d == "B":
        ns = sorted(r.sample(list(range(-2, 4)), 3))
        xs = [arg_pot(b_, n) for n in ns]
        return (f"Si $f(x)=\\log_{{{b_}}}x$, calcula $f$ en $x={',\\ '.join(xs)}$.", rom(",\\ ".join(str(n) for n in ns)))
    if d == "M":
        bb = r.choice([b_, Rt(1, b_)])
        bt = str(bb) if bb > 1 else f"{{\\frac{{1}}{{{b_}}}}}"
        return (f"Indica dominio, recorrido y monotonía de $f(x)=\\log_{bt}x$.",
                f"Dominio $]0,+\\infty[$; recorrido $\\mathbb{{R}}$; {ro('creciente' if bb > 1 else 'decreciente')}.")
    n = r.randint(1, 4)
    rel = r.choice([">", "<"])
    if rel == ">":
        return f"¿Para qué valores de $x$ se cumple $\\log_{{{b_}}}x>{n}$?", f"${ro(f'x>{b_ ** n}')}$ (la función es creciente)."
    return f"¿Para qué valores de $x$ se cumple $\\log_{{{b_}}}x<{n}$?", f"${ro(f'0<x<{b_ ** n}')}$ (el dominio exige $x>0$)."


def g_log_prop(d, r):
    b_ = r.choice([2, 3, 5, 6, 10])
    if d == "B":
        m1, m2 = r.randint(0, 3), r.randint(1, 3)
        op = r.choice(["+", "-"])
        A_, B_ = b_ ** (m1 + m2), b_ ** m2
        if op == "+":
            return f"${lg(b_, num(b_ ** m1))}+{lg(b_, num(B_))}$", f"${lg(b_, num(b_ ** (m1 + m2)))}={ro(m1 + m2)}$"
        return f"${lg(b_, num(A_))}-{lg(b_, num(B_))}$", f"${lg(b_, num(b_ ** m1))}={ro(m1)}$"
    if d == "M":
        n = r.randint(1, 3) if b_ != 10 else r.randint(1, 4)
        tot = b_ ** n
        ds = [v for v in range(2, tot) if tot % v == 0 and v * v != tot]
        if not ds:
            return None
        u = r.choice(ds)
        return f"${lg(b_, u)}+{lg(b_, tot // u)}$", f"${lg(b_, num(tot))}={ro(n)}$"
    t = r.choice([0, 1])
    p_, q_ = r.randint(2, 4), r.randint(2, 3)
    if t == 0:
        return (f"Desarrolla $\\log\\left(\\dfrac{{x^{p_}y}}{{z^{q_}}}\\right)$.", f"${ro(f'{p_}\\log x+\\log y-{q_}\\log z')}$")
    return (f"Escribe como un solo logaritmo: ${p_}\\log a-\\log b+{q_}\\log c$.", f"${ro(f'\\log\\left(\\dfrac{{a^{p_}c^{q_}}}{{b}}\\right)')}$")


def g_log_base(d, r):
    if d == "B":
        c_ = r.choice([2, 3])
        p_, q_ = r.sample(range(1, 6), 2)
        return (f"${lg(c_ ** p_, c_ ** q_)}$", f"$\\dfrac{{\\log_{{{c_}}}{c_ ** q_}}}{{\\log_{{{c_}}}{c_ ** p_}}}={ro(R(Rt(q_, p_)))}$")
    if d == "M":
        b_ = r.choice([2, 3, 6, 7])
        n = r.choice([5, 10, 20, 50, 30, 100])
        v = math.log(n) / math.log(b_)
        return (f"Usa el cambio de base para aproximar ${lg(b_, n)}$ con dos decimales.",
                f"$\\dfrac{{\\log {n}}}{{\\log {b_}}}\\approx{ro(DEC(v, 2))}$")
    a_, b_, c_ = r.sample([2, 3, 5, 7], 3)
    n = r.randint(2, 4)
    return (f"Calcula $\\log_{{{a_}}}{b_}\\cdot\\log_{{{b_}}}{a_ ** n}$.",
            f"$\\dfrac{{\\log {b_}}}{{\\log {a_}}}\\cdot\\dfrac{{{n}\\log {a_}}}{{\\log {b_}}}={ro(n)}$")


def g_log_transf(d, r):
    b_ = r.choice([2, 3, 5])
    h, kk = nz(r, -6, 6), nz(r, -5, 5)
    if d == "B":
        return (f"Describe la transformación de $y=\\log_{{{b_}}}x$ a $f(x)=\\log_{{{b_}}}({sh(h)})$ y da su asíntota.",
                f"{ro(f'${abs(h)}$ unidades a la ' + ('derecha' if h > 0 else 'izquierda'))}; asíntota $x={h}$.")
    if d == "M":
        return (f"Describe la transformación de $y=\\log_{{{b_}}}x$ a $f(x)=\\log_{{{b_}}}({sh(h)}){kk_txt(kk)}$.",
                f"{ro(f'${abs(h)}$ a la ' + ('derecha' if h > 0 else 'izquierda'))} y {ro(f'${abs(kk)}$ hacia ' + ('arriba' if kk > 0 else 'abajo'))}; asíntota $x={h}$.")
    return (f"Describe la transformación de $y=\\log_{{{b_}}}x$ a $f(x)=-\\log_{{{b_}}}({sh(h)}){kk_txt(kk)}$ y su monotonía.",
            f"Reflexión respecto del eje $x$, ${abs(h)}$ a la {'derecha' if h > 0 else 'izquierda'} y ${abs(kk)}$ hacia {'arriba' if kk > 0 else 'abajo'}; {ro('decreciente')}.")


def g_log_dom(d, r):
    b_ = r.choice([2, 3, 5, 10])
    if d == "B":
        h = nz(r, -9, 9)
        return f"$f(x)={lg(b_, '(' + sh(h) + ')')}$", f"Dominio ${ro(f'x>{h}')}$; asíntota $x={h}$."
    if d == "M":
        h = nz(r, -6, 6)
        n = r.randint(0, 2)
        kk = -n
        x0 = h + b_ ** n
        return (f"$f(x)={lg(b_, '(' + sh(h) + ')')}{kk_txt(kk)}$. Determina dominio, asíntota e intersección con el eje $x$.",
                f"Dominio $x>{h}$; asíntota $x={h}$; corta al eje $x$ en ${ro(pt(x0, 0))}$")
    a_, c_ = r.choice([2, 3, 4, 5]), nz(r, -9, 9)
    lim = Rt(-c_, a_)
    return (f"$f(x)={lg(b_, '(' + P(a_ * x + c_) + ')')}$. Determina el dominio y la intersección con el eje $x$.",
            f"Dominio ${ro(f'x>{R(lim)}')}$; ${P(a_ * x + c_)}=1$: corta en ${ro(pt(Rt(1 - c_, a_), 0))}$")


def g_log_ec(d, r):
    b_ = r.choice([2, 3, 5])
    if d == "B":
        n = r.randint(1, 5)
        return f"$\\log_{{{b_}}}x={n}$", f"$x={b_}^{{{n}}}={ro(b_ ** n)}$"
    if d == "M":
        n = r.randint(1, 3)
        a_, c_ = r.choice([1, 2, 3]), nz(r, -9, 9)
        x0 = Rt(b_ ** n - c_, a_)
        if a_ * x0 + c_ <= 0:
            return None
        return f"$\\log_{{{b_}}}({P(a_ * x + c_)})={n}$", f"${P(a_ * x + c_)}={b_ ** n}$: $x={ro(R(x0))}$"
    t = r.choice([0, 1])
    if t == 0:
        bb, x1, c_ = r.choice([(10, 5, 3), (10, 10, 9), (10, 20, 15), (10, 25, 21), (10, 50, 48), (2, 4, 2), (2, 8, 6),
                               (2, 8, 4), (2, 16, 12), (2, 4, 3), (3, 9, 6), (3, 3, 2), (3, 27, 24), (5, 5, 4), (5, 25, 20)])
        val = x1 * (x1 - c_)
        n = round(math.log(val, bb))
        assert bb ** n == val
        other = -(x1 - c_)
        return (f"${lg(bb, 'x')}+{lg(bb, '(' + sh(c_) + ')')}={n}$",
                f"$x({sh(c_)})={val}$: $x={x1}$ o $x={other}$; solo sirve $x={ro(x1)}$ (el argumento debe ser positivo).")
    u, v = r.randint(1, 6), r.randint(1, 4)
    # log_b(x+u) - log_b(x - ?) ...: log_b((x+u)/x) = 1 -> (x+u) = b x -> x = u/(b-1)
    x0 = Rt(u, b_ - 1)
    return (f"$\\log_{{{b_}}}({P(x + u)})-\\log_{{{b_}}}x=1$", f"$\\dfrac{{{P(x + u)}}}{{x}}={b_}$: $x={ro(R(x0))}$")


def g_log_esc(d, r):
    if d == "B":
        n = r.randint(1, 13)
        return (f"El pH se calcula con $\\text{{pH}}=-\\log[H^+]$. Calcula el pH de una solución con $[H^+]=10^{{-{n}}}$ mol/L.",
                f"$\\text{{pH}}={ro(n)}$" + (" (ácida)." if n < 7 else (" (neutra)." if n == 7 else " (básica).")))
    if d == "M":
        m1 = r.randint(3, 6)
        dm = r.randint(1, 3)
        return (f"En la escala de Richter, cada punto más significa una amplitud $10$ veces mayor. ¿Cuántas veces mayor es la amplitud de un sismo de magnitud ${m1 + dm}$ que la de uno de magnitud ${m1}$?",
                f"$10^{{{dm}}}={ro(num(10 ** dm))}$ veces.")
    n = r.randint(3, 10)
    return (f"El nivel de sonido es $\\beta=10\\log\\left(\\dfrac{{I}}{{I_0}}\\right)$ decibeles. ¿Cuántos decibeles tiene un sonido con $I=10^{{{n}}}I_0$? ¿Y si la intensidad se multiplica por $100$?",
            f"$\\beta={ro(10 * n)}$ dB; con $100$ veces más intensidad, ${ro(10 * n + 20)}$ dB.")


def esp_log():
    return [
        S("01", "Calcula y define logaritmos", "practica", "Calcula el logaritmo (o determina cuándo existe).", g_log_conc, 2, 2),
        S("02", "La función logarítmica básica", "practica", "Responde usando la función $f(x)=\\log_b x$.", g_log_basica, 1, 1),
        S("03", "Propiedades de los logaritmos", "practica", "Usa las propiedades del producto, del cociente y de la potencia.", g_log_prop, 2, 2),
        S("04", "Cambio de base", "practica", "Usa $\\log_a b=\\dfrac{\\log b}{\\log a}$.", g_log_base, 2, 2),
        S("05", "Transformaciones de la función logarítmica", "practica", "Describe las transformaciones respecto de la función básica.", g_log_transf, 1, 1),
        S("06", "Dominio, asíntota e intersección", "practica", "Determina lo pedido para la función.", g_log_dom, 1, 1),
        S("07", "Ecuaciones logarítmicas", "practica", "Resuelve la ecuación y verifica que los argumentos sean positivos.", g_log_ec, 2, 1),
        S("08", "Escalas logarítmicas", "problema_rutinario", "Resuelve usando logaritmos.", g_log_esc, 1, 1, "Modelar"),
    ]


# ============================================================================ 4° FUNCIÓN POTENCIA
def pot(a_, n, inner="x"):
    a_ = Rt(a_)
    base = inner if n == 1 else (f"{inner}^{{{n}}}" if len(inner) == 1 else f"({inner})^{{{n}}}")
    if a_ == 1:
        return base
    if a_ == -1:
        return "-" + base
    return R(a_) + base


def g_pot_eval(d, r):
    if d == "B":
        a_, n = nz(r, -5, 5), r.randint(2, 4)
        v = nz(r, -3, 3)
        return f"$f(x)={pot(a_, n)}$; calcula $f({v})$", f"$f({v})={ro(R(a_ * Rt(v) ** n))}$"
    if d == "M":
        a_, n = nz(r, -6, 6), r.choice([-1, -2, -3])
        v = nz(r, -4, 4)
        return f"$f(x)={pot(a_, n)}$; calcula $f({v})$", f"$f({v})={ro(R(a_ * Rt(v) ** n))}$"
    a_ = Rt(nz(r, -5, 5), r.choice([2, 3, 4]))
    n = r.choice([2, 3, -1, -2])
    v = Rt(nz(r, -3, 3), r.choice([1, 2, 3]))
    return f"$f(x)={pot(a_, n)}$; calcula $f\\left({R(v)}\\right)$", f"${ro(R(a_ * v ** n))}$"


def g_pot_par(d, r):
    n = r.choice([2, 4, 6])
    if d == "B":
        v = r.randint(1, 3)
        return (f"Si $f(x)=x^{{{n}}}$, calcula $f({v})$ y $f(-{v})$. ¿Qué simetría muestra?",
                f"Ambos valen ${ro(v ** n)}$: {ro('simetría respecto del eje $y$')} (función par).")
    a_ = nz(r, -5, 5)
    if d == "M":
        rec = "[0,+\\infty[" if a_ > 0 else "]-\\infty,0]"
        return (f"Indica dominio, recorrido y en qué intervalo es creciente $f(x)={pot(a_, n)}$.",
                f"Dominio $\\mathbb{{R}}$; recorrido ${ro(rec)}$; creciente en ${ro('[0,+\\infty[' if a_ > 0 else ']-\\infty,0]')}$.")
    v = r.randint(1, 3)
    a_ = r.choice([1, 2, 3, 5])
    return f"Resuelve ${pot(a_, 4)}={a_ * v ** 4}$ en $\\mathbb{{R}}$.", f"$x^4={v ** 4}$: $x={ro(f'\\pm {v}')}$"


def g_pot_impar(d, r):
    n = r.choice([3, 5])
    if d == "B":
        v = r.randint(1, 3)
        return (f"Si $f(x)=x^{{{n}}}$, calcula $f({v})$ y $f(-{v})$. ¿Qué simetría muestra?",
                f"$f({v})={ro(v ** n)}$ y $f(-{v})={ro(-v ** n)}$: {ro('simetría respecto del origen')} (función impar).")
    a_ = nz(r, -5, 5)
    if d == "M":
        return (f"Indica dominio, recorrido y monotonía de $f(x)={pot(a_, n)}$.",
                f"Dominio $\\mathbb{{R}}$; recorrido $\\mathbb{{R}}$; {ro('creciente' if a_ > 0 else 'decreciente')} en todo $\\mathbb{{R}}$.")
    v = nz(r, -4, 4)
    a_ = r.choice([1, 2, -2, 3, -1])
    return f"Resuelve ${pot(a_, 3)}={a_ * v ** 3}$ en $\\mathbb{{R}}$.", f"$x^3={v ** 3}$: $x={ro(v)}$ (única solución)."


def g_pot_neg(d, r):
    n = r.choice([1, 2, 3])
    if d == "B":
        v = nz(r, -4, 4)
        return f"Si $f(x)=x^{{-{n}}}$, calcula $f({v})$.", f"$\\dfrac{{1}}{{({v})^{{{n}}}}}={ro(R(Rt(v) ** -n))}$"
    if d == "M":
        a_ = nz(r, -4, 4)
        return (f"Indica dominio y asíntotas de $f(x)={pot(a_, -n)}$.",
                f"Dominio ${ro('\\mathbb{R}-\\{0\\}')}$; asíntotas ${ro('x=0')}$ e ${ro('y=0')}$.")
    v = nz(r, -4, 4, (0, 1, -1))
    n = r.choice([2, 3])
    val = Rt(v) ** -n
    if n == 2:
        return f"Resuelve $x^{{-2}}={R(val)}$ en $\\mathbb{{R}}$.", f"$x^2={R(1 / val)}$: $x={ro(f'\\pm {abs(v)}')}$"
    return f"Resuelve $x^{{-3}}={R(val)}$ en $\\mathbb{{R}}$.", f"$x^3={R(1 / val)}$: $x={ro(v)}$"


def g_pot_coef(d, r):
    n = r.choice([2, 3, 4])
    if d == "B":
        a_ = r.choice([2, 3, 4, Rt(1, 2), Rt(1, 3)])
        v = 2
        return (f"Compara $f(x)={pot(a_, n)}$ con $y=x^{{{n}}}$: calcula ambas en $x={v}$ y describe el efecto de $a$.",
                f"${R(a_ * v ** n)}$ y ${v ** n}$: los valores se multiplican por ${R(a_)}$, la gráfica se {ro('estira verticalmente' if a_ > 1 else 'comprime verticalmente')}.")
    if d == "M":
        a_ = r.choice([-1, -2, -3, -Rt(1, 2)])
        return (f"Describe el efecto del coeficiente en $f(x)={pot(a_, n)}$ respecto de $y=x^{{{n}}}$.",
                f"{ro('Reflexión respecto del eje $x$')}" + ("" if a_ == -1 else f" y {'estiramiento' if abs(a_) > 1 else 'compresión'} vertical de factor ${R(abs(a_))}$") + ".")
    a_ = nz(r, -5, 5)
    v = nz(r, -3, 3, (0, 1, -1))
    return (f"La gráfica de $f(x)=ax^{{{n}}}$ pasa por ${pt(v, a_ * v ** n)}$. Calcula $a$.",
            f"${a_ * v ** n}=a\\cdot({v})^{{{n}}}$: $a={ro(a_)}$")


def g_pot_carac(d, r):
    if d == "B":
        n = r.choice([2, 3, 4, 5, 6, 7, -1, -2, -3, -4])
        t = "par" if n % 2 == 0 else "impar"
        sim = "eje $y$" if n % 2 == 0 else "origen"
        return f"¿La función $f(x)=x^{{{n}}}$ es par o impar? ¿Respecto de qué es simétrica?", f"{ro(t.capitalize())}; simétrica respecto del {sim}."
    if d == "M":
        n = r.choice([-2, -4, 2, 4])
        if n > 0:
            return (f"Indica los intervalos donde $f(x)=x^{{{n}}}$ es creciente y decreciente.",
                    f"Decreciente en ${ro(']-\\infty,0]')}$ y creciente en ${ro('[0,+\\infty[')}$.")
        return (f"Indica los intervalos donde $f(x)=x^{{{n}}}$ es creciente y decreciente.",
                f"Creciente en ${ro(']-\\infty,0[')}$ y decreciente en ${ro(']0,+\\infty[')}$.")
    v = r.choice([Rt(1, 2), Rt(1, 3), Rt(2, 3), Rt(3, 4)])
    n1, n2 = sorted(r.sample([2, 3, 4, 5], 2))
    return (f"Sin calcular, compara $\\left({R(v)}\\right)^{{{n1}}}$ y $\\left({R(v)}\\right)^{{{n2}}}$ (usa $<$ o $>$) y justifica.",
            f"$\\left({R(v)}\\right)^{{{n1}}}\\ro{{>}}\\left({R(v)}\\right)^{{{n2}}}$: si $0<x<1$, a mayor exponente, menor potencia.")


def g_pot_trasl(d, r):
    n = r.choice([2, 3, 4])
    h, kk = nz(r, -5, 5), nz(r, -6, 6)
    f = f"({sh(h)})^{{{n}}}{kk_txt(kk)}"
    if d == "B":
        return (f"Describe la traslación de $y=x^{{{n}}}$ que da $f(x)={f}$.",
                f"{ro(f'${abs(h)}$ a la ' + ('derecha' if h > 0 else 'izquierda'))} y {ro(f'${abs(kk)}$ hacia ' + ('arriba' if kk > 0 else 'abajo'))}; punto clave ${pt(h, kk)}$.")
    if d == "M":
        v = h + nz(r, -2, 2)
        return (f"Si $f(x)={f}$, calcula $f({v})$ e indica el punto clave (vértice o centro).",
                f"$f({v})={ro((v - h) ** n + kk)}$; punto clave ${ro(pt(h, kk))}$")
    a_ = r.choice([2, -1, -2, 3])
    sign = "reflejada respecto del eje $x$, " if a_ < 0 else ""
    return (f"Escribe la función que resulta de tomar $y=x^{{{n}}}$, multiplicarla por ${a_}$ y trasladarla ${abs(h)}$ {'unidad' if abs(h) == 1 else 'unidades'} a la {'derecha' if h > 0 else 'izquierda'} y ${abs(kk)}$ hacia {'arriba' if kk > 0 else 'abajo'}.",
            f"${ro(f'f(x)={a_ if a_ != -1 else '-'}({sh(h)})^{{{n}}}{kk_txt(kk)}')}$")


def g_pot_mod(d, r):
    if d == "B":
        a_ = r.randint(2, 12)
        if r.random() < 0.5:
            return f"El área de un cuadrado de lado $x$ cm es $A(x)=x^2$. Calcula $A({a_})$.", f"$A({a_})={ro(a_ * a_)}$ cm$^2$"
        return f"El volumen de un cubo de arista $x$ cm es $V(x)=x^3$. Calcula $V({a_})$.", f"$V({a_})={ro(num(a_ ** 3))}$ cm$^3$"
    if d == "M":
        k_ = r.choice([100, 200, 400, 800])
        d_ = r.choice([2, 4, 5, 10])
        return (f"La intensidad de una luz es $I(d)=\\dfrac{{{k_}}}{{d^2}}$, con $d$ en metros. Calcula $I({d_})$ y explica qué pasa con $I$ si la distancia se duplica.",
                f"$I({d_})={ro(R(Rt(k_, d_ * d_)))}$; al duplicar $d$, $I$ {ro('se divide por $4$')}.")
    f_ = r.choice([2, 3, 4])
    t = r.choice([("el volumen de una esfera", 3, "V(r)=\\dfrac{4}{3}\\pi r^3"), ("el área de un círculo", 2, "A(r)=\\pi r^2")])
    return (f"Para {t[0]}, ${t[2]}$. Si el radio se multiplica por ${f_}$, ¿por cuánto se multiplica?",
            f"Por ${f_}^{{{t[1]}}}={ro(f_ ** t[1])}$.")


def esp_pot():
    return [
        S("01", "Evalúa la función potencia", "practica", "Evalúa la función en el valor indicado.", g_pot_eval, 2, 2),
        S("02", "Exponente natural par", "practica", "Responde usando las características de $f(x)=ax^n$ con $n$ par.", g_pot_par, 1, 1),
        S("03", "Exponente natural impar", "practica", "Responde usando las características de $f(x)=ax^n$ con $n$ impar.", g_pot_impar, 1, 1),
        S("04", "Exponente entero negativo", "practica", "Responde usando las características de $f(x)=ax^{-n}$.", g_pot_neg, 1, 1),
        S("05", "Efecto del coeficiente $a$", "practica", "Analiza el efecto del coeficiente $a$ en $f(x)=ax^n$.", g_pot_coef, 1, 1),
        S("06", "Paridad, monotonía y comparación", "practica", "Responde y justifica.", g_pot_carac, 1, 1, "Argumentar"),
        S("07", "Traslaciones de funciones potencia", "practica", "Trabaja con la forma $f(x)=a(x-h)^n+k$.", g_pot_trasl, 1, 1),
        S("08", "Modelos con funciones potencia", "problema_rutinario", "Usa el modelo potencia y responde.", g_pot_mod, 1, 1, "Modelar"),
    ]


SPECS = {"3M-ALG-FEXP": esp_fexp, "3M-ALG-LOG": esp_log, "4M-ALG-POT": esp_pot}
