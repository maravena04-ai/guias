"""Geometría 7.º básico · Circunferencia y círculo.

Fuente: ficha del docente "Circunferencia y círculo" (05_circulo.tex). Los ángulos inscritos y el teorema de Thales de la
semicircunferencia van a 3M-GEO-CIRC; los cálculos que piden Pitágoras o raíces se dejan fuera (en el segmento circular
solo se usa el caso de 90°, o se da el área del triángulo). Las medidas van en el enunciado.
Uso (desde la raíz):  python3 herramientas/fabricas/geo_7b_circ.py  y luego  python3 herramientas/figuras_svg.py"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from algebra_2m import Contenido  # noqa: E402
from geo import Fig  # noqa: E402,F401
from geo import Figuras, _f  # noqa: E402
from geometria_7b import registrar_catalogo  # noqa: E402
from geo_7b_area import dec  # noqa: E402

COD = "7B-GEO-CIRC"
S = lambda k: f"{COD}-{k:02d}"  # noqa: E731
R = lambda t: f"\\ro{{{t}}}"  # noqa: E731


def pi(k, u="", aprox=True):
    """k·π con su aproximación (π ≈ 3,14)."""
    kk = "" if k == 1 else dec(k)
    s = f"{kk}\\pi"
    if aprox:
        s += f"\\approx{dec(round(k * 3.14, 2))}"
    return R(s) + (f"$ {u}$" if u else "")


def T(cuerpo, scale=0.8):
    return f"\\begin{{tikzpicture}}[geo, scale={_f(scale)}]\n{cuerpo}\n\\end{{tikzpicture}}"


O = "\\fill (0,0) circle (1.3pt); \\node[below left, inner sep=2pt] at (0,0) {$O$};"


# ------------------------------------------------------------------ figuras
def f_posicion():
    return T("\\draw[fig] (0,0) circle (1.6); " + O + "\n"
             "\\draw (0,0) -- (30:1.6) node[midway, above] {$r$};\n"
             "\\fill (150:0.8) circle (1.3pt) node[above] {$P$}; \\fill (250:1.6) circle (1.3pt) node[below] {$Q$};\n"
             "\\fill (330:2.4) circle (1.3pt) node[right] {$R$};")


def f_elementos(letras=True):
    """Radio, diámetro, cuerda, arco, secante, tangente y centro con letras a)-g) para identificar."""
    L = (lambda a, b: f"\\node[font=\\small\\bfseries] at {a} {{{b}}};") if letras else (lambda a, b: "")
    return T("\\draw[line width=0.8pt] (0,0) circle (1.6); \\fill (0,0) circle (1.3pt);\n"
             "\\draw (180:1.6) -- (0:1.6); \\draw (0,0) -- (80:1.6); \\draw (205:1.6) -- (265:1.6);\n"
             "\\draw[line width=2pt, naranjo] (15:1.6) arc (15:55:1.6);\n"
             "\\draw ($(140:1.6)!-0.45!(110:1.6)$) -- ($(110:1.6)!-0.6!(140:1.6)$);\n"
             "\\draw ($(315:1.6)+(225:1.3)$) -- ($(315:1.6)+(45:1.3)$); \\fill (315:1.6) circle (1.2pt);\n"
             + L("(0.85,0.18)", "a") + L("(-0.17,0.8)", "b") + L("(235:1.05)", "c") + L("(35:2.0)", "d")
             + L("(125:2.15)", "e") + L("(2.3,-0.15)", "f") + L("(-0.2,-0.25)", "g"), 0.9)


def f_sector(alfa, rot=None, nombre="\\alpha", r_lab=True, solo=False):
    rot = 90 - alfa / 2 if rot is None else rot
    c = "" if solo else "\\draw[thin] (0,0) circle (1.6);\n"
    return T(c + f"\\coordinate (O) at (0,0); \\coordinate (A) at ({_f(rot)}:1.6); \\coordinate (B) at ({_f(rot + alfa)}:1.6);\n"
             f"\\filldraw[fig] (O) -- (A) arc ({_f(rot)}:{_f(rot + alfa)}:1.6) -- cycle; \\fill (O) circle (1.3pt);\n"
             f"\\pic[angx=5mm, \"${nombre}$\"] {{angle=A--O--B}};\n"
             + ("\\path (O) -- node[midway, auto=right, font=\\small] {$r$} (A);" if r_lab else ""))


def f_segmento():
    return T("\\draw[thin] (0,0) circle (1.6); \\coordinate (O) at (0,0); \\coordinate (A) at (-20:1.6); \\coordinate (B) at (70:1.6);\n"
             "\\filldraw[fig] (A) arc (-20:70:1.6) -- cycle; \\draw[aux] (A) -- (O) -- (B); \\fill (O) circle (1.3pt);\n"
             "\\node[below left] at (O) {$O$}; \\node[right] at (A) {$A$}; \\node[above] at (B) {$B$}; \\recto{A}{O}{B}")


def f_corona(alfa=None):
    if alfa is None:
        return T("\\fill[fig] (0,0) circle (1.6); \\filldraw[fill=white, line width=0.8pt] (0,0) circle (0.9); \\draw[line width=0.8pt] (0,0) circle (1.6);\n"
                 "\\fill (0,0) circle (1.3pt); \\draw (0,0) -- (20:1.6) node[pos=0.8, above] {$R$}; \\draw (0,0) -- (250:0.9) node[midway, left] {$r$};")
    a, b = 90 - alfa / 2, 90 + alfa / 2
    return T(f"\\draw[thin] (0,0) circle (1.6); \\draw[thin] (0,0) circle (0.9);\n"
             f"\\filldraw[fig] ({_f(a)}:0.9) -- ({_f(a)}:1.6) arc ({_f(a)}:{_f(b)}:1.6) -- ({_f(b)}:0.9) arc ({_f(b)}:{_f(a)}:0.9) -- cycle;\n"
             f"\\coordinate (O) at (0,0); \\coordinate (A) at ({_f(a)}:0.9); \\coordinate (B) at ({_f(b)}:0.9); \\fill (O) circle (1.3pt);\n"
             f"\\draw[aux] (O) -- (A) (O) -- (B); \\pic[angx=4mm, \"$\\alpha$\"] {{angle=A--O--B}};")


def f_cuad_circ():
    """Cuadrado con círculo inscrito: se sombrea lo que está fuera del círculo."""
    return T("\\filldraw[fig, even odd rule] (-1.4,-1.4) rectangle (1.4,1.4) (0,0) circle (1.4); \\fill (0,0) circle (1.2pt);", 0.8)


def f_cuatro_cuartos():
    return T("\\fill[azul!12] (-1.4,-1.4) rectangle (1.4,1.4);\n"
             "\\foreach \\x/\\y/\\a in {-1.4/-1.4/0, 1.4/-1.4/90, 1.4/1.4/180, -1.4/1.4/270}"
             "{\\filldraw[fill=white, line width=0.8pt] (\\x,\\y) -- ++(\\a:1.4) arc (\\a:\\a+90:1.4) -- cycle;}\n"
             "\\draw[line width=0.8pt] (-1.4,-1.4) rectangle (1.4,1.4);", 0.8)


def f_semicirculos():
    return T("\\filldraw[fig] (2,0) arc (0:180:2) -- (-2,0) arc (180:0:1) -- (0,0) arc (180:0:1) -- cycle;\n"
             "\\fill (-2,0) circle (1.2pt) node[below] {$A$}; \\fill (0,0) circle (1.2pt) node[below] {$M$}; \\fill (2,0) circle (1.2pt) node[below] {$B$};", 0.8)


def f_cuarto():
    """Cuadrado ABCD con un cuarto de círculo de centro A y radio el lado: se sombrea lo que queda fuera."""
    return T("\\filldraw[fig] (2.4,0) -- (2.4,2.4) -- (0,2.4) arc (90:0:2.4) -- cycle; \\draw[line width=0.8pt] (0,0) rectangle (2.4,2.4);\n"
             "\\node[below left] at (0,0) {$A$}; \\node[below right] at (2.4,0) {$B$}; \\node[above right] at (2.4,2.4) {$C$}; \\node[above left] at (0,2.4) {$D$};", 0.7)


def f_rect_semi():
    return T("\\filldraw[fig] (0,0) rectangle (4,2); \\filldraw[fill=white, line width=0.8pt] (0,2) arc (180:360:2) -- cycle;\n"
             "\\node[below left] at (0,0) {$A$}; \\node[below right] at (4,0) {$B$}; \\node[above right] at (4,2) {$C$}; \\node[above left] at (0,2) {$D$};", 0.7)


def f_pista():
    return T("\\filldraw[fig] (0,0) -- (3.2,0) arc (-90:90:0.6) -- (0,1.2) arc (90:270:0.6) -- cycle;\n"
             "\\draw[aux] (0,0) -- (0,1.2) (3.2,0) -- (3.2,1.2);", 1.0)


def f_cuad_inscrito():
    return T("\\draw[line width=0.8pt] (0,0) circle (1.5); \\filldraw[fig] (0:1.5) -- (90:1.5) -- (180:1.5) -- (270:1.5) -- cycle;\n"
             "\\draw[aux] (180:1.5) -- (0:1.5) (90:1.5) -- (270:1.5); \\fill (0,0) circle (1.2pt);", 0.8)


def f_area_pi():
    """Sectores del círculo reordenados alternados: casi un paralelogramo de base πr y altura r."""
    w, h = 0.32, 1.3
    c = []
    for i in range(12):
        x = i * w / 1
        if i % 2 == 0:
            c.append(f"\\filldraw[fill=azul!12, line width=0.6pt] ({_f(x)},0) to[bend right=12] ({_f(x + 2 * w)},0) -- ({_f(x + w)},{_f(h)}) -- cycle;")
        else:
            c.append(f"\\filldraw[fill=naranjo!30, line width=0.6pt] ({_f(x)},{_f(h)}) to[bend left=12] ({_f(x + 2 * w)},{_f(h)}) -- ({_f(x + w)},0) -- cycle;")
    c.append(f"\\draw[thin, |-|] (0,-0.3) -- node[below, font=\\small] {{$\\pi r$}} ({_f(13 * w)},-0.3);")
    c.append(f"\\draw[thin, |-|] ({_f(13 * w + 0.3)},0) -- node[right, font=\\small] {{$r$}} ({_f(13 * w + 0.3)},{_f(h)});")
    return T("\n".join(c), 1.0)


def circ():
    K = Contenido(COD, "contenido/geometria/7B/circ", "Circunferencia y círculo", "Circunferencia y círculo (OA 12)",
                  "Elementos, número $\\pi$, longitud de la circunferencia, área del círculo, sectores, segmentos, coronas y regiones sombreadas",
                  "OA 12")
    F = Figuras(COD)

    # ================================================================== 1. Circunferencia, círculo, posición
    fpos = F.m(f_posicion())
    L = [("B", f"Una circunferencia tiene radio ${r}$ cm. Un punto está a ${d}$ cm del centro. ¿Es interior, exterior o está sobre la circunferencia?",
          f"${d}{s}{r}$: " + R(t) + ".") for r, d, s, t in ((5, 3, "<", "interior"), (5, "7{,}2", ">", "exterior"), (6, 6, "=", "sobre la circunferencia"), (4, "3{,}9", "<", "interior"))]
    L += [("B", "En la figura, $\\overline{OP}<r$, $\\overline{OQ}=r$ y $\\overline{OR}>r$. ¿Qué puntos pertenecen al círculo?\\\\" + fpos, R("$P$ y $Q$") + "."),
          ("M", "¿Qué puntos de la figura pertenecen a la circunferencia? ¿Y cuáles al círculo pero no a la circunferencia?\\\\" + fpos, "A la circunferencia, solo " + R("$Q$") + "; al círculo pero no a la circunferencia, " + R("$P$") + "."),
          ("M", "Explica la diferencia entre circunferencia y círculo.", "La circunferencia es la " + R("línea") + " de puntos a distancia $r$ del centro; el círculo es la " + R("región") + " formada por ella y su interior."),
          ("M", "¿Por qué es incorrecto hablar del «área de una circunferencia»?", "Porque la circunferencia es una línea: tiene " + R("longitud") + ", no área."),
          ("M", "Un punto está a $8$ cm del centro de una circunferencia de diámetro $14$ cm. ¿Dónde está?", "$r=7$ y $8>7$: es " + R("exterior") + "."),
          ("M", "Con un compás se traza una circunferencia de $3$ cm de radio. ¿A qué distancia del centro queda cada punto trazado?", R("A $3$ cm") + ": la abertura del compás no cambia."),
          ("A", "Los puntos $A$, $B$ y $C$ están a $4$, $6$ y $9$ cm de $O$. ¿Qué radios puede tener una circunferencia de centro $O$ que deje a $A$ y $B$ dentro y a $C$ fuera?", "Cualquier " + R("$r$ con $6<r<9$") + " cm."),
          ("A", "¿Cuántas circunferencias de radio $5$ cm pasan por un punto dado? ¿Cuántas tienen centro en él?", R("Infinitas") + " pasan por él; con centro en él, " + R("una sola") + "."),
          ("A", "Un perro está atado con una cuerda de $4$ m a una estaca. Describe la región donde puede moverse.", "Un " + R("círculo de radio $4$ m") + " con centro en la estaca."),
          ("A", "Un punto está a $2r$ del centro de una circunferencia de radio $r$. Si el radio se triplica, ¿cómo cambia la posición del punto?", "Antes era exterior ($2r>r$); ahora $2r<3r$: queda " + R("interior") + ".")]
    L.append(("B", "Una circunferencia tiene radio $3$ cm. ¿A qué distancia del centro están sus puntos?", R("A $3$ cm") + "."))
    K.seccion("Circunferencia, círculo y posición de un punto", S(1), "practica",
              "Compara la distancia al centro con el radio.", L, cols=1, cols_sol=1, hab="Representar")

    # ================================================================== 2. Elementos
    fel = F.m(f_elementos())
    L = [("B", "En la figura, ¿qué elemento es el segmento $a$?\\\\" + fel, "Un " + R("diámetro") + "."),
         ("B", "En la figura, ¿qué elementos son $b$, $c$ y $d$?\\\\" + fel, R("Radio, cuerda y arco") + "."),
         ("B", "En la figura, ¿qué son las rectas $e$ y $f$, y el punto $g$?\\\\" + fel, R("Secante, tangente y centro") + "."),
         ("B", "Si el radio mide $7$ cm, ¿cuánto mide el diámetro?", R(14) + " cm"),
         ("M", "Si el diámetro mide $15$ cm, ¿cuánto mide el radio?", R("7{,}5") + " cm"),
         ("M", "¿Es el diámetro una cuerda? ¿Es toda cuerda un diámetro?", R("Sí") + ", es la cuerda que pasa por el centro; " + R("no") + ", la mayoría no pasa por el centro."),
         ("M", "Una recta está a $3$ cm del centro de una circunferencia de radio $5$ cm. ¿Es secante, tangente o exterior?", "$3<5$: " + R("secante") + "."),
         ("M", "¿Qué ángulo forman la tangente y el radio en el punto de tangencia?", "Un ángulo " + R("recto") + "."),
         ("M", "Una recta tangente a una circunferencia de radio $6$ cm, ¿a qué distancia está del centro?", R(6) + " cm"),
         ("A", "¿Cuál es la cuerda más larga de una circunferencia de radio $9$ cm? ¿Cuánto mide?", "El " + R("diámetro, de $18$ cm") + "."),
         ("A", "Un radio perpendicular a una cuerda de $16$ cm la corta. ¿En qué partes la divide?", "En dos partes iguales de " + R("$8$ cm") + "."),
         ("A", "Desde un punto exterior $P$ se trazan las tangentes $\\overline{PT_1}$ y $\\overline{PT_2}$. Si $\\overline{PT_1}=12$ cm, ¿cuánto mide $\\overline{PT_2}$?", R(12) + " cm: las tangentes desde un punto exterior son iguales."),
         ("A", "En una circunferencia, dos cuerdas son congruentes y una determina un ángulo del centro de $70^\\circ$. ¿Qué ángulo del centro determina la otra?", R("$70^\\circ$") + ".")]
    L.append(("B", "¿Cómo se llama el segmento que une el centro con un punto de la circunferencia?", "El " + R("radio") + "."))
    K.seccion("Elementos de la circunferencia", S(2), "practica",
              "Reconoce cada elemento y usa sus propiedades.", L, cols=1, cols_sol=1, hab="Representar")

    # ================================================================== 3. π y longitud
    L = [("B", f"Calcula la longitud de una circunferencia de radio ${r}$ cm.", "$P=2\\pi\\cdot" + str(r) + "=" + pi(2 * r) + "$ cm") for r in (5, 3, 10)]
    L += [("B", "Calcula la longitud de una circunferencia de diámetro $14$ m.", "$P=\\pi\\cdot14=" + pi(14) + "$ m"),
          ("M", "Una circunferencia mide $18\\pi$ cm. ¿Cuál es su radio?", "$r=\\dfrac{18\\pi}{2\\pi}=" + R(9) + "$ cm"),
          ("M", "Una circunferencia mide $20\\pi$ cm. ¿Cuál es su diámetro?", R(20) + " cm"),
          ("M", "Una circunferencia mide $31{,}4$ cm. Con $\\pi\\approx3{,}14$, ¿cuál es su radio?", "$d=10$: $r=" + R(5) + "$ cm"),
          ("M", "Una tapa de frasco mide $25{,}1$ cm de contorno y $8$ cm de diámetro. Calcula $P\\div d$. ¿Qué número aparece?", "$\\approx3{,}14$: el número " + R("$\\pi$") + "."),
          ("M", "Una rueda de radio $35$ cm, ¿cuánto avanza en una vuelta?", "$70\\pi\\approx" + R("219{,}8") + "$ cm"),
          ("M", "¿Es $\\pi$ igual a $3{,}14$? Explica.", R("No") + ": $\\pi$ es irracional, $3{,}14$ es solo una aproximación."),
          ("A", "Una rueda de bicicleta de $35$ cm de radio da $100$ vueltas. ¿Cuántos metros avanza?", "$100\\cdot70\\pi$ cm $=70\\pi\\approx" + R("219{,}8") + "$ m"),
          ("A", "Una pista está formada por un rectángulo de $80$ m de largo y dos semicírculos de $30$ m de diámetro en sus extremos. ¿Cuánto mide una vuelta por el borde?\\\\" + F.m(f_pista()),
           "$160+30\\pi\\approx" + R("254{,}2") + "$ m"),
          ("A", "Si el radio de una circunferencia aumenta $1$ m, ¿cuánto aumenta su longitud?", "$2\\pi(r+1)-2\\pi r=" + R("2\\pi\\approx6{,}28") + "$ m, sea cual sea $r$."),
          ("A", "¿Cuántas vueltas da una rueda de $50$ cm de diámetro para recorrer $1{.}570$ m? Usa $\\pi\\approx3{,}14$.", "Una vuelta: $157$ cm; $157{.}000\\div157=" + R("1{.}000") + "$ vueltas.")]
    L.append(("B", "Calcula la longitud de una circunferencia de diámetro $8$ cm.", "$" + pi(8) + "$ cm"))
    K.seccion("El número $\\pi$ y la longitud de la circunferencia", S(3), "practica",
              "Usa $P=2\\pi r=\\pi d$. Expresa en función de $\\pi$ y aproxima con $\\pi\\approx3{,}14$.", L, cols=1, cols_sol=1, hab="Resolver problemas")

    # ================================================================== 4. Área del círculo
    L = [("B", f"Calcula el área de un círculo de radio ${r}$ cm.", f"$A=\\pi\\cdot{r}^2=" + pi(r * r) + "$ cm$^2$") for r in (6, 3, 8)]
    L += [("B", "Calcula el área de un círculo de diámetro $10$ cm.", "$r=5$: $A=" + pi(25) + "$ cm$^2$"),
          ("M", "Un círculo tiene área $49\\pi$ m$^2$. Calcula su radio y su perímetro.", "$r=" + R(7) + "$ m y $P=" + pi(14, aprox=False) + "$ m"),
          ("M", "Un círculo tiene área $144\\pi$ cm$^2$. ¿Cuál es su radio?", R(12) + " cm"),
          ("M", "El área de un círculo es $78{,}5$ cm$^2$. Con $\\pi\\approx3{,}14$, calcula su radio y su perímetro.", "$r^2=25$: $r=" + R(5) + "$ cm y $P=" + R("31{,}4") + "$ cm"),
          ("M", "Una circunferencia mide $30\\pi$ cm. Calcula el área del círculo.", "$r=15$: $A=" + pi(225) + "$ cm$^2$"),
          ("M", "Calcula el área de un semicírculo de radio $4$ cm.", "$\\dfrac{16\\pi}{2}=" + pi(8) + "$ cm$^2$"),
          ("M", "Explica por qué $A=\\pi r^2$: el círculo se corta en sectores que se reordenan alternados.\\\\" + F.m(f_area_pi()),
           "Se forma casi un paralelogramo de base " + R("$\\pi r$") + " (media circunferencia) y altura " + R("$r$") + ": $A=\\pi r\\cdot r=\\pi r^2$."),
          ("A", "¿Cuántas veces mayor es el área de una pizza de $40$ cm de diámetro que la de una de $20$ cm?", R(4) + " veces: el radio se duplica y el área se multiplica por $2^2$."),
          ("A", "¿Cuántas veces mayor es el área de un círculo de radio $12$ cm que la de uno de radio $4$ cm?", "El radio se triplica: " + R(9) + " veces."),
          ("A", "Un error común con $d=10$ es calcular $A=100\\pi$. ¿Cuál es el error y cuál es el área correcta?", "Usó el diámetro como radio: $A=" + pi(25, aprox=False) + "$."),
          ("A", "Una circunferencia mide $12\\pi$ cm. ¿Qué área tiene la mitad del círculo?", "$r=6$: $\\dfrac{36\\pi}{2}=" + pi(18) + "$ cm$^2$")]
    L.append(("B", "Calcula el área de un círculo de radio $10$ m.", "$" + pi(100) + "$ m$^2$"))
    K.seccion("Área del círculo", S(4), "practica",
              "Usa $A=\\pi r^2$. Si te dan el diámetro, calcula antes el radio.", L, cols=1, cols_sol=1, hab="Resolver problemas")

    # ================================================================== 5. Arco y sector
    L = []
    for r, a, (fl, fa) in ((6, 120, (4, 12)), (12, 90, (6, 36)), (10, 72, (4, 20)), (9, 40, (2, 9))):
        L.append(("B" if a in (120, 90) else "M", f"Calcula la longitud del arco y el área del sector de radio ${r}$ cm y $\\alpha={a}^\\circ$.\\\\" + F.m(f_sector(a)),
                  "$\\ell=" + pi(fl, aprox=False) + "$ cm y $A=" + pi(fa, aprox=False) + "$ cm$^2$"))
    L += [("B", "¿Qué fracción del círculo es un sector de $45^\\circ$?", "$\\dfrac{45}{360}=" + R("\\dfrac18") + "$"),
          ("B", "¿Qué fracción del círculo es un sector de $60^\\circ$?", "$" + R("\\dfrac16") + "$"),
          ("M", "Calcula el perímetro de un sector de radio $6$ cm y ángulo $120^\\circ$.", "$12+4\\pi\\approx" + R("24{,}56") + "$ cm"),
          ("M", "Un arco de una circunferencia de radio $9$ cm mide $3\\pi$ cm. ¿Cuál es su ángulo del centro?", "$\\dfrac{\\alpha}{360}\\cdot18\\pi=3\\pi\\Rightarrow\\alpha=" + R("60^\\circ") + "$"),
          ("M", "Un sector de radio $10$ cm tiene área $25\\pi$ cm$^2$. ¿Cuál es su ángulo del centro?", "Es la cuarta parte de $100\\pi$: $\\alpha=" + R("90^\\circ") + "$"),
          ("A", "El minutero de un reloj mide $12$ cm. ¿Qué distancia recorre su punta en $20$ minutos y qué área barre?", "$120^\\circ$: $\\ell=" + pi(8) + "$ cm y $A=" + pi(48) + "$ cm$^2$"),
          ("A", "Una pizza de $30$ cm de diámetro se corta en $8$ trozos iguales. Calcula el área y el perímetro de cada trozo.", "$A=\\dfrac{225\\pi}{8}\\approx" + R("88{,}3") + "$ cm$^2$ y $P=30+\\dfrac{15\\pi}{4}\\approx" + R("41{,}8") + "$ cm"),
          ("A", "Un aspersor riega un sector de $120^\\circ$ y $6$ m de alcance. ¿Qué área riega? ¿Cuántos aspersores cubren un círculo completo?", "$12\\pi\\approx" + R("37{,}68") + "$ m$^2$ y " + R(3) + " aspersores."),
          ("A", "Muestra que el área de un sector es $A_s=\\dfrac{\\ell\\cdot r}{2}$, usando un sector de radio $6$ y $\\ell=4\\pi$.", "$\\dfrac{4\\pi\\cdot6}{2}=" + R("12\\pi") + "$, igual que $\\dfrac13\\cdot36\\pi$.")]
    L.append(("B", "¿Qué fracción del círculo es un sector de $180^\\circ$? ¿Cómo se llama?", "$" + R("\\dfrac12") + "$" + ": un " + R("semicírculo") + "."))
    K.seccion("Arco y sector circular", S(5), "practica",
              "Usa la fracción $\\dfrac{\\alpha}{360^\\circ}$: $\\ell=\\dfrac{\\alpha}{360^\\circ}\\cdot2\\pi r$ y $A_s=\\dfrac{\\alpha}{360^\\circ}\\cdot\\pi r^2$.", L, cols=1, cols_sol=1, hab="Resolver problemas")

    # ================================================================== 6. Segmento, corona, trapecio circular
    fseg, fco, ftc = F.m(f_segmento()), F.m(f_corona()), F.m(f_corona(60))
    L = [("B", "Calcula el área de la corona circular si $R=5$ cm y $r=3$ cm.\\\\" + fco, "$\\pi(25-9)=" + pi(16) + "$ cm$^2$"),
         ("B", "Calcula el área de una corona de radios $10$ cm y $6$ cm.", "$" + pi(64) + "$ cm$^2$"),
         ("B", "Calcula el área de una corona de radios $4$ cm y $2$ cm.", "$" + pi(12) + "$ cm$^2$"),
         ("B", "¿Qué región limita una cuerda y el arco que ella subtiende?", "Un " + R("segmento circular") + "."),
         ("M", "El ángulo $AOB$ es recto y $r=4$ cm. Calcula el área del segmento circular.\\\\" + fseg, "$4\\pi-8\\approx" + R("4{,}56") + "$ cm$^2$"),
         ("M", "Calcula el área del segmento circular de radio $6$ cm y ángulo del centro $90^\\circ$.", "$9\\pi-18\\approx" + R("10{,}26") + "$ cm$^2$"),
         ("M", "Calcula el área del trapecio circular si $R=6$ cm, $r=3$ cm y $\\alpha=60^\\circ$.\\\\" + ftc, "$\\dfrac16\\pi(36-9)=" + pi(4.5) + "$ cm$^2$"),
         ("M", "Una plaza circular de $20$ m de radio tiene un camino de $2$ m de ancho alrededor, por fuera. Calcula el área del camino.", "$\\pi(22^2-20^2)=" + pi(84) + "$ m$^2$"),
         ("M", "Un segmento de $60^\\circ$ está en un círculo de radio $6$ cm; el triángulo $AOB$ tiene área $15{,}59$ cm$^2$. Calcula el área del segmento.", "$6\\pi-15{,}59\\approx" + R("3{,}25") + "$ cm$^2$"),
         ("A", "Una corona tiene área $33\\pi$ cm$^2$ y radio exterior $7$ cm. ¿Cuál es el radio interior?", "$49-r^2=33$: $r=" + R(4) + "$ cm"),
         ("A", "Calcula el perímetro del segmento circular de $90^\\circ$ cuya cuerda mide $5{,}66$ cm, en un círculo de radio $4$ cm.", "$2\\pi+5{,}66\\approx" + R("11{,}94") + "$ cm"),
         ("A", "Un trapecio circular de $90^\\circ$ tiene radios $8$ cm y $4$ cm. Calcula su área y su perímetro.", "$A=" + pi(12) + "$ cm$^2$ y $P=8+4\\pi+2\\pi\\approx" + R("26{,}84") + "$ cm"),
         ("A", "¿Qué fracción del área de la corona de radios $6$ y $3$ cm es el trapecio circular de $60^\\circ$?", "$" + R("\\dfrac16") + "$" + ": $4{,}5\\pi$ de $27\\pi$.")]
    L.append(("B", "¿Cómo se llama la región entre dos circunferencias concéntricas?", "Una " + R("corona circular") + "."))
    K.seccion("Segmento circular, corona y trapecio circular", S(6), "practica",
              "Segmento: sector menos triángulo. Corona: $\\pi(R^2-r^2)$. Trapecio circular: la fracción $\\dfrac{\\alpha}{360^\\circ}$ de la corona.", L, cols=1, cols_sol=1, hab="Resolver problemas")

    # ================================================================== 7. Regiones sombreadas
    L = [("B", "El círculo es tangente a los lados del cuadrado de lado $4$ cm. Calcula el área sombreada.\\\\" + F.m(f_cuad_circ()), "$16-4\\pi\\approx" + R("3{,}44") + "$ cm$^2$"),
         ("B", "El cuadrado mide $4$ cm de lado y en cada vértice hay un cuarto de círculo de radio $2$ cm. Calcula el área sombreada.\\\\" + F.m(f_cuatro_cuartos()),
          "Los cuatro cuartos forman un círculo: $16-4\\pi\\approx" + R("3{,}44") + "$ cm$^2$"),
         ("B", "Calcula el área de un círculo de radio $5$ cm al que se le quita otro de radio $2$ cm.", "$" + pi(21) + "$ cm$^2$"),
         ("B", "Un cuadrado de $10$ cm de lado tiene un círculo inscrito. ¿Qué área del cuadrado queda fuera del círculo?", "$100-25\\pi\\approx" + R("21{,}5") + "$ cm$^2$"),
         ("M", "$\\overline{AB}=12$ cm y $M$ es su punto medio. Calcula el área sombreada entre el semicírculo grande y los dos pequeños.\\\\" + F.m(f_semicirculos()),
          "$18\\pi-9\\pi=" + pi(9) + "$ cm$^2$"),
         ("M", "Calcula el perímetro de la región sombreada del ejercicio anterior.", "$6\\pi+3\\pi+3\\pi=" + pi(12) + "$ cm"),
         ("M", "El cuadrado $ABCD$ mide $6$ cm de lado y el arco tiene centro $A$. Calcula el área sombreada.\\\\" + F.m(f_cuarto()), "$36-9\\pi\\approx" + R("7{,}74") + "$ cm$^2$"),
         ("M", "El rectángulo $ABCD$ mide $12$ cm por $6$ cm y el semicírculo tiene diámetro $\\overline{DC}$. Calcula el área sombreada.\\\\" + F.m(f_rect_semi()), "$72-18\\pi\\approx" + R("15{,}48") + "$ cm$^2$"),
         ("M", "Calcula el área de la pista del ejercicio de longitud: rectángulo de $80$ m por $30$ m con dos semicírculos de $30$ m de diámetro.", "$2{.}400+225\\pi\\approx" + R("3{.}106{,}5") + "$ m$^2$"),
         ("A", "Un cuadrado está inscrito en un círculo de radio $5$ cm (sus diagonales son diámetros). Calcula el área del círculo que queda fuera del cuadrado.\\\\" + F.m(f_cuad_inscrito()),
          "Cuadrado: $\\dfrac{10\\cdot10}{2}=50$; $25\\pi-50\\approx" + R("28{,}5") + "$ cm$^2$"),
         ("A", "Calcula el perímetro de la región sombreada del cuadrado $ABCD$ de lado $6$ cm con el arco de centro $A$.", "$6+6+3\\pi\\approx" + R("21{,}42") + "$ cm"),
         ("A", "Calcula el perímetro de la región sombreada del rectángulo de $12\\times6$ cm con el semicírculo.", "$12+6+6+6\\pi\\approx" + R("42{,}84") + "$ cm"),
         ("A", "En un cuadrado de $8$ cm de lado se dibujan cuatro semicírculos hacia adentro sobre sus lados. Las regiones donde se superponen forman una flor. Calcula su área.",
          "$4$ semicírculos menos el cuadrado: $4\\cdot8\\pi-64=32\\pi-64\\approx" + R("36{,}48") + "$ cm$^2$")]
    L.append(("B", "Calcula el área de un semicírculo de radio $6$ cm.", "$" + pi(18) + "$ cm$^2$"))
    K.seccion("Regiones sombreadas", S(7), "problema_rutinario",
              "Calcula el área de la región sombreada sumando o restando áreas conocidas.", L, cols=1, cols_sol=1, hab="Modelar")

    # ================================================================== 8. Problemas
    L = [("B", "Una mesa circular tiene $1{,}2$ m de diámetro. ¿Cuánto mide su borde?", "$1{,}2\\pi\\approx" + R("3{,}77") + "$ m"),
         ("B", "Un jardín circular tiene $3$ m de radio. ¿Qué área tiene?", "$" + pi(9) + "$ m$^2$"),
         ("B", "Una moneda tiene $2$ cm de diámetro. ¿Cuál es su área?", "$" + pi(1) + "$ cm$^2$"),
         ("B", "¿Cuánta cinta se necesita para rodear una torta de $24$ cm de diámetro?", "$" + pi(24) + "$ cm"),
         ("M", "El minutero de un reloj mide $15$ cm. ¿Qué distancia recorre su punta en $45$ minutos?", "$\\dfrac34\\cdot30\\pi=" + pi(22.5) + "$ cm"),
         ("M", "¿Cuántas vueltas da una rueda de $35$ cm de radio para recorrer $1$ km? Usa $\\pi\\approx3{,}14$.", "$100{.}000\\div219{,}8\\approx" + R(455) + "$ vueltas"),
         ("M", "Una pizza de $30$ cm de diámetro cuesta \\$$9{.}000$ y una de $20$ cm cuesta \\$$5{.}000$. ¿Cuál conviene, por cm$^2$?", "$225\\pi$ contra $100\\pi$: la grande cuesta $\\approx\\$12{,}7$ y la chica $\\approx\\$15{,}9$ por cm$^2$. Conviene la " + R("grande") + "."),
         ("M", "Se quiere cercar un estanque circular de $5$ m de radio con $3$ vueltas de alambre. ¿Cuántos metros se necesitan?", "$3\\cdot10\\pi\\approx" + R("94{,}2") + "$ m"),
         ("A", "Con $31{,}4$ m de cerca se encierra un terreno circular o uno cuadrado. ¿Cuál tiene más área? Usa $\\pi\\approx3{,}14$.", "Círculo: $r=5$, $78{,}5$ m$^2$; cuadrado: lado $7{,}85$, $61{,}6$ m$^2$. El " + R("círculo") + "."),
         ("A", "Un tubo de $10$ cm de radio exterior tiene paredes de $1$ cm. ¿Qué área tiene su corte transversal?", "$\\pi(100-81)=" + pi(19) + "$ cm$^2$"),
         ("A", "Una cabra está atada a la esquina de un galpón rectangular con una cuerda de $6$ m; solo puede comer pasto fuera del galpón. ¿Qué área puede recorrer?", "Tres cuartos de círculo: $27\\pi\\approx" + R("84{,}78") + "$ m$^2$"),
         ("A", "Un CD tiene $12$ cm de diámetro y un agujero de $1{,}5$ cm de diámetro. ¿Cuál es el área de su cara?", "$\\pi(36-0{,}5625)\\approx" + R("111{,}27") + "$ cm$^2$")]
    L.append(("B", "Un plato tiene $10$ cm de radio. ¿Cuál es su área?", "$" + pi(100) + "$ cm$^2$"))
    K.seccion("Problemas de aplicación", S(8), "problema_rutinario",
              "Resuelve decidiendo si se pide una longitud o un área. Usa $\\pi\\approx3{,}14$ cuando se pida aproximar.", L, cols=1, cols_sol=1, hab="Modelar")

    # ================================================================== Teoría
    K.bloque(S(1), "Circunferencia y círculo",
             "La \\textbf{circunferencia} de centro $O$ y radio $r$ es el conjunto de todos los puntos del plano que están a la distancia $r$ de $O$: es una línea curva cerrada. El \\textbf{círculo} es la región formada por la circunferencia y su interior. Un punto $P$ es interior si $\\overline{OP}<r$, está sobre la circunferencia si $\\overline{OP}=r$ y es exterior si $\\overline{OP}>r$.",
             definicion="\\text{circunferencia}=\\{P:\\ \\overline{OP}=r\\}\\qquad\\text{círculo}=\\{P:\\ \\overline{OP}\\leq r\\}",
             ejemplos=[("$r=5$ cm; $A$, $B$ y $C$ a $3$, $5$ y $7{,}2$ cm de $O$.", "$A$ \\ro{interior}, $B$ \\ro{sobre} y $C$ \\ro{exterior}."),
                       ("¿Qué mide una circunferencia y qué mide un círculo?", "Longitud y \\ro{área}.")],
             observacion=["A la circunferencia le corresponde una longitud y al círculo, un área. Es incorrecto hablar del «área de una circunferencia»."],
             ilustracion=F.fila([f_posicion()]), n_ej=4, cols=1)
    K.bloque(S(2), "Elementos de la circunferencia",
             "\\textbf{Radio}: segmento del centro a la circunferencia. \\textbf{Cuerda}: segmento entre dos puntos de la circunferencia. \\textbf{Diámetro}: cuerda que pasa por el centro. \\textbf{Arco}: parte de la circunferencia entre dos puntos. \\textbf{Ángulo del centro}: vértice en el centro y lados que son radios. \\textbf{Secante}: recta que la corta en dos puntos. \\textbf{Tangente}: recta con un único punto común.",
             definicion="d=2r\\qquad\\text{tangente}\\perp\\text{radio}",
             ejemplos=[("Recta a $3$ cm del centro, $r=5$ cm.", "$3<5$: \\ro{secante}."),
                       ("Diámetro de $15$ cm.", "$r=\\ro{7{,}5}$ cm.")],
             importante=["El diámetro es la cuerda más larga. El radio perpendicular a una cuerda la divide en dos partes iguales. Las dos tangentes desde un punto exterior miden lo mismo."],
             ilustracion=F.fila([f_elementos(False)]), n_ej=4, cols=1)
    K.bloque(S(3), "El número $\\pi$ y la longitud de la circunferencia",
             "En toda circunferencia, el cociente entre su longitud y su diámetro es constante: es el número $\\pi=3{,}14159\\ldots$, que es irracional. En los cálculos se deja expresado o se usa $\\pi\\approx3{,}14$.",
             definicion="\\pi=\\dfrac{P}{d}\\qquad P=\\pi d=2\\pi r",
             ejemplos=[("Radio $5$ cm.", "$P=10\\pi\\approx\\ro{31{,}4}$ cm."),
                       ("$P=18\\pi$ cm.", "$r=\\ro{9}$ cm.")],
             n_ej=4, cols=1)
    K.bloque(S(4), "Área del círculo",
             "Si el círculo se divide en muchos sectores iguales y se reordenan alternados, se obtiene casi un paralelogramo de base $\\pi r$ (media circunferencia) y altura $r$. Si el radio se multiplica por $k$, el área se multiplica por $k^2$.",
             definicion="A=\\pi r^2",
             ejemplos=[("Radio $6$ cm.", "$A=36\\pi\\approx\\ro{113{,}04}$ cm$^2$."),
                       ("Diámetro $10$.", "$r=5$ y $A=\\ro{25\\pi}$, no $100\\pi$.")],
             ilustracion=F.fila([f_area_pi()]), n_ej=4, cols=1)
    K.bloque(S(5), "Arco y sector circular",
             "Un \\textbf{sector circular} es la región limitada por dos radios y el arco entre ellos. Su ángulo del centro $\\alpha$ indica qué fracción del círculo es: $\\dfrac{\\alpha}{360^\\circ}$. La longitud del arco y el área del sector son directamente proporcionales a $\\alpha$.",
             definicion="\\ell=\\dfrac{\\alpha}{360^\\circ}\\cdot2\\pi r\\qquad A_s=\\dfrac{\\alpha}{360^\\circ}\\cdot\\pi r^2\\qquad P_s=2r+\\ell",
             ejemplos=[("Radio $6$ cm y $\\alpha=120^\\circ$.", "$\\ell=\\ro{4\\pi}$ cm y $A_s=\\ro{12\\pi}$ cm$^2$."),
                       ("Arco de $3\\pi$ en $r=9$.", "$\\alpha=\\ro{60^\\circ}$.")],
             ilustracion=F.fila([f_sector(120, r_lab=True)]), n_ej=4, cols=1)
    K.bloque(S(6), "Segmento circular, corona y trapecio circular",
             "Un \\textbf{segmento circular} es la región limitada por una cuerda y su arco: su área es la del sector menos la del triángulo $AOB$. Una \\textbf{corona} es la región entre dos circunferencias concéntricas de radios $R>r$. Un \\textbf{trapecio circular} es la parte de una corona limitada por dos radios.",
             definicion="A_{\\text{seg}}=A_{\\text{sector}}-A_{\\triangle AOB}\\qquad A_{\\text{corona}}=\\pi(R^2-r^2)",
             ejemplos=[("Segmento de $90^\\circ$ con $r=4$.", "$4\\pi-8\\approx\\ro{4{,}56}$ cm$^2$."),
                       ("Corona de radios $5$ y $3$.", "$\\ro{16\\pi}$ cm$^2$.")],
             ilustracion=F.fila([f_segmento(), f_corona(), f_corona(60)]), n_ej=4, cols=1)
    K.bloque(S(7), "Regiones sombreadas",
             "Para calcular un área sombreada se identifica qué figuras conocidas la forman y se suman o restan sus áreas. Para el perímetro se suman los tramos rectos y los arcos del contorno.",
             definicion="A_{\\text{sombreada}}=A_{\\text{figura}}-A_{\\text{lo que no se sombrea}}",
             ejemplos=[("Cuadrado de lado $4$ con cuatro cuartos de círculo de radio $2$.", "$16-4\\pi\\approx\\ro{3{,}44}$ cm$^2$."),
                       ("Semicírculo de diámetro $12$ menos dos de diámetro $6$.", "$\\ro{9\\pi}$ cm$^2$.")],
             ilustracion=F.fila([f_cuatro_cuartos(), f_semicirculos()]), n_ej=4, cols=1)
    K.bloque(S(8), "Problemas",
             "En los problemas con círculos, decide si se pide una longitud (borde, vueltas, distancia recorrida) o un área (superficie). Expresa el resultado en función de $\\pi$ y aproxima solo al final.",
             definicion="\\text{borde}\\to2\\pi r\\qquad\\text{superficie}\\to\\pi r^2",
             ejemplos=[("Rueda de radio $35$ cm, $100$ vueltas.", "$7{.}000\\pi$ cm $\\approx\\ro{219{,}8}$ m."),
                       ("Plaza de radio $20$ m con camino de $2$ m.", "$\\ro{84\\pi}$ m$^2$.")],
             n_ej=4, cols=1)

    # ================================================================== Ítems
    s = S
    K.sm(s(1), "B", "Un punto está a $7$ cm del centro de una circunferencia de radio $5$ cm. El punto es:", "exterior",
         [("interior", "compara al revés"), ("sobre la circunferencia", "confunde con el diámetro"), ("el centro", "no compara con el radio")], hab="Representar")
    K.vf(s(1), "B", "La circunferencia es una línea y el círculo es una región.", True, "El círculo incluye el interior.")
    K.vf(s(1), "M", "Un punto a distancia $5$ del centro de una circunferencia de radio $4$ es interior.", False, "$5>4$: es exterior.")
    K.sm(s(2), "B", "La cuerda que pasa por el centro se llama:", "diámetro",
         [("radio", "va del centro a la circunferencia"), ("secante", "es una recta"), ("arco", "es una parte de la circunferencia")], hab="Representar")
    K.vf(s(2), "M", "Una recta tangente corta a la circunferencia en dos puntos.", False, "Tiene un único punto común.")
    K.sm(s(2), "M", "Una recta está a $3$ cm del centro de una circunferencia de radio $3$ cm. La recta es:", "tangente",
         [("secante", "cree que $d<r$"), ("exterior", "cree que $d>r$"), ("un diámetro", "confunde recta con cuerda")], hab="Representar")
    K.sm(s(3), "B", "La longitud de una circunferencia de radio $5$ cm es:", "$10\\pi$ cm",
         [("$5\\pi$ cm", "usa el radio como diámetro"), ("$25\\pi$ cm", "calcula el área"), ("$10$ cm", "olvida $\\pi$")], hab="Resolver problemas")
    K.sm(s(3), "M", "Si una circunferencia mide $18\\pi$ cm, su radio mide:", "$9$ cm",
         [("$18$ cm", "da el diámetro"), ("$36$ cm", "multiplica por $2$"), ("$3$ cm", "saca raíz")], hab="Resolver problemas")
    K.vf(s(3), "B", "$\\pi$ es igual a $3{,}14$.", False, "$3{,}14$ es una aproximación; $\\pi$ es irracional.")
    K.sm(s(4), "B", "El área de un círculo de diámetro $10$ cm es:", "$25\\pi$ cm$^2$",
         [("$100\\pi$ cm$^2$", "usa el diámetro como radio"), ("$10\\pi$ cm$^2$", "calcula la longitud"), ("$20\\pi$ cm$^2$", "multiplica el radio por $4$")], hab="Resolver problemas")
    K.sm(s(4), "A", "La pizza de $40$ cm de diámetro tiene, respecto de la de $20$ cm:", "$4$ veces el área",
         [("el doble del área", "aplica el factor del radio"), ("$8$ veces el área", "eleva al cubo"), ("la misma área", "no relaciona radio y área")], hab="Argumentar")
    K.vf(s(4), "M", "Si el radio de un círculo se duplica, su área se duplica.", False, "Se multiplica por $4$.")
    K.sm(s(5), "M", "El área de un sector de radio $6$ cm y $120^\\circ$ es:", "$12\\pi$ cm$^2$",
         [("$4\\pi$ cm$^2$", "calcula el arco"), ("$36\\pi$ cm$^2$", "da el círculo completo"), ("$18\\pi$ cm$^2$", "usa la mitad")], hab="Resolver problemas")
    K.sm(s(5), "A", "Un arco de $3\\pi$ cm en una circunferencia de radio $9$ cm tiene ángulo del centro:", "$60^\\circ$",
         [("$30^\\circ$", "usa el diámetro como radio"), ("$120^\\circ$", "usa $\\pi r$ en vez de $2\\pi r$"), ("$3^\\circ$", "olvida la fracción")], hab="Resolver problemas")
    K.vf(s(5), "B", "Un sector de $90^\\circ$ es la cuarta parte del círculo.", True, "$\\dfrac{90}{360}=\\dfrac14$.")
    K.sm(s(6), "B", "El área de una corona de radios $5$ y $3$ cm es:", "$16\\pi$ cm$^2$",
         [("$4\\pi$ cm$^2$", "resta los radios antes de elevar"), ("$34\\pi$ cm$^2$", "suma"), ("$2\\pi$ cm$^2$", "resta y no eleva")], hab="Resolver problemas")
    K.sm(s(6), "M", "El área del segmento circular de $90^\\circ$ con radio $4$ cm es:", "$4\\pi-8$ cm$^2$",
         [("$4\\pi$ cm$^2$", "da el sector"), ("$4\\pi-16$ cm$^2$", "no divide el triángulo por $2$"), ("$16\\pi-8$ cm$^2$", "usa el círculo entero")], hab="Resolver problemas")
    K.vf(s(6), "M", "El área de un segmento circular es el área del sector menos la del triángulo formado por los radios y la cuerda.", True, "Es la definición de su cálculo.")
    K.sm(s(7), "M", "Un cuadrado de lado $4$ cm tiene un círculo inscrito. El área entre ambos es:", "$16-4\\pi$ cm$^2$",
         [("$16-16\\pi$ cm$^2$", "usa el lado como radio"), ("$16-2\\pi$ cm$^2$", "calcula mal el área"), ("$4\\pi$ cm$^2$", "da el círculo")], hab="Modelar")
    K.sm(s(7), "A", "En un cuadrado $ABCD$ de lado $6$ cm se traza el arco de centro $A$ y radio $6$. El área fuera del cuarto de círculo es:", "$36-9\\pi$ cm$^2$",
         [("$36-36\\pi$ cm$^2$", "resta el círculo completo"), ("$9\\pi$ cm$^2$", "da el cuarto de círculo"), ("$36-3\\pi$ cm$^2$", "usa la longitud del arco")], hab="Modelar")
    K.vf(s(7), "A", "Los cuatro cuartos de círculo de radio $2$ en los vértices de un cuadrado de lado $4$ forman, juntos, un círculo de radio $2$.", True, "$4\\cdot\\dfrac14=1$ círculo.")
    K.sm(s(8), "M", "Una rueda de radio $35$ cm avanza en $100$ vueltas, aproximadamente:", "$219{,}8$ m",
         [("$109{,}9$ m", "usa $\\pi r$ en vez de $2\\pi r$"), ("$3{.}846{,}5$ m", "calcula el área"), ("$21{,}98$ m", "se equivoca al pasar a metros")], hab="Modelar")
    K.vf(s(8), "B", "Para saber cuánta cinta rodea una torta se calcula su área.", False, "Se calcula la longitud de la circunferencia.")
    K.sm(s(8), "A", "Con $31{,}4$ m de cerca, ¿qué terreno encierra más área?", "un círculo",
         [("un cuadrado", "cree que los rectos encierran más"), ("ambos igual", "cree que igual perímetro da igual área"), ("un rectángulo largo", "no compara")], hab="Argumentar")
    K.tp(s(3), "B", "Relaciona cada medida con su fórmula.",
         [("longitud de la circunferencia", "$2\\pi r$"), ("área del círculo", "$\\pi r^2$"), ("área de la corona", "$\\pi(R^2-r^2)$"), ("diámetro", "$2r$")], ["$\\pi d^2$"])
    K.tp(s(5), "M", "Relaciona cada ángulo del centro con la fracción del círculo.",
         [("$30^\\circ$", "$\\dfrac{1}{12}$"), ("$45^\\circ$", "$\\dfrac18$"), ("$60^\\circ$", "$\\dfrac16$"), ("$180^\\circ$", "$\\dfrac12$")], ["$\\dfrac13$"])

    ficha = {"numero": 5, "titulo": "Circunferencia y círculo",
             "oa": {"numero": "12", "texto": "Construir y comprobar la fórmula de la longitud de la circunferencia y del área del círculo, y aplicarlas en la resolución de problemas."},
             "objetivo": "Diferenciar circunferencia y círculo, reconocer sus elementos y calcular longitudes y áreas de círculos, sectores, segmentos, coronas y regiones sombreadas.",
             "indicadores": ["Distinguen circunferencia y círculo y ubican puntos respecto de ellos.", "Reconocen los elementos de la circunferencia.",
                             "Explican el número $\\pi$ y calculan la longitud de la circunferencia.", "Calculan el área del círculo.",
                             "Calculan arcos, sectores, segmentos y coronas.", "Resuelven problemas con regiones sombreadas."],
             "definicion": "La \\textbf{circunferencia} es el conjunto de puntos a distancia $r$ del centro; el \\textbf{círculo} es la región que encierra.",
             "ejemplo": "Un círculo de radio $5$ cm tiene $P=10\\pi\\approx31{,}4$ cm y $A=25\\pi\\approx78{,}5$ cm$^2$.", "figuras": []}
    K.escribir(ficha)
    F.escribir()
    registrar_catalogo(COD, {"estado": "migrado", "oa_numero": "OA 12",
                             "oa_oficial": "Construir y comprobar la fórmula de la longitud de la circunferencia y del área del círculo, y aplicarlas en la resolución de problemas.",
                             "oa_resumen": "Longitud de la circunferencia y área del círculo.",
                             "oa_nota": "Borrador: OA asociado por similitud con las Bases Curriculares de 7° básico; falta contrastarlo con curriculumnacional.cl."})


if __name__ == "__main__":
    circ()
