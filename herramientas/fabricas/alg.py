"""alg.py · Herramientas comunes de las fábricas de Álgebra (7° básico a 4° medio).

- P(expr): polinomio (sympy) -> LaTeX con el estilo de las fichas: términos de mayor a menor grado,
  coeficientes fraccionarios delante de la parte literal (\\frac{2}{3}x) y sin espacios.
- R(q): número racional -> LaTeX (entero, \\frac o decimal con coma).
- registrar(entrada): agrega o reemplaza un contenido en curriculo/algebra.json.
- La clase Contenido (teoria.json, ejercicios.json, items.json) es la misma de algebra_2m.py.

sympy se usa solo al construir (las respuestas se calculan, no se escriben a mano)."""
import json
import os
import random
import sys
from fractions import Fraction as Q

import sympy as sp

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from algebra_2m import Contenido, n, RAIZ  # noqa: E402,F401
from mp import num  # noqa: E402

a, b, c, d, m, p, q, r, s, t, w, x, y, z, k = sp.symbols("a b c d m p q r s t w x y z k")
nn = sp.Symbol("n")
ORDEN = "abcdefghijklmnopqrstuvwxyz"


def R(v, dfrac=True):
    """Racional -> LaTeX con signo delante."""
    v = sp.Rational(v)
    if v.q == 1:
        return num(int(v.p))
    f = "\\dfrac" if dfrac else "\\frac"
    return ("-" if v < 0 else "") + f"{f}{{{abs(v.p)}}}{{{v.q}}}"


def _mono(gens, exps):
    out = ""
    for g, e in zip(gens, exps):
        if e == 0:
            continue
        out += str(g) if e == 1 else (f"{g}^{e}" if 0 < e < 10 else f"{g}^{{{e}}}")
    return out


def P(e, gens=None, dfrac=True):
    """Polinomio -> LaTeX. gens fija el orden de las variables (por defecto alfabético)."""
    e = sp.expand(sp.sympify(e))
    if e == 0:
        return "0"
    if gens is None:
        gens = sorted(e.free_symbols, key=lambda v: ORDEN.index(str(v)[0]))
    if not gens:
        return R(e, dfrac)
    pol = sp.Poly(e, *gens)
    terms = sorted(pol.terms(), key=lambda tm: (-sum(tm[0]), [-v for v in tm[0]]))
    out = ""
    for i, (exps, co) in enumerate(terms):
        co = sp.Rational(co)
        mo = _mono(gens, exps)
        ac = abs(co)
        if not mo:
            body = R(ac, dfrac)
        elif ac == 1:
            body = mo
        else:
            body = R(ac, dfrac) + mo
        out += ("-" if co < 0 else ("" if i == 0 else "+")) + body
    return out


def grado(e):
    e = sp.expand(e)
    return sp.Poly(e, *sorted(e.free_symbols, key=str)).total_degree() if e.free_symbols else 0


def registrar(entrada):
    """Agrega o reemplaza un contenido del catálogo de Álgebra (curriculo/algebra.json)."""
    ruta = os.path.join(RAIZ, "curriculo", "algebra.json")
    cat = json.load(open(ruta, encoding="utf-8"))
    cs = [x for x in cat["contenidos"] if x["id"] != entrada["id"]] + [entrada]
    niv = ["7B", "8B", "1M", "2M", "3M", "4M"]
    cat["contenidos"] = sorted(cs, key=lambda x: (niv.index(x["nivel"]), x["id"]))
    with open(ruta, "w", encoding="utf-8") as f:
        json.dump(cat, f, ensure_ascii=False, indent=1)
        f.write("\n")


def entrada(cod, nivel, linea, fase, titulo, oa_num, oa_txt, oa_res, carpeta, subtemas, nota=""):
    return {"id": cod, "nivel": nivel, "eje": "ALG", "linea": linea, "fase": fase, "titulo": titulo,
            "oa_numero": oa_num, "oa_oficial": oa_txt, "oa_resumen": oa_res, "oa_verificado": False,
            "oa_nota": nota or f"Borrador: OA transcrito desde las Bases Curriculares ({nivel}); falta contrastarlo con el Programa de Estudio.",
            "prerrequisitos": [], "continua_en": [], "estado": "migrado", "carpeta": carpeta,
            "subtemas": [{"id": f"{cod}-{i:02d}", "nombre": s} for i, s in enumerate(subtemas, 1)]}


