"""Geometría 2.º medio · Esfera.

Fuente: secciones «Esfera» y «Resumen de fórmulas y cuerpos semejantes» de la ficha del docente "Cuerpos geométricos"
(06_cuerpos.tex) y la guía de área y volumen de cuerpos (Jiménez Nieto). Las figuras llevan solo nombres (r, h, d);
las medidas van en el enunciado.
Uso (desde la raíz):  python3 herramientas/fabricas/geo_2m_esf.py  y luego  python3 herramientas/figuras_svg.py"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from algebra_2m import Contenido  # noqa: E402
from geo import Figuras, _f  # noqa: E402
from geo3d import T, cilindro, cilindro_cmd, cono  # noqa: E402
from geometria_7b import registrar_catalogo  # noqa: E402
from geo_7b_circ import pi  # noqa: E402

COD = "2M-GEO-ESF"
S = lambda k: f"{COD}-{k:02d}"  # noqa: E731
R = lambda t: f"\\ro{{{t}}}"  # noqa: E731
P = lambda k: "$" + pi(k) + "$"  # noqa: E731


def esfera_cmd(r=1.2, x0=0.0, y0=0.0, nom_r="r", relleno="azul!12"):
    """Esfera: contorno, ecuador (mitad trasera punteada), centro y radio."""
    ry = r * 0.3
    s = [f"\\filldraw[fill={relleno}] ({_f(x0)},{_f(y0)}) circle ({_f(r)});",
         f"\\draw ({_f(x0 - r)},{_f(y0)}) arc (180:360:{_f(r)} and {_f(ry)}); \\draw[oculta] ({_f(x0 + r)},{_f(y0)}) arc (0:180:{_f(r)} and {_f(ry)});",
         f"\\fill ({_f(x0)},{_f(y0)}) circle (1.1pt);"]
    if nom_r:
        s.append(f"\\draw[thin] ({_f(x0)},{_f(y0)}) -- node[above, font=\\small, inner sep=1.5pt] {{${nom_r}$}} ({_f(x0 + r)},{_f(y0)});")
    return "\n".join(s)


def esfera(nom_r="r", r=1.2, scale=0.7):
    return T(esfera_cmd(r, nom_r=nom_r), scale)


def elementos(scale=0.75):
    r = 1.4
    return T(esfera_cmd(r, nom_r="") + "\n"
             f"\\node[below left, font=\\small] at (0,0) {{$O$}};\n"
             f"\\draw[thin] (0,0) -- node[above left, font=\\small, inner sep=1pt] {{$r$}} ({_f(r * 0.6)},{_f(r * 0.8)});\n"
             f"\\draw[aux] (0,{_f(-r)}) -- (0,{_f(r)}); \\node[right, font=\\small] at (0,{_f(r * 0.55)}) {{$d$}};\n"
             f"\\node[font=\\footnotesize, right] at ({_f(r + 0.1)},{_f(-0.15)}) {{círculo máximo}};", scale)


def semiesfera(nom_r="r", r=1.2, scale=0.7):
    ry = r * 0.3
    return T(f"\\filldraw[fill=azul!12] ({_f(-r)},0) arc (180:0:{_f(r)}) arc (0:-180:{_f(r)} and {_f(ry)});\n"
             f"\\draw[fill=azul!5] (0,0) ellipse ({_f(r)} and {_f(ry)}); \\fill (0,0) circle (1.1pt);\n"
             f"\\draw[thin] (0,0) -- node[below, font=\\small, inner sep=1.5pt] {{${nom_r}$}} ({_f(r)},0);", scale)


def arquimedes(scale=0.6):
    """Cilindro de radio r y altura 2r con la esfera y el cono inscritos."""
    r = 1.2
    ry = r * 0.35
    return T(cilindro_cmd(r, 2 * r, 0, -r, nom_r="", nom_h="", relleno="white") + "\n"
             f"\\filldraw[fill=azul!12, fill opacity=0.8] (0,0) circle ({_f(r)});\n"
             f"\\draw[naranjo, thick] ({_f(-r)},{_f(-r)}) -- (0,{_f(r)}) -- ({_f(r)},{_f(-r)});\n"
             f"\\draw[oculta] ({_f(r)},0) arc (0:180:{_f(r)} and {_f(ry * 0.85)}); \\draw ({_f(-r)},0) arc (180:360:{_f(r)} and {_f(ry * 0.85)});\n"
             f"\\draw[thin] (0,0) -- node[above, font=\\small, inner sep=1pt] {{$r$}} ({_f(r)},0);\n"
             f"\\draw[|<->|, thin] ({_f(r + 0.35)},{_f(-r)}) -- node[right, font=\\small] {{$2r$}} ({_f(r + 0.35)},{_f(r)});", scale)


def capsula(scale=0.8):
    """Cilindro horizontal con dos semiesferas en los extremos."""
    r, L = 0.8, 2.4
    rx = r * 0.35
    return T(f"\\filldraw[fill=azul!12] (0,{_f(r)}) -- ({_f(L)},{_f(r)}) arc (90:-90:{_f(r)}) -- (0,{_f(-r)}) arc (270:90:{_f(r)});\n"
             f"\\draw (0,{_f(-r)}) arc (-90:90:{_f(rx)} and {_f(r)}); \\draw[oculta] (0,{_f(r)}) arc (90:270:{_f(rx)} and {_f(r)});\n"
             f"\\draw ({_f(L)},{_f(-r)}) arc (-90:90:{_f(rx)} and {_f(r)}); \\draw[oculta] ({_f(L)},{_f(r)}) arc (90:270:{_f(rx)} and {_f(r)});\n"
             f"\\draw[|<->|, thin] (0,{_f(-r - 0.3)}) -- node[below, font=\\small] {{$L$}} ({_f(L)},{_f(-r - 0.3)});\n"
             f"\\draw[thin] ({_f(L)},0) -- node[above, font=\\small, inner sep=1pt] {{$r$}} ({_f(L + r)},0); \\fill ({_f(L)},0) circle (1.1pt);", scale)


def dos_esferas(scale=0.8):
    return T(esfera_cmd(0.7, 0, 0, "r_1") + "\n" + esfera_cmd(1.4, 3.0, 0, "r_2"), scale)


def esf():
    K = Contenido(COD, "contenido/geometria/2M/esf", "Esfera", "Esfera (OA 6)",
                  "Elementos de la esfera, área, volumen, teorema de Arquímedes, cuerpos semejantes y cuerpos compuestos", "OA 6")
    F = Figuras(COD)
    fes, fel, fse, far, fca, fde = esfera(), elementos(), semiesfera(), arquimedes(), capsula(), dos_esferas()

    # ================================================================== 1. Elementos
    L = [("B", "Una esfera tiene diámetro $d=14$ cm. ¿Cuánto mide su radio?\\\\" + F.m(fel), R(7) + " cm"),
         ("B", "¿Qué figura plana se hace girar para generar una esfera? ¿En torno a qué eje?", "Un " + R("semicírculo") + " en torno a su " + R("diámetro") + "."),
         ("B", "¿Qué es un círculo máximo de una esfera?", "La sección por un plano que " + R("pasa por el centro") + ": tiene radio $r$."),
         ("B", "¿Cuántas caras planas, aristas y vértices tiene una esfera?", R("Ninguno") + ": solo una superficie curva."),
         ("B", "Nombra dos objetos cotidianos con forma de esfera y uno con forma de semiesfera.", "Por ejemplo, " + R("una pelota y una bolita") + "; " + R("un bol o una cúpula") + "."),
         ("M", "Un plano corta una esfera de radio $10$ cm a $6$ cm del centro. ¿Cuál es el radio del círculo de corte?", "$\\sqrt{100-36}=" + R(8) + "$ cm"),
         ("M", "Un plano corta una esfera de radio $13$ cm y determina un círculo de radio $5$ cm. ¿A qué distancia del centro está el plano?", R(12) + " cm"),
         ("M", "¿Por qué la esfera no tiene red?", "Porque su superficie " + R("no se puede extender en un plano sin deformarse") + "."),
         ("M", "La Tierra tiene un radio aproximado de $6{.}370$ km. ¿Cuánto mide el ecuador? Usa $\\pi\\approx3{,}14$.", "$2\\pi r\\approx" + R("40{.}004") + "$ km"),
         ("M", "Explica por qué la superficie esférica es el conjunto de puntos del espacio a distancia $r$ del centro, y no un círculo.", "El círculo está en un plano; la esfera considera " + R("todas las direcciones del espacio") + "."),
         ("A", "Un plano corta una esfera a $3$ cm del centro y el círculo de corte tiene área $16\\pi$ cm$^2$. Calcula el radio de la esfera.", "$s=4$: $r=\\sqrt{9+16}=" + R(5) + "$ cm"),
         ("A", "Dos planos paralelos cortan una esfera de radio $5$ cm, a $3$ y $4$ cm del centro, en lados opuestos. ¿Qué radios tienen los círculos y a qué distancia están?", "Radios " + R("$4$ y $3$ cm") + "; distancia " + R(7) + " cm."),
         ("A", "¿Es posible que dos círculos máximos de una esfera no se corten? Justifica.", R("No") + ": ambos pasan por el centro y se cortan en un diámetro.")]
    L.append(("A", "Una esfera de radio $5$ cm se corta con un plano y el círculo de corte tiene radio $3$ cm. ¿Cuál es la distancia del plano al centro, y qué fracción del área del círculo máximo tiene la sección?", "$d=" + R(4) + "$ cm y $" + R("\\dfrac{9}{25}") + "$"))
    K.seccion("Esfera: elementos", S(1), "practica",
              "La esfera queda determinada por su centro $O$ y su radio $r$; un plano a distancia $a$ del centro la corta en un círculo de radio $\\sqrt{r^2-a^2}$.", L, cols=1, cols_sol=1, hab="Representar")

    # ================================================================== 2. Área
    L = [("B", "Calcula el área de una esfera de radio $r=3$ cm.\\\\" + F.m(fes), "$4\\pi\\cdot9=" + pi(36) + "$ cm$^2$"),
         ("B", "Calcula el área de una esfera de radio $5$ cm.", P(100) + " cm$^2$"),
         ("B", "Calcula el área de una esfera de diámetro $12$ cm.", "$r=6$: " + P(144) + " cm$^2$"),
         ("B", "Calcula el área de una esfera de radio $10$ m.", P(400) + " m$^2$"),
         ("B", "¿A cuántos círculos máximos equivale el área de la esfera?", "A " + R(4) + "."),
         ("M", "Una esfera tiene área $100\\pi$ cm$^2$. ¿Cuál es su radio?", "$r^2=25$: " + R(5) + " cm"),
         ("M", "Una esfera tiene área $196\\pi$ cm$^2$. ¿Cuál es su diámetro?", "$r=7$: " + R(14) + " cm"),
         ("M", "Una cúpula semiesférica tiene $5$ m de radio. ¿Cuántos m$^2$ de superficie exterior se pintan?\\\\" + F.m(fse), "$\\dfrac12\\cdot4\\pi\\cdot25=" + pi(50) + "$ m$^2$"),
         ("M", "Calcula el área total de una semiesfera maciza de radio $4$ cm.", "$32\\pi+16\\pi=" + pi(48) + "$ cm$^2$"),
         ("M", "Una pelota de radio $11$ cm se forra con cuero. ¿Cuánto cuero se necesita? Usa $\\pi\\approx3{,}14$.", "$484\\pi\\approx" + R("1{.}519{,}8") + "$ cm$^2$"),
         ("A", "Si el radio de una esfera se triplica, ¿qué pasa con su área?", "Se " + R("multiplica por $9$") + "."),
         ("A", "Demuestra que el área de la esfera de radio $r$ es igual al área lateral del cilindro de radio $r$ y altura $2r$.", "$2\\pi r\\cdot2r=" + R("4\\pi r^2") + "$"),
         ("A", "Una semiesfera tiene área total $75\\pi$ cm$^2$. Calcula su radio.", "$3\\pi r^2=75\\pi$: " + R(5) + " cm")]
    L.append(("A", "Una esfera y un cubo tienen la misma área, $96$ cm$^2$. ¿Cuál tiene mayor volumen? Usa $\\pi\\approx3{,}14$.", "Cubo: $64$ cm$^3$; esfera: $r\\approx2{,}76$, $V\\approx88$ cm$^3$. La " + R("esfera") + "."))
    K.seccion("Área de la esfera", S(2), "practica",
              "Usa $A=4\\pi r^2$; para una semiesfera, la parte curva es $2\\pi r^2$ y, si es maciza, se suma la base $\\pi r^2$.", L, cols=1, cols_sol=1, hab="Resolver problemas")

    # ================================================================== 3. Volumen y Arquímedes
    L = [("B", "Calcula el volumen de una esfera de radio $3$ cm.", "$\\dfrac43\\pi\\cdot27=" + pi(36) + "$ cm$^3$"),
         ("B", "Calcula el volumen de una esfera de radio $6$ cm.", P(288) + " cm$^3$"),
         ("B", "Calcula el volumen de una esfera de diámetro $6$ m.", "$r=3$: " + P(36) + " m$^3$"),
         ("B", "Calcula el volumen de una semiesfera de radio $3$ cm.", P(18) + " cm$^3$"),
         ("B", "Según Arquímedes, ¿qué fracción del cilindro circunscrito ocupa la esfera?\\\\" + F.m(far), "$" + R("\\dfrac23") + "$"),
         ("M", "Una esfera tiene volumen $288\\pi$ cm$^3$. ¿Cuál es su radio?", "$r^3=216$: " + R(6) + " cm"),
         ("M", "Una esfera tiene volumen $36\\pi$ cm$^3$. ¿Cuál es su área?", "$r=3$: " + P(36) + " cm$^2$"),
         ("M", "Un cilindro tiene volumen $90\\pi$ cm$^3$ y una esfera está inscrita en él. ¿Cuál es el volumen de la esfera?", "$\\dfrac23\\cdot90\\pi=" + pi(60) + "$ cm$^3$"),
         ("M", "Calcula los volúmenes del cono, la esfera y el cilindro de la figura de Arquímedes con $r=3$ cm.", "$" + R("18\\pi") + "$, $" + R("36\\pi") + "$ y $" + R("54\\pi") + "$ cm$^3$"),
         ("M", "Una pelota de radio $10$ cm, ¿cuántos litros de aire contiene? Usa $\\pi\\approx3{,}14$.", "$\\dfrac43\\pi\\cdot1{.}000\\approx4{.}187$ cm$^3\\approx" + R("4{,}2") + "$ L"),
         ("A", "Se funde una esfera de metal de $6$ cm de radio para fabricar un cilindro de $6$ cm de radio. ¿Qué altura tiene el cilindro?", "$288\\pi=36\\pi h$: $h=" + R(8) + "$ cm"),
         ("A", "Demuestra que $V_{\\text{cono}}:V_{\\text{esfera}}:V_{\\text{cilindro}}=1:2:3$ en la figura de Arquímedes.", "$\\dfrac{2\\pi r^3}{3}:\\dfrac{4\\pi r^3}{3}:2\\pi r^3=" + R("1:2:3") + "$"),
         ("A", "Una esfera y un cubo tienen el mismo volumen. Si la esfera tiene radio $3$ cm, ¿cuánto mide la arista del cubo? Usa $\\pi\\approx3{,}14$.", "$a^3\\approx113{,}04$: $a\\approx" + R("4{,}84") + "$ cm"),
         ("A", "¿Cuántas bolitas de radio $1$ cm se pueden fabricar fundiendo una esfera de radio $5$ cm?", "$\\dfrac{125}{1}=" + R(125) + "$")]
    K.seccion("Volumen de la esfera y teorema de Arquímedes", S(3), "practica",
              "Usa $V=\\dfrac43\\pi r^3$; la esfera ocupa $\\dfrac23$ del cilindro circunscrito.", L, cols=1, cols_sol=1, hab="Resolver problemas")

    # ================================================================== 4. Cuerpos semejantes
    L = [("B", "Dos esferas tienen radios $r_1=2$ cm y $r_2=6$ cm. ¿Cuál es la razón de semejanza?\\\\" + F.m(fde), R(3)),
         ("B", "¿Son semejantes dos esferas cualesquiera?", R("Sí") + ": solo dependen del radio."),
         ("B", "¿Son semejantes dos cubos cualesquiera?", R("Sí") + "."),
         ("B", "Dos cilindros tienen radios $2$ y $4$ cm y alturas $5$ y $10$ cm. ¿Son semejantes?", R("Sí") + ", razón $2$."),
         ("B", "Si la razón de semejanza de dos cuerpos es $2$, ¿cuál es la razón de sus volúmenes?", R(8)),
         ("M", "Dos esferas tienen radios $2$ y $6$ cm. ¿Cuántas veces mayor es el área y el volumen de la mayor?", "Área " + R("$9$ veces") + "; volumen " + R("$27$ veces") + "."),
         ("M", "Dos conos semejantes tienen alturas $4$ y $12$ cm. El menor tiene volumen $12\\pi$ cm$^3$. ¿Cuál es el volumen del mayor?", P(324) + " cm$^3$"),
         ("M", "Dos cilindros de radios $2$ y $3$ cm y alturas $4$ y $5$ cm, ¿son semejantes?", "$\\dfrac32\\neq\\dfrac54$: " + R("no") + "."),
         ("M", "Dos esferas tienen volúmenes $32\\pi$ y $108\\pi$ cm$^3$. ¿Cuál es la razón de sus radios?", "$\\dfrac{V_2}{V_1}=\\dfrac{27}{8}$: $" + R("\\dfrac32") + "$"),
         ("M", "Una maqueta a escala $1:20$ de un estanque esférico tiene volumen $2$ L. ¿Cuál es el volumen real?", "$2\\cdot8{.}000=" + R("16{.}000") + "$ L"),
         ("A", "Dos esferas tienen áreas $16\\pi$ y $64\\pi$ cm$^2$. ¿Cuál es la razón de sus volúmenes?", "$k=2$: " + R(8)),
         ("A", "Un globo esférico se infla hasta duplicar su volumen. ¿Por cuánto se multiplica su radio?", "Por $\\sqrt[3]{2}\\approx" + R("1{,}26") + "$"),
         ("A", "Un tarro cilíndrico de $10$ cm de alto contiene $500$ mL. ¿Qué altura tiene un tarro semejante que contiene $4$ L?", "$k^3=8$, $k=2$: " + R(20) + " cm")]
    L.append(("A", "Dos esferas semejantes tienen razón de áreas $\\dfrac49$. Si la menor tiene volumen $32\\pi$ cm$^3$, ¿cuál es el volumen de la mayor?", "$k=\\dfrac32$: $32\\pi\\cdot\\dfrac{27}{8}=" + pi(108) + "$ cm$^3$"))
    K.seccion("Cuerpos semejantes", S(4), "practica",
              "Si dos cuerpos son semejantes con razón $k$: longitudes en razón $k$, áreas en razón $k^2$ y volúmenes en razón $k^3$.", L, cols=1, cols_sol=1, hab="Argumentar")

    # ================================================================== 5. Compuestos y problemas
    helado = T("\\filldraw[fill=naranjo!25] (-1,2.6) arc (180:0:1 and 1);\n"
               "\\filldraw[fill=azul!12] (-1,2.6) -- (0,0) -- (1,2.6) arc (0:-180:1 and 0.35);\n"
               "\\draw (-1,2.6) arc (180:0:1 and 0.35); \\draw[aux] (0,0) -- node[left, font=\\small] {$h$} (0,2.6);\n"
               "\\draw[thin] (0,2.6) -- node[above, font=\\small, inner sep=1pt] {$r$} (1,2.6);", 0.6)
    L = [("B", "Una cápsula es un cilindro de largo $L=1$ cm y radio $r=0{,}3$ cm con dos semiesferas en los extremos. Calcula su volumen.\\\\" + F.m(fca), "$0{,}09\\pi+0{,}036\\pi=" + pi(0.126) + "$ cm$^3$"),
         ("B", "Un bol semiesférico tiene radio $9$ cm. ¿Cuántos cm$^3$ de sopa caben?", P(486) + " cm$^3$"),
         ("B", "Tres pelotas de radio $3$ cm se guardan en un tubo cilíndrico justo. ¿Qué altura tiene el tubo?", R(18) + " cm"),
         ("B", "Una naranja de radio $4$ cm se corta por la mitad. ¿Qué área tiene cada cara plana?", P(16) + " cm$^2$"),
         ("B", "Un estanque esférico tiene $2$ m de radio. ¿Cuál es su volumen?", "$\\dfrac{32\\pi}{3}\\approx" + R("33{,}5") + "$ m$^3$"),
         ("M", "Un cono de helado de radio $3$ cm y altura $12$ cm, lleno, tiene encima media esfera de radio $3$ cm. Calcula el helado total.\\\\" + F.m(helado), "$36\\pi+18\\pi=" + pi(54) + "$ cm$^3$"),
         ("M", "En el tubo de las tres pelotas de radio $3$ cm, ¿qué volumen queda vacío?", "$162\\pi-108\\pi=" + pi(54) + "$ cm$^3$"),
         ("M", "Un silo es un cilindro de radio $3$ m y altura $8$ m con techo semiesférico. Calcula su volumen.", "$72\\pi+18\\pi=" + pi(90) + "$ m$^3$"),
         ("M", "Un cubo de $10$ cm de arista contiene la mayor esfera posible. ¿Qué volumen queda libre? Usa $\\pi\\approx3{,}14$.", "$1{.}000-523{,}3\\approx" + R("476{,}7") + "$ cm$^3$"),
         ("M", "Se sumerge una bolita de radio $3$ cm en un vaso cilíndrico de radio $5$ cm con agua. ¿Cuánto sube el nivel?", "$36\\pi=25\\pi h$: $h=" + R("1{,}44") + "$ cm"),
         ("A", "Calcula el área exterior del silo de radio $3$ m y altura $8$ m con techo semiesférico, sin el piso.", "$48\\pi+18\\pi=" + pi(66) + "$ m$^2$"),
         ("A", "Una esfera de radio $r$ está inscrita en un cubo. ¿Qué porcentaje del cubo ocupa? Usa $\\pi\\approx3{,}14$.", "$\\dfrac{\\pi}{6}\\approx" + R("52{,}3\\%") + "$"),
         ("A", "Un tanque de gas es un cilindro de $6$ m de largo y $1$ m de radio con semiesferas en los extremos. ¿Cuántos litros contiene? Usa $\\pi\\approx3{,}14$.", "$\\dfrac{22\\pi}{3}\\approx23{,}03$ m$^3\\approx" + R("23{.}027") + "$ L"),
         ("A", "Una bola de helado de radio $3$ cm se derrite dentro de un cono de radio $3$ cm y altura $12$ cm. ¿Se rebalsa?", "$36\\pi$ y $36\\pi$: " + R("no; lo llena justo") + ".")]
    K.seccion("Cuerpos compuestos y problemas", S(5), "problema_rutinario",
              "Descompón el cuerpo en esferas, semiesferas, cilindros y conos; suma o resta volúmenes y cuenta solo las superficies a la vista.", L, cols=1, cols_sol=1, hab="Modelar")

    # ================================================================== Teoría
    K.bloque(S(1), "Esfera: elementos",
             "La \\textbf{superficie esférica} de centro $O$ y radio $r$ es el conjunto de los puntos del espacio que están a distancia $r$ de $O$; la \\textbf{esfera} es el cuerpo que limita. Se genera al girar un semicírculo en torno a su diámetro $d=2r$. Todo plano que pasa por el centro la corta en un \\textbf{círculo máximo}; un plano a distancia $a$ del centro la corta en un círculo de radio $\\sqrt{r^2-a^2}$.",
             definicion="d=2r\\qquad s=\\sqrt{r^2-a^2}",
             ejemplos=[("Diámetro $14$ cm.", "$r=\\ro{7}$ cm."),
                       ("Radio $10$, plano a $6$ del centro.", "Círculo de radio $\\ro{8}$.")],
             ilustracion=F.fila([fel]), n_ej=4, cols=1)
    K.bloque(S(2), "Área de la esfera",
             "El área de la esfera es igual a la de cuatro de sus círculos máximos, y también al área lateral del cilindro que la contiene. La esfera no tiene red. Una semiesfera tiene casquete de área $2\\pi r^2$ y, si es maciza, área total $3\\pi r^2$.",
             definicion="A=4\\pi r^2",
             ejemplos=[("$r=3$ cm.", "$A=\\ro{36\\pi}$ cm$^2$."),
                       ("$A=100\\pi$ cm$^2$.", "$r=\\ro{5}$ cm.")],
             ilustracion=F.fila([fes, fse]), n_ej=4, cols=1)
    K.bloque(S(3), "Volumen de la esfera y teorema de Arquímedes",
             "Si una esfera de radio $r$ se inscribe en un cilindro de radio $r$ y altura $2r$, y en ese cilindro se inscribe un cono, sus volúmenes están en la razón $1:2:3$ (cono, esfera, cilindro). Así, la esfera ocupa $\\dfrac23$ del cilindro: $\\dfrac23\\cdot2\\pi r^3=\\dfrac43\\pi r^3$.",
             definicion="V=\\dfrac43\\pi r^3\\qquad V_{\\text{cono}}:V_{\\text{esfera}}:V_{\\text{cilindro}}=1:2:3",
             ejemplos=[("$r=3$ cm.", "$V=\\ro{36\\pi}$ cm$^3$."),
                       ("Cilindro de $90\\pi$ cm$^3$.", "Esfera inscrita: $\\ro{60\\pi}$ cm$^3$.")],
             ilustracion=F.fila([far]), n_ej=4, cols=1)
    K.bloque(S(4), "Cuerpos semejantes",
             "Dos cuerpos son semejantes si uno es una ampliación o reducción del otro. Todas las esferas son semejantes entre sí, y también todos los cubos. Si la razón de semejanza es $k$, las longitudes están en razón $k$, las áreas en razón $k^2$ y los volúmenes en razón $k^3$.",
             definicion="\\dfrac{A_2}{A_1}=k^2\\qquad\\dfrac{V_2}{V_1}=k^3",
             ejemplos=[("Radios $2$ y $6$ cm.", "$k=3$: áreas $\\ro{9}$ veces, volúmenes $\\ro{27}$ veces."),
                       ("Conos de alturas $4$ y $12$; el menor, $12\\pi$.", "Mayor: $\\ro{324\\pi}$.")],
             ilustracion=F.fila([fde]), n_ej=4, cols=1)
    K.bloque(S(5), "Cuerpos compuestos y problemas",
             "Cápsulas, silos, tanques de gas y conos de helado combinan esferas o semiesferas con cilindros y conos. Dos semiesferas iguales forman una esfera. Si un cuerpo se funde o se sumerge, su volumen se conserva.",
             definicion="V=V_1+V_2\\qquad V_{\\text{antes}}=V_{\\text{después}}",
             ejemplos=[("Cápsula: $L=1$, $r=0{,}3$.", "$\\ro{0{,}126\\pi}$ cm$^3$."),
                       ("Esfera de radio $6$ fundida en cilindro de radio $6$.", "$h=\\ro{8}$ cm.")],
             ilustracion=F.fila([fca, cono(nom_g="")]), n_ej=4, cols=1)

    # ================================================================== Ítems
    s = S
    K.sm(s(1), "B", "La esfera se genera al girar:", "un semicírculo en torno a su diámetro",
         [("un rectángulo en torno a un lado", "da un cilindro"), ("un triángulo rectángulo en torno a un cateto", "da un cono"), ("un círculo en torno a una tangente", "no da una esfera")], hab="Representar")
    K.vf(s(1), "M", "Todo plano que corta una esfera determina un círculo máximo.", False, "Solo si pasa por el centro.")
    K.sm(s(2), "B", "El área de una esfera de radio $5$ cm es:", "$100\\pi$ cm$^2$",
         [("$25\\pi$ cm$^2$", "da un círculo máximo"), ("$\\dfrac{500\\pi}{3}$ cm$^2$", "da el volumen"), ("$20\\pi$ cm$^2$", "no eleva el radio")], hab="Resolver problemas")
    K.sm(s(2), "M", "El área total de una semiesfera maciza de radio $4$ cm es:", "$48\\pi$ cm$^2$",
         [("$32\\pi$ cm$^2$", "olvida la base"), ("$64\\pi$ cm$^2$", "da la esfera completa"), ("$16\\pi$ cm$^2$", "da solo la base")], hab="Resolver problemas")
    K.vf(s(2), "A", "El área de la esfera es igual al área lateral del cilindro circunscrito.", True, "$2\\pi r\\cdot2r=4\\pi r^2$.")
    K.sm(s(3), "B", "El volumen de una esfera de radio $3$ cm es:", "$36\\pi$ cm$^3$",
         [("$27\\pi$ cm$^3$", "olvida el factor $\\dfrac43$"), ("$12\\pi$ cm$^3$", "no eleva al cubo"), ("$108\\pi$ cm$^3$", "multiplica por $4$")], hab="Resolver problemas")
    K.sm(s(3), "M", "Una esfera inscrita en un cilindro de $90\\pi$ cm$^3$ tiene volumen:", "$60\\pi$ cm$^3$",
         [("$30\\pi$ cm$^3$", "da el cono"), ("$45\\pi$ cm$^3$", "divide por $2$"), ("$90\\pi$ cm$^3$", "no aplica la razón")], hab="Argumentar")
    K.vf(s(3), "B", "Los volúmenes del cono, la esfera y el cilindro de Arquímedes están en razón $1:2:3$.", True, "Es el teorema de Arquímedes.")
    K.sm(s(4), "M", "Dos esferas de radios $2$ y $6$ cm. El volumen de la mayor es:", "$27$ veces el de la menor",
         [("$3$ veces", "usa la razón lineal"), ("$9$ veces", "usa la razón de áreas"), ("$4$ veces", "resta los radios")], hab="Argumentar")
    K.vf(s(4), "B", "Dos esferas cualesquiera son semejantes.", True, "Solo dependen del radio.")
    K.sm(s(4), "A", "Un tarro de $10$ cm de alto contiene $500$ mL. Uno semejante de $4$ L mide:", "$20$ cm",
         [("$80$ cm", "usa la razón lineal"), ("$40$ cm", "usa $k^2$"), ("$28{,}3$ cm", "usa la raíz cuadrada")], hab="Modelar")
    K.sm(s(5), "M", "Un silo cilíndrico de radio $3$ m y altura $8$ m con techo semiesférico tiene volumen:", "$90\\pi$ m$^3$",
         [("$108\\pi$ m$^3$", "suma la esfera completa"), ("$72\\pi$ m$^3$", "olvida el techo"), ("$84\\pi$ m$^3$", "usa un cono como techo")], hab="Modelar")
    K.vf(s(5), "M", "Al fundir una esfera para formar otro cuerpo, el área se conserva.", False, "Se conserva el volumen, no el área.")
    K.sm(s(5), "A", "Una esfera de radio $5$ cm se funde en bolitas de radio $1$ cm. Se obtienen:", "$125$ bolitas",
         [("$25$ bolitas", "usa la razón de áreas"), ("$5$ bolitas", "usa la razón lineal"), ("$100$ bolitas", "multiplica por $4$")], hab="Resolver problemas")
    K.tp(s(2), "B", "Relaciona cada medida con su fórmula.",
         [("área de la esfera", "$4\\pi r^2$"), ("volumen de la esfera", "$\\dfrac43\\pi r^3$"), ("área de la semiesfera maciza", "$3\\pi r^2$"), ("volumen de la semiesfera", "$\\dfrac23\\pi r^3$")], ["$2\\pi r$"])

    ficha = {"numero": 1, "titulo": "Esfera",
             "oa": {"numero": "6", "texto": "Desarrollar las fórmulas para encontrar el área de la superficie y el volumen de la esfera: conjeturando la fórmula; representando de manera concreta y simbólica, de manera manual y/o con software educativo; resolviendo problemas de la vida diaria y de geometría."},
             "objetivo": "Reconocer los elementos de la esfera, calcular su área y su volumen, aplicar el teorema de Arquímedes y la semejanza de cuerpos, y resolver problemas con cuerpos compuestos.",
             "indicadores": ["Reconocen los elementos de la esfera y sus secciones planas.", "Calculan el área de esferas y semiesferas.", "Calculan el volumen de la esfera y aplican el teorema de Arquímedes.",
                             "Relacionan la razón de semejanza con áreas y volúmenes de cuerpos.", "Resuelven problemas con cuerpos compuestos."],
             "definicion": "La \\textbf{esfera} de radio $r$ tiene área $4\\pi r^2$ y volumen $\\dfrac43\\pi r^3$.",
             "ejemplo": "Una esfera de radio $3$ cm tiene $A=36\\pi$ cm$^2$ y $V=36\\pi$ cm$^3$.", "figuras": []}
    K.escribir(ficha)
    F.escribir()
    registrar_catalogo(COD, {"estado": "migrado", "oa_numero": "OA 6", "oa_oficial": ficha["oa"]["texto"],
                             "oa_resumen": "Área y volumen de la esfera.",
                             "oa_nota": "Borrador: número y texto del OA de 2° medio por contrastar con curriculumnacional.cl."})


if __name__ == "__main__":
    esf()
