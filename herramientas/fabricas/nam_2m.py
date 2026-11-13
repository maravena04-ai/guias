"""nam_2m.py · Generadores de la ampliación de Números para 2° medio."""
import math
from fractions import Fraction as Q

from algebra_ampliacion import S
from nam_util import (num, fr, dec, Z, DEC, DQ, M, MB, mcd, mcm, sqrt_simpl, raiz_tex)

CONJ = "$\\mathbb{N}$, $\\mathbb{Z}$, $\\mathbb{Q}$, $\\mathbb{I}$ o $\\mathbb{R}$"


def _per(q):
    return dec(q).replace(",", "{,}")


def _cuad(n):
    k = math.isqrt(n)
    return k * k == n


def R2(x, k=2):
    """Redondeo a k decimales con coma."""
    return DEC(round(x + 1e-12, k), k)


# ============================================================================ 2° REALES
def _clasif(r, d):
    t = r.randint(0, 5)
    if t == 0:
        k = r.randint(2, 15)
        return f"\\sqrt{{{k * k}}}", "\\mathbb{N},\\mathbb{Z},\\mathbb{Q},\\mathbb{R}"
    if t == 1:
        n = r.randint(2, 50)
        if _cuad(n):
            return None
        return f"\\sqrt{{{n}}}", "\\mathbb{I},\\mathbb{R}"
    if t == 2:
        k = r.randint(1, 20)
        return f"-{k}", "\\mathbb{Z},\\mathbb{Q},\\mathbb{R}"
    if t == 3:
        q = Q(r.randint(1, 20), r.choice([3, 7, 9, 11]))
        if q.denominator == 1:
            return None
        return _per(q), "\\mathbb{Q},\\mathbb{R}"
    if t == 4:
        k = r.randint(2, 6)
        return f"-\\sqrt{{{k * k}}}", "\\mathbb{Z},\\mathbb{Q},\\mathbb{R}"
    n = r.randint(2, 30)
    if _cuad(n):
        return None
    return f"{r.randint(1, 9)}+\\sqrt{{{n}}}", "\\mathbb{I},\\mathbb{R}"


def g_re_conj(d, r):
    if d == "B":
        x = _clasif(r, d)
        return None if x is None else (M(x[0]), M(x[1]))
    if d == "M":
        v = [_clasif(r, d) for _ in range(3)]
        if None in v:
            return None
        return ("Indica a qué conjuntos pertenece cada número: " + ",\\ ".join(M(x[0]) for x in v) + ".",
                "; ".join(f"${x[0]}$: ${x[1]}$" for x in v))
    af = r.choice([("Todo número natural es entero.", "V"), ("Todo número entero es natural.", "F: $-3\\in\\mathbb{Z}$ y no es natural."),
                   ("Todo decimal periódico es racional.", "V: se puede escribir como fracción."),
                   ("$\\mathbb{Q}\\cap\\mathbb{I}=\\varnothing$", "V: ningún número es racional e irracional a la vez."),
                   ("Todo número real es racional.", "F: $\\sqrt{2}$ es real y no es racional."),
                   ("$\\mathbb{Z}\\subset\\mathbb{Q}$", "V: cada entero $k$ se escribe $\\dfrac{k}{1}$.")])
    return af


def g_re_dec(d, r):
    if d == "B":
        q = Q(r.randint(1, 99), r.choice([4, 5, 8, 20, 25, 50]))
        if q.denominator == 1:
            return None
        return f"Escribe ${fr(q)}$ como decimal.", M(DQ(q))
    q = Q(r.randint(1, 60), r.choice([3, 6, 9, 11, 12, 15, 18, 22]))
    if q.denominator in (1, 2, 4, 5):
        return None
    if d == "M":
        return f"Escribe ${_per(q)}$ como fracción irreductible.", M(fr(q))
    return (f"¿Es ${_per(q)}$ un número racional? Justifica escribiéndolo como fracción.",
            f"Sí: ${_per(q)}={fr(q)}$, cociente de dos enteros.")


def g_re_irr(d, r):
    if d == "B":
        n = r.randint(2, 99)
        return (f"¿$\\sqrt{{{n}}}$ es racional o irracional?",
                (f"Racional: $\\sqrt{{{n}}}={math.isqrt(n)}$." if _cuad(n) else f"Irracional: ${n}$ no es cuadrado perfecto."))
    if d == "M":
        a_, b_ = r.randint(1, 12), r.randint(2, 12)
        if mcd(a_, b_) != 1:
            return None
        return (f"¿$\\sqrt{{\\dfrac{{{a_ * a_}}}{{{b_ * b_}}}}}$ es racional o irracional?",
                f"Racional: es $\\dfrac{{{a_}}}{{{b_}}}$.")
    x = r.choice([("0{,}121121112\\ldots", "irracional: la cantidad de unos crece, no hay período"),
                  ("0{,}\\overline{12}", "racional: es periódico, $\\dfrac{4}{33}$"),
                  ("\\pi", "irracional: su desarrollo decimal es infinito y no periódico"), ("\\dfrac{22}{7}", "racional: es una fracción (solo aproxima a $\\pi$)"),
                  ("\\sqrt{0{,}36}", "racional: es $0{,}6$"), ("\\sqrt{0{,}4}", "irracional: $0{,}4=\\dfrac{2}{5}$ no es cuadrado de un racional"),
                  ("1{,}010010001\\ldots", "irracional: no tiene período"), ("\\sqrt[3]{27}", "racional: es $3$")])
    return f"¿${x[0]}$ es racional o irracional? Justifica.", x[1].capitalize() + "."


def g_re_sqrt2(d, r):
    if d == "B":
        n = r.choice([2, 3, 5, 6, 7])
        k = math.isqrt(n)
        return (f"¿Existe un número natural cuyo cuadrado sea ${n}$? Justifica con ${k}^2$ y ${k + 1}^2$.",
                f"No: ${k}^2={k * k}<{n}<{(k + 1) ** 2}={k + 1}^2$ y no hay naturales entre ${k}$ y ${k + 1}$.")
    if d == "M":
        a_, b_ = r.randint(2, 9), r.randint(2, 9)
        return (f"Si $\\sqrt{{2}}=\\dfrac{{{a_}}}{{{b_}}}$, entonces ${a_}^2=2\\cdot{b_}^2$. Comprueba que esto no se cumple.",
                f"${a_ * a_}\\neq{2 * b_ * b_}$: no se cumple.")
    return ("Si $a^2=2b^2$ con $a$ y $b$ enteros, ¿por qué $a$ debe ser par?",
            "Porque $a^2$ es par ($2b^2$) y el cuadrado de un impar es impar; por lo tanto $a$ es par.")


def g_re_aprox(d, r):
    n = r.randint(2, 99)
    if _cuad(n):
        return None
    x = math.sqrt(n)
    if d == "B":
        return MB(f"\\sqrt{{{n}}}"), M(R2(x, 2))
    if d == "M":
        return (f"Aproxima $\\sqrt{{{n}}}$ a la décima por truncamiento y por redondeo.",
                f"Truncamiento ${DEC(math.floor(x * 10) / 10, 1)}$; redondeo ${R2(x, 1)}$.")
    k = r.choice([2, 3])
    c = r.choice([("\\pi", math.pi), ("\\sqrt{2}+\\sqrt{3}", math.sqrt(2) + math.sqrt(3)),
                  ("2\\sqrt{5}", 2 * math.sqrt(5)), ("\\dfrac{1+\\sqrt{5}}{2}", (1 + math.sqrt(5)) / 2)])
    return MB(c[0]) + (" (a la centésima)" if k == 2 else " (a la milésima)"), M(R2(c[1], k))


