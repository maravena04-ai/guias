"""Álgebra 1.º medio · Productos notables y Factorización (OA 3), Ecuación de la recta (OA 5) y Sistemas de ecuaciones (OA 4).

Fuente: fichas del docente (Liceo Bicentenario de Temuco). Catálogo = subtemas de la ficha.
Los desarrollos y factorizaciones se calculan con sympy. Uso:  python3 herramientas/fabricas/algebra_1m.py"""
import os
import random
import sys
from math import comb

import sympy as sp

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from alg import Contenido, P, R, FR, registrar, entrada, distintos, TX, SY, a, b, c, m, p, q, x, y, z, nn as n  # noqa: E402

Rt = sp.Rational
NN = sp.Symbol("n")


def par(e):
    """Factor entre paréntesis si tiene más de un término."""
    t_ = P(e)
    return f"({t_})" if len(sp.Add.make_args(sp.expand(e))) > 1 else t_


def prod(*fs):
    return "".join(par(f) for f in fs)


def sm_auto(K, sub, d, enun, ok_expr, cands, hab="Resolver problemas"):
    ok = f"${P(ok_expr)}$"
    K.sm(sub, d, enun, ok, distintos(ok, [(f"${P(e)}$", r) for e, r in cands]), hab=hab)


# ====================================================================================== PRODUCTOS NOTABLES
def productos():
    cod = "1M-ALG-PNOT"
    subs = ["Multiplicación de monomios", "Monomio por polinomio", "Multiplicación de binomios", "Cuadrado de binomio",
            "Suma por diferencia", "Binomios con término común", "Cubo de binomio", "Triángulo de Pascal y binomio de grado n"]
    K = Contenido(cod, "contenido/algebra/1M/productos_notables", "Productos notables", "Productos notables (OA 3)",
                  "Multiplicación de expresiones algebraicas, cuadrado de binomio, suma por diferencia, término común, cubo de binomio y Pascal", "OA 3")
    S = lambda k: f"{cod}-{k:02d}"  # noqa: E731

    # 1. monomios
    mons = [(2 * x, 3 * x**2), (4 * x**2, -2 * x**2 * y), (-5 * a * b, 3 * a**2 * b), (7 * m**3, -m**2 * p), (-6 * x * y**2, -2 * x**3 * y),
            (Rt(2, 5) * x * b, Rt(7, 2) * a * b**2), (Rt(-3, 4) * a**2, Rt(8, 9) * a * b), (3 * x**4 * y**5, -2 * x * y**3 * z)]
    l1 = [("B" if all(sp.Poly(f, *sorted(f.free_symbols, key=str)).coeffs()[0].q == 1 for f in fs) else "M", f"${prod(*fs)}$", f"$\\ro{{{P(sp.expand(fs[0] * fs[1]))}}}$") for fs in mons]
    l1 += [("M", f"${prod(*fs)}$", f"$\\ro{{{P(sp.expand(fs[0] * fs[1] * fs[2]))}}}$") for fs in
           [(2 * a, -3 * a * b, 4 * b**2), (-x, -x**2, -x**3), (Rt(1, 2) * m, 4 * m * NN, -3 * NN**2)]]
    l1 += [("A", "$(-2x^2y)^3$", f"$\\ro{{{P(sp.expand((-2 * x**2 * y)**3))}}}$"), ("A", "$\\left(\\dfrac{3}{2}ab^2\\right)^2\\cdot(-4a)$", f"$\\ro{{{P(sp.expand((Rt(3, 2) * a * b**2)**2 * (-4 * a)))}}}$")]
    K.seccion("Multiplicación de monomios", S(1), "practica", "Multiplica los coeficientes y las partes literales (suma los exponentes de igual base).", l1, hab="Resolver problemas")
    # 2. monomio por polinomio
    mp_ = [(3 * x, x + 4), (-2 * a, 3 * a - 5), (5 * x**2, 2 * x - 1), (-x * y, x + y), (4 * a * b, a - 2 * b), (2 * m, m**2 - 3 * m + 1),
           (-3 * x**2, x**2 - 2 * x + 5), (a * b, a**2 + a * b - b**2), (Rt(1, 2) * x, 4 * x - 6), (-Rt(2, 3) * a**2, 3 * a - 9 * b), (6 * x * y**2, 2 * x - 3 * y + x * y),
           (-4 * p * q, p**2 - p * q + 2 * q**2)]
    l2 = [("B" if i < 6 else "M", f"${prod(u, v)}$", f"$\\ro{{{P(sp.expand(u * v))}}}$") for i, (u, v) in enumerate(mp_)]
    l2 += [("A", "$2x(x-3)-3x(x+1)$", f"$\\ro{{{P(sp.expand(2 * x * (x - 3) - 3 * x * (x + 1)))}}}$"), ("A", "$a(a+b)-b(a-b)+ab$", f"$\\ro{{{P(sp.expand(a * (a + b) - b * (a - b) + a * b))}}}$")]
    K.seccion("Monomio por polinomio", S(2), "practica", "Aplica la propiedad distributiva.", l2, hab="Resolver problemas")
    # 3. binomios
    bb = [(x + 3, x + 5), (x - 2, x + 7), (2 * x + 1, x - 4), (3 * a - 2, 2 * a + 5), (a + b, a - 2 * b), (2 * x - y, 3 * x + y),
          (5 * m - 1, m - 3), (x**2 + 1, x - 2), (Rt(1, 2) * x + 2, 4 * x - 6), (2 * a - 3 * b, 4 * a + b), (x + 1, x**2 - x + 1), (a - 2, a**2 + 2 * a + 4)]
    l3 = [("B" if i < 5 else ("M" if i < 10 else "A"), f"${prod(u, v)}$", f"$\\ro{{{P(sp.expand(u * v))}}}$") for i, (u, v) in enumerate(bb)]
    rr = random.Random(13)
    while len(l3) < 22:
        u = rr.choice([1, 2, 3]) * x + rr.choice([-5, -3, -1, 2, 4, 6])
        v = rr.choice([1, 2, 4]) * x + rr.choice([-4, -2, 1, 3, 5])
        l3.append(("B" if u.coeff(x) == 1 and v.coeff(x) == 1 else "M", f"${prod(u, v)}$", f"$\\ro{{{P(sp.expand(u * v))}}}$"))
    K.seccion("Multiplicación de binomios", S(3), "practica", "Multiplica cada término del primer factor por cada término del segundo y reduce.", l3, hab="Resolver problemas")
    # 4. cuadrado de binomio
    cb = [x + 3, x - 5, a + 1, m - 4, 2 * x + 1, 3 * a - 2, x + y, 2 * a - b, 5 * x + 3 * y, x**2 - 3, Rt(1, 2) * x + 4, a * b - 1, 3 * x**2 + 2 * y, Rt(2, 3) * a - Rt(3, 2) * b]
    l4 = [("B" if i < 6 else ("M" if i < 11 else "A"), f"$({P(u)})^2$", f"$\\ro{{{P(sp.expand(u**2))}}}$") for i, u in enumerate(cb)]
    l4 += [("M", "Completa: $(x+\\square)^2=x^2+10x+\\square$.", "$(x+\\ro{5})^2=x^2+10x+\\ro{25}$."),
           ("A", "Completa: $(\\square-3y)^2=4x^2-\\square+9y^2$.", "$(\\ro{2x}-3y)^2=4x^2-\\ro{12xy}+9y^2$."),
           ("A", "Calcula $103^2$ usando un cuadrado de binomio.", "$(100+3)^2=10{.}000+600+9=\\ro{10{.}609}$.")]
    for u in [x + 7, a - 6, 4 * m + 1, 2 * x - 5, 3 * y + 4, p - 2 * q, 6 * a + b, 10 - x]:
        l4.append(("B", f"$({P(u, [x, y, a, b, m, p, q])})^2$" if u != 10 - x else "$(10-x)^2$", f"$\\ro{{{P(sp.expand(u**2))}}}$"))
    K.seccion("Cuadrado de binomio", S(4), "practica", "Desarrolla: el cuadrado del primero, más (o menos) el doble del producto, más el cuadrado del segundo.", l4, hab="Resolver problemas")
    # 5. suma por diferencia
    sd = [(x, 3), (a, 7), (2 * x, 1), (3 * m, 5), (x, y), (4 * a, 3 * b), (x**2, 2), (a * b, 6), (Rt(1, 2) * x, 4), (5 * x * y, z**2), (Rt(2, 3) * a, Rt(1, 5) * b)]
    l5 = [("B" if i < 4 else ("M" if i < 8 else "A"), f"$({P(u + v)})({P(u - v)})$", f"$\\ro{{{P(sp.expand((u + v) * (u - v)))}}}$") for i, (u, v) in enumerate(sd)]
    l5 += [("M", "Calcula $102\\cdot98$ usando suma por diferencia.", "$(100+2)(100-2)=\\ro{9{.}996}$."), ("M", "Calcula $45\\cdot35$.", "$(40+5)(40-5)=1{.}600-25=\\ro{1{.}575}$."),
           ("A", "Desarrolla $(x+y+1)(x+y-1)$.", f"$(x+y)^2-1=\\ro{{{P(sp.expand((x + y + 1) * (x + y - 1)))}}}$")]
    for u, v in [(x, 10), (2 * a, 9), (m, 2 * p), (6 * x, 1), (3 * x * y, 2)]:
        l5.append(("B", f"$({P(u + v)})({P(u - v)})$", f"$\\ro{{{P(sp.expand((u + v) * (u - v)))}}}$"))
    K.seccion("Suma por diferencia", S(5), "practica", "Desarrolla: el cuadrado del primero menos el cuadrado del segundo.", l5, hab="Resolver problemas")
    # 6. término común
    tc = [(x, 3, 5), (x, -2, 7), (a, 4, -1), (m, -6, -3), (x, 8, -8), (2 * x, 1, 5), (3 * a, -2, 4), (x**2, 3, -7), (x * y, -5, -2), (Rt(1, 2) * x, 6, 2)]
    l6 = [("B" if i < 5 else ("M" if i < 8 else "A"), f"$({P(u + h1)})({P(u + h2)})$", f"$\\ro{{{P(sp.expand((u + h1) * (u + h2)))}}}$") for i, (u, h1, h2) in enumerate(tc)]
    for u, h1, h2 in [(x, 1, 9), (a, -4, -5), (m, 10, -2), (y, -1, 6), (2 * a, -3, -1), (x**2, 4, 1)]:
        l6.append(("M", f"$({P(u + h1)})({P(u + h2)})$", f"$\\ro{{{P(sp.expand((u + h1) * (u + h2)))}}}$"))
    K.seccion("Binomios con término común", S(6), "practica", "Desarrolla: $(x+a)(x+b)=x^2+(a+b)x+ab$.", l6, hab="Resolver problemas")
    # 7. cubo
    cu = [x + 1, x - 2, a + 3, 2 * x - 1, a + b, 2 * a - b, x**2 + 1, 3 * x + 2 * y]
    l7 = [("M" if i < 4 else "A", f"$({P(u)})^3$", f"$\\ro{{{P(sp.expand(u**3))}}}$") for i, u in enumerate(cu)]
    K.seccion("Cubo de binomio", S(7), "practica", "Desarrolla: $(a\\pm b)^3=a^3\\pm3a^2b+3ab^2\\pm b^3$.", l7, hab="Resolver problemas")
    # 8. Pascal
    l8 = [("M", f"Escribe la fila {k} del triángulo de Pascal.", "$\\ro{" + ",\\ ".join(str(comb(k, i)) for i in range(k + 1)) + "}$") for k in (4, 5, 6)]
    l8 += [("A", f"Desarrolla $({P(u)})^{{{k}}}$ usando el triángulo de Pascal.", f"$\\ro{{{P(sp.expand(u**k))}}}$") for u, k in [(a + b, 4), (x - 1, 4), (x + 2, 5), (a - b, 5), (2 * x + 1, 4)]]
    l8 += [("A", "¿Cuál es el coeficiente de $x^3$ en $(x+1)^6$?", f"$\\binom{{6}}{{3}}=\\ro{{20}}$"), ("A", "¿Cuántos términos tiene el desarrollo de $(a+b)^{10}$?", "$\\ro{11}$."),
           ("M", "¿Cuánto suman los números de la fila $5$ del triángulo de Pascal?", "$2^5=\\ro{32}$.")]
    K.seccion("Triángulo de Pascal y binomio de grado n", S(8), "practica", "Usa el triángulo de Pascal para obtener los coeficientes.", [(d_, e.replace("\\binom{6}{3}", "\\dfrac{6\\cdot5\\cdot4}{3\\cdot2\\cdot1}"), s_) for d_, e, s_ in l8], cols=1, cols_sol=1, hab="Representar")
    err = [("M", "Matías escribió $(x+3)^2=x^2+9$.", "Falta el doble producto: $\\ro{x^2+6x+9}$."), ("M", "Josefa escribió $(a-5)^2=a^2-25$.", "$\\ro{a^2-10a+25}$; $a^2-25$ es $(a+5)(a-5)$."),
           ("M", "Tomás escribió $(2x)(3x^2)=6x^2$.", "Se suman los exponentes: $\\ro{6x^3}$."), ("A", "Valentina escribió $(x+2)(x-5)=x^2-3x+10$.", "El producto $2\\cdot(-5)=-10$: $\\ro{x^2-3x-10}$."),
           ("A", "Benja escribió $(2a-b)^2=4a^2-2ab+b^2$.", "El doble producto es $2\\cdot2a\\cdot b=4ab$: $\\ro{4a^2-4ab+b^2}$."), ("A", "Isidora escribió $(x+1)^3=x^3+1$.", "$\\ro{x^3+3x^2+3x+1}$.")]
    K.seccion("Detecta y corrige el error", S(4), "detecta_el_error", "Encuentra el error y corrígelo.", err, cols=1, cols_sol=1, hab="Argumentar")
    prob = [("M", "Un cuadrado de lado $x$ aumenta $3$ cm en cada lado. Escribe el área del nuevo cuadrado desarrollada.", "$(x+3)^2=\\ro{x^2+6x+9}$."),
            ("M", "Un rectángulo mide $(x+5)$ por $(x-5)$. Escribe su área.", "$\\ro{x^2-25}$."), ("A", "Un cubo de arista $a+1$: escribe su volumen desarrollado.", "$\\ro{a^3+3a^2+3a+1}$."),
            ("A", "Demuestra que $(n+1)^2-n^2$ es siempre impar.", "$(n+1)^2-n^2=\\ro{2n+1}$, que es impar.")]
    K.seccion("Problemas con productos notables", S(4), "problema_rutinario", "Escribe la expresión y desarróllala.", prob, cols=1, cols_sol=1, hab="Modelar")

    # teoría
    K.bloque(S(1), "Multiplicación de monomios", "La multiplicación de monomios da un monomio: se multiplican los \\textbf{coeficientes} y las \\textbf{partes literales}; las potencias de igual base suman sus exponentes.",
             "a^m\\cdot a^n=a^{m+n}", [("$3x^4y^5\\cdot(-2xy^3z)$", "$(3\\cdot(-2))\\,x^{4+1}y^{5+3}z=\\ro{-6x^5y^8z}$."),
                                        ("$\\dfrac{2}{5}xb\\cdot\\dfrac{7}{2}ab^2$", "$\\dfrac{2}{5}\\cdot\\dfrac{7}{2}\\cdot abx\\cdot b^2=\\ro{\\dfrac{7}{5}ab^3x}$.")], n_ej=8)
    K.bloque(S(2), "Monomio por polinomio", "Se multiplica el monomio por \\textbf{cada término} del polinomio (propiedad distributiva).",
             "a(b+c)=ab+ac", [("$-3x^2(x^2-2x+5)$", "$\\ro{-3x^4+6x^3-15x^2}$.")], n_ej=8)
    K.bloque(S(3), "Multiplicación de binomios", "Cada término del primer binomio multiplica a cada término del segundo; luego se reducen los términos semejantes.",
             "(a+b)(c+d)=ac+ad+bc+bd", [("$(2x+1)(x-4)$", "$2x^2-8x+x-4=\\ro{2x^2-7x-4}$.")], n_ej=8)
    K.bloque(S(4), "Cuadrado de binomio", "El cuadrado de un binomio es el cuadrado del primer término, más (o menos) el doble del producto de ambos, más el cuadrado del segundo término.",
             "(a\\pm b)^2=a^2\\pm2ab+b^2", [("$(2x+1)^2$", "$4x^2+4x+\\ro{1}$: $\\ro{4x^2+4x+1}$."), ("$(3a-2)^2$", "$\\ro{9a^2-12a+4}$.")],
             importante=["$(a+b)^2\\ne a^2+b^2$: no olvides el doble producto."], n_ej=8)
    K.bloque(S(5), "Suma por diferencia", "El producto de la suma por la diferencia de dos términos es la diferencia de sus cuadrados.",
             "(a+b)(a-b)=a^2-b^2", [("$(3m+5)(3m-5)$", "$\\ro{9m^2-25}$."), ("$102\\cdot98$", "$(100+2)(100-2)=\\ro{9{.}996}$.")], n_ej=8)
    K.bloque(S(6), "Binomios con término común", "El producto de dos binomios con un término común es el cuadrado del término común, más la suma de los no comunes por el común, más el producto de los no comunes.",
             "(x+a)(x+b)=x^2+(a+b)x+ab", [("$(x-2)(x+7)$", "$x^2+5x-14$: $\\ro{x^2+5x-14}$.")], n_ej=8)
    K.bloque(S(7), "Cubo de binomio", "El cubo de un binomio tiene cuatro términos.",
             "(a\\pm b)^3=a^3\\pm3a^2b+3ab^2\\pm b^3", [("$(2x-1)^3$", "$8x^3-12x^2+6x-1$: $\\ro{8x^3-12x^2+6x-1}$.")], n_ej=6, cols=1)
    K.bloque(S(8), "Triángulo de Pascal y binomio de grado n", "Los coeficientes del desarrollo de $(a+b)^n$ son los números de la fila $n$ del \\textbf{triángulo de Pascal}: cada número es la suma de los dos que están sobre él. Los exponentes de $a$ bajan de $n$ a $0$ y los de $b$ suben de $0$ a $n$. El coeficiente del término $k$ es $\\binom{n}{k}=\\dfrac{n!}{k!(n-k)!}$ (por definición, $0!=1$).",
             "(a+b)^4=a^4+4a^3b+6a^2b^2+4ab^3+b^4", [("$(x-1)^4$", "Fila $4$: $1,4,6,4,1$ con signos alternados: $\\ro{x^4-4x^3+6x^2-4x+1}$.")], n_ej=6, cols=1)

    # ítems
    sm_auto(K, S(1), "B", "El producto $2x\\cdot3x^2$ es:", 6 * x**3, [(5 * x**3, "suma los coeficientes"), (6 * x**2, "no suma exponentes"), (6 * x, "olvida el exponente de $x^2$")])
    sm_auto(K, S(1), "B", "El producto $(-5ab)(3a^2b)$ es:", -15 * a**3 * b**2, [(15 * a**3 * b**2, "olvida el signo"), (-15 * a**2 * b, "multiplica exponentes mal"), (-2 * a**3 * b**2, "suma coeficientes")])
    sm_auto(K, S(1), "M", "El producto $(-x)(-x^2)(-x^3)$ es:", -x**6, [(x**6, "error de signo"), (-x**5, "suma mal los exponentes"), (-3 * x**6, "suma los coeficientes")])
    sm_auto(K, S(1), "A", "$(-2x^2y)^3$ es:", -8 * x**6 * y**3, [(-6 * x**6 * y**3, "multiplica el coeficiente por $3$"), (-8 * x**5 * y**3, "suma $2+3$"), (8 * x**6 * y**3, "error de signo")])
    sm_auto(K, S(2), "B", "El producto $3x(x+4)$ es:", 3 * x**2 + 12 * x, [(3 * x**2 + 4, "no distribuye al $4$"), (3 * x + 12 * x, "no multiplica $x\\cdot x$"), (4 * x**2 + 12 * x, "suma $3x+x$")])
    sm_auto(K, S(2), "M", "El producto $-2a(3a-5)$ es:", -6 * a**2 + 10 * a, [(-6 * a**2 - 10 * a, "error de signo"), (6 * a**2 - 10 * a, "olvida el signo del monomio"), (-6 * a + 10, "no multiplica la parte literal")])
    sm_auto(K, S(2), "A", "$2x(x-3)-3x(x+1)$ es:", -x**2 - 9 * x, [(-x**2 - 3 * x, "error de signo al distribuir $-3x$"), (5 * x**2 - 9 * x, "suma los cuadrados"), (-x**2 + 9 * x, "error de signo")])
    sm_auto(K, S(3), "B", "El producto $(x+3)(x+5)$ es:", x**2 + 8 * x + 15, [(x**2 + 15, "olvida los términos centrales"), (x**2 + 15 * x + 8, "intercambia"), (2 * x + 8, "suma")])
    sm_auto(K, S(3), "M", "El producto $(2x+1)(x-4)$ es:", 2 * x**2 - 7 * x - 4, [(2 * x**2 - 4, "olvida los términos centrales"), (2 * x**2 + 7 * x - 4, "error de signo"), (2 * x**2 - 9 * x - 4, "calcula $-8x-x$")])
    sm_auto(K, S(3), "A", "El producto $(x+1)(x^2-x+1)$ es:", x**3 + 1, [(x**3 - 1, "error de signo"), (x**3 + 2 * x**2 + 1, "no cancela"), (x**3 + x + 1, "pierde términos")])
    sm_auto(K, S(4), "B", "El desarrollo de $(x+3)^2$ es:", x**2 + 6 * x + 9, [(x**2 + 9, "olvida el doble producto"), (x**2 + 3 * x + 9, "no duplica"), (x**2 + 6 * x + 6, "duplica el $3$")])
    sm_auto(K, S(4), "B", "El desarrollo de $(m-4)^2$ es:", m**2 - 8 * m + 16, [(m**2 - 16, "confunde con suma por diferencia"), (m**2 + 8 * m + 16, "error de signo"), (m**2 - 8 * m - 16, "signo del último término")])
    sm_auto(K, S(4), "M", "El desarrollo de $(2a-b)^2$ es:", 4 * a**2 - 4 * a * b + b**2, [(4 * a**2 - 2 * a * b + b**2, "no duplica"), (2 * a**2 - 4 * a * b + b**2, "no eleva el $2$"), (4 * a**2 - b**2, "olvida el doble producto")])
    sm_auto(K, S(4), "M", "El desarrollo de $(5x+3y)^2$ es:", 25 * x**2 + 30 * x * y + 9 * y**2, [(25 * x**2 + 15 * x * y + 9 * y**2, "no duplica"), (10 * x**2 + 30 * x * y + 6 * y**2, "duplica en vez de elevar"), (25 * x**2 + 9 * y**2, "olvida el doble producto")])
    sm_auto(K, S(4), "A", "El desarrollo de $(x^2-3)^2$ es:", x**4 - 6 * x**2 + 9, [(x**4 - 9, "olvida el doble producto"), (x**4 - 6 * x + 9, "error con el exponente"), (x**2 - 6 * x**2 + 9, "no eleva $x^2$")])
    K.sm(S(4), "A", "Para que $x^2+10x+k$ sea un cuadrado de binomio, $k$ debe ser:", "$25$", [("$100$", "eleva el $10$"), ("$5$", "no eleva"), ("$20$", "duplica")], hab="Resolver problemas")
    sm_auto(K, S(5), "B", "El producto $(x+3)(x-3)$ es:", x**2 - 9, [(x**2 + 9, "error de signo"), (x**2 - 6 * x - 9, "multiplica mal"), (x**2 - 6, "no eleva")])
    sm_auto(K, S(5), "M", "El producto $(4a+3b)(4a-3b)$ es:", 16 * a**2 - 9 * b**2, [(4 * a**2 - 3 * b**2, "no eleva los coeficientes"), (16 * a**2 + 9 * b**2, "error de signo"), (16 * a**2 - 24 * a * b - 9 * b**2, "agrega el doble producto")])
    K.sm(S(5), "M", "$102\\cdot98$ es igual a:", "$9{.}996$", [("$10{.}004$", "suma el $4$"), ("$9{.}960$", "multiplica mal"), ("$10{.}000$", "olvida restar")], hab="Resolver problemas")
    sm_auto(K, S(5), "A", "El producto $(x+y+1)(x+y-1)$ es:", sp.expand((x + y)**2 - 1), [(x**2 + y**2 - 1, "olvida $2xy$"), (sp.expand((x + y)**2 + 1), "error de signo"), (x**2 - y**2 - 1, "toma $y$ como el término restado")])
    sm_auto(K, S(6), "B", "El producto $(x-2)(x+7)$ es:", x**2 + 5 * x - 14, [(x**2 - 5 * x - 14, "error de signo en la suma"), (x**2 + 5 * x + 14, "error de signo en el producto"), (x**2 - 14, "olvida el término central")])
    sm_auto(K, S(6), "M", "El producto $(m-6)(m-3)$ es:", m**2 - 9 * m + 18, [(m**2 + 9 * m + 18, "error de signo"), (m**2 - 9 * m - 18, "signo del producto"), (m**2 - 3 * m + 18, "resta en vez de sumar")])
    sm_auto(K, S(6), "A", "El producto $(2x+1)(2x+5)$ es:", 4 * x**2 + 12 * x + 5, [(4 * x**2 + 6 * x + 5, "no multiplica la suma por $2x$"), (2 * x**2 + 12 * x + 5, "no eleva el $2$"), (4 * x**2 + 5, "olvida el término central")])
    sm_auto(K, S(7), "M", "El desarrollo de $(x+1)^3$ es:", x**3 + 3 * x**2 + 3 * x + 1, [(x**3 + 1, "eleva cada término"), (x**3 + x**2 + x + 1, "olvida los coeficientes"), (x**3 + 2 * x**2 + 2 * x + 1, "usa la fila 2")])
    sm_auto(K, S(7), "A", "El desarrollo de $(2x-1)^3$ es:", 8 * x**3 - 12 * x**2 + 6 * x - 1, [(8 * x**3 - 1, "eleva cada término"), (2 * x**3 - 6 * x**2 + 6 * x - 1, "no eleva el $2$"), (8 * x**3 + 12 * x**2 + 6 * x - 1, "error de signo")])
    sm_auto(K, S(7), "A", "El desarrollo de $(a-b)^3$ es:", sp.expand((a - b)**3), [(a**3 - b**3, "eleva cada término"), (sp.expand((a + b)**3), "ignora los signos"), (a**3 - 3 * a**2 * b - 3 * a * b**2 - b**3, "todos los signos negativos")])
    K.sm(S(8), "M", "La fila $5$ del triángulo de Pascal es:", "$1,\\ 5,\\ 10,\\ 10,\\ 5,\\ 1$", [("$1,\\ 4,\\ 6,\\ 4,\\ 1$", "da la fila 4"), ("$1,\\ 5,\\ 5,\\ 1$", "salta números"), ("$1,\\ 5,\\ 10,\\ 5,\\ 1$", "le falta un término")], hab="Representar")
    K.sm(S(8), "A", "El coeficiente de $x^3$ en $(x+1)^6$ es:", "$20$", [("$15$", "toma otro número de la fila"), ("$6$", "toma el segundo"), ("$18$", "multiplica $6\\cdot3$")], hab="Resolver problemas")
    K.sm(S(8), "A", "¿Cuántos términos tiene el desarrollo de $(a+b)^{10}$?", "$11$", [("$10$", "olvida el término $b^{10}$"), ("$20$", "duplica"), ("$2$", "cuenta los términos del binomio")], hab="Argumentar")
    sm_auto(K, S(8), "A", "El desarrollo de $(x-1)^4$ es:", sp.expand((x - 1)**4), [(x**4 - 1, "eleva cada término"), (x**4 + 4 * x**3 + 6 * x**2 + 4 * x + 1, "ignora los signos"), (x**4 - 4 * x**3 - 6 * x**2 - 4 * x - 1, "todos negativos")], hab="Representar")
    K.sm(S(4), "M", "El área de un cuadrado de lado $x+3$ es:", "$x^2+6x+9$", [("$x^2+9$", "olvida el doble producto"), ("$4x+12$", "calcula el perímetro"), ("$x^2+3x+9$", "no duplica")], hab="Modelar")
    K.sm(S(5), "A", "Un rectángulo mide $(x+5)$ por $(x-5)$. Si su área es $119$, entonces $x$ es:", "$12$", [("$\\sqrt{119}$", "olvida el $-25$"), ("$13$", "suma $25$ y redondea"), ("$144$", "da $x^2$")], hab="Modelar")
    vf = [(S(1), "B", "$x^2\\cdot x^3=x^6$.", False, "$x^5$: se suman los exponentes."), (S(1), "M", "$(-a)(-a)=a^2$.", True, "Menos por menos es más."),
          (S(2), "B", "$2(x+3)=2x+3$.", False, "$2x+6$."), (S(3), "M", "$(x+2)(x+3)=x^2+5x+6$.", True, "Término común."),
          (S(4), "B", "$(a+b)^2=a^2+b^2$.", False, "Falta $2ab$."), (S(4), "M", "$(x-5)^2=(5-x)^2$.", True, "Ambos dan $x^2-10x+25$."),
          (S(4), "A", "$x^2+6x+9$ es un cuadrado de binomio.", True, "$(x+3)^2$."), (S(5), "B", "$(x+4)(x-4)=x^2-16$.", True, "Suma por diferencia."),
          (S(5), "M", "$(a-b)(a-b)=a^2-b^2$.", False, "Es $(a-b)^2=a^2-2ab+b^2$."), (S(5), "A", "$99\\cdot101=9{.}999$.", True, "$100^2-1$."),
          (S(6), "M", "$(x-3)(x+3)$ es un producto de binomios con término común.", True, "Además es suma por diferencia: $x^2-9$."),
          (S(7), "M", "$(x+2)^3=x^3+8$.", False, "$x^3+6x^2+12x+8$."), (S(7), "A", "$(a+b)^3$ tiene cuatro términos.", True, "$a^3+3a^2b+3ab^2+b^3$."),
          (S(8), "M", "Los números de la fila $4$ del triángulo de Pascal suman $16$.", True, "$1+4+6+4+1=2^4$."),
          (S(8), "A", "En el desarrollo de $(a+b)^5$, el coeficiente de $a^2b^3$ es $5$.", False, "Es $10$."),
          (S(3), "A", "$(x-1)(x^2+x+1)=x^3-1$.", True, "Se cancelan los términos centrales.")]
    for sub, d_, e, v, j in vf:
        K.vf(sub, d_, e, v, j)
    K.tp(S(4), "B", "Relaciona cada producto con su desarrollo.", [("$(x+1)^2$", "$x^2+2x+1$"), ("$(x-1)^2$", "$x^2-2x+1$"), ("$(x+1)(x-1)$", "$x^2-1$"), ("$(x+1)(x+2)$", "$x^2+3x+2$")], ["$x^2+1$"])
    K.tp(S(5), "M", "Relaciona cada producto con su desarrollo.", [("$(2a+3)(2a-3)$", "$4a^2-9$"), ("$(2a+3)^2$", "$4a^2+12a+9$"), ("$(2a-3)^2$", "$4a^2-12a+9$"), ("$(a+3)(a+2)$", "$a^2+5a+6$")], ["$4a^2+9$"])
    K.tp(S(6), "M", "Relaciona cada producto con su desarrollo.", [("$(x+5)(x-2)$", "$x^2+3x-10$"), ("$(x-5)(x+2)$", "$x^2-3x-10$"), ("$(x-5)(x-2)$", "$x^2-7x+10$"), ("$(x+5)(x+2)$", "$x^2+7x+10$")], ["$x^2-7x-10$"])
    K.tp(S(8), "M", "Relaciona cada potencia con la fila de Pascal de sus coeficientes.", [("$(a+b)^2$", "$1,2,1$"), ("$(a+b)^3$", "$1,3,3,1$"), ("$(a+b)^4$", "$1,4,6,4,1$"), ("$(a+b)^1$", "$1,1$")], ["$1,5,10,10,5,1$"])

    ficha = {"numero": 1, "titulo": "Productos notables",
             "oa": {"numero": "3", "texto": "Desarrollar los productos notables de manera concreta, pictórica y simbólica:\\begin{itemize}\\item transformando productos en sumas y viceversa;\\item aplicándolos a situaciones concretas;\\item completando el cuadrado del binomio;\\item utilizándolos en la reducción y desarrollo de expresiones algebraicas.\\end{itemize}"},
             "objetivo": "Multiplicar expresiones algebraicas y desarrollar productos notables.",
             "indicadores": ["Multiplican monomios y polinomios.", "Desarrollan cuadrados de binomio, sumas por diferencias y productos de binomios con término común.",
                             "Desarrollan cubos de binomio y potencias de binomio con el triángulo de Pascal.", "Usan productos notables en cálculos y situaciones concretas."],
             "definicion": "Los \\textbf{productos notables} son productos que se pueden desarrollar con una regla, sin multiplicar término a término.",
             "ejemplo": "$(a+b)^2=a^2+2ab+b^2$; $(a+b)(a-b)=a^2-b^2$.", "figuras": []}
    K.escribir(ficha)
    registrar(entrada(cod, "1M", "lenguaje_y_expresiones_algebraicas", "C", "Productos notables", "OA 3",
                      "Desarrollar los productos notables de manera concreta, pictórica y simbólica: transformando productos en sumas y viceversa; aplicándolos a situaciones concretas; completando el cuadrado del binomio; utilizándolos en la reducción y desarrollo de expresiones algebraicas.",
                      "Multiplicación de expresiones y productos notables.", K.carpeta, subs))



