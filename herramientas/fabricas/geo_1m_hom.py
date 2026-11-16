"""Geometría 1.º medio · Homotecia.

Fuente: secciones «Razones y proporciones» y «Homotecia» de la ficha del docente "Homotecia y semejanza"
(09_homotecia.tex). La semejanza, sus criterios, Tales y Euclides van a 1M-GEO-SEM. La figura original va en azul y la
imagen en rojo; los rayos desde el centro, punteados. Las medidas van en el enunciado.
Uso (desde la raíz):  python3 herramientas/fabricas/geo_1m_hom.py  y luego  python3 herramientas/figuras_svg.py"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from algebra_2m import Contenido  # noqa: E402
from geo import Figuras, _f  # noqa: E402
from geometria_7b import registrar_catalogo  # noqa: E402
from geo_8b_iso import plano  # noqa: E402

COD = "1M-GEO-HOM"
S = lambda k: f"{COD}-{k:02d}"  # noqa: E731
R = lambda t: f"\\ro{{{t}}}"  # noqa: E731
M = lambda t: "$" + R(t) + "$"  # noqa: E731


def hom(O, pts, k):
    return [(O[0] + k * (x - O[0]), O[1] + k * (y - O[1])) for x, y in pts]


def homotecia(k=2.0, tri=((1.2, 0.5), (2.2, 0.3), (1.6, 1.3)), O=(0, 0), scale=0.8, nombres=("A", "B", "C")):
    """Centro O, triángulo ABC y su imagen A'B'C' por la homotecia de razón k, con los rayos punteados."""
    im = hom(O, tri, k)
    s = [f"\\begin{{tikzpicture}}[geo, scale={_f(scale)}]"]
    for p, q in zip(tri, im):
        ext = q if abs(k) >= 1 else p
        s.append(f"  \\draw[aux] ({_f(O[0])},{_f(O[1])}) -- ({_f(ext[0])},{_f(ext[1])});")
        if k < 0:
            s.append(f"  \\draw[aux] ({_f(O[0])},{_f(O[1])}) -- ({_f(p[0])},{_f(p[1])});")
    s.append("  \\draw[fig] " + " -- ".join(f"({_f(x)},{_f(y)})" for x, y in tri) + " -- cycle;")
    s.append("  \\draw[img] " + " -- ".join(f"({_f(x)},{_f(y)})" for x, y in im) + " -- cycle;")
    s.append(f"  \\fill ({_f(O[0])},{_f(O[1])}) circle (1.5pt) node[below left] {{$O$}};")
    for pts, prima in ((tri, ""), (im, "'")):
        gx, gy = sum(p[0] for p in pts) / 3, sum(p[1] for p in pts) / 3
        for (x, y), n in zip(pts, nombres):
            dx, dy = x - gx, y - gy
            d = math.hypot(dx, dy) or 1
            s.append(f"  \\node[font=\\small] at ({_f(x + 0.28 * dx / d)},{_f(y + 0.28 * dy / d)}) {{${n}{prima}$}};")
    s.append("\\end{tikzpicture}")
    return "\n".join(s)


