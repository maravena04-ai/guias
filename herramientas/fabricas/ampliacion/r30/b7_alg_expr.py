"""Regla 30 · 7B-ALG-EXPR (expresiones algebraicas): alternativas nuevas para término algebraico y clasificación."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from util import S, fr


def termino(r, letras="xyab", maxe=4, nlet=2):
    """(coeficiente, [(letra, exponente)]) y su texto LaTeX."""
    par = r.choice([("x", "y"), ("a", "b"), ("m", "n")] if letras == "xyab" else [tuple(letras)])
    exps = [(l, r.randint(1, maxe)) for l in par[:nlet]]
    c = r.choice([2, 3, 4, 5, 6, 7, 8, 9]) * r.choice([1, -1])
    return c, exps


def tex_t(c, exps):
    lit = "".join(l + (f"^{e}" if e > 1 else "") for l, e in exps)
    s = "" if c == 1 else "-" if c == -1 else str(c)
    return s + lit


def lit(exps):
    return "".join(l + (f"^{e}" if e > 1 else "") for l, e in exps)


def grado(exps):
    return sum(e for _, e in exps)


# ------------------------------------------------------------------ 01 · término algebraico
def t_coef(r):
    c, ex = termino(r)
    return S(f"¿Cuál es el coeficiente numérico del término ${tex_t(c, ex)}$?", f"${c}$",
             [(f"${-c}$", "olvida el signo del coeficiente"), (f"${lit(ex)}$", "confunde el coeficiente con la parte literal"),
              (f"${grado(ex)}$", "da el grado del término")],
             f"El coeficiente es el número que multiplica a las letras, con su signo: ${c}$.", "B")


def t_grado5(r):
    obj = r.choice([4, 5, 6])
    ok = [("x", 2), ("y", obj - 2)]
    m1 = [("x", obj - 1)]
    m2 = [("a", 2), ("b", obj - 1)]
    m3 = [("x", obj + 1), ("y", 1)]
    return S(f"¿Cuál de los siguientes términos tiene grado ${obj}$?", f"$3{lit(ok)}$",
             [(f"${obj}{lit(m1)}$", f"confunde el coeficiente ${obj}$ con el grado"),
              (f"$-2{lit(m2)}$", "suma mal los exponentes"),
              (f"$5{lit(m3)}$", "considera solo el exponente de una letra")],
             f"El grado es la suma de los exponentes de las letras: ${lit(ok)}$ tiene grado $2+{obj - 2}={obj}$.", "M")


def t_construir(r):
    c, ex = termino(r)
    while abs(c) == 1:
        c, ex = termino(r)
    return S(f"¿Qué término tiene coeficiente numérico ${c}$ y parte literal ${lit(ex)}$?", f"${tex_t(c, ex)}$",
             [(f"${tex_t(-c, ex)}$", "cambia el signo del coeficiente"),
              (f"${c}+{lit(ex)}$", "suma el coeficiente en vez de multiplicarlo"),
              (f"${tex_t(c, [(l, e + 1) for l, e in ex])}$", "aumenta los exponentes")],
             f"Coeficiente por parte literal: ${tex_t(c, ex)}$.", "M", "Representar")


def t_suma(r):
    c, ex = termino(r, maxe=5)
    g = grado(ex)
    return S(f"Si $c$ es el coeficiente numérico y $g$ el grado del término ${tex_t(c, ex)}$, ¿cuánto vale $c+g$?", f"${c + g}$",
             [(f"${-c + g}$", "olvida el signo del coeficiente"), (f"${c + len(ex)}$", "cuenta las letras en vez de sumar los exponentes"),
              (f"${c * g}$", "multiplica en vez de sumar")],
             f"$c={c}$ y $g={'+'.join(str(e) for _, e in ex)}={g}$, así $c+g={c + g}$.", "A", "Argumentar")


def t_semejante(r):
    c, ex = termino(r)
    otro = r.choice([2, 3, 5, 7]) * r.choice([1, -1])
    if otro == c:
        return None
    (l1, e1), (l2, e2) = ex
    return S(f"¿Cuál de los siguientes términos tiene la misma parte literal que ${tex_t(c, ex)}$?", f"${tex_t(otro, ex)}$",
             [(f"${tex_t(c, [(l1, e2), (l2, e1)])}$", "intercambia los exponentes de las letras"),
              (f"${tex_t(c, [(l1, e1)])}$", "omite una de las letras"),
              (f"${tex_t(otro, [(l1, e1 + 1), (l2, e2)])}$", "no compara los exponentes")],
             "La parte literal son las mismas letras con los mismos exponentes; el coeficiente puede cambiar.", "M")


# ------------------------------------------------------------------ 03 · clasificación y grado
def poli(r, n):
    """n términos con grados distintos; devuelve (texto, grado)."""
    ts, gs = [], []
    usados = set()
    while len(ts) < n:
        c, ex = termino(r, letras="xy", maxe=4, nlet=r.choice([1, 2]))
        g = grado(ex)
        if lit(ex) in usados:
            continue
        usados.add(lit(ex))
        ts.append((c, ex))
        gs.append(g)
    txt = ""
    for k, (c, ex) in enumerate(ts):
        t = tex_t(c, ex)
        txt += t if k == 0 or t.startswith("-") else "+" + t
    return txt, max(gs), gs


def t_grado_poli(r):
    txt, g, gs = poli(r, 3)
    if len(set(gs)) < 3:
        return None
    return S(f"¿Cuál es el grado de la expresión ${txt}$?", f"${g}$",
             [(f"${sum(gs)}$", "suma los grados de todos los términos"), (f"${gs[0]}$", "da el grado del primer término"),
              (f"${min(gs)}$", "da el menor grado")],
             f"El grado de un polinomio es el mayor grado de sus términos: ${g}$.", "M")


def t_cuantos(r):
    n = r.choice([3, 4])
    txt, _, _ = poli(r, n)
    nom = {3: "trinomio", 4: "polinomio de cuatro términos"}[n]
    return S(f"¿Cómo se clasifica la expresión ${txt}$ según su número de términos?", nom.capitalize(),
             [("Monomio", "cuenta solo las letras distintas"), ("Binomio", "agrupa términos que no son semejantes"),
              ("Polinomio de cinco términos" if n == 4 else "Polinomio de cuatro términos", "cuenta también los exponentes")],
             f"Tiene ${n}$ términos separados por $+$ o $-$: es un {nom}.", "B", "Representar")


def t_trinomio(r):
    a, b = r.randint(2, 9), r.randint(2, 9)
    return S("¿Cuál de las siguientes expresiones es un trinomio?", f"$x^2-{a}x+{b}$",
             [(f"${a}x^2y^3$", "confunde número de factores con número de términos"), (f"$x^3-{b}$", "da un binomio"),
              (f"$x^2+{a}x+{b}-y$", "da un polinomio de cuatro términos")],
             f"Un trinomio tiene tres términos: $x^2$, $-{a}x$ y ${b}$.", "B", "Representar")


def t_monomio_g(r):
    g = r.choice([3, 4, 5])
    return S(f"¿Cuál de las siguientes expresiones es un monomio de grado ${g}$?", f"$-2x^{{{g - 1}}}y$",
             [(f"$x^{g}+y$", "es un binomio aunque un término tenga grado correcto"), (f"${g}xy$", f"confunde el coeficiente ${g}$ con el grado"),
              (f"$7x^{g}y^2$", "no suma el exponente de la segunda letra")],
             f"Un solo término y exponentes que suman ${g}$: $-2x^{{{g - 1}}}y$ (grado ${g - 1}+1={g}$).", "M")


def t_comparar(r):
    t1, g1, _ = poli(r, 2)
    t2, g2, _ = poli(r, 3)
    if g1 == g2:
        return None
    mayor = "La primera" if g1 > g2 else "La segunda"
    menor = "La segunda" if g1 > g2 else "La primera"
    return S(f"Se tienen las expresiones $P={t1}$ y $Q={t2}$. ¿Cuál tiene mayor grado?", f"{mayor}, de grado ${max(g1, g2)}$",
             [(f"{menor}, de grado ${min(g1, g2)}$", "compara mal los grados"),
              ("La segunda, porque tiene más términos" if g1 > g2 else "Ninguna: el grado depende del valor de $x$",
               "confunde grado con cantidad de términos" if g1 > g2 else "cree que el grado cambia con el valor de la variable"),
              ("Tienen el mismo grado", "no calcula el grado de cada término")],
             f"Grado de $P$: ${g1}$; grado de $Q$: ${g2}$.", "A", "Argumentar")


def t_grado_menos(r):
    a = r.randint(2, 6)
    e = r.randint(3, 5)
    return S(f"¿Cuál es el grado del binomio $x^{e}y-{a}x^{e}y$ después de reducir términos semejantes?", f"${e + 1}$",
             [(f"${e}$", "olvida el exponente de $y$"), (f"${2 * (e + 1)}$", "suma los grados de los dos términos"),
              ("$0$", "cree que al restar desaparece la expresión")],
             f"Queda ${1 - a}x^{e}y$, de grado ${e}+1={e + 1}$.", "A")


PLANTILLAS = {
    1: {"sm": [t_coef, t_construir, t_semejante, t_grado5, t_suma]},
    3: {"sm": [t_trinomio, t_cuantos, t_grado_poli, t_monomio_g, t_comparar, t_grado_menos]},
}
