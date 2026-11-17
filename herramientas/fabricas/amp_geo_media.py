"""amp_geo_media.py · Generadores de la ampliación de Geometría de 1° a 4° medio (ver geometria_ampliacion.py).

Mismo esquema que amp_geo_basica.py: cada generador recibe la dificultad y un random con semilla fija y devuelve
(enunciado, solución) con la respuesta calculada; las figuras se registran con F.con(texto, tikz)."""
import math
import os
import sys
from fractions import Fraction as Q

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import geo3d  # noqa: E402
import geo_1m_hom  # noqa: E402
import geo_1m_sem  # noqa: E402
import geo_2m_esf  # noqa: E402
import geo_2m_trig  # noqa: E402
import geo_2m_vec  # noqa: E402
import geo_3m_circ  # noqa: E402
from algebra_ampliacion import S  # noqa: E402
from amp_geo_basica import (PI, TRIOS, area_pol, expr, letras, num_, pc, puntos_azar, raiz, sx, tri_r, trio)  # noqa: E402,F401
from amp_geo_util import (SEN, G, M, N, R, Fig, _f, caja_plano, lim, plano, poli, pos_fuera, reg, tikz, tri_angulos)  # noqa: E402,F401


def fr(q):
    """Fracción -> LaTeX (entero si corresponde, con signo)."""
    q = Q(q)
    if q.denominator == 1:
        return str(q.numerator)
    s = "-" if q < 0 else ""
    return f"{s}\\dfrac{{{abs(q.numerator)}}}{{{q.denominator}}}"


def pq(p):
    """Punto con coordenadas racionales."""
    return f"({fr(p[0])},{fr(p[1])})"