def g_re_interv(d, r):
    n = r.randint(2, 120)
    if _cuad(n):
        return None
    x = math.sqrt(n)
    k = math.floor(x)
    if d == "B":
        return MB(f"\\sqrt{{{n}}}"), M(f"{k}<\\sqrt{{{n}}}<{k + 1}")
    t = math.floor(x * 10)
    if d == "M":
        return (f"Encierra $\\sqrt{{{n}}}$ entre dos décimas consecutivas.", M(f"{DEC(t / 10, 1)}<\\sqrt{{{n}}}<{DEC((t + 1) / 10, 1)}"))
    c = math.floor(x * 100)
    return (f"Encierra $\\sqrt{{{n}}}$ entre dos centésimas consecutivas y comprueba elevando al cuadrado.",
            M(f"{DEC(c / 100, 2)}^2={DEC((c / 100) ** 2, 4)}<{n}<{DEC(((c + 1) / 100) ** 2, 4)}={DEC((c + 1) / 100, 2)}^2"))


def g_re_recta(d, r):
    pares = [(p, q) for p in range(1, 7) for q in range(p, 7)]
    p, q = r.choice(pares)
    n = p * p + q * q
    if _cuad(n):
        return None
    if d == "B":
        return (f"¿Qué segmento se obtiene como hipotenusa de un triángulo rectángulo de catetos ${p}$ y ${q}$?",
                M(f"\\sqrt{{{p}^2+{q}^2}}=\\sqrt{{{n}}}"))
    if d == "M":
        return (f"Construye $\\sqrt{{{n}}}$ con regla y compás. ¿Qué catetos usas?", f"Catetos ${p}$ y ${q}$: ${p}^2+{q}^2={n}$.")
    return (f"Para ubicar $\\sqrt{{{n}}}$ en la recta, ¿desde qué punto se traza el arco y entre qué enteros cae?",
            f"Desde $0$, con radio la hipotenusa de catetos ${p}$ y ${q}$; cae entre ${math.isqrt(n)}$ y ${math.isqrt(n) + 1}$.")


def g_re_espiral(d, r):
    n = r.randint(2, 15)
    if d == "B":
        return (f"En la espiral de raíces, ¿cuánto mide la hipotenusa del triángulo cuyos catetos son $\\sqrt{{{n}}}$ y $1$?",
                M(f"\\sqrt{{{n}+1}}=\\sqrt{{{n + 1}}}") if not _cuad(n + 1) else M(f"\\sqrt{{{n + 1}}}={math.isqrt(n + 1)}"))
    if d == "M":
        return (f"¿En qué triángulo de la espiral de raíces (empezando con catetos $1$ y $1$) aparece $\\sqrt{{{n + 1}}}$ como "
                "hipotenusa?", f"En el triángulo ${n}$.")
    k = r.randint(2, 4)
    return (f"¿Cuántos de los primeros ${k * k + r.randint(1, 4)}$ triángulos de la espiral tienen hipotenusa racional?",
            None)


def g_re_espiral2(d, r):
    m = r.randint(8, 30)
    rac = [n for n in range(2, m + 2) if _cuad(n)]
    if d != "A":
        return g_re_espiral(d, r)
    return (f"En la espiral de raíces, las hipotenusas de los primeros ${m}$ triángulos son $\\sqrt{{2}},\\sqrt{{3}},\\dots,"
            f"\\sqrt{{{m + 1}}}$. ¿Cuántas son racionales?", f"${len(rac)}$: " + ", ".join(f"$\\sqrt{{{n}}}={math.isqrt(n)}$" for n in rac) + ".")


def g_re_orden(d, r):
    n = r.choice([2, 3, 5, 6, 7, 8, 10, 11])
    x = math.sqrt(n)
    items = [(x, f"\\sqrt{{{n}}}")]
    q = Q(math.floor(x * 10), 10)
    items.append((float(q), DQ(q)))
    q2 = Q(math.floor(x * 10) * 9 + r.randint(0, 8), 90)
    items.append((float(q2), _per(q2) if q2.denominator % 3 == 0 else DQ(q2)))
    if d != "B":
        f = Q(math.floor(x * 4) * 2 + 1, 8) if d == "M" else Q(round(x * 7), 7)
        items.append((float(f), fr(f)))
    if len({round(v, 9) for v, _ in items}) < len(items):
        return None
    r.shuffle(items)
    return ("Ordena de menor a mayor: " + ",\\ ".join(f"${t}$" for _, t in items) + ".",
            M("<".join(t for _, t in sorted(items))))


def g_re_dens(d, r):
    a_, b_ = sorted(r.sample(range(2, 50), 2))
    if _cuad(a_) or _cuad(b_):
        return None
    if d == "B":
        m = round((math.sqrt(a_) + math.sqrt(b_)) / 2, 1)
        if not math.sqrt(a_) < m < math.sqrt(b_):
            return None
        return (f"Escribe un número racional entre $\\sqrt{{{a_}}}$ y $\\sqrt{{{b_}}}$.", f"Por ejemplo ${DEC(m, 1)}$.")
    if d == "M":
        p, q = Q(r.randint(1, 9), 10), Q(r.randint(11, 20), 10)
        return (f"Escribe un número irracional entre ${DQ(p)}$ y ${DQ(q)}$.",
                f"Por ejemplo $\\sqrt{{{DQ(((p + q) / 2) ** 2)}}}$ o ${DQ(p)}1010010001\\ldots$")
    return (f"¿Cuántos números reales hay entre $\\sqrt{{{a_}}}$ y $\\sqrt{{{b_}}}$? Justifica.",
            "Infinitos: entre dos reales distintos siempre hay otro, por ejemplo su promedio.")


def g_re_claus(d, r):
    n = r.choice([2, 3, 5, 6, 7])
    if d == "B":
        k = r.randint(2, 6)
        return MB(f"\\sqrt{{{n}}}\\cdot\\sqrt{{{n * k * k}}}"), M(f"{n * k}\\in\\mathbb{{Q}}")
    if d == "M":
        a_ = r.randint(1, 6)
        return MB(f"({a_}+\\sqrt{{{n}}})({a_}-\\sqrt{{{n}}})"), M(f"{a_ * a_ - n}\\in\\mathbb{{Q}}")
    af = r.choice([("La suma de dos irracionales siempre es irracional.", f"F: $\\sqrt{{{n}}}+(-\\sqrt{{{n}}})=0$."),
                   ("Racional por irracional (distinto de cero) es irracional.", "V."),
                   ("El cociente de dos irracionales puede ser racional.", f"V: $\\dfrac{{\\sqrt{{{n * 4}}}}}{{\\sqrt{{{n}}}}}=2$."),
                   ("El cuadrado de un irracional siempre es irracional.", f"F: $(\\sqrt{{{n}}})^2={n}$.")])
    return af


