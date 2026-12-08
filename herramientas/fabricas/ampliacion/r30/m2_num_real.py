"""Regla 30 · 2M-NUM-REAL (números reales, 2° medio)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math
from fractions import Fraction as F

from util import E, S, num

NO_CUAD = [n for n in range(2, 99) if int(math.isqrt(n)) ** 2 != n]
PRIMOS = [2, 3, 5, 7, 11, 13]


def sq(n, d=2):
    return num(round(math.sqrt(n), d))


def fr(q):
    q = F(q)
    if q.denominator == 1:
        return num(q.numerator)
    return f"{'-' if q < 0 else ''}\\dfrac{{{abs(q.numerator)}}}{{{q.denominator}}}"


def tipo_dec(q):
    """finita / periódica pura / periódica mixta, para una fracción irreducible."""
    d = F(q).denominator
    for p in (2, 5):
        while d % p == 0:
            d //= p
    if d == 1:
        return "finita"
    den = F(q).denominator
    return "periódica pura" if den % 2 and den % 5 else "periódica mixta"


def frac_rand(r, tipo=None):
    while True:
        b = r.choice([4, 5, 8, 20, 25, 40, 3, 7, 9, 11, 27, 33, 6, 12, 15, 18, 22, 30, 45])
        a = r.randint(1, b - 1)
        q = F(a, b)
        if q.denominator == b and (tipo is None or tipo_dec(q) == tipo):
            return q


# ================================================================== 02 expresión decimal
def e2_clasifica(r):
    qs = [frac_rand(r, t) for t in ("finita", "periódica pura", "periódica mixta")]
    r.shuffle(qs)
    sol = "; ".join(f"{'abc'[k]}) {tipo_dec(q)}" for k, q in enumerate(qs))
    return E("Indica si la expresión decimal de cada fracción es finita, periódica pura o periódica mixta, sin dividir.",
             f"a) ${fr(qs[0])}$ \\quad b) ${fr(qs[1])}$ \\quad c) ${fr(qs[2])}$",
             sol + ". Se mira el denominador: solo 2 y 5 da finita; sin 2 ni 5, periódica pura; con ambos tipos de factores, mixta.",
             "M", "Argumentar")


def e2_periodo(r):
    a = r.randint(1, 98)
    if a % 11 == 0:
        return None
    q = F(a, 99)
    return E("Escribe el decimal periódico como fracción irreducible.",
             f"$0{{,}}\\overline{{{a:02d}}}$", f"$0{{,}}\\overline{{{a:02d}}}=\\dfrac{{{a}}}{{99}}={fr(q)}$.", "M")


def s2_tipo(r):
    q = frac_rand(r)
    t = tipo_dec(q)
    otros = [x for x in ("finita", "periódica pura", "periódica mixta", "infinita no periódica") if x != t]
    err = {"finita": "cree que todo decimal termina", "periódica pura": "no revisa los factores 2 y 5 del denominador",
           "periódica mixta": "confunde el anteperíodo", "infinita no periódica": "confunde racional con irracional"}
    return S(f"Sin hacer la división, ¿qué tipo de expresión decimal tiene ${fr(q)}$?", t, [(x, err[x]) for x in otros],
             f"El denominador ${q.denominator}$ indica que es {t}.", "M")


def s2_cual_finita(r):
    f1 = frac_rand(r, "finita")
    p1, p2, p3 = frac_rand(r, "periódica pura"), frac_rand(r, "periódica mixta"), frac_rand(r, "periódica pura")
    if len({f1, p1, p2, p3}) < 4:
        return None
    return S("¿Cuál de estas fracciones tiene expresión decimal finita?", f"${fr(f1)}$",
             [(f"${fr(p1)}$", "mira el numerador y no el denominador"), (f"${fr(p2)}$", "cree que un factor 2 basta"), (f"${fr(p3)}$", "elige la fracción menor")],
             f"El denominador de ${fr(f1)}$ solo tiene factores 2 y 5.", "M")


def s2_mixto(r):
    a, b = r.randint(1, 9), r.randint(1, 9)
    if a == b:
        return None
    q = F(10 * a + b - a, 90)
    return S(f"¿Qué fracción es igual a $0{{,}}{a}\\overline{{{b}}}$?", f"${fr(q)}$",
             [(f"${fr(F(10 * a + b, 99))}$", "lo trata como periódico puro"), (f"${fr(F(10 * a + b, 90))}$", "no resta el anteperíodo"), (f"${fr(F(10 * a + b, 100))}$", "lo trata como finito")],
             f"$0{{,}}{a}\\overline{{{b}}}=\\dfrac{{{10 * a + b}-{a}}}{{90}}={fr(q)}$.", "A") if len({q, F(10 * a + b, 99), F(10 * a + b, 90), F(10 * a + b, 100)}) == 4 else None


def s2_puro(r):
    a = r.randint(1, 8)
    q = F(a, 9)
    return S(f"¿Qué fracción es igual a $0{{,}}\\overline{{{a}}}$?", f"${fr(q)}$",
             [(f"${fr(F(a, 10))}$", "lo trata como decimal finito"), (f"${fr(F(a, 99))}$", "usa dos nueves"), (f"${fr(F(a, 90))}$", "lo trata como periódico mixto")],
             f"$0{{,}}\\overline{{{a}}}=\\dfrac{{{a}}}{{9}}$.", "M") if len({q, F(a, 10), F(a, 99), F(a, 90)}) == 4 else None


def s3_valor_n(r):
    c = r.sample([4, 9, 16, 25, 36, 49, 64], 3); i = r.choice(NO_CUAD[:40])
    return S("¿Para cuál de estos valores de $n$ el número $\\sqrt{n}$ es irracional?", f"$n={i}$",
             [(f"$n={c[0]}$", "no reconoce el cuadrado perfecto"), (f"$n={c[1]}$", "cree que toda raíz es irracional"), (f"$n={c[2]}$", "elige al azar")],
             f"${i}$ no es cuadrado perfecto.", "B")


def s6_decimas(r):
    n = r.choice(NO_CUAD[:25]); v = math.sqrt(n); d = math.floor(v * 10) / 10
    return S(f"Se sabe que ${num(d)}^2={num(round(d * d, 2))}$ y ${num(round(d + 0.1, 1))}^2={num(round((d + 0.1) ** 2, 2))}$. ¿Qué se concluye?",
             f"${num(d)}<\\sqrt{{{n}}}<{num(round(d + 0.1, 1))}$",
             [(f"$\\sqrt{{{n}}}={num(d)}$", "cree que es exacta"), (f"${num(round(d + 0.1, 1))}<\\sqrt{{{n}}}<{num(round(d + 0.2, 1))}$", "corre el intervalo"), (f"${num(round(d * d, 2))}<\\sqrt{{{n}}}<{num(round((d + 0.1) ** 2, 2))}$", "confunde el número con su cuadrado")],
             f"${n}$ está entre los dos cuadrados.", "M")


# ================================================================== 03 irracionales
def e3_clasifica(r):
    c1 = r.choice([4, 9, 16, 25, 36, 49, 64, 81]); i1 = r.choice(NO_CUAD[:40])
    fr1 = frac_rand(r)
    sol = f"a) racional ($\\sqrt{{{c1}}}={math.isqrt(c1)}$); b) irracional ({i1} no es cuadrado perfecto); c) racional (es fracción)"
    return E("Clasifica cada número como racional o irracional y explica por qué.",
             f"a) $\\sqrt{{{c1}}}$ \\quad b) $\\sqrt{{{i1}}}$ \\quad c) ${fr(fr1)}$", sol + ".", "B", "Argumentar")


def e3_entre(r):
    a = r.randint(1, 8)
    return E("Escribe un número irracional que esté entre los dos números dados y explica por qué es irracional.",
             f"Entre ${a}$ y ${a + 1}$", f"Por ejemplo $\\sqrt{{{a * a + 1}}}$, pues ${a * a}<{a * a + 1}<{(a + 1) ** 2}$ y ${a * a + 1}$ no es cuadrado perfecto.", "M", "Argumentar")


def e3_producto(r):
    k = r.choice([2, 3, 5, 6, 7]); a = r.randint(2, 5)
    b = k * a * a if r.random() < 0.5 else k * a * a + 1
    if int(math.isqrt(k * b)) ** 2 == k * b:
        res = f"$\\sqrt{{{k}}}\\cdot\\sqrt{{{b}}}=\\sqrt{{{k * b}}}={math.isqrt(k * b)}$: \\ro{{racional}}"
    else:
        res = f"$\\sqrt{{{k}}}\\cdot\\sqrt{{{b}}}=\\sqrt{{{k * b}}}$ y ${k * b}$ no es cuadrado perfecto: \\ro{{irracional}}"
    return E("Calcula el producto e indica si el resultado es racional o irracional.",
             f"$\\sqrt{{{k}}}\\cdot\\sqrt{{{b}}}$", res + ".", "M")


def e3_suma_racional(r):
    n = r.randint(2, 12); k = r.choice([2, 3, 5, 7])
    return E("Da dos números irracionales que cumplan la condición y comprueba.",
             f"Su suma es ${n}$.", f"Por ejemplo $\\sqrt{{{k}}}$ y ${n}-\\sqrt{{{k}}}$: ambos son irracionales y su suma es ${n}$.", "A", "Argumentar")


def e3_decimal(r):
    d = r.randint(1, 9)
    tipo = r.choice(["irr", "per"])
    if tipo == "irr":
        t = f"0{{,}}{d}0{d}00{d}000{d}\\ldots"
        sol = "Irracional: tiene infinitas cifras y no hay un bloque que se repita (cada vez hay más ceros)."
    else:
        t = f"0{{,}}{d}0{d}0{d}0{d}\\ldots"
        sol = f"Racional: el bloque «{d}0» se repite siempre, es $0{{,}}\\overline{{{d}0}}$."
    return E("Indica si el número decimal es racional o irracional. Justifica observando sus cifras.", f"${t}$", sol, "M", "Argumentar")


def e3_pi(r):
    a = r.choice([("3{,}14", F(314, 100)), ("\\dfrac{22}{7}", F(22, 7)), ("3{,}1416", F(31416, 10000))])
    return E("Indica si la igualdad es verdadera o falsa y justifica.", f"$\\pi={a[0]}$",
             f"Falsa: ${a[0]}$ es racional y $\\pi$ es irracional; ${a[0]}$ es solo una aproximación de $\\pi$.", "B", "Argumentar")


def e3_cuadrado(r):
    n = r.choice(NO_CUAD[:30])
    return E("Responde y justifica tu respuesta.", f"El cuadrado de un número es ${n}$. ¿Ese número es racional o irracional?",
             f"Es $\\pm\\sqrt{{{n}}}$, que es irracional porque ${n}$ no es cuadrado perfecto.", "M", "Argumentar")


def s3_cual_irr(r):
    i = r.choice(NO_CUAD[:40]); c = r.choice([4, 9, 16, 25, 36, 49])
    q = frac_rand(r, "periódica pura")
    return S("¿Cuál de estos números NO se puede escribir como una fracción de números enteros?", f"$\\sqrt{{{i}}}+1$",
             [(f"$\\sqrt{{{c}}}+1$", "no ve que la raíz es exacta"), (f"${fr(q)}$", "cree que un decimal periódico es irracional"), (f"$0{{,}}\\overline{{{r.randint(1, 9)}}}$", "confunde infinito con irracional")],
             f"$\\sqrt{{{i}}}$ es irracional y al sumarle un racional sigue siendo irracional.", "M")


def s3_producto(r):
    k = r.choice([2, 3, 5]); a = r.randint(2, 4)
    return S(f"El resultado de $\\sqrt{{{k}}}\\cdot\\sqrt{{{k * a * a}}}$ es:", f"${k * a}$, un número racional",
             [(f"$\\sqrt{{{k * k * a * a + 1}}}$, un número irracional", "calcula mal la raíz"), (f"${k * a}\\sqrt{{{k}}}$, un número irracional", "no multiplica dentro de la raíz"), ("un número irracional, porque los factores lo son", "cree que irracional por irracional es irracional")],
             f"$\\sqrt{{{k}\\cdot{k * a * a}}}=\\sqrt{{{k * k * a * a}}}={k * a}$.", "A", "Argumentar")


# ================================================================== 04 demostración
def e4_primo(r):
    p = r.choice([3, 5, 7, 11])
    return E("Demuestra que el número es irracional, siguiendo los pasos de la demostración de que $\\sqrt{2}$ es irracional.",
             f"$\\sqrt{{{p}}}$",
             f"Supón $\\sqrt{{{p}}}=\\dfrac{{a}}{{b}}$ irreducible. Entonces $a^2={p}b^2$, así ${p}$ divide a $a$: $a={p}k$. Luego ${p}k^2=b^2$ y ${p}$ divide a $b$. Ambos son múltiplos de ${p}$: contradicción con que la fracción era irreducible. Por lo tanto $\\sqrt{{{p}}}$ es irracional.",
             "A", "Argumentar")


def e4_multiplo(r):
    a = r.randint(2, 9); p = r.choice([2, 3, 5])
    return E("Explica por qué el número es irracional, sabiendo que la raíz que aparece es irracional.",
             f"${a}\\sqrt{{{p}}}$",
             f"Si ${a}\\sqrt{{{p}}}=q$ fuera racional, entonces $\\sqrt{{{p}}}=\\dfrac{{q}}{{{a}}}$ sería racional, lo que es falso. Por lo tanto ${a}\\sqrt{{{p}}}$ es irracional.",
             "M", "Argumentar")


def e4_cociente(r):
    a = r.randint(2, 9); p = r.choice([2, 3, 5, 7])
    return E("Explica por qué el número es irracional, sabiendo que la raíz que aparece es irracional.",
             f"$\\dfrac{{\\sqrt{{{p}}}}}{{{a}}}$",
             f"Si $\\dfrac{{\\sqrt{{{p}}}}}{{{a}}}=q$ fuera racional, entonces $\\sqrt{{{p}}}={a}q$ sería racional, lo que es falso.",
             "M", "Argumentar")


def s4_paso(r):
    p = r.choice([3, 5, 7])
    return S(f"Para demostrar que $\\sqrt{{{p}}}$ es irracional se supone $\\sqrt{{{p}}}=\\dfrac{{a}}{{b}}$ irreducible. Al elevar al cuadrado se obtiene:",
             f"$a^2={p}b^2$", [(f"$a={p}b$", "no eleva al cuadrado"), (f"${p}a^2=b^2$", "invierte la fracción"), (f"$a^2={p * p}b^2$", "eleva también el ${p}$ al cuadrado")],
             f"$\\left(\\dfrac{{a}}{{b}}\\right)^2={p}$, o sea $a^2={p}b^2$.", "A", "Argumentar")


def s4_metodo(r):
    p = r.choice([2, 3, 5, 7])
    return S(f"La demostración de que $\\sqrt{{{p}}}$ es irracional se hace por:", "reducción al absurdo",
             [("calcular muchas cifras decimales", "cree que basta con ver decimales"), ("medir con regla", "confunde construir con demostrar"), ("un ejemplo numérico", "cree que un ejemplo demuestra")],
             "Se supone que es racional y se llega a una contradicción.", "M", "Argumentar")


def s4_concluye(r):
    p = r.choice([3, 5, 7, 11])
    return S(f"Si $a^2={p}b^2$ con $a$ y $b$ enteros, ¿qué se puede concluir de $a$?", f"$a$ es múltiplo de ${p}$",
             [(f"$a$ es múltiplo de ${p * p}$ siempre", "confunde $a$ con $a^2$"), ("$a$ es impar", "piensa solo en el caso de 2"), (f"$a={p}b$", "saca raíz mal")],
             f"Como ${p}$ es primo y divide a $a^2$, divide a $a$.", "A", "Argumentar")


def s4_cual_irr(r):
    c = r.choice([2, 3, 5]); a = r.randint(2, 6)
    return S("Si $\\sqrt{2}$ es irracional, ¿cuál de estos números también es irracional con seguridad?", f"${a}+\\sqrt{{2}}$",
             [("$\\sqrt{2}\\cdot\\sqrt{2}$", "no ve que da 2"), ("$\\sqrt{2}-\\sqrt{2}$", "no ve que da 0"), ("$(\\sqrt{2})^2$", "no ve que el cuadrado anula la raíz")],
             f"Racional más irracional es irracional; los otros dan $2$, $0$ y $2$.", "M", "Argumentar") if c else None


# ================================================================== 06 intervalos encajados
def e6_centesimas(r):
    n = r.choice(NO_CUAD[:25])
    v = math.sqrt(n); lo = math.floor(v * 100) / 100
    return E("Usa intervalos encajados para encontrar entre qué centésimas consecutivas está el número. Escribe los intervalos que usas.",
             f"$\\sqrt{{{n}}}$",
             f"${num(math.floor(v))}<\\sqrt{{{n}}}<{num(math.floor(v) + 1)}$; ${num(math.floor(v * 10) / 10)}<\\sqrt{{{n}}}<{num(round(math.floor(v * 10) / 10 + 0.1, 1))}$; \\ro{{${num(lo)}<\\sqrt{{{n}}}<{num(round(lo + 0.01, 2))}$}}.",
             "A")


def e6_comprueba(r):
    n = r.choice(NO_CUAD[:25]); v = math.sqrt(n); lo = math.floor(v * 10) / 10
    return E("Comprueba elevando al cuadrado que el número está en el intervalo dado.",
             f"$\\sqrt{{{n}}}$ está entre ${num(lo)}$ y ${num(round(lo + 0.1, 1))}$.",
             f"${num(lo)}^2={num(round(lo * lo, 2))}<{n}$ y ${num(round(lo + 0.1, 1))}^2={num(round((lo + 0.1) ** 2, 2))}>{n}$.", "M")


def s6_centesimas(r):
    n = r.choice(NO_CUAD[:25]); v = math.sqrt(n); lo = math.floor(v * 100) / 100
    c = f"${num(lo)}$ y ${num(round(lo + 0.01, 2))}$"
    return S(f"¿Entre qué centésimas consecutivas está $\\sqrt{{{n}}}$?", c,
             [(f"${num(round(lo + 0.01, 2))}$ y ${num(round(lo + 0.02, 2))}$", "redondea hacia arriba"), (f"${num(round(lo - 0.01, 2))}$ y ${num(lo)}$", "se queda corto"), (f"${num(math.floor(v))}$ y ${num(math.floor(v) + 1)}$", "da enteros")],
             f"${num(lo)}^2<{n}<{num(round(lo + 0.01, 2))}^2$.", "A")


def s6_amplitud(r):
    k = r.choice([1, 2, 3])
    return S(f"En el método de intervalos encajados, cada nuevo intervalo tiene una amplitud que es:", "la décima parte del anterior",
             [("la mitad del anterior", "confunde con bisección"), ("igual al anterior", "no ve que se achica"), ("el doble del anterior", "invierte")],
             "Se pasa de enteros a décimas, de décimas a centésimas, etc.", "M") if k else None


def s6_siguiente(r):
    n = r.choice(NO_CUAD[:25]); v = math.sqrt(n); d = math.floor(v * 10) / 10; c = math.floor(v * 100) / 100
    return S(f"Se sabe que ${num(d)}<\\sqrt{{{n}}}<{num(round(d + 0.1, 1))}$. ¿Cuál es el siguiente intervalo encajado?",
             f"${num(c)}<\\sqrt{{{n}}}<{num(round(c + 0.01, 2))}$",
             [(f"${num(d)}<\\sqrt{{{n}}}<{num(round(d + 0.05, 2))}$", "parte por la mitad"), (f"${num(round(c + 0.01, 2))}<\\sqrt{{{n}}}<{num(round(c + 0.02, 2))}$", "redondea hacia arriba"), (f"${num(math.floor(v))}<\\sqrt{{{n}}}<{num(math.floor(v) + 1)}$", "vuelve a los enteros")],
             f"${num(c)}^2<{n}<{num(round(c + 0.01, 2))}^2$.", "A") if round(d + 0.05, 2) != round(c + 0.01, 2) else None


# ================================================================== 07 recta numérica
def e7_entero_cercano(r):
    n = r.choice(NO_CUAD[:40]); v = math.sqrt(n)
    return E("Indica qué número entero está más cerca del número y explica cómo lo decidiste.", f"$\\sqrt{{{n}}}$",
             f"${math.floor(v)}^2={math.floor(v) ** 2}$ y ${math.floor(v) + 1}^2={(math.floor(v) + 1) ** 2}$; ${n}$ está más cerca de ${round(v) ** 2}$, así que el entero más cercano es \\ro{{${round(v)}$}} ($\\sqrt{{{n}}}\\approx{sq(n)}$).",
             "M")


def e7_negativo(r):
    n = r.choice(NO_CUAD[:40]); v = math.sqrt(n)
    return E("Indica entre qué números enteros consecutivos se ubica el número en la recta numérica.", f"$-\\sqrt{{{n}}}$",
             f"${math.floor(v)}<\\sqrt{{{n}}}<{math.floor(v) + 1}$, así que \\ro{{$-{math.floor(v) + 1}<-\\sqrt{{{n}}}<-{math.floor(v)}$}}.", "M")


def e7_ordena(r):
    a, b = r.sample(NO_CUAD[:30], 2); q = frac_rand(r) + r.randint(1, 4)
    xs = [(math.sqrt(a), f"\\sqrt{{{a}}}"), (math.sqrt(b), f"\\sqrt{{{b}}}"), (float(q), fr(q)), (-math.sqrt(a), f"-\\sqrt{{{a}}}")]
    if len({round(x[0], 3) for x in xs}) < 4:
        return None
    orden = ", ".join(f"${t}$" for _, t in sorted(xs))
    return E("Ordena de menor a mayor y ubícalos aproximadamente en una recta numérica.", ", \\; ".join(f"${t}$" for _, t in xs) + ".",
             f"{orden}.", "M", "Representar")


def s7_punto(r):
    n = r.choice(NO_CUAD[:40]); v = math.sqrt(n)
    ops = sorted({round(v, 1), round(v + 0.6, 1), round(v - 0.7, 1), round(v + 1.3, 1)})
    if len(ops) < 4:
        return None
    return S(f"¿Cuál de estos números está más cerca de $\\sqrt{{{n}}}$ en la recta numérica?", f"${num(round(v, 1))}$",
             [(f"${num(round(v + 0.6, 1))}$", "estima por exceso"), (f"${num(round(v - 0.7, 1))}$", "estima por defecto"), (f"${num(round(v + 1.3, 1))}$", "confunde con otra raíz")],
             f"$\\sqrt{{{n}}}\\approx{sq(n)}$.", "M")


def s7_negativo(r):
    n = r.choice(NO_CUAD[:40]); f = math.floor(math.sqrt(n))
    return S(f"¿Entre qué enteros consecutivos está $-\\sqrt{{{n}}}$?", f"$-{f + 1}$ y $-{f}$",
             [(f"${f}$ y ${f + 1}$", "olvida el signo"), (f"$-{f}$ y $-{f - 1}$", "invierte el orden de los negativos"), (f"$-{n}$ y $-{n - 1}$", "no saca la raíz")],
             f"${f}<\\sqrt{{{n}}}<{f + 1}$.", "M")


def s7_derecha(r):
    n = r.choice(NO_CUAD[5:40]); v = math.sqrt(n); f = math.floor(v)
    return S(f"¿Cuál de estos números queda a la derecha de $\\sqrt{{{n}}}$ en la recta numérica?", f"${f + 1}$",
             [(f"${f}$", "cree que la raíz es menor"), (f"$\\sqrt{{{n - 1}}}$", "no compara los radicandos"), (f"$-\\sqrt{{{n + 5}}}$", "olvida el signo")],
             f"$\\sqrt{{{n}}}\\approx{sq(n)}<{f + 1}$.", "M")


def s7_distancia(r):
    a, b = sorted(r.sample([4, 9, 16, 25, 36, 49, 64], 2))
    return S(f"¿Cuál es la distancia en la recta numérica entre $\\sqrt{{{a}}}$ y $\\sqrt{{{b}}}$?", f"${math.isqrt(b) - math.isqrt(a)}$",
             [(f"${b - a}$", "resta los radicandos"), (f"$\\sqrt{{{b - a}}}$", "saca raíz a la resta"), (f"${math.isqrt(b) + math.isqrt(a)}$", "suma")],
             f"$\\sqrt{{{b}}}-\\sqrt{{{a}}}={math.isqrt(b)}-{math.isqrt(a)}$.", "B")


# ================================================================== 08 espiral
def e8_hip(r):
    n = r.randint(3, 15)
    return E("Responde sobre la espiral de raíces: el primer triángulo rectángulo tiene catetos $1$ y $1$, y cada triángulo nuevo tiene un cateto $1$ y el otro igual a la hipotenusa anterior.",
             f"¿Cuánto mide la hipotenusa del triángulo número ${n}$?", f"La hipotenusa del triángulo $n$ es $\\sqrt{{n+1}}$: \\ro{{$\\sqrt{{{n + 1}}}$}}.", "M", "Modelar")


def e8_cual(r):
    n = r.randint(4, 20)
    return E("Responde sobre la espiral de raíces (cada triángulo tiene un cateto $1$ y el otro igual a la hipotenusa anterior; el primero tiene catetos $1$ y $1$).",
             f"¿En qué triángulo aparece por primera vez una hipotenusa de medida $\\sqrt{{{n}}}$?", f"En el triángulo número \\ro{{${n - 1}$}}.", "M", "Modelar")


def e8_area(r):
    n = r.randint(2, 12)
    return E("Calcula lo pedido para un triángulo de la espiral de raíces, cuyos catetos miden $1$ y $\\sqrt{n}$.",
             f"El área del triángulo de catetos $1$ y $\\sqrt{{{n}}}$.", f"$A=\\dfrac{{1\\cdot\\sqrt{{{n}}}}}{{2}}=\\ro{{\\dfrac{{\\sqrt{{{n}}}}}{{2}}}}$" + (f"$={num(math.isqrt(n) / 2)}$" if math.isqrt(n) ** 2 == n else "") + ".", "M")


def e8_perimetro(r):
    n = r.randint(2, 10)
    p = 1 + math.sqrt(n) + math.sqrt(n + 1)
    return E("Calcula el perímetro del triángulo de la espiral de raíces y aproxímalo a la décima.",
             f"Triángulo de catetos $1$ y $\\sqrt{{{n}}}$.", f"La hipotenusa es $\\sqrt{{{n + 1}}}$. $P=1+\\sqrt{{{n}}}+\\sqrt{{{n + 1}}}\\approx\\ro{{{num(round(p, 1))}}}$.", "A")


def e8_entero(r):
    k = r.randint(2, 5)
    return E("Responde sobre la espiral de raíces (el triángulo número $n$ tiene hipotenusa $\\sqrt{n+1}$).",
             f"¿En qué triángulo de la espiral la hipotenusa mide exactamente ${k}$?", f"${k}=\\sqrt{{{k * k}}}$, que es la hipotenusa del triángulo \\ro{{${k * k - 1}$}}.", "A", "Argumentar")


def e8_cuantos(r):
    n = r.randint(5, 30)
    return E("Responde sobre la espiral de raíces (el triángulo número $n$ tiene hipotenusa $\\sqrt{n+1}$).",
             f"¿Cuántas hipotenusas de los primeros ${n}$ triángulos miden un número entero?",
             f"Son enteras $\\sqrt{{4}},\\sqrt{{9}},\\ldots$ hasta $\\sqrt{{{n + 1}}}$: hay \\ro{{${math.isqrt(n + 1) - 1}$}}.", "A", "Argumentar")


def s8_hip(r):
    n = r.randint(5, 15)
    return S(f"En la espiral de raíces (el primer triángulo tiene catetos $1$ y $1$), ¿cuánto mide la hipotenusa del triángulo ${n}$?", f"$\\sqrt{{{n + 1}}}$",
             [(f"$\\sqrt{{{n}}}$", "da el cateto"), (f"${n + 1}$", "olvida la raíz"), (f"$\\sqrt{{{n + 2}}}$", "cuenta uno de más")], f"El triángulo $n$ tiene hipotenusa $\\sqrt{{n+1}}$.", "M")


def s8_cateto(r):
    n = r.randint(3, 15)
    return S(f"En la espiral de raíces, un triángulo tiene hipotenusa $\\sqrt{{{n + 1}}}$. ¿Cuánto miden sus catetos?", f"$1$ y $\\sqrt{{{n}}}$",
             [(f"$1$ y $\\sqrt{{{n + 1}}}$", "repite la hipotenusa"), (f"$\\sqrt{{{n}}}$ y $\\sqrt{{{n}}}$", "no usa el cateto 1"), (f"$1$ y ${n}$", "olvida la raíz")],
             f"$1^2+(\\sqrt{{{n}}})^2={n + 1}$.", "M")


def s8_area(r):
    n = r.randint(3, 15)
    return S(f"¿Cuál es el área de un triángulo de la espiral de raíces con catetos $1$ y $\\sqrt{{{n}}}$?", f"$\\dfrac{{\\sqrt{{{n}}}}}{{2}}$",
             [(f"$\\sqrt{{{n}}}$", "no divide por 2"), (f"$\\dfrac{{{n}}}{{2}}$", "olvida la raíz"), (f"$\\dfrac{{\\sqrt{{{n + 1}}}}}{{2}}$", "usa la hipotenusa")], "Área $=\\dfrac{\\text{cateto}\\cdot\\text{cateto}}{2}$.", "M")


# ================================================================== 09 orden
def s9_compara(r):
    n = r.choice(NO_CUAD[:40]); v = math.sqrt(n); d = round(v + r.choice([-0.05, 0.05]), 1)
    if abs(d - v) < 0.01:
        return None
    rel = "<" if v < d else ">"
    otro = ">" if rel == "<" else "<"
    return S(f"¿Qué símbolo hace verdadera la expresión $\\sqrt{{{n}}}\\ \\square\\ {num(d)}$?", f"${rel}$",
             [(f"${otro}$", "estima mal la raíz"), ("$=$", "cree que la aproximación es exacta"), ("No se puede saber", "no compara elevando al cuadrado")],
             f"${num(d)}^2={num(round(d * d, 2))}$, que es {'mayor' if d * d > n else 'menor'} que ${n}$.", "M")


def s9_mayor(r):
    a = r.randint(2, 5); b = r.randint(2, 5); k = r.choice(NO_CUAD[:6])
    x1, x2 = a * math.sqrt(k), math.sqrt(a * a * k + b)
    return S(f"¿Cuál es mayor: ${a}\\sqrt{{{k}}}$ o $\\sqrt{{{a * a * k + b}}}$?", f"$\\sqrt{{{a * a * k + b}}}$",
             [(f"${a}\\sqrt{{{k}}}$", "compara solo los coeficientes"), ("Son iguales", "no convierte"), ("No se pueden comparar", "cree que hay que calcular decimales")],
             f"${a}\\sqrt{{{k}}}=\\sqrt{{{a * a * k}}}<\\sqrt{{{a * a * k + b}}}$.", "A") if x2 > x1 else None


# ================================================================== 10 densidad
def e10_tres(r):
    a = r.randint(1, 8); b = a + 1; d = r.choice([3, 4, 5, 7])
    p, q = F(a, d), F(b, d)
    return E("Escribe tres números racionales que estén entre los dos números dados.", f"${fr(p)}$ y ${fr(q)}$",
             f"Por ejemplo, amplificando por $4$: ${fr(F(4 * a + 1, 4 * d))}$, ${fr(F(4 * a + 2, 4 * d))}$ y ${fr(F(4 * a + 3, 4 * d))}$.", "M")


def s10_entre(r):
    a = r.randint(1, 9); d = r.randint(1, 8)
    lo, hi = a + d / 10, a + (d + 1) / 10
    c = round(lo + 0.05, 2)
    return S(f"¿Cuál de estos números está entre ${num(lo)}$ y ${num(hi)}$?", f"${num(c)}$",
             [(f"${num(round(lo - 0.05, 2))}$", "mira solo la primera cifra"), (f"${num(round(hi + 0.01, 2))}$", "se pasa del extremo"), ("Ninguno, porque son consecutivos", "cree que no hay números entre décimas consecutivas")],
             f"${num(lo)}<{num(c)}<{num(hi)}$.", "M")


def s10_promedio(r):
    a, b = sorted(r.sample(range(1, 20), 2))
    q = F(a + b, 2)
    return S(f"¿Qué número está exactamente a la mitad entre ${a}$ y ${b}$?", f"${num(float(q))}$",
             [(f"${num(b - a)}$", "resta"), (f"${num(float(F(b - a, 2)))}$", "toma la mitad de la diferencia"), (f"${a + b}$", "no divide")],
             f"$\\dfrac{{{a}+{b}}}{{2}}={num(float(q))}$.", "B") if len({q, b - a, F(b - a, 2), a + b}) == 4 else None


def s10_irr_entre(r):
    a = r.randint(1, 6)
    return S(f"¿Cuál de estos números es irracional y está entre ${a}$ y ${a + 1}$?", f"$\\sqrt{{{a * a + a}}}$",
             [(f"$\\sqrt{{{(a + 1) ** 2}}}$", "no ve que la raíz es exacta"), (f"${a}{{,}}5$", "elige un racional"), (f"$\\sqrt{{{(a + 1) ** 2 + 1}}}$", "se pasa del intervalo")],
             f"${a * a}<{a * a + a}<{(a + 1) ** 2}$ y ${a * a + a}$ no es cuadrado perfecto.", "M")


def s10_cuantos(r):
    a = r.randint(1, 5); d = r.choice([3, 4, 5, 7])
    return S(f"¿Cuántos números racionales hay entre ${fr(F(a, d))}$ y ${fr(F(a + 1, d))}$?", "Infinitos",
             [("Ninguno", "cree que son consecutivos"), ("Uno", "piensa solo en el punto medio"), (f"${d}$", "cuenta fracciones con el mismo denominador")],
             "Entre dos racionales distintos siempre hay infinitos racionales.", "M", "Argumentar")


# ================================================================== 12 aproximación y error
def e12_redondeo(r):
    n = r.choice(NO_CUAD[:30]); v = math.sqrt(n); a = round(v, 2)
    return E("Redondea el número a la centésima y calcula el error absoluto, usando el valor con cuatro decimales.",
             f"$\\sqrt{{{n}}}\\approx{num(round(v, 4))}$", f"Redondeo: ${num(a)}$. Error $=|{num(round(v, 4))}-{num(a)}|=\\ro{{{num(round(abs(round(v, 4) - a), 4))}}}$.", "M")


def e12_relativo(r):
    v = r.choice([("\\pi", math.pi), ("\\sqrt{2}", math.sqrt(2)), ("\\sqrt{3}", math.sqrt(3)), ("\\sqrt{5}", math.sqrt(5))])
    a = round(v[1], 1)
    err = abs(v[1] - a)
    return E("Calcula el error absoluto y el error relativo (en porcentaje) de la aproximación. Usa el valor de la calculadora.",
             f"${v[0]}\\approx{num(a)}$", f"Error absoluto $\\approx{num(round(err, 4))}$; error relativo $\\approx\\dfrac{{{num(round(err, 4))}}}{{{num(round(v[1], 4))}}}\\approx\\ro{{{num(round(100 * err / v[1], 1))}\\,\\%}}$.", "A")


def e12_trunca(r):
    n = r.choice(NO_CUAD[:30]); v = math.sqrt(n)
    t = math.floor(v * 10) / 10; rd = round(v, 1)
    if t == rd:
        return None
    return E("Compara truncar y redondear a la décima: calcula ambos errores e indica cuál aproximación es mejor.",
             f"$\\sqrt{{{n}}}\\approx{num(round(v, 3))}$",
             f"Truncado: ${num(t)}$, error ${num(round(v - t, 3))}$. Redondeado: ${num(rd)}$, error ${num(round(abs(v - rd), 3))}$. Es mejor el \\ro{{redondeo}}.", "M", "Argumentar")


def e12_area(r):
    rad = r.randint(2, 9)
    a1, a2 = 3.14 * rad * rad, math.pi * rad * rad
    return E("Calcula el área del círculo con $\\pi\\approx3{,}14$ y con $\\pi$ de la calculadora. ¿Cuál es el error absoluto?",
             f"Círculo de radio ${rad}$ cm.", f"${num(round(a1, 2))}$ cm$^2$ y ${num(round(a2, 2))}$ cm$^2$; error $\\approx\\ro{{{num(round(a2 - a1, 2))}}}$ cm$^2$.", "M", "Modelar")


def s12_error(r):
    n = r.choice(NO_CUAD[:30]); v = round(math.sqrt(n), 4); a = round(v, 1)
    e = round(abs(v - a), 4)
    return S(f"Si $\\sqrt{{{n}}}\\approx{num(v)}$ y se aproxima por ${num(a)}$, el error absoluto es:", f"${num(e)}$",
             [(f"${num(round(e * 10, 3))}$", "corre la coma"), (f"${num(a)}$", "da la aproximación"), (f"${num(round(v + a, 4))}$", "suma en vez de restar")], f"$|{num(v)}-{num(a)}|={num(e)}$.", "M") if e > 0 else None


def s12_mejor(r):
    v = r.choice([("\\pi", math.pi, ["3{,}14", "3{,}1", "3{,}2", "3"], [3.14, 3.1, 3.2, 3]), ("\\sqrt{2}", math.sqrt(2), ["1{,}41", "1{,}4", "1{,}5", "1{,}3"], [1.41, 1.4, 1.5, 1.3])])
    return S(f"¿Cuál de estas aproximaciones de ${v[0]}$ tiene el menor error?", f"${v[2][0]}$",
             [(f"${v[2][1]}$", "usa menos cifras"), (f"${v[2][2]}$", "redondea mal"), (f"${v[2][3]}$", "trunca a los enteros")], "Tiene más cifras correctas.", "B")


def s12_relativo(r):
    real, aprox = r.choice([(50, 49), (200, 196), (80, 78), (40, 39)])
    e = abs(real - aprox) / real * 100
    return S(f"Una medida real de ${real}$ cm se aproxima por ${aprox}$ cm. ¿Cuál es el error relativo?", f"${num(round(e, 1))}\\,\\%$",
             [(f"${real - aprox}\\,\\%$", "da el error absoluto como porcentaje"), (f"${num(round(100 - e, 1))}\\,\\%$", "da el complemento"), (f"${num(round(abs(real - aprox) / aprox * 100, 2))}\\,\\%$", "divide por la aproximación")],
             f"$\\dfrac{{{real - aprox}}}{{{real}}}\\cdot100={num(round(e, 1))}\\,\\%$.", "A")


def s12_trunca(r):
    n = r.choice(NO_CUAD[:30]); v = math.sqrt(n); t = math.floor(v * 100) / 100
    return S(f"$\\sqrt{{{n}}}={num(round(v, 5))}\\ldots$ Al truncarlo a la centésima se obtiene:", f"${num(t)}$",
             [(f"${num(round(t + 0.01, 2))}$", "redondea hacia arriba"), (f"${num(math.floor(v * 10) / 10)}$", "trunca a la décima"), (f"${num(math.floor(v * 1000) / 1000)}$", "trunca a la milésima")],
             "Truncar es cortar las cifras sin redondear.", "B") if round(t + 0.01, 2) != math.floor(v * 1000) / 1000 else None


PLANTILLAS = {
    2: {"ej": [e2_clasifica, e2_periodo], "sm": [s2_tipo, s2_cual_finita, s2_mixto, s2_puro]},
    3: {"ej": [e3_clasifica, e3_entre, e3_producto, e3_suma_racional, e3_decimal, e3_pi, e3_cuadrado], "sm": [s3_cual_irr, s3_producto, s3_valor_n]},
    4: {"ej": [e4_primo, e4_multiplo, e4_cociente], "sm": [s4_paso, s4_metodo, s4_concluye, s4_cual_irr]},
    6: {"ej": [e6_centesimas, e6_comprueba], "sm": [s6_centesimas, s6_amplitud, s6_siguiente, s6_decimas]},
    7: {"ej": [e7_entero_cercano, e7_negativo, e7_ordena], "sm": [s7_punto, s7_negativo, s7_derecha, s7_distancia]},
    8: {"ej": [e8_hip, e8_cual, e8_area, e8_perimetro, e8_entero, e8_cuantos], "sm": [s8_hip, s8_cateto, s8_area]},
    9: {"sm": [s9_compara, s9_mayor]},
    10: {"ej": [e10_tres], "sm": [s10_entre, s10_promedio, s10_irr_entre, s10_cuantos]},
    12: {"ej": [e12_redondeo, e12_relativo, e12_trunca, e12_area], "sm": [s12_error, s12_mejor, s12_relativo, s12_trunca]},
}
