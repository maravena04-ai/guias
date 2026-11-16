"""Geometría 7.º básico · Construcciones y elementos secundarios del triángulo.

Fuente: ficha del docente "Elementos secundarios del triángulo" (03_elementos_secundarios.tex). En 7.º básico no se
usa el teorema de Pitágoras (va en 8.º): cuando un problema necesita la hipotenusa, el enunciado la da.
Uso (desde la raíz):  python3 herramientas/fabricas/geo_7b_sec.py  y luego  python3 herramientas/figuras_svg.py"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from algebra_2m import Contenido  # noqa: E402
from geo import Fig, Figuras  # noqa: E402
from geometria_7b import rg, registrar_catalogo  # noqa: E402

COD = "7B-GEO-SEC"
S = lambda k: f"{COD}-{k:02d}"  # noqa: E731
R = lambda t: f"\\ro{{{t}}}"  # noqa: E731


def elemento(tipo, scale=0.75, C=(1.4, 2.8), B=(4.4, 0)):
    """Triángulo ABC con un elemento secundario trazado desde C o sobre AB: 'altura', 'simetral', 'bisectriz',
    'transversal', 'mediana' (une los puntos medios de CA y CB) o 'puntos' (los cuatro elementos no; solo base)."""
    F = Fig(scale)
    F.pt("A", 0, 0, "A", "below left")
    F.pt("B", *B, "B", "below right")
    F.pt("C", *C, "C", "above")
    F.draw("\\draw (A) -- (B) -- (C) -- cycle;")
    cx, cy = C
    if tipo == "altura":
        F.pt("H", cx, 0, "H", "below")
        F.draw("\\draw (C) -- (H);")
        F.arco("H", "B", "C", recto=True)
    elif tipo == "simetral":
        mx = B[0] / 2
        F.pt("M", mx, 0, "M", "below right")
        F.pt("S1", mx, -0.6)
        F.pt("S2", mx, 2.9)
        F.draw("\\draw (S1) -- (S2); \\draw[l1] (A) -- (M); \\draw[l1] (M) -- (B);")
        F.arco("M", "B", "S2", recto=True)
    elif tipo == "bisectriz":
        a = math.hypot(B[0] - cx, cy)
        b = math.hypot(cx, cy)
        dx = B[0] * b / (a + b)
        F.pt("D", dx, 0, "D", "below")
        F.draw("\\draw (C) -- (D);")
        F.arco("C", "A", "D", "", r=7)
        F.arco("C", "D", "B", "", r=7)
    elif tipo == "transversal":
        mx = B[0] / 2
        F.pt("M", mx, 0, "M", "below")
        F.draw("\\draw (C) -- (M); \\draw[l1] (A) -- (M); \\draw[l1] (M) -- (B);")
    elif tipo == "mediana":
        F.pt("D", cx / 2, cy / 2, "D", "left")
        F.pt("E", (cx + B[0]) / 2, cy / 2, "E", "right")
        F.draw("\\draw (D) -- (E); \\draw[l1] (A) -- (D); \\draw[l1] (D) -- (C); \\draw[l2] (C) -- (E); \\draw[l2] (E) -- (B);")
    return F.tex()


def secundarios():
    K = Contenido(COD, "contenido/geometria/7B/sec", "Elementos secundarios del triángulo", "Elementos secundarios (OA 10)",
                  "Punto medio, simetral y bisectriz; construcciones; alturas, simetrales, bisectrices, transversales de gravedad, medianas y puntos notables",
                  "OA 10")
    F = Figuras(COD)

    # ================================================================== 1. Conceptos previos
    L = [("B", "$M$ es el punto medio de $\\overline{PQ}$ y $\\overline{PQ}=14$ cm. ¿Cuánto mide $\\overline{PM}$?", "$\\overline{PM}=" + R("7") + "$ cm"),
         ("B", "$M$ es el punto medio de $\\overline{PQ}$ y $\\overline{PM}=4{,}5$ cm. ¿Cuánto mide $\\overline{PQ}$?", "$\\overline{PQ}=" + R("9") + "$ cm"),
         ("B", "El punto $P$ está en la simetral de $\\overline{AB}$ y $\\overline{PA}=6$ cm. ¿Cuánto mide $\\overline{PB}$?", "$\\overline{PB}=" + R("6") + "$ cm: la simetral equidista de $A$ y $B$."),
         ("B", "Un punto de la bisectriz de un ángulo está a $3$ cm de uno de los lados. ¿A qué distancia está del otro lado?", R("$3$ cm") + ": la bisectriz equidista de los lados."),
         ("B", "¿Cómo se mide la distancia de un punto $P$ a una recta $L$?", "Con el segmento " + R("perpendicular") + " desde $P$ hasta $L$."),
         ("M", "$M$ es el punto medio de $\\overline{AB}$, con $\\overline{AM}=2x+3$ y $\\overline{MB}=5x-9$. Calcula $x$ y $\\overline{AB}$.",
          "$2x+3=5x-9\\Rightarrow x=" + R("4") + "$; $\\overline{AB}=2\\cdot11=" + R("22") + "$."),
         ("M", "¿Dónde están todos los puntos que equidistan de $A$ y de $B$?", "En la " + R("simetral") + " de $\\overline{AB}$."),
         ("M", "$P$ está en la bisectriz de $\\angle AOB$. Su distancia a $\\overrightarrow{OA}$ es $2x+1$ y a $\\overrightarrow{OB}$ es $7$. Calcula $x$.",
          "$2x+1=7\\Rightarrow x=" + R("3") + "$"),
         ("M", "$\\overline{AB}=20$ cm, $M$ es el punto medio de $\\overline{AB}$ y $N$ es el punto medio de $\\overline{MB}$. ¿Cuánto mide $\\overline{AN}$?",
          "$\\overline{AM}=10$ y $\\overline{MN}=5$: $\\overline{AN}=" + R("15") + "$ cm."),
         ("M", "La bisectriz de un ángulo de $84^\\circ$, ¿qué ángulo forma con cada lado?", rg(42)),
         ("A", "¿Cuál es el lugar geométrico de los puntos que están a $3$ cm de un punto $O$?", "La " + R("circunferencia") + " de centro $O$ y radio $3$ cm."),
         ("A", "¿Cuál es el lugar geométrico de los puntos que equidistan de dos rectas paralelas?", "La " + R("recta paralela") + " a ambas que está justo en medio."),
         ("A", "¿Cuál es el lugar geométrico de los puntos que equidistan de dos rectas que se cortan?", "Las " + R("dos bisectrices") + " de los ángulos que forman; son perpendiculares entre sí."),
         ("A", "$A$, $M$ y $B$ están en una recta y $M$ es el punto medio de $\\overline{AB}$. Si $\\overline{AM}=x+5$ y $\\overline{AB}=3x-2$, calcula $\\overline{AB}$.",
          "$2(x+5)=3x-2\\Rightarrow x=12$: $\\overline{AB}=" + R("34") + "$.")]
    K.seccion("Punto medio, simetral, bisectriz y distancia", S(1), "practica",
              "Responde usando las definiciones de punto medio, simetral, bisectriz y lugar geométrico.", L, cols=1, cols_sol=1, hab="Resolver problemas")

    # ================================================================== 2. Construcciones
    L = [("B", "¿Qué instrumentos se usan para trazar la simetral de un segmento?", "La " + R("regla y el compás") + "."),
         ("B", "Al trazar la simetral de $\\overline{PQ}$, ¿la abertura del compás debe ser mayor o menor que la mitad de $\\overline{PQ}$?",
          R("Mayor") + ": si no, los arcos no se cortan."),
         ("B", "En la construcción de la bisectriz de $\\angle AOB$, ¿qué se traza primero?", "Un " + R("arco con centro en $O$") + " que corte a ambos lados."),
         ("B", "¿Cómo se traza con escuadra la perpendicular desde un punto $P$ a una recta $L$?",
          "Se apoya un " + R("cateto de la escuadra sobre $L$") + " y se desliza hasta que el otro pase por $P$."),
         ("M", "Ordena los pasos para trazar la simetral de $\\overline{PQ}$: (1) se unen los dos cortes de los arcos; (2) con centro en $Q$ se trazan dos arcos; (3) con centro en $P$ se trazan dos arcos.",
          R("$3$, $2$, $1$") + "."),
         ("M", "Ordena los pasos para trazar la bisectriz de $\\angle AOB$: (1) se une $O$ con $T$; (2) con centro en $O$ se corta a los lados en $R$ y $S$; (3) con centro en $R$ y en $S$ se trazan arcos que se cortan en $T$.",
          R("$2$, $3$, $1$") + "."),
         ("M", "Describe cómo encontrar con regla y compás el punto medio de un segmento de $7$ cm.", "Se traza su " + R("simetral") + ": el punto donde corta al segmento es el punto medio."),
         ("M", "Describe cómo construir un ángulo de $45^\\circ$ sin transportador.", "Se traza una " + R("perpendicular") + " ($90^\\circ$) y luego su " + R("bisectriz") + "."),
         ("A", "Describe cómo construir un ángulo de $30^\\circ$ sin transportador.",
          "Se construye un " + R("triángulo equilátero") + " (ángulos de $60^\\circ$) y se traza la " + R("bisectriz") + " de uno de sus ángulos."),
         ("A", "Describe cómo construir un ángulo de $22^\\circ 30'$ sin transportador.", "Perpendicular ($90^\\circ$), su bisectriz ($45^\\circ$) y otra " + R("bisectriz") + " ($22^\\circ 30'$)."),
         ("A", "¿Cómo se construye la circunferencia que pasa por tres puntos no colineales $A$, $B$ y $C$?",
          "Se trazan las simetrales de $\\overline{AB}$ y $\\overline{BC}$; su corte es el " + R("centro") + " y el radio es la distancia a $A$."),
         ("A", "¿Cómo se divide un segmento en cuatro partes iguales con regla y compás?", "Se traza su simetral (punto medio) y luego la " + R("simetral de cada mitad") + ".")]
    K.seccion("Construcciones con regla y compás", S(2), "representacion",
              "Responde o describe los pasos de la construcción. Luego hazla en tu cuaderno.", L, cols=1, cols_sol=1, hab="Representar")

    # ================================================================== 3. Alturas
    f_alt = F.m(elemento("altura", C=(3.1, 2.5), B=(4.6, 0)))
    L = [("B", "¿Qué elemento secundario está trazado desde $C$?\\\\" + f_alt, "La " + R("altura $h_c$") + ": es perpendicular a $\\overline{AB}$."),
         ("B", "Un triángulo tiene $a=10$ cm y $h_a=6$ cm. Calcula su área.", "$\\dfrac{10\\cdot6}{2}=" + R("30") + "$ cm$^2$"),
         ("B", "¿Dónde está el ortocentro de un triángulo rectángulo?", "En el " + R("vértice del ángulo recto") + "."),
         ("B", "¿Dónde está el ortocentro de un triángulo acutángulo?", "En el " + R("interior") + " del triángulo."),
         ("B", "¿Dónde está el ortocentro de un triángulo obtusángulo?", "En el " + R("exterior") + " del triángulo."),
         ("M", "Un triángulo tiene área $30$ cm$^2$ y $b=8$ cm. Calcula $h_b$.", "$\\dfrac{8\\cdot h_b}{2}=30\\Rightarrow h_b=" + R("7{,}5") + "$ cm"),
         ("M", "Un triángulo tiene $a=10$ cm y área $35$ cm$^2$. Calcula $h_a$.", "$h_a=\\dfrac{2\\cdot35}{10}=" + R("7") + "$ cm"),
         ("M", "La base de un triángulo mide $12$ cm y su área es $54$ cm$^2$. ¿Cuánto mide la altura correspondiente?", "$h=\\dfrac{2\\cdot54}{12}=" + R("9") + "$ cm"),
         ("M", "En el $\\triangle ABC$, $\\alpha=50^\\circ$. ¿Qué ángulo forma la altura $h_c$ con el lado $\\overline{AC}$?", "En el triángulo rectángulo que se forma: $90^\\circ-50^\\circ=" + R("40^\\circ") + "$."),
         ("M", "En un triángulo isósceles de base $\\overline{AB}$, el ángulo del vértice mide $50^\\circ$. ¿Qué ángulo forma la altura $h_c$ con $\\overline{AC}$ y con la base?",
          "Con $\\overline{AC}$, " + rg(25) + " (la altura también es bisectriz); con la base, " + rg(90) + "."),
         ("A", "En el $\\triangle ABC$, $\\alpha=70^\\circ$ y $\\beta=40^\\circ$. Calcula el ángulo que forman la altura y la bisectriz trazadas desde $C$.",
          "$\\gamma=70^\\circ$; la bisectriz forma $35^\\circ$ con $\\overline{CA}$ y la altura, $90^\\circ-70^\\circ=20^\\circ$: el ángulo es " + rg(15) + "."),
         ("A", "En el $\\triangle ABC$, la altura $h_c$ forma con $\\overline{BC}$ un ángulo de $25^\\circ$, y $\\alpha=50^\\circ$. Calcula $\\beta$ y $\\gamma$.",
          "$\\beta=90^\\circ-25^\\circ=" + R("65^\\circ") + "$ y $\\gamma=" + R("65^\\circ") + "$."),
         ("M", "Dos lados de un triángulo miden $6$ cm y $9$ cm, y la altura sobre el lado de $9$ cm mide $4$ cm. ¿Cuánto mide la altura sobre el lado de $6$ cm?",
          "Área $=\\dfrac{9\\cdot4}{2}=18$; $h=\\dfrac{2\\cdot18}{6}=" + R("6") + "$ cm: al lado menor, la altura mayor."),
         ("A", "Un triángulo isósceles tiene base de $12$ cm, lados iguales de $10$ cm y altura sobre la base de $8$ cm. Calcula la altura sobre uno de los lados iguales.",
          "Área $=\\dfrac{12\\cdot8}{2}=48$; $h=\\dfrac{2\\cdot48}{10}=" + R("9{,}6") + "$ cm."),
         ("A", "Un triángulo rectángulo tiene catetos de $6$ cm y $8$ cm, e hipotenusa de $10$ cm. Calcula la altura sobre la hipotenusa.",
          "Área $=\\dfrac{6\\cdot8}{2}=24$; $h=\\dfrac{2\\cdot24}{10}=" + R("4{,}8") + "$ cm.")]
    K.seccion("Alturas y ortocentro", S(3), "practica",
              "Usa que el área se puede calcular con cualquier lado y su altura: $A=\\dfrac{a\\cdot h_a}{2}$.", L, cols=1, cols_sol=1, hab="Resolver problemas")

    # ================================================================== 4. Simetrales y circuncentro
    f_sim = F.m(elemento("simetral", C=(3.1, 2.5), B=(4.6, 0)))
    L = [("B", "¿Qué elemento secundario está trazado sobre $\\overline{AB}$?\\\\" + f_sim, "La " + R("simetral") + " de $\\overline{AB}$: pasa por su punto medio y es perpendicular."),
         ("B", "¿De qué equidista el circuncentro?", "De los " + R("tres vértices") + "."),
         ("B", "$O$ es el circuncentro del $\\triangle ABC$ y $\\overline{OA}=5$ cm. ¿Cuánto miden $\\overline{OB}$ y $\\overline{OC}$?", R("$5$ cm") + " cada uno."),
         ("B", "La hipotenusa de un triángulo rectángulo mide $13$ cm. ¿Cuánto mide el radio de la circunferencia circunscrita?", "$R=\\dfrac{13}{2}=" + R("6{,}5") + "$ cm"),
         ("B", "¿Dónde está el circuncentro de un triángulo obtusángulo?", "En el " + R("exterior") + " del triángulo."),
         ("M", "La hipotenusa de un triángulo rectángulo mide $20$ cm. Calcula el radio circunscrito.", "$R=" + R("10") + "$ cm"),
         ("M", "Se quiere instalar una antena a la misma distancia de tres pueblos. ¿Qué punto notable del triángulo que forman hay que buscar?",
          "El " + R("circuncentro") + ": la intersección de las simetrales."),
         ("M", "$O$ es el circuncentro del $\\triangle ABC$ y $\\angle OAB=25^\\circ$. ¿Cuánto mide $\\angle OBA$?", "$\\overline{OA}=\\overline{OB}$, así que el $\\triangle OAB$ es isósceles: " + rg(25) + "."),
         ("M", "El radio circunscrito de un triángulo rectángulo mide $7{,}5$ cm. ¿Cuánto mide la hipotenusa?", "$c=2R=" + R("15") + "$ cm"),
         ("A", "Tres casas están en $A(0,0)$, $B(8,0)$ y $C(0,6)$, en km, y $\\overline{BC}=10$ km. ¿Dónde se construye un pozo a igual distancia de las tres y a qué distancia queda?",
          "El triángulo es rectángulo en $A$: el pozo va en el punto medio de la hipotenusa, " + R("$(4,3)$") + ", a " + R("$5$ km") + " de cada casa."),
         ("A", "En un triángulo rectángulo, el circuncentro está a $6$ cm del vértice del ángulo recto. ¿Cuánto mide la hipotenusa?",
          "El circuncentro equidista de los tres vértices y es el punto medio de la hipotenusa: $c=2\\cdot6=" + R("12") + "$ cm."),
         ("A", "Las simetrales de $\\overline{AB}$ y $\\overline{AC}$ se cortan en un punto de $\\overline{BC}$. ¿Qué tipo de triángulo es $ABC$?",
          "El circuncentro está en un lado: es el punto medio de la hipotenusa, así que el triángulo es " + R("rectángulo en $A$") + "."),
         ("A", "Demuestra que el punto donde se cortan dos simetrales de un triángulo está en la tercera.",
          "Si $O$ está en $S_c$ y en $S_b$: $\\overline{OA}=\\overline{OB}$ y $\\overline{OA}=\\overline{OC}$; luego $\\overline{OB}=\\overline{OC}$ y $O$ está en " + R("$S_a$") + "."),
         ("M", "¿En qué recta está el circuncentro de un triángulo isósceles de base $\\overline{AB}$?", "En la " + R("altura $h_c$") + ", que también es la simetral de la base.")]
    K.seccion("Simetrales y circuncentro", S(4), "practica",
              "Recuerda: el circuncentro equidista de los tres vértices y es el centro de la circunferencia circunscrita.", L, cols=1, cols_sol=1, hab="Resolver problemas")

    # ================================================================== 5. Bisectrices e incentro
    f_bis = F.m(elemento("bisectriz", C=(3.1, 2.5), B=(4.6, 0)))
    L = [("B", "¿Qué elemento secundario está trazado desde $C$?\\\\" + f_bis, "La " + R("bisectriz") + " de $\\gamma$: los dos ángulos marcados son iguales."),
         ("B", "En el $\\triangle ABC$, $\\gamma=80^\\circ$ e $I$ es el incentro. Calcula $\\angle AIB$.", "$90^\\circ+\\dfrac{80^\\circ}{2}=" + R("130^\\circ") + "$"),
         ("B", "¿De qué equidista el incentro?", "De los " + R("tres lados") + "."),
         ("B", "¿Puede el incentro estar fuera del triángulo?", R("No") + ": siempre está en el interior."),
         ("B", "Un triángulo tiene área $60$ cm$^2$ y semiperímetro $15$ cm. Calcula el radio inscrito.", "$r=\\dfrac{60}{15}=" + R("4") + "$ cm"),
         ("M", "En el $\\triangle ABC$, $\\alpha=64^\\circ$ y $\\beta=48^\\circ$. Calcula el ángulo que forman las bisectrices de $\\alpha$ y $\\beta$ en el incentro.",
          "$\\gamma=68^\\circ$ y $\\angle AIB=90^\\circ+34^\\circ=" + R("124^\\circ") + "$"),
         ("M", "Si $\\angle AIB=125^\\circ$, ¿cuánto mide $\\gamma$?", "$90^\\circ+\\dfrac{\\gamma}{2}=125^\\circ\\Rightarrow\\gamma=" + R("70^\\circ") + "$"),
         ("M", "En el $\\triangle ABC$, $\\alpha=70^\\circ$ y $\\beta=50^\\circ$. Calcula $\\angle AIB$.", "$\\gamma=60^\\circ$: $\\angle AIB=" + R("120^\\circ") + "$"),
         ("M", "Un triángulo de lados $13$, $14$ y $15$ cm tiene área $84$ cm$^2$. Calcula el radio inscrito.", "$s=21$ y $r=\\dfrac{84}{21}=" + R("4") + "$ cm"),
         ("M", "Un triángulo de lados $6$, $8$ y $10$ cm tiene área $24$ cm$^2$. Calcula el radio inscrito.", "$s=12$ y $r=" + R("2") + "$ cm"),
         ("A", "La bisectriz de $\\gamma$ corta a $\\overline{AB}$ en $F$. Si $a=12$, $b=8$ y $c=15$, calcula $\\overline{AF}$ y $\\overline{FB}$.",
          "$\\dfrac{\\overline{AF}}{\\overline{FB}}=\\dfrac{8}{12}=\\dfrac23$ y $5k=15$: $\\overline{AF}=" + R("6") + "$ y $\\overline{FB}=" + R("9") + "$."),
         ("A", "La bisectriz de $\\gamma$ corta a $\\overline{AB}$ en $F$. Si $a=10$, $b=6$ y $c=12$, calcula $\\overline{AF}$ y $\\overline{FB}$.",
          "$\\dfrac{\\overline{AF}}{\\overline{FB}}=\\dfrac{6}{10}=\\dfrac35$ y $8k=12$: $\\overline{AF}=" + R("4{,}5") + "$ y $\\overline{FB}=" + R("7{,}5") + "$."),
         ("A", "Un parque triangular de lados $13$, $14$ y $15$ m tiene área $84$ m$^2$. Se quiere la fuente circular más grande dentro del parque. ¿Dónde va su centro y cuál es su radio?",
          "En el " + R("incentro") + ", con radio $r=\\dfrac{84}{21}=" + R("4") + "$ m."),
         ("A", "Demuestra que $\\angle AIB=90^\\circ+\\dfrac{\\gamma}{2}$.",
          "En el $\\triangle AIB$: $\\angle AIB=180^\\circ-\\dfrac{\\alpha+\\beta}{2}=180^\\circ-\\dfrac{180^\\circ-\\gamma}{2}=" + R("90^\\circ+\\dfrac{\\gamma}{2}") + "$.")]
    K.seccion("Bisectrices e incentro", S(5), "practica",
              "Usa que el incentro equidista de los lados, $\\angle AIB=90^\\circ+\\dfrac{\\gamma}{2}$ y $r=\\dfrac{A}{s}$.", L, cols=1, cols_sol=1, hab="Resolver problemas")

    # ================================================================== 6. Transversales y baricentro
    f_tra = F.m(elemento("transversal", C=(3.1, 2.5), B=(4.6, 0)))
    L = [("B", "¿Qué elemento secundario está trazado desde $C$?\\\\" + f_tra, "La " + R("transversal de gravedad $t_c$") + ": une $C$ con el punto medio de $\\overline{AB}$."),
         ("B", "$t_b=27$ cm. Calcula $\\overline{BG}$.", "$\\overline{BG}=\\dfrac23\\cdot27=" + R("18") + "$ cm"),
         ("B", "$\\overline{AG}=10$ cm. Calcula $t_a$.", "$\\overline{GM_a}=5$ y $t_a=" + R("15") + "$ cm"),
         ("B", "$\\overline{GM_c}=4$ cm. Calcula $t_c$.", "$\\overline{CG}=8$ y $t_c=" + R("12") + "$ cm"),
         ("B", "$t_a=18$ cm. Calcula $\\overline{AG}$ y $\\overline{GM_a}$.", "$\\overline{AG}=" + R("12") + "$ cm y $\\overline{GM_a}=" + R("6") + "$ cm"),
         ("M", "Calcula el baricentro del triángulo $A(0,0)$, $B(9,0)$, $C(3,6)$.", "$G=\\left(\\dfrac{12}{3},\\dfrac{6}{3}\\right)=" + R("(4,2)") + "$"),
         ("M", "Calcula el baricentro del triángulo $A(-2,1)$, $B(4,5)$, $C(1,-3)$.", "$G=\\left(\\dfrac{3}{3},\\dfrac{3}{3}\\right)=" + R("(1,1)") + "$"),
         ("M", "$G$ es el baricentro y $\\overline{GM_b}=5$ cm. Calcula $\\overline{BG}$ y $t_b$.", "$\\overline{BG}=" + R("10") + "$ cm y $t_b=" + R("15") + "$ cm"),
         ("M", "Un triángulo tiene área $36$ cm$^2$. ¿Qué área tiene cada uno de los dos triángulos en que lo divide una transversal de gravedad?", R("$18$ cm$^2$") + ": tienen igual base e igual altura."),
         ("M", "Las tres transversales de gravedad dividen un triángulo de área $36$ cm$^2$ en seis triángulos. ¿Qué área tiene cada uno?", R("$6$ cm$^2$")),
         ("M", "La hipotenusa de un triángulo rectángulo mide $14$ cm. ¿Cuánto mide la transversal de gravedad trazada hacia ella?", "$t_c=\\dfrac{14}{2}=" + R("7") + "$ cm"),
         ("A", "En el $\\triangle ABC$, $\\overline{AG}=3x-1$ y $\\overline{GM_a}=x+2$. Calcula $x$ y $t_a$.", "$3x-1=2(x+2)\\Rightarrow x=" + R("5") + "$; $t_a=14+7=" + R("21") + "$."),
         ("A", "El baricentro del triángulo $A(1,2)$, $B(5,2)$, $C(x,y)$ es $G(3,4)$. Calcula las coordenadas de $C$.", "$\\dfrac{6+x}{3}=3$ y $\\dfrac{4+y}{3}=4$: $C=" + R("(3,8)") + "$."),
         ("A", "Un triángulo tiene área $54$ cm$^2$ y $G$ es su baricentro. Calcula el área del $\\triangle AGB$.", "Son dos de los seis triángulos iguales: $\\dfrac{54}{3}=" + R("18") + "$ cm$^2$."),
         ("A", "Demuestra que en un triángulo rectángulo la transversal de gravedad trazada hacia la hipotenusa mide la mitad de ella.",
          "El punto medio de la hipotenusa es el circuncentro, que equidista de los tres vértices: $t_c=R=" + R("\\dfrac{c}{2}") + "$.")]
    K.seccion("Transversales de gravedad y baricentro", S(6), "practica",
              "Recuerda: el baricentro divide cada transversal en la razón $2:1$ desde el vértice.", L, cols=1, cols_sol=1, hab="Resolver problemas")

    # ================================================================== 7. Medianas
    f_med = F.m(elemento("mediana", C=(3.1, 2.5), B=(4.6, 0)))
    L = [("B", "$D$ y $E$ son los puntos medios de $\\overline{AC}$ y $\\overline{BC}$, y $\\overline{AB}=18$ cm. ¿Cuánto mide $\\overline{DE}$?\\\\" + f_med,
          "$\\overline{DE}=\\dfrac{18}{2}=" + R("9") + "$ cm y es paralela a $\\overline{AB}$."),
         ("B", "En el $\\triangle ABC$, $c=15$ cm. ¿Cuánto mide $\\overline{M_aM_b}$?", "$\\dfrac{15}{2}=" + R("7{,}5") + "$ cm"),
         ("B", "Los lados de un triángulo miden $8$, $12$ y $14$ cm. ¿Cuánto miden los lados del triángulo medial?", R("$4$, $6$ y $7$ cm")),
         ("B", "Un triángulo tiene perímetro $34$ cm. ¿Cuál es el perímetro de su triángulo medial?", "$" + R("17") + "$ cm"),
         ("B", "Una mediana de un triángulo mide $6$ cm. ¿Cuánto mide el lado al que es paralela?", "$" + R("12") + "$ cm"),
         ("M", "Los lados de un triángulo miden $10$, $14$ y $18$ cm. Calcula el perímetro del triángulo medial.", "$5+7+9=" + R("21") + "$ cm"),
         ("M", "El área de un triángulo es $48$ cm$^2$. ¿Cuál es el área de su triángulo medial?", "$\\dfrac{48}{4}=" + R("12") + "$ cm$^2$"),
         ("M", "$\\overline{DE}$ es mediana del $\\triangle ABC$, paralela a $\\overline{AB}$, con $\\overline{DE}=2x+1$ y $\\overline{AB}=6x-4$. Calcula $x$, $\\overline{DE}$ y $\\overline{AB}$.",
          "$2(2x+1)=6x-4\\Rightarrow x=" + R("3") + "$; $\\overline{DE}=" + R("7") + "$ y $\\overline{AB}=" + R("14") + "$."),
         ("M", "¿En qué se diferencian una mediana y una transversal de gravedad?", "La mediana une " + R("dos puntos medios") + "; la transversal une " + R("un vértice con el punto medio opuesto") + "."),
         ("M", "El perímetro de un triángulo es $40$ cm. Se traza su triángulo medial y luego el medial de este. ¿Cuál es el perímetro del último?", "$40\\to20\\to" + R("10") + "$ cm"),
         ("A", "El triángulo que une los puntos medios de los lados de $\\triangle ABC$ tiene lados de $5$, $6$ y $7$ cm. Calcula el perímetro de $\\triangle ABC$.",
          "Cada lado de $ABC$ mide el doble: $10+12+14=" + R("36") + "$ cm."),
         ("A", "El área de un triángulo es $64$ cm$^2$. ¿Qué área tiene el medial de su triángulo medial?", "$64\\to16\\to" + R("4") + "$ cm$^2$"),
         ("A", "Demuestra que las tres medianas dividen al triángulo en cuatro triángulos congruentes.",
          "Cada mediana mide la mitad del lado paralelo, así que los cuatro triángulos tienen lados $\\dfrac a2$, $\\dfrac b2$ y $\\dfrac c2$: son congruentes por " + R("LLL") + "."),
         ("A", "Se unen los puntos medios de los lados de un cuadrilátero $ABCD$. ¿Qué figura se forma? Justifica con el teorema de la mediana.",
          "Un " + R("paralelogramo") + ": los dos segmentos paralelos a la diagonal $\\overline{AC}$ miden su mitad, y lo mismo con $\\overline{BD}$.")]
    K.seccion("Medianas del triángulo", S(7), "practica",
              "Usa el teorema de la mediana: es paralela al tercer lado y mide la mitad de él.", L, cols=1, cols_sol=1, hab="Resolver problemas")

    # ================================================================== 8. Casos especiales y recta de Euler
    L = [("B", "En un triángulo equilátero, ¿qué pasa con los cuatro puntos notables?", R("Coinciden") + " en un mismo punto."),
         ("B", "En un triángulo isósceles de base $\\overline{AB}$, ¿qué elementos trazados hacia la base coinciden?",
          "La " + R("altura, la bisectriz, la simetral y la transversal de gravedad") + "."),
         ("B", "¿Qué puntos notables están siempre en el interior del triángulo?", "El " + R("incentro y el baricentro") + "."),
         ("B", "¿Qué puntos notables pueden quedar fuera del triángulo?", "El " + R("ortocentro y el circuncentro") + " (en un obtusángulo)."),
         ("M", "En la recta de Euler, $\\overline{GO}=3$ cm. Calcula $\\overline{HG}$ y $\\overline{HO}$.", "$\\overline{HG}=" + R("6") + "$ cm y $\\overline{HO}=" + R("9") + "$ cm"),
         ("M", "En la recta de Euler, $\\overline{HO}=12$ cm. Calcula $\\overline{GO}$ y $\\overline{HG}$.", "$3\\overline{GO}=12$: $\\overline{GO}=" + R("4") + "$ cm y $\\overline{HG}=" + R("8") + "$ cm"),
         ("M", "En un triángulo isósceles, el ángulo del vértice mide $50^\\circ$. ¿En qué ángulos divide la altura a ese ángulo?", "Es también bisectriz: " + R("$25^\\circ$ y $25^\\circ$") + "."),
         ("M", "La base de un triángulo isósceles mide $10$ cm. ¿En qué segmentos divide la altura a la base?", "Es también transversal: " + R("$5$ cm y $5$ cm") + "."),
         ("A", "¿En qué triángulo el ortocentro coincide con un vértice?", "En el " + R("rectángulo") + ": los catetos son alturas."),
         ("A", "En un triángulo, el incentro y el baricentro coinciden. ¿Qué tipo de triángulo es?", R("Equilátero") + ": todas sus bisectrices son transversales."),
         ("A", "En un triángulo equilátero, cada transversal de gravedad mide $12$ cm. Calcula el radio circunscrito y el radio inscrito.",
          "El baricentro es también circuncentro e incentro: $R=\\overline{AG}=" + R("8") + "$ cm y $r=\\overline{GM}=" + R("4") + "$ cm."),
         ("A", "¿Por qué no se habla de recta de Euler en un triángulo equilátero?", "Porque $H$, $G$ y $O$ son " + R("el mismo punto") + ": no determinan una recta.")]
    K.seccion("Casos especiales y recta de Euler", S(8), "practica",
              "Recuerda: en el isósceles los elementos de la base coinciden, y en la recta de Euler $\\overline{HG}=2\\cdot\\overline{GO}$.", L, cols=1, cols_sol=1, hab="Argumentar")

    # ================================================================== 9. Problemas
    L = [("B", "Si un problema pide un punto a igual distancia de tres puntos, ¿qué elementos se trazan?", "Las " + R("simetrales") + " (circuncentro)."),
         ("B", "Si un problema pide un punto a igual distancia de tres rectas, ¿qué elementos se trazan?", "Las " + R("bisectrices") + " (incentro)."),
         ("B", "¿Qué punto notable es el punto de equilibrio de una placa triangular?", "El " + R("baricentro") + "."),
         ("B", "Para calcular el área de un triángulo, ¿qué elemento secundario se necesita?", "Una " + R("altura") + "."),
         ("M", "Una placa triangular de cartón tiene vértices en $(0,0)$, $(12,0)$ y $(6,9)$ (en cm). ¿En qué punto se equilibra sobre un lápiz?", "En el baricentro: " + R("$(6,3)$") + "."),
         ("M", "Tres ciudades están en $A(0,0)$, $B(6,0)$ y $C(0,8)$, y $\\overline{BC}=10$. ¿Dónde se construye un hospital a igual distancia de las tres?",
          "En el punto medio de la hipotenusa: " + R("$(3,4)$") + ", a $5$ de cada ciudad."),
         ("M", "Una plaza triangular de lados $5$, $12$ y $13$ m tiene área $30$ m$^2$. ¿Cuál es el radio de la pileta circular más grande que cabe en ella?", "$s=15$ y $r=\\dfrac{30}{15}=" + R("2") + "$ m."),
         ("M", "Se quiere una antena a igual distancia de tres pueblos que forman un triángulo obtusángulo. ¿Quedará dentro o fuera del triángulo?", R("Fuera") + ": el circuncentro de un obtusángulo es exterior."),
         ("A", "Un triángulo rectángulo tiene catetos de $9$ y $12$ cm e hipotenusa de $15$ cm. Calcula el radio circunscrito, la transversal a la hipotenusa y el radio inscrito.",
          "$R=" + R("7{,}5") + "$ cm, $t_c=" + R("7{,}5") + "$ cm; área $54$, $s=18$, $r=" + R("3") + "$ cm."),
         ("A", "Se ponen tres masas iguales en $(2,1)$, $(8,1)$ y $(5,7)$. ¿Dónde está el centro de masa?", "En el baricentro: " + R("$(5,3)$") + "."),
         ("A", "Un terreno triangular tiene lados de $10$, $14$ y $18$ m. Se cerca el triángulo que une los puntos medios de sus lados. ¿Cuántos metros de cerca se usan?", "$5+7+9=" + R("21") + "$ m."),
         ("A", "En el $\\triangle ABC$, $\\alpha=64^\\circ$ y $\\beta=48^\\circ$. Las bisectrices de $\\alpha$ y $\\beta$ se cortan en $I$. ¿Cuánto mide $\\angle AIB$ y qué ángulo forma con el lado $\\overline{AB}$ cada bisectriz?",
          "$\\angle AIB=" + R("124^\\circ") + "$; las bisectrices forman " + R("$32^\\circ$ y $24^\\circ$") + " con $\\overline{AB}$.")]
    K.seccion("Problemas con elementos secundarios", S(9), "problema_no_rutinario",
              "Decide qué elemento secundario o punto notable resuelve el problema y justifica.", L, cols=1, cols_sol=1, hab="Modelar")

    # ================================================================== Teoría
    pm = Fig(0.75)
    pm.pt("P", 0, 0, "P", "below")
    pm.pt("Q", 4, 0, "Q", "below")
    pm.pt("M", 2, 0, "M", "below right")
    pm.pt("S1", 2, -1)
    pm.pt("S2", 2, 1.6)
    pm.pt("X", 2, 1.2, "X", "right")
    pm.draw("\\draw (P) -- (Q); \\draw (S1) -- (S2); \\draw[l1] (P) -- (M); \\draw[l1] (M) -- (Q); \\draw[aux] (P) -- (X) -- (Q);")
    pm.arco("M", "Q", "S2", recto=True)
    K.bloque(S(1), "Punto medio, simetral, bisectriz y distancia a una recta",
             "El \\textbf{punto medio} divide a un segmento en dos partes iguales. La \\textbf{distancia} de un punto a una recta se mide por la perpendicular. La \\textbf{simetral} de $\\overline{PQ}$ es la perpendicular por su punto medio: sus puntos equidistan de $P$ y de $Q$. La \\textbf{bisectriz} divide un ángulo en dos iguales: sus puntos equidistan de los lados. Un \\textbf{lugar geométrico} es el conjunto de todos los puntos que cumplen una propiedad.",
             definicion="\\overline{PM}=\\overline{MQ}=\\dfrac{\\overline{PQ}}{2}\\qquad X\\in\\text{simetral}\\iff\\overline{XP}=\\overline{XQ}".replace("\\iff", "\\Leftrightarrow"),
             ejemplos=[("$M$ es el punto medio de $\\overline{AB}$, $\\overline{AM}=2x+3$ y $\\overline{MB}=5x-9$.", "$x=4$ y $\\overline{AB}=\\ro{22}$."),
                       ("$P$ está en la simetral de $\\overline{AB}$ y $\\overline{PA}=6$.", "$\\overline{PB}=\\ro{6}$.")],
             ilustracion=F.fila([pm.tex()]), n_ej=5, cols=1)
    K.bloque(S(2), "Construcciones con regla y compás",
             "\\textbf{Simetral de $\\overline{PQ}$:} con centro en $P$ y abertura mayor que la mitad de $\\overline{PQ}$ se trazan dos arcos; se repite con centro en $Q$; la recta que une los cortes es la simetral. \\textbf{Bisectriz de $\\angle AOB$:} con centro en $O$ se cortan los lados en $R$ y $S$; con centro en $R$ y en $S$ se trazan arcos que se cortan en $T$; el rayo $\\overrightarrow{OT}$ es la bisectriz.",
             recuadro={"titulo": "Con simetrales y bisectrices se construyen:", "contenido": "90^\\circ\\to45^\\circ\\to22^\\circ 30'\\qquad 60^\\circ\\to30^\\circ\\to15^\\circ"},
             ejemplos=[("Construir un ángulo de $45^\\circ$.", "Se traza una perpendicular y su \\ro{bisectriz}."),
                       ("Construir un ángulo de $30^\\circ$.", "Se construye un triángulo equilátero y la \\ro{bisectriz} de uno de sus ángulos.")],
             n_ej=4, cols=1)
    K.bloque(S(3), "Alturas y ortocentro",
             "Una \\textbf{altura} es el segmento perpendicular trazado desde un vértice hasta la recta del lado opuesto ($h_a$, $h_b$, $h_c$). Las tres alturas se cortan en el \\textbf{ortocentro} $H$: interior en el acutángulo, en el vértice recto en el rectángulo y exterior en el obtusángulo.",
             definicion="A=\\dfrac{a\\cdot h_a}{2}=\\dfrac{b\\cdot h_b}{2}=\\dfrac{c\\cdot h_c}{2}",
             ejemplos=[("$a=10$ cm y $h_a=6$ cm.", "$A=\\ro{30}$ cm$^2$."),
                       ("Con el mismo triángulo, $b=8$ cm.", "$\\dfrac{8\\cdot h_b}{2}=30$: $h_b=\\ro{7{,}5}$ cm.")],
             importante=["Al lado menor le corresponde la altura mayor."],
             ilustracion=F.fila([elemento("altura")]), n_ej=5, cols=1)
    K.bloque(S(4), "Simetrales y circuncentro",
             "Las \\textbf{simetrales} de los tres lados se cortan en el \\textbf{circuncentro} $O$, que equidista de los tres vértices: es el centro de la \\textbf{circunferencia circunscrita}. Está en el interior (acutángulo), en el punto medio de la hipotenusa (rectángulo) o en el exterior (obtusángulo).",
             definicion="R=\\overline{OA}=\\overline{OB}=\\overline{OC}\\qquad\\text{rectángulo: }R=\\dfrac{c}{2}",
             ejemplos=[("Una antena debe estar a igual distancia de tres pueblos.", "Se ubica en el \\ro{circuncentro}."),
                       ("La hipotenusa mide $13$ cm.", "$R=\\ro{6{,}5}$ cm.")],
             ilustracion=F.fila([elemento("simetral")]), n_ej=5, cols=1)
    K.bloque(S(5), "Bisectrices e incentro",
             "Las \\textbf{bisectrices} de los tres ángulos se cortan en el \\textbf{incentro} $I$, que equidista de los tres lados y siempre está en el interior: es el centro de la \\textbf{circunferencia inscrita}. La bisectriz divide al lado opuesto en la razón de los lados que forman el ángulo.",
             definicion="\\angle AIB=90^\\circ+\\dfrac{\\gamma}{2}\\qquad r=\\dfrac{A}{s}\\qquad\\dfrac{\\overline{AF}}{\\overline{FB}}=\\dfrac{b}{a}",
             ejemplos=[("$\\alpha=70^\\circ$ y $\\beta=50^\\circ$.", "$\\gamma=60^\\circ$ y $\\angle AIB=\\ro{120^\\circ}$."),
                       ("Lados $13$, $14$ y $15$, área $84$.", "$s=21$ y $r=\\ro{4}$.")],
             ilustracion=F.fila([elemento("bisectriz")]), n_ej=5, cols=1)
    K.bloque(S(6), "Transversales de gravedad y baricentro",
             "Una \\textbf{transversal de gravedad} une un vértice con el punto medio del lado opuesto. Las tres se cortan en el \\textbf{baricentro} $G$, punto de equilibrio del triángulo, que divide cada transversal en la razón $2:1$ desde el vértice. Cada transversal divide al triángulo en dos de igual área.",
             definicion="\\overline{AG}=\\dfrac23t_a\\qquad\\overline{GM_a}=\\dfrac13t_a\\qquad G=\\left(\\dfrac{x_1+x_2+x_3}{3},\\dfrac{y_1+y_2+y_3}{3}\\right)",
             ejemplos=[("$\\overline{GM_b}=5$ cm.", "$\\overline{BG}=\\ro{10}$ cm y $t_b=\\ro{15}$ cm."),
                       ("$A(0,0)$, $B(6,0)$ y $C(3,6)$.", "$G=\\ro{(3,2)}$.")],
             ilustracion=F.fila([elemento("transversal")]), n_ej=5, cols=1)
    K.bloque(S(7), "Medianas del triángulo",
             "Una \\textbf{mediana} (segmento medio) une los puntos medios de dos lados. Es paralela al tercer lado y mide la mitad de él. Las tres medianas forman el \\textbf{triángulo medial}, que divide al triángulo en cuatro triángulos congruentes.",
             definicion="\\overline{M_aM_b}\\parallel\\overline{AB}\\qquad\\overline{M_aM_b}=\\dfrac{c}{2}",
             ejemplos=[("Lados $8$, $12$ y $14$ cm.", "El triángulo medial tiene lados $4$, $6$ y $7$ cm y perímetro $\\ro{17}$ cm."),
                       ("Área $48$ cm$^2$.", "El triángulo medial tiene área $\\ro{12}$ cm$^2$.")],
             observacion=["No confundas la mediana (une dos puntos medios) con la transversal de gravedad (une un vértice con el punto medio opuesto)."],
             ilustracion=F.fila([elemento("mediana")]), n_ej=5, cols=1)
    K.bloque(S(8), "Casos especiales y recta de Euler",
             "En un triángulo isósceles, la altura, la bisectriz, la simetral y la transversal de la base coinciden. En el equilátero coinciden los cuatro puntos notables. En todo triángulo no equilátero, el ortocentro $H$, el baricentro $G$ y el circuncentro $O$ están en una recta, la \\textbf{recta de Euler}.",
             definicion="\\overline{HG}=2\\cdot\\overline{GO}",
             ejemplos=[("$\\overline{GO}=3$ cm.", "$\\overline{HG}=\\ro{6}$ cm y $\\overline{HO}=\\ro{9}$ cm."),
                       ("Isósceles con ángulo del vértice de $50^\\circ$.", "La altura lo divide en $\\ro{25^\\circ}$ y $\\ro{25^\\circ}$.")],
             n_ej=4, cols=1)
    K.bloque(S(9), "Problemas",
             "Para elegir el elemento: un punto a igual distancia de tres puntos se busca con las simetrales; a igual distancia de tres rectas, con las bisectrices; el punto de equilibrio, con las transversales; un área o una distancia perpendicular, con las alturas.",
             recuadro={"titulo": "¿Qué elemento uso?", "contenido": "\\text{tres puntos: circuncentro}\\qquad\\text{tres rectas: incentro}\\qquad\\text{equilibrio: baricentro}"},
             ejemplos=[("Un pozo a igual distancia de tres casas.", "En el \\ro{circuncentro}."),
                       ("La fuente más grande dentro de un parque triangular.", "Con centro en el \\ro{incentro}.")],
             n_ej=4, cols=1)

    # ================================================================== Ítems
    s = S
    K.sm(s(1), "B", "Si $M$ es el punto medio de $\\overline{PQ}$ y $\\overline{PQ}=18$, entonces $\\overline{MQ}$ mide:", "$9$",
         [("$18$", "no divide"), ("$36$", "duplica"), ("$6$", "divide por $3$")], hab="Resolver problemas")
    K.sm(s(1), "M", "Los puntos que equidistan de los lados de un ángulo forman:", "su bisectriz",
         [("su simetral", "confunde con equidistar de dos puntos"), ("una altura", "confunde con la perpendicular"), ("una circunferencia", "confunde con distancia fija a un punto")], hab="Representar")
    K.vf(s(1), "B", "La simetral de un segmento es perpendicular a él y pasa por su punto medio.", True, "Es su definición.")
    K.sm(s(2), "M", "Para construir un ángulo de $30^\\circ$ sin transportador se puede:", "trazar la bisectriz de un ángulo de un triángulo equilátero",
         [("trazar la bisectriz de un ángulo recto", "obtiene $45^\\circ$"), ("trazar la simetral de un segmento", "obtiene $90^\\circ$"), ("dividir un ángulo extendido en dos", "obtiene $90^\\circ$")], hab="Representar")
    K.vf(s(2), "B", "Para trazar la simetral, la abertura del compás debe ser menor que la mitad del segmento.", False, "Debe ser mayor, para que los arcos se corten.")
    K.sm(s(3), "B", "El ortocentro de un triángulo obtusángulo está:", "fuera del triángulo",
         [("dentro del triángulo", "lo confunde con el acutángulo"), ("en el vértice obtuso", "lo confunde con el rectángulo"), ("en el punto medio del lado mayor", "lo confunde con el circuncentro del rectángulo")], hab="Representar")
    K.sm(s(3), "M", "Un triángulo tiene área $30$ cm$^2$ y $b=8$ cm. La altura $h_b$ mide:", "$7{,}5$ cm",
         [("$3{,}75$ cm", "no multiplica por $2$"), ("$240$ cm", "multiplica"), ("$22$ cm", "resta")], hab="Resolver problemas")
    K.vf(s(3), "M", "En un triángulo rectángulo, los catetos son dos de sus alturas.", True, "Cada cateto es perpendicular al otro.")
    K.sm(s(4), "B", "El circuncentro equidista de:", "los tres vértices",
         [("los tres lados", "lo confunde con el incentro"), ("los puntos medios", "lo confunde con el medial"), ("las tres alturas", "confunde elementos")], hab="Representar")
    K.sm(s(4), "M", "La hipotenusa de un triángulo rectángulo mide $20$ cm. El radio de la circunferencia circunscrita mide:", "$10$ cm",
         [("$20$ cm", "toma el diámetro como radio"), ("$40$ cm", "duplica"), ("$5$ cm", "divide por $4$")], hab="Resolver problemas")
    K.vf(s(4), "B", "La simetral de un lado siempre pasa por el vértice opuesto.", False, "Solo en el isósceles, con la base.")
    K.vf(s(4), "M", "El circuncentro equidista de los tres lados.", False, "Equidista de los vértices; el incentro equidista de los lados.")
    K.sm(s(5), "B", "Si $\\gamma=80^\\circ$, el ángulo $\\angle AIB$ mide:", "$130^\\circ$",
         [("$40^\\circ$", "solo calcula $\\dfrac{\\gamma}{2}$"), ("$100^\\circ$", "calcula $180^\\circ-\\gamma$"), ("$170^\\circ$", "suma $90^\\circ+\\gamma$")], hab="Resolver problemas")
    K.sm(s(5), "M", "Un triángulo tiene área $84$ y semiperímetro $21$. El radio inscrito es:", "$4$",
         [("$2$", "usa el perímetro"), ("$63$", "resta"), ("$8$", "duplica")], hab="Resolver problemas")
    K.vf(s(5), "B", "El incentro puede estar fuera del triángulo.", False, "Siempre está en el interior.")
    K.sm(s(6), "B", "Si $t_b=27$ cm, el segmento $\\overline{BG}$ mide:", "$18$ cm",
         [("$9$ cm", "toma un tercio"), ("$13{,}5$ cm", "toma la mitad"), ("$54$ cm", "duplica")], hab="Resolver problemas")
    K.sm(s(6), "M", "El baricentro del triángulo $A(0,0)$, $B(9,0)$, $C(3,6)$ es:", "$(4,2)$",
         [("$(6,3)$", "divide por $2$"), ("$(12,6)$", "no divide"), ("$(3,3)$", "promedia mal")], hab="Resolver problemas")
    K.sm(s(6), "A", "Si $\\overline{AG}=3x-1$ y $\\overline{GM_a}=x+2$, entonces $t_a$ mide:", "$21$",
         [("$5$", "da el valor de $x$"), ("$14$", "da $\\overline{AG}$"), ("$7$", "da $\\overline{GM_a}$")], hab="Modelar")
    K.vf(s(6), "B", "El baricentro divide a cada transversal en dos partes iguales.", False, "La divide en la razón $2:1$.")
    K.sm(s(7), "B", "Si $c=15$ cm, la mediana $\\overline{M_aM_b}$ mide:", "$7{,}5$ cm",
         [("$15$ cm", "no divide"), ("$30$ cm", "duplica"), ("$5$ cm", "divide por $3$")], hab="Resolver problemas")
    K.sm(s(7), "M", "El área de un triángulo es $48$ cm$^2$. El área de su triángulo medial es:", "$12$ cm$^2$",
         [("$24$ cm$^2$", "divide por $2$"), ("$16$ cm$^2$", "divide por $3$"), ("$96$ cm$^2$", "duplica")], hab="Resolver problemas")
    K.vf(s(7), "M", "Una mediana mide la mitad del lado al que es paralela.", True, "Es el teorema de la mediana.")
    K.sm(s(8), "M", "En la recta de Euler, $\\overline{GO}=3$ cm. Entonces $\\overline{HO}$ mide:", "$9$ cm",
         [("$6$ cm", "da $\\overline{HG}$"), ("$4{,}5$ cm", "usa la razón $1:2$ al revés"), ("$3$ cm", "cree que $G$ es el punto medio")], hab="Resolver problemas")
    K.vf(s(8), "B", "En un triángulo equilátero los cuatro puntos notables coinciden.", True, "Todos sus elementos secundarios coinciden.")
    K.vf(s(8), "M", "En un triángulo isósceles, la bisectriz del ángulo del vértice es también altura.", True, "Los elementos de la base coinciden.")
    K.sm(s(9), "B", "Para ubicar un punto a igual distancia de tres pueblos se usan:", "las simetrales",
         [("las bisectrices", "equidistan de rectas, no de puntos"), ("las alturas", "no equidistan"), ("las medianas", "no equidistan")], hab="Modelar")
    K.sm(s(9), "A", "Un triángulo rectángulo tiene catetos $9$ y $12$ e hipotenusa $15$. El radio inscrito es:", "$3$",
         [("$7{,}5$", "calcula el radio circunscrito"), ("$1{,}5$", "divide el área por el perímetro"), ("$4{,}5$", "divide un cateto por $2$")], hab="Resolver problemas")
    K.sm(s(3), "A", "En el $\\triangle ABC$, $\\alpha=70^\\circ$ y $\\beta=40^\\circ$. El ángulo entre la altura y la bisectriz trazadas desde $C$ mide:", "$15^\\circ$",
         [("$35^\\circ$", "da el ángulo de la bisectriz con el lado"), ("$20^\\circ$", "da el ángulo de la altura con el lado"), ("$55^\\circ$", "suma ambos ángulos")], hab="Resolver problemas")
    K.sm(s(7), "A", "El perímetro de un triángulo es $40$ cm. El perímetro del medial de su triángulo medial es:", "$10$ cm",
         [("$20$ cm", "aplica una sola vez"), ("$5$ cm", "aplica tres veces"), ("$2{,}5$ cm", "divide por $4$ dos veces")], hab="Resolver problemas")
    K.sm(s(4), "A", "Las simetrales de $\\overline{AB}$ y $\\overline{AC}$ se cortan en un punto de $\\overline{BC}$. El triángulo es:", "rectángulo",
         [("isósceles", "cree que la simetral pasa por un vértice"), ("equilátero", "cree que los puntos notables coinciden"), ("obtusángulo", "confunde con circuncentro exterior")], hab="Argumentar")
    K.tp(s(9), "B", "Relaciona cada punto notable con los elementos que lo forman.",
         [("ortocentro", "alturas"), ("circuncentro", "simetrales"), ("incentro", "bisectrices"), ("baricentro", "transversales de gravedad")], ["medianas"])
    K.tp(s(9), "M", "Relaciona cada punto notable con su propiedad.",
         [("circuncentro", "equidista de los vértices"), ("incentro", "equidista de los lados"), ("baricentro", "divide las transversales en razón $2:1$"),
          ("ortocentro", "puede estar en un vértice")], ["equidista de las alturas"])

    ficha = {"numero": 3, "titulo": "Elementos secundarios del triángulo",
             "oa": {"numero": "10", "texto": "Descubrir relaciones que involucran ángulos exteriores o interiores de diferentes polígonos."},
             "objetivo": "Trazar y reconocer los elementos secundarios del triángulo y sus puntos notables, y usar sus propiedades para calcular ángulos y segmentos.",
             "indicadores": ["Usan las definiciones de punto medio, simetral, bisectriz y distancia a una recta.",
                             "Construyen simetrales y bisectrices con regla y compás.",
                             "Trazan alturas, simetrales, bisectrices, transversales de gravedad y medianas.",
                             "Reconocen el ortocentro, el circuncentro, el incentro y el baricentro y sus propiedades.",
                             "Resuelven problemas eligiendo el elemento secundario adecuado."],
             "definicion": "Los \\textbf{elementos secundarios} del triángulo son las alturas, simetrales, bisectrices, transversales de gravedad y medianas; las tres de cada tipo se cortan en un \\textbf{punto notable}.",
             "ejemplo": "El circuncentro equidista de los tres vértices.", "figuras": []}
    K.escribir(ficha)
    F.escribir()
    registrar_catalogo(COD, {"estado": "migrado", "oa_numero": "OA 10",
                             "oa_oficial": "Descubrir relaciones que involucran ángulos exteriores o interiores de diferentes polígonos.",
                             "oa_resumen": "Construcciones, elementos secundarios y puntos notables del triángulo.",
                             "oa_nota": "Borrador: OA asociado por el docente; falta contrastarlo con curriculumnacional.cl."})


if __name__ == "__main__":
    secundarios()
