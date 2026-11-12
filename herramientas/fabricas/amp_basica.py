"""amp_basica.py · Generadores de la ampliación de Álgebra para 7° y 8° básico."""
from fractions import Fraction as Q

import sympy as sp

from algebra_ampliacion import S
from amp_util import num, P, R, X, SYM, ro, rom, nz, DEC, PES, J, INTV, INV_REL, pt, mcd

MULT = {2: "doble", 3: "triple", 4: "cuádruple", 5: "quíntuple"}


def mono(coef, vs, exps):
    e = sp.Rational(coef)
    for v, k in zip(vs, exps):
        e *= SYM[v] ** k
    return e


# ============================================================================ 7° EXPRESIONES
def g_termino(d, r):
    nv = {"B": 1, "M": 2, "A": 3}[d]
    vs = sorted(r.sample("abmnpxyz", nv))
    exps = [r.randint(1, 4) for _ in vs]
    if d == "A" and r.random() < 0.6:
        c = Q(r.choice([1, 2, 3, 5, 7]), r.choice([2, 3, 4, 5, 8])) * r.choice([1, -1])
        if c.denominator == 1:
            c = Q(1, 2)
    elif d == "M" and r.random() < 0.3:
        c = r.choice([1, -1])
    else:
        c = nz(r, -15, 15, (0, 1, -1))
    t = mono(c, vs, exps)
    lit = mono(1, vs, exps)
    return f"${P(t)}$", f"Coeficiente $\\ro{{{R(c)}}}$; factor literal $\\ro{{{P(lit)}}}$; grado $\\ro{{{sum(exps)}}}$."


def g_lenguaje(d, r):
    k = r.randint(2, 15)
    m = r.choice([2, 3, 4, 5])
    x, n = SYM["x"], SYM["n"]
    if d == "B":
        op = r.choice([
            (f"La suma entre un número y ${k}$", P(x + k)),
            (f"El producto entre ${k}$ y un número", P(k * x)),
            (f"La diferencia entre un número y ${k}$", P(x - k)),
            (f"El cociente entre un número y ${k}$", f"\\dfrac{{x}}{{{k}}}"),
            (f"El {MULT[m]} de un número", P(m * x)),
            (f"Un número disminuido en ${k}$", P(x - k)),
        ])
    elif d == "M":
        op = r.choice([
            (f"La suma entre el {MULT[m]} de un número y ${k}$", P(m * x + k)),
            (f"El {MULT[m]} de la suma entre un número y ${k}$", f"{m}(x+{k})"),
            (f"La diferencia entre el {MULT[m]} de un número y ${k}$", P(m * x - k)),
            (f"La suma entre el cuadrado de un número y ${k}$", P(x ** 2 + k)),
            (f"La mitad de la diferencia entre un número y ${k}$", f"\\dfrac{{x-{k}}}{{2}}"),
            (f"El {MULT[m]} de la diferencia entre un número y ${k}$", f"{m}(x-{k})"),
        ])
    else:
        op = r.choice([
            ("La suma entre un número y su sucesor", f"x+(x+1)={P(2 * x + 1)}"),
            ("El producto entre un número y su antecesor", "x(x-1)"),
            ("La suma de tres números consecutivos, si el menor es $n$", f"n+(n+1)+(n+2)={P(3 * n + 3)}"),
            ("La suma de dos números pares consecutivos, si el menor es $2n$", f"2n+(2n+2)={P(4 * n + 2)}"),
            (f"La diferencia entre el cuadrado de un número y el {MULT[m]} del mismo número", P(x ** 2 - m * x)),
            (f"El promedio entre un número y ${k}$", f"\\dfrac{{x+{k}}}{{2}}"),
            (f"El {MULT[m]} de la diferencia entre el cuadrado de un número y ${k}$", f"{m}(x^2-{k})"),
        ])
    return op[0] + ".", f"${ro(op[1])}$"


NOMBRES = {1: "Monomio", 2: "Binomio", 3: "Trinomio"}


def g_clasifica(d, r):
    nv = {"B": 1, "M": 2, "A": 3}[d]
    nt = {"B": r.randint(1, 3), "M": r.randint(2, 4), "A": r.randint(3, 4)}[d]
    vs = sorted(r.sample("abmxyz", nv))
    usados, e = set(), 0
    while len(usados) < nt:
        ex = tuple(r.randint(0, 3) for _ in vs)
        if ex in usados or (sum(ex) == 0 and len(usados) == 0 and nt == 1):
            continue
        usados.add(ex)
        c = nz(r, -9, 9)
        if d == "A" and r.random() < 0.3:
            c = Q(c, r.choice([2, 3, 5]))
        e += mono(c, vs, ex)
    g = max(sum(ex) for ex in usados)
    nom = NOMBRES.get(nt, f"Polinomio de ${nt}$ términos")
    return f"${P(e)}$", f"{ro(nom)}; grado $\\ro{{{g}}}$."


def _val(v):
    return R(v)


def g_valoriza(d, r):
    a_, b_ = SYM["a"], SYM["b"]
    vs = r.choice([("a", "b"), ("m", "n"), ("x", "y"), ("p", "q")])
    u, w = SYM[vs[0]], SYM[vs[1]]
    if d == "B":
        e = nz(r, 2, 9) * u + nz(r, 1, 9) * w
        vals = {u: r.randint(1, 9), w: r.randint(1, 9)}
    elif d == "M":
        e = nz(r, -6, 6) * u ** 2 + nz(r, -9, 9) * w + nz(r, -9, 9)
        vals = {u: nz(r, -5, 5), w: nz(r, -5, 5)}
    else:
        e = nz(r, -6, 6) * u ** 2 + nz(r, -6, 6) * u * w + nz(r, -9, 9) * w
        vals = {u: sp.Rational(nz(r, -3, 3), r.choice([2, 3])), w: nz(r, -4, 4)}
    res = e.subs(vals)
    cond = " y ".join(f"${v}={_val(vals[v])}$" for v in (u, w))
    return f"${P(e)}$, si {cond}", rom(R(res))


def _terms(lst):
    return J(*[P(t) for t in lst])


def g_reduce(d, r):
    if d == "B":
        lits = [SYM["x"], 1]
        nt = r.randint(3, 4)
    elif d == "M":
        lits = r.choice([[SYM["x"] ** 2, SYM["x"], 1], [SYM["a"] * SYM["b"], SYM["a"], SYM["b"]], [SYM["m"], SYM["n"], 1]])
        nt = r.randint(4, 6)
    else:
        lits = r.choice([[SYM["x"] ** 2, SYM["x"]], [SYM["a"], SYM["b"]], [SYM["x"] * SYM["y"], SYM["x"]]])
        nt = r.randint(4, 5)
    ts = []
    for i in range(nt):
        lit = lits[i % len(lits)] if i < len(lits) else r.choice(lits)
        c = nz(r, -12, 12)
        if d == "A":
            c = sp.Rational(nz(r, -7, 7), r.choice([2, 3, 4, 6]))
        ts.append(c * lit)
    r.shuffle(ts)
    tot = sum(ts)
    if sp.expand(tot) == 0 or len(set(map(str, ts))) < len(ts):
        return None
    return f"${_terms(ts)}$", rom(P(tot))


