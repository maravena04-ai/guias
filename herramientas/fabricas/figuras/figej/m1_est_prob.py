"""1M-EST-PROB · Reglas de probabilidad: ejercicios con diagramas de Venn, urnas, ruletas y árboles."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from fractions import Fraction as Q

import est as E
from comun import NOMBRES, enun, plantilla, ro, sol
from datos_comun import arbol, fr, ruleta, urna, venn

COLORES = [("R", "roja", "rojo"), ("A", "azul", "azul"), ("V", "verde", "verde"), ("N", "naranja", "naranjo")]
VENN = [("Fútbol", "Música", "estudiantes", "juegan fútbol", "toman música"), ("Perro", "Gato", "familias", "tienen perro", "tienen gato"),
        ("Inglés", "Francés", "personas", "hablan inglés", "hablan francés")]


def pf(q):
    q = Q(q)
    return f"$\\frac{{{q.numerator}}}{{{q.denominator}}}$" if q.denominator != 1 else f"${q.numerator}$"


def rp(q):
    return ro(fr(q))


def dos_ruletas(a, b):
    t1, t2 = ruleta(a), ruleta(b)
    c1, c2 = t1.split("\n", 1)[1].rsplit("\n", 1)[0], t2.split("\n", 1)[1].rsplit("\n", 1)[0]
    return E.tikz([c1, "\\begin{scope}[shift={(3.4,0)}]", c2, "\\end{scope}"])


def una_urna(r, k=2):
    cs = r.sample(COLORES, k)
    cuentas = [(l, r.randint(2, 5), c) for l, _, c in cs]
    tz, _ = urna(cuentas)
    ley = ", ".join(f"{l}: {nom}" for l, nom, _ in cs)
    return cs, [n for _, n, _ in cuentas], tz, ley


def venn_dat(r):
    ta, tb, quien, va, vb = r.choice(VENN)
    na, nb, nab, nf = r.randint(3, 10), r.randint(3, 10), r.randint(2, 6), r.randint(1, 6)
    return ta, tb, quien, va, vb, na, nb, nab, nf


# ================================================================== 01 · Unión, intersección y complemento
@plantilla("Eventos en un diagrama de Venn", "Usa el diagrama de Venn para calcular las probabilidades.", habilidad="Representar")
def p01_venn(r, F, dif):
    ta, tb, quien, va, vb, na, nb, nab, nf = venn_dat(r)
    n = na + nb + nab + nf
    m = F(venn(na, nb, nab, nf, ta, tb))
    return {"enunciado": enun(f"El diagrama muestra cuántos {quien} {va} y cuántos {vb}. Se elige uno al azar.", m,
            [f"$P(\\text{{{ta}}}\\cap\\text{{{tb}}})$", f"$P(\\text{{{ta}}}\\cup\\text{{{tb}}})$", f"$P(\\text{{no {ta}}})$"]),
            "solucion": sol(f"${rp(Q(nab, n))}$", f"${rp(Q(na + nb + nab, n))}$", f"${rp(Q(nb + nf, n))}$"), "dificultad": "M"}


@plantilla("Complemento con una urna", "Calcula la probabilidad del evento y la de su complemento.", habilidad="Resolver problemas")
def p01_urna(r, F, dif):
    cs, ns, tz, ley = una_urna(r, 3)
    m = F(tz)
    n = sum(ns)
    return {"enunciado": enun(f"Se saca una bolita al azar de la urna ({ley}).", m, [f"¿Cuál es la probabilidad de que sea {cs[0][1]}?",
            f"¿Cuál es la probabilidad de que no sea {cs[0][1]}?", "¿Cuánto suman ambas probabilidades?"]),
            "solucion": sol(f"${rp(Q(ns[0], n))}$", f"${rp(Q(n - ns[0], n))}$", f"${ro(1)}$"), "dificultad": "B"}


@plantilla("Unión e intersección con una ruleta", "Escribe los eventos como conjuntos y calcula su probabilidad.", habilidad="Representar")
def p01_ruleta(r, F, dif):
    k = r.choice([6, 8])
    m = F(ruleta(list(range(1, k + 1))))
    A = {x for x in range(1, k + 1) if x % 2 == 0}
    lim = r.choice([3, 4, 5])
    B = {x for x in range(1, k + 1) if x > lim}
    c = lambda S: "\\{" + ",".join(map(str, sorted(S))) + "\\}"  # noqa: E731
    return {"enunciado": enun(f"Se gira la ruleta. $A$: sale par; $B$: sale mayor que ${lim}$.", m, ["Escribe $A\\cap B$ y $A\\cup B$.", "Calcula $P(A\\cap B)$ y $P(A\\cup B)$."]),
            "solucion": sol(f"$A\\cap B={ro(c(A & B))}$, $A\\cup B={ro(c(A | B))}$", f"${rp(Q(len(A & B), k))}$ y ${rp(Q(len(A | B), k))}$"), "dificultad": "M"}


# ================================================================== 02 · Regla aditiva
@plantilla("Regla aditiva con el diagrama de Venn", "Aplica la regla aditiva y compruébala con el diagrama.", habilidad="Resolver problemas")
def p02_venn(r, F, dif):
    ta, tb, quien, va, vb, na, nb, nab, nf = venn_dat(r)
    n = na + nb + nab + nf
    m = F(venn(na, nb, nab, nf, ta, tb))
    return {"enunciado": enun(f"Se elige al azar uno de los {quien} del diagrama. Calcula la probabilidad de que {va} o {vb} usando $P(A\\cup B)=P(A)+P(B)-P(A\\cap B)$.", m),
            "solucion": f"$\\dfrac{{{na + nab}}}{{{n}}}+\\dfrac{{{nb + nab}}}{{{n}}}-\\dfrac{{{nab}}}{{{n}}}={rp(Q(na + nb + nab, n))}$", "dificultad": "M"}


@plantilla("Eventos excluyentes con una urna", "Decide si los eventos son excluyentes y calcula la probabilidad de la unión.", habilidad="Argumentar")
def p02_urna(r, F, dif):
    cs, ns, tz, ley = una_urna(r, 3)
    m = F(tz)
    n = sum(ns)
    return {"enunciado": enun(f"Se saca una bolita de la urna ({ley}).", m, [f"¿Pueden ocurrir a la vez «sale {cs[0][1]}» y «sale {cs[1][1]}»?",
            f"¿Cuál es la probabilidad de que salga {cs[0][1]} o {cs[1][1]}?"]),
            "solucion": sol(f"{ro('no')}: son excluyentes", f"${fr(Q(ns[0], n))}+{fr(Q(ns[1], n))}={rp(Q(ns[0] + ns[1], n))}$"),
            "dificultad": "B" if dif == "B" else "M"}


@plantilla("Detecta el error: contar dos veces", "Explica el error al usar la regla aditiva y corrígelo.", actividad="detecta_el_error", habilidad="Argumentar")
def p02_error(r, F, dif):
    ta, tb, quien, va, vb, na, nb, nab, nf = venn_dat(r)
    n = na + nb + nab + nf
    m = F(venn(na, nb, nab, nf, ta, tb))
    nom = r.choice(NOMBRES)
    return {"enunciado": enun(f"{nom} calcula $P(\\text{{{ta}}}\\cup\\text{{{tb}}})=\\dfrac{{{na + nab}}}{{{n}}}+\\dfrac{{{nb + nab}}}{{{n}}}=\\dfrac{{{na + nb + 2 * nab}}}{{{n}}}$.", m),
            "solucion": f"Los ${nab}$ del centro se contaron dos veces; hay que restar $P(\\text{{{ta}}}\\cap\\text{{{tb}}})$: $P={rp(Q(na + nb + nab, n))}$.", "dificultad": "M"}


# ================================================================== 03 · Eventos independientes
@plantilla("Dos ruletas independientes", "Calcula la probabilidad con la regla multiplicativa.", habilidad="Resolver problemas")
def p03_ruletas(r, F, dif):
    a = list(range(1, r.choice([4, 5, 6]) + 1))
    b = ["A", "B", "C"][:r.choice([2, 3])]
    m = F(dos_ruletas(a, b))
    lim = r.choice([2, 3])
    pa = Q(len([x for x in a if x > lim]), len(a))
    return {"enunciado": enun(f"Se giran las dos ruletas. ¿Cuál es la probabilidad de obtener un número mayor que ${lim}$ y la letra A?", m),
            "solucion": f"Son independientes: ${fr(pa)}\\cdot{fr(Q(1, len(b)))}={rp(pa / len(b))}$", "dificultad": "M"}


@plantilla("Con reposición: árbol de probabilidades", "Completa las probabilidades del árbol y calcula.", habilidad="Representar")
def p03_arbol(r, F, dif):
    cs, ns, tz, ley = una_urna(r, 2)
    n = sum(ns)
    p = [Q(x, n) for x in ns]
    niv = [[(cs[0][0], pf(p[0])), (cs[1][0], pf(p[1]))]] * 2
    m = F(arbol(niv))
    return {"enunciado": enun(f"Una urna tiene ${ns[0]}$ bolitas {cs[0][1]}s ({cs[0][0]}) y ${ns[1]}$ {cs[1][1]}s ({cs[1][0]}). Se saca una, se devuelve y se saca otra.", m,
            [f"¿Cuál es la probabilidad de sacar dos {cs[0][1]}s?", "¿Cuál es la probabilidad de sacar una de cada color?"]),
            "solucion": sol(f"${rp(p[0] ** 2)}$", f"$2\\cdot{fr(p[0])}\\cdot{fr(p[1])}={rp(2 * p[0] * p[1])}$"), "dificultad": "M"}


@plantilla("Moneda y dado", "Usa la regla multiplicativa para eventos independientes.", habilidad="Resolver problemas")
def p03_moneda(r, F, dif):
    m = F(arbol([[("C", "$\\frac12$"), ("S", "$\\frac12$")], [("par", "$\\frac12$"), ("impar", "$\\frac12$")]]))
    k = r.choice([5, 6])
    return {"enunciado": enun("Se lanza una moneda y un dado.", m, ["¿Cuál es la probabilidad de obtener sello y un número par?",
            f"¿Cuál es la probabilidad de obtener cara y un ${k}$?"]),
            "solucion": sol(f"$\\frac12\\cdot\\frac12={ro('\\dfrac{1}{4}')}$", f"$\\frac12\\cdot\\frac16={ro('\\dfrac{1}{12}')}$"), "dificultad": "B" if dif == "B" else "M"}


# ================================================================== 04 · Eventos dependientes
@plantilla("Sin reposición: árbol de probabilidades", "Usa el árbol para calcular la probabilidad sin reposición.", habilidad="Resolver problemas")
def p04_arbol(r, F, dif):
    cs, ns, tz, ley = una_urna(r, 2)
    a, b = ns
    n = a + b
    niv = [[(cs[0][0], pf(Q(a, n))), (cs[1][0], pf(Q(b, n)))],
           [[(cs[0][0], pf(Q(a - 1, n - 1))), (cs[1][0], pf(Q(b, n - 1)))], [(cs[0][0], pf(Q(a, n - 1))), (cs[1][0], pf(Q(b - 1, n - 1)))]]]
    m = F(arbol(niv))
    return {"enunciado": enun(f"Una urna tiene ${a}$ bolitas {cs[0][1]}s ({cs[0][0]}) y ${b}$ {cs[1][1]}s ({cs[1][0]}). Se sacan dos, sin devolver la primera.", m,
            [f"¿Cuál es la probabilidad de que ambas sean {cs[0][1]}s?", "¿Por qué cambian las probabilidades en la segunda extracción?"]),
            "solucion": sol(f"${fr(Q(a, n))}\\cdot{fr(Q(a - 1, n - 1))}={rp(Q(a * (a - 1), n * (n - 1)))}$", f"queda {ro('una bolita menos')} en la urna"), "dificultad": "M"}


@plantilla("Urna sin reposición", "Calcula la probabilidad de los eventos dependientes.", habilidad="Resolver problemas")
def p04_urna(r, F, dif):
    cs, ns, tz, ley = una_urna(r, 2)
    m = F(tz)
    a, b = ns
    n = a + b
    return {"enunciado": enun(f"Se sacan dos bolitas de la urna ({ley}), una tras otra y sin devolver. ¿Cuál es la probabilidad de que la primera sea {cs[0][1]} y la segunda {cs[1][1]}?", m),
            "solucion": f"${fr(Q(a, n))}\\cdot{fr(Q(b, n - 1))}={rp(Q(a * b, n * (n - 1)))}$", "dificultad": "M"}


@plantilla("Detecta el error: tratar como independientes", "Explica el error y corrige el cálculo.", actividad="detecta_el_error", habilidad="Argumentar")
def p04_error(r, F, dif):
    cs, ns, tz, ley = una_urna(r, 2)
    m = F(tz)
    a, b = ns
    n = a + b
    nom = r.choice(NOMBRES)
    return {"enunciado": enun(f"Se sacan dos bolitas sin reposición ({ley}). {nom} calcula la probabilidad de dos {cs[0][1]}s como $\\left({fr(Q(a, n))}\\right)^2={fr(Q(a * a, n * n))}$.", m),
            "solucion": f"Sin reposición la segunda probabilidad cambia: ${fr(Q(a, n))}\\cdot{fr(Q(a - 1, n - 1))}={rp(Q(a * (a - 1), n * (n - 1)))}$.", "dificultad": "M"}


# ================================================================== 07 · Problemas
@plantilla("¿Es justo el juego?", "Calcula las probabilidades y decide si el juego es justo.", actividad="problema_rutinario", habilidad="Argumentar")
def p07_justo(r, F, dif):
    a, b = [1, 2, 3], [1, 2, 3, r.choice([3, 4])]
    m = F(dos_ruletas(a, b))
    par = sum(1 for x in a for y in b if (x + y) % 2 == 0)
    tot = len(a) * len(b)
    nom1, nom2 = r.sample(NOMBRES, 2)
    return {"enunciado": enun(f"Se giran las ruletas y se suman los números. Gana {nom1} si la suma es par y {nom2} si es impar. ¿Es justo el juego?", m),
            "solucion": f"$P(\\text{{par}})={fr(Q(par, tot))}$ y $P(\\text{{impar}})={fr(Q(tot - par, tot))}$: " +
                        (ro("es justo") if 2 * par == tot else f"{ro('no es justo')}, favorece a {nom1 if 2 * par > tot else nom2}") + ".",
            "dificultad": "A"}


@plantilla("Problema con el árbol", "Usa el árbol para resolver el problema combinando reglas.", actividad="problema_rutinario", habilidad="Resolver problemas")
def p07_arbol(r, F, dif):
    pl = r.choice([Q(1, 4), Q(3, 10), Q(2, 5)])
    pt = r.choice([Q(1, 5), Q(1, 10)])
    pn = r.choice([Q(1, 20), Q(1, 25)])
    niv = [[("Llueve", pf(pl)), ("No llueve", pf(1 - pl))], [[("Tarde", pf(pt)), ("A tiempo", pf(1 - pt))], [("Tarde", pf(pn)), ("A tiempo", pf(1 - pn))]]]
    m = F(arbol(niv))
    p = pl * pt + (1 - pl) * pn
    return {"enunciado": enun("El árbol muestra la probabilidad de que llueva y de que el bus llegue tarde en cada caso. ¿Cuál es la probabilidad de que el bus llegue tarde?", m),
            "solucion": f"${fr(pl)}\\cdot{fr(pt)}+{fr(1 - pl)}\\cdot{fr(pn)}={rp(p)}$", "dificultad": "A"}


@plantilla("Problema con el diagrama de Venn", "Completa el diagrama de Venn con los datos y responde.", actividad="problema_no_rutinario", habilidad="Modelar")
def p07_venn(r, F, dif):
    ta, tb, quien, va, vb, na, nb, nab, nf = venn_dat(r)
    n = na + nb + nab + nf
    m = F(venn("?", "?", nab, "?", ta, tb))
    return {"enunciado": enun(f"De ${n}$ {quien}, ${na + nab}$ {va}, ${nb + nab}$ {vb} y ${nab}$ hacen ambas cosas. Completa el diagrama.", m,
            ["¿Cuántos no hacen ninguna de las dos?", f"Si se elige uno al azar, ¿cuál es la probabilidad de que solo {va.replace('juegan', 'juegue').replace('toman', 'tome').replace('tienen', 'tenga').replace('hablan', 'hable')}?"]),
            "solucion": sol(f"${n}-{na + nb + nab}={ro(nf)}$", f"${rp(Q(na, n))}$"), "dificultad": "A"}


PLANTILLAS = {
    "01": [p01_venn, p01_urna, p01_ruleta],
    "02": [p02_venn, p02_urna, p02_error],
    "03": [p03_ruletas, p03_arbol, p03_moneda],
    "04": [p04_arbol, p04_urna, p04_error],
    "07": [p07_justo, p07_arbol, p07_venn],
}
