"""Geometría 3.º medio · Ángulos y relaciones métricas en la circunferencia.

Fuentes: sección «Elementos de la circunferencia» y «Ángulos en la circunferencia» de la ficha del docente "Círculo y
circunferencia" (05_circulo.tex) y las fichas N°1 y N°2 de circunferencia (PDV). Las figuras llevan nombres de puntos,
ángulos (alfa, beta, x) y segmentos (a, b, c, d); las medidas van en el enunciado.
Uso (desde la raíz):  python3 herramientas/fabricas/geo_3m_circ.py  y luego  python3 herramientas/figuras_svg.py"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from algebra_2m import Contenido  # noqa: E402
from geo import Fig, Figuras, _f  # noqa: E402
from geometria_7b import registrar_catalogo  # noqa: E402

COD = "3M-GEO-CIRC"
S = lambda k: f"{COD}-{k:02d}"  # noqa: E731
R = lambda t: f"\\ro{{{t}}}"  # noqa: E731
M = lambda t: "$" + R(t) + "$"  # noqa: E731
G = lambda t: M(f"{t}^\\circ")  # noqa: E731
RAD = 1.6


class Circ(Fig):
    """Circunferencia de centro O y radio RAD; los puntos se ubican por ángulo con su nombre por fuera."""

    def __init__(self, scale=0.8, centro=True, nombre_o=True, pos_o="below left"):
        super().__init__(scale)
        self.pt("O", 0, 0)
        self.draw(f"\\draw[line width=0.8pt] (O) circle ({_f(RAD)});")
        if centro:
            self.draw("\\fill (O) circle (1.3pt);" + (f" \\node[{pos_o}, inner sep=1.5pt, font=\\small] at (O) {{$O$}};" if nombre_o else ""))

    def en(self, n, ang, nombre=None):
        a = math.radians(ang)
        self.pt(n, RAD * math.cos(a), RAD * math.sin(a))
        self.texto((RAD + 0.3) * math.cos(a), (RAD + 0.3) * math.sin(a), f"${nombre if nombre is not None else n}$")
        self.draw(f"\\fill ({n}) circle (1.1pt);")

    def fuera(self, n, x, y, pos="right"):
        self.pt(n, x, y, n, pos)
        self.draw(f"\\fill ({n}) circle (1.1pt);")

    def seg(self, *cadenas, estilo=""):
        for c in cadenas:
            self.draw(f"\\draw[{estilo}] " + " -- ".join(f"({p})" for p in c) + ";")


def elementos():
    F = Circ(0.85)
    for n, a in (("A", 180), ("B", 0), ("C", 215), ("D", 280), ("T", 60)):
        F.en(n, a)
    F.seg(("A", "B"), ("C", "D"))
    t = math.radians(60)
    tx, ty = RAD * math.cos(t), RAD * math.sin(t)
    F.draw(f"\\draw ({_f(tx - 1.3 * math.sin(t))},{_f(ty + 1.3 * math.cos(t))}) -- ({_f(tx + 1.3 * math.sin(t))},{_f(ty - 1.3 * math.cos(t))}); \\draw[thin] (O) -- (T);")
    return F.tex()


def centro_inscrito():
    F = Circ(pos_o="above right=1pt")
    F.en("A", 200)
    F.en("B", -20)
    F.en("P", 100)
    F.seg(("A", "O", "B"), ("A", "P", "B"))
    F.arco("O", "A", "B", "\\alpha", r=5)
    F.arco("P", "A", "B", "\\beta", r=6)
    return F.tex()


def thales():
    F = Circ()
    F.en("A", 180)
    F.en("B", 0)
    F.en("P", 115)
    F.seg(("A", "B"), ("A", "P", "B"))
    F.arco("P", "A", "B", recto=True)
    return F.tex()


def mismo_arco():
    F = Circ(centro=False)
    F.en("A", 215)
    F.en("B", -35)
    F.en("P", 70)
    F.en("Q", 135)
    F.seg(("A", "P", "B"), ("A", "Q", "B"))
    F.arco("P", "A", "B", "x", r=5)
    F.arco("Q", "A", "B", "y", r=5)
    return F.tex()


def semiinscrito():
    F = Circ()
    F.en("A", 270)
    F.en("B", 30)
    F.pt("T1", -1.8, -RAD)
    F.pt("T2", 2.2, -RAD)
    F.draw("\\draw (T1) -- (T2);")
    F.seg(("A", "B"))
    F.arco("A", "T2", "B", "x", r=6)
    return F.tex()


def interior():
    F = Circ(centro=False)
    F.en("A", 140)
    F.en("C", -40)
    F.en("B", 40)
    F.en("D", 230)
    F.seg(("A", "C"), ("B", "D"))
    F.pt("P", *_cruce((140, -40), (40, 230)))
    F.texto(*_desp(F.P["P"], (-0.42, 0)), "$P$")
    F.arco("P", "B", "A", "x", r=5)
    return F.tex()


def exterior(tangentes=False):
    F = Circ(centro=False)
    F.fuera("P", 3.6, 0, "right")
    if tangentes:
        d = 3.6
        a = math.degrees(math.acos(RAD / d))
        F.en("A", a, "T_1")
        F.en("B", -a, "T_2")
        F.seg(("P", "A"), ("P", "B"))
    else:
        for n, ang in (("A", 30), ("B", 115), ("C", -25), ("D", -120)):
            F.en(n, ang)
        F.seg(("P", "B"), ("P", "D"))
    F.arco("P", "B", "D" if not tangentes else "A", "x", r=7)
    return F.tex()


def tangentes_ext():
    F = Circ()
    d = 3.6
    a = math.degrees(math.acos(RAD / d))
    F.fuera("P", d, 0, "right")
    F.en("T", a, "T_1")
    F.en("U", -a, "T_2")
    F.seg(("P", "T"), ("P", "U"), ("T", "O", "U"))
    F.arco("T", "O", "P", recto=True)
    F.arco("U", "P", "O", recto=True)
    return F.tex()


def cuadrilatero():
    F = Circ(centro=False)
    for n, a in (("A", 200), ("B", -40), ("C", 50), ("D", 120)):
        F.en(n, a)
    F.draw("\\draw[fig, fill opacity=0.6] (A) -- (B) -- (C) -- (D) -- cycle;")
    F.arco("A", "B", "D", "\\alpha", r=6)
    F.arco("C", "D", "B", "\\gamma", r=5)
    return F.tex()


def cuerdas():
    F = Circ(centro=False)
    for n, a in (("A", 150), ("C", -20), ("B", 60), ("D", 235)):
        F.en(n, a)
    F.seg(("A", "C"), ("B", "D"))
    P = _cruce((150, -20), (60, 235))
    F.pt("P", *P)
    F.draw("\\fill (P) circle (1.1pt);")
    F.draw("\\med{A}{P}{$a$} \\med{P}{C}{$b$} \\med{P}{B}{$c$} \\med{D}{P}{$d$}")
    return F.tex()


def secantes(tangente=False):
    F = Circ(centro=False)
    F.fuera("P", 3.8, 0, "right")
    if tangente:
        a = math.degrees(math.acos(RAD / 3.8))
        F.en("T", a)
        F.en("A", -12)
        F.en("B", 200)
        F.seg(("P", "T"), ("P", "B"))
        F.draw("\\med{T}{P}{$t$} \\med{P}{A}{$a$} \\med{A}{B}{$b$}")
    else:
        for n, ang in (("A", 25), ("B", 140), ("C", -20), ("D", -150)):
            F.en(n, ang)
        F.seg(("P", "B"), ("P", "D"))
        F.draw("\\path (P) -- node[above, font=\\small] {$a$} (A); \\path (A) -- node[above, font=\\small] {$b$} (B);"
               " \\path (P) -- node[below, font=\\small] {$c$} (C); \\path (C) -- node[below, font=\\small] {$d$} (D);")
    return F.tex()


def _punto(a):
    return RAD * math.cos(math.radians(a)), RAD * math.sin(math.radians(a))


def _cruce(c1, c2):
    (x1, y1), (x2, y2) = _punto(c1[0]), _punto(c1[1])
    (x3, y3), (x4, y4) = _punto(c2[0]), _punto(c2[1])
    den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / den
    return x1 + t * (x2 - x1), y1 + t * (y2 - y1)


def _desp(p, d):
    return p[0] + d[0], p[1] + d[1]


def circ():
    K = Contenido(COD, "contenido/geometria/3M/circ", "Ángulos y relaciones métricas en la circunferencia", "Circunferencia (OA 3)",
                  "Elementos y propiedades, ángulo del centro e inscrito, ángulos semiinscrito, interior y exterior, cuadrilátero inscrito y relaciones métricas",
                  "OA 3")
    F = Figuras(COD)
    fel, fci, fth, fma, fse = elementos(), centro_inscrito(), thales(), mismo_arco(), semiinscrito()
    fin, fex, fte, fcu = interior(), exterior(), tangentes_ext(), cuadrilatero()
    fcd, fsc, fst = cuerdas(), secantes(), secantes(tangente=True)

    # ================================================================== 1. Elementos y propiedades
    L = [("B", "En la figura, nombra un diámetro, una cuerda que no sea diámetro, un radio y el punto de tangencia.\\\\" + F.m(fel),
          "Diámetro " + R("$\\overline{AB}$") + ", cuerda " + R("$\\overline{CD}$") + ", radio " + R("$\\overline{OT}$") + ", tangencia " + R("$T$") + "."),
         ("B", "Si el radio mide $7$ cm, ¿cuánto mide el diámetro?", R(14) + " cm"),
         ("B", "¿Cuál es la cuerda de mayor longitud en una circunferencia?", "El " + R("diámetro") + "."),
         ("B", "¿Qué ángulo forman la tangente y el radio en el punto de tangencia?", G(90)),
         ("B", "¿En cuántos puntos corta una recta secante a la circunferencia? ¿Y una tangente?", R("En $2$ y en $1$") + "."),
         ("M", "Desde $P$, a $13$ cm del centro, se traza una tangente a una circunferencia de radio $5$ cm. ¿Cuánto mide $\\overline{PT_1}$?\\\\" + F.m(fte), "$\\sqrt{169-25}=" + R(12) + "$ cm"),
         ("M", "En la misma figura, si $\\overline{PT_1}=8$ cm, ¿cuánto mide $\\overline{PT_2}$? Justifica.", R(8) + " cm: las tangentes desde un punto exterior son congruentes."),
         ("M", "Una cuerda de $16$ cm está a $6$ cm del centro. ¿Cuál es el radio?", "$\\sqrt{64+36}=" + R(10) + "$ cm"),
         ("M", "En una circunferencia de radio $13$ cm, ¿a qué distancia del centro está una cuerda de $24$ cm?", "$\\sqrt{169-144}=" + R(5) + "$ cm"),
         ("M", "La perpendicular desde el centro a una cuerda, ¿qué hace con la cuerda?", "La " + R("divide en dos partes iguales") + "."),
         ("A", "Desde $P$ se trazan las tangentes $\\overline{PT_1}$ y $\\overline{PT_2}$. Demuestra que $\\triangle OT_1P\\cong\\triangle OT_2P$.", "Ambos son rectángulos, con $\\overline{OT_1}=\\overline{OT_2}$ e hipotenusa común: " + R("congruentes") + "."),
         ("A", "Un cuadrilátero tiene sus cuatro lados tangentes a una circunferencia y lados $5$, $7$ y $9$ cm consecutivos. ¿Cuánto mide el cuarto?", "$5+9=7+x$: " + R(7) + " cm"),
         ("A", "Dos cuerdas paralelas de $12$ y $16$ cm están en una circunferencia de radio $10$ cm, en lados opuestos del centro. ¿Qué distancia las separa?", "$8+6=" + R(14) + "$ cm"),
         ("A", "En el ángulo $\\angle T_1PT_2$ de la figura de tangentes, ¿qué relación tiene con $\\angle T_1OT_2$?", "Son " + R("suplementarios") + ": el cuadrilátero tiene dos ángulos rectos.")]
    K.seccion("Elementos y propiedades de la circunferencia", S(1), "practica",
              "El radio es perpendicular a la tangente; las tangentes desde un punto exterior son iguales; la perpendicular desde el centro biseca la cuerda.", L, cols=1, cols_sol=1, hab="Argumentar")

    # ================================================================== 2. Centro e inscrito
    L = [("B", "En la figura, $\\alpha=110^\\circ$. Calcula $\\beta$.\\\\" + F.m(fci), G(55)),
         ("B", "En la misma figura, $\\beta=35^\\circ$. Calcula $\\alpha$.", G(70)),
         ("B", "En la misma figura, $\\alpha=160^\\circ$. Calcula $\\beta$.", G(80)),
         ("B", "$\\overline{AB}$ es diámetro. ¿Cuánto mide $\\angle APB$?\\\\" + F.m(fth), G(90) + " (Thales)"),
         ("B", "Si $x=40^\\circ$, ¿cuánto mide $y$?\\\\" + F.m(fma), G(40) + ": subtienden el mismo arco."),
         ("M", "Un ángulo inscrito subtiende un arco de $130^\\circ$. ¿Cuánto mide?", G(65)),
         ("M", "En la figura de Thales, $\\angle PAB=35^\\circ$. Calcula $\\angle PBA$.", G(55)),
         ("M", "Un triángulo rectángulo de catetos $6$ y $8$ cm está inscrito en una circunferencia. ¿Cuál es su radio?", "La hipotenusa es diámetro: " + R(5) + " cm"),
         ("M", "En la figura del ángulo del centro, $\\alpha=2x+40^\\circ$ y $\\beta=x+30^\\circ$. ¿Es posible? Explica.", "$2x+40=2x+60$: " + R("no") + "; los datos son incompatibles."),
         ("M", "En la figura del ángulo del centro, $\\alpha=3x$ y $\\beta=x+10^\\circ$. Calcula $x$ y $\\alpha$.", "$3x=2x+20$: $x=" + R("20^\\circ") + "$ y $\\alpha=" + R("60^\\circ") + "$"),
         ("A", "Demuestra que $\\beta=\\dfrac{\\alpha}{2}$ cuando uno de los lados del ángulo inscrito pasa por el centro.", "El triángulo $OPB$ es isósceles y $\\alpha$ es su ángulo exterior: $\\alpha=2\\beta$. " + R("Queda demostrado") + "."),
         ("A", "Demuestra el teorema de Thales a partir del teorema del ángulo inscrito.", "El ángulo del centro de un diámetro es $180^\\circ$, luego el inscrito mide " + R("$90^\\circ$") + "."),
         ("A", "Un triángulo $ABC$ está inscrito y $\\angle A=50^\\circ$, $\\angle B=60^\\circ$. ¿Cuánto miden los arcos $BC$, $CA$ y $AB$?", R("$100^\\circ$, $120^\\circ$ y $140^\\circ$") + "."),
         ("A", "Un polígono regular de $n$ lados está inscrito. ¿Cuánto mide el ángulo inscrito que subtiende un lado?", M("\\dfrac{180^\\circ}{n}"))]
    K.seccion("Ángulo del centro y ángulo inscrito", S(2), "practica",
              "El ángulo inscrito mide la mitad del ángulo del centro que subtiende el mismo arco; si subtiende un diámetro, es recto.", L, cols=1, cols_sol=1, hab="Argumentar")

    # ================================================================== 3. Semiinscrito, interior, exterior
    L = [("B", "La cuerda $\\overline{AB}$ y la tangente en $A$ forman el ángulo semiinscrito $x$. Si el arco $AB$ que abarca mide $120^\\circ$, calcula $x$.\\\\" + F.m(fse), G(60)),
         ("B", "Un ángulo semiinscrito mide $35^\\circ$. ¿Cuánto mide el arco que abarca?", G(70)),
         ("B", "Las cuerdas $\\overline{AC}$ y $\\overline{BD}$ se cortan en $P$. Si los arcos $AB$ y $CD$ miden $100^\\circ$ y $90^\\circ$, calcula $x$.\\\\" + F.m(fin), "$\\dfrac{100+90}{2}=" + R("95^\\circ") + "$"),
         ("B", "Dos secantes desde $P$ abarcan arcos de $130^\\circ$ y $40^\\circ$. Calcula el ángulo $x$ en $P$.\\\\" + F.m(fex), "$\\dfrac{130-40}{2}=" + R("45^\\circ") + "$"),
         ("B", "¿Qué ángulo mide la mitad de la suma de los arcos? ¿Y la mitad de la diferencia?", "El " + R("interior") + "; el " + R("exterior") + "."),
         ("M", "Dos cuerdas se cortan formando un ángulo de $70^\\circ$. Si uno de los arcos que abarca mide $80^\\circ$, ¿cuánto mide el otro?", G(60)),
         ("M", "Un ángulo exterior mide $30^\\circ$ y el arco mayor que abarca mide $150^\\circ$. ¿Cuánto mide el arco menor?", G(90)),
         ("M", "Dos tangentes desde $P$ abarcan un arco menor de $140^\\circ$. ¿Cuánto mide el ángulo en $P$?", "El arco mayor es $220^\\circ$: $\\dfrac{220-140}{2}=" + R("40^\\circ") + "$"),
         ("M", "En la figura de las tangentes, $\\angle T_1PT_2=50^\\circ$. ¿Cuánto mide el ángulo del centro $\\angle T_1OT_2$?", G(130)),
         ("M", "Un ángulo semiinscrito y un ángulo inscrito abarcan el mismo arco. ¿Qué relación tienen?", "Son " + R("iguales") + "."),
         ("A", "Demuestra que el ángulo interior $x$ es la semisuma de los arcos: traza $\\overline{AD}$ y usa que $x$ es ángulo exterior del triángulo $APD$.",
          "$x=\\angle PAD+\\angle PDA=\\dfrac{\\text{arco } CD}{2}+\\dfrac{\\text{arco } AB}{2}$: " + R("semisuma") + "."),
         ("A", "Dos cuerdas se cortan en $P$ y forman ángulos de $3x$ y $x+40^\\circ$, adyacentes. Calcula $x$.", "$4x+40=180$: $x=" + R("35^\\circ") + "$"),
         ("A", "Dos secantes desde $P$ forman $25^\\circ$ y los arcos que abarcan suman $170^\\circ$. Calcula ambos arcos.", R("$110^\\circ$ y $60^\\circ$") + "."),
         ("A", "¿Por qué el ángulo exterior se obtiene con la diferencia de los arcos y el interior con la suma? Explica con un triángulo.", "El inscrito mayor es " + R("exterior del triángulo") + " que forman las secantes: $\\dfrac{\\text{arco mayor}}{2}=x+\\dfrac{\\text{arco menor}}{2}$.")]
    K.seccion("Ángulos semiinscrito, interior y exterior", S(3), "practica",
              "Semiinscrito: mitad del arco. Interior: semisuma de los arcos. Exterior: semidiferencia de los arcos.", L, cols=1, cols_sol=1, hab="Argumentar")

    # ================================================================== 4. Cuadrilátero inscrito
    L = [("B", "En el cuadrilátero inscrito $ABCD$, $\\alpha=75^\\circ$. Calcula $\\gamma$.\\\\" + F.m(fcu), G(105)),
         ("B", "En el mismo cuadrilátero, $\\gamma=120^\\circ$. Calcula $\\alpha$.", G(60)),
         ("B", "En un cuadrilátero inscrito, $\\angle B=88^\\circ$. ¿Cuánto mide $\\angle D$?", G(92)),
         ("B", "¿Cuánto suman los ángulos opuestos de un cuadrilátero inscrito?", G(180)),
         ("B", "¿Se puede inscribir un rectángulo en una circunferencia? ¿Por qué?", R("Sí") + ": sus ángulos opuestos suman $180^\\circ$."),
         ("M", "¿Se puede inscribir un rombo que no sea cuadrado? ¿Por qué?", R("No") + ": sus ángulos opuestos son iguales y no suman $180^\\circ$."),
         ("M", "En el cuadrilátero inscrito, $\\alpha=2x$ y $\\gamma=x+30^\\circ$. Calcula $x$, $\\alpha$ y $\\gamma$.", "$3x=150$: $x=" + R("50^\\circ") + "$, $\\alpha=" + R("100^\\circ") + "$, $\\gamma=" + R("80^\\circ") + "$"),
         ("M", "Un cuadrilátero inscrito tiene $\\angle A=70^\\circ$ y $\\angle B=95^\\circ$. Calcula $\\angle C$ y $\\angle D$.", "$\\angle C=" + R("110^\\circ") + "$ y $\\angle D=" + R("85^\\circ") + "$"),
         ("M", "Un trapecio isósceles tiene un ángulo de $65^\\circ$. ¿Es inscriptible? Calcula sus ángulos.", R("Sí") + ": $65^\\circ$, $65^\\circ$, $115^\\circ$, $115^\\circ$."),
         ("M", "¿Es inscriptible un cuadrilátero con ángulos de $80^\\circ$, $90^\\circ$, $100^\\circ$ y $90^\\circ$ en ese orden?", "$80+100=180$: " + R("sí") + "."),
         ("A", "Demuestra que los ángulos opuestos de un cuadrilátero inscrito suman $180^\\circ$.", "$\\alpha$ y $\\gamma$ abarcan arcos que suman $360^\\circ$: $\\alpha+\\gamma=" + R("180^\\circ") + "$"),
         ("A", "Los arcos $AB$, $BC$, $CD$ y $DA$ de un cuadrilátero inscrito miden $80^\\circ$, $100^\\circ$, $70^\\circ$ y $110^\\circ$. Calcula sus ángulos.", "$\\angle A=" + R("85^\\circ") + "$, $\\angle B=" + R("90^\\circ") + "$, $\\angle C=" + R("95^\\circ") + "$, $\\angle D=" + R("90^\\circ") + "$"),
         ("A", "En un cuadrilátero inscrito, el ángulo exterior en $C$ mide $70^\\circ$. ¿Cuánto mide $\\angle A$?", G(70) + ": es igual al ángulo interior opuesto."),
         ("A", "¿Por qué todo paralelogramo inscrito en una circunferencia es un rectángulo?", "Sus ángulos opuestos son iguales y suman $180^\\circ$: miden " + R("$90^\\circ$") + ".")]
    K.seccion("Cuadrilátero inscrito", S(4), "practica",
              "En todo cuadrilátero inscrito, los ángulos opuestos son suplementarios: $\\alpha+\\gamma=180^\\circ$.", L, cols=1, cols_sol=1, hab="Argumentar")

    # ================================================================== 5. Relaciones métricas
    L = [("B", "Las cuerdas se cortan en $P$ con $a=4$, $b=6$ y $c=3$. Calcula $d$.\\\\" + F.m(fcd), "$4\\cdot6=3d$: $d=" + R(8) + "$"),
         ("B", "En la misma figura, $a=5$, $b=4$ y $d=10$. Calcula $c$.", R(2)),
         ("B", "Desde $P$ salen dos secantes, con partes exteriores $a$, $c$ e interiores $b$, $d$. Si $a=4$, $b=5$ y $c=3$, calcula $d$.\\\\" + F.m(fsc), "$4\\cdot9=3(3+d)$: $d=" + R(9) + "$"),
         ("B", "Desde $P$ se trazan una tangente $t$ y una secante con parte exterior $a$ e interior $b$. Si $a=4$ y $b=5$, calcula $t$.\\\\" + F.m(fst), "$t^2=4\\cdot9$: $t=" + R(6) + "$"),
         ("B", "En la figura de la tangente, $a=2$ y $b=6$. Calcula $t$.", "$t^2=16$: $t=" + R(4) + "$"),
         ("M", "Las cuerdas se cortan en $P$ con $a=x$, $b=x+5$, $c=4$ y $d=6$. Calcula $x$.", "$x^2+5x-24=0$: $x=" + R(3) + "$"),
         ("M", "Dos secantes desde $P$: $a=2$, $b=x$, $c=3$, $d=5$. Calcula $x$.", "$2(2+x)=24$: $x=" + R(10) + "$"),
         ("M", "La tangente mide $t=12$ y la parte exterior de la secante $a=8$. Calcula $b$.", "$144=8(8+b)$: $b=" + R(10) + "$"),
         ("M", "Una cuerda de $10$ cm se divide en partes de $2$ y $8$ cm por otra cuerda, que queda dividida en partes iguales. ¿Cuánto mide esa cuerda?", "$\\left(\\dfrac{x}{2}\\right)^2=2\\cdot8$: " + R(8) + " cm"),
         ("M", "Desde $P$, a $10$ cm del centro, se traza una secante que pasa por el centro de una circunferencia de radio $6$ cm. Calcula la tangente desde $P$.", "$t^2=4\\cdot16$: $t=" + R(8) + "$ cm"),
         ("A", "Demuestra que $a\\cdot b=c\\cdot d$ en dos cuerdas que se cortan, usando triángulos semejantes.", "Los triángulos $APD$ y $BPC$ son semejantes por AA (inscritos que abarcan el mismo arco): " + R("$\\dfrac{a}{d}=\\dfrac{c}{b}$") + "."),
         ("A", "Demuestra que $t^2=a(a+b)$ usando los triángulos $PTA$ y $PBT$.", "Comparten $\\angle P$ y el semiinscrito $\\angle PTA$ es igual al inscrito $\\angle PBT$: semejantes, luego " + R("$\\dfrac{t}{a}=\\dfrac{a+b}{t}$") + "."),
         ("A", "Una cuerda $\\overline{AB}$ pasa por un punto a $3$ cm del centro de una circunferencia de radio $5$ cm. ¿Cuánto vale el producto de los dos segmentos de la cuerda?", "Con el diámetro: $2\\cdot8=" + R(16) + "$"),
         ("A", "Un arco de puente tiene $24$ m de luz y $6$ m de flecha. ¿Cuál es el radio de la circunferencia?", "$12\\cdot12=6(2r-6)$: $r=" + R(15) + "$ m")]
    K.seccion("Relaciones métricas: cuerdas, secantes y tangentes", S(5), "practica",
              "Cuerdas: $a\\cdot b=c\\cdot d$. Secantes: $a(a+b)=c(c+d)$. Tangente y secante: $t^2=a(a+b)$.", L, cols=1, cols_sol=1, hab="Resolver problemas")

    # ================================================================== 6. Problemas
    L = [("B", "Desde la cima de un faro, a $13$ km del centro de una isla circular de $5$ km de radio, se mira la costa tangente. ¿A qué distancia está el punto de tangencia?", R(12) + " km"),
         ("B", "Una rueda de radio $25$ cm toca el suelo. ¿Qué ángulo forma el radio al punto de contacto con el suelo?", G(90)),
         ("B", "Un reloj marca las $4$ en punto. ¿Cuánto mide el ángulo del centro entre las manecillas?", G(120)),
         ("B", "Un escenario semicircular tiene su diámetro como borde. Desde cualquier punto del arco, ¿con qué ángulo se ve el borde?", G(90)),
         ("B", "En un estadio circular, dos cámaras sobre el borde ven la misma portería, que abarca un arco de $40^\\circ$. ¿Con qué ángulo la ve cada una?", G(20)),
         ("M", "Para encontrar el centro de un plato redondo, se usa una escuadra con su vértice en el borde. Explica el método.", "Los lados de la escuadra cortan un " + R("diámetro") + " (Thales); dos diámetros se cortan en el centro."),
         ("M", "Un octágono regular está inscrito. ¿Cuánto mide el ángulo inscrito que abarca un lado?", G("22{,}5")),
         ("M", "Dos ruedas tangentes de radios $3$ y $5$ cm. ¿A qué distancia están sus centros?", R(8) + " cm"),
         ("M", "Un túnel tiene forma de arco de circunferencia de $8$ m de luz y $2$ m de altura. ¿Cuál es el radio?", "$16=2(2r-2)$: $r=" + R(5) + "$ m"),
         ("M", "Un satélite a $h$ km de altura ve el horizonte. Si el radio de la Tierra es $6{.}400$ km y $h=400$ km, ¿a qué distancia está el horizonte?", "$t^2=400\\cdot13{.}200$: $t\\approx" + R("2{.}298") + "$ km"),
         ("A", "Una correa rodea dos poleas de radio $10$ cm con centros a $50$ cm. ¿Cuánto mide cada tramo recto de la correa?", R(50) + " cm"),
         ("A", "Un arquero ve un arco de fútbol de $7{,}32$ m. ¿Todos los puntos desde donde se ve con el mismo ángulo están sobre una circunferencia? Explica.", R("Sí") + ": es el arco capaz; los inscritos que abarcan el mismo arco son iguales."),
         ("A", "Una rueda de radio $30$ cm se apoya en un escalón de $10$ cm. ¿A qué distancia horizontal del escalón está el punto de apoyo en el suelo?", "$\\sqrt{900-400}=" + R("10\\sqrt5") + "\\approx22{,}4$ cm"),
         ("A", "Un trozo de plato roto tiene una cuerda de $12$ cm y flecha de $2$ cm. ¿Cuál era el diámetro del plato?", "$36=2(d-2)$: $d=" + R(20) + "$ cm")]
    K.seccion("Problemas", S(6), "problema_rutinario",
              "Dibuja la circunferencia, marca centro, tangentes y cuerdas, y usa el teorema de ángulos o la relación métrica que corresponda.", L, cols=1, cols_sol=1, hab="Modelar")

    # ================================================================== Teoría
    K.bloque(S(1), "Elementos y propiedades de la circunferencia",
             "La \\textbf{circunferencia} es el conjunto de puntos del plano a distancia $r$ del centro $O$. Una \\textbf{cuerda} une dos puntos de ella; el \\textbf{diámetro} es la cuerda que pasa por el centro. Una \\textbf{secante} la corta en dos puntos y una \\textbf{tangente} en uno solo. La tangente es perpendicular al radio en el punto de tangencia; las dos tangentes desde un punto exterior son iguales, y la perpendicular desde el centro a una cuerda la divide en dos partes iguales.",
             definicion="\\overline{OT}\\perp\\text{tangente}\\qquad\\overline{PT_1}=\\overline{PT_2}",
             ejemplos=[("$P$ a $13$ cm del centro, $r=5$ cm.", "$\\overline{PT}=\\ro{12}$ cm."),
                       ("Cuerda de $16$ cm a $6$ cm del centro.", "$r=\\ro{10}$ cm.")],
             ilustracion=F.fila([fel, fte]), n_ej=4, cols=1)
    K.bloque(S(2), "Ángulo del centro y ángulo inscrito",
             "El \\textbf{ángulo del centro} tiene su vértice en $O$ y mide lo mismo que el arco que abarca. El \\textbf{ángulo inscrito} tiene su vértice sobre la circunferencia y sus lados son cuerdas: mide la mitad del ángulo del centro que abarca el mismo arco. Todos los inscritos que abarcan el mismo arco son iguales, y todo ángulo inscrito en una semicircunferencia es recto (Thales).",
             definicion="\\beta=\\dfrac{\\alpha}{2}",
             ejemplos=[("$\\alpha=110^\\circ$.", "$\\beta=\\ro{55^\\circ}$."),
                       ("$\\overline{AB}$ diámetro.", "$\\angle APB=\\ro{90^\\circ}$.")],
             ilustracion=F.fila([fci, fth, fma]), n_ej=4, cols=1)
    K.bloque(S(3), "Ángulos semiinscrito, interior y exterior",
             "El ángulo \\textbf{semiinscrito} lo forman una cuerda y la tangente en uno de sus extremos: mide la mitad del arco que abarca. El ángulo \\textbf{interior} lo forman dos cuerdas que se cortan dentro: mide la semisuma de los arcos que abarcan él y su opuesto. El ángulo \\textbf{exterior} lo forman dos secantes o tangentes desde un punto exterior: mide la semidiferencia de los arcos que abarca.",
             definicion="x_{\\text{semi}}=\\dfrac{\\text{arco}}{2}\\qquad x_{\\text{int}}=\\dfrac{\\text{arco}_1+\\text{arco}_2}{2}\\qquad x_{\\text{ext}}=\\dfrac{\\text{arco}_1-\\text{arco}_2}{2}",
             ejemplos=[("Arcos de $100^\\circ$ y $90^\\circ$, cuerdas que se cortan.", "$x=\\ro{95^\\circ}$."),
                       ("Arcos de $130^\\circ$ y $40^\\circ$, secantes.", "$x=\\ro{45^\\circ}$.")],
             ilustracion=F.fila([fse, fin, fex]), n_ej=4, cols=1)
    K.bloque(S(4), "Cuadrilátero inscrito",
             "Un cuadrilátero está \\textbf{inscrito} si sus cuatro vértices están sobre una circunferencia. Sus ángulos opuestos abarcan arcos que completan la circunferencia, así que son suplementarios. Recíprocamente, si los ángulos opuestos de un cuadrilátero suman $180^\\circ$, se puede inscribir.",
             definicion="\\alpha+\\gamma=180^\\circ\\qquad\\beta+\\delta=180^\\circ",
             ejemplos=[("$\\alpha=75^\\circ$.", "$\\gamma=\\ro{105^\\circ}$."),
                       ("Rombo no cuadrado.", "\\ro{No} es inscriptible.")],
             ilustracion=F.fila([fcu]), n_ej=4, cols=1)
    K.bloque(S(5), "Relaciones métricas: cuerdas, secantes y tangentes",
             "Si dos cuerdas se cortan, el producto de los segmentos de una es igual al de la otra. Si desde un punto exterior se trazan dos secantes, el producto de cada secante completa por su parte exterior es constante; si una de ellas es tangente, ese producto es el cuadrado de la tangente. Todas se demuestran con triángulos semejantes.",
             definicion="a\\cdot b=c\\cdot d\\qquad a(a+b)=c(c+d)\\qquad t^2=a(a+b)",
             ejemplos=[("Cuerdas: $a=4$, $b=6$, $c=3$.", "$d=\\ro{8}$."),
                       ("Tangente: $a=4$, $b=5$.", "$t=\\ro{6}$.")],
             ilustracion=F.fila([fcd, fsc, fst]), n_ej=4, cols=1)
    K.bloque(S(6), "Problemas",
             "Ruedas, poleas, relojes, arcos de puentes y túneles se modelan con circunferencias. El radio perpendicular a la tangente, el teorema de Thales y las relaciones métricas permiten calcular distancias que no se pueden medir directamente.",
             definicion="\\text{flecha } f,\\ \\text{luz } \\ell:\\quad \\left(\\dfrac{\\ell}{2}\\right)^2=f(2r-f)",
             ejemplos=[("Luz $24$ m y flecha $6$ m.", "$r=\\ro{15}$ m."),
                       ("Isla de radio $5$ km, faro a $13$ km del centro.", "$\\ro{12}$ km.")],
             n_ej=4, cols=1)

    # ================================================================== Ítems
    s = S
    K.sm(s(1), "B", "La recta tangente a una circunferencia es:", "perpendicular al radio en el punto de tangencia",
         [("paralela al radio", "confunde la posición"), ("secante a la circunferencia", "la corta en un solo punto"), ("igual al diámetro", "confunde recta y segmento")], hab="Representar")
    K.vf(s(1), "M", "Las dos tangentes trazadas desde un punto exterior tienen igual longitud.", True, "Los triángulos $OT_1P$ y $OT_2P$ son congruentes.")
    K.sm(s(2), "B", "Si el ángulo del centro mide $110^\\circ$, el inscrito que abarca el mismo arco mide:", "$55^\\circ$",
         [("$220^\\circ$", "duplica"), ("$110^\\circ$", "no divide"), ("$70^\\circ$", "usa el suplemento")], hab="Resolver problemas")
    K.vf(s(2), "B", "Todo ángulo inscrito en una semicircunferencia es recto.", True, "Es el teorema de Thales.")
    K.sm(s(2), "M", "Un triángulo rectángulo de catetos $6$ y $8$ está inscrito. El radio es:", "$5$",
         [("$10$", "da el diámetro"), ("$7$", "promedia los catetos"), ("$4$", "usa la mitad de un cateto")], hab="Resolver problemas")
    K.sm(s(3), "M", "Dos cuerdas se cortan y abarcan arcos de $100^\\circ$ y $90^\\circ$. El ángulo entre ellas mide:", "$95^\\circ$",
         [("$190^\\circ$", "no divide por $2$"), ("$5^\\circ$", "usa la semidiferencia"), ("$50^\\circ$", "usa un solo arco")], hab="Resolver problemas")
    K.sm(s(3), "A", "Dos secantes desde $P$ abarcan arcos de $130^\\circ$ y $40^\\circ$. El ángulo en $P$ mide:", "$45^\\circ$",
         [("$85^\\circ$", "usa la semisuma"), ("$90^\\circ$", "no divide por $2$"), ("$65^\\circ$", "usa el arco mayor")], hab="Resolver problemas")
    K.vf(s(3), "M", "El ángulo semiinscrito mide la mitad del arco que abarca.", True, "Es igual al inscrito que abarca el mismo arco.")
    K.sm(s(4), "B", "En un cuadrilátero inscrito, si $\\angle A=75^\\circ$, entonces $\\angle C$ mide:", "$105^\\circ$",
         [("$75^\\circ$", "los cree iguales"), ("$15^\\circ$", "usa el complemento"), ("$285^\\circ$", "resta de $360^\\circ$")], hab="Resolver problemas")
    K.vf(s(4), "A", "Todo rombo se puede inscribir en una circunferencia.", False, "Solo el cuadrado; los ángulos opuestos del rombo son iguales.")
    K.sm(s(5), "B", "Dos cuerdas se cortan con $a=4$, $b=6$ y $c=3$. Entonces $d$ es:", "$8$",
         [("$5$", "suma y resta"), ("$2$", "usa $\\dfrac{a\\cdot c}{b}$"), ("$7$", "suma $a$ y $c$")], hab="Resolver problemas")
    K.sm(s(5), "A", "Una tangente $t$ y una secante de parte exterior $4$ e interior $5$. Entonces $t$ mide:", "$6$",
         [("$\\sqrt{20}$", "multiplica $4\\cdot5$"), ("$4{,}5$", "promedia"), ("$9$", "suma")], hab="Resolver problemas")
    K.vf(s(5), "M", "Si dos cuerdas se cortan, la suma de los segmentos de una es igual a la de la otra.", False, "Se igualan los productos, no las sumas.")
    K.sm(s(6), "M", "Un arco de $24$ m de luz y $6$ m de flecha tiene radio:", "$15$ m",
         [("$12$ m", "usa la mitad de la luz"), ("$18$ m", "suma luz y flecha a medias"), ("$30$ m", "da el diámetro")], hab="Modelar")
    K.tp(s(3), "B", "Relaciona cada ángulo con su medida.",
         [("inscrito", "la mitad del arco"), ("interior", "la semisuma de los arcos"), ("exterior", "la semidiferencia de los arcos")], ["el doble del arco"])

    ficha = {"numero": 1, "titulo": "Ángulos y relaciones métricas en la circunferencia",
             "oa": {"numero": "3", "texto": "Resolver problemas que involucren ángulos y relaciones métricas en la circunferencia: ángulo del centro, inscrito, semiinscrito, interior y exterior, cuadrilátero inscrito y relaciones entre cuerdas, secantes y tangentes."},
             "objetivo": "Reconocer los elementos de la circunferencia, calcular ángulos y segmentos con sus teoremas, y resolver problemas.",
             "indicadores": ["Reconocen elementos y propiedades de la circunferencia.", "Relacionan el ángulo del centro y el inscrito.", "Calculan ángulos semiinscritos, interiores y exteriores.",
                             "Aplican la propiedad del cuadrilátero inscrito.", "Aplican las relaciones métricas entre cuerdas, secantes y tangentes.", "Resuelven problemas con circunferencias."],
             "definicion": "Todo \\textbf{ángulo inscrito} mide la mitad del ángulo del centro que abarca el mismo arco.",
             "ejemplo": "Si $\\angle AOB=110^\\circ$, cualquier ángulo inscrito $\\angle APB$ que abarque el arco $AB$ mide $55^\\circ$.", "figuras": []}
    K.escribir(ficha)
    F.escribir()
    registrar_catalogo(COD, {"estado": "migrado", "oa_numero": "OA 3", "oa_oficial": ficha["oa"]["texto"],
                             "oa_resumen": "Ángulos y relaciones métricas en la circunferencia.",
                             "oa_nota": "Borrador: el número y el texto del OA son una redacción provisoria; contrastar con curriculumnacional.cl (3° medio, diferenciado o común)."})


if __name__ == "__main__":
    circ()
