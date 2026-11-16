"""Geometría 1.º medio · Pirámide y cono.

Fuente: secciones «Pirámides» y «Cono» de la ficha del docente "Cuerpos geométricos" (06_cuerpos.tex) y la guía de
área y volumen de cuerpos (Jiménez Nieto). En 1.º medio ya se usa Pitágoras (8B-GEO-PIT) para la apotema y la
generatriz. Las figuras llevan nombres (a, h, ap, r, g) y las medidas van en el enunciado.
Uso (desde la raíz):  python3 herramientas/fabricas/geo_1m_cono.py  y luego  python3 herramientas/figuras_svg.py"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from algebra_2m import Contenido  # noqa: E402
from geo import Figuras  # noqa: E402
from geo3d import T, cilindro, cilindro_cmd, cono, cono_cmd, piramide, red_cono  # noqa: E402
from geometria_7b import registrar_catalogo  # noqa: E402
from geo_7b_circ import pi  # noqa: E402

COD = "1M-GEO-CONO"
S = lambda k: f"{COD}-{k:02d}"  # noqa: E731
R = lambda t: f"\\ro{{{t}}}"  # noqa: E731
P = lambda k: "$" + pi(k) + "$"  # noqa: E731


def red_piramide(scale=0.5):
    return T("\\draw[fig] (0,0) rectangle (2,2);\n"
             "\\draw[fig] (0,2) -- (2,2) -- (1,3.7) -- cycle; \\draw[fig] (2,0) -- (2,2) -- (3.7,1) -- cycle;\n"
             "\\draw[fig] (0,0) -- (2,0) -- (1,-1.7) -- cycle; \\draw[fig] (0,0) -- (0,2) -- (-1.7,1) -- cycle;\n"
             "\\draw[aux] (1,2) -- (1,3.7) node[midway, right, font=\\small] {$ap$}; \\path (0,0) -- node[below left, font=\\small, pos=0.3] {$a$} (2,0);", scale)


def cono_mod():
    K = Contenido(COD, "contenido/geometria/1M/cono", "Pirámide y cono", "Pirámide y cono (OA 6)",
                  "Elementos, redes, área y volumen de la pirámide y del cono, y cuerpos compuestos", "OA 6")
    F = Figuras(COD)
    fp4, fpap, fp6, fp3 = piramide(4), piramide(4, apotema="ap"), piramide(6), piramide(3)
    fco, fred = cono(), red_cono()

    # ================================================================== 1. Pirámide: elementos
    L = [("B", "¿Cuántas caras, vértices y aristas tiene una pirámide de base cuadrada?\\\\" + F.m(fp4), R("$5$, $5$ y $8$") + "."),
         ("B", "¿Qué forma tienen las caras laterales de una pirámide?", R("Triángulos") + " que concurren en la cúspide."),
         ("B", "¿Cuántas caras tiene una pirámide de base hexagonal?\\\\" + F.m(fp6), "$6+1=" + R(7) + "$"),
         ("B", "¿Qué es la altura de una pirámide?", "El segmento " + R("perpendicular desde la cúspide hasta la base") + ".")]
    for n, nom in ((5, "pentagonal"), (8, "octagonal")):
        L.append(("M", f"Calcula caras, vértices y aristas de una pirámide {nom} y verifica la fórmula de Euler.", f"$C={n + 1}$, $V={n + 1}$, $A={2 * n}$: $" + R(f"{n + 1}+{n + 1}={2 * n}+2") + "$"))
    L += [("M", "Una pirámide tiene $12$ aristas. ¿Qué polígono es su base?", "$2n=12$: un " + R("hexágono") + "."),
          ("M", "¿Qué diferencia hay entre la altura $h$ y la apotema $ap$ de una pirámide regular?\\\\" + F.m(fpap), "$h$ va de la cúspide al " + R("centro de la base") + "; $ap$, al " + R("punto medio de una arista basal") + "."),
          ("M", "En una pirámide regular de base cuadrada de lado $a$, ¿cuánto mide la apotema de la base?", "$" + R("\\dfrac{a}{2}") + "$"),
          ("M", "¿Qué figura forma la red de una pirámide de base cuadrada?\\\\" + F.m(red_piramide()), "Un " + R("cuadrado y cuatro triángulos isósceles") + "."),
          ("A", "Explica por qué una pirámide de base de $n$ lados tiene $n+1$ caras, $n+1$ vértices y $2n$ aristas.", R("$n$ triángulos y la base") + "; $n$ vértices basales y la cúspide; $n$ aristas basales y $n$ laterales."),
          ("A", "¿Puede una pirámide tener $15$ aristas? Explica.", R("No") + ": sus aristas son $2n$, siempre un número par."),
          ("A", "Escribe la relación entre $h$, $ap$ y la apotema de la base $ap_B$ en una pirámide regular.", "Forman un triángulo rectángulo: $" + R("ap^2=h^2+ap_B^2") + "$"),
          ("A", "El tetraedro regular es una pirámide. ¿Qué tienen de especial sus caras?", "Son " + R("cuatro triángulos equiláteros iguales") + "; cualquiera puede ser la base.")]
    L.append(("M", "Una pirámide tiene $9$ caras. ¿Cuántas aristas tiene?", "Base de $8$ lados: " + R(16) + " aristas."))
    K.seccion("Pirámide: elementos", S(1), "practica",
              "Reconoce la base, las caras laterales, la cúspide, la altura y la apotema.", L, cols=1, cols_sol=1, hab="Representar")

    # ================================================================== 2. Área y volumen pirámide
    L = [("B", "Una pirámide de base cuadrada tiene $a=6$ cm y $h=4$ cm. Calcula su volumen.\\\\" + F.m(fp4), "$\\dfrac{36\\cdot4}{3}=" + R(48) + "$ cm$^3$"),
         ("B", "Una pirámide tiene área basal $30$ cm$^2$ y altura $9$ cm. Calcula su volumen.", R(90) + " cm$^3$"),
         ("B", "Una pirámide de base cuadrada tiene $a=10$ cm y $ap=13$ cm. Calcula su área lateral.\\\\" + F.m(fpap), "$\\dfrac{40\\cdot13}{2}=" + R(260) + "$ cm$^2$"),
         ("B", "Calcula el área total de la pirámide anterior.", "$100+260=" + R(360) + "$ cm$^2$"),
         ("M", "Una pirámide de base cuadrada tiene arista basal $10$ cm y altura $12$ cm. Calcula su apotema, su área total y su volumen.", "$ap=13$, $A_T=" + R(360) + "$ cm$^2$ y $V=" + R(400) + "$ cm$^3$"),
         ("M", "Una pirámide de base cuadrada de lado $6$ cm y altura $4$ cm. Calcula su área total.", "$ap=5$: $36+60=" + R(96) + "$ cm$^2$"),
         ("M", "Un prisma y una pirámide tienen base de $30$ cm$^2$ y altura $9$ cm. Compara sus volúmenes.", R("$270$ y $90$ cm$^3$") + ": la pirámide es la tercera parte."),
         ("M", "Una pirámide tiene volumen $200$ cm$^3$ y área basal $50$ cm$^2$. ¿Cuál es su altura?", R(12) + " cm"),
         ("M", "Una pirámide hexagonal regular tiene lado basal $4$ cm, apotema basal $3{,}46$ cm y altura $10$ cm. Calcula su volumen.", "$A_B=41{,}52$: $V=" + R("138{,}4") + "$ cm$^3$"),
         ("A", "Una carpa con forma de pirámide de base cuadrada de $4$ m de lado y $1{,}5$ m de altura. ¿Cuánta lona necesitan las caras laterales?", "$ap=2{,}5$: $\\dfrac{16\\cdot2{,}5}{2}=" + R(20) + "$ m$^2$"),
          ("A", "Explica por qué el volumen de una pirámide es un tercio del prisma de igual base y altura.", "Un cubo se descompone en " + R("tres pirámides iguales") + " de base cuadrada con cúspide en un mismo vértice."),
          ("A", "La Gran Pirámide mide unos $230$ m de lado y $146$ m de altura. Estima su volumen.", "$\\dfrac{52{.}900\\cdot146}{3}\\approx" + R("2{.}574{.}000") + "$ m$^3$"),
          ("A", "Una pirámide de base cuadrada tiene apotema $5$ cm y área lateral $60$ cm$^2$. Calcula su arista basal y su altura.", "$\\dfrac{4a\\cdot5}{2}=60\\Rightarrow a=6$; $h=\\sqrt{25-9}=" + R(4) + "$ cm")]
    L.append(("M", "Una pirámide de base rectangular de $8\\times6$ cm tiene altura $10$ cm. Calcula su volumen.", R(160) + " cm$^3$"))
    K.seccion("Área y volumen de la pirámide", S(2), "practica",
              "Usa $A_L=\\dfrac{P_B\\cdot ap}{2}$, $A_T=A_B+A_L$ y $V=\\dfrac{A_B\\cdot h}{3}$.", L, cols=1, cols_sol=1, hab="Resolver problemas")

    # ================================================================== 3. Cono: elementos y red
    L = [("B", "¿Qué cuerpo se genera al girar un triángulo rectángulo en torno a uno de sus catetos?", "Un " + R("cono") + "."),
         ("B", "En el cono, ¿qué son $r$, $h$ y $g$?\\\\" + F.m(fco), R("Radio, altura y generatriz") + "."),
         ("B", "¿Qué figura forma la superficie lateral del cono en su red?\\\\" + F.m(fred), "Un " + R("sector circular") + " de radio $g$."),
         ("B", "Escribe la relación entre $r$, $h$ y $g$.", "$" + R("g^2=r^2+h^2") + "$"),
         ("M", "Un cono tiene radio $3$ cm y altura $4$ cm. Calcula su generatriz.", R(5) + " cm"),
         ("M", "Un cono tiene generatriz $10$ cm y radio $6$ cm. Calcula su altura.", R(8) + " cm"),
         ("M", "Un cono tiene generatriz $13$ cm y altura $12$ cm. Calcula su radio.", R(5) + " cm"),
         ("M", "En la red de un cono, ¿cuánto mide el arco del sector?", "Lo mismo que la circunferencia de la base: $" + R("2\\pi r") + "$"),
         ("M", "¿Es el cono un poliedro? Explica.", R("No") + ": tiene una superficie curva."),
         ("A", "Calcula el ángulo del sector de la red de un cono de generatriz $10$ cm y radio $6$ cm.", "$\\theta=360^\\circ\\cdot\\dfrac{r}{g}=" + R("216^\\circ") + "$"),
          ("A", "Con un semicírculo de radio $12$ cm se arma un cono. ¿Cuál es su radio?", "$2\\pi r=12\\pi$: $r=" + R(6) + "$ cm"),
          ("A", "Un sector de $120^\\circ$ y radio $9$ cm se enrolla en un cono. Calcula su radio y su altura.", "$r=3$ y $h=\\sqrt{72}=" + R("6\\sqrt2\\approx8{,}49") + "$ cm"),
          ("A", "¿Qué cuerpo se genera al girar un triángulo rectángulo de catetos $3$ y $4$ en torno a la hipotenusa?", "Dos " + R("conos unidos por la base") + ".")]
    L.append(("M", "Un cono tiene radio $8$ cm y altura $15$ cm. Calcula su generatriz.", R(17) + " cm"))
    K.seccion("Cono: elementos y red", S(3), "practica",
              "Reconoce radio, altura y generatriz; en la red, el arco del sector mide $2\\pi r$.", L, cols=1, cols_sol=1, hab="Representar")

    # ================================================================== 4. Área del cono
    L = [("B", "Calcula el área lateral de un cono de radio $3$ cm y generatriz $5$ cm.", "$\\pi\\cdot3\\cdot5=" + pi(15) + "$ cm$^2$"),
         ("B", "Calcula el área total del cono anterior.", "$9\\pi+15\\pi=" + pi(24) + "$ cm$^2$"),
         ("B", "Calcula el área lateral de un cono de radio $4$ cm y generatriz $10$ cm.", P(40) + " cm$^2$"),
         ("B", "Calcula el área de la base de un cono de radio $6$ cm.", P(36) + " cm$^2$"),
         ("M", "Calcula el área total de un cono de radio $6$ cm y altura $8$ cm.", "$g=10$: $\\pi\\cdot6\\cdot16=" + pi(96) + "$ cm$^2$"),
         ("M", "Calcula el área total de un cono de generatriz $13$ cm y radio $5$ cm.", "$25\\pi+65\\pi=" + pi(90) + "$ cm$^2$"),
         ("M", "Un cono tiene área lateral $20\\pi$ cm$^2$ y radio $4$ cm. ¿Cuál es su generatriz?", R(5) + " cm"),
         ("M", "Deduce $A_L=\\pi rg$ desde el área del sector de la red.", "$A=\\dfrac{\\text{arco}\\cdot\\text{radio}}{2}=\\dfrac{2\\pi r\\cdot g}{2}=" + R("\\pi rg") + "$"),
         ("M", "Un gorro de cumpleaños cónico tiene radio $8$ cm y generatriz $20$ cm. ¿Cuánto papel se necesita?", P(160) + " cm$^2$"),
         ("A", "Un cono tiene área total $24\\pi$ cm$^2$ y radio $3$ cm. Calcula su generatriz y su altura.", "$9\\pi+3\\pi g=24\\pi$: $g=5$ y $h=" + R(4) + "$ cm"),
          ("A", "Un cucurucho de radio $3$ cm y altura $12$ cm. ¿Cuánto papel necesita, sin tapa?", "$g=\\sqrt{153}\\approx12{,}37$: $A_L\\approx" + R("116{,}5") + "$ cm$^2$"),
          ("A", "Si el radio y la generatriz de un cono se duplican, ¿qué pasa con su área total?", "Se " + R("multiplica por $4$") + "."),
          ("A", "Un techo cónico de $3$ m de radio y $4$ m de altura se cubre con tejas. ¿Qué área se cubre?", "$g=5$: $" + pi(15) + "$ m$^2$")]
    L.append(("M", "Calcula el área total de un cono de radio $5$ cm y altura $12$ cm.", "$g=13$: $25\\pi+65\\pi=" + pi(90) + "$ cm$^2$"))
    K.seccion("Área del cono", S(4), "practica",
              "Usa $A_L=\\pi rg$ y $A_T=\\pi r^2+\\pi rg$; si falta $g$, calcúlala con Pitágoras.", L, cols=1, cols_sol=1, hab="Resolver problemas")

    # ================================================================== 5. Volumen del cono
    L = [("B", "Calcula el volumen de un cono de radio $3$ cm y altura $4$ cm.\\\\" + F.m(fco), "$\\dfrac{9\\pi\\cdot4}{3}=" + pi(12) + "$ cm$^3$"),
         ("B", "Calcula el volumen de un cono de radio $6$ cm y altura $10$ cm.", P(120) + " cm$^3$"),
         ("B", "Calcula el volumen de un cono de radio $2$ m y altura $9$ m.", P(12) + " m$^3$"),
         ("B", "Un cilindro tiene volumen $90\\pi$ cm$^3$. ¿Qué volumen tiene un cono de igual base y altura?", P(30) + " cm$^3$"),
         ("M", "Calcula el volumen de un cono de generatriz $10$ cm y radio $6$ cm.", "$h=8$: $" + pi(96) + "$ cm$^3$"),
         ("M", "Calcula el volumen de un cono de generatriz $13$ cm y radio $5$ cm.", "$h=12$: $" + pi(100) + "$ cm$^3$"),
         ("M", "Un cono tiene volumen $50\\pi$ cm$^3$ y radio $5$ cm. ¿Cuál es su altura?", R(6) + " cm"),
         ("M", "Un cono tiene volumen $27\\pi$ cm$^3$ y altura $9$ cm. ¿Cuál es su radio?", R(3) + " cm"),
         ("M", "Un cono de helado tiene radio $3$ cm y altura $12$ cm. ¿Cuántos cm$^3$ de helado contiene lleno?", P(36) + " cm$^3$"),
         ("A", "Si la altura de un cono se duplica y el radio se mantiene, ¿qué pasa con el volumen? ¿Y si se duplica el radio?", "Se " + R("duplica") + "; con el radio, se " + R("multiplica por $4$") + "."),
          ("A", "Un cono y un cilindro tienen el mismo radio y el mismo volumen. ¿Qué relación hay entre sus alturas?", "La del cono es el " + R("triple") + "."),
          ("A", "Con un sector de $216^\\circ$ y radio $10$ cm se arma un cono. Calcula su volumen.", "$r=6$, $h=8$: $" + pi(96) + "$ cm$^3$"),
          ("A", "Un vaso cónico de radio $4$ cm y altura $9$ cm se llena hasta la mitad de su altura. ¿Qué fracción del volumen contiene?", "El cono de agua tiene medidas a la mitad: $" + R("\\dfrac18") + "$")]
    L.append(("M", "Calcula el volumen de un cono de diámetro $12$ cm y altura $5$ cm.", "$r=6$: " + P(60) + " cm$^3$"))
    K.seccion("Volumen del cono", S(5), "practica",
              "Usa $V=\\dfrac{\\pi r^2h}{3}$: un tercio del cilindro de igual base y altura.", L, cols=1, cols_sol=1, hab="Resolver problemas")

    # ================================================================== 6. Compuestos y problemas
    silo = T(cilindro_cmd(1.0, 2.0, nom_r="r", nom_h="h") + "\n" + cono_cmd(1.0, 1.2, 0, 2.0, nom_r="", nom_h="", nom_g="g"), 0.7)
    helado = T("\\filldraw[fill=naranjo!25] (-1,2.6) arc (180:0:1 and 1);\n"
               "\\filldraw[fill=azul!12] (-1,2.6) -- (0,0) -- (1,2.6) arc (0:-180:1 and 0.35);\n"
               "\\draw (-1,2.6) arc (180:0:1 and 0.35); \\draw[aux] (0,0) -- node[left, font=\\small] {$h$} (0,2.6);\n"
               "\\draw[thin] (0,2.6) -- node[above, font=\\small, inner sep=1pt] {$r$} (1,2.6);", 0.6)
    L = [("B", "Un silo es un cilindro de $3$ m de radio y $10$ m de altura con un techo cónico de $4$ m de altura. Calcula su volumen.\\\\" + F.m(silo), "$90\\pi+12\\pi=" + pi(102) + "$ m$^3$"),
         ("B", "Un trompo está formado por un cono de radio $2$ cm y altura $3$ cm. ¿Cuál es su volumen?", P(4) + " cm$^3$"),
         ("B", "Dos conos iguales de radio $3$ cm y altura $4$ cm se unen por la base. ¿Cuál es el volumen del cuerpo?", P(24) + " cm$^3$"),
         ("B", "Un lápiz es un cilindro de radio $0{,}4$ cm y $15$ cm con una punta cónica de $2$ cm. ¿Qué volumen tiene la punta?", "$\\dfrac{0{,}16\\pi\\cdot2}{3}\\approx" + R("0{,}33") + "$ cm$^3$"),
         ("M", "Calcula el área exterior del silo: cilindro de radio $3$ m y altura $10$ m, techo cónico de generatriz $5$ m, sin contar el piso.", "$60\\pi+15\\pi=" + pi(75) + "$ m$^2$"),
         ("M", "A un cilindro de radio $3$ cm y altura $4$ cm se le quita un cono de igual base y altura. ¿Qué volumen queda?", "$36\\pi-12\\pi=" + pi(24) + "$ cm$^3$"),
         ("M", "Un embudo cónico tiene radio $5$ cm y altura $12$ cm. ¿Cuántos mL caben? Usa $\\pi\\approx3{,}14$.", "$100\\pi\\approx" + R(314) + "$ mL"),
         ("M", "Una pirámide de base cuadrada de $6$ cm de lado y altura $4$ cm se pone sobre un cubo de $6$ cm. Calcula el volumen total.", "$216+48=" + R(264) + "$ cm$^3$"),
         ("M", "Una casa tiene forma de cubo de $8$ m con techo piramidal de $3$ m de altura. ¿Qué volumen de aire contiene?", "$512+64=" + R(576) + "$ m$^3$"),
         ("A", "Un cono de helado de radio $3$ cm y altura $12$ cm está lleno y tiene encima media esfera de radio $3$ cm (volumen $18\\pi$ cm$^3$). Calcula el helado total.\\\\" + F.m(helado), "$36\\pi+18\\pi=" + pi(54) + "$ cm$^3$"),
          ("A", "Un montón de arena cónico tiene $6$ m de diámetro y $2$ m de alto. ¿Cuántos viajes hace un camión de $5$ m$^3$?", "$6\\pi\\approx18{,}84$ m$^3$: " + R(4) + " viajes."),
          ("A", "Un vaso cónico de radio $4$ cm y altura $12$ cm se vacía en un cilindro de radio $4$ cm. ¿Hasta qué altura llega el agua?", R(4) + " cm (la tercera parte)."),
          ("A", "Una pirámide y un cono tienen altura $9$ cm; la pirámide tiene base cuadrada de $6$ cm y el cono radio $3$ cm. ¿Cuál tiene más volumen?", "$108$ contra $27\\pi\\approx84{,}8$: la " + R("pirámide") + ".")]
    L.append(("M", "Un cono de radio $3$ cm y altura $4$ cm se pone sobre un cilindro de igual radio y $10$ cm de alto. Calcula el volumen total.", "$90\\pi+12\\pi=" + pi(102) + "$ cm$^3$"))
    K.seccion("Cuerpos compuestos y problemas", S(6), "problema_rutinario",
              "Descompón el cuerpo en pirámides, conos, prismas y cilindros, y suma o resta sus volúmenes.", L, cols=1, cols_sol=1, hab="Modelar")

    # ================================================================== Teoría
    K.bloque(S(1), "Pirámide: elementos",
             "Una \\textbf{pirámide} tiene una base poligonal y caras laterales triangulares que concurren en la \\textbf{cúspide}. La \\textbf{altura} $h$ es la distancia de la cúspide a la base. En una pirámide regular, la \\textbf{apotema} $ap$ es la altura de una cara lateral, y $h$, $ap$ y la apotema de la base forman un triángulo rectángulo.",
             definicion="C=n+1\\qquad V=n+1\\qquad A=2n\\qquad ap^2=h^2+ap_B^2",
             ejemplos=[("Pirámide de base cuadrada de lado $6$ y altura $4$.", "$ap_B=3$ y $ap=\\ro{5}$."),
                       ("Pirámide pentagonal.", "$6+6=\\ro{10+2}$.")],
             ilustracion=F.fila([fp4, fpap, red_piramide()]), n_ej=4, cols=1)
    K.bloque(S(2), "Área y volumen de la pirámide",
             "El área lateral es la suma de los triángulos de las caras: $\\dfrac{P_B\\cdot ap}{2}$. El volumen es un tercio del prisma de igual base y altura: un cubo se descompone en tres pirámides iguales.",
             definicion="A_L=\\dfrac{P_B\\cdot ap}{2}\\qquad A_T=A_B+A_L\\qquad V=\\dfrac{A_B\\cdot h}{3}",
             ejemplos=[("Base cuadrada de lado $10$ y altura $12$.", "$ap=13$, $A_T=\\ro{360}$ y $V=\\ro{400}$."),
                       ("Base $30$ y altura $9$.", "$V=\\ro{90}$.")],
             n_ej=4, cols=1)
    K.bloque(S(3), "Cono: elementos y red",
             "El \\textbf{cono recto} se genera al girar un triángulo rectángulo en torno a un cateto. Tiene base circular de radio $r$, altura $h$ y \\textbf{generatriz} $g$ (la hipotenusa que gira). En la red, la superficie lateral es un sector circular de radio $g$ cuyo arco mide $2\\pi r$.",
             definicion="g^2=r^2+h^2\\qquad\\theta=360^\\circ\\cdot\\dfrac{r}{g}",
             ejemplos=[("$r=3$ y $h=4$.", "$g=\\ro{5}$."),
                       ("$g=10$ y $r=6$.", "$h=\\ro{8}$ y $\\theta=\\ro{216^\\circ}$.")],
             ilustracion=F.fila([fco, fred]), n_ej=4, cols=1)
    K.bloque(S(4), "Área del cono",
             "El área del sector de la red es $\\dfrac{\\text{arco}\\cdot\\text{radio}}{2}=\\dfrac{2\\pi r\\cdot g}{2}$. El área total suma la base.",
             definicion="A_L=\\pi rg\\qquad A_T=\\pi r^2+\\pi rg=\\pi r(r+g)",
             ejemplos=[("$r=3$ y $g=5$.", "$A_T=9\\pi+15\\pi=\\ro{24\\pi}$."),
                       ("$r=6$ y $h=8$.", "$g=10$ y $A_T=\\ro{96\\pi}$.")],
             n_ej=4, cols=1)
    K.bloque(S(5), "Volumen del cono",
             "El volumen del cono es un tercio del cilindro de igual base y altura, igual que la pirámide respecto del prisma.",
             definicion="V=\\dfrac{\\pi r^2h}{3}",
             ejemplos=[("$r=3$ y $h=4$.", "$V=\\ro{12\\pi}$."),
                       ("$g=10$ y $r=6$.", "$h=8$ y $V=\\ro{96\\pi}$.")],
             ilustracion=F.fila([cilindro(), fco]), n_ej=4, cols=1)
    K.bloque(S(6), "Cuerpos compuestos y problemas",
             "Silos, lápices, conos de helado y casas con techo son cuerpos compuestos. Se descomponen en cuerpos conocidos: los volúmenes se suman (o se restan si hay huecos) y en el área exterior solo cuentan las superficies a la vista.",
             definicion="V=V_1+V_2\\qquad A_{\\text{ext}}=\\text{superficies a la vista}",
             ejemplos=[("Silo: cilindro $r=3$, $h=10$ y cono de $4$ m.", "$\\ro{102\\pi}$ m$^3$."),
                       ("Cilindro menos cono de igual base y altura.", "Queda $\\ro{\\dfrac23}$ del cilindro.")],
             ilustracion=F.fila([silo]), n_ej=4, cols=1)

    # ================================================================== Ítems
    s = S
    K.sm(s(1), "B", "Una pirámide de base hexagonal tiene:", "$7$ caras",
         [("$6$ caras", "olvida la base"), ("$8$ caras", "cuenta dos bases"), ("$12$ caras", "cuenta aristas")], hab="Representar")
    K.vf(s(1), "M", "Toda pirámide tiene un número par de aristas.", True, "Tiene $2n$ aristas.")
    K.sm(s(2), "B", "El volumen de una pirámide de base $30$ cm$^2$ y altura $9$ cm es:", "$90$ cm$^3$",
         [("$270$ cm$^3$", "no divide por $3$"), ("$135$ cm$^3$", "divide por $2$"), ("$39$ cm$^3$", "suma")], hab="Resolver problemas")
    K.sm(s(2), "M", "Una pirámide de base cuadrada de lado $10$ cm y altura $12$ cm tiene apotema:", "$13$ cm",
         [("$\\sqrt{244}$ cm", "usa el lado completo"), ("$12$ cm", "confunde con la altura"), ("$17$ cm", "suma $12+5$")], hab="Resolver problemas")
    K.vf(s(2), "B", "Una pirámide tiene el mismo volumen que un prisma de igual base y altura.", False, "Tiene la tercera parte.")
    K.sm(s(3), "M", "Un cono de radio $6$ cm y generatriz $10$ cm tiene altura:", "$8$ cm",
         [("$4$ cm", "resta"), ("$\\sqrt{136}$ cm", "suma los cuadrados"), ("$16$ cm", "suma")], hab="Resolver problemas")
    K.vf(s(3), "B", "La generatriz de un cono es igual a su altura.", False, "La generatriz es la hipotenusa: es mayor.")
    K.sm(s(3), "A", "El sector de la red de un cono de $g=10$ y $r=6$ mide:", "$216^\\circ$",
         [("$60^\\circ$", "usa $r\\cdot10$"), ("$108^\\circ$", "divide por $2$"), ("$600^\\circ$", "invierte la razón")], hab="Resolver problemas")
    K.sm(s(4), "B", "El área lateral de un cono de radio $3$ y generatriz $5$ es:", "$15\\pi$",
         [("$24\\pi$", "da el área total"), ("$30\\pi$", "usa $2\\pi rg$"), ("$9\\pi$", "da la base")], hab="Resolver problemas")
    K.sm(s(4), "M", "El área total de un cono de radio $6$ y altura $8$ es:", "$96\\pi$",
         [("$84\\pi$", "usa $h$ en vez de $g$"), ("$60\\pi$", "da solo el área lateral"), ("$36\\pi$", "da la base")], hab="Resolver problemas")
    K.vf(s(4), "M", "El área lateral de un cono es $\\pi rg$.", True, "Es el área del sector de su red.")
    K.sm(s(5), "B", "El volumen de un cono de radio $3$ y altura $4$ es:", "$12\\pi$",
         [("$36\\pi$", "no divide por $3$"), ("$4\\pi$", "no eleva el radio"), ("$24\\pi$", "divide por $\\dfrac32$")], hab="Resolver problemas")
    K.sm(s(5), "A", "Un cono y un cilindro tienen igual radio e igual volumen. La altura del cono es:", "el triple de la del cilindro",
         [("igual", "no usa el factor"), ("la tercera parte", "invierte la relación"), ("el doble", "confunde factores")], hab="Argumentar")
    K.vf(s(5), "A", "Si se duplica el radio de un cono, su volumen se duplica.", False, "Se multiplica por $4$.")
    K.sm(s(6), "M", "Un silo (cilindro $r=3$, $h=10$ y cono de altura $4$) tiene volumen:", "$102\\pi$ m$^3$",
         [("$126\\pi$ m$^3$", "no divide el cono por $3$"), ("$90\\pi$ m$^3$", "olvida el techo"), ("$34\\pi$ m$^3$", "divide todo por $3$")], hab="Modelar")
    K.vf(s(6), "M", "Al quitar a un cilindro un cono de igual base y altura, quedan dos tercios del cilindro.", True, "$1-\\dfrac13=\\dfrac23$.")
    K.tp(s(2), "B", "Relaciona cada cuerpo con la fórmula de su volumen.",
         [("prisma", "$A_B\\cdot h$"), ("pirámide", "$\\dfrac{A_B\\cdot h}{3}$"), ("cilindro", "$\\pi r^2h$"), ("cono", "$\\dfrac{\\pi r^2h}{3}$")], ["$\\pi rg$"])

    ficha = {"numero": 1, "titulo": "Pirámide y cono",
             "oa": {"numero": "6", "texto": "Desarrollar la fórmula de los valores del área y del perímetro de sectores y segmentos circulares respectivamente, a partir de ángulos centrales de 60°, 90°, 120° y 180°, por medio de representaciones concretas; y desarrollar las fórmulas del área de la superficie y del volumen del cono."},
             "objetivo": "Reconocer los elementos de pirámides y conos y calcular sus áreas y volúmenes, también en cuerpos compuestos.",
             "indicadores": ["Reconocen elementos y redes de la pirámide.", "Calculan áreas y volúmenes de pirámides.", "Reconocen elementos y redes del cono.",
                             "Calculan áreas de conos.", "Calculan volúmenes de conos.", "Resuelven problemas con cuerpos compuestos."],
             "definicion": "El volumen de una pirámide o de un cono es un tercio del prisma o del cilindro de igual base y altura.",
             "ejemplo": "Un cono de radio $3$ cm y altura $4$ cm tiene $g=5$ cm, $A_T=24\\pi$ cm$^2$ y $V=12\\pi$ cm$^3$.", "figuras": []}
    K.escribir(ficha)
    F.escribir()
    registrar_catalogo(COD, {"estado": "migrado", "oa_numero": "OA 6", "oa_oficial": ficha["oa"]["texto"],
                             "oa_resumen": "Área y volumen de la pirámide y del cono.",
                             "oa_nota": "Borrador: número y texto del OA de 1° medio por contrastar con curriculumnacional.cl; la pirámide se incluye como apoyo del cono."})


if __name__ == "__main__":
    cono_mod()
