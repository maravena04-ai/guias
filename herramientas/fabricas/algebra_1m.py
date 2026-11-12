"""Álgebra 1.º medio · Productos notables y Factorización (OA 3), Ecuación de la recta (OA 5) y Sistemas de ecuaciones (OA 4).

Fuente: fichas del docente (Liceo Bicentenario de Temuco). Catálogo = subtemas de la ficha.
Los desarrollos y factorizaciones se calculan con sympy. Uso:  python3 herramientas/fabricas/algebra_1m.py"""
import os
import random
import sys
from math import comb

import sympy as sp

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from alg import Contenido, P, R, FR, registrar, entrada, distintos, TX, SY, a, b, c, m, p, q, x, y, z  # noqa: E402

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


if __name__ == "__main__":
    productos()