def g_re_error(d, r):
    n = r.choice([2, 3, 5, 6, 7, 10])
    x = math.sqrt(n)
    if d == "B":
        a1 = round(x, 1)
        return (f"Error absoluto al usar $\\sqrt{{{n}}}\\approx{DEC(a1, 1)}$.", M(f"\\approx{DEC(abs(x - a1), 3)}"))
    if d == "M":
        a2 = round(x, 2)
        return (f"Error absoluto al usar $\\sqrt{{{n}}}\\approx{DEC(a2, 2)}$.", M(f"\\approx{DEC(abs(x - a2), 4)}"))
    rr = r.randint(2, 10)
    v = 3.14 * rr * rr
    return (f"Calcula el área de un círculo de radio ${rr}$ cm usando $\\pi\\approx3{{,}}14$ y su error absoluto.",
            f"${DEC(v, 2)}$ cm$^2$; error $\\approx{DEC(abs(math.pi * rr * rr - v), 3)}$")


def g_re_prob(d, r):
    if d == "B":
        k = r.randint(2, 9)
        n = r.choice([2, 3, 5])
        return (f"Un cuadrado tiene área ${k * k * n}$ m$^2$. ¿Su lado es racional? Aproxímalo a la centésima.",
                f"${raiz_tex(k, n)}\\approx{R2(k * math.sqrt(n))}$ m, irracional.")
    if d == "M":
        l = r.randint(2, 12)
        return (f"Un cuadrado tiene lado ${l}$ cm. ¿Su diagonal es racional? Calcúlala y aproxímala a la décima.",
                f"${l}\\sqrt{{2}}\\approx{R2(l * math.sqrt(2), 1)}$ cm, irracional.")
    p, q = r.randint(1, 8), r.randint(1, 8)
    n = p * p + q * q
    s = "racional" if _cuad(n) else "irracional"
    return (f"Un triángulo rectángulo tiene catetos ${p}$ cm y ${q}$ cm. ¿La hipotenusa es racional o irracional?",
            M(f"\\sqrt{{{n}}}" + (f"={math.isqrt(n)}" if _cuad(n) else f"\\approx{R2(math.sqrt(n))}")) + f" cm: {s}.")


def real2m():
    return [
        S("01", "Conjuntos numéricos", "practica", f"Indica a qué conjuntos numéricos ({CONJ}) pertenece cada número, "
          "o si la afirmación es verdadera (V) o falsa (F).", g_re_conj, 1, 1),
        S("02", "Decimales y racionales", "practica", "Escribe el número en la forma que se pide o responde.", g_re_dec, 2, 2),
        S("03", "Números irracionales", "practica", "Indica si el número es racional o irracional y justifica.", g_re_irr, 1, 1),
        S("04", "La irracionalidad de la raíz de 2", "practica", "Responde la pregunta y justifica.", g_re_sqrt2, 1, 1),
        S("05", "Aproximación de irracionales", "practica", "Aproxima el número como se indica.", g_re_aprox, 2, 2),
        S("06", "Intervalos encajados", "practica", "Encierra el número como se indica.", g_re_interv, 1, 1),
        S("07", "Ubicación en la recta", "representacion", "Responde usando el teorema de Pitágoras.", g_re_recta, 1, 1),
        S("08", "Espiral de raíces", "representacion", "Responde sobre la espiral de raíces (de Teodoro).", g_re_espiral2, 1, 1),
        S("09", "Orden de reales", "practica", "Ordena los números de menor a mayor.", g_re_orden, 1, 1),
        S("10", "Densidad", "practica", "Escribe un número del tipo que se pide o responde.", g_re_dens, 1, 1),
        S("11", "Operaciones y clausura", "practica", "Calcula e indica si el resultado es racional o irracional, o "
          "indica si es verdadero (V) o falso (F) y justifica.", g_re_claus, 1, 1),
        S("12", "Aproximaciones y error", "practica", "Calcula lo que se pide y su error absoluto.", g_re_error, 1, 1),
        S("13", "Problemas con reales", "problema_rutinario", "Resuelve el problema y responde con una oración completa.",
          g_re_prob, 1, 1),
    ]


# ============================================================================ 2° RAÍCES ENÉSIMAS
def g_rz_calc(d, r):
    if d == "B":
        n, b = r.choice([(3, r.randint(2, 6)), (4, r.randint(2, 4)), (5, 2), (3, 10)])
        return MB(f"\\sqrt[{n}]{{{num(b ** n)}}}"), M(str(b))
    if d == "M":
        n, b = r.choice([(3, r.randint(2, 6)), (5, r.randint(2, 3))])
        return MB(f"\\sqrt[{n}]{{-{num(b ** n)}}}"), M(f"-{b}")
    n = r.choice([2, 4, 6])
    b = r.randint(2, 4)
    idx = "" if n == 2 else f"[{n}]"
    return (f"¿Existe $\\sqrt{idx}{{-{b ** n}}}$ en los números reales? Explica.",
            f"No: ningún real elevado a ${n}$ (par) da un número negativo.")


def g_rz_pot(d, r):
    n, k = r.choice([2, 3, 4]), r.randint(2, 4)
    b = r.randint(2, 5)
    if d == "B":
        return MB(f"\\sqrt[{n}]{{{b}^{{{n * k}}}}}" if n > 2 else f"\\sqrt{{{b}^{{{n * k}}}}}"), M(f"{b}^{{{k}}}={num(b ** k)}")
    if d == "M":
        v = r.choice("axyz")
        return MB(f"\\sqrt[{n}]{{{v}^{{{n * k}}}}}" if n > 2 else f"\\sqrt{{{v}^{{{n * k}}}}}"), M(f"{v}^{{{k}}}")
    v = r.choice("ab")
    e = n * k + r.randint(1, n - 1)
    q, s_ = divmod(e, n)
    idx = f"[{n}]" if n > 2 else ""
    return MB(f"\\sqrt{idx}{{{v}^{{{e}}}}}"), M(f"{v}^{{{q}}}\\sqrt{idx}{{{v}^{{{s_}}}}}" if s_ > 1 else f"{v}^{{{q}}}\\sqrt{idx}{{{v}}}")


def g_rz_mul(d, r):
    n = r.choice([2, 3])
    idx = "" if n == 2 else "[3]"
    if d == "B":
        k = r.randint(2, 6)
        x = r.choice([2, 3, 5])
        a_ = x
        b_ = (k ** n) * x ** (n - 1) if n == 2 else x ** 2 * k ** 3
        return MB(f"\\sqrt{idx}{{{a_}}}\\cdot\\sqrt{idx}{{{b_}}}"), M(num(x * k))
    if d == "M":
        a_, b_ = r.randint(2, 15), r.randint(2, 15)
        pa, pb = sqrt_simpl(a_ * b_)
        if a_ == b_ or pb == a_ * b_:
            return None
        return MB(f"\\sqrt{{{a_}}}\\cdot\\sqrt{{{b_}}}"), M(f"\\sqrt{{{a_ * b_}}}={raiz_tex(pa, pb)}")
    a_, b_, c_ = r.randint(2, 6), r.randint(2, 10), r.randint(2, 10)
    pa, pb = sqrt_simpl(b_ * c_)
    if pa == 1:
        return None
    return MB(f"{a_}\\sqrt{{{b_}}}\\cdot\\sqrt{{{c_}}}"), M(raiz_tex(a_ * pa, pb))


def g_rz_div(d, r):
    if d == "B":
        x, k = r.choice([2, 3, 5, 6]), r.randint(2, 9)
        return MB(f"\\dfrac{{\\sqrt{{{x * k * k}}}}}{{\\sqrt{{{x}}}}}"), M(str(k))
    if d == "M":
        x, k = r.choice([2, 3, 4, 5]), r.randint(2, 5)
        return MB(f"\\dfrac{{\\sqrt[3]{{{x * k ** 3}}}}}{{\\sqrt[3]{{{x}}}}}"), M(str(k))
    a_, b_ = r.randint(2, 9), r.randint(2, 9)
    x = r.choice([2, 3, 5])
    k = r.randint(2, 4)
    v = Q(a_ * k, b_)
    return MB(f"\\dfrac{{{a_}\\sqrt{{{x * k * k}}}}}{{{b_}\\sqrt{{{x}}}}}"), M(fr(v))