def g_parentesis(d, r):
    x = SYM["x"]
    if d == "B":
        k, m1, n1, m2 = r.randint(2, 6), nz(r, 1, 6), nz(r, -9, 9), nz(r, -8, 8)
        if r.random() < 0.5:
            txt = J(f"{k}({P(m1 * x + n1)})", P(m2 * x))
            tot = k * (m1 * x + n1) + m2 * x
        else:
            txt = J(P(m2 * x), f"-({P(m1 * x + n1)})")
            tot = m2 * x - (m1 * x + n1)
    elif d == "M":
        k1, k2 = r.randint(2, 7), r.randint(2, 7)
        a1, b1, a2, b2 = nz(r, 1, 6), nz(r, -9, 9), nz(r, 1, 6), nz(r, -9, 9)
        txt = f"{k1}({P(a1 * x + b1)})-{k2}({P(a2 * x + b2)})"
        tot = k1 * (a1 * x + b1) - k2 * (a2 * x + b2)
    else:
        a1, a2, a3, b3 = nz(r, 2, 9), nz(r, 1, 6), nz(r, 1, 6), nz(r, -9, 9)
        if r.random() < 0.5:
            txt = f"{P(a1 * x)}-[{P(a2 * x)}-({P(a3 * x + b3)})]"
            tot = a1 * x - (a2 * x - (a3 * x + b3))
        else:
            k = r.randint(2, 5)
            txt = f"{k}[{P(a2 * x)}-{a3}({P(x + b3)})]+{P(a1 * x)}"
            tot = k * (a2 * x - a3 * (x + b3)) + a1 * x
    return f"${txt}$", rom(P(sp.expand(tot)))


def g_problemas_expr(d, r):
    x, n = SYM["x"], SYM["n"]
    a_, b_ = r.randint(2, 9), r.randint(2, 9)
    v = r.randint(3, 12)
    if d == "B":
        t = r.choice([0, 1, 2])
        if t == 0:
            return (f"Un rectángulo mide $x+{a_}$ cm de largo y $x$ cm de ancho. Escribe y reduce la expresión de su perímetro.",
                    f"$2(x+{a_})+2x={ro(P(4 * x + 2 * a_))}$ cm.")
        if t == 1:
            return (f"Juan tiene $x$ láminas y Pedro tiene ${a_}$ láminas más que Juan. Escribe y reduce la expresión del total de láminas de ambos.",
                    f"$x+(x+{a_})={ro(P(2 * x + a_))}$.")
        return (f"Un cuadrado tiene lados de $x+{a_}$ cm. Escribe y reduce la expresión de su perímetro.",
                f"$4(x+{a_})={ro(P(4 * x + 4 * a_))}$ cm.")
    if d == "M":
        t = r.choice([0, 1])
        if t == 0:
            per = 4 * x + (b_ - a_)
            return (f"Un triángulo tiene lados $x$, $2x-{a_}$ y $x+{b_}$ cm. Escribe y reduce su perímetro y calcúlalo si $x={v}$.",
                    f"$x+(2x-{a_})+(x+{b_})={ro(P(per))}$; con $x={v}$: $\\ro{{{per.subs(x, v)}}}$ cm.")
        p1, p2 = r.choice([800, 1000, 1200, 1500]), r.choice([300, 350, 400, 500])
        return (f"Ana compra $x$ cuadernos de ${PES(p1)}$ y el doble de lápices de ${PES(p2)}$. Escribe y reduce la expresión de lo que paga y calcúlalo si $x={v}$.",
                f"${num(p1)}x+{p2}\\cdot2x={ro(num(p1 + 2 * p2) + 'x')}$; con $x={v}$: ${ro(PES((p1 + 2 * p2) * v))}$.")
    t = r.choice([0, 1])
    if t == 0:
        tot = 10 * x - 3 * a_
        xv = v + a_
        return (f"Luis tiene $x$ años. Su hermana tiene el triple de la edad de Luis menos ${a_}$ años y su padre tiene el doble de la edad de la hermana. Escribe y reduce la suma de las tres edades y calcúlala si $x={xv}$.",
                f"$x+(3x-{a_})+2(3x-{a_})={ro(P(tot))}$; con $x={xv}$: $\\ro{{{tot.subs(x, xv)}}}$ años.")
    tot = 6 * n + 6
    return (f"Escribe y reduce la suma de tres números pares consecutivos, si el menor es $2n$. Luego calcula la suma si $n={v}$.",
            f"$2n+(2n+2)+(2n+4)={ro(P(tot))}$; con $n={v}$: $\\ro{{{tot.subs(n, v)}}}$.")


def esp_7b_expr():
    return [
        S("01", "Partes de un término algebraico", "practica",
          "Identifica el coeficiente numérico, el factor literal y el grado de cada término.", g_termino, 2, 1),
        S("02", "Del lenguaje natural al algebraico", "representacion",
          "Escribe cada frase en lenguaje algebraico (usa $x$ para el número, salvo que se indique otra letra).", g_lenguaje, 1, 2),
        S("03", "Clasifica y determina el grado", "practica",
          "Clasifica cada expresión según su número de términos y determina su grado.", g_clasifica, 2, 2),
        S("04", "Valoriza la expresión", "practica",
          "Valoriza cada expresión reemplazando el valor de cada variable.", g_valoriza, 2, 3),
        S("05", "Reduce términos semejantes", "practica", "Reduce los términos semejantes.", g_reduce, 2, 2),
        S("06", "Elimina paréntesis y reduce", "practica",
          "Elimina los paréntesis (y corchetes) y reduce los términos semejantes.", g_parentesis, 2, 2),
        S("07", "Problemas con expresiones", "problema_rutinario",
          "Escribe una expresión algebraica para cada situación, redúcela y responde.", g_problemas_expr, 1, 1, "Modelar"),
    ]


# ============================================================================ 7° RAZONES Y PROPORCIONES
def coprimos(r, lo=1, hi=9):
    while True:
        p_, q_ = r.randint(lo, hi), r.randint(lo, hi)
        if p_ != q_ and mcd(p_, q_) == 1:
            return p_, q_


def g_razon(d, r):
    p_, q_ = coprimos(r)
    if d == "B":
        k = r.randint(2, 12)
        return f"Simplifica la razón ${p_ * k}:{q_ * k}$.", rom(f"{p_}:{q_}")
    if d == "M":
        k = r.randint(3, 6)
        h, m = p_ * k, q_ * k
        return (f"En un curso hay ${h}$ hombres y ${m}$ mujeres. ¿Cuál es la razón entre la cantidad de mujeres y el total de estudiantes? Simplifícala.",
                f"${m}:{h + m}={ro(f'{q_}:{p_ + q_}')}$")
    if r.random() < 0.5:
        k = r.choice([Q(1, 2), Q(1, 4), Q(3, 4), Q(5, 2), Q(3, 2)])
        a_, b_ = p_ * k, q_ * k
        return f"Simplifica la razón ${DEC(float(a_))}:{DEC(float(b_))}$ hasta obtener números naturales.", rom(f"{p_}:{q_}")
    k = r.randint(3, 8)
    return (f"La razón entre las edades de Ana y Bruno es ${p_}:{q_}$. Si Ana tiene ${p_ * k}$ años, ¿cuántos años tiene Bruno?",
            f"$\\ro{{{q_ * k}}}$ años.")


def g_proporcion(d, r):
    if d == "B":
        a_, k = r.randint(2, 9), r.randint(2, 9)
        b_ = a_ * k
        c_ = r.randint(2, 12)
        return f"$\\dfrac{{{a_}}}{{{b_}}}=\\dfrac{{{c_}}}{{x}}$", f"$x={ro(c_ * k)}$"
    if d == "M":
        a_, b_ = coprimos(r, 2, 9)
        k = r.randint(2, 9)
        if r.random() < 0.5:
            return f"${a_}:{b_}=x:{b_ * k}$", f"$x={ro(a_ * k)}$"
        return f"$\\dfrac{{x}}{{{a_ * k}}}=\\dfrac{{{b_}}}{{{a_}}}$", f"$x={ro(b_ * k)}$"
    a_, b_ = coprimos(r, 2, 9)
    k, s = r.randint(2, 6), r.randint(1, 9)
    if r.random() < 0.5:
        sol = a_ * k - s
        return f"$\\dfrac{{x+{s}}}{{{b_ * k}}}=\\dfrac{{{a_}}}{{{b_}}}$", f"$x+{s}={a_ * k}$, $x={ro(sol)}$"
    sol = b_ * k + s
    return f"$\\dfrac{{{a_}}}{{x-{s}}}=\\dfrac{{{a_ * k}}}{{{b_ * k * k}}}$", f"$x-{s}={b_ * k}$, $x={ro(sol)}$"


