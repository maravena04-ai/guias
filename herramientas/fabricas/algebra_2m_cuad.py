"""Álgebra 2.º medio · Ecuación cuadrática (OA 4) y Función cuadrática (OA 3).

Fuente: fichas del docente (Liceo Bicentenario de Temuco). Catálogo = subtemas de la ficha.
Raíces, discriminantes, vértices y recorridos se calculan con sympy. Uso:  python3 herramientas/fabricas/algebra_2m_cuad.py"""
import os
import sys
from math import gcd

import sympy as sp

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from alg import Contenido, P, R, registrar, entrada, distintos, TX, SY, a, b, k, m, x, y  # noqa: E402
from algebra_1m import par, prod  # noqa: E402

Rt = sp.Rational


def RZ(v):
    """Número real simple (racional o p+q√r) en LaTeX."""
    v = sp.nsimplify(sp.simplify(v))
    if v.is_Rational:
        return R(v)
    return sp.latex(v).replace("\\frac", "\\dfrac").replace("- ", "-")


def raices(A, B, C):
    """Raíces reales de Ax²+Bx+C (lista ordenada, con repetición si es doble) y discriminante."""
    D = B * B - 4 * A * C
    if D < 0:
        return [], D
    if D == 0:
        return [Rt(-B, 2 * A)], D
    sq = sp.sqrt(D)
    r1, r2 = (-B - sq) / (2 * A), (-B + sq) / (2 * A)
    rs = sorted([sp.nsimplify(r1), sp.nsimplify(r2)], key=lambda t_: float(t_))
    return rs, D


def FORM(A, B, C):
    """Raíces con la fórmula, simplificadas: \\dfrac{p\\pm q\\sqrt{r}}{s}."""
    D = B * B - 4 * A * C
    sq = sp.sqrt(D)
    co, rest = sq.as_coeff_Mul()
    p_, q_, s_ = -B, int(co), 2 * A
    g = gcd(gcd(abs(p_), abs(q_)), abs(s_))
    p_, q_, s_ = p_ // g, q_ // g, s_ // g
    if s_ < 0:
        p_, s_ = -p_, -s_
    rad = f"{'' if q_ == 1 else q_}\\sqrt{{{rest.args[0]}}}"
    num_ = (f"{p_}" if p_ else "") + "\\pm " + rad
    return num_ if s_ == 1 else f"\\dfrac{{{num_}}}{{{s_}}}"


def SOLS(A, B, C):
    rs, D = raices(A, B, C)
    if D < 0:
        return "\\ro{No tiene soluciones reales}"
    if D == 0:
        return f"$\\ro{{x={R(rs[0])}}}$ (solución doble)"
    if all(r_.is_Rational for r_ in rs):
        return f"$\\ro{{x_1={R(rs[0])}}}$, $\\ro{{x_2={R(rs[1])}}}$"
    return f"$\\ro{{x={FORM(A, B, C)}}}$"


def COEF(e):
    """Coeficientes (a, b, c) de un polinomio de grado 2 en x."""
    pl = sp.Poly(sp.expand(e), x)
    cs = pl.all_coeffs()
    while len(cs) < 3:
        cs.insert(0, 0)
    return [sp.Rational(c_) for c_ in cs]


def EQ0(A, B, C):
    return P(A * x**2 + B * x + C) + "=0"


def DESDE_RAICES(r1, r2):
    L = sp.ilcm(sp.Rational(r1).q, sp.Rational(r2).q) if (sp.Rational(r1).is_Rational if hasattr(sp.Rational(r1), "is_Rational") else False) else 1
    e = sp.expand(L * (x - r1) * (x - r2))
    return P(e) + "=0"