def g_rz_simpl(d, r):
    if d == "B":
        k, x = r.randint(2, 6), r.choice([2, 3, 5, 6, 7])
        return MB(f"\\sqrt{{{k * k * x}}}"), M(raiz_tex(k, x))
    if d == "M":
        k, x = r.randint(2, 4), r.choice([2, 3, 5, 6])
        return MB(f"\\sqrt[3]{{{k ** 3 * x}}}"), M(f"{k}\\sqrt[3]{{{x}}}")
    k, x, c = r.randint(2, 5), r.choice([2, 3, 5, 6, 7]), r.randint(2, 5)
    return MB(f"{c}\\sqrt{{{k * k * x}}}"), M(raiz_tex(c * k, x))


def g_rz_intro(d, r):
    k, x = r.randint(2, 6), r.choice([2, 3, 5, 6, 7])
    if d == "B":
        return MB(raiz_tex(k, x)), M(f"\\sqrt{{{k * k * x}}}")
    if d == "M":
        k = r.randint(2, 4)
        return MB(f"{k}\\sqrt[3]{{{x}}}"), M(f"\\sqrt[3]{{{k ** 3 * x}}}")
    k2, x2 = r.randint(2, 6), r.choice([2, 3, 5, 6, 7])
    v1, v2 = k * k * x, k2 * k2 * x2
    if v1 == v2:
        return None
    s = "<" if v1 < v2 else ">"
    return (f"Compara introduciendo los factores en la raíz: ${raiz_tex(k, x)}\\ \\square\\ {raiz_tex(k2, x2)}$",
            M(f"\\sqrt{{{v1}}}{s}\\sqrt{{{v2}}}"))


def g_rz_suma(d, r):
    x = r.choice([2, 3, 5, 6, 7])
    if d == "B":
        p, q = r.randint(2, 9), r.randint(1, 9)
        op = r.choice(["+", "-"])
        return MB(f"{p}\\sqrt{{{x}}}{op}{q}\\sqrt{{{x}}}"), M(raiz_tex(p + q if op == "+" else p - q, x) if (p - q if op == "-" else 1) != 0 else "0")
    k1, k2 = r.randint(2, 5), r.randint(2, 5)
    if d == "M":
        return MB(f"\\sqrt{{{k1 * k1 * x}}}+\\sqrt{{{k2 * k2 * x}}}"), M(raiz_tex(k1 + k2, x))
    k3 = r.randint(1, 4)
    c = k1 + 2 * k2 - k3
    return MB(f"\\sqrt{{{k1 * k1 * x}}}+2\\sqrt{{{k2 * k2 * x}}}-{k3}\\sqrt{{{x}}}"), M(raiz_tex(c, x) if c else "0")


def g_rz_prod(d, r):
    x = r.choice([2, 3, 5, 6, 7])
    if d == "B":
        k = r.randint(1, 6)
        return MB(f"\\sqrt{{{x}}}\\left(\\sqrt{{{x}}}+{k}\\right)"), M(f"{x}+{raiz_tex(k, x)}")
    if d == "M":
        a_ = r.randint(1, 6)
        return MB(f"\\left({a_}+\\sqrt{{{x}}}\\right)\\left({a_}-\\sqrt{{{x}}}\\right)"), M(num(a_ * a_ - x))
    a_ = r.randint(1, 5)
    return MB(f"\\left({a_}+\\sqrt{{{x}}}\\right)^2"), M(f"{a_ * a_ + x}+{raiz_tex(2 * a_, x)}")


def g_rz_dist(d, r):
    b = r.choice([2, 3, 5])
    m, n = r.choice([(2, 3), (2, 4), (3, 4), (2, 6), (3, 6)])
    l = mcm(m, n)
    if d == "B":
        k = r.randint(2, 3)
        inner = f"\\sqrt{{{b}}}" if k == 2 else f"\\sqrt[{k}]{{{b}}}"
        return MB(f"\\sqrt{{{inner}}}"), M(f"\\sqrt[{2 * k}]{{{b}}}")
    if d == "M":
        e = l // m + l // n
        return MB(f"{'\\sqrt' if m == 2 else '\\sqrt[' + str(m) + ']'}{{{b}}}\\cdot\\sqrt[{n}]{{{b}}}"), M(f"\\sqrt[{l}]{{{b}^{{{e}}}}}")
    e = l // m - l // n
    if e <= 0:
        m, n = n, m
        e = l // m - l // n
    return (MB(f"\\dfrac{{{'\\sqrt' if m == 2 else '\\sqrt[' + str(m) + ']'}{{{b}}}}}{{\\sqrt[{n}]{{{b}}}}}"),
            M(f"\\sqrt[{l}]{{{b}^{{{e}}}}}" if e > 1 else f"\\sqrt[{l}]{{{b}}}"))


def g_rz_rac(d, r):
    x = r.choice([2, 3, 5, 6, 7, 10])
    if d == "B":
        k = r.randint(1, 4) * x if r.random() < 0.6 else r.randint(1, 9)
        v = Q(k, x)
        return MB(f"\\dfrac{{{k}}}{{\\sqrt{{{x}}}}}"), M(raiz_tex(v.numerator, x) if v.denominator == 1 else f"\\dfrac{{{raiz_tex(v.numerator, x)}}}{{{v.denominator}}}")
    if d == "M":
        k, c = r.randint(1, 9), r.randint(2, 5)
        v = Q(k, c * x)
        num_ = raiz_tex(v.numerator, x)
        return MB(f"\\dfrac{{{k}}}{{{c}\\sqrt{{{x}}}}}"), M(f"\\dfrac{{{num_}}}{{{v.denominator}}}" if v.denominator != 1 else num_)
    k = r.randint(1, 6)
    return MB(f"\\dfrac{{{k}}}{{\\sqrt[3]{{{x}}}}}"), M(f"\\dfrac{{{k}\\sqrt[3]{{{x * x}}}}}{{{x}}}" if mcd(k, x) == 1 else
                                                       (f"{fr(Q(k, x))}\\sqrt[3]{{{x * x}}}" if Q(k, x).denominator != 1 else f"{k // x}\\sqrt[3]{{{x * x}}}"))


def g_rz_conj(d, r):
    x = r.choice([2, 3, 5, 6, 7])
    a_ = r.randint(1, 4)
    den = a_ * a_ - x
    if den == 0:
        return None
    if d == "B":
        s = r.choice(["+", "-"])
        num_ = r.randint(1, 9) * abs(den) if r.random() < 0.5 else den
        k = Q(num_, den)
        if k.denominator != 1:
            return None
        k = int(k)
        cs = "-" if s == "+" else "+"
        res = f"{k}\\left({a_}{cs}\\sqrt{{{x}}}\\right)" if k not in (1, -1) else (f"{a_}{cs}\\sqrt{{{x}}}" if k == 1 else f"-{a_}{'+' if cs == '-' else '-'}\\sqrt{{{x}}}")
        return MB(f"\\dfrac{{{num_}}}{{{a_}{s}\\sqrt{{{x}}}}}"), M(res)
    y = r.choice([v for v in (2, 3, 5, 6, 7) if v != x])
    if d == "M":
        return MB(f"\\dfrac{{1}}{{\\sqrt{{{x}}}+\\sqrt{{{y}}}}}"), M(f"\\dfrac{{\\sqrt{{{x}}}-\\sqrt{{{y}}}}}{{{x - y}}}" if x - y != 1 else f"\\sqrt{{{x}}}-\\sqrt{{{y}}}")
    if x - a_ * a_ in (0, 1, -1):
        return None
    return (MB(f"\\dfrac{{\\sqrt{{{x}}}}}{{\\sqrt{{{x}}}-{a_}}}"), M(f"\\dfrac{{{x}+{raiz_tex(a_, x)}}}{{{x - a_ * a_}}}"))


