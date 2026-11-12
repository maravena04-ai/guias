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



# ====================================================================================== RAZONES Y PROPORCIONES
def F(v):
    """Fraction -> LaTeX (entero, decimal finito corto con coma o fracción)."""
    v = Q(v)
    if v.denominator == 1:
        return num(v.numerator)
    den = v.denominator
    while den % 2 == 0:
        den //= 2
    while den % 5 == 0:
        den //= 5
    if den == 1 and len(str(float(v))) <= 6:
        return str(float(v)).replace(".", "{,}")
    return ("-" if v < 0 else "") + f"\\dfrac{{{abs(v.numerator)}}}{{{v.denominator}}}"


def razones():
    cod = "7B-ALG-PROP"
    subs = ["Razón", "Proporción y teorema fundamental", "Propiedades de las proporciones", "Serie de razones",
            "Proporcionalidad directa", "Proporcionalidad inversa", "Resolución de problemas"]
    K = Contenido(cod, "contenido/algebra/7B/razones_proporciones", "Razones y proporciones", "Razones y proporciones (OA 8)",
                  "Razón, proporción, propiedades, serie de razones y proporcionalidad directa e inversa", "OA 8")
    S = lambda k: f"{cod}-{k:02d}"  # noqa: E731
    from math import gcd

    def raz(u, v):
        g = gcd(u, v)
        return f"{u // g}:{v // g}"

    # 1. Razón ---------------------------------------------------------------------
    l1 = []
    for u, v, ctx in [(30, 60, "el ancho y el largo de un rectángulo de $30$ cm por $60$ cm"), (12, 18, "$12$ niñas y $18$ niños de un curso"),
                      (9, 15, "$9$ respuestas correctas y el total de $15$ preguntas"), (4, 6, "$4$ cubos azules y $6$ morados"),
                      (25, 100, "$25$ g de azúcar y $100$ g de harina"), (8, 20, "$8$ goles a favor y $20$ partidos jugados"),
                      (14, 21, "$14$ perros y $21$ gatos de un refugio"), (45, 30, "$45$ minutos de estudio y $30$ de descanso")]:
        l1.append(("B", f"Escribe la razón simplificada entre {ctx} y calcula su valor.", f"${raz(u, v).replace(':', '{:}')}$; valor $\\ro{{{F(Q(u, v))}}}$."))
    for u, v in [(24, 36), (50, 75), (64, 16), (27, 81), (120, 45), (35, 49), (18, 42), (100, 40), (56, 21), (33, 77), (90, 150), (48, 64)]:
        l1.append(("B", f"Simplifica la razón ${u}:{v}$.", f"$\\ro{{{raz(u, v).replace(':', '{:}')}}}$"))
    for tot, part, ctx in [(450, 278, "En un colegio de $450$ estudiantes hay $278$ mujeres. Escribe la razón entre hombres y mujeres."),
                           (20, 7, "En una bolsa hay $20$ cubos y $7$ son verdes. Escribe la razón entre los cubos que no son verdes y los verdes."),
                           (15, 9, "Una prueba tiene $15$ preguntas; un alumno responde $9$ bien y omite $1$. Escribe la razón entre correctas e incorrectas."),
                           (32, 12, "En un estante hay $32$ libros y $12$ son de cuentos. Escribe la razón entre libros de cuentos y el resto.")]:
        pass
    l1 += [("M", "En un colegio de $450$ estudiantes hay $278$ mujeres. Escribe la razón entre hombres y mujeres.", "$172:278=\\ro{86:139}$."),
           ("M", "En una bolsa hay $20$ cubos y $7$ son verdes. Escribe la razón entre los que no son verdes y los verdes.", "$\\ro{13:7}$."),
           ("M", "Una prueba tiene $15$ preguntas; un alumno responde $9$ bien y omite $1$. Escribe la razón entre correctas e incorrectas.", "Incorrectas: $5$. Razón $\\ro{9:5}$."),
           ("M", "En una veterinaria hay $15$ mascotas entre perros y gatos, con $3$ perros más que gatos. ¿Cuál es la razón entre gatos y perros?", "$6$ gatos y $9$ perros: $\\ro{2:3}$."),
           ("A", "La razón entre dos números es $3:5$ y el menor es $27$. ¿Cuál es el mayor?", "$27:x=3:5\\Rightarrow x=\\ro{45}$."),
           ("A", "Un número es el $40\\%$ de otro. ¿En qué razón están?", "$\\ro{2:5}$.")]
    K.seccion("Razón y valor de la razón", S(1), "practica", "Escribe o simplifica la razón pedida.", [(d, e, s_.replace("{:}", ":")) for d, e, s_ in l1], cols=1, cols_sol=2, hab="Representar")

    # 2. Proporción ----------------------------------------------------------------
    l2 = []
    for p1, q1, p2, q2 in [(1, 2, 3, 6), (3, 5, 21, 30), (8, 9, 24, 27), (10, 25, 2, 5), (18, 24, 54, 72), (25, 26, 125, 135),
                           (17, 13, 34, 26), (5, 6, 45, 54), (12, 15, 36, 60), (150, 58, 75, 29)]:
        es = p1 * q2 == q1 * p2
        l2.append(("B", f"¿Forman proporción $\\dfrac{{{p1}}}{{{q1}}}$ y $\\dfrac{{{p2}}}{{{q2}}}$?",
                   f"${p1}\\cdot{q2}={p1 * q2}$ y ${q1}\\cdot{p2}={q1 * p2}$: \\ro{{{'sí' if es else 'no'}}}."))
    for a1, b1, c1 in [(3, 4, 12), (5, 8, 15), (2, 7, 10), (9, 6, 12), (4, 10, 6), (12, 9, 8), (6, 5, 18), (8, 3, 20), (5, 2, 7), (10, 15, 4), (7, 21, 3), (15, 12, 10)]:
        xv = Q(b1 * c1, a1)
        l2.append(("B", f"Calcula $x$: $\\dfrac{{{a1}}}{{{b1}}}=\\dfrac{{{c1}}}{{x}}$.", f"$x=\\dfrac{{{b1}\\cdot{c1}}}{{{a1}}}=\\ro{{{F(xv)}}}$"))
    for a1, b1, c1 in [(Q(3, 2), 6, 5), (Q(5, 4), 2, 10), (7, Q(1, 2), 14), (Q(2, 3), Q(4, 9), 3)]:
        xv = Q(b1) * c1 / Q(a1)
        l2.append(("M", f"Calcula $x$: $\\dfrac{{{F(a1)}}}{{{F(b1)}}}=\\dfrac{{{c1}}}{{x}}$.", f"$x=\\ro{{{F(xv)}}}$"))
    X = sp.Symbol("x")
    alg_ = [("\\dfrac{x+1}{2}=\\dfrac{5}{3}", sp.Eq((X + 1) / 2, sp.Rational(5, 3))), ("\\dfrac{3}{5-x}=\\dfrac{1}{3}", sp.Eq(3 * 3, 5 - X)),
            ("\\dfrac{x+3}{9}=\\dfrac{x+2}{5}", sp.Eq(5 * (X + 3), 9 * (X + 2))), ("\\dfrac{x-5}{x-9}=\\dfrac{1}{7}", sp.Eq(7 * (X - 5), X - 9)),
            ("\\dfrac{x+4}{x-3}=\\dfrac{5}{2}", sp.Eq(2 * (X + 4), 5 * (X - 3))), ("\\dfrac{x-13}{2}=\\dfrac{x+5}{3}", sp.Eq(3 * (X - 13), 2 * (X + 5))),
            ("\\dfrac{1-x}{3}=\\dfrac{2x+3}{2}", sp.Eq(2 * (1 - X), 3 * (2 * X + 3))), ("\\dfrac{5-x}{6}=\\dfrac{x-5}{4}", sp.Eq(4 * (5 - X), 6 * (X - 5))),
            ("\\dfrac{x+3}{5}=\\dfrac{1}{x-1}", None), ("\\dfrac{2x+3}{x+1}=\\dfrac{2x-1}{x-1}", sp.Eq((2 * X + 3) * (X - 1), (2 * X - 1) * (X + 1))),
            ("\\dfrac{x-5}{4}=\\dfrac{2}{x+4}", None), ("\\dfrac{x}{4}=\\dfrac{9}{x}", None)]
    for txt, eq in alg_:
        if eq is None:
            continue
        sol = sp.solve(eq, X)
        res = f"$x=\\ro{{{R(sol[0])}}}$" if len(sol) == 1 else "Se obtiene $2x^2+x-3=2x^2+x-1$, es decir, $-3=-1$: \\ro{no tiene solución}."
        l2.append(("A", f"${txt}$", res))
    K.seccion("Proporciones y teorema fundamental", S(2), "practica", "Aplica el teorema fundamental: el producto de los medios es igual al producto de los extremos.",
              l2, hab="Resolver problemas")

    # 3. Propiedades ---------------------------------------------------------------
    l3 = []
    for r1, r2, sm_ in [(3, 4, 49), (2, 5, 63), (5, 3, 40), (7, 2, 81), (4, 9, 52), (1, 6, 42)]:
        k_ = Q(sm_, r1 + r2)
        l3.append(("M", f"Dos números están en la razón ${r1}:{r2}$ y su suma es ${sm_}$. ¿Cuáles son?",
                   f"$\\dfrac{{a+b}}{{{r1}+{r2}}}=\\dfrac{{{sm_}}}{{{r1 + r2}}}={F(k_)}$: \\ro{{${F(r1 * k_)}$ y ${F(r2 * k_)}$}}."))
    for r1, r2, df in [(7, 9, 16), (5, 3, 12), (8, 5, 21), (4, 7, 15), (11, 6, 35), (3, 2, 9)]:
        k_ = Q(df, abs(r1 - r2))
        l3.append(("M", f"La diferencia entre dos números es ${df}$ y están en la razón ${r1}:{r2}$. ¿Cuáles son?",
                   f"\\ro{{${F(r1 * k_)}$ y ${F(r2 * k_)}$}}."))
    l3 += [("A", "Si $a+b=18$ y $a:5=b:4$, calcula $a$ y $b$.", "$a=\\ro{10}$, $b=\\ro{8}$."),
           ("A", "Los lados de un rectángulo están en la razón $5:6$ y se diferencian en $4$ unidades. ¿Cuál es su perímetro?", "Lados $20$ y $24$: perímetro $\\ro{88}$."),
           ("A", "Pedro y José reparten $\\$1{.}000{.}000$ en la razón $2:3$. ¿Cuánto recibe cada uno?", "Pedro \\ro{$\\$400{.}000$}, José \\ro{$\\$600{.}000$}."),
           ("A", "Dos hermanos pagan una bicicleta en la razón $5:3$ y el mayor paga $\\$16{.}000$ más. ¿Cuánto costó la bicicleta?", "$k=8{.}000$: costó \\ro{$\\$64{.}000$}."),
           ("A", "Dos números están en la razón $3:4$ y su suma es $49$. ¿Cuánto vale su diferencia?", "$21$ y $28$: diferencia $\\ro{7}$."),
           ("A", "Si $\\dfrac{a}{b}=\\dfrac{2}{3}$, ¿cuánto vale $\\dfrac{a+b}{b}$?", "Composición respecto al consecuente: $\\dfrac{2+3}{3}=\\ro{\\dfrac{5}{3}}$.")]
    K.seccion("Propiedades de las proporciones", S(3), "practica", "Usa las propiedades de composición y descomposición para resolver.", l3, cols=1, cols_sol=1, hab="Resolver problemas")

    # 4. Serie de razones ----------------------------------------------------------
    l4 = []
    for rs_, tot in [((5, 3, 2), 60), ((3, 2, 4), 36), ((2, 3, 4), 180), ((6, 5, 9), 400), ((2, 3, 4), 100), ((5, 12, 13), 90),
                     ((1, 2, 3), 48), ((4, 6, 5), 45), ((3, 4, 5), 84), ((7, 2, 1), 150)]:
        k_ = Q(tot, sum(rs_))
        l4.append(("M", f"Tres cantidades están en la razón ${rs_[0]}:{rs_[1]}:{rs_[2]}$ y suman ${num(tot)}$. Calcula cada una.",
                   f"$k=\\dfrac{{{num(tot)}}}{{{sum(rs_)}}}={F(k_)}$: \\ro{{${F(rs_[0] * k_)}$, ${F(rs_[1] * k_)}$ y ${F(rs_[2] * k_)}$}}."))
    l4 += [("A", "Si $A:B:C=4:6:5$ y $A+B+C=45$, ¿cuánto vale $A+B-C$?", "$12+18-15=\\ro{15}$."),
           ("A", "Los ángulos interiores de un triángulo están en la razón $2:3:4$. ¿Cuánto mide cada uno?", "\\ro{$40^\\circ$, $60^\\circ$ y $80^\\circ$}."),
           ("A", "Tres hermanos reparten $100$ millones de pesos en la razón $2:3:5$. ¿Cuánto más recibe el mayor que el menor?", "$50-20=\\ro{30}$ millones."),
           ("A", "Calcula $x$, $y$, $z$ si $x:y:z=2:3:5$ y $x-y+z=20$.", "$k=5$: \\ro{$x=10$, $y=15$, $z=25$}."),
           ("A", "Un cordel de $90$ m se corta en tres trozos en la razón $5:12:13$. ¿Cuánto mide cada trozo?", "\\ro{$15$, $36$ y $39$ m}."),
           ("A", "El perímetro de un triángulo es $400$ cm y sus lados están en la razón $6:5:9$. ¿Cuánto mide el lado mayor?", "$\\ro{180}$ cm.")]
    K.seccion("Serie de razones", S(4), "practica", "Resuelve usando la constante de la serie de razones.", l4, cols=1, cols_sol=1, hab="Resolver problemas")

    # 5. Directa ------------------------------------------------------------------
    l5 = []
    for k_, xs in [(3, (2, 5, 8)), (Q(1, 2), (4, 10, 30)), (8, (2, 3, 7)), (Q(7, 2), (2, 4, 6)), (12, (1, 5, 10)), (Q(3, 4), (8, 12, 20)),
                   (5, (3, 6, 11)), (Q(2, 3), (6, 9, 15)), (Q(5, 2), (2, 8, 10)), (Q(1, 4), (12, 20, 36))]:
        l5.append(("B", f"$y$ es directamente proporcional a $x$ con constante $k={F(k_)}$. Completa: $x={xs[0]},\\ {xs[1]},\\ {xs[2]}$.",
                   "$y=" + ",\\ ".join(F(k_ * v) for v in xs) + "$ (\\ro{$y=" + F(k_) + "x$})."))
    for u1, v1, u2, ctx, und in [(1000, 500, 250, "Un litro ($1{.}000$ c.c.) de bebida tiene $500$ calorías. ¿Cuántas calorías tienen $250$ c.c.?", "calorías"),
                                 (4, Q(42, 10), 80, None, None)]:
        pass
    l5 += [("M", "Un litro ($1{.}000$ c.c.) de bebida tiene $500$ calorías. ¿Cuántas calorías tienen $250$ c.c.?", "$\\dfrac{500}{1{.}000}=\\dfrac{x}{250}\\Rightarrow x=\\ro{125}$ calorías."),
           ("M", "Si $a$ y $b$ son directamente proporcionales y $b=20$ cuando $a=5$, ¿cuánto vale $b$ si $a=30$?", "$k=4$: $b=\\ro{120}$."),
           ("M", "Para $1$ m$^2$ de muro se usan $24$ ladrillos. ¿Cuántos se necesitan para $25$ m$^2$?", "$\\ro{600}$ ladrillos."),
           ("M", "Un plano está a escala $1:8{.}000$. ¿Qué longitud tiene en el plano una distancia real de $32{.}000$ cm?", "$\\ro{4}$ cm."),
           ("M", "Una diapositiva mide $3{,}5$ cm de largo y $2{,}5$ cm de ancho. Si la imagen proyectada mide $80$ cm de ancho, ¿cuánto mide de largo?", "$\\ro{112}$ cm."),
           ("M", "Una estufa gasta $2$ litros de parafina cada $7$ horas. ¿Cuántas horas funciona con $5$ litros?", "$\\ro{17{,}5}$ horas."),
           ("M", "Con $y=18x$ ($y$: m$^2$ pintados, $x$: galones), ¿cuántos m$^2$ se pintan con $3$ galones? ¿Alcanzan $2$ galones para $50$ m$^2$?", "$\\ro{54}$ m$^2$; con $2$ galones se pintan $36$ m$^2$: \\ro{no alcanzan}."),
           ("M", "La razón entre litros de bencina y kilómetros recorridos es $1:14$. ¿Cuántos km recorre el auto con $60$ litros?", "$\\ro{840}$ km."),
           ("M", "Un árbol de $1{,}80$ m proyecta una sombra de $2{,}20$ m. ¿Qué sombra proyecta, a la misma hora, un árbol de $1{,}50$ m?", "$x=\\dfrac{1{,}5\\cdot2{,}2}{1{,}8}\\approx\\ro{1{,}83}$ m."),
           ("M", "Con $1$ kg de comida se alimentan $5$ perros al día. ¿Cuántos kg se necesitan para $30$ perros?", "$\\ro{6}$ kg."),
           ("A", "Una máquina fotocopia $80$ páginas en $4{,}2$ minutos. Escribe $y=kx$ (tiempo según páginas) y calcula el tiempo para $100$ páginas.", "$k=\\dfrac{4{,}2}{80}=0{,}0525$: $y=0{,}0525x$; para $100$ páginas, $\\ro{5{,}25}$ min."),
           ("A", "¿Es directamente proporcional la tabla $x:1,2,3$ e $y:5,10,16$? Justifica.", "\\ro{No}: $\\dfrac{5}{1}=\\dfrac{10}{2}\\ne\\dfrac{16}{3}$."),
           ("A", "La gráfica de una proporcionalidad directa pasa por $(4,10)$. ¿Cuál es su ecuación y qué valor toma $y$ en $x=6$?", "$y=\\ro{\\dfrac{5}{2}x}$; $y(6)=\\ro{15}$.")]
    K.seccion("Proporcionalidad directa", S(5), "practica", "Usa que el cociente $\\dfrac{y}{x}=k$ es constante.", l5, cols=1, cols_sol=1, hab="Modelar")

    # 6. Inversa ------------------------------------------------------------------
    l6 = []
    for k_, xs in [(60, (2, 5, 10)), (24, (1, 3, 8)), (120, (4, 6, 15)), (36, (2, 9, 12)), (100, (5, 20, 25)), (48, (3, 4, 16)),
                   (72, (6, 8, 9)), (90, (3, 10, 15)), (30, (2, 5, 6)), (200, (8, 25, 40))]:
        l6.append(("B", f"$x$ e $y$ son inversamente proporcionales con $x\\cdot y={k_}$. Completa: $x={xs[0]},\\ {xs[1]},\\ {xs[2]}$.",
                   "$y=" + ",\\ ".join(F(Q(k_, v)) for v in xs) + "$ (\\ro{$y=\\dfrac{" + str(k_) + "}{x}$})."))
    l6 += [("M", "Un libro tiene $75$ páginas de $40$ líneas. Si una nueva edición tiene $50$ líneas por página, ¿cuántas páginas tendrá?", "$75\\cdot40=50x\\Rightarrow x=\\ro{60}$."),
           ("M", "$4$ pintores pintan una casa en $6$ días. ¿Cuánto tardan $3$ pintores?", "$\\ro{8}$ días."),
           ("M", "Un auto a $80$ km/h tarda $3$ horas en un viaje. ¿Cuánto tarda a $120$ km/h?", "$\\ro{2}$ horas."),
           ("M", "Con $12$ llaves iguales un estanque se llena en $5$ h. ¿Cuánto tarda con $10$ llaves?", "$\\ro{6}$ horas."),
           ("M", "Una caja de chocolates se reparte entre $8$ niños y a cada uno le tocan $9$. ¿Cuántos le tocan a cada uno si son $12$ niños?", "$\\ro{6}$."),
           ("M", "Un estadio tiene $6{.}000$ asientos en corridas de $50$. Si las corridas tuvieran $80$ asientos, ¿cuántas corridas harían falta?", "$\\ro{75}$ corridas."),
           ("M", "El alimento de un refugio alcanza $30$ días para $20$ perros. ¿Para cuántos días alcanza si llegan $5$ perros más?", "$\\ro{24}$ días."),
           ("A", "¿Es inversamente proporcional la tabla $x:2,4,5$ e $y:30,15,10$? Justifica.", "\\ro{No}: $2\\cdot30=4\\cdot15=60$, pero $5\\cdot10=50$."),
           ("A", "$x$ e $y$ son inversamente proporcionales. Si $x$ se triplica, ¿qué pasa con $y$?", "$y$ \\ro{se divide por $3$}."),
           ("A", "Una obra la hacen $6$ obreros en $15$ días. ¿Cuántos obreros más se necesitan para terminarla en $9$ días?", "Se necesitan $10$: \\ro{$4$ obreros más}.")]
    K.seccion("Proporcionalidad inversa", S(6), "practica", "Usa que el producto $x\\cdot y=k$ es constante.", l6, cols=1, cols_sol=1, hab="Modelar")

    # 7. Problemas mixtos ----------------------------------------------------------
    l7 = [("A", "La razón de las edades de un padre y su hijo es $5:3$. Si el padre tiene $60$ años, ¿cuántos tiene el hijo?", "$\\ro{36}$ años."),
          ("A", "Dos hermanos tienen $3$ y $8$ años. ¿En cuántos años la razón de sus edades será $3:4$?", "$\\dfrac{3+t}{8+t}=\\dfrac{3}{4}\\Rightarrow t=\\ro{12}$ años."),
          ("M", "$5$ kg de pan cuestan $\\$7{.}500$. ¿Cuánto cuestan $3$ kg? Indica el tipo de proporcionalidad.", "Directa: \\ro{$\\$4{.}500$}."),
          ("M", "$6$ máquinas hacen un trabajo en $10$ horas. ¿Cuánto tardan $4$ máquinas? Indica el tipo de proporcionalidad.", "Inversa: \\ro{$15$ horas}."),
          ("M", "Un auto recorre $240$ km con $20$ litros. ¿Cuántos litros necesita para $420$ km?", "Directa: \\ro{$35$ litros}."),
          ("M", "Un grifo llena un estanque en $8$ h con un caudal de $15$ L/min. ¿Cuánto tarda con $20$ L/min?", "Inversa: \\ro{$6$ horas}."),
          ("A", "En un mapa, $3$ cm representan $45$ km. ¿Cuántos km representan $7{,}5$ cm? ¿Cuál es la escala?", "\\ro{$112{,}5$ km}; escala $\\ro{1:1{.}500{.}000}$."),
          ("A", "Una receta para $4$ personas usa $300$ g de arroz. Si se cocina para $10$ personas, ¿cuánto arroz se usa? Si el arroz debe alcanzar para $6$ personas con $300$ g, ¿cuánto recibe cada una?", "\\ro{$750$ g}; \\ro{$50$ g} por persona."),
          ("A", "Tres socios aportan $\\$2$, $\\$3$ y $\\$5$ millones y ganan $\\$4$ millones. ¿Cuánto recibe cada uno si reparten en proporción a su aporte?", "\\ro{$\\$800{.}000$, $\\$1{.}200{.}000$ y $\\$2{.}000{.}000$}."),
          ("A", "Para pavimentar $1{.}200$ m$^2$ en $8$ días se necesitan $15$ obreros. ¿Cuántos días tardan $10$ obreros en pavimentar $900$ m$^2$?", "$15\\cdot8$ días hacen $1{.}200$ m$^2$: $10\\cdot t=\\dfrac{900}{1{.}200}\\cdot120\\Rightarrow t=\\ro{9}$ días.")]
    K.seccion("Problemas de razones y proporcionalidad", S(7), "problema_rutinario",
              "Resuelve cada problema: identifica si la proporcionalidad es directa o inversa.", l7, cols=1, cols_sol=1, hab="Modelar")

    # ---------------------------------------------------------------- teoría
    K.bloque(S(1), "Razón",
             "Se llama \\textbf{razón} entre dos cantidades $a$ (antecedente) y $b$ (consecuente) a su comparación por cociente. Se escribe $a:b$ o $\\dfrac{a}{b}$, con $b\\ne0$, y se lee «$a$ es a $b$». El cociente $\\dfrac{a}{b}=k$ es el \\textbf{valor de la razón}.",
             "a:b=\\dfrac{a}{b}=k,\\quad b\\ne0",
             [("El ancho y el largo de un rectángulo miden $30$ cm y $60$ cm.", "$\\dfrac{30}{60}=\\dfrac{1}{2}$: el valor de la razón es $\\ro{0{,}5}$; el largo es el doble del ancho.")], n_ej=8, cols=1)
    K.bloque(S(2), "Proporción y teorema fundamental",
             "Una \\textbf{proporción} es una igualdad entre dos razones: $\\dfrac{a}{b}=\\dfrac{c}{d}$, que se lee «$a$ es a $b$ como $c$ es a $d$». Los términos $a$ y $d$ son los \\textbf{extremos}; $b$ y $c$, los \\textbf{medios}.",
             "\\dfrac{a}{b}=\\dfrac{c}{d}\\Leftrightarrow a\\cdot d=b\\cdot c",
             [("¿Es $\\dfrac{9}{15}=\\dfrac{12}{20}$?", "$9\\cdot20=180$ y $15\\cdot12=180$: \\ro{sí} (ambas valen $0{,}6$)."),
              ("$\\dfrac{3}{4}=\\dfrac{12}{x}$", "$3x=48\\Rightarrow x=\\ro{16}$.")],
             recuadro={"titulo": "Teorema fundamental de las proporciones", "contenido": "En toda proporción, el producto de los medios es igual al producto de los extremos."}, n_ej=10)
    K.bloque(S(3), "Propiedades de las proporciones",
             "Si $\\dfrac{a}{b}=\\dfrac{c}{d}$, también se cumple: \\textbf{composición} $\\dfrac{a+b}{a}=\\dfrac{c+d}{c}$ y $\\dfrac{a+b}{b}=\\dfrac{c+d}{d}$; \\textbf{descomposición} $\\dfrac{a-b}{a}=\\dfrac{c-d}{c}$ y $\\dfrac{a-b}{b}=\\dfrac{c-d}{d}$; y \\textbf{composición y descomposición} $\\dfrac{a+b}{a-b}=\\dfrac{c+d}{c-d}$.",
             "", [("Dos números están en la razón $3:4$ y suman $49$.", "$\\dfrac{a+b}{3+4}=\\dfrac{49}{7}=7$: los números son $\\ro{21}$ y $\\ro{28}$.")], n_ej=6, cols=1)
    K.bloque(S(4), "Serie de razones",
             "Una \\textbf{serie de razones} es la igualdad de tres o más razones. Su propiedad básica: la suma de los antecedentes dividida por la suma de los consecuentes es igual al valor común $k$.",
             "a:b:c=x:y:z\\Leftrightarrow\\dfrac{a}{x}=\\dfrac{b}{y}=\\dfrac{c}{z}=\\dfrac{a+b+c}{x+y+z}=k",
             [("Tres números suman $60$ y están en la razón $5:3:2$.", "$k=\\dfrac{60}{10}=6$: $a=\\ro{30}$, $b=\\ro{18}$, $c=\\ro{12}$.")], n_ej=6, cols=1)
    K.bloque(S(5), "Proporcionalidad directa",
             "Dos variables son \\textbf{directamente proporcionales} si su cociente es constante: $\\dfrac{y}{x}=k$, o bien $y=k\\cdot x$. Su gráfica es una recta que pasa por el origen.",
             "y=k\\cdot x",
             [("Un litro de bebida ($1{.}000$ c.c.) tiene $500$ calorías. ¿Cuántas tienen $250$ c.c.?", "$\\dfrac{500}{1{.}000}=\\dfrac{x}{250}\\Rightarrow x=\\ro{125}$. La constante es $k=\\dfrac{1}{2}$ y la recta es $y=\\dfrac{1}{2}x$ (calorías según c.c.).")], n_ej=8, cols=1)
    K.bloque(S(6), "Proporcionalidad inversa",
             "Dos variables son \\textbf{inversamente proporcionales} si su producto es constante: $x\\cdot y=k$, o bien $y=\\dfrac{k}{x}$. Si una se multiplica por un número, la otra se divide por el mismo número. Su gráfica es una curva llamada \\textbf{hipérbola}.",
             "x\\cdot y=k",
             [("Un libro tiene $75$ páginas de $40$ líneas. Una nueva edición tiene $50$ líneas por página.", "$75\\cdot40=50\\cdot x\\Rightarrow x=\\ro{60}$ páginas.")], n_ej=8, cols=1)
    K.bloque(S(7), "Resolución de problemas", "",
             problemas=("$6$ máquinas hacen un trabajo en $10$ horas. ¿Cuánto tardan $4$ máquinas?",
                        ["Se pide el tiempo con $4$ máquinas.", "$6$ máquinas, $10$ horas; $4$ máquinas, $x$ horas.",
                         "Menos máquinas tardan más: es inversa. $6\\cdot10=4\\cdot x\\Rightarrow x=15$.",
                         "$4\\cdot15=60=6\\cdot10$ \\checkmark. Tardan \\ro{$15$ horas}."]), n_ej=6)

    # ---------------------------------------------------------------- ítems
    for d, u, v in [("B", 24, 36), ("B", 45, 30), ("M", 120, 45)]:
        g = gcd(u, v)
        K.sm(S(1), d, f"La razón ${u}:{v}$ simplificada es:", f"${u // g}:{v // g}$",
             distintos(f"${u // g}:{v // g}$", [(f"${v // g}:{u // g}$", "invierte la razón"), (f"${u - v}:{v}$" if u > v else f"${v - u}:{v}$", "usa la diferencia"),
                                               (f"${u // 2}:{v // 2}$" if u % 2 == 0 and v % 2 == 0 else f"${u // 3}:{v // 3}$", "no simplifica del todo"), (f"$1:{v - u}$", "resta los términos")]), hab="Representar")
    K.sm(S(1), "B", "En un curso hay $12$ niñas y $18$ niños. La razón entre niñas y el total es:", "$2:5$",
         [("$2:3$", "compara con los niños"), ("$3:5$", "usa los niños"), ("$12:18$", "no usa el total")], hab="Representar")
    K.sm(S(1), "M", "En una veterinaria hay $15$ mascotas entre perros y gatos, con $3$ perros más que gatos. La razón gatos:perros es:", "$2:3$",
         [("$3:2$", "invierte la razón"), ("$1:5$", "usa $3$ y $15$"), ("$6:15$", "compara con el total")], hab="Modelar")
    for d, p1, q1, p2, q2, ok in [("B", 3, 5, 21, 35, "sí"), ("B", 25, 26, 125, 135, "no"), ("M", 17, 13, 34, 26, "sí")]:
        K.sm(S(2), d, f"¿Forman proporción $\\dfrac{{{p1}}}{{{q1}}}$ y $\\dfrac{{{p2}}}{{{q2}}}$?",
             "Sí, porque los productos cruzados son iguales" if ok == "sí" else "No, porque los productos cruzados son distintos",
             [("Sí, porque ambas son fracciones propias" if ok == "sí" else "Sí, porque $125=5\\cdot25$", "criterio incorrecto"),
              ("No, porque los numeradores son distintos" if ok == "sí" else "No, porque ambas son impropias", "criterio incorrecto"),
              ("No se puede saber sin calcular decimales", "desconoce el teorema fundamental")], hab="Argumentar")
    for d, a1, b1, c1 in [("B", 3, 4, 12), ("B", 5, 8, 15), ("M", 2, 7, 10), ("M", 9, 6, 12)]:
        ok = F(Q(b1 * c1, a1))
        K.sm(S(2), d, f"Si $\\dfrac{{{a1}}}{{{b1}}}=\\dfrac{{{c1}}}{{x}}$, entonces $x$ es:", f"${ok}$",
             distintos(f"${ok}$", [(f"${F(Q(a1 * c1, b1))}$", "multiplica los términos equivocados"), (f"${b1 + c1 - a1}$", "suma y resta en vez de multiplicar"),
                                  (f"${F(Q(a1 * b1, c1))}$", "despeja mal"), (f"${b1 * c1}$", "no divide")]), hab="Resolver problemas")
    X = sp.Symbol("x")
    K.sm(S(2), "A", "El valor de $x$ en $\\dfrac{x+1}{2}=\\dfrac{5}{3}$ es:", "$\\dfrac{7}{3}$",
         [("$\\dfrac{10}{3}$", "olvida restar $1$"), ("$\\dfrac{13}{3}$", "suma $1$ en vez de restar"), ("$4$", "calcula $5-1$")], hab="Resolver problemas")
    K.sm(S(2), "A", "El valor de $x$ en $\\dfrac{x+4}{x-3}=\\dfrac{5}{2}$ es:", "$\\dfrac{23}{3}$",
         [("$-\\dfrac{23}{3}$", "error de signo al trasponer"), ("$\\dfrac{19}{3}$", "no multiplica el $4$ por $2$"), ("$\\dfrac{11}{3}$", "escribe $5(x-3)=5x-3$")], hab="Resolver problemas")
    assert sp.solve(sp.Eq(3 * (X + 1), 10), X) == [sp.Rational(7, 3)] and sp.solve(sp.Eq(2 * (X + 4), 5 * (X - 3)), X) == [sp.Rational(23, 3)]
    for d, r1, r2, sm_ in [("M", 3, 4, 49), ("M", 2, 5, 63), ("A", 7, 2, 81)]:
        k_ = Q(sm_, r1 + r2)
        ok = f"${F(r1 * k_)}$ y ${F(r2 * k_)}$"
        K.sm(S(3), d, f"Dos números están en la razón ${r1}:{r2}$ y suman ${sm_}$. Los números son:", ok,
             distintos(ok, [(f"${F(r2 * k_)}$ y ${F(r1 * k_)}$", "asigna la razón al revés"), (f"${F(Q(sm_, 2))}$ y ${F(Q(sm_, 2))}$", "reparte en partes iguales"),
                            (f"${r1 * sm_ // 10}$ y ${r2 * sm_ // 10}$", "divide por $10$"), (f"${sm_ - r1}$ y ${r1}$", "resta la razón")]), hab="Resolver problemas")
    K.sm(S(3), "A", "Si $\\dfrac{a}{b}=\\dfrac{2}{3}$, entonces $\\dfrac{a+b}{b}$ vale:", "$\\dfrac{5}{3}$",
         [("$\\dfrac{5}{2}$", "compone respecto al antecedente"), ("$\\dfrac{2}{5}$", "invierte"), ("$\\dfrac{1}{3}$", "descompone")], hab="Resolver problemas")
    K.sm(S(3), "A", "La diferencia entre dos números es $16$ y están en la razón $7:9$. El mayor es:", "$72$",
         [("$56$", "da el menor"), ("$63$", "multiplica $7\\cdot9$"), ("$18$", "usa $16+2$")], hab="Resolver problemas")
    for d, rs_, tot in [("M", (5, 3, 2), 60), ("M", (2, 3, 4), 180), ("A", (6, 5, 9), 400)]:
        k_ = Q(tot, sum(rs_))
        ok = ", ".join(F(v * k_) for v in rs_)
        K.sm(S(4), d, f"Tres cantidades están en la razón ${rs_[0]}:{rs_[1]}:{rs_[2]}$ y suman ${num(tot)}$. Las cantidades son:", f"${ok}$",
             distintos(f"${ok}$", [("$" + ", ".join(F(Q(tot, 3)) for _ in rs_) + "$", "reparte en partes iguales"),
                                  ("$" + ", ".join(F(v * k_) for v in reversed(rs_)) + "$", "asigna al revés"),
                                  ("$" + ", ".join(str(v * 10) for v in rs_) + "$", "multiplica por $10$")]), hab="Resolver problemas")
    K.sm(S(4), "A", "Si $A:B:C=4:6:5$ y $A+B+C=45$, entonces $A+B-C$ es:", "$15$",
         [("$25$", "suma todo"), ("$5$", "usa la razón sin $k$"), ("$45$", "confunde con la suma")], hab="Resolver problemas")
    dir_ = [("B", "Si $y=3x$, cuando $x=7$ el valor de $y$ es:", "$21$", [("$10$", "suma"), ("$\\dfrac{7}{3}$", "divide"), ("$4$", "resta")], "Resolver problemas"),
            ("M", "$5$ kg de pan cuestan $\\$7{.}500$. ¿Cuánto cuestan $3$ kg?", "$\\$4{.}500$", [("$\\$12{.}500$", "usa proporcionalidad inversa"), ("$\\$5{.}500$", "resta $2{.}000$"), ("$\\$2{.}500$", "divide por $3$")], "Modelar"),
            ("M", "La gráfica de una proporcionalidad directa es:", "una recta que pasa por el origen", [("una hipérbola", "confunde con la inversa"), ("una recta que no pasa por el origen", "confunde con la función afín"), ("una parábola", "confunde con la cuadrática")], "Representar"),
            ("M", "Si $a$ y $b$ son directamente proporcionales y $b=20$ cuando $a=5$, cuando $a=30$ el valor de $b$ es:", "$120$", [("$45$", "suma $25$"), ("$\\dfrac{10}{3}$", "usa proporcionalidad inversa"), ("$150$", "multiplica $5\\cdot30$")], "Resolver problemas"),
            ("A", "Un plano está a escala $1:8{.}000$. Una distancia real de $32{.}000$ cm mide en el plano:", "$4$ cm", [("$40$ cm", "error de un cero"), ("$0{,}25$ cm", "divide al revés"), ("$256{.}000$ cm", "multiplica")], "Modelar"),
            ("A", "¿Cuál tabla muestra proporcionalidad directa?", "$x:2,4,6$; $y:5,10,15$", [("$x:2,4,6$; $y:6,3,2$", "es inversa"), ("$x:2,4,6$; $y:5,7,9$", "aumenta igual, no en la misma razón"), ("$x:1,2,3$; $y:1,4,9$", "es cuadrática")], "Argumentar")]
    for d, e, ok, ds, h in dir_:
        K.sm(S(5), d, e, ok, ds, hab=h)
    inv_ = [("B", "Si $x\\cdot y=60$ y $x=4$, entonces $y$ es:", "$15$", [("$240$", "multiplica"), ("$56$", "resta"), ("$64$", "suma")], "Resolver problemas"),
            ("M", "$4$ pintores pintan una casa en $6$ días. $3$ pintores tardan:", "$8$ días", [("$4{,}5$ días", "usa proporcionalidad directa"), ("$5$ días", "resta $1$"), ("$7$ días", "suma $1$")], "Modelar"),
            ("M", "Un auto a $80$ km/h tarda $3$ h. A $120$ km/h tarda:", "$2$ h", [("$4{,}5$ h", "usa proporcionalidad directa"), ("$1{,}5$ h", "divide por $2$"), ("$40$ h", "resta las velocidades")], "Modelar"),
            ("M", "La gráfica de una proporcionalidad inversa es:", "una hipérbola", [("una recta por el origen", "confunde con la directa"), ("una recta decreciente", "confunde con la afín"), ("una parábola", "confunde con la cuadrática")], "Representar"),
            ("A", "Si $x$ e $y$ son inversamente proporcionales y $x$ se triplica, entonces $y$:", "se divide por $3$", [("se triplica", "confunde con la directa"), ("disminuye en $3$", "resta"), ("no cambia", "no reconoce la relación")], "Argumentar"),
            ("A", "Una obra la hacen $6$ obreros en $15$ días. Para terminarla en $9$ días se necesitan:", "$10$ obreros", [("$4$ obreros", "da los que faltan"), ("$3{,}6$ obreros", "usa proporcionalidad directa"), ("$12$ obreros", "suma $6$")], "Modelar")]
    for d, e, ok, ds, h in inv_:
        K.sm(S(6), d, e, ok, ds, hab=h)
    pr_ = [("M", "$6$ máquinas hacen un trabajo en $10$ h. $4$ máquinas tardan:", "$15$ h", [("$\\dfrac{20}{3}$ h", "usa proporcionalidad directa"), ("$8$ h", "resta $2$"), ("$12$ h", "suma $2$")]),
           ("M", "Un auto recorre $240$ km con $20$ litros. Para $420$ km necesita:", "$35$ litros", [("$\\dfrac{80}{7}$ litros", "usa proporcionalidad inversa"), ("$200$ litros", "resta"), ("$21$ litros", "divide por $20$")]),
           ("A", "Dos hermanos tienen $3$ y $8$ años. La razón de sus edades será $3:4$ dentro de:", "$12$ años", [("$5$ años", "resta las edades"), ("$1$ año", "prueba con el primer número"), ("$4$ años", "usa el consecuente")]),
           ("A", "La razón de las edades de un padre y su hijo es $5:3$. Si el padre tiene $60$ años, el hijo tiene:", "$36$ años", [("$100$ años", "invierte la razón"), ("$58$ años", "resta $2$"), ("$20$ años", "divide por $3$")])]
    for d, e, ok, ds in pr_:
        K.sm(S(7), d, e, ok, ds, hab="Modelar")
    vf = [(S(1), "B", "La razón $12:18$ es equivalente a $2:3$.", True, "Se simplifica por $6$."),
          (S(1), "B", "La razón $a:b$ es igual a la razón $b:a$.", False, "Al invertirla cambia el valor (salvo si $a=b$)."),
          (S(2), "B", "En $\\dfrac{a}{b}=\\dfrac{c}{d}$, los términos medios son $b$ y $c$.", True, "Los extremos son $a$ y $d$."),
          (S(2), "M", "$\\dfrac{9}{5}=\\dfrac{12}{20}$ es una proporción.", False, "$9\\cdot20=180\\ne5\\cdot12=60$. Sí lo es $\\dfrac{9}{15}=\\dfrac{12}{20}$."),
          (S(2), "M", "Si $\\dfrac{3}{4}=\\dfrac{x}{20}$, entonces $x=15$.", True, "$4x=60$."),
          (S(3), "M", "Si $\\dfrac{a}{b}=\\dfrac{c}{d}$, entonces $\\dfrac{a-b}{b}=\\dfrac{c-d}{d}$.", True, "Descomposición respecto al consecuente."),
          (S(3), "A", "Si $\\dfrac{a}{b}=\\dfrac{c}{d}$, entonces $\\dfrac{a+c}{b+d}=\\dfrac{a}{b}$.", True, "Es la propiedad de la serie de razones."),
          (S(4), "M", "Si $a:b:c=1:2:3$ y $a+b+c=60$, entonces $c=30$.", True, "$k=10$."),
          (S(4), "A", "Los ángulos de un triángulo en la razón $1:1:2$ miden $45^\\circ$, $45^\\circ$ y $90^\\circ$.", True, "$k=45^\\circ$."),
          (S(5), "B", "En una proporcionalidad directa, si $x$ se duplica, $y$ también se duplica.", True, "$y=kx$."),
          (S(5), "M", "Si dos variables aumentan a la vez, siempre son directamente proporcionales.", False, "Deben aumentar en la misma razón: $y=x+1$ aumenta pero no es proporcional."),
          (S(5), "M", "La recta $y=\\dfrac{1}{2}x$ representa una proporcionalidad directa.", True, "Pasa por el origen con $k=\\dfrac{1}{2}$."),
          (S(6), "B", "En una proporcionalidad inversa el producto $x\\cdot y$ es constante.", True, "$x\\cdot y=k$."),
          (S(6), "M", "La tabla $x:1,2,4$; $y:8,4,2$ es de proporcionalidad inversa.", True, "$x\\cdot y=8$."),
          (S(6), "A", "La gráfica de una proporcionalidad inversa pasa por el origen.", False, "Es una hipérbola; no corta los ejes."),
          (S(7), "M", "Si $3$ cuadernos cuestan $\\$2{.}400$, $5$ cuadernos cuestan $\\$4{.}000$.", True, "$\\$800$ cada uno.")]
    for sub, d, e, v, j in vf:
        K.vf(sub, d, e, v, j)
    K.tp(S(2), "B", "Relaciona cada proporción con el valor de $x$.",
         [("$\\dfrac{2}{3}=\\dfrac{x}{12}$", "$8$"), ("$\\dfrac{5}{x}=\\dfrac{10}{8}$", "$4$"), ("$\\dfrac{x}{6}=\\dfrac{3}{9}$", "$2$"), ("$\\dfrac{1}{4}=\\dfrac{3}{x}$", "$12$")], ["$6$"])
    K.tp(S(3), "M", "Relaciona cada propiedad con su nombre (si $\\dfrac{a}{b}=\\dfrac{c}{d}$).",
         [("$\\dfrac{a+b}{a}=\\dfrac{c+d}{c}$", "composición respecto al antecedente"), ("$\\dfrac{a+b}{b}=\\dfrac{c+d}{d}$", "composición respecto al consecuente"),
          ("$\\dfrac{a-b}{a}=\\dfrac{c-d}{c}$", "descomposición respecto al antecedente"), ("$\\dfrac{a+b}{a-b}=\\dfrac{c+d}{c-d}$", "composición y descomposición")],
         ["teorema fundamental"])
    K.tp(S(5), "M", "Relaciona cada ecuación con su tipo de proporcionalidad y su constante.",
         [("$y=3x$", "directa, $k=3$"), ("$x\\cdot y=12$", "inversa, $k=12$"), ("$y=\\dfrac{x}{4}$", "directa, $k=\\dfrac{1}{4}$"), ("$y=\\dfrac{6}{x}$", "inversa, $k=6$")], ["directa, $k=6$"])
    K.tp(S(6), "M", "Relaciona cada ecuación con su gráfica.",
         [("$y=2x$", "recta por el origen"), ("$y=\\dfrac{12}{x}$", "hipérbola"), ("$y=x+2$", "recta que no pasa por el origen"), ("$x\\cdot y=5$", "hipérbola de constante $5$")], ["parábola"])

    ficha = {"numero": 2, "titulo": "Razones y proporciones",
             "oa": {"numero": "8", "texto": "Mostrar que comprenden las proporciones directas e inversas:\\begin{itemize}\\item realizando tablas de valores para relaciones proporcionales;\\item graficando los valores de la tabla;\\item explicando las características de la gráfica;\\item resolviendo problemas de la vida diaria y de otras asignaturas.\\end{itemize}"},
             "objetivo": "Comprender los conceptos de razón y proporción, usar sus propiedades y resolver problemas de proporcionalidad directa e inversa.",
             "indicadores": ["Escriben razones y calculan su valor.", "Reconocen proporciones y aplican el teorema fundamental.",
                             "Usan las propiedades de las proporciones y la serie de razones.",
                             "Identifican la proporcionalidad directa ($y=kx$) y la inversa ($xy=k$) en tablas y gráficos.",
                             "Resuelven problemas de proporcionalidad en distintos contextos."],
             "definicion": "Una \\textbf{razón} compara dos cantidades por cociente; una \\textbf{proporción} es una igualdad entre dos razones.",
             "ejemplo": "$\\dfrac{3}{4}=\\dfrac{12}{16}$ porque $3\\cdot16=4\\cdot12$.", "figuras": []}
    K.escribir(ficha)
    registrar(entrada(cod, "7B", "proporcionalidad", "I", "Razones y proporciones", "OA 8",
                      "Mostrar que comprenden las proporciones directas e inversas: realizando tablas de valores para relaciones proporcionales; graficando los valores de la tabla; explicando las características de la gráfica; resolviendo problemas de la vida diaria y de otras asignaturas.",
                      "Razones, proporciones y proporcionalidad directa e inversa.", K.carpeta, subs))


if __name__ == "__main__":
    expresiones()
    razones()
