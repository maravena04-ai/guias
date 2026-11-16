"""Geometría 8.º básico · Área y volumen de prismas y cilindros.

Fuente: ficha del docente "Cuerpos geométricos" (06_cuerpos.tex). Pirámide y cono van a 1M-GEO-CONO y la esfera a
2M-GEO-ESF. Pitágoras se ve en 8B-GEO-PIT, después de este contenido: aquí, si falta un lado o el área de una base con
raíz, el enunciado lo da. Las figuras llevan nombres (a, b, c, h, r) y las medidas van en el enunciado.
Uso (desde la raíz):  python3 herramientas/fabricas/geo_8b_pris.py  y luego  python3 herramientas/figuras_svg.py"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from algebra_2m import Contenido  # noqa: E402
from geo import Figuras  # noqa: E402
from geo3d import T, caja, cilindro, cilindro_cmd, cubo, prisma_base, prisma_cmd, prisma_regular, red, red_cilindro, red_prisma_tri  # noqa: E402
from geometria_7b import registrar_catalogo  # noqa: E402
from geo_7b_circ import pi  # noqa: E402

COD = "8B-GEO-PRIS"
S = lambda k: f"{COD}-{k:02d}"  # noqa: E731
R = lambda t: f"\\ro{{{t}}}"  # noqa: E731
P = lambda k: "$" + pi(k) + "$"  # noqa: E731


def pris():
    K = Contenido(COD, "contenido/geometria/8B/pris", "Área y volumen de prismas y cilindros", "Prismas y cilindros (OA 11)",
                  "Cuerpos geométricos, fórmula de Euler, redes, área total, volumen y unidades, cubo, paralelepípedo, prismas rectos, cilindro y cuerpos compuestos",
                  "OA 11")
    F = Figuras(COD)
    fcaja, fcubo, fhex, ftri, fcil = caja(), cubo(), prisma_regular(6), prisma_regular(3), cilindro()
    ftrir = prisma_base([(0, 0), (2.4, 0), (0, 1.4)], 2.0, {("b", 0): "a", ("b", 2): "b", ("h", 1): "h"})

    # ================================================================== 1. Cuerpos y Euler
    L = [("B", "¿Cuántas caras, vértices y aristas tiene un cubo?", R("$6$, $8$ y $12$") + "."),
         ("B", "¿Es el cilindro un poliedro? Explica.", R("No") + ": tiene una superficie curva; es un cuerpo redondo."),
         ("B", "¿Cuántas caras tiene un prisma de base hexagonal?", "$6+2=" + R(8) + "$"),
         ("B", "Nombra los cinco poliedros regulares.", R("Tetraedro, cubo, octaedro, dodecaedro e icosaedro") + "."),
         ("B", "¿Qué cuerpo se genera al girar un rectángulo en torno a uno de sus lados?", "Un " + R("cilindro") + ".")]
    for n, nom in ((5, "pentagonal"), (8, "octagonal")):
        L.append(("M", f"Calcula las caras, vértices y aristas de un prisma {nom} y verifica la fórmula de Euler.",
                  f"$C={n + 2}$, $V={2 * n}$, $A={3 * n}$: $" + R(f"{n + 2}+{2 * n}={3 * n}+2") + "$"))
    L += [("M", "Verifica la fórmula de Euler en una pirámide de base pentagonal.", "$C=6$, $V=6$, $A=10$: $" + R("6+6=10+2") + "$"),
          ("M", "Un poliedro tiene $8$ caras y $12$ aristas. ¿Cuántos vértices tiene?", "$8+V=14\\Rightarrow V=" + R(6) + "$"),
          ("M", "Un prisma tiene $15$ aristas. ¿Qué polígono es su base?", "$3n=15$: un " + R("pentágono") + "."),
          ("M", "Un poliedro tiene $12$ vértices y $30$ aristas. ¿Cuántas caras tiene?", R(20)),
          ("A", "¿Puede existir un prisma con $20$ aristas? Explica.", R("No") + ": las aristas de un prisma son $3n$ y $20$ no es múltiplo de $3$."),
          ("A", "Un prisma tiene $24$ vértices. ¿Cuántas caras y aristas tiene?", "$n=12$: " + R("$14$ caras y $36$ aristas") + "."),
          ("A", "Explica por qué un prisma de base de $n$ lados tiene $n+2$ caras, $2n$ vértices y $3n$ aristas.",
           "Tiene " + R("$2$ bases y $n$ caras laterales") + "; $n$ vértices en cada base; $n$ aristas en cada base y $n$ laterales."),
          ("A", "¿Por qué no existe un poliedro regular con caras hexagonales?", "En cada vértice concurren al menos tres caras: $3\\cdot120^\\circ=" + R("360^\\circ") + "$ y la figura queda plana.")]
    L.append(("M", "Verifica la fórmula de Euler en el octaedro: $8$ caras, $6$ vértices y $12$ aristas.", "$" + R("8+6=12+2") + "$"))
    K.seccion("Cuerpos geométricos y fórmula de Euler", S(1), "practica",
              "Reconoce los elementos de cada cuerpo y usa la fórmula de Euler $C+V=A+2$.", L, cols=1, cols_sol=1, hab="Representar")

    # ================================================================== 2. Redes y área total
    r_si = [(1, 0), (0, 1), (1, 1), (2, 1), (3, 1), (1, 2)]
    r_no = [(0, 0), (1, 0), (2, 0), (3, 0), (1, 1), (2, 1)]
    r_si2 = [(0, 0), (0, 1), (1, 1), (2, 1), (2, 2), (3, 2)]
    L = [("B", "¿Esta red se puede doblar para formar un cubo?\\\\" + F.m(red(r_si)), R("Sí") + ": una columna de cuatro caras y una a cada lado."),
         ("B", "¿Esta red se puede doblar para formar un cubo?\\\\" + F.m(red(r_no)), R("No") + ": las dos caras de arriba se superponen."),
         ("B", "¿Qué cuerpo forma esta red?\\\\" + F.m(red_cilindro()), "Un " + R("cilindro") + "."),
         ("B", "¿Qué cuerpo forma esta red?\\\\" + F.m(red_prisma_tri()), "Un " + R("prisma triangular") + "."),
         ("M", "¿Esta red forma un cubo?\\\\" + F.m(red(r_si2)), R("Sí") + " (red en escalera)."),
         ("M", "Calcula el área total de un cubo de arista $5$ cm.", "$6\\cdot25=" + R(150) + "$ cm$^2$"),
         ("M", "Calcula el área total de una caja de $8\\times5\\times3$ cm.", "$2(40+24+15)=" + R(158) + "$ cm$^2$"),
         ("M", "En la red del cilindro, ¿cuánto mide el largo del rectángulo si $r=4$ cm?", "La longitud de la circunferencia: $" + pi(8) + "$ cm"),
         ("M", "Un prisma tiene base de perímetro $18$ cm y altura $10$ cm. ¿Cuánto mide su área lateral?", "$18\\cdot10=" + R(180) + "$ cm$^2$"),
         ("A", "¿Cuántas redes distintas tiene el cubo?", R(11) + "."),
         ("A", "Una caja de $30\\times20$ cm sin tapa se arma recortando un cuadrado de $5$ cm en cada esquina. ¿Qué área de cartón queda?", "$600-4\\cdot25=" + R(500) + "$ cm$^2$"),
         ("A", "Si la arista de un cubo se duplica, ¿qué pasa con su área total?", "Se " + R("multiplica por $4$") + "."),
         ("A", "Un cubo tiene área total $294$ cm$^2$. ¿Cuánto mide su arista?", "$a^2=49$: $a=" + R(7) + "$ cm")]
    L.append(("M", "Calcula el área total de un cubo de arista $1{,}5$ m.", "$6\\cdot2{,}25=" + R("13{,}5") + "$ m$^2$"))
    K.seccion("Redes y área total", S(2), "practica",
              "Imagina el cuerpo desarmado sobre el plano: el área total es la suma de las áreas de todas sus caras.", L, cols=1, cols_sol=1, hab="Representar")

    # ================================================================== 3. Volumen y unidades
    L = [("B", "¿Cuántos cubos de $1$ cm$^3$ forman una caja de $3\\times2\\times2$ cm?", R(12)),
         ("B", "¿Cuántos cm$^3$ tiene $1$ dm$^3$?", R("1{.}000")),
         ("B", "¿A cuántos litros equivale $1$ dm$^3$?", R("1") + " L"),
         ("B", "¿Cuántos litros caben en $1$ m$^3$?", R("1{.}000") + " L")]
    for v, de, a, r in (("2{,}4", "m$^3$", "L", "2{.}400"), ("3{.}500", "cm$^3$", "L", "3{,}5"), ("0{,}75", "L", "cm$^3$", "750"),
                        ("4{.}200", "L", "m$^3$", "4{,}2"), ("5", "m$^3$", "dm$^3$", "5{.}000")):
        L.append(("M", f"Expresa ${v}$ {de} en {a}.", "$" + R(r) + "$ " + a))
    L += [("M", "¿Cuántos mL caben en un envase de $250$ cm$^3$?", R(250) + " mL"),
          ("A", "¿Cuántos cm$^3$ tiene $1$ m$^3$? ¿Por qué no son $100$?", "$100^3=" + R("1{.}000{.}000") + "$: el metro cúbico tiene $100$ cm de largo, ancho y alto."),
          ("A", "Un estanque de $2{,}5$ m$^3$ se llena con baldes de $10$ L. ¿Cuántos baldes se necesitan?", "$2{.}500\\div10=" + R(250) + "$"),
          ("A", "Dos cuerpos tienen igual altura y sus cortes paralelos a la base tienen igual área. ¿Qué se puede afirmar de sus volúmenes?", "Son " + R("iguales") + " (principio de Cavalieri)."),
          ("A", "¿Qué se mide en cm$^2$ y qué en cm$^3$ al hablar de una caja?", "En cm$^2$, el " + R("cartón que la cubre") + "; en cm$^3$, lo " + R("que cabe dentro") + ".")]
    L.append(("M", "Expresa $1{,}25$ L en cm$^3$.", "$" + R("1{.}250") + "$ cm$^3$"))
    K.seccion("Volumen y unidades de volumen", S(3), "practica",
              "Recuerda: $1$ dm$^3=1$ L, $1$ cm$^3=1$ mL y $1$ m$^3=1{.}000$ L.", L, cols=1, cols_sol=1, hab="Representar")

    # ================================================================== 4. Cubo y paralelepípedo
    L = [("B", "Calcula el área total y el volumen del cubo si $a=7$ cm.\\\\" + F.m(fcubo), "$A_T=" + R(294) + "$ cm$^2$ y $V=" + R(343) + "$ cm$^3$"),
         ("B", "Calcula el volumen del paralelepípedo si $a=10$ cm, $b=4$ cm y $c=6$ cm.\\\\" + F.m(fcaja), "$V=" + R(240) + "$ cm$^3$"),
         ("B", "Calcula el área total del paralelepípedo de $10\\times4\\times6$ cm.", "$2(40+60+24)=" + R(248) + "$ cm$^2$"),
         ("B", "Calcula el volumen de un cubo de arista $3$ m.", R(27) + " m$^3$"),
         ("M", "Un cubo tiene volumen $64$ cm$^3$. Calcula su área total.", "$a=4$: $A_T=" + R(96) + "$ cm$^2$"),
         ("M", "Una caja de $20\\times10$ cm de base tiene volumen $3{.}000$ cm$^3$. ¿Cuál es su altura?", R(15) + " cm"),
         ("M", "Un acuario de $60\\times30\\times40$ cm, ¿cuántos litros contiene lleno?", "$72{.}000$ cm$^3=" + R(72) + "$ L"),
         ("M", "Una piscina de $10\\times5\\times1{,}6$ m, ¿cuántos litros contiene?", "$80$ m$^3=" + R("80{.}000") + "$ L"),
         ("M", "¿Cuántos cubos de $2$ cm de arista caben en una caja de $10\\times6\\times4$ cm?", "$5\\cdot3\\cdot2=" + R(30) + "$"),
         ("A", "Si la arista de un cubo se duplica, ¿qué pasa con su volumen?", "Se " + R("multiplica por $8$") + "."),
         ("A", "Una caja sin tapa se arma con una lámina de $30\\times20$ cm recortando cuadrados de $5$ cm en las esquinas. Calcula su volumen.", "$20\\cdot10\\cdot5=" + R("1{.}000") + "$ cm$^3$"),
         ("A", "Un paralelepípedo tiene aristas en razón $1:2:3$ y volumen $48$ cm$^3$. Calcula sus aristas.", "$6x^3=48$: " + R("$2$, $4$ y $6$ cm") + "."),
         ("A", "La piscina de $10\\times5\\times1{,}6$ m se reviste con cerámica en el fondo y las paredes. ¿Cuántos m$^2$ se necesitan?", "$50+2(16+8)=" + R(98) + "$ m$^2$")]
    L.append(("M", "Una caja tiene volumen $360$ cm$^3$, largo $12$ cm y ancho $5$ cm. ¿Cuál es su altura?", R(6) + " cm"))
    K.seccion("Cubo y paralelepípedo", S(4), "practica",
              "Usa $A_T=6a^2$ y $V=a^3$ en el cubo; $A_T=2(ab+ac+bc)$ y $V=abc$ en el paralelepípedo.", L, cols=1, cols_sol=1, hab="Resolver problemas")

    # ================================================================== 5. Prismas rectos
    L = [("B", "Calcula el volumen de un prisma de área basal $30$ cm$^2$ y altura $9$ cm.", R(270) + " cm$^3$"),
         ("B", "La base del prisma es un triángulo rectángulo con $a=4$ cm, $b=3$ cm e hipotenusa $5$ cm, y $h=10$ cm. Calcula su volumen.\\\\" + F.m(ftrir),
          "$A_B=6$: $V=" + R(60) + "$ cm$^3$"),
         ("B", "Calcula el área total del prisma anterior.", "$2\\cdot6+12\\cdot10=" + R(132) + "$ cm$^2$"),
         ("B", "Un prisma hexagonal regular tiene $A_B=24$ cm$^2$ y $h=5$ cm. Calcula su volumen.\\\\" + F.m(fhex), R(120) + " cm$^3$"),
         ("M", "Un prisma triangular regular tiene lado basal $a=6$ cm, área basal $15{,}6$ cm$^2$ y $h=10$ cm. Calcula su área total y su volumen.\\\\" + F.m(ftri),
          "$A_T=2\\cdot15{,}6+18\\cdot10=" + R("211{,}2") + "$ cm$^2$ y $V=" + R(156) + "$ cm$^3$"),
         ("M", "Un prisma pentagonal regular tiene lado basal $4$ cm, apotema basal $2{,}75$ cm y altura $9$ cm. Calcula su volumen.", "$A_B=27{,}5$: $V=" + R("247{,}5") + "$ cm$^3$"),
         ("M", "Un prisma de base triángulo rectángulo de catetos $5$ y $12$ cm (hipotenusa $13$ cm) mide $20$ cm de alto. Calcula su área total y su volumen.",
          "$A_T=2\\cdot30+30\\cdot20=" + R(660) + "$ cm$^2$ y $V=" + R(600) + "$ cm$^3$"),
         ("M", "Un prisma de volumen $360$ cm$^3$ tiene altura $12$ cm. ¿Cuál es su área basal?", R(30) + " cm$^2$"),
         ("M", "Un prisma de base trapecio (bases $6$ y $4$ cm, altura del trapecio $3$ cm) mide $10$ cm de largo. Calcula su volumen.", "$A_B=15$: $V=" + R(150) + "$ cm$^3$"),
         ("A", "Una piscina mide $10$ m de largo y $4$ m de ancho, y su profundidad va de $1$ m a $2$ m. ¿Cuántos litros caben?", "Prisma de base trapecio: $15\\cdot4=60$ m$^3=" + R("60{.}000") + "$ L"),
         ("A", "Un prisma y otro de igual altura tienen bases de $12$ y $18$ cm$^2$. ¿Qué fracción del volumen del segundo es el primero?", R("\\dfrac23")),
         ("A", "Un prisma hexagonal regular tiene lado $2$ cm, área basal $10{,}4$ cm$^2$ y altura $8$ cm. Calcula su área total.", "$2\\cdot10{,}4+12\\cdot8=" + R("116{,}8") + "$ cm$^2$"),
         ("A", "Una carpa con forma de prisma triangular tiene base de $3$ m y altura $2$ m en el triángulo, y $4$ m de largo. ¿Cuánto aire contiene?", "$3\\cdot4=" + R(12) + "$ m$^3$")]
    for i, (d, e, s_) in enumerate(L):
        if s_.startswith("\\ro{\\dfrac"):
            L[i] = (d, e, "$" + s_ + "$")
    L.append(("M", "Un prisma cuadrangular regular tiene lado basal $5$ cm y altura $8$ cm. Calcula su área total y su volumen.", "$A_T=50+160=" + R(210) + "$ cm$^2$ y $V=" + R(200) + "$ cm$^3$"))
    K.seccion("Prismas rectos", S(5), "practica",
              "Usa $A_L=P_B\\cdot h$, $A_T=2A_B+P_B\\cdot h$ y $V=A_B\\cdot h$.", L, cols=1, cols_sol=1, hab="Resolver problemas")

    # ================================================================== 6. Cilindro
    fc = F.m(fcil)
    L = [("B", "Calcula el volumen del cilindro si $r=5$ cm y $h=8$ cm.\\\\" + fc, "$V=\\pi\\cdot25\\cdot8=" + pi(200) + "$ cm$^3$"),
         ("B", "Calcula el área lateral del cilindro si $r=3$ cm y $h=10$ cm.\\\\" + fc, "$A_L=2\\pi\\cdot3\\cdot10=" + pi(60) + "$ cm$^2$"),
         ("B", "Calcula el área total de un cilindro de radio $5$ cm y altura $8$ cm.", "$50\\pi+80\\pi=" + pi(130) + "$ cm$^2$"),
         ("B", "Calcula el volumen de un cilindro de radio $2$ m y altura $5$ m.", P(20) + " m$^3$"),
         ("M", "Una lata tiene $3$ cm de radio y $12$ cm de altura. Calcula la lámina necesaria y su capacidad en mL.", "$A_T=" + pi(90) + "$ cm$^2$ y $V=" + pi(108) + "$ cm$^3\\approx339$ mL"),
         ("M", "Un cilindro tiene volumen $72\\pi$ cm$^3$ y radio $3$ cm. ¿Cuál es su altura?", R(8) + " cm"),
         ("M", "Un cilindro tiene volumen $100\\pi$ cm$^3$ y altura $4$ cm. ¿Cuál es su radio?", R(5) + " cm"),
         ("M", "Un tubo de $2$ m de largo tiene radio exterior $5$ cm e interior $4$ cm. ¿Qué volumen de material tiene?", "$\\pi\\cdot9\\cdot200=" + pi(1800) + "$ cm$^3$"),
         ("M", "¿Cuántos vasos cilíndricos de $3$ cm de radio y $10$ cm de alto se llenan con $2$ L de jugo?", "Cada vaso: $90\\pi\\approx282{,}6$ mL: " + R(7) + " vasos llenos."),
         ("A", "Si el radio de un cilindro se duplica y la altura se mantiene, ¿qué pasa con su volumen?", "Se " + R("multiplica por $4$") + "."),
         ("A", "Un cilindro y un prisma de base cuadrada de lado $2r$ tienen la misma altura. ¿Qué fracción del volumen del prisma ocupa el cilindro?", "$\\dfrac{\\pi r^2}{4r^2}=" + R("\\dfrac{\\pi}{4}") + "\\approx0{,}79$"),
         ("A", "Una hoja de $20\\times30$ cm se enrolla para formar un cilindro de $30$ cm de alto (sin tapas). ¿Cuál es su radio y su volumen?", "$2\\pi r=20$: $r\\approx" + R("3{,}18") + "$ cm y $V\\approx" + R(955) + "$ cm$^3$"),
         ("A", "Un estanque cilíndrico de $1$ m de radio y $1{,}5$ m de alto, ¿cuántos litros contiene?", "$1{,}5\\pi\\approx4{,}71$ m$^3\\approx" + R("4{.}710") + "$ L")]
    L.append(("M", "Calcula el área total de un cilindro de radio $2$ cm y altura $6$ cm.", "$8\\pi+24\\pi=" + pi(32) + "$ cm$^2$"))
    K.seccion("Cilindro", S(6), "practica",
              "Usa $A_L=2\\pi rh$, $A_T=2\\pi r^2+2\\pi rh$ y $V=\\pi r^2h$.", L, cols=1, cols_sol=1, hab="Resolver problemas")

    # ================================================================== 7. Cuerpos compuestos
    torre = T(prisma_cmd([(0, 0), (2.4, 0), (2.4, 2.4), (0, 2.4)], 1.6, {("b", 0): "a"}) + "\n" + cilindro_cmd(0.8, 1.6, 1.2 + 0.42 * 1.2, 1.6 + 0.32 * 1.2, nom_r="r", nom_h="h"), 0.6)
    ft = F.m(torre)
    L = [("B", "Un cubo de arista $a=6$ cm tiene encima un cilindro de radio $r=2$ cm y altura $h=6$ cm. Calcula el volumen total.\\\\" + ft, "$216+24\\pi\\approx" + R("291{,}36") + "$ cm$^3$"),
         ("B", "Un cuerpo está formado por dos cubos de $3$ cm de arista pegados por una cara. ¿Cuál es su volumen?", R(54) + " cm$^3$"),
         ("B", "Una escalera de dos peldaños está formada por dos cajas: una de $40\\times30\\times20$ cm y otra de $40\\times15\\times20$ cm. Calcula su volumen.", R("36{.}000") + " cm$^3$"),
         ("B", "A un cubo de $10$ cm de arista se le quita un cubo de $2$ cm de arista en una esquina. ¿Qué volumen queda?", R(992) + " cm$^3$"),
         ("M", "¿Cambia el área total del cubo de $10$ cm al quitarle un cubito de $2$ cm en una esquina? Explica.", R("No") + ": se quitan tres caras de $4$ cm$^2$ y aparecen tres iguales."),
         ("M", "Un silo es un cilindro de $3$ m de radio y $10$ m de altura. Calcula su volumen.", P(90) + " m$^3$"),
         ("M", "A un cubo de $10$ cm se le perfora un agujero cilíndrico de $2$ cm de radio que lo atraviesa. ¿Qué volumen queda?", "$1{.}000-40\\pi\\approx" + R("874{,}4") + "$ cm$^3$"),
         ("M", "Un cuerpo en forma de L tiene base de área $14$ cm$^2$ y $5$ cm de profundidad. Calcula su volumen.", R(70) + " cm$^3$"),
         ("M", "Una casa de juguete es una caja de $20\\times20\\times15$ cm con un techo con forma de prisma triangular de base $20$ cm, altura $10$ cm y largo $20$ cm. Calcula su volumen.",
          "$6{.}000+2{.}000=" + R("8{.}000") + "$ cm$^3$"),
         ("A", "Calcula el área exterior del cubo de arista $6$ cm con el cilindro de radio $2$ cm y altura $6$ cm encima (sin contar la cara de apoyo).", "$216-4\\pi+4\\pi+24\\pi=216+24\\pi\\approx" + R("291{,}36") + "$ cm$^2$"),
         ("A", "Una pieza de madera es un paralelepípedo de $8\\times6\\times4$ cm con un hueco de $2\\times2\\times4$ cm que la atraviesa. ¿Qué volumen de madera tiene?", "$192-16=" + R(176) + "$ cm$^3$"),
         ("A", "Un tubo hueco tiene $1$ m de largo, radio exterior $3$ cm e interior $2$ cm. ¿Qué área tiene su superficie exterior curva?", "$2\\pi\\cdot3\\cdot100=" + pi(600) + "$ cm$^2$"),
         ("A", "Un bloque de $10\\times10\\times10$ cm se corta en cubitos de $1$ cm. ¿Cuánto aumenta el área total al sumar todas las caras de los cubitos?", "$6{.}000-600=" + R("5{.}400") + "$ cm$^2$")]
    L.append(("M", "Un cuerpo está formado por tres cubos de $2$ cm en fila. Calcula su volumen y su área total.", "$V=" + R(24) + "$ cm$^3$ y $A_T=" + R(56) + "$ cm$^2$"))
    K.seccion("Cuerpos compuestos", S(7), "problema_rutinario",
              "Descompón el cuerpo en prismas y cilindros: suma sus volúmenes o resta lo que falta.", L, cols=1, cols_sol=1, hab="Modelar")

    # ================================================================== 8. Problemas
    L = [("B", "Una caja de leche mide $6\\times9\\times20$ cm. ¿Cuántos mL contiene?", R("1{.}080") + " mL"),
         ("B", "¿Cuántos cubos de $1$ dm$^3$ caben en una caja de $1$ m$^3$?", R("1{.}000")),
         ("B", "Un estanque de $2\\times1\\times1$ m, ¿cuántos litros contiene?", R("2{.}000") + " L"),
         ("B", "¿Cuánto papel se necesita para envolver un cubo de $10$ cm de arista?", R(600) + " cm$^2$"),
         ("M", "Un camión tiene una tolva de $4\\times2{,}5\\times1{,}5$ m. ¿Cuántos viajes necesita para trasladar $60$ m$^3$ de arena?", "Tolva de $15$ m$^3$: " + R(4) + " viajes."),
         ("M", "Una lata de $4$ cm de radio y $10$ cm de altura cuesta \\$$800$; otra de $3$ cm de radio y $16$ cm de altura cuesta \\$$700$. ¿Cuál conviene?", "$160\\pi$ y $144\\pi$ cm$^3$: \\$$1{,}59$ y \\$$1{,}55$ por cm$^3$. Conviene la " + R("segunda") + ", por poco."),
         ("M", "Se pinta el exterior de una lata cilíndrica de $5$ cm de radio y $12$ cm de alto, sin las tapas. ¿Qué área se pinta?", "$" + pi(120) + "$ cm$^2$"),
         ("M", "Una piscina de $8\\times4$ m se llena hasta $1{,}2$ m con una manguera de $20$ L por minuto. ¿Cuántas horas tarda?", "$38{.}400$ L: $1{.}920$ min $=" + R(32) + "$ h"),
         ("A", "Se funde un cubo de metal de $10$ cm de arista para hacer un cilindro de $5$ cm de radio. ¿Qué altura tiene el cilindro?", "$25\\pi h=1{.}000$: $h\\approx" + R("12{,}74") + "$ cm"),
         ("A", "Una caja de $40\\times30\\times20$ cm se llena con cajitas de $10\\times10\\times5$ cm. ¿Cuántas caben?", "$4\\cdot3\\cdot4=" + R(48) + "$"),
         ("A", "Un tambor cilíndrico de $30$ cm de radio y $90$ cm de alto se llena con agua. ¿Alcanza para llenar $10$ bidones de $25$ L?", "$81{.}000\\pi$ cm$^3\\approx254$ L: " + R("sí") + ", alcanza."),
         ("A", "Una maqueta de un edificio con forma de paralelepípedo está a escala $1:100$. Si la maqueta tiene $1{.}500$ cm$^3$, ¿cuál es el volumen real?", "$1{.}500\\cdot100^3$ cm$^3=" + R("1{.}500") + "$ m$^3$")]
    L.append(("M", "Un jarro cilíndrico de $5$ cm de radio y $20$ cm de alto, ¿cuántos litros contiene? Usa $\\pi\\approx3{,}14$.", "$500\\pi\\approx1{.}570$ cm$^3\\approx" + R("1{,}57") + "$ L"))
    K.seccion("Problemas de aplicación", S(8), "problema_rutinario",
              "Decide si se pide el área (cubrir, pintar, envolver) o el volumen (llenar, contener) y cuida las unidades.", L, cols=1, cols_sol=1, hab="Modelar")

    # ================================================================== Teoría
    K.bloque(S(1), "Cuerpos geométricos y fórmula de Euler",
             "Un \\textbf{cuerpo geométrico} tiene tres dimensiones. Un \\textbf{poliedro} está limitado solo por polígonos: sus \\textbf{caras}, \\textbf{aristas} y \\textbf{vértices}. Un \\textbf{cuerpo redondo} tiene al menos una superficie curva; los de revolución se generan al girar una figura plana en torno a un eje. Solo hay cinco \\textbf{poliedros regulares}.",
             definicion="C+V=A+2",
             ejemplos=[("Prisma pentagonal.", "$C=7$, $V=10$, $A=15$: $7+10=\\ro{15+2}$."),
                       ("Poliedro con $8$ caras y $12$ aristas.", "$V=\\ro{6}$.")],
             importante=["Un prisma cuya base tiene $n$ lados tiene $n+2$ caras, $2n$ vértices y $3n$ aristas."],
             ilustracion=F.fila([fcubo, ftri, fcil]), n_ej=5, cols=1)
    K.bloque(S(2), "Redes y área total",
             "La \\textbf{red} de un cuerpo es la figura plana que se obtiene al desarmarlo. El \\textbf{área total} es la suma de las áreas de todas sus caras o superficies: responde a «¿cuánto papel se necesita para envolverlo?».",
             definicion="A_T=A_{\\text{bases}}+A_L",
             ejemplos=[("Cubo de arista $5$.", "$A_T=\\ro{150}$."),
                       ("Caja de $8\\times5\\times3$.", "$A_T=\\ro{158}$.")],
             ilustracion=F.fila([red(r_si), red_cilindro(), red_prisma_tri()]), n_ej=4, cols=1)
    K.bloque(S(3), "Volumen y unidades de volumen",
             "El \\textbf{volumen} es la medida del espacio que ocupa un cuerpo: cuántas veces contiene a la unidad cúbica. Responde a «¿cuánto cabe dentro?». Por el principio de Cavalieri, dos cuerpos de igual altura cuyos cortes paralelos a la base tienen igual área tienen igual volumen.",
             definicion="1\\text{ cm}^3=1\\text{ mL}\\qquad1\\text{ dm}^3=1\\text{ L}\\qquad1\\text{ m}^3=1{.}000\\text{ L}",
             ejemplos=[("$2{,}4$ m$^3$.", "$\\ro{2{.}400}$ L."),
                       ("Caja de $3\\times2\\times2$ cm.", "$\\ro{12}$ cubitos de $1$ cm$^3$.")],
             n_ej=4, cols=1)
    K.bloque(S(4), "Cubo y paralelepípedo",
             "El cubo tiene seis caras cuadradas iguales; el paralelepípedo (ortoedro) tiene seis caras rectangulares, iguales de a pares. Si todas las aristas se multiplican por $k$, el área se multiplica por $k^2$ y el volumen por $k^3$.",
             definicion="\\text{cubo: }A_T=6a^2,\\ V=a^3\\qquad\\text{paralelepípedo: }A_T=2(ab+ac+bc),\\ V=abc",
             ejemplos=[("Cubo de arista $5$ cm.", "$A_T=150$ cm$^2$ y $V=\\ro{125}$ cm$^3$."),
                       ("Caja de $8\\times5\\times3$ cm.", "$V=\\ro{120}$ cm$^3$.")],
             ilustracion=F.fila([fcubo, fcaja]), n_ej=4, cols=1)
    K.bloque(S(5), "Prismas rectos",
             "Un \\textbf{prisma} tiene dos bases poligonales iguales y paralelas, y caras laterales que son paralelogramos (rectángulos en el prisma recto). En la red, las caras laterales forman un rectángulo de base $P_B$ y altura $h$. El volumen se obtiene apilando capas iguales a la base.",
             definicion="A_L=P_B\\cdot h\\qquad A_T=2A_B+P_B\\cdot h\\qquad V=A_B\\cdot h",
             ejemplos=[("Base triángulo rectángulo de catetos $3$ y $4$ (hipotenusa $5$), $h=10$.", "$A_T=\\ro{132}$ y $V=\\ro{60}$."),
                       ("$A_B=30$ cm$^2$ y $h=9$ cm.", "$V=\\ro{270}$ cm$^3$.")],
             ilustracion=F.fila([ftrir, ftri, fhex]), n_ej=4, cols=1)
    K.bloque(S(6), "Cilindro",
             "El \\textbf{cilindro recto} se genera al girar un rectángulo en torno a uno de sus lados. En la red, la superficie lateral es un rectángulo de base $2\\pi r$ y altura $h$. Su volumen es área basal por altura, como en el prisma.",
             definicion="A_L=2\\pi rh\\qquad A_T=2\\pi r^2+2\\pi rh\\qquad V=\\pi r^2h",
             ejemplos=[("Lata de radio $3$ y altura $12$.", "$A_T=\\ro{90\\pi}$ y $V=\\ro{108\\pi}$."),
                       ("Tubo de radios $5$ y $4$, largo $200$.", "$V=\\ro{1{.}800\\pi}$.")],
             ilustracion=F.fila([fcil, red_cilindro()]), n_ej=4, cols=1)
    K.bloque(S(7), "Cuerpos compuestos",
             "El volumen de un cuerpo compuesto se calcula descomponiéndolo en cuerpos conocidos (se suman) o completándolo (se resta lo que falta). Para el área exterior se suman solo las superficies que quedan a la vista.",
             definicion="V=V_1+V_2\\qquad V=V_{\\text{total}}-V_{\\text{hueco}}",
             ejemplos=[("Cubo de arista $6$ con cilindro de radio $2$ y altura $6$ encima.", "$V=216+\\ro{24\\pi}$."),
                       ("Cubo de $10$ con hueco cilíndrico de radio $2$.", "$1{.}000-\\ro{40\\pi}$.")],
             ilustracion=F.fila([torre]), n_ej=4, cols=1)
    K.bloque(S(8), "Problemas",
             "En los problemas de cuerpos, identifica el cuerpo, decide si se pide área (cubrir) o volumen (llenar) y transforma las unidades al final: $1$ dm$^3=1$ L.",
             definicion="\\text{cubrir}\\to A_T\\qquad\\text{llenar}\\to V",
             ejemplos=[("Piscina de $10\\times5\\times1{,}6$ m.", "$\\ro{80{.}000}$ L."),
                       ("Maqueta a escala $1:100$ de $1{.}500$ cm$^3$.", "$\\ro{1{.}500}$ m$^3$.")],
             n_ej=4, cols=1)

    # ================================================================== Ítems
    s = S
    K.sm(s(1), "B", "¿Cuántas aristas tiene un prisma hexagonal?", "$18$",
         [("$12$", "cuenta solo las bases"), ("$8$", "cuenta las caras"), ("$6$", "cuenta los lados de la base")], hab="Representar")
    K.sm(s(1), "M", "Un poliedro tiene $8$ caras y $12$ aristas. Tiene:", "$6$ vértices",
         [("$4$ vértices", "resta $C$ de $A$"), ("$22$ vértices", "suma todo"), ("$18$ vértices", "despeja mal")], hab="Resolver problemas")
    K.vf(s(1), "B", "El cilindro es un poliedro.", False, "Tiene una superficie curva.")
    K.vf(s(1), "M", "Existen exactamente cinco poliedros regulares.", True, "Son los sólidos platónicos.")
    K.sm(s(2), "B", "El área total de un cubo de arista $5$ cm es:", "$150$ cm$^2$",
         [("$125$ cm$^2$", "calcula el volumen"), ("$25$ cm$^2$", "da una cara"), ("$100$ cm$^2$", "cuenta cuatro caras")], hab="Resolver problemas")
    K.sm(s(2), "A", "Un cubo tiene área total $294$ cm$^2$. Su arista mide:", "$7$ cm",
         [("$49$ cm", "no saca raíz"), ("$\\approx6{,}6$ cm", "saca raíz cúbica"), ("$17$ cm", "saca raíz a $294$")], hab="Resolver problemas")
    K.sm(s(3), "M", "$3{.}500$ cm$^3$ equivalen a:", "$3{,}5$ L",
         [("$35$ L", "divide por $100$"), ("$350$ L", "divide por $10$"), ("$0{,}35$ L", "divide por $10{.}000$")], hab="Representar")
    K.vf(s(3), "B", "$1$ litro equivale a $1{.}000$ cm$^3$.", True, "$1$ L $=1$ dm$^3=1{.}000$ cm$^3$.")
    K.vf(s(3), "M", "$1$ m$^3$ tiene $100$ dm$^3$.", False, "Tiene $10^3=1{.}000$ dm$^3$.")
    K.sm(s(4), "B", "El volumen de una caja de $10\\times4\\times6$ cm es:", "$240$ cm$^3$",
         [("$20$ cm$^3$", "suma"), ("$248$ cm$^3$", "calcula el área total"), ("$124$ cm$^3$", "suma las áreas de tres caras")], hab="Resolver problemas")
    K.sm(s(4), "A", "Si la arista de un cubo se duplica, su volumen:", "se multiplica por $8$",
         [("se duplica", "usa el factor lineal"), ("se multiplica por $4$", "usa el factor del área"), ("se multiplica por $6$", "piensa en las caras")], hab="Argumentar")
    K.vf(s(4), "M", "Un acuario de $60\\times30\\times40$ cm contiene $72$ L.", True, "$72{.}000$ cm$^3=72$ L.")
    K.sm(s(5), "M", "Un prisma de base triángulo rectángulo de catetos $3$ y $4$ cm y altura $10$ cm tiene volumen:", "$60$ cm$^3$",
         [("$120$ cm$^3$", "no divide el triángulo por $2$"), ("$70$ cm$^3$", "suma los catetos"), ("$132$ cm$^3$", "calcula el área total")], hab="Resolver problemas")
    K.sm(s(5), "B", "El volumen de un prisma de área basal $30$ cm$^2$ y altura $9$ cm es:", "$270$ cm$^3$",
         [("$90$ cm$^3$", "divide por $3$"), ("$39$ cm$^3$", "suma"), ("$135$ cm$^3$", "divide por $2$")], hab="Resolver problemas")
    K.vf(s(5), "B", "El volumen de todo prisma recto es el área basal por la altura.", True, "Se apilan capas iguales a la base.")
    K.sm(s(6), "M", "El volumen de un cilindro de radio $5$ cm y altura $8$ cm es:", "$200\\pi$ cm$^3$",
         [("$80\\pi$ cm$^3$", "usa $2\\pi rh$"), ("$40\\pi$ cm$^3$", "no eleva el radio"), ("$400\\pi$ cm$^3$", "usa el diámetro")], hab="Resolver problemas")
    K.sm(s(6), "A", "Si el radio de un cilindro se duplica y la altura se mantiene, su volumen:", "se multiplica por $4$",
         [("se duplica", "no eleva el radio"), ("se multiplica por $8$", "piensa en un cubo"), ("no cambia", "solo mira la altura")], hab="Argumentar")
    K.vf(s(6), "M", "En la red de un cilindro, el rectángulo lateral tiene base $2\\pi r$.", True, "Envuelve la circunferencia de la base.")
    K.sm(s(7), "M", "A un cubo de $10$ cm se le quita un cubito de $2$ cm en una esquina. El volumen que queda es:", "$992$ cm$^3$",
         [("$998$ cm$^3$", "resta la arista"), ("$800$ cm$^3$", "resta $200$"), ("$976$ cm$^3$", "resta $24$, el área del cubito")], hab="Modelar")
    K.vf(s(7), "A", "Al quitar un cubito de una esquina de un cubo, su área total no cambia.", True, "Se quitan tres caras y aparecen tres iguales.")
    K.sm(s(8), "M", "Una piscina de $8\\times4$ m llena hasta $1{,}2$ m contiene:", "$38{.}400$ L",
         [("$38{,}4$ L", "no convierte m$^3$ a L"), ("$3{.}840$ L", "multiplica por $100$"), ("$384$ L", "multiplica por $10$")], hab="Modelar")
    K.vf(s(8), "B", "Para saber cuánto papel envuelve una caja se calcula su volumen.", False, "Se calcula su área total.")
    K.tp(s(4), "B", "Relaciona cada cuerpo con la fórmula de su volumen.",
         [("cubo", "$a^3$"), ("paralelepípedo", "$abc$"), ("prisma recto", "$A_B\\cdot h$"), ("cilindro", "$\\pi r^2h$")], ["$6a^2$"])
    K.tp(s(3), "M", "Relaciona cada volumen con su capacidad.",
         [("$1$ cm$^3$", "$1$ mL"), ("$1$ dm$^3$", "$1$ L"), ("$1$ m$^3$", "$1{.}000$ L")], ["$100$ L"])

    ficha = {"numero": 1, "titulo": "Área y volumen de prismas y cilindros",
             "oa": {"numero": "11", "texto": "Desarrollar las fórmulas para encontrar el área de superficies y el volumen de prismas rectos con diferentes bases y cilindros, estimando de manera intuitiva área y volumen, y aplicando las fórmulas en la resolución de problemas geométricos de la vida diaria."},
             "objetivo": "Reconocer cuerpos geométricos y calcular áreas totales y volúmenes de prismas rectos, cilindros y cuerpos compuestos.",
             "indicadores": ["Reconocen elementos de los cuerpos y aplican la fórmula de Euler.", "Relacionan cuerpos con sus redes y calculan áreas totales.",
                             "Transforman unidades de volumen y capacidad.", "Calculan áreas y volúmenes de cubos, paralelepípedos y prismas rectos.",
                             "Calculan áreas y volúmenes de cilindros.", "Resuelven problemas con cuerpos compuestos."],
             "definicion": "El \\textbf{área total} de un cuerpo es la medida de su superficie y el \\textbf{volumen} es la medida del espacio que ocupa.",
             "ejemplo": "Una caja de $8\\times5\\times3$ cm tiene $A_T=158$ cm$^2$ y $V=120$ cm$^3$.", "figuras": []}
    K.escribir(ficha)
    F.escribir()
    registrar_catalogo(COD, {"estado": "migrado", "oa_numero": "OA 11",
                             "oa_oficial": ficha["oa"]["texto"],
                             "oa_resumen": "Área y volumen de prismas rectos y cilindros.",
                             "oa_nota": "Borrador: OA asociado por similitud con las Bases Curriculares de 8° básico; falta contrastarlo con curriculumnacional.cl."})


if __name__ == "__main__":
    pris()