def g_rz_est(d, r):
    x = r.choice([2, 3, 5, 6, 7])
    if d == "B":
        k = r.randint(1, 5)
        return MB(f"\\sqrt{{{x}}}+{k}"), M(f"\\approx{R2(math.sqrt(x) + k)}")
    if d == "M":
        k, c = r.randint(2, 5), r.randint(1, 9)
        return MB(f"\\sqrt{{{k * k * x}}}-{c}"), M(f"{raiz_tex(k, x)}-{c}\\approx{R2(k * math.sqrt(x) - c)}")
    a_, b_ = r.randint(2, 5), r.choice([v for v in (2, 3, 5, 6, 7) if v != x])
    return MB(f"{a_}\\sqrt{{{x}}}-\\sqrt{{{b_}}}"), M(f"\\approx{R2(a_ * math.sqrt(x) - math.sqrt(b_))}")


def g_rz_prob(d, r):
    k, x = r.randint(2, 6), r.choice([2, 3, 5, 6, 7])
    if d == "B":
        return (f"Un cuadrado tiene área ${k * k * x}$ cm$^2$. Expresa su lado con la raíz simplificada.", M(raiz_tex(k, x)) + " cm")
    if d == "M":
        l = r.randint(2, 10)
        return (f"Calcula la diagonal de un cuadrado de lado ${l}$ cm, en forma simplificada.",
                M(f"\\sqrt{{{2 * l * l}}}={raiz_tex(l, 2)}") + " cm")
    l = 2 * r.randint(1, 6)
    return (f"Calcula la altura de un triángulo equilátero de lado ${l}$ cm, en forma simplificada.",
            M(f"\\sqrt{{{l}^2-{l // 2}^2}}=\\sqrt{{{l * l - l * l // 4}}}={raiz_tex(l // 2, 3)}") + " cm")


def raiz2m():
    return [
        S("01", "Raíces enésimas", "practica", "Calcula la raíz si existe en los números reales; si no existe, explica por qué.",
          g_rz_calc, 3, 3),
        S("02", "Raíz de una potencia", "practica", "Calcula o simplifica la raíz de la potencia (considera las letras "
          "positivas).", g_rz_pot, 3, 3),
        S("03", "Producto de raíces", "practica", "Calcula el producto de las raíces y simplifica el resultado.", g_rz_mul, 2, 2),
        S("04", "Cociente de raíces", "practica", "Calcula el cociente de las raíces y simplifica el resultado.", g_rz_div, 2, 2),
        S("05", "Simplificación de raíces", "practica", "Simplifica la raíz extrayendo los factores que se pueda.", g_rz_simpl, 3, 3),
        S("06", "Introducción de factores", "practica", "Introduce el factor dentro de la raíz o compara, según se pida.",
          g_rz_intro, 2, 2),
        S("07", "Adición y sustracción de raíces", "practica", "Reduce la expresión sumando o restando raíces semejantes.",
          g_rz_suma, 2, 2),
        S("08", "Productos con raíces", "practica", "Desarrolla el producto y reduce la expresión.", g_rz_prod, 2, 2),
        S("09", "Raíz de una raíz", "practica", "Escribe la expresión como una sola raíz.", g_rz_dist, 2, 2),
        S("10", "Racionalización", "practica", "Racionaliza el denominador y simplifica el resultado.", g_rz_rac, 3, 3),
        S("11", "Racionalización con binomios", "practica", "Racionaliza el denominador multiplicando por el conjugado y "
          "simplifica el resultado.", g_rz_conj, 2, 2),
        S("12", "Estimación con raíces", "practica", "Simplifica la expresión si se puede y aproxima su valor a la centésima.",
          g_rz_est, 2, 2),
        S("13", "Problemas con raíces", "problema_rutinario", "Resuelve el problema geométrico y expresa el resultado "
          "exacto con raíces simplificadas y su unidad.", g_rz_prob, 1, 1),
    ]


# ============================================================================ 2° POTENCIAS DE EXPONENTE RACIONAL
def _pr(r, d):
    n = r.choice([2, 3])
    b = r.randint(2, 5 if n == 3 else 9)
    return n, b


def g_pq_raiz(d, r):
    n, b = _pr(r, d)
    if d == "B":
        return MB(f"\\sqrt[{n}]{{{num(b ** n)}}}" if n > 2 else f"\\sqrt{{{b ** n}}}"), M(str(b))
    q = Q(r.randint(1, 5), r.randint(2, 5))
    if q.denominator == 1:
        return None
    if d == "M":
        return MB(f"\\sqrt[3]{{-\\dfrac{{{q.numerator ** 3}}}{{{q.denominator ** 3}}}}}"), M(f"-{fr(q)}")
    x = Q(r.randint(1, 9), 10)
    return MB(f"\\sqrt[3]{{{DQ(x ** 3)}}}"), M(DQ(x))


def g_pq_unit(d, r):
    n, b = _pr(r, d)
    if d == "B":
        return MB(f"{num(b ** n)}^{{\\frac{{1}}{{{n}}}}}"), M(str(b))
    if d == "M":
        q = Q(r.randint(1, 5), r.randint(2, 6))
        if q.denominator == 1:
            return None
        return MB(f"\\left(\\dfrac{{{q.numerator ** n}}}{{{q.denominator ** n}}}\\right)^{{\\frac{{1}}{{{n}}}}}"), M(fr(q))
    return (f"Explica por qué ${b ** n}^{{\\frac{{1}}{{{n}}}}}={b}$ usando la potencia de una potencia.",
            f"$\\left({b ** n}^{{\\frac{{1}}{{{n}}}}}\\right)^{{{n}}}={b ** n}^{{1}}={b ** n}$, y el número positivo que elevado a ${n}$ da "
            f"${b ** n}$ es ${b}$.")


def g_pq_rac(d, r):
    n = r.choice([2, 3])
    b, m = r.randint(2, 5), r.randint(2, 3)
    if m == n:
        return None
    if d == "B":
        return MB(f"{num(b ** n)}^{{\\frac{{{m}}}{{{n}}}}}"), M(num(b ** m))
    q = Q(r.randint(1, 4), r.randint(2, 5))
    if q.denominator == 1:
        return None
    if d == "M":
        return MB(f"\\left(\\dfrac{{{q.numerator ** n}}}{{{q.denominator ** n}}}\\right)^{{\\frac{{{m}}}{{{n}}}}}"), M(fr(q ** m))
    x = Q(r.randint(1, 9), 10)
    return MB(f"\\left({DQ(x ** 2)}\\right)^{{\\frac{{3}}{{2}}}}"), M(DQ(x ** 3))


