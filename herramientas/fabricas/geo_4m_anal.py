"""Geometría 4.º medio · Geometría analítica: distancia, punto medio y circunferencia.

Fuentes: secciones «Distancia entre dos puntos», «Punto medio de un segmento» y «Figuras en el plano cartesiano» de la
ficha del docente "Puntos y plano cartesiano" (07_plano_cartesiano.tex). La ecuación de la circunferencia no tenía
material de origen: se redactó a partir de la distancia entre dos puntos y queda marcada para revisión. En el plano
cartesiano la figura es el dato.
Uso (desde la raíz):  python3 herramientas/fabricas/geo_4m_anal.py  y luego  python3 herramientas/figuras_svg.py"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from algebra_2m import Contenido  # noqa: E402
from geo import Figuras, _f  # noqa: E402
from geometria_7b import registrar_catalogo  # noqa: E402

COD = "4M-GEO-ANAL"
S = lambda k: f"{COD}-{k:02d}"  # noqa: E731
R = lambda t: f"\\ro{{{t}}}"  # noqa: E731
M = lambda t: "$" + R(t) + "$"  # noqa: E731


def pl(xm, xM, ym, yM, puntos=None, polis=(), circs=(), segs=(), scale=0.45, catetos=None):
    """puntos: {nombre: (x, y, pos)}; circs: (centro, radio); segs: pares de puntos; catetos: (P, Q) dibuja el triángulo de Pitágoras."""
    s = [f"\\begin{{tikzpicture}}[geo, scale={_f(scale)}]", f"  \\plano{{{xm}}}{{{xM}}}{{{ym}}}{{{yM}}}"]
    for p in polis:
        s.append("  \\draw[fig, fill opacity=0.6] " + " -- ".join(f"({_f(x)},{_f(y)})" for x, y in p) + " -- cycle;")
    for (h, k), r in circs:
        s.append(f"  \\draw[line width=0.9pt, azul] ({_f(h)},{_f(k)}) circle ({_f(r)});")
    if catetos:
        (x1, y1), (x2, y2) = catetos
        s.append(f"  \\draw[aux] ({_f(x1)},{_f(y1)}) -- ({_f(x2)},{_f(y1)}) -- ({_f(x2)},{_f(y2)});")
    for (x1, y1), (x2, y2) in segs:
        s.append(f"  \\draw[line width=0.9pt] ({_f(x1)},{_f(y1)}) -- ({_f(x2)},{_f(y2)});")
    for n, (x, y, pos) in (puntos or {}).items():
        s.append(f"  \\fill ({_f(x)},{_f(y)}) circle (3pt) node[{pos}, inner sep=1.5pt, font=\\small, fill=white, fill opacity=0.8, text opacity=1] {{${n}$}};")
    s.append("\\end{tikzpicture}")
    return "\n".join(s)


def anal():
    K = Contenido(COD, "contenido/geometria/4M/anal", "Geometría analítica", "Geometría analítica (OA 2)",
                  "Distancia entre dos puntos, punto medio, perímetro y área en el plano cartesiano y ecuación de la circunferencia", "OA 2")
    F = Figuras(COD)
    fdis = pl(-2, 6, -3, 6, {"A": (-1, -2, "below left"), "B": (5, 6, "above right")}, segs=[((-1, -2), (5, 6))], catetos=((-1, -2), (5, 6)), scale=0.4)
    fmed = pl(-1, 9, -1, 7, {"A": (2, 1, "below right"), "B": (8, 5, "above left"), "M": (5, 3, "above left")}, segs=[((2, 1), (8, 5))])
    ftri = pl(-1, 7, -1, 6, {"A": (1, 1, "below left"), "B": (6, 1, "below right"), "C": (3, 5, "above")}, polis=[[(1, 1), (6, 1), (3, 5)]])
    fcua = pl(-1, 8, -1, 6, {"A": (1, 1, "below left"), "B": (6, 2, "below right"), "C": (7, 5, "above right"), "D": (2, 4, "above left")}, polis=[[(1, 1), (6, 2), (7, 5), (2, 4)]])
    fcir = pl(-2, 7, -3, 6, {"C": (2, 1, "below right")}, circs=[((2, 1), 4)], scale=0.4)
    fcir2 = pl(-6, 4, -4, 6, {"C": (-1, 1, "below right"), "P": (2, 5, "above right")}, circs=[((-1, 1), 5)], segs=[((-1, 1), (2, 5))], scale=0.35)

    # ================================================================== 1. Distancia
    L = [("B", "Calcula la distancia entre $A$ y $B$ usando el triángulo de la figura.\\\\" + F.m(fdis), "$\\sqrt{6^2+8^2}=" + R(10) + "$")]
    for p, q, d, dif in (("(1,2)", "(4,6)", "5", "B"), ("(-3,1)", "(9,6)", "13", "B"), ("(2,-5)", "(2,4)", "9", "B"), ("(0,0)", "(-8,15)", "17", "B")):
        L.append((dif, f"Calcula la distancia entre ${p}$ y ${q}$.", M(d)))
    L += [("M", "Calcula la distancia entre $(1,1)$ y $(4,3)$.", M("\\sqrt{13}")),
          ("M", "Calcula la distancia entre $(-2,3)$ y $(4,-3)$.", M("6\\sqrt2")),
          ("M", "¿Para qué valores de $k$ el punto $(k,3)$ está a $5$ unidades de $(1,-1)$?", "$(k-1)^2=9$: $k=" + R("4") + "$ o $k=" + R("-2") + "$"),
          ("M", "Encuentra el punto del eje $X$ que está a igual distancia de $A(1,3)$ y $B(5,1)$.", "$(x-1)^2+9=(x-5)^2+1$: " + M("(2,0)")),
          ("M", "¿Está el punto $(3,4)$ más cerca de $(0,0)$ o de $(6,0)$?", "Ambas distancias son $5$: " + R("está a igual distancia") + "."),
          ("A", "Demuestra que el triángulo de vértices $(0,0)$, $(4,0)$ y $(2,2\\sqrt3)$ es equilátero.", "Sus tres lados miden " + R(4) + "."),
          ("A", "Demuestra que $(1,1)$, $(4,5)$ y $(8,2)$ forman un triángulo rectángulo isósceles.", "Lados $5$, $5$ y $\\sqrt{50}$: $25+25=50$, " + R("rectángulo e isósceles") + "."),
          ("A", "¿Están alineados $(1,2)$, $(3,6)$ y $(4,8)$? Usa distancias.", "$\\sqrt{20}+\\sqrt5=3\\sqrt5=\\sqrt{45}$: " + R("sí") + "."),
          ("A", "Deduce la fórmula de la distancia entre $P(x_1,y_1)$ y $Q(x_2,y_2)$.", "Con el triángulo de catetos $|x_2-x_1|$ y $|y_2-y_1|$ y Pitágoras: " + M("d=\\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}"))]
    K.seccion("Distancia entre dos puntos", S(1), "practica",
              "Usa $d=\\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}$: es Pitágoras con catetos horizontal y vertical.", L, cols=1, cols_sol=1, hab="Resolver problemas")

    # ================================================================== 2. Punto medio
    L = [("B", "Lee en la figura las coordenadas de $A$, $B$ y $M$, y comprueba que $M$ es el punto medio de $\\overline{AB}$.\\\\" + F.m(fmed), "$\\left(\\dfrac{2+8}{2},\\dfrac{1+5}{2}\\right)=" + R("(5,3)") + "$")]
    for p, q, m, dif in (("(2,4)", "(8,10)", "(5,7)", "B"), ("(-3,5)", "(7,-1)", "(2,2)", "B"), ("(0,0)", "(-6,4)", "(-3,2)", "B"), ("(1,2)", "(4,7)", "(2{,}5;\\ 4{,}5)", "B")):
        L.append((dif, f"Calcula el punto medio del segmento de extremos ${p}$ y ${q}$.", M(m)))
    L += [("M", "$M(3,-1)$ es el punto medio de $\\overline{AB}$ y $A(1,4)$. Calcula $B$.", M("(5,-6)")),
          ("M", "$M(0,0)$ es el punto medio de $\\overline{AB}$ y $A(a,b)$. ¿Cuál es $B$?", M("(-a,-b)")),
          ("M", "Calcula la longitud de la mediana desde $C(3,5)$ en el triángulo $A(1,1)$, $B(5,1)$, $C(3,5)$.", "$M(3,1)$: " + R(4)),
          ("M", "Encuentra los puntos que dividen el segmento de $(0,0)$ a $(8,4)$ en cuatro partes iguales.", R("$(2,1)$, $(4,2)$ y $(6,3)$") + "."),
          ("M", "Los extremos de un diámetro son $(-1,2)$ y $(5,10)$. Calcula el centro y el radio.", "Centro " + M("(2,6)") + ", radio " + R(5)),
          ("A", "Tres vértices de un paralelogramo $ABCD$ son $A(1,2)$, $B(6,2)$ y $C(8,6)$. Calcula $D$ con puntos medios.", "Diagonales con igual punto medio $(4{,}5;\\ 4)$: $D" + R("(3,6)") + "$"),
          ("A", "Demuestra que el segmento que une los puntos medios de dos lados del triángulo $(0,0)$, $(6,0)$, $(2,4)$ mide la mitad del tercer lado.", "Une $(3,0)$ y $(1,2)$: mide $\\sqrt8$, la mitad de $\\sqrt{32}$: " + R("se cumple") + "."),
          ("A", "¿Qué punto divide el segmento de $A(1,1)$ a $B(10,7)$ en la razón $1:2$?", M("(4,3)")),
          ("A", "Demuestra que las diagonales de un rectángulo de vértices $(0,0)$, $(a,0)$, $(a,b)$ y $(0,b)$ se cortan en su punto medio.", "Ambas tienen punto medio " + M("\\left(\\dfrac a2,\\dfrac b2\\right)"))]
    K.seccion("Punto medio de un segmento", S(2), "practica",
              "El punto medio es el promedio de las coordenadas: $M=\\left(\\dfrac{x_1+x_2}{2},\\dfrac{y_1+y_2}{2}\\right)$.", L, cols=1, cols_sol=1, hab="Resolver problemas")

    # ================================================================== 3. Perímetro y área
    L = [("B", "Calcula el área del triángulo $ABC$ de la figura.\\\\" + F.m(ftri), "Base $5$, altura $4$: " + R(10)),
         ("B", "Calcula el perímetro del triángulo $ABC$ de la figura del ejercicio anterior.", "$5+\\sqrt{25}+\\sqrt{20}=" + R("10+2\\sqrt5") + "\\approx14{,}5$"),
         ("B", "Calcula el área del rectángulo de vértices $(1,1)$, $(7,1)$, $(7,4)$ y $(1,4)$.", R(18)),
         ("B", "Calcula el perímetro del cuadrado de vértices $(0,0)$, $(3,4)$, $(-1,7)$ y $(-4,3)$.", "Lado $5$: " + R(20)),
         ("B", "Calcula el área del triángulo de vértices $(0,0)$, $(8,0)$ y $(3,6)$.", R(24)),
         ("M", "Calcula el área del cuadrilátero $ABCD$ de la figura, restando al rectángulo que lo contiene las regiones que sobran.\\\\" + F.m(fcua), "Rectángulo $6\\times4=24$ menos dos regiones de $5$: " + R(14)),
         ("M", "Calcula el área del triángulo $(1,2)$, $(5,4)$, $(2,7)$ con la fórmula de Gauss.", "$\\dfrac12|1(4-7)+5(7-2)+2(2-4)|=" + R("9") + "$"),
         ("M", "Calcula el perímetro del triángulo $(0,0)$, $(6,0)$, $(6,8)$.", R(24)),
         ("M", "¿Qué tipo de cuadrilátero es $(0,0)$, $(4,0)$, $(5,3)$, $(1,3)$? Calcula su área.", R("Paralelogramo") + ", área " + R(12)),
         ("M", "Calcula la altura desde $C$ del triángulo $A(0,0)$, $B(6,0)$, $C(2,5)$ y su área.", "Altura $5$, área " + R(15)),
         ("A", "Calcula el área del pentágono $(0,0)$, $(4,0)$, $(5,3)$, $(2,5)$, $(-1,3)$ con la fórmula de Gauss.", "$\\dfrac12|0+12+19+11+0|=" + R(21) + "$"),
         ("A", "El triángulo $(0,0)$, $(6,0)$, $(k,4)$ tiene área $12$. ¿Depende el área de $k$? Explica.", R("No") + ": la base y la altura no cambian."),
         ("A", "Calcula el área del triángulo cuyos vértices son los puntos medios de los lados de $(0,0)$, $(8,0)$, $(4,6)$.", "La cuarta parte de $24$: " + R(6)),
         ("A", "Demuestra con distancias que el cuadrilátero $(1,1)$, $(4,2)$, $(3,5)$, $(0,4)$ es un cuadrado.", "Lados $\\sqrt{10}$ y diagonales $\\sqrt{20}$: " + R("cuadrado") + ".")]
    K.seccion("Perímetro y área de figuras en el plano", S(3), "practica",
              "Elige lados horizontales o verticales como base; si no los hay, encierra la figura en un rectángulo y resta triángulos, o usa la fórmula de Gauss.", L, cols=1, cols_sol=1, hab="Resolver problemas")

    # ================================================================== 4. Circunferencia
    L = [("B", "Escribe la ecuación de la circunferencia de la figura: centro $C$ y radio $4$.\\\\" + F.m(fcir), M("(x-2)^2+(y-1)^2=16")),
         ("B", "Escribe la ecuación de la circunferencia de centro $(0,0)$ y radio $5$.", M("x^2+y^2=25")),
         ("B", "Escribe la ecuación de la circunferencia de centro $(-3,2)$ y radio $6$.", M("(x+3)^2+(y-2)^2=36")),
         ("B", "Indica el centro y el radio de $(x-1)^2+(y+4)^2=9$.", "Centro " + M("(1,-4)") + ", radio " + R(3)),
         ("B", "Indica el centro y el radio de $x^2+(y-5)^2=7$.", "Centro " + M("(0,5)") + ", radio " + M("\\sqrt7")),
         ("M", "La circunferencia de la figura tiene centro $C$ y pasa por $P$. Escribe su ecuación.\\\\" + F.m(fcir2), "$r=5$: " + M("(x+1)^2+(y-1)^2=25")),
         ("M", "Escribe la ecuación de la circunferencia cuyo diámetro tiene extremos $(-1,2)$ y $(5,10)$.", M("(x-2)^2+(y-6)^2=25")),
         ("M", "¿Está el punto $(4,3)$ dentro, sobre o fuera de $(x-1)^2+(y+1)^2=25$?", "$9+16=25$: " + R("sobre") + " la circunferencia."),
         ("M", "¿Está el punto $(0,0)$ dentro o fuera de $(x-3)^2+(y-3)^2=16$?", "$18>16$: " + R("fuera") + "."),
         ("M", "Completa cuadrados y encuentra el centro y el radio de $x^2+y^2-6x+4y-12=0$.", "$(x-3)^2+(y+2)^2=25$: centro " + M("(3,-2)") + ", radio " + R(5)),
         ("A", "Encuentra el centro y el radio de $x^2+y^2+8x-2y+8=0$.", "$(x+4)^2+(y-1)^2=9$: centro " + M("(-4,1)") + ", radio " + R(3)),
         ("A", "¿Representa $x^2+y^2-2x+4y+10=0$ una circunferencia? Explica.", "$(x-1)^2+(y+2)^2=-5$: " + R("no") + "."),
         ("A", "La circunferencia de centro $(2,3)$ es tangente al eje $X$. Escribe su ecuación.", "Radio $3$: " + M("(x-2)^2+(y-3)^2=9")),
         ("A", "Deduce la ecuación de la circunferencia de centro $(h,k)$ y radio $r$ a partir de la distancia entre dos puntos.", "Un punto $(x,y)$ está en ella si su distancia al centro es $r$: " + M("(x-h)^2+(y-k)^2=r^2"))]
    K.seccion("Ecuación de la circunferencia", S(4), "practica",
              "La circunferencia de centro $(h,k)$ y radio $r$ tiene ecuación $(x-h)^2+(y-k)^2=r^2$; si viene desarrollada, completa cuadrados.", L, cols=1, cols_sol=1, hab="Representar")

    # ================================================================== 5. Problemas
    L = [("B", "En un mapa con cuadrícula de $1$ km, la casa está en $(2,1)$ y el colegio en $(5,5)$. ¿A qué distancia en línea recta están?", R(5) + " km"),
         ("B", "Dos amigos están en $(1,3)$ y $(7,9)$ y quieren juntarse a mitad de camino. ¿Dónde se encuentran?", M("(4,6)")),
         ("B", "Una antena en $(0,0)$ alcanza $10$ km. ¿Recibe señal una casa en $(6,7)$?", "$\\sqrt{85}\\approx9{,}2<10$: " + R("sí") + "."),
         ("B", "Un terreno rectangular tiene vértices $(0,0)$, $(40,0)$, $(40,25)$ y $(0,25)$ en metros. ¿Cuántos metros de cerca necesita?", R(130) + " m"),
         ("B", "Un aspersor en $(3,4)$ riega un círculo de radio $2$ m. Escribe la ecuación del borde.", M("(x-3)^2+(y-4)^2=4")),
         ("M", "Un aspersor riega hasta $5$ m desde $(2,2)$. ¿Moja una planta en $(5,6)$? ¿Y otra en $(7,3)$?", "$5$ y $\\sqrt{26}$: la primera " + R("sí") + " (justo en el borde), la segunda " + R("no") + "."),
         ("M", "Tres pueblos están en $A(0,0)$, $B(8,0)$ y $C(0,6)$. ¿Dónde construir un hospital a igual distancia de los tres?", "En el punto medio de $\\overline{BC}$: " + M("(4,3)")),
         ("M", "Un barco va de $(1,2)$ a $(13,7)$ a $13$ km/h. ¿Cuánto demora?", "$13$ km: " + R(1) + " hora"),
         ("M", "Un sismo se registra a $5$ km de una estación en $(0,0)$. ¿Cuál es la ecuación de los puntos posibles del epicentro?", M("x^2+y^2=25")),
         ("M", "Un robot sigue el recorrido $(0,0)\\to(3,4)\\to(3,10)\\to(11,4)$. ¿Cuánto recorrió?", "$5+6+10=" + R(21) + "$"),
         ("A", "Dos antenas en $(0,0)$ y $(10,0)$ tienen alcances $6$ y $8$ km. ¿Se superponen sus zonas? Explica.", "$6+8=14>10$: " + R("sí") + "."),
         ("A", "Un faro en $(4,3)$ ilumina un radio de $5$ km. ¿En qué puntos del eje $X$ (la costa) empieza y termina la zona iluminada?", "$(x-4)^2=16$: " + R("$(0,0)$ y $(8,0)$") + "."),
         ("A", "Un parque triangular tiene vértices $(0,0)$, $(60,0)$ y $(20,45)$ en metros. ¿Cuál es su área?", R("1{.}350") + " m$^2$"),
         ("A", "Una circunferencia pasa por $(0,0)$, $(6,0)$ y $(0,8)$. Encuentra su ecuación.", "El ángulo en el origen es recto: diámetro de $(6,0)$ a $(0,8)$, " + M("(x-3)^2+(y-4)^2=25"))]
    K.seccion("Problemas", S(5), "problema_rutinario",
              "Ubica los datos en el plano, decide si necesitas distancia, punto medio, área o ecuación de la circunferencia, y responde con unidades.", L, cols=1, cols_sol=1, hab="Modelar")

    # ================================================================== Teoría
    K.bloque(S(1), "Distancia entre dos puntos",
             "La distancia entre $P(x_1,y_1)$ y $Q(x_2,y_2)$ es la hipotenusa del triángulo rectángulo de catetos $|x_2-x_1|$ (horizontal) y $|y_2-y_1|$ (vertical). Por Pitágoras se obtiene la fórmula. En una recta horizontal o vertical, basta restar.",
             definicion="d(P,Q)=\\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}",
             ejemplos=[("$A(-1,-2)$ y $B(5,6)$.", "$\\sqrt{36+64}=\\ro{10}$."),
                       ("$(2,-5)$ y $(2,4)$.", "Vertical: $\\ro{9}$.")],
             ilustracion=F.fila([fdis]), n_ej=4, cols=1)
    K.bloque(S(2), "Punto medio de un segmento",
             "El punto medio de $\\overline{AB}$ tiene por coordenadas el promedio de las de $A$ y $B$. Si se conocen un extremo $A$ y el punto medio $M$, el otro extremo es $B=(2x_M-x_1,\\ 2y_M-y_1)$.",
             definicion="M=\\left(\\dfrac{x_1+x_2}{2},\\ \\dfrac{y_1+y_2}{2}\\right)",
             ejemplos=[("$A(2,1)$ y $B(8,5)$.", "$M=\\ro{(5,3)}$."),
                       ("$A(1,4)$ y $M(3,-1)$.", "$B=\\ro{(5,-6)}$.")],
             ilustracion=F.fila([fmed]), n_ej=4, cols=1)
    K.bloque(S(3), "Perímetro y área de figuras en el plano",
             "El perímetro de un polígono es la suma de las distancias entre vértices consecutivos. Para el área conviene usar una base horizontal o vertical; si no la hay, se encierra la figura en un rectángulo y se restan triángulos, o se usa la fórmula de Gauss con los vértices en orden.",
             definicion="A=\\dfrac12\\left|x_1(y_2-y_3)+x_2(y_3-y_1)+x_3(y_1-y_2)\\right|",
             ejemplos=[("$A(1,1)$, $B(6,1)$, $C(3,5)$.", "Base $5$, altura $4$: $\\ro{10}$."),
                       ("$(1,2)$, $(5,4)$, $(2,7)$.", "Gauss: $\\ro{9}$.")],
             ilustracion=F.fila([ftri, fcua]), n_ej=4, cols=1)
    K.bloque(S(4), "Ecuación de la circunferencia",
             "Un punto $(x,y)$ está en la circunferencia de centro $(h,k)$ y radio $r$ si su distancia al centro es $r$. Elevando al cuadrado se obtiene la ecuación ordinaria. Al desarrollarla queda la forma general $x^2+y^2+Dx+Ey+F=0$; para volver a la ordinaria se completan cuadrados. Un punto está dentro, sobre o fuera según su distancia al centro sea menor, igual o mayor que $r$.",
             definicion="(x-h)^2+(y-k)^2=r^2",
             ejemplos=[("Centro $(2,1)$ y radio $4$.", "$\\ro{(x-2)^2+(y-1)^2=16}$."),
                       ("$x^2+y^2-6x+4y-12=0$.", "Centro $\\ro{(3,-2)}$, radio $\\ro{5}$.")],
             observacion=["Esta sección no tenía material de origen: se redactó a partir de la distancia entre dos puntos y queda para revisión docente."],
             ilustracion=F.fila([fcir, fcir2]), n_ej=4, cols=1)
    K.bloque(S(5), "Problemas",
             "Mapas, antenas, aspersores, terrenos y recorridos se modelan en el plano cartesiano. La distancia mide recorridos en línea recta, el punto medio da el lugar equidistante entre dos puntos y la circunferencia describe los puntos a una distancia fija de un centro.",
             definicion="\\text{zona de alcance } r:\\ (x-h)^2+(y-k)^2\\le r^2",
             ejemplos=[("Casa $(2,1)$, colegio $(5,5)$, cuadrícula de $1$ km.", "$\\ro{5}$ km."),
                       ("Antena en $(0,0)$ con alcance $10$; casa en $(6,7)$.", "\\ro{Sí} recibe.")],
             n_ej=4, cols=1)

    # ================================================================== Ítems
    s = S
    K.sm(s(1), "B", "La distancia entre $(1,2)$ y $(4,6)$ es:", "$5$",
         [("$7$", "suma los catetos"), ("$25$", "no saca raíz"), ("$\\sqrt{7}$", "suma sin elevar")], hab="Resolver problemas")
    K.vf(s(1), "B", "La distancia entre dos puntos puede ser negativa.", False, "Es una raíz cuadrada: siempre es mayor o igual a $0$.")
    K.sm(s(1), "A", "El triángulo de vértices $(1,1)$, $(4,5)$ y $(8,2)$ es:", "rectángulo isósceles",
         [("equilátero", "no calcula la hipotenusa"), ("escaleno obtusángulo", "no compara los lados"), ("rectángulo escaleno", "no ve los catetos iguales")], hab="Argumentar")
    K.sm(s(2), "B", "El punto medio de $(-3,5)$ y $(7,-1)$ es:", "$(2,2)$",
         [("$(5,3)$", "resta en lugar de sumar"), ("$(4,4)$", "no divide por $2$"), ("$(10,-6)$", "resta las coordenadas")], hab="Resolver problemas")
    K.sm(s(2), "M", "Si $M(3,-1)$ es punto medio de $\\overline{AB}$ y $A(1,4)$, entonces $B$ es:", "$(5,-6)$",
         [("$(2;\\ 1{,}5)$", "calcula el punto medio de $A$ y $M$"), ("$(4,3)$", "suma $A$ y $M$"), ("$(-1,9)$", "refleja hacia el otro lado")], hab="Resolver problemas")
    K.vf(s(2), "M", "El punto medio entre $(a,b)$ y $(-a,-b)$ es el origen.", True, "El promedio de cada coordenada es $0$.")
    K.sm(s(3), "M", "El área del triángulo $(0,0)$, $(8,0)$, $(3,6)$ es:", "$24$",
         [("$48$", "no divide por $2$"), ("$18$", "usa $3$ como base"), ("$12$", "divide por $4$")], hab="Resolver problemas")
    K.vf(s(3), "A", "Si se mueve el vértice $C$ de un triángulo paralelamente a la base, el área cambia.", False, "La base y la altura se mantienen.")
    K.sm(s(4), "B", "La circunferencia de centro $(-3,2)$ y radio $6$ tiene ecuación:", "$(x+3)^2+(y-2)^2=36$",
         [("$(x-3)^2+(y+2)^2=36$", "cambia los signos del centro"), ("$(x+3)^2+(y-2)^2=6$", "no eleva el radio"), ("$x^2+y^2=36$", "olvida el centro")], hab="Representar")
    K.sm(s(4), "M", "El centro y el radio de $x^2+y^2-6x+4y-12=0$ son:", "$(3,-2)$ y $5$",
         [("$(-3,2)$ y $5$", "toma los signos al revés"), ("$(3,-2)$ y $\\sqrt{12}$", "no completa cuadrados"), ("$(6,-4)$ y $12$", "no divide por $2$")], hab="Resolver problemas")
    K.sm(s(4), "A", "El punto $(0,0)$ respecto de $(x-3)^2+(y-3)^2=16$ está:", "fuera",
         [("dentro", "compara $3<4$ sin calcular"), ("sobre", "aproxima"), ("en el centro", "confunde con el origen")], hab="Argumentar")
    K.vf(s(4), "B", "La ecuación $x^2+y^2=25$ representa una circunferencia de centro $(0,0)$ y radio $5$.", True, "Es la forma ordinaria con $h=k=0$.")
    K.sm(s(5), "M", "Tres pueblos en $(0,0)$, $(8,0)$ y $(0,6)$. El punto a igual distancia de los tres es:", "$(4,3)$",
         [("$(4,0)$", "solo equidista de dos"), ("$\\left(\\dfrac83,2\\right)$", "usa el centro de gravedad"), ("$(0,3)$", "solo equidista de dos")], hab="Modelar")
    K.vf(s(5), "M", "Una casa a $\\sqrt{85}$ km de una antena de $10$ km de alcance recibe señal.", True, "$\\sqrt{85}<\\sqrt{100}$.")
    K.tp(s(4), "B", "Relaciona cada ecuación con su centro.",
         [("$(x-1)^2+(y+4)^2=9$", "$(1,-4)$"), ("$x^2+(y-5)^2=7$", "$(0,5)$"), ("$(x+2)^2+y^2=1$", "$(-2,0)$")], ["$(-1,4)$"])

    ficha = {"numero": 1, "titulo": "Geometría analítica",
             "oa": {"numero": "2", "texto": "Resolver problemas en el plano cartesiano usando la distancia entre dos puntos, el punto medio de un segmento y la ecuación de la circunferencia."},
             "objetivo": "Calcular distancias, puntos medios, perímetros y áreas en el plano cartesiano, escribir e interpretar la ecuación de la circunferencia, y resolver problemas.",
             "indicadores": ["Calculan la distancia entre dos puntos.", "Calculan el punto medio de un segmento.", "Calculan perímetros y áreas de polígonos en el plano.",
                             "Escriben e interpretan la ecuación de la circunferencia.", "Resuelven problemas con coordenadas."],
             "definicion": "La distancia entre $(x_1,y_1)$ y $(x_2,y_2)$ es $\\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}$.",
             "ejemplo": "Entre $A(-1,-2)$ y $B(5,6)$ hay $10$ unidades; su punto medio es $(2,2)$.", "figuras": []}
    K.escribir(ficha)
    F.escribir()
    registrar_catalogo(COD, {"estado": "migrado", "oa_numero": "OA 2", "oa_oficial": ficha["oa"]["texto"],
                             "oa_resumen": "Distancia, punto medio y ecuación de la circunferencia.",
                             "oa_nota": "Borrador: el número y el texto del OA son una redacción provisoria; contrastar con curriculumnacional.cl. La ecuación de la circunferencia se redactó sin material de origen."})


if __name__ == "__main__":
    anal()