def g_prop_suma(d, r):
    p_, q_ = coprimos(r, 1, 9)
    if d == "B":
        k = r.randint(2, 5)
        return (f"$\\dfrac{{x}}{{y}}=\\dfrac{{{p_}}}{{{q_}}}$ y $x+y={(p_ + q_) * k}$.",
                f"$k={k}$: $x={ro(p_ * k)}$, $y={ro(q_ * k)}$")
    if d == "M":
        k = r.randint(4, 15)
        if p_ < q_:
            p_, q_ = q_, p_
        if r.random() < 0.5:
            return (f"$\\dfrac{{x}}{{y}}=\\dfrac{{{p_}}}{{{q_}}}$ y $x-y={(p_ - q_) * k}$.",
                    f"$k={k}$: $x={ro(p_ * k)}$, $y={ro(q_ * k)}$")
        return (f"$x:y={p_}:{q_}$ y $x+y={(p_ + q_) * k}$.", f"$k={k}$: $x={ro(p_ * k)}$, $y={ro(q_ * k)}$")
    k = r.randint(2, 9)
    c_ = r.randint(2, 3)
    return (f"$\\dfrac{{x}}{{y}}=\\dfrac{{{p_}}}{{{q_}}}$ y ${c_}x+y={(c_ * p_ + q_) * k}$.",
            f"$x={p_}k$, $y={q_}k$: ${c_ * p_ + q_}k={(c_ * p_ + q_) * k}$, $k={k}$; $x={ro(p_ * k)}$, $y={ro(q_ * k)}$")


def g_serie(d, r):
    while True:
        ps = sorted(r.sample(range(1, 10), 3))
        if mcd(mcd(ps[0], ps[1]), ps[2]) == 1:
            break
    r.shuffle(ps)
    a_, b_, c_ = ps
    k = r.randint(2, 6) if d == "B" else r.randint(3, 15)
    sol = f"$k={k}$: $a={ro(a_ * k)}$, $b={ro(b_ * k)}$, $c={ro(c_ * k)}$"
    if d == "B":
        return f"$a:b:c={a_}:{b_}:{c_}$ y $a+b+c={(a_ + b_ + c_) * k}$.", sol
    if d == "M":
        if r.random() < 0.5:
            return f"$a:b:c={a_}:{b_}:{c_}$ y $a+b+c={(a_ + b_ + c_) * k}$.", sol
        if c_ == a_:
            return None
        return f"$a:b:c={a_}:{b_}:{c_}$ y $c-a={(c_ - a_) * k}$.", sol
    tot = (a_ + b_ - c_)
    if tot <= 0:
        return None
    return f"$\\dfrac{{a}}{{{a_}}}=\\dfrac{{b}}{{{b_}}}=\\dfrac{{c}}{{{c_}}}$ y $a+b-c={tot * k}$.", sol


PRODUCTOS = [("kg de pan", 1800), ("kg de manzanas", 1200), ("cuadernos", 900), ("litros de bencina", 1300), ("entradas", 3500)]


def g_directa(d, r):
    if d == "B":
        a_, k, c_ = r.randint(2, 9), r.randint(2, 9), r.randint(2, 12)
        return (f"$y$ es directamente proporcional a $x$. Si $x={a_}$, entonces $y={a_ * k}$. Calcula $y$ cuando $x={c_}$.",
                f"$k={k}$: $y={ro(k * c_)}$")
    if d == "M":
        prod, pr = r.choice(PRODUCTOS)
        a_, c_ = r.randint(2, 6), r.randint(7, 15)
        return (f"Si ${a_}$ {prod} cuestan ${PES(pr * a_)}$, ¿cuánto cuestan ${c_}$ {prod}?",
                f"${ro(PES(pr * c_))}$")
    prod, pr = r.choice(PRODUCTOS)
    a_, c_ = r.randint(2, 6), r.randint(7, 15)
    return (f"Si ${a_}$ {prod} cuestan ${PES(pr * a_)}$, ¿cuántos {prod} se compran con ${PES(pr * c_)}$? Escribe además la constante de proporcionalidad.",
            f"$k={PES(pr)}$ por unidad; se compran $\\ro{{{c_}}}$.")


def g_inversa(d, r):
    if d == "B":
        k = r.choice([12, 18, 24, 30, 36, 48, 60, 72])
        ds = [v for v in range(2, k) if k % v == 0]
        a_, c_ = r.sample(ds, 2)
        return (f"$y$ es inversamente proporcional a $x$. Si $x={a_}$, entonces $y={k // a_}$. Calcula $y$ cuando $x={c_}$.",
                f"$k=x\\cdot y={k}$: $y={ro(k // c_)}$")
    if d == "M":
        k = r.choice([60, 72, 84, 90, 120, 144, 180])
        ds = [v for v in range(2, 21) if k % v == 0]
        a_, c_ = r.sample(ds, 2)
        return (f"${a_}$ obreros construyen un muro en ${k // a_}$ días. ¿Cuántos días tardan ${c_}$ obreros, trabajando al mismo ritmo?",
                f"$k={a_}\\cdot{k // a_}={k}$: $\\ro{{{k // c_}}}$ días.")
    k = r.choice([60, 72, 84, 90, 120, 144, 180, 240])
    ds = [v for v in range(2, 25) if k % v == 0]
    a_, c_ = sorted(r.sample(ds, 2))
    return (f"${a_}$ máquinas iguales hacen un trabajo en ${k // a_}$ horas. ¿Cuántas máquinas más se necesitan para hacerlo en ${k // c_}$ horas?",
            f"Se necesitan ${k}:{k // c_}={c_}$ máquinas: $\\ro{{{c_ - a_}}}$ más.")


def g_problemas_prop(d, r):
    if d == "B":
        p_ = r.randint(2, 5)
        h = r.choice([2, 3, 4])
        t = r.randint(3, 8)
        return (f"Una receta para ${p_}$ personas usa ${h * p_}$ huevos. ¿Cuántos huevos se necesitan para ${t}$ personas?",
                f"Directa: $\\ro{{{h * t}}}$ huevos.")
    if d == "M":
        esc = r.choice([50000, 100000, 200000, 25000])
        cm = r.randint(2, 15)
        km = esc * cm / 100000
        return (f"En un mapa a escala $1:{DEC(esc)}$, dos ciudades están a ${cm}$ cm. ¿Cuál es la distancia real en km?",
                f"${cm}\\cdot{DEC(esc)}$ cm $={ro(DEC(km))}$ km.")
    m1, h1, p1 = r.choice([(5, 4, 300), (4, 3, 240), (6, 5, 450), (3, 2, 120)])
    m2, h2 = r.choice([2, 3, 4, 6, 8, 9, 10, 12]), r.choice([2, 3, 4, 5, 6, 8, 10])
    tot = Q(p1, m1 * h1) * m2 * h2
    if tot.denominator != 1:
        return None
    return (f"${m1}$ máquinas producen ${p1}$ piezas en ${h1}$ horas. ¿Cuántas piezas producen ${m2}$ máquinas en ${h2}$ horas, al mismo ritmo?",
            f"Cada máquina hace ${R(Q(p1, m1 * h1))}$ piezas por hora: ${R(Q(p1, m1 * h1))}\\cdot{m2}\\cdot{h2}=\\ro{{{tot}}}$ piezas.")


def esp_7b_prop():
    return [
        S("01", "Razones", "practica", "Resuelve usando razones.", g_razon, 1, 2),
        S("02", "Término desconocido de una proporción", "numero_que_falta",
          "Calcula el valor de $x$ usando el teorema fundamental de las proporciones.", g_proporcion, 2, 2),
        S("03", "Proporción con suma o diferencia conocida", "practica",
          "Calcula $x$ e $y$ usando la constante de proporcionalidad $k$.", g_prop_suma, 1, 1),
        S("04", "Serie de razones", "practica", "Calcula $a$, $b$ y $c$ usando la constante de proporcionalidad $k$.", g_serie, 1, 1),
        S("05", "Proporcionalidad directa", "practica", "Resuelve usando que el cociente $\\dfrac{y}{x}=k$ es constante.", g_directa, 1, 1),
        S("06", "Proporcionalidad inversa", "practica", "Resuelve usando que el producto $x\\cdot y=k$ es constante.", g_inversa, 1, 1),
        S("07", "Problemas de proporcionalidad", "problema_rutinario",
          "Identifica el tipo de proporcionalidad y resuelve.", g_problemas_prop, 1, 1, "Modelar"),
    ]


