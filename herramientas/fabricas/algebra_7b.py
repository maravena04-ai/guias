"""Álgebra 7.º básico · Expresiones algebraicas (OA 6 y 7) y Razones y proporciones (OA 8).

Fuente: fichas del docente "Ficha de trabajo N.º 1 - Álgebra" y "Razones y proporciones" (Liceo Bicentenario de
Temuco). Catálogo = subtemas de la ficha. Los resultados se calculan con sympy / Fraction.
Uso (desde la raíz):  python3 herramientas/fabricas/algebra_7b.py"""
import os
import random
import sys
from fractions import Fraction as Q

import sympy as sp

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from alg import Contenido, P, R, registrar, entrada, distintos, a, b, c, m, p, q, x, y, z, nn  # noqa: E402
from mp import num  # noqa: E402

rng = random.Random(7)


# ====================================================================================== EXPRESIONES ALGEBRAICAS
def expresiones():
    cod = "7B-ALG-EXPR"
    subs = ["Término algebraico", "Lenguaje algebraico", "Clasificación y grado de expresiones",
            "Valorización de expresiones", "Términos semejantes y reducción", "Reducción con paréntesis",
            "Resolución de problemas"]
    K = Contenido(cod, "contenido/algebra/7B/expresiones", "Expresiones algebraicas", "Expresiones algebraicas (OA 6 y 7)",
                  "Término algebraico, lenguaje algebraico, clasificación, valorización y reducción de términos semejantes", "OA 6 y OA 7")
    S = lambda k: f"{cod}-{k:02d}"  # noqa: E731

    # 1. Término algebraico ------------------------------------------------------
    terms = [("B", 5 * x**2), ("B", -3 * a * b), ("B", 7 * m**3), ("B", -x * y**2), ("B", 4 * p**2 * q),
             ("B", -9 * z), ("B", a**4), ("B", 2 * x**3 * y), ("B", -6 * m * nn), ("B", 12 * c**2),
             ("M", sp.Rational(2, 3) * x**2 * y**3), ("M", -sp.Rational(5, 4) * a**3 * b * c), ("M", sp.Rational(1, 2) * m**4 * nn**2),
             ("M", -sp.Rational(7, 3) * p * q**5), ("M", 15 * a**2 * b**5 * c**6), ("M", -sp.Rational(3, 8) * x * y * z),
             ("M", -a**3 * b**2 * c), ("M", sp.Rational(9, 10) * z**10),
             ("A", -sp.Rational(11, 6) * x**4 * y**3 * z**2), ("A", sp.Rational(4, 7) * a**5 * b**4 * c**3), ("A", -m**6 * nn**5 * p)]

    def partes(e):
        co = sp.Poly(e, *sorted(e.free_symbols, key=str)).coeffs()[0]
        lit = sp.simplify(e / co)
        return R(co), P(lit), sp.Poly(e, *sorted(e.free_symbols, key=str)).total_degree()
    lista = []
    for d, e in terms:
        co, lit, g = partes(e)
        lista.append((d, f"${P(e)}$", f"Coeficiente $\\ro{{{co}}}$, parte literal $\\ro{{{lit}}}$, grado $\\ro{{{g}}}$."))
    K.seccion("Coeficiente, parte literal y grado", S(1), "representacion",
              "Indica el coeficiente numérico, la parte literal y el grado de cada término algebraico.", lista, hab="Representar")

    # 2. Lenguaje algebraico -----------------------------------------------------
    trad = [("B", "El doble de un número.", "2x"), ("B", "Un número aumentado en $7$.", "x+7"),
            ("B", "El triple de un número disminuido en $4$.", "3x-4"), ("B", "La mitad de un número.", "\\dfrac{x}{2}"),
            ("B", "El cuadrado de un número.", "x^2"), ("B", "El sucesor de un número.", "x+1"),
            ("B", "El antecesor de un número.", "x-1"), ("B", "La suma de dos números.", "x+y"),
            ("M", "El doble de un número disminuido en el triple de otro.", "2x-3y"),
            ("M", "La quinta parte de un número, aumentada en $2$.", "\\dfrac{x}{5}+2"),
            ("M", "El doble de la diferencia de dos números.", "2(x-y)"),
            ("M", "La tercera parte de la suma de dos números.", "\\dfrac{x+y}{3}"),
            ("M", "La suma entre el antecesor y el sucesor de un número.", "(x-1)+(x+1)"),
            ("M", "La semisuma de dos números.", "\\dfrac{x+y}{2}"),
            ("M", "El cuadrado de la suma de dos números.", "(x+y)^2"),
            ("A", "La suma de tres números pares consecutivos.", "2n+(2n+2)+(2n+4)"),
            ("A", "La suma de tres números impares consecutivos.", "(2n+1)+(2n+3)+(2n+5)"),
            ("A", "La suma de los cuadrados de dos números, disminuida en su producto.", "x^2+y^2-xy")]
    K.seccion("Del lenguaje común al algebraico", S(2), "representacion",
              "Escribe cada enunciado en lenguaje algebraico. Usa $x$ e $y$ para los números (y $n$ para un número natural).",
              [(d, e, f"$\\ro{{{s_}}}$") for d, e, s_ in trad], hab="Representar")
    inv = [("B", "x+3", "Un número aumentado en $3$."), ("B", "y-4", "Un número disminuido en $4$."),
           ("B", "5x", "El quíntuple de un número."), ("B", "\\dfrac{a}{3}", "La tercera parte de un número."),
           ("M", "2x-y", "El doble de un número disminuido en otro número."),
           ("M", "a^2+b^2", "La suma de los cuadrados de dos números."),
           ("M", "(a+b)^2", "El cuadrado de la suma de dos números."),
           ("M", "2(a+b)", "El doble de la suma de dos números."),
           ("A", "3x^2-2y^2", "El triple del cuadrado de un número, disminuido en el doble del cuadrado de otro."),
           ("A", "\\dfrac{a-b}{2}", "La semidiferencia de dos números.")]
    K.seccion("Del lenguaje algebraico al común", S(2), "representacion",
              "Escribe cada expresión algebraica en lenguaje común.",
              [(d, f"${e}$", "Por ejemplo: " + s_) for d, e, s_ in inv], hab="Representar")

    # 3. Clasificación y grado ---------------------------------------------------
    exprs = [("B", a**4 + 2 * x), ("B", 3 * x**4 * y**3), ("B", x + y**2 - z**5), ("B", a + b + c + d_ if (d_ := sp.Symbol("d")) else 0),
             ("B", 13 * a**8), ("B", a**2 + 4), ("B", -2 * m**2 * nn**3), ("B", 5 * x - 1),
             ("M", 3 * a**2 - 2 * b**3 + c**4 - sp.Symbol("d")**7), ("M", x**3 + x**2 + x + 1), ("M", 2 * x**2 * y - 5 * x * y**3 + 7),
             ("M", sp.Rational(1, 2) * a**3 * b**4 - sp.Rational(2, 3) * a**5), ("M", m**2 * nn - m * nn**2),
             ("A", x**5 + x**4 + x**3 + x**2 + x + 1), ("A", sp.Rational(3, 4) * a**2 * b**3 * c - a**6 + 2 * b**5 * c)]

    def clase(e):
        k_ = len(sp.Add.make_args(sp.expand(e)))
        return {1: "monomio", 2: "binomio", 3: "trinomio"}.get(k_, f"polinomio de {k_} términos")
    K.seccion("Clasificación y grado", S(3), "representacion",
              "Clasifica cada expresión (monomio, binomio, trinomio o polinomio) e indica su grado.",
              [(d, f"${P(e)}$", f"\\ro{{{clase(e).capitalize()}}} de grado $\\ro{{{sp.Poly(e, *sorted(e.free_symbols, key=str)).total_degree()}}}$.") for d, e in exprs],
              hab="Representar")

    # 4. Valorización ------------------------------------------------------------
    vals = [("B", 2 * x + 5, {x: 3}), ("B", 4 * a - 7, {a: 2}), ("B", 3 * x - 2 * y, {x: 4, y: 1}), ("B", x**2 + 1, {x: 3}),
            ("B", 5 * m + 2 * nn, {m: 1, nn: 6}), ("B", a * b + 3, {a: 2, b: 5}), ("B", 7 * m**2 - 7 * m + 7, {m: 7}),
            ("B", 10 - 3 * p, {p: 2}), ("B", 2 * x + 3 * y - z, {x: 1, y: 2, z: 3}),
            ("M", 2 * x**2 + 3 * x - 5, {x: -2}), ("M", -x**3 - 2 * x**2 + 5 * x - 1, {x: 3}),
            ("M", 2 * a**2 - 3 * a * b + 5 * b**2, {a: -1, b: -5}), ("M", -2 * x - 5 * y + 4 * z, {x: 5, y: 7, z: 9}),
            ("M", m**2 - 2 * nn**3 + 3 * p**2, {m: -1, nn: -3, p: 5}), ("M", 3 * x - 2 * y**2 + 4 * z, {x: 1, y: -2, z: -3}),
            ("M", a**2 - b**2, {a: -4, b: 3}), ("M", x**2 * y - x * y**2, {x: -2, y: 3}), ("M", (a + b)**2, {a: -3, b: 7}),
            ("M", 4 * p * q - p**2, {p: -2, q: -1}),
            ("A", 2 * a, {a: sp.Rational(1, 3)}), ("A", 3 * a - 2 * b, {a: sp.Rational(1, 2), b: sp.Rational(3, 4)}),
            ("A", p**2 - q**2, {p: sp.Rational(1, 2), q: -sp.Rational(1, 3)}), ("A", 3 * x - y, {x: sp.Rational(2, 5), y: sp.Rational(5, 3)}),
            ("A", x**2 - 2 * x * y + y**2, {x: sp.Rational(3, 2), y: -sp.Rational(1, 2)}), ("A", -a**3 + a * b**2, {a: -2, b: sp.Rational(1, 2)})]

    def val_txt(e, v):
        cond = ", ".join(f"${k_}={R(v_)}$" for k_, v_ in v.items())
        return f"${P(e) if not isinstance(e, sp.Pow) else '(a+b)^2'}$, si {cond}"
    K.seccion("Valorizar expresiones", S(4), "practica", "Valoriza cada expresión reemplazando el valor de cada variable.",
              [(d, val_txt(e, v), f"$\\ro{{{R(e.subs(v))}}}$") for d, e, v in vals], hab="Resolver problemas")

    # 5. Reducción de términos semejantes -----------------------------------------
    red = []
    rr = random.Random(5)
    for i in range(12):  # B: una variable, coeficientes enteros
        v = [x, a, b, y, m, k_ := sp.Symbol("k"), p, q, r_ := sp.Symbol("r"), sp.Symbol("s"), z, nn][i]
        cs = [rr.choice([2, 3, 4, 5, 6, 7, 8, 9, 10]) * rr.choice([1, 1, -1]) for _ in range(rr.choice([2, 3, 3, 4]))]
        cs[0] = abs(cs[0])
        txt = "".join((("+" if co > 0 and j else "") + (("-" if co < 0 else "") + (str(abs(co)) if abs(co) != 1 else "")) + str(v)) for j, co in enumerate(cs))
        red.append(("B", f"${txt}$", f"$\\ro{{{P(sum(cs) * v)}}}$"))
    fr_ = [(Q(2), Q(-1, 2), Q(3, 2), a), (Q(-3, 4), Q(1), Q(-1, 4), b), (Q(5, 3), Q(2, 3), Q(-1), y), (Q(1), Q(-3, 5), Q(2, 5), m),
           (Q(2), Q(1, 3), Q(-4, 3), sp.Symbol("k")), (Q(-2, 7), Q(1), Q(3, 7), p), (Q(1, 2), Q(3, 5), None, x), (Q(4, 5), Q(-1, 5), Q(1), sp.Symbol("s")),
           (Q(3, 4), Q(-5, 6), Q(1, 3), x), (Q(5, 2), Q(-2, 3), Q(1, 6), q)]
    for cs_ in fr_:
        cs = [co for co in cs_[:3] if co is not None]
        v = cs_[3]
        txt = ""
        for j, co in enumerate(cs):
            sg = "-" if co < 0 else ("+" if j else "")
            ab = abs(co)
            txt += sg + ("" if ab == 1 else (str(ab.numerator) if ab.denominator == 1 else f"\\dfrac{{{ab.numerator}}}{{{ab.denominator}}}")) + str(v)
        red.append(("M", f"${txt}$", f"$\\ro{{{P(sp.Rational(sum(cs)) * v)}}}$"))
    multi = [(9 * x + 6 * y - 4 * x + 3 * y, "9x+6y-4x+3y"), (2 * x**2 + 6 * y - 5 * x**2 - 9 * y + z, "2x^2+6y-5x^2-9y+z"),
             (10 * m * nn - 5 * nn * m + 8 * m * nn - 12 * m * nn, "10mn-5nm+8mn-12mn"), (3 * a - 2 * b + 5 * a + 7 * b - a, "3a-2b+5a+7b-a"),
             (4 * x * y - 3 * x + 2 * y * x + 5 * x - y, "4xy-3x+2yx+5x-y"), (7 * a**2 * b - 2 * a * b**2 - 3 * a**2 * b + 5 * a * b**2, "7a^2b-2ab^2-3a^2b+5ab^2")]
    for e, txt in multi:
        red.append(("M", f"${txt}$", f"$\\ro{{{P(e)}}}$"))
    multiA = [(sp.Rational(2, 3) * p**2 - sp.Rational(5, 4) * p**2 + sp.Rational(4, 6) * p**2, "\\dfrac{2}{3}p^2-\\dfrac{5}{4}p^2+\\dfrac{4}{6}p^2"),
              (sp.Rational(1, 2) * x * y - sp.Rational(1, 3) * x + sp.Rational(3, 4) * x * y + 2 * x, "\\dfrac{1}{2}xy-\\dfrac{1}{3}x+\\dfrac{3}{4}xy+2x"),
              (sp.Rational(5, 3) * m * nn**2 - m * nn + sp.Rational(1, 3) * m * nn**2 + sp.Rational(1, 2) * m * nn, "\\dfrac{5}{3}mn^2-mn+\\dfrac{1}{3}mn^2+\\dfrac{1}{2}mn"),
              (sp.Rational(3, 4) * a**2 * b - sp.Rational(1, 2) * a * b**2 - sp.Rational(1, 4) * a**2 * b + a * b**2, "\\dfrac{3}{4}a^2b-\\dfrac{1}{2}ab^2-\\dfrac{1}{4}a^2b+ab^2")]
    for e, txt in multiA:
        red.append(("A", f"${txt}$", f"$\\ro{{{P(e)}}}$"))
    K.seccion("Reducir términos semejantes", S(5), "practica", "Reduce los términos semejantes.", red, hab="Resolver problemas")
    errs = [("M", "Andrés redujo $5x+4x^2=9x^3$.", "No son semejantes ($x$ y $x^2$ tienen distinto exponente): la expresión ya está reducida, $\\ro{4x^2+5x}$."),
            ("M", "Carla redujo $3a+2a=5a^2$.", "Al sumar términos semejantes se suman los coeficientes y la parte literal se conserva: $\\ro{5a}$."),
            ("M", "Luis redujo $7m-2m+m=5m$.", "El último término tiene coeficiente $1$: $7-2+1=6$, es decir, $\\ro{6m}$."),
            ("A", "Sofía redujo $4xy-3yx=xy$ y dijo que $xy$ y $yx$ no son semejantes.", "Sí son semejantes ($xy=yx$), y la reducción $\\ro{xy}$ es correcta: el error está en la justificación."),
            ("A", "Pedro redujo $6a^2b-2ab^2=4a^2b$.", "$a^2b$ y $ab^2$ no son semejantes: la expresión ya está reducida, $\\ro{6a^2b-2ab^2}$."),
            ("A", "Daniela redujo $-3x+5y-2x+y=-x+6y$.", "$-3x-2x=-5x$, no $-x$: queda $\\ro{-5x+6y}$.")]
    K.seccion("Detecta y corrige el error", S(5), "detecta_el_error", "Detecta el error en cada reducción y corrígelo.", errs, cols=1, cols_sol=1, hab="Argumentar")

    # 6. Reducción con paréntesis -------------------------------------------------
    T = lambda co, v: sp.Rational(co) * v  # noqa: E731
    par = [("M", "(2x^2y+3x^2y)+4x^2y", 9 * x**2 * y), ("M", "5a^3-(2a^3+a^3)", 2 * a**3),
           ("M", "-(3b^2c+2b^2c)+5b^2c", sp.Integer(0)), ("M", "4y^2z-(y^2z+2y^2z)", y**2 * z),
           ("M", "2(m^3n-3m^3n)+4m^3n", sp.Integer(0)), ("M", "5a^3-(2a^3+a^2)+a^3", 4 * a**3 - a**2),
           ("M", "-(3b^2c+2b^2c)+[5b^3c+b^2c]", 5 * b**3 * c - 4 * b**2 * c), ("M", "4y^2z-(y^2z+2y^2)+(y^2z)", 4 * y**2 * z - 2 * y**2),
           ("M", "3x-(2x-5)+4", x + 9), ("M", "7a-[2a-(a+3)]", 6 * a + 3),
           ("A", "2(3x^2y^2-(4x^2y^2-x^2y^2))", sp.Integer(0)),
           ("A", "(a^4b-2a^4b)+(3a^4b-(a^4b-2a^4b))", 3 * a**4 * b),
           ("A", "-((5b^3c^2-2b^3c^2)+(4b^3c^2-b^3c^2))", -6 * b**3 * c**2),
           ("A", "3(y^2z^3+y^2z^3)-(2(y^2z^3+y^2z^3))", 2 * y**2 * z**3),
           ("A", "3((2x^3y^2+3x^3y^2)-(x^3y^2-2x^3y^2)+x^3y^2)", 21 * x**3 * y**2),
           ("A", "2(m^2n^2-mn^2)+3(m^2n^2+2m^2n^2)+m^2n^2", 12 * m**2 * nn**2 - 2 * m * nn**2),
           ("A", "4(p^2q-3p^2q)+(p^2q-p^2q^2)", -7 * p**2 * q - p**2 * q**2),
           ("A", "-2(bc^3-bc^2)+(3bc^3-2bc^2)", b * c**3),
           ("A", "5(a^2b-a^2b^2)-[2a^2b+a^2b^2]+a^2b", 4 * a**2 * b - 6 * a**2 * b**2),
           ("A", "x-\\{2x-[3x-(4x-1)]\\}", -2 * x + 1 + 0 * x)]
    # comprobación de cada resultado con sympy
    def ev(txt):
        t_ = txt.replace("\\{", "(").replace("\\}", ")").replace("[", "(").replace("]", ")")
        import re
        t_ = re.sub(r"\^(\d)", r"**\1", t_)
        t_ = re.sub(r"(\d)([a-z(])", r"\1*\2", t_)
        t_ = re.sub(r"([a-z])(?=[a-z(])", r"\1*", t_)
        t_ = re.sub(r"\)(?=[a-z(\d])", ")*", t_)
        return sp.expand(sp.sympify(t_, locals={"n": nn, "b": b, "c": c}))
    for d, txt, res in par:
        assert sp.expand(ev(txt) - res) == 0, (txt, ev(txt), res)
    K.seccion("Reducir expresiones con paréntesis", S(6), "practica",
              "Elimina los paréntesis (de adentro hacia afuera) y reduce los términos semejantes.",
              [(d, f"${txt}$", f"$\\ro{{{P(res)}}}$") for d, txt, res in par], cols=1, cols_sol=2, hab="Resolver problemas")

    # 7. Problemas ----------------------------------------------------------------
    probs = [("M", "Un rectángulo mide $3x$ de largo y $x+2$ de ancho. Escribe su perímetro reducido.", "$2(3x)+2(x+2)=\\ro{8x+4}$."),
             ("M", "Un triángulo tiene lados $2a$, $3a+1$ y $a+4$. Escribe su perímetro reducido.", "$2a+3a+1+a+4=\\ro{6a+5}$."),
             ("M", "Si $n$ es un número natural, escribe la suma de tres números consecutivos a partir de $n$ y redúcela.", "$n+(n+1)+(n+2)=\\ro{3n+3}$."),
             ("M", "Hoy Ana tiene $x$ años y su madre el triple. Escribe la suma de sus edades dentro de $5$ años.", "$(x+5)+(3x+5)=\\ro{4x+10}$."),
             ("M", "Un cuadrado tiene lado $2y-1$. Escribe su perímetro reducido y calcúlalo para $y=4$.", "$4(2y-1)=\\ro{8y-4}$; para $y=4$: $\\ro{28}$."),
             ("M", "Una entrada al cine cuesta $p$ pesos y una bebida $b$ pesos. Escribe lo que pagan $3$ amigos si cada uno compra una entrada y dos bebidas.", "$3(p+2b)=\\ro{3p+6b}$."),
             ("A", "Un terreno rectangular mide $(4x-3)$ m de largo y $(2x+1)$ m de ancho. ¿Cuánto mide su perímetro? ¿Cuál es el perímetro si $x=5$?", "$2(4x-3)+2(2x+1)=\\ro{12x-4}$; para $x=5$, $\\ro{56}$ m."),
             ("A", "Demuestra que la suma de tres números pares consecutivos es siempre múltiplo de $6$.", "$2n+(2n+2)+(2n+4)=6n+6=\\ro{6(n+1)}$, múltiplo de $6$."),
             ("A", "Un pentágono regular tiene lado $3a-2$ y un hexágono regular lado $2a+1$. ¿Cuánto mayor es el perímetro del pentágono?", "$5(3a-2)-6(2a+1)=\\ro{3a-16}$."),
             ("A", "Juan tiene $x$ láminas. Pedro tiene $5$ más que el doble de Juan y Rosa $3$ menos que Pedro. Escribe el total de láminas reducido.", "$x+(2x+5)+(2x+2)=\\ro{5x+7}$."),
             ("B", "Escribe el perímetro de un cuadrado de lado $a$.", "$\\ro{4a}$."),
             ("B", "Escribe el perímetro de un rectángulo de largo $x$ y ancho $y$.", "$\\ro{2x+2y}$.")]
    K.seccion("Problemas con expresiones algebraicas", S(7), "problema_rutinario",
              "Escribe una expresión algebraica para cada situación, redúcela y responde.", probs, cols=1, cols_sol=1, hab="Modelar")

    # ---------------------------------------------------------------- teoría (de la ficha docente)
    K.bloque(S(1), "Término algebraico",
             "Un \\textbf{término algebraico} es el producto de un factor numérico por una o más variables. En cada término se distingue el \\textbf{coeficiente numérico} (que incluye el signo) y la \\textbf{parte literal} (las variables con sus exponentes). El \\textbf{grado} de un término es la suma de los exponentes de su parte literal.",
             "-\\dfrac{5}{6}a^3b^2:\\quad\\text{coeficiente }-\\dfrac{5}{6},\\ \\text{parte literal }a^3b^2,\\ \\text{grado }3+2=5",
             [("$a^3bc^2$", "Coeficiente $1$, parte literal $a^3bc^2$, grado $3+1+2=\\ro{6}$."),
              ("$-x^3y^2z$", "Coeficiente $-1$, parte literal $x^3y^2z$, grado $\\ro{6}$."),
              ("$\\dfrac{2}{3}xy^2$", "Coeficiente $\\dfrac{2}{3}$, parte literal $xy^2$, grado $\\ro{3}$.")],
             importante=["Si el término no muestra coeficiente, el coeficiente es $1$ (o $-1$ si tiene signo menos)."], n_ej=10)
    K.bloque(S(2), "Lenguaje algebraico",
             "El álgebra permite traducir enunciados del lenguaje común al lenguaje algebraico y viceversa. Para traducir conviene destacar las palabras clave: \\textit{doble} ($2x$), \\textit{triple} ($3x$), \\textit{mitad} ($\\dfrac{x}{2}$), \\textit{cuadrado} ($x^2$), \\textit{aumentado en} ($+$), \\textit{disminuido en} ($-$), \\textit{sucesor} ($x+1$), \\textit{antecesor} ($x-1$), \\textit{semisuma} ($\\dfrac{a+b}{2}$), \\textit{número par} ($2n$), \\textit{número impar} ($2n+1$).",
             "", [("El doble de un número disminuido en la tercera parte de otro.", "$\\ro{2x-\\dfrac{y}{3}}$."),
                  ("$3x^2$", "El triple del cuadrado de un número."),
                  ("La suma de tres números consecutivos.", "$\\ro{a+(a+1)+(a+2)}$.")],
             importante=["No es lo mismo \\textit{el doble de la suma} $2(a+b)$ que \\textit{la suma de un doble} $2a+b$: la coma y el orden de las palabras cambian la expresión."], n_ej=10)
    K.bloque(S(3), "Expresiones algebraicas",
             "Una \\textbf{expresión algebraica} es la suma de uno o más términos algebraicos. Según su número de términos se llama \\textbf{monomio} (un término), \\textbf{binomio} (dos), \\textbf{trinomio} (tres) o, en general, \\textbf{polinomio} (si todos los exponentes son naturales). El \\textbf{grado} de una expresión es el mayor de los grados de sus términos.",
             "3x^2+4x^5-3:\\quad\\text{trinomio de grado }5",
             [("$2x-5$", "Binomio de grado $\\ro{1}$."), ("$2x^5+5y^2-1$", "Trinomio de grado $\\ro{5}$."),
              ("$9x^3y^6z^4$", "Monomio de grado $\\ro{13}$.")], n_ej=8)
    K.bloque(S(4), "Valorización de expresiones algebraicas",
             "\\textbf{Valorizar} una expresión es reemplazar cada variable por un número y resolver las operaciones, respetando la prioridad: potencias, luego multiplicaciones y divisiones, y al final sumas y restas.",
             "", [("$3x-2y^2+4z$, con $x=1$, $y=-2$, $z=-3$.", "$3\\cdot(1)-2\\cdot(-2)^2+4\\cdot(-3)=3-8-12=\\ro{-17}$.")],
             importante=["Reemplaza siempre con paréntesis: $(-2)^2=4$, pero $-2^2=-4$."], n_ej=10)
    K.bloque(S(5), "Reducción de términos semejantes",
             "Dos o más términos son \\textbf{semejantes} si tienen la misma parte literal (mismas variables con los mismos exponentes). \\textbf{Reducir} es sumar los coeficientes de los términos semejantes y conservar la parte literal.",
             "", [("$4x+7x$", "$\\ro{11x}$."), ("$10mn-5nm+8mn-12mn$", "Como $nm=mn$, los cuatro son semejantes: $\\ro{mn}$."),
                  ("$2x^2+6y-5x^2-9y+z$", "$\\ro{-3x^2-3y+z}$."),
                  ("$\\dfrac{2}{3}p^2-\\dfrac{5}{4}p^2+\\dfrac{4}{6}p^2$", "$\\dfrac{8-15+8}{12}p^2=\\ro{\\dfrac{1}{12}p^2}$.")],
             observacion=["$3x^2$ y $2y^3$ no son semejantes; $5x$ y $4x^2$ tampoco: la variable es la misma, pero no el exponente."], n_ej=10)
    K.bloque(S(6), "Reducción con paréntesis",
             "Para reducir expresiones con paréntesis se eliminan los signos de agrupación de adentro hacia afuera: un $+$ delante del paréntesis conserva los signos; un $-$ los cambia todos; un número delante multiplica cada término.",
             "", [("$5a^3-(2a^3+a^3)$", "$5a^3-2a^3-a^3=\\ro{2a^3}$."),
                  ("$7a-[2a-(a+3)]$", "$7a-[2a-a-3]=7a-a+3=\\ro{6a+3}$.")], n_ej=8, cols=1)
    K.bloque(S(7), "Resolución de problemas", "",
             problemas=("Un rectángulo mide $3x$ de largo y $x+2$ de ancho. ¿Cuál es su perímetro?",
                        ["Se pide el perímetro: la suma de los cuatro lados.", "Largo $3x$ y ancho $x+2$.",
                         "$P=2\\cdot3x+2(x+2)=6x+2x+4=8x+4$.", "Para $x=1$: lados $3$ y $3$, $P=12=8+4$ \\checkmark. El perímetro es \\ro{$8x+4$}."]), n_ej=6)

    # ---------------------------------------------------------------- ítems
    # SM 38 (B 11, M 17, A 10)
    gsm = [(S(1), "B", -4 * x**3 * y**2), (S(1), "M", sp.Rational(2, 5) * a**2 * b**3 * c), (S(1), "A", -m**4 * nn**3 * p**2)]
    for sub, d, e in gsm:
        g = sp.Poly(e, *sorted(e.free_symbols, key=str)).total_degree()
        ex = [sp.degree(e, v) for v in sorted(e.free_symbols, key=str)]
        prod = 1
        for v_ in ex:
            prod *= v_
        K.sm(sub, d, f"¿Cuál es el grado del término $" + P(e) + "$?", f"${g}$",
             distintos(f"${g}$", [(f"${max(ex)}$", "toma solo el mayor exponente"), (f"${prod}$", "multiplica los exponentes"),
                                  (f"${len(ex)}$", "cuenta las variables"), (f"${g + 1}$", "cuenta un exponente de más"), (f"${g - 1}$", "olvida un exponente")]), hab="Representar")
    K.sm(S(1), "B", "En el término $-\\dfrac{3}{7}x^2y$, el coeficiente numérico es:", "$-\\dfrac{3}{7}$",
         [("$\\dfrac{3}{7}$", "olvida el signo"), ("$x^2y$", "confunde con la parte literal"), ("$3$", "toma solo el grado")], hab="Representar")
    lg = [("B", "El triple de un número, aumentado en $5$:", "$3x+5$", [("$3(x+5)$", "triple de la suma"), ("$x^3+5$", "confunde triple con cubo"), ("$5x+3$", "invierte los números")]),
          ("B", "La mitad de un número disminuida en $4$:", "$\\dfrac{x}{2}-4$", [("$\\dfrac{x-4}{2}$", "mitad de la diferencia"), ("$2x-4$", "confunde mitad con doble"), ("$4-\\dfrac{x}{2}$", "invierte la resta")]),
          ("M", "El cuadrado de la diferencia de dos números:", "$(x-y)^2$", [("$x^2-y^2$", "diferencia de cuadrados"), ("$x-y^2$", "eleva solo el segundo"), ("$2(x-y)$", "confunde cuadrado con doble")]),
          ("M", "La suma de un número par y su sucesor:", "$2n+(2n+1)$", [("$2n+(n+1)$", "sucesor de $n$, no de $2n$"), ("$2n+2$", "toma el par siguiente"), ("$n+(n+1)$", "no usa un número par")]),
          ("A", "La semidiferencia entre el triple de un número y el doble de otro:", "$\\dfrac{3x-2y}{2}$", [("$3x-\\dfrac{2y}{2}$", "divide solo un término"), ("$\\dfrac{3x+2y}{2}$", "confunde con semisuma"), ("$2(3x-2y)$", "duplica en vez de dividir")])]
    for d, e, ok, ds in lg:
        K.sm(S(2), d, e, ok, ds, hab="Representar")
    K.sm(S(2), "M", "La expresión $2(a+b)$ se lee:", "el doble de la suma de dos números",
         [("la suma del doble de un número y otro", "lee $2a+b$"), ("el cuadrado de la suma de dos números", "confunde doble con cuadrado"), ("la suma de dos números pares", "confunde con $2a+2b$ como pares")], hab="Representar")
    cl = [("B", 3 * x**2 - 5 * x + 1, "trinomio de grado $2$", [("binomio de grado $2$", "cuenta mal los términos"), ("trinomio de grado $3$", "suma todos los exponentes"), ("monomio de grado $2$", "confunde término con expresión")]),
          ("M", 4 * a**3 * b**2 - 7 * a * b**4, "binomio de grado $5$", [("binomio de grado $3$", "toma el exponente mayor de una variable"), ("binomio de grado $10$", "suma todos los exponentes"), ("trinomio de grado $5$", "cuenta el signo como término")]),
          ("A", x**2 * y**3 - 2 * x**4 + 5 * x * y - 1, "polinomio de $4$ términos y grado $5$", [("polinomio de $4$ términos y grado $4$", "toma el mayor exponente"), ("trinomio de grado $5$", "no cuenta el término independiente"), ("polinomio de $4$ términos y grado $11$", "suma los grados")])]
    for d, e, ok, ds in cl:
        K.sm(S(3), d, f"La expresión ${P(e)}$ es un:", ok, ds, hab="Representar")
    vs = [("B", 3 * x - 4, {x: 5}, [("$19$", "suma $4$ en vez de restar"), ("$-11$", "calcula $4-3x$"), ("$31$", "escribe $3x$ como $35$")]),
          ("M", 2 * x**2 + 3 * x - 5, {x: -2}, [("$-19$", "calcula $(-2)^2=-4$"), ("$9$", "toma $3x$ como $+6$"), ("$5$", "calcula $(2x)^2$")]),
          ("M", a**2 - b**2, {a: -4, b: 3}, [("$-25$", "calcula $(-4)^2=-16$"), ("$49$", "calcula $(a-b)^2$"), ("$25$", "suma los cuadrados")]),
          ("M", 2 * a**2 - 3 * a * b + 5 * b**2, {a: -1, b: -5}, [("$142$", "toma $-3ab$ como $+15$"), ("$-138$", "calcula $(-5)^2=-25$"), ("$108$", "calcula $(-1)^2=-1$")]),
          ("A", 3 * a - 2 * b, {a: sp.Rational(1, 2), b: sp.Rational(3, 4)}, [("$3$", "suma en vez de restar"), ("$\\dfrac{3}{4}$", "no multiplica $b$ por $2$"), ("$-\\dfrac{1}{4}$", "calcula $a-b$")]),
          ("A", p**2 - q**2, {p: sp.Rational(1, 2), q: -sp.Rational(1, 3)}, [("$\\dfrac{13}{36}$", "suma los cuadrados"), ("$\\dfrac{25}{36}$", "calcula $(p-q)^2$"), ("$-\\dfrac{5}{36}$", "invierte la resta")])]
    for d, e, v, ds in vs:
        ok = f"${R(e.subs(v))}$"
        cond = ", ".join(f"${k_}={R(v_)}$" for k_, v_ in v.items())
        K.sm(S(4), d, f"Al valorizar ${P(e)}$ con {cond}, se obtiene:", ok, distintos(ok, ds + [("$0$", "anula un término")]), hab="Resolver problemas")
    rs = [("B", "5x+3x-2x", "$6x$", [("$10x$", "suma todos los coeficientes"), ("$6x^3$", "suma exponentes"), ("$6$", "elimina la variable")]),
          ("B", "7a-2a+4a", "$9a$", [("$13a$", "suma todos"), ("$a$", "resta todo"), ("$9a^3$", "suma exponentes")]),
          ("B", "4m-4m+7m", "$7m$", [("$15m$", "suma todos"), ("$0$", "anula todo"), ("$7m^3$", "suma exponentes")]),
          ("M", "9x+6y-4x+3y", "$5x+9y$", [("$14xy$", "junta términos no semejantes"), ("$13x+9y$", "suma $9+4$"), ("$5x+3y$", "resta $6-3$")]),
          ("M", "2x^2+6y-5x^2-9y", "$-3x^2-3y$", [("$7x^2-3y$", "suma $2+5$"), ("$-3x^2+3y$", "error de signo en $y$"), ("$-6x^2y$", "junta términos no semejantes")]),
          ("M", "10mn-5nm+8mn-12mn", "$mn$", [("$-mn$", "error de signo"), ("$6mn-5nm$", "trata $nm$ como distinto de $mn$"), ("$35mn$", "suma todos")]),
          ("M", "\\dfrac{1}{2}x+\\dfrac{3}{4}x", "$\\dfrac{5}{4}x$", [("$\\dfrac{4}{6}x$", "suma numeradores y denominadores"), ("$\\dfrac{3}{8}x$", "multiplica"), ("$\\dfrac{5}{4}x^2$", "suma exponentes")]),
          ("A", "\\dfrac{2}{3}p^2-\\dfrac{5}{4}p^2+\\dfrac{4}{6}p^2", "$\\dfrac{1}{12}p^2$", [("$\\dfrac{1}{13}p^2$", "suma numeradores y denominadores"), ("$-\\dfrac{1}{12}p^2$", "error de signo"), ("$\\dfrac{1}{12}p^6$", "suma exponentes")])]
    for d, e, ok, ds in rs:
        K.sm(S(5), d, f"Al reducir ${e}$ se obtiene:", ok, ds, hab="Resolver problemas")
    K.sm(S(5), "M", "¿Cuál par de términos es semejante?", "$3a^2b$ y $-5ba^2$",
         [("$3a^2b$ y $3ab^2$", "mismas letras, distinto exponente"), ("$4x$ y $4x^2$", "mismo coeficiente"), ("$2xy$ y $2xz$", "misma cantidad de letras")], hab="Argumentar")
    ps = [("M", "5a^3-(2a^3+a^3)", "$2a^3$", [("$4a^3$", "no cambia el signo de $a^3$"), ("$8a^3$", "no cambia ningún signo"), ("$2a^9$", "suma exponentes")]),
          ("M", "3x-(2x-5)+4", "$x+9$", [("$x-1$", "no cambia el signo de $-5$"), ("$5x+9$", "suma $2x$"), ("$x+1$", "error de signo")]),
          ("M", "7a-[2a-(a+3)]", "$6a+3$", [("$6a-3$", "error de signo en el $3$"), ("$4a-3$", "no cambia signos"), ("$8a+3$", "suma $2a$")]),
          ("A", "2(m^3n-3m^3n)+4m^3n", "$0$", [("$2m^3n$", "no multiplica por $2$"), ("$3m^3n$", "multiplica solo el primero"), ("$-4m^3n$", "olvida sumar $4m^3n$")]),
          ("A", "-((5b^3c^2-2b^3c^2)+(4b^3c^2-b^3c^2))", "$-6b^3c^2$", [("$6b^3c^2$", "no cambia el signo exterior"), ("$-12b^3c^2$", "suma todos"), ("$0$", "cancela todo")]),
          ("A", "x-\\{2x-[3x-(4x-1)]\\}", "$-2x+1$", [("$-2x-1$", "error de signo"), ("$2x-1$", "cambia signos de más"), ("$-4x+1$", "suma $2x$ dos veces")])]
    for d, e, ok, ds in ps:
        K.sm(S(6), d, f"Al reducir ${e}$ se obtiene:", ok, ds, hab="Resolver problemas")
    pr = [("M", "Un rectángulo mide $3x$ de largo y $x+2$ de ancho. Su perímetro es:", "$8x+4$", [("$4x+2$", "suma solo dos lados"), ("$3x^2+6x$", "calcula el área"), ("$8x+2$", "no duplica el $2$")]),
          ("M", "La suma de tres números consecutivos, si el menor es $n$, es:", "$3n+3$", [("$3n$", "olvida sumar $1$ y $2$"), ("$3n+2$", "suma solo $2$"), ("$n+3$", "no suma las $n$")]),
          ("A", "Juan tiene $x$ láminas, Pedro $5$ más que el doble de Juan y Rosa $3$ menos que Pedro. El total es:", "$5x+7$", [("$5x+10$", "Rosa igual a Pedro"), ("$3x+5$", "olvida a Rosa"), ("$5x+13$", "suma $3$ a Rosa")]),
          ("A", "Un pentágono regular de lado $3a-2$ supera en perímetro a un hexágono regular de lado $2a+1$ en:", "$3a-16$", [("$3a-11$", "no distribuye el $6$ en el $1$"), ("$a-3$", "resta los lados"), ("$27a-4$", "suma los perímetros")]),
          ("B", "El perímetro de un cuadrado de lado $a+1$ es:", "$4a+4$", [("$4a+1$", "no distribuye"), ("$a^2+1$", "confunde con área"), ("$2a+2$", "suma dos lados")])]
    for d, e, ok, ds in pr:
        K.sm(S(7), d, e, ok, ds, hab="Modelar")
    K.sm(S(4), "B", "Si $x=2$, el valor de $x^2+1$ es:", "$5$", [("$4$", "calcula $2x$"), ("$3$", "suma $x+1$"), ("$9$", "calcula $(x+1)^2$")], hab="Resolver problemas")
    K.sm(S(1), "B", "La parte literal de $8a^2bc^3$ es:", "$a^2bc^3$", [("$8$", "confunde con el coeficiente"), ("$abc$", "olvida los exponentes"), ("$6$", "confunde con el grado")], hab="Representar")
    K.sm(S(3), "B", "¿Cuál de las siguientes expresiones es un binomio?", "$5x^4-2$", [("$9x^3y^6$", "es un monomio"), ("$1+x+y$", "es un trinomio"), ("$2a$", "es un monomio")], hab="Representar")
    K.sm(S(2), "B", "El antecesor de un número $n$ se escribe:", "$n-1$", [("$n+1$", "confunde con el sucesor"), ("$2n$", "confunde con par"), ("$\\dfrac{n}{2}$", "confunde con mitad")], hab="Representar")
    K.sm(S(5), "B", "La expresión $3a+2b$ reducida es:", "$3a+2b$", [("$5ab$", "junta términos no semejantes"), ("$5a$", "suma todo a la $a$"), ("$6ab$", "multiplica")], hab="Argumentar")
    K.sm(S(6), "B", "Al eliminar el paréntesis en $-(x-3)$ se obtiene:", "$-x+3$", [("$-x-3$", "cambia solo el primer signo"), ("$x-3$", "no cambia signos"), ("$x+3$", "cambia solo el segundo")], hab="Resolver problemas")
    K.sm(S(4), "B", "Si $a=-3$, el valor de $-a^2$ es:", "$-9$", [("$9$", "calcula $(-a)^2$"), ("$6$", "calcula $-2a$"), ("$-6$", "calcula $2a$")], hab="Resolver problemas")
    # VF 16
    vf = [(S(1), "B", "El grado de $5x^2y^3$ es $5$.", True, "$2+3=5$."),
          (S(1), "B", "El coeficiente numérico de $-x^4$ es $4$.", False, "Es $-1$; el $4$ es el exponente."),
          (S(2), "B", "«El doble de un número» se escribe $x^2$.", False, "Es $2x$; $x^2$ es el cuadrado."),
          (S(2), "M", "$2(a+b)$ y $2a+b$ representan el mismo enunciado.", False, "La primera es el doble de la suma; la segunda, la suma del doble de $a$ y $b$."),
          (S(2), "M", "Un número impar se puede escribir como $2n+1$, con $n$ natural.", True, "Es el sucesor de un par."),
          (S(3), "B", "$x^2+3x-1$ es un trinomio.", True, "Tiene tres términos."),
          (S(3), "M", "El grado de $3x^2+4x^5-3$ es $2$.", False, "Es $5$, el mayor de los grados."),
          (S(4), "M", "Si $x=-2$, entonces $x^2=-4$.", False, "$(-2)^2=4$."),
          (S(4), "M", "Si $a=1$ y $b=-1$, entonces $a^2+b^2=2$.", True, "$1+1=2$."),
          (S(5), "B", "$3a^2b$ y $-7a^2b$ son términos semejantes.", True, "Tienen la misma parte literal."),
          (S(5), "B", "$5x+4x^2=9x^3$.", False, "No son semejantes; no se pueden reducir."),
          (S(5), "M", "$10mn-5nm=5mn$.", True, "$nm=mn$."),
          (S(6), "M", "$-(2x-3)=-2x-3$.", False, "El menos cambia todos los signos: $-2x+3$."),
          (S(6), "A", "$7a-[2a-(a+3)]=6a+3$.", True, "$7a-2a+a+3$."),
          (S(7), "M", "El perímetro de un rectángulo de lados $x$ y $x+3$ es $4x+6$.", True, "$2x+2(x+3)$."),
          (S(7), "A", "La suma de dos números impares consecutivos siempre es múltiplo de $4$.", True, "$(2n+1)+(2n+3)=4n+4=4(n+1)$.")]
    for sub, d, e, v, j in vf:
        K.vf(sub, d, e, v, j)
    K.tp(S(2), "B", "Relaciona cada enunciado con su expresión algebraica.",
         [("El doble de un número", "$2x$"), ("El cuadrado de un número", "$x^2$"), ("La mitad de un número", "$\\dfrac{x}{2}$"), ("El sucesor de un número", "$x+1$")], ["$x-1$"])
    K.tp(S(2), "M", "Relaciona cada enunciado con su expresión algebraica.",
         [("La semisuma de dos números", "$\\dfrac{a+b}{2}$"), ("El cuadrado de la suma", "$(a+b)^2$"), ("La suma de los cuadrados", "$a^2+b^2$"), ("El doble de la suma", "$2(a+b)$")], ["$2a+b$"])
    K.tp(S(3), "M", "Relaciona cada expresión con su grado.",
         [("$3x^2y$", "$3$"), ("$x^5-1$", "$5$"), ("$a^2b^2+a$", "$4$"), ("$7m$", "$1$")], ["$2$"])
    K.tp(S(5), "M", "Relaciona cada expresión con su forma reducida.",
         [("$4x+7x$", "$11x$"), ("$9x-4x+x$", "$6x$"), ("$3x-5x$", "$-2x$"), ("$x+x+x$", "$3x$")], ["$3x^3$"])

    ficha = {"numero": 1, "titulo": "Expresiones algebraicas",
             "oa": {"numero": "6 y 7", "texto": "\\textbf{OA 6.} Utilizar el lenguaje algebraico para generalizar relaciones entre números, para establecer y formular reglas y propiedades y construir ecuaciones. \\textbf{OA 7.} Reducir expresiones algebraicas, reuniendo términos semejantes para obtener expresiones de la forma $ax+by+cz$ ($a,b,c\\in\\mathbb{Z}$)."},
             "objetivo": "Traducir entre el lenguaje común y el algebraico, reconocer las partes de un término, clasificar y valorizar expresiones y reducir términos semejantes.",
             "indicadores": ["Traducen expresiones del lenguaje común al algebraico y viceversa.",
                             "Reconocen el coeficiente numérico, la parte literal y el grado de un término algebraico.",
                             "Clasifican expresiones algebraicas según su número de términos y determinan su grado.",
                             "Valorizan expresiones algebraicas.", "Reducen términos semejantes, también con paréntesis.",
                             "Resuelven problemas escribiendo y reduciendo expresiones algebraicas."],
             "definicion": "Un \\textbf{término algebraico} es el producto de un coeficiente numérico por una parte literal; una \\textbf{expresión algebraica} es la suma de uno o más términos.",
             "ejemplo": "$9x+6y-4x+3y=5x+9y$.", "figuras": []}
    K.escribir(ficha)
    registrar(entrada(cod, "7B", "lenguaje_y_expresiones_algebraicas", "I", "Expresiones algebraicas", "OA 6 y OA 7",
                      "OA 6: Utilizar el lenguaje algebraico para generalizar relaciones entre números, para establecer y formular reglas y propiedades y construir ecuaciones. OA 7: Reducir expresiones algebraicas, reuniendo términos semejantes para obtener expresiones de la forma ax + by + cz (a, b, c ∈ ℤ).",
                      "Lenguaje algebraico y reducción de términos semejantes.", K.carpeta, subs))


if __name__ == "__main__":
    expresiones()
