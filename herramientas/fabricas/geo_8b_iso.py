"""Geometría 8.º básico · Vectores y transformaciones isométricas.

Fuente: ficha del docente "Transformaciones isométricas" (08_isometrias.tex). La rotación con seno y coseno queda fuera:
solo giros de 90°, 180° y 270°. En el plano con cuadrícula, la figura es el dato (excepción de la regla 5 de
docs/GEOMETRIA.md); la figura original va en azul y la imagen en rojo.
Uso (desde la raíz):  python3 herramientas/fabricas/geo_8b_iso.py  y luego  python3 herramientas/figuras_svg.py"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from algebra_2m import Contenido  # noqa: E402
from geo import Figuras, _f  # noqa: E402
from geometria_7b import registrar_catalogo  # noqa: E402

COD = "8B-GEO-ISO"
S = lambda k: f"{COD}-{k:02d}"  # noqa: E731
R = lambda t: f"\\ro{{{t}}}"  # noqa: E731
M = lambda t: "$" + R(t) + "$"  # noqa: E731

BANDERA = [(0, 0), (0, 3), (1.6, 2.4), (0, 1.8)]


def plano(xm, xM, ym, yM, orig=(), imag=(), ejes_extra=(), puntos=None, scale=0.45, vector=None):
    s = [f"\\begin{{tikzpicture}}[geo, scale={_f(scale)}]", f"  \\plano{{{xm}}}{{{xM}}}{{{ym}}}{{{yM}}}"]
    for e in ejes_extra:
        s.append(f"  \\draw[aux, thick] {e};")
    for p in orig:
        s.append("  \\draw[fig] " + " -- ".join(f"({_f(x)},{_f(y)})" for x, y in p) + " -- cycle;")
    for p in imag:
        s.append("  \\draw[img] " + " -- ".join(f"({_f(x)},{_f(y)})" for x, y in p) + " -- cycle;")
    if vector:
        (a, b), (c, d), n = vector
        s.append(f"  \\draw[vec] ({a},{b}) -- ({c},{d}) node[midway, above, font=\\small] {{$\\vec{{{n}}}$}};")
    for n, (x, y, pos) in (puntos or {}).items():
        s.append(f"  \\fill ({x},{y}) circle (2.5pt) node[{pos}, inner sep=1.5pt, font=\\small] {{${n}$}};")
    s.append("\\end{tikzpicture}")
    return "\n".join(s)


def mov(p, f):
    return [f(x, y) for x, y in p]


def forma(tipo, scale=0.5):
    """Figuras para contar ejes de simetría (sin ejes dibujados)."""
    d = {
        "iso": "(0,0) -- (2.4,0) -- (1.2,2.4) -- cycle",
        "rect": "(0,0) rectangle (3,1.8)",
        "rombo": "(0,0) -- (1.2,-1.6) -- (2.4,0) -- (1.2,1.6) -- cycle",
        "cuadrado": "(0,0) rectangle (2.2,2.2)",
        "hex": " -- ".join(f"({_f(1.2 * math.cos(math.radians(60 * k)))},{_f(1.2 * math.sin(math.radians(60 * k)))})" for k in range(6)) + " -- cycle",
        "paral": "(0,0) -- (2.4,0) -- (3.2,1.6) -- (0.8,1.6) -- cycle",
        "trap": "(0,0) -- (3,0) -- (2.2,1.6) -- (0.8,1.6) -- cycle",
    }[tipo]
    return f"\\begin{{tikzpicture}}[geo, scale={_f(scale)}]\n  \\draw[fig] {d};\n\\end{{tikzpicture}}"


def mosaico(scale=0.35):
    s = [f"\\begin{{tikzpicture}}[geo, scale={_f(scale)}]"]
    r = 1.0
    for i in range(4):
        for j in range(3):
            cx = i * 1.5 * r
            cy = j * math.sqrt(3) * r + (math.sqrt(3) / 2 * r if i % 2 else 0)
            pts = " -- ".join(f"({_f(cx + r * math.cos(math.radians(60 * k)))},{_f(cy + r * math.sin(math.radians(60 * k)))})" for k in range(6))
            s.append(f"  \\draw[fig{', fill=naranjo!30' if (i + j) % 2 else ''}] {pts} -- cycle;")
    s.append("\\end{tikzpicture}")
    return "\n".join(s)


def iso():
    K = Contenido(COD, "contenido/geometria/8B/iso", "Vectores y transformaciones isométricas", "Isometrías (OA 13)",
                  "Isometrías y orientación, vectores y traslación, reflexión axial, simetría central, rotación, composición, simetrías de figuras y teselaciones",
                  "OA 13")
    F = Figuras(COD)
    B0 = [(x + 1, y + 1) for x, y in BANDERA]
    f_tras = plano(-1, 7, -1, 5, [B0], [mov(B0, lambda x, y: (x + 4, y))])
    f_refl = plano(-5, 5, -1, 5, [B0], [mov(B0, lambda x, y: (-x, y))])
    f_rot = plano(-5, 5, -1, 5, [B0], [mov(B0, lambda x, y: (-y, x))])
    f_cent = plano(-5, 5, -5, 5, [B0], [mov(B0, lambda x, y: (-x, -y))])

    # ================================================================== 1. Isometrías y orientación
    L = [("B", "¿Qué isometría transforma la bandera azul en la roja?\\\\" + F.m(f_tras), "Una " + R("traslación") + "."),
         ("B", "¿Qué isometría transforma la bandera azul en la roja?\\\\" + F.m(f_refl), "Una " + R("reflexión") + " respecto del eje $Y$."),
         ("B", "¿Qué isometría transforma la bandera azul en la roja?\\\\" + F.m(f_rot), "Una " + R("rotación") + " de $90^\\circ$ con centro en el origen."),
         ("B", "¿Qué significa que una transformación sea isométrica?", "Que " + R("conserva las distancias") + ": la figura y su imagen son congruentes."),
         ("M", "Un triángulo de perímetro $18$ cm y área $15$ cm$^2$ se refleja. ¿Qué perímetro y área tiene su imagen?", R("$18$ cm y $15$ cm$^2$") + "."),
         ("M", "¿Cuáles de estas isometrías invierten la orientación: traslación, reflexión axial, simetría central, rotación?", "Solo la " + R("reflexión axial") + "."),
         ("M", "¿Es una ampliación al doble una isometría? Explica.", R("No") + ": cambia las distancias."),
         ("M", "En la figura, ¿la bandera roja tiene la misma orientación que la azul?\\\\" + F.m(f_refl), R("No") + ": la reflexión la invierte, como un espejo."),
         ("A", "$\\triangle ABC$ tiene vértices en sentido antihorario. Tras una isometría, $A'B'C'$ queda en sentido horario. ¿Qué tipo de isometría pudo ser?", "Una " + R("reflexión") + " (o una composición con un número impar de reflexiones)."),
         ("A", "Una transformación lleva $P(1,1)$ y $Q(4,5)$ a $P'(0,0)$ y $Q'(6,8)$. ¿Es una isometría?", "$\\overline{PQ}=5$ y $\\overline{P'Q'}=10$: " + R("no") + "."),
         ("A", "¿Conserva una isometría el paralelismo? Da un ejemplo.", R("Sí") + ": los lados opuestos de un rectángulo siguen paralelos en su imagen."),
         ("A", "Explica por qué la figura y su imagen por una isometría son congruentes.", "Porque se conservan " + R("todas las longitudes y ángulos") + ".")]
    L.append(("M", "Un segmento de $7$ cm se rota. ¿Cuánto mide su imagen?", R(7) + " cm"))
    L.append(("M", "Un ángulo de $40^\\circ$ se traslada. ¿Cuánto mide su imagen?", R("$40^\\circ$")))
    K.seccion("Transformaciones, isometrías y orientación", S(1), "practica",
              "Reconoce la isometría y decide qué conserva: longitudes, ángulos, área y, a veces, la orientación.", L, cols=1, cols_sol=1, hab="Representar")

    # ================================================================== 2. Vectores y traslación
    tri = [(1, 1), (4, 1), (2, 3)]
    f_vt = plano(-1, 9, -1, 6, [tri], [mov(tri, lambda x, y: (x + 4, y + 2))], vector=((0, 4), (4, 6), "v"))
    L = [("B", "Escribe las componentes de $\\vec v$ y las coordenadas de la imagen del triángulo $A(1,1)$, $B(4,1)$, $C(2,3)$.\\\\" + F.m(f_vt), "$\\vec v=" + R("(4,2)") + "$; " + M("A'(5,3),\\ B'(8,3),\\ C'(6,5)")),
         ("B", "Traslada $P(3,-2)$ según $\\vec v=(-5,4)$.", M("P'(-2,2)")),
         ("B", "Traslada $Q(0,6)$ según $\\vec v=(-2,5)$.", M("Q'(-2,11)")),
         ("B", "¿Qué vector traslada $P(-2,5)$ hasta $P'(3,1)$?", M("(5,-4)")),
         ("M", "Calcula el módulo del vector $(-5,12)$.", "$\\sqrt{25+144}=" + R(13) + "$"),
         ("M", "$Q'(4,7)$ es la imagen de $Q$ por la traslación $\\vec v=(-1,3)$. Encuentra $Q$.", M("Q(5,4)")),
         ("M", "Determina el vector que traslada $M(-4,-1)$ en $M'(2,-6)$ y su módulo.", M("(6,-5)") + " y $" + R("\\sqrt{61}") + "$"),
         ("M", "Traslada el triángulo $A(-4,1)$, $B(-1,1)$, $C(-3,4)$ según $(5,-2)$.", M("A'(1,-1),\\ B'(4,-1),\\ C'(2,2)")),
         ("M", "¿Cuál es la traslación inversa de $T_{(3,-7)}$?", M("T_{(-3,7)}")),
         ("A", "Se aplica $\\vec u=(3,-1)$ y luego $\\vec w=(-5,4)$. ¿Qué traslación única produce el mismo efecto?", M("(-2,3)")),
         ("A", "Demuestra que la traslación conserva la distancia entre $P(x_1,y_1)$ y $Q(x_2,y_2)$.", "Las diferencias $(x_2+a)-(x_1+a)=x_2-x_1$ e igual en $y$ " + R("no cambian") + "."),
         ("A", "¿Tiene puntos fijos una traslación de vector distinto de $(0,0)$? Explica.", R("No") + ": todo punto se mueve según $\\vec v$."),
         ("A", "Un vector tiene módulo $5$ y componentes enteras positivas. ¿Cuáles pueden ser?", M("(3,4)") + " o " + M("(4,3)"))]
    L.append(("M", "Traslada el segmento de extremos $(1,2)$ y $(3,5)$ según $(-4,1)$.", M("(-3,3),\\ (-1,6)")))
    L.append(("M", "Calcula el módulo del vector $(6,8)$.", R(10)))
    K.seccion("Vectores y traslación", S(2), "practica",
              "Trasladar según $\\vec v=(a,b)$ es sumar: $(x,y)\\to(x+a,\\ y+b)$.", L, cols=1, cols_sol=1, hab="Representar")

    # ================================================================== 3. Reflexión axial
    tri2 = [(1, 2), (4, 1), (2, 5)]
    f_ry = plano(-5, 5, -1, 6, [tri2], [], scale=0.45)
    L = [("B", "Refleja el triángulo $A(1,2)$, $B(4,1)$, $C(2,5)$ respecto del eje $Y$.\\\\" + F.m(f_ry), M("A'(-1,2),\\ B'(-4,1),\\ C'(-2,5)")),
         ("B", "Refleja $P(3,2)$ respecto del eje $X$.", M("(3,-2)")),
         ("B", "Refleja $P(3,2)$ respecto de la recta $y=x$.", M("(2,3)")),
         ("B", "¿Qué puntos quedan fijos en una reflexión axial?", "Los " + R("puntos del eje") + ".")]
    for (x, y), eje, im in (((2, 3), "x=4", "(6,3)"), ((-4, 3), "x=2", "(8,3)"), ((-4, 3), "y=-1", "(-4,-5)"), ((-4, 3), "y=-x", "(-3,4)")):
        L.append(("M", f"Refleja $({x},{y})$ respecto de la recta ${eje}$.", M(im)))
    L += [("M", "Refleja $(1,5)$ respecto de $x=3$.", M("(5,5)")),
          ("A", "Deduce la imagen de $P(x,y)$ al reflejarlo respecto de la recta $x=k$.", "$k$ es el promedio de las abscisas: " + M("(2k-x,\\ y)")),
          ("A", "$P(1,4)$ y $P'(7,4)$ son simétricos respecto de una recta. ¿Cuál es?", "La recta " + M("x=4")),
          ("A", "Refleja el cuadrilátero $A(1,1)$, $B(4,1)$, $C(4,3)$, $D(2,4)$ respecto de la recta $x=-1$.", M("A'(-3,1),\\ B'(-6,1),\\ C'(-6,3),\\ D'(-4,4)")),
          ("A", "¿Qué pasa al reflejar dos veces respecto de la misma recta?", "Cada punto " + R("vuelve a su posición") + ".")]
    L.append(("M", "Refleja $(-2,5)$ respecto del eje $X$ y respecto del eje $Y$.", M("(-2,-5)") + " y " + M("(2,5)")))
    L.append(("M", "Refleja $(4,-1)$ respecto de la recta $y=x$.", M("(-1,4)")))
    K.seccion("Reflexión axial", S(3), "practica",
              "El eje es la simetral de $\\overline{PP'}$: $(x,y)\\to(x,-y)$ en el eje $X$, $(-x,y)$ en el eje $Y$, $(y,x)$ en $y=x$, $(2k-x,\\ y)$ en $x=k$.", L, cols=1, cols_sol=1, hab="Representar")

    # ================================================================== 4. Simetría central
    L = [("B", "Escribe las coordenadas de la bandera roja, simétrica de la azul respecto del origen. La azul tiene vértices $(1,1)$, $(1,4)$, $(2{,}6;\\ 3{,}4)$ y $(1;\\ 2{,}8)$.\\\\" + F.m(f_cent),
          M("(-1,-1),\\ (-1,-4),\\ (-2{,}6;\\ -3{,}4),\\ (-1;\\ -2{,}8)")),
         ("B", "Encuentra la imagen de $(-5,-3)$ por la simetría de centro en el origen.", M("(5,3)")),
         ("B", "¿A qué rotación equivale la simetría central?", "A una rotación de " + R("$180^\\circ$") + "."),
         ("B", "En la simetría de centro $C$, ¿qué es $C$ del segmento $\\overline{PP'}$?", "Su " + R("punto medio") + "."),
         ("M", "Encuentra la imagen de $R(5,1)$ por la simetría de centro $C(2,3)$.", "$(2\\cdot2-5,\\ 2\\cdot3-1)=" + R("(-1,5)") + "$"),
         ("M", "Encuentra la imagen de $A(4,-1)$ por la simetría de centro $C(1,2)$.", M("(-2,5)")),
         ("M", "$P(3,7)$ y $P'(-1,1)$ son simétricos respecto de un punto. ¿Cuál es el centro?", M("(1,4)")),
         ("M", "¿La simetría central conserva la orientación?", R("Sí") + ": es una rotación de $180^\\circ$."),
         ("A", "La imagen de $P$ por la simetría de centro $(2,-1)$ es $(7,3)$. Encuentra $P$.", M("(-3,-5)")),
         ("A", "Demuestra que la simetría de centro $C(h,k)$ es $(x,y)\\to(2h-x,\\ 2k-y)$.", "$C$ es el punto medio: $h=\\dfrac{x+x'}{2}$, luego " + M("x'=2h-x") + "; igual en $y$."),
         ("A", "¿Qué letras mayúsculas tienen centro de simetría? Nombra cuatro.", "Por ejemplo " + R("H, N, S, Z") + " (también I, O, X)."),
         ("A", "¿Tiene centro de simetría un triángulo equilátero? Explica.", R("No") + ": al girarlo $180^\\circ$ un vértice queda donde había un lado.")]
    L.append(("M", "Encuentra la imagen de $(0,6)$ por la simetría de centro en el origen.", M("(0,-6)")))
    L.append(("M", "Encuentra la imagen de $(3,3)$ por la simetría de centro $(1,0)$.", M("(-1,-3)")))
    K.seccion("Simetría central", S(4), "practica",
              "El centro es el punto medio de $\\overline{PP'}$: con centro en el origen, $(x,y)\\to(-x,-y)$.", L, cols=1, cols_sol=1, hab="Representar")

    # ================================================================== 5. Rotación
    L = [("B", "Rota $P(3,1)$ en $90^\\circ$ con centro en el origen.", M("(-1,3)")),
         ("B", "Rota $P(3,1)$ en $180^\\circ$ con centro en el origen.", M("(-3,-1)")),
         ("B", "Rota $(2,5)$ en $270^\\circ$ con centro en el origen.", M("(5,-2)")),
         ("B", "¿En qué sentido gira una rotación de ángulo positivo?", "En sentido " + R("antihorario") + ".")]
    L += [("M", "Rota el triángulo $A(1,1)$, $B(4,1)$, $C(1,3)$ en $90^\\circ$ con centro en el origen.", M("A'(-1,1),\\ B'(-1,4),\\ C'(-3,1)")),
          ("M", "Rota el triángulo $A(1,1)$, $B(4,1)$, $C(4,3)$ en $-90^\\circ$ con centro en el origen.", "$(x,y)\\to(y,-x)$: " + M("A'(1,-1),\\ B'(1,-4),\\ C'(3,-4)")),
          ("M", "$M'(4,-1)$ es la imagen de $M$ en una rotación de $90^\\circ$ con centro en el origen. Encuentra $M$.", M("M(-1,-4)")),
          ("M", "¿A qué rotación equivale aplicar tres veces una de $90^\\circ$?", "A una de " + R("$270^\\circ$") + ", es decir, $-90^\\circ$."),
          ("M", "¿A qué equivale una rotación de $-450^\\circ$?", "A una de " + R("$-90^\\circ$") + " ($270^\\circ$)."),
          ("A", "Rota $P(5,3)$ en $90^\\circ$ con centro $C(2,1)$.", "$P-C=(3,2)\\to(-2,3)$; sumando $C$: " + M("(0,4)")),
          ("A", "Rota $P(3,4)$ en $90^\\circ$ con centro $C(1,1)$.", "$(2,3)\\to(-3,2)$: " + M("(-2,3)")),
          ("A", "Demuestra que la rotación de $90^\\circ$ con centro en el origen conserva la distancia al origen.", "$\\sqrt{(-y)^2+x^2}=" + R("\\sqrt{x^2+y^2}") + "$"),
          ("A", "¿Cuál es el único punto fijo de una rotación de $90^\\circ$?", "El " + R("centro") + ".")]
    L.append(("M", "Rota $(0,6)$ en $90^\\circ$ con centro en el origen.", M("(-6,0)")))
    L.append(("M", "Rota $(-5,-3)$ en $180^\\circ$ con centro en el origen.", M("(5,3)")))
    K.seccion("Rotación", S(5), "practica",
              "Con centro en el origen: $90^\\circ$, $(x,y)\\to(-y,x)$; $180^\\circ$, $(-x,-y)$; $270^\\circ$, $(y,-x)$.", L, cols=1, cols_sol=1, hab="Representar")

    # ================================================================== 6. Composición
    L = [("B", "A $P(2,5)$ se le aplica la reflexión respecto del eje $X$ y luego la traslación $(-3,1)$. ¿Dónde queda?", "$(2,-5)\\to" + R("(-1,-4)") + "$"),
         ("B", "Aplica a $P(1,1)$ la traslación $(2,0)$ y luego $(0,3)$.", M("(3,4)")),
         ("B", "Aplica a $P(1,2)$ dos rotaciones de $90^\\circ$ con centro en el origen.", M("(-1,-2)")),
         ("B", "¿Es una isometría la composición de dos isometrías?", R("Sí") + ": conserva las distancias."),
         ("M", "Aplica a $P(2,5)$ primero la traslación $(-3,1)$ y después la reflexión respecto del eje $X$. ¿Coincide con el orden inverso?", "$(-1,6)\\to" + R("(-1,-6)") + "$: " + R("no coincide") + " con $(-1,-4)$."),
          ("M", "Comprueba con $C(5,3)$ que reflejar en el eje $X$ y luego en el eje $Y$ equivale a rotar $180^\\circ$.", "$(5,-3)\\to(-5,-3)$ y la rotación da " + M("(-5,-3)")),
          ("M", "Refleja $P(1,2)$ respecto de $x=3$ y luego de $x=7$. ¿A qué equivale?", "$(5,2)\\to(9,2)$: traslación " + M("(8,0)")),
          ("M", "Refleja $P(0,2)$ respecto de $x=1$ y luego de $x=4$. ¿Qué vector de traslación resulta?", "$(2,2)\\to(6,2)$: " + M("(6,0)")),
          ("M", "A $A(-3,2)$ se le aplica una rotación de $90^\\circ$ y luego la reflexión respecto del eje $Y$. ¿Dónde queda?", "$(-2,-3)\\to" + R("(2,-3)") + "$"),
          ("A", "Refleja $P(4,1)$ respecto del eje $X$ y luego de la recta $y=x$. ¿Qué rotación produce lo mismo?", "$(4,-1)\\to(-1,4)$: rotación de " + R("$90^\\circ$") + "."),
          ("A", "¿Qué composición transforma $A(1,2)$, $B(3,2)$, $C(1,5)$ en $A'(-3,-1)$, $B'(-5,-1)$, $C'(-3,-4)$?", "Simetría central en el origen y traslación $(-2,1)$, por ejemplo: " + R("$(x,y)\\to(-x-2,\\ -y+1)$") + "."),
          ("A", "Demuestra que reflejar en el eje $X$ y luego en el eje $Y$ equivale a la simetría central.", "$(x,y)\\to(x,-y)\\to" + R("(-x,-y)") + "$"),
          ("A", "Dos reflexiones en ejes paralelos a distancia $5$ equivalen a una traslación. ¿De qué módulo?", R(10))]
    L.append(("M", "Aplica a $(2,1)$ la reflexión en el eje $Y$ y luego la traslación $(0,3)$.", M("(-2,4)")))
    L.append(("M", "Aplica a $(3,0)$ dos rotaciones de $90^\\circ$ y luego una de $180^\\circ$, todas con centro en el origen.", M("(3,0)") + ": en total $360^\\circ$."))
    K.seccion("Composición de isometrías", S(6), "practica",
              "Aplica la primera isometría y, a la imagen, la segunda. El orden puede cambiar el resultado.", L, cols=1, cols_sol=1, hab="Argumentar")

    # ================================================================== 7. Simetrías y teselaciones
    L = [("B", "¿Cuántos ejes de simetría tiene la figura (un rectángulo)?\\\\" + F.m(forma("rect")), R(2)),
         ("B", "¿Cuántos ejes de simetría tiene el cuadrado?\\\\" + F.m(forma("cuadrado")), R(4)),
         ("B", "¿Cuántos ejes de simetría tiene el triángulo isósceles de la figura?\\\\" + F.m(forma("iso")), R(1)),
         ("B", "¿Cuántos ejes de simetría tiene un círculo?", R("Infinitos") + "."),
         ("M", "¿Cuántos ejes de simetría tiene el hexágono regular? ¿Tiene centro de simetría?\\\\" + F.m(forma("hex")), R(6) + " ejes y " + R("sí") + " tiene centro."),
         ("M", "¿Tiene ejes de simetría el romboide (paralelogramo no rectángulo ni rombo)? ¿Y centro?\\\\" + F.m(forma("paral")), R("No") + " tiene ejes, pero " + R("sí") + " centro."),
         ("M", "¿Cuántos ejes de simetría tiene el trapecio isósceles?\\\\" + F.m(forma("trap")), R(1)),
         ("M", "¿Qué letras mayúsculas tienen eje de simetría vertical? Nombra cuatro.", "Por ejemplo " + R("A, H, M, T") + "."),
         ("M", "¿Teselan el plano los triángulos equiláteros? Explica.", R("Sí") + ": $6\\cdot60^\\circ=360^\\circ$ alrededor de cada vértice."),
         ("A", "Explica por qué el pentágono regular no tesela el plano, pero el hexágono regular sí.\\\\" + F.m(mosaico()), "$360\\div108$ no es entero; $360\\div120=" + R(3) + "$: tres hexágonos llenan cada vértice."),
         ("A", "¿Cuáles son los únicos polígonos regulares que teselan el plano solos?", R("Triángulo equilátero, cuadrado y hexágono regular") + "."),
         ("A", "¿Cuántos ejes de simetría tiene un polígono regular de $n$ lados? ¿Cuándo tiene centro de simetría?", R("$n$ ejes") + "; centro, " + R("si $n$ es par") + "."),
         ("A", "Un mosaico se forma trasladando y reflejando una baldosa. ¿Cambian el área de la baldosa estas isometrías?", R("No") + ": las isometrías conservan el área.")]
    L.append(("M", "¿Cuántos ejes de simetría tiene un rombo que no es cuadrado?", R(2)))
    L.append(("M", "¿Tiene centro de simetría un triángulo isósceles?", R("No") + "."))
    K.seccion("Simetrías de figuras y teselaciones", S(7), "practica",
              "Busca las rectas y los puntos que dejan la figura igual a sí misma.", L, cols=1, cols_sol=1, hab="Representar")

    # ================================================================== 8. Problemas
    L = [("B", "Un robot en $(2,3)$ avanza según el vector $(4,-1)$. ¿Dónde queda?", M("(6,2)")),
         ("B", "Una ficha de ajedrez se mueve de $(1,1)$ a $(1,4)$. ¿Qué vector describe el movimiento?", M("(0,3)")),
         ("B", "Un espejo vertical está sobre el eje $Y$. ¿Dónde se ve el reflejo de un objeto en $(-3,2)$?", M("(3,2)")),
         ("B", "Una rueda gira media vuelta en torno a su centro. ¿Qué isometría es?", "Una " + R("rotación de $180^\\circ$") + " (simetría central)."),
         ("M", "El minutero de un reloj apunta a las $12$. ¿Qué rotación lo lleva a las $3$? ¿Y a las $9$?", R("$-90^\\circ$") + " y " + R("$90^\\circ$") + " (o $-270^\\circ$)."),
         ("M", "En un videojuego, un personaje en $(-2,1)$ salta según $(3,2)$ y luego según $(1,-4)$. ¿Dónde aterriza?", M("(2,-1)")),
         ("M", "Un diseño en $(1,1)$, $(3,1)$, $(2,3)$ se refleja respecto de $x=4$ para hacerlo simétrico. ¿Qué vértices tiene la copia?", M("(7,1),\\ (5,1),\\ (6,3)")),
         ("M", "Una aspa de molino con extremo en $(0,4)$ gira $90^\\circ$ en torno al origen. ¿Dónde queda el extremo?", M("(-4,0)")),
         ("A", "Una baldosa cuadrada $(0,0)$, $(1,0)$, $(1,1)$, $(0,1)$ se traslada según $(1,0)$ y $(0,1)$ repetidas veces. ¿Cuántas baldosas cubren un rectángulo de $6\\times4$?", R(24)),
         ("A", "Una pelota en $(1,3)$ rebota en la pared $x=5$ (reflexión) y sigue. ¿Dónde está su imagen reflejada?", M("(9,3)")),
         ("A", "Un logo tiene $3$ ejes de simetría y centro de rotación de $120^\\circ$. ¿Qué polígono regular podría ser su base?", "Un " + R("triángulo equilátero") + "."),
         ("A", "Para ir de $P(0,0)$ a $Q(6,2)$ se usan dos traslaciones; la primera es $(4,-1)$. ¿Cuál es la segunda?", M("(2,3)"))]
    L.append(("M", "Un dron en $(1,1)$ vuela según $(2,3)$ y vuelve según $(-2,-3)$. ¿Dónde queda?", M("(1,1)") + ": son traslaciones inversas."))
    L.append(("M", "En un mapa, un auto en $(4,2)$ da media vuelta en una rotonda de centro $(3,2)$. ¿Dónde queda?", M("(2,2)")))
    K.seccion("Problemas", S(8), "problema_rutinario",
              "Modela el movimiento con una isometría y calcula la posición final.", L, cols=1, cols_sol=1, hab="Modelar")

    # ================================================================== Teoría
    K.bloque(S(1), "Transformaciones, isometrías y orientación",
             "Una \\textbf{transformación} asigna a cada punto $P$ una imagen $P'$. Es una \\textbf{isometría} si conserva las distancias: así conserva longitudes, ángulos, paralelismo, perímetro y área, y la figura y su imagen son congruentes. Dos figuras tienen la \\textbf{misma orientación} si sus vértices homólogos se recorren en el mismo sentido.",
             definicion="\\overline{P'Q'}=\\overline{PQ}",
             ejemplos=[("Triángulo de perímetro $18$ y área $15$, reflejado.", "Imagen: $\\ro{18}$ y $\\ro{15}$."),
                       ("¿Qué isometría invierte la orientación?", "La \\ro{reflexión axial}.")],
             ilustracion=F.fila([f_tras, f_refl]), n_ej=4, cols=1)
    K.bloque(S(2), "Vectores y traslación",
             "Un \\textbf{vector} $\\vec v=(a,b)$ tiene módulo, dirección y sentido. La \\textbf{traslación} según $\\vec v$ mueve cada punto en ese vector: los segmentos $\\overline{PP'}$ son paralelos y miden $|\\vec v|$. Conserva la orientación y no tiene puntos fijos.",
             definicion="T_{\\vec v}(x,y)=(x+a,\\ y+b)\\qquad|\\vec v|=\\sqrt{a^2+b^2}",
             ejemplos=[("$P(3,-2)$ según $(-5,4)$.", "$P'\\ro{(-2,2)}$."),
                       ("De $P(-2,5)$ a $P'(3,1)$.", "$\\vec v=\\ro{(5,-4)}$.")],
             ilustracion=F.fila([f_vt]), n_ej=4, cols=1)
    K.bloque(S(3), "Reflexión axial",
             "La \\textbf{reflexión} respecto de un eje $L$ asigna a $P$ el punto $P'$ tal que $L$ es la simetral de $\\overline{PP'}$. Los puntos del eje quedan fijos e invierte la orientación (efecto espejo).",
             definicion="R_X:(x,-y)\\quad R_Y:(-x,y)\\quad R_{y=x}:(y,x)\\quad R_{x=k}:(2k-x,\\ y)",
             ejemplos=[("$M(2,3)$ respecto de $x=4$.", "$M'\\ro{(6,3)}$."),
                       ("$P(3,2)$ respecto de $y=x$.", "$\\ro{(2,3)}$.")],
             ilustracion=F.fila([f_refl]), n_ej=4, cols=1)
    K.bloque(S(4), "Simetría central",
             "La \\textbf{simetría central} de centro $C$ asigna a $P$ el punto $P'$ tal que $C$ es el punto medio de $\\overline{PP'}$. Equivale a una rotación de $180^\\circ$, así que conserva la orientación.",
             definicion="S_O(x,y)=(-x,-y)\\qquad S_C(x,y)=(2h-x,\\ 2k-y)",
             ejemplos=[("$R(5,1)$ con centro $C(2,3)$.", "$R'\\ro{(-1,5)}$."),
                       ("$(-5,-3)$ con centro en el origen.", "$\\ro{(5,3)}$.")],
             ilustracion=F.fila([f_cent]), n_ej=4, cols=1)
    K.bloque(S(5), "Rotación",
             "La \\textbf{rotación} de centro $O$ y ángulo $\\alpha$ lleva $P$ a $P'$ con $\\overline{OP'}=\\overline{OP}$ y $\\angle POP'=\\alpha$. Si $\\alpha>0$ gira en sentido antihorario. Conserva la orientación y su único punto fijo es el centro. Con otro centro, se resta el centro, se rota y se vuelve a sumar.",
             definicion="90^\\circ:(-y,x)\\qquad180^\\circ:(-x,-y)\\qquad270^\\circ:(y,-x)",
             ejemplos=[("$A(1,1)$, $B(4,1)$, $C(1,3)$ rotados $90^\\circ$.", "$\\ro{(-1,1)}$, $\\ro{(-1,4)}$, $\\ro{(-3,1)}$."),
                       ("$P(5,3)$, $90^\\circ$, centro $(2,1)$.", "$\\ro{(0,4)}$.")],
             ilustracion=F.fila([f_rot]), n_ej=4, cols=1)
    K.bloque(S(6), "Composición de isometrías",
             "Componer es aplicar una isometría y, a la imagen, otra. El resultado es una isometría, pero el orden importa. Dos traslaciones dan una traslación; dos reflexiones en ejes paralelos, una traslación del doble de la distancia; en ejes que se cortan en ángulo $\\theta$, una rotación de $2\\theta$.",
             definicion="T_{\\vec u}\\circ T_{\\vec w}=T_{\\vec u+\\vec w}\\qquad R_Y\\circ R_X=S_O",
             ejemplos=[("$P(2,5)$: $R_X$ y luego $T_{(-3,1)}$.", "$\\ro{(-1,-4)}$; en orden inverso, $(-1,-6)$."),
                       ("$P(1,2)$ reflejado en $x=3$ y luego en $x=7$.", "Traslación $\\ro{(8,0)}$.")],
             n_ej=4, cols=1)
    K.bloque(S(7), "Simetrías de figuras y teselaciones",
             "Una figura tiene un \\textbf{eje de simetría} si la reflexión en ese eje la deja igual, y un \\textbf{centro de simetría} si la simetría central la deja igual. Una \\textbf{teselación} cubre el plano sin huecos ni superposiciones; solo el triángulo equilátero, el cuadrado y el hexágono regular teselan solos.",
             definicion="\\text{polígono regular de }n\\text{ lados}:\\ n\\text{ ejes; centro si }n\\text{ es par}",
             ejemplos=[("Rectángulo.", "$\\ro{2}$ ejes y centro."),
                       ("Hexágono regular.", "$3\\cdot120^\\circ=\\ro{360^\\circ}$: tesela.")],
             ilustracion=F.fila([forma("iso"), forma("rect"), forma("hex"), mosaico()]), n_ej=4, cols=1)
    K.bloque(S(8), "Problemas",
             "Espejos, giros de ruedas, movimientos de robots y diseños de mosaicos son isometrías. Para resolver, identifica la isometría, escribe su regla en coordenadas y aplícala.",
             definicion="\\text{deslizar}\\to T\\qquad\\text{espejo}\\to R\\qquad\\text{girar}\\to\\text{rotación}",
             ejemplos=[("Robot en $(2,3)$ según $(4,-1)$.", "$\\ro{(6,2)}$."),
                       ("Pelota en $(1,3)$ reflejada en $x=5$.", "$\\ro{(9,3)}$.")],
             n_ej=4, cols=1)

    # ================================================================== Ítems
    s = S
    K.sm(s(1), "B", "¿Qué isometría invierte la orientación de las figuras?", "la reflexión axial",
         [("la traslación", "cree que deslizar invierte"), ("la rotación", "confunde girar con voltear"), ("la simetría central", "cree que es una reflexión")], hab="Representar")
    K.vf(s(1), "B", "Toda isometría conserva el área de las figuras.", True, "Conserva todas las distancias.")
    K.vf(s(1), "M", "Una ampliación al doble es una isometría.", False, "Cambia las distancias.")
    K.sm(s(2), "B", "$P(3,-2)$ trasladado según $(-5,4)$ queda en:", "$(-2,2)$",
         [("$(8,-6)$", "resta el vector"), ("$(-15,-8)$", "multiplica"), ("$(-2,-6)$", "resta la segunda componente")], hab="Representar")
    K.sm(s(2), "M", "El módulo de $(-5,12)$ es:", "$13$",
         [("$7$", "suma las componentes"), ("$17$", "suma sus valores absolutos"), ("$169$", "no saca raíz")], hab="Resolver problemas")
    K.vf(s(2), "M", "Una traslación tiene exactamente un punto fijo.", False, "No tiene puntos fijos.")
    K.sm(s(3), "B", "La imagen de $(3,2)$ por la reflexión respecto del eje $X$ es:", "$(3,-2)$",
         [("$(-3,2)$", "refleja en el eje $Y$"), ("$(2,3)$", "refleja en $y=x$"), ("$(-3,-2)$", "aplica simetría central")], hab="Representar")
    K.sm(s(3), "M", "La imagen de $(2,3)$ por la reflexión respecto de $x=4$ es:", "$(6,3)$",
         [("$(2,5)$", "refleja en $y=4$"), ("$(-2,3)$", "refleja en el eje $Y$"), ("$(4,3)$", "proyecta sobre el eje")], hab="Representar")
    K.vf(s(3), "B", "La reflexión axial conserva la orientación.", False, "La invierte.")
    K.sm(s(4), "M", "La imagen de $R(5,1)$ por la simetría de centro $C(2,3)$ es:", "$(-1,5)$",
         [("$(-5,-1)$", "usa centro en el origen"), ("$(3,-2)$", "resta $R-C$"), ("$(7,4)$", "suma $R+C$")], hab="Representar")
    K.vf(s(4), "B", "La simetría central equivale a una rotación de $180^\\circ$.", True, "Ambas llevan $(x,y)$ a $(-x,-y)$ con centro en el origen.")
    K.sm(s(5), "B", "$P(3,1)$ rotado en $90^\\circ$ con centro en el origen queda en:", "$(-1,3)$",
         [("$(1,-3)$", "gira en sentido horario"), ("$(-3,-1)$", "gira $180^\\circ$"), ("$(1,3)$", "solo intercambia")], hab="Representar")
    K.sm(s(5), "A", "$P(5,3)$ rotado en $90^\\circ$ con centro $C(2,1)$ queda en:", "$(0,4)$",
         [("$(-3,5)$", "usa el origen como centro"), ("$(-2,3)$", "no vuelve a sumar el centro"), ("$(4,0)$", "gira en sentido horario")], hab="Resolver problemas")
    K.vf(s(5), "M", "Una rotación de $-90^\\circ$ equivale a una de $270^\\circ$.", True, "Difieren en $360^\\circ$.")
    K.sm(s(6), "M", "Reflejar $P(1,2)$ en $x=3$ y luego en $x=7$ equivale a la traslación:", "$(8,0)$",
         [("$(4,0)$", "usa la distancia entre ejes"), ("$(10,0)$", "suma los ejes"), ("$(0,8)$", "traslada en vertical")], hab="Argumentar")
    K.sm(s(6), "A", "A $P(2,5)$ se le aplica $T_{(-3,1)}$ y luego $R_X$. Queda en:", "$(-1,-6)$",
         [("$(-1,-4)$", "aplica en el otro orden"), ("$(-1,6)$", "olvida la reflexión"), ("$(1,-6)$", "refleja en el eje $Y$")], hab="Argumentar")
    K.vf(s(6), "M", "La composición de dos traslaciones es una traslación.", True, "Se suman los vectores.")
    K.sm(s(7), "B", "¿Cuántos ejes de simetría tiene un cuadrado?", "$4$",
         [("$2$", "cuenta solo las medianas"), ("$1$", "cuenta uno"), ("$8$", "cuenta lados y vértices")], hab="Representar")
    K.vf(s(7), "A", "El pentágono regular tesela el plano.", False, "$360^\\circ$ no es múltiplo de $108^\\circ$.")
    K.sm(s(8), "M", "Un personaje en $(-2,1)$ salta según $(3,2)$ y luego según $(1,-4)$. Aterriza en:", "$(2,-1)$",
         [("$(4,-2)$", "no parte de $(-2,1)$"), ("$(2,7)$", "suma $+4$"), ("$(-6,-7)$", "resta los vectores")], hab="Modelar")
    K.tp(s(1), "M", "Relaciona cada isometría con lo que la determina.",
         [("traslación", "un vector"), ("reflexión axial", "un eje"), ("simetría central", "un centro"), ("rotación", "centro y ángulo")], ["una razón"])
    K.tp(s(5), "B", "Relaciona cada rotación con centro en el origen con su regla.",
         [("$90^\\circ$", "$(-y,x)$"), ("$180^\\circ$", "$(-x,-y)$"), ("$270^\\circ$", "$(y,-x)$")], ["$(y,x)$"])

    ficha = {"numero": 3, "titulo": "Vectores y transformaciones isométricas",
             "oa": {"numero": "13", "texto": "Describir la posición y el movimiento (traslaciones, rotaciones y reflexiones) de figuras 2D, de manera manual y/o con software educativo, utilizando los vectores para la traslación, los ejes del plano cartesiano como ejes de reflexión y los puntos del plano para las rotaciones."},
             "objetivo": "Reconocer y aplicar traslaciones, reflexiones, simetrías centrales y rotaciones en el plano cartesiano, y componerlas.",
             "indicadores": ["Reconocen isometrías y su efecto en la orientación.", "Usan vectores para trasladar figuras.", "Reflejan figuras respecto de ejes.",
                             "Aplican simetrías centrales y rotaciones de $90^\\circ$, $180^\\circ$ y $270^\\circ$.", "Componen isometrías.", "Reconocen simetrías y teselaciones."],
             "definicion": "Una \\textbf{isometría} es una transformación que conserva las distancias: la figura y su imagen son congruentes.",
             "ejemplo": "La traslación según $(4,2)$ lleva $A(1,1)$ a $A'(5,3)$.", "figuras": []}
    K.escribir(ficha)
    F.escribir()
    registrar_catalogo(COD, {"estado": "migrado", "oa_numero": "OA 13", "oa_oficial": ficha["oa"]["texto"],
                             "oa_resumen": "Traslaciones, reflexiones y rotaciones en el plano cartesiano.",
                             "oa_nota": "Borrador: OA asociado por similitud con las Bases Curriculares de 8° básico; falta contrastarlo con curriculumnacional.cl."})


if __name__ == "__main__":
    iso()