# ============================================================================ 8° FUNCIÓN AFÍN
def m_n(r, d):
    if d == "B":
        return nz(r, -6, 6), nz(r, -9, 9)
    if d == "M":
        return sp.Rational(nz(r, -5, 5), r.choice([1, 2, 3])), nz(r, -9, 9)
    return sp.Rational(nz(r, -7, 7), r.choice([2, 3, 4, 5])), sp.Rational(nz(r, -9, 9), r.choice([1, 2, 3]))


def g_af_mn(d, r):
    x = X
    if d == "B":
        m, n = nz(r, -8, 8), nz(r, -9, 9)
        f = r.choice([P(m * x + n), J(str(n), P(m * x))])
    elif d == "M":
        a_, b_, c_ = nz(r, -9, 9), nz(r, -6, 6), r.choice([2, 3, 4, 5])
        f = f"\\dfrac{{{J(str(a_), P(b_ * x))}}}{{{c_}}}"
        m, n = sp.Rational(b_, c_), sp.Rational(a_, c_)
    else:
        k, h, b_ = nz(r, -5, 5), nz(r, -6, 6), nz(r, -9, 9)
        f = J(f"{k if abs(k) != 1 else ('-' if k < 0 else '')}({P(x - h)})", str(b_))
        m, n = k, -k * h + b_
    return f"$f(x)={f}$", f"$m={ro(R(m))}$, $n={ro(R(n))}$"


def g_af_ejes(d, r):
    m, n = m_n(r, d if d != "A" else "M")
    if d == "A":
        m, n = nz(r, -6, 6), nz(r, -12, 12)
        x0 = sp.Rational(-n, m)
        area = abs(x0 * n) / 2
        return (f"$f(x)={P(m * X + n)}$. Calcula las intersecciones con los ejes y el área del triángulo que forma la recta con los ejes.",
                f"Eje $Y$: ${pt(0, n)}$; eje $X$: ${pt(x0, 0)}$; área $={ro(R(area))}$ u$^2$.")
    if d == "B":
        k = nz(r, -5, 5)
        m = nz(r, -4, 4)
        n = -m * k
        if n == 0:
            return None
    x0 = sp.Rational(-n, m)
    return f"$f(x)={P(m * X + n)}$", f"Eje $Y$: ${ro(pt(0, n))}$; eje $X$: ${ro(pt(x0, 0))}$."


def g_af_crec(d, r):
    if d == "B":
        m, n = r.choice([nz(r, -8, 8), 0]), nz(r, -9, 9)
        t = "creciente" if m > 0 else ("decreciente" if m < 0 else "constante")
        return f"$f(x)={P(m * X + n)}$", f"{ro(t.capitalize())} ($m={m}$)."
    if d == "M":
        x1, x2 = sorted(r.sample(range(-6, 7), 2))
        y1, y2 = nz(r, -9, 9), nz(r, -9, 9)
        if y1 == y2:
            return None
        m = sp.Rational(y2 - y1, x2 - x1)
        t = "creciente" if m > 0 else "decreciente"
        return (f"Una función afín pasa por ${pt(x1, y1)}$ y ${pt(x2, y2)}$. ¿Es creciente o decreciente?",
                f"$m={R(m)}$: {ro(t)}.")
    c_ = nz(r, -7, 7)
    s_ = r.choice([1, -1])
    q_ = r.choice(["creciente", "decreciente"])
    rel = ">" if (q_ == "creciente") == (s_ > 0) else "<"
    if s_ > 0:
        coef = f"(k{'+' if -c_ > 0 else '-'}{abs(c_)})"
        lim = c_
    else:
        coef = f"({c_}-k)"
        lim = c_
    return (f"¿Para qué valores de $k$ la función $f(x)={coef}x+5$ es {q_}?",
            f"$\\ro{{k{rel}{lim}}}$")


def g_af_img(d, r):
    m, n = m_n(r, d)
    f = P(m * X + n)
    v = nz(r, -6, 6)
    if r.random() < 0.5:
        return f"Si $f(x)={f}$, calcula $f({v})$.", f"$f({v})={ro(R(m * v + n))}$"
    y0 = nz(r, -12, 12) if d != "A" else sp.Rational(nz(r, -9, 9), 2)
    x0 = (y0 - n) / m
    if d == "B" and sp.Rational(x0).q != 1:
        return None
    return f"Si $f(x)={f}$, ¿cuál es la preimagen de ${R(y0)}$?", f"$x={ro(R(x0))}$"


def g_af_lineal(d, r):
    if d == "B":
        a_, k = nz(r, -6, 6), nz(r, -7, 7)
        return (f"$f$ es una función lineal y $f({a_})={a_ * k}$. Determina $f(x)$.", f"$m={k}$: ${ro(f'f(x)={P(k * X)}')}$")
    if d == "M":
        a_, k = nz(r, -6, 6), sp.Rational(nz(r, -7, 7), r.choice([2, 3, 4]))
        v = nz(r, -8, 8)
        return (f"$f$ es lineal y $f({a_})={R(a_ * k)}$. Calcula $f({v})$.", f"$f(x)={P(k * X)}$; $f({v})={ro(R(k * v))}$")
    pr = r.choice([650, 750, 800, 900, 1050])
    l_ = r.randint(5, 12)
    q_ = r.randint(13, 40)
    return (f"El costo de la bencina es proporcional a los litros cargados: ${l_}$ L cuestan ${PES(pr * l_)}$. Escribe la función lineal del costo y calcula cuántos litros se cargan con ${PES(pr * q_)}$.",
            f"$C(x)={num(pr)}x$; se cargan $\\ro{{{q_}}}$ L.")


def g_af_const(d, r):
    c_ = nz(r, -12, 12)
    if d == "B":
        v = nz(r, -9, 9)
        return f"Si $f(x)={c_}$, calcula $f({v})$ y $f(0)$.", f"$f({v})={ro(c_)}$ y $f(0)={ro(c_)}$"
    if d == "M":
        x1, x2 = r.sample(range(-8, 9), 2)
        return (f"Una función afín pasa por ${pt(x1, c_)}$ y ${pt(x2, c_)}$. Determina su pendiente y su expresión.",
                f"$m={ro(0)}$; ${ro(f'f(x)={c_}')}$ (función constante).")
    h = nz(r, -9, 9)
    b_ = nz(r, -9, 9)
    return (f"Determina $k$ para que $f(x)=({P(SYM['k'] - h)})x{'+' if b_ > 0 else '-'}{abs(b_)}$ sea una función constante, y escribe la función.",
            f"$k={ro(h)}$; $f(x)={ro(b_)}$")


def g_af_puntos(d, r):
    if d == "B":
        m, n = nz(r, -6, 6), nz(r, -9, 9)
        x1 = nz(r, -5, 5)
        return (f"Pendiente $m={m}$ y pasa por $(0,{n})$.", f"${ro(f'f(x)={P(m * X + n)}')}$")
    if d == "M":
        m, n = nz(r, -5, 5), nz(r, -9, 9)
    else:
        m, n = sp.Rational(nz(r, -7, 7), r.choice([2, 3, 4])), sp.Rational(nz(r, -9, 9), r.choice([1, 2]))
    x1, x2 = r.sample(range(-6, 7), 2)
    if d == "A" and (m * x1 + n).q > 2:
        return None
    return (f"Pasa por ${pt(x1, m * x1 + n)}$ y ${pt(x2, m * x2 + n)}$.",
            f"$m={R(m)}$; ${ro(f'f(x)={P(m * X + n)}')}$")