# ====================================================================== 1M · Pirámide y cono
def cono():
    cod = "1M-GEO-CONO"
    F = reg(cod)
    NOMB = {3: "triangular", 4: "cuadrangular", 5: "pentagonal", 6: "hexagonal", 8: "octogonal"}

    def elementos(d, r):
        n = r.choice(list(NOMB))
        if d == "B":
            return F.con(f"Cuenta las caras, los vértices y las aristas de la pirámide {NOMB[n]}.", geo3d.piramide(n, "", "", scale=0.55)), \
                f"$C=\\ro{{{n + 1}}}$, $V=\\ro{{{n + 1}}}$ y $A=\\ro{{{2 * n}}}$"
        a2, h, ap = trio(r, 40)
        if d == "M":
            return F.con(f"Una pirámide regular de base cuadrada tiene arista basal ${2 * a2}$ cm y altura $h={h}$ cm. Calcula su apotema $ap$.",
                         geo3d.piramide(4, "a", "h", apotema="ap", scale=0.55)), \
                f"$ap=\\sqrt{{{h}^2+{a2}^2}}=\\ro{{{ap}}}$ cm (con la mitad de la arista)"
        return F.con(f"Una pirámide regular de base cuadrada tiene apotema $ap={ap}$ cm y altura $h={h}$ cm. Calcula su arista basal y su área lateral.",
                     geo3d.piramide(4, "a", "h", apotema="ap", scale=0.55)), \
            f"$\\dfrac{{a}}{{2}}=\\sqrt{{{ap}^2-{h}^2}}={a2}$: $a=\\ro{{{2 * a2}}}$ cm; lateral $4\\cdot\\dfrac{{{2 * a2}\\cdot{ap}}}{{2}}=\\ro{{{4 * a2 * ap}}}$ cm$^2$"

    def piramide(d, r):
        if d == "B":
            a, h = r.randint(2, 20), r.randint(2, 30)
            return F.con(f"Calcula el volumen de la pirámide de base cuadrada de arista $a={a}$ cm y altura $h={h}$ cm.",
                         geo3d.piramide(4, "a", "h", scale=0.55)), f"$\\dfrac{{{a}^2\\cdot{h}}}{{3}}=\\ro{{{N(a * a * h / 3)}}}$ cm$^3$"
        if d == "M":
            a, ap = r.randint(2, 20), r.randint(3, 25)
            return F.con(f"Calcula el área total de la pirámide regular de base cuadrada con $a={a}$ cm y apotema $ap={ap}$ cm.",
                         geo3d.piramide(4, "a", None, apotema="ap", scale=0.55)), \
                f"${a * a}+4\\cdot\\dfrac{{{a}\\cdot{ap}}}{{2}}=\\ro{{{a * a + 2 * a * ap}}}$ cm$^2$"
        Ab, h = r.randint(5, 80), r.randint(3, 30)
        V = Q(Ab * h, 3)
        if V.denominator != 1:
            return None
        k = r.random() < 0.5
        if k:
            return (f"Una pirámide tiene volumen ${V}$ cm$^3$ y área basal ${Ab}$ cm$^2$. ¿Cuál es su altura?",
                    f"$h=\\dfrac{{3\\cdot{V}}}{{{Ab}}}=\\ro{{{h}}}$ cm")
        return (f"Un prisma y una pirámide tienen la misma base, de ${Ab}$ cm$^2$, y la misma altura, ${h}$ cm. Calcula ambos volúmenes. ¿Qué relación hay?",
                f"Prisma $\\ro{{{Ab * h}}}$ cm$^3$, pirámide $\\ro{{{V}}}$ cm$^3$: la pirámide es la tercera parte")

    def cono_elem(d, r):
        rr, h, g = trio(r, 40)
        fig = geo3d.cono(scale=0.55)
        if d == "B":
            return F.con(f"Un cono tiene radio $r={rr}$ cm y altura $h={h}$ cm. Calcula su generatriz $g$.", fig), \
                f"$g=\\sqrt{{{rr}^2+{h}^2}}=\\ro{{{g}}}$ cm"
        if d == "M":
            return F.con(f"Un cono tiene generatriz $g={g}$ cm y radio $r={rr}$ cm. Calcula su altura.", fig), \
                f"$h=\\sqrt{{{g}^2-{rr}^2}}=\\ro{{{h}}}$ cm"
        g2 = r.randint(3, 20)
        ang = r.choice([60, 72, 90, 120, 144, 150, 180, 216, 240, 270, 288, 300])
        rad = Q(g2 * ang, 360)
        return F.con(f"La red de un cono tiene un sector de radio $g={g2}$ cm y ángulo ${ang}^\\circ$. ¿Cuál es el radio de la base del cono?",
                     geo3d.red_cono(ang)), \
            f"El arco del sector es el perímetro de la base: $\\dfrac{{{ang}}}{{360}}\\cdot2\\pi\\cdot{g2}=2\\pi r$, $r=\\ro{{{N(float(rad))}}}$ cm"

    def cono_area(d, r):
        rr, h, g = trio(r, 40)
        fig = geo3d.cono(scale=0.55)
        if d == "B":
            return F.con(f"Calcula el área lateral del cono de radio $r={rr}$ cm y generatriz $g={g}$ cm.", fig), \
                f"$\\pi\\cdot{rr}\\cdot{g}=$ " + PI(rr * g, "cm$^2$")
        if d == "M":
            return F.con(f"Calcula el área total del cono de radio $r={rr}$ cm y altura $h={h}$ cm.", fig), \
                f"$g={g}$: $\\pi\\cdot{rr}^2+\\pi\\cdot{rr}\\cdot{g}=$ " + PI(rr * rr + rr * g, "cm$^2$")
        return F.con(f"Un cono tiene área total ${rr * (rr + g)}\\pi$ cm$^2$ y radio ${rr}$ cm. Calcula su generatriz y su altura.", fig), \
            f"$\\pi\\cdot{rr}({rr}+g)={rr * (rr + g)}\\pi$: $g=\\ro{{{g}}}$ cm y $h=\\ro{{{h}}}$ cm"

    def cono_vol(d, r):
        fig = geo3d.cono(scale=0.55)
        if d == "B":
            rr, h = r.randint(1, 15), 3 * r.randint(1, 10)
            return F.con(f"Calcula el volumen del cono de radio $r={rr}$ cm y altura $h={h}$ cm.", fig), \
                f"$\\dfrac{{\\pi\\cdot{rr}^2\\cdot{h}}}{{3}}=$ " + PI(rr * rr * h // 3, "cm$^3$")
        if d == "M":
            rr, h, g = trio(r, 40)
            if (rr * rr * h) % 3:
                return None
            return F.con(f"Un cono tiene radio $r={rr}$ cm y generatriz $g={g}$ cm. Calcula su volumen.", fig), \
                f"$h={h}$: $\\dfrac{{\\pi\\cdot{rr}^2\\cdot{h}}}{{3}}=$ " + PI(rr * rr * h // 3, "cm$^3$")
        rr, h = r.randint(2, 12), r.randint(2, 30)
        V = Q(rr * rr * h, 3)
        if V.denominator != 1:
            return None
        if r.random() < 0.5:
            return (f"Un cono tiene volumen ${V}\\pi$ cm$^3$ y radio ${rr}$ cm. ¿Cuál es su altura?",
                    f"$h=\\dfrac{{3\\cdot{V}}}{{{rr * rr}}}=\\ro{{{h}}}$ cm")
        return (f"Un vaso cilíndrico de radio ${rr}$ cm y altura ${h}$ cm se llena con un vaso cónico de igual radio y altura. ¿Cuántas veces "
                f"hay que vaciar el cono en el cilindro? ¿Cuánto cabe en cada uno?",
                f"$\\ro{{3}}$ veces: cono ${V}\\pi$ cm$^3$ y cilindro ${rr * rr * h}\\pi$ cm$^3$")

    def compuestos(d, r):
        if d == "B":
            a, h1, h2 = r.randint(2, 12), r.randint(2, 15), 3 * r.randint(1, 6)
            return (
                f"Un cuerpo está formado por un prisma de base cuadrada de arista ${a}$ cm y altura ${h1}$ cm, con una pirámide de la misma "
                f"base y altura ${h2}$ cm encima. Calcula su volumen.",
                f"${a * a * h1}+\\dfrac{{{a * a}\\cdot{h2}}}{{3}}=\\ro{{{a * a * h1 + a * a * h2 // 3}}}$ cm$^3$")
        rr = r.randint(1, 8)
        h1, h2 = r.randint(2, 20), 3 * r.randint(1, 6)
        fig = tikz([geo3d.cilindro_cmd(1.0, 1.8, nom_r="r", nom_h="h_1"), geo3d.cono_cmd(1.0, 1.4, 0, 1.8, nom_r="", nom_h="h_2", nom_g="")], 0.55)
        if d == "M":
            return F.con(f"Un silo es un cilindro de radio $r={rr}$ m y altura $h_1={h1}$ m con un techo cónico de altura $h_2={h2}$ m. "
                         f"Calcula su volumen.", fig), \
                f"$\\pi\\cdot{rr}^2\\cdot{h1}+\\dfrac{{\\pi\\cdot{rr}^2\\cdot{h2}}}{{3}}=$ " + PI(rr * rr * h1 + rr * rr * h2 // 3, "m$^3$")
        rr, h, g = trio(r, 30)
        return (f"Un embudo cónico tiene ${2 * rr}$ cm de diámetro y generatriz ${g}$ cm. ¿Cuántos mL caben? ($1$ cm$^3=1$ mL; usa $\\pi\\approx3{{,}}14$.)",
                f"$h={h}$: $\\dfrac{{3{{,}}14\\cdot{rr}^2\\cdot{h}}}{{3}}\\approx\\ro{{{N(3.14 * rr * rr * h / 3)}}}$ mL")

    return [
        S("01", "Elementos de la pirámide", "practica", "La altura, la apotema de la base y la apotema de la pirámide forman un triángulo rectángulo.", elementos, cols=2, cols_sol=1),
        S("02", "Área y volumen de la pirámide", "practica", "$V=\\dfrac{A_B\\cdot h}{3}$ y $A_T=A_B+A_L$.", piramide, cols=2, cols_sol=1),
        S("03", "Elementos y red del cono", "practica", "$g^2=r^2+h^2$; en la red, el arco del sector mide $2\\pi r$.", cono_elem, cols=2, cols_sol=1),
        S("04", "Área del cono", "practica", "$A_L=\\pi rg$ y $A_T=\\pi r^2+\\pi rg$.", cono_area, cols=2, cols_sol=1),
        S("05", "Volumen del cono", "practica", "$V=\\dfrac{\\pi r^2h}{3}$.", cono_vol, cols=2, cols_sol=1),
        S("06", "Cuerpos compuestos y problemas", "problema_rutinario", "Descompón el cuerpo en cuerpos conocidos.", compuestos, cols=1, cols_sol=1),
    ]


# ====================================================================== 1M · Homotecia
def hom():
    cod = "1M-GEO-HOM"
    F = reg(cod)

    def proporciones(d, r):
        if d == "B":
            a, b = r.randint(1, 12), r.randint(1, 12)
            k = r.randint(2, 9)
            if a == b:
                return None
            return f"Resuelve la proporción $\\dfrac{{{a}}}{{{b}}}=\\dfrac{{x}}{{{b * k}}}$.", f"$x=\\dfrac{{{a}\\cdot{b * k}}}{{{b}}}=\\ro{{{a * k}}}$"
        if d == "M":
            p, q = r.randint(1, 9), r.randint(1, 9)
            if p == q:
                return None
            t = (p + q) * r.randint(2, 15)
            return (f"Un segmento de ${t}$ cm se divide en dos partes que están en la razón ${p}:{q}$. ¿Cuánto mide cada parte?",
                    f"Cada parte de la razón vale ${t}:{p + q}={t // (p + q)}$: $\\ro{{{p * t // (p + q)}}}$ cm y $\\ro{{{q * t // (p + q)}}}$ cm")
        a, b = sorted(r.sample(range(2, 16), 2))
        m = r.randint(1, 6)
        x, dd = a * m, m * (b - a)
        return (f"Encuentra $x$ si $\\dfrac{{x}}{{{a}}}=\\dfrac{{x+{dd}}}{{{b}}}$.",
                f"${b}x={a}x+{a * dd}$: $x=\\ro{{{x}}}$")

    KS = [Q(2), Q(3), Q(1, 2), Q(3, 2), Q(-1), Q(-2), Q(-1, 2), Q(1, 3), Q(5, 2)]

    def centro_razon(d, r):
        oa = r.randint(2, 20)
        if d == "B":
            k = r.choice([Q(2), Q(3), Q(1, 2), Q(4), Q(3, 2)])
        elif d == "M":
            k = r.choice([Q(-1), Q(-2), Q(-3), Q(-1, 2)])
        else:
            k = r.choice(KS)
        oa2 = abs(k) * oa
        aa2 = abs(k - 1) * oa
        fig = geo_1m_hom.homotecia(float(k) if abs(k) <= 2 else 2.0, scale=0.6)
        if d != "A":
            return F.con(f"Se aplica una homotecia de centro $O$ y razón $k={fr(k)}$ a un punto $A$ con $\\overline{{OA}}={oa}$ cm. "
                         f"Calcula $\\overline{{OA'}}$ y $\\overline{{AA'}}$, e indica si $A'$ queda al mismo lado de $O$ que $A$.", fig), \
                f"$\\overline{{OA'}}={fr(abs(k))}\\cdot{oa}=\\ro{{{N(float(oa2))}}}$ cm, $\\overline{{AA'}}=\\ro{{{N(float(aa2))}}}$ cm; " + \
                (R("mismo lado") if k > 0 else R("lado opuesto"))
        lado = "al mismo lado de $O$ que $A$" if k > 0 else "al otro lado de $O$"
        return (f"En una homotecia de centro $O$, $\\overline{{OA}}={oa}$ cm y su imagen $A'$ está a ${N(float(oa2))}$ cm de $O$, {lado}. ¿Cuál es la razón $k$?",
                f"$|k|=\\dfrac{{{N(float(oa2))}}}{{{oa}}}$: $k=\\ro{{{fr(k)}}}$")

    def en_plano(d, r):
        P = puntos_azar(r, 3, -4, 4)
        if area_pol(P) < 3:
            return None
        if d == "B":
            k = r.choice([Q(2), Q(3), Q(-1), Q(-2)])
            O = (0, 0)
        elif d == "M":
            k = r.choice([Q(1, 2), Q(-1, 2), Q(3, 2)])
            O = (0, 0)
            P = [(2 * x, 2 * y) for x, y in P]
        else:
            k = r.choice([Q(2), Q(-1), Q(3), Q(-2)])
            O = (r.randint(-3, 3), r.randint(-3, 3))
        Im = [(O[0] + k * (x - O[0]), O[1] + k * (y - O[1])) for x, y in P]
        if any(abs(c) > 10 for p in Im for c in p):
            return None
        cent = "el origen" if O == (0, 0) else f"$O{pc(O)}$"
        fig = plano(*caja_plano(P + [O]), polis=[P], puntos=[(n, p, "above right") for n, p in zip("ABC", P)] +
                    ([("O", O, "below left")] if O != (0, 0) else []), scale=0.38)
        return F.con(f"Aplica al triángulo la homotecia de centro {cent} y razón $k={fr(k)}$. Escribe las coordenadas de $A'$, $B'$ y $C'$.", fig), \
            "$" + ",\\ ".join(f"\\ro{{{n}'{pq(q)}}}" for n, q in zip("ABC", Im)) + "$"

    def perim_area(d, r):
        if d == "B":
            P_ = r.randint(5, 60)
            k = r.choice(KS)
            return (f"Un polígono de perímetro ${P_}$ cm se transforma con una homotecia de razón $k={fr(k)}$. ¿Cuál es el perímetro de la imagen?",
                    f"$|k|\\cdot P={fr(abs(k))}\\cdot{P_}=\\ro{{{N(float(abs(k) * P_))}}}$ cm")
        if d == "M":
            A_ = r.randint(3, 50)
            k = r.choice(KS)
            return (f"Un polígono de área ${A_}$ cm$^2$ se transforma con una homotecia de razón $k={fr(k)}$. ¿Cuál es el área de la imagen?",
                    f"$k^2\\cdot A={fr(k * k)}\\cdot{A_}=\\ro{{{N(float(k * k * A_))}}}$ cm$^2$")
        A_ = r.randint(2, 30)
        k = r.choice([2, 3, 4, 5, Q(1, 2), Q(3, 2)])
        return (f"Un triángulo de área ${A_}$ cm$^2$ y su imagen por una homotecia de razón positiva, de área ${N(float(k * k * A_))}$ cm$^2$. ¿Cuál es la razón?",
                f"$k^2=\\dfrac{{{N(float(k * k * A_))}}}{{{A_}}}={fr(k * k)}$: $k=\\ro{{{fr(k)}}}$")

    def encontrar(d, r):
        P = puntos_azar(r, 3, -3, 3)
        if area_pol(P) < 2:
            return None
        if d in "BM":
            k = r.choice([Q(2), Q(3), Q(-1), Q(-2)] if d == "B" else [Q(1, 2), Q(-1, 2), Q(3, 2), Q(-3, 2)])
            if k.denominator == 2:
                P = [(2 * x, 2 * y) for x, y in P]
            Im = [(k * x, k * y) for x, y in P]
            if any(abs(c) > 9 for p in Im + P for c in p):
                return None
            fig = plano(*caja_plano(P + Im), polis=[P], imag=[Im], puntos=[("A", P[0], "above right"), ("A'", Im[0], "above right")], scale=0.36)
            return F.con("La figura roja es la imagen de la azul por una homotecia con centro en el origen. ¿Cuál es la razón $k$?", fig), \
                f"$A{pq(P[0])}\\to A'{pq(Im[0])}$: $k=\\ro{{{fr(k)}}}$"
        O = (r.randint(-4, 4), r.randint(-4, 4))
        k = r.choice([Q(2), Q(3), Q(-1), Q(-2)])
        A_, B_ = P[0], P[1]
        A2 = (O[0] + k * (A_[0] - O[0]), O[1] + k * (A_[1] - O[1]))
        B2 = (O[0] + k * (B_[0] - O[0]), O[1] + k * (B_[1] - O[1]))
        return (f"Una homotecia lleva $A{pc(A_)}$ a $A'{pq(A2)}$ y $B{pc(B_)}$ a $B'{pq(B2)}$. Encuentra su razón y su centro.",
                f"$k=\\dfrac{{\\overline{{A'B'}}}}{{\\overline{{AB}}}}$ con signo: $k=\\ro{{{fr(k)}}}$; de $A'=O+k(A-O)$: $O=\\ro{{{pq(O)}}}$")

    def escala(d, r):
        if d == "B":
            n = r.choice([100, 200, 500, 1000, 5000, 10000, 25000, 50000, 100000])
            cm = r.randint(2, 30)
            real = cm * n
            txt = f"{N(real / 100000, 3)} km" if real >= 100000 else f"{N(real / 100)} m"
            return (f"En un plano a escala $1:{num_(n)}$, dos puntos están a ${cm}$ cm. ¿Cuál es la distancia real?",
                    f"${cm}\\cdot{num_(n)}={num_(real)}$ cm $=$ \\ro{{{txt}}}")
        if d == "M":
            k = r.choice([2, 3, 4, 5, 10])
            b, h = r.randint(2, 20), r.randint(2, 20)
            return (f"Una fotografía de ${b}\\times{h}$ cm se amplía con razón ${k}$ (al ${k * 100}$ por ciento). ¿Cuánto mide la ampliación y cuántas veces aumenta su área?",
                    f"$\\ro{{{k * b}\\times{k * h}}}$ cm; el área aumenta $\\ro{{{k * k}}}$ veces")
        n = r.choice([50, 100, 200, 500])
        A_ = r.randint(2, 40)
        return (f"En una maqueta a escala $1:{n}$, un patio mide ${A_}$ cm$^2$. ¿Cuál es su área real en m$^2$?",
                f"Áreas en razón $1:{num_(n * n)}$: ${A_}\\cdot{num_(n * n)}={num_(A_ * n * n)}$ cm$^2$ $=\\ro{{{N(A_ * n * n / 10000)}}}$ m$^2$")

    return [
        S("01", "Razones y proporciones", "practica", "En una proporción, el producto de los medios es igual al de los extremos.", proporciones, cols=2, cols_sol=1),
        S("02", "Centro y razón de una homotecia", "practica", "$\\overline{OA'}=|k|\\cdot\\overline{OA}$; si $k<0$, la imagen queda al otro lado del centro.", centro_razon, cols=1, cols_sol=1),
        S("03", "Homotecia en el plano cartesiano", "representacion", "Con centro $O$: $A'=O+k(A-O)$; con centro en el origen, se multiplican las coordenadas por $k$.", en_plano, cols=2, cols_sol=1),
        S("04", "Perímetro y área de la imagen", "practica", "Los perímetros se multiplican por $|k|$ y las áreas por $k^2$.", perim_area, cols=1, cols_sol=1),
        S("05", "Encontrar la razón y el centro", "representacion", "Compara un punto con su imagen.", encontrar, cols=2, cols_sol=1),
        S("06", "Escalas y problemas", "problema_rutinario", "La escala es la razón entre las medidas del dibujo y las reales.", escala, cols=1, cols_sol=1),
    ]


# ====================================================================== 1M · Semejanza
def sem():
    cod = "1M-GEO-SEM"
    F = reg(cod)

    def razon(d, r):
        a, b, c = sorted(r.sample(range(3, 16), 3))
        if c >= a + b:
            return None
        k = r.choice([Q(2), Q(3), Q(3, 2), Q(5, 2), Q(1, 2), Q(4, 3)])
        if any((k * x).denominator != 1 for x in (a, b, c)):
            return None
        fig = geo_1m_sem.par_semejantes(1.35 if k > 1 else 0.75)
        if d == "B":
            return F.con(f"$\\triangle ABC\\sim\\triangle DEF$, con $\\overline{{AB}}={a}$ cm y $\\overline{{DE}}={k * a}$ cm. ¿Cuál es la razón de semejanza $k=\\dfrac{{\\overline{{DE}}}}{{\\overline{{AB}}}}$?", fig), \
                f"$k=\\dfrac{{{k * a}}}{{{a}}}=\\ro{{{fr(k)}}}$"
        if d == "M":
            return F.con(f"$\\triangle ABC\\sim\\triangle DEF$, con $\\overline{{AB}}={a}$, $\\overline{{BC}}={b}$, $\\overline{{CA}}={c}$ y "
                         f"$\\overline{{DE}}={k * a}$ (en cm). Calcula $\\overline{{EF}}$ y $\\overline{{FD}}$.", fig), \
                f"$k={fr(k)}$: $\\overline{{EF}}=\\ro{{{k * b}}}$ cm y $\\overline{{FD}}=\\ro{{{k * c}}}$ cm"
        x = r.randint(2, 9)
        m = r.randint(1, 4)
        q = int(k * a)
        return F.con(f"$\\triangle ABC\\sim\\triangle DEF$ con razón $k={fr(k)}$. Si $\\overline{{AB}}={a}$ cm y $\\overline{{DE}}=({m}x{sx(q - m * x)})$ cm, "
                     f"calcula $x$.", fig), f"${m}x{sx(q - m * x)}={fr(k)}\\cdot{a}={q}$: $x=\\ro{{{x}}}$"

    def pav(d, r):
        k = r.choice([Q(2), Q(3), Q(1, 2), Q(3, 2), Q(4), Q(5, 2), Q(2, 3)])
        if d == "B":
            P_ = r.randint(6, 60)
            return (f"Dos polígonos semejantes tienen razón $k={fr(k)}$. Si el perímetro del primero es ${P_}$ cm, ¿cuál es el del segundo?",
                    f"${fr(k)}\\cdot{P_}=\\ro{{{N(float(k * P_))}}}$ cm")
        if d == "M":
            A_ = r.randint(3, 60)
            return (f"Dos triángulos semejantes tienen razón $k={fr(k)}$. Si el área del primero es ${A_}$ cm$^2$, ¿cuál es el área del segundo?",
                    f"$k^2\\cdot{A_}={fr(k * k)}\\cdot{A_}=\\ro{{{N(float(k * k * A_))}}}$ cm$^2$")
        V = r.randint(2, 40)
        k = r.choice([Q(2), Q(3), Q(1, 2), Q(3, 2)])
        return (f"Dos cajas semejantes tienen aristas en razón $k={fr(k)}$. Si la primera tiene volumen ${V}$ cm$^3$ y área total ${6 * V}$ cm$^2$, "
                f"calcula el volumen y el área de la segunda.",
                f"$V'={fr(k ** 3)}\\cdot{V}=\\ro{{{N(float(k ** 3 * V))}}}$ cm$^3$ y $A'={fr(k * k)}\\cdot{6 * V}=\\ro{{{N(float(k * k * 6 * V))}}}$ cm$^2$")

    def criterios(d, r):
        if d == "B":
            a = r.randint(25, 90)
            b = r.randint(25, 150 - a)
            c = 180 - a - b
            sim = r.random() < 0.5
            a2, b2 = (b, c) if sim else (a, b + r.choice([-5, 5, 10]))
            return (f"Un triángulo tiene ángulos de ${a}^\\circ$ y ${b}^\\circ$; otro tiene ángulos de ${a2}^\\circ$ y ${b2}^\\circ$. ¿Son semejantes?",
                    f"Terceros ángulos: ${c}^\\circ$ y ${180 - a2 - b2}^\\circ$. " + (R("Sí") + ", por el criterio AA" if sim else R("No") + ": los ángulos no coinciden"))
        L = sorted(r.sample(range(3, 15), 3))
        if L[2] >= L[0] + L[1]:
            return None
        k = r.choice([Q(2), Q(3), Q(3, 2), Q(5, 2)])
        L2 = [k * x for x in L]
        sim = r.random() < 0.55
        if not sim:
            L2[r.randint(0, 2)] += 1
        if any(x.denominator != 1 for x in L2):
            return None
        if d == "M":
            return (f"¿Son semejantes los triángulos de lados ${L[0]}$, ${L[1]}$, ${L[2]}$ cm y ${L2[0]}$, ${L2[1]}$, ${L2[2]}$ cm?",
                    "Razones " + ", ".join(f"$\\dfrac{{{y}}}{{{x}}}$" for x, y in zip(L, L2)) + ": " +
                    (R("Sí") + f" (LLL, $k={fr(k)}$)" if sim else R("No") + " (las razones no son iguales)"))
        g_ = r.randint(30, 120)
        return (f"Un triángulo tiene lados ${L[0]}$ y ${L[1]}$ cm que forman un ángulo de ${g_}^\\circ$. Otro tiene lados ${L2[0]}$ y ${L2[1]}$ cm "
                f"que forman también ${g_}^\\circ$. ¿Son semejantes? ¿Con qué criterio? Si lo son, ¿cuánto mide el tercer lado del segundo, si en el primero mide ${L[2]}$ cm?",
                (R("Sí") + f", por LAL ($k={fr(k)}$); tercer lado $\\ro{{{N(float(k * L[2]))}}}$ cm") if L2[0] == k * L[0] and L2[1] == k * L[1]
                else R("No") + ": los lados que forman el ángulo no son proporcionales")

    def paralela(d, r):
        ad, db = r.randint(2, 12), r.randint(2, 12)
        bc = (ad + db) * r.randint(1, 4)
        de = Q(ad * bc, ad + db)
        if d == "B":
            return F.con(f"En el $\\triangle ABC$, $\\overline{{DE}}\\parallel\\overline{{BC}}$, $\\overline{{AD}}={ad}$, $\\overline{{AB}}={ad + db}$ y "
                         f"$\\overline{{BC}}={bc}$. Calcula $x=\\overline{{DE}}$.", geo_1m_sem.paralela()), \
                f"$\\dfrac{{x}}{{{bc}}}=\\dfrac{{{ad}}}{{{ad + db}}}$: $x=\\ro{{{N(float(de))}}}$"
        if d == "M":
            return F.con(f"En el $\\triangle ABC$, $\\overline{{DE}}\\parallel\\overline{{BC}}$, $\\overline{{AD}}={ad}$, $\\overline{{DB}}={db}$ y "
                         f"$\\overline{{DE}}={N(float(de))}$. Calcula $\\overline{{BC}}$.", geo_1m_sem.paralela()), \
                f"$\\dfrac{{\\overline{{BC}}}}{{{N(float(de))}}}=\\dfrac{{{ad + db}}}{{{ad}}}$: $\\overline{{BC}}=\\ro{{{bc}}}$"
        ae, ec = r.randint(2, 12), r.randint(2, 12)
        x = Q(ae * db, ad)
        if x.denominator != 1:
            return None
        return F.con(f"En el $\\triangle ABC$, $\\overline{{DE}}\\parallel\\overline{{BC}}$, $\\overline{{AD}}={ad}$, $\\overline{{DB}}={db}$ y "
                     f"$\\overline{{AE}}={ae}$. Calcula $\\overline{{EC}}$ y explica qué teorema usaste.", geo_1m_sem.paralela()), \
            f"Tales: $\\dfrac{{{ad}}}{{{db}}}=\\dfrac{{{ae}}}{{\\overline{{EC}}}}$, $\\overline{{EC}}=\\ro{{{x}}}$"

    def tales(d, r):
        a, b, c = r.randint(2, 12), r.randint(2, 12), r.randint(2, 15)
        dd = Q(b * c, a)
        if dd.denominator > 2:
            return None
        fig = geo_1m_sem.tales()
        if d == "B":
            return F.con(f"$L_1\\parallel L_2\\parallel L_3$, $a={a}$, $b={b}$ y $c={c}$. Calcula $d$.", fig), \
                f"$\\dfrac{{{a}}}{{{b}}}=\\dfrac{{{c}}}{{d}}$: $d=\\ro{{{N(float(dd))}}}$"
        if d == "M":
            x = r.randint(1, 8)
            p_, q_ = r.randint(1, 3), r.randint(1, 3)
            a2, b2 = p_ * x + 1, q_ * x + 2
            c2 = r.randint(2, 6)
            d2 = Q(b2 * c2, a2)
            if d2.denominator != 1:
                return None
            return F.con(f"$L_1\\parallel L_2\\parallel L_3$, $a={a2}$, $c={c2}$ y $d={d2}$. Calcula $b$.", fig), \
                f"$\\dfrac{{{a2}}}{{b}}=\\dfrac{{{c2}}}{{{d2}}}$: $b=\\ro{{{b2}}}$"
        L = r.randint(4, 30)
        p_, q_ = r.randint(1, 7), r.randint(1, 7)
        if p_ == q_:
            return None
        return (f"Explica cómo dividir con regla y compás un segmento de ${L}$ cm en la razón ${p_}:{q_}$ usando el teorema de Tales, y calcula las dos partes.",
                f"Se marcan ${p_ + q_}$ partes iguales en una semirrecta auxiliar y se trazan paralelas: $\\ro{{{N(L * p_ / (p_ + q_))}}}$ cm y "
                f"$\\ro{{{N(L * q_ / (p_ + q_))}}}$ cm")

    def euclides(d, r):
        fig = geo_1m_sem.euclides()
        if d == "B":
            p_, q_ = r.choice([(1, 4), (2, 8), (4, 9), (1, 9), (3, 12), (4, 16), (2, 18), (9, 16), (5, 20), (8, 18), (3, 27), (6, 24), (1, 16), (12, 27)])
            if r.random() < 0.5:
                p_, q_ = q_, p_
            return F.con(f"En el triángulo rectángulo, $p={p_}$ cm y $q={q_}$ cm. Calcula la altura $h$.", fig), \
                f"$h^2=p\\cdot q={p_ * q_}$: $h=\\ro{{{math.isqrt(p_ * q_)}}}$ cm"
        a_, b_, c_ = trio(r, 50)
        p_, q_ = Q(a_ * a_, c_), Q(b_ * b_, c_)
        if d == "M":
            return F.con(f"En el triángulo rectángulo, la hipotenusa mide $c={c_}$ cm y el cateto $a={a_}$ cm. Calcula $p$ y $q$.", fig), \
                f"$a^2=c\\cdot p$: $p=\\dfrac{{{a_ * a_}}}{{{c_}}}=\\ro{{{N(float(p_))}}}$ cm y $q=\\ro{{{N(float(q_))}}}$ cm"
        h = Q(a_ * b_, c_)
        return F.con(f"En el triángulo rectángulo, $a={a_}$ cm y $b={b_}$ cm. Calcula $c$, $p$, $q$ y $h$.", fig), \
            f"$c=\\ro{{{c_}}}$, $p=\\ro{{{N(float(p_))}}}$, $q=\\ro{{{N(float(q_))}}}$ y $h=\\dfrac{{ab}}{{c}}=\\ro{{{N(float(h))}}}$ cm"

    def problemas(d, r):
        if d == "B":
            p_ = r.choice([1.5, 1.6, 1.7, 1.8, 2])
            s_ = r.choice([1, 1.2, 2, 2.5, 3, 4])
            S_ = r.randint(4, 40)
            return F.con(f"Una persona de $p={N(p_)}$ m proyecta una sombra de $s={N(s_)}$ m y, a la misma hora, un poste proyecta $S={S_}$ m. ¿Cuánto mide el poste?",
                         geo_1m_sem.sombras()), f"$\\dfrac{{x}}{{{S_}}}=\\dfrac{{{N(p_)}}}{{{N(s_)}}}$: $x=\\ro{{{N(p_ * S_ / s_)}}}$ m"
        if d == "M":
            o = r.choice([1.5, 1.6, 1.7])
            dd, D_ = r.choice([1, 1.5, 2, 2.5, 3]), r.randint(5, 40)
            return F.con(f"Un espejo en el suelo está a $d={N(dd)}$ m de una persona cuyos ojos están a $o={N(o)}$ m del suelo, y a $D={D_}$ m de un árbol. "
                         f"La persona ve en el espejo la punta del árbol. ¿Cuánto mide el árbol?", geo_1m_sem.espejo()), \
                f"$\\dfrac{{x}}{{{D_}}}=\\dfrac{{{N(o)}}}{{{N(dd)}}}$: $x=\\ro{{{N(o * D_ / dd)}}}$ m"
        n = r.choice([20, 25, 50, 75, 100, 200])
        h = r.randint(2, 30)
        return (f"Una maqueta de un edificio está a escala $1:{n}$ y mide ${h}$ cm de alto. ¿Cuánto mide el edificio? ¿Cuántas veces mayor "
                f"es el área de su fachada que la de la maqueta?",
                f"${h}\\cdot{n}={h * n}$ cm $=\\ro{{{N(h * n / 100)}}}$ m; el área es $\\ro{{{num_(n * n)}}}$ veces mayor")

    return [
        S("01", "Razón de semejanza", "practica", "En figuras semejantes, los lados homólogos son proporcionales.", razon, cols=2, cols_sol=1),
        S("02", "Perímetros, áreas y volúmenes", "practica", "Si la razón es $k$: perímetros por $k$, áreas por $k^2$ y volúmenes por $k^3$.", pav, cols=1, cols_sol=1),
        S("03", "Criterios de semejanza", "practica", "Criterios AA, LAL y LLL.", criterios, cols=1, cols_sol=1),
        S("04", "Paralela a un lado del triángulo", "practica", "Una paralela a un lado forma un triángulo semejante al original (AA).", paralela, cols=2, cols_sol=1),
        S("05", "Teorema de Tales", "practica", "Las paralelas cortan segmentos proporcionales en las transversales.", tales, cols=2, cols_sol=1),
        S("06", "Teorema de Euclides", "practica", "$h^2=pq$, $a^2=cp$ y $b^2=cq$.", euclides, cols=2, cols_sol=1),
        S("07", "Sombras, espejos y escalas", "problema_rutinario", "Identifica los triángulos semejantes del problema.", problemas, cols=1, cols_sol=1),
    ]



def PI3(k, u=""):
    """Como PI, para k racional (fracción en LaTeX si no es entera)."""
    k = Q(k)
    if k.denominator == 1:
        return PI(k, u)
    return f"$\\ro{{{fr(k)}\\pi\\approx{N(float(k) * 3.14)}}}$" + (f" {u}" if u else "")


# ====================================================================== 2M · Esfera
def esf():
    cod = "2M-GEO-ESF"
    F = reg(cod)
    fig = geo_2m_esf.esfera(scale=0.55)

    def elementos(d, r):
        if d == "B":
            rr = r.randint(1, 30)
            return F.con(f"Una esfera tiene radio $r={rr}$ cm. Calcula su diámetro y la longitud de un círculo máximo.", fig), \
                f"$d=\\ro{{{2 * rr}}}$ cm; círculo máximo $2\\pi\\cdot{rr}=$ " + PI(2 * rr, "cm")
        if d == "M":
            rr = r.randint(1, 20)
            return (f"El ecuador de una esfera mide ${2 * rr}\\pi$ cm. Calcula el radio de la esfera y el área de su círculo máximo.",
                    f"$r=\\ro{{{rr}}}$ cm; área $\\pi\\cdot{rr}^2=$ " + PI(rr * rr, "cm$^2$"))
        s_, a, rr = trio(r, 50)
        return (f"Un plano corta una esfera de radio ${rr}$ cm a ${a}$ cm de su centro. ¿Cuál es el radio de la circunferencia de corte?",
                f"$\\sqrt{{{rr}^2-{a}^2}}=\\ro{{{s_}}}$ cm")

    def area(d, r):
        if d == "B":
            rr = r.randint(1, 20)
            return F.con(f"Calcula el área de la esfera de radio $r={rr}$ cm.", fig), f"$4\\pi\\cdot{rr}^2=$ " + PI(4 * rr * rr, "cm$^2$")
        if d == "M":
            dd = 2 * r.randint(1, 20)
            return (f"Calcula el área de una pelota de ${dd}$ cm de diámetro.", f"$r={dd // 2}$: $4\\pi\\cdot{dd // 2}^2=$ " + PI(dd * dd, "cm$^2$"))
        rr = r.randint(1, 20)
        if r.random() < 0.5:
            return (f"Una esfera tiene área ${4 * rr * rr}\\pi$ cm$^2$. Calcula su radio y su volumen.",
                    f"$r^2={rr * rr}$, $r=\\ro{{{rr}}}$ cm; $V=\\dfrac{{4}}{{3}}\\pi\\cdot{rr}^3=$ " + PI3(Q(4 * rr ** 3, 3), "cm$^3$"))
        return F.con(f"Calcula el área total de una semiesfera maciza de radio ${rr}$ cm (incluye la base plana).", geo_2m_esf.semiesfera(scale=0.55)), \
            f"$2\\pi\\cdot{rr}^2+\\pi\\cdot{rr}^2=$ " + PI(3 * rr * rr, "cm$^2$")

    def volumen(d, r):
        if d == "B":
            rr = 3 * r.randint(1, 8)
            return F.con(f"Calcula el volumen de la esfera de radio $r={rr}$ cm.", fig), \
                f"$\\dfrac{{4}}{{3}}\\pi\\cdot{rr}^3=$ " + PI(4 * rr ** 3 // 3, "cm$^3$")
        if d == "M":
            dd = 2 * r.randint(1, 15)
            return (f"Calcula el volumen de una esfera de ${dd}$ cm de diámetro.",
                    f"$r={dd // 2}$: $\\dfrac{{4}}{{3}}\\pi\\cdot{dd // 2}^3=$ " + PI3(Q(4 * (dd // 2) ** 3, 3), "cm$^3$"))
        rr = r.randint(1, 15)
        if r.random() < 0.5:
            return F.con(f"Una esfera de radio ${rr}$ cm está inscrita en un cilindro (radio ${rr}$ y altura ${2 * rr}$ cm). Calcula ambos volúmenes y su razón.",
                         geo_2m_esf.arquimedes()), \
                f"Esfera " + PI3(Q(4 * rr ** 3, 3), "cm$^3$") + ", cilindro " + PI(2 * rr ** 3, "cm$^3$") + ": razón $\\ro{\\dfrac{2}{3}}$"
        return (f"Una esfera tiene volumen $\\dfrac{{{4 * rr ** 3}}}{{3}}\\pi$ cm$^3$. Calcula su radio.",
                f"$r^3={rr ** 3}$: $r=\\ro{{{rr}}}$ cm")

    def semejantes(d, r):
        k = r.choice([2, 3, 4, 5, 10])
        if d == "B":
            r1 = r.randint(1, 10)
            return F.con(f"Dos esferas tienen radios $r_1={r1}$ cm y $r_2={k * r1}$ cm. ¿Cuántas veces mayor es el área de la segunda? ¿Y su volumen?",
                         geo_2m_esf.dos_esferas()), f"Razón ${k}$: área $\\ro{{{k * k}}}$ veces y volumen $\\ro{{{k ** 3}}}$ veces"
        if d == "M":
            A_ = r.randint(2, 40)
            return (f"Dos esferas tienen radios en razón $1:{k}$. Si el área de la menor es ${A_}\\pi$ cm$^2$, ¿cuál es el área de la mayor?",
                    f"${k}^2\\cdot{A_}\\pi=$ " + PI(k * k * A_, "cm$^2$"))
        return (f"El volumen de una esfera es ${k ** 3}$ veces el de otra. ¿En qué razón están sus radios y sus áreas?",
                f"Radios $\\ro{{{k}:1}}$ ($\\sqrt[3]{{{k ** 3}}}={k}$); áreas $\\ro{{{k * k}:1}}$")

    def compuestos(d, r):
        if d == "B":
            rr = r.randint(1, 10)
            a = 2 * rr
            return (f"Una esfera de radio ${rr}$ cm está dentro de una caja cúbica de arista ${a}$ cm que la contiene justo. ¿Qué volumen queda vacío? Usa $\\pi\\approx3{{,}}14$.",
                    f"${a ** 3}-\\dfrac{{4}}{{3}}\\pi\\cdot{rr}^3\\approx\\ro{{{N(a ** 3 - 4 / 3 * 3.14 * rr ** 3)}}}$ cm$^3$")
        if d == "M":
            rr, L = r.randint(1, 6), r.randint(2, 15)
            return F.con(f"Una cápsula es un cilindro de largo $L={L}$ cm y radio $r={rr}$ cm con dos semiesferas en los extremos. Calcula su volumen.",
                         geo_2m_esf.capsula()), \
                f"$\\pi\\cdot{rr}^2\\cdot{L}+\\dfrac{{4}}{{3}}\\pi\\cdot{rr}^3=$ " + PI3(Q(rr * rr * L) + Q(4 * rr ** 3, 3), "cm$^3$")
        rr, h = r.randint(2, 6), r.randint(6, 15)
        fig2 = geo3d.T(geo3d.cono_cmd(1.0, -2.4, 0, 0, nom_r="r", nom_h="h", nom_g="") +
                       "\n\\filldraw[fill=azul!12] (-1,0) arc (180:0:1 and 1) arc (0:-180:1 and 0.35);", 0.55)
        return F.con(f"Un helado es un cono de radio $r={rr}$ cm y altura $h={h}$ cm, lleno, con media esfera del mismo radio encima. Calcula el volumen total.", fig2), \
            f"$\\dfrac{{\\pi\\cdot{rr}^2\\cdot{h}}}{{3}}+\\dfrac{{2}}{{3}}\\pi\\cdot{rr}^3=$ " + PI3(Q(rr * rr * h, 3) + Q(2 * rr ** 3, 3), "cm$^3$")

    return [
        S("01", "Elementos de la esfera", "practica", "El círculo máximo tiene el mismo radio que la esfera.", elementos, cols=2, cols_sol=1),
        S("02", "Área de la esfera", "practica", "$A=4\\pi r^2$.", area, cols=2, cols_sol=1),
        S("03", "Volumen de la esfera", "practica", "$V=\\dfrac{4}{3}\\pi r^3$.", volumen, cols=2, cols_sol=1),
        S("04", "Esferas semejantes", "practica", "Si los radios están en razón $k$, las áreas están en razón $k^2$ y los volúmenes en razón $k^3$.", semejantes, cols=2, cols_sol=1),
        S("05", "Cuerpos compuestos y problemas", "problema_rutinario", "Suma o resta volúmenes de cuerpos conocidos.", compuestos, cols=1, cols_sol=1),
    ]


NOT = {30: ("\\dfrac{1}{2}", "\\dfrac{\\sqrt3}{2}", "\\dfrac{\\sqrt3}{3}"), 45: ("\\dfrac{\\sqrt2}{2}", "\\dfrac{\\sqrt2}{2}", "1"),
       60: ("\\dfrac{\\sqrt3}{2}", "\\dfrac{1}{2}", "\\sqrt3")}
NOTV = {30: (Q(1, 2), None, None), 60: (None, Q(1, 2), None), 45: (None, None, Q(1))}


def tri_rect_nom(r, nombres, alfa=None, lados=None, ang=None, scale=0.6):
    """Triángulo rectángulo en el tercer vértice (nombres[2]) con ángulo alfa en el primero."""
    alfa = alfa or r.randint(28, 62)
    pts = [(0, 0), (3.6, 0), (3.6, 3.6 * math.tan(math.radians(alfa)))]
    if pts[2][1] > 3.2:
        k = 3.2 / pts[2][1]
        pts = [(x * k, y * k) for x, y in pts]
    pts = [pts[0], pts[2], pts[1]]
    return poli(pts, nombres, scale, rectos=(2,), lados=lados, angulos=ang)


# ====================================================================== 2M · Trigonometría
def trig():
    cod = "2M-GEO-TRIG"
    F = reg(cod)

    def nombres(d, r):
        X, Y, Z = r.sample("ABCDEFGHJKLMNPQRSTUV", 3)
        fig = tri_rect_nom(r, [X, Y, Z], ang={0: "\\alpha", 1: "\\beta"})
        if d == "B":
            return F.con(f"El $\\triangle {X}{Y}{Z}$ es rectángulo en ${Z}$. Nombra la hipotenusa, el cateto opuesto a $\\alpha$ y el cateto adyacente a $\\alpha$.", fig), \
                f"Hipotenusa $\\ro{{\\overline{{{X}{Y}}}}}$; opuesto $\\ro{{\\overline{{{Y}{Z}}}}}$; adyacente $\\ro{{\\overline{{{X}{Z}}}}}$"
        if d == "M":
            a = r.randint(15, 75)
            return F.con(f"El $\\triangle {X}{Y}{Z}$ es rectángulo en ${Z}$. ¿Qué cateto es opuesto a $\\beta$ y cuál es adyacente a $\\beta$? Si $\\alpha={a}^\\circ$, ¿cuánto mide $\\beta$?", fig), \
                f"Opuesto $\\ro{{\\overline{{{X}{Z}}}}}$, adyacente $\\ro{{\\overline{{{Y}{Z}}}}}$; $\\beta=\\ro{{{90 - a}^\\circ}}$"
        return F.con(f"El $\\triangle {X}{Y}{Z}$ es rectángulo en ${Z}$. Escribe $\\tan\\alpha$ y $\\tan\\beta$ con los lados. ¿Qué relación hay entre ellas?", fig), \
            f"$\\tan\\alpha=\\dfrac{{\\overline{{{Y}{Z}}}}}{{\\overline{{{X}{Z}}}}}$, $\\tan\\beta=\\dfrac{{\\overline{{{X}{Z}}}}}{{\\overline{{{Y}{Z}}}}}$: son \\ro{{recíprocas}}"

    def razones(d, r):
        a, b, c = trio(r, 60)
        fig = geo_2m_trig.triangulo(scale=0.6)
        if d == "B":
            return F.con(f"En la figura, $a={a}$, $b={b}$ y $c={c}$. Calcula ${SEN}\\alpha$, $\\cos\\alpha$ y $\\tan\\alpha$.", fig), \
                f"$\\ro{{{fr(Q(a, c))}}}$, $\\ro{{{fr(Q(b, c))}}}$ y $\\ro{{{fr(Q(a, b))}}}$"
        if d == "M":
            return F.con(f"En la figura, $c={c}$ y $b={b}$. Calcula $a$ y luego ${SEN}\\beta$, $\\cos\\beta$ y $\\tan\\beta$.", fig), \
                f"$a={a}$: $\\ro{{{fr(Q(b, c))}}}$, $\\ro{{{fr(Q(a, c))}}}$ y $\\ro{{{fr(Q(b, a))}}}$"
        a, c = sorted(r.sample(range(1, 12), 2))
        b2 = c * c - a * a
        if math.isqrt(b2) ** 2 == b2:
            return None
        rz, _ = raiz(b2)
        return (f"Si $\\alpha$ es agudo y ${SEN}\\alpha=\\dfrac{{{a}}}{{{c}}}$, calcula $\\cos\\alpha$ y $\\tan\\alpha$ dibujando un triángulo rectángulo.",
                f"Adyacente $\\sqrt{{{c * c}-{a * a}}}={rz}$: $\\cos\\alpha=\\ro{{\\dfrac{{{rz}}}{{{c}}}}}$ y $\\tan\\alpha=\\ro{{\\dfrac{{{a}}}{{{rz}}}}}$")

    def notables(d, r):
        if d == "B":
            g_ = r.choice([30, 45, 60])
            f_ = r.randrange(3)
            nom = [SEN, "\\cos", "\\tan"][f_]
            return f"Escribe el valor exacto de ${nom}{g_}^\\circ$.", f"$\\ro{{{NOT[g_][f_]}}}$"
        val = {(30, 0): Q(1, 2), (60, 1): Q(1, 2), (45, 2): Q(1), (90, 0): Q(1), (0, 1): Q(1)}
        if d == "M":
            terms = []
            tot = Q(0)
            for _ in range(2):
                (g_, f_), v = r.choice(list(val.items())[:3])
                k = r.randint(1, 5)
                terms.append(f"{k if k > 1 else ''}{[SEN, '\\cos', '\\tan'][f_]}{g_}^\\circ")
                tot += k * v
            return f"Calcula ${'+'.join(terms)}$.", f"$\\ro{{{fr(tot)}}}$"
        g_ = r.choice([30, 45, 60])
        f_ = r.randrange(3)
        nom = [SEN, "\\cos", "\\tan"][f_]
        k = r.choice([2, 3])
        return (f"Encuentra el ángulo agudo $x$ tal que ${nom}(x)={NOT[g_][f_]}$ y luego calcula ${nom}({k}x)$ si ${k}x<90^\\circ$ "
                f"(si no, explica por qué no está en la tabla).",
                f"$x=\\ro{{{g_}^\\circ}}$; " + (f"${nom}{k * g_}^\\circ=\\ro{{{NOT[k * g_][f_]}}}$" if k * g_ in NOT else f"${k * g_}^\\circ$ no es agudo o no es notable"))

    def lados(d, r):
        g_ = r.choice([30, 45, 60])
        c = r.randint(2, 30)
        fig = geo_2m_trig.triangulo(scale=0.6)
        if d == "B":
            k = r.choice(["sen", "cos"])
            if k == "sen":
                return F.con(f"Si $c={c}$ y $\\alpha={g_}^\\circ$, calcula $a$.", fig), \
                    f"$a=c\\cdot{SEN}{g_}^\\circ={c}\\cdot{NOT[g_][0]}=\\ro{{{_mult(c, g_, 0)}}}$"
            return F.con(f"Si $c={c}$ y $\\alpha={g_}^\\circ$, calcula $b$.", fig), \
                f"$b=c\\cdot\\cos{g_}^\\circ={c}\\cdot{NOT[g_][1]}=\\ro{{{_mult(c, g_, 1)}}}$"
        if d == "M":
            b = r.randint(2, 30)
            return F.con(f"Si $b={b}$ y $\\alpha={g_}^\\circ$, calcula $a$.", fig), \
                f"$a=b\\cdot\\tan{g_}^\\circ={b}\\cdot{NOT[g_][2]}=\\ro{{{_mult(b, g_, 2)}}}$"
        al = r.choice([20, 25, 35, 40, 50, 55, 65, 70])
        c = r.randint(5, 40)
        sv, cv = round(math.sin(math.radians(al)), 2), round(math.cos(math.radians(al)), 2)
        return F.con(f"Si $c={c}$ y $\\alpha={al}^\\circ$, calcula $a$ y $b$. Usa ${SEN}{al}^\\circ\\approx{N(sv)}$ y $\\cos{al}^\\circ\\approx{N(cv)}$.", fig), \
            f"$a\\approx{c}\\cdot{N(sv)}=\\ro{{{N(c * sv)}}}$ y $b\\approx{c}\\cdot{N(cv)}=\\ro{{{N(c * cv)}}}$"

    def angulos(d, r):
        fig = geo_2m_trig.triangulo(scale=0.6)
        if d == "B":
            g_ = r.choice([30, 45, 60])
            k = r.randint(1, 12)
            if g_ == 45:
                return F.con(f"Si $a={k}$ y $b={k}$, ¿cuánto mide $\\alpha$?", fig), f"$\\tan\\alpha=1$: $\\alpha=\\ro{{45^\\circ}}$"
            if g_ == 30:
                return F.con(f"Si $a={k}$ y $c={2 * k}$, ¿cuánto mide $\\alpha$?", fig), f"${SEN}\\alpha=\\dfrac{{1}}{{2}}$: $\\alpha=\\ro{{30^\\circ}}$"
            return F.con(f"Si $b={k}$ y $c={2 * k}$, ¿cuánto mide $\\alpha$?", fig), f"$\\cos\\alpha=\\dfrac{{1}}{{2}}$: $\\alpha=\\ro{{60^\\circ}}$"
        a, b = r.randint(1, 20), r.randint(1, 20)
        if a == b:
            return None
        if d == "M":
            al = math.degrees(math.atan(a / b))
            return F.con(f"Si $a={a}$ y $b={b}$, calcula $\\alpha$ con la calculadora ($\\tan^{{-1}}$) y luego $\\beta$. Aproxima a la décima.", fig), \
                f"$\\tan\\alpha=\\dfrac{{{a}}}{{{b}}}$: $\\alpha\\approx\\ro{{{N(al, 1)}^\\circ}}$ y $\\beta\\approx\\ro{{{N(90 - round(al, 1), 1)}^\\circ}}$"
        L, W = max(a, b), min(a, b)
        al = math.degrees(math.atan(W / L))
        return (f"Un rectángulo mide ${L}\\times{W}$ cm. ¿Qué ángulo forma su diagonal con el lado mayor? Aproxima a la décima de grado.",
                f"$\\tan\\alpha=\\dfrac{{{W}}}{{{L}}}$: $\\alpha\\approx\\ro{{{N(al, 1)}^\\circ}}$")

    def identidades(d, r):
        a, b, c = trio(r, 100)
        if d == "B":
            return (f"Si ${SEN}\\alpha=\\dfrac{{{a}}}{{{c}}}$ y $\\alpha$ es agudo, calcula $\\cos\\alpha$ usando ${SEN}^2\\alpha+\\cos^2\\alpha=1$.",
                    f"$\\cos^2\\alpha=1-\\dfrac{{{a * a}}}{{{c * c}}}=\\dfrac{{{b * b}}}{{{c * c}}}$: $\\cos\\alpha=\\ro{{{fr(Q(b, c))}}}$")
        if d == "M":
            return (f"Si $\\cos\\alpha=\\dfrac{{{b}}}{{{c}}}$ y $\\alpha$ es agudo, calcula ${SEN}\\alpha$ y $\\tan\\alpha=\\dfrac{{{SEN}\\alpha}}{{\\cos\\alpha}}$.",
                    f"${SEN}\\alpha=\\ro{{{fr(Q(a, c))}}}$ y $\\tan\\alpha=\\ro{{{fr(Q(a, b))}}}$")
        return (f"Si $\\tan\\alpha=\\dfrac{{{a}}}{{{b}}}$ y $\\alpha$ es agudo, calcula ${SEN}\\alpha$ y $\\cos\\alpha$, y comprueba que ${SEN}^2\\alpha+\\cos^2\\alpha=1$.",
                f"Hipotenusa $\\sqrt{{{a * a}+{b * b}}}={c}$: ${SEN}\\alpha=\\ro{{{fr(Q(a, c))}}}$, $\\cos\\alpha=\\ro{{{fr(Q(b, c))}}}$; "
                f"$\\dfrac{{{a * a}+{b * b}}}{{{c * c}}}=1$")

    def problemas(d, r):
        if d == "B":
            g_ = r.choice([30, 45, 60])
            dd = r.randint(5, 60)
            return F.con(f"Desde un punto $P$ a $d={dd}$ m de un edificio se ve su parte alta con un ángulo de elevación $\\alpha={g_}^\\circ$. ¿Cuál es la altura $x$ del edificio?",
                         geo_2m_trig.elevacion()), f"$x={dd}\\cdot\\tan{g_}^\\circ=\\ro{{{_mult(dd, g_, 2)}}}$ m"
        if d == "M":
            g_ = r.choice([30, 45, 60])
            L = r.randint(2, 12)
            return F.con(f"Una escalera de $\\ell={L}$ m forma un ángulo $\\alpha={g_}^\\circ$ con el suelo. ¿A qué altura $x$ toca la pared?",
                         geo_2m_trig.escalera()), f"$x={L}\\cdot{SEN}{g_}^\\circ=\\ro{{{_mult(L, g_, 0)}}}$ m"
        k = r.choice(["dep", "comp"])
        if k == "dep":
            al = r.choice([20, 25, 35, 40, 50])
            h = r.randint(10, 120)
            tv = round(math.tan(math.radians(al)), 2)
            return F.con(f"Desde lo alto de un faro de ${h}$ m se ve un bote con un ángulo de depresión $\\alpha={al}^\\circ$. ¿A qué distancia del faro está el bote? "
                         f"Usa $\\tan{al}^\\circ\\approx{N(tv)}$.", geo_2m_trig.elevacion(depresion=True)), \
                f"$d=\\dfrac{{{h}}}{{\\tan{al}^\\circ}}\\approx\\dfrac{{{h}}}{{{N(tv)}}}\\approx\\ro{{{N(h / tv, 1)}}}$ m"
        g_ = r.choice([30, 45, 60])
        v = r.randint(2, 40)
        return F.con(f"Un vector $\\vec v$ de módulo ${v}$ forma un ángulo $\\theta={g_}^\\circ$ con el eje $x$. Calcula sus componentes $v_x$ y $v_y$.",
                     geo_2m_trig.componentes()), \
            f"$v_x={v}\\cos{g_}^\\circ=\\ro{{{_mult(v, g_, 1)}}}$ y $v_y={v}\\,{SEN}{g_}^\\circ=\\ro{{{_mult(v, g_, 0)}}}$"

    return [
        S("01", "Catetos, hipotenusa y ángulos agudos", "representacion", "Los catetos se nombran según el ángulo de referencia: opuesto o adyacente.", nombres, cols=2, cols_sol=1),
        S("02", "Razones trigonométricas", "practica", f"${SEN}\\alpha=\\dfrac{{\\text{{opuesto}}}}{{\\text{{hipotenusa}}}}$, $\\cos\\alpha=\\dfrac{{\\text{{adyacente}}}}{{\\text{{hipotenusa}}}}$, $\\tan\\alpha=\\dfrac{{\\text{{opuesto}}}}{{\\text{{adyacente}}}}$.", razones, cols=2, cols_sol=1),
        S("03", "Valores de los ángulos notables", "practica", "Usa los triángulos de $30^\\circ$-$60^\\circ$ y $45^\\circ$.", notables, cols=2, cols_sol=1),
        S("04", "Calcular lados", "practica", "Elige la razón que relaciona el lado conocido con el que buscas.", lados, cols=2, cols_sol=1),
        S("05", "Calcular ángulos", "practica", "Calcula una razón con los lados y busca el ángulo (tabla o calculadora).", angulos, cols=2, cols_sol=1),
        S("06", "Identidad fundamental", "practica", f"${SEN}^2\\alpha+\\cos^2\\alpha=1$ y $\\tan\\alpha=\\dfrac{{{SEN}\\alpha}}{{\\cos\\alpha}}$.", identidades, cols=1, cols_sol=1),
        S("07", "Elevación, depresión y componentes", "problema_rutinario", "Dibuja el triángulo rectángulo y ubica el ángulo dado.", problemas, cols=1, cols_sol=1),
    ]


def _mult(k, g_, f_):
    """k · razón notable (f_: 0 sen, 1 cos, 2 tan) en forma exacta."""
    tab = {(30, 0): (Q(1, 2), 1), (30, 1): (Q(1, 2), 3), (30, 2): (Q(1, 3), 3), (45, 0): (Q(1, 2), 2), (45, 1): (Q(1, 2), 2),
           (45, 2): (Q(1), 1), (60, 0): (Q(1, 2), 3), (60, 1): (Q(1, 2), 1), (60, 2): (Q(1), 3)}
    c, rad = tab[(g_, f_)]
    v = c * k
    if rad == 1:
        return N(float(v))
    t = (fr(v) if v != 1 else "") + f"\\sqrt{rad}"
    return t + f"\\approx{N(float(v) * math.sqrt(rad))}"


def vfig(vecs, extra_pts=(), scale=0.4):
    """vecs: [(origen, extremo, nombre, color)] -> plano con los vectores."""
    pts = [p for o, e, _, _ in vecs for p in (o, e)] + list(extra_pts)
    xm, xM, ym, yM = caja_plano(pts)
    return geo_2m_vec.vplano(xm, xM, ym, yM, [(o, e, n, c, "above left") for o, e, n, c in vecs], scale=scale)


def nv(r, lo=-6, hi=6):
    while True:
        v = (r.randint(lo, hi), r.randint(lo, hi))
        if v != (0, 0):
            return v


def lc(a, b, x="\\vec u", y="\\vec v"):
    """a·x + b·y sin coeficientes 1 ni ceros (a y b enteros)."""
    t = lambda c, v: "" if c == 0 else ("" if c == 1 else "-" if c == -1 else str(c)) + v  # noqa: E731
    p, q = t(a, x), t(b, y)
    if not p:
        return q or "0"
    return p + ("" if not q else q if q.startswith("-") else "+" + q)


def mod(v):
    n = v[0] ** 2 + v[1] ** 2
    rz, val = raiz(n)
    return rz, val, n


# ====================================================================== 2M · Vectores
def vec():
    cod = "2M-GEO-VEC"
    F = reg(cod)

    def escalares(d, r):
        L = [("la masa de una mochila", "escalar"), ("la velocidad de un avión que va al norte", "vectorial"), ("la temperatura de una sala", "escalar"),
             ("la fuerza con que se empuja un carro", "vectorial"), ("el tiempo de un recreo", "escalar"), ("el desplazamiento de un barco", "vectorial"),
             ("el volumen de una botella", "escalar"), ("el peso de una caja", "vectorial"), ("la distancia recorrida por un corredor", "escalar"),
             ("la aceleración de un auto al frenar", "vectorial"), ("la rapidez de una bicicleta", "escalar"), ("el área de una cancha", "escalar"),
             ("la fuerza del viento sobre una vela", "vectorial"), ("la densidad del agua", "escalar")]
        x = r.sample(L, 3 if d == "B" else 4)
        return ("Clasifica cada magnitud como escalar o vectorial: " + "; ".join(t for t, _ in x) + ".",
                "; ".join(f"{t}: {R(k)}" for t, k in x))

    def componentes(d, r):
        o = (r.randint(-4, 3), r.randint(-4, 3))
        v = nv(r)
        e = (o[0] + v[0], o[1] + v[1])
        rz, val, n = mod(v)
        if d == "B":
            return F.con("Escribe las componentes del vector $\\vec v$ de la figura.", vfig([(o, e, "\\vec v", "a")])), f"$\\vec v=\\ro{{{pc(v)}}}$"
        if d == "M":
            return F.con("Escribe las componentes de $\\vec v$ y calcula su módulo.", vfig([(o, e, "\\vec v", "a")])), \
                f"$\\vec v={pc(v)}$, $|\\vec v|=\\sqrt{{{n}}}=\\ro{{{rz}" + (f"\\approx{N(val)}" if "sqrt" in rz else "") + "}$"
        A_, B_ = o, e
        return (f"Calcula las componentes y el módulo del vector $\\overrightarrow{{AB}}$ con $A{pc(A_)}$ y $B{pc(B_)}$.",
                f"$\\overrightarrow{{AB}}={pc(v)}$, $|\\overrightarrow{{AB}}|=\\sqrt{{{n}}}=\\ro{{{rz}" + (f"\\approx{N(val)}" if "sqrt" in rz else "") + "}$")

    def suma(d, r, resta=False):
        u, v = nv(r, -5, 5), nv(r, -5, 5)
        w = (u[0] - v[0], u[1] - v[1]) if resta else (u[0] + v[0], u[1] + v[1])
        op = "-" if resta else "+"
        if d == "B":
            return (f"Si $\\vec u={pc(u)}$ y $\\vec v={pc(v)}$, calcula $\\vec u{op}\\vec v$.", f"$\\ro{{{pc(w)}}}$")
        if d == "M":
            o = (0, 0)
            fig = vfig([(o, u, "\\vec u", "a"), (o, v, "\\vec v", "r")])
            return F.con(f"Lee las componentes de $\\vec u$ y $\\vec v$ en la figura y calcula $\\vec u{op}\\vec v$. Dibuja el resultado.", fig), \
                f"${pc(u)}{op}{pc(v)}=\\ro{{{pc(w)}}}$"
        k, m = r.randint(2, 4), r.randint(2, 4)
        w = (k * u[0] - m * v[0], k * u[1] - m * v[1]) if resta else (k * u[0] + m * v[0], k * u[1] + m * v[1])
        rz, val, n = mod(w)
        return (f"Si $\\vec u={pc(u)}$ y $\\vec v={pc(v)}$, calcula ${k}\\vec u{op}{m}\\vec v$ y su módulo.",
                f"$\\ro{{{pc(w)}}}$, módulo $\\sqrt{{{n}}}=\\ro{{{rz}" + (f"\\approx{N(val)}" if "sqrt" in rz else "") + "}$")

    def escalar(d, r):
        v = nv(r, -6, 6)
        if d == "B":
            k = r.choice([2, 3, -1, -2, 4, Q(1, 2)])
            if Q(v[0] * k).denominator != 1 or Q(v[1] * k).denominator != 1:
                return None
            return (f"Si $\\vec v={pc(v)}$, calcula ${fr(k)}\\vec v$." if k != -1 else f"Si $\\vec v={pc(v)}$, calcula $-\\vec v$.",
                    f"$\\ro{{{pq((k * v[0], k * v[1]))}}}$")
        if d == "M":
            k = r.choice([2, 3, -2, -3, Q(1, 2), Q(3, 2)])
            w = (k * v[0], k * v[1])
            par = r.random() < 0.55
            if not par:
                w = (w[0] + r.choice([1, -1]), w[1])
            if any(Q(c).denominator != 1 for c in w):
                return None
            return (f"¿Son paralelos $\\vec u={pc(v)}$ y $\\vec w={pq(w)}$?",
                    (R("Sí") + f": $\\vec w={fr(k)}\\vec u$" if par else R("No") + ": las razones entre componentes no son iguales"))
        a, b = v
        if a == 0 or b == 0:
            return None
        k = r.choice([2, 3, -2, 4])
        return (f"Encuentra $m$ para que $\\vec u={pc(v)}$ y $\\vec w=(m,{k * b})$ sean paralelos.",
                f"$\\dfrac{{m}}{{{a}}}=\\dfrac{{{k * b}}}{{{b}}}$: $m=\\ro{{{k * a}}}$")

    def unitario(d, r):
        a, b, c = r.choice(TRIOS[:6])
        sa, sb = r.choice([1, -1]), r.choice([1, -1])
        v = (sa * a, sb * b) if r.random() < 0.5 else (sa * b, sb * a)
        k = r.randint(1, 4)
        v = (k * v[0], k * v[1])
        c = k * c
        if d == "B":
            return (f"Calcula el módulo de $\\vec v={pc(v)}$.", f"$\\sqrt{{{v[0] ** 2}+{v[1] ** 2}}}=\\ro{{{c}}}$")
        if d == "M":
            return (f"Calcula el vector unitario en la dirección de $\\vec v={pc(v)}$.",
                    f"$|\\vec v|={c}$: $\\ro{{\\left({fr(Q(v[0], c))},{fr(Q(v[1], c))}\\right)}}$")
        L = r.randint(2, 20)
        return (f"Encuentra el vector de módulo ${L}$ con la misma dirección y sentido que $\\vec v={pc(v)}$.",
                f"${L}\\cdot\\dfrac{{\\vec v}}{{{c}}}=\\ro{{\\left({fr(Q(L * v[0], c))},{fr(Q(L * v[1], c))}\\right)}}$")

    def combinacion(d, r):
        while True:
            u, v = nv(r, -4, 4), nv(r, -4, 4)
            if u[0] * v[1] - u[1] * v[0] != 0:
                break
        a, b = r.randint(-3, 4), r.randint(-3, 4)
        if a == 0 or b == 0:
            return None
        w = (a * u[0] + b * v[0], a * u[1] + b * v[1])
        if d == "B":
            return (f"Si $\\vec u={pc(u)}$ y $\\vec v={pc(v)}$, calcula ${lc(a, b)}$.",
                    f"$\\ro{{{pc(w)}}}$")
        if d == "M":
            if abs(w[0]) > 8 or abs(w[1]) > 8:
                return None
            fig = vfig([((0, 0), u, "\\vec u", "a"), ((0, 0), v, "\\vec v", "r"), ((0, 0), w, "\\vec w", "v")])
            return F.con("Escribe $\\vec w$ como combinación lineal de $\\vec u$ y $\\vec v$, leyendo las componentes en la figura.", fig), \
                f"$k{pc(u)}+m{pc(v)}={pc(w)}$: $\\vec w=\\ro{{{lc(a, b)}}}$"
        return (f"Encuentra $k$ y $m$ tales que $k{pc(u)}+m{pc(v)}={pc(w)}$.",
                f"Sistema ${lc(u[0], v[0], 'k', 'm')}={w[0]}$, ${lc(u[1], v[1], 'k', 'm')}={w[1]}$: $k=\\ro{{{a}}}$, $m=\\ro{{{b}}}$")

    def problemas(d, r):
        if d == "B":
            e, n = r.randint(1, 12), r.randint(1, 12)
            o, s_ = r.randint(1, 12), r.randint(1, 12)
            dx, dy = e - o, n - s_
            rz, val, nn = mod((dx, dy))
            return (f"Un dron avanza ${e}$ m al este, ${n}$ m al norte, ${o}$ m al oeste y ${s_}$ m al sur. ¿Cuál es su desplazamiento total como vector (este $=x$, norte $=y$)?",
                    f"$({e}-{o},{n}-{s_})=\\ro{{{pc((dx, dy))}}}$")
        if d == "M":
            a, b, c = trio(r, 60)
            return (f"Dos personas tiran de una caja: una con ${a}$ N hacia el este y otra con ${b}$ N hacia el norte. ¿Cuál es el módulo de la fuerza resultante?",
                    f"$\\sqrt{{{a}^2+{b}^2}}=\\ro{{{c}}}$ N")
        vb, vr = r.randint(3, 12), r.randint(1, 6)
        rz, val, n = mod((vb, vr))
        return (f"Un bote cruza un río a ${vb}$ km/h perpendicular a la orilla y la corriente lo arrastra a ${vr}$ km/h. ¿Cuál es su velocidad resultante (vector y rapidez)?",
                f"$\\vec v=\\ro{{{pc((vr, vb))}}}$ (corriente en $x$), rapidez $\\sqrt{{{n}}}\\approx\\ro{{{N(val)}}}$ km/h")

    return [
        S("01", "Escalares y vectores", "practica", "Una magnitud vectorial necesita módulo, dirección y sentido.", lim(escalares, 6), cols=1, cols_sol=1, difs="BM"),
        S("02", "Componentes y módulo", "representacion", "$\\vec v=(x,y)$ y $|\\vec v|=\\sqrt{x^2+y^2}$.", componentes, cols=2, cols_sol=1),
        S("03", "Adición de vectores", "practica", "Se suman componente a componente.", suma, cols=2, cols_sol=1),
        S("04", "Sustracción de vectores", "practica", "Se restan componente a componente.", lambda d, r: suma(d, r, True), cols=2, cols_sol=1),
        S("05", "Producto por un escalar y paralelismo", "practica", "$k\\vec v=(kx,ky)$; dos vectores son paralelos si uno es múltiplo del otro.", escalar, cols=1, cols_sol=1),
        S("06", "Vector unitario", "practica", "El unitario de $\\vec v$ es $\\dfrac{\\vec v}{|\\vec v|}$.", unitario, cols=1, cols_sol=1),
        S("07", "Combinación lineal", "practica", "Iguala componente a componente y resuelve el sistema.", combinacion, cols=2, cols_sol=1),
        S("08", "Problemas con vectores", "problema_rutinario", "Representa cada desplazamiento, fuerza o velocidad como un vector.", problemas, cols=1, cols_sol=1),
    ]


# ====================================================================== 3M · Ángulos y relaciones métricas en la circunferencia
def circ3():
    cod = "3M-GEO-CIRC"
    F = reg(cod)
    C3 = geo_3m_circ

    def fig_inscrito(th, s, u, centro=True, marca="\\beta", marca_o="\\alpha"):
        F_ = C3.Circ(0.75, pos_o="above right=1pt" if centro else "below left")
        F_.en("A", s)
        F_.en("B", s + th)
        F_.en("P", s + th + (360 - th) * u)
        F_.seg(("A", "P", "B"))
        if centro:
            F_.seg(("A", "O", "B"))
            F_.arco("O", "A", "B", marca_o, r=5)
        F_.arco("P", "A", "B", marca, r=6)
        return F_.tex()

    def elementos(d, r):
        a, b, c = trio(r, 40)
        if d == "B":
            return F.con(f"En una circunferencia de radio ${c}$ cm, una cuerda está a ${a}$ cm del centro. ¿Cuánto mide la cuerda?",
                         C3.elementos()), f"Media cuerda $\\sqrt{{{c}^2-{a}^2}}={b}$: cuerda $\\ro{{{2 * b}}}$ cm"
        if d == "M":
            return F.con(f"Desde un punto $P$ a ${c}$ cm del centro de una circunferencia de radio ${a}$ cm se trazan las tangentes. ¿Cuánto mide cada segmento tangente $\\overline{{PT_1}}$?",
                         C3.tangentes_ext()), f"El radio es perpendicular a la tangente: $\\sqrt{{{c}^2-{a}^2}}=\\ro{{{b}}}$ cm (ambos iguales)"
        return (f"Una cuerda de ${2 * b}$ cm está a ${a}$ cm del centro de una circunferencia. ¿Cuál es el radio? ¿A qué distancia del centro está una cuerda de ${2 * a}$ cm?",
                f"$r=\\sqrt{{{b}^2+{a}^2}}=\\ro{{{c}}}$ cm; la otra cuerda está a $\\sqrt{{{c}^2-{a}^2}}=\\ro{{{b}}}$ cm")

    def inscrito(d, r):
        th = 2 * r.randint(15, 80)
        s = r.randint(0, 359)
        u = r.uniform(0.25, 0.75)
        if d == "B":
            return F.con(f"Si el ángulo del centro $\\alpha={th}^\\circ$, calcula el ángulo inscrito $\\beta$.", fig_inscrito(th, s, u)), \
                f"$\\beta=\\dfrac{{\\alpha}}{{2}}=\\ro{{{th // 2}^\\circ}}$"
        if d == "M":
            return F.con(f"Si el ángulo inscrito $\\beta={th // 2}^\\circ$, calcula el ángulo del centro $\\alpha$ y la medida del arco $AB$ que abarcan.",
                         fig_inscrito(th, s, u)), f"$\\alpha=2\\beta=\\ro{{{th}^\\circ}}$ y el arco mide $\\ro{{{th}^\\circ}}$"
        x = r.randint(4, 20)
        p_, q_ = r.randint(2, 6), r.randint(1, 5)
        c1 = r.randint(-10, 20)
        beta = p_ * x + c1
        c2 = 2 * beta - q_ * x
        if not 10 <= beta <= 80 or q_ == 2 * p_:
            return None
        return F.con(f"El ángulo del centro mide $\\alpha=({expr(q_, c2)})^\\circ$ y el inscrito $\\beta=({expr(p_, c1)})^\\circ$. Calcula $x$ y ambos ángulos.",
                     fig_inscrito(2 * beta, s, u)), \
            f"$\\alpha=2\\beta$: ${expr(q_, c2)}=2({expr(p_, c1)})$, $x=\\ro{{{x}}}$; $\\beta=\\ro{{{beta}^\\circ}}$ y $\\alpha=\\ro{{{2 * beta}^\\circ}}$"

    def thales(d, r):
        g_ = r.randint(15, 75)
        s = r.randint(-20, 20)
        F_ = C3.Circ(0.75)
        F_.en("A", 180 + s)
        F_.en("B", s)
        F_.en("P", s + 2 * g_)
        F_.seg(("A", "B"), ("A", "P", "B"))
        F_.arco("A", "B", "P", "x", r=6)
        F_.arco("B", "P", "A", "y", r=6)
        fig = F_.tex()
        if d == "M":
            return F.con(f"$\\overline{{AB}}$ es diámetro y $y={g_}^\\circ$. Calcula el ángulo en $P$ y $x$.", fig), \
                f"$\\angle APB=\\ro{{90^\\circ}}$ (inscrito en una semicircunferencia) y $x=\\ro{{{90 - g_}^\\circ}}$"
        k = r.choice([2, 3, 4, 5, 8])
        return F.con(f"$\\overline{{AB}}$ es diámetro y $x$ mide {k} veces $y$. Calcula $x$ e $y$.", fig), \
            f"$\\angle APB=90^\\circ$, así que $x+y=90^\\circ$: $y=\\ro{{{G(Q(90, k + 1))}}}$ y $x=\\ro{{{G(Q(90 * k, k + 1))}}}$"

    def angulos_otros(d, r):
        if d == "B":
            arc = 2 * r.randint(20, 100)
            return F.con(f"El ángulo semiinscrito $x$ (entre la tangente y la cuerda $\\overline{{AB}}$) abarca un arco de ${arc}^\\circ$. Calcula $x$.",
                         C3.semiinscrito()), f"$x=\\dfrac{{{arc}^\\circ}}{{2}}=\\ro{{{arc // 2}^\\circ}}$"
        if d == "M":
            a1, a2 = r.randint(30, 140), r.randint(30, 140)
            if a1 + a2 > 300 or (a1 + a2) % 2:
                return None
            s = r.randint(0, 359)
            b1 = r.randint(20, 360 - a1 - a2 - 20) if 360 - a1 - a2 > 40 else None
            if b1 is None:
                return None
            F_ = C3.Circ(0.75, centro=False)
            angs = {"A": s, "B": s + a1, "C": s + a1 + b1, "D": s + a1 + b1 + a2}
            for n, ang in angs.items():
                F_.en(n, ang)
            F_.seg(("A", "C"), ("B", "D"))
            P = C3._cruce((angs["A"], angs["C"]), (angs["B"], angs["D"]))
            F_.pt("P", *P)
            F_.draw("\\fill (P) circle (1.1pt);")
            F_.arco("P", "A", "B", "x", r=5)
            return F.con(f"Las cuerdas $\\overline{{AC}}$ y $\\overline{{BD}}$ se cortan en $P$. Si el arco $AB$ mide ${a1}^\\circ$ y el arco $CD$ mide ${a2}^\\circ$, calcula $x$.",
                         F_.tex()), f"$x=\\dfrac{{{a1}^\\circ+{a2}^\\circ}}{{2}}=\\ro{{{(a1 + a2) // 2}^\\circ}}$"
        far, near = r.randint(80, 200), r.randint(10, 70)
        if (far - near) % 2:
            return None
        if r.random() < 0.5:
            return F.con(f"Desde $P$ se trazan dos secantes. El arco $BD$ (lejano) mide ${far}^\\circ$ y el arco $AC$ (cercano) mide ${near}^\\circ$. Calcula $x$.",
                         C3.exterior()), f"$x=\\dfrac{{{far}^\\circ-{near}^\\circ}}{{2}}=\\ro{{{(far - near) // 2}^\\circ}}$"
        x = (far - near) // 2
        return F.con(f"Desde $P$ se trazan dos secantes que forman un ángulo $x={x}^\\circ$. Si el arco cercano $AC$ mide ${near}^\\circ$, ¿cuánto mide el arco lejano $BD$?",
                     C3.exterior()), f"$\\dfrac{{BD-{near}^\\circ}}{{2}}={x}^\\circ$: $BD=\\ro{{{far}^\\circ}}$"

    def cuadrilatero(d, r):
        al = r.randint(50, 130)
        be = r.randint(50, 130)
        s = r.randint(0, 359)
        # arcos: BCD = 2·al, CDA = 2·be (opuestos a A y B)
        F_ = C3.Circ(0.75, centro=False)
        arcBC = r.randint(30, 2 * al - 30) if 2 * al > 60 else None
        if arcBC is None:
            return None
        arcCD = 2 * al - arcBC
        arcDA = 2 * be - arcCD
        arcAB = 360 - arcBC - arcCD - arcDA
        if min(arcDA, arcAB) < 25:
            return None
        angs = {"A": s, "B": s + arcAB, "C": s + arcAB + arcBC, "D": s + arcAB + arcBC + arcCD}
        for n, a in angs.items():
            F_.en(n, a)
        F_.draw("\\draw[fig, fill opacity=0.6] (A) -- (B) -- (C) -- (D) -- cycle;")
        F_.arco("A", "B", "D", "\\alpha", r=6)
        F_.arco("B", "C", "A", "\\beta", r=6)
        F_.arco("C", "D", "B", "\\gamma", r=5)
        F_.arco("D", "A", "C", "\\delta", r=5)
        fig = F_.tex()
        if d == "B":
            return F.con(f"$ABCD$ está inscrito en la circunferencia y $\\alpha={al}^\\circ$. Calcula $\\gamma$.", fig), \
                f"$\\gamma=180^\\circ-{al}^\\circ=\\ro{{{180 - al}^\\circ}}$"
        if d == "M":
            return F.con(f"$ABCD$ está inscrito, $\\alpha={al}^\\circ$ y $\\beta={be}^\\circ$. Calcula $\\gamma$ y $\\delta$.", fig), \
                f"$\\gamma=\\ro{{{180 - al}^\\circ}}$ y $\\delta=\\ro{{{180 - be}^\\circ}}$ (opuestos suplementarios)"
        x = r.randint(5, 25)
        p_, q_ = r.randint(2, 5), r.randint(2, 5)
        c1 = al - p_ * x
        c2 = 180 - al - q_ * x
        return F.con(f"$ABCD$ está inscrito, con $\\alpha=({expr(p_, c1)})^\\circ$ y $\\gamma=({expr(q_, c2)})^\\circ$. Calcula $x$, $\\alpha$ y $\\gamma$.", fig), \
            f"$\\alpha+\\gamma=180^\\circ$: ${p_ + q_}x{sx(c1 + c2)}=180$, $x=\\ro{{{x}}}$; $\\alpha=\\ro{{{al}^\\circ}}$ y $\\gamma=\\ro{{{180 - al}^\\circ}}$"

    def metricas(d, r):
        k = r.choice(["cuerdas", "secantes", "tangente"]) if d != "B" else "cuerdas"
        if k == "cuerdas":
            a, b, c = r.randint(2, 15), r.randint(2, 15), r.randint(2, 15)
            dd = Q(a * b, c)
            if dd.denominator > 2:
                return None
            if d == "A":
                return F.con(f"Las cuerdas se cortan en $P$ con $a={a}$, $b={b}$ y la cuerda $\\overline{{BD}}$ mide ${N(float(c + dd))}$ cm, con $c={c}$. "
                             f"Comprueba que se cumple el teorema de las cuerdas.", C3.cuerdas()), \
                    f"$d={N(float(c + dd))}-{c}={N(float(dd))}$ y $a\\cdot b={a * b}=c\\cdot d$: \\ro{{se cumple}}"
            return F.con(f"Las cuerdas se cortan en $P$. Si $a={a}$, $b={b}$ y $c={c}$ (en cm), calcula $d$.", C3.cuerdas()), \
                f"$a\\cdot b=c\\cdot d$: ${a * b}={c}d$, $d=\\ro{{{N(float(dd))}}}$ cm"
        if k == "secantes":
            a, b, c = r.randint(2, 10), r.randint(2, 12), r.randint(2, 10)
            t = Q(a * (a + b), c) - c
            if t <= 0 or t.denominator > 2:
                return None
            return F.con(f"Desde $P$ salen dos secantes, con partes exteriores $a$, $c$ e interiores $b$, $d$. Si $a={a}$, $b={b}$ y $c={c}$, calcula $d$.",
                         C3.secantes()), f"$a(a+b)=c(c+d)$: ${a * (a + b)}={c}({c}+d)$, $d=\\ro{{{N(float(t))}}}$"
        a, b = r.randint(1, 12), r.randint(1, 15)
        t2 = a * (a + b)
        rz, val = raiz(t2)
        return F.con(f"Desde $P$ se trazan una tangente $t$ y una secante con parte exterior $a={a}$ e interior $b={b}$. Calcula $t$.", C3.secantes(True)), \
            f"$t^2=a(a+b)={t2}$: $t=\\ro{{{rz}" + (f"\\approx{N(val)}" if "sqrt" in rz else "") + "}$"

    def problemas(d, r):
        if d == "B":
            n = r.choice([3, 4, 5, 6, 8, 9, 10, 12])
            return (f"Un polígono regular de {n} lados está inscrito en una circunferencia. ¿Cuánto mide el ángulo del centro que abarca un lado? "
                    f"¿Y un ángulo inscrito que abarque ese mismo lado?", f"$\\ro{{{G(Q(360, n))}}}$ y $\\ro{{{G(Q(180, n))}}}$")
        if d == "M":
            a, b, c = trio(r, 30)
            return (f"Un túnel tiene forma de semicircunferencia de radio ${c}$ m. ¿Qué altura tiene el techo a ${a}$ m del centro de la base?",
                    f"$\\sqrt{{{c}^2-{a}^2}}=\\ro{{{b}}}$ m")
        c_, s_ = 2 * r.randint(3, 20), r.randint(1, 8)
        Rr = Q(c_ * c_ // 4 + s_ * s_, 2 * s_)
        return (f"Un puente en arco de circunferencia mide ${c_}$ m de largo (cuerda) y su punto más alto está ${s_}$ m sobre ella. ¿Cuál es el radio del arco?",
                f"Cuerdas que se cortan: ${c_ // 2}\\cdot{c_ // 2}={s_}(2R-{s_})$: $R=\\ro{{{N(float(Rr))}}}$ m")

    return [
        S("01", "Cuerdas, radios y tangentes", "practica", "El radio perpendicular a una cuerda la divide en dos partes iguales; el radio es perpendicular a la tangente.", elementos, cols=2, cols_sol=1),
        S("02", "Ángulo del centro y ángulo inscrito", "practica", "El ángulo inscrito mide la mitad del ángulo del centro que abarca el mismo arco.", inscrito, cols=2, cols_sol=1),
        S("02", "Ángulo inscrito en una semicircunferencia", "practica", "Todo ángulo inscrito en una semicircunferencia es recto.", thales, cols=2, cols_sol=1, difs="MA"),
        S("03", "Ángulos semiinscrito, interior y exterior", "practica", "Interior: semisuma de los arcos; exterior: semidiferencia.", angulos_otros, cols=2, cols_sol=1),
        S("04", "Cuadrilátero inscrito", "practica", "En un cuadrilátero inscrito, los ángulos opuestos son suplementarios.", cuadrilatero, cols=2, cols_sol=1),
        S("05", "Teoremas de cuerdas, secantes y tangente", "practica", "$a\\cdot b=c\\cdot d$; $a(a+b)=c(c+d)$; $t^2=a(a+b)$.", metricas, cols=2, cols_sol=1),
        S("06", "Problemas con circunferencias", "problema_rutinario", "Dibuja la circunferencia y marca los datos.", problemas, cols=1, cols_sol=1),
    ]


def ec_circ(h, k, r2):
    tx = "x^2" if h == 0 else f"(x{sx(-h)})^2"
    ty = "y^2" if k == 0 else f"(y{sx(-k)})^2"
    return f"{tx}+{ty}={r2}"


# ====================================================================== 4M · Geometría analítica
def anal():
    cod = "4M-GEO-ANAL"
    F = reg(cod)

    def distancia(d, r):
        A_ = (r.randint(-6, 5), r.randint(-5, 5))
        if d == "B":
            a, b, c = r.choice(TRIOS[:2])
            v = (a * r.choice([1, -1]), b * r.choice([1, -1])) if r.random() < 0.5 else (b * r.choice([1, -1]), a * r.choice([1, -1]))
            B_ = (A_[0] + v[0], A_[1] + v[1])
            if max(abs(B_[0]), abs(B_[1])) > 9:
                return None
            fig = plano(*caja_plano([A_, B_]), puntos=[("A", A_, "above left"), ("B", B_, "above right")], segs=[(A_, B_)], scale=0.35)
            return F.con("Calcula la distancia entre $A$ y $B$.", fig), \
                f"$\\sqrt{{{abs(v[0])}^2+{abs(v[1])}^2}}=\\ro{{{c}}}$"
        B_ = (r.randint(-6, 6), r.randint(-5, 5))
        dx, dy = B_[0] - A_[0], B_[1] - A_[1]
        if not (dx and dy):
            return None
        n = dx * dx + dy * dy
        rz, val = raiz(n)
        if d == "M":
            return (f"Calcula la distancia entre $A{pc(A_)}$ y $B{pc(B_)}$.",
                    f"$\\sqrt{{({dx})^2+({dy})^2}}=\\sqrt{{{n}}}=\\ro{{{rz}" + (f"\\approx{N(val)}" if "sqrt" in rz else "") + "}$")
        a, b, c = r.choice(TRIOS[:3])
        x0 = A_[0] + a
        y1, y2 = A_[1] + b, A_[1] - b
        return (f"El punto $P({x0},y)$ está a ${c}$ unidades de $A{pc(A_)}$. ¿Qué valores puede tener $y$?",
                f"$({a})^2+(y{sx(-A_[1])})^2={c * c}$: $y{sx(-A_[1])}=\\pm{b}$, $y=\\ro{{{y1}}}$ o $y=\\ro{{{y2}}}$")

    def punto_medio(d, r):
        A_ = (r.randint(-8, 8), r.randint(-8, 8))
        B_ = (r.randint(-8, 8), r.randint(-8, 8))
        if A_ == B_:
            return None
        Mm = (Q(A_[0] + B_[0], 2), Q(A_[1] + B_[1], 2))
        if d == "B":
            if any(c.denominator != 1 for c in Mm) or max(map(abs, A_ + B_)) > 7:
                return None
            fig = plano(*caja_plano([A_, B_]), puntos=[("A", A_, "above left"), ("B", B_, "above right")], segs=[(A_, B_)], scale=0.35)
            return F.con("Lee las coordenadas de $A$ y $B$ y calcula el punto medio $M$ de $\\overline{AB}$.", fig), \
                f"$M=\\ro{{{pq(Mm)}}}$"
        if d == "M":
            return (f"$M{pq(Mm)}$ es el punto medio de $\\overline{{AB}}$ y $A{pc(A_)}$. Encuentra $B$.",
                    f"$B=(2\\cdot{fr(Mm[0])}-({A_[0]}),\\ 2\\cdot{fr(Mm[1])}-({A_[1]}))=\\ro{{{pc(B_)}}}$")
        C_ = (r.randint(-6, 6), r.randint(-6, 6))
        D_ = (A_[0] + C_[0] - B_[0], A_[1] + C_[1] - B_[1])
        if area_pol([A_, B_, C_]) == 0:
            return None
        return (f"$A{pc(A_)}$, $B{pc(B_)}$ y $C{pc(C_)}$ son tres vértices consecutivos del paralelogramo $ABCD$. Encuentra $D$ usando que las diagonales se dimidian.",
                f"Punto medio de $\\overline{{AC}}$: ${pq((Q(A_[0] + C_[0], 2), Q(A_[1] + C_[1], 2)))}$; $D=A+C-B=\\ro{{{pc(D_)}}}$")

    def perim_area(d, r):
        while True:
            P = puntos_azar(r, 3 if d != "A" else 4, -5, 5)
            if d == "A":
                c = (sum(p[0] for p in P) / 4, sum(p[1] for p in P) / 4)
                P.sort(key=lambda p: math.atan2(p[1] - c[1], p[0] - c[0]))
            ar = area_pol(P)
            if ar >= 4:
                break
        noms = "ABCD"[:len(P)]
        cen = (sum(p[0] for p in P) / len(P), sum(p[1] for p in P) / len(P))
        fig = plano(*caja_plano(P), polis=[P], puntos=[(n, p, pos_fuera(p, cen)) for n, p in zip(noms, P)], scale=0.35)
        if d == "B":
            return F.con("Calcula el área del triángulo encerrándolo en un rectángulo y restando los triángulos que sobran.", fig), \
                f"$\\ro{{{N(ar)}}}$ unidades cuadradas"
        if d == "M":
            per = sum(math.dist(P[i], P[i - 1]) for i in range(3))
            lad = []
            for i in range(3):
                n = (P[i][0] - P[i - 1][0]) ** 2 + (P[i][1] - P[i - 1][1]) ** 2
                lad.append(raiz(n)[0])
            return F.con("Calcula el perímetro del triángulo (aproxima a la centésima).", fig), \
                "Lados $" + "$, $".join(lad) + f"$: $P\\approx\\ro{{{N(per)}}}$"
        return F.con("Calcula el área del cuadrilátero $ABCD$ con la fórmula de Gauss (o descomponiéndolo en triángulos).", fig), \
            f"$\\ro{{{N(ar)}}}$ unidades cuadradas"

    def circunferencia(d, r):
        h, k = r.randint(-5, 5), r.randint(-5, 5)
        rr = r.randint(1, 6)
        fig = plano(*caja_plano([(h - rr, k - rr), (h + rr, k + rr)], 0), circs=[((h, k), rr)], puntos=[("C", (h, k), "below right")], scale=0.32)
        if d == "B":
            return F.con("Escribe la ecuación de la circunferencia de la figura.", fig), f"$\\ro{{{ec_circ(h, k, rr * rr)}}}$"
        if d == "M":
            return (f"Encuentra el centro y el radio de la circunferencia ${ec_circ(h, k, rr * rr)}$.",
                    f"Centro $\\ro{{{pc((h, k))}}}$ y radio $\\ro{{{rr}}}$")
        D_, E_, F_ = -2 * h, -2 * k, h * h + k * k - rr * rr
        t = "x^2+y^2" + (f"{sx(D_)}x" if D_ else "") + (f"{sx(E_)}y" if E_ else "") + (sx(F_) if F_ else "") + "=0"
        return (f"Encuentra el centro y el radio de la circunferencia ${t}$ completando cuadrados.",
                f"${ec_circ(h, k, rr * rr)}$: centro $\\ro{{{pc((h, k))}}}$ y radio $\\ro{{{rr}}}$")

    def problemas(d, r):
        if d == "B":
            A_, B_ = puntos_azar(r, 2, -9, 9)
            dx, dy = B_[0] - A_[0], B_[1] - A_[1]
            n = dx * dx + dy * dy
            rz, val = raiz(n)
            return (f"En un mapa con cuadrícula de $1$ km, una antena está en ${pc(A_)}$ y una casa en ${pc(B_)}$. ¿A qué distancia en línea recta están?",
                    f"$\\sqrt{{{n}}}" + (f"\\approx\\ro{{{N(val)}}}$" if "sqrt" in rz else f"=\\ro{{{rz}}}$") + " km")
        if d == "M":
            h, k, rr = r.randint(-5, 5), r.randint(-5, 5), r.randint(2, 8)
            P = (r.randint(-9, 9), r.randint(-9, 9))
            d2 = (P[0] - h) ** 2 + (P[1] - k) ** 2
            res = "dentro" if d2 < rr * rr else ("en el borde" if d2 == rr * rr else "fuera")
            return (f"Una antena en ${pc((h, k))}$ tiene alcance de ${rr}$ km. ¿Una casa en ${pc(P)}$ recibe señal?",
                    f"$d^2={d2}$ y $r^2={rr * rr}$: está {R(res)}" + (" del alcance" if res != "en el borde" else ""))
        A_, B_ = puntos_azar(r, 2, -8, 8)
        if (A_[0] + B_[0]) % 2 or (A_[1] + B_[1]) % 2:
            return None
        Mm = ((A_[0] + B_[0]) // 2, (A_[1] + B_[1]) // 2)
        n = (B_[0] - A_[0]) ** 2 + (B_[1] - A_[1]) ** 2
        return (f"Se quiere una pista circular cuyo diámetro una los postes $A{pc(A_)}$ y $B{pc(B_)}$. Escribe la ecuación de la circunferencia.",
                f"Centro $M{pc(Mm)}$, $r^2=\\dfrac{{{n}}}{{4}}$: $\\ro{{{ec_circ(Mm[0], Mm[1], fr(Q(n, 4)))}}}$")

    return [
        S("01", "Distancia entre dos puntos", "practica", "$d=\\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}$.", distancia, cols=2, cols_sol=1),
        S("02", "Punto medio de un segmento", "practica", "$M=\\left(\\dfrac{x_1+x_2}{2},\\dfrac{y_1+y_2}{2}\\right)$.", punto_medio, cols=2, cols_sol=1),
        S("03", "Perímetro y área en el plano", "representacion", "Calcula los lados con la distancia; el área, encerrando en un rectángulo o con la fórmula de Gauss.", perim_area, cols=2, cols_sol=1),
        S("04", "Ecuación de la circunferencia", "practica", "$(x-h)^2+(y-k)^2=r^2$, con centro $(h,k)$ y radio $r$.", circunferencia, cols=2, cols_sol=1),
        S("05", "Problemas de geometría analítica", "problema_rutinario", "Ubica los datos en el plano y elige la fórmula.", problemas, cols=1, cols_sol=1),
    ]


SPECS = {"1M-GEO-CONO": cono, "1M-GEO-HOM": hom, "1M-GEO-SEM": sem, "2M-GEO-ESF": esf, "2M-GEO-TRIG": trig, "2M-GEO-VEC": vec,
         "3M-GEO-CIRC": circ3, "4M-GEO-ANAL": anal}
