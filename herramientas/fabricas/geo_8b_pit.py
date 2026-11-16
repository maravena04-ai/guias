"""Geometría 8.º básico · Teorema de Pitágoras.

Fuentes: sección «Teorema de Pitágoras» de la ficha del docente "Triángulos" (02_triangulos.tex) y la Ficha N°3 del
Preu PDV. Las figuras se dibujan a escala con los datos del enunciado y llevan solo nombres (a, b, c, x) y la marca de
ángulo recto; las medidas van en el enunciado.
Uso (desde la raíz):  python3 herramientas/fabricas/geo_8b_pit.py  y luego  python3 herramientas/figuras_svg.py"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from algebra_2m import Contenido  # noqa: E402
from geo import Fig, Figuras, _f  # noqa: E402
from geo3d import caja  # noqa: E402
from geometria_7b import registrar_catalogo  # noqa: E402
from geo_7b_area import dec  # noqa: E402

COD = "8B-GEO-PIT"
S = lambda k: f"{COD}-{k:02d}"  # noqa: E731
R = lambda t: f"\\ro{{{t}}}"  # noqa: E731


def tri_rect(c1, c2, n1="a", n2="b", nh="c", largo=3.4, vert=False, scale=0.75):
    """Triángulo rectángulo a escala: cateto c1 horizontal, c2 vertical. vert: rótulos de vértices A, B, C."""
    k = largo / max(c1, c2)
    F = Fig(scale)
    F.pt("C", 0, 0, "C" if vert else None, "below left")
    F.pt("A", c1 * k, 0, "A" if vert else None, "below right")
    F.pt("B", 0, c2 * k, "B" if vert else None, "above left")
    F.draw("\\draw[fig] (C) -- (A) -- (B) -- cycle;")
    F.draw(f"\\med{{C}}{{A}}{{${n1}$}} \\med{{A}}{{B}}{{${nh}$}} \\med{{B}}{{C}}{{${n2}$}}")
    F.arco("C", "A", "B", recto=True)
    return F.tex()


def cuadrados(scale=0.45):
    """Triángulo 3-4-5 con los cuadrados construidos sobre sus lados."""
    F = Fig(scale)
    F.pt("C", 0, 0)
    F.pt("A", 4, 0)
    F.pt("B", 0, 3)
    F.draw("\\draw[fig, fill=azul!25] (C) -- (A) -- (B) -- cycle;")
    F.draw("\\draw[fill=naranjo!25] (C) -- (A) -- (4,-4) -- (0,-4) -- cycle;")
    F.draw("\\draw[fill=verde!25] (C) -- (B) -- (-3,3) -- (-3,0) -- cycle;")
    F.draw("\\draw[fill=morado!20] (A) -- (B) -- (3,7) -- (7,4) -- cycle;")
    F.draw("\\node at (2,-2) {$a^2$}; \\node at (-1.5,1.5) {$b^2$}; \\node at (3.5,3.5) {$c^2$};")
    F.arco("C", "A", "B", recto=True)
    return F.tex()


def demo_area(scale=0.5):
    """Cuadrado de lado a+b con cuatro triángulos y el cuadrado interior de lado c."""
    a, b = 1.6, 3.0
    L = a + b
    return (f"\\begin{{tikzpicture}}[geo, scale={_f(scale)}]\n"
            f"\\draw[fill=azul!12] (0,0) rectangle ({_f(L)},{_f(L)});\n"
            f"\\draw[fill=naranjo!25] ({_f(a)},0) -- ({_f(L)},{_f(a)}) -- ({_f(b)},{_f(L)}) -- (0,{_f(b)}) -- cycle;\n"
            f"\\node at ({_f(L / 2)},{_f(L / 2)}) {{$c^2$}};\n"
            f"\\path (0,0) -- node[below, font=\\small] {{$a$}} ({_f(a)},0) -- node[below, font=\\small] {{$b$}} ({_f(L)},0);\n"
            f"\\path ({_f(L)},0) -- node[right, font=\\small] {{$a$}} ({_f(L)},{_f(a)}) -- node[right, font=\\small] {{$b$}} ({_f(L)},{_f(L)});\n"
            f"\\end{{tikzpicture}}")


def escalera(scale=0.6):
    return ("\\begin{tikzpicture}[geo, scale=" + _f(scale) + "]\n"
            "\\draw[line width=1.2pt] (0,0) -- (0,4.2); \\draw (-0.6,0) -- (2.6,0);\n"
            "\\fill[pattern=north east lines, pattern color=gray] (-0.25,0) rectangle (0,4.2);\n"
            "\\draw[line width=1.6pt, naranjo!80!black] (1.5,0) -- (0,3.6);\n"
            "\\path (1.5,0) -- node[above right, font=\\small] {$e$} (0,3.6);\n"
            "\\path (0,0) -- node[below, font=\\small] {$d$} (1.5,0); \\path (0,0) -- node[right, font=\\small, pos=0.4] {$x$} (0,3.6);\n"
            "\\draw[thin] (0,0.22) -- (0.22,0.22) -- (0.22,0);\n"
            "\\end{tikzpicture}")


def rect_diag(scale=0.6):
    F = Fig(scale)
    for n, x, y in (("A", 0, 0), ("B", 4, 0), ("C", 4, 2.6), ("D", 0, 2.6)):
        F.pt(n, x, y)
    F.draw("\\draw[fig] (A) -- (B) -- (C) -- (D) -- cycle; \\draw (A) -- (C);")
    F.draw("\\med{A}{B}{$a$} \\med{B}{C}{$b$} \\node[above left, font=\\small] at (2,1.3) {$d$};")
    return F.tex()


def equilatero(scale=0.6):
    F = Fig(scale)
    F.pt("A", 0, 0)
    F.pt("B", 3.6, 0)
    F.pt("C", 1.8, 3.6 * math.sqrt(3) / 2)
    F.pt("H", 1.8, 0)
    F.draw("\\draw[fig] (A) -- (B) -- (C) -- cycle; \\draw[aux] (C) -- (H) node[midway, right] {$h$};")
    F.draw("\\med{A}{B}{$a$} \\med{B}{C}{$a$} \\med{C}{A}{$a$}")
    F.arco("H", "B", "C", recto=True)
    return F.tex()


def cuadrado_diag(scale=0.6):
    F = Fig(scale)
    for n, x, y in (("A", 0, 0), ("B", 2.8, 0), ("C", 2.8, 2.8), ("D", 0, 2.8)):
        F.pt(n, x, y)
    F.draw("\\draw[fig] (A) -- (B) -- (C) -- (D) -- cycle; \\draw (A) -- (C);")
    F.draw("\\med{A}{B}{$a$} \\node[above left, font=\\small] at (1.4,1.4) {$d$};")
    return F.tex()


def trapecio_iso(scale=0.6):
    F = Fig(scale)
    for n, x, y in (("A", 0, 0), ("B", 5, 0), ("C", 3.8, 2.2), ("D", 1.2, 2.2), ("H", 1.2, 0)):
        F.pt(n, x, y)
    F.draw("\\draw[fig] (A) -- (B) -- (C) -- (D) -- cycle; \\draw[aux] (D) -- (H) node[midway, right] {$h$};")
    F.draw("\\med{A}{B}{$a$} \\med{C}{D}{$c$} \\med{D}{A}{$l$}")
    F.arco("H", "B", "D", recto=True)
    return F.tex()


def rombo(scale=0.6):
    F = Fig(scale)
    for n, x, y in (("A", 0, 0), ("B", 2, -1.5), ("C", 4, 0), ("D", 2, 1.5), ("O", 2, 0)):
        F.pt(n, x, y)
    F.draw("\\draw[fig] (A) -- (B) -- (C) -- (D) -- cycle; \\draw[aux] (A) -- (C) (B) -- (D);")
    F.draw("\\med{C}{D}{$l$}")
    F.arco("O", "C", "D", recto=True)
    return F.tex()


def pit():
    K = Contenido(COD, "contenido/geometria/8B/pit", "Teorema de Pitágoras", "Teorema de Pitágoras (OA 12)",
                  "Validación del teorema, cálculo de hipotenusa y catetos, recíproco, tríos pitagóricos, triángulos notables y aplicaciones",
                  "OA 12")
    F = Figuras(COD)

    # ================================================================== 1. El teorema y su validación
    fq = F.m(cuadrados())
    L = [("B", "En un triángulo rectángulo de catetos $a$ y $b$ e hipotenusa $c$, ¿qué relación da el teorema de Pitágoras?", "$" + R("a^2+b^2=c^2") + "$"),
         ("B", "Sobre los lados de un triángulo rectángulo de catetos $3$ y $4$ cm se construyen cuadrados. Calcula sus áreas y compáralas.\\\\" + fq,
          "$9+16=" + R(25) + "$: el cuadrado de la hipotenusa tiene la suma de las áreas."),
         ("B", "En un triángulo rectángulo, ¿cuál es el lado mayor?", "La " + R("hipotenusa") + ", opuesta al ángulo recto."),
         ("B", "Los cuadrados construidos sobre los catetos tienen áreas $36$ y $64$ cm$^2$. ¿Qué área tiene el de la hipotenusa?", R(100) + " cm$^2$"),
         ("M", "Los cuadrados sobre la hipotenusa y un cateto tienen áreas $169$ y $25$ cm$^2$. ¿Qué área tiene el del otro cateto?", R(144) + " cm$^2$"),
         ("M", "Verifica el teorema en el triángulo de catetos $6$ y $8$ e hipotenusa $10$.", "$36+64=" + R(100) + "=10^2$"),
         ("M", "¿Se cumple $a^2+b^2=c^2$ en un triángulo de lados $4$, $5$ y $6$? ¿Qué concluyes?", R("No") + " ($41\\neq36$): el teorema vale solo en triángulos rectángulos."),
         ("M", "En el triángulo rectángulo de la figura, escribe la relación de Pitágoras con los nombres de sus lados.\\\\" + F.m(tri_rect(5, 3, "p", "q", "r")), "$" + R("p^2+q^2=r^2") + "$"),
         ("M", "Si $c$ es la hipotenusa, despeja $a$ en $a^2+b^2=c^2$.", "$" + R("a=\\sqrt{c^2-b^2}") + "$"),
         ("A", "Demuestra el teorema con el cuadrado de lado $a+b$ que contiene cuatro triángulos de catetos $a$ y $b$ y un cuadrado de lado $c$.\\\\" + F.m(demo_area()),
          "$(a+b)^2=4\\cdot\\dfrac{ab}{2}+c^2\\Rightarrow a^2+2ab+b^2=2ab+c^2\\Rightarrow" + R("a^2+b^2=c^2") + "$"),
         ("A", "¿Por qué en $a^2+b^2=c^2$ la hipotenusa debe ser el lado mayor?", "Porque $c^2=a^2+b^2>a^2$ y $c^2>b^2$: " + R("$c>a$ y $c>b$") + "."),
         ("A", "Sobre los lados de un triángulo rectángulo se construyen semicírculos. ¿Se cumple que el de la hipotenusa tiene la suma de las áreas de los otros dos? Explica.",
          R("Sí") + ": cada área es $\\dfrac{\\pi}{8}$ por el cuadrado del lado, y $a^2+b^2=c^2$."),
         ("A", "Un alumno dice que en un triángulo rectángulo de catetos $3$ y $4$ la hipotenusa es $7$. Explica su error.", "Sumó los catetos; se suman sus " + R("cuadrados") + ": $c=\\sqrt{25}=5$.")]
    L.append(("M", "Los cuadrados sobre los catetos tienen áreas $9$ y $40$ cm$^2$. ¿Cuánto mide la hipotenusa?", "$\\sqrt{49}=" + R(7) + "$ cm"))
    L.append(("B", "¿Qué tipo de triángulo se necesita para aplicar el teorema de Pitágoras?", "Un triángulo " + R("rectángulo") + "."))
    K.seccion("El teorema y su validación", S(1), "practica",
              "Relaciona las áreas de los cuadrados construidos sobre los lados de un triángulo rectángulo.", L, cols=1, cols_sol=1, hab="Argumentar")

    # ================================================================== 2. Hipotenusa
    L = []
    for a, b, dif in ((6, 8, "B"), (5, 12, "B"), (9, 12, "B"), (8, 15, "B"), (7, 24, "M"), (20, 21, "M")):
        c = math.isqrt(a * a + b * b)
        enun = f"Calcula la hipotenusa $c$ si $a={a}$ cm y $b={b}$ cm." + ("\\\\" + F.m(tri_rect(a, b, "a", "b", "c")) if dif == "B" and a in (6, 9) else "")
        L.append((dif, enun, f"$c=\\sqrt{{{a * a}+{b * b}}}=\\sqrt{{{a * a + b * b}}}=" + R(c) + "$ cm"))
    L += [("M", "Calcula la hipotenusa de un triángulo rectángulo de catetos $1$ y $2$ cm.", "$" + R("\\sqrt5\\approx2{,}24") + "$ cm"),
          ("M", "Calcula la hipotenusa si los catetos miden $1{,}5$ y $2$ m.", "$\\sqrt{2{,}25+4}=" + R("2{,}5") + "$ m"),
          ("M", "Calcula $x$ si los catetos miden $2$ y $3$ cm.\\\\" + F.m(tri_rect(3, 2, "", "", "x")), "$" + R("\\sqrt{13}\\approx3{,}61") + "$ cm"),
          ("A", "Los catetos de un triángulo rectángulo miden $x$ y $2x$ y la hipotenusa mide $\\sqrt{45}$ cm. Calcula $x$.", "$5x^2=45$: $x=" + R(3) + "$ cm"),
          ("A", "Los catetos miden $n^2-1$ y $2n$. Comprueba que la hipotenusa es $n^2+1$ y úsalo con $n=4$.", "$(n^2-1)^2+4n^2=(n^2+1)^2$; con $n=4$: " + R("$15$, $8$ y $17$") + "."),
          ("A", "Un cateto mide $5$ cm y el otro es $1$ cm menor que la hipotenusa. Calcula la hipotenusa.", "$c^2-(c-1)^2=25\\Rightarrow2c-1=25$: $c=" + R(13) + "$ cm"),
          ("A", "Un triángulo rectángulo isósceles tiene catetos de $5$ cm. ¿Cuánto mide la hipotenusa?", "$" + R("5\\sqrt2\\approx7{,}07") + "$ cm")]
    L.append(("M", "Calcula la hipotenusa si los catetos miden $12$ y $35$ cm.", R(37) + " cm"))
    L.append(("B", "Calcula la hipotenusa si los catetos miden $30$ y $40$ m.", R(50) + " m"))
    K.seccion("Cálculo de la hipotenusa", S(2), "practica",
              "Usa $c=\\sqrt{a^2+b^2}$. Si la raíz no es exacta, déjala expresada y aproxímala.", L, cols=1, cols_sol=1, hab="Resolver problemas")

    # ================================================================== 3. Cateto
    L = []
    for c, a, dif in ((13, 5, "B"), (10, 6, "B"), (17, 8, "B"), (25, 7, "B"), (26, 10, "M"), (41, 9, "M")):
        b = math.isqrt(c * c - a * a)
        enun = f"Calcula el cateto $x$ si la hipotenusa mide ${c}$ cm y el otro cateto ${a}$ cm." + ("\\\\" + F.m(tri_rect(a, b, "a", "x", "c")) if dif == "B" and c in (13, 17) else "")
        L.append((dif, enun, f"$x=\\sqrt{{{c * c}-{a * a}}}=\\sqrt{{{b * b}}}=" + R(b) + "$ cm"))
    L += [("M", "Calcula el cateto si la hipotenusa mide $6$ cm y el otro cateto $4$ cm.", "$" + R("\\sqrt{20}=2\\sqrt5\\approx4{,}47") + "$ cm"),
          ("M", "Calcula el cateto si la hipotenusa mide $2{,}5$ m y el otro cateto $0{,}7$ m.", "$\\sqrt{6{,}25-0{,}49}=" + R("2{,}4") + "$ m"),
          ("M", "Un error frecuente es calcular el cateto como $\\sqrt{c^2+a^2}$. ¿Por qué el resultado no puede ser correcto?", "Daría un cateto " + R("mayor que la hipotenusa") + ", y la hipotenusa es el lado mayor."),
          ("A", "Los catetos de un triángulo rectángulo miden $x$ y $x+7$ y la hipotenusa $13$ cm. Calcula $x$.", "$x^2+(x+7)^2=169\\Rightarrow x^2+7x-60=0$: $x=" + R(5) + "$ cm"),
          ("A", "Un triángulo rectángulo tiene hipotenusa $10$ cm y un cateto $6$ cm. Calcula su área y su perímetro.", "Cateto $8$: $A=" + R(24) + "$ cm$^2$ y $P=" + R(24) + "$ cm"),
          ("A", "Un triángulo rectángulo tiene área $30$ cm$^2$ y un cateto de $5$ cm. Calcula su hipotenusa.", "Otro cateto $12$: $c=" + R(13) + "$ cm"),
          ("A", "La hipotenusa de un triángulo rectángulo isósceles mide $10$ cm. ¿Cuánto miden los catetos?", "$2a^2=100$: $a=" + R("5\\sqrt2\\approx7{,}07") + "$ cm")]
    L.append(("M", "Calcula el cateto si la hipotenusa mide $29$ cm y el otro cateto $21$ cm.", R(20) + " cm"))
    L.append(("B", "Calcula el cateto si la hipotenusa mide $5$ m y el otro cateto $3$ m.", R(4) + " m"))
    K.seccion("Cálculo de un cateto", S(3), "practica",
              "Usa $b=\\sqrt{c^2-a^2}$: a la hipotenusa al cuadrado se le resta el cateto conocido al cuadrado.", L, cols=1, cols_sol=1, hab="Resolver problemas")

    # ================================================================== 4. Recíproco y tríos
    L = []
    for (a, b, c), dif in (((3, 4, 5), "B"), ((5, 12, 13), "B"), ((4, 5, 6), "B"), ((9, 40, 41), "M"), ((7, 8, 12), "M"), ((6, 7, 9), "M")):
        s_, cc = a * a + b * b, c * c
        t = "rectángulo" if s_ == cc else ("acutángulo" if s_ > cc else "obtusángulo")
        signo = "=" if s_ == cc else (">" if s_ > cc else "<")
        L.append((dif, f"Clasifica según sus ángulos el triángulo de lados ${a}$, ${b}$ y ${c}$.", f"${a * a}+{b * b}={s_}{signo}{cc}$: " + R(t) + "."))
    L += [("B", "¿Es $(8,15,17)$ un trío pitagórico?", "$64+225=289=17^2$: " + R("sí") + "."),
          ("M", "Escribe dos múltiplos del trío $(3,4,5)$ y verifica uno.", R("$(6,8,10)$ y $(9,12,15)$") + "; $36+64=100$."),
          ("M", "Completa el trío pitagórico $(20,\\ 21,\\ x)$.", "$x=" + R(29) + "$"),
          ("A", "¿Para qué valor de $x$ el triángulo de lados $x$, $12$ y $13$ es rectángulo, si $13$ es el lado mayor?", "$x=" + R(5) + "$"),
          ("A", "Con la fórmula $(m^2-n^2,\\ 2mn,\\ m^2+n^2)$ y $m=3$, $n=2$, genera un trío y verifícalo.", R("$(5,12,13)$") + ": $25+144=169$."),
          ("A", "Un carpintero mide $60$ cm, $80$ cm y $1$ m en las esquinas de un marco. ¿Está en escuadra? Explica.", R("Sí") + ": $(60,80,100)$ es un trío, el ángulo es recto."),
          ("A", "Los lados de un triángulo miden $5$, $6$ y $x$, con $x$ el mayor. ¿Para qué valores enteros de $x$ es obtusángulo?", "$x^2>61$ y $x<11$: " + R("$x=8,\\ 9,\\ 10$") + ".")]
    L.append(("M", "Clasifica el triángulo de lados $8$, $15$ y $17$.", "$64+225=289$: " + R("rectángulo") + "."))
    L.append(("B", "¿Es $(6,8,10)$ un trío pitagórico?", "$36+64=100$: " + R("sí") + "."))
    K.seccion("Recíproco y tríos pitagóricos", S(4), "practica",
              "Compara $a^2+b^2$ con $c^2$, siendo $c$ el lado mayor: igual, rectángulo; mayor, acutángulo; menor, obtusángulo.", L, cols=1, cols_sol=1, hab="Argumentar")

    # ================================================================== 5. Triángulos notables
    feq, fcd = F.m(equilatero()), F.m(cuadrado_diag())
    L = [("B", "Calcula la altura del triángulo equilátero si $a=6$ cm.\\\\" + feq, "$h=\\sqrt{36-9}=" + R("3\\sqrt3\\approx5{,}2") + "$ cm"),
         ("B", "Calcula la diagonal del cuadrado si $a=5$ cm.\\\\" + fcd, "$d=" + R("5\\sqrt2\\approx7{,}07") + "$ cm"),
         ("B", "Calcula la diagonal de un cuadrado de lado $3$ cm.", "$" + R("3\\sqrt2\\approx4{,}24") + "$ cm"),
         ("B", "Calcula la altura de un triángulo equilátero de lado $10$ cm.", "$" + R("5\\sqrt3\\approx8{,}66") + "$ cm"),
         ("M", "Deduce la fórmula de la diagonal de un cuadrado de lado $a$.", "$d^2=a^2+a^2$: $d=" + R("a\\sqrt2") + "$"),
         ("M", "Deduce la fórmula de la altura de un triángulo equilátero de lado $a$.", "$h^2=a^2-\\dfrac{a^2}{4}$: $h=" + R("\\dfrac{a\\sqrt3}{2}") + "$"),
         ("M", "La diagonal de un cuadrado mide $8\\sqrt2$ cm. ¿Cuánto mide su lado?", R(8) + " cm"),
         ("M", "Calcula el área de un triángulo equilátero de lado $4$ cm.", "$h=2\\sqrt3$: $A=" + R("4\\sqrt3\\approx6{,}93") + "$ cm$^2$"),
         ("M", "La altura de un triángulo equilátero mide $6\\sqrt3$ cm. ¿Cuánto mide su lado?", R(12) + " cm"),
         ("A", "Demuestra que el área de un triángulo equilátero de lado $a$ es $\\dfrac{a^2\\sqrt3}{4}$.", "$A=\\dfrac{a\\cdot\\frac{a\\sqrt3}{2}}{2}=" + R("\\dfrac{a^2\\sqrt3}{4}") + "$"),
         ("A", "Un cuadrado tiene diagonal $10$ cm. Calcula su área.", "$a^2=50$: $A=" + R(50) + "$ cm$^2$"),
         ("A", "Calcula el área de un hexágono regular de lado $2$ cm, formado por seis triángulos equiláteros.", "$6\\cdot\\sqrt3=" + R("6\\sqrt3\\approx10{,}39") + "$ cm$^2$"),
         ("A", "En un triángulo de ángulos $30^\\circ$, $60^\\circ$ y $90^\\circ$ la hipotenusa mide $8$ cm y el cateto menor $4$ cm (mitad de un equilátero). Calcula el otro cateto.", "$\\sqrt{64-16}=" + R("4\\sqrt3\\approx6{,}93") + "$ cm")]
    L.append(("M", "Calcula la diagonal de un cuadrado de lado $\\sqrt2$ cm.", R(2) + " cm"))
    L.append(("B", "Calcula la diagonal de un cuadrado de lado $10$ cm.", "$" + R("10\\sqrt2\\approx14{,}14") + "$ cm"))
    K.seccion("Triángulos notables", S(5), "practica",
              "Usa $d=a\\sqrt2$ en el cuadrado y $h=\\dfrac{a\\sqrt3}{2}$ en el triángulo equilátero.", L, cols=1, cols_sol=1, hab="Resolver problemas")

    # ================================================================== 6. Figuras planas y cuerpos
    frd, ftz, fro = F.m(rect_diag()), F.m(trapecio_iso()), F.m(rombo())
    fcj = F.m(caja())
    L = [("B", "Calcula la diagonal $d$ del rectángulo si $a=12$ cm y $b=9$ cm.\\\\" + frd, "$\\sqrt{144+81}=" + R(15) + "$ cm"),
         ("B", "Las diagonales de un rombo miden $12$ y $16$ cm. Calcula su lado $l$.\\\\" + fro, "Semidiagonales $6$ y $8$: $l=" + R(10) + "$ cm"),
         ("B", "Calcula la diagonal de un rectángulo de $8\\times6$ cm.", R(10) + " cm"),
         ("B", "Un rectángulo tiene diagonal $13$ cm y un lado $5$ cm. ¿Cuánto mide el otro lado?", R(12) + " cm"),
         ("M", "En el trapecio isósceles, $a=16$ cm, $c=10$ cm y $l=5$ cm. Calcula su altura $h$ y su área.\\\\" + ftz, "Proyección $3$: $h=" + R(4) + "$ cm y $A=" + R(52) + "$ cm$^2$"),
         ("M", "Un rombo tiene lado $13$ cm y una diagonal de $24$ cm. Calcula la otra diagonal y el área.", "Semidiagonal $5$: $d=" + R(10) + "$ cm y $A=" + R(120) + "$ cm$^2$"),
         ("M", "Calcula el perímetro de un rombo de diagonales $10$ y $24$ cm.", "Lado $13$: $P=" + R(52) + "$ cm"),
         ("M", "Calcula la diagonal de la base de una caja de $a=12$ cm y $b=5$ cm.\\\\" + fcj, "$\\sqrt{144+25}=" + R(13) + "$ cm"),
         ("M", "Un triángulo isósceles tiene lados iguales de $13$ cm y base $10$ cm. Calcula su altura y su área.", "$h=12$: $A=" + R(60) + "$ cm$^2$"),
         ("A", "Calcula la diagonal mayor de una caja de $12\\times5\\times4$ cm.", "Base: $13$; $D=\\sqrt{169+16}=" + R("\\sqrt{185}\\approx13{,}6") + "$ cm"),
         ("A", "¿Cabe un palo de $1{,}2$ m en una caja de $80\\times60\\times60$ cm?", "$D=\\sqrt{13{.}600}\\approx116{,}6$ cm: " + R("no cabe") + "."),
         ("A", "Calcula la diagonal de un cubo de arista $a$.", "$D=\\sqrt{a^2+a^2+a^2}=" + R("a\\sqrt3") + "$"),
         ("A", "Una pirámide de base cuadrada de lado $10$ cm tiene altura $12$ cm. Calcula la apotema de sus caras laterales.", "$\\sqrt{12^2+5^2}=" + R(13) + "$ cm")]
    L.append(("M", "Calcula la altura de un triángulo isósceles de lados iguales $10$ cm y base $12$ cm.", R(8) + " cm"))
    L.append(("B", "Calcula la diagonal de un rectángulo de $5\\times12$ cm.", R(13) + " cm"))
    K.seccion("Pitágoras en figuras planas y cuerpos", S(6), "practica",
              "Busca un triángulo rectángulo dentro de la figura o del cuerpo y aplica el teorema.", L, cols=1, cols_sol=1, hab="Resolver problemas")

    # ================================================================== 7. Problemas en contexto
    fes = F.m(escalera())
    L = [("B", "Una escalera de $e=6{,}5$ m se apoya en una pared y su pie está a $d=2{,}5$ m. ¿A qué altura $x$ llega?\\\\" + fes, "$\\sqrt{42{,}25-6{,}25}=" + R(6) + "$ m"),
         ("B", "Una persona camina $3$ km al norte y $4$ km al este. ¿A qué distancia en línea recta está del punto de partida?", R(5) + " km"),
         ("B", "Un poste de $8$ m se sujeta con un cable desde su punta hasta un punto del suelo a $6$ m de su base. ¿Cuánto mide el cable?", R(10) + " m"),
         ("B", "Una cancha mide $40\\times30$ m. ¿Cuánto mide su diagonal?", R(50) + " m"),
         ("M", "Una pantalla de $32$ pulgadas (diagonal) mide $28$ pulgadas de ancho, aproximadamente. ¿Cuánto mide de alto?", "$\\sqrt{1{.}024-784}=\\sqrt{240}\\approx" + R("15{,}5") + "$ pulgadas"),
         ("M", "Un avión despega y recorre $10$ km en línea recta mientras avanza $8$ km en horizontal. ¿A qué altura está?", R(6) + " km"),
         ("M", "Una rampa sube $1$ m en un largo horizontal de $12$ m. ¿Cuánto mide la rampa?", "$\\sqrt{145}\\approx" + R("12{,}04") + "$ m"),
         ("M", "Un volantín está a $40$ m de altura con $50$ m de hilo tenso. ¿A qué distancia horizontal está?", R(30) + " m"),
         ("M", "Dos barcos salen del mismo puerto, uno al norte a $12$ km/h y otro al este a $16$ km/h. ¿Qué distancia los separa a las $2$ h?", "$24$ y $32$: " + R(40) + " km"),
         ("A", "Una escalera de $5$ m está apoyada a $4$ m de altura. Si su pie se aleja $1$ m más de la pared, ¿cuánto baja su extremo superior?", "Antes $3$ m del muro; ahora a $4$ m: altura $3$ m. Baja " + R("$1$ m") + "."),
         ("A", "Un árbol de $16$ m se quiebra y su punta toca el suelo a $8$ m de la base. ¿A qué altura se quebró?", "$x^2+64=(16-x)^2\\Rightarrow x=" + R(6) + "$ m"),
         ("A", "Una araña está en una esquina del piso de una pieza de $4\\times3\\times2{,}4$ m. ¿Qué distancia hay en línea recta hasta la esquina opuesta del techo?", "$\\sqrt{25+5{,}76}\\approx" + R("5{,}55") + "$ m"),
         ("A", "Un terreno con forma de triángulo rectángulo tiene catetos de $20$ y $21$ m. ¿Cuántos metros de cerca necesita?", "Hipotenusa $29$: $" + R(70) + "$ m")]
    L.append(("M", "Un televisor mide $48$ cm de alto y $64$ cm de ancho. ¿Cuánto mide su diagonal?", R(80) + " cm"))
    L.append(("B", "Un barco navega $6$ km al sur y $8$ km al oeste. ¿A qué distancia está del puerto?", R(10) + " km"))
    K.seccion("Problemas en contexto", S(7), "problema_rutinario",
              "Dibuja la situación, identifica el triángulo rectángulo y su hipotenusa, y aplica el teorema.", L, cols=1, cols_sol=1, hab="Modelar")

    # ================================================================== Teoría
    K.bloque(S(1), "El teorema y su validación",
             "En todo triángulo rectángulo, el cuadrado de la hipotenusa es igual a la suma de los cuadrados de los catetos. Visto con áreas: el cuadrado construido sobre la hipotenusa tiene la misma área que los dos cuadrados construidos sobre los catetos. Se demuestra igualando áreas en un cuadrado de lado $a+b$.",
             definicion="a^2+b^2=c^2",
             ejemplos=[("Catetos $3$ y $4$.", "$9+16=25=\\ro{5^2}$."),
                       ("Cuadrados de $36$ y $64$ sobre los catetos.", "Hipotenusa: $\\ro{100}$.")],
             ilustracion=F.fila([cuadrados(), demo_area()]), n_ej=4, cols=1)
    K.bloque(S(2), "Cálculo de la hipotenusa",
             "Si se conocen los dos catetos, la hipotenusa es la raíz cuadrada de la suma de sus cuadrados. Si la raíz no es exacta, se deja expresada o se aproxima.",
             definicion="c=\\sqrt{a^2+b^2}",
             ejemplos=[("Catetos $6$ y $8$.", "$c=\\sqrt{100}=\\ro{10}$."),
                       ("Catetos $1$ y $2$.", "$c=\\ro{\\sqrt5}\\approx2{,}24$.")],
             ilustracion=F.fila([tri_rect(4, 3, vert=True)]), n_ej=4, cols=1)
    K.bloque(S(3), "Cálculo de un cateto",
             "Si se conocen la hipotenusa y un cateto, el otro cateto es la raíz de la diferencia de sus cuadrados. El resultado debe ser menor que la hipotenusa.",
             definicion="b=\\sqrt{c^2-a^2}",
             ejemplos=[("Hipotenusa $13$ y cateto $5$.", "$b=\\sqrt{144}=\\ro{12}$."),
                       ("Hipotenusa $10$ y cateto $6$.", "$b=\\ro{8}$.")],
             n_ej=4, cols=1)
    K.bloque(S(4), "Recíproco y tríos pitagóricos",
             "Si en un triángulo de lados $a$, $b$ y $c$ (con $c$ el mayor) se cumple $a^2+b^2=c^2$, el triángulo es rectángulo. Si $a^2+b^2>c^2$ es acutángulo y si $a^2+b^2<c^2$, obtusángulo. Un \\textbf{trío pitagórico} son tres naturales que cumplen el teorema; sus múltiplos también lo son.",
             definicion="(3,4,5)\\quad(5,12,13)\\quad(8,15,17)\\quad(7,24,25)\\quad(9,40,41)",
             ejemplos=[("Lados $9$, $40$ y $41$.", "$81+1{.}600=1{.}681=41^2$: \\ro{rectángulo}."),
                       ("Lados $7$, $8$ y $12$.", "$113<144$: \\ro{obtusángulo}.")],
             n_ej=4, cols=1)
    K.bloque(S(5), "Triángulos notables",
             "La diagonal de un cuadrado lo divide en dos triángulos rectángulos isósceles. La altura de un triángulo equilátero cae en el punto medio de la base y lo divide en dos triángulos rectángulos de ángulos $30^\\circ$, $60^\\circ$ y $90^\\circ$.",
             definicion="d=a\\sqrt2\\qquad h=\\dfrac{a\\sqrt3}{2}\\qquad A_{\\triangle}=\\dfrac{a^2\\sqrt3}{4}",
             ejemplos=[("Equilátero de lado $6$.", "$h=\\ro{3\\sqrt3}\\approx5{,}2$."),
                       ("Cuadrado de lado $5$.", "$d=\\ro{5\\sqrt2}\\approx7{,}07$.")],
             ilustracion=F.fila([cuadrado_diag(), equilatero()]), n_ej=4, cols=1)
    K.bloque(S(6), "Pitágoras en figuras planas y cuerpos",
             "Muchas figuras esconden triángulos rectángulos: la diagonal de un rectángulo, las semidiagonales y el lado de un rombo, la altura de un trapecio isósceles, la diagonal de una caja. En un paralelepípedo de aristas $a$, $b$ y $c$, se aplica dos veces.",
             definicion="d_{\\text{rectángulo}}=\\sqrt{a^2+b^2}\\qquad D_{\\text{caja}}=\\sqrt{a^2+b^2+c^2}",
             ejemplos=[("Rombo de diagonales $12$ y $16$.", "Lado $\\ro{10}$."),
                       ("Trapecio isósceles de bases $16$ y $10$, lados $5$.", "$h=\\ro{4}$.")],
             ilustracion=F.fila([rect_diag(), rombo(), trapecio_iso()]), n_ej=4, cols=1)
    K.bloque(S(7), "Problemas en contexto",
             "Para resolver un problema con Pitágoras: dibuja la situación, marca el ángulo recto, identifica la hipotenusa (opuesta al ángulo recto) y decide si buscas la hipotenusa o un cateto.",
             definicion="\\text{hipotenusa}=\\sqrt{\\text{cateto}^2+\\text{cateto}^2}",
             ejemplos=[("Escalera de $6{,}5$ m con pie a $2{,}5$ m.", "Altura $\\ro{6}$ m."),
                       ("$3$ km al norte y $4$ km al este.", "$\\ro{5}$ km.")],
             ilustracion=F.fila([escalera()]), n_ej=4, cols=1)

    # ================================================================== Ítems
    s = S
    K.sm(s(1), "B", "En un triángulo rectángulo de catetos $a$, $b$ e hipotenusa $c$ se cumple:", "$a^2+b^2=c^2$",
         [("$a+b=c$", "suma los lados"), ("$a^2+c^2=b^2$", "no identifica la hipotenusa"), ("$a^2-b^2=c^2$", "resta")], hab="Representar")
    K.vf(s(1), "M", "El teorema de Pitágoras se cumple en todo triángulo.", False, "Solo en los triángulos rectángulos.")
    K.vf(s(1), "B", "La hipotenusa es el lado opuesto al ángulo recto.", True, "Y es el lado mayor.")
    K.sm(s(2), "B", "La hipotenusa de un triángulo de catetos $6$ y $8$ cm mide:", "$10$ cm",
         [("$14$ cm", "suma los catetos"), ("$100$ cm", "no saca raíz"), ("$\\sqrt{28}$ cm", "no eleva al cuadrado")], hab="Resolver problemas")
    K.sm(s(2), "M", "La hipotenusa de un triángulo de catetos $1$ y $2$ mide:", "$\\sqrt5$",
         [("$3$", "suma los catetos"), ("$5$", "no saca raíz"), ("$\\sqrt3$", "no eleva al cuadrado")], hab="Resolver problemas")
    K.sm(s(3), "M", "Si la hipotenusa mide $13$ cm y un cateto $5$ cm, el otro cateto mide:", "$12$ cm",
         [("$\\sqrt{194}$ cm", "suma los cuadrados"), ("$8$ cm", "resta los lados"), ("$144$ cm", "no saca raíz")], hab="Resolver problemas")
    K.vf(s(3), "M", "Un cateto puede medir más que la hipotenusa.", False, "La hipotenusa es el lado mayor.")
    K.sm(s(4), "B", "¿Cuál de estos es un trío pitagórico?", "$(5,12,13)$",
         [("$(4,5,6)$", "no verifica"), ("$(2,3,4)$", "cree que tres naturales seguidos sirven"), ("$(5,10,15)$", "suma dos para el tercero")], hab="Argumentar")
    K.sm(s(4), "A", "El triángulo de lados $7$, $8$ y $12$ es:", "obtusángulo",
         [("rectángulo", "no compara"), ("acutángulo", "invierte la desigualdad"), ("equilátero", "no mira los lados")], hab="Argumentar")
    K.vf(s(4), "M", "Si $(3,4,5)$ es un trío pitagórico, también lo es $(6,8,10)$.", True, "Los múltiplos de un trío también lo son.")
    K.sm(s(5), "M", "La diagonal de un cuadrado de lado $5$ cm mide:", "$5\\sqrt2$ cm",
         [("$10$ cm", "suma los lados"), ("$25$ cm", "calcula el área"), ("$5\\sqrt3$ cm", "confunde con el equilátero")], hab="Resolver problemas")
    K.sm(s(5), "A", "La altura de un triángulo equilátero de lado $a$ es:", "$\\dfrac{a\\sqrt3}{2}$",
         [("$a\\sqrt2$", "confunde con la diagonal del cuadrado"), ("$\\dfrac{a}{2}$", "da la mitad de la base"), ("$a\\sqrt3$", "no divide por $2$")], hab="Argumentar")
    K.sm(s(6), "M", "El lado de un rombo de diagonales $12$ y $16$ cm mide:", "$10$ cm",
         [("$20$ cm", "usa las diagonales completas"), ("$14$ cm", "suma las semidiagonales"), ("$28$ cm", "suma las diagonales")], hab="Resolver problemas")
    K.sm(s(6), "A", "La diagonal mayor de un cubo de arista $a$ mide:", "$a\\sqrt3$",
         [("$a\\sqrt2$", "da la diagonal de una cara"), ("$3a$", "suma las aristas"), ("$a^3$", "calcula el volumen")], hab="Resolver problemas")
    K.vf(s(6), "B", "La diagonal de un rectángulo de $8\\times6$ cm mide $10$ cm.", True, "$\\sqrt{64+36}=10$.")
    K.sm(s(7), "M", "Una escalera de $6{,}5$ m tiene su pie a $2{,}5$ m de la pared. Llega a una altura de:", "$6$ m",
         [("$4$ m", "resta las medidas"), ("$9$ m", "suma"), ("$\\approx6{,}96$ m", "suma los cuadrados")], hab="Modelar")
    K.sm(s(7), "A", "Un árbol de $16$ m se quiebra y su punta toca el suelo a $8$ m de la base. Se quebró a una altura de:", "$6$ m",
         [("$8$ m", "supone la mitad"), ("$10$ m", "da el tramo caído"), ("$\\approx13{,}9$ m", "usa $16$ como hipotenusa")], hab="Modelar")
    K.vf(s(7), "B", "Quien camina $3$ km al norte y $4$ km al este queda a $5$ km del punto de partida.", True, "Trío $(3,4,5)$.")
    K.tp(s(4), "M", "Relaciona cada terna de lados con el tipo de triángulo.",
         [("$3$, $4$, $5$", "rectángulo"), ("$4$, $5$, $6$", "acutángulo"), ("$7$, $8$, $12$", "obtusángulo")], ["equilátero"])
    K.tp(s(5), "B", "Relaciona cada medida con su fórmula.",
         [("diagonal del cuadrado", "$a\\sqrt2$"), ("altura del equilátero", "$\\dfrac{a\\sqrt3}{2}$"), ("diagonal del cubo", "$a\\sqrt3$"), ("diagonal del rectángulo", "$\\sqrt{a^2+b^2}$")], ["$2a$"])

    ficha = {"numero": 2, "titulo": "Teorema de Pitágoras",
             "oa": {"numero": "12", "texto": "Explicar, de manera concreta, pictórica y simbólica, la validez del teorema de Pitágoras y aplicar a la resolución de problemas geométricos y de la vida cotidiana, de manera manual y/o con software educativo."},
             "objetivo": "Validar el teorema de Pitágoras y su recíproco, y aplicarlo para calcular longitudes en figuras, cuerpos y situaciones de la vida diaria.",
             "indicadores": ["Explican el teorema con áreas de cuadrados.", "Calculan la hipotenusa conocidos los catetos.", "Calculan un cateto conocidos la hipotenusa y el otro cateto.",
                             "Usan el recíproco para clasificar triángulos y reconocen tríos pitagóricos.", "Calculan diagonales y alturas de figuras notables.", "Resuelven problemas en contexto."],
             "definicion": "En todo triángulo rectángulo, $a^2+b^2=c^2$, donde $c$ es la hipotenusa.",
             "ejemplo": "Un triángulo de catetos $6$ y $8$ cm tiene hipotenusa $\\sqrt{100}=10$ cm.", "figuras": []}
    K.escribir(ficha)
    F.escribir()
    registrar_catalogo(COD, {"estado": "migrado", "oa_numero": "OA 12", "oa_oficial": ficha["oa"]["texto"],
                             "oa_resumen": "Teorema de Pitágoras: validación y aplicaciones.",
                             "oa_nota": "Borrador: OA asociado por similitud con las Bases Curriculares de 8° básico; falta contrastarlo con curriculumnacional.cl."})


if __name__ == "__main__":
    pit()