CTX_AFIN = [("Un taxi cobra", "fijos más", "por kilómetro", "km", "un viaje de", "cuántos kilómetros se recorrieron"),
            ("Un gasfíter cobra", "por la visita más", "por hora de trabajo", "h", "un trabajo de", "cuántas horas trabajó"),
            ("Un plan de celular cuesta", "al mes más", "por cada GB adicional", "GB", "un mes con", "cuántos GB adicionales se usaron"),
            ("Un gimnasio cobra", "de matrícula más", "por cada clase", "clases", "un mes con", "cuántas clases se tomaron")]


def g_af_prob(d, r):
    c0, c1, c2, u, c3, c4 = r.choice(CTX_AFIN)
    fijo, km = r.choice([(500, 800), (400, 750), (650, 900), (300, 700), (5000, 1500), (8000, 2500), (3000, 1200)])
    if d == "B":
        k = r.randint(2, 15)
        return (f"{c0} ${PES(fijo)}$ {c1} ${PES(km)}$ {c2}. Escribe la función del costo y calcula el costo de {c3} ${k}$ {u}.",
                f"$C(x)={num(km)}x+{num(fijo)}$; $C({k})={ro(PES(km * k + fijo))}$")
    if d == "M":
        k = r.randint(5, 25)
        return (f"{c0} ${PES(fijo)}$ {c1} ${PES(km)}$ {c2}. Si se pagaron ${PES(km * k + fijo)}$, ¿{c4}?",
                f"${num(km)}x+{num(fijo)}={num(km * k + fijo)}$: $\\ro{{{k}}}$ {u}.")
    v0, dv = r.choice([(120, 4), (200, 5), (90, 3), (150, 6)])
    t = v0 // dv
    return (f"Un estanque tiene ${v0}$ L y se vacía a ${dv}$ L por minuto. Escribe la función del volumen $V(t)$, indica su dominio y en cuántos minutos queda vacío.",
            f"$V(t)={v0}-{dv}t$, $0\\le t\\le{t}$; se vacía en $\\ro{{{t}}}$ minutos.")


def esp_8b_afin():
    return [
        S("01", "Pendiente y coeficiente de posición", "representacion",
          "Identifica la pendiente $m$ y el coeficiente de posición $n$.", g_af_mn, 2, 2),
        S("02", "Intersecciones con los ejes", "practica", "Calcula los puntos de intersección con los ejes coordenados.", g_af_ejes, 1, 1),
        S("03", "Creciente, decreciente o constante", "practica", "Responde usando el signo de la pendiente.", g_af_crec, 1, 1, "Argumentar"),
        S("04", "Imagen y preimagen en funciones afines", "practica", "Calcula la imagen o la preimagen pedida.", g_af_img, 2, 2),
        S("05", "Función lineal", "practica", "Usa que la función lineal es $f(x)=mx$.", g_af_lineal, 1, 1),
        S("06", "Función constante", "practica", "Responde usando que la función constante es $f(x)=n$.", g_af_const, 1, 1),
        S("07", "Función afín a partir de datos", "practica", "Determina la función afín $f(x)=mx+n$.", g_af_puntos, 2, 2),
        S("08", "Problemas con funciones afines", "problema_rutinario", "Modela con una función afín y responde.", g_af_prob, 1, 1, "Modelar"),
    ]


# ============================================================================ 8° ECUACIONES
def g_ec_ent(d, r):
    s = nz(r, -10, 10, ())
    if d == "B":
        a_, b_ = nz(r, 2, 9), nz(r, -15, 15)
        return f"${P(a_ * X + b_)}={a_ * s + b_}$", f"$x={ro(s)}$"
    if d == "M":
        a_, c_ = r.sample([v for v in range(-9, 10) if v != 0], 2)
        b_ = nz(r, -15, 15)
        dd = (a_ - c_) * s + b_
        return f"${P(a_ * X + b_)}={P(c_ * X + dd)}$", f"$x={ro(s)}$"
    a_, c_, e_ = nz(r, -9, 9), nz(r, -9, 9), nz(r, -9, 9)
    b_, f_ = nz(r, -15, 15), nz(r, -15, 15)
    if a_ + c_ - e_ == 0:
        return None
    g_ = (a_ + c_ - e_) * s + b_ - f_
    return f"${J(P(a_ * X + b_), P(c_ * X))}={J(P(e_ * X), str(f_), str(g_))}$", f"$x={ro(s)}$"


def g_ec_par(d, r):
    s = nz(r, -9, 9, ())
    if d == "B":
        k, a_ = nz(r, 2, 7), nz(r, -9, 9)
        return f"${k}({P(X + a_)})={k * (s + a_)}$", f"$x={ro(s)}$"
    if d == "M":
        k1, k2 = nz(r, 2, 6), nz(r, 2, 6)
        a_, b_ = nz(r, -9, 9), nz(r, -9, 9)
        if k1 == k2:
            return None
        rhs = k1 * (s + a_) - k2 * (s + b_)
        return f"${k1}({P(X + a_)})-{k2}({P(X + b_)})={rhs}$", f"$x={ro(s)}$"
    k1, a_, b_, c_ = nz(r, 2, 5), nz(r, -6, 6), nz(r, 2, 5), nz(r, -6, 6)
    lhs = k1 * (X - (b_ * X + c_))
    rhs_c = nz(r, -5, 5)
    co = sp.expand(lhs).coeff(X, 1) - rhs_c
    if co == 0:
        return None
    k0 = sp.expand(lhs).subs(X, 0)
    rhs_n = co * s + k0
    return f"${k1}[x-({P(b_ * X + c_)})]={P(rhs_c * X + rhs_n)}$", f"$x={ro(s)}$"


def g_ec_frac(d, r):
    if d == "B":
        a_, s = r.choice([2, 3, 4, 5, 6]), nz(r, -6, 6)
        b_ = nz(r, -9, 9)
        return f"$\\dfrac{{x}}{{{a_}}}{'+' if b_ > 0 else '-'}{abs(b_)}={s + b_}$", f"$x={ro(a_ * s)}$"
    if d == "M":
        a_, b_ = r.sample([2, 3, 4, 5, 6], 2)
        L = sp.ilcm(a_, b_)
        s = L * nz(r, -4, 4)
        c_ = sp.Rational(s, a_) + sp.Rational(s, b_)
        return f"$\\dfrac{{x}}{{{a_}}}+\\dfrac{{x}}{{{b_}}}={R(c_)}$", f"$x={ro(s)}$"
    a_, b_ = r.sample([2, 3, 4, 5, 6], 2)
    p_, q_ = nz(r, -6, 6), nz(r, -6, 6)
    s = sp.Symbol("x")
    e_ = nz(r, -4, 4)
    lhs = (s + p_) / a_ - (s - q_) / b_
    co = sp.Rational(1, a_) - sp.Rational(1, b_)
    sol = sp.solve(sp.Eq(lhs, e_), s)[0]
    return (f"$\\dfrac{{{P(X + p_)}}}{{{a_}}}-\\dfrac{{{P(X - q_)}}}{{{b_}}}={e_}$", f"$x={ro(R(sol))}$")


