"""Geometría 1.º medio · Semejanza y Teorema de Tales.

Fuentes: secciones «Semejanza», «Criterios» y «Corolarios del criterio AA» de la ficha del docente "Homotecia y
semejanza" (09_homotecia.tex) y la Guía teórico-práctica N°1 de Semejanza. El Teorema de Euclides queda como
ampliación (decisión del docente pendiente; ver docs/GEOMETRIA.md). Las figuras llevan nombres de vértices y de
segmentos (a, b, c, x); las medidas van en el enunciado.
Uso (desde la raíz):  python3 herramientas/fabricas/geo_1m_sem.py  y luego  python3 herramientas/figuras_svg.py"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from algebra_2m import Contenido  # noqa: E402
from geo import Fig, Figuras, _f  # noqa: E402
from geometria_7b import registrar_catalogo  # noqa: E402

COD = "1M-GEO-SEM"
S = lambda k: f"{COD}-{k:02d}"  # noqa: E731
R = lambda t: f"\\ro{{{t}}}"  # noqa: E731
M = lambda t: "$" + R(t) + "$"  # noqa: E731


def par_semejantes(k=1.35, scale=0.55):
    """Triángulos ABC y DEF semejantes (DEF = k·ABC), separados, con arcos iguales en ángulos homólogos."""
    tri = [(0, 0), (3.6, 0), (1.2, 2.4)]
    ox = 5.8
    F = Fig(scale)
    for n, (x, y) in zip("ABC", tri):
        F.pt(n, x, y)
    for n, (x, y) in zip("DEF", tri):
        F.pt(n, ox + k * x, k * y)
    F.draw("\\draw[fig] (A) -- (B) -- (C) -- cycle; \\draw[fig] (D) -- (E) -- (F) -- cycle;")
    for a, b, c, nom in (("A", "B", "C", "\\alpha"), ("B", "C", "A", "\\beta"), ("D", "E", "F", "\\alpha"), ("E", "F", "D", "\\beta")):
        F.arco(a, b, c, nom, r=4.5)
    for n, pos in (("A", "below left"), ("B", "below right"), ("C", "above"), ("D", "below left"), ("E", "below right"), ("F", "above")):
        F.draw(f"\\node[{pos}, inner sep=2pt] at ({n}) {{${n}$}};")
    return F.tex()


def paralela(scale=0.7, x="x"):
    """Triángulo ABC con DE paralelo a BC (D en AB, E en AC)."""
    F = Fig(scale)
    F.pt("A", 1.6, 3.2, "A", "above")
    F.pt("B", 0, 0, "B", "below left")
    F.pt("C", 4.2, 0, "C", "below right")
    F.pt("D", 0.8, 1.6, "D", "left")
    F.pt("E", 2.9, 1.6, "E", "right")
    F.draw("\\draw[fig] (A) -- (B) -- (C) -- cycle; \\draw[line width=0.8pt] (D) -- (E);")
    F.draw(f"\\path (D) -- node[above, font=\\small] {{${x}$}} (E);")
    return F.tex()


def reloj(scale=0.6):
    """Segmentos AC y BD que se cortan en P, con AB paralelo a DC."""
    F = Fig(scale)
    F.pt("A", 1, 3, "A", "above left")
    F.pt("B", 3, 3, "B", "above right")
    F.pt("P", 2, 1.75, "P", "right")
    F.pt("C", 5, -2, "C", "below right")
    F.pt("D", -1, -2, "D", "below left")
    F.draw("\\draw[fig] (A) -- (B) -- (P) -- cycle; \\draw[fig] (P) -- (C) -- (D) -- cycle;")
    return F.tex()


def tales(scale=0.6, rot=("a", "b", "c", "d")):
    """Tres paralelas cortadas por dos transversales; segmentos a, b en una y c, d en la otra."""
    s = [f"\\begin{{tikzpicture}}[geo, scale={_f(scale)}]"]
    for y, n in ((3, "L_1"), (1.8, "L_2"), (0, "L_3")):
        s.append(f"  \\draw (-0.6,{_f(y)}) -- (5.2,{_f(y)}) node[right, font=\\small] {{${n}$}};")
    s.append("  \\draw (0.4,3.6) -- (1.6,-0.6); \\draw (2.2,3.6) -- (4.9,-0.6);")
    xa = lambda y: 0.4 + (3.6 - y) * 1.2 / 4.2  # noqa: E731
    xb = lambda y: 2.2 + (3.6 - y) * 2.7 / 4.2  # noqa: E731
    s.append(f"  \\node[left, font=\\small] at ({_f(xa(2.4))},2.4) {{${rot[0]}$}}; \\node[left, font=\\small] at ({_f(xa(0.9))},0.9) {{${rot[1]}$}};")
    s.append(f"  \\node[right, font=\\small] at ({_f(xb(2.4))},2.4) {{${rot[2]}$}}; \\node[right, font=\\small] at ({_f(xb(0.9))},0.9) {{${rot[3]}$}};")
    s.append("\\end{tikzpicture}")
    return "\n".join(s)


def euclides(scale=0.6):
    F = Fig(scale)
    F.pt("A", 0, 0, "A", "below left")
    F.pt("B", 5, 0, "B", "below right")
    F.pt("C", 1.8, 2.4, "C", "above")
    F.pt("D", 1.8, 0, "D", "below")
    F.draw("\\draw[fig] (A) -- (B) -- (C) -- cycle; \\draw[aux] (C) -- (D) node[midway, right] {$h$};")
    F.draw("\\med{A}{D}{$q$} \\med{D}{B}{$p$} \\med{B}{C}{$a$} \\med{C}{A}{$b$}")
    F.arco("C", "A", "B", recto=True)
    F.arco("D", "B", "C", recto=True)
    return F.tex()


def sombras(scale=0.55):
    return (f"\\begin{{tikzpicture}}[geo, scale={_f(scale)}]\n"
            "  \\draw (-0.3,0) -- (7.6,0);\n"
            "  \\draw[line width=1.4pt] (0,0) -- (0,1.2) node[midway, left, font=\\small] {$p$}; \\draw[aux] (0,1.2) -- (1.6,0);\n"
            "  \\path (0,0) -- node[below, font=\\small] {$s$} (1.6,0);\n"
            "  \\draw[line width=1.8pt, verde!50!black] (3.4,0) -- (3.4,3.6) node[midway, left, font=\\small, black] {$x$}; \\draw[aux] (3.4,3.6) -- (8.2,0);\n"
            "  \\path (3.4,0) -- node[below, font=\\small] {$S$} (8.2,0);\n"
            "\\end{tikzpicture}")


def espejo(scale=0.55):
    return (f"\\begin{{tikzpicture}}[geo, scale={_f(scale)}]\n"
            "  \\draw (-0.4,0) -- (8.4,0);\n"
            "  \\draw[line width=1.4pt] (0,0) -- (0,1.6) node[midway, left, font=\\small] {$o$};\n"
            "  \\draw[line width=1.8pt, verde!50!black] (8,0) -- (8,4.8) node[midway, right, font=\\small, black] {$x$};\n"
            "  \\draw[aux] (0,1.6) -- (2,0) -- (8,4.8); \\fill (2,0) circle (1.6pt);\n"
            "  \\path (0,0) -- node[below, font=\\small] {$d$} (2,0); \\path (2,0) -- node[below, font=\\small] {$D$} (8,0);\n"
            "\\end{tikzpicture}")


def sem():
    K = Contenido(COD, "contenido/geometria/1M/sem", "Semejanza y Teorema de Tales", "Semejanza y Tales (OA 8)",
                  "Figuras semejantes, razones de perímetros, áreas y volúmenes, criterios de semejanza, corolarios del criterio AA, Teorema de Tales, Teorema de Euclides y aplicaciones",
                  "OA 8")
    F = Figuras(COD)
    fps, fpa, frl, fts, feu = par_semejantes(), paralela(), reloj(), tales(), euclides()

    # ================================================================== 1. Figuras semejantes
    L = [("B", "$\\triangle ABC\\sim\\triangle DEF$. ¿Qué vértice corresponde a $B$? ¿Qué lado es homólogo de $\\overline{AC}$?\\\\" + F.m(fps), "$" + R("E") + "$ y $" + R("\\overline{DF}") + "$"),
         ("B", "¿Son semejantes dos cuadrados cualesquiera?", R("Sí") + ": ángulos rectos y lados proporcionales."),
         ("B", "¿Son semejantes un rectángulo de $4\\times6$ cm y otro de $6\\times9$ cm?", "$\\dfrac64=\\dfrac96=1{,}5$: " + R("sí") + "."),
         ("B", "¿Son semejantes un rectángulo de $4\\times6$ cm y otro de $5\\times7$ cm?", "$\\dfrac54\\neq\\dfrac76$: " + R("no") + "."),
         ("M", "$\\triangle ABC\\sim\\triangle DEF$, con $\\overline{AB}=6$, $\\overline{BC}=8$, $\\overline{AC}=10$ y $\\overline{DE}=9$. Calcula $\\overline{EF}$ y $\\overline{DF}$.", "$k=1{,}5$: " + R("$12$ y $15$") + "."),
         ("M", "Dos rectángulos semejantes: el menor mide $3\\times5$ cm y el lado mayor del otro mide $20$ cm. ¿Cuánto mide su lado menor?", R(12) + " cm"),
         ("M", "¿Son semejantes dos rectángulos cualesquiera? Explica.", R("No") + ": sus ángulos son iguales, pero sus lados pueden no ser proporcionales."),
         ("M", "¿Son semejantes dos rombos cualesquiera? Explica.", R("No") + ": sus lados son proporcionales, pero sus ángulos pueden ser distintos."),
         ("M", "$\\triangle PQR\\sim\\triangle XYZ$ con razón $\\dfrac23$. Si $\\overline{XY}=12$, ¿cuánto mide $\\overline{PQ}$?", R(8)),
         ("A", "Un triángulo tiene lados $4$, $6$ y $7$ cm. Uno semejante tiene perímetro $51$ cm. Calcula sus lados.", "$k=3$: " + R("$12$, $18$ y $21$ cm") + "."),
         ("A", "Una hoja A4 mide $21\\times29{,}7$ cm y al doblarla por la mitad queda de $14{,}85\\times21$. ¿Son semejantes?", "$\\dfrac{29{,}7}{21}\\approx1{,}414$ y $\\dfrac{21}{14{,}85}\\approx1{,}414$: " + R("sí") + "."),
         ("A", "¿Es toda figura congruente también semejante? ¿Y al revés?", R("Sí") + ", con razón $1$; al revés, " + R("no") + "."),
         ("A", "Demuestra que si dos triángulos son semejantes con razón $k$, la razón de sus alturas homólogas es $k$.", "Las alturas forman triángulos rectángulos semejantes por AA; sus hipotenusas están en razón $k$, luego " + R("las alturas también") + ".")]
    L.append(("B", "$\\triangle ABC\\sim\\triangle DEF$ y $\\angle A=50^\\circ$. ¿Cuánto mide $\\angle D$?", M("50^\\circ")))
    K.seccion("Figuras semejantes y razón de semejanza", S(1), "practica",
              "Dos figuras son semejantes si sus ángulos homólogos son iguales y sus lados homólogos son proporcionales.", L, cols=1, cols_sol=1, hab="Representar")

    # ================================================================== 2. Razón de perímetros, áreas, volúmenes
    L = [("B", "Dos triángulos semejantes tienen razón $\\dfrac25$. Si el perímetro del mayor es $60$ cm, ¿cuál es el del menor?", R(24) + " cm"),
         ("B", "Dos figuras semejantes tienen razón $3$. ¿Cuál es la razón de sus áreas?", R(9)),
         ("B", "Dos cubos semejantes tienen razón $2$. ¿Cuál es la razón de sus volúmenes?", R(8)),
         ("B", "Si la razón de semejanza es $3$, ¿es la razón de las áreas $6$?", R("No") + ": es $9$."),
         ("M", "Dos triángulos semejantes tienen perímetros de $18$ y $45$ cm. Si el área del menor es $12$ cm$^2$, ¿cuál es la del mayor?", "$k=2{,}5$: $12\\cdot6{,}25=" + R(75) + "$ cm$^2$"),
         ("M", "Dos triángulos semejantes de razón $\\dfrac25$: si el área del mayor es $150$ cm$^2$, ¿cuál es la del menor?", "$150\\cdot\\dfrac{4}{25}=" + R(24) + "$ cm$^2$"),
         ("M", "Dos figuras semejantes tienen áreas $16$ y $81$ cm$^2$. ¿Cuál es la razón de semejanza?", M("\\dfrac49")),
         ("M", "Dos esferas tienen radios $3$ y $6$ cm. ¿Cuántas veces mayor es el volumen de la grande?", R(8) + " veces."),
         ("M", "Una maqueta a escala $1:100$ tiene volumen $1{.}500$ cm$^3$. ¿Cuál es el volumen real?", "$1{.}500\\cdot10^6$ cm$^3=" + R("1{.}500") + "$ m$^3$"),
         ("A", "Dos botellas semejantes tienen alturas $20$ y $30$ cm. La menor contiene $400$ mL. ¿Cuánto contiene la mayor?", "$400\\cdot1{,}5^3=" + R("1{.}350") + "$ mL"),
         ("A", "Dos cuerpos semejantes tienen volúmenes $27$ y $125$ cm$^3$. ¿Cuál es la razón de sus áreas?", "$k=\\dfrac35$: " + M("\\dfrac{9}{25}")),
         ("A", "Una figura de área $20$ cm$^2$ se amplía hasta $180$ cm$^2$. Si su perímetro era $18$ cm, ¿cuál es el nuevo?", "$k=3$: " + R(54) + " cm"),
         ("A", "Un globo esférico se infla hasta duplicar su radio. ¿Cuánto aumenta su superficie y su volumen?", "La superficie se " + R("cuadruplica") + " y el volumen se " + R("multiplica por $8$") + ".")]
    L.append(("B", "Dos cuadrados semejantes tienen lados $2$ y $6$ cm. ¿Cuál es la razón de sus perímetros?", R(3)))
    K.seccion("Razón entre perímetros, áreas y volúmenes", S(2), "practica",
              "Si la razón de semejanza es $k$: perímetros y longitudes en razón $k$, áreas en razón $k^2$ y volúmenes en razón $k^3$.", L, cols=1, cols_sol=1, hab="Argumentar")

    # ================================================================== 3. Criterios
    L = []
    for t1, t2, sol, d in (("$4$, $6$, $8$", "$6$, $9$, $12$", "LLL, razón $1{,}5$", "B"), ("$6$, $8$, $12$", "$9$, $12$, $18$", "LLL, razón $1{,}5$", "B"),
                           ("$5$, $7$, $9$", "$10$, $14$, $20$", "no son semejantes", "M"), ("$2$, $3$, $4$", "$6$, $9$, $11$", "no son semejantes", "M")):
        L.append((d, f"¿Son semejantes los triángulos de lados {t1} y {t2}? Indica el criterio.", R(sol) + "."))
    L += [("B", "Un triángulo tiene ángulos de $40^\\circ$ y $75^\\circ$, y otro de $65^\\circ$ y $40^\\circ$. ¿Son semejantes?", "El tercero del primero es $65^\\circ$: " + R("sí, por AA") + "."),
          ("B", "Un triángulo tiene lados $3$ y $5$ con ángulo comprendido de $50^\\circ$; otro, $9$ y $15$ con $50^\\circ$. ¿Son semejantes?", R("Sí, por LAL") + " (razón $3$)."),
          ("M", "Un triángulo tiene ángulos de $50^\\circ$ y $60^\\circ$, y otro de $60^\\circ$ y $80^\\circ$. ¿Son semejantes?", "El primero tiene $50$, $60$, $70$; el segundo, $60$, $80$, $40$: " + R("no") + "."),
          ("M", "¿Qué datos mínimos se necesitan para aplicar el criterio LAL?", R("Dos pares de lados proporcionales y el ángulo comprendido igual") + "."),
          ("M", "¿Por qué basta con dos pares de ángulos iguales (AA) y no se necesitan los tres?", "Porque los ángulos suman $180^\\circ$: el " + R("tercero queda determinado") + "."),
          ("A", "Los triángulos de lados $x$, $6$, $8$ y $9$, $12$, $15$ son semejantes en ese orden. Calcula $x$ y la razón.", "$k=\\dfrac{12}{8}=1{,}5$: $x=" + R(6) + "$"),
          ("A", "¿Existe un criterio «LLA» de semejanza? Explica con un ejemplo.", R("No") + ": dos lados proporcionales y un ángulo no comprendido pueden dar dos triángulos distintos."),
          ("A", "Demuestra que dos triángulos rectángulos isósceles cualesquiera son semejantes.", "Ambos tienen ángulos de $90^\\circ$ y $45^\\circ$: " + R("AA") + "."),
          ("A", "Demuestra que el segmento que une los puntos medios de dos lados de un triángulo mide la mitad del tercer lado.", "Por LAL, el triángulo pequeño es semejante con razón $\\dfrac12$ (ángulo común y lados a la mitad): " + R("mide la mitad") + " y es paralelo.")]
    L.append(("B", "Un triángulo tiene ángulos de $90^\\circ$ y $30^\\circ$; otro, de $60^\\circ$ y $90^\\circ$. ¿Son semejantes?", R("Sí, por AA") + "."))
    K.seccion("Criterios de semejanza de triángulos", S(3), "practica",
              "Usa AA (dos ángulos), LAL (dos lados proporcionales y el ángulo comprendido) o LLL (tres lados proporcionales).", L, cols=1, cols_sol=1, hab="Argumentar")

    # ================================================================== 4. Corolarios AA
    L = [("B", "En el $\\triangle ABC$, $\\overline{DE}\\parallel\\overline{BC}$, $\\overline{AD}=4$, $\\overline{DB}=6$ y $\\overline{BC}=15$. Calcula $x=\\overline{DE}$.\\\\" + F.m(fpa), "$\\dfrac{4}{10}=\\dfrac{x}{15}$: $x=" + R(6) + "$"),
         ("B", "En el mismo triángulo, $\\overline{AD}=3$, $\\overline{AB}=9$ y $\\overline{BC}=12$. Calcula $\\overline{DE}$.", R(4)),
         ("B", "¿Son semejantes dos triángulos equiláteros cualesquiera?", R("Sí") + ": todos sus ángulos miden $60^\\circ$."),
         ("B", "Dos triángulos rectángulos tienen un ángulo agudo de $35^\\circ$. ¿Son semejantes?", R("Sí") + ", por AA (el recto y el de $35^\\circ$)."),
         ("M", "$\\overline{AB}\\parallel\\overline{DC}$ y los segmentos se cortan en $P$. Si $\\overline{PA}=4$, $\\overline{PC}=10$ y $\\overline{AB}=6$, calcula $\\overline{DC}$.\\\\" + F.m(frl), "$\\dfrac{4}{10}=\\dfrac{6}{\\overline{DC}}$: " + R(15)),
         ("M", "En la misma figura, $\\overline{PB}=3$ y $\\overline{PD}=7{,}5$. ¿Es coherente con la razón anterior?", "$\\dfrac{3}{7{,}5}=0{,}4=\\dfrac{4}{10}$: " + R("sí") + "."),
         ("M", "Dos triángulos isósceles tienen ángulo del vértice de $40^\\circ$. ¿Son semejantes? ¿Cuánto miden sus ángulos basales?", R("Sí") + "; los basales miden " + R("$70^\\circ$") + "."),
         ("M", "En $\\triangle ABC$, $\\overline{DE}\\parallel\\overline{BC}$ con $\\overline{AD}=x$, $\\overline{DB}=4$, $\\overline{AE}=6$ y $\\overline{EC}=8$. Calcula $x$.", "$\\dfrac{x}{4}=\\dfrac{6}{8}$: $x=" + R(3) + "$"),
         ("M", "Explica por qué $\\overline{DE}\\parallel\\overline{BC}$ produce $\\triangle ADE\\sim\\triangle ABC$.", "El ángulo $A$ es " + R("común") + " y $\\angle ADE=\\angle ABC$ son " + R("correspondientes") + ": AA."),
         ("A", "Demuestra que en la figura del reloj de arena $\\triangle PAB\\sim\\triangle PCD$.", "$\\angle APB=\\angle CPD$ " + R("opuestos por el vértice") + " y $\\angle PAB=\\angle PCD$ " + R("alternos internos") + ": AA."),
         ("A", "Una rampa sube $1{,}2$ m en un recorrido horizontal de $8$ m. ¿A qué altura está un punto a $3$ m horizontales del inicio?", "$\\dfrac{h}{3}=\\dfrac{1{,}2}{8}$: $h=" + R("0{,}45") + "$ m"),
         ("A", "Dos triángulos tienen sus lados respectivamente perpendiculares. ¿Son semejantes? Explica.", R("Sí") + ": sus ángulos correspondientes son iguales."),
         ("A", "En $\\triangle ABC$, $\\overline{DE}\\parallel\\overline{BC}$, $\\overline{AD}=2x$, $\\overline{DB}=x+3$, $\\overline{DE}=8$ y $\\overline{BC}=14$. Calcula $x$.", "$\\dfrac{2x}{3x+3}=\\dfrac{8}{14}$: $28x=24x+24$, $x=" + R(6) + "$")]
    L.append(("B", "En $\\triangle ABC$, $\\overline{DE}\\parallel\\overline{BC}$. ¿Qué triángulo es semejante a $\\triangle ABC$?", M("\\triangle ADE")))
    K.seccion("Corolarios del criterio AA", S(4), "practica",
              "Busca dos pares de ángulos iguales: ángulos rectos, comunes, opuestos por el vértice o formados por paralelas.", L, cols=1, cols_sol=1, hab="Argumentar")

    # ================================================================== 5. Tales y división de segmentos
    L = [("B", "$L_1\\parallel L_2\\parallel L_3$. Si $a=3$, $b=5$ y $c=4{,}5$, calcula $d$.\\\\" + F.m(fts), "$\\dfrac35=\\dfrac{4{,}5}{d}$: $d=" + R("7{,}5") + "$"),
         ("B", "En la misma figura, $a=4$, $b=6$ y $d=9$. Calcula $c$.", R(6)),
         ("B", "En la misma figura, $a=2$, $c=3$ y $d=6$. Calcula $b$.", R(4)),
         ("B", "¿Qué dice el teorema de Tales?", "Las paralelas cortan a las transversales en segmentos " + R("proporcionales") + "."),
         ("M", "En la figura, $a=x$, $b=x+2$, $c=6$ y $d=9$. Calcula $x$.", "$9x=6x+12$: $x=" + R(4) + "$"),
         ("M", "En la figura, $a=5$, $b=8$ y $c+d=26$. Calcula $c$ y $d$.", "$c=" + R(10) + "$ y $d=" + R(16) + "$"),
         ("M", "Divide un segmento de $12$ cm en la razón $1:2$ usando Tales. ¿Cuánto mide cada parte?", R("$4$ y $8$ cm") + "."),
         ("M", "Los segmentos $a=4$, $b=6$, $c=5$ y $d=7$, ¿pueden estar determinados por tres paralelas? Explica.", "$\\dfrac46\\neq\\dfrac57$: " + R("no") + ", por el recíproco de Tales."),
         ("M", "Describe cómo dividir un segmento $\\overline{AB}$ en $3$ partes iguales con regla y compás.", "Se traza un rayo desde $A$, se marcan " + R("tres segmentos iguales") + ", se une el último con $B$ y se trazan paralelas por las otras marcas."),
         ("A", "Tres terrenos tienen frentes a una calle entre paralelas: $20$, $30$ y $40$ m. El fondo total, en otra calle, mide $108$ m. ¿Cuánto mide el fondo de cada uno?", "$k=1{,}2$: " + R("$24$, $36$ y $48$ m") + "."),
         ("A", "En la figura, $a=x-1$, $b=2x$, $c=3$ y $d=8$. Calcula $x$.", "$8x-8=6x$: $x=" + R(4) + "$"),
         ("A", "Demuestra Tales con la figura: traza una paralela a la segunda transversal y usa triángulos semejantes.", "Se forman triángulos con " + R("lados paralelos") + ", semejantes por AA; sus lados homólogos dan $\\dfrac{a}{b}=\\dfrac{c}{d}$."),
         ("A", "Un segmento de $35$ cm se divide en tres partes proporcionales a $2$, $3$ y $2$. ¿Cuánto mide cada parte?", R("$10$, $15$ y $10$ cm") + ".")]
    L.append(("B", "En la figura de Tales, $a=2$, $b=4$ y $c=3$. Calcula $d$.", R(6)))
    K.seccion("Teorema de Tales y división de segmentos", S(5), "practica",
              "Si $L_1\\parallel L_2\\parallel L_3$, entonces $\\dfrac{a}{b}=\\dfrac{c}{d}$.", L, cols=1, cols_sol=1, hab="Resolver problemas")

    # ================================================================== 6. Euclides
    L = [("B", "En la figura, $p=16$ y $q=9$. Calcula la altura $h$.\\\\" + F.m(feu), "$h^2=144$: $h=" + R(12) + "$"),
         ("B", "En la misma figura, $p=4$ y $q=9$. Calcula $h$.", R(6)),
         ("B", "Si $c=10$ y $p=6{,}4$, calcula el cateto $a$.", "$a^2=64$: $a=" + R(8) + "$"),
         ("B", "Escribe las tres relaciones de Euclides con $h$, $p$, $q$, $a$, $b$ y $c$.", M("h^2=pq,\\ a^2=cp,\\ b^2=cq")),
         ("M", "Si $p=16$ y $q=9$, calcula $c$, $a$ y $b$.", "$c=25$: $a=" + R(20) + "$ y $b=" + R(15) + "$"),
         ("M", "Si $c=10$, $a=8$ y $b=6$, calcula $p$, $q$ y $h$.", "$p=" + R("6{,}4") + "$, $q=" + R("3{,}6") + "$ y $h=" + R("4{,}8") + "$"),
         ("M", "Si $p=4$ y $h=6$, calcula $q$ y $c$.", "$q=" + R(9) + "$ y $c=" + R(13) + "$"),
         ("M", "La hipotenusa mide $25$ cm y un cateto $15$ cm. Calcula la proyección de ese cateto y la altura.", "$q=9$, $p=16$: $h=" + R(12) + "$ cm"),
         ("M", "Si $q=3{,}6$ y $c=10$, calcula $p$, $h$ y $b$.", "$p=6{,}4$, $h=" + R("4{,}8") + "$ y $b=" + R(6) + "$"),
         ("A", "Demuestra $h=\\dfrac{a\\cdot b}{c}$ calculando el área del triángulo de dos formas.", "$\\dfrac{ab}{2}=\\dfrac{ch}{2}$: " + M("h=\\dfrac{ab}{c}")),
         ("A", "Demuestra el teorema de Pitágoras sumando $a^2=cp$ y $b^2=cq$.", "$a^2+b^2=c(p+q)=" + R("c^2") + "$"),
         ("A", "Demuestra $h^2=pq$ a partir de la semejanza de los dos triángulos que forma la altura.", "$\\triangle ADC\\sim\\triangle CDB$ por AA: $\\dfrac{h}{q}=\\dfrac{p}{h}$, luego " + M("h^2=pq")),
         ("A", "En un triángulo rectángulo, $h=6$ y $p=3q$. Calcula $p$, $q$ y $c$.", "$3q^2=36$: $q=" + R("2\\sqrt3") + "$, $p=" + R("6\\sqrt3") + "$ y $c=" + R("8\\sqrt3") + "$")]
    L.append(("B", "Si $c=13$ y $q=4$, calcula el cateto $b$.", "$b^2=52$: $b=" + R("2\\sqrt{13}") + "$"))
    K.seccion("Teorema de Euclides", S(6), "practica",
              "La altura sobre la hipotenusa forma triángulos semejantes: $h^2=p\\cdot q$, $a^2=c\\cdot p$ y $b^2=c\\cdot q$.", L, cols=1, cols_sol=1, hab="Resolver problemas")

    # ================================================================== 7. Problemas
    fsb, fes = F.m(sombras()), F.m(espejo())
    L = [("B", "Una persona de $p=1{,}6$ m proyecta una sombra de $s=2$ m y, a la misma hora, un árbol proyecta $S=15$ m. ¿Cuánto mide el árbol?\\\\" + fsb, "$\\dfrac{x}{15}=\\dfrac{1{,}6}{2}$: $x=" + R(12) + "$ m"),
         ("B", "Un poste de $3$ m proyecta una sombra de $4{,}5$ m; un edificio, una de $27$ m. ¿Cuál es la altura del edificio?", R(18) + " m"),
         ("B", "En un mapa $1:25{.}000$, un camino mide $6$ cm. ¿Cuánto mide en la realidad?", R("1{,}5") + " km"),
         ("B", "Una foto de $4\\times6$ cm se amplía de modo que el lado menor mide $10$ cm. ¿Cuánto mide el mayor?", R(15) + " cm"),
         ("M", "Sofía pone un espejo a $D=6$ m de un árbol y retrocede $d=1{,}5$ m hasta ver la copa. Sus ojos están a $o=1{,}6$ m. ¿Cuánto mide el árbol?\\\\" + fes, "$\\dfrac{x}{6}=\\dfrac{1{,}6}{1{,}5}$: $x=" + R("6{,}4") + "$ m"),
         ("M", "Un niño de $1{,}2$ m proyecta una sombra de $0{,}8$ m. ¿Qué sombra proyecta a la vez una torre de $45$ m?", R(30) + " m"),
         ("M", "Para medir el ancho de un río se forman dos triángulos semejantes con lados $4$ m y $6$ m en tierra, y $5$ m frente al ancho $x$. Si $\\dfrac{x}{6}=\\dfrac{5}{4}$, ¿cuánto mide el río?", R("7{,}5") + " m"),
         ("M", "En un plano a escala $1:50$, una mesa mide $3\\times2$ cm. ¿Cuál es su área real?", "$1{,}5\\times1$ m: " + R("1{,}5") + " m$^2$"),
         ("A", "Un árbol proyecta una sombra de $12$ m. Un palo de $2$ m, clavado verticalmente al final de la sombra, proyecta una de $1{,}5$ m. ¿Cuánto mide el árbol?", R(16) + " m"),
         ("A", "Una cámara oscura de $20$ cm de profundidad forma una imagen de $4$ cm de un edificio a $150$ m. ¿Cuánto mide el edificio?", "$\\dfrac{x}{150}=\\dfrac{4}{20}$: $x=" + R(30) + "$ m"),
         ("A", "Desde $1{,}5$ m de altura, alguien ve alineados el borde de un muro de $3$ m (a $4$ m de distancia) y la punta de una torre a $40$ m. ¿Cuánto mide la torre?", "$\\dfrac{x-1{,}5}{40}=\\dfrac{1{,}5}{4}$: $x=" + R("16{,}5") + "$ m"),
         ("A", "Una maqueta de un estadio a escala $1:500$ tiene una cancha de $21\\times14$ cm. ¿Cuántos m$^2$ de pasto tiene la cancha real?", "$105\\times70$ m: " + R("7{.}350") + " m$^2$")]
    K.seccion("Problemas: sombras, espejos y escalas", S(7), "problema_rutinario",
              "Identifica los dos triángulos semejantes, justifica con AA y plantea una proporción entre lados homólogos.", L, cols=1, cols_sol=1, hab="Modelar")

    # ================================================================== Teoría
    K.bloque(S(1), "Figuras semejantes y razón de semejanza",
             "Dos polígonos son \\textbf{semejantes} ($\\sim$) si sus ángulos correspondientes son iguales y sus lados homólogos son proporcionales. La constante $k$ es la \\textbf{razón de semejanza}. El orden de las letras indica la correspondencia: en $\\triangle ABC\\sim\\triangle DEF$, $A$ corresponde a $D$, $B$ a $E$ y $C$ a $F$.",
             definicion="\\triangle ABC\\sim\\triangle DEF\\ \\Leftrightarrow\\ \\dfrac{\\overline{DE}}{\\overline{AB}}=\\dfrac{\\overline{EF}}{\\overline{BC}}=\\dfrac{\\overline{DF}}{\\overline{AC}}=k",
             ejemplos=[("Rectángulos de $4\\times6$ y $6\\times9$.", "Razón $1{,}5$: \\ro{semejantes}."),
                       ("$\\overline{AB}=6$, $\\overline{DE}=9$, $\\overline{BC}=8$.", "$\\overline{EF}=\\ro{12}$.")],
             ilustracion=F.fila([par_semejantes()]), n_ej=4, cols=1)
    K.bloque(S(2), "Razón entre perímetros, áreas y volúmenes",
             "Si dos figuras son semejantes con razón $k$, todos sus elementos lineales (lados, perímetros, alturas, radios, diagonales) están en razón $k$; sus áreas, en razón $k^2$, y si son cuerpos, sus volúmenes en razón $k^3$.",
             definicion="\\dfrac{P'}{P}=k\\qquad\\dfrac{A'}{A}=k^2\\qquad\\dfrac{V'}{V}=k^3",
             ejemplos=[("Razón $\\dfrac25$, perímetro mayor $60$.", "Menor: $\\ro{24}$."),
                       ("Botellas de $20$ y $30$ cm de alto; la menor, $400$ mL.", "$\\ro{1{.}350}$ mL.")],
             n_ej=4, cols=1)
    K.bloque(S(3), "Criterios de semejanza de triángulos",
             "Para probar que dos triángulos son semejantes no hace falta verificar todo: basta uno de estos criterios. \\textbf{AA}: dos pares de ángulos iguales. \\textbf{LAL}: dos pares de lados proporcionales y el ángulo comprendido igual. \\textbf{LLL}: tres pares de lados proporcionales.",
             definicion="\\text{AA}\\qquad\\text{LAL}\\qquad\\text{LLL}",
             ejemplos=[("Lados $6$, $8$, $12$ y $9$, $12$, $18$.", "Razón $1{,}5$: \\ro{LLL}."),
                       ("Ángulos $40^\\circ$, $75^\\circ$ y $65^\\circ$, $40^\\circ$.", "\\ro{AA}.")],
             n_ej=4, cols=1)
    K.bloque(S(4), "Corolarios del criterio AA",
             "Son semejantes: dos triángulos equiláteros; dos triángulos rectángulos con un ángulo agudo igual; dos isósceles con igual ángulo del vértice. Una paralela a un lado de un triángulo determina un triángulo semejante al original, y dos segmentos que se cortan entre paralelas forman un «reloj de arena» de triángulos semejantes.",
             definicion="\\overline{DE}\\parallel\\overline{BC}\\ \\Rightarrow\\ \\dfrac{\\overline{AD}}{\\overline{AB}}=\\dfrac{\\overline{AE}}{\\overline{AC}}=\\dfrac{\\overline{DE}}{\\overline{BC}}",
             ejemplos=[("$\\overline{AD}=4$, $\\overline{DB}=6$, $\\overline{BC}=15$.", "$\\overline{DE}=\\ro{6}$."),
                       ("Reloj de arena: $\\overline{PA}=4$, $\\overline{PC}=10$, $\\overline{AB}=6$.", "$\\overline{DC}=\\ro{15}$.")],
             ilustracion=F.fila([paralela(), reloj()]), n_ej=4, cols=1)
    K.bloque(S(5), "Teorema de Tales y división de segmentos",
             "Si tres o más paralelas son cortadas por dos transversales, los segmentos que determinan en una son proporcionales a los correspondientes en la otra. Recíprocamente, si los segmentos son proporcionales, las rectas son paralelas. Con Tales se divide un segmento en partes iguales o en una razón dada.",
             definicion="L_1\\parallel L_2\\parallel L_3\\ \\Rightarrow\\ \\dfrac{a}{b}=\\dfrac{c}{d}",
             ejemplos=[("$a=3$, $b=5$, $c=4{,}5$.", "$d=\\ro{7{,}5}$."),
                       ("$12$ cm en razón $1:2$.", "$\\ro{4}$ y $\\ro{8}$ cm.")],
             ilustracion=F.fila([tales()]), n_ej=4, cols=1)
    K.bloque(S(6), "Teorema de Euclides",
             "En un triángulo rectángulo, la altura $h$ sobre la hipotenusa la divide en las proyecciones $p$ y $q$ de los catetos $a$ y $b$, y forma dos triángulos semejantes entre sí y al original (por AA).",
             definicion="h^2=p\\cdot q\\qquad a^2=c\\cdot p\\qquad b^2=c\\cdot q\\qquad h=\\dfrac{a\\cdot b}{c}",
             ejemplos=[("$p=16$ y $q=9$.", "$h=\\ro{12}$, $a=\\ro{20}$, $b=\\ro{15}$."),
                       ("$c=10$, $a=8$, $b=6$.", "$h=\\ro{4{,}8}$.")],
             observacion=["Este teorema es ampliación de 1° medio: su inclusión queda sujeta a la decisión del docente."],
             ilustracion=F.fila([euclides()]), n_ej=4, cols=1)
    K.bloque(S(7), "Problemas: sombras, espejos y escalas",
             "Los rayos del sol son paralelos, así que un objeto y su sombra forman triángulos semejantes a los de otro objeto a la misma hora. En un espejo, el ángulo de incidencia es igual al de reflexión, y también se forman triángulos semejantes.",
             definicion="\\dfrac{\\text{altura}_1}{\\text{sombra}_1}=\\dfrac{\\text{altura}_2}{\\text{sombra}_2}",
             ejemplos=[("Persona de $1{,}6$ m con sombra de $2$ m; árbol con sombra de $15$ m.", "$\\ro{12}$ m."),
                       ("Espejo a $6$ m del árbol, persona a $1{,}5$ m, ojos a $1{,}6$ m.", "$\\ro{6{,}4}$ m.")],
             ilustracion=F.fila([sombras(), espejo()]), n_ej=4, cols=1)

    # ================================================================== Ítems
    s = S
    K.sm(s(1), "B", "¿Cuál de estos pares de figuras es siempre semejante?", "dos cuadrados",
         [("dos rectángulos", "olvida la proporción de lados"), ("dos rombos", "olvida los ángulos"), ("dos triángulos isósceles", "olvida los ángulos")], hab="Argumentar")
    K.vf(s(1), "M", "Dos triángulos rectángulos son siempre semejantes.", False, "Necesitan además un ángulo agudo igual.")
    K.sm(s(2), "B", "Si la razón de semejanza es $3$, la razón de las áreas es:", "$9$",
         [("$3$", "usa el factor lineal"), ("$6$", "multiplica por $2$"), ("$27$", "usa el cubo")], hab="Argumentar")
    K.sm(s(2), "A", "Dos botellas semejantes miden $20$ y $30$ cm; la menor contiene $400$ mL. La mayor contiene:", "$1{.}350$ mL",
         [("$600$ mL", "usa la razón lineal"), ("$900$ mL", "usa la razón de áreas"), ("$800$ mL", "duplica")], hab="Modelar")
    K.sm(s(3), "M", "Los triángulos de lados $4$, $6$, $8$ y $6$, $9$, $12$ son semejantes por:", "LLL",
         [("AA", "no se conocen ángulos"), ("LAL", "no se conoce el ángulo comprendido"), ("no son semejantes", "no calcula las razones")], hab="Argumentar")
    K.vf(s(3), "B", "Para el criterio AA bastan dos pares de ángulos iguales.", True, "El tercero queda determinado.")
    K.sm(s(4), "M", "En $\\triangle ABC$, $\\overline{DE}\\parallel\\overline{BC}$, $\\overline{AD}=4$, $\\overline{DB}=6$ y $\\overline{BC}=15$. Entonces $\\overline{DE}$ mide:", "$6$",
         [("$10$", "usa $\\dfrac46$"), ("$9$", "resta"), ("$3{,}75$", "usa $\\dfrac{4}{15}$")], hab="Resolver problemas")
    K.vf(s(4), "M", "Dos triángulos isósceles con igual ángulo del vértice son semejantes.", True, "Sus ángulos basales también son iguales.")
    K.sm(s(5), "B", "Si $L_1\\parallel L_2\\parallel L_3$, $a=3$, $b=5$ y $c=4{,}5$, entonces $d$ es:", "$7{,}5$",
         [("$6{,}5$", "suma $2$"), ("$2{,}7$", "invierte la razón"), ("$8$", "suma $a$ y $b$")], hab="Resolver problemas")
    K.vf(s(5), "A", "Si los segmentos que determinan tres rectas en dos transversales son proporcionales, las rectas son paralelas.", True, "Es el recíproco de Tales.")
    K.sm(s(6), "M", "En un triángulo rectángulo, $p=16$ y $q=9$. La altura $h$ mide:", "$12$",
         [("$12{,}5$", "promedia"), ("$25$", "suma"), ("$144$", "no saca raíz")], hab="Resolver problemas")
    K.sm(s(6), "A", "Si $c=10$ y $a=8$, la proyección $p$ de $a$ es:", "$6{,}4$",
         [("$0{,}8$", "divide $a$ por $c$"), ("$8$", "da el cateto"), ("$3{,}6$", "da la otra proyección")], hab="Resolver problemas")
    K.sm(s(7), "M", "Un poste de $3$ m proyecta $4{,}5$ m de sombra; un edificio, $27$ m. El edificio mide:", "$18$ m",
         [("$40{,}5$ m", "invierte la razón"), ("$25{,}5$ m", "resta"), ("$13{,}5$ m", "divide por $2$")], hab="Modelar")
    K.vf(s(7), "B", "Las sombras se usan para medir alturas porque los rayos del sol son paralelos y forman triángulos semejantes.", True, "Se forman ángulos iguales: AA.")
    K.tp(s(3), "B", "Relaciona cada criterio con lo que exige.",
         [("AA", "dos ángulos iguales"), ("LAL", "dos lados proporcionales y el ángulo comprendido"), ("LLL", "tres lados proporcionales")], ["un lado y un ángulo"])

    ficha = {"numero": 3, "titulo": "Semejanza y Teorema de Tales",
             "oa": {"numero": "8", "texto": "Desarrollar el teorema de Tales mediante las propiedades de la homotecia, para aplicarlo en la resolución de problemas, y aplicar propiedades de la semejanza y de la proporcionalidad a modelos a escala y otras situaciones de la vida diaria y otras asignaturas."},
             "objetivo": "Reconocer figuras semejantes, aplicar los criterios de semejanza de triángulos y los teoremas de Tales y Euclides, y resolver problemas de medición indirecta.",
             "indicadores": ["Reconocen figuras semejantes y su razón.", "Relacionan la razón de semejanza con perímetros, áreas y volúmenes.", "Aplican los criterios AA, LAL y LLL.",
                             "Usan los corolarios del criterio AA.", "Aplican el teorema de Tales.", "Aplican el teorema de Euclides.", "Resuelven problemas de sombras, espejos y escalas."],
             "definicion": "Dos figuras son \\textbf{semejantes} si sus ángulos homólogos son iguales y sus lados homólogos son proporcionales.",
             "ejemplo": "Los triángulos de lados $6$, $8$, $12$ y $9$, $12$, $18$ son semejantes por LLL, con razón $1{,}5$.", "figuras": []}
    K.escribir(ficha)
    F.escribir()
    registrar_catalogo(COD, {"estado": "migrado", "oa_numero": "OA 8", "oa_oficial": ficha["oa"]["texto"],
                             "oa_resumen": "Semejanza, Teorema de Tales y aplicaciones.",
                             "oa_nota": "Borrador: número y texto del OA de 1° medio por contrastar con curriculumnacional.cl. Euclides queda como ampliación."})


if __name__ == "__main__":
    sem()
