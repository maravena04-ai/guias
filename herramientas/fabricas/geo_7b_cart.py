"""Geometría 7.º básico · Plano cartesiano.

Fuentes: fichas del docente "Puntos y plano cartesiano" (07_plano_cartesiano.tex) y "Vectores" (10_vectores.tex, solo
componentes y traslación de un punto). La distancia con raíz y el punto medio van a 8B/1M; aquí solo se miden segmentos
horizontales y verticales. En el plano con cuadrícula, la figura es el dato (excepción de la regla 5 de docs/GEOMETRIA.md).
Uso (desde la raíz):  python3 herramientas/fabricas/geo_7b_cart.py  y luego  python3 herramientas/figuras_svg.py"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from algebra_2m import Contenido  # noqa: E402
from geo import Figuras, _f  # noqa: E402
from geometria_7b import registrar_catalogo  # noqa: E402
from geo_7b_area import area_poligono, dec  # noqa: E402

COD = "7B-GEO-CART"
S = lambda k: f"{COD}-{k:02d}"  # noqa: E731
R = lambda t: f"\\ro{{{t}}}"  # noqa: E731
CUAD = {1: "I", 2: "II", 3: "III", 4: "IV"}


def cp(p):
    return f"({p[0]},{p[1]})"


def cuadrante(p):
    x, y = p
    if x == 0 and y == 0:
        return "el origen"
    if x == 0:
        return "el eje $Y$"
    if y == 0:
        return "el eje $X$"
    return "el cuadrante " + {(1, 1): "I", (-1, 1): "II", (-1, -1): "III", (1, -1): "IV"}[(x > 0) - (x < 0), (y > 0) - (y < 0)]


def plano(xm, xM, ym, yM, puntos=(), polis=(), vectores=(), scale=0.5, pos=None):
    """puntos: {nombre: (x,y)}; polis: listas de vértices; vectores: (origen, extremo, nombre)."""
    pos = pos or {}
    s = [f"\\begin{{tikzpicture}}[geo, scale={_f(scale)}]", f"  \\plano{{{xm}}}{{{xM}}}{{{ym}}}{{{yM}}}"]
    for p in polis:
        s.append("  \\draw[fig, fill opacity=0.6] " + " -- ".join(f"({x},{y})" for x, y in p) + " -- cycle;")
    for a, b, n in vectores:
        s.append(f"  \\draw[vec] ({a[0]},{a[1]}) -- ({b[0]},{b[1]})" + (f" node[midway, above left, font=\\small] {{$\\vec{{{n}}}$}}" if n else "") + ";")
    for n, (x, y) in dict(puntos).items():
        s.append(f"  \\fill ({x},{y}) circle (3pt) node[{pos.get(n, 'above right')}, inner sep=1.5pt, fill=white, fill opacity=0.8, text opacity=1] {{${n}$}};")
    s.append("\\end{tikzpicture}")
    return "\n".join(s)


def cart():
    K = Contenido(COD, "contenido/geometria/7B/cart", "Plano cartesiano", "Plano cartesiano (OA 13)",
                  "Pares ordenados, cuadrantes, simetrías respecto de los ejes, componentes de un vector y figuras en el plano",
                  "OA 13")
    F = Figuras(COD)

    # ================================================================== 1. Pares ordenados
    L = [("B", "¿Cuál es la primera componente del par $(4,-7)$? ¿Y la segunda?", "Primera " + R("$4$") + " y segunda " + R("$-7$") + "."),
         ("B", "¿Son iguales los pares $(2,5)$ y $(5,2)$?", R("No") + ": en un par ordenado importa el orden."),
         ("B", "Escribe el par ordenado cuya abscisa es $-3$ y cuya ordenada es $6$.", "$" + R("(-3,6)") + "$"),
         ("B", "¿Cuál es la abscisa y cuál la ordenada de $(0,-5)$?", "Abscisa " + R("$0$") + " y ordenada " + R("$-5$") + ".")]
    L += [("M", "Si $(x+2,\\ 5)=(7,\\ y)$, calcula $x$ e $y$.", "$" + R("x=5,\\ y=5") + "$"),
          ("M", "Si $(2x-1,\\ 5)=(7,\\ y+3)$, calcula $x$ e $y$.", "$" + R("x=4,\\ y=2") + "$"),
          ("M", "Si $(3x,\\ y-4)=(12,\\ -1)$, calcula $x$ e $y$.", "$" + R("x=4,\\ y=3") + "$"),
          ("M", "Si $(x-6,\\ 2y)=(-2,\\ 10)$, calcula $x$ e $y$.", "$" + R("x=4,\\ y=5") + "$"),
          ("M", "Escribe todos los pares ordenados distintos que se forman con los números $1$ y $3$, pudiendo repetir.", "$" + R("(1,1),\\ (1,3),\\ (3,1),\\ (3,3)") + "$"),
          ("A", "Si $(2x+y,\\ x-y)=(9,\\ 3)$, calcula $x$ e $y$.", "Sumando: $3x=12$: $" + R("x=4,\\ y=1") + "$"),
          ("A", "¿Para qué valor de $a$ se cumple $(a^2,\\ a+1)=(9,\\ -2)$?", "$a+1=-2\\Rightarrow a=-3$, y $(-3)^2=9$: $" + R("a=-3") + "$"),
          ("A", "¿Existe $x$ tal que $(x,\\ x)=(3,\\ 4)$? Explica.", R("No") + ": $x$ tendría que valer $3$ y $4$ a la vez."),
          ("A", "En batalla naval, ¿por qué se necesitan dos datos para ubicar un barco? ¿Qué pasa si se invierten?", "Uno da la columna y otro la fila; si se invierten, se apunta a " + R("otra casilla") + ".")]
    L.append(("B", "Escribe el par ordenado de abscisa $0$ y ordenada $0$. ¿Cómo se llama ese punto?", "$" + R("(0,0)") + "$, el " + R("origen") + "."))
    L.append(("B", "Si $(x,\\ 4)=(9,\\ y)$, calcula $x$ e $y$.", "$" + R("x=9,\\ y=4") + "$"))
    K.seccion("Pares ordenados", S(1), "practica",
              "Recuerda que en un par ordenado importa el orden: $(a,b)=(c,d)$ solo si $a=c$ y $b=d$.", L, cols=1, cols_sol=1, hab="Representar")

    # ================================================================== 2. Cuadrantes y ejes
    pts = {"A": (3, 2), "B": (-4, 1), "C": (-2, -3), "D": (4, -2), "E": (0, 3), "F": (-3, 0)}
    fp = F.m(plano(-5, 5, -4, 4, pts))
    L = [("B", "Escribe las coordenadas de los puntos $A$, $B$, $C$ y $D$.\\\\" + fp, "$" + R("A(3,2),\\ B(-4,1),\\ C(-2,-3),\\ D(4,-2)") + "$"),
         ("B", "En la figura del ejercicio anterior, ¿en qué cuadrante está cada uno de los puntos $A$, $B$, $C$ y $D$?", R("I, II, III y IV") + ", respectivamente."),
         ("B", "En la misma figura, ¿dónde están $E$ y $F$? Escribe sus coordenadas.", "$E" + R("(0,3)") + "$ sobre el eje $Y$ y $F" + R("(-3,0)") + "$ sobre el eje $X$.")]
    for p in ((-7, 2), (5, -1), (0, -6), (-1, -8)):
        L.append(("B" if p == (-7, 2) else "M", f"¿Dónde está el punto ${cp(p)}$?", R(cuadrante(p)) + "."))
    L += [("M", "¿Qué signos tienen las coordenadas de un punto del cuadrante III?", "Ambas " + R("negativas") + ": $(-,-)$."),
          ("M", "Los puntos $(1,4)$, $(-3,4)$ y $(6,4)$, ¿en qué recta están?", "En la recta horizontal " + R("$y=4$") + "."),
          ("M", "¿Cuál es la ordenada de todos los puntos del eje $X$?", R("$0$") + "."),
          ("A", "¿Para qué valores de $a$ el punto $P(a-2,\\ 5)$ está en el cuadrante II?", "$a-2<0$: " + R("$a<2$") + "."),
          ("A", "¿Para qué valor de $b$ el punto $Q(4,\\ 2b-6)$ está sobre el eje $X$?", "$2b-6=0$: " + R("$b=3$") + "."),
          ("A", "Si $x\\cdot y<0$, ¿en qué cuadrantes puede estar el punto $(x,y)$?", "Las coordenadas tienen signos distintos: " + R("II o IV") + "."),
          ("A", "Si $P(a,b)$ está en el cuadrante II, ¿dónde está $Q(b,a)$?", "$b>0$ y $a<0$: en el " + R("cuadrante IV") + ".")]
    L.append(("B", "¿En qué cuadrante están los puntos con ambas coordenadas positivas?", "En el " + R("cuadrante I") + "."))
    L.append(("M", "Escribe un punto del cuadrante IV cuya abscisa sea el doble del valor absoluto de su ordenada.", "Por ejemplo $" + R("(4,-2)") + "$"))
    K.seccion("Puntos en el plano: cuadrantes y ejes", S(2), "practica",
              "Ubica cada punto: primero la abscisa (horizontal) y después la ordenada (vertical).", L, cols=1, cols_sol=1, hab="Representar")

    # ================================================================== 3. Simetrías
    L = []
    for p, dif in (((3, 2), "B"), ((-4, 1), "B"), ((5, -3), "M"), ((-2, -6), "M")):
        x, y = p
        L.append((dif, f"Escribe los simétricos de $P{cp(p)}$ respecto del eje $X$, del eje $Y$ y del origen.",
                  f"$" + R(f"{cp((x, -y))},\\ {cp((-x, y))},\\ {cp((-x, -y))}") + "$"))
    fs = F.m(plano(-4, 4, -3, 3, {"P": (3, 2)}))
    L += [("B", "Ubica $P$ y dibuja su simétrico respecto del eje $Y$. ¿Cuáles son sus coordenadas?\\\\" + fs, "$P'" + R("(-3,2)") + "$"),
          ("B", "¿Qué coordenada cambia de signo en la simetría respecto del eje $X$?", "La " + R("ordenada") + " ($y$)."),
          ("M", "¿Qué punto es su propio simétrico respecto del eje $X$: $(3,0)$ o $(0,3)$?", "$" + R("(3,0)") + "$: está sobre el eje $X$."),
          ("M", "El simétrico de $A$ respecto del origen es $(-5,2)$. ¿Cuál es $A$?", "$A" + R("(5,-2)") + "$"),
          ("M", "Un punto del cuadrante II se refleja respecto del eje $Y$. ¿En qué cuadrante queda?", "En el " + R("cuadrante I") + "."),
          ("A", "Se refleja $P(2,5)$ respecto del eje $X$ y luego respecto del eje $Y$. ¿Qué punto se obtiene? ¿Qué simetría equivale a las dos?", "$" + R("(-2,-5)") + "$: la simetría respecto del " + R("origen") + "."),
          ("A", "$A(a+1,\\ 4)$ y $B(3,\\ b-2)$ son simétricos respecto del eje $Y$. Calcula $a$ y $b$.", "$a+1=-3$ y $b-2=4$: $" + R("a=-4,\\ b=6") + "$"),
          ("A", "El triángulo $A(1,1)$, $B(4,1)$, $C(1,3)$ se refleja respecto del eje $Y$. Escribe los vértices de la imagen.", "$" + R("A'(-1,1),\\ B'(-4,1),\\ C'(-1,3)") + "$"),
          ("A", "¿Es cierto que un punto y su simétrico respecto del origen están siempre en cuadrantes opuestos? Explica.", R("Sí") + ", si no está en un eje: cambian ambos signos (I con III, II con IV).")]
    L.append(("B", "Escribe el simétrico de $(6,-1)$ respecto del eje $Y$.", "$" + R("(-6,-1)") + "$"))
    L.append(("B", "Escribe el simétrico de $(-2,7)$ respecto del origen.", "$" + R("(2,-7)") + "$"))
    L.append(("M", "¿Qué puntos coinciden con su simétrico respecto del eje $Y$?", "Los del " + R("eje $Y$") + ": $(0,y)$."))
    K.seccion("Simetrías de un punto respecto de los ejes y el origen", S(3), "practica",
              "Respecto del eje $X$ cambia el signo de $y$; respecto del eje $Y$, el de $x$; respecto del origen, ambos.", L, cols=1, cols_sol=1, hab="Representar")

    # ================================================================== 4. Vectores: componentes
    fv = F.m(plano(-1, 6, -1, 5, {"A": (1, 1), "B": (5, 4)}, vectores=[((1, 1), (5, 4), "v")]))
    L = [("B", "Escribe las componentes del vector $\\vec v=\\overrightarrow{AB}$.\\\\" + fv, "$\\vec v=" + R("(4,3)") + "$: $4$ a la derecha y $3$ hacia arriba."),
         ("B", "Calcula las componentes de $\\overrightarrow{AB}$ con $A(2,1)$ y $B(6,4)$.", "$(6-2,\\ 4-1)=" + R("(4,3)") + "$"),
         ("B", "Calcula las componentes de $\\overrightarrow{AB}$ con $A(-1,3)$ y $B(2,-2)$.", "$" + R("(3,-5)") + "$"),
         ("B", "¿Qué movimiento indica el vector $(-2,5)$?", R("$2$ a la izquierda y $5$ hacia arriba") + "."),
         ("M", "Traslada el punto $P(3,-1)$ según el vector $(-4,2)$.", "$P'" + R("(-1,1)") + "$"),
         ("M", "Traslada el punto $P(-2,-3)$ según el vector $(5,4)$.", "$P'" + R("(3,1)") + "$"),
         ("M", "Un punto se trasladó según $(3,-2)$ y quedó en $(1,4)$. ¿Dónde estaba?", "$" + R("(-2,6)") + "$"),
         ("M", "¿Qué vector traslada $A(1,2)$ hasta $A'(-3,7)$?", "$" + R("(-4,5)") + "$"),
         ("M", "Compara $\\overrightarrow{AB}$ y $\\overrightarrow{BA}$ con $A(1,1)$ y $B(4,3)$.", "$" + R("(3,2)") + "$ y $" + R("(-3,-2)") + "$: tienen componentes opuestas."),
         ("A", "El triángulo $A(0,0)$, $B(3,0)$, $C(0,2)$ se traslada según $(2,-1)$. Escribe los vértices de la imagen.", "$" + R("A'(2,-1),\\ B'(5,-1),\\ C'(2,1)") + "$"),
         ("A", "Un punto se traslada según $(2,3)$ y luego según $(-5,1)$. ¿Qué único vector produce el mismo efecto?", "$" + R("(-3,4)") + "$: se suman las componentes."),
         ("A", "$ABCD$ es un paralelogramo con $A(1,1)$, $B(5,1)$ y $D(2,4)$. Usa $\\overrightarrow{AB}$ para hallar $C$.", "$C=D+(4,0)=" + R("(6,4)") + "$"),
         ("A", "Si $\\overrightarrow{PQ}=(0,0)$, ¿qué se puede decir de $P$ y $Q$?", "Son el " + R("mismo punto") + ".")]
    L.append(("B", "Calcula las componentes de $\\overrightarrow{AB}$ con $A(0,0)$ y $B(-3,2)$.", "$" + R("(-3,2)") + "$"))
    L.append(("M", "Traslada $Q(0,5)$ según el vector $(-3,-7)$.", "$Q'" + R("(-3,-2)") + "$"))
    K.seccion("Vectores en el plano: componentes", S(4), "practica",
              "Las componentes de $\\overrightarrow{AB}$ son $(x_B-x_A,\\ y_B-y_A)$; trasladar un punto es sumarle las componentes del vector.", L, cols=1, cols_sol=1, hab="Representar")

    # ================================================================== 5. Figuras en el plano
    rect = [(-2, -1), (3, -1), (3, 2), (-2, 2)]
    tri = [(1, 1), (7, 1), (4, 5)]
    trap = [(-3, -2), (4, -2), (2, 2), (-1, 2)]
    L = [("B", "Calcula el perímetro y el área del rectángulo.\\\\" + F.m(plano(-3, 4, -2, 3, polis=[rect])), "Lados $5$ y $3$: $P=" + R(16) + "$ y $A=" + R(15) + "$ unidades cuadradas."),
         ("B", "Calcula la distancia entre $A(-2,4)$ y $B(5,4)$.", "Igual ordenada: $|5-(-2)|=" + R(7) + "$"),
         ("B", "Calcula la distancia entre $C(3,-1)$ y $D(3,6)$.", "Igual abscisa: $|6-(-1)|=" + R(7) + "$"),
         ("B", "Un cuadrado tiene vértices $(0,0)$, $(4,0)$ y $(4,4)$. ¿Cuál es el cuarto vértice?", "$" + R("(0,4)") + "$"),
         ("M", "Calcula el área del triángulo de vértices $A(1,1)$, $B(7,1)$ y $C(4,5)$.\\\\" + F.m(plano(0, 8, 0, 6, polis=[tri])), "Base $6$ y altura $4$: $A=" + R(dec(area_poligono(tri))) + "$"),
         ("M", "Calcula el área del trapecio de vértices $(-3,-2)$, $(4,-2)$, $(2,2)$ y $(-1,2)$.\\\\" + F.m(plano(-4, 5, -3, 3, polis=[trap])),
          "Bases $7$ y $3$, altura $4$: $A=" + R(dec(area_poligono(trap))) + "$"),
         ("M", "Un rectángulo tiene vértices opuestos $(-1,2)$ y $(5,-2)$. Escribe los otros dos y calcula su área.", "$" + R("(5,2),\\ (-1,-2)") + "$ y $A=6\\cdot4=" + R(24) + "$"),
         ("M", "Calcula el perímetro del rectángulo de vértices $(1,1)$, $(6,1)$, $(6,4)$ y $(1,4)$.", R(16)),
         ("M", "¿Qué figura forman los puntos $(0,0)$, $(3,0)$, $(4,2)$ y $(1,2)$?", "Un " + R("paralelogramo") + ": $\\overrightarrow{AB}=\\overrightarrow{DC}=(3,0)$."),
         ("A", "Los puntos $A(-2,1)$, $B(4,1)$ y $C(4,y)$ forman un triángulo rectángulo de área $15$. Calcula $y$ si $C$ está sobre $B$.", "$\\dfrac{6\\cdot(y-1)}{2}=15\\Rightarrow y=" + R(6) + "$"),
         ("A", "Calcula el área del cuadrilátero $(0,0)$, $(6,0)$, $(6,3)$, $(2,5)$ descomponiéndolo en un rectángulo y un triángulo, o completando.", "$" + R(dec(area_poligono([(0, 0), (6, 0), (6, 3), (2, 5)]))) + "$ unidades cuadradas"),
         ("A", "El cuadrado $(1,1)$, $(3,1)$, $(3,3)$, $(1,3)$ se refleja respecto del eje $Y$. ¿Cambian su perímetro y su área?", R("No") + ": la simetría conserva las medidas ($P=8$, $A=4$)."),
         ("A", "Un punto del eje $X$ está a $5$ unidades de $(2,0)$. ¿Qué puntos pueden ser?", "$" + R("(7,0)") + "$ o $" + R("(-3,0)") + "$")]
    L.append(("B", "Calcula la distancia entre $(-4,0)$ y $(2,0)$.", R(6)))
    L.append(("M", "Un cuadrado tiene vértices $(-1,-1)$ y $(3,-1)$ consecutivos, y está sobre ellos. Escribe los otros dos vértices y calcula su área.", "$" + R("(3,3),\\ (-1,3)") + "$ y $A=" + R(16) + "$"))
    K.seccion("Figuras en el plano cartesiano", S(5), "practica",
              "Usa la cuadrícula: en segmentos horizontales resta las abscisas y en los verticales, las ordenadas.", L, cols=1, cols_sol=1, hab="Resolver problemas")

    # ================================================================== 6. Problemas
    mapa = {"C": (2, 3), "P": (-3, 2), "E": (-2, -2), "H": (4, -1)}
    fm = F.m(plano(-4, 5, -3, 4, mapa))
    L = [("B", "En el mapa, cada unidad es una cuadra. $C$ es el colegio, $P$ la plaza, $E$ el estadio y $H$ el hospital. Escribe sus coordenadas.\\\\" + fm,
          "$" + R("C(2,3),\\ P(-3,2),\\ E(-2,-2),\\ H(4,-1)") + "$"),
         ("B", "En el mapa anterior, ¿qué lugar está en el cuadrante III?", "El " + R("estadio") + "."),
         ("B", "Un barco está en $(4,-3)$ en batalla naval. ¿Qué disparo lo acierta: $(-3,4)$ o $(4,-3)$?", "$" + R("(4,-3)") + "$"),
         ("B", "Una hormiga parte del origen, camina $3$ a la izquierda y $5$ hacia arriba. ¿Dónde queda?", "$" + R("(-3,5)") + "$"),
         ("M", "En el mapa, ¿cuántas cuadras separan el colegio de la plaza si se camina solo en horizontal y vertical?", "$5+1=" + R(6) + "$ cuadras"),
         ("M", "Un robot está en $(1,2)$ y recibe las órdenes $(3,0)$, $(0,-4)$ y $(-2,1)$. ¿Dónde termina?", "$" + R("(2,-1)") + "$"),
         ("M", "Un dron vuela de $(-2,3)$ a $(5,3)$ y luego a $(5,-1)$. ¿Cuántas unidades recorre?", "$7+4=" + R(11) + "$"),
         ("M", "¿Qué vector lleva al robot desde el colegio $C(2,3)$ al hospital $H(4,-1)$?", "$" + R("(2,-4)") + "$"),
         ("A", "Un terreno rectangular tiene esquinas en $(-3,-1)$ y $(5,4)$, en metros. ¿Cuántos metros de cerca y cuántos m$^2$ de pasto necesita?", "Lados $8$ y $5$: " + R("$26$ m") + " y " + R("$40$ m$^2$") + "."),
         ("A", "Tres vértices de un rectángulo son $(1,-2)$, $(1,3)$ y $(6,3)$. Halla el cuarto vértice y el vector que traslada el primero al cuarto.", "$" + R("(6,-2)") + "$ y $" + R("(5,0)") + "$"),
         ("A", "Una figura se refleja respecto del eje $X$ y luego se traslada según $(0,4)$. El punto $(2,3)$, ¿dónde queda?", "$(2,-3)\\to" + R("(2,1)") + "$"),
         ("A", "Se quiere poner un kiosco sobre la recta $y=-1$, a igual distancia horizontal del estadio $E$ y del hospital $H$. ¿Dónde va?", "A $3$ de las abscisas $-2$ y $4$: $" + R("(1,-1)") + "$")]
    L.append(("B", "Un ascensor sube del piso $-2$ al piso $5$. Si cada piso es una unidad en el eje $Y$, ¿cuántas unidades sube?", "$5-(-2)=" + R(7) + "$"))
    L.append(("M", "Un buzo está a $-12$ m y sube $5$ m, luego baja $8$ m. Si el eje $Y$ marca la profundidad, ¿en qué ordenada queda?", "$-12+5-8=" + R(-15) + "$"))
    L.append(("M", "En el mapa, ¿qué vector lleva desde la plaza $P$ al estadio $E$?", "$" + R("(1,-4)") + "$"))
    K.seccion("Problemas", S(6), "problema_rutinario",
              "Modela la situación con coordenadas y resuelve.", L, cols=1, cols_sol=1, hab="Modelar")

    # ================================================================== Teoría
    K.bloque(S(1), "Pares ordenados",
             "Un \\textbf{par ordenado} $(a,b)$ es una pareja de números en la que importa el orden: $a$ es la primera componente y $b$ la segunda. Por eso, en general, $(a,b)\\neq(b,a)$.",
             definicion="(a,b)=(c,d)\\ \\Leftrightarrow\\ a=c\\ \\text{y}\\ b=d",
             ejemplos=[("$(2x-1,\\ 5)=(7,\\ y+3)$.", "$x=\\ro{4}$ e $y=\\ro{2}$."),
                       ("¿$(2,5)=(5,2)$?", "\\ro{No}.")],
             n_ej=4, cols=1)
    K.bloque(S(2), "Puntos en el plano: cuadrantes y ejes",
             "El plano cartesiano está formado por dos rectas numéricas perpendiculares: el \\textbf{eje $X$} (abscisas, horizontal) y el \\textbf{eje $Y$} (ordenadas, vertical), que se cortan en el \\textbf{origen} $O(0,0)$. Cada punto tiene coordenadas $(x,y)$. Los ejes dividen el plano en cuatro \\textbf{cuadrantes}, numerados en sentido antihorario desde el superior derecho. Los puntos sobre los ejes no pertenecen a ningún cuadrante.",
             definicion="\\text{I}:(+,+)\\quad\\text{II}:(-,+)\\quad\\text{III}:(-,-)\\quad\\text{IV}:(+,-)",
             ejemplos=[("$P(-3,2)$.", "$3$ a la izquierda y $2$ arriba: cuadrante \\ro{II}."),
                       ("$R(0,-6)$.", "Sobre el \\ro{eje $Y$}.")],
             observacion=["Primero el eje horizontal ($x$) y después el vertical ($y$): $(-3,2)$ y $(2,-3)$ son puntos distintos."],
             ilustracion=F.fila([plano(-5, 5, -4, 4, pts)]), n_ej=4, cols=1)
    K.bloque(S(3), "Simetrías de un punto",
             "Al reflejar un punto respecto de un eje, se cambia el signo de la coordenada perpendicular a ese eje. Respecto del origen se cambian ambos signos.",
             definicion="\\text{eje }X:\\ (x,-y)\\qquad\\text{eje }Y:\\ (-x,y)\\qquad\\text{origen}:\\ (-x,-y)",
             ejemplos=[("Simétricos de $P(3,2)$.", "$\\ro{(3,-2)}$, $\\ro{(-3,2)}$ y $\\ro{(-3,-2)}$."),
                       ("Simétrico de $(-4,1)$ respecto del origen.", "$\\ro{(4,-1)}$.")],
             n_ej=4, cols=1)
    K.bloque(S(4), "Vectores en el plano: componentes",
             "Un \\textbf{vector} $\\overrightarrow{AB}$ indica un desplazamiento desde $A$ hasta $B$. Sus \\textbf{componentes} dicen cuánto se avanza en horizontal y en vertical. Trasladar un punto según un vector es sumarle sus componentes.",
             definicion="\\overrightarrow{AB}=(x_B-x_A,\\ y_B-y_A)\\qquad P(x,y)\\to P'(x+a,\\ y+b)",
             ejemplos=[("$A(1,1)$ y $B(5,4)$.", "$\\overrightarrow{AB}=\\ro{(4,3)}$."),
                       ("$P(3,-1)$ trasladado según $(-4,2)$.", "$P'\\ro{(-1,1)}$.")],
             ilustracion=F.fila([plano(-1, 6, -1, 5, {"A": (1, 1), "B": (5, 4)}, vectores=[((1, 1), (5, 4), "v")])]), n_ej=4, cols=1)
    K.bloque(S(5), "Figuras en el plano cartesiano",
             "Si dos puntos tienen la misma ordenada, su distancia es la diferencia de las abscisas; si tienen la misma abscisa, es la diferencia de las ordenadas. Con eso se calculan lados, perímetros y áreas de figuras en el plano.",
             definicion="d=|x_2-x_1|\\ \\text{(horizontal)}\\qquad d=|y_2-y_1|\\ \\text{(vertical)}",
             ejemplos=[("$A(-2,4)$ y $B(5,4)$.", "$d=\\ro{7}$."),
                       ("Triángulo $(1,1)$, $(7,1)$, $(4,5)$.", "$A=\\ro{12}$.")],
             n_ej=4, cols=1)
    K.bloque(S(6), "Problemas",
             "En los problemas con mapas, robots o batalla naval, cada lugar es un punto con coordenadas y cada movimiento es un vector.",
             definicion="\\text{lugar}\\to(x,y)\\qquad\\text{movimiento}\\to(a,b)",
             ejemplos=[("Robot en $(1,2)$ con órdenes $(3,0)$, $(0,-4)$, $(-2,1)$.", "Termina en $\\ro{(2,-1)}$."),
                       ("Terreno con esquinas $(-3,-1)$ y $(5,4)$.", "$\\ro{40}$ m$^2$.")],
             n_ej=4, cols=1)

    # ================================================================== Ítems
    s = S
    K.sm(s(1), "B", "Si $(x+2,\\ 5)=(7,\\ y)$, entonces:", "$x=5$ e $y=5$",
         [("$x=9$ e $y=5$", "suma en vez de restar"), ("$x=7$ e $y=5$", "olvida el $+2$"), ("$x=5$ e $y=7$", "cruza las componentes")], hab="Resolver problemas")
    K.vf(s(1), "B", "$(2,5)=(5,2)$.", False, "En un par ordenado importa el orden.")
    K.sm(s(2), "B", "El punto $(-3,-5)$ está en el cuadrante:", "III",
         [("I", "ignora los signos"), ("II", "solo mira la abscisa"), ("IV", "solo mira la ordenada")], hab="Representar")
    K.sm(s(2), "M", "El punto $(0,-6)$ está:", "sobre el eje $Y$",
         [("sobre el eje $X$", "confunde los ejes"), ("en el cuadrante IV", "ignora el $0$"), ("en el cuadrante III", "ignora el $0$ y supone negativos")], hab="Representar")
    K.sm(s(2), "A", "¿Para qué valores de $a$ el punto $(a-2,\\ 5)$ está en el cuadrante II?", "$a<2$",
         [("$a>2$", "invierte la desigualdad"), ("$a=2$", "lo pone sobre el eje"), ("$a<-2$", "cambia el signo del $2$")], hab="Resolver problemas")
    K.vf(s(2), "M", "Los puntos sobre los ejes no pertenecen a ningún cuadrante.", True, "Los cuadrantes no incluyen los ejes.")
    K.sm(s(3), "B", "El simétrico de $(3,2)$ respecto del eje $X$ es:", "$(3,-2)$",
         [("$(-3,2)$", "refleja respecto del eje $Y$"), ("$(-3,-2)$", "refleja respecto del origen"), ("$(2,3)$", "intercambia las coordenadas")], hab="Representar")
    K.sm(s(3), "M", "El simétrico de $A$ respecto del origen es $(-5,2)$. Entonces $A$ es:", "$(5,-2)$",
         [("$(-5,-2)$", "cambia solo $y$"), ("$(5,2)$", "cambia solo $x$"), ("$(2,-5)$", "intercambia")], hab="Representar")
    K.vf(s(3), "M", "Reflejar respecto del eje $X$ y luego del eje $Y$ equivale a reflejar respecto del origen.", True, "Se cambian ambos signos.")
    K.sm(s(4), "B", "Las componentes de $\\overrightarrow{AB}$ con $A(2,1)$ y $B(6,4)$ son:", "$(4,3)$",
         [("$(-4,-3)$", "resta al revés"), ("$(8,5)$", "suma"), ("$(3,4)$", "intercambia")], hab="Representar")
    K.sm(s(4), "M", "$P(3,-1)$ trasladado según $(-4,2)$ queda en:", "$(-1,1)$",
         [("$(7,-3)$", "resta el vector"), ("$(-1,-3)$", "resta la segunda componente"), ("$(-12,-2)$", "multiplica")], hab="Representar")
    K.sm(s(4), "A", "Un punto se trasladó según $(3,-2)$ y quedó en $(1,4)$. Estaba en:", "$(-2,6)$",
         [("$(4,2)$", "suma en vez de restar"), ("$(-2,2)$", "resta solo la primera"), ("$(2,-6)$", "cambia los signos")], hab="Resolver problemas")
    K.vf(s(4), "B", "$\\overrightarrow{AB}$ y $\\overrightarrow{BA}$ tienen componentes opuestas.", True, "Se restan en orden inverso.")
    K.sm(s(5), "B", "La distancia entre $(-2,4)$ y $(5,4)$ es:", "$7$",
         [("$3$", "resta sin considerar el signo"), ("$8$", "suma las ordenadas"), ("$0$", "compara las ordenadas")], hab="Resolver problemas")
    K.sm(s(5), "M", "El área del triángulo $(1,1)$, $(7,1)$, $(4,5)$ es:", "$12$",
         [("$24$", "no divide por $2$"), ("$10$", "suma base y altura"), ("$15$", "usa $5$ como altura")], hab="Resolver problemas")
    K.vf(s(5), "M", "Un rectángulo de vértices opuestos $(-1,2)$ y $(5,-2)$ tiene área $24$.", True, "Lados $6$ y $4$.")
    K.sm(s(6), "M", "Un robot en $(1,2)$ recibe las órdenes $(3,0)$, $(0,-4)$ y $(-2,1)$. Termina en:", "$(2,-1)$",
         [("$(6,-1)$", "suma $+2$ en vez de $-2$"), ("$(2,7)$", "suma $+4$ en vez de $-4$"), ("$(0,0)$", "no parte de $(1,2)$")], hab="Modelar")
    K.sm(s(6), "A", "Un terreno tiene esquinas opuestas en $(-3,-1)$ y $(5,4)$, en metros. Su área es:", "$40$ m$^2$",
         [("$26$ m$^2$", "calcula el perímetro"), ("$10$ m$^2$", "calcula $5-3$ en vez de $5-(-3)$"), ("$13$ m$^2$", "suma los lados")], hab="Modelar")
    K.vf(s(6), "B", "Para ubicar un punto en el plano se necesitan dos datos.", True, "La abscisa y la ordenada.")
    K.tp(s(2), "B", "Relaciona cada punto con su ubicación.",
         [("$(3,2)$", "cuadrante I"), ("$(-4,1)$", "cuadrante II"), ("$(-2,-3)$", "cuadrante III"), ("$(0,5)$", "eje $Y$")], ["eje $X$"])
    K.tp(s(3), "M", "Relaciona cada simetría de $P(4,-1)$ con su imagen.",
         [("eje $X$", "$(4,1)$"), ("eje $Y$", "$(-4,-1)$"), ("origen", "$(-4,1)$")], ["$(-1,4)$"])

    ficha = {"numero": 6, "titulo": "Plano cartesiano",
             "oa": {"numero": "13", "texto": "Identificar puntos en el plano cartesiano usando pares ordenados y vectores de forma concreta y pictórica."},
             "objetivo": "Ubicar puntos en el plano cartesiano, reconocer cuadrantes y simetrías, usar las componentes de un vector y calcular medidas de figuras en el plano.",
             "indicadores": ["Reconocen pares ordenados y sus componentes.", "Ubican puntos e identifican su cuadrante.",
                             "Determinan simétricos de un punto respecto de los ejes y del origen.", "Calculan las componentes de un vector y trasladan puntos.",
                             "Calculan perímetros y áreas de figuras en el plano.", "Modelan situaciones con coordenadas."],
             "definicion": "El \\textbf{plano cartesiano} está formado por dos ejes perpendiculares; cada punto queda determinado por un \\textbf{par ordenado} $(x,y)$.",
             "ejemplo": "El punto $(-3,2)$ está $3$ unidades a la izquierda y $2$ hacia arriba del origen, en el cuadrante II.", "figuras": []}
    K.escribir(ficha)
    F.escribir()
    registrar_catalogo(COD, {"estado": "migrado", "oa_numero": "OA 13",
                             "oa_oficial": "Identificar puntos en el plano cartesiano usando pares ordenados y vectores de forma concreta y pictórica.",
                             "oa_resumen": "Puntos, pares ordenados y vectores en el plano cartesiano.",
                             "oa_nota": "Borrador: OA asociado por similitud con las Bases Curriculares de 7° básico; falta contrastarlo con curriculumnacional.cl."})


if __name__ == "__main__":
    cart()