# ====================================================================================== FACTORIZACIÓN
def factorizacion():
    cod = "1M-ALG-FACT"
    subs = ["Factor común monomio", "Factor común polinomio", "Agrupación de términos", "Trinomio cuadrado perfecto", "Diferencia de cuadrados",
            "Trinomio de la forma x²+bx+c", "Suma y diferencia de cubos", "Trinomio de la forma ax²+bx+c", "Factorización combinada"]
    K = Contenido(cod, "contenido/algebra/1M/factorizacion", "Factorización", "Factorización (OA 3)",
                  "Factor común, agrupación, trinomios, diferencia de cuadrados y suma y diferencia de cubos", "OA 3")
    S = lambda k: f"{cod}-{k:02d}"  # noqa: E731
    rr = random.Random(31)

    def item(fs):
        """fs: lista de factores (sympy). Devuelve (expandido, factorizado en LaTeX)."""
        e = sp.expand(sp.Mul(*fs))
        return P(e), prod(*fs)

    def check(fs):
        e = sp.expand(sp.Mul(*fs))
        assert sp.expand(sp.factor(e) - e) == 0
        return item(fs)

    def lista(casos, d_fn):
        out = []
        for i, fs in enumerate(casos):
            ex, fa = check(fs)
            out.append((d_fn(i), f"${ex}$", f"$\\ro{{{fa}}}$"))
        return out

    cf = [[4 * x**2, x + 2], [3 * a, a - 4], [5 * m, 2 * m + 3], [2 * x, 3 * x - 5 * y], [7 * a * b, a - 2 * b], [6 * x**2 * y, 2 * x - 3 * y],
          [x, x**2 - x + 1], [3 * p**2, p**2 - 2 * p + 4], [4 * a**2 * b, 3 * a - 2 * b + 5], [Rt(1, 2) * x, x + 3], [9 * x**3 * y**2, 2 * x**2 - 3 * y + 1], [-5 * a, a + 2]]
    l1 = lista(cf, lambda i: "B" if i < 6 else ("M" if i < 10 else "A"))
    K.seccion("Factor común monomio", S(1), "practica", "Factoriza extrayendo el factor común.", l1, hab="Resolver problemas")
    l2 = [("B", "$3x(x-2)+2y(x-2)$", "$\\ro{(x-2)(3x+2y)}$"), ("B", "$a(b+1)+5(b+1)$", "$\\ro{(b+1)(a+5)}$"), ("B", "$m(x-y)-n(x-y)$", "$\\ro{(x-y)(m-n)}$"),
          ("M", "$x(a+b)-(a+b)$", "$\\ro{(a+b)(x-1)}$"), ("M", "$2a(x+3)+(x+3)$", "$\\ro{(x+3)(2a+1)}$"), ("M", "$x^2(y-2)+4(y-2)$", "$\\ro{(y-2)(x^2+4)}$"),
          ("M", "$(a+1)(a-3)+(a+1)(2a+5)$", "$\\ro{(a+1)(3a+2)}$"), ("A", "$x(a-b)+y(b-a)$", "$\\ro{(a-b)(x-y)}$"), ("A", "$(x+2)^2-3(x+2)$", "$\\ro{(x+2)(x-1)}$"),
          ("A", "$5m(2p-q)-3n(q-2p)$", "$\\ro{(2p-q)(5m+3n)}$")]
    K.seccion("Factor común polinomio", S(2), "practica", "Factoriza extrayendo el polinomio común.", l2, hab="Resolver problemas")
    ag = [[x + 3, x**2 + 2], [2 * x - 1, 2 * x**2 + 3], [a + b, x + y], [a - 2, b + 3], [x - y, m + n], [x + 1, x**2 - 5],
          [3 * a + 2, a**2 + 1], [2 * m - 3, n + 4], [a + 2 * b, 3 * x - y], [x**2 + 1, x - 7]]
    l3 = lista(ag, lambda i: "M" if i < 6 else "A")
    K.seccion("Agrupación de términos", S(3), "practica", "Agrupa los términos de a dos, extrae el factor común de cada grupo y luego el binomio común.", l3, hab="Resolver problemas")
    tcp = [x + 3, y - 5, a + 1, m - 6, 2 * y - 5, 3 * x + 1, 4 * a - 3, x + 2 * y, 5 * a - b, x**2 + 4, 3 * x - 2 * y, Rt(3, 2) * x - Rt(7, 5) * y**2]
    l4 = []
    for i, u in enumerate(tcp):
        l4.append(("B" if i < 5 else ("M" if i < 10 else "A"), f"${P(sp.expand(u**2))}$", f"$\\ro{{({P(u)})^2}}$"))
    l4 += [("M", "¿Es $x^2+8x+12$ un trinomio cuadrado perfecto? Justifica.", "\\ro{No}: $2\\cdot x\\cdot\\sqrt{12}\\ne8x$."), ("M", "¿Qué término falta para que $x^2+\\square+49$ sea un cuadrado perfecto?", "$\\ro{\\pm14x}$.")]
    K.seccion("Trinomio cuadrado perfecto", S(4), "practica", "Reconoce los cuadrados perfectos, verifica el doble producto y escribe el cuadrado de binomio.", l4, hab="Resolver problemas")
    dc = [(x, 3), (a, 7), (2 * y, 5), (3 * m, 1), (x, 2 * y), (5 * a, 4 * b), (x**2, 6), (6 * x * y, 1), (Rt(1, 2) * x, 3), (Rt(2, 3) * y**2, Rt(5, 7) * x**5), (a * b**2, 10), (x**3, y**4)]
    l5 = [("B" if i < 5 else ("M" if i < 9 else "A"), f"${P(sp.expand(u**2 - v**2))}$", f"$\\ro{{({P(u + v)})({P(u - v)})}}$") for i, (u, v) in enumerate(dc)]
    l5 += [("A", "$x^4-16$ (factoriza completamente)", "$\\ro{(x^2+4)(x+2)(x-2)}$"), ("A", "$(x+1)^2-9$", "$\\ro{(x+4)(x-2)}$")]
    K.seccion("Diferencia de cuadrados", S(5), "practica", "Factoriza como suma por diferencia.", l5, hab="Resolver problemas")
    tr = [(3, 4), (2, 5), (-3, -4), (-2, 6), (5, -1), (-7, 2), (1, 8), (-5, -6), (9, -3), (-10, 4), (6, 6), (-12, 1)]
    l6 = [("B" if i < 6 else "M", f"${P(sp.expand((x + h1) * (x + h2)))}$", f"$\\ro{{{prod(x + h1, x + h2)}}}$") for i, (h1, h2) in enumerate(tr)]
    l6 += [("A", f"${P(sp.expand((a * b + 2) * (a * b - 7)))}$", f"$\\ro{{{prod(a * b + 2, a * b - 7)}}}$"),
           ("A", f"${P(sp.expand((x**2 + 3) * (x**2 - 5)))}$", f"$\\ro{{{prod(x**2 + 3, x**2 - 5)}}}$"), ("A", f"${P(sp.expand((x + 3 * y) * (x - 8 * y)))}$", f"$\\ro{{{prod(x + 3 * y, x - 8 * y)}}}$")]
    K.seccion("Trinomio de la forma x²+bx+c", S(6), "practica", "Busca dos números que multiplicados den $c$ y sumados den $b$.", l6, hab="Resolver problemas")
    cubs = [(x, 2, 1), (a, 3, -1), (2 * y, 1, 1), (m, 5, -1), (3 * x, 2, 1), (a, 4 * b, -1), (x**2, 1, 1), (2 * a, 3 * b, -1)]
    l7 = []
    for i, (u, v, sg) in enumerate(cubs):
        e = u**3 + sg * v**3
        f1 = u + sg * v
        f2 = u**2 - sg * u * v + v**2
        assert sp.expand(f1 * f2 - e) == 0
        l7.append(("M" if i < 4 else "A", f"${P(sp.expand(e))}$", f"$\\ro{{{prod(f1, f2)}}}$"))
    K.seccion("Suma y diferencia de cubos", S(7), "practica", "Usa $a^3\\pm b^3=(a\\pm b)(a^2\\mp ab+b^2)$.", l7, hab="Resolver problemas")
    ax2 = [(2 * x + 1, x + 3), (3 * x - 2, x + 1), (2 * x - 5, x - 1), (3 * x + 4, 2 * x - 1), (5 * x + 2, x - 3), (4 * x - 3, x + 2), (2 * x + 3, 3 * x + 2),
           (6 * x - 1, x + 1), (2 * a - 3 * b, a + b), (3 * m + 5, 2 * m - 3)]
    l8 = [("M" if i < 6 else "A", f"${P(sp.expand(u * v))}$", f"$\\ro{{{prod(u, v)}}}$") for i, (u, v) in enumerate(ax2)]
    K.seccion("Trinomio de la forma ax²+bx+c", S(8), "practica", "Multiplica y divide por $a$, o busca dos números cuyo producto sea $ac$ y su suma $b$.", l8, hab="Resolver problemas")
    mix = [[2, x + 3, x - 3], [3 * x, x + 2, x - 2], [5, x - 1, x - 1], [x, x + 4, x - 1], [2 * a, a + 5, a - 5], [3, x + 2, x + 2],
           [x**2, x + 1, x - 1], [4, a + b, a - b], [x, x - 3, x - 3], [2 * x, x**2 + 1, x + 1, x - 1], [a, a + 1, a**2 - a + 1], [x - y, x + y, x + 2]]
    l9 = []
    for i, fs in enumerate(mix):
        e = sp.expand(sp.Mul(*fs))
        sq = {}
        for f in fs:
            sq[f] = sq.get(f, 0) + 1
        fa = "".join((par(f) if k_ == 1 else f"({P(f)})^{k_}") for f, k_ in sq.items())
        l9.append(("M" if i < 6 else "A", f"${P(e)}$", f"$\\ro{{{fa}}}$"))
    K.seccion("Factorización combinada", S(9), "practica", "Factoriza completamente: primero el factor común y luego el caso que corresponda.", l9, hab="Resolver problemas")
    err = [("M", "Camila escribió $x^2+9=(x+3)^2$.", "$(x+3)^2=x^2+6x+9$; $x^2+9$ \\ro{no se factoriza} en los reales."),
           ("M", "Felipe escribió $4x^3+8x^2=4x(x^2+2x)$.", "Falta extraer todo el factor común: $\\ro{4x^2(x+2)}$."),
           ("A", "Ana escribió $x^2-5x+6=(x+2)(x+3)$.", "Los números suman $-5$: $\\ro{(x-2)(x-3)}$."),
           ("A", "Diego escribió $x^3-8=(x-2)(x^2-2x+4)$.", "El segundo factor es $x^2+2x+4$: $\\ro{(x-2)(x^2+2x+4)}$."),
           ("A", "Sofía escribió $2x^2-8=(2x+4)(x-2)$ y dijo que estaba completa.", "$2(x+2)(x-2)$: \\ro{falta extraer el $2$} (aunque el producto sea correcto)."),
           ("A", "Martín escribió $a^2-b^2=(a-b)^2$.", "$(a-b)^2=a^2-2ab+b^2$; lo correcto es $\\ro{(a+b)(a-b)}$.")]
    K.seccion("Detecta y corrige el error", S(9), "detecta_el_error", "Encuentra el error y corrígelo.", err, cols=1, cols_sol=1, hab="Argumentar")
    prob = [("M", "El área de un rectángulo es $x^2+7x+12$. Si un lado mide $x+3$, ¿cuánto mide el otro?", "$\\ro{x+4}$."),
            ("M", "El área de un cuadrado es $4x^2+12x+9$. ¿Cuánto mide su lado?", "$\\ro{2x+3}$."),
            ("A", "Calcula $57^2-43^2$ sin calculadora.", "$(57+43)(57-43)=100\\cdot14=\\ro{1{.}400}$."),
            ("A", "Demuestra que $n^3-n$ es divisible por $6$ para todo natural $n$.", "$n^3-n=(n-1)n(n+1)$: tres consecutivos, \\ro{hay un par y un múltiplo de $3$}.")]
    K.seccion("Problemas con factorización", S(9), "problema_rutinario", "Usa la factorización para responder.", prob, cols=1, cols_sol=1, hab="Modelar")

    # teoría
    K.bloque(S(1), "Factor común monomio", "\\textbf{Factorizar} es escribir una expresión como un producto. Si todos los términos tienen un factor común, se extrae: se escribe delante y entre paréntesis queda cada término dividido por él. Se extrae el m.c.d. de los coeficientes y cada letra común con su menor exponente.",
             "ab+ac=a(b+c)", [("$4x^3+8x^2$", "El factor común es $4x^2$: $\\ro{4x^2(x+2)}$.")], n_ej=8)
    K.bloque(S(2), "Factor común polinomio", "Si todos los términos tienen un polinomio común, se extrae igual que un monomio.",
             "", [("$3x(x-2)+2y(x-2)$", "$\\ro{(x-2)(3x+2y)}$.")], n_ej=6)
    K.bloque(S(3), "Agrupación de términos", "Se agrupan los términos de a dos de modo que cada grupo tenga un factor común; al extraerlo aparece un binomio común, que se extrae al final.",
             "", [("$x^3+3x^2+2x+6$", "$x^2(x+3)+2(x+3)=\\ro{(x+3)(x^2+2)}$."), ("$4x^3-2x^2+6x-3$", "$2x^2(2x-1)+3(2x-1)=\\ro{(2x-1)(2x^2+3)}$.")], n_ej=6, cols=1)
    K.bloque(S(4), "Trinomio cuadrado perfecto", "Un trinomio es \\textbf{cuadrado perfecto} si dos de sus términos son cuadrados ($a^2$ y $b^2$) y el tercero es su doble producto ($\\pm2ab$). Entonces es el cuadrado de un binomio.",
             "a^2\\pm2ab+b^2=(a\\pm b)^2", [("$4y^2-20y+25$", "$(2y)^2$ y $5^2$; $2\\cdot2y\\cdot5=20y$: $\\ro{(2y-5)^2}$."),
                                             ("$\\dfrac{9x^2}{4}-\\dfrac{21xy^2}{5}+\\dfrac{49y^4}{25}$", "$\\left(\\dfrac{3x}{2}\\right)^2$ y $\\left(\\dfrac{7y^2}{5}\\right)^2$: $\\ro{\\left(\\dfrac{3x}{2}-\\dfrac{7y^2}{5}\\right)^2}$.")], n_ej=8)
    K.bloque(S(5), "Diferencia de cuadrados", "Una diferencia de dos cuadrados se factoriza como la suma por la diferencia de sus raíces.",
             "a^2-b^2=(a+b)(a-b)", [("$x^4-36$", "$\\ro{(x^2+6)(x^2-6)}$."), ("$4y^2-25$", "$\\ro{(2y+5)(2y-5)}$.")],
             importante=["Una \\textbf{suma} de cuadrados, como $x^2+9$, no se factoriza en los números reales."], n_ej=8)
    K.bloque(S(6), "Trinomio de la forma x²+bx+c", "Se buscan dos números $p$ y $q$ tales que $p\\cdot q=c$ y $p+q=b$. Si $c>0$, ambos tienen el signo de $b$; si $c<0$, tienen signos distintos.",
             "x^2+bx+c=(x+p)(x+q)", [("$x^2+7x+12$", "$3\\cdot4=12$ y $3+4=7$: $\\ro{(x+3)(x+4)}$.")], n_ej=8)
    K.bloque(S(7), "Suma y diferencia de cubos", "La suma y la diferencia de cubos se factorizan en un binomio por un trinomio.",
             "a^3+b^3=(a+b)(a^2-ab+b^2);\\quad a^3-b^3=(a-b)(a^2+ab+b^2)", [("$8y^3+1$", "$\\ro{(2y+1)(4y^2-2y+1)}$.")], n_ej=6, cols=1)
    K.bloque(S(8), "Trinomio de la forma ax²+bx+c", "Se buscan dos números cuyo producto sea $a\\cdot c$ y su suma $b$; con ellos se separa el término central y se factoriza por agrupación.",
             "", [("$2x^2+7x+3$", "$a\\cdot c=6$: $6$ y $1$. $2x^2+6x+x+3=2x(x+3)+(x+3)=\\ro{(x+3)(2x+1)}$.")], n_ej=6, cols=1)
    K.bloque(S(9), "Factorización combinada", "Para factorizar completamente: 1) extrae el factor común; 2) identifica el caso (diferencia de cuadrados, trinomio, cubos, agrupación); 3) revisa si algún factor se puede seguir factorizando.",
             "", [("$2x^3-2x$", "$2x(x^2-1)=\\ro{2x(x+1)(x-1)}$.")], n_ej=6, cols=1)

    # ítems
    def sm_f(sub, d_, fs_ok, wrongs, h="Resolver problemas"):
        e = sp.expand(sp.Mul(*fs_ok))
        ok = f"${prod(*fs_ok)}$"
        cands = [(f"${prod(*w)}$" if isinstance(w, (list, tuple)) else w, r) for w, r in wrongs]
        K.sm(sub, d_, f"La factorización de ${P(e)}$ es:", ok, distintos(ok, cands), hab=h)
    sm_f(S(1), "B", [4 * x**2, x + 2], [([4 * x, x**2 + 2 * x], "no extrae todo el factor común"), ([4 * x**2, x + 8], "no divide el $8$"), ([8 * x**2, x + 1], "toma el mayor coeficiente")])
    sm_f(S(1), "B", [3 * a, a - 4], [([3, a**2 - 4 * a], "no extrae la $a$"), ([3 * a, a + 4], "error de signo"), ([a, 3 * a - 4], "no extrae el $3$ del $-12$")])
    sm_f(S(1), "M", [6 * x**2 * y, 2 * x - 3 * y], [([6 * x * y, 2 * x**2 - 3 * x * y], "no extrae todo"), ([6 * x**2 * y, 2 * x + 3 * y], "error de signo"), ([3 * x**2 * y, 4 * x - 6 * y], "no extrae el m.c.d.")])
    sm_f(S(1), "A", [x, x**2 - x + 1], [([x, x**2 - x], "olvida el $1$"), ([x**2, x - 1], "pierde términos"), ([x, x**2 - x - 1], "error de signo")])
    K.sm(S(2), "B", "La factorización de $3x(x-2)+2y(x-2)$ es:", "$(x-2)(3x+2y)$", [("$(x-2)(3x\\cdot2y)$", "multiplica los restos"), ("$(x-2)^2(3x+2y)$", "repite el factor"), ("$5xy(x-2)$", "suma términos no semejantes")], hab="Resolver problemas")
    K.sm(S(2), "M", "La factorización de $x(a+b)-(a+b)$ es:", "$(a+b)(x-1)$", [("$(a+b)x$", "olvida el $-1$"), ("$(a+b)(x+1)$", "error de signo"), ("$x(a+b)^2$", "eleva")], hab="Resolver problemas")
    K.sm(S(2), "A", "La factorización de $x(a-b)+y(b-a)$ es:", "$(a-b)(x-y)$", [("$(a-b)(x+y)$", "no cambia el signo de $(b-a)$"), ("$(a+b)(x-y)$", "cambia el binomio"), ("$(a-b)(b-a)xy$", "multiplica todo")], hab="Resolver problemas")
    sm_f(S(3), "M", [x + 3, x**2 + 2], [([x + 3, x**2 + 3], "error al agrupar"), ([x + 2, x**2 + 3], "intercambia"), ([x**2, x + 3], "pierde el $2$")])
    sm_f(S(3), "M", [a + b, x + y], [([a + b, x * y], "multiplica"), ([a * x, b * y], "agrupa mal"), ([a + x, b + y], "agrupa mal")])
    sm_f(S(3), "A", [2 * x - 1, 2 * x**2 + 3], [([2 * x + 1, 2 * x**2 - 3], "error de signo"), ([2 * x - 1, 2 * x**2 - 3], "error de signo en el segundo grupo"), ([2 * x**2, 2 * x + 3], "pierde términos")])
    sm_f(S(4), "B", [(x + 3)**2], [("$(x+9)^2$", "no saca la raíz"), ("$(x+3)(x-3)$", "confunde con diferencia"), ("$(x+6)^2$", "usa el término central")])
    sm_f(S(4), "M", [(2 * y - 5)**2], [("$(2y+5)^2$", "error de signo"), ("$(4y-25)^2$", "no saca raíces"), ("$(2y-5)(2y+5)$", "confunde con diferencia")])
    K.sm(S(4), "M", "¿Cuál es un trinomio cuadrado perfecto?", "$x^2-10x+25$", [("$x^2+8x+12$", "el $12$ no es cuadrado"), ("$x^2+5x+25$", "falta duplicar"), ("$x^2-25$", "es un binomio")], hab="Argumentar")
    sm_f(S(4), "A", [(3 * x - 2 * y)**2], [("$(3x+2y)^2$", "error de signo"), ("$(9x-4y)^2$", "no saca raíces"), ("$(3x-2y)(3x+2y)$", "confunde con diferencia")])
    sm_f(S(5), "B", [x + 3, x - 3], [("$(x-3)^2$", "confunde con cuadrado de binomio"), ("$(x+9)(x-9)$", "no saca raíces"), ("$(x+3)^2$", "confunde con cuadrado")])
    sm_f(S(5), "M", [5 * a + 4 * b, 5 * a - 4 * b], [("$(25a+16b)(25a-16b)$", "no saca raíces"), ("$(5a-4b)^2$", "confunde con cuadrado"), ("$(5a+4b)^2$", "confunde con cuadrado")])
    K.sm(S(5), "A", "La factorización completa de $x^4-16$ es:", "$(x^2+4)(x+2)(x-2)$", [("$(x^2+4)(x^2-4)$", "no factoriza completamente"), ("$(x+2)^2(x-2)^2$", "confunde con cuadrados"), ("$(x^2-4)^2$", "confunde con cuadrado")], hab="Resolver problemas")
    K.sm(S(5), "A", "$57^2-43^2$ es igual a:", "$1{.}400$", [("$196$", "calcula $14^2$"), ("$10{.}000$", "calcula $100^2$"), ("$1{.}960$", "multiplica mal")], hab="Resolver problemas")
    sm_f(S(6), "B", [x + 3, x + 4], [([x + 2, x + 6], "solo cumple el producto"), ([x + 1, x + 12], "solo cumple el producto"), ([x - 3, x - 4], "error de signo")])
    sm_f(S(6), "M", [x - 7, x + 2], [([x + 7, x - 2], "error de signo"), ([x - 7, x - 2], "olvida que $c<0$"), ([x - 14, x + 1], "solo cumple el producto")])
    sm_f(S(6), "M", [x - 5, x - 6], [([x + 5, x + 6], "error de signo"), ([x - 3, x - 10], "solo cumple el producto"), ([x - 2, x - 15], "solo cumple el producto")])
    sm_f(S(6), "A", [x**2 + 3, x**2 - 5], [([x + 3, x - 5], "olvida el $x^2$"), ([x**2 - 3, x**2 + 5], "error de signo"), ([x**2 + 5, x**2 - 3], "error de signo")])
    sm_f(S(7), "M", [x + 2, x**2 - 2 * x + 4], [([x + 2, x**2 + 2 * x + 4], "signo del término central"), ([x + 2, x**2 - 4 * x + 4], "duplica"), ([x + 2, x**2 + 4], "olvida el término central")])
    sm_f(S(7), "A", [x - 2, x**2 + 2 * x + 4], [([x - 2, x**2 - 2 * x + 4], "signo del término central"), ([x - 2, x**2 + 4], "olvida el término central"), ([x + 2, x**2 - 2 * x + 4], "usa la suma de cubos")])
    sm_f(S(7), "A", [2 * a - 3 * b, 4 * a**2 + 6 * a * b + 9 * b**2], [([2 * a - 3 * b, 4 * a**2 - 6 * a * b + 9 * b**2], "signo del término central"), ([2 * a - 3 * b, 4 * a**2 + 9 * b**2], "olvida el término central"), ([8 * a - 27 * b, a**2 + a * b + b**2], "no saca raíces cúbicas")])
    sm_f(S(8), "M", [2 * x + 1, x + 3], [([2 * x + 3, x + 1], "intercambia"), ([2 * x + 6, x + 1], "no divide por $a$"), ([x + 1, x + 3], "olvida el $2$")])
    sm_f(S(8), "M", [3 * x - 2, x + 1], [([3 * x + 2, x - 1], "error de signo"), ([3 * x - 1, x + 2], "intercambia"), ([3 * x + 1, x - 2], "intercambia y cambia signos")])
    sm_f(S(8), "A", [2 * x + 3, 3 * x + 2], [([6 * x + 1, x + 6], "busca solo el producto"), ([2 * x + 2, 3 * x + 3], "repite"), ([6 * x + 3, x + 2], "no divide por $a$")])
    sm_f(S(9), "M", [2, x + 3, x - 3], [("$(2x+6)(x-3)$", "no extrae el factor común"), ("$2(x-3)^2$", "confunde con cuadrado"), ("$2(x^2-9)$", "no factoriza completamente")])
    sm_f(S(9), "M", [3 * x, x + 2, x - 2], [("$3x(x^2-4)$", "no factoriza completamente"), ("$3(x^3-4x)$", "no extrae la $x$"), ("$3x(x-2)^2$", "confunde con cuadrado")])
    sm_f(S(9), "A", [2 * x, x**2 + 1, x + 1, x - 1], [("$2x(x^4-1)$", "no factoriza"), ("$2x(x^2+1)(x^2-1)$", "no termina"), ("$2x(x+1)^2(x-1)^2$", "confunde con cuadrados")])
    K.sm(S(9), "M", "El área de un rectángulo es $x^2+7x+12$ y un lado mide $x+3$. El otro mide:", "$x+4$", [("$x+9$", "resta"), ("$x+12$", "toma el término libre"), ("$x+7$", "toma el coeficiente central")], hab="Modelar")
    vf = [(S(1), "B", "$6x+9=3(2x+3)$.", True, "Factor común $3$."), (S(1), "M", "$4x^3+8x^2=4x(x^2+2x)$ está completamente factorizado.", False, "Falta $x$: $4x^2(x+2)$."),
          (S(2), "M", "$a(x-y)+b(y-x)=(x-y)(a-b)$.", True, "$y-x=-(x-y)$."), (S(3), "M", "$ax+ay+bx+by=(a+b)(x+y)$.", True, "Agrupación."),
          (S(4), "B", "$x^2+6x+9=(x+3)^2$.", True, "Trinomio cuadrado perfecto."), (S(4), "M", "$x^2+4x+16$ es un trinomio cuadrado perfecto.", False, "El doble producto sería $8x$."),
          (S(5), "B", "$x^2+9=(x+3)(x-3)$.", False, "Es una suma: no se factoriza así."), (S(5), "M", "$4a^2-1=(2a+1)(2a-1)$.", True, "Diferencia de cuadrados."),
          (S(6), "B", "$x^2+5x+6=(x+2)(x+3)$.", True, "$2\\cdot3=6$, $2+3=5$."), (S(6), "M", "$x^2-x-12=(x-4)(x+3)$.", True, "$-4\\cdot3=-12$, $-4+3=-1$."),
          (S(6), "A", "$x^2+x+1$ se factoriza como $(x+a)(x+b)$ con $a$, $b$ enteros.", False, "No hay enteros con producto $1$ y suma $1$."),
          (S(7), "M", "$x^3+1=(x+1)(x^2+x+1)$.", False, "$(x+1)(x^2-x+1)$."), (S(7), "A", "$a^3-b^3=(a-b)(a^2+ab+b^2)$.", True, "Diferencia de cubos."),
          (S(8), "M", "$2x^2+5x+2=(2x+1)(x+2)$.", True, "Se comprueba multiplicando."), (S(9), "A", "$x^3-x=x(x+1)(x-1)$.", True, "Factor común y diferencia de cuadrados."),
          (S(9), "A", "$2x^2-8=(2x+4)(x-2)$ está completamente factorizado.", False, "Falta extraer el $2$: $2(x+2)(x-2)$.")]
    for sub, d_, e, v, j in vf:
        K.vf(sub, d_, e, v, j)
    K.tp(S(5), "B", "Relaciona cada expresión con su factorización.", [("$x^2-1$", "$(x+1)(x-1)$"), ("$x^2-2x+1$", "$(x-1)^2$"), ("$x^2+2x+1$", "$(x+1)^2$"), ("$x^2-x$", "$x(x-1)$")], ["$(x-1)(x+2)$"])
    K.tp(S(6), "M", "Relaciona cada trinomio con su factorización.", [("$x^2+5x+6$", "$(x+2)(x+3)$"), ("$x^2-5x+6$", "$(x-2)(x-3)$"), ("$x^2+x-6$", "$(x+3)(x-2)$"), ("$x^2-x-6$", "$(x-3)(x+2)$")], ["$(x+6)(x-1)$"])
    K.tp(S(9), "M", "Relaciona cada expresión con el caso de factorización.", [("$a^2-b^2$", "diferencia de cuadrados"), ("$a^2+2ab+b^2$", "trinomio cuadrado perfecto"), ("$a^3+b^3$", "suma de cubos"), ("$ax+ay$", "factor común")], ["agrupación"])
    K.tp(S(7), "M", "Relaciona cada expresión con su factorización.", [("$x^3+8$", "$(x+2)(x^2-2x+4)$"), ("$x^3-8$", "$(x-2)(x^2+2x+4)$"), ("$x^3+1$", "$(x+1)(x^2-x+1)$"), ("$x^3-1$", "$(x-1)(x^2+x+1)$")], ["$(x-2)(x^2-2x+4)$"])

    ficha = {"numero": 2, "titulo": "Factorización",
             "oa": {"numero": "3", "texto": "Desarrollar los productos notables de manera concreta, pictórica y simbólica:\\begin{itemize}\\item transformando productos en sumas y viceversa;\\item aplicándolos a situaciones concretas;\\item completando el cuadrado del binomio;\\item utilizándolos en la reducción y desarrollo de expresiones algebraicas.\\end{itemize}"},
             "objetivo": "Factorizar expresiones algebraicas, transformando sumas en productos.",
             "indicadores": ["Factorizan por factor común monomio y polinomio.", "Factorizan por agrupación de términos.",
                             "Factorizan trinomios cuadrados perfectos y diferencias de cuadrados.", "Factorizan trinomios $x^2+bx+c$ y $ax^2+bx+c$.",
                             "Factorizan sumas y diferencias de cubos.", "Factorizan completamente combinando métodos."],
             "definicion": "\\textbf{Factorizar} una expresión es escribirla como un producto de factores.",
             "ejemplo": "$x^2-9=(x+3)(x-3)$.", "figuras": []}
    K.escribir(ficha)
    registrar(entrada(cod, "1M", "lenguaje_y_expresiones_algebraicas", "C", "Factorización", "OA 3",
                      "Desarrollar los productos notables de manera concreta, pictórica y simbólica: transformando productos en sumas y viceversa; aplicándolos a situaciones concretas; completando el cuadrado del binomio; utilizándolos en la reducción y desarrollo de expresiones algebraicas.",
                      "Factorización de expresiones algebraicas.", K.carpeta, subs))