def hom_mod():
    K = Contenido(COD, "contenido/geometria/1M/hom", "Homotecia", "Homotecia (OA 7)",
                  "Razones y proporciones, centro y razón de homotecia, homotecia en el plano cartesiano, perímetro y área, y modelos a escala",
                  "OA 7")
    F = Figuras(COD)
    fh2, fhm, fhr = homotecia(2), homotecia(-1, O=(0, 0)), homotecia(0.5, tri=((2.4, 1.0), (4.4, 0.8), (3.4, 2.6)))

    # ================================================================== 1. Razones y proporciones
    L = []
    for e, sol, d in (("\\dfrac{x}{8}=\\dfrac{15}{24}", "x=5", "B"), ("\\dfrac{5}{x}=\\dfrac{2}{7}", "x=17{,}5", "B"), ("\\dfrac{3}{5}=\\dfrac{x}{20}", "x=12", "B"),
                      ("\\dfrac{x+1}{3}=\\dfrac{8}{6}", "x=3", "M"), ("\\dfrac{12}{x-2}=\\dfrac{9}{6}", "x=10", "M"), ("\\dfrac{2x}{5}=\\dfrac{x+3}{4}", "x=5", "M"), ("\\dfrac{4}{x}=\\dfrac{x}{9}", "x=6", "M")):
        L.append((d, f"Resuelve la proporción ${e}$.", M(sol)))
    L += [("B", "¿Cuál es la media proporcional entre $4$ y $9$?", "$\\sqrt{36}=" + R(6) + "$"),
          ("M", "Un segmento de $42$ cm se divide en la razón $3:4$. ¿Cuánto mide cada parte?", R("$18$ cm y $24$ cm") + "."),
          ("M", "En un plano a escala $1:200$, una pieza mide $4{,}5$ cm. ¿Cuánto mide en la realidad?", "$900$ cm $=" + R(9) + "$ m"),
          ("A", "Si $\\dfrac{a}{b}=\\dfrac{3}{4}$, calcula $\\dfrac{a+b}{b}$.", "$\\dfrac{3+4}{4}=" + R("\\dfrac74") + "$"),
          ("A", "Tres hermanos reparten \\$$90{.}000$ en la razón $2:3:4$. ¿Cuánto recibe cada uno?", "$" + R("\\$20{.}000,\\ \\$30{.}000\\text{ y }\\$40{.}000") + "$"),
          ("A", "La media proporcional entre $x$ y $16$ es $12$. Calcula $x$.", "$x\\cdot16=144$: $x=" + R(9) + "$"),
          ("A", "Demuestra que si $\\dfrac{a}{b}=\\dfrac{c}{d}$, entonces $\\dfrac{a+b}{b}=\\dfrac{c+d}{d}$.", "Sumando $1$ a ambos lados: $\\dfrac{a}{b}+1=\\dfrac{c}{d}+1$, que es " + R("la igualdad pedida") + ".")]
    L.append(("M", "Resuelve $\\dfrac{x-1}{4}=\\dfrac{6}{8}$.", M("x=4")))
    K.seccion("Razones y proporciones", S(1), "practica",
              "Usa la propiedad fundamental: en $\\dfrac{a}{b}=\\dfrac{c}{d}$, el producto de los extremos es igual al de los medios.", L, cols=1, cols_sol=1, hab="Resolver problemas")

    # ================================================================== 2. Centro y razón
    L = [("B", "En la figura, $A'B'C'$ es la imagen de $ABC$ por una homotecia de centro $O$ con $\\overline{OA'}=2\\cdot\\overline{OA}$. ¿Es ampliación o reducción? ¿Cuál es $k$?\\\\" + F.m(fh2), R("Ampliación") + " de razón $k=" + R(2) + "$."),
         ("B", "En una homotecia de razón $k=3$, $\\overline{OP}=4$ cm. ¿Cuánto mide $\\overline{OP'}$?", R(12) + " cm"),
         ("B", "¿Qué efecto tiene una homotecia de razón $k=\\dfrac12$?", "Una " + R("reducción a la mitad") + ", al mismo lado del centro."),
         ("B", "¿Qué significa que la razón de una homotecia sea negativa?", "La imagen queda al " + R("lado opuesto del centro") + ", invertida."),
         ("M", "Si $\\overline{OA}=4$ cm y $\\overline{OA'}=10$ cm, con $A'$ en el rayo $\\overrightarrow{OA}$, calcula $k$.", "$k=" + R("2{,}5") + "$"),
         ("M", "En la figura, la imagen está al otro lado del centro y tiene el mismo tamaño. ¿Cuál es $k$? ¿A qué isometría equivale?\\\\" + F.m(fhm), "$k=" + R("-1") + "$: una " + R("simetría central") + "."),
         ("M", "Una homotecia tiene $k=-2$ y $\\overline{OP}=3$ cm. ¿Dónde está $P'$ y a qué distancia de $O$?", "En el rayo opuesto, a " + R("$6$ cm") + "."),
         ("M", "En la figura, $\\overline{OA}=6$ cm y $\\overline{OA'}=3$ cm. ¿Cuál es $k$?\\\\" + F.m(fhr), "$k=" + R("\\dfrac12") + "$"),
         ("M", "¿Qué homotecia deja todos los puntos fijos?", "La de razón " + R("$k=1$") + "."),
         ("A", "Si $\\overline{OP'}=15$ cm y $k=-\\dfrac35$, ¿cuánto mide $\\overline{OP}$?", R(25) + " cm"),
         ("A", "Ordena según el tamaño de la imagen: $k=-3$, $k=\\dfrac12$, $k=-\\dfrac14$, $k=2$.", R("$-\\dfrac14$, $\\dfrac12$, $2$, $-3$") + " (se compara $|k|$)."),
         ("A", "¿Es una homotecia de razón $2$ una isometría? Explica.", R("No") + ": las distancias se duplican; la figura y su imagen son semejantes, no congruentes."),
         ("A", "Aplica a un punto la homotecia de centro $O$ y razón $2$ y luego la de razón $3$ con el mismo centro. ¿Qué homotecia única produce el mismo efecto?", "La de razón " + R("$6$") + ".")]
    L.append(("M", "Con $k=\\dfrac34$ y $\\overline{OP}=12$ cm, ¿cuánto mide $\\overline{OP'}$?", R(9) + " cm"))
    L.append(("B", "Con $k=-3$ y $\\overline{OP}=2$ cm, ¿cuánto mide $\\overline{OP'}$?", R(6) + " cm, al otro lado de $O$."))
    K.seccion("Homotecia: centro y razón", S(2), "practica",
              "En la homotecia $H_{(O,k)}$, $O$, $P$ y $P'$ son colineales y $\\overline{OP'}=|k|\\cdot\\overline{OP}$.", L, cols=1, cols_sol=1, hab="Representar")

    # ================================================================== 3. Plano cartesiano
    tri = [(2, 1), (4, 1), (2, 3)]
    fpl = plano(-1, 9, -1, 7, [tri], [hom((0, 0), tri, 2)], scale=0.42)
    L = [("B", "Aplica al triángulo $A(2,1)$, $B(4,1)$, $C(2,3)$ la homotecia de centro en el origen y $k=2$.\\\\" + F.m(fpl), M("A'(4,2),\\ B'(8,2),\\ C'(4,6)")),
         ("B", "Aplica la homotecia de centro en el origen y $k=\\dfrac12$ a $P(6,-4)$.", M("(3,-2)")),
         ("B", "Aplica la homotecia de centro en el origen y $k=-1$ a $P(2,5)$.", M("(-2,-5)")),
         ("B", "Aplica la homotecia de centro en el origen y $k=3$ a $P(-1,2)$.", M("(-3,6)")),
         ("M", "Aplica al triángulo $A(2,1)$, $B(4,1)$, $C(2,3)$ la homotecia de centro en el origen y $k=-3$.", M("A'(-6,-3),\\ B'(-12,-3),\\ C'(-6,-9)")),
         ("M", "Aplica la homotecia de centro $C(1,2)$ y $k=3$ a $P(3,1)$.", "$(1+3\\cdot2,\\ 2+3\\cdot(-1))=" + R("(7,-1)") + "$"),
         ("M", "Aplica la homotecia de centro $(2,1)$ y $k=2$ al triángulo $A(4,2)$, $B(6,2)$, $C(4,4)$.", M("A'(6,3),\\ B'(10,3),\\ C'(6,7)")),
         ("M", "Aplica la homotecia de centro $(1,1)$ y $k=\\dfrac12$ a $P(5,9)$.", M("(3,5)")),
         ("M", "$P'(6,-9)$ es la imagen de $P$ por la homotecia de centro en el origen y $k=3$. Encuentra $P$.", M("(2,-3)")),
         ("A", "Deduce la regla de la homotecia de centro $C(a,b)$ y razón $k$.", "$\\overrightarrow{CP'}=k\\cdot\\overrightarrow{CP}$: " + M("(a+k(x-a),\\ b+k(y-b))")),
         ("A", "Aplica la homotecia de centro $(-1,2)$ y $k=-2$ a $P(1,3)$.", M("(-5,0)")),
         ("A", "Comprueba con $A(1,1)$ y $B(3,1)$ que la homotecia de centro en el origen y $k=2$ duplica la longitud del segmento.", "$\\overline{AB}=2$ y $\\overline{A'B'}=|6-2|=" + R(4) + "$"),
         ("A", "¿Qué punto queda fijo en la homotecia de centro $(3,-1)$ y $k=5$?", "El centro, " + M("(3,-1)"))]
    L.append(("M", "Aplica la homotecia de centro en el origen y $k=-\\dfrac12$ a $P(-8,6)$.", M("(4,-3)")))
    K.seccion("Homotecia en el plano cartesiano", S(3), "practica",
              "Con centro en el origen, $(x,y)\\to(kx,\\ ky)$; con centro $C(a,b)$, $(a+k(x-a),\\ b+k(y-b))$.", L, cols=1, cols_sol=1, hab="Representar")

    # ================================================================== 4. Perímetro y área
    L = [("B", "Un cuadrado de lado $3$ cm se transforma con $k=-4$. Calcula el lado, el perímetro y el área de la imagen.", R("$12$ cm, $48$ cm y $144$ cm$^2$") + "."),
         ("B", "Un triángulo de perímetro $15$ cm se transforma con $k=2$. ¿Cuál es el perímetro de la imagen?", R(30) + " cm"),
         ("B", "Un triángulo de área $5$ cm$^2$ se transforma con $k=3$. ¿Cuál es el área de la imagen?", R(45) + " cm$^2$"),
         ("B", "¿Se conservan los ángulos en una homotecia?", R("Sí") + "."),
         ("M", "El triángulo $A(1,1)$, $B(3,1)$, $C(1,2)$ tiene área $1$. ¿Qué área tiene su imagen con $k=2$?", "$2^2\\cdot1=" + R(4) + "$"),
         ("M", "Una figura de área $36$ cm$^2$ se transforma con $k=-\\dfrac12$. ¿Qué área tiene la imagen?", R(9) + " cm$^2$"),
         ("M", "La imagen de un rectángulo de $4\\times6$ cm por una homotecia mide $10\\times15$ cm. ¿Cuál es $|k|$?", R("2{,}5")),
         ("M", "En una homotecia, ¿cómo es cada lado de la imagen respecto de su homólogo?", R("Paralelo") + " (o colineal) y $|k|$ veces su longitud."),
         ("M", "Una figura y su imagen tienen áreas $12$ y $108$ cm$^2$. ¿Cuál es $|k|$?", "$k^2=9$: $|k|=" + R(3) + "$"),
         ("A", "Una figura de perímetro $20$ cm tiene imagen de perímetro $8$ cm. Si su área es $50$ cm$^2$, ¿qué área tiene la imagen?", "$|k|=0{,}4$: $" + R(8) + "$ cm$^2$"),
         ("A", "¿Por qué el área se multiplica por $k^2$ y no por $k$?", "Porque el área depende de " + R("dos longitudes") + ", y cada una se multiplica por $|k|$."),
         ("A", "¿Qué razón de homotecia duplica el área de una figura?", "$k^2=2$: " + R("$k=\\sqrt2$") + " (o $-\\sqrt2$)."),
         ("A", "Una homotecia transforma un círculo de radio $3$ en uno de área $36\\pi$. ¿Cuál es $|k|$?", "Radio $6$: $|k|=" + R(2) + "$")]
    L.append(("M", "Un rectángulo de $3\\times5$ cm se transforma con $k=-2$. Calcula el perímetro y el área de la imagen.", R("$32$ cm y $60$ cm$^2$") + "."))
    K.seccion("Propiedades: perímetro y área", S(4), "practica",
              "En una homotecia de razón $k$, las longitudes se multiplican por $|k|$, el área por $k^2$, y los ángulos se conservan.", L, cols=1, cols_sol=1, hab="Argumentar")

    # ================================================================== 5. Centro y razón
    L = [("B", "$A(2,3)$ tiene imagen $A'(6,9)$ por una homotecia de centro en el origen. ¿Cuál es $k$?", R(3)),
         ("B", "$A(4,-2)$ tiene imagen $A'(-2,1)$ por una homotecia de centro en el origen. ¿Cuál es $k$?", M("-\\dfrac12")),
         ("B", "$\\overline{AB}=5$ cm y su imagen mide $15$ cm. ¿Cuál es $|k|$?", R(3)),
         ("B", "¿Cómo se encuentra gráficamente el centro de una homotecia?", "Se trazan las rectas $AA'$ y $BB'$: se cortan en el " + R("centro") + ".")]
    L += [("M", "En una homotecia, $A(1,1)\\to A'(3,5)$ y $B(2,1)\\to B'(5,5)$. Encuentra la razón.", "$\\overline{A'B'}=2$ y $\\overline{AB}=1$: $k=" + R(2) + "$"),
          ("M", "Con los datos anteriores, encuentra el centro.", "$(3,5)=(a+2(1-a),\\ b+2(1-b))$: " + M("(-1,-3)")),
          ("M", "$P(2,2)\\to P'(5,8)$ por una homotecia de razón $3$. Encuentra el centro.", "$a+3(2-a)=5$ y $b+3(2-b)=8$: " + M("\\left(\\dfrac12,\\ -1\\right)")),
          ("M", "$P(6,4)\\to P'(3,2)$ con centro en el origen. ¿Es ampliación o reducción?", R("Reducción") + " a la mitad."),
          ("A", "En una homotecia, $A(0,0)\\to A'(2,2)$ y $B(2,0)\\to B'(-2,2)$. Encuentra la razón y el centro.", "$k=" + R("-2") + "$; centro " + M("\\left(\\dfrac23,\\ \\dfrac23\\right)")),
          ("A", "¿Pueden dos segmentos homólogos de una homotecia no ser paralelos? Explica.", R("No") + ": son paralelos o están sobre la misma recta."),
          ("A", "Dos cuadrados de lados paralelos y distinto tamaño, ¿son siempre homotéticos? Explica.", R("Sí") + ": las rectas que unen vértices homólogos se cortan en un punto (el centro)."),
          ("A", "$P(1,2)\\to P'(4,8)$ y $Q(3,1)\\to Q'(10,5)$. ¿Es una homotecia de centro en el origen?", "$k$ sería $4$ para $P$ pero $\\dfrac{10}{3}$ para $Q$: " + R("no") + ".")]
    L.append(("M", "$A(3,-6)\\to A'(-1,2)$ con centro en el origen. ¿Cuál es $k$?", M("-\\dfrac13")))
    K.seccion("Encontrar el centro y la razón", S(5), "practica",
              "La razón es el cociente entre longitudes homólogas (con signo); el centro está donde se cortan las rectas que unen puntos homólogos.", L, cols=1, cols_sol=1, hab="Resolver problemas")

    # ================================================================== 6. Escala y problemas
    L = [("B", "En un mapa a escala $1:50{.}000$, dos ciudades están a $8$ cm. ¿Cuál es la distancia real?", "$400{.}000$ cm $=" + R(4) + "$ km"),
         ("B", "Una foto de $10\\times15$ cm se amplía al doble. ¿Qué medidas tiene?", R("$20\\times30$ cm") + "."),
         ("B", "Una maqueta está a escala $1:100$. Una puerta mide $2$ cm en la maqueta. ¿Cuánto mide la real?", R(2) + " m"),
         ("B", "Un proyector amplía una diapositiva con $k=50$. Una figura de $2$ cm, ¿cuánto mide en la pantalla?", R(100) + " cm"),
         ("M", "En el mapa a escala $1:50{.}000$, un terreno mide $2$ cm$^2$. ¿Cuál es su área real en km$^2$?", "$2\\cdot50{.}000^2$ cm$^2=" + R("0{,}5") + "$ km$^2$"),
         ("M", "Una foto de $10\\times15$ cm se amplía al $150\\%$. ¿Cuánto aumenta su área?", "Se multiplica por $2{,}25$: de $150$ a $" + R("337{,}5") + "$ cm$^2$."),
         ("M", "Un plano a escala $1:200$ muestra una sala de $3\\times2{,}5$ cm. ¿Cuál es su área real?", "$6\\times5$ m: " + R(30) + " m$^2$"),
         ("M", "Un auto mide $4{,}5$ m y su modelo a escala mide $9$ cm. ¿Cuál es la escala?", R("1:50")),
         ("A", "Una pantalla de cine amplía la imagen de una cámara oscura con el lente como centro: la película está a $5$ cm del lente y la pantalla a $20$ m. ¿Cuál es $k$?", "$k=" + R("-400") + "$: la imagen sale invertida."),
         ("A", "Un mapa a escala $1:25{.}000$ se fotocopia reducido al $50\\%$. ¿Qué escala tiene la copia?", R("1:50{.}000")),
         ("A", "Una pizza de $30$ cm de diámetro cuesta el doble que una de $20$ cm. ¿Cuál conviene?", "La razón de áreas es $2{,}25$: conviene la " + R("grande") + "."),
         ("A", "Con una lupa, un insecto de $8$ mm se ve de $3{,}2$ cm. ¿Cuál es la razón de ampliación y cuánto más área se ve?", "$k=" + R(4) + "$ y el área " + R("$16$ veces") + ".")]
    L.append(("M", "Una maqueta a escala $1:50$ tiene una pieza de $8\\times6$ cm. ¿Qué área real tiene?", "$4\\times3$ m: " + R(12) + " m$^2$"))
    L.append(("M", "En un plano a escala $1:100$ un muro mide $7{,}5$ cm. ¿Cuánto mide el real?", R("7{,}5") + " m"))
    K.seccion("Modelos a escala y problemas", S(6), "problema_rutinario",
              "Una escala $1:n$ es una homotecia de razón $\\dfrac1n$: las longitudes se multiplican por $n$ y las áreas por $n^2$.", L, cols=1, cols_sol=1, hab="Modelar")

    # ================================================================== Teoría
    K.bloque(S(1), "Razones y proporciones",
             "Una \\textbf{razón} compara dos cantidades por cociente: $\\dfrac{a}{b}$ o $a:b$. Una \\textbf{proporción} es una igualdad de razones; $a$ y $d$ son los extremos y $b$ y $c$ los medios. Si $\\dfrac{a}{x}=\\dfrac{x}{b}$, $x$ es la \\textbf{media proporcional} entre $a$ y $b$.",
             definicion="\\dfrac{a}{b}=\\dfrac{c}{d}\\ \\Leftrightarrow\\ a\\cdot d=b\\cdot c\\qquad x=\\sqrt{ab}",
             ejemplos=[("$\\dfrac35=\\dfrac{x}{20}$.", "$x=\\ro{12}$."),
                       ("$42$ cm en la razón $3:4$.", "$\\ro{18}$ y $\\ro{24}$ cm.")],
             n_ej=4, cols=1)
    K.bloque(S(2), "Homotecia: centro y razón",
             "La \\textbf{homotecia} de centro $O$ y razón $k\\neq0$ lleva cada punto $P$ a $P'$ con $O$, $P$, $P'$ colineales y $\\overline{OP'}=|k|\\cdot\\overline{OP}$. Si $k>0$ la imagen queda al mismo lado de $O$ (directa); si $k<0$, al lado opuesto (inversa). Si $|k|>1$ amplía, si $|k|<1$ reduce y si $k=-1$ es una simetría central.",
             definicion="\\overrightarrow{OP'}=k\\cdot\\overrightarrow{OP}",
             ejemplos=[("$\\overline{OA}=4$ y $\\overline{OA'}=10$, mismo rayo.", "$k=\\ro{2{,}5}$."),
                       ("$k=-2$ y $\\overline{OP}=3$.", "$P'$ a $\\ro{6}$ del otro lado.")],
             ilustracion=F.fila([fh2, fhm]), n_ej=4, cols=1)
    K.bloque(S(3), "Homotecia en el plano cartesiano",
             "Con centro en el origen se multiplican ambas coordenadas por $k$. Con otro centro, se resta el centro, se multiplica por $k$ y se vuelve a sumar.",
             definicion="H_{(O,k)}(x,y)=(kx,\\ ky)\\qquad H_{(C,k)}(x,y)=(a+k(x-a),\\ b+k(y-b))",
             ejemplos=[("$P(3,1)$, centro $(1,2)$, $k=3$.", "$\\ro{(7,-1)}$."),
                       ("$A(2,1)$, centro en el origen, $k=2$.", "$\\ro{(4,2)}$.")],
             ilustracion=F.fila([fpl]), n_ej=4, cols=1)
    K.bloque(S(4), "Propiedades: perímetro y área",
             "En una homotecia de razón $k$, cada segmento se transforma en uno paralelo de longitud $|k|$ veces la original; los ángulos se conservan. Por eso la figura y su imagen son semejantes, y si $|k|\\neq1$ no es una isometría.",
             definicion="\\overline{A'B'}=|k|\\cdot\\overline{AB}\\qquad P'=|k|\\cdot P\\qquad A'=k^2\\cdot A",
             ejemplos=[("Cuadrado de lado $3$ con $k=-4$.", "Lado $12$, perímetro $48$ y área $\\ro{144}$."),
                       ("Área $36$ con $k=-\\dfrac12$.", "$\\ro{9}$.")],
             n_ej=4, cols=1)
    K.bloque(S(5), "Encontrar el centro y la razón",
             "La razón se obtiene comparando longitudes homólogas, con signo negativo si la imagen está al otro lado. El centro es el punto donde se cortan las rectas que unen puntos homólogos; en coordenadas, se despeja de la regla de la homotecia.",
             definicion="|k|=\\dfrac{\\overline{A'B'}}{\\overline{AB}}\\qquad O=AA'\\cap BB'",
             ejemplos=[("$A(1,1)\\to(3,5)$ y $B(2,1)\\to(5,5)$.", "$k=\\ro{2}$ y centro $\\ro{(-1,-3)}$."),
                       ("$A(2,3)\\to(6,9)$ con centro en el origen.", "$k=\\ro{3}$.")],
             n_ej=4, cols=1)
    K.bloque(S(6), "Modelos a escala y problemas",
             "Mapas, planos, maquetas, fotos ampliadas y proyectores son homotecias. Una escala $1:n$ indica que $1$ unidad del modelo equivale a $n$ unidades reales: las áreas reales son $n^2$ veces las del modelo.",
             definicion="\\text{escala }1:n\\ \\Rightarrow\\ \\text{longitud real}=n\\cdot\\text{modelo},\\ \\text{área real}=n^2\\cdot\\text{modelo}",
             ejemplos=[("Mapa $1:50{.}000$, $8$ cm.", "$\\ro{4}$ km."),
                       ("Plano $1:200$, sala de $3\\times2{,}5$ cm.", "$\\ro{30}$ m$^2$.")],
             n_ej=4, cols=1)

    # ================================================================== Ítems
    s = S
    K.sm(s(1), "B", "Si $\\dfrac{3}{5}=\\dfrac{x}{20}$, entonces $x$ es:", "$12$",
         [("$18$", "suma $15$"), ("$\\dfrac34$", "divide al revés"), ("$33{,}3$", "multiplica $20\\cdot5\\div3$")], hab="Resolver problemas")
    K.sm(s(1), "M", "La media proporcional entre $4$ y $9$ es:", "$6$",
         [("$6{,}5$", "promedia"), ("$36$", "no saca raíz"), ("$13$", "suma")], hab="Resolver problemas")
    K.sm(s(2), "B", "Una homotecia de razón $k=-1$ es:", "una simetría central",
         [("una reflexión axial", "confunde las simetrías"), ("una ampliación", "mira solo el signo"), ("la identidad", "cree que $|k|=1$ deja todo igual")], hab="Representar")
    K.vf(s(2), "M", "Si $0<k<1$, la homotecia es una reducción al mismo lado del centro.", True, "$|k|<1$ reduce y $k>0$ es directa.")
    K.vf(s(3), "A", "La homotecia de centro $(2,2)$ y $k=3$ lleva $(3,3)$ a $(5,5)$.", True, "$(2+3\\cdot1,\\ 2+3\\cdot1)=(5,5)$.")
    K.vf(s(2), "B", "En una homotecia, el centro, un punto y su imagen son colineales.", True, "Es parte de la definición.")
    K.sm(s(3), "B", "La imagen de $(2,1)$ por la homotecia de centro en el origen y $k=-3$ es:", "$(-6,-3)$",
         [("$(6,3)$", "olvida el signo"), ("$(-1,-2)$", "suma $-3$"), ("$(5,4)$", "suma $3$")], hab="Representar")
    K.sm(s(3), "M", "La imagen de $P(3,1)$ por la homotecia de centro $(1,2)$ y $k=3$ es:", "$(7,-1)$",
         [("$(9,3)$", "usa el origen como centro"), ("$(6,-3)$", "no suma el centro"), ("$(10,1)$", "suma mal")], hab="Representar")
    K.sm(s(4), "M", "Un triángulo de área $5$ cm$^2$ se transforma con $k=3$. El área de la imagen es:", "$45$ cm$^2$",
         [("$15$ cm$^2$", "multiplica por $k$"), ("$135$ cm$^2$", "multiplica por $k^3$"), ("$8$ cm$^2$", "suma $k$")], hab="Argumentar")
    K.vf(s(4), "M", "Si la razón de homotecia es $3$, la razón de las áreas es $6$.", False, "Es $3^2=9$.")
    K.vf(s(4), "B", "Una homotecia conserva los ángulos.", True, "Los lados homólogos son paralelos.")
    K.sm(s(5), "A", "En una homotecia, $A(1,1)\\to A'(3,5)$ y $B(2,1)\\to B'(5,5)$. El centro es:", "$(-1,-3)$",
         [("$(0,0)$", "supone el origen"), ("$(2,3)$", "toma el punto medio de $AA'$"), ("$(1,1)$", "toma $A$")], hab="Resolver problemas")
    K.vf(s(5), "M", "Los segmentos homólogos de una homotecia son paralelos o colineales.", True, "La homotecia conserva la dirección.")
    K.sm(s(6), "M", "En un mapa $1:50{.}000$, $8$ cm representan:", "$4$ km",
         [("$40$ km", "corre mal la coma"), ("$400$ m", "convierte mal"), ("$0{,}4$ km", "divide por $10$")], hab="Modelar")
    K.sm(s(6), "A", "Una foto de $10\\times15$ cm se amplía al doble. Su área se multiplica por:", "$4$",
         [("$2$", "usa el factor lineal"), ("$8$", "usa el cubo"), ("$1{,}5$", "usa la razón de lados")], hab="Modelar")
    K.tp(s(2), "M", "Relaciona cada razón con su efecto.",
         [("$k=3$", "ampliación directa"), ("$k=\\dfrac13$", "reducción directa"), ("$k=-1$", "simetría central"), ("$k=-3$", "ampliación inversa")], ["traslación"])

    ficha = {"numero": 2, "titulo": "Homotecia",
             "oa": {"numero": "7", "texto": "Mostrar que comprenden el concepto de homotecia: relacionándola con la perspectiva, el funcionamiento de instrumentos ópticos y el ojo humano; midiendo segmentos adecuados para determinar las propiedades de la homotecia; aplicando propiedades de la homotecia en la construcción de objetos, de manera manual y/o con software educativo; resolviendo problemas de la vida cotidiana y de otras asignaturas."},
             "objetivo": "Aplicar homotecias en el plano y en el plano cartesiano, reconocer sus propiedades y resolver problemas de escalas.",
             "indicadores": ["Resuelven proporciones y repartos.", "Reconocen el centro y la razón de una homotecia.", "Aplican homotecias en el plano cartesiano.",
                             "Relacionan la razón con el perímetro y el área.", "Determinan el centro y la razón de una homotecia.", "Resuelven problemas con escalas."],
             "definicion": "La \\textbf{homotecia} de centro $O$ y razón $k$ lleva $P$ a $P'$ con $\\overrightarrow{OP'}=k\\cdot\\overrightarrow{OP}$.",
             "ejemplo": "Con centro en el origen y $k=2$, $A(1,1)$ va a $A'(2,2)$.", "figuras": []}
    K.escribir(ficha)
    F.escribir()
    registrar_catalogo(COD, {"estado": "migrado", "oa_numero": "OA 7", "oa_oficial": ficha["oa"]["texto"],
                             "oa_resumen": "Homotecia: centro, razón y propiedades.",
                             "oa_nota": "Borrador: número y texto del OA de 1° medio por contrastar con curriculumnacional.cl."})


if __name__ == "__main__":
    hom_mod()