def g_pq_neg(d, r):
    n = r.choice([2, 3])
    b, m = r.randint(2, 5), r.choice([1, 2])
    if m == n:
        return None
    if d == "B":
        return MB(f"{num(b ** n)}^{{-\\frac{{{m}}}{{{n}}}}}"), M(fr(Q(1, b ** m)))
    q = Q(r.randint(1, 4), r.randint(2, 5))
    if q.denominator == 1:
        return None
    return MB(f"\\left(\\dfrac{{{q.numerator ** n}}}{{{q.denominator ** n}}}\\right)^{{-\\frac{{{m}}}{{{n}}}}}"), M(fr(q ** -m))


def g_pq_rp(d, r):
    n, m = r.choice([(3, 1), (3, 2), (4, 3), (5, 2), (7, 3), (5, 4)])
    if d == "B":
        b = r.choice([2, 3, 5, 7])
        return MB(f"\\sqrt[{n}]{{{b}^{{{m}}}}}" if m > 1 else f"\\sqrt[{n}]{{{b}}}"), M(f"{b}^{{\\frac{{{m}}}{{{n}}}}}")
    v = r.choice("abxy")
    if d == "M":
        return MB(f"\\sqrt[{n}]{{{v}^{{{m}}}}}"), M(f"{v}^{{\\frac{{{m}}}{{{n}}}}}")
    return MB(f"\\dfrac{{1}}{{\\sqrt[{n}]{{{v}^{{{m}}}}}}}"), M(f"{v}^{{-\\frac{{{m}}}{{{n}}}}}")


def g_pq_pr(d, r):
    n, m = r.choice([(3, 2), (4, 3), (5, 2), (4, 1), (3, 1), (6, 5)])
    b = r.choice([2, 3, 5, 7])
    if d == "B":
        return MB(f"{b}^{{\\frac{{{m}}}{{{n}}}}}"), M(f"\\sqrt[{n}]{{{b}^{{{m}}}}}" if m > 1 else f"\\sqrt[{n}]{{{b}}}")
    if d == "M":
        k = r.randint(2, 3)
        return MB(f"{b}^{{\\frac{{{m * k}}}{{{n * k}}}}}"), M(f"{b}^{{\\frac{{{m}}}{{{n}}}}}=\\sqrt[{n}]{{{b}^{{{m}}}}}" if m > 1 else f"\\sqrt[{n}]{{{b}}}")
    v = r.choice("axy")
    return MB(f"{v}^{{-\\frac{{{m}}}{{{n}}}}}"), M(f"\\dfrac{{1}}{{\\sqrt[{n}]{{{v}^{{{m}}}}}}}" if m > 1 else f"\\dfrac{{1}}{{\\sqrt[{n}]{{{v}}}}}")


def _qf(q):
    q = Q(q)
    if q.denominator == 1:
        return str(q.numerator)
    s = "-" if q < 0 else ""
    return f"{s}\\frac{{{abs(q.numerator)}}}{{{q.denominator}}}"


def g_pq_prop(d, r):
    p, q = Q(r.randint(1, 5), r.randint(2, 6)), Q(r.randint(1, 5), r.randint(2, 6))
    v = r.choice("axy")
    if d == "B":
        b = r.choice([2, 3, 5, 7])
        s = p + q
        if s.denominator != 1 or p.denominator == 1:
            return None
        return MB(f"{b}^{{{_qf(p)}}}\\cdot {b}^{{{_qf(q)}}}"), M(f"{b}^{{{_qf(s)}}}={num(b ** int(s))}")
    if d == "M":
        op = r.choice(["\\cdot", ":"])
        s = p + q if op == "\\cdot" else p - q
        return MB(f"{v}^{{{_qf(p)}}}{op} {v}^{{{_qf(q)}}}"), M(f"{v}^{{{_qf(s)}}}" if s != 0 else "1")
    m, n = r.randint(1, 3), r.choice([3, 4, 6])
    k = r.choice([2, 3, 6])
    s = Q(m, n) + Q(1, k)
    return MB(f"\\sqrt[{n}]{{{v}^{{{m}}}}}\\cdot\\sqrt[{k}]{{{v}}}"), M(f"{v}^{{{_qf(s)}}}" if s != 1 else v)


def g_pq_pp(d, r):
    if d == "B":
        n = r.choice([2, 3])
        b = r.randint(2, 4)
        k = r.randint(2, 3)
        return MB(f"\\left({b ** (n * k)}^{{\\frac{{1}}{{{n}}}}}\\right)^{{\\frac{{1}}{{{k}}}}}"), M(str(b))
    if d == "M":
        m, n, k = r.randint(1, 3), r.choice([2, 3]), r.choice([2, 3])
        v = r.choice("axy")
        s = Q(m, n) / k
        return MB(f"\\left({v}^{{{_qf(Q(m, n))}}}\\right)^{{\\frac{{1}}{{{k}}}}}"), M(f"{v}^{{{_qf(s)}}}")
    n, k = r.choice([2, 3]), r.choice([2, 3])
    b = r.choice([2, 3])
    return MB(f"\\sqrt[{k}]{{\\sqrt[{n}]{{{b ** (n * k)}}}}}" if n > 2 else f"\\sqrt[{k}]{{\\sqrt{{{b ** (n * k)}}}}}"), M(str(b))


def g_pq_comp(d, r):
    if d == "B":
        b = r.randint(2, 40)
        k = math.isqrt(b)
        if k * k == b:
            return None
        return MB(f"{b}^{{\\frac{{1}}{{2}}}}"), M(f"{k}<{b}^{{\\frac{{1}}{{2}}}}<{k + 1}")
    if d == "M":
        b = r.randint(2, 120)
        k = round(b ** (1 / 3))
        while k ** 3 > b:
            k -= 1
        while (k + 1) ** 3 <= b:
            k += 1
        if k ** 3 == b:
            return None
        return MB(f"{b}^{{\\frac{{1}}{{3}}}}"), M(f"{k}<{b}^{{\\frac{{1}}{{3}}}}<{k + 1}")
    a_, b_ = r.randint(2, 9), r.randint(2, 9)
    v1, v2 = a_ ** 3, b_ ** 2
    if v1 == v2:
        return None
    big = f"{a_}^{{\\frac{{1}}{{2}}}}" if v1 > v2 else f"{b_}^{{\\frac{{1}}{{3}}}}"
    return (f"¿Qué es mayor, ${a_}^{{\\frac{{1}}{{2}}}}$ o ${b_}^{{\\frac{{1}}{{3}}}}$? (Eleva ambos a $6$.)",
            f"${a_}^3={v1}$ y ${b_}^2={v2}$: es mayor ${big}$.")


def g_pq_ec(d, r):
    if d == "B":
        k, n = r.randint(2, 12), 2
        return MB(f"x^{{\\frac{{1}}{{2}}}}={k}"), M(f"x={k * k}")
    if d == "M":
        k = r.randint(2, 5)
        return MB(f"x^{{\\frac{{1}}{{3}}}}={k}"), M(f"x={k ** 3}")
    k, m, n = r.randint(2, 4), r.choice([2, 3]), r.choice([2, 3])
    if m == n:
        return None
    v = k ** n
    return MB(f"x^{{\\frac{{{m}}}{{{n}}}}}={num(k ** m)}"), M(f"x={num(v)}")