# ====================================================================================== ECUACIÓN DE LA RECTA
def PT(px, py):
    return f"({R(px)},{R(py)})"


def RAD(N):
    """Raíz cuadrada de un racional, simplificada, en LaTeX."""
    v = sp.sqrt(sp.Rational(N))
    co, rest = v.as_coeff_Mul()
    if rest == 1:
        return R(co)
    rad = rest.args[0] if rest.is_Pow else rest
    return ("" if co == 1 else R(co)) + f"\\sqrt{{{rad}}}"


def LIN(m_, b_):
    m_, b_ = sp.Rational(m_), sp.Rational(b_)
    return "y=" + (P(m_ * x + b_) if (m_ or b_) else "0")


def GEN(A, B, C):
    return P(A * x + B * y + C) + "=0"


def EQ(A, B, C):
    return P(A * x + B * y) + "=" + R(C)


def SIS(e1, e2):
    return "\\begin{cases}" + e1 + "\\\\" + e2 + "\\end{cases}"


def recta():
    cod = "1M-ALG-RECTA"
    subs = ["Plano cartesiano y puntos", "Distancia entre dos puntos", "Pendiente de una recta", "Forma explícita",
            "Forma punto-pendiente", "Recta que pasa por dos puntos", "Forma general", "Rectas horizontales y verticales", "Representación gráfica"]
    K = Contenido(cod, "contenido/algebra/1M/ecuacion_recta", "Ecuación de la recta", "Ecuación de la recta (OA 5)",
                  "Plano cartesiano, distancia, pendiente y formas de la ecuación de la recta", "OA 5")
    S = lambda k: f"{cod}-{k:02d}"  # noqa: E731

    # 01 plano cartesiano
    pts = [(3, 2), (-4, 1), (-2, -5), (6, -3), (0, 4), (-7, 0), (5, 5), (-1, -1), (0, 0), (Rt(1, 2), -3)]

    def cuad(px, py):
        if px == 0 and py == 0:
            return "es el \\ro{origen}"
        if px == 0:
            return "está \\ro{sobre el eje $Y$}"
        if py == 0:
            return "está \\ro{sobre el eje $X$}"
        return "está en el \\ro{cuadrante " + ("I" if px > 0 and py > 0 else "II" if px < 0 < py else "III" if px < 0 and py < 0 else "IV") + "}"
    l1 = [("B", f"$P{PT(px, py)}$", f"${R(abs(px))}$ unidades a la {'derecha' if px >= 0 else 'izquierda'} y ${R(abs(py))}$ {'hacia arriba' if py >= 0 else 'hacia abajo'}; {cuad(px, py)}.") for px, py in pts]
    l1 += [("M", "¿El punto $(2,7)$ pertenece a la recta $y=3x+1$?", "$3\\cdot2+1=7$: \\ro{sí}."), ("M", "¿El punto $(-1,4)$ pertenece a la recta $y=2x+5$?", "$2(-1)+5=3\\ne4$: \\ro{no}."),
           ("M", "Halla $k$ para que $(k,5)$ pertenezca a $y=2x-3$.", "$5=2k-3$: $\\ro{k=4}$."), ("A", "Halla $k$ para que $(3,k)$ pertenezca a $2x-3y+6=0$.", "$6-3k+6=0$: $\\ro{k=4}$."),
           ("A", "Si $(a,b)$ está en el cuadrante II, ¿en qué cuadrante está $(-a,b)$? ¿y $(b,a)$?", "$(-a,b)$ en el \\ro{I}; $(b,a)$ en el \\ro{IV}.")]
    K.seccion("Plano cartesiano y puntos", S(1), "representacion", "Describe la ubicación de cada punto e indica el cuadrante o eje en que se encuentra.", l1, cols=1, cols_sol=1, hab="Representar")

    # 02 distancia
    dpar = [((1, 2), (4, 6)), ((-2, 3), (3, -1)), ((0, 0), (5, 12)), ((-4, -3), (0, 0)), ((7, 2), (7, -5)), ((-1, -1), (2, 3)), ((3, 4), (6, 8)),
            ((-5, -5), (0, 0)), ((2, -3), (-2, 1)), ((0, 7), (24, 0)), ((2, 3), (6, 7)), ((-3, 4), (1, -2)), ((0, 0), (9, 12)), ((-5, -2), (-1, 3)),
            ((4, -3), (4, 2)), ((-2, -2), (2, 2)), ((1, 5), (4, 9)), ((-6, -6), (-2, -1))]
    l2 = []
    for (x1, y1), (x2, y2) in dpar:
        N = (x2 - x1)**2 + (y2 - y1)**2
        d_ = "B" if sp.sqrt(N).is_Integer else ("M" if sp.sqrt(N).as_coeff_Mul()[0] == 1 else "A")
        l2.append((d_, f"$A{PT(x1, y1)}$ y $B{PT(x2, y2)}$", f"$d=\\sqrt{{{(x2 - x1)**2}+{(y2 - y1)**2}}}=\\ro{{{RAD(N)}}}$"))
    l2 += [("A", "Calcula el perímetro del triángulo de vértices $A(0,0)$, $B(4,0)$ y $C(4,3)$.", "$4+3+5=\\ro{12}$."),
           ("A", "Halla $k>0$ si la distancia entre $(1,k)$ y $(4,0)$ es $5$.", "$9+k^2=25$: $\\ro{k=4}$.")]
    K.seccion("Distancia entre dos puntos", S(2), "practica", "Calcula la distancia entre los puntos.", l2, hab="Resolver problemas")

    # 03 pendiente
    ppar = [((1, 2), (3, 6)), ((-2, 5), (4, -1)), ((0, 0), (2, 4)), ((-3, -2), (0, 4)), ((1, -3), (4, 0)), ((-1, 2), (2, 2)), ((3, 7), (6, 1)),
            ((0, -5), (2, -1)), ((-4, -2), (1, 3)), ((2, 1), (6, 3)), ((-1, 4), (3, 1)), ((5, -2), (-1, 2))]
    l3 = []
    for (x1, y1), (x2, y2) in ppar:
        mm = sp.Rational(y2 - y1, x2 - x1)
        tipo = "creciente" if mm > 0 else ("decreciente" if mm < 0 else "horizontal")
        l3.append(("B" if mm.q == 1 else "M", f"$A{PT(x1, y1)}$ y $B{PT(x2, y2)}$", f"$m=\\dfrac{{{y2}-{par(y1)}}}{{{x2}-{par(x1)}}}=\\ro{{{R(mm)}}}$ ({tipo})."))
    l3 += [("M", "¿Qué pendiente tiene la recta que pasa por $(5,3)$ y $(5,-2)$?", "$x_2-x_1=0$: \\ro{no está definida} (recta vertical)."),
           ("A", "Halla $k$ para que la recta que pasa por $(1,k)$ y $(3,7)$ tenga pendiente $2$.", "$\\dfrac{7-k}{2}=2$: $\\ro{k=3}$."),
           ("A", "¿Están alineados $A(0,1)$, $B(2,5)$ y $C(4,9)$? Justifica.", "$m_{AB}=m_{BC}=2$: \\ro{sí}.")]
    K.seccion("Pendiente de una recta", S(3), "practica", "Calcula la pendiente de la recta que pasa por los puntos e indica si es creciente, decreciente u horizontal.", l3, hab="Resolver problemas")

    # 04 explícita
    ex = [(2, 3), (-1, 4), (Rt(1, 2), -3), (-3, 0), (5, -2), (Rt(-2, 3), 1), (0, 6), (4, -7), (Rt(3, 4), 2), (-5, -1)]
    l4 = [("B" if sp.Rational(m_).q == 1 else "M", f"${LIN(m_, b_)}$", f"$m=\\ro{{{R(m_)}}}$, $b=\\ro{{{R(b_)}}}$; corta al eje $Y$ en $\\ro{{(0,{R(b_)})}}$.") for m_, b_ in ex]
    l4 += [("M", "Escribe la ecuación de la recta de pendiente $-4$ y ordenada al origen $7$.", "$\\ro{y=-4x+7}$."),
           ("M", "Escribe la ecuación de la recta de pendiente $\\dfrac{1}{3}$ que pasa por el origen.", "$\\ro{y=\\dfrac{1}{3}x}$."),
           ("A", "La recta $y=mx+5$ pasa por $(2,1)$. Halla $m$.", "$1=2m+5$: $\\ro{m=-2}$.")]
    K.seccion("Forma explícita", S(4), "representacion", "Identifica la pendiente $m$ y la ordenada al origen $b$.", l4, hab="Representar")

    # 05 punto-pendiente
    pp = [(2, (1, 3)), (-1, (4, 5)), (Rt(1, 2), (-2, 0)), (3, (0, -4)), (Rt(-2, 3), (3, 1)), (5, (-1, -1)), (0, (2, 6)), (-4, (0, 2)), (Rt(3, 4), (-3, 5)), (7, (1, -6))]
    l5 = []
    for m_, (x1, y1) in pp:
        b_ = y1 - sp.Rational(m_) * x1
        l5.append(("B" if sp.Rational(m_).q == 1 else "M", f"$m={R(m_)}$, punto ${PT(x1, y1)}$",
                   f"$y-{par(y1)}={R(m_)}(x-{par(x1)})$; $\\ro{{{LIN(m_, b_)}}}$"))
    K.seccion("Forma punto-pendiente", S(5), "practica", "Construye la ecuación de la recta con la pendiente y el punto dados. Escríbela en forma explícita.", l5, cols=1, cols_sol=1, hab="Resolver problemas")

    # 06 dos puntos
    dp = [((1, 2), (3, 6)), ((-2, 5), (4, -1)), ((0, 0), (2, 4)), ((-3, -2), (0, 4)), ((1, -3), (4, 0)), ((-1, 2), (2, 2)), ((3, 7), (6, 1)),
          ((0, -5), (2, -1)), ((-4, -2), (1, 3)), ((2, 1), (6, 3)), ((-1, 4), (3, 1))]
    l6 = []
    for (x1, y1), (x2, y2) in dp:
        mm = sp.Rational(y2 - y1, x2 - x1)
        b_ = y1 - mm * x1
        l6.append(("M" if mm.q == 1 else "A", f"$A{PT(x1, y1)}$ y $B{PT(x2, y2)}$", f"$m={R(mm)}$; $\\ro{{{LIN(mm, b_)}}}$"))
    l6 += [("M", "$A(5,3)$ y $B(5,-2)$", "Misma abscisa: recta vertical $\\ro{x=5}$ (no tiene forma explícita).")]
    K.seccion("Recta que pasa por dos puntos", S(6), "practica", "Construye la ecuación de la recta que pasa por los puntos. Escríbela en forma explícita.", l6, cols=1, cols_sol=1, hab="Resolver problemas")

    # 07 general
    gs = [(3, -2, 6), (2, 1, -4), (1, -1, 3), (4, 2, 8), (5, -3, 15), (1, 2, -6), (6, 3, -9), (2, -5, 10), (3, 4, 12), (7, -1, 0)]
    l7 = []
    for A, B, C in gs:
        mm, b_ = sp.Rational(-A, B), sp.Rational(-C, B)
        l7.append(("B" if mm.q == 1 and b_.q == 1 else "M", f"${GEN(A, B, C)}$", f"$\\ro{{{LIN(mm, b_)}}}$; $m={R(mm)}$, $b={R(b_)}$."))
    to_g = [(2, 3), (-1, 4), (Rt(1, 2), -3), (Rt(-2, 3), 1), (Rt(3, 4), 2)]
    for m_, b_ in to_g:
        m_, b_ = sp.Rational(m_), sp.Rational(b_)
        L = sp.ilcm(m_.q, b_.q)
        A, B, C = -m_ * L, L, -b_ * L
        if A < 0:
            A, B, C = -A, -B, -C
        l7.append(("M" if L == 1 else "A", f"Escribe ${LIN(m_, b_)}$ en forma general.", f"$\\ro{{{GEN(A, B, C)}}}$"))
    K.seccion("Forma general", S(7), "practica", "Escribe cada ecuación en forma explícita e identifica $m$ y $b$.", l7, hab="Resolver problemas")

    # 08 horizontales y verticales
    l8 = [("B", "Recta horizontal que pasa por $(3,5)$", "$\\ro{y=5}$; $m=0$."), ("B", "Recta vertical que pasa por $(-2,1)$", "$\\ro{x=-2}$; pendiente no definida."),
          ("B", "Recta que pasa por $(1,4)$ y $(6,4)$", "$\\ro{y=4}$."), ("B", "Recta que pasa por $(3,-1)$ y $(3,7)$", "$\\ro{x=3}$."),
          ("B", "Eje $X$", "$\\ro{y=0}$."), ("B", "Eje $Y$", "$\\ro{x=0}$."),
          ("M", "Recta paralela al eje $X$ que pasa por $(-4,-6)$", "$\\ro{y=-6}$."), ("M", "Recta paralela al eje $Y$ que pasa por $\\left(\\dfrac{1}{2},3\\right)$", "$\\ro{x=\\dfrac{1}{2}}$."),
          ("M", "Punto de intersección de $x=2$ e $y=-3$", "$\\ro{(2,-3)}$."), ("A", "Área del rectángulo limitado por $x=0$, $x=4$, $y=0$ e $y=3$", "$4\\cdot3=\\ro{12}$.")]
    K.seccion("Rectas horizontales y verticales", S(8), "practica", "Escribe la ecuación de la recta descrita.", l8, hab="Representar")

    # 09 gráfica
    gr = [(2, 1), (-1, 4), (Rt(1, 2), -3), (3, -2), (-2, 5), (Rt(-1, 3), 2), (1, 0), (-3, -3)]
    l9 = []
    for m_, b_ in gr:
        m_, b_ = sp.Rational(m_), sp.Rational(b_)
        x2 = m_.q
        xi = -b_ / m_
        l9.append(("B" if m_.q == 1 else "M", f"${LIN(m_, b_)}$", f"Puntos $\\ro{{(0,{R(b_)})}}$ y $\\ro{{{PT(x2, m_ * x2 + b_)}}}$; corta al eje $X$ en ${PT(xi, 0)}$; {'creciente' if m_ > 0 else 'decreciente'}."))
    l9 += [("B", "$y=-3$", "Recta \\ro{horizontal} por $(0,-3)$."), ("M", "$2x+y=4$", "Corta los ejes en $\\ro{(0,4)}$ y $\\ro{(2,0)}$.")]
    K.seccion("Representación gráfica", S(9), "representacion", "Encuentra dos puntos de la recta (por ejemplo, el intercepto con el eje $Y$ y otro) para graficarla.", l9, cols=1, cols_sol=1, hab="Representar")
    err = [("M", "Pedro calculó la pendiente entre $(1,2)$ y $(3,8)$ como $\\dfrac{3-1}{8-2}=\\dfrac{1}{3}$.", "Invirtió el cociente: $m=\\dfrac{8-2}{3-1}=\\ro{3}$."),
           ("M", "Valentina dijo que la recta $y=5$ tiene pendiente $5$.", "Es horizontal: $\\ro{m=0}$."),
           ("A", "Tomás dijo que la pendiente de $2x+3y=6$ es $2$.", "$y=-\\dfrac{2}{3}x+2$: $\\ro{m=-\\dfrac{2}{3}}$."),
           ("A", "Isidora calculó la distancia entre $(0,0)$ y $(3,4)$ como $3+4=7$.", "$d=\\sqrt{9+16}=\\ro{5}$.")]
    K.seccion("Detecta y corrige el error", S(9), "detecta_el_error", "Encuentra el error y corrígelo.", err, cols=1, cols_sol=1, hab="Argumentar")
    prob = [("M", "Un taxi cobra $\\$500$ de bajada de bandera y $\\$300$ por kilómetro. Escribe el costo $y$ en función de los kilómetros $x$ y calcula el costo de $12$ km.", "$\\ro{y=300x+500}$; $\\ro{\\$4{.}100}$."),
            ("M", "Un estanque tiene $800$ L y pierde $25$ L por minuto. Escribe la ecuación y calcula en cuánto tiempo se vacía.", "$y=-25x+800$; $\\ro{32}$ minutos."),
            ("A", "Un plan de telefonía cuesta $\\$12{.}000$ con $2$ GB y $\\$18{.}000$ con $5$ GB. Suponiendo una relación lineal, escribe la ecuación.", "$m=2{.}000$: $\\ro{y=2{.}000x+8{.}000}$.")]
    K.seccion("Problemas con la recta", S(9), "problema_rutinario", "Modela con la ecuación de una recta y responde.", prob, cols=1, cols_sol=1, hab="Modelar")

    # teoría
    K.bloque(S(1), "Plano cartesiano y puntos", "El \\textbf{plano cartesiano} está formado por dos rectas numéricas perpendiculares, el eje $X$ (horizontal) y el eje $Y$ (vertical), que se cortan en el origen $O(0,0)$ y dividen el plano en cuatro cuadrantes. Un punto se representa por un par ordenado $(x,y)$: la primera componente indica la posición horizontal y la segunda, la vertical.",
             "", [("$A(3,2)$", "Se ubica $3$ unidades a la derecha y $2$ hacia arriba del origen: cuadrante \\ro{I}.")], n_ej=6, cols=1)
    K.bloque(S(2), "Distancia entre dos puntos", "La distancia entre $A(x_1,y_1)$ y $B(x_2,y_2)$ se obtiene con el teorema de Pitágoras, usando las diferencias de las coordenadas como catetos.",
             "d=\\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}", [("$A(1,1)$ y $B(5,4)$", "$d=\\sqrt{4^2+3^2}=\\sqrt{25}=\\ro{5}$.")], n_ej=8)
    K.bloque(S(3), "Pendiente de una recta", "La \\textbf{pendiente} mide la inclinación de la recta respecto del eje $X$: es la tangente del ángulo de inclinación. Con dos puntos de la recta se calcula como el cociente entre la variación de $y$ y la variación de $x$.",
             "m=\\dfrac{y_2-y_1}{x_2-x_1},\\quad x_2\\ne x_1", [("$(0,0)$ y $(4,3)$", "$m=\\dfrac{3-0}{4-0}=\\ro{\\dfrac{3}{4}}$.")],
             importante=["$m>0$: la recta es creciente; $m<0$: decreciente; $m=0$: horizontal; vertical: la pendiente no está definida."], n_ej=8)
    K.bloque(S(4), "Forma explícita", "En la forma explícita, $m$ es la pendiente y $b$ es la ordenada al origen: el valor donde la recta corta al eje $Y$.",
             "y=mx+b", [("$y=2x+3$", "$m=\\ro{2}$ (sube $2$ por cada unidad en $x$) y corta al eje $Y$ en $\\ro{(0,3)}$.")], n_ej=6)
    K.bloque(S(5), "Forma punto-pendiente", "Si se conoce un punto $(x_1,y_1)$ de la recta y su pendiente $m$, la ecuación es:",
             "y-y_1=m(x-x_1)", [("Pasa por $P(1,4)$ con $m=-3$", "$y-4=-3(x-1)\\Rightarrow y=-3x+3+4$: $\\ro{y=-3x+7}$.")], n_ej=6, cols=1)
    K.bloque(S(6), "Recta que pasa por dos puntos", "Con dos puntos, primero se calcula la pendiente y luego se usa la forma punto-pendiente con cualquiera de ellos.",
             "", [("$A(1,2)$ y $B(3,6)$", "$m=\\dfrac{6-2}{3-1}=2$; $y-2=2(x-1)$: $\\ro{y=2x}$.")], n_ej=6, cols=1)
    K.bloque(S(7), "Forma general", "La forma general es $Ax+By+C=0$, con $A$ y $B$ no simultáneamente nulos. Para pasarla a forma explícita se despeja $y$; así, $m=-\\dfrac{A}{B}$ y $b=-\\dfrac{C}{B}$.",
             "Ax+By+C=0", [("$3x-2y+6=0$", "$-2y=-3x-6\\Rightarrow\\ro{y=\\dfrac{3}{2}x+3}$.")], n_ej=8)
    K.bloque(S(8), "Rectas horizontales y verticales", "Una recta \\textbf{horizontal} tiene pendiente $0$ y su ecuación es $y=c$. Una recta \\textbf{vertical} no tiene pendiente definida y su ecuación es $x=a$.",
             "", [("$y=5$", "Horizontal: pasa por $(x,5)$ para todo $x$."), ("$x=-2$", "Vertical: pasa por $(-2,y)$ para todo $y$.")], n_ej=6)
    K.bloque(S(9), "Representación gráfica", "Para graficar una recta basta con dos puntos. Lo más simple es usar la ordenada al origen $(0,b)$ y avanzar según la pendiente: si $m=\\dfrac{p}{q}$, se avanzan $q$ unidades en $x$ y $p$ en $y$.",
             "", [("$y=2x+1$", "Pasa por $(0,1)$; avanzando $1$ en $x$ sube $2$: $\\ro{(1,3)}$.")], n_ej=5, cols=1)

    # ítems
    K.sm(S(1), "B", "El punto $(-3,5)$ está en el cuadrante:", "II", [("I", "ignora el signo"), ("III", "confunde signos"), ("IV", "intercambia coordenadas")], hab="Representar")
    K.sm(S(1), "B", "¿Cuál punto está sobre el eje $Y$?", "$(0,-4)$", [("$(-4,0)$", "confunde ejes"), ("$(4,4)$", "está en la bisectriz"), ("$(-4,-4)$", "cuadrante III")], hab="Representar")
    K.sm(S(1), "M", "¿Qué punto pertenece a la recta $y=3x-2$?", "$(2,4)$", [("$(4,2)$", "intercambia coordenadas"), ("$(0,2)$", "error de signo"), ("$(1,3)$", "olvida restar $2$")], hab="Resolver problemas")
    K.sm(S(1), "M", "Si $(k,5)$ pertenece a $y=2x-3$, entonces $k$ vale:", "$4$", [("$7$", "evalúa en lugar de despejar"), ("$1$", "resta en vez de sumar"), ("$13$", "multiplica $5\\cdot2+3$")], hab="Resolver problemas")
    for (x1, y1), (x2, y2), dd in [((1, 2), (4, 6), "B"), ((-2, 3), (3, -1), "M"), ((0, 7), (24, 0), "M")]:
        N = (x2 - x1)**2 + (y2 - y1)**2
        ok = f"${RAD(N)}$"
        dx, dy = abs(x2 - x1), abs(y2 - y1)
        K.sm(S(2), dd, f"La distancia entre $A{PT(x1, y1)}$ y $B{PT(x2, y2)}$ es:", ok,
             distintos(ok, [(f"${dx + dy}$", "suma las diferencias"), (f"${RAD(dx**2 + dy**2 + 2)}$", "error al elevar"), (f"${N}$", "olvida la raíz"), (f"${RAD(abs(dx**2 - dy**2))}$", "resta los cuadrados")]), hab="Resolver problemas")
    K.sm(S(2), "A", "Si la distancia entre $(1,k)$ y $(4,0)$ es $5$ y $k>0$, entonces $k$ es:", "$4$", [("$2$", "usa $5-3$"), ("$16$", "olvida la raíz"), ("$\\sqrt{34}$", "suma $25+9$")], hab="Resolver problemas")
    for (x1, y1), (x2, y2), dd in [((1, 2), (3, 6), "B"), ((-2, 5), (4, -1), "M"), ((2, 1), (6, 3), "M")]:
        mm = sp.Rational(y2 - y1, x2 - x1)
        ok = f"${R(mm)}$"
        K.sm(S(3), dd, f"La pendiente de la recta que pasa por $A{PT(x1, y1)}$ y $B{PT(x2, y2)}$ es:", ok,
             distintos(ok, [(f"${R(1 / mm)}$", "invierte el cociente"), (f"${R(-mm)}$", "error de signo"), (f"${R(sp.Rational(y2 + y1, x2 + x1))}$", "suma en vez de restar"), (f"${R(-1 / mm)}$", "invierte y cambia el signo"), (f"${R(sp.Rational(x2 - x1, y1 - y2) * 3)}$", "error al restar"), (f"${R(y2 - y1)}$", "no divide por $x_2-x_1$")]), hab="Resolver problemas")
    K.sm(S(3), "M", "Una recta con pendiente negativa es:", "decreciente", [("creciente", "confunde el signo"), ("horizontal", "corresponde a $m=0$"), ("vertical", "pendiente no definida")], hab="Argumentar")
    K.sm(S(3), "A", "Para que la recta por $(1,k)$ y $(3,7)$ tenga pendiente $2$, $k$ debe ser:", "$3$", [("$11$", "suma $4$"), ("$5$", "resta $2$"), ("$1$", "despeja mal")], hab="Resolver problemas")
    K.sm(S(4), "B", "En la recta $y=-4x+7$, la pendiente y la ordenada al origen son:", "$m=-4$, $b=7$", [("$m=7$, $b=-4$", "intercambia"), ("$m=4$, $b=7$", "olvida el signo"), ("$m=-4$, $b=-7$", "error de signo")], hab="Representar")
    K.sm(S(4), "M", "La recta $y=mx+5$ pasa por $(2,1)$. Entonces $m$ es:", "$-2$", [("$2$", "error de signo"), ("$3$", "resta mal"), ("$-3$", "despeja mal")], hab="Resolver problemas")
    K.sm(S(4), "M", "La recta $y=\\dfrac{1}{2}x-3$ corta al eje $Y$ en:", "$(0,-3)$", [("$(-3,0)$", "confunde ejes"), ("$(6,0)$", "es el corte con $X$"), ("$\\left(0,\\dfrac{1}{2}\\right)$", "usa la pendiente")], hab="Representar")
    for m_, (x1, y1), dd in [(2, (1, 3), "B"), (-3, (1, 4), "M"), (Rt(1, 2), (-2, 0), "A")]:
        m_ = sp.Rational(m_)
        b_ = y1 - m_ * x1
        ok = f"${LIN(m_, b_)}$"
        K.sm(S(5), dd, f"La recta de pendiente ${R(m_)}$ que pasa por ${PT(x1, y1)}$ es:", ok,
             distintos(ok, [(f"${LIN(m_, y1 + m_ * x1)}$", "error de signo al despejar"), (f"${LIN(m_, y1)}$", "usa $y_1$ como ordenada"), (f"${LIN(x1, y1)}$", "confunde el punto con $m$ y $b$"), (f"${LIN(-m_, b_)}$", "cambia el signo de $m$")]), hab="Resolver problemas")
    for (x1, y1), (x2, y2), dd in [((1, 2), (3, 6), "M"), ((-3, -2), (0, 4), "M"), ((3, 7), (6, 1), "A")]:
        mm = sp.Rational(y2 - y1, x2 - x1)
        b_ = y1 - mm * x1
        ok = f"${LIN(mm, b_)}$"
        K.sm(S(6), dd, f"La recta que pasa por $A{PT(x1, y1)}$ y $B{PT(x2, y2)}$ es:", ok,
             distintos(ok, [(f"${LIN(1 / mm, y1 - x1 / mm)}$", "invierte la pendiente"), (f"${LIN(-mm, y1 + mm * x1)}$", "error de signo en la pendiente"), (f"${LIN(mm, y1)}$", "usa $y_1$ como ordenada"), (f"${LIN(mm, b_ + 1)}$", "error al despejar")]), hab="Resolver problemas")
    K.sm(S(7), "M", "La forma explícita de $3x-2y+6=0$ es:", "$y=\\dfrac{3}{2}x+3$", [("$y=-\\dfrac{3}{2}x-3$", "no cambia los signos al dividir"), ("$y=3x+6$", "olvida dividir por $-2$"), ("$y=\\dfrac{2}{3}x+2$", "invierte")], hab="Resolver problemas")
    K.sm(S(7), "M", "La pendiente de $2x+5y-10=0$ es:", "$-\\dfrac{2}{5}$", [("$\\dfrac{2}{5}$", "olvida el signo"), ("$2$", "toma el coeficiente de $x$"), ("$-\\dfrac{5}{2}$", "invierte")], hab="Resolver problemas")
    K.sm(S(7), "A", "La forma general de $y=\\dfrac{2}{3}x-1$ es:", "$2x-3y-3=0$", [("$2x-3y-1=0$", "no multiplica el $-1$"), ("$2x+3y-3=0$", "error de signo"), ("$3x-2y-3=0$", "invierte coeficientes")], hab="Resolver problemas")
    K.sm(S(8), "B", "La recta horizontal que pasa por $(4,-2)$ es:", "$y=-2$", [("$x=4$", "es la vertical"), ("$y=4$", "usa la abscisa"), ("$x=-2$", "confunde")], hab="Representar")
    K.sm(S(8), "M", "La recta que pasa por $(3,-1)$ y $(3,7)$:", "es vertical, $x=3$", [("es horizontal, $y=3$", "confunde"), ("tiene pendiente $0$", "confunde horizontal y vertical"), ("tiene pendiente $8$", "no divide por $0$")], hab="Argumentar")
    K.sm(S(9), "B", "¿Qué par de puntos sirve para graficar $y=2x+1$?", "$(0,1)$ y $(1,3)$", [("$(1,0)$ y $(3,1)$", "intercambia coordenadas"), ("$(0,2)$ y $(1,1)$", "confunde $m$ y $b$"), ("$(0,1)$ y $(1,2)$", "no aplica la pendiente")], hab="Representar")
    K.sm(S(9), "M", "La recta $2x+y=4$ corta a los ejes en:", "$(2,0)$ y $(0,4)$", [("$(4,0)$ y $(0,2)$", "intercambia"), ("$(2,0)$ y $(0,2)$", "error al despejar"), ("$(-2,0)$ y $(0,4)$", "error de signo")], hab="Representar")
    K.sm(S(9), "A", "Un taxi cobra $\\$500$ fijos más $\\$300$ por km. ¿Cuánto cuesta un viaje de $12$ km?", "$\\$4{.}100$", [("$\\$3{.}600$", "olvida el cargo fijo"), ("$\\$9{.}600$", "multiplica $800\\cdot12$"), ("$\\$6{.}500$", "multiplica el fijo")], hab="Modelar")
    vf = [(S(1), "B", "El punto $(0,5)$ está sobre el eje $X$.", False, "Está sobre el eje $Y$."), (S(1), "B", "El punto $(-2,-3)$ está en el cuadrante III.", True, "Ambas coordenadas son negativas."),
          (S(2), "B", "La distancia entre $(0,0)$ y $(3,4)$ es $5$.", True, "$\\sqrt{9+16}=5$."), (S(2), "M", "La distancia entre $(1,1)$ y $(4,5)$ es $7$.", False, "Es $\\sqrt{9+16}=5$."),
          (S(3), "B", "Una recta con pendiente $0$ es horizontal.", True, "No varía $y$."), (S(3), "M", "La pendiente entre $(2,3)$ y $(4,7)$ es $\\dfrac{1}{2}$.", False, "Es $\\dfrac{4}{2}=2$."),
          (S(3), "A", "Los puntos $(0,1)$, $(2,5)$ y $(4,9)$ están alineados.", True, "Pendiente $2$ entre cada par."),
          (S(4), "B", "La recta $y=-x+3$ es decreciente.", True, "$m=-1<0$."), (S(4), "M", "La recta $y=3x$ pasa por el origen.", True, "$b=0$."),
          (S(5), "M", "La recta de pendiente $2$ que pasa por $(1,5)$ es $y=2x+3$.", True, "$5=2+3$."), (S(6), "M", "La recta que pasa por $(0,2)$ y $(1,5)$ es $y=3x+2$.", True, "$m=3$, $b=2$."),
          (S(7), "M", "La pendiente de $4x-2y+1=0$ es $-2$.", False, "Es $m=-\\dfrac{4}{-2}=2$."), (S(7), "A", "$y=\\dfrac{1}{2}x+3$ equivale a $x-2y+6=0$.", True, "Multiplicando por $2$ y ordenando."),
          (S(8), "B", "La recta $x=4$ es horizontal.", False, "Es vertical."), (S(8), "M", "Una recta vertical tiene pendiente $0$.", False, "Su pendiente no está definida."),
          (S(9), "M", "Para graficar una recta se necesitan al menos tres puntos.", False, "Bastan dos puntos.")]
    for sub, d_, e, v, j in vf:
        K.vf(sub, d_, e, v, j)
    K.tp(S(3), "B", "Relaciona cada pendiente con el tipo de recta.", [("$m=3$", "creciente"), ("$m=-2$", "decreciente"), ("$m=0$", "horizontal"), ("$m$ no definida", "vertical")], ["pasa por el origen"])
    K.tp(S(4), "M", "Relaciona cada recta con su pendiente.", [("$y=2x-5$", "$2$"), ("$y=-3x+1$", "$-3$"), ("$y=\\dfrac{x}{2}+4$", "$\\dfrac{1}{2}$"), ("$y=7$", "$0$")], ["$4$"])
    K.tp(S(7), "M", "Relaciona cada ecuación general con su forma explícita.", [("$2x-y+3=0$", "$y=2x+3$"), ("$x+y-4=0$", "$y=-x+4$"), ("$3x-3y=0$", "$y=x$"), ("$4x+2y-2=0$", "$y=-2x+1$")], ["$y=2x-3$"])
    K.tp(S(2), "M", "Relaciona cada par de puntos con su distancia.", [("$(0,0)$ y $(3,4)$", "$5$"), ("$(0,0)$ y $(5,12)$", "$13$"), ("$(1,1)$ y $(2,2)$", "$\\sqrt{2}$"), ("$(0,7)$ y $(24,0)$", "$25$")], ["$7$"])

    ficha = {"numero": 1, "titulo": "Ecuación de la recta",
             "oa": {"numero": "5", "texto": "Graficar relaciones lineales en dos variables de la forma $f(x,y)=ax+by$; por ejemplo: un haz de rectas paralelas en el plano cartesiano, líneas de nivel en planos inclinados (techo), propagación de olas en el mar y la formación de algunas capas de rocas."},
             "objetivo": "Calcular distancias y pendientes en el plano cartesiano y construir la ecuación de una recta en sus distintas formas.",
             "indicadores": ["Ubican puntos en el plano cartesiano.", "Calculan la distancia entre dos puntos.", "Calculan e interpretan la pendiente de una recta.",
                             "Construyen la ecuación de la recta dados un punto y la pendiente, o dos puntos.", "Transforman la ecuación entre la forma general y la explícita.",
                             "Grafican rectas a partir de su ecuación."],
             "definicion": "La \\textbf{ecuación de la recta} es una expresión algebraica que representa todos los puntos $(x,y)$ de una línea recta en el plano cartesiano.",
             "ejemplo": "$y=2x+3$: pendiente $2$ y ordenada al origen $3$.", "figuras": []}
    K.escribir(ficha)
    registrar(entrada(cod, "1M", "funcion_lineal_y_afin", "P", "Ecuación de la recta", "OA 5",
                      "Graficar relaciones lineales en dos variables de la forma f(x,y)=ax+by; por ejemplo: un haz de rectas paralelas en el plano cartesiano, líneas de nivel en planos inclinados (techo), propagación de olas en el mar y la formación de algunas capas de rocas.",
                      "Ecuación de la recta en el plano cartesiano.", K.carpeta, subs))