# ====================================================================================== ECUACIÓN CUADRÁTICA
def ecuacion():
    cod = "2M-ALG-ECUAD"
    subs = ["Forma general y coeficientes", "Ecuaciones incompletas", "Resolución por factorización", "Completación de cuadrados", "Fórmula general",
            "Discriminante y naturaleza de las soluciones", "Suma y producto de las soluciones", "Ecuación a partir de sus soluciones",
            "Ecuaciones con parámetro", "Problemas de aplicación"]
    K = Contenido(cod, "contenido/algebra/2M/ecuacion_cuadratica", "Ecuación cuadrática", "Ecuación cuadrática (OA 4)",
                  "Ecuaciones incompletas, factorización, completación de cuadrados, fórmula general, discriminante y relaciones entre raíces", "OA 4")
    S = lambda k_: f"{cod}-{k_:02d}"  # noqa: E731

    # 01 forma general
    fg = ["-2x^2+3x-5=0", "3x^2=4x-1", "1-3x^2+x=0", "2=3x-4x^2", "2x(x-1)=2", "(x-2)x=3x(2x+1)", "2x-3=4x^2-5x+1", "(2-3x)^2=x+1", "(x-2)(3-2x)=3"]
    l1 = []
    for i, t_ in enumerate(fg):
        A, B, C = COEF(SY(t_))
        l1.append(("B" if i < 4 else ("M" if i < 7 else "A"), f"${TX(t_)}$", f"${EQ0(A, B, C)}$: $\\ro{{a={R(A)}}}$, $\\ro{{b={R(B)}}}$, $\\ro{{c={R(C)}}}$"))
    l1 += [("M", "¿Es $(x+1)^2=x^2+3$ una ecuación cuadrática?", "Al desarrollar queda $2x-2=0$: \\ro{no}, es de primer grado."),
           ("A", "¿Para qué valor de $k$ la ecuación $(k-3)x^2+5x-1=0$ no es cuadrática?", "Si $k-3=0$: $\\ro{k=3}$.")]
    K.seccion("Forma general y coeficientes", S(1), "representacion", "Escribe cada ecuación en la forma general $ax^2+bx+c=0$ e identifica $a$, $b$ y $c$.", l1, cols=1, cols_sol=1, hab="Representar")

    # 02 incompletas
    inc = ["x^2-x=0", "2x^2=0", "x^2-9=0", "4x^2-9=0", "x^2+2x=0", "8x^2+16x=0", "3x^2-4=28+x^2", "x^2-9x=0", "x^2-1=0", "x^2-6=10",
           "1-4x^2=-8", "x^2+x=0", "(x-5)(x+1)+5=0", "(3x-2)(3x+2)=77", "5x^2+20=0", "2x^2-18=0"]
    l2 = []
    for i, t_ in enumerate(inc):
        A, B, C = COEF(SY(t_))
        l2.append(("B" if i < 6 else ("M" if i < 12 else "A"), f"${TX(t_)}$", SOLS(A, B, C)))
    K.seccion("Ecuaciones incompletas", S(2), "practica", "Resuelve las ecuaciones cuadráticas incompletas.", l2, hab="Resolver problemas")

    # 03 factorización
    fac = ["x^2+5x+6=0", "x^2-4x+3=0", "x^2-9=0", "x^2-2x-8=0", "2x^2-8x=0", "3x^2+12x+9=0", "x^2-7x+10=0", "x^2+4x-12=0", "x^2+6x+9=0",
           "2x^2-x-6=0", "4x^2-25=0", "x^2-16x=0", "5x^2+10x=0", "x^2-x-30=0", "x^2+3x-28=0", "2x^2+7x+3=0"]
    l3 = []
    for i, t_ in enumerate(fac):
        e = SY(t_)
        A, B, C = COEF(e)
        co, fl = sp.factor_list(A * x**2 + B * x + C)
        ftx = ("" if co == 1 else R(co)) + "".join(par(f_) if e_ == 1 else f"({P(f_)})^{e_}" for f_, e_ in fl)
        l3.append(("B" if i < 6 else ("M" if i < 12 else "A"), f"${TX(t_)}$", f"${ftx}=0$; " + SOLS(A, B, C)))
    K.seccion("Resolución por factorización", S(3), "practica", "Resuelve factorizando e igualando cada factor a cero.", l3, hab="Resolver problemas")

    # 04 completación de cuadrados
    cc = [(1, 6, 5), (1, -4, -5), (1, 2, -8), (1, -10, 21), (1, 8, 7), (1, -6, 4), (1, 4, -1), (2, 8, -10), (1, -3, -4), (1, 2, 5)]
    l4 = []
    for i, (A, B, C) in enumerate(cc):
        h = Rt(B, 2 * A)
        kk = Rt(B * B, 4 * A * A) - Rt(C, A)
        pre = "" if A == 1 else f"Dividiendo por ${A}$: ${P(x**2 + Rt(B, A) * x + Rt(C, A))}=0$; "
        l4.append(("M" if i < 5 else "A", f"${EQ0(A, B, C)}$", pre + f"$({P(x + h)})^2={R(kk)}$; " + SOLS(A, B, C)))
    K.seccion("Completación de cuadrados", S(4), "practica", "Resuelve completando el cuadrado de binomio.", l4, cols=1, cols_sol=1, hab="Resolver problemas")

    # 05 fórmula general
    fgen = [(1, -8, 15), (2, -9, -1), (4, -12, 9), (1, -8, 25), (4, 12, 9), (3, -2, -1), (1, 7, 3), (3, -6, -12), (3, -10, 3), (2, -5, 2), (6, -5, 1), (6, -7, 2)]
    l5 = []
    for A, B, C in fgen:
        rs, D = raices(A, B, C)
        d_ = "B" if D >= 0 and sp.sqrt(D).is_Integer else ("M" if D >= 0 else "A")
        l5.append((d_, f"${EQ0(A, B, C)}$", f"$\\Delta={D}$; " + SOLS(A, B, C)))
    K.seccion("Fórmula general", S(5), "practica", "Resuelve usando la fórmula general $x=\\dfrac{-b\\pm\\sqrt{b^2-4ac}}{2a}$.", l5, hab="Resolver problemas")

    # 06 discriminante
    dis = ["x^2-7x+3=0", "x^2-16x+64=0", "x^2-6x+13=0", "x^2-14x+49=0", "3x^2-5x+2=0", "2x^2-x-45=0", "x^2+x+2=0", "4x^2-12x+9=0",
           "x^2-8x+25=0", "x-2x^2+7=0", "x-5+3x^2=0", "8+x^2+3x=0"]
    l6 = []
    for i, t_ in enumerate(dis):
        A, B, C = COEF(SY(t_))
        D = B * B - 4 * A * C
        txt = "dos soluciones reales distintas" if D > 0 else ("una solución real (doble)" if D == 0 else "no tiene soluciones reales")
        l6.append(("B" if i < 9 else "M", f"${TX(t_)}$", f"$\\Delta={R(D)}$: \\ro{{{txt}}}."))
    K.seccion("Discriminante y naturaleza de las soluciones", S(6), "practica", "Calcula el discriminante e indica el número de soluciones reales.", l6, hab="Argumentar")

    # 07 suma y producto
    sp_ = ["x^2-5x+6=0", "2x^2+7x+3=0", "3x^2-2x-7=0", "x^2+4x-1=0", "4x^2-8x+5=0", "5x^2+3x-2=0", "3x^2-5x-2=0", "3x^2+5x+2=0", "3x^2-5x-1=7(x-3)"]
    l7 = []
    for i, t_ in enumerate(sp_):
        A, B, C = COEF(SY(t_))
        l7.append(("B" if i < 3 else ("M" if i < 7 else "A"), f"${TX(t_)}$", f"$x_1+x_2=\\ro{{{R(-B / A)}}}$; $x_1\\cdot x_2=\\ro{{{R(C / A)}}}$"))
    l7 += [("A", "$2ax^2-bx+a^2b^2=0$", "$x_1+x_2=\\ro{\\dfrac{b}{2a}}$; $x_1\\cdot x_2=\\ro{\\dfrac{ab^2}{2}}$"),
           ("A", "$(a-x)^2+(b-x)^2=0$", "$2x^2-2(a+b)x+a^2+b^2=0$: $x_1+x_2=\\ro{a+b}$; $x_1\\cdot x_2=\\ro{\\dfrac{a^2+b^2}{2}}$")]
    K.seccion("Suma y producto de las soluciones", S(7), "practica", "Determina la suma y el producto de las soluciones sin resolver la ecuación.", l7, hab="Resolver problemas")

    # 08 desde raíces
    rr = [(2, 5), (-3, 7), (-2, -6), (4, -1), (Rt(1, 2), 3), (-5, Rt(1, 2)), (sp.sqrt(3), -sp.sqrt(3)), (0, 7), (-1, 4), (Rt(2, 3), Rt(5, 3)),
          (-7, 3), (2, Rt(1, 3)), (3, Rt(-1, 3)), (-1, 9), (Rt(3, 2), Rt(-5, 2)), (-3, Rt(-1, 2)), (2, -2), (6, -6)]
    l8 = []
    for r1, r2 in rr:
        r1s, r2s = sp.sympify(r1), sp.sympify(r2)
        if r1s.is_Rational and r2s.is_Rational:
            e = sp.expand((r1s.q * x - r1s.p) * (r2s.q * x - r2s.p))
            L = r1s.q * r2s.q
        else:
            e, L = sp.expand((x - r1s) * (x - r2s)), 1
        if sp.Poly(e, x).LC() < 0:
            e = -e
        d_ = "B" if L == 1 and sp.sympify(r1).is_Integer else ("M" if sp.sympify(r1).is_Rational else "A")
        l8.append((d_, f"$x_1={RZ(r1)}$, $x_2={RZ(r2)}$", f"$\\ro{{{P(e)}=0}}$"))
    l8 += [("A", "$x_1=a+b$, $x_2=a-b$", "$\\ro{x^2-2ax+a^2-b^2=0}$")]
    K.seccion("Ecuación a partir de sus soluciones", S(8), "practica", "Determina una ecuación cuadrática (con coeficientes enteros) cuyas soluciones sean las indicadas.", l8, hab="Resolver problemas")

    # 09 parámetro
    l9 = [("M", "En $x^2-4x+c=0$ una solución es $2$. ¿Cuánto vale $c$?", "$4-8+c=0$: $\\ro{c=4}$."),
          ("M", "En $x^2+bx+6=0$ una solución es $-3$. ¿Cuánto vale $b$?", "$9-3b+6=0$: $\\ro{b=5}$."),
          ("M", "En $x^2+2x+c=0$ una solución es $-1$. ¿Cuánto vale $c$?", "$1-2+c=0$: $\\ro{c=1}$."),
          ("M", "En $x^2+bx+10=0$ una solución es $5$. ¿Cuánto vale $b$?", "$25+5b+10=0$: $\\ro{b=-7}$."),
          ("M", "En $x^2-6x+c=0$ una solución es $2$. ¿Cuánto vale $c$?", "$4-12+c=0$: $\\ro{c=8}$."),
          ("M", "En $x^2+bx+8=0$ una solución es $-4$. ¿Cuánto vale $b$?", "$16-4b+8=0$: $\\ro{b=6}$."),
          ("A", "Determina $k$ para que $3x^2+4x=k-5$ tenga a) dos soluciones reales distintas; b) dos reales iguales; c) ninguna real.",
           "$\\Delta=12k-44$: a) $\\ro{k>\\dfrac{11}{3}}$; b) $\\ro{k=\\dfrac{11}{3}}$; c) $\\ro{k<\\dfrac{11}{3}}$."),
          ("A", "Determina $k$ para que $x^2-5x+k=0$ tenga raíces reales e iguales.", "$25-4k=0$: $\\ro{k=\\dfrac{25}{4}}$."),
          ("A", "Determina $k$ para que $3x^2+8x+k=0$ tenga raíces reales e iguales.", "$64-12k=0$: $\\ro{k=\\dfrac{16}{3}}$."),
          ("A", "Determina $k$ para que $2x^2-6x+k=0$ tenga raíces reales e iguales.", "$36-8k=0$: $\\ro{k=\\dfrac{9}{2}}$."),
          ("A", "Determina $k$ para que $25x^2+kx+1=0$ tenga raíces reales e iguales.", "$k^2-100=0$: $\\ro{k=\\pm10}$."),
          ("M", "Determina $k$ para que las raíces de $x^2-kx+36=0$ sean iguales.", "$k^2-144=0$: $\\ro{k=\\pm12}$."),
          ("M", "Determina $k$ para que las raíces de $x^2-6x+k=0$ sean iguales.", "$36-4k=0$: $\\ro{k=9}$."),
          ("A", "¿Cuánto debe valer $m$ para que la suma de las raíces de $2x^2+(m-3)x+4=0$ sea $6$?", "$-\\dfrac{m-3}{2}=6$: $\\ro{m=-9}$."),
          ("A", "¿Cuánto debe valer $m$ para que la suma de las raíces de $3x^2+(2m+1)x-2=0$ sea $-7$?", "$-\\dfrac{2m+1}{3}=-7$: $\\ro{m=10}$."),
          ("A", "Determina $k$ en $kx^2+5x-6=0$ para que no tenga soluciones reales.", "$25+24k<0$: $\\ro{k<-\\dfrac{25}{24}}$."),
          ("A", "Determina $k$ en $2x^2+x-(k+3)=0$ para que las soluciones sean reales e iguales.", "$1+8(k+3)=0$: $\\ro{k=-\\dfrac{25}{8}}$."),
          ("A", "¿Para qué valores de $m$ las raíces de $3x^2+(2m+1)x-2=0$ son reales y distintas?", "$\\Delta=(2m+1)^2+24>0$ siempre: \\ro{para todo $m$ real}."),
          ("A", "Determina $a$ en $2x^2-(a+3)x-5=0$ para que la suma de las soluciones sea $8$.", "$\\dfrac{a+3}{2}=8$: $\\ro{a=13}$."),
          ("A", "Determina $p$ en $3x^2-3x+(2p+4)=0$ para que el producto de las soluciones sea $6$.", "$\\dfrac{2p+4}{3}=6$: $\\ro{p=7}$.")]
    K.seccion("Ecuaciones con parámetro", S(9), "numero_que_falta", "Determina el valor del parámetro que cumple la condición.", l9, cols=1, cols_sol=1, hab="Resolver problemas")

    # 10 problemas
    l10 = [("M", "El producto de dos números naturales consecutivos es $132$. ¿Cuáles son?", "$x(x+1)=132$: $\\ro{11}$ y $\\ro{12}$."),
           ("M", "Un rectángulo tiene un largo $3$ cm mayor que su ancho y un área de $40$ cm$^2$. ¿Cuáles son sus dimensiones?", "$x(x+3)=40$: \\ro{$5$ cm por $8$ cm}."),
           ("M", "La suma de un número y su cuadrado es $56$. ¿Qué números cumplen esto?", "$x^2+x-56=0$: $\\ro{7}$ o $\\ro{-8}$."),
           ("A", "Se lanza una pelota hacia arriba y su altura es $h(t)=-5t^2+20t$ (metros, segundos). ¿Cuándo vuelve al suelo?", "$-5t(t-4)=0$: a los $\\ro{4}$ segundos."),
           ("A", "Un terreno cuadrado se amplía $2$ m por lado y su área pasa a ser $81$ m$^2$. ¿Cuánto medía el lado?", "$(x+2)^2=81$: $\\ro{7}$ m."),
           ("A", "Los catetos de un triángulo rectángulo miden $x$ y $x+7$, y la hipotenusa $13$. Halla $x$.", "$x^2+(x+7)^2=169\\Rightarrow x^2+7x-60=0$: $\\ro{x=5}$."),
           ("A", "Un marco de ancho uniforme $x$ rodea una foto de $10\\times6$ cm; el área total es $96$ cm$^2$. Halla $x$.", "$(10+2x)(6+2x)=96\\Rightarrow x^2+8x-9=0$: $\\ro{x=1}$ cm."),
           ("A", "En una reunión todos se saludan de mano una vez y hay $45$ saludos. ¿Cuántas personas hay?", "$\\dfrac{n(n-1)}{2}=45$: $\\ro{10}$ personas.")]
    K.seccion("Problemas de aplicación", S(10), "problema_rutinario", "Plantea una ecuación cuadrática, resuélvela y responde. Descarta las soluciones que no tengan sentido en el contexto.", l10, cols=1, cols_sol=1, hab="Modelar")
    err = [("M", "Rocío resolvió $x^2=9$ y escribió $x=3$.", "Faltó la solución negativa: $\\ro{x=\\pm3}$."),
           ("M", "Andrés resolvió $x^2-7x=0$ dividiendo por $x$ y obtuvo $x=7$.", "Al dividir perdió $\\ro{x=0}$; se debe factorizar: $x(x-7)=0$."),
           ("A", "Paula resolvió $(x-2)(x+3)=6$ con $x-2=6$ o $x+3=6$.", "Solo vale si el producto es $0$: $x^2+x-12=0$, $\\ro{x=3}$ o $\\ro{x=-4}$."),
           ("A", "Nicolás usó la fórmula en $2x^2-4x-6=0$ y escribió $x=\\dfrac{-4\\pm8}{4}$.", "Es $-b=4$: $x=\\dfrac{4\\pm8}{4}$, $\\ro{x=3}$ o $\\ro{x=-1}$.")]
    K.seccion("Detecta y corrige el error", S(10), "detecta_el_error", "Encuentra el error y corrígelo.", err, cols=1, cols_sol=1, hab="Argumentar")

    # teoría
    K.bloque(S(1), "Forma general y coeficientes", "Una \\textbf{ecuación cuadrática} es de la forma $ax^2+bx+c=0$, con $a$, $b$ y $c$ reales y $a\\ne0$. Tiene a lo más dos soluciones reales. Para identificar los coeficientes se desarrollan los productos y se reúnen todos los términos en un lado.",
             "ax^2+bx+c=0,\\quad a\\ne0", [("$3x^2=4x-1$", "$3x^2-4x+1=0$: $a=\\ro{3}$, $b=\\ro{-4}$, $c=\\ro{1}$.")], n_ej=6, cols=1)
    K.bloque(S(2), "Ecuaciones incompletas", "Una ecuación cuadrática es \\textbf{incompleta} si $b=0$ o $c=0$. Si $b=0$ ($ax^2+c=0$), se despeja $x^2$ y se extrae raíz; si $c=0$ ($ax^2+bx=0$), se factoriza por $x$; si $b=c=0$, la única solución es $x=0$.",
             "", [("$2x^2-18=0$", "$x^2=9$: $\\ro{x=\\pm3}$."), ("$5x^2+20=0$", "$x^2=-4$: \\ro{no tiene solución real}."), ("$x^2-7x=0$", "$x(x-7)=0$: $\\ro{x=0}$ o $\\ro{x=7}$.")], n_ej=8)
    K.bloque(S(3), "Resolución por factorización", "Se factoriza el trinomio y se iguala cada factor a cero, usando que si $p\\cdot q=0$, entonces $p=0$ o $q=0$.",
             "", [("$x^2-5x+6=0$", "$(x-2)(x-3)=0$: $\\ro{x=2}$ o $\\ro{x=3}$."), ("$2x^2+7x+3=0$", "$(2x+1)(x+3)=0$: $\\ro{x=-\\dfrac{1}{2}}$ o $\\ro{x=-3}$.")], n_ej=8)
    K.bloque(S(4), "Completación de cuadrados", "Se deja $x^2+\\dfrac{b}{a}x$ en un lado y se suma el cuadrado de la mitad del coeficiente de $x$ en ambos lados, para formar un cuadrado de binomio.",
             "x^2+px=\\left(x+\\dfrac{p}{2}\\right)^2-\\dfrac{p^2}{4}", [("$x^2+6x+5=0$", "$(x+3)^2-9+5=0\\Rightarrow(x+3)^2=4\\Rightarrow x+3=\\pm2$: $\\ro{x=-1}$ o $\\ro{x=-5}$.")], n_ej=5, cols=1)
    K.bloque(S(5), "Fórmula general", "Toda ecuación $ax^2+bx+c=0$ se puede resolver con la fórmula general, que se obtiene completando el cuadrado.",
             "x=\\dfrac{-b\\pm\\sqrt{b^2-4ac}}{2a}", [("$2x^2-4x-6=0$", "$x=\\dfrac{4\\pm\\sqrt{16+48}}{4}=\\dfrac{4\\pm8}{4}$: $\\ro{x=3}$ o $\\ro{x=-1}$."),
                                                    ("$x^2-6x+9=0$", "$x=\\dfrac{6\\pm\\sqrt{0}}{2}$: $\\ro{x=3}$ (doble).")], n_ej=8)
    K.bloque(S(6), "Discriminante y naturaleza de las soluciones", "El \\textbf{discriminante} $\\Delta=b^2-4ac$ indica cuántas soluciones reales tiene la ecuación, sin resolverla.",
             "\\Delta>0:\\ \\text{dos reales distintas};\\quad \\Delta=0:\\ \\text{una real (doble)};\\quad \\Delta<0:\\ \\text{ninguna real}",
             [("$x^2-6x+13=0$", "$\\Delta=36-52=-16<0$: \\ro{no tiene soluciones reales}.")], n_ej=8)
    K.bloque(S(7), "Suma y producto de las soluciones", "Si $x_1$ y $x_2$ son las soluciones de $ax^2+bx+c=0$, su suma y su producto se obtienen directamente de los coeficientes.",
             "x_1+x_2=-\\dfrac{b}{a};\\qquad x_1\\cdot x_2=\\dfrac{c}{a}", [("$2x^2+5x-3=0$", "$x_1+x_2=\\ro{-\\dfrac{5}{2}}$; $x_1\\cdot x_2=\\ro{-\\dfrac{3}{2}}$.")], n_ej=6)
    K.bloque(S(8), "Ecuación a partir de sus soluciones", "Si las soluciones son $x_1$ y $x_2$, una ecuación que las tiene es $(x-x_1)(x-x_2)=0$, es decir:",
             "x^2-(x_1+x_2)x+x_1x_2=0", [("$x_1=2$, $x_2=5$", "$(x-2)(x-5)=0$: $\\ro{x^2-7x+10=0}$."), ("$x_1=-3$, $x_2=4$", "$(x+3)(x-4)=0$: $\\ro{x^2-x-12=0}$.")], n_ej=8)
    K.bloque(S(9), "Ecuaciones con parámetro", "Si un coeficiente depende de un parámetro, se usa la condición pedida: reemplazar una solución conocida, imponer una condición al discriminante o a la suma o producto de las soluciones.",
             "", [("En $x^2+bx+6=0$ una solución es $-3$", "$9-3b+6=0$: $\\ro{b=5}$."), ("$x^2-6x+k=0$ con raíces iguales", "$\\Delta=36-4k=0$: $\\ro{k=9}$.")], n_ej=6, cols=1)
    K.bloque(S(10), "Problemas de aplicación", "Para resolver un problema: define la incógnita, plantea la ecuación, resuélvela y verifica qué soluciones tienen sentido en el contexto (por ejemplo, una longitud no puede ser negativa).",
             "", problemas=("Un rectángulo tiene un largo $3$ cm mayor que su ancho y un área de $40$ cm$^2$. ¿Cuáles son sus dimensiones?",
                            ["Sea $x$ el ancho; el largo es $x+3$.", "$x(x+3)=40\\Rightarrow x^2+3x-40=0$.", "$(x+8)(x-5)=0$: $x=5$ o $x=-8$.", "Se descarta $-8$: mide $5$ cm por $8$ cm."]), n_ej=4)

    # ítems
    def sm_sol(sub, d_, A, B, C, h="Resolver problemas"):
        rs, D = raices(A, B, C)
        assert len(rs) == 2 and all(r_.is_Rational for r_ in rs)
        r1, r2 = rs
        ok = f"$x={R(r1)}$ o $x={R(r2)}$"
        cands = [(f"$x={R(-r1)}$ o $x={R(-r2)}$", "cambia los signos de las raíces"), (f"$x={R(r1)}$", "pierde una solución"),
                 (f"$x={R(r1 * A)}$ o $x={R(r2 * A)}$", "olvida dividir por $a$"), (f"$x={R(r1 + 1)}$ o $x={R(r2 - 1)}$", "error de cálculo"), (f"$x={R(r2)}$", "pierde una solución")]
        K.sm(sub, d_, f"Las soluciones de ${EQ0(A, B, C)}$ son:", ok, distintos(ok, cands), hab=h)
    K.sm(S(1), "B", "En $3x^2=4x-1$, escrita como $ax^2+bx+c=0$, los coeficientes son:", "$a=3$, $b=-4$, $c=1$", [("$a=3$, $b=4$, $c=-1$", "no cambia signos al trasponer"), ("$a=3$, $b=-4$, $c=-1$", "cambia solo un signo"), ("$a=-4$, $b=3$, $c=1$", "intercambia")], hab="Representar")
    K.sm(S(1), "M", "¿Cuál de las siguientes es una ecuación cuadrática?", "$x(x-2)=5$", [("$(x+1)^2=x^2+3$", "se anula $x^2$"), ("$2x+3=0$", "es lineal"), ("$x^3-x=0$", "es cúbica")], hab="Argumentar")
    K.sm(S(1), "A", "En $(2-3x)^2=x+1$, el coeficiente $b$ de la forma general es:", "$-13$", [("$-12$", "olvida el $-x$"), ("$-11$", "suma $x$"), ("$13$", "error de signo")], hab="Resolver problemas")
    K.sm(S(2), "B", "Las soluciones de $x^2-9=0$ son:", "$x=3$ o $x=-3$", [("$x=3$", "olvida la negativa"), ("$x=9$ o $x=-9$", "no extrae raíz"), ("$x=0$ o $x=9$", "factoriza mal")], hab="Resolver problemas")
    K.sm(S(2), "B", "Las soluciones de $x^2-7x=0$ son:", "$x=0$ o $x=7$", [("$x=7$", "divide por $x$"), ("$x=0$ o $x=-7$", "error de signo"), ("$x=\\pm\\sqrt{7}$", "trata como $ax^2+c$")], hab="Resolver problemas")
    K.sm(S(2), "M", "La ecuación $5x^2+20=0$:", "no tiene soluciones reales", [("tiene soluciones $x=\\pm2$", "ignora el signo"), ("tiene solución $x=-4$", "no extrae raíz"), ("tiene solución $x=0$", "confunde")], hab="Argumentar")
    K.sm(S(2), "A", "Las soluciones de $(3x-2)(3x+2)=77$ son:", "$x=3$ o $x=-3$", [("$x=\\dfrac{2}{3}$ o $x=-\\dfrac{2}{3}$", "iguala a cero"), ("$x=9$ o $x=-9$", "no extrae raíz"), ("$x=\\dfrac{\\sqrt{77}}{3}$", "olvida el $-4$")], hab="Resolver problemas")
    for (A, B, C), d_ in [((1, 5, 6), "B"), ((1, -2, -8), "B"), ((1, 4, -12), "M"), ((2, -1, -6), "M"), ((3, 12, 9), "A")]:
        sm_sol(S(3), d_, A, B, C)
    K.sm(S(4), "M", "Al completar cuadrados en $x^2+6x+5=0$ se obtiene:", "$(x+3)^2=4$", [("$(x+3)^2=-4$", "no despeja bien"), ("$(x+6)^2=31$", "no divide por $2$"), ("$(x+3)^2=14$", "suma en vez de restar")], hab="Resolver problemas")
    K.sm(S(4), "M", "¿Qué número se suma a $x^2-10x$ para obtener un cuadrado de binomio?", "$25$", [("$100$", "eleva $10$"), ("$5$", "no eleva"), ("$-25$", "error de signo")], hab="Resolver problemas")
    K.sm(S(4), "A", "Las soluciones de $x^2-6x+4=0$ son:", "$x=3\\pm\\sqrt{5}$", [("$x=3\\pm\\sqrt{13}$", "suma $9+4$"), ("$x=-3\\pm\\sqrt{5}$", "error de signo"), ("$x=6\\pm\\sqrt{5}$", "no divide por $2$")], hab="Resolver problemas")
    for (A, B, C), d_ in [((1, -8, 15), "B"), ((2, -4, -6), "M"), ((3, -10, 3), "M"), ((6, -5, 1), "A")]:
        sm_sol(S(5), d_, A, B, C)
    K.sm(S(5), "A", "Las soluciones de $x^2+7x+3=0$ son:", "$x=\\dfrac{-7\\pm\\sqrt{37}}{2}$", [("$x=\\dfrac{7\\pm\\sqrt{37}}{2}$", "no cambia el signo de $b$"), ("$x=\\dfrac{-7\\pm\\sqrt{61}}{2}$", "suma $4ac$"), ("$x=-7\\pm\\sqrt{37}$", "no divide por $2a$")], hab="Resolver problemas")
    K.sm(S(6), "B", "El discriminante de $x^2-7x+3=0$ es:", "$37$", [("$61$", "suma $4ac$"), ("$-37$", "error de signo"), ("$43$", "calcula $4ac$ como $6$")], hab="Resolver problemas")
    K.sm(S(6), "M", "La ecuación $4x^2-12x+9=0$ tiene:", "una solución real (doble)", [("dos soluciones reales distintas", "calcula mal $\\Delta$"), ("ninguna solución real", "error de signo"), ("infinitas soluciones", "confunde")], hab="Argumentar")
    K.sm(S(6), "M", "La ecuación $x^2+x+2=0$ tiene:", "ninguna solución real", [("dos soluciones reales distintas", "suma $4ac$"), ("una solución real", "confunde"), ("la solución $x=-2$", "no verifica")], hab="Argumentar")
    K.sm(S(6), "A", "Si el discriminante de una ecuación es $0$, su gráfica asociada $y=ax^2+bx+c$:", "toca al eje $X$ en un punto", [("corta al eje $X$ en dos puntos", "$\\Delta>0$"), ("no corta al eje $X$", "$\\Delta<0$"), ("pasa por el origen", "corresponde a $c=0$")], hab="Representar")
    K.sm(S(7), "B", "La suma de las soluciones de $x^2-5x+6=0$ es:", "$5$", [("$-5$", "olvida el signo de $-\\tfrac{b}{a}$"), ("$6$", "usa el producto"), ("$1$", "resta raíces")], hab="Resolver problemas")
    K.sm(S(7), "M", "El producto de las soluciones de $3x^2+5x+2=0$ es:", "$\\dfrac{2}{3}$", [("$-\\dfrac{5}{3}$", "calcula la suma"), ("$2$", "olvida dividir por $a$"), ("$\\dfrac{3}{2}$", "invierte")], hab="Resolver problemas")
    K.sm(S(7), "M", "La suma de las soluciones de $3x^2-5x-2=0$ es:", "$\\dfrac{5}{3}$", [("$-\\dfrac{5}{3}$", "olvida el signo"), ("$-\\dfrac{2}{3}$", "calcula el producto"), ("$5$", "olvida dividir")], hab="Resolver problemas")
    K.sm(S(7), "A", "La suma de las raíces de $3x^2-5x-1=7(x-3)$ es:", "$4$", [("$\\dfrac{5}{3}$", "no reordena la ecuación"), ("$-4$", "error de signo"), ("$\\dfrac{20}{3}$", "da el producto")], hab="Resolver problemas")
    K.sm(S(8), "B", "Una ecuación con soluciones $2$ y $5$ es:", "$x^2-7x+10=0$", [("$x^2+7x+10=0$", "error de signo en la suma"), ("$x^2-7x-10=0$", "error de signo en el producto"), ("$x^2-10x+7=0$", "intercambia")], hab="Resolver problemas")
    K.sm(S(8), "M", "Una ecuación con soluciones $-3$ y $4$ es:", "$x^2-x-12=0$", [("$x^2+x-12=0$", "error de signo en la suma"), ("$x^2-x+12=0$", "error de signo en el producto"), ("$x^2-7x-12=0$", "resta mal")], hab="Resolver problemas")
    K.sm(S(8), "A", "Una ecuación con coeficientes enteros y soluciones $\\dfrac{1}{2}$ y $3$ es:", "$2x^2-7x+3=0$", [("$x^2-\\dfrac{7}{2}x+\\dfrac{3}{2}=0$", "no son enteros"), ("$2x^2+7x+3=0$", "error de signo"), ("$2x^2-5x+3=0$", "suma mal")], hab="Resolver problemas")
    K.sm(S(9), "M", "En $x^2+bx+6=0$ una solución es $-3$. Entonces $b$ es:", "$5$", [("$-5$", "error de signo"), ("$1$", "resta mal"), ("$-1$", "error de signo y de cálculo")], hab="Resolver problemas")
    K.sm(S(9), "M", "¿Para qué valor de $k$ la ecuación $x^2-6x+k=0$ tiene raíces iguales?", "$9$", [("$36$", "olvida dividir por $4$"), ("$3$", "no eleva"), ("$-9$", "error de signo")], hab="Resolver problemas")
    K.sm(S(9), "A", "Los valores de $k$ para que $x^2-kx+36=0$ tenga raíces iguales son:", "$k=\\pm12$", [("$k=12$", "olvida el negativo"), ("$k=\\pm6$", "no multiplica por $2$"), ("$k=144$", "no extrae raíz")], hab="Resolver problemas")
    K.sm(S(9), "A", "Para que $2x^2-(a+3)x-5=0$ tenga suma de soluciones $8$, $a$ debe ser:", "$13$", [("$5$", "olvida dividir por $a$"), ("$-19$", "error de signo"), ("$11$", "resta mal")], hab="Resolver problemas")
    K.sm(S(10), "M", "El producto de dos naturales consecutivos es $132$. El menor es:", "$11$", [("$12$", "da el mayor"), ("$66$", "divide por $2$"), ("$-12$", "no descarta la negativa")], hab="Modelar")
    K.sm(S(10), "M", "Un rectángulo tiene largo $3$ cm mayor que su ancho y área $40$ cm$^2$. Su ancho es:", "$5$ cm", [("$8$ cm", "da el largo"), ("$-8$ cm", "no descarta la negativa"), ("$\\sqrt{40}$ cm", "trata como cuadrado")], hab="Modelar")
    K.sm(S(10), "A", "Una pelota sigue $h(t)=-5t^2+20t$. ¿Cuándo vuelve al suelo?", "a los $4$ s", [("a los $2$ s", "da el instante de la altura máxima"), ("a los $20$ s", "toma el coeficiente"), ("a los $0$ s", "solo el lanzamiento")], hab="Modelar")
    K.sm(S(10), "A", "La ecuación que modela «la suma de un número y su cuadrado es $56$» es:", "$x^2+x-56=0$", [("$2x=56$", "duplica"), ("$x^2=56$", "olvida el número"), ("$(x+x)^2=56$", "eleva la suma")], hab="Modelar")
    vf = [(S(1), "B", "En una ecuación cuadrática, $a$ puede ser $0$.", False, "Si $a=0$ no es cuadrática."), (S(1), "M", "$(x+1)^2=x^2+3$ es una ecuación cuadrática.", False, "Se reduce a $2x-2=0$."),
          (S(2), "B", "La ecuación $x^2=16$ tiene dos soluciones.", True, "$x=\\pm4$."), (S(2), "M", "La ecuación $x^2+4=0$ tiene soluciones reales.", False, "$x^2=-4$."),
          (S(2), "M", "Al resolver $x^2=5x$ se puede dividir por $x$ sin perder soluciones.", False, "Se pierde $x=0$."),
          (S(3), "B", "Si $(x-2)(x+3)=0$, entonces $x=2$ o $x=-3$.", True, "Cada factor igual a cero."),
          (S(3), "M", "Si $(x-1)(x-2)=6$, entonces $x-1=6$ o $x-2=6$.", False, "La propiedad solo vale si el producto es $0$."),
          (S(4), "M", "$x^2+8x=(x+4)^2-16$.", True, "Completación de cuadrados."), (S(5), "M", "Las soluciones de $x^2-8x+15=0$ son $3$ y $5$.", True, "$(x-3)(x-5)=0$."),
          (S(6), "B", "Si $\\Delta<0$, la ecuación no tiene soluciones reales.", True, "No existe la raíz real."), (S(6), "M", "La ecuación $x^2-14x+49=0$ tiene dos soluciones distintas.", False, "$\\Delta=0$: solución doble."),
          (S(7), "M", "En $2x^2+7x+3=0$ el producto de las soluciones es $\\dfrac{3}{2}$.", True, "$\\dfrac{c}{a}=\\dfrac{3}{2}$."), (S(7), "A", "En $x^2+4x-1=0$ la suma de las soluciones es $4$.", False, "Es $-4$."),
          (S(8), "M", "Una ecuación con soluciones $6$ y $-6$ es $x^2-36=0$.", True, "$(x-6)(x+6)$."), (S(9), "A", "Para $k=\\dfrac{25}{4}$, $x^2-5x+k=0$ tiene raíces iguales.", True, "$\\Delta=25-25=0$."),
          (S(10), "M", "En un problema de áreas se pueden aceptar soluciones negativas.", False, "Una longitud es positiva.")]
    for sub, d_, e, v, j in vf:
        K.vf(sub, d_, e, v, j)
    K.tp(S(6), "M", "Relaciona cada discriminante con el número de soluciones reales.", [("$\\Delta=25$", "dos soluciones distintas"), ("$\\Delta=0$", "una solución doble"), ("$\\Delta=-4$", "ninguna solución real")], ["tres soluciones"])
    K.tp(S(3), "B", "Relaciona cada ecuación con sus soluciones.", [("$x^2-5x+6=0$", "$2$ y $3$"), ("$x^2+5x+6=0$", "$-2$ y $-3$"), ("$x^2-x-6=0$", "$3$ y $-2$"), ("$x^2+x-6=0$", "$-3$ y $2$")], ["$6$ y $-1$"])
    K.tp(S(2), "B", "Relaciona cada ecuación incompleta con sus soluciones.", [("$x^2-4=0$", "$\\pm2$"), ("$x^2-4x=0$", "$0$ y $4$"), ("$4x^2=0$", "$0$"), ("$x^2+4=0$", "sin solución real")], ["$\\pm4$"])
    K.tp(S(7), "M", "Relaciona cada ecuación con la suma de sus soluciones.", [("$x^2-3x+1=0$", "$3$"), ("$2x^2+6x-1=0$", "$-3$"), ("$x^2-x-5=0$", "$1$"), ("$3x^2-2x=0$", "$\\dfrac{2}{3}$")], ["$-1$"])

    ficha = {"numero": 1, "titulo": "Ecuación cuadrática",
             "oa": {"numero": "4", "texto": "Resolver, de manera concreta, pictórica y simbólica, o usando herramientas tecnológicas, ecuaciones cuadráticas de la forma:\\begin{itemize}\\item $ax^2=b$;\\item $(ax+b)^2=c$;\\item $ax^2+bx=0$;\\item $ax^2+bx=c$ ($a$, $b$, $c$ son números racionales, $a\\ne0$).\\end{itemize}"},
             "objetivo": "Resolver ecuaciones cuadráticas por factorización, completación de cuadrados y fórmula general, y aplicarlas en la resolución de problemas.",
             "indicadores": ["Escriben ecuaciones cuadráticas en forma general.", "Resuelven ecuaciones incompletas.", "Resuelven ecuaciones por factorización, completación de cuadrados y fórmula general.",
                             "Determinan la naturaleza de las soluciones con el discriminante.", "Relacionan coeficientes con la suma y el producto de las soluciones.", "Modelan problemas con ecuaciones cuadráticas."],
             "definicion": "Una \\textbf{ecuación cuadrática} es de la forma $ax^2+bx+c=0$, con $a$, $b$ y $c$ reales y $a\\ne0$.",
             "ejemplo": "$x^2-5x+6=0$ tiene soluciones $x=2$ y $x=3$.", "figuras": []}
    K.escribir(ficha)
    registrar(entrada(cod, "2M", "ecuacion_y_funcion_cuadratica", "I", "Ecuación cuadrática", "OA 4",
                      "Resolver, de manera concreta, pictórica y simbólica, o usando herramientas tecnológicas, ecuaciones cuadráticas de la forma: ax²=b; (ax+b)²=c; ax²+bx=0; ax²+bx=c (a, b, c son números racionales, a≠0).",
                      "Resolución de ecuaciones cuadráticas.", K.carpeta, subs))



