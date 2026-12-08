"""Regla 30 · 7B-NUM-FRAC (fracciones y decimales, 7° básico)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from fractions import Fraction as F
from math import gcd

from util import E, S, num


def t(q, mixto=False):
    q = F(q)
    if q.denominator == 1:
        return str(q.numerator)
    if mixto and q > 1:
        e = q.numerator // q.denominator
        rr = q - e
        return f"{e}\\dfrac{{{rr.numerator}}}{{{rr.denominator}}}"
    return f"{'-' if q < 0 else ''}\\dfrac{{{abs(q.numerator)}}}{{{q.denominator}}}"


def fpropia(r, dmax=12):
    d = r.randint(3, dmax)
    n = r.randint(1, d - 1)
    if gcd(n, d) != 1:
        return None
    return F(n, d)


# 01 · representaciones
def s1_curso(r):
    tot = r.choice([24, 30, 32, 36, 40])
    k = r.randint(5, tot - 5)
    q = F(k, tot)
    return S(f"En una caja hay ${tot}$ lápices y ${k}$ son rojos. ¿Qué fracción de los lápices NO es roja?", f"${t(1 - q)}$",
             [(f"${t(q)}$", "da la fracción de rojos"), (f"$\\dfrac{{{tot - k}}}{{{k}}}$", "compara no rojos con rojos"), (f"$\\dfrac{{{k}}}{{{tot - k}}}$", "compara rojos con no rojos")],
             f"No rojos: ${tot - k}$ de ${tot}$, es decir, ${t(1 - q)}$.", "M", "Representar")


def s1_parte(r):
    n, d = r.randint(2, 5), r.choice([6, 8, 10, 12])
    if gcd(n, d) != 1:
        return None
    return S(f"Una pizza se corta en ${d}$ trozos iguales y se comen ${n}$. ¿Qué fracción de la pizza queda?", f"${t(F(d - n, d))}$",
             [(f"${t(F(n, d))}$", "da lo que se comió"), (f"$\\dfrac{{{d - n}}}{{{n}}}$", "compara lo que queda con lo comido"), (f"$\\dfrac{{{n}}}{{{d - n}}}$", "invierte la comparación")],
             f"Quedan ${d - n}$ de ${d}$ trozos.", "B", "Representar")


def s1_tiempo(r):
    m = r.choice([15, 20, 30, 40, 45])
    return S(f"¿Qué fracción de una hora son ${m}$ minutos?", f"${t(F(m, 60))}$",
             [(f"$\\dfrac{{{m}}}{{100}}$", "usa $100$ minutos por hora"), (f"$\\dfrac{{1}}{{{m}}}$", "pone los minutos en el denominador"), (f"${t(F(60 - m, 60))}$", "da lo que falta para la hora")],
             f"$\\dfrac{{{m}}}{{60}}={t(F(m, 60))}$.", "M", "Representar")


def s1_entero(r):
    n, d = r.randint(2, 4), r.randint(5, 9)
    return S(f"Si ${n}$ figuras representan $\\dfrac{{{n}}}{{{d}}}$ del total, ¿cuántas figuras forman el total?", f"${d}$",
             [(f"${n * d}$", "multiplica los números"), (f"${d - n}$", "da las que faltan"), (f"${n}$", "cree que la parte es el total")],
             f"Cada figura es $\\dfrac{{1}}{{{d}}}$: el total son ${d}$.", "A", "Argumentar")


def s1_mitad(r):
    tot = r.choice([20, 24, 30, 36, 48])
    d = r.choice([3, 4, 6])
    if tot % d:
        return None
    return S(f"¿Cuánto es $\\dfrac{{1}}{{{d}}}$ de ${tot}$?", f"${tot // d}$", [(f"${tot * d}$", "multiplica en vez de dividir"), (f"${tot - d}$", "resta"), (f"${tot // d + 1}$", "divide mal")],
             f"${tot}:{d}={tot // d}$.", "B")


def s1_cual_no(r):
    q = r.choice([F(1, 2), F(1, 3), F(1, 4), F(2, 3)])
    return S(f"¿Cuál de las siguientes situaciones NO representa ${t(q)}$?", f"${q.numerator + 1}$ de cada ${q.denominator}$ estudiantes",
             [(f"${q.numerator}$ de cada ${q.denominator}$ estudiantes", "no lee la negación"), (f"${q.numerator * 2}$ de cada ${q.denominator * 2}$ estudiantes", "no reconoce la amplificación por 2"),
              (f"${q.numerator * 3}$ de cada ${q.denominator * 3}$ estudiantes", "no reconoce la amplificación por 3")],
             "Las otras tres son fracciones equivalentes.", "A", "Argumentar")


# 02 · amplificación
def e2_den(r):
    q = fpropia(r, 9)
    if not q:
        return None
    k = r.randint(2, 8)
    return E("Amplifica la fracción para que tenga el denominador indicado.", f"${t(q)}$ con denominador ${q.denominator * k}$",
             f"$\\ro{{\\dfrac{{{q.numerator * k}}}{{{q.denominator * k}}}}}$", "B")


def e2_tres(r):
    q = fpropia(r, 7)
    if not q:
        return None
    return E("Escribe tres fracciones equivalentes amplificando por $2$, $3$ y $4$.", f"${t(q)}$",
             "$\\ro{" + ",\\ ".join(f"\\dfrac{{{q.numerator * k}}}{{{q.denominator * k}}}" for k in (2, 3, 4)) + "}$", "B")


def e2_num(r):
    q = fpropia(r, 9)
    if not q:
        return None
    k = r.randint(2, 7)
    return E("Encuentra el número que falta para que las fracciones sean equivalentes.", f"${t(q)}=\\dfrac{{{q.numerator * k}}}{{\\square}}$",
             f"$\\square=\\ro{{{q.denominator * k}}}$", "B", "Resolver problemas", "numero_que_falta")


def e2_comun(r):
    a, b = fpropia(r, 6), fpropia(r, 8)
    if not a or not b or a.denominator == b.denominator:
        return None
    m = a.denominator * b.denominator // gcd(a.denominator, b.denominator)
    return E("Amplifica ambas fracciones para que tengan el mismo denominador (el menor posible).", f"${t(a)}$ y ${t(b)}$",
             f"$\\ro{{\\dfrac{{{a.numerator * m // a.denominator}}}{{{m}}}}}$ y $\\ro{{\\dfrac{{{b.numerator * m // b.denominator}}}{{{m}}}}}$", "M")


def e2_verifica(r):
    q = fpropia(r, 8)
    if not q:
        return None
    k = r.randint(2, 6)
    falso = r.random() < 0.5
    n2, d2 = q.numerator * k + (1 if falso else 0), q.denominator * k
    return E("Decide si las fracciones son equivalentes usando productos cruzados.", f"${t(q)}$ y $\\dfrac{{{n2}}}{{{d2}}}$",
             f"${q.numerator}\\cdot{d2}={q.numerator * d2}$ y ${q.denominator}\\cdot{n2}={q.denominator * n2}$: \\ro{{{'no' if falso else 'sí'}}} son equivalentes.", "M", "Argumentar")


def e2_porcentaje(r):
    q = r.choice([F(1, 4), F(3, 4), F(1, 5), F(2, 5), F(3, 20), F(7, 25), F(1, 2)])
    return E("Amplifica la fracción para que tenga denominador $100$ y escríbela como porcentaje.", f"${t(q)}$",
             f"$\\dfrac{{{int(q * 100)}}}{{100}}=\\ro{{{int(q * 100)}\\%}}$", "M", "Representar")


def s2_den(r):
    q = fpropia(r, 9)
    if not q:
        return None
    k = r.randint(3, 8)
    return S(f"¿Qué fracción equivalente a ${t(q)}$ tiene denominador ${q.denominator * k}$?", f"$\\dfrac{{{q.numerator * k}}}{{{q.denominator * k}}}$",
             [(f"$\\dfrac{{{q.numerator + k * q.denominator - q.denominator}}}{{{q.denominator * k}}}$", "suma al numerador lo que sumó al denominador"), (f"$\\dfrac{{{q.numerator}}}{{{q.denominator * k}}}$", "amplifica solo el denominador"),
              (f"$\\dfrac{{{q.numerator * k + 1}}}{{{q.denominator * k}}}$", "se equivoca al multiplicar")], f"Se amplifica por ${k}$.", "B")


def s2_noeq(r):
    q = fpropia(r, 7)
    if not q:
        return None
    return S(f"¿Cuál de las siguientes fracciones NO es equivalente a ${t(q)}$?", f"$\\dfrac{{{q.numerator + 2}}}{{{q.denominator + 2}}}$",
             [(f"$\\dfrac{{{q.numerator * 2}}}{{{q.denominator * 2}}}$", "no reconoce la amplificación por 2"), (f"$\\dfrac{{{q.numerator * 3}}}{{{q.denominator * 3}}}$", "no reconoce la amplificación por 3"),
              (f"$\\dfrac{{{q.numerator * 5}}}{{{q.denominator * 5}}}$", "no reconoce la amplificación por 5")], "Sumar el mismo número no produce una fracción equivalente.", "M", "Argumentar")


def s2_cruz(r):
    a, b = r.choice([(F(3, 4), (9, 12)), (F(2, 5), (6, 15)), (F(5, 6), (10, 12))])
    return S(f"¿Por qué ${t(a)}$ y $\\dfrac{{{b[0]}}}{{{b[1]}}}$ son equivalentes?", f"Porque ${a.numerator}\\cdot{b[1]}={a.denominator}\\cdot{b[0]}$",
             [(f"Porque ${a.numerator}+{b[1]}={a.denominator}+{b[0]}$" if a.numerator + b[1] != a.denominator + b[0] else "Porque tienen el mismo numerador", "suma en vez de multiplicar"), ("Porque ambas son menores que $1$", "da una condición insuficiente"),
              (f"Porque ${b[0]}-{a.numerator}={b[1]}-{a.denominator}$", "resta en vez de multiplicar")], "Los productos cruzados son iguales.", "A", "Argumentar")


def s2_porc(r):
    q = r.choice([F(3, 4), F(2, 5), F(7, 20), F(9, 25)])
    return S(f"¿Qué porcentaje representa ${t(q)}$?", f"${int(q * 100)}\\%$",
             [(f"${q.numerator}{q.denominator}\\%$", "junta numerador y denominador"), (f"${num(float(q))}\\%$", "no multiplica por $100$"), (f"${q.denominator - q.numerator}\\%$", "resta los términos")],
             f"$\\dfrac{{{int(q * 100)}}}{{100}}$.", "M")


def s2_falta_num(r):
    q = fpropia(r, 9)
    if not q:
        return None
    k = r.randint(3, 7)
    return S(f"¿Qué número falta en $\\dfrac{{\\square}}{{{q.denominator * k}}}={t(q)}$?", f"${q.numerator * k}$",
             [(f"${q.numerator + q.denominator * k - q.denominator}$", "suma en vez de multiplicar"), (f"${q.denominator * k // q.numerator if q.denominator * k % q.numerator == 0 else q.numerator * k + 1}$", "divide en vez de multiplicar"), (f"${q.numerator * k - 1}$", "multiplica mal")],
             f"Se amplificó por ${k}$.", "B")


def s2_comun(r):
    return S("¿Cuál es el menor denominador común de $\\dfrac{3}{4}$ y $\\dfrac{5}{6}$?", "$12$", [("$24$", "multiplica los denominadores"), ("$10$", "suma los denominadores"), ("$2$", "da el MCD")],
             "m.c.m.$(4,6)=12$.", "M") if r.random() < 2 else None


# 03 · simplificación
def e3_paso(r):
    q = fpropia(r, 9)
    if not q:
        return None
    k = r.choice([4, 6, 8, 9, 12])
    return E("Simplifica en dos pasos, dividiendo primero por $2$ o $3$, y escribe la fracción irreductible.", f"$\\dfrac{{{q.numerator * k}}}{{{q.denominator * k}}}$",
             f"$\\ro{{{t(q)}}}$", "M")


def e3_mcd(r):
    q = fpropia(r, 9)
    if not q:
        return None
    k = r.randint(6, 15)
    return E("Calcula el MCD del numerador y del denominador y simplifica en un solo paso.", f"$\\dfrac{{{q.numerator * k}}}{{{q.denominator * k}}}$",
             f"MCD $={k}$: $\\ro{{{t(q)}}}$", "M")


def e3_contexto(r):
    tot = r.choice([24, 36, 40, 48, 60])
    k = r.randint(4, tot - 4)
    q = F(k, tot)
    return E("Escribe la fracción y simplifícala al máximo.", f"De ${tot}$ estudiantes, ${k}$ practican deporte. ¿Qué fracción practica deporte?",
             f"$\\dfrac{{{k}}}{{{tot}}}=\\ro{{{t(q)}}}$", "B", "Modelar", "problema_rutinario")


def e3_minutos(r):
    m = r.choice([12, 18, 24, 36, 48, 50])
    return E("Escribe qué fracción de una hora es el tiempo indicado y simplifícala.", f"${m}$ minutos", f"$\\dfrac{{{m}}}{{60}}=\\ro{{{t(F(m, 60))}}}$", "B", "Representar")


def e3_irreductible(r):
    a, b = r.randint(5, 30), r.randint(31, 60)
    return E("Decide si la fracción es irreductible y justifica con el MCD.", f"$\\dfrac{{{a}}}{{{b}}}$",
             f"MCD $={gcd(a, b)}$: " + ("\\ro{es irreductible}." if gcd(a, b) == 1 else f"\\ro{{no lo es}}; se simplifica a ${t(F(a, b))}$."), "M", "Argumentar")


def e3_error(r):
    return E("Revisa la simplificación y corrígela.", "Tomás simplificó $\\dfrac{16}{64}$ tachando los $6$ y obtuvo $\\dfrac{1}{4}$.",
             "El resultado coincide por casualidad, pero tachar cifras no es simplificar: se divide por el MCD, $16$: $\\ro{\\dfrac{1}{4}}$.", "A", "Argumentar", "detecta_el_error") if r.random() < 2 else None


def e3_gramos(r):
    g = r.choice([250, 200, 750, 125, 400])
    return E("Escribe qué fracción de un kilogramo es la masa indicada y simplifícala.", f"${g}$ g", f"$\\dfrac{{{g}}}{{1000}}=\\ro{{{t(F(g, 1000))}}}$", "M", "Representar")


def e3_grande(r):
    q = fpropia(r, 9)
    if not q:
        return None
    k = r.choice([14, 18, 21, 24, 25])
    return E("Simplifica la fracción hasta su forma irreductible.", f"Fracción $\\dfrac{{{q.numerator * k}}}{{{q.denominator * k}}}$ (números grandes)", f"$\\ro{{{t(q)}}}$", "A")


def s3_contexto(r):
    tot = r.choice([24, 36, 40, 48])
    k = r.randint(4, tot - 4)
    q = F(k, tot)
    if q.denominator == tot:
        return None
    return S(f"De ${tot}$ personas, ${k}$ prefieren el té. ¿Qué fracción irreductible prefiere el té?", f"${t(q)}$",
             [(f"$\\dfrac{{{k}}}{{{tot}}}$", "no simplifica"), (f"${t(1 - q)}$", "da la fracción que no prefiere té"), (f"$\\dfrac{{{q.denominator}}}{{{q.numerator}}}$", "invierte la fracción")],
             f"$\\dfrac{{{k}}}{{{tot}}}={t(q)}$.", "M", "Modelar")


def s3_min(r):
    m = r.choice([12, 18, 24, 36, 48])
    q = F(m, 60)
    return S(f"¿Qué fracción irreductible de una hora son ${m}$ minutos?", f"${t(q)}$",
             [(f"$\\dfrac{{{m}}}{{100}}$", "usa $100$ minutos"), (f"$\\dfrac{{{m // 2}}}{{30}}$", "no simplifica al máximo"), (f"${t(1 - q)}$", "da lo que falta")],
             f"$\\dfrac{{{m}}}{{60}}={t(q)}$.", "M")


def s3_mcd(r):
    q = fpropia(r, 9)
    if not q:
        return None
    k = r.randint(6, 15)
    return S(f"¿Por qué número hay que dividir el numerador y el denominador de $\\dfrac{{{q.numerator * k}}}{{{q.denominator * k}}}$ para simplificarla en un paso?", f"${k}$",
             [("$2$", "divide por un divisor común que no es el mayor"), (f"${q.numerator * k}$", "divide por el numerador"), (f"${k * 2}$", "toma un número que no es divisor común")] if k != 2 else None,
             f"MCD $={k}$.", "M") if k % 2 == 0 and k != 2 else None


def s3_cual(r):
    q = fpropia(r, 9)
    if not q:
        return None
    k = r.randint(3, 9)
    return S(f"¿Cuál de las siguientes fracciones se simplifica a ${t(q)}$?", f"$\\dfrac{{{q.numerator * k}}}{{{q.denominator * k}}}$",
             [(f"$\\dfrac{{{q.numerator + k}}}{{{q.denominator + k}}}$", "suma el mismo número"), (f"$\\dfrac{{{q.numerator * k}}}{{{q.denominator * k + 1}}}$", "no revisa el denominador"), (f"$\\dfrac{{{q.denominator * k}}}{{{q.numerator * k}}}$", "invierte")],
             f"Dividiendo por ${k}$.", "B")


def s3_irr(r):
    return S("¿Cuál de las siguientes fracciones es irreductible?", "$\\dfrac{14}{27}$", [("$\\dfrac{14}{28}$", "no ve el factor $14$"), ("$\\dfrac{15}{27}$", "no ve el factor $3$"), ("$\\dfrac{21}{28}$", "no ve el factor $7$")],
             "MCD$(14,27)=1$.", "M") if r.random() < 2 else None


def s3_kg(r):
    g = r.choice([250, 200, 750, 400])
    return S(f"¿Qué fracción irreductible de un kilogramo son ${g}$ g?", f"${t(F(g, 1000))}$",
             [(f"$\\dfrac{{{g}}}{{100}}$", "usa $100$ g por kilo"), (f"$\\dfrac{{{g // 10}}}{{100}}$", "no simplifica al máximo"), (f"${t(1 - F(g, 1000))}$", "da lo que falta")],
             "$1$ kg $=1000$ g.", "M")


def s3_error(r):
    return S("Al simplificar $\\dfrac{18}{24}$ se obtuvo $\\dfrac{9}{12}$. ¿Qué se puede afirmar?", "Es correcta, pero no es irreductible",
             [("Es incorrecta", "no ve que dividió por $2$"), ("Es irreductible", "no ve el factor $3$ común"), ("No son equivalentes", "no comprueba")],
             "Falta dividir por $3$: $\\dfrac{3}{4}$.", "A", "Argumentar") if r.random() < 2 else None


# 04 · comparación
def e4_ordena(r):
    qs = list({fpropia(r, 9) for _ in range(6)} - {None})[:3]
    if len(qs) < 3:
        return None
    return E("Ordena las fracciones de mayor a menor usando un denominador común.", ",\\ ".join(f"${t(q)}$" for q in qs),
             "$\\ro{" + ">".join(t(q) for q in sorted(qs, reverse=True)) + "}$", "M")


def e4_entre(r):
    a = fpropia(r, 6)
    if not a:
        return None
    b = a + F(1, a.denominator)
    return E("Escribe una fracción que esté entre las dos dadas.", f"${t(a)}$ y ${t(b)}$", f"Por ejemplo $\\ro{{{t((a + b) / 2)}}}$ (el promedio).", "A", "Argumentar")


def e4_unidad(r):
    q = fpropia(r, 12)
    if not q:
        return None
    return E("Compara las fracciones usando cuánto le falta a cada una para completar $1$.", f"${t(q)}$ y $\\dfrac{{{q.numerator + 1}}}{{{q.denominator + 1}}}$",
             f"Faltan ${t(1 - q)}$ y ${t(1 - F(q.numerator + 1, q.denominator + 1))}$: es mayor \\ro{{${t(max(q, F(q.numerator + 1, q.denominator + 1)))}$}}.", "A", "Argumentar")


def e4_contexto(r):
    a, b = fpropia(r, 8), fpropia(r, 8)
    if not a or not b or a == b:
        return None
    return E("Compara las fracciones y responde con una oración.", f"Ana leyó ${t(a)}$ de un libro y Diego ${t(b)}$ del mismo libro. ¿Quién leyó más?",
             f"Leyó más \\ro{{{'Ana' if a > b else 'Diego'}}}.", "B", "Modelar", "problema_rutinario")


def e4_mitad(r):
    qs = [fpropia(r, 12) for _ in range(4)]
    if None in qs or len(set(qs)) < 4 or F(1, 2) in qs:
        return None
    return E("Clasifica las fracciones en mayores y menores que $\\dfrac{1}{2}$.", ",\\ ".join(f"${t(q)}$" for q in qs),
             "Mayores: $\\ro{" + ",\\ ".join(t(q) for q in qs if q > F(1, 2)) + "}$." if any(q > F(1, 2) for q in qs) else "Ninguna es mayor.", "B")


def s4_menor(r):
    qs = list({fpropia(r, 9) for _ in range(8)} - {None})[:4]
    if len(qs) < 4:
        return None
    m = min(qs)
    otros = [q for q in qs if q != m]
    return S("¿Cuál de las siguientes fracciones es la menor?", f"${t(m)}$", [(f"${t(q)}$", e) for q, e in zip(otros, ["compara solo numeradores", "compara solo denominadores", "elige la de mayor denominador"])],
             "Se comparan con un denominador común.", "M")


def s4_entre(r):
    return S("¿Qué fracción está entre $\\dfrac{1}{3}$ y $\\dfrac{1}{2}$?", "$\\dfrac{2}{5}$", [("$\\dfrac{1}{4}$", "elige una menor que $\\dfrac{1}{3}$"), ("$\\dfrac{2}{3}$", "elige una mayor que $\\dfrac{1}{2}$"), ("$\\dfrac{1}{6}$", "resta las fracciones")],
             "$\\dfrac{1}{3}<\\dfrac{2}{5}<\\dfrac{1}{2}$.", "A") if r.random() < 2 else None


def s4_contexto(r):
    a, b = fpropia(r, 8), fpropia(r, 8)
    if not a or not b or a == b or a.denominator == b.denominator:
        return None
    return S(f"Sofía pintó ${t(a)}$ de un muro y Lucas ${t(b)}$ de otro muro igual. ¿Quién pintó más?", "Sofía" if a > b else "Lucas",
             [("Lucas" if a > b else "Sofía", "compara solo los denominadores"), ("Pintaron lo mismo", "no compara"), ("No se puede saber", "cree que no se pueden comparar")],
             "Se comparan con un denominador común.", "B", "Modelar")


def s4_mitad(r):
    return S("¿Cuál de las siguientes fracciones es mayor que $\\dfrac{1}{2}$?", "$\\dfrac{5}{9}$", [("$\\dfrac{4}{9}$", "compara mal con la mitad"), ("$\\dfrac{3}{8}$", "elige la de menor denominador"), ("$\\dfrac{2}{5}$", "no compara con la mitad")],
             "$5$ es más que la mitad de $9$.", "B") if r.random() < 2 else None


def s4_mismo_num(r):
    n = r.randint(2, 7)
    a, b = r.sample(range(n + 1, 15), 2)
    return S(f"¿Cuál es mayor, $\\dfrac{{{n}}}{{{a}}}$ o $\\dfrac{{{n}}}{{{b}}}$?", f"$\\dfrac{{{n}}}{{{min(a, b)}}}$",
             [(f"$\\dfrac{{{n}}}{{{max(a, b)}}}$", "cree que mayor denominador da mayor fracción"), ("Son iguales", "mira solo el numerador"), ("No se pueden comparar", "cree que se necesita igual denominador")],
             "Con igual numerador, es mayor la de menor denominador.", "M", "Argumentar")


# 05 · impropias y mixtos
def e5_contexto(r):
    e, n, d = r.randint(1, 4), r.randint(1, 3), r.choice([4, 3, 2])
    if n >= d:
        return None
    return E("Escribe la cantidad como fracción impropia y como número mixto.", f"Se usaron ${e * d + n}$ cuartos de litro de leche." if d == 4 else f"Se comieron ${e * d + n}$ mitades de naranja." if d == 2 else f"Se usaron ${e * d + n}$ tercios de taza.",
             f"$\\ro{{\\dfrac{{{e * d + n}}}{{{d}}}={e}\\dfrac{{{n}}}{{{d}}}}}$", "B", "Representar")


def e5_recta(r):
    e, n, d = r.randint(1, 3), r.randint(1, 4), r.choice([3, 4, 5])
    if n >= d:
        return None
    return E("Indica entre qué números enteros consecutivos está la fracción impropia.", f"$\\dfrac{{{e * d + n}}}{{{d}}}$",
             f"Entre $\\ro{{{e}}}$ y $\\ro{{{e + 1}}}$, porque es ${e}\\dfrac{{{n}}}{{{d}}}$.", "M", "Representar")


def e5_ordena(r):
    a = F(r.randint(5, 15), r.choice([2, 3, 4]))
    b = F(r.randint(1, 3)) + F(r.randint(1, 3), 4)
    if a == b:
        return None
    return E("Compara la fracción impropia con el número mixto.", f"${t(a)}$ y ${t(b, True)}$",
             f"${t(a)}={t(a, True)}$: es mayor \\ro{{${t(max(a, b), True) if max(a, b) == b else t(a)}$}}.", "M", "Argumentar")


def e5_suma(r):
    e, n, d = r.randint(1, 4), r.randint(1, 5), r.choice([6, 7, 8])
    if n >= d:
        return None
    return E("Escribe el número mixto como suma de un entero y una fracción, y luego como fracción impropia.", f"${e}\\dfrac{{{n}}}{{{d}}}$",
             f"${e}+\\dfrac{{{n}}}{{{d}}}=\\dfrac{{{e * d}}}{{{d}}}+\\dfrac{{{n}}}{{{d}}}=\\ro{{\\dfrac{{{e * d + n}}}{{{d}}}}}$", "B")


def e5_error(r):
    e, n, d = r.randint(2, 5), r.randint(1, 4), r.choice([5, 6, 7])
    if n >= d:
        return None
    return E("Revisa la conversión y corrígela.", f"Benjamín escribió ${e}\\dfrac{{{n}}}{{{d}}}=\\dfrac{{{e + n}}}{{{d}}}$.",
             f"Sumó el entero al numerador sin multiplicarlo por el denominador: $\\ro{{\\dfrac{{{e * d + n}}}{{{d}}}}}$.", "A", "Argumentar", "detecta_el_error")


def e5_tiempo(r):
    h = r.choice([F(5, 4), F(7, 4), F(9, 4), F(5, 2), F(7, 2)])
    return E("Expresa el tiempo como número mixto de horas y luego en horas y minutos.", f"${t(h)}$ horas",
             f"${t(h, True)}$ h $=\\ro{{{int(h)}\\text{{ h }}{int((h - int(h)) * 60)}\\text{{ min}}}}$", "M", "Representar")


def e5_fraccion_entera(r):
    k, d = r.randint(2, 6), r.randint(2, 8)
    return E("Escribe el número natural como fracción con el denominador indicado.", f"${k}$ con denominador ${d}$", f"$\\ro{{\\dfrac{{{k * d}}}{{{d}}}}}$", "B")


def e5_cuantos(r):
    e, d = r.randint(2, 6), r.choice([3, 4, 5, 8])
    return E("Calcula cuántas partes de la fracción unitaria caben en el número mixto.", f"¿Cuántos $\\dfrac{{1}}{{{d}}}$ hay en ${e}\\dfrac{{1}}{{{d}}}$?",
             f"$\\ro{{{e * d + 1}}}$", "M")


def s5_tiempo(r):
    h = r.choice([F(5, 4), F(7, 4), F(5, 2)])
    return S(f"¿Cuántos minutos son ${t(h)}$ horas?", f"${int(h * 60)}$", [(f"${h.numerator * 10 + h.denominator}$", "junta numerador y denominador"), (f"${int(h) * 60}$", "olvida la fracción"),
                                                                      (f"${int(h) * 60 + h.numerator}$", "suma el numerador")], f"${t(h)}\\cdot60={int(h * 60)}$.", "M")


def s5_entre(r):
    e, n, d = r.randint(2, 5), r.randint(1, 4), r.choice([5, 6, 7])
    if n >= d:
        return None
    return S(f"¿Entre qué números enteros está $\\dfrac{{{e * d + n}}}{{{d}}}$?", f"${e}$ y ${e + 1}$",
             [(f"${e + 1}$ y ${e + 2}$", "redondea hacia arriba"), (f"${e - 1}$ y ${e}$", "redondea hacia abajo"), (f"${n}$ y ${d}$", "usa el numerador del mixto")], f"Es ${e}\\dfrac{{{n}}}{{{d}}}$.", "M")


def s5_error(r):
    e, n, d = r.randint(2, 5), r.randint(1, 4), r.choice([5, 6, 7])
    if n >= d:
        return None
    return S(f"¿Qué fracción impropia es igual a ${e}\\dfrac{{{n}}}{{{d}}}$?", f"$\\dfrac{{{e * d + n}}}{{{d}}}$",
             [(f"$\\dfrac{{{e + n}}}{{{d}}}$", "suma el entero al numerador"), (f"$\\dfrac{{{e * n}}}{{{d}}}$", "multiplica entero por numerador"), (f"$\\dfrac{{{e * d + n}}}{{{d * e}}}$", "multiplica también el denominador")],
             f"${e}\\cdot{d}+{n}={e * d + n}$.", "B")


def s5_mayor(r):
    return S("¿Cuál de los siguientes números es el mayor?", "$\\dfrac{11}{4}$", [("$2\\dfrac{1}{2}$", "compara solo la parte entera"), ("$\\dfrac{8}{3}$", "compara solo los numeradores"), ("$2\\dfrac{2}{3}$", "no convierte a una forma común")],
             "$\\dfrac{11}{4}=2{,}75$; $2{,}5$; $2{,}\\overline{6}$; $2{,}\\overline{6}$.", "A") if r.random() < 2 else None


def s5_cuantos(r):
    e, d = r.randint(2, 6), r.choice([3, 4, 5])
    return S(f"¿Cuántos $\\dfrac{{1}}{{{d}}}$ hay en ${e}\\dfrac{{2}}{{{d}}}$?", f"${e * d + 2}$", [(f"${e + 2}$", "suma entero y numerador"), (f"${e * d}$", "olvida la fracción"), (f"${2 * d}$", "multiplica numerador por denominador")],
             f"${e}$ enteros son ${e * d}$ partes, más $2$.", "M")


def s5_natural(r):
    k, d = r.randint(2, 6), r.randint(3, 8)
    return S(f"¿Qué fracción con denominador ${d}$ es igual a ${k}$?", f"$\\dfrac{{{k * d}}}{{{d}}}$", [(f"$\\dfrac{{{k}}}{{{d}}}$", "no multiplica"), (f"$\\dfrac{{{k + d}}}{{{d}}}$", "suma"), (f"$\\dfrac{{{d}}}{{{k}}}$", "invierte")],
             f"${k}=\\dfrac{{{k * d}}}{{{d}}}$.", "B")


# 06 · recta numérica
def s6_entre(r):
    d = r.choice([4, 5, 6, 8])
    return S(f"Si el segmento entre $0$ y $1$ se divide en ${d}$ partes iguales, ¿qué número está en la tercera marca después del $0$?", f"$\\dfrac{{3}}{{{d}}}$",
             [(f"$\\dfrac{{{d}}}{{3}}$", "invierte la fracción"), (f"$\\dfrac{{3}}{{{d + 1}}}$", "cuenta las marcas en vez de las partes"), ("$3$", "olvida el denominador")],
             f"Cada parte mide $\\dfrac{{1}}{{{d}}}$.", "M", "Representar")


def s6_medio(r):
    a, b = r.choice([(F(1, 4), F(3, 4)), (F(1, 3), F(2, 3)), (F(1, 2), F(1)), (F(2, 5), F(4, 5))])
    return S(f"¿Qué número está justo en la mitad entre ${t(a)}$ y ${t(b)}$ en la recta numérica?", f"${t((a + b) / 2)}$",
             [(f"${t(a + b)}$", "suma sin dividir"), (f"${t(b - a)}$", "da la distancia"), (f"${t((b - a) / 2)}$", "da la mitad de la distancia")],
             "Se promedian los extremos.", "A", "Representar")


def s6_mayor1(r):
    return S("En la recta numérica, ¿cuál de los siguientes números queda a la derecha de $1$?", "$\\dfrac{7}{6}$", [("$\\dfrac{6}{7}$", "invierte la fracción"), ("$\\dfrac{5}{6}$", "compara solo denominadores"), ("$\\dfrac{3}{4}$", "no compara con la unidad")],
             "Una fracción con numerador mayor que el denominador es mayor que $1$.", "B", "Representar") if r.random() < 2 else None


def s6_cerca(r):
    q = r.choice([F(5, 8), F(3, 8), F(7, 10), F(2, 9)])
    return S(f"¿A qué número entero está más cerca ${t(q)}$ en la recta numérica?", "$1$" if q > F(1, 2) else "$0$",
             [("$0$" if q > F(1, 2) else "$1$", "no compara con la mitad"), (f"${q.numerator}$", "usa el numerador"), (f"${q.denominator}$", "usa el denominador")],
             "Se compara con $\\dfrac{1}{2}$.", "B", "Representar")


# 08 · multiplicación
def s8_area(r):
    a, b = fpropia(r, 8), fpropia(r, 8)
    if not a or not b:
        return None
    return S(f"Un rectángulo mide ${t(a)}$ m por ${t(b)}$ m. ¿Cuál es su área?", f"${t(a * b)}$ m$^2$",
             [(f"${t(a + b)}$ m$^2$", "suma en vez de multiplicar"), (f"${t(2 * (a + b))}$ m$^2$", "calcula el perímetro"), (f"$\\dfrac{{{a.numerator * b.numerator}}}{{{a.denominator + b.denominator}}}$ m$^2$", "suma los denominadores")],
             f"${t(a)}\\cdot{t(b)}={t(a * b)}$.", "M", "Modelar")


def s8_de(r):
    q = r.choice([F(3, 4), F(2, 5), F(5, 6), F(3, 8)])
    n = q.denominator * r.randint(3, 10)
    return S(f"Un curso tiene ${n}$ estudiantes y ${t(q)}$ de ellos viajará de gira. ¿Cuántos viajarán?", f"${int(q * n)}$",
             [(f"${n // q.numerator if n % q.numerator == 0 else n - q.denominator}$", "divide por el numerador"), (f"${n - int(q * n)}$", "da los que no viajan"), (f"${n * q.numerator}$", "solo multiplica por el numerador")],
             f"${n}:{q.denominator}\\cdot{q.numerator}={int(q * n)}$.", "B", "Modelar")


def s8_mixto(r):
    a, b = F(r.randint(5, 9), 2), F(r.randint(4, 7), 3)
    return S(f"¿Cuál es el resultado de ${t(a, True)}\\cdot{t(b, True)}$?", f"${t(a * b, True)}$",
             [(f"${t(int(a) * int(b) + (a - int(a)) * (b - int(b)), True)}$", "multiplica partes enteras y fracciones por separado"), (f"${t(a + b, True)}$", "suma"), (f"${t(a * b + 1, True)}$", "se equivoca al convertir")],
             "Se convierten a fracciones impropias y se multiplican.", "A")


def s8_simplifica(r):
    return S("¿Cuál es el resultado de $\\dfrac{4}{9}\\cdot\\dfrac{3}{8}$ simplificado?", "$\\dfrac{1}{6}$", [("$\\dfrac{12}{72}$", "no simplifica"), ("$\\dfrac{7}{17}$", "suma numeradores y denominadores"), ("$\\dfrac{32}{27}$", "multiplica en cruz")],
             "$\\dfrac{12}{72}=\\dfrac{1}{6}$.", "M") if r.random() < 2 else None


def s8_de_de(r):
    return S("¿Cuánto es $\\dfrac{1}{2}$ de $\\dfrac{2}{3}$ de $60$?", "$20$", [("$40$", "calcula solo los dos tercios"), ("$30$", "calcula solo la mitad"), ("$10$", "divide dos veces por la mitad")],
             "$\\dfrac{2}{3}$ de $60$ es $40$; la mitad, $20$.", "A") if r.random() < 2 else None


# 09 · división
def e9_cuantas(r):
    d = r.choice([F(1, 4), F(1, 3), F(3, 4), F(2, 3)])
    n = r.randint(3, 12) * d.numerator
    return E("Resuelve con una división de fracciones y responde con una oración.", f"¿Cuántos vasos de ${t(d)}$ L se llenan con ${n}$ L de agua?",
             f"${n}:{t(d)}=\\ro{{{int(n / d)}}}$ vasos.", "M", "Modelar", "problema_rutinario")


# 10 · decimales finitos
def e10_ordenar(r):
    qs = r.sample([F(1, 4), F(3, 5), F(7, 20), F(1, 2), F(5, 8), F(2, 5)], 3)
    return E("Escribe cada fracción como decimal y ordénalas de menor a mayor.", ",\\ ".join(f"${t(q)}$" for q in qs),
             "$\\ro{" + "<".join(num(float(q)) for q in sorted(qs)) + "}$", "M")


def e10_fraccion(r):
    d = r.choice([0.25, 0.125, 0.6, 0.35, 0.08, 1.75])
    q = F(d).limit_denominator(1000)
    return E("Escribe el decimal como fracción decimal y luego simplifícala.", f"${num(d)}$", f"$\\ro{{{t(q)}}}$", "B")


def e10_amplifica(r):
    q = r.choice([F(3, 20), F(7, 25), F(9, 50), F(11, 20), F(3, 125)])
    den = 1000 if q.denominator == 125 else 100
    return E("Amplifica la fracción a una potencia de $10$ y escribe el decimal.", f"${t(q)}$", f"$\\dfrac{{{int(q * den)}}}{{{den}}}=\\ro{{{num(float(q))}}}$", "M")


def e10_compara(r):
    q = r.choice([F(3, 8), F(2, 5), F(7, 20)])
    d = round(float(q) + r.choice([-0.05, 0.05]), 3)
    return E("Compara la fracción y el decimal convirtiendo la fracción a decimal.", f"${t(q)}$ y ${num(d)}$",
             f"${t(q)}={num(float(q))}$: es mayor \\ro{{${num(d) if d > float(q) else t(q)}$}}.", "B")


def e10_dinero(r):
    q = r.choice([F(1, 4), F(3, 4), F(1, 5), F(2, 5)])
    return E("Escribe la fracción de un billete de $\\$1{.}000$ como decimal de mil y en pesos.", f"${t(q)}$ de $\\$1{{.}}000$",
             f"${num(float(q))}\\cdot1000=\\ro{{\\${num(int(q * 1000))}}}$", "B", "Modelar")


def e10_recta(r):
    q = r.choice([F(3, 4), F(2, 5), F(1, 8), F(7, 10)])
    return E("Ubica el número en la recta numérica entre $0$ y $1$ indicando entre qué décimas está.", f"${t(q)}$",
             f"${t(q)}={num(float(q))}$: entre $\\ro{{{num(int(float(q) * 10) / 10)}}}$ y $\\ro{{{num(int(float(q) * 10) / 10 + 0.1)}}}$." if float(q) * 10 % 1 else f"Justo en $\\ro{{{num(float(q))}}}$.", "M", "Representar")


def s10_fraccion(r):
    d = r.choice([0.25, 0.125, 0.6, 0.35, 0.08])
    q = F(d).limit_denominator(1000)
    return S(f"¿Qué fracción irreductible es igual a ${num(d)}$?", f"${t(q)}$",
             [(f"$\\dfrac{{{str(d).split('.')[1]}}}{{10}}$", "usa siempre denominador $10$"), (f"$\\dfrac{{1}}{{{int(d * 100)}}}$", "pone las cifras en el denominador"), (f"$\\dfrac{{{int(d * 100)}}}{{1000}}$", "usa una potencia de 10 equivocada")],
             f"${num(d)}={t(q)}$.", "M")


def s10_mayor(r):
    q = r.choice([F(3, 8), F(2, 5), F(7, 20)])
    return S(f"¿Qué número es mayor que ${t(q)}$?", f"${num(round(float(q) + 0.05, 3))}$",
             [(f"${num(round(float(q) - 0.05, 3))}$", "compara mal los decimales"), (f"${num(float(q))}$", "da un número igual"), (f"$0{{,}}{q.numerator}$", "lee el numerador como decimal")],
             f"${t(q)}={num(float(q))}$.", "M")


def s10_dinero(r):
    q = r.choice([F(1, 4), F(3, 4), F(2, 5)])
    return S(f"¿Cuántos pesos son ${t(q)}$ de $\\$1{{.}}000$?", f"$\\${num(int(q * 1000))}$",
             [(f"$\\${q.numerator * 100 + 5}$" if q.numerator * 100 in (int(1000 / q.denominator), 1000 - int(q * 1000)) else f"$\\${q.numerator * 100}$", "toma el numerador como centenas"), (f"$\\${int(1000 / q.denominator)}$", "olvida multiplicar por el numerador"), (f"$\\${q.numerator}{q.denominator}0$", "junta numerador y denominador")],
             f"${num(float(q))}\\cdot1000$.", "B")


def s10_amplifica(r):
    return S("¿Por qué número conviene amplificar $\\dfrac{7}{25}$ para escribirla como decimal?", "$4$", [("$10$", "multiplica por diez sin revisar"), ("$25$", "eleva el denominador"), ("$7$", "usa el numerador")],
             "$\\dfrac{7}{25}=\\dfrac{28}{100}=0{,}28$.", "A", "Argumentar") if r.random() < 2 else None


def s10_orden(r):
    return S("¿Cuál es el orden de menor a mayor de $0{,}5$, $\\dfrac{2}{5}$ y $0{,}45$?", "$\\dfrac{2}{5}<0{,}45<0{,}5$",
             [("$0{,}45<0{,}5<\\dfrac{2}{5}$", "no convierte la fracción"), ("$0{,}5<0{,}45<\\dfrac{2}{5}$", "compara por cantidad de cifras"), ("$\\dfrac{2}{5}<0{,}5<0{,}45$", "ordena mal los decimales")],
             "$\\dfrac{2}{5}=0{,}4$.", "M") if r.random() < 2 else None


# 11 · operaciones con decimales
def e11_vuelto(r):
    a = r.randint(1500, 9999)
    return E("Calcula el vuelto usando decimales en miles de pesos.", f"Pagas con $\\$10{{.}}000$ una compra de $\\${num(a)}$.", f"$10-{num(a / 1000)}=\\ro{{{num((10000 - a) / 1000)}}}$ mil pesos.", "B", "Modelar", "problema_rutinario")


# 12 · combinadas
def s12_parentesis(r):
    a, b, c = F(1, r.choice([2, 3])), F(1, r.choice([4, 6])), F(r.randint(2, 4))
    return S(f"¿Cuál es el resultado de $\\left({t(a)}+{t(b)}\\right)\\cdot{t(c)}$?", f"${t((a + b) * c)}$",
             [(f"${t(a + b * c)}$", "multiplica antes de sumar el paréntesis"), (f"${t(a * c + b)}$", "multiplica solo el primer término"), (f"${t(a + b + c)}$", "suma todo")],
             "Primero el paréntesis.", "M")


def s12_orden(r):
    a, b, c = F(1, 2), F(r.randint(1, 3), 4), F(r.randint(2, 3))
    return S(f"¿Cuál es el resultado de ${t(a)}+{t(b)}\\cdot{t(c)}$?", f"${t(a + b * c)}$",
             [(f"${t((a + b) * c)}$", "suma antes de multiplicar"), (f"${t(a + b + c)}$", "suma todo"), (f"${t(a * b * c)}$", "multiplica todo")], "La multiplicación va antes.", "M")


def s12_div(r):
    a, b = F(r.randint(1, 3), 4), F(1, 2)
    return S(f"¿Cuál es el resultado de $1-{t(a)}:{t(b)}$?", f"${t(1 - a / b)}$",
             [(f"${t((1 - a) / b)}$", "resta antes de dividir"), (f"${t(1 - a * b)}$", "multiplica en vez de dividir"), (f"${t(1 - b / a)}$", "invierte la división")], "La división va antes.", "A")


def s12_decimal(r):
    return S("¿Cuál es el resultado de $0{,}5+\\dfrac{1}{4}\\cdot2$?", "$1$", [("$1{,}5$", "suma antes de multiplicar"), ("$0{,}75$", "olvida multiplicar por 2"), ("$2{,}75$", "multiplica todo por 2")],
             "$\\dfrac{1}{4}\\cdot2=0{,}5$ y $0{,}5+0{,}5=1$.", "M") if r.random() < 2 else None


def s12_contexto(r):
    return S("Tenía $\\$12{.}000$, gasté $\\dfrac{1}{3}$ en un libro y la mitad de lo que quedó en comida. ¿Cuánto me queda?", "$\\$4{.}000$",
             [("$\\$2{.}000$", "calcula la mitad del total"), ("$\\$6{.}000$", "resta solo la mitad"), ("$\\$8{.}000$", "olvida la comida")],
             "Libro $4{.}000$; quedan $8{.}000$; comida $4{.}000$; quedan $4{.}000$.", "A", "Modelar") if r.random() < 2 else None


def s12_cuadrado(r):
    return S("¿Cuál es el resultado de $\\left(\\dfrac{1}{2}\\right)^2+\\dfrac{1}{4}$?", "$\\dfrac{1}{2}$", [("$\\dfrac{1}{4}$", "olvida un término"), ("$\\dfrac{3}{4}$", "eleva mal"), ("$1$", "multiplica por 2 en vez de elevar")],
             "$\\dfrac{1}{4}+\\dfrac{1}{4}=\\dfrac{1}{2}$.", "M") if r.random() < 2 else None


PLANTILLAS = {
    1: {"sm": [s1_mitad, s1_parte, s1_curso, s1_tiempo, s1_entero, s1_cual_no]},
    2: {"ej": [e2_den, e2_num, e2_tres, e2_verifica, e2_porcentaje, e2_comun], "sm": [s2_den, s2_falta_num, s2_noeq, s2_porc, s2_comun, s2_cruz]},
    3: {"ej": [e3_contexto, e3_minutos, e3_gramos, e3_paso, e3_mcd, e3_irreductible, e3_grande, e3_error], "sm": [s3_cual, s3_contexto, s3_min, s3_kg, s3_irr, s3_mcd, s3_error]},
    4: {"ej": [e4_contexto, e4_mitad, e4_ordena, e4_unidad, e4_entre], "sm": [s4_mitad, s4_contexto, s4_menor, s4_mismo_num, s4_entre]},
    5: {"ej": [e5_fraccion_entera, e5_suma, e5_contexto, e5_recta, e5_cuantos, e5_tiempo, e5_ordena, e5_error], "sm": [s5_natural, s5_error, s5_entre, s5_tiempo, s5_cuantos, s5_mayor]},
    6: {"sm": [s6_mayor1, s6_cerca, s6_entre, s6_medio]},
    8: {"sm": [s8_de, s8_area, s8_simplifica, s8_mixto, s8_de_de]},
    9: {"ej": [e9_cuantas]},
    10: {"ej": [e10_fraccion, e10_dinero, e10_amplifica, e10_compara, e10_ordenar, e10_recta], "sm": [s10_dinero, s10_fraccion, s10_mayor, s10_amplifica, s10_orden]},
    11: {"ej": [e11_vuelto]},
    12: {"sm": [s12_orden, s12_parentesis, s12_decimal, s12_div, s12_cuadrado, s12_contexto]},
}
