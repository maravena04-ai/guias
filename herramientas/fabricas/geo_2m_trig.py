"""Geometría 2.º medio · Razones trigonométricas en el triángulo rectángulo.

No hay ficha del docente de origen: el contenido se construye sobre lo ya trabajado en 8B-GEO-PIT (Pitágoras) y
1M-GEO-SEM (semejanza, criterio AA), y prepara la descomposición de vectores de 2M-GEO-VEC. Se escribe «sen» (uso
chileno). Las figuras llevan nombres de vértices, lados (a, b, c, x) y ángulos (alfa, beta); las medidas y los valores
aproximados de las razones van en el enunciado, para no exigir calculadora.
Uso (desde la raíz):  python3 herramientas/fabricas/geo_2m_trig.py  y luego  python3 herramientas/figuras_svg.py"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from algebra_2m import Contenido  # noqa: E402
from geo import Fig, Figuras, _f  # noqa: E402
from geometria_7b import registrar_catalogo  # noqa: E402

COD = "2M-GEO-TRIG"
S = lambda k: f"{COD}-{k:02d}"  # noqa: E731
R = lambda t: f"\\ro{{{t}}}"  # noqa: E731
M = lambda t: "$" + R(t) + "$"  # noqa: E731
SEN = "\\operatorname{sen}"


def triangulo(lados=("a", "b", "c"), ang=("\\alpha", ""), base=3.6, alto=2.4, scale=0.75):
    """Triángulo ABC rectángulo en C: b = AC horizontal, a = BC vertical, c = AB hipotenusa; ángulo alfa en A, beta en B."""
    F = Fig(scale)
    F.pt("A", 0, 0, "A", "below left")
    F.pt("C", base, 0, "C", "below right")
    F.pt("B", base, alto, "B", "above right")
    F.draw("\\draw[fig] (A) -- (C) -- (B) -- cycle;")
    a, b, c = lados
    for (p, q), n in ((("A", "C"), b), (("C", "B"), a), (("B", "A"), c)):
        if n:
            F.draw(f"\\med{{{p}}}{{{q}}}{{${n}$}}")
    F.arco("C", "B", "A", recto=True)
    if ang[0]:
        F.arco("A", "C", "B", ang[0], r=8)
    if ang[1]:
        F.arco("B", "A", "C", ang[1], r=6)
    return F.tex()


def semejantes(scale=0.7):
    """Tres triángulos rectángulos encajados con el mismo ángulo alfa en A."""
    F = Fig(scale)
    F.pt("A", 0, 0, "A", "below left")
    pend = 0.6
    for i, x in enumerate((1.6, 3.0, 4.4), start=1):
        F.pt(f"C{i}", x, 0, f"C_{i}", "below")
        F.pt(f"B{i}", x, x * pend, f"B_{i}", "above")
        F.draw(f"\\draw[thin] (C{i}) -- (B{i}); \\recto{{B{i}}}{{C{i}}}{{A}}")
    F.draw("\\draw[fig, fill opacity=0.4] (A) -- (C3) -- (B3) -- cycle;")
    F.arco("A", "C3", "B3", "\\alpha", r=7)
    return F.tex()


def notables(scale=0.75, k=1.6):
    """Medio triángulo equilátero de lado 2 (30-60-90) y medio cuadrado de lado 1 (45-45-90), dibujados con factor k."""
    h = math.sqrt(3)
    F = Fig(scale)
    F.pt("P", 0, 0)
    F.pt("Q", 2 * k, 0)
    F.pt("T", k, h * k)
    F.pt("H", k, 0)
    F.draw("\\draw[fig, fill opacity=0.3] (P) -- (Q) -- (T) -- cycle; \\draw[fig] (P) -- (H) -- (T) -- cycle; \\recto{T}{H}{P}")
    F.draw("\\med{P}{H}{$1$} \\med{T}{P}{$2$} \\path (H) -- node[right, pos=0.4, font=\\small, fill=white, inner sep=1pt] {$\\sqrt3$} (T);")
    F.arco("P", "H", "T", "60^\\circ", r=6)
    F.arco("T", "P", "H", "30^\\circ", r=7)
    F.pt("U", 2 * k + 1.2, 0)
    F.pt("V", 3 * k + 1.2, 0)
    F.pt("W", 3 * k + 1.2, k)
    F.draw("\\draw[fig] (U) -- (V) -- (W) -- cycle; \\recto{W}{V}{U} \\med{U}{V}{$1$} \\med{V}{W}{$1$} \\med{W}{U}{$\\sqrt2$}")
    F.arco("U", "V", "W", "45^\\circ", r=5)
    return F.tex()


def elevacion(scale=0.6, depresion=False):
    """Observador a distancia d de un edificio de altura x; ángulo de elevación (o de depresión desde lo alto)."""
    s = [f"\\begin{{tikzpicture}}[geo, scale={_f(scale)}]", "  \\draw (-0.4,0) -- (6.6,0);",
         "  \\draw[fill=azul!12] (5,0) rectangle (6,3.6);", "  \\coordinate (O) at (0,0); \\coordinate (T) at (5,3.6); \\coordinate (Bs) at (5,0);"]
    if depresion:
        s += ["  \\coordinate (H) at (1.5,3.6);", "  \\draw[aux] (T) -- (H); \\draw[thin] (T) -- (O);",
              "  \\pic[angx=10mm, \"$\\alpha$\"] {angle=H--T--O};", "  \\fill (O) circle (1.6pt) node[below] {$P$};"]
    else:
        s += ["  \\draw[thin] (O) -- (T);", "  \\pic[angx=10mm, \"$\\alpha$\"] {angle=Bs--O--T};", "  \\fill (O) circle (1.6pt) node[below] {$P$};"]
    s += ["  \\path (O) -- node[below, font=\\small] {$d$} (Bs);", "  \\node[right, font=\\small] at (6,1.8) {$x$};", "\\end{tikzpicture}"]
    return "\n".join(s)


def escalera(scale=0.8):
    F = Fig(scale)
    F.pt("A", 0, 0)
    F.pt("C", 1.3, 0)
    F.pt("B", 0, 3.4)
    F.draw("\\draw (-0.6,0) -- (2.2,0); \\draw[line width=1.2pt] (0,-0.1) -- (0,3.8); \\draw[line width=1.4pt, naranjo] (C) -- (B);")
    F.draw("\\med{B}{C}{$\\ell$} \\path (A) -- node[left, font=\\small] {$x$} (B);")
    F.arco("C", "B", "A", "\\alpha", r=7)
    return F.tex()


def componentes(scale=0.55):
    """Vector v con ángulo theta respecto del eje x y sus componentes v_x y v_y."""
    return (f"\\begin{{tikzpicture}}[geo, scale={_f(scale)}]\n"
            "  \\draw[-{Latex[length=2mm]}, thick] (-0.5,0) -- (5.6,0) node[right] {\\small $x$};\n"
            "  \\draw[-{Latex[length=2mm]}, thick] (0,-0.5) -- (0,3.8) node[above] {\\small $y$};\n"
            "  \\coordinate (o0) at (0,0); \\coordinate (x0) at (2,0); \\coordinate (v0) at (4.6,3.1);\n"
            "  \\draw[aux] (4.6,0) -- (4.6,3.1) -- (0,3.1);\n"
            "  \\draw[vec, very thick] (o0) -- (v0) node[midway, above left, font=\\small] {$\\vec v$};\n"
            "  \\draw[vec, rojo!80!black] (0,0) -- (4.6,0) node[midway, below, font=\\small] {$v_x$};\n"
            "  \\draw[vec, verde!50!black] (0,0) -- (0,3.1) node[midway, left, font=\\small] {$v_y$};\n"
            "  \\pic[angx=9mm, \"$\\theta$\"] {angle=x0--o0--v0};\n"
            "\\end{tikzpicture}")


def trig():
    K = Contenido(COD, "contenido/geometria/2M/trig", "Razones trigonométricas", "Razones trigonométricas (OA 8)",
                  "Catetos e hipotenusa respecto de un ángulo, seno, coseno y tangente, ángulos notables, cálculo de lados y ángulos, identidades básicas y problemas",
                  "OA 8")
    F = Figuras(COD)
    ftri = triangulo()
    ftab = triangulo(ang=("\\alpha", "\\beta"))
    fsem, fnot = semejantes(), notables()
    fx = triangulo(lados=("x", "", "c"))
    fel, fde, fes, fco = elevacion(), elevacion(depresion=True), escalera(), componentes()
    s_ = SEN

    # ================================================================== 1. Catetos e hipotenusa
    L = [("B", "En el triángulo $ABC$, rectángulo en $C$, ¿qué lado es la hipotenusa?\\\\" + F.m(ftri), "$c=" + R("\\overline{AB}") + "$"),
         ("B", "En la misma figura, ¿cuál es el cateto opuesto y cuál el adyacente al ángulo $\\alpha$?", "Opuesto " + R("$a$") + "; adyacente " + R("$b$") + "."),
         ("B", "En la misma figura, ¿cuál es el cateto opuesto al ángulo $\\beta$ (en $B$)?", R("$b$") + "."),
         ("B", "Si $\\alpha=35^\\circ$, ¿cuánto mide $\\beta$?", "$90^\\circ-35^\\circ=" + R("55^\\circ") + "$"),
         ("B", "¿El cateto adyacente a $\\alpha$ es el mismo que el opuesto a $\\beta$? Explica.", R("Sí") + ": ambos son $b$."),
         ("M", "Los tres triángulos de la figura tienen el ángulo $\\alpha$ en común y un ángulo recto. ¿Por qué son semejantes?\\\\" + F.m(fsem), "Por el criterio " + R("AA") + "."),
         ("M", "En la figura, $\\overline{AC_1}=2$, $\\overline{B_1C_1}=1{,}2$ y $\\overline{AC_3}=5$. Calcula $\\overline{B_3C_3}$.", "$\\dfrac{1{,}2}{2}=\\dfrac{x}{5}$: " + R(3)),
         ("M", "¿Qué tienen en común los cocientes $\\dfrac{\\overline{B_1C_1}}{\\overline{AC_1}}$, $\\dfrac{\\overline{B_2C_2}}{\\overline{AC_2}}$ y $\\dfrac{\\overline{B_3C_3}}{\\overline{AC_3}}$?", "Son " + R("iguales") + ": solo dependen de $\\alpha$."),
         ("M", "En un triángulo rectángulo los catetos miden $6$ y $8$. Calcula la hipotenusa.", R(10)),
         ("M", "En un triángulo rectángulo, ¿puede un cateto medir más que la hipotenusa? Explica.", R("No") + ": $c^2=a^2+b^2$ es mayor que cada cuadrado."),
         ("A", "Demuestra que si dos triángulos rectángulos tienen un ángulo agudo igual, el cociente cateto opuesto / hipotenusa es el mismo en ambos.", "Son semejantes por AA; los lados homólogos son proporcionales, luego " + R("los cocientes son iguales") + "."),
         ("A", "Dos rampas tienen la misma inclinación. Una sube $1$ m en $8$ m horizontales. ¿Cuánto sube la otra en $20$ m horizontales?", "Triángulos semejantes: " + R("2{,}5") + " m"),
         ("A", "¿Por qué el ángulo $\\alpha$ de un triángulo rectángulo siempre es agudo?", "Los otros dos suman $90^\\circ$: cada uno es " + R("menor que $90^\\circ$") + "."),
         ("A", "Un triángulo rectángulo tiene catetos $5$ y $12$. ¿Cuál es el cociente entre el cateto menor y la hipotenusa?", "$c=13$: " + M("\\dfrac{5}{13}"))]
    K.seccion("Catetos, hipotenusa y ángulos agudos", S(1), "practica",
              "Ubica el ángulo: el cateto opuesto está enfrente, el adyacente lo forma junto con la hipotenusa, que está frente al ángulo recto.", L, cols=1, cols_sol=1, hab="Representar")

    # ================================================================== 2. Seno, coseno y tangente
    L = [("B", f"En la figura, $a=3$, $b=4$ y $c=5$. Calcula ${s_}\\alpha$, $\\cos\\alpha$ y $\\tan\\alpha$.\\\\" + F.m(ftri), M("\\dfrac35") + ", " + M("\\dfrac45") + " y " + M("\\dfrac34")),
         ("B", f"Si $a=5$, $b=12$ y $c=13$, calcula ${s_}\\alpha$ y $\\tan\\alpha$.", M("\\dfrac{5}{13}") + " y " + M("\\dfrac{5}{12}")),
         ("B", "Si $a=8$, $b=15$ y $c=17$, calcula $\\cos\\alpha$.", M("\\dfrac{15}{17}")),
         ("B", f"Con $a=3$, $b=4$ y $c=5$, calcula ${s_}\\beta$ y $\\cos\\beta$.", M("\\dfrac45") + " y " + M("\\dfrac35")),
         ("B", "¿Qué razón trigonométrica compara el cateto opuesto con el adyacente?", "La " + R("tangente") + "."),
         ("M", f"Si $a=6$ y $b=8$, calcula $c$ y luego ${s_}\\alpha$, $\\cos\\alpha$ y $\\tan\\alpha$.", "$c=10$: " + M("0{,}6") + ", " + M("0{,}8") + ", " + M("0{,}75")),
         ("M", f"Si $c=25$ y $a=7$, calcula $b$ y ${s_}\\beta$.", "$b=24$: " + M("\\dfrac{24}{25}")),
         ("M", "Si $a=1$ y $b=2$, calcula $\\cos\\alpha$. Racionaliza el resultado.", "$c=\\sqrt5$: " + M("\\dfrac{2\\sqrt5}{5}")),
         ("M", f"Si ${s_}\\alpha=\\dfrac{{4}}{{5}}$, calcula $\\cos\\alpha$ y $\\tan\\alpha$ dibujando un triángulo.", "$a=4$, $c=5$, $b=3$: " + M("\\dfrac35") + " y " + M("\\dfrac43")),
         ("M", f"Si $\\tan\\alpha=\\dfrac{{5}}{{12}}$, calcula ${s_}\\alpha$ y $\\cos\\alpha$.", M("\\dfrac{5}{13}") + " y " + M("\\dfrac{12}{13}")),
         ("A", f"¿Puede ser ${s_}\\alpha=1{{,}}2$ en un triángulo rectángulo? Explica.", R("No") + ": el cateto no puede ser mayor que la hipotenusa."),
         ("A", "¿Para qué ángulos agudos la tangente es mayor que $1$?", "Cuando el cateto opuesto es mayor que el adyacente: " + R("$\\alpha>45^\\circ$") + "."),
         ("A", f"Si los lados de un triángulo rectángulo se duplican, ¿qué pasa con ${s_}\\alpha$?", R("No cambia") + ": el triángulo es semejante."),
         ("A", f"Demuestra que $\\tan\\alpha=\\dfrac{{{s_}\\alpha}}{{\\cos\\alpha}}$.", f"$\\dfrac{{a/c}}{{b/c}}=" + R("\\dfrac ab") + "=\\tan\\alpha$")]
    K.seccion("Seno, coseno y tangente", S(2), "practica",
              f"${s_}\\alpha=\\dfrac{{\\text{{opuesto}}}}{{\\text{{hipotenusa}}}}$, $\\cos\\alpha=\\dfrac{{\\text{{adyacente}}}}{{\\text{{hipotenusa}}}}$ y $\\tan\\alpha=\\dfrac{{\\text{{opuesto}}}}{{\\text{{adyacente}}}}$.", L, cols=1, cols_sol=1, hab="Representar")

    # ================================================================== 3. Ángulos notables
    L = [("B", f"Usa el medio triángulo equilátero de la figura para calcular ${s_}30^\\circ$ y $\\cos 30^\\circ$.\\\\" + F.m(fnot), M("\\dfrac12") + " y " + M("\\dfrac{\\sqrt3}{2}")),
         ("B", f"Usa la misma figura para calcular ${s_}60^\\circ$ y $\\tan 60^\\circ$.", M("\\dfrac{\\sqrt3}{2}") + " y " + M("\\sqrt3")),
         ("B", f"Usa el medio cuadrado de la figura para calcular ${s_}45^\\circ$ y $\\tan45^\\circ$.", M("\\dfrac{\\sqrt2}{2}") + " y " + M(1)),
         ("B", "¿Cuánto vale $\\cos 60^\\circ$?", M("\\dfrac12")),
         ("B", "¿Cuánto vale $\\tan 30^\\circ$?", M("\\dfrac{\\sqrt3}{3}")),
         ("M", f"Calcula ${s_}30^\\circ+\\cos60^\\circ$.", M(1)),
         ("M", f"Calcula ${s_}^2 45^\\circ+\\cos^2 45^\\circ$.", M(1)),
         ("M", "Calcula $\\tan 45^\\circ\\cdot\\tan 30^\\circ\\cdot\\tan 60^\\circ$.", M(1)),
         ("M", "Un triángulo rectángulo tiene un ángulo de $30^\\circ$ e hipotenusa $10$. Calcula sus catetos.", R("$5$ y $5\\sqrt3$") + "."),
         ("M", "Un triángulo rectángulo isósceles tiene catetos de $6$ cm. Calcula la hipotenusa.", M("6\\sqrt2") + " cm"),
         ("A", "Calcula la altura de un triángulo equilátero de lado $8$ cm usando razones trigonométricas.", "$8{\\cdot}" + SEN + "60^\\circ=" + R("4\\sqrt3") + "$ cm"),
         ("A", f"Explica por qué ${s_}30^\\circ=\\cos60^\\circ$.", "En el mismo triángulo, el cateto opuesto a $30^\\circ$ es el " + R("adyacente a $60^\\circ$") + "."),
         ("A", "Calcula el área de un rombo de lado $6$ cm con un ángulo de $60^\\circ$.", "Altura $6\\cdot" + SEN + "60^\\circ=3\\sqrt3$: " + M("18\\sqrt3") + " cm$^2$"),
         ("A", "Ordena de menor a mayor: $" + SEN + "30^\\circ$, $\\cos30^\\circ$, $\\tan45^\\circ$ y $\\tan60^\\circ$.", "$0{,}5<0{,}87<1<1{,}73$: " + R("en ese orden") + ".")]
    K.seccion("Ángulos notables: $30^\\circ$, $45^\\circ$ y $60^\\circ$", S(3), "practica",
              "Divide un triángulo equilátero de lado $2$ por su altura (30° y 60°) o un cuadrado de lado $1$ por su diagonal (45°).", L, cols=1, cols_sol=1, hab="Argumentar")

    # ================================================================== 4. Calcular lados
    L = [("B", f"En la figura, $c=20$ y $\\alpha=30^\\circ$. Calcula el cateto $x$ opuesto a $\\alpha$.\\\\" + F.m(fx), f"$x=20\\cdot{s_}30^\\circ=" + R(10) + "$"),
         ("B", f"En la misma figura, $c=10$ y $\\alpha=35^\\circ$. Calcula $x$. Usa ${s_}35^\\circ\\approx0{{,}}57$.", "$x\\approx" + R("5{,}7") + "$"),
         ("B", "Un triángulo rectángulo tiene hipotenusa $12$ y un ángulo de $60^\\circ$. Calcula el cateto adyacente a ese ángulo.", "$12\\cos60^\\circ=" + R(6) + "$"),
         ("B", "Un cateto mide $8$ y el ángulo adyacente $45^\\circ$. Calcula el otro cateto.", "$8\\tan45^\\circ=" + R(8) + "$"),
         ("B", "¿Qué razón usas si conoces el ángulo, el cateto adyacente y buscas el opuesto?", "La " + R("tangente") + "."),
         ("M", f"En el triángulo $ABC$, $b=15$ y $\\alpha=40^\\circ$. Calcula $a$. Usa $\\tan40^\\circ\\approx0{{,}}84$.\\\\" + F.m(ftri), "$a\\approx" + R("12{,}6") + "$"),
         ("M", "En el triángulo $ABC$, $b=15$ y $\\alpha=40^\\circ$. Calcula $c$. Usa $\\cos40^\\circ\\approx0{,}77$.", "$c=\\dfrac{15}{0{,}77}\\approx" + R("19{,}5") + "$"),
         ("M", f"En el triángulo $ABC$, $a=9$ y $\\alpha=25^\\circ$. Calcula $c$. Usa ${s_}25^\\circ\\approx0{{,}}42$.", "$c=\\dfrac{9}{0{,}42}\\approx" + R("21{,}4") + "$"),
         ("M", "Un triángulo rectángulo tiene un ángulo de $30^\\circ$ y el cateto opuesto mide $7$. Calcula la hipotenusa y el otro cateto.", "$c=" + R(14) + "$ y $b=" + R("7\\sqrt3") + "$"),
         ("M", "Resuelve el triángulo rectángulo con $c=50$ y $\\alpha=60^\\circ$: calcula $a$, $b$ y $\\beta$.", "$a=" + R("25\\sqrt3") + "$, $b=" + R(25) + "$, $\\beta=" + R("30^\\circ") + "$"),
         ("A", "Calcula el área de un triángulo rectángulo de hipotenusa $10$ cm y un ángulo de $30^\\circ$.", "Catetos $5$ y $5\\sqrt3$: " + M("\\dfrac{25\\sqrt3}{2}") + " cm$^2$"),
         ("A", "Calcula el perímetro de un rectángulo cuya diagonal mide $20$ cm y forma $30^\\circ$ con la base.", "Lados $10\\sqrt3$ y $10$: " + M("20+20\\sqrt3") + " cm"),
         ("A", "Un triángulo isósceles tiene lados iguales de $10$ cm y ángulos basales de $40^\\circ$. Calcula su base. Usa $\\cos40^\\circ\\approx0{,}77$.", "$2\\cdot10\\cdot0{,}77=" + R("15{,}4") + "$ cm"),
         ("A", "Calcula el lado de un hexágono regular inscrito en una circunferencia de radio $r$, usando el triángulo con ángulo central de $60^\\circ$.", "El triángulo es equilátero: el lado es " + R("$r$") + ".")]
    K.seccion("Cálculo de lados", S(4), "practica",
              "Elige la razón que relaciona el lado conocido con el buscado y despeja: multiplica si el buscado está arriba, divide si está abajo.", L, cols=1, cols_sol=1, hab="Resolver problemas")

    # ================================================================== 5. Calcular ángulos
    L = [("B", f"Si ${s_}\\alpha=\\dfrac12$, ¿cuánto mide $\\alpha$?", M("30^\\circ")),
         ("B", "Si $\\tan\\alpha=1$, ¿cuánto mide $\\alpha$?", M("45^\\circ")),
         ("B", "Si $\\cos\\alpha=\\dfrac12$, ¿cuánto mide $\\alpha$?", M("60^\\circ")),
         ("B", "En el triángulo $ABC$, $a=5$ y $c=10$. ¿Cuánto mide $\\alpha$?", f"${s_}\\alpha=\\dfrac12$: " + M("30^\\circ")),
         ("B", "En el triángulo $ABC$, $a=b$. ¿Cuánto miden $\\alpha$ y $\\beta$?", R("$45^\\circ$ cada uno") + "."),
         ("M", f"En el triángulo $ABC$, $a=3$, $b=4$, $c=5$. Sabiendo que ${s_}37^\\circ\\approx0{{,}}6$, ¿cuánto miden $\\alpha$ y $\\beta$?\\\\" + F.m(ftab), "$\\alpha\\approx" + R("37^\\circ") + "$ y $\\beta\\approx" + R("53^\\circ") + "$"),
         ("M", "En el triángulo $ABC$, $b=5\\sqrt3$ y $c=10$. Calcula $\\alpha$.", "$\\cos\\alpha=\\dfrac{\\sqrt3}{2}$: " + M("30^\\circ")),
         ("M", "En el triángulo $ABC$, $a=6\\sqrt3$ y $b=6$. Calcula $\\alpha$ y $\\beta$.", "$\\tan\\alpha=\\sqrt3$: $\\alpha=" + R("60^\\circ") + "$, $\\beta=" + R("30^\\circ") + "$"),
         ("M", "Si $\\tan\\alpha\\approx0{,}36$ y sabes que $\\tan20^\\circ\\approx0{,}36$, ¿cuánto mide el ángulo complementario?", M("70^\\circ")),
         ("M", "En un rectángulo de $4\\sqrt3$ por $4$ cm, ¿qué ángulo forma la diagonal con el lado mayor?", "$\\tan\\alpha=\\dfrac{\\sqrt3}{3}$: " + M("30^\\circ")),
         ("A", "Una rampa sube $1$ m en $\\sqrt3$ m horizontales. ¿Qué ángulo forma con el suelo?", M("30^\\circ")),
         ("A", f"Si ${s_}\\alpha=\\cos\\alpha$, ¿cuánto mide $\\alpha$? Explica.", "Los catetos son iguales: " + M("45^\\circ")),
         ("A", "La sombra de un poste mide lo mismo que el poste. ¿Qué ángulo de elevación tiene el sol?", M("45^\\circ")),
         ("A", f"¿Qué es mayor, el ángulo con ${s_}\\alpha=0{{,}}6$ o el ángulo con ${s_}\\beta=0{{,}}8$? Explica.", "$\\beta$: el seno " + R("crece") + " con el ángulo agudo.")]
    K.seccion("Cálculo de ángulos", S(5), "practica",
              "Calcula la razón con dos lados conocidos y reconoce el ángulo: con ángulos notables o con el valor aproximado que se entrega.", L, cols=1, cols_sol=1, hab="Resolver problemas")

    # ================================================================== 6. Identidades
    L = [("B", f"Comprueba con $a=3$, $b=4$, $c=5$ que ${s_}^2\\alpha+\\cos^2\\alpha=1$.", "$\\dfrac{9}{25}+\\dfrac{16}{25}=" + R(1) + "$"),
         ("B", f"Si ${s_}\\alpha=0{{,}}6$, calcula $\\cos\\alpha$.", "$\\sqrt{1-0{,}36}=" + R("0{,}8") + "$"),
         ("B", f"Si ${s_}\\alpha=0{{,}}6$ y $\\cos\\alpha=0{{,}}8$, calcula $\\tan\\alpha$.", M("0{,}75")),
         ("B", f"Si ${s_}20^\\circ\\approx0{{,}}34$, ¿cuánto vale $\\cos70^\\circ$?", M("0{,}34")),
         ("B", "Completa: el seno de un ángulo es igual al coseno de su...", R("complemento") + "."),
         ("M", "Si $\\cos\\alpha=\\dfrac{5}{13}$, calcula $" + SEN + "\\alpha$ y $\\tan\\alpha$.", M("\\dfrac{12}{13}") + " y " + M("\\dfrac{12}{5}")),
         ("M", "Simplifica $\\cos\\alpha\\cdot\\tan\\alpha$.", M(SEN + "\\alpha")),
         ("M", f"Simplifica $(1-{s_}\\alpha)(1+{s_}\\alpha)$.", M("\\cos^2\\alpha")),
         ("M", f"Calcula ${s_}^2 25^\\circ+{s_}^2 65^\\circ$.", "$" + SEN + "65^\\circ=\\cos25^\\circ$: " + M(1)),
         ("M", "Si $\\tan\\alpha=2$, calcula $\\tan\\beta$, donde $\\beta$ es el otro ángulo agudo.", M("\\dfrac12")),
         ("A", f"Demuestra que ${s_}^2\\alpha+\\cos^2\\alpha=1$ usando el teorema de Pitágoras.", "$\\dfrac{a^2+b^2}{c^2}=\\dfrac{c^2}{c^2}=" + R(1) + "$"),
         ("A", f"Demuestra que ${s_}\\alpha=\\cos(90^\\circ-\\alpha)$.", "El cateto opuesto a $\\alpha$ es el " + R("adyacente al otro ángulo agudo") + ", que mide $90^\\circ-\\alpha$."),
         ("A", f"Simplifica $\\dfrac{{{s_}\\alpha}}{{\\tan\\alpha}}+\\cos\\alpha$.", M("2\\cos\\alpha")),
         ("A", "Demuestra que $1+\\tan^2\\alpha=\\dfrac{1}{\\cos^2\\alpha}$.", "$1+\\dfrac{a^2}{b^2}=\\dfrac{b^2+a^2}{b^2}=\\dfrac{c^2}{b^2}=" + R("\\dfrac{1}{\\cos^2\\alpha}") + "$")]
    K.seccion("Identidades básicas", S(6), "practica",
              f"Usa ${s_}^2\\alpha+\\cos^2\\alpha=1$, $\\tan\\alpha=\\dfrac{{{s_}\\alpha}}{{\\cos\\alpha}}$ y ${s_}\\alpha=\\cos(90^\\circ-\\alpha)$.", L, cols=1, cols_sol=1, hab="Argumentar")

    # ================================================================== 7. Problemas
    L = [("B", "Desde $P$, a $d=30$ m de un edificio, se ve su punto más alto con un ángulo de elevación $\\alpha=45^\\circ$. ¿Cuánto mide el edificio?\\\\" + F.m(fel), R(30) + " m"),
         ("B", "Desde $30$ m de un árbol se ve su copa con un ángulo de elevación de $30^\\circ$. ¿Cuánto mide el árbol? Usa $\\sqrt3\\approx1{,}73$.", "$30\\cdot\\dfrac{\\sqrt3}{3}=10\\sqrt3\\approx" + R("17{,}3") + "$ m"),
         ("B", "Una escalera de $\\ell=4$ m forma $60^\\circ$ con el suelo. ¿A qué altura $x$ toca la pared?\\\\" + F.m(fes), "$4" + SEN + "60^\\circ=" + R("2\\sqrt3") + "\\approx3{,}46$ m"),
         ("B", "En la misma escalera, ¿a qué distancia de la pared está el pie?", "$4\\cos60^\\circ=" + R(2) + "$ m"),
         ("B", "Un vector $\\vec v$ de módulo $10$ forma $\\theta=30^\\circ$ con el eje $x$. Calcula sus componentes.\\\\" + F.m(fco), "$v_x=" + R("5\\sqrt3") + "$ y $v_y=" + R(5) + "$"),
         ("M", "Desde lo alto de un faro de $x=40$ m se ve un bote con un ángulo de depresión $\\alpha=30^\\circ$. ¿A qué distancia $d$ del faro está el bote?\\\\" + F.m(fde), "$\\tan30^\\circ=\\dfrac{40}{d}$: $d=40\\sqrt3\\approx" + R("69{,}3") + "$ m"),
         ("M", "Una rampa para silla de ruedas debe tener a lo más $5^\\circ$ de inclinación. Si sube $0{,}6$ m, ¿cuánto debe medir horizontalmente como mínimo? Usa $\\tan5^\\circ\\approx0{,}087$.", "$\\dfrac{0{,}6}{0{,}087}\\approx" + R("6{,}9") + "$ m"),
         ("M", "Un avión despega con un ángulo de $20^\\circ$ y recorre $1{.}000$ m en línea recta. ¿Qué altura alcanza? Usa $" + SEN + "20^\\circ\\approx0{,}34$.", R(340) + " m"),
         ("M", "Una fuerza de $50$ N tira de un carro formando $60^\\circ$ con el suelo. ¿Qué parte de la fuerza lo hace avanzar horizontalmente?", "$50\\cos60^\\circ=" + R(25) + "$ N"),
         ("M", "Un volantín está sujeto con $60$ m de hilo tenso que forma $35^\\circ$ con el suelo. ¿A qué altura está? Usa $" + SEN + "35^\\circ\\approx0{,}57$.", "$\\approx" + R("34{,}2") + "$ m"),
         ("A", "Desde dos puntos alineados con una torre, separados $20$ m, se ve la punta con ángulos de $30^\\circ$ y $60^\\circ$. ¿Cuánto mide la torre?", "$h=d\\sqrt3=\\dfrac{d+20}{\\sqrt3}$: $d=10$, $h=" + R("10\\sqrt3") + "\\approx17{,}3$ m"),
         ("A", "Un vector forma $45^\\circ$ con el eje $x$ y su componente horizontal es $6$. Calcula su módulo y su componente vertical.", "$v_y=" + R(6) + "$ y $|\\vec v|=" + R("6\\sqrt2") + "$"),
         ("A", "Un barco navega $20$ km con rumbo que forma $30^\\circ$ con el este, hacia el norte. ¿Cuánto avanzó hacia el norte y hacia el este?", R("$10$ km al norte y $10\\sqrt3\\approx17{,}3$ km al este") + "."),
         ("A", "Un tobogán de $5$ m baja una altura de $3$ m. Sabiendo que $" + SEN + "37^\\circ\\approx0{,}6$, ¿qué ángulo forma con el suelo y qué largo horizontal ocupa?", "$\\alpha\\approx" + R("37^\\circ") + "$ y " + R(4) + " m")]
    K.seccion("Problemas: elevación, depresión y componentes", S(7), "problema_rutinario",
              "Dibuja el triángulo rectángulo, marca el ángulo conocido, nombra opuesto, adyacente e hipotenusa, y elige la razón que une el dato con la incógnita.", L, cols=1, cols_sol=1, hab="Modelar")

    # ================================================================== Teoría
    K.bloque(S(1), "Catetos, hipotenusa y ángulos agudos",
             "En un triángulo rectángulo, la \\textbf{hipotenusa} es el lado opuesto al ángulo recto. Respecto de un ángulo agudo $\\alpha$, el \\textbf{cateto opuesto} está enfrente y el \\textbf{cateto adyacente} forma el ángulo junto con la hipotenusa. Los dos ángulos agudos son complementarios. Dos triángulos rectángulos con un ángulo agudo igual son semejantes (AA), así que el cociente entre dos de sus lados depende solo del ángulo.",
             definicion="\\alpha+\\beta=90^\\circ\\qquad\\dfrac{a}{c}=\\dfrac{a'}{c'}\\ \\text{si}\\ \\alpha=\\alpha'",
             ejemplos=[("Respecto de $\\alpha$ en $A$.", "Opuesto $\\ro{a}$, adyacente $\\ro{b}$, hipotenusa $\\ro{c}$."),
                       ("$\\alpha=35^\\circ$.", "$\\beta=\\ro{55^\\circ}$.")],
             ilustracion=F.fila([ftri, fsem]), n_ej=4, cols=1)
    K.bloque(S(2), "Seno, coseno y tangente",
             "Las \\textbf{razones trigonométricas} de un ángulo agudo son cocientes entre lados de cualquier triángulo rectángulo que lo contenga. En Chile el seno se escribe «sen». El seno y el coseno están entre $0$ y $1$, porque los catetos son menores que la hipotenusa; la tangente puede tomar cualquier valor positivo.",
             definicion=f"{SEN}\\alpha=\\dfrac{{a}}{{c}}\\qquad\\cos\\alpha=\\dfrac{{b}}{{c}}\\qquad\\tan\\alpha=\\dfrac{{a}}{{b}}",
             ejemplos=[("$a=3$, $b=4$, $c=5$.", f"${SEN}\\alpha=\\ro{{0{{,}}6}}$, $\\cos\\alpha=\\ro{{0{{,}}8}}$, $\\tan\\alpha=\\ro{{0{{,}}75}}$."),
                       (f"${SEN}\\alpha=\\dfrac45$.", "$b=3$: $\\cos\\alpha=\\ro{\\dfrac35}$.")],
             ilustracion=F.fila([ftab]), n_ej=4, cols=1)
    K.bloque(S(3), "Ángulos notables: $30^\\circ$, $45^\\circ$ y $60^\\circ$",
             "La altura divide un triángulo equilátero de lado $2$ en dos triángulos de ángulos $30^\\circ$, $60^\\circ$ y $90^\\circ$, con catetos $1$ y $\\sqrt3$. La diagonal divide un cuadrado de lado $1$ en dos triángulos de $45^\\circ$, con hipotenusa $\\sqrt2$. De ellos se obtienen los valores exactos.",
             definicion=f"{SEN}30^\\circ=\\cos60^\\circ=\\dfrac12\\qquad {SEN}45^\\circ=\\cos45^\\circ=\\dfrac{{\\sqrt2}}{{2}}\\qquad {SEN}60^\\circ=\\cos30^\\circ=\\dfrac{{\\sqrt3}}{{2}}",
             ejemplos=[("$\\tan30^\\circ$, $\\tan45^\\circ$ y $\\tan60^\\circ$.", "$\\ro{\\dfrac{\\sqrt3}{3}}$, $\\ro{1}$ y $\\ro{\\sqrt3}$."),
                       ("Hipotenusa $10$, ángulo de $30^\\circ$.", "Catetos $\\ro{5}$ y $\\ro{5\\sqrt3}$.")],
             ilustracion=F.fila([fnot]), n_ej=4, cols=1)
    K.bloque(S(4), "Cálculo de lados",
             "Si se conocen un ángulo agudo y un lado, se elige la razón que relaciona ese lado con el buscado y se despeja. Con la hipotenusa y un ángulo: opuesto $=c\\cdot\\operatorname{sen}\\alpha$ y adyacente $=c\\cdot\\cos\\alpha$. Con un cateto: se usa la tangente o se divide por el seno o el coseno.",
             definicion=f"a=c\\,{SEN}\\alpha\\qquad b=c\\cos\\alpha\\qquad a=b\\tan\\alpha",
             ejemplos=[("$c=20$, $\\alpha=30^\\circ$.", "$a=\\ro{10}$."),
                       ("$b=15$, $\\alpha=40^\\circ$, $\\tan40^\\circ\\approx0{,}84$.", "$a\\approx\\ro{12{,}6}$.")],
             ilustracion=F.fila([fx]), n_ej=4, cols=1)
    K.bloque(S(5), "Cálculo de ángulos",
             "Si se conocen dos lados, se calcula una razón y se busca el ángulo que la tiene: si es notable, se reconoce; si no, se usa la calculadora (teclas $\\operatorname{sen}^{-1}$, $\\cos^{-1}$, $\\tan^{-1}$) o un valor dado. En un ángulo agudo, el seno y la tangente crecen y el coseno decrece al aumentar el ángulo.",
             definicion=f"{SEN}\\alpha=\\dfrac12\\Rightarrow\\alpha=30^\\circ\\qquad \\tan\\alpha=1\\Rightarrow\\alpha=45^\\circ",
             ejemplos=[("$a=5$, $c=10$.", "$\\alpha=\\ro{30^\\circ}$."),
                       ("$a=6\\sqrt3$, $b=6$.", "$\\alpha=\\ro{60^\\circ}$.")],
             n_ej=4, cols=1)
    K.bloque(S(6), "Identidades básicas",
             "Del teorema de Pitágoras se obtiene la identidad fundamental. Además, la tangente es el cociente entre seno y coseno, y como los ángulos agudos son complementarios, el seno de uno es el coseno del otro.",
             definicion=f"{SEN}^2\\alpha+\\cos^2\\alpha=1\\qquad\\tan\\alpha=\\dfrac{{{SEN}\\alpha}}{{\\cos\\alpha}}\\qquad {SEN}\\alpha=\\cos(90^\\circ-\\alpha)",
             ejemplos=[(f"${SEN}\\alpha=0{{,}}6$.", "$\\cos\\alpha=\\ro{0{,}8}$ y $\\tan\\alpha=\\ro{0{,}75}$."),
                       (f"${SEN}^2 25^\\circ+{SEN}^2 65^\\circ$.", "$\\ro{1}$.")],
             n_ej=4, cols=1)
    K.bloque(S(7), "Problemas: elevación, depresión y componentes",
             "El \\textbf{ángulo de elevación} se forma entre la horizontal y la visual hacia un objeto más alto; el de \\textbf{depresión}, entre la horizontal y la visual hacia uno más bajo. Ambos son iguales por ser alternos entre paralelas. Un vector de módulo $|\\vec v|$ que forma un ángulo $\\theta$ con el eje $x$ se descompone en $v_x=|\\vec v|\\cos\\theta$ y $v_y=|\\vec v|\\operatorname{sen}\\theta$.",
             definicion=f"x=d\\tan\\alpha\\qquad v_x=|\\vec v|\\cos\\theta\\qquad v_y=|\\vec v|\\,{SEN}\\theta",
             ejemplos=[("$d=30$ m, $\\alpha=45^\\circ$.", "$x=\\ro{30}$ m."),
                       ("$|\\vec v|=10$, $\\theta=30^\\circ$.", "$v_x=\\ro{5\\sqrt3}$, $v_y=\\ro{5}$.")],
             ilustracion=F.fila([fel, fde, fco]), n_ej=4, cols=1)

    # ================================================================== Ítems
    s = S
    K.sm(s(1), "B", "En el triángulo $ABC$ rectángulo en $C$, el cateto adyacente al ángulo $\\alpha$ en $A$ es:", "$b$",
         [("$a$", "da el opuesto"), ("$c$", "da la hipotenusa"), ("$\\overline{AB}$", "da la hipotenusa")], hab="Representar")
    K.vf(s(1), "M", "Dos triángulos rectángulos con un ángulo agudo igual son semejantes.", True, "Por el criterio AA.")
    K.sm(s(2), "B", "Si $a=3$, $b=4$ y $c=5$, entonces $" + SEN + "\\alpha$ es:", "$\\dfrac35$",
         [("$\\dfrac45$", "da el coseno"), ("$\\dfrac34$", "da la tangente"), ("$\\dfrac53$", "invierte la razón")], hab="Representar")
    K.sm(s(2), "M", "Si $\\tan\\alpha=\\dfrac{5}{12}$, entonces $\\cos\\alpha$ es:", "$\\dfrac{12}{13}$",
         [("$\\dfrac{5}{13}$", "da el seno"), ("$\\dfrac{12}{5}$", "invierte la tangente"), ("$\\dfrac{12}{17}$", "suma los catetos")], hab="Resolver problemas")
    K.vf(s(2), "A", "El seno de un ángulo agudo puede ser mayor que $1$.", False, "El cateto es menor que la hipotenusa.")
    K.sm(s(3), "B", "El valor de $\\cos60^\\circ$ es:", "$\\dfrac12$",
         [("$\\dfrac{\\sqrt3}{2}$", "da $\\cos30^\\circ$"), ("$\\sqrt3$", "da $\\tan60^\\circ$"), ("$\\dfrac{\\sqrt2}{2}$", "da $\\cos45^\\circ$")], hab="Representar")
    K.sm(s(4), "M", "Un triángulo rectángulo de hipotenusa $12$ y un ángulo de $30^\\circ$ tiene cateto opuesto a ese ángulo de:", "$6$",
         [("$6\\sqrt3$", "usa el coseno"), ("$24$", "divide por el seno"), ("$4\\sqrt3$", "usa la tangente")], hab="Resolver problemas")
    K.vf(s(4), "B", "Si se conocen la hipotenusa y un ángulo agudo, el cateto opuesto es la hipotenusa por el seno del ángulo.", True, "$a=c\\," + SEN + "\\alpha$.")
    K.sm(s(5), "M", "Si $a=6\\sqrt3$ y $b=6$, el ángulo $\\alpha$ mide:", "$60^\\circ$",
         [("$30^\\circ$", "invierte la tangente"), ("$45^\\circ$", "supone catetos iguales"), ("$90^\\circ$", "no es agudo")], hab="Resolver problemas")
    K.sm(s(6), "M", "Si $" + SEN + "\\alpha=0{,}6$, entonces $\\cos\\alpha$ vale:", "$0{,}8$",
         [("$0{,}4$", "resta de $1$ sin cuadrados"), ("$0{,}64$", "no saca raíz"), ("$0{,}75$", "da la tangente")], hab="Resolver problemas")
    K.vf(s(6), "A", "Para todo ángulo agudo, $" + SEN + "\\alpha=\\cos(90^\\circ-\\alpha)$.", True, "Los ángulos agudos de un triángulo rectángulo son complementarios.")
    K.sm(s(7), "B", "Desde $30$ m de un edificio se ve su punta con un ángulo de elevación de $45^\\circ$. El edificio mide:", "$30$ m",
         [("$15$ m", "divide por $2$"), ("$30\\sqrt2$ m", "calcula la visual"), ("$60$ m", "duplica")], hab="Modelar")
    K.sm(s(7), "A", "Un vector de módulo $10$ que forma $30^\\circ$ con el eje $x$ tiene componente vertical:", "$5$",
         [("$5\\sqrt3$", "usa el coseno"), ("$10$", "da el módulo"), ("$\\dfrac{10\\sqrt3}{3}$", "usa la tangente")], hab="Modelar")
    K.vf(s(7), "M", "El ángulo de depresión desde lo alto de un faro hacia un bote es igual al ángulo de elevación desde el bote hacia el faro.", True, "Son alternos internos entre paralelas.")
    K.tp(s(2), "B", "Relaciona cada razón con su definición.",
         [("$" + SEN + "\\alpha$", "opuesto sobre hipotenusa"), ("$\\cos\\alpha$", "adyacente sobre hipotenusa"), ("$\\tan\\alpha$", "opuesto sobre adyacente")], ["hipotenusa sobre opuesto"])

    ficha = {"numero": 2, "titulo": "Razones trigonométricas",
             "oa": {"numero": "8", "texto": "Mostrar que comprenden las razones trigonométricas de seno, coseno y tangente en triángulos rectángulos: relacionándolas con las propiedades de la semejanza y los ángulos; explicándolas de manera pictórica y simbólica, de manera manual y/o con software educativo; aplicándolas para determinar ángulos o medidas de lados; resolviendo problemas geométricos y de otras asignaturas."},
             "objetivo": "Definir seno, coseno y tangente a partir de la semejanza, calcular lados y ángulos de triángulos rectángulos y resolver problemas de elevación, depresión y componentes de vectores.",
             "indicadores": ["Identifican catetos opuesto y adyacente y la hipotenusa.", "Calculan seno, coseno y tangente.", "Obtienen las razones de $30^\\circ$, $45^\\circ$ y $60^\\circ$.",
                             "Calculan lados con razones trigonométricas.", "Calculan ángulos a partir de razones.", "Aplican identidades básicas.", "Resuelven problemas de elevación, depresión y componentes."],
             "definicion": f"En un triángulo rectángulo, ${SEN}\\alpha=\\dfrac{{\\text{{opuesto}}}}{{\\text{{hipotenusa}}}}$, $\\cos\\alpha=\\dfrac{{\\text{{adyacente}}}}{{\\text{{hipotenusa}}}}$ y $\\tan\\alpha=\\dfrac{{\\text{{opuesto}}}}{{\\text{{adyacente}}}}$.",
             "ejemplo": f"Con catetos $3$ y $4$ e hipotenusa $5$: ${SEN}\\alpha=0{{,}}6$, $\\cos\\alpha=0{{,}}8$ y $\\tan\\alpha=0{{,}}75$.", "figuras": []}
    K.escribir(ficha)
    F.escribir()
    nombres = ["Catetos, hipotenusa y ángulos agudos", "Seno, coseno y tangente", "Ángulos notables: $30^\\circ$, $45^\\circ$ y $60^\\circ$",
               "Cálculo de lados", "Cálculo de ángulos", "Identidades básicas", "Problemas: elevación, depresión y componentes"]
    registrar_catalogo(COD, {"estado": "migrado", "oa_numero": "OA 8", "oa_oficial": ficha["oa"]["texto"],
                             "oa_resumen": "Seno, coseno y tangente en el triángulo rectángulo.",
                             "oa_nota": "Borrador: número y texto del OA de 2° medio por contrastar con curriculumnacional.cl.",
                             "fuentes": ["Elaboración propia sobre 8B-GEO-PIT y 1M-GEO-SEM"],
                             "nota": "Sin ficha del docente de origen: redactado a partir de lo trabajado en Pitágoras y semejanza; revisar.",
                             "subtemas": [{"id": S(i), "nombre": n} for i, n in enumerate(nombres, start=1)]})


if __name__ == "__main__":
    trig()