# ====================================================================================== FUNCIÓN CUADRÁTICA
def PTO(u, v):
    fr = not (sp.sympify(u).is_Integer and sp.sympify(v).is_Integer)
    return ("\\left(" if fr else "(") + f"{RZ(u)},{RZ(v)}" + ("\\right)" if fr else ")")


def F(A, B, C, nom="f"):
    return f"{nom}(x)={P(A * x**2 + B * x + C)}"


def VERT(A, B, C):
    h = Rt(-B, 2 * A)
    return h, A * h**2 + B * h + C


def REC(A, B, C):
    h, kk = VERT(A, B, C)
    return f"\\left[{R(kk)},\\,+\\infty\\right[" if A > 0 else f"\\left]-\\infty,\\,{R(kk)}\\right]"


def CANON(A, B, C):
    h, kk = VERT(A, B, C)
    pre = "" if A == 1 else ("-" if A == -1 else R(A))
    cuad = "x^2" if h == 0 else f"({P(x - h)})^2"
    tail = "" if kk == 0 else ("+" if kk > 0 else "-") + R(abs(kk))
    return f"{pre}{cuad}{tail}"


def funcion():
    cod = "2M-ALG-FCUAD"
    subs = ["Función cuadrática y concavidad", "Intersección con el eje Y", "Intersecciones con el eje X", "Discriminante y gráfica", "Vértice",
            "Eje de simetría", "Valor máximo o mínimo", "Dominio y recorrido", "Dilatación y contracción", "Forma canónica", "Análisis completo y aplicaciones"]
    K = Contenido(cod, "contenido/algebra/2M/funcion_cuadratica", "Función cuadrática", "Función cuadrática (OA 3)",
                  "Concavidad, intersecciones con los ejes, discriminante, vértice, eje de simetría, máximo o mínimo, recorrido y forma canónica", "OA 3")
    S = lambda k_: f"{cod}-{k_:02d}"  # noqa: E731
    fs = [(1, -8, 5), (-3, 6, -2), (1, 0, -1), (-1, -3, 5), (1, 3, -4), (-1, -3, 4), (1, -2, 5), (1, -3, -4), (1, -4, 1), (-2, 4, 1),
          (1, 6, 5), (2, 8, 10), (-4, 0, 10), (3, -6, 9), (1, -2, 8), (-1, 2, 8), (2, -4, -6), (-1, 0, 9), (1, 4, 4), (Rt(1, 2), -2, 0)]

    def dd(A, B, C):
        h, kk = VERT(A, B, C)
        return "B" if h.q == 1 and abs(A) == 1 else ("M" if h.q == 1 else "A")
    l1 = [("B", f"${F(A, B, C)}$", f"$a={R(A)}{'>' if A > 0 else '<'}0$: \\ro{{ramas hacia {'arriba' if A > 0 else 'abajo'}}}.") for A, B, C in fs[:12]]
    l1 += [("M", "$f(x)=3-2x^2$", "$a=-2<0$: \\ro{ramas hacia abajo}."), ("M", "$f(x)=(x-1)^2-1$", "$a=1>0$: \\ro{ramas hacia arriba}."),
           ("A", "¿Para qué valores de $k$ la parábola $f(x)=(k-2)x^2+x$ abre hacia abajo?", "$k-2<0$: $\\ro{k<2}$.")]
    K.seccion("Función cuadrática y concavidad", S(1), "representacion", "Indica la concavidad de la parábola.", l1, hab="Representar")
    l2 = [("B", f"${F(A, B, C)}$", f"$\\ro{{(0,{R(C)})}}$") for A, B, C in fs[:12]]
    l2 += [("M", "$h(x)=-(x+1)(x-3)+5$", "$h(0)=3+5$: $\\ro{(0,8)}$"), ("M", "$f(x)=(x+2)^2+1$", "$\\ro{(0,5)}$"), ("A", "Si $f(x)=x^2+bx+c$ pasa por $(0,-3)$ y $(1,0)$, halla $b$ y $c$.", "$c=-3$; $1+b-3=0$: $\\ro{b=2}$, $\\ro{c=-3}$.")]
    K.seccion("Intersección con el eje Y", S(2), "practica", "Determina el punto donde la parábola corta al eje $Y$.", l2, hab="Resolver problemas")
    l3 = []
    for A, B, C in fs:
        rs, D = raices(A, B, C)
        if D < 0:
            sol = "\\ro{No corta al eje $X$}."
        elif D == 0:
            sol = f"Toca al eje en $\\ro{{{PTO(rs[0], 0)}}}$."
        else:
            sol = f"$\\ro{{{PTO(rs[0], 0)}}}$ y $\\ro{{{PTO(rs[1], 0)}}}$."
        l3.append(("B" if D >= 0 and all(r_.is_Integer for r_ in rs) else ("M" if D < 0 or all(r_.is_Rational for r_ in rs) else "A"), f"${F(A, B, C)}$", sol))
    K.seccion("Intersecciones con el eje X", S(3), "practica", "Determina los puntos donde la parábola corta al eje $X$ (resuelve $f(x)=0$).", l3, hab="Resolver problemas")
    l4 = []
    for A, B, C in fs[:14]:
        D = B * B - 4 * A * C
        txt = "corta al eje $X$ en dos puntos" if D > 0 else ("es tangente al eje $X$" if D == 0 else "no corta al eje $X$")
        l4.append(("B", f"${F(A, B, C)}$", f"$\\Delta={R(D)}$: \\ro{{{txt}}}."))
    l4 += [("A", "¿Para qué valores de $c$ la parábola $f(x)=x^2-6x+c$ no corta al eje $X$?", "$36-4c<0$: $\\ro{c>9}$.")]
    K.seccion("Discriminante y gráfica", S(4), "practica", "Usa el discriminante para decidir cuántas veces corta la parábola al eje $X$.", l4, hab="Argumentar")
    l5 = []
    for A, B, C in fs:
        h, kk = VERT(A, B, C)
        l5.append((dd(A, B, C), f"${F(A, B, C)}$", f"$x_v=\\dfrac{{-b}}{{2a}}={R(h)}$; $V=\\ro{{{PTO(h, kk)}}}$"))
    K.seccion("Vértice", S(5), "practica", "Calcula el vértice de la parábola.", l5, hab="Resolver problemas")
    l6 = [(dd(A, B, C), f"${F(A, B, C)}$", f"$\\ro{{x={R(VERT(A, B, C)[0])}}}$") for A, B, C in fs[:14]]
    l6 += [("M", "Una parábola corta al eje $X$ en $(-1,0)$ y $(5,0)$. ¿Cuál es su eje de simetría?", "Punto medio: $\\ro{x=2}$."),
           ("A", "Si $f(x)=x^2+bx+3$ tiene eje de simetría $x=-2$, halla $b$.", "$-\\dfrac{b}{2}=-2$: $\\ro{b=4}$.")]
    K.seccion("Eje de simetría", S(6), "practica", "Determina la ecuación del eje de simetría.", l6, hab="Resolver problemas")
    l7 = []
    for A, B, C in fs[:14]:
        h, kk = VERT(A, B, C)
        l7.append((dd(A, B, C), f"${F(A, B, C)}$", f"\\ro{{{'Mínimo' if A > 0 else 'Máximo'}}} $\\ro{{{R(kk)}}}$, en $x={R(h)}$."))
    K.seccion("Valor máximo o mínimo", S(7), "practica", "Indica si la función tiene máximo o mínimo y calcula ese valor.", l7, hab="Resolver problemas")
    l8 = [(dd(A, B, C), f"${F(A, B, C)}$", f"$\\mathrm{{Dom}}\\,f=\\mathbb{{R}}$; $\\mathrm{{Rec}}\\,f=\\ro{{{REC(A, B, C)}}}$") for A, B, C in fs[:14]]
    l8 += [("M", "$f(x)=(1+x)^2$", "$\\mathrm{Rec}\\,f=\\ro{\\left[0,\\,+\\infty\\right[}$"), ("M", "$f(x)=-2(x+1)^2+3$", "$\\mathrm{Rec}\\,f=\\ro{\\left]-\\infty,\\,3\\right]}$")]
    K.seccion("Dominio y recorrido", S(8), "practica", "Determina el dominio y el recorrido.", l8, hab="Resolver problemas")
    l9 = [("B", "$f(x)=2x^2$", "$|a|=2>1$: \\ro{contracción} (más cerrada que $x^2$)."), ("B", "$f(x)=0{,}5x^2$", "$|a|=0{,}5<1$: \\ro{dilatación} (más abierta)."),
          ("B", "$f(x)=-3x^2$", "$|a|=3>1$: \\ro{contracción}, ramas hacia abajo."), ("B", "$f(x)=\\dfrac{1}{4}x^2$", "\\ro{dilatación}."),
          ("M", "$f(x)=-\\dfrac{2}{3}x^2$", "\\ro{dilatación}, ramas hacia abajo."), ("M", "$f(x)=5x^2+1$", "\\ro{contracción}, desplazada $1$ hacia arriba."),
          ("M", "Ordena de más abierta a más cerrada: $y=3x^2$, $y=\\dfrac{1}{2}x^2$, $y=-x^2$.", "\\ro{$\\dfrac{1}{2}x^2$, $-x^2$, $3x^2$}."),
          ("A", "Si $y=ax^2$ y $y=bx^2$, con $a>b>0$, ¿cuál es más cerrada?", "\\ro{$y=ax^2$}: mayor $|a|$.")]
    K.seccion("Dilatación y contracción", S(9), "representacion", "Compara la parábola con $f(x)=x^2$: indica si se dilata (abre más) o se contrae (abre menos).", l9, hab="Representar")
    l10 = [(dd(A, B, C), f"${F(A, B, C)}$", f"$\\ro{{f(x)={CANON(A, B, C)}}}$; $V={PTO(*VERT(A, B, C))}$") for A, B, C in fs[:14]]
    l10 += [("M", "Escribe $f(x)=(x-2)^2+3$ en la forma $ax^2+bx+c$.", "$\\ro{f(x)=x^2-4x+7}$"), ("A", "Escribe la función de vértice $(1,-4)$ que pasa por $(0,-3)$.", "$a(0-1)^2-4=-3$: $\\ro{f(x)=(x-1)^2-4}$")]
    K.seccion("Forma canónica", S(10), "practica", "Expresa la función en forma canónica $f(x)=a(x-h)^2+k$ completando el cuadrado.", l10, cols=1, cols_sol=1, hab="Resolver problemas")
    comp = [(1, -8, 5), (-3, 6, -2), (1, 0, -1), (-1, -3, 5), (1, 0, 0), (-1, 2, 8)]
    l11 = []
    for A, B, C in comp:
        h, kk = VERT(A, B, C)
        rs, D = raices(A, B, C)
        cx = "no corta" if D < 0 else (f"${PTO(rs[0], 0)}$" if D == 0 else f"${PTO(rs[0], 0)}$ y ${PTO(rs[1], 0)}$")
        l11.append(("A", f"${F(A, B, C)}$" if (A, B, C) != (-1, 2, 8) else "$h(x)=-(x+1)(x-3)+5$",
                    f"Ramas hacia {'arriba' if A > 0 else 'abajo'}; eje $Y$: $(0,{R(C)})$; eje $X$: {cx}; $V={PTO(h, kk)}$; eje $x={R(h)}$; "
                    f"{'mínimo' if A > 0 else 'máximo'} ${R(kk)}$; $\\mathrm{{Rec}}={REC(A, B, C)}$; \\ro{{$f(x)={CANON(A, B, C)}$}}."))
    l11 += [("M", "El costo de mantención de una empresa es $f(x)=-x^2+2x+8$, con $x$ artículos diarios. ¿Cuántos artículos dan el costo máximo?", "$x_v=1$: \\ro{$1$ artículo} (costo $9$)."),
            ("M", "El consumo de combustible es $C(v)=6v^2-240v$. ¿A qué velocidad el consumo es mínimo?", "$v=\\dfrac{240}{12}=\\ro{20}$ km/h."),
            ("A", "Con $40$ m de malla se cerca un terreno rectangular. ¿Qué dimensiones dan el área máxima?", "$A(x)=x(20-x)$: máximo en $x=10$, \\ro{cuadrado de $10$ m}."),
            ("A", "Una pelota sigue $h(t)=-5t^2+20t+1$. ¿Cuál es su altura máxima y cuándo la alcanza?", "$t=2$ s: $\\ro{21}$ m.")]
    K.seccion("Análisis completo y aplicaciones", S(11), "problema_rutinario", "Determina concavidad, intersecciones con los ejes, vértice, eje de simetría, máximo o mínimo, recorrido y forma canónica, o resuelve el problema.", l11, cols=1, cols_sol=1, hab="Modelar")
    err = [("M", "Daniela dijo que el vértice de $f(x)=(x+3)^2-4$ es $(3,-4)$.", "$x-h=x+3$: $\\ro{V(-3,-4)}$."),
           ("M", "Mateo dijo que $f(x)=-x^2+4$ tiene mínimo $4$.", "$a<0$: es un \\ro{máximo}."),
           ("A", "Josefa dijo que el recorrido de $f(x)=x^2-4x+1$ es $\\left[-4,+\\infty\\right[$.", "$f(2)=-3$: $\\ro{\\left[-3,\\,+\\infty\\right[}$."),
           ("A", "Lucas dijo que $f(x)=0{,}5x^2$ es más cerrada que $f(x)=x^2$.", "$|a|<1$: es \\ro{más abierta}.")]
    K.seccion("Detecta y corrige el error", S(11), "detecta_el_error", "Encuentra el error y corrígelo.", err, cols=1, cols_sol=1, hab="Argumentar")

    # teoría
    K.bloque(S(1), "Función cuadrática y concavidad", "La función $f(x)=ax^2+bx+c$, con $a\\ne0$, se llama \\textbf{función cuadrática}. Su gráfica es una \\textbf{parábola}, simétrica respecto de una recta vertical (eje de simetría). Si $a>0$ sus ramas van hacia arriba; si $a<0$, hacia abajo.",
             "f(x)=ax^2+bx+c,\\quad a\\ne0", [("$f(x)=x^2+3x-4$", "$a=1>0$: \\ro{ramas hacia arriba}."), ("$f(x)=-x^2-3x+4$", "$a=-1<0$: \\ro{ramas hacia abajo}.")], n_ej=8)
    K.bloque(S(2), "Intersección con el eje Y", "Al evaluar en $x=0$ se obtiene $f(0)=c$: la parábola siempre corta al eje $Y$ en $(0,c)$.",
             "(0,c)", [("$f(x)=x^2-2x+5$", "$\\ro{(0,5)}$.")], n_ej=8)
    K.bloque(S(3), "Intersecciones con el eje X", "Los cortes con el eje $X$ son las soluciones de $f(x)=0$, es decir, de la ecuación $ax^2+bx+c=0$; se obtienen factorizando o con la fórmula general.",
             "x=\\dfrac{-b\\pm\\sqrt{b^2-4ac}}{2a}", [("$f(x)=x^2-3x-4$", "$(x-4)(x+1)=0$: $\\ro{(4,0)}$ y $\\ro{(-1,0)}$.")], n_ej=8)
    K.bloque(S(4), "Discriminante y gráfica", "El discriminante $\\Delta=b^2-4ac$ indica cuántas veces la parábola corta al eje $X$.",
             "\\Delta>0:\\ \\text{dos puntos};\\quad \\Delta=0:\\ \\text{tangente};\\quad \\Delta<0:\\ \\text{no corta}", [("$f(x)=x^2-2x+5$", "$\\Delta=4-20<0$: \\ro{no corta al eje $X$}.")], n_ej=8)
    K.bloque(S(5), "Vértice", "El \\textbf{vértice} es el punto donde la función alcanza su mínimo (si $a>0$) o su máximo (si $a<0$).",
             "V=\\left(\\dfrac{-b}{2a},\\,f\\left(\\dfrac{-b}{2a}\\right)\\right)", [("$f(x)=x^2-4x+1$", "$x_v=\\dfrac{4}{2}=2$; $f(2)=-3$: $\\ro{V(2,-3)}$.")], n_ej=8)
    K.bloque(S(6), "Eje de simetría", "El \\textbf{eje de simetría} es la recta vertical que pasa por el vértice y divide a la parábola en dos ramas congruentes.",
             "x=\\dfrac{-b}{2a}", [("$f(x)=x^2+3x-4$", "$x=\\dfrac{-3}{2}$: $\\ro{x=-\\dfrac{3}{2}}$.")], n_ej=8)
    K.bloque(S(7), "Valor máximo o mínimo", "La segunda coordenada del vértice es el valor mínimo (si $a>0$) o máximo (si $a<0$) de la función.",
             "", [("$f(x)=-2x^2+4x+1$", "$x_v=1$; $f(1)=3$: \\ro{máximo $3$}.")], n_ej=8)
    K.bloque(S(8), "Dominio y recorrido", "El dominio de toda función cuadrática es $\\mathbb{R}$. El recorrido depende de la concavidad y del valor $k$ del vértice: $\\left[k,+\\infty\\right[$ si $a>0$ y $\\left]-\\infty,k\\right]$ si $a<0$.",
             "", [("$f(x)=-2x^2+4x+1$", "$\\mathrm{Dom}\\,f=\\mathbb{R}$; $\\mathrm{Rec}\\,f=\\ro{\\left]-\\infty,\\,3\\right]}$.")], n_ej=8)
    K.bloque(S(9), "Dilatación y contracción", "Comparada con $f(x)=x^2$: si $0<|a|<1$ la parábola se abre más (\\textbf{dilatación}); si $|a|>1$ se abre menos (\\textbf{contracción}).",
             "", [("$f(x)=2x^2$ y $g(x)=0{,}5x^2$", "$f$ es \\ro{más cerrada} y $g$ \\ro{más abierta} que $x^2$.")], n_ej=6)
    K.bloque(S(10), "Forma canónica", "La forma canónica muestra directamente el vértice $(h,k)$. Se obtiene completando el cuadrado.",
             "f(x)=a(x-h)^2+k", [("$f(x)=x^2+6x+5$", "$(x^2+6x+9)-9+5=\\ro{(x+3)^2-4}$; $V(-3,-4)$.")], n_ej=6, cols=1)
    K.bloque(S(11), "Análisis completo y aplicaciones", "Para analizar una función cuadrática se determinan: concavidad, cortes con los ejes, vértice, eje de simetría, máximo o mínimo y recorrido. En problemas, el vértice indica el valor óptimo (máximo o mínimo) de la situación.",
             "", problemas=("El consumo de combustible de un auto es $C(v)=6v^2-240v$. ¿A qué velocidad el consumo es mínimo?",
                            ["$a=6>0$: la función tiene mínimo en el vértice.", "$v=\\dfrac{240}{2\\cdot6}=20$.", "El consumo es mínimo a $20$ km/h."]), n_ej=3)

    # ítems
    def sm_v(sub, d_, A, B, C):
        h, kk = VERT(A, B, C)
        ok = f"${PTO(h, kk)}$"
        cands = [(f"${PTO(-h, A * h * h - B * h + C)}$", "no cambia el signo de $b$"), (f"${PTO(h, C)}$", "usa $c$ como ordenada"), (f"${PTO(kk, h)}$", "intercambia coordenadas"),
                 (f"${PTO(Rt(-B, A), A * Rt(B, A)**2 - B * Rt(B, A) + C)}$", "no divide por $2$"), (f"${PTO(h, kk + 1)}$", "error al evaluar")]
        K.sm(sub, d_, f"El vértice de la parábola ${F(A, B, C)}$ es:", ok, distintos(ok, cands), hab="Resolver problemas")
    K.sm(S(1), "B", "La parábola $f(x)=-x^2+5x-1$:", "abre hacia abajo", [("abre hacia arriba", "ignora el signo de $a$"), ("es una recta", "confunde"), ("pasa por el origen", "ignora $c$")], hab="Representar")
    K.sm(S(1), "M", "¿Cuál función tiene ramas hacia arriba?", "$f(x)=3-x+2x^2$", [("$f(x)=3x-x^2$", "$a=-1$"), ("$f(x)=1-4x^2$", "$a=-4$"), ("$f(x)=-(x-1)^2$", "$a=-1$")], hab="Representar")
    K.sm(S(2), "B", "La parábola $f(x)=x^2-2x+5$ corta al eje $Y$ en:", "$(0,5)$", [("$(5,0)$", "intercambia"), ("$(0,-2)$", "usa $b$"), ("$(0,1)$", "usa $a$")], hab="Resolver problemas")
    K.sm(S(2), "M", "La función $f(x)=-2(x+1)^2+3$ corta al eje $Y$ en:", "$(0,1)$", [("$(0,3)$", "usa $k$"), ("$(0,5)$", "error de signo"), ("$(0,-1)$", "usa $h$")], hab="Resolver problemas")
    K.sm(S(3), "B", "La parábola $f(x)=x^2-3x-4$ corta al eje $X$ en:", "$(-1,0)$ y $(4,0)$", [("$(1,0)$ y $(-4,0)$", "cambia los signos"), ("$(0,-4)$", "da el corte con $Y$"), ("$(-2,0)$ y $(2,0)$", "factoriza mal")], hab="Resolver problemas")
    K.sm(S(3), "M", "La parábola $f(x)=x^2-1$ corta al eje $X$ en:", "$(-1,0)$ y $(1,0)$", [("$(1,0)$", "pierde una"), ("$(0,-1)$", "corte con $Y$"), ("no corta", "confunde con $x^2+1$")], hab="Resolver problemas")
    K.sm(S(3), "A", "Los ceros de $f(x)=2x^2-4x-6$ son:", "$-1$ y $3$", [("$1$ y $-3$", "cambia signos"), ("$-2$ y $6$", "no divide por $a$"), ("$2$ y $-6$", "no divide y cambia signos")], hab="Resolver problemas")
    K.sm(S(4), "M", "La parábola $f(x)=8-2x+x^2$:", "no corta al eje $X$", [("corta al eje $X$ en dos puntos", "calcula mal $\\Delta$"), ("es tangente al eje $X$", "confunde $\\Delta$"), ("abre hacia abajo", "ordena mal los términos")], hab="Argumentar")
    K.sm(S(4), "M", "Si $\\Delta=0$, la parábola:", "es tangente al eje $X$", [("no corta al eje $X$", "$\\Delta<0$"), ("corta al eje $X$ en dos puntos", "$\\Delta>0$"), ("pasa por el origen", "$c=0$")], hab="Representar")
    K.sm(S(4), "A", "La parábola $f(x)=x^2-6x+c$ no corta al eje $X$ si:", "$c>9$", [("$c<9$", "invierte la desigualdad"), ("$c=9$", "es tangente"), ("$c>36$", "no divide por $4$")], hab="Resolver problemas")
    for (A, B, C), d_ in [((1, -4, 1), "B"), ((3, -6, 9), "M"), ((-2, 4, 1), "M"), ((1, 3, -4), "A")]:
        sm_v(S(5), d_, A, B, C)
    K.sm(S(5), "M", "El vértice de $f(x)=-2(x+1)^2+3$ es:", "$(-1,3)$", [("$(1,3)$", "no cambia el signo"), ("$(-1,-3)$", "cambia el signo de $k$"), ("$(-2,3)$", "usa $a$")], hab="Representar")
    K.sm(S(6), "B", "El eje de simetría de $f(x)=x^2-8x+5$ es:", "$x=4$", [("$x=-4$", "no cambia el signo de $b$"), ("$x=8$", "no divide por $2$"), ("$y=4$", "recta horizontal")], hab="Resolver problemas")
    K.sm(S(6), "M", "Una parábola corta al eje $X$ en $(-1,0)$ y $(5,0)$. Su eje de simetría es:", "$x=2$", [("$x=3$", "resta $\\tfrac{5-(-1)}{2}$"), ("$x=4$", "suma las raíces"), ("$x=-2$", "error de signo")], hab="Argumentar")
    K.sm(S(6), "A", "Si $f(x)=x^2+bx+3$ tiene eje de simetría $x=-2$, entonces $b$ es:", "$4$", [("$-4$", "error de signo"), ("$2$", "no multiplica por $2$"), ("$-2$", "copia el eje")], hab="Resolver problemas")
    K.sm(S(7), "B", "El menor valor de $f(x)=2x^2+8x+10$ es:", "$2$", [("$-2$", "da $x_v$"), ("$10$", "usa $c$"), ("$-14$", "error de signo")], hab="Resolver problemas")
    K.sm(S(7), "M", "El mayor valor de $f(x)=-4x^2+10$ es:", "$10$", [("$-4$", "usa $a$"), ("$0$", "da $x_v$"), ("$14$", "suma")], hab="Resolver problemas")
    K.sm(S(7), "M", "La función $f(x)=-2x^2+4x+1$ tiene:", "máximo $3$", [("mínimo $3$", "ignora el signo de $a$"), ("máximo $1$", "da $x_v$"), ("máximo $7$", "evalúa mal")], hab="Resolver problemas")
    K.sm(S(8), "B", "El recorrido de $f(x)=(1+x)^2$ es:", "$\\left[0,\\,+\\infty\\right[$", [("$\\mathbb{R}$", "confunde con el dominio"), ("$\\left[-1,\\,+\\infty\\right[$", "usa $h$"), ("$\\left]0,\\,+\\infty\\right[$", "excluye el $0$")], hab="Resolver problemas")
    K.sm(S(8), "M", "El recorrido de $f(x)=-x^2+2x+8$ es:", "$\\left]-\\infty,\\,9\\right]$", [("$\\left[9,\\,+\\infty\\right[$", "ignora la concavidad"), ("$\\left]-\\infty,\\,8\\right]$", "usa $c$"), ("$\\left]-\\infty,\\,1\\right]$", "usa $x_v$")], hab="Resolver problemas")
    K.sm(S(8), "A", "El recorrido de $f(x)=x^2-4x+1$ es:", "$\\left[-3,\\,+\\infty\\right[$", [("$\\left[2,\\,+\\infty\\right[$", "usa $x_v$"), ("$\\left]-\\infty,\\,-3\\right]$", "ignora la concavidad"), ("$\\left[1,\\,+\\infty\\right[$", "usa $c$")], hab="Resolver problemas")
    K.sm(S(9), "B", "¿Cuál parábola es más cerrada que $y=x^2$?", "$y=3x^2$", [("$y=0{,}5x^2$", "es más abierta"), ("$y=x^2+3$", "solo se traslada"), ("$y=\\dfrac{1}{3}x^2$", "es más abierta")], hab="Representar")
    K.sm(S(9), "M", "Si $y=ax^2$, $y=bx^2$ con $0<b<1<a$, entonces:", "$y=ax^2$ es más cerrada que $y=bx^2$", [("$y=bx^2$ es más cerrada", "invierte"), ("son iguales", "no compara"), ("ambas abren hacia abajo", "ignora el signo")], hab="Argumentar")
    K.sm(S(10), "M", "La forma canónica de $f(x)=x^2+6x+5$ es:", "$f(x)=(x+3)^2-4$", [("$f(x)=(x-3)^2-4$", "error de signo"), ("$f(x)=(x+3)^2+5$", "no resta $9$"), ("$f(x)=(x+6)^2-31$", "no divide por $2$")], hab="Resolver problemas")
    K.sm(S(10), "M", "La forma canónica de $f(x)=x^2-8x+5$ es:", "$f(x)=(x-4)^2-11$", [("$f(x)=(x+4)^2-11$", "error de signo"), ("$f(x)=(x-4)^2+21$", "suma $16$"), ("$f(x)=(x-8)^2-59$", "no divide por $2$")], hab="Resolver problemas")
    K.sm(S(10), "A", "La función de vértice $(1,-4)$ que pasa por $(0,-3)$ es:", "$f(x)=(x-1)^2-4$", [("$f(x)=(x+1)^2-4$", "error de signo"), ("$f(x)=-(x-1)^2-4$", "error en $a$"), ("$f(x)=(x-1)^2-3$", "usa el punto como vértice")], hab="Resolver problemas")
    K.sm(S(11), "M", "El costo $f(x)=-x^2+2x+8$ es máximo cuando se producen:", "$1$ artículo", [("$9$ artículos", "da el costo máximo"), ("$2$ artículos", "no divide por $2$"), ("$-1$ artículo", "error de signo")], hab="Modelar")
    K.sm(S(11), "M", "Si $C(v)=6v^2-240v$, el consumo es mínimo a:", "$20$ km/h", [("$40$ km/h", "es un cero"), ("$120$ km/h", "divide por $2$"), ("$240$ km/h", "usa $b$")], hab="Modelar")
    K.sm(S(11), "A", "Con $40$ m de malla, el rectángulo de mayor área tiene área:", "$100$ m$^2$", [("$400$ m$^2$", "usa $40$ por lado"), ("$20$ m$^2$", "da el semiperímetro"), ("$96$ m$^2$", "usa $12\\times8$")], hab="Modelar")
    K.sm(S(11), "A", "Una pelota sigue $h(t)=-5t^2+20t+1$. Su altura máxima es:", "$21$ m", [("$20$ m", "olvida el $+1$"), ("$2$ m", "da el tiempo"), ("$41$ m", "error de signo")], hab="Modelar")
    vf = [(S(1), "B", "La gráfica de una función cuadrática es una parábola.", True, "Por definición."), (S(1), "M", "Si $a<0$ la parábola abre hacia arriba.", False, "Abre hacia abajo."),
          (S(2), "B", "La parábola $y=ax^2+bx+c$ corta al eje $Y$ en $(0,c)$.", True, "$f(0)=c$."), (S(3), "M", "La parábola $y=x^2+1$ corta al eje $X$.", False, "$x^2=-1$ no tiene solución real."),
          (S(4), "M", "Si $\\Delta>0$, la parábola corta al eje $X$ en dos puntos.", True, "Dos raíces reales."), (S(5), "M", "El vértice de $y=x^2-4x+1$ es $(2,-3)$.", True, "$x_v=2$, $f(2)=-3$."),
          (S(5), "A", "El vértice de $f(x)=3x^2-6x+9$ es $(1,6)$.", True, "$x_v=1$, $f(1)=6$."), (S(6), "B", "El eje de simetría de una parábola es una recta horizontal.", False, "Es vertical."),
          (S(6), "M", "El eje de simetría de $y=(x+2)^2$ es $x=-2$.", True, "Pasa por el vértice."), (S(7), "M", "Si $a>0$, el vértice es un máximo.", False, "Es un mínimo."),
          (S(8), "B", "El dominio de toda función cuadrática es $\\mathbb{R}$.", True, "Se puede evaluar en cualquier real."), (S(8), "M", "El recorrido de $f(x)=-x^2+4$ es $\\left[4,+\\infty\\right[$.", False, "Es $\\left]-\\infty,4\\right]$."),
          (S(9), "B", "$y=0{,}5x^2$ es más abierta que $y=x^2$.", True, "$|a|<1$."), (S(10), "M", "$f(x)=(x-3)^2+2$ tiene vértice $(-3,2)$.", False, "Es $(3,2)$."),
          (S(10), "A", "$x^2-4x+7=(x-2)^2+3$.", True, "Completando el cuadrado."), (S(11), "M", "Si $f(x)=-2(x+1)^2+3$, su máximo es $(-1,3)$ y abre hacia abajo.", True, "$a=-2<0$.")]
    for sub, d_, e, v, j in vf:
        K.vf(sub, d_, e, v, j)
    K.tp(S(5), "M", "Relaciona cada función con su vértice.", [("$y=(x-1)^2+2$", "$(1,2)$"), ("$y=(x+1)^2-2$", "$(-1,-2)$"), ("$y=x^2-2$", "$(0,-2)$"), ("$y=-(x-2)^2$", "$(2,0)$")], ["$(-1,2)$"])
    K.tp(S(4), "M", "Relaciona cada discriminante con la posición de la parábola.", [("$\\Delta>0$", "corta al eje $X$ en dos puntos"), ("$\\Delta=0$", "es tangente al eje $X$"), ("$\\Delta<0$", "no corta al eje $X$")], ["corta al eje $Y$ dos veces"])
    K.tp(S(8), "M", "Relaciona cada función con su recorrido.", [("$y=x^2+1$", "$\\left[1,+\\infty\\right[$"), ("$y=-x^2+1$", "$\\left]-\\infty,1\\right]$"), ("$y=(x-1)^2$", "$\\left[0,+\\infty\\right[$"), ("$y=-x^2$", "$\\left]-\\infty,0\\right]$")], ["$\\mathbb{R}$"])
    K.tp(S(9), "B", "Relaciona cada función con su efecto respecto de $y=x^2$.", [("$y=4x^2$", "contracción"), ("$y=\\dfrac{1}{4}x^2$", "dilatación"), ("$y=x^2+4$", "traslación vertical"), ("$y=-x^2$", "reflexión")], ["rotación"])

    ficha = {"numero": 2, "titulo": "Función cuadrática",
             "oa": {"numero": "3", "texto": "Mostrar que comprenden la función cuadrática $f(x)=ax^2+bx+c$ ($a\\ne0$):\\begin{itemize}\\item reconociendo la función cuadrática $f(x)=ax^2$ en situaciones de la vida diaria y otras asignaturas;\\item representándola en tablas y gráficos de manera manual y/o con software educativo;\\item determinando puntos especiales de su gráfica;\\item seleccionándola como modelo de situaciones de cambio cuadrático de otras asignaturas.\\end{itemize}"},
             "objetivo": "Analizar y aplicar funciones cuadráticas reconociendo concavidad, vértice, eje de simetría e intersecciones con los ejes, y modelar situaciones.",
             "indicadores": ["Determinan la concavidad de una parábola.", "Calculan las intersecciones con los ejes.", "Relacionan el discriminante con la gráfica.",
                             "Calculan el vértice, el eje de simetría y el valor máximo o mínimo.", "Determinan dominio y recorrido.", "Expresan la función en forma canónica.", "Resuelven problemas de optimización."],
             "definicion": "La función $f(x)=ax^2+bx+c$, con $a\\ne0$, se llama \\textbf{función cuadrática}; su gráfica es una parábola.",
             "ejemplo": "$f(x)=(x-1)^2-1$ tiene vértice $(1,-1)$.", "figuras": []}
    K.escribir(ficha)
    registrar(entrada(cod, "2M", "ecuacion_y_funcion_cuadratica", "I", "Función cuadrática", "OA 3",
                      "Mostrar que comprenden la función cuadrática f(x)=ax²+bx+c (a≠0): reconociendo la función cuadrática f(x)=ax² en situaciones de la vida diaria y otras asignaturas; representándola en tablas y gráficos de manera manual y/o con software educativo; determinando puntos especiales de su gráfica; seleccionándola como modelo de situaciones de cambio cuadrático de otras asignaturas.",
                      "Función cuadrática y su gráfica.", K.carpeta, subs))


if __name__ == "__main__":
    ecuacion()
    funcion()