def g_pq_prob(d, r):
    if d == "B":
        k = r.randint(2, 12)
        return (f"Un cubo tiene volumen ${num(k ** 3)}$ cm$^3$. ¿Cuánto mide su arista?", M(f"{num(k ** 3)}^{{\\frac{{1}}{{3}}}}={k}") + " cm")
    if d == "M":
        q = Q(r.randint(1, 9), r.randint(2, 5))
        if q.denominator == 1:
            return None
        return (f"Un cuadrado tiene área $\\dfrac{{{q.numerator ** 2}}}{{{q.denominator ** 2}}}$ m$^2$ y su lado es $A^{{\\frac{{1}}{{2}}}}$. "
                "¿Cuánto mide el lado?", M(fr(q)) + " m")
    b = r.choice([2, 3])
    v = [Q(1, 2), Q(1, 3), Q(2, 3), Q(3, 4), Q(1, 4)]
    r.shuffle(v)
    v = v[:4]
    return ("Ordena de menor a mayor: " + ",\\ ".join(f"${b}^{{{_qf(x)}}}$" for x in v) + ".",
            M("<".join(f"{b}^{{{_qf(x)}}}" for x in sorted(v))))


def pot2m():
    return [
        S("01", "Raíz enésima", "practica", "Calcula la raíz si existe en los números reales.", g_pq_raiz, 3, 3),
        S("02", "Exponente fraccionario unitario", "practica", "Calcula el valor de la potencia o explica.", g_pq_unit, 2, 2),
        S("03", "Exponente racional", "practica", "Calcula el valor de la potencia de exponente racional.", g_pq_rac, 3, 3),
        S("04", "Exponente racional negativo", "practica", "Calcula el valor de la potencia de exponente racional negativo.",
          g_pq_neg, 3, 3),
        S("05", "De raíz a potencia", "practica", "Escribe la raíz como potencia de exponente racional.", g_pq_rp, 3, 3),
        S("06", "De potencia a raíz", "practica", "Escribe la potencia como raíz, simplificando antes el exponente si se puede.",
          g_pq_pr, 3, 3),
        S("07", "Propiedades", "practica", "Reduce la expresión a una sola potencia o calcula su valor.", g_pq_prop, 2, 2),
        S("08", "Potencia de potencia", "practica", "Reduce la expresión y calcula su valor si es posible.", g_pq_pp, 2, 2),
        S("09", "Comparación", "practica", "Indica entre qué enteros consecutivos está la potencia, o compara.", g_pq_comp, 2, 2),
        S("10", "Ecuaciones", "practica", "Resuelve la ecuación y comprueba tu solución.", g_pq_ec, 3, 3),
        S("11", "Problemas", "problema_rutinario", "Resuelve el problema usando potencias de exponente racional y "
          "responde con una oración completa.", g_pq_prob, 1, 1),
    ]


# ============================================================================ 2° LOGARITMOS
POTS = [(2, n) for n in range(1, 11)] + [(3, n) for n in range(1, 7)] + [(4, n) for n in range(1, 6)] + \
       [(5, n) for n in range(1, 5)] + [(6, n) for n in range(1, 4)] + [(7, n) for n in range(1, 4)] + \
       [(10, n) for n in range(1, 7)]


def g_lg_rel(d, r):
    b, n = r.choice(POTS)
    if d == "B":
        return MB(f"{b}^{{{n}}}={num(b ** n)}"), M(f"\\log_{{{b}}} {num(b ** n)}={n}")
    if d == "M":
        return MB(f"\\log_{{{b}}} {num(b ** n)}={n}"), M(f"{b}^{{{n}}}={num(b ** n)}")
    return MB(f"{b}^{{-{n}}}=\\dfrac{{1}}{{{num(b ** n)}}}"), M(f"\\log_{{{b}}}\\dfrac{{1}}{{{num(b ** n)}}}=-{n}")


def g_lg_calc(d, r):
    b, n = r.choice(POTS)
    if d == "B":
        return MB(f"\\log_{{{b}}} {num(b ** n)}"), M(str(n))
    if d == "M":
        return MB(f"\\log_{{{b}}}\\dfrac{{1}}{{{num(b ** n)}}}"), M(f"-{n}")
    return MB(f"\\log_{{{b}}} {num(b ** n)}+\\log_{{{b}}} 1-\\log_{{{b}}} {b}"), M(str(n - 1))


def g_lg_frac(d, r):
    b = r.choice([2, 3, 5])
    if d == "B":
        k = r.choice([2, 3])
        return MB(f"\\log_{{{b ** k}}} {b}"), M(f"\\dfrac{{1}}{{{k}}}")
    if d == "M":
        m, n = r.randint(1, 4), r.choice([2, 3, 5])
        return MB(f"\\log_{{{b}}}\\sqrt[{n}]{{{b ** m}}}" if n > 2 else f"\\log_{{{b}}}\\sqrt{{{b ** m}}}"), M(fr(Q(m, n)))
    k1, k2 = r.choice([(2, 3), (3, 2), (2, 1), (3, 1)])
    return MB(f"\\log_{{{b ** k1}}} {b ** k2}"), M(fr(Q(k2, k1)))


def g_lg_exist(d, r):
    if d == "B":
        b = r.choice([2, 3, 5, 10])
        x = r.choice([0, -r.randint(1, 9)])
        return (f"¿Existe $\\log_{{{b}}}({num(x)})$? Explica.", f"No: ninguna potencia de ${b}$ da ${num(x)}$ (el argumento debe ser positivo).")
    if d == "M":
        b = r.choice([2, 3, 5, 7, 10])
        k = r.choice(["1", str(b)])
        return MB(f"\\log_{{{b}}} {k}"), M("0" if k == "1" else "1")
    b = r.choice([1, 0, -2, -3, -5, -10])
    neg = "Porque las potencias de una base negativa alternan de signo y no cubren todos los positivos."
    return (f"¿Por qué la base de un logaritmo no puede ser ${b}$?",
            {1: "Porque $1^x=1$ siempre: no se podría obtener otro número.", 0: "Porque $0^x$ es $0$ (o no está definido)."}.get(b, neg))


def g_lg_dec(d, r):
    if d == "B":
        n = r.randint(1, 6)
        return MB(f"\\log {num(10 ** n)}"), M(str(n))
    if d == "M":
        n = r.randint(2, 99999)
        k = len(str(n)) - 1
        if 10 ** k == n:
            return None
        return f"¿Entre qué enteros consecutivos está $\\log {num(n)}$?", M(f"{k}<\\log {num(n)}<{k + 1}")
    n = r.randint(1, 5)
    return MB(f"\\log 0{{,}}{'0' * (n - 1)}1"), M(f"-{n}")


def g_lg_prod(d, r):
    b = r.choice([2, 3, 5, 10])
    k = r.randint(2, 5)
    x = r.choice([d_ for d_ in range(2, 30) if (b ** k) % d_ == 0 and d_ not in (1, b ** k)] or [b])
    y = b ** k // x
    if d == "B":
        return MB(f"\\log_{{{b}}} {x}+\\log_{{{b}}} {y}"), M(f"\\log_{{{b}}} {b ** k}={k}")
    if d == "M":
        return (f"Escribe como suma de logaritmos: $\\log_{{{b}}}({x}\\cdot a)$", M(f"\\log_{{{b}}} {x}+\\log_{{{b}}} a"))
    k2 = r.randint(1, 3)
    return MB(f"\\log_{{{b}}} {x}+\\log_{{{b}}} {y}+\\log_{{{b}}} {b ** k2}"), M(str(k + k2))