# ====================================================================================== SISTEMAS DE ECUACIONES
def SIST(e1, e2):
    """Sistema en texto simple -> (LaTeX, solución) con solución 'unica' (x,y), 'infinitas' o 'ninguna'."""
    E1, E2 = SY(e1), SY(e2)
    A, bb = sp.linear_eq_to_matrix([E1, E2], [x, y])
    Ab = A.row_join(bb)
    if A.rank() == 2:
        sol = sp.solve([E1, E2], [x, y], dict=True)[0]
        res = ("unica", sol[x], sol[y])
    elif Ab.rank() == 1:
        res = ("infinitas",)
    else:
        res = ("ninguna",)
    return SIS(TX(e1), TX(e2)), res


def sistemas():
    cod = "1M-ALG-SIST"
    subs = ["Sistemas de ecuaciones y su solución", "Clasificación de sistemas", "Sistemas con parámetro", "Método de sustitución",
            "Método de igualación", "Método de reducción", "Resolución de problemas"]
    K = Contenido(cod, "contenido/algebra/1M/sistemas_ecuaciones", "Sistemas de ecuaciones lineales", "Sistemas de ecuaciones (OA 4)",
                  "Solución, clasificación, sustitución, igualación, reducción y problemas", "OA 4")
    S = lambda k: f"{cod}-{k:02d}"  # noqa: E731
    TXT = {"unica": "compatible determinado (una solución)", "infinitas": "compatible indeterminado (infinitas soluciones)", "ninguna": "incompatible (sin solución)"}

    def solu(res):
        if res[0] == "unica":
            L_, R_ = ("\\left(", "\\right)") if sp.Rational(res[1]).q > 1 or sp.Rational(res[2]).q > 1 else ("(", ")")
            return f"$\\ro{{(x,y)={L_}{R(res[1])},{R(res[2])}{R_}}}$"
        return "\\ro{Infinitas soluciones}" if res[0] == "infinitas" else "\\ro{No tiene solución}"

    def dif(res, base="B"):
        if res[0] != "unica":
            return "M"
        return base if sp.Rational(res[1]).q == 1 and sp.Rational(res[2]).q == 1 else "A"

    # 01 verificar
    ver = [("x+y=5", "x-y=1", (3, 2)), ("2x+y=7", "x-y=2", (3, 1)), ("x+2y=8", "3x-y=3", (4, 2)), ("x+y=4", "x-y=0", (3, 1)), ("2x-3y=1", "x+y=3", (1, 2)),
           ("5x+2y=1", "x-y=-4", (-1, 3)), ("x-4y=-9", "2x+y=0", (-1, 2)), ("3x+y=10", "x+2y=5", (2, 4)), ("4x-y=6", "x+y=4", (3, 6)), ("x+y=0", "2x-y=6", (2, -2))]
    l1 = []
    for e1, e2, (px, py) in ver:
        L, res = SIST(e1, e2)
        ok = res[0] == "unica" and (res[1], res[2]) == (px, py)
        v1 = SY(e1).subs({x: px, y: py}) == 0
        v2 = SY(e2).subs({x: px, y: py}) == 0
        assert ok == (v1 and v2)
        l1.append(("B" if ok else "M", f"${L}$, ¿es ${PT(px, py)}$ solución?",
                   "\\ro{Sí}: cumple ambas ecuaciones." if ok else f"\\ro{{No}}: {'cumple la primera pero no la segunda' if v1 else ('cumple la segunda pero no la primera' if v2 else 'no cumple ninguna')}."))
    l1 += [("M", "Escribe un sistema cuya solución sea $(2,-1)$.", "Por ejemplo, $\\ro{\\begin{cases}x+y=1\\\\x-y=3\\end{cases}}$."),
           ("A", "Halla $a$ y $b$ si $(1,2)$ es solución de $\\begin{cases}ax+y=5\\\\x+by=7\\end{cases}$.", "$a+2=5$ y $1+2b=7$: $\\ro{a=3}$, $\\ro{b=3}$.")]
    K.seccion("Sistemas de ecuaciones y su solución", S(1), "practica", "Verifica si el par ordenado es solución del sistema.", l1, hab="Argumentar")

    # 02 clasificación
    cl = [("x+y=5", "x-y=1"), ("2x+3y=12", "x-y=1"), ("x+2y=4", "2x+4y=8"), ("3x-y=7", "6x-2y=14"), ("x-2y=3", "2x+y=5"), ("x+y=2", "x+y=5"),
          ("4x-y=9", "2x+y=5"), ("x-y=0", "x+y=4"), ("x=3", "y=-2"), ("3x+2y=6", "6x+4y=10"), ("2x-y=4", "4x-2y=10"), ("2x+4y=6", "x+2y=3")]
    l2 = []
    for e1, e2 in cl:
        L, res = SIST(e1, e2)
        l2.append(("B" if res[0] == "unica" else "M", f"${L}$", f"\\ro{{{TXT[res[0]]}}}."))
    K.seccion("Clasificación de sistemas", S(2), "practica", "Determina si el sistema tiene solución única, infinitas soluciones o ninguna.", l2, hab="Argumentar")

    # 03 parámetro
    l3 = [("M", "$\\begin{cases}x+ky=4\\\\3x+6y=12\\end{cases}$", "Única si $\\ro{k\\ne2}$; infinitas si $\\ro{k=2}$; nunca incompatible."),
          ("M", "$\\begin{cases}kx+y=2\\\\4x+2y=5\\end{cases}$", "Única si $\\ro{k\\ne2}$; ninguna si $\\ro{k=2}$; nunca infinitas."),
          ("M", "$\\begin{cases}2x+3y=6\\\\4x+ky=12\\end{cases}$", "Única si $\\ro{k\\ne6}$; infinitas si $\\ro{k=6}$; nunca incompatible."),
          ("A", "$\\begin{cases}kx-2y=5\\\\3x-6y=15\\end{cases}$", "Única si $\\ro{k\\ne1}$; infinitas si $\\ro{k=1}$; nunca incompatible."),
          ("A", "$\\begin{cases}2x+ky=3\\\\4x+6y=7\\end{cases}$", "Única si $\\ro{k\\ne3}$; ninguna si $\\ro{k=3}$; nunca infinitas."),
          ("A", "$\\begin{cases}kx+3y=6\\\\2x+y=2\\end{cases}$", "Única si $\\ro{k\\ne6}$; infinitas si $\\ro{k=6}$; nunca incompatible.")]
    for e1, e2, kk in [("x+ky=4", "3x+6y=12", 2), ("kx+y=2", "4x+2y=5", 2), ("2x+3y=6", "4x+ky=12", 6), ("kx-2y=5", "3x-6y=15", 1), ("2x+ky=3", "4x+6y=7", 3), ("kx+3y=6", "2x+y=2", 6)]:
        from alg import k as kS
        E1, E2 = SY(e1).subs(kS, kk), SY(e2).subs(kS, kk)
        A, bb = sp.linear_eq_to_matrix([E1, E2], [x, y])
        assert A.rank() == 1
    K.seccion("Sistemas con parámetro", S(3), "practica", "Determina los valores de $k$ para que el sistema tenga i) una única solución, ii) ninguna solución, iii) infinitas soluciones.", l3, cols=1, cols_sol=1, hab="Argumentar")

    def lista_sis(pares, base="B"):
        out = []
        for e1, e2 in pares:
            L, res = SIST(e1, e2)
            out.append((dif(res, base), f"${L}$", solu(res)))
        return out
    sus = [("x+y=7", "x-y=3"), ("2x+y=10", "x=y-2"), ("x=3y", "x+y=8"), ("x+2y=5", "x=y+1"), ("x=2y+4", "3x-y=11"), ("y=2x-1", "x+y=9"), ("x=y-3", "2x+y=12"),
           ("x=5-y", "x+2y=9"), ("x-y=6", "x=2y+1"), ("y=3x+2", "2x+y=10"), ("y=4x", "3x+y=14"), ("x=2y", "5x-3y=14")]
    K.seccion("Método de sustitución", S(4), "practica", "Resuelve usando el método de sustitución: despeja una variable en una ecuación y reemplázala en la otra.", lista_sis(sus), hab="Resolver problemas")
    ig = [("x-2y=1", "x-y=4"), ("y-3x=-5", "x+y=3"), ("y+x=4", "x-2y=1"), ("y-x=-3", "y-2x=5"), ("-y+x=6", "x-2y=-1"), ("y=5x", "y-2x=9"), ("x-3y=4", "y+x=8"),
          ("2y=x", "y+x=6"), ("x=y-1", "y={x}/{2}+4"), ("2+y=4x", "y=x+5"), ("y=2x+1", "y=-x+7"), ("y=3x-4", "y=x+2"), ("x=4-2y", "x=y+1")]
    K.seccion("Método de igualación", S(5), "practica", "Resuelve usando el método de igualación: despeja la misma variable en ambas ecuaciones e iguala.", lista_sis(ig, "M"), hab="Resolver problemas")
    red = [("3x+2y=12", "2x-3y=-1"), ("5x-y=4", "2x+3y=17"), ("4x+5y=11", "-3x+2y=7"), ("6x-2y=10", "3x+y=5"), ("7x+4y=6", "5x-6y=8"), ("3x+2y=1", "5x-4y=9"),
           ("2x-3y=7", "3x+5y=4"), ("4x+6y=18", "7x-2y=10"), ("5x+3y=2", "-x+4y=10"), ("8x-3y=17", "6x+5y=19"), ("x+y=10", "x-y=2"), ("2x+y=8", "x-y=1"), ("3x-y=5", "x+y=7"), ("2x+5y=-4", "3x-2y=13")]
    K.seccion("Método de reducción", S(6), "practica", "Resuelve usando el método de reducción: amplifica las ecuaciones si es necesario y súmalas para eliminar una incógnita.", lista_sis(red, "M"), hab="Resolver problemas")

    # 07 problemas (planteo y solución calculados)
    def prob(enun, e1, e2, resp, d_="M"):
        L, res = SIST(e1, e2)
        assert res[0] == "unica"
        return (d_, enun, f"${L}$; " + resp.replace("{X}", R(res[1])).replace("{Y}", R(res[2])).replace("{{", "{").replace("}}", "}"))
    l7 = [prob("En una librería, $3$ cuadernos y $4$ lápices cuestan $\\$3{.}600$. En cambio, $2$ cuadernos y $6$ lápices cuestan $\\$3{.}200$. ¿Cuál es el precio de un cuaderno y de un lápiz?",
               "3x+4y=3600", "2x+6y=3200", "cuaderno $\\ro{\\${X}}$, lápiz $\\ro{\\${Y}}$."),
          prob("La suma de dos números es $38$. Si al mayor se le resta el doble del menor, se obtiene $2$. ¿Cuáles son los números?", "x+y=38", "x-2y=2", "$\\ro{{{X}}}$ y $\\ro{{{Y}}}$."),
          prob("Una entrada de pie cuesta $\\$12{.}000$ y una numerada $\\$18{.}000$. Si se vendieron $80$ entradas y se recaudaron $\\$1{.}260{.}000$, ¿cuántas se vendieron de cada tipo?",
               "x+y=80", "12000x+18000y=1260000", "$\\ro{{{X}}}$ de pie y $\\ro{{{Y}}}$ numeradas."),
          prob("Una persona tiene el doble de años que su hijo. Hace $5$ años, la suma de sus edades era $50$. ¿Qué edad tiene cada uno?", "x=2y", "(x-5)+(y-5)=50", "$\\ro{{{X}}}$ y $\\ro{{{Y}}}$ años."),
          prob("Un triángulo isósceles tiene $52$ cm de perímetro. El lado desigual mide $8$ cm menos que uno de los lados iguales. ¿Cuánto mide cada lado?", "2x+y=52", "y=x-8", "iguales $\\ro{{{X}}}$ cm, desigual $\\ro{{{Y}}}$ cm."),
          prob("Dos personas tienen en total $\\$240{.}000$. Una tiene $\\$30{.}000$ más que el doble de la otra. ¿Cuánto tiene cada una?", "x+y=240000", "x=2y+30000", "$\\ro{\\${X}}$ y $\\ro{\\${Y}}$."),
          prob("En un taller hay $20$ vehículos entre bicicletas y triciclos, con $48$ ruedas en total. ¿Cuántos hay de cada uno?", "x+y=20", "2x+3y=48", "$\\ro{{{X}}}$ bicicletas y $\\ro{{{Y}}}$ triciclos."),
          prob("$5$ manzanas y $3$ peras cuestan $\\$2{.}700$; $3$ manzanas y $4$ peras cuestan $\\$2{.}500$. ¿Cuál es el precio de cada fruta?", "5x+3y=2700", "3x+4y=2500", "manzana $\\ro{\\${X}}$, pera $\\ro{\\${Y}}$."),
          prob("Un rectángulo tiene $54$ cm de perímetro y su base mide el triple de su altura. ¿Cuáles son sus dimensiones?", "2x+2y=54", "x=3y", "base $\\ro{{{X}}}$ cm, altura $\\ro{{{Y}}}$ cm.", "A"),
          prob("En una cafetería, $2$ cafés y $3$ pasteles cuestan $\\$6{.}600$, y $3$ cafés y $2$ pasteles cuestan $\\$6{.}900$. ¿Cuánto cuesta cada uno?", "2x+3y=6600", "3x+2y=6900", "café $\\ro{\\${X}}$, pastel $\\ro{\\${Y}}$."),
          prob("En un corral hay gallinas y conejos: $35$ cabezas y $94$ patas. ¿Cuántos animales hay de cada tipo?", "x+y=35", "2x+4y=94", "$\\ro{{{X}}}$ gallinas y $\\ro{{{Y}}}$ conejos."),
          prob("Un número de dos cifras suma $9$ entre sus cifras. Si se invierten, el número disminuye en $27$. ¿Cuál es el número? ($x$: decenas, $y$: unidades)", "x+y=9", "10y+x=10x+y-27", "el número es $\\ro{{{X}{Y}}}$.", "A")]
    l7.insert(5, ("M", "Un bus y un automóvil salen al mismo tiempo desde ciudades separadas por $660$ km y viajan uno hacia el otro. El bus va a $60$ km/h y se encuentran después de $5$ horas. ¿Cuál es la velocidad del automóvil?",
                  "$5\\cdot60+5v=660$: $\\ro{72}$ km/h."))
    K.seccion("Resolución de problemas", S(7), "problema_rutinario", "Plantea un sistema de dos ecuaciones con dos incógnitas, resuélvelo con el método que prefieras y responde.", l7, cols=1, cols_sol=1, hab="Modelar")
    err = [("M", "Al resolver $\\begin{cases}x+y=5\\\\x-y=1\\end{cases}$ por reducción, Javiera restó y obtuvo $0=4$, concluyendo que no tiene solución.", "Al restar queda $2y=4$, no $0=4$: \\ro{la solución es $(3,2)$}."),
           ("M", "Benjamín dijo que $\\begin{cases}x+2y=4\\\\2x+4y=8\\end{cases}$ no tiene solución porque las rectas son paralelas.", "Las ecuaciones son proporcionales ($c$ también): \\ro{son la misma recta, infinitas soluciones}."),
           ("A", "Al sustituir $x=y+1$ en $x+2y=5$, Antonia escribió $y+1+2y=5\\Rightarrow3y=6$.", "$3y=4$: $\\ro{y=\\dfrac{4}{3}}$ y $x=\\dfrac{7}{3}$."),
           ("A", "Matías amplificó $2x+3y=5$ por $5$ y escribió $10x+15y=5$.", "Debe amplificar ambos lados: $\\ro{10x+15y=25}$.")]
    K.seccion("Detecta y corrige el error", S(7), "detecta_el_error", "Encuentra el error y corrígelo.", err, cols=1, cols_sol=1, hab="Argumentar")

    # teoría
    K.bloque(S(1), "Sistemas de ecuaciones y su solución", "Un \\textbf{sistema de ecuaciones lineales} es un conjunto de dos o más ecuaciones que comparten las mismas incógnitas. Resolverlo es encontrar los valores que satisfacen simultáneamente todas las ecuaciones. La \\textbf{solución} de un sistema $2\\times2$ es un par ordenado $(x,y)$ que cumple ambas ecuaciones.",
             "\\begin{cases}a_1x+b_1y=c_1\\\\a_2x+b_2y=c_2\\end{cases}", [("$\\begin{cases}x+y=5\\\\x-y=1\\end{cases}$, ¿es $(3,2)$ solución?", "$3+2=5$ y $3-2=1$: \\ro{sí}.")], n_ej=6, cols=1)
    K.bloque(S(2), "Clasificación de sistemas", "Cada ecuación representa una recta. El sistema es \\textbf{compatible determinado} si las rectas se cortan en un punto (una solución); \\textbf{compatible indeterminado} si son la misma recta (infinitas soluciones), e \\textbf{incompatible} si son paralelas (sin solución). Se reconoce comparando las razones entre los coeficientes.",
             "\\dfrac{a_1}{a_2}\\ne\\dfrac{b_1}{b_2}\\ \\text{(única)};\\quad \\dfrac{a_1}{a_2}=\\dfrac{b_1}{b_2}=\\dfrac{c_1}{c_2}\\ \\text{(infinitas)};\\quad \\dfrac{a_1}{a_2}=\\dfrac{b_1}{b_2}\\ne\\dfrac{c_1}{c_2}\\ \\text{(ninguna)}",
             [("$\\begin{cases}2x+y=5\\\\x-y=1\\end{cases}$", "$\\dfrac{2}{1}\\ne\\dfrac{1}{-1}$: \\ro{compatible determinado}."),
              ("$\\begin{cases}2x+4y=6\\\\x+2y=3\\end{cases}$", "$\\dfrac{2}{1}=\\dfrac{4}{2}=\\dfrac{6}{3}$: \\ro{compatible indeterminado}."),
              ("$\\begin{cases}2x-y=4\\\\4x-2y=10\\end{cases}$", "$\\dfrac{2}{4}=\\dfrac{-1}{-2}\\ne\\dfrac{4}{10}$: \\ro{incompatible}.")], n_ej=8, cols=1)
    K.bloque(S(3), "Sistemas con parámetro", "Si un coeficiente depende de un parámetro $k$, se usan las razones entre coeficientes para decidir qué valores de $k$ dan una, ninguna o infinitas soluciones: primero se iguala $\\dfrac{a_1}{a_2}=\\dfrac{b_1}{b_2}$ y luego se compara con $\\dfrac{c_1}{c_2}$.",
             "", [("$\\begin{cases}x+ky=4\\\\3x+6y=12\\end{cases}$", "$\\dfrac{1}{3}=\\dfrac{k}{6}\\Rightarrow k=2$, y $\\dfrac{4}{12}=\\dfrac{1}{3}$: infinitas si $\\ro{k=2}$, única si $\\ro{k\\ne2}$.")], n_ej=4, cols=1)
    K.bloque(S(4), "Método de sustitución", "Se despeja una incógnita en una de las ecuaciones y se reemplaza en la otra, obteniendo una ecuación con una sola incógnita.",
             "", [("$\\begin{cases}x+y=5\\\\x-y=1\\end{cases}$", "$x=y+1$; $(y+1)+y=5\\Rightarrow y=2$; $x=3$: $\\ro{(3,2)}$.")], n_ej=8)
    K.bloque(S(5), "Método de igualación", "Se despeja la misma incógnita en ambas ecuaciones y se igualan las expresiones obtenidas.",
             "", [("$\\begin{cases}x-2y=1\\\\x-y=4\\end{cases}$", "$x=2y+1$ y $x=y+4$; $2y+1=y+4\\Rightarrow y=3$; $x=7$: $\\ro{(7,3)}$.")], n_ej=8)
    K.bloque(S(6), "Método de reducción", "Se amplifican las ecuaciones para que una incógnita tenga coeficientes opuestos (usando el m.c.m.) y luego se suman para eliminarla.",
             "", [("$\\begin{cases}2x+3y=5\\\\3x-5y=-21\\end{cases}$", "Por $5$ y por $3$: $10x+15y=25$ y $9x-15y=-63$. Sumando, $19x=-38\\Rightarrow x=-2$; $y=3$: $\\ro{(-2,3)}$.")], n_ej=8)
    K.bloque(S(7), "Resolución de problemas", "Para resolver un problema con un sistema: 1) define las incógnitas; 2) plantea dos ecuaciones con la información; 3) resuelve con un método adecuado; 4) responde e interpreta en el contexto.",
             "", problemas=("En una cafetería, $2$ cafés y $3$ pasteles cuestan $\\$6{.}600$, y $3$ cafés y $2$ pasteles cuestan $\\$6{.}900$. ¿Cuánto cuesta cada uno?",
                            ["Sea $x$ el precio de un café e $y$ el de un pastel.", "$\\begin{cases}2x+3y=6600\\\\3x+2y=6900\\end{cases}$",
                             "Por $3$ y por $2$: $6x+9y=19800$ y $6x+4y=13800$; restando, $5y=6000\\Rightarrow y=1200$; luego $x=1500$.",
                             "El café cuesta $\\$1{.}500$ y el pastel $\\$1{.}200$."]), n_ej=4)

    # ítems
    def sm_sis(sub, d_, e1, e2, extra=(), h="Resolver problemas"):
        L, res = SIST(e1, e2)
        X, Y = res[1], res[2]
        ok = f"$({R(X)},{R(Y)})$"
        E1, E2 = SY(e1), SY(e2)
        y1 = sp.solve(E1.subs(x, X + 1), y)
        cands = [(f"$({R(Y)},{R(X)})$", "intercambia $x$ e $y$"), (f"$({R(-X)},{R(Y)})$", "error de signo en $x$"), (f"$({R(X)},{R(-Y)})$", "error de signo en $y$")]
        if y1:
            cands.append((f"$({R(X + 1)},{R(y1[0])})$", "cumple solo la primera ecuación"))
        cands += [(f"$({R(X + 1)},{R(Y - 1)})$", "error de cálculo"), (f"$({R(X - 1)},{R(Y + 2)})$", "error de cálculo")]
        K.sm(sub, d_, f"La solución de ${L}$ es:", ok, distintos(ok, list(extra) + cands), hab=h)
    K.sm(S(1), "B", "¿Cuál par es solución de $\\begin{cases}x+y=5\\\\x-y=1\\end{cases}$?", "$(3,2)$", [("$(2,3)$", "intercambia"), ("$(4,1)$", "cumple solo la primera"), ("$(1,0)$", "cumple solo la segunda")], hab="Argumentar")
    K.sm(S(1), "M", "¿Cuál par es solución de $\\begin{cases}2x-y=4\\\\x+y=5\\end{cases}$?", "$(3,2)$", [("$(2,0)$", "cumple solo la primera"), ("$(1,4)$", "cumple solo la segunda"), ("$(2,3)$", "intercambia")], hab="Argumentar")
    K.sm(S(1), "A", "Si $(1,2)$ es solución de $\\begin{cases}ax+y=5\\\\x+by=7\\end{cases}$, entonces $a+b$ es:", "$6$", [("$5$", "error en $b$"), ("$7$", "error en $a$"), ("$12$", "suma los términos libres")], hab="Resolver problemas")
    K.sm(S(2), "B", "El sistema $\\begin{cases}x+y=2\\\\x+y=5\\end{cases}$:", "no tiene solución", [("tiene una solución", "no compara"), ("tiene infinitas soluciones", "confunde paralelas con coincidentes"), ("tiene dos soluciones", "un sistema lineal no tiene exactamente dos")], hab="Argumentar")
    K.sm(S(2), "M", "El sistema $\\begin{cases}3x-y=7\\\\6x-2y=14\\end{cases}$:", "tiene infinitas soluciones", [("no tiene solución", "no compara $c_1/c_2$"), ("tiene una solución", "no compara las razones"), ("tiene la solución $(0,0)$", "no verifica")], hab="Argumentar")
    K.sm(S(2), "M", "Gráficamente, un sistema incompatible corresponde a dos rectas:", "paralelas", [("coincidentes", "infinitas soluciones"), ("que se cortan en un punto", "solución única"), ("perpendiculares", "se cortan en un punto")], hab="Representar")
    K.sm(S(2), "A", "El sistema $\\begin{cases}3x+2y=6\\\\6x+4y=10\\end{cases}$ es:", "incompatible", [("compatible determinado", "no compara las razones"), ("compatible indeterminado", "no compara $c_1/c_2$"), ("compatible con solución $(2,0)$", "verifica solo la primera")], hab="Argumentar")
    K.sm(S(3), "M", "¿Para qué valor de $k$ el sistema $\\begin{cases}x+ky=4\\\\3x+6y=12\\end{cases}$ tiene infinitas soluciones?", "$k=2$", [("$k=6$", "usa $b_2$"), ("$k=18$", "multiplica"), ("$k=\\dfrac{1}{2}$", "invierte")], hab="Resolver problemas")
    K.sm(S(3), "A", "¿Para qué valor de $k$ el sistema $\\begin{cases}kx+y=2\\\\4x+2y=5\\end{cases}$ no tiene solución?", "$k=2$", [("$k=4$", "usa $a_2$"), ("$k=8$", "multiplica"), ("ningún valor", "no compara las razones")], hab="Resolver problemas")
    K.sm(S(3), "A", "El sistema $\\begin{cases}2x+3y=6\\\\4x+ky=12\\end{cases}$ tiene solución única si:", "$k\\ne6$", [("$k=6$", "confunde con infinitas"), ("$k\\ne3$", "no amplifica"), ("$k\\ne12$", "usa $c_2$")], hab="Resolver problemas")
    for e1, e2, d_ in [("x+y=7", "x-y=3", "B"), ("x=y-2", "x+y=10", "B"), ("x=3y", "x+y=8", "M"), ("y=2x-1", "x+y=8", "M"), ("x=2y+4", "3x-y=17", "M")]:
        sm_sis(S(4), d_, e1, e2)
    for e1, e2, d_ in [("x-2y=1", "x-y=4", "B"), ("y-3x=-5", "x+y=3", "M"), ("y=5x", "y-2x=9", "M"), ("2y=x", "y+x=6", "M"), ("x=y-1", "y={x}/{2}+4", "A")]:
        sm_sis(S(5), d_, e1, e2)
    for e1, e2, d_ in [("3x+2y=12", "2x-3y=-5", "M"), ("5x-y=4", "2x+3y=22", "M"), ("2x+3y=5", "3x-5y=-21", "M"), ("8x-3y=7", "6x+5y=27", "A"), ("4x+6y=18", "7x-2y=19", "A")]:
        sm_sis(S(6), d_, e1, e2)
    K.sm(S(6), "M", "Para eliminar $y$ en $\\begin{cases}2x+3y=5\\\\3x-5y=-21\\end{cases}$ conviene amplificar:", "la primera por $5$ y la segunda por $3$", [("la primera por $3$ y la segunda por $2$", "elimina $x$, no $y$"), ("ambas por $15$", "no elimina"), ("la primera por $3$ y la segunda por $5$", "intercambia")], hab="Argumentar")
    K.sm(S(7), "M", "En un taller hay $20$ vehículos entre bicicletas y triciclos, con $48$ ruedas. ¿Cuántos triciclos hay?", "$8$", [("$12$", "responde las bicicletas"), ("$16$", "divide $48:3$"), ("$4$", "error al restar")], hab="Modelar")
    K.sm(S(7), "M", "La suma de dos números es $38$ y su diferencia es $12$. El mayor es:", "$25$", [("$13$", "responde el menor"), ("$26$", "suma $38-12$"), ("$19$", "divide $38:2$")], hab="Modelar")
    K.sm(S(7), "A", "$2$ cafés y $3$ pasteles cuestan $\\$6{.}600$; $3$ cafés y $2$ pasteles, $\\$6{.}900$. Un café cuesta:", "$\\$1{.}500$", [("$\\$1{.}200$", "responde el pastel"), ("$\\$2{.}700$", "suma ambos precios"), ("$\\$1{.}350$", "promedia")], hab="Modelar")
    K.sm(S(7), "A", "¿Qué sistema modela «Una persona tiene el doble de años que su hijo y hace $5$ años sumaban $50$»?",
         "$\\begin{cases}x=2y\\\\x+y-10=50\\end{cases}$", [("$\\begin{cases}y=2x\\\\x+y-10=50\\end{cases}$", "invierte el doble"), ("$\\begin{cases}x=2y\\\\x+y-5=50\\end{cases}$", "resta $5$ una sola vez"), ("$\\begin{cases}x=2y\\\\x+y=50\\end{cases}$", "olvida «hace 5 años»")], hab="Modelar")
    vf = [(S(1), "B", "$(3,2)$ es solución de $\\begin{cases}x+y=5\\\\x-y=1\\end{cases}$.", True, "Cumple ambas."), (S(1), "M", "$(4,1)$ es solución de $\\begin{cases}x+y=5\\\\x-y=1\\end{cases}$.", False, "No cumple la segunda."),
          (S(2), "B", "Si dos rectas son paralelas distintas, el sistema no tiene solución.", True, "No se cortan."), (S(2), "M", "El sistema $\\begin{cases}x+2y=4\\\\2x+4y=8\\end{cases}$ tiene infinitas soluciones.", True, "Son la misma recta."),
          (S(2), "M", "Un sistema lineal $2\\times2$ puede tener exactamente dos soluciones.", False, "Tiene una, ninguna o infinitas."),
          (S(2), "A", "Si $\\dfrac{a_1}{a_2}\\ne\\dfrac{b_1}{b_2}$, el sistema tiene solución única.", True, "Las rectas se cortan."),
          (S(3), "A", "El sistema $\\begin{cases}kx+y=2\\\\4x+2y=5\\end{cases}$ tiene infinitas soluciones para $k=2$.", False, "Para $k=2$ es incompatible."),
          (S(4), "B", "En el método de sustitución se despeja una incógnita y se reemplaza en la otra ecuación.", True, "Definición del método."),
          (S(4), "M", "La solución de $\\begin{cases}x=3y\\\\x+y=8\\end{cases}$ es $(6,2)$.", True, "$4y=8$."),
          (S(5), "M", "En el método de igualación se despeja la misma incógnita en ambas ecuaciones.", True, "Luego se igualan."),
          (S(5), "M", "La solución de $\\begin{cases}y=5x\\\\y-2x=9\\end{cases}$ es $(3,15)$.", True, "$3x=9$."),
          (S(6), "M", "Para eliminar una incógnita por reducción, sus coeficientes deben ser opuestos.", True, "Así se anulan al sumar."),
          (S(6), "A", "La solución de $\\begin{cases}3x+2y=12\\\\2x-3y=-5\\end{cases}$ es $(3,2)$.", False, "Es $(2,3)$."),
          (S(7), "M", "Con $35$ cabezas y $94$ patas entre gallinas y conejos, hay $12$ conejos.", True, "$2y=24$."),
          (S(7), "M", "Si la base de un rectángulo es el triple de su altura y su perímetro es $56$ cm, la altura mide $7$ cm.", True, "$8h=56$."),
          (S(7), "A", "En un problema, siempre basta con encontrar $x$ para responder.", False, "Hay que interpretar ambas incógnitas en el contexto.")]
    for sub, d_, e, v, j in vf:
        K.vf(sub, d_, e, v, j)
    K.tp(S(2), "M", "Relaciona cada sistema con su clasificación.", [("$\\begin{cases}x+y=2\\\\x+y=5\\end{cases}$", "incompatible"), ("$\\begin{cases}x+y=2\\\\2x+2y=4\\end{cases}$", "compatible indeterminado"), ("$\\begin{cases}x+y=2\\\\x-y=0\\end{cases}$", "compatible determinado")], ["sin incógnitas"])
    K.tp(S(4), "M", "Relaciona cada método con su primer paso.", [("Sustitución", "despejar una incógnita y reemplazarla en la otra ecuación"), ("Igualación", "despejar la misma incógnita en ambas ecuaciones"), ("Reducción", "amplificar para obtener coeficientes opuestos"), ("Gráfico", "trazar ambas rectas")], ["sumar los términos libres"])
    K.tp(S(4), "B", "Relaciona cada sistema con su solución.", [("$\\begin{cases}x+y=7\\\\x-y=3\\end{cases}$", "$(5,2)$"), ("$\\begin{cases}x+y=8\\\\x=3y\\end{cases}$", "$(6,2)$"), ("$\\begin{cases}x+y=4\\\\x-y=0\\end{cases}$", "$(2,2)$"), ("$\\begin{cases}y=5x\\\\y-2x=9\\end{cases}$", "$(3,15)$")], ["$(2,5)$"])
    K.tp(S(2), "M", "Relaciona cada posición de las rectas con el número de soluciones.", [("se cortan en un punto", "una solución"), ("son paralelas distintas", "ninguna solución"), ("son coincidentes", "infinitas soluciones")], ["dos soluciones"])

    ficha = {"numero": 2, "titulo": "Sistemas de ecuaciones lineales",
             "oa": {"numero": "4", "texto": "Resolver sistemas de ecuaciones lineales ($2\\times2$) relacionados con problemas de la vida diaria y de otras asignaturas, mediante representaciones gráficas y simbólicas, de manera manual y/o con software educativo."},
             "objetivo": "Resolver e interpretar sistemas de ecuaciones lineales con dos incógnitas, justificando el procedimiento y evaluando la coherencia de las soluciones.",
             "indicadores": ["Verifican si un par ordenado es solución de un sistema.", "Clasifican sistemas según su número de soluciones y lo interpretan gráficamente.",
                             "Determinan valores de un parámetro según el tipo de solución.", "Resuelven sistemas por sustitución, igualación y reducción.",
                             "Plantean y resuelven problemas con sistemas de ecuaciones."],
             "definicion": "Un \\textbf{sistema de ecuaciones lineales} es un conjunto de ecuaciones que comparten las mismas incógnitas.",
             "ejemplo": "$\\begin{cases}x+y=5\\\\x-y=1\\end{cases}$ tiene solución $(3,2)$.", "figuras": []}
    K.escribir(ficha)
    registrar(entrada(cod, "1M", "ecuaciones_e_inecuaciones_lineales", "C", "Sistemas de ecuaciones lineales", "OA 4",
                      "Resolver sistemas de ecuaciones lineales (2x2) relacionados con problemas de la vida diaria y de otras asignaturas, mediante representaciones gráficas y simbólicas, de manera manual y/o con software educativo.",
                      "Sistemas de ecuaciones lineales 2x2.", K.carpeta, subs))


if __name__ == "__main__":
    productos()
    factorizacion()
    recta()
    sistemas()
