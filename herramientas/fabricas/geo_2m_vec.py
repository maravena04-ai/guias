"""Geometría 2.º medio · Vectores: operaciones y combinación lineal.

Fuente: ficha del docente "Vectores" (10_vectores.tex). En el plano cartesiano la figura es el dato: los vectores se
leen en la cuadrícula. Fuera de ella, las figuras llevan solo nombres y las medidas van en el enunciado. La
composición con razones trigonométricas queda para cuando exista 2M-GEO-TRIG.
Uso (desde la raíz):  python3 herramientas/fabricas/geo_2m_vec.py  y luego  python3 herramientas/figuras_svg.py"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from algebra_2m import Contenido  # noqa: E402
from geo import Figuras, _f  # noqa: E402
from geometria_7b import registrar_catalogo  # noqa: E402

COD = "2M-GEO-VEC"
S = lambda k: f"{COD}-{k:02d}"  # noqa: E731
R = lambda t: f"\\ro{{{t}}}"  # noqa: E731
M = lambda t: "$" + R(t) + "$"  # noqa: E731
V = lambda n: f"\\vec {n}"  # noqa: E731
COL = {"a": "azul", "r": "rojo!80!black", "v": "verde!50!black", "n": "naranjo!90!black"}


def vplano(xm, xM, ym, yM, vecs, puntos=None, scale=0.5, malla=True):
    """vecs: (origen, extremo, nombre, color, pos); color: a/r/v/n; nombre sin flecha (se agrega)."""
    s = [f"\\begin{{tikzpicture}}[geo, scale={_f(scale)}]"]
    if malla:
        s.append(f"  \\plano{{{xm}}}{{{xM}}}{{{ym}}}{{{yM}}}")
    for o, e, n, c, pos in vecs:
        lab = f" node[midway, {pos}, font=\\small, inner sep=1.5pt, fill=white, fill opacity=0.8, text opacity=1] {{${n}$}}" if n else ""
        s.append(f"  \\draw[vec, color={COL[c]}] ({_f(o[0])},{_f(o[1])}) -- ({_f(e[0])},{_f(e[1])}){lab};")
    for n, (x, y, pos) in (puntos or {}).items():
        s.append(f"  \\fill ({_f(x)},{_f(y)}) circle (2.5pt) node[{pos}, inner sep=1.5pt, font=\\small] {{${n}$}};")
    s.append("\\end{tikzpicture}")
    return "\n".join(s)


def desplazamientos(scale=0.5):
    """Cuatro desplazamientos de 3 unidades en distintas direcciones, sobre una malla sin ejes."""
    return ("\\begin{tikzpicture}[geo, scale=" + _f(scale) + "]\n"
            "  \\draw[black!15, very thin] (-0.4,-0.4) grid (12.4,3.4);\n"
            "  \\draw[vec] (2,0) -- (2,3); \\draw[vec] (2,0) -- (5,0); \\draw[vec] (8,3) -- (8,0); \\draw[vec] (10,0) -- (12.1,2.1);\n"
            "\\end{tikzpicture}")


def elementos_vector(scale=0.8):
    return ("\\begin{tikzpicture}[geo, scale=" + _f(scale) + "]\n"
            "  \\draw[aux] (-0.8,-0.4) -- (5,2.5) node[right, font=\\footnotesize] {dirección};\n"
            "  \\draw[vec, very thick] (0,0) -- (4,2);\n"
            "  \\fill (0,0) circle (2pt) node[below left] {$A$}; \\node[above] at (4,2) {$B$};\n"
            "  \\draw[decorate, decoration={brace, amplitude=5pt, mirror}] (0.25,-0.35) -- (4.25,1.65) node[midway, below right=3pt, font=\\footnotesize] {módulo};\n"
            "  \\node[above left] at (2,1) {$\\vec v=\\overrightarrow{AB}$};\n"
            "\\end{tikzpicture}")


def vec():
    K = Contenido(COD, "contenido/geometria/2M/vec", "Vectores", "Vectores (OA 9)",
                  "Magnitudes vectoriales, componentes y módulo, adición, sustracción, producto por escalar, vector unitario y combinación lineal",
                  "OA 9")
    F = Figuras(COD)
    fdes = desplazamientos()
    fcomp = vplano(-1, 9, -3, 5, [((0, 0), (3, 4), "\\vec a", "a", "left"), ((1, -2), (5, -2), "\\vec b", "r", "below"),
                                 ((5, 4), (3, 2), "\\vec c", "v", "above left"), ((7, -3), (9, 1), "\\vec d", "n", "right")])
    fsum = vplano(-1, 7, -1, 5, [((0, 0), (2, 3), "\\vec u", "a", "left"), ((2, 3), (6, 2), "\\vec v", "r", "above"),
                                ((0, 0), (6, 2), "\\vec u+\\vec v", "v", "below right")])
    fres = vplano(-1, 7, -1, 5, [((0, 0), (2, 4), "\\vec u", "a", "left"), ((0, 0), (5, 1), "\\vec v", "r", "below"),
                                ((5, 1), (2, 4), "\\vec u-\\vec v", "v", "above right")])
    fesc = vplano(-1, 9, -3, 5, [((0, 0), (2, 1), "\\vec v", "a", "above left"), ((3, 0), (9, 3), "3\\vec v", "r", "above left"),
                                ((2, 4), (-2, 2), "-2\\vec v", "v", "above")])
    fcl = vplano(-1, 8, -1, 6, [((0, 0), (1, 2), "\\vec u", "a", "left"), ((0, 0), (2, 1), "\\vec v", "r", "below"),
                               ((0, 0), (5, 4), "\\vec w", "v", "above left")], scale=0.5)
    ffuer = vplano(-3, 6, -1, 7, [((0, 0), (5, 2), "\\vec F_1", "a", "below right"), ((0, 0), (-1, 4), "\\vec F_2", "r", "left")])

    # ================================================================== 1. Magnitudes
    L = []
    for mag, sol, d in (("la temperatura de una sala", "escalar", "B"), ("la velocidad de un avión hacia el sur", "vectorial", "B"),
                        ("la masa de una mochila", "escalar", "B"), ("la fuerza con que se empuja una puerta", "vectorial", "B"),
                        ("el área de una cancha", "escalar", "B"), ("el desplazamiento de un barco", "vectorial", "M")):
        L.append((d, f"¿Es escalar o vectorial {mag}?", R(sol) + "."))
    L += [("M", "Los cuatro desplazamientos de la figura miden $3$ unidades. ¿Son el mismo vector? Explica.\\\\" + F.m(fdes), R("No") + ": tienen distinta dirección o sentido."),
          ("M", "¿Qué información le falta a «camina $3$ cuadras» para ser un vector?", "La " + R("dirección y el sentido") + "."),
          ("M", "¿Cuáles son las tres características de un vector no nulo?", R("Módulo, dirección y sentido") + "."),
          ("M", "¿Qué diferencia hay entre rapidez y velocidad?", "La rapidez es " + R("escalar") + "; la velocidad es " + R("vectorial") + "."),
          ("A", "Ana camina $3$ km al norte y luego $4$ km al este. ¿Cuánto caminó y a qué distancia quedó del inicio?", "Caminó " + R(7) + " km y quedó a " + R(5) + " km."),
          ("A", "Dos personas caminan $3$ km cada una desde el mismo punto. ¿Entre qué valores está la distancia final entre ellas?", "Entre " + R(0) + " y " + R(6) + " km."),
          ("A", "¿Puede la suma de dos desplazamientos de $5$ m ser un desplazamiento de $0$ m? Explica.", R("Sí") + ", si tienen la misma dirección y sentidos contrarios."),
          ("A", "¿Es vectorial el peso de un objeto? Explica.", R("Sí") + ": es una fuerza dirigida hacia el centro de la Tierra.")]
    K.seccion("Magnitudes escalares y vectoriales", S(1), "practica",
              "Una magnitud escalar se da con un número y su unidad; una vectorial necesita además dirección y sentido.", L, cols=1, cols_sol=1, hab="Representar")

    # ================================================================== 2. Componentes y módulo
    L = [("B", "Escribe las componentes de $\\vec a$ y de $\\vec b$.\\\\" + F.m(fcomp), "$\\vec a=" + R("(3,4)") + "$ y $\\vec b=" + R("(4,0)") + "$"),
         ("B", "Escribe las componentes de $\\vec c$ y de $\\vec d$ de la figura del ejercicio anterior.", "$\\vec c=" + R("(-2,-2)") + "$ y $\\vec d=" + R("(2,4)") + "$")]
    for v, m, d in (("(3,4)", "5", "B"), ("(-6,8)", "10", "B"), ("(5,-12)", "13", "B")):
        L.append((d, f"Calcula el módulo de $\\vec v={v}$.", M(m)))
    L += [("M", "Calcula las componentes y el módulo de $\\overrightarrow{AB}$ con $A(1,2)$ y $B(4,6)$.", "$" + R("(3,4)") + "$, módulo " + R(5)),
          ("M", "Si $\\overrightarrow{AB}=(5,-2)$ y $A(-1,3)$, ¿cuáles son las coordenadas de $B$?", "$B" + R("(4,1)") + "$"),
          ("M", "Si $\\overrightarrow{AB}=(2,-3)$, ¿cuáles son las componentes de $\\overrightarrow{BA}$?", "$" + R("(-2,3)") + "$"),
          ("M", "¿Son iguales los vectores $\\overrightarrow{AB}$ y $\\overrightarrow{CD}$ con $A(0,1)$, $B(3,5)$, $C(2,-1)$ y $D(5,3)$?", R("Sí") + ": ambos son $(3,4)$."),
          ("M", "Calcula el módulo de $\\vec d$ de la figura.", "$\\sqrt{20}=" + R("2\\sqrt5") + "$"),
          ("A", "¿Para qué valores de $k$ el vector $(k,4)$ tiene módulo $5$?", "$k=" + R("\\pm3") + "$"),
          ("A", "$ABCD$ es un paralelogramo con $A(1,1)$, $B(5,2)$ y $C(6,5)$. Usa vectores para hallar $D$.", "$\\overrightarrow{AD}=\\overrightarrow{BC}=(1,3)$: $D" + R("(2,4)") + "$"),
          ("A", "Calcula el perímetro del triángulo de vértices $A(0,0)$, $B(3,4)$ y $C(3,0)$ usando módulos de vectores.", "$5+4+3=" + R(12) + "$"),
          ("A", "¿Puede un vector tener módulo negativo? ¿Cuándo tiene módulo $0$?", R("No") + "; solo el " + R("vector nulo") + " tiene módulo $0$.")]
    K.seccion("Vector, componentes y módulo", S(2), "practica",
              "Las componentes de $\\overrightarrow{AB}$ son «extremo menos origen» y el módulo de $(a,b)$ es $\\sqrt{a^2+b^2}$.", L, cols=1, cols_sol=1, hab="Representar")

    # ================================================================== 3. Adición
    L = [("B", "Escribe las componentes de $\\vec u$, $\\vec v$ y $\\vec u+\\vec v$. Comprueba que se suman componente a componente.\\\\" + F.m(fsum), "$" + R("(2,3)+(4,-1)=(6,2)") + "$")]
    for u, v, w, d in (("(2,3)", "(4,-1)", "(6,2)", "B"), ("(-5,2)", "(3,6)", "(-2,8)", "B"), ("(0,-4)", "(-7,1)", "(-7,-3)", "B"), ("(1,1)", "(-1,-1)", "(0,0)", "B")):
        L.append((d, f"Calcula $\\vec u+\\vec v$ con $\\vec u={u}$ y $\\vec v={v}$.", M(w)))
    L += [("M", "Calcula $\\vec u+\\vec v+\\vec w$ con $\\vec u=(1,-2)$, $\\vec v=(3,5)$ y $\\vec w=(-6,0)$.", M("(-2,3)")),
          ("M", "Si $\\overrightarrow{AB}=(2,5)$ y $\\overrightarrow{BC}=(4,-1)$, ¿cuánto es $\\overrightarrow{AC}$?", M("(6,4)")),
          ("M", "Halla $\\vec x$ tal que $(3,-1)+\\vec x=(1,4)$.", M("(-2,5)")),
          ("M", "Explica la regla del triángulo para sumar dos vectores.", "Se pone el " + R("origen del segundo en el extremo del primero") + "; la suma va del origen del primero al extremo del segundo."),
          ("M", "Con $\\vec u=(3,0)$ y $\\vec v=(0,4)$, compara $|\\vec u+\\vec v|$ con $|\\vec u|+|\\vec v|$.", R("$5$ y $7$") + ": el módulo de la suma es menor."),
          ("A", "¿Cuándo se cumple $|\\vec u+\\vec v|=|\\vec u|+|\\vec v|$?", "Cuando tienen " + R("igual dirección y sentido") + "."),
          ("A", "Demuestra con componentes que $\\vec u+\\vec v=\\vec v+\\vec u$.", "$(a+c,\\ b+d)=(c+a,\\ d+b)$: la suma de números " + R("es conmutativa") + "."),
          ("A", "Un bote avanza con velocidad $(0,6)$ km/h y el río lo arrastra con $(8,0)$ km/h. ¿Cuál es su velocidad real y su rapidez?", "$" + R("(8,6)") + "$ y " + R(10) + " km/h"),
          ("A", "Calcula $\\overrightarrow{AB}+\\overrightarrow{BC}+\\overrightarrow{CA}$ para cualquier triángulo $ABC$.", "El " + R("vector nulo") + ": se vuelve al punto de partida.")]
    K.seccion("Adición de vectores", S(3), "practica",
              "Suma componente a componente: $(a,b)+(c,d)=(a+c,\\ b+d)$; gráficamente, usa la regla del triángulo o del paralelogramo.", L, cols=1, cols_sol=1, hab="Representar")

    # ================================================================== 4. Sustracción
    L = [("B", "Escribe las componentes de $\\vec u$, $\\vec v$ y $\\vec u-\\vec v$.\\\\" + F.m(fres), "$" + R("(2,4)-(5,1)=(-3,3)") + "$")]
    for u, v, w, d in (("(7,3)", "(2,5)", "(5,-2)", "B"), ("(-1,4)", "(3,-2)", "(-4,6)", "B"), ("(0,0)", "(6,-1)", "(-6,1)", "B"), ("(4,4)", "(4,4)", "(0,0)", "B")):
        L.append((d, f"Calcula $\\vec u-\\vec v$ con $\\vec u={u}$ y $\\vec v={v}$.", M(w)))
    L += [("M", "Si $\\vec a$ y $\\vec b$ son los vectores posición de $A(2,1)$ y $B(7,-3)$, calcula $\\vec b-\\vec a$. ¿Qué vector es?", "$" + R("(5,-4)") + "=\\overrightarrow{AB}$"),
          ("M", "Calcula $\\vec v-\\vec u$ con $\\vec u=(2,4)$ y $\\vec v=(5,1)$. ¿Qué relación tiene con $\\vec u-\\vec v$?", "$" + R("(3,-3)") + "$: es su " + R("opuesto") + "."),
          ("M", "Halla $\\vec x$ tal que $\\vec x-(2,-3)=(1,1)$.", M("(3,-2)")),
          ("M", "Calcula la distancia entre $A(1,5)$ y $B(4,1)$ como $|\\vec b-\\vec a|$.", "$|(3,-4)|=" + R(5) + "$"),
          ("M", "¿Es la resta de vectores conmutativa? Da un ejemplo.", R("No") + ": $\\vec u-\\vec v=-(\\vec v-\\vec u)$."),
          ("A", "En el paralelogramo de lados $\\vec u$ y $\\vec v$, ¿qué vectores son las diagonales?", R("$\\vec u+\\vec v$ y $\\vec u-\\vec v$") + "."),
          ("A", "Con $\\vec u=(3,1)$ y $\\vec v=(-1,3)$, calcula $|\\vec u+\\vec v|$ y $|\\vec u-\\vec v|$. ¿Qué tipo de paralelogramo forman?", "Ambos miden $\\sqrt{20}$: es un " + R("cuadrado") + "."),
          ("A", "Si $\\vec u-\\vec v=\\vec 0$, ¿qué puedes concluir?", "Que $\\vec u=\\vec v$: son " + R("iguales") + "."),
          ("A", "Expresa $\\overrightarrow{BC}$ con los vectores posición $\\vec b$ y $\\vec c$, y calcúlalo con $B(-2,3)$ y $C(4,-5)$.", "$\\vec c-\\vec b=" + R("(6,-8)") + "$, módulo $10$")]
    K.seccion("Sustracción de vectores", S(4), "practica",
              "Restar es sumar el opuesto: $\\vec u-\\vec v=\\vec u+(-\\vec v)=(a-c,\\ b-d)$.", L, cols=1, cols_sol=1, hab="Representar")

    # ================================================================== 5. Producto por escalar
    L = [("B", "Escribe las componentes de $\\vec v$, $3\\vec v$ y $-2\\vec v$ de la figura.\\\\" + F.m(fesc), "$" + R("(2,1)") + "$, $" + R("(6,3)") + "$ y $" + R("(-4,-2)") + "$")]
    for k, v, w, d in (("3", "(-3,4)", "(-9,12)", "B"), ("-2", "(-3,4)", "(6,-8)", "B"), ("\\dfrac12", "(8,-6)", "(4,-3)", "B"), ("0", "(5,7)", "(0,0)", "B")):
        L.append((d, f"Calcula ${k}\\vec v$ con $\\vec v={v}$.", M(w)))
    L += [("M", "Si $|\\vec v|=5$, ¿cuánto miden $|3\\vec v|$ y $|-2\\vec v|$?", R("$15$ y $10$") + "."),
          ("M", "¿Son paralelos $\\vec u=(6,-9)$ y $\\vec v=(-4,6)$? ¿Tienen el mismo sentido?", R("Sí") + ", con $k=-1{,}5$: " + R("sentidos contrarios") + "."),
          ("M", "¿Son paralelos $(2,5)$ y $(4,9)$?", "$2\\cdot9\\neq5\\cdot4$: " + R("no") + "."),
          ("M", "¿Para qué valor de $m$ son paralelos $(m,4)$ y $(3,6)$?", "$6m=12$: $m=" + R(2) + "$"),
          ("M", "Calcula $2(1,-3)+3(2,2)$.", M("(8,0)")),
          ("A", "¿Están alineados $A(1,2)$, $B(3,5)$ y $C(7,11)$? Usa vectores.", "$\\overrightarrow{AC}=(6,9)=3\\overrightarrow{AB}$: " + R("sí") + "."),
          ("A", "¿Para qué valor de $m$ están alineados $A(0,1)$, $B(2,4)$ y $C(6,m)$?", "$\\overrightarrow{AC}=3\\overrightarrow{AB}$: $m=" + R(10) + "$"),
          ("A", "Demuestra que $|k\\vec v|=|k|\\cdot|\\vec v|$ con componentes.", "$\\sqrt{k^2a^2+k^2b^2}=" + R("|k|\\sqrt{a^2+b^2}") + "$"),
          ("A", "El segmento que une los puntos medios de dos lados de un triángulo, ¿qué relación vectorial tiene con el tercer lado?", "Es " + R("$\\dfrac12$ del tercer lado") + ": paralelo y de la mitad del largo.")]
    K.seccion("Producto por un escalar y paralelismo", S(5), "practica",
              "Si $\\vec v=(a,b)$, entonces $k\\vec v=(ka,\\ kb)$; dos vectores son paralelos si uno es múltiplo del otro: $(a,b)\\parallel(c,d)$ si $ad=bc$.", L, cols=1, cols_sol=1, hab="Argumentar")

    # ================================================================== 6. Vector unitario
    L = []
    for v, k, w, d in (("(6,8)", "2", "(3,4)", "B"), ("(-9,12)", "3", "(-3,4)", "B"), ("(10,-5)", "5", "(2,-1)", "B")):
        L.append((d, f"Calcula $\\dfrac{{\\vec v}}{{{k}}}$ con $\\vec v={v}$.", M(w)))
    L += [("B", "¿Es unitario el vector $(0{,}6;\\ 0{,}8)$?", "$0{,}36+0{,}64=1$: " + R("sí") + "."),
          ("B", "Escribe los dos vectores unitarios canónicos $\\vec e_1$ y $\\vec e_2$.", "$\\vec e_1=" + R("(1,0)") + "$ y $\\vec e_2=" + R("(0,1)") + "$"),
          ("M", "Calcula el vector unitario de $\\vec v=(6,8)$.", "$|\\vec v|=10$: " + M("(0{,}6;\\ 0{,}8)")),
          ("M", "Calcula el vector unitario de $\\vec v=(5,-12)$.", M("\\left(\\dfrac{5}{13},-\\dfrac{12}{13}\\right)")),
          ("M", "Encuentra un vector de módulo $15$ con la dirección y el sentido de $(3,4)$.", M("(9,12)")),
          ("M", "Encuentra un vector de módulo $26$ con la dirección de $(5,12)$ y sentido contrario.", M("(-10,-24)")),
          ("M", "¿Se puede dividir un vector por $0$? ¿Y un vector por otro vector?", R("No") + " en ambos casos."),
          ("A", "Calcula el vector unitario de $(1,1)$ y comprueba que su módulo es $1$.", M("\\left(\\dfrac{\\sqrt2}{2},\\dfrac{\\sqrt2}{2}\\right)")),
          ("A", "Encuentra los vectores de módulo $10$ paralelos a $(-8,6)$.", M("(-8,6)") + " y " + M("(8,-6)")),
          ("A", "¿Por qué el vector unitario de $\\vec v$ tiene siempre módulo $1$?", "$\\left|\\dfrac{1}{|\\vec v|}\\vec v\\right|=\\dfrac{|\\vec v|}{|\\vec v|}=" + R(1) + "$"),
          ("A", "Un dron vuela $40$ m en la dirección y el sentido de $(3,-4)$ desde $(0,0)$. ¿Dónde termina?", M("(24,-32)"))]
    K.seccion("Vector unitario", S(6), "practica",
              "Dividir por $k$ es multiplicar por $\\dfrac1k$; el vector unitario de $\\vec v$ es $\\dfrac{\\vec v}{|\\vec v|}$.", L, cols=1, cols_sol=1, hab="Resolver problemas")

    # ================================================================== 7. Combinación lineal
    L = [("B", "Con $\\vec u=(2,-1)$ y $\\vec v=(-3,4)$, calcula $2\\vec u-3\\vec v$.", M("(13,-14)")),
         ("B", "Con $\\vec u=(1,3)$ y $\\vec v=(2,0)$, calcula $\\vec u+2\\vec v$.", M("(5,3)")),
         ("B", "Escribe $(5,-2)$ como combinación lineal de $\\vec e_1$ y $\\vec e_2$.", M("5\\vec e_1-2\\vec e_2")),
         ("B", "Resuelve $2\\vec x+(1,5)=(7,-3)$.", "$2\\vec x=(6,-8)$: $\\vec x=" + R("(3,-4)") + "$"),
         ("B", "Con $\\vec u=(4,0)$ y $\\vec v=(0,-2)$, calcula $\\dfrac12\\vec u-\\vec v$.", M("(2,2)")),
         ("M", "En la figura, escribe $\\vec w$ como combinación lineal de $\\vec u$ y $\\vec v$.\\\\" + F.m(fcl), "$k(1,2)+m(2,1)=(5,4)$: $\\vec w=" + R("\\vec u+2\\vec v") + "$"),
         ("M", "Escribe $(5,1)$ como combinación lineal de $(1,1)$ y $(1,-1)$.", M("3(1,1)+2(1,-1)")),
         ("M", "Resuelve $3\\vec x-(2,4)=(4,-1)+\\vec x$.", M("(3;\\ 1{,}5)")),
         ("M", "Calcula el punto medio de $A(2,-1)$ y $B(8,5)$ con $\\dfrac{\\vec a+\\vec b}{2}$.", M("(5,2)")),
         ("M", "Encuentra los puntos que dividen el segmento de $A(1,2)$ a $B(10,8)$ en tres partes iguales.", R("$(4,4)$ y $(7,6)$") + "."),
         ("A", "Escribe $(4,7)$ como combinación lineal de $(1,2)$ y $(2,1)$.", M("\\dfrac{10}{3}(1,2)+\\dfrac13(2,1)")),
         ("A", "¿Se puede escribir $(3,5)$ como combinación lineal de $(1,2)$ y $(2,4)$? Explica.", R("No") + ": $(1,2)$ y $(2,4)$ son paralelos y solo generan múltiplos de $(1,2)$."),
         ("A", "$M$ es punto medio de $\\overline{AB}$. Demuestra que $\\overrightarrow{AM}=\\dfrac12\\overrightarrow{AB}$ con vectores posición.", "$\\vec m-\\vec a=\\dfrac{\\vec a+\\vec b}{2}-\\vec a=" + R("\\dfrac{\\vec b-\\vec a}{2}") + "$"),
         ("A", "Calcula el centro de gravedad del triángulo $A(0,0)$, $B(6,0)$, $C(3,9)$ con $\\dfrac{\\vec a+\\vec b+\\vec c}{3}$.", M("(3,3)"))]
    K.seccion("Combinación lineal", S(7), "practica",
              "Plantea $\\vec w=k\\vec u+m\\vec v$, iguala componentes y resuelve el sistema para $k$ y $m$.", L, cols=1, cols_sol=1, hab="Resolver problemas")

    # ================================================================== 8. Problemas
    L = [("B", "Sobre un objeto actúan $\\vec F_1=(5,2)$ N y $\\vec F_2=(-1,4)$ N. Calcula la fuerza resultante.\\\\" + F.m(ffuer), M("(4,6)") + " N"),
         ("B", "Un robot se mueve $(3,2)$, luego $(-1,4)$ y luego $(2,-3)$. ¿Cuál es su desplazamiento total?", M("(4,3)")),
         ("B", "En el problema anterior, ¿a qué distancia del inicio quedó el robot?", R(5) + " unidades"),
         ("B", "Un avión vuela con velocidad $(300,0)$ km/h y el viento sopla con $(0,-40)$ km/h. ¿Cuál es la velocidad resultante?", M("(300,-40)") + " km/h"),
         ("B", "Una persona camina $(6,0)$ km y vuelve $(-6,0)$ km. ¿Cuál es su desplazamiento total?", "El " + R("vector nulo") + "."),
         ("M", "¿Qué fuerza $\\vec F_3$ deja en equilibrio el objeto de la figura?", "$-(4,6)=" + R("(-4,-6)") + "$ N"),
         ("M", "Un nadador cruza un río con velocidad $(0,3)$ m/s y la corriente es $(4,0)$ m/s. ¿Cuál es su rapidez real?", R(5) + " m/s"),
         ("M", "Un barco parte de $(0,0)$ y navega $3$ h con velocidad $(4,-2)$ km/h. ¿Dónde está?", M("(12,-6)")),
         ("M", "Un dron avanza $(9,12)$ m en el plano. ¿Qué distancia recorrió y cuál es su vector unitario?", R(15) + " m y $" + R("(0{,}6;\\ 0{,}8)") + "$"),
         ("M", "Dos remolcadores tiran de un barco con $(3,4)$ kN y $(5,-4)$ kN. ¿Hacia dónde y con qué fuerza se mueve?", "$" + R("(8,0)") + "$: " + R(8) + " kN hacia el este."),
         ("A", "Un avión debe volar con velocidad $(200,0)$ km/h respecto del suelo y el viento es $(0,-50)$ km/h. ¿Qué velocidad debe llevar respecto del aire?", M("(200,50)") + " km/h"),
         ("A", "Tres fuerzas de $(2,a)$, $(b,-3)$ y $(-5,1)$ N están en equilibrio. Calcula $a$ y $b$.", "$a=" + R(2) + "$ y $b=" + R(3) + "$"),
         ("A", "Un punto parte de $A(1,1)$ y se mueve $5$ unidades en la dirección y el sentido de $(3,4)$. ¿Dónde termina?", M("(4,5)")),
         ("A", "Dos personas tiran de una caja con $(6,8)$ N y $(k,-8)$ N, y la caja avanza con fuerza resultante de $10$ N. Calcula $k>0$.", "$6+k=10$: $k=" + R(4) + "$")]
    K.seccion("Problemas", S(8), "problema_rutinario",
              "Representa cada desplazamiento, velocidad o fuerza como un vector, súmalos componente a componente y calcula el módulo si se pide la magnitud.", L, cols=1, cols_sol=1, hab="Modelar")

    # ================================================================== Teoría
    K.bloque(S(1), "Magnitudes escalares y vectoriales",
             "Una magnitud \\textbf{escalar} queda determinada por un número y su unidad (temperatura, masa, tiempo, área). Una magnitud \\textbf{vectorial} necesita además una \\textbf{dirección} y un \\textbf{sentido} (desplazamiento, velocidad, fuerza), y se representa con un \\textbf{vector}.",
             definicion="\\text{escalar: número y unidad}\\qquad\\text{vector: módulo, dirección y sentido}",
             ejemplos=[("«Camina $3$ cuadras».", "\\ro{Escalar}: falta hacia dónde."),
                       ("«Camina $3$ cuadras hacia el norte».", "\\ro{Vector}.")],
             ilustracion=F.fila([fdes]), n_ej=4, cols=1)
    K.bloque(S(2), "Vector, componentes y módulo",
             "Un vector $\\overrightarrow{AB}$ es un segmento dirigido de origen $A$ y extremo $B$. Tiene \\textbf{módulo} (su longitud), \\textbf{dirección} (la recta que lo contiene) y \\textbf{sentido} (de $A$ hacia $B$). Sus componentes son «extremo menos origen», y el módulo se calcula con Pitágoras. Dos vectores son iguales si tienen las mismas componentes; el opuesto de $(a,b)$ es $(-a,-b)$.",
             definicion="\\overrightarrow{AB}=(x_B-x_A,\\ y_B-y_A)\\qquad |(a,b)|=\\sqrt{a^2+b^2}",
             ejemplos=[("$A(1,2)$ y $B(4,6)$.", "$\\overrightarrow{AB}=\\ro{(3,4)}$ y módulo $\\ro{5}$."),
                       ("$\\vec v=(-6,8)$.", "$|\\vec v|=\\ro{10}$.")],
             ilustracion=F.fila([elementos_vector()]), n_ej=4, cols=1)
    K.bloque(S(3), "Adición de vectores",
             "Para sumar dos vectores se suman sus componentes. Gráficamente, con la \\textbf{regla del triángulo} se pone el origen del segundo en el extremo del primero; con la del \\textbf{paralelogramo}, la suma es la diagonal. La adición es conmutativa y asociativa, y $\\overrightarrow{AB}+\\overrightarrow{BC}=\\overrightarrow{AC}$.",
             definicion="(a,b)+(c,d)=(a+c,\\ b+d)",
             ejemplos=[("$(2,3)+(4,-1)$.", "$\\ro{(6,2)}$."),
                       ("$\\overrightarrow{AB}=(2,5)$ y $\\overrightarrow{BC}=(4,-1)$.", "$\\overrightarrow{AC}=\\ro{(6,4)}$.")],
             ilustracion=F.fila([fsum]), n_ej=4, cols=1)
    K.bloque(S(4), "Sustracción de vectores",
             "Restar un vector es sumar su opuesto. Con vectores posición, $\\overrightarrow{AB}=\\vec b-\\vec a$, y la distancia entre $A$ y $B$ es $|\\vec b-\\vec a|$. En un paralelogramo de lados $\\vec u$ y $\\vec v$, las diagonales son $\\vec u+\\vec v$ y $\\vec u-\\vec v$.",
             definicion="(a,b)-(c,d)=(a-c,\\ b-d)\\qquad\\overrightarrow{AB}=\\vec b-\\vec a",
             ejemplos=[("$(7,3)-(2,5)$.", "$\\ro{(5,-2)}$."),
                       ("$A(1,5)$ y $B(4,1)$.", "$|\\vec b-\\vec a|=\\ro{5}$.")],
             ilustracion=F.fila([fres]), n_ej=4, cols=1)
    K.bloque(S(5), "Producto por un escalar y paralelismo",
             "Al multiplicar $\\vec v$ por $k$, el módulo se multiplica por $|k|$, la dirección se mantiene y el sentido se invierte si $k<0$. Dos vectores no nulos son \\textbf{paralelos} si uno es múltiplo del otro. Tres puntos están alineados si dos de los vectores que forman son paralelos.",
             definicion="k(a,b)=(ka,\\ kb)\\qquad |k\\vec v|=|k|\\,|\\vec v|\\qquad (a,b)\\parallel(c,d)\\Leftrightarrow ad=bc",
             ejemplos=[("$\\vec v=(-3,4)$.", "$3\\vec v=\\ro{(-9,12)}$ y $-2\\vec v=\\ro{(6,-8)}$."),
                       ("$(m,4)\\parallel(3,6)$.", "$m=\\ro{2}$.")],
             ilustracion=F.fila([fesc]), n_ej=4, cols=1)
    K.bloque(S(6), "Vector unitario",
             "Dividir un vector por $k\\neq0$ es multiplicarlo por $\\dfrac1k$. Al dividir un vector no nulo por su módulo se obtiene el \\textbf{vector unitario} en su dirección y sentido. Los vectores unitarios canónicos son $\\vec e_1=(1,0)$ y $\\vec e_2=(0,1)$. Para obtener un vector de módulo $L$ en la dirección de $\\vec v$, se multiplica su unitario por $L$.",
             definicion="\\vec e=\\dfrac{\\vec v}{|\\vec v|}\\qquad |\\vec e|=1",
             ejemplos=[("$\\vec v=(6,8)$.", "$\\vec e=\\ro{(0{,}6;\\ 0{,}8)}$."),
                       ("Módulo $15$ en la dirección de $(3,4)$.", "$\\ro{(9,12)}$.")],
             n_ej=4, cols=1)
    K.bloque(S(7), "Combinación lineal",
             "Un vector $\\vec w$ es \\textbf{combinación lineal} de $\\vec u$ y $\\vec v$ si existen escalares $k$ y $m$ con $\\vec w=k\\vec u+m\\vec v$. Todo vector del plano es combinación lineal de $\\vec e_1$ y $\\vec e_2$, y también de dos vectores cualesquiera que no sean paralelos. El punto medio de $\\overline{AB}$ tiene vector posición $\\dfrac{\\vec a+\\vec b}{2}$.",
             definicion="\\vec w=k\\vec u+m\\vec v\\qquad (a,b)=a\\vec e_1+b\\vec e_2",
             ejemplos=[("$2(2,-1)-3(-3,4)$.", "$\\ro{(13,-14)}$."),
                       ("$(5,4)$ con $(1,2)$ y $(2,1)$.", "$\\ro{1}\\cdot(1,2)+\\ro{2}\\cdot(2,1)$.")],
             ilustracion=F.fila([fcl]), n_ej=4, cols=1)
    K.bloque(S(8), "Problemas",
             "Desplazamientos, velocidades y fuerzas se suman como vectores. La \\textbf{resultante} es la suma de todos; un cuerpo está en \\textbf{equilibrio} si la resultante es el vector nulo. Una velocidad constante $\\vec v$ durante un tiempo $t$ produce el desplazamiento $t\\vec v$.",
             definicion="\\vec F_R=\\vec F_1+\\vec F_2+\\cdots\\qquad\\text{equilibrio: }\\vec F_R=\\vec 0",
             ejemplos=[("$\\vec F_1=(5,2)$ y $\\vec F_2=(-1,4)$.", "$\\vec F_R=\\ro{(4,6)}$; equilibrio con $\\ro{(-4,-6)}$."),
                       ("Nadador $(0,3)$ y corriente $(4,0)$.", "Rapidez $\\ro{5}$ m/s.")],
             ilustracion=F.fila([ffuer]), n_ej=4, cols=1)

    # ================================================================== Ítems
    s = S
    K.sm(s(1), "B", "¿Cuál de estas magnitudes es vectorial?", "la fuerza",
         [("la masa", "solo tiene número y unidad"), ("la temperatura", "solo tiene número y unidad"), ("el tiempo", "solo tiene número y unidad")], hab="Representar")
    K.vf(s(1), "M", "Dos vectores con el mismo módulo son iguales.", False, "Además deben tener igual dirección y sentido.")
    K.sm(s(2), "B", "El módulo de $(-6,8)$ es:", "$10$",
         [("$2$", "suma las componentes"), ("$14$", "suma los valores absolutos"), ("$100$", "no saca raíz")], hab="Resolver problemas")
    K.sm(s(2), "M", "Si $A(1,2)$ y $B(4,6)$, entonces $\\overrightarrow{AB}$ es:", "$(3,4)$",
         [("$(-3,-4)$", "resta origen menos extremo"), ("$(5,8)$", "suma las coordenadas"), ("$(4,6)$", "da el extremo")], hab="Representar")
    K.sm(s(3), "B", "$(2,3)+(4,-1)$ es igual a:", "$(6,2)$",
         [("$(6,4)$", "error de signo"), ("$(8,-3)$", "multiplica"), ("$(-2,4)$", "resta")], hab="Resolver problemas")
    K.vf(s(3), "A", "Siempre se cumple $|\\vec u+\\vec v|=|\\vec u|+|\\vec v|$.", False, "Solo si tienen igual dirección y sentido.")
    K.sm(s(4), "M", "Si $\\vec u=(-1,4)$ y $\\vec v=(3,-2)$, entonces $\\vec u-\\vec v$ es:", "$(-4,6)$",
         [("$(2,2)$", "suma"), ("$(4,-6)$", "calcula $\\vec v-\\vec u$"), ("$(-4,2)$", "error de signo")], hab="Resolver problemas")
    K.vf(s(4), "B", "La resta de vectores es conmutativa.", False, "$\\vec v-\\vec u$ es el opuesto de $\\vec u-\\vec v$.")
    K.sm(s(5), "M", "Los vectores $(m,4)$ y $(3,6)$ son paralelos si $m$ vale:", "$2$",
         [("$8$", "usa $\\dfrac{m}{4}=\\dfrac{6}{3}$"), ("$1$", "resta"), ("$4{,}5$", "usa $\\dfrac{m}{3}=\\dfrac{6}{4}$")], hab="Argumentar")
    K.vf(s(5), "B", "Si $k<0$, el vector $k\\vec v$ tiene sentido contrario a $\\vec v$.", True, "Se invierten los signos de las componentes.")
    K.sm(s(6), "M", "El vector unitario de $(6,8)$ es:", "$(0{,}6;\\ 0{,}8)$",
         [("$(3,4)$", "divide por $2$"), ("$(1,1)$", "divide cada componente por sí misma"), ("$(0{,}06;\\ 0{,}08)$", "divide por $100$")], hab="Resolver problemas")
    K.sm(s(7), "A", "$(5,1)$ como combinación lineal de $(1,1)$ y $(1,-1)$ es:", "$3(1,1)+2(1,-1)$",
         [("$2(1,1)+3(1,-1)$", "invierte los coeficientes"), ("$5(1,1)+1(1,-1)$", "copia las componentes"), ("$3(1,1)-2(1,-1)$", "error de signo")], hab="Resolver problemas")
    K.vf(s(7), "M", "El punto medio de $A$ y $B$ tiene vector posición $\\dfrac{\\vec a+\\vec b}{2}$.", True, "Es el promedio de los vectores posición.")
    K.sm(s(8), "B", "Las fuerzas $(5,2)$ N y $(-1,4)$ N tienen resultante:", "$(4,6)$ N",
         [("$(6,-2)$ N", "resta"), ("$(-4,-6)$ N", "da la fuerza de equilibrio"), ("$(-5,8)$ N", "multiplica")], hab="Modelar")
    K.sm(s(6), "A", "Un vector de módulo $26$ con la dirección de $(5,12)$ y sentido contrario es:", "$(-10,-24)$",
         [("$(10,24)$", "mantiene el sentido"), ("$(-5,-12)$", "no ajusta el módulo"), ("$(-130,-312)$", "multiplica por $26$ sin dividir")], hab="Resolver problemas")
    K.sm(s(8), "A", "Las fuerzas $(2,a)$, $(b,-3)$ y $(-5,1)$ N están en equilibrio si:", "$a=2$ y $b=3$",
         [("$a=-2$ y $b=-3$", "iguala a los opuestos"), ("$a=4$ y $b=7$", "suma sin igualar a $0$"), ("$a=3$ y $b=2$", "intercambia")], hab="Modelar")
    K.tp(s(5), "B", "Relaciona cada operación con su resultado, si $\\vec v=(2,-4)$.",
         [("$3\\vec v$", "$(6,-12)$"), ("$-\\vec v$", "$(-2,4)$"), ("$\\dfrac12\\vec v$", "$(1,-2)$")], ["$(2,4)$"])

    ficha = {"numero": 3, "titulo": "Vectores",
             "oa": {"numero": "9", "texto": "Representar vectores en el plano cartesiano, operar con ellos (adición, sustracción, producto por un escalar) y aplicarlos a desplazamientos, velocidades y fuerzas."},
             "objetivo": "Representar vectores en el plano, calcular componentes y módulos, operar con vectores y resolver problemas de desplazamientos y fuerzas.",
             "indicadores": ["Distinguen magnitudes escalares y vectoriales.", "Calculan componentes y módulos.", "Suman vectores.", "Restan vectores.",
                             "Multiplican por un escalar y reconocen vectores paralelos.", "Calculan vectores unitarios.", "Escriben combinaciones lineales.", "Resuelven problemas con vectores."],
             "definicion": "Un \\textbf{vector} es un segmento dirigido con módulo, dirección y sentido; en el plano se escribe con sus componentes $(a,b)$.",
             "ejemplo": "Si $A(1,2)$ y $B(4,6)$, $\\overrightarrow{AB}=(3,4)$ y $|\\overrightarrow{AB}|=5$.", "figuras": []}
    K.escribir(ficha)
    F.escribir()
    registrar_catalogo(COD, {"estado": "migrado", "oa_numero": "OA 9", "oa_oficial": ficha["oa"]["texto"],
                             "oa_resumen": "Vectores en el plano: operaciones y aplicaciones.",
                             "oa_nota": "Borrador: el número y el texto del OA son una redacción provisoria; contrastar con curriculumnacional.cl. La descomposición con seno y coseno está en 2M-GEO-TRIG-07.", "nota": "La descomposición con razones trigonométricas se trabaja en 2M-GEO-TRIG."})


if __name__ == "__main__":
    vec()