def g_lg_coc(d, r):
    b = r.choice([2, 3, 4, 5])
    k = r.randint(1, 4)
    y = r.randint(2, 9)
    x = y * b ** k
    if d == "B":
        return MB(f"\\log_{{{b}}} {x}-\\log_{{{b}}} {y}"), M(str(k))
    if d == "M":
        return (f"Escribe como diferencia de logaritmos: $\\log_{{{b}}}\\dfrac{{a}}{{{y}}}$", M(f"\\log_{{{b}}} a-\\log_{{{b}}} {y}"))
    return MB(f"\\log_{{{b}}} {x}-\\log_{{{b}}} {y}+\\log_{{{b}}}\\dfrac{{1}}{{{b}}}"), M(str(k - 1))


def g_lg_pot(d, r):
    b, n = r.choice([(2, r.randint(2, 5)), (3, r.randint(2, 4)), (5, 2), (10, r.randint(1, 4))])
    k = r.randint(2, 5)
    if d == "B":
        return MB(f"\\log_{{{b}}} {num(b ** n)}^{{{k}}}"), M(str(n * k))
    if d == "M":
        m = r.choice([2, 3])
        return MB(f"\\log_{{{b}}}\\sqrt[{m}]{{{num(b ** n)}}}" if m > 2 else f"\\log_{{{b}}}\\sqrt{{{num(b ** n)}}}"), M(fr(Q(n, m)))
    return (f"Escribe con un solo coeficiente: $\\log_{{{b}}} a^{{{k}}}-\\log_{{{b}}}\\sqrt{{a}}$", M(f"{fr(Q(2 * k - 1, 2))}\\log_{{{b}}} a"))


def g_lg_comb(d, r):
    v = r.choice([("x^{2}y", "2\\log x+\\log y"), ("\\dfrac{x}{y^{3}}", "\\log x-3\\log y"), ("\\sqrt{x}\\,y", "\\dfrac{1}{2}\\log x+\\log y"),
                  ("\\dfrac{x^{2}}{\\sqrt{y}}", "2\\log x-\\dfrac{1}{2}\\log y"), ("x^{3}y^{2}", "3\\log x+2\\log y"),
                  ("\\dfrac{100x}{y}", "2+\\log x-\\log y"), ("10x^{2}", "1+2\\log x")])
    if d == "B":
        return MB(f"\\log\\left({v[0]}\\right)"), M(v[1])
    if d == "M":
        return MB(v[1]), M(f"\\log\\left({v[0]}\\right)")
    b = r.choice([2, 3])
    x, y = r.randint(2, 4), r.randint(1, 3)
    val = 2 * x - y
    return MB(f"2\\log_{{{b}}} {b ** x}-\\log_{{{b}}} {b ** y}"), M(str(val))


def g_lg_base(d, r):
    if d == "B":
        b, n = r.choice(POTS[:20])
        return MB(f"\\log_{{{b}}} \\square={n}"), M(num(b ** n))
    if d == "M":
        b, n = r.choice(POTS[:20])
        if n == 1:
            return None
        return MB(f"\\log_{{\\square}} {num(b ** n)}={n}"), M(str(b))
    x = r.choice([3, 5, 6, 7, 20, 30])
    b = r.choice([2, 3, 5])
    lg = {2: 0.301, 3: 0.477, 5: 0.699}
    lx = math.log10(x)
    return (f"Calcula $\\log_{{{b}}} {x}$ con el cambio de base, usando $\\log {x}\\approx{DEC(lx, 3)}$ y $\\log {b}\\approx{DEC(lg[b], 3)}$.",
            M(f"\\dfrac{{\\log {x}}}{{\\log {b}}}\\approx{R2(round(lx, 3) / lg[b])}"))


def g_lg_ec(d, r):
    b, n = r.choice(POTS)
    if d == "B":
        return MB(f"{b}^x={num(b ** n)}"), M(f"x={n}")
    if d == "M":
        k = r.randint(1, 9)
        return MB(f"\\log_{{{b}}}(x-{k})={n}"), M(f"x={num(b ** n + k)}")
    b2 = r.choice([2, 3])
    m = r.randint(1, 3)
    return MB(f"{b2}^{{x+{m}}}={num(b2 ** (n % 6 + m + 1))}"), M(f"x={n % 6 + 1}")


def g_lg_prob(d, r):
    if d == "B":
        n = r.randint(5, 12)
        return (f"Una colonia de bacterias se duplica cada hora. ¿Cuántas horas pasan para que $1$ bacteria llegue a ${num(2 ** n)}$?",
                M(f"\\log_2 {num(2 ** n)}={n}") + " horas")
    if d == "M":
        t, k = r.choice([4, 5, 6, 8]), r.choice([4, 8, 16, 32])
        return (f"Una inversión se duplica cada ${t}$ años. ¿En cuántos años se multiplica por ${k}$?",
                M(f"{t}\\cdot\\log_2 {k}={t * int(math.log2(k))}") + " años")
    p1, p2 = r.randint(1, 6), r.randint(7, 13)
    return (f"¿Cuántas veces más ácida es una solución de pH ${p1}$ que una de pH ${p2}$? ($\\mathrm{{pH}}=-\\log[\\mathrm{{H}}^+]$.)",
            M(f"10^{{{p2 - p1}}}={num(10 ** (p2 - p1))}") + " veces")


def log2m():
    return [
        S("01", "Potencias y logaritmos", "practica", "Si la igualdad está en forma exponencial, escríbela en forma "
          "logarítmica; si está en forma logarítmica, escríbela en forma exponencial.", g_lg_rel, 2, 2),
        S("02", "Cálculo de logaritmos", "practica", "Calcula el logaritmo aplicando su definición.", g_lg_calc, 3, 3),
        S("03", "Fracciones y raíces", "practica", "Calcula el logaritmo escribiendo el argumento como potencia de la base.",
          g_lg_frac, 3, 3),
        S("04", "Existencia y casos especiales", "practica", "Calcula o responde la pregunta y justifica.", g_lg_exist, 1, 1),
        S("05", "Logaritmo decimal", "practica", "Calcula el logaritmo decimal o indica entre qué enteros está.", g_lg_dec, 2, 2),
        S("06", "Logaritmo de un producto", "practica", "Calcula o escribe usando el logaritmo de un producto.", g_lg_prod, 2, 2),
        S("07", "Logaritmo de un cociente", "practica", "Calcula o escribe usando el logaritmo de un cociente.", g_lg_coc, 2, 2),
        S("08", "Logaritmo de una potencia", "practica", "Calcula el valor de la expresión usando las propiedades de los "
          "logaritmos.", g_lg_pot, 2, 2),
        S("09", "Propiedades combinadas", "practica", "Si es un solo logaritmo, desarróllalo; si son varios, escríbelos "
          "como uno solo, o calcula.", g_lg_comb, 2, 2),
        S("10", "Cambio de base", "practica", "Encuentra el número que falta o calcula con el cambio de base.", g_lg_base, 2, 2),
        S("11", "Ecuaciones", "practica", "Resuelve la ecuación y comprueba tu solución.", g_lg_ec, 3, 3),
        S("12", "Problemas con logaritmos", "problema_rutinario", "Resuelve el problema usando logaritmos y responde con "
          "una oración completa.", g_lg_prob, 1, 1),
    ]


SPECS = {"2M-NUM-REAL": real2m, "2M-NUM-RAIZ": raiz2m, "2M-NUM-POT": pot2m, "2M-NUM-LOG": log2m}