FORMULAS = [
    ("P=2a+2b", "a", "a=\\dfrac{P-2b}{2}", "M"), ("A=b\\cdot h", "h", "h=\\dfrac{A}{b}", "B"),
    ("v=\\dfrac{d}{t}", "d", "d=v\\cdot t", "B"), ("F=m\\cdot a", "m", "m=\\dfrac{F}{a}", "B"),
    ("A=\\dfrac{b\\cdot h}{2}", "b", "b=\\dfrac{2A}{h}", "M"), ("y=mx+n", "x", "x=\\dfrac{y-n}{m}", "M"),
    ("A=\\dfrac{(B+b)h}{2}", "h", "h=\\dfrac{2A}{B+b}", "A"), ("A=\\dfrac{(B+b)h}{2}", "B", "B=\\dfrac{2A}{h}-b", "A"),
    ("C=\\dfrac{5(F-32)}{9}", "F", "F=\\dfrac{9C}{5}+32", "A"), ("V=\\pi r^2h", "h", "h=\\dfrac{V}{\\pi r^2}", "M"),
    ("E=m\\cdot g\\cdot h", "h", "h=\\dfrac{E}{m\\cdot g}", "M"), ("P=\\dfrac{W}{t}", "t", "t=\\dfrac{W}{P}", "M"),
    ("v_f=v_0+at", "t", "t=\\dfrac{v_f-v_0}{a}", "A"), ("I=C\\cdot i\\cdot t", "i", "i=\\dfrac{I}{C\\cdot t}", "M"),
    ("ax+b=c", "x", "x=\\dfrac{c-b}{a}", "B"), ("ax-b=cx", "x", "x=\\dfrac{b}{a-c}", "A"),
    ("a(x+b)=c", "x", "x=\\dfrac{c}{a}-b", "A"), ("\\dfrac{x}{a}+b=c", "x", "x=a(c-b)", "M"),
    ("x+a=b", "x", "x=b-a", "B"), ("ax=b+c", "x", "x=\\dfrac{b+c}{a}", "B"),
]


def g_ec_lit(d, r):
    ops = [f for f in FORMULAS if f[3] == d]
    f, v, sol, _ = r.choice(ops)
    return f"En ${f}$, despeja ${v}$.", f"${ro(sol)}$"


def g_ec_prob(d, r):
    if d == "B":
        n = r.randint(5, 40)
        k = r.choice([2, 3])
        return (f"La suma de {'dos' if k == 2 else 'tres'} números consecutivos es ${k * n + (1 if k == 2 else 3)}$. ¿Cuáles son?",
                "Son " + ", ".join(f"$\\ro{{{n + i}}}$" for i in range(k)) + ".")
    if d == "M":
        a_ = r.randint(4, 15)
        if r.random() < 0.5:
            h = r.randint(2, 4)
            return (f"Un padre tiene {h} veces la edad de su hija. Si entre ambos suman ${(h + 1) * a_}$ años, ¿qué edad tiene cada uno?",
                    f"$x+{h}x={(h + 1) * a_}$: hija $\\ro{{{a_}}}$ años, padre $\\ro{{{h * a_}}}$ años.")
        e_ = r.randint(2, 12)
        return (f"El largo de un rectángulo excede en ${e_}$ cm a su ancho y su perímetro es ${4 * a_ + 2 * e_}$ cm. Calcula sus dimensiones.",
                f"$2x+2(x+{e_})={4 * a_ + 2 * e_}$: ancho $\\ro{{{a_}}}$ cm, largo $\\ro{{{a_ + e_}}}$ cm.")
    if r.random() < 0.5:
        a_, b_ = r.randint(6, 16), r.randint(3, 5)
        return (f"Una madre tiene hoy ${b_ * a_}$ años y su hijo ${a_}$. ¿Dentro de cuántos años la edad de la madre será el doble de la del hijo?",
                f"${b_ * a_}+x=2({a_}+x)$: $x={ro((b_ - 2) * a_)}$ años.")
    n = r.randint(3, 30)
    k = r.choice([2, 3])
    tot = 2 * n + 2 * (n + 1) * 0 + (n + 1) * k
    return (f"Si al doble de un número se le suma el {MULT[k]} de su sucesor se obtiene ${2 * n + k * (n + 1)}$. ¿Cuál es el número?",
            f"$2x+{k}(x+1)={2 * n + k * (n + 1)}$: $x={ro(n)}$.")


def esp_8b_ecu():
    return [
        S("01", "Ecuaciones con coeficientes enteros", "practica", "Resuelve cada ecuación y comprueba la solución.", g_ec_ent, 2, 3),
        S("02", "Ecuaciones con paréntesis", "practica", "Elimina los paréntesis, resuelve y comprueba.", g_ec_par, 1, 3),
        S("03", "Ecuaciones con fracciones", "practica", "Multiplica por el m.c.m. de los denominadores y resuelve.", g_ec_frac, 2, 3),
        S("04", "Despeje en fórmulas", "practica", "Despeja la letra indicada (las demás letras se tratan como constantes).", g_ec_lit, 2, 2),
        S("05", "Problemas con ecuaciones", "problema_rutinario", "Plantea una ecuación, resuélvela y responde.", g_ec_prob, 1, 1, "Modelar"),
    ]


# ============================================================================ 8° RELACIONES Y FUNCIONES
def conj(xs):
    return "\\{" + ",".join(map(str, xs)) + "\\}"


def pares(ps):
    return "\\{" + ",".join(f"({a_},{b_})" for a_, b_ in ps) + "\\}"


def g_rel_dom(d, r):
    if d == "B":
        ps = sorted({(r.randint(1, 9), r.randint(1, 9)) for _ in range(4)})
        dom = sorted({p_[0] for p_ in ps})
        rec = sorted({p_[1] for p_ in ps})
        return f"$R={pares(ps)}$. Determina el dominio y el recorrido.", f"$\\text{{Dom}}={ro(conj(dom))}$; $\\text{{Rec}}={ro(conj(rec))}$"
    A = sorted(r.sample(range(-3, 6), 4))
    m, n = nz(r, -3, 3), nz(r, -5, 5)
    if d == "M":
        ps = [(a_, m * a_ + n) for a_ in A]
        return (f"Sea $A={conj(A)}$ y la relación $R=\\{{(x,y)\\in A\\times\\mathbb{{Z}}: y={P(m * X + n)}\\}}$. Escribe $R$ por extensión y su recorrido.",
                f"$R={ro(pares(ps))}$; $\\text{{Rec}}={ro(conj(sorted({p_[1] for p_ in ps})))}$")
    B = sorted(r.sample(range(-5, 10), 6))
    ps = [(a_, b_) for a_ in A for b_ in B if b_ == m * a_ + n]
    if not ps:
        return None
    return (f"Sean $A={conj(A)}$ y $B={conj(B)}$. Escribe por extensión $R=\\{{(x,y)\\in A\\times B: y={P(m * X + n)}\\}}$ e indica dominio y recorrido.",
            f"$R={ro(pares(ps))}$; Dom $={conj(sorted({p_[0] for p_ in ps}))}$, Rec $={conj(sorted({p_[1] for p_ in ps}))}$")


def g_cart(d, r):
    if d == "B":
        A, B = sorted(r.sample(range(1, 8), 2)), sorted(r.sample(range(1, 8), 2))
        ps = [(a_, b_) for a_ in A for b_ in B]
        return f"$A={conj(A)}$, $B={conj(B)}$. Escribe $A\\times B$.", f"${ro(pares(ps))}$"
    if d == "M":
        na, nb = r.randint(2, 7), r.randint(2, 7)
        A = sorted(r.sample(range(1, 15), na))
        B = sorted(r.sample(range(1, 15), nb))
        return f"$A={conj(A)}$ y $B={conj(B)}$. ¿Cuántos elementos tiene $A\\times B$? ¿Y $B\\times B$?", f"$\\ro{{{na * nb}}}$ y $\\ro{{{nb * nb}}}$"
    A, B = sorted(r.sample(range(1, 9), 3)), sorted(r.sample(range(1, 9), 3))
    ps = [(a_, b_) for a_ in A for b_ in B if a_ < b_]
    return (f"$A={conj(A)}$, $B={conj(B)}$. Escribe los pares de $A\\times B$ cuya primera componente es menor que la segunda.",
            f"${ro(pares(ps))}$ (${len(ps)}$ {'pares' if len(ps) > 1 else 'par'})" if ps else ro("Ninguno") + " (conjunto vacío)")