def mezcla(alts, rng):
    return rng.sample(alts, len(alts))


def distintos(correcta, cands, k=3):
    """Primeros k distractores distintos entre sí y de la correcta (por texto)."""
    vistos, out = {correcta[0] if isinstance(correcta, tuple) else correcta}, []
    for t_, e_ in cands:
        if t_ not in vistos:
            vistos.add(t_)
            out.append((t_, e_))
        if len(out) == k:
            break
    assert len(out) == k, (correcta, cands)
    return out


RNG = random.Random(2026)


# ------------------------------------------------------------------ texto simple -> LaTeX y sympy
# Formato: fracciones como {numerador}/{denominador}; multiplicación implícita (3(x-1), 2x, ab).
import re as _re
from sympy.parsing.sympy_parser import (parse_expr as _pe, standard_transformations as _st,
                                        implicit_multiplication_application as _ima, convert_xor as _cx)

_TR = _st + (_ima, _cx)
_LOC = {str(v): v for v in (a, b, c, d, m, p, q, r, s, t, w, x, y, z, k)}
_LOC["n"] = nn


def _llaves(txt, f):
    """Reemplaza {A}/{B} (con llaves anidadas) usando f(A, B)."""
    while True:
        i = txt.find("}/{")
        if i < 0:
            return txt
        # buscar inicio de A
        dep, j = 0, i
        while True:
            if txt[j] == "}":
                dep += 1
            elif txt[j] == "{":
                dep -= 1
                if dep == 0:
                    break
            j -= 1
        dep, k_ = 0, i + 2
        while True:
            if txt[k_] == "{":
                dep += 1
            elif txt[k_] == "}":
                dep -= 1
                if dep == 0:
                    break
            k_ += 1
        txt = txt[:j] + f(txt[j + 1:i], txt[i + 3:k_]) + txt[k_ + 1:]


def TX(txt):
    """Texto simple -> LaTeX."""
    t_ = _llaves(txt, lambda A, B: "\\dfrac{" + A + "}{" + B + "}")
    t_ = t_.replace("*", "\\cdot ")
    t_ = _re.sub(r"\^(\-?\d{2,}|\-\d)", r"^{\1}", t_)
    return t_


def SY(txt):
    """Texto simple -> expresión sympy (si hay '=', devuelve izquierda - derecha)."""
    t_ = _llaves(txt, lambda A, B: "((" + A + ")/(" + B + "))")
    t_ = t_.replace("{", "(").replace("}", ")").replace("[", "(").replace("]", ")").replace("\\", "")
    if "=" in t_:
        l_, r_ = t_.split("=")
        return _pe(l_, local_dict=_LOC, transformations=_TR) - _pe(r_, local_dict=_LOC, transformations=_TR)
    return _pe(t_, local_dict=_LOC, transformations=_TR)


def resolver(txt, v=x):
    sol = sp.solve(SY(txt), v)
    return sol


def FR(e):
    """Expresión racional -> LaTeX: numerador y denominador como polinomios, signo delante."""
    e = sp.together(sp.sympify(e))
    nu, de = sp.fraction(e)
    nu, de = sp.expand(nu), sp.factor_terms(de)
    if de == 1:
        return P(nu)
    sg = ""
    if all(tm.as_coeff_Mul()[0] < 0 for tm in sp.Add.make_args(nu)):
        nu, sg = -nu, "-"
    co, rest = de.as_coeff_Mul()
    dtex = P(de) if rest == 1 or co == 1 else f"{R(co)}({P(rest)})" if len(sp.Add.make_args(rest)) > 1 else P(de)
    return f"{sg}\\dfrac{{{P(nu)}}}{{{dtex}}}"