def g_fun_img(d, r):
    if d == "B":
        m, n = nz(r, -5, 5), nz(r, -9, 9)
        f = m * X + n
    elif d == "M":
        a_, c_ = nz(r, -3, 3), nz(r, -9, 9)
        f = a_ * X ** 2 + c_
    else:
        a_, b_, c_ = nz(r, -2, 2), nz(r, -5, 5), nz(r, -6, 6)
        f = a_ * X ** 2 + b_ * X + c_
    if d != "A" and r.random() < 0.5:
        v = nz(r, -5, 5)
        return f"$f(x)={P(f)}$; calcula la imagen de ${v}$.", f"$f({v})={ro(f.subs(X, v))}$"
    if d == "B":
        x0 = nz(r, -8, 8)
        return f"$f(x)={P(f)}$; calcula la preimagen de ${f.subs(X, x0)}$.", f"$x={ro(x0)}$"
    x0 = nz(r, -5, 5)
    y0 = f.subs(X, x0)
    sols = sorted(sp.solve(sp.Eq(f, y0), X))
    if any(not s_.is_integer for s_ in sols):
        return None
    return (f"$f(x)={P(f)}$; calcula todas las preimágenes de ${y0}$.",
            " y ".join(f"$x={ro(s_)}$" for s_ in sols))


def g_es_funcion(d, r):
    A = sorted(r.sample(range(1, 9), 4))
    if d == "B":
        ps = [(a_, r.randint(1, 9)) for a_ in A]
        rep = r.random() < 0.5
        if rep:
            ps.append((r.choice(A), r.randint(10, 15)))
        ps.sort()
        return (f"Considera $A={conj(A)}$ y $R={pares(ps)}$. ¿Es $R$ una función de $A$ en $\\mathbb{{N}}$? Justifica.",
                (ro("No") + ": un elemento de $A$ tiene dos imágenes.") if rep else (ro("Sí") + ": cada elemento de $A$ tiene exactamente una imagen."))
    if d == "M":
        ps = [(a_, r.randint(1, 9)) for a_ in A]
        falta = r.random() < 0.5
        if falta:
            ps.pop(r.randrange(4))
        return (f"Considera $A={conj(A)}$ y $R={pares(ps)}$. ¿Es $R$ una función de $A$ en $\\mathbb{{N}}$? Justifica.",
                (ro("No") + ": hay un elemento de $A$ sin imagen.") if falta else (ro("Sí") + ": cada elemento de $A$ tiene exactamente una imagen."))
    v = r.randint(3, 9)
    tipo = r.choice(["y^2=x", "y=x^2", "y<x", "y=2x"])
    A = [1, 4, v * v] if tipo == "y^2=x" else sorted(r.sample(range(1, 6), 3))
    B = sorted({-1, -2, 1, 2, v, -v} | set(range(0, 5)))
    if tipo == "y^2=x":
        return (f"$R=\\{{(x,y): {tipo}\\}}$ con $x\\in{conj(A)}$ e $y\\in\\mathbb{{Z}}$. ¿Es función? Justifica.",
                ro("No") + f": por ejemplo, $x=4$ se relaciona con $y=2$ y con $y=-2$.")
    if tipo == "y<x":
        return (f"$R=\\{{(x,y): y<x\\}}$ con $x\\in{conj(A)}$ e $y\\in\\mathbb{{N}}$. ¿Es función? Justifica.",
                ro("No") + f": $x={max(A)}$ se relaciona con varios valores de $y$ (por ejemplo $1$ y $2$).") if max(A) > 2 else None
    return (f"$R=\\{{(x,y): {tipo}\\}}$ con $x\\in{conj(A)}$ e $y\\in\\mathbb{{Z}}$. ¿Es función? Justifica.",
            ro("Sí") + ": cada $x$ tiene una única imagen.")


def g_fun_eval(d, r):
    if d == "B":
        m, n = nz(r, -6, 6), nz(r, -9, 9)
        f = m * X + n
        a_, b_ = r.sample(range(-5, 6), 2)
        return f"Si $f(x)={P(f)}$, calcula $f({a_})+f({b_})$.", f"${f.subs(X, a_)}+({f.subs(X, b_)})={ro(f.subs(X, a_) + f.subs(X, b_))}$"
    if d == "M":
        a_, c_ = nz(r, -3, 3), nz(r, -9, 9)
        f = a_ * X ** 2 + c_
        v, w = nz(r, -4, 4), nz(r, 2, 3)
        return (f"Si $f(x)={P(f)}$, calcula $f({v})-{w}\\cdot f(0)$.", f"${f.subs(X, v)}-{w}\\cdot({c_})={ro(f.subs(X, v) - w * c_)}$")
    m, n = nz(r, -5, 5), nz(r, -9, 9)
    f = m * X + n
    a_ = SYM["a"]
    k = r.choice([2, 3])
    return (f"Si $f(x)={P(f)}$, expresa $f({k}a)$ y $f(a+1)$ en términos de $a$.",
            f"$f({k}a)={ro(P(f.subs(X, k * a_)))}$; $f(a+1)={ro(P(sp.expand(f.subs(X, a_ + 1))))}$")


def g_fun_tabla(d, r):
    if d == "B":
        m, n = nz(r, -4, 4), nz(r, -6, 6)
        f = m * X + n
    elif d == "M":
        f = nz(r, -2, 2) * X ** 2 + nz(r, -5, 5)
    else:
        m, n = nz(r, 1, 6), nz(r, -9, 9)
        xs = sorted(r.sample(range(-3, 5), 4))
        ys = [m * v + n for v in xs]
        return (f"La tabla muestra una función afín: $x$: ${',\\ '.join(map(str, xs))}$; $f(x)$: ${',\\ '.join(map(str, ys))}$. Escribe su regla.",
                f"${ro(f'f(x)={P(m * X + n)}')}$")
    xs = sorted(r.sample(range(-3, 4), 4))
    ys = [f.subs(X, v) for v in xs]
    return (f"Completa la tabla de $f(x)={P(f)}$ para $x={',\\ '.join(map(str, xs))}$ y escribe los pares ordenados.",
            "$" + ro(",\\ ".join(f"({a_},{b_})" for a_, b_ in zip(xs, ys))) + "$")


def esp_8b_fun():
    return [
        S("01", "Dominio y recorrido de relaciones", "practica", "Responde a partir de la relación dada.", g_rel_dom, 1, 1),
        S("02", "Producto cartesiano", "practica", "Trabaja con el producto cartesiano.", g_cart, 1, 1),
        S("03", "Imágenes y preimágenes", "practica", "Calcula lo que se pide.", g_fun_img, 2, 2),
        S("04", "¿Es función?", "practica", "Decide si la relación es función y justifica.", g_es_funcion, 1, 1, "Argumentar"),
        S("05", "Evaluación de funciones", "practica", "Evalúa y calcula.", g_fun_eval, 1, 1),
        S("06", "Tablas de funciones", "representacion", "Completa la tabla o escribe la regla de la función.", g_fun_tabla, 1, 1),
    ]


# ============================================================================ 8° INECUACIONES
def g_desig(d, r):
    a_, b_ = sorted(r.sample(range(-9, 10), 2))
    c_ = nz(r, 2, 9)
    if d == "B":
        op = r.choice([("+", f"a+{c_}", f"b+{c_}"), ("-", f"a-{c_}", f"b-{c_}"), ("*", f"{c_}a", f"{c_}b")])
        return f"Si $a<b$, completa con $<$ o $>$: ${op[1]}\\ \\square\\ {op[2]}$.", f"$\\ro{{{op[1]}<{op[2]}}}$"
    if d == "M":
        return (f"Si $a<b$, completa con $<$ o $>$: $-{c_}a\\ \\square\\ -{c_}b$.", f"$\\ro{{-{c_}a>-{c_}b}}$ (se invierte al multiplicar por un negativo).")
    return (f"Si $x<{a_}$, ¿qué desigualdad cumple $-{c_}x+{b_ + 20}$? Justifica.",
            f"$-{c_}x>{-c_ * a_}$, luego $\\ro{{-{c_}x+{b_ + 20}>{-c_ * a_ + b_ + 20}}}$.")


def g_interv(d, r):
    rel = r.choice(["<", "\\le", ">", "\\ge"])
    if d == "B":
        v = nz(r, -9, 9, ())
        return f"Escribe como intervalo: $x{rel}{v}$.", f"${ro(INTV(rel, v))}$"
    if d == "M":
        a_, b_ = sorted(r.sample(range(-9, 10), 2))
        l1, l2 = r.choice(["<", "\\le"]), r.choice(["<", "\\le"])
        izq = "\\left]" if l1 == "<" else "\\left["
        der = "\\right[" if l2 == "<" else "\\right]"
        return f"Escribe como intervalo: ${a_}{l1} x{l2} {b_}$.", f"${ro(f'{izq}{a_},{b_}{der}')}$"
    a_, b_ = sorted(r.sample(range(-9, 10), 2))
    return (f"Escribe como intervalo los $x$ que cumplen a la vez $x>{a_}$ y $x\\le{b_}$, y di cuántos números enteros contiene.",
            f"${ro(f'\\left]{a_},{b_}\\right]')}$; contiene $\\ro{{{b_ - a_}}}$ enteros.")


def _ineq_txt(lhs, rel, rhs):
    return f"${P(lhs)}{rel} {P(rhs)}$"


def _sol_ineq(a_, rel, v):
    rr = rel if a_ > 0 else INV_REL[rel]
    extra = "" if a_ > 0 else " (se invierte el signo)"
    return f"$\\ro{{x{rr}{R(v)}}}$, es decir, ${INTV(rr, v)}${extra}."


def g_ineq_ent(d, r):
    rel = r.choice(["<", "\\le", ">", "\\ge"])
    s = nz(r, -9, 9, ())
    if d == "B":
        a_, b_ = nz(r, 2, 9), nz(r, -12, 12)
        return _ineq_txt(a_ * X + b_, rel, a_ * s + b_), _sol_ineq(a_, rel, s)
    if d == "M":
        a_, c_ = r.sample([v for v in range(-9, 10) if v != 0], 2)
        b_ = nz(r, -12, 12)
        return _ineq_txt(a_ * X + b_, rel, c_ * X + (a_ - c_) * s + b_), _sol_ineq(a_ - c_, rel, s)
    k1, k2, a_, b_ = nz(r, 2, 5), nz(r, 2, 5), nz(r, -6, 6), nz(r, -6, 6)
    if k1 == k2:
        return None
    co = k1 - k2
    rhs = k1 * (s + a_) - k2 * (s + b_)
    return f"${k1}({P(X + a_)})-{k2}({P(X + b_)}){rel}{rhs}$", _sol_ineq(co, rel, s)


def g_ineq_frac(d, r):
    rel = r.choice(["<", "\\le", ">", "\\ge"])
    if d == "B":
        a_, s, b_ = r.choice([2, 3, 4, 5]), nz(r, -6, 6), nz(r, -9, 9)
        return f"$\\dfrac{{x}}{{{a_}}}{'+' if b_ > 0 else '-'}{abs(b_)}{rel}{s + b_}$", _sol_ineq(1, rel, a_ * s)
    if d == "M":
        a_, b_ = r.sample([2, 3, 4, 5, 6], 2)
        L = sp.ilcm(a_, b_)
        s = L * nz(r, -3, 3)
        c_ = sp.Rational(s, a_) - sp.Rational(s, b_)
        co = sp.Rational(1, a_) - sp.Rational(1, b_)
        return f"$\\dfrac{{x}}{{{a_}}}-\\dfrac{{x}}{{{b_}}}{rel}{R(c_)}$", _sol_ineq(co, rel, s)
    a_, b_ = r.sample([2, 3, 4, 5, 6], 2)
    p_, q_ = nz(r, -6, 6), nz(r, -6, 6)
    e_ = nz(r, -3, 3)
    co = sp.Rational(1, a_) + sp.Rational(1, b_)
    v = (e_ - sp.Rational(p_, a_) - sp.Rational(q_, b_)) / co
    return f"$\\dfrac{{{P(X + p_)}}}{{{a_}}}+\\dfrac{{{P(X + q_)}}}{{{b_}}}{rel}{e_}$", _sol_ineq(co, rel, v)


def g_ineq_prob(d, r):
    if d == "B":
        p_, m = r.choice([1500, 2000, 2500, 3000]), r.choice([10000, 15000, 20000])
        return (f"Con ${PES(m)}$, ¿cuántos libros de ${PES(p_)}$ se pueden comprar como máximo?",
                f"${num(p_)}x\\le{num(m)}$: $x\\le{R(sp.Rational(m, p_))}$, como máximo $\\ro{{{m // p_}}}$ libros.")
    if d == "M":
        f_, v = r.choice([(3000, 500), (5000, 800), (2000, 700), (4000, 900)])
        tope = r.randint(10, 30) * 1000
        k = (tope - f_) // v
        ctx = r.choice([("Un estacionamiento cobra", "por hora", "horas completas", "puede estacionar"),
                        ("Un arriendo de bicicletas cobra", "por hora", "horas completas", "puede arrendar"),
                        ("Una tienda en línea cobra", "de despacho y cada polera cuesta", "poleras", "puede comprar")])
        return (f"{ctx[0]} ${PES(f_)}$ {'fijos más' if ctx[1].startswith('por') else ''} ${PES(v)}$ {ctx[1]}. ¿Cuántas {ctx[2]} como máximo {ctx[3]} alguien que tiene ${PES(tope)}$?"
                if ctx[1].startswith('por') else
                f"{ctx[0]} ${PES(f_)}$ {ctx[1]} ${PES(v)}$. ¿Cuántas {ctx[2]} como máximo {ctx[3]} alguien que tiene ${PES(tope)}$?",
                f"${num(f_)}+{num(v)}x\\le{num(tope)}$: $x\\le{R(sp.Rational(tope - f_, v))}$; como máximo $\\ro{{{k}}}$ {ctx[2].split()[0]}.")
    n1, n2, n3 = r.randint(3, 6), r.randint(3, 6), r.randint(3, 6)
    meta = r.choice([Q(9, 2), Q(5), Q(11, 2), Q(4)])
    need = meta * 4 - (n1 + n2 + n3)
    if need > 7 or need < 1:
        return None
    return (f"Pedro tiene notas ${n1}{{,}}0$, ${n2}{{,}}0$ y ${n3}{{,}}0$. ¿Qué nota mínima necesita en la cuarta prueba para que su promedio sea al menos ${DEC(float(meta), 1)}$?",
            f"$\\dfrac{{{n1 + n2 + n3}+x}}{{4}}\\ge{DEC(float(meta), 1)}$: $x\\ge\\ro{{{DEC(float(need), 1)}}}$.")


def esp_8b_inec():
    return [
        S("01", "Propiedades de las desigualdades", "practica", "Aplica las propiedades de las desigualdades.", g_desig, 1, 1, "Argumentar"),
        S("02", "Desigualdades e intervalos", "representacion", "Cambia de una notación a otra.", g_interv, 2, 2),
        S("03", "Inecuaciones con coeficientes enteros", "practica", "Resuelve cada inecuación y escribe la solución como intervalo.", g_ineq_ent, 1, 1),
        S("04", "Inecuaciones con fracciones", "practica", "Multiplica por el m.c.m., resuelve y escribe la solución como intervalo.", g_ineq_frac, 1, 1),
        S("05", "Problemas con inecuaciones", "problema_rutinario", "Plantea una inecuación, resuélvela y responde.", g_ineq_prob, 1, 1, "Modelar"),
    ]


SPECS = {"7B-ALG-EXPR": esp_7b_expr, "7B-ALG-PROP": esp_7b_prop, "8B-ALG-AFIN": esp_8b_afin, "8B-ALG-ECU": esp_8b_ecu,
         "8B-ALG-FUN": esp_8b_fun, "8B-ALG-INEC": esp_8b_inec}
