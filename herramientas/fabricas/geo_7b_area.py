"""Geometría 7.º básico · Área y perímetro de figuras planas.

Fuente: ficha del docente "Área y perímetro de figuras planas" (04_area_perimetro.tex). Los ángulos de polígonos
de esa ficha van a 7B-GEO-ANG. En 7.º básico no se usa Pitágoras: si falta una altura o una apotema, el enunciado
la da. Las figuras en cuadrícula son el dato (excepción de la regla 5 de docs/GEOMETRIA.md).
Uso (desde la raíz):  python3 herramientas/fabricas/geo_7b_area.py  y luego  python3 herramientas/figuras_svg.py"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from algebra_2m import Contenido  # noqa: E402
from geo import Fig, Figuras, _f  # noqa: E402
from geometria_7b import registrar_catalogo  # noqa: E402
from mp import num  # noqa: E402

COD = "7B-GEO-AREA"
S = lambda k: f"{COD}-{k:02d}"  # noqa: E731
R = lambda t: f"\\ro{{{t}}}"  # noqa: E731


def dec(x):
    """Número con coma decimal y miles chilenos."""
    if abs(x - round(x)) < 1e-9:
        return num(int(round(x)))
    s = f"{x:.4f}".rstrip("0").rstrip(".")
    e, d = s.split(".")
    return num(int(e)) + "{,}" + d


def area_poligono(pts):
    return abs(sum(pts[i][0] * pts[i - 1][1] - pts[i - 1][0] * pts[i][1] for i in range(len(pts)))) / 2


def perimetro(pts):
    return sum(math.dist(pts[i], pts[i - 1]) for i in range(len(pts)))


def cuadricula(w, h, polis, huecos=(), scale=0.45, puntos=()):
    """Cuadrícula de w x h con polígonos (listas de vértices en los nodos). La figura es el dato."""
    s = [f"\\begin{{tikzpicture}}[geo, scale={_f(scale)}]", f"  \\draw[gray!35, very thin] (0,0) grid ({w},{h});"]
    for p in polis:
        s.append("  \\draw[fig] " + " -- ".join(f"({x},{y})" for x, y in p) + " -- cycle;")
    for p in huecos:
        s.append("  \\draw[line width=0.8pt, fill=white] " + " -- ".join(f"({x},{y})" for x, y in p) + " -- cycle;")
    for x, y in puntos:
        s.append(f"  \\fill ({x},{y}) circle (2pt);")
    s.append("\\end{tikzpicture}")
    return "\n".join(s)


# ------------------------------------------------------------------ figuras con nombres (medidas en el enunciado)
def f_rect(b="b", h="h"):
    F = Fig(0.7)
    for n, x, y in (("A", 0, 0), ("B", 3.4, 0), ("C", 3.4, 2), ("D", 0, 2)):
        F.pt(n, x, y)
    F.draw("\\draw[fig] (A) -- (B) -- (C) -- (D) -- cycle;")
    F.draw(f"\\med{{A}}{{B}}{{${b}$}} \\med{{B}}{{C}}{{${h}$}}")
    return F.tex()


def f_paral():
    F = Fig(0.7)
    for n, x, y in (("A", 0, 0), ("B", 3.4, 0), ("C", 4.4, 2), ("D", 1, 2), ("H", 1, 0)):
        F.pt(n, x, y)
    F.draw("\\draw[fig] (A) -- (B) -- (C) -- (D) -- cycle; \\draw[aux] (D) -- (H) node[midway, right] {$h$};")
    F.draw("\\med{A}{B}{$b$} \\med{D}{A}{$l$}")
    F.arco("H", "B", "D", recto=True)
    return F.tex()


def f_tri():
    F = Fig(0.7)
    for n, x, y in (("A", 0, 0), ("B", 4, 0), ("C", 1.3, 2.4), ("H", 1.3, 0)):
        F.pt(n, x, y)
    F.draw("\\draw[fig] (A) -- (B) -- (C) -- cycle; \\draw[aux] (C) -- (H) node[midway, right] {$h$};")
    F.draw("\\med{A}{B}{$b$}")
    F.arco("H", "B", "C", recto=True)
    return F.tex()


def f_rombo():
    F = Fig(0.7)
    for n, x, y in (("A", 0, 0), ("B", 2, -1.3), ("C", 4, 0), ("D", 2, 1.3)):
        F.pt(n, x, y)
    F.draw("\\draw[fig] (A) -- (B) -- (C) -- (D) -- cycle; \\draw[aux] (A) -- (C); \\draw[aux] (B) -- (D);")
    F.draw("\\node[above, font=\\small] at (2.9,0) {$D$}; \\node[right, font=\\small] at (2,-0.6) {$d$};")
    return F.tex()


def f_trap():
    F = Fig(0.7)
    for n, x, y in (("A", 0, 0), ("B", 4.4, 0), ("C", 3.4, 2), ("D", 1, 2), ("H", 1, 0)):
        F.pt(n, x, y)
    F.draw("\\draw[fig] (A) -- (B) -- (C) -- (D) -- cycle; \\draw[aux] (D) -- (H) node[midway, right] {$h$};")
    F.draw("\\med{A}{B}{$a$} \\med{C}{D}{$c$}")
    F.arco("H", "B", "D", recto=True)
    return F.tex()


def f_hex():
    F = Fig(0.7)
    F.pt("O", 0, 0)
    for k in range(6):
        F.polar(f"V{k}", "O", 60 * k - 120, 1.8)
    F.pt("M", 0, -1.8 * math.cos(math.radians(30)))
    F.draw("\\draw[fig] " + " -- ".join(f"(V{k})" for k in range(6)) + " -- cycle; \\fill (O) circle (1.2pt);")
    F.draw("\\draw[aux] (O) -- (M) node[midway, right] {$ap$}; \\med{V0}{V1}{$a$}")
    F.arco("M", "V1", "O", recto=True)
    return F.tex()


def area():
    K = Contenido(COD, "contenido/geometria/7B/area", "Área y perímetro de figuras planas", "Área y perímetro (OA 11)",
                  "Polígonos y cuadriláteros, perímetro, unidades de superficie, fórmulas de área, figuras compuestas y relación entre área y perímetro",
                  "OA 11")
    F = Figuras(COD)

    # ================================================================== 1. Polígonos y cuadriláteros
    L = [(("B", f"¿Cómo se llama el polígono de ${n_}$ lados?", R(nom) + ".")) for n_, nom in
         ((5, "Pentágono"), (8, "Octógono"), (9, "Eneágono"), (12, "Dodecágono"))]
    L.append(("B", "¿Cómo se llama el cuadrilátero que tiene solo un par de lados paralelos?", "Un " + R("trapecio") + "."))
    for n_ in (7, 10):
        L.append(("M", f"¿Cuántas diagonales tiene un polígono de ${n_}$ lados?", f"$\\dfrac{{{n_}\\cdot{n_ - 3}}}{{2}}=" + R(n_ * (n_ - 3) // 2) + "$"))
    L += [("M", "¿Cuántos lados tiene un polígono regular de ángulo exterior $40^\\circ$?", "$\\dfrac{360^\\circ}{40^\\circ}=" + R(9) + "$"),
          ("M", "¿Cuántos lados tiene un polígono regular de ángulo interior $150^\\circ$?", "Exterior $30^\\circ$: $n=" + R(12) + "$"),
          ("M", "¿Cuántos lados tiene un polígono con $20$ diagonales?", "$\\dfrac{n(n-3)}{2}=20\\Rightarrow n=" + R(8) + "$"),
          ("M", "En un paralelogramo, un ángulo mide $65^\\circ$. ¿Cuánto miden los otros tres?", "Opuestos iguales y consecutivos suplementarios: " + R("$115^\\circ$, $65^\\circ$ y $115^\\circ$") + "."),
          ("A", "¿Qué cuadrilátero tiene diagonales iguales y perpendiculares?", "El " + R("cuadrado") + "."),
          ("A", "Un polígono regular tiene ángulos interiores de $140^\\circ$ y lado de $5$ cm. ¿Cuántos lados y diagonales tiene, y cuál es su perímetro?",
           "Exterior $40^\\circ$: $n=" + R(9) + "$, $\\dfrac{9\\cdot6}{2}=" + R(27) + "$ diagonales y $P=" + R(45) + "$ cm."),
          ("A", "Dos ángulos consecutivos de un paralelogramo miden $3x+10^\\circ$ y $x+30^\\circ$. Calcula los ángulos.",
           "Son suplementarios: $4x+40^\\circ=180^\\circ\\Rightarrow x=35^\\circ$: " + R("$115^\\circ$ y $65^\\circ$") + "."),
          ("A", "¿Es todo cuadrado un rombo? ¿Es todo rombo un cuadrado? Justifica.",
           R("Sí") + ", el cuadrado tiene cuatro lados iguales; " + R("no") + ", el rombo no necesita ángulos rectos.")]
    L.append(("B", "¿Cuántos lados tiene un hexágono?", R(6) + " lados."))
    L.append(("B", "¿Qué paralelogramo tiene cuatro lados iguales y cuatro ángulos rectos?", "El " + R("cuadrado") + "."))
    K.seccion("Polígonos y cuadriláteros", S(1), "practica",
              "Responde usando los nombres y las propiedades de los polígonos y de los cuadriláteros.", L, cols=1, cols_sol=1, hab="Representar")

    # ================================================================== 2. Perímetro
    escal = [(0, 0), (9, 0), (9, 2), (7, 2), (7, 4), (4, 4), (4, 6), (0, 6)]
    ele = [(0, 0), (6, 0), (6, 2), (2, 2), (2, 5), (0, 5)]
    cruz = [(2, 0), (4, 0), (4, 2), (6, 2), (6, 4), (4, 4), (4, 6), (2, 6), (2, 4), (0, 4), (0, 2), (2, 2)]
    L = [("B", "Un rectángulo mide $12$ cm de largo y $7$ cm de ancho. Calcula su perímetro.", "$2\\cdot12+2\\cdot7=" + R(38) + "$ cm"),
         ("B", "Calcula el perímetro de un cuadrado de lado $9$ cm.", "$4\\cdot9=" + R(36) + "$ cm"),
         ("B", "Calcula el perímetro de un hexágono regular de lado $5$ cm.", "$6\\cdot5=" + R(30) + "$ cm"),
         ("B", "Calcula el perímetro de un triángulo de lados $5$, $7$ y $9$ cm.", R(21) + " cm"),
         ("M", "El perímetro de un cuadrado es $36$ cm. ¿Cuánto mide su lado?", R(9) + " cm"),
         ("M", "Un rectángulo tiene $30$ cm de perímetro y $9$ cm de largo. ¿Cuánto mide su ancho?", "$(30-18)\\div2=" + R(6) + "$ cm"),
         ("M", "Un octógono regular tiene $52$ cm de perímetro. ¿Cuánto mide su lado?", "$52\\div8=" + R("6{,}5") + "$ cm"),
         ("M", "Calcula el perímetro de la figura. Cada cuadrado mide $1$ cm de lado.\\\\" + F.m(cuadricula(10, 7, [escal])),
          "Los horizontales de arriba suman lo mismo que el de abajo ($9$) y los verticales de la derecha, lo mismo que el de la izquierda ($6$): $P=" + R(30) + "$ cm."),
         ("M", "Calcula el perímetro de la figura. Cada cuadrado mide $1$ cm de lado.\\\\" + F.m(cuadricula(7, 6, [ele])), "$P=" + R(dec(perimetro(ele))) + "$ cm"),
         ("A", "El largo de un rectángulo es el doble de su ancho y su perímetro es $48$ cm. Calcula sus lados.", "$6x=48\\Rightarrow x=8$: " + R("$16$ cm por $8$ cm") + "."),
         ("A", "Un terreno de $20$ m por $12$ m se cerca dejando un portón de $3$ m. ¿Cuántos metros de cerca se necesitan?", "$64-3=" + R(61) + "$ m"),
         ("A", "Calcula el perímetro de la figura. Cada cuadrado mide $1$ cm de lado.\\\\" + F.m(cuadricula(7, 7, [cruz])), "$P=" + R(dec(perimetro(cruz))) + "$ cm"),
         ("A", "Tres cuadrados de $4$ cm de lado se ponen uno al lado del otro formando un rectángulo. ¿Cuál es el perímetro del rectángulo?",
          "$12$ cm por $4$ cm: $P=" + R(32) + "$ cm (no $3\\cdot16=48$, porque los lados interiores no cuentan).")]
    L.append(("B", "Calcula el perímetro de un rombo de lado $7$ cm.", "$4\\cdot7=" + R(28) + "$ cm"))
    K.seccion("Perímetro", S(2), "practica",
              "Calcula el perímetro: es la suma de los lados del contorno.", L, cols=1, cols_sol=1, hab="Resolver problemas")

    # ================================================================== 3. Área y unidades
    u1 = [(0, 0), (5, 0), (5, 2), (2, 2), (2, 4), (0, 4)]
    u2 = [(0, 0), (6, 0), (6, 4), (4, 4), (4, 2), (2, 2), (2, 4), (0, 4)]
    L = [("B", "¿Cuál es el área de la figura? Cada cuadrado mide $1$ cm$^2$.\\\\" + F.m(cuadricula(6, 5, [u1])), "$" + R(dec(area_poligono(u1))) + "$ cm$^2$"),
         ("B", "¿Cuál es el área de la figura? Cada cuadrado mide $1$ cm$^2$.\\\\" + F.m(cuadricula(7, 5, [u2])), "$" + R(dec(area_poligono(u2))) + "$ cm$^2$"),
         ("B", "¿Cuántos cm$^2$ tiene $1$ m$^2$?", "$100\\cdot100=" + R("10{.}000") + "$ cm$^2$"),
         ("B", "¿Cuántos mm$^2$ tiene $1$ cm$^2$?", "$10\\cdot10=" + R("100") + "$ mm$^2$")]
    for a_, de, a, fac in ((5, "m$^2$", "cm$^2$", 10000), (320, "mm$^2$", "cm$^2$", 0.01), (0.4, "km$^2$", "m$^2$", 1000000),
                           (25000, "m$^2$", "hectáreas", 0.0001), (45000, "cm$^2$", "m$^2$", 0.0001), (3.2, "hectáreas", "m$^2$", 10000)):
        L.append(("M", f"Expresa ${dec(a_)}$ {de} en {a}.", f"${R(dec(a_ * fac))}$ {a}"))
    L += [("A", "Expresa $3{,}5$ m$^2$ en cm$^2$. ¿Por qué no basta multiplicar por $100$?", "$" + R("35{.}000") + "$ cm$^2$: $1$ m$^2$ es un cuadrado de $100$ cm por $100$ cm, así que se multiplica por $10{.}000$."),
          ("A", "Un terreno rectangular mide $250$ m por $80$ m. ¿Cuántas hectáreas tiene?", "$20{.}000$ m$^2$ $=" + R(2) + "$ ha"),
          ("A", "¿Cuántas baldosas cuadradas de $30$ cm de lado se necesitan para una sala de $6$ m por $4{,}5$ m?", "$20\\cdot15=" + R(300) + "$ baldosas."),
          ("A", "¿Cuántos m$^2$ tiene un km$^2$? ¿Y cuántos cm$^2$?", "$" + R("1{.}000{.}000") + "$ m$^2$ y $" + R("10{.}000{.}000{.}000") + "$ cm$^2$.")]
    K.seccion("Área y unidades de superficie", S(3), "practica",
              "Cuenta los cuadrados unitarios o transforma las unidades. Recuerda: $1$ m$^2=10{.}000$ cm$^2$ y $1$ ha $=10{.}000$ m$^2$.", L, cols=1, cols_sol=1, hab="Representar")

    # ================================================================== 4. Rectángulo, cuadrado, paralelogramo
    fr, fp = F.m(f_rect()), F.m(f_paral())
    L = [("B", "Calcula el área del rectángulo si $b=12$ cm y $h=7$ cm.\\\\" + fr, "$12\\cdot7=" + R(84) + "$ cm$^2$"),
         ("B", "Calcula el área de un cuadrado de lado $9$ cm.", "$9^2=" + R(81) + "$ cm$^2$"),
         ("B", "Calcula el área del paralelogramo si $b=9$ cm y $h=4$ cm.\\\\" + fp, "$9\\cdot4=" + R(36) + "$ cm$^2$"),
         ("B", "Calcula el área del rectángulo si $b=8$ m y $h=5$ m.\\\\" + fr, "$" + R(40) + "$ m$^2$"),
         ("M", "El perímetro de un cuadrado es $36$ cm. Calcula su área.", "Lado $9$: $A=" + R(81) + "$ cm$^2$"),
         ("M", "Un rectángulo tiene área $84$ cm$^2$ y base $12$ cm. ¿Cuál es su altura?", "$84\\div12=" + R(7) + "$ cm"),
         ("M", "En el paralelogramo, $b=9$ cm, $h=4$ cm y $l=5$ cm. Calcula su perímetro y su área.\\\\" + fp, "$P=" + R(28) + "$ cm y $A=" + R(36) + "$ cm$^2$ (la altura no es el lado inclinado)."),
         ("M", "Un cuadrado tiene área $49$ cm$^2$. Calcula su perímetro.", "Lado $7$: $P=" + R(28) + "$ cm"),
         ("M", "Un paralelogramo tiene área $48$ cm$^2$ y altura $6$ cm. ¿Cuánto mide su base?", R(8) + " cm"),
         ("A", "El largo de un rectángulo es el triple de su ancho y su perímetro es $48$ cm. Calcula su área.", "$8x=48$: $18$ por $6$, $A=" + R(108) + "$ cm$^2$"),
         ("A", "Un paralelogramo tiene lados de $10$ cm y $6$ cm. La altura sobre el lado de $10$ cm mide $4{,}8$ cm. ¿Cuánto mide la altura sobre el lado de $6$ cm?",
          "$A=48$: $h=48\\div6=" + R(8) + "$ cm"),
         ("A", "Un rectángulo tiene área $60$ cm$^2$ y perímetro $32$ cm. ¿Cuánto miden sus lados?", "Suman $16$ y su producto es $60$: " + R("$10$ cm y $6$ cm") + "."),
         ("A", "Un cuadrado y un rectángulo tienen perímetro $48$ cm, y el rectángulo mide el doble de largo que de ancho. ¿Cuál tiene mayor área y por cuánto?",
          "Cuadrado: $144$; rectángulo $16\\times8$: $128$. El " + R("cuadrado, por $16$ cm$^2$") + ".")]
    L.append(("B", "Calcula el área de un cuadrado de lado $12$ m.", R(144) + " m$^2$"))
    K.seccion("Área del rectángulo, el cuadrado y el paralelogramo", S(4), "practica",
              "Usa $A=b\\cdot h$; en el paralelogramo, $h$ es la altura perpendicular, no el lado inclinado.", L, cols=1, cols_sol=1, hab="Resolver problemas")

    # ================================================================== 5. Triángulo
    ft = F.m(f_tri())
    tg1 = [(0, 0), (6, 0), (2, 4)]
    tg2 = [(1, 0), (5, 1), (2, 4)]
    tg3 = [(0, 0), (4, 0), (6, 3)]
    L = [("B", "Calcula el área del triángulo si $b=10$ cm y $h=6$ cm.\\\\" + ft, "$\\dfrac{10\\cdot6}{2}=" + R(30) + "$ cm$^2$"),
         ("B", "Calcula el área de un triángulo de base $8$ cm y altura $5$ cm.", R(20) + " cm$^2$"),
         ("B", "Un triángulo rectángulo tiene catetos de $6$ cm y $8$ cm. Calcula su área.", "Los catetos son base y altura: " + R(24) + " cm$^2$"),
         ("B", "Calcula el área de un triángulo de base $12$ cm y altura $7$ cm.", R(42) + " cm$^2$"),
         ("M", "Un triángulo tiene área $45$ cm$^2$ y base $10$ cm. ¿Cuál es su altura?", "$\\dfrac{2\\cdot45}{10}=" + R(9) + "$ cm"),
         ("M", "Un triángulo tiene área $36$ cm$^2$ y altura $8$ cm. ¿Cuál es su base?", R(9) + " cm"),
         ("M", "Calcula el área del triángulo. Cada cuadrado mide $1$ cm$^2$.\\\\" + F.m(cuadricula(7, 5, [tg1])), "Base $6$, altura $4$: " + R(dec(area_poligono(tg1))) + " cm$^2$"),
         ("M", "Calcula el área del triángulo. Cada cuadrado mide $1$ cm$^2$.\\\\" + F.m(cuadricula(7, 4, [tg3])),
          "Base $4$ y altura $3$, medida por fuera del triángulo: " + R(dec(area_poligono(tg3))) + " cm$^2$"),
         ("M", "Un cuadrado de $10$ cm de lado se corta por una diagonal. ¿Qué área tiene cada triángulo?", R(50) + " cm$^2$"),
         ("A", "Calcula el área del triángulo completando un rectángulo y restando lo que sobra. Cada cuadrado mide $1$ cm$^2$.\\\\" + F.m(cuadricula(6, 5, [tg2])),
          "Rectángulo $4\\times4=16$ menos $2+4{,}5+3=9{,}5$: " + R(dec(area_poligono(tg2))) + " cm$^2$"),
         ("A", "Un triángulo tiene base $x+2$ cm, altura $6$ cm y área $27$ cm$^2$. Calcula $x$.", "$3(x+2)=27\\Rightarrow x=" + R(7) + "$"),
         ("A", "A un cuadrado de $10$ cm de lado se le recorta un triángulo de base $10$ cm y altura $6$ cm. ¿Qué área queda?", "$100-30=" + R(70) + "$ cm$^2$"),
         ("A", "Demuestra que dos triángulos de igual base, cuyos vértices opuestos están en una misma recta paralela a la base, tienen igual área.",
          "La distancia entre las paralelas es la altura de ambos: igual base e igual altura dan " + R("igual área") + ".")]
    K.seccion("Área del triángulo", S(5), "practica",
              "Usa $A=\\dfrac{b\\cdot h}{2}$; la altura es perpendicular a la base y puede caer fuera del triángulo.", L, cols=1, cols_sol=1, hab="Resolver problemas")

    # ================================================================== 6. Rombo y trapecio
    fro, ftr = F.m(f_rombo()), F.m(f_trap())
    trg = [(0, 0), (6, 0), (6, 3), (2, 3)]
    L = [("B", "Calcula el área del rombo si $D=10$ cm y $d=6$ cm.\\\\" + fro, "$\\dfrac{10\\cdot6}{2}=" + R(30) + "$ cm$^2$"),
         ("B", "Calcula el área del trapecio si $a=12$ cm, $c=8$ cm y $h=5$ cm.\\\\" + ftr, "$\\dfrac{(12+8)\\cdot5}{2}=" + R(50) + "$ cm$^2$"),
         ("B", "Calcula el área de un rombo de diagonales $16$ cm y $12$ cm.", R(96) + " cm$^2$"),
         ("B", "Calcula el área de un trapecio de bases $7$ cm y $13$ cm y altura $6$ cm.", R(60) + " cm$^2$"),
         ("M", "Un rombo tiene área $96$ cm$^2$ y una diagonal de $16$ cm. ¿Cuánto mide la otra?", "$\\dfrac{2\\cdot96}{16}=" + R(12) + "$ cm"),
         ("M", "Un trapecio tiene área $60$ cm$^2$ y bases de $7$ cm y $13$ cm. ¿Cuál es su altura?", "$\\dfrac{2\\cdot60}{20}=" + R(6) + "$ cm"),
         ("M", "Un trapecio isósceles tiene bases de $16$ cm y $10$ cm y altura de $4$ cm. Calcula su área.", R(52) + " cm$^2$"),
         ("M", "Un rombo tiene lado $10$ cm y diagonales de $16$ cm y $12$ cm. Calcula su perímetro y su área.", "$P=" + R(40) + "$ cm y $A=" + R(96) + "$ cm$^2$"),
         ("M", "Un trapecio isósceles tiene bases de $20$ cm y $14$ cm, lados no paralelos de $5$ cm y altura de $4$ cm. Calcula su perímetro y su área.",
          "$P=" + R(44) + "$ cm y $A=" + R(68) + "$ cm$^2$"),
         ("A", "Un trapecio tiene área $90$ cm$^2$ y altura $6$ cm, y una base mide el doble de la otra. Calcula las bases.", "$\\dfrac{3x\\cdot6}{2}=90\\Rightarrow x=10$: " + R("$10$ cm y $20$ cm") + "."),
         ("A", "Un volantín tiene forma de cuadrilátero con diagonales perpendiculares de $9$ dm y $14$ dm. Calcula su área.", "$\\dfrac{9\\cdot14}{2}=" + R(63) + "$ dm$^2$"),
         ("A", "Las diagonales de un rombo están en la razón $3:4$ y suman $28$ cm. Calcula su área.", "$12$ y $16$ cm: $A=" + R(96) + "$ cm$^2$"),
         ("A", "Calcula el área del trapecio rectángulo. Cada cuadrado mide $1$ cm$^2$.\\\\" + F.m(cuadricula(7, 4, [trg])), "$\\dfrac{(6+4)\\cdot3}{2}=" + R(dec(area_poligono(trg))) + "$ cm$^2$")]
    L.append(("B", "Calcula el área de un rombo de diagonales $8$ cm y $5$ cm.", R(20) + " cm$^2$"))
    K.seccion("Área del rombo y del trapecio", S(6), "practica",
              "Usa $A=\\dfrac{D\\cdot d}{2}$ para el rombo y $A=\\dfrac{(a+c)\\cdot h}{2}$ para el trapecio.", L, cols=1, cols_sol=1, hab="Resolver problemas")

    # ================================================================== 7. Polígonos regulares
    fh = F.m(f_hex())
    L = [("B", "Calcula el perímetro y el área de un pentágono regular de lado $10$ cm y apotema $6{,}88$ cm.", "$P=" + R(50) + "$ cm y $A=\\dfrac{50\\cdot6{,}88}{2}=" + R("172") + "$ cm$^2$"),
         ("B", "Calcula el área del hexágono regular si $a=4$ cm y $ap=3{,}46$ cm.\\\\" + fh, "$P=24$ y $A=\\dfrac{24\\cdot3{,}46}{2}=" + R("41{,}52") + "$ cm$^2$"),
         ("B", "Calcula el perímetro y el área de un octógono regular de lado $5$ cm y apotema $6{,}04$ cm.", "$P=" + R(40) + "$ cm y $A=" + R("120{,}8") + "$ cm$^2$"),
         ("B", "Calcula el perímetro de un decágono regular de lado $3$ cm.", R(30) + " cm"),
         ("M", "¿Cuánto mide cada ángulo interior de un octógono regular?", "$\\dfrac{180^\\circ\\cdot6}{8}=" + R("135^\\circ") + "$"),
         ("M", "Calcula el área de un hexágono regular de lado $6$ cm y apotema $5{,}2$ cm.", "$\\dfrac{36\\cdot5{,}2}{2}=" + R("93{,}6") + "$ cm$^2$"),
         ("M", "Un polígono regular tiene área $120$ cm$^2$ y perímetro $40$ cm. ¿Cuánto mide su apotema?", "$ap=\\dfrac{2\\cdot120}{40}=" + R(6) + "$ cm"),
         ("M", "Un hexágono regular tiene área $60$ cm$^2$ y apotema $4$ cm. ¿Cuánto mide su lado?", "$P=30$ y $a=" + R(5) + "$ cm"),
         ("M", "Un polígono regular tiene perímetro $48$ cm y área $144$ cm$^2$. ¿Cuánto mide su apotema?", R(6) + " cm"),
         ("A", "Un triángulo equilátero de lado $8$ cm tiene altura $6{,}93$ cm. Un hexágono regular del mismo lado se forma con seis de esos triángulos. Calcula el área del hexágono.",
          "Cada triángulo: $27{,}72$; hexágono: $6\\cdot27{,}72=" + R("166{,}32") + "$ cm$^2$"),
         ("A", "Un pentágono regular tiene lado $8$ cm y apotema $5{,}5$ cm. Calcula su área. ¿Qué pasa con el área si el lado y la apotema se duplican?",
          "$A=" + R(110) + "$ cm$^2$; con todo duplicado, el área se multiplica por $4$: " + R(440) + " cm$^2$."),
         ("A", "Un hexágono regular y un triángulo equilátero tienen perímetro $36$ cm. ¿Cuánto mide el lado de cada uno?", "Hexágono " + R("$6$ cm") + ", triángulo " + R("$12$ cm") + "."),
         ("A", "Demuestra que el área de un polígono regular es $A=\\dfrac{P\\cdot ap}{2}$.",
          "Se une el centro con los $n$ vértices: $n$ triángulos de base $a$ y altura $ap$; $A=n\\cdot\\dfrac{a\\cdot ap}{2}=" + R("\\dfrac{P\\cdot ap}{2}") + "$.")]
    L.append(("B", "Calcula el área de un hexágono regular de perímetro $30$ cm y apotema $4{,}33$ cm.", "$\\dfrac{30\\cdot4{,}33}{2}=" + R("64{,}95") + "$ cm$^2$"))
    K.seccion("Área de polígonos regulares", S(7), "practica",
              "Usa $A=\\dfrac{P\\cdot ap}{2}$, donde $ap$ es la apotema.", L, cols=1, cols_sol=1, hab="Resolver problemas")

    # ================================================================== 8. Figuras compuestas
    casa = [(0, 0), (8, 0), (8, 5), (4, 8), (0, 5)]
    puerta = [(3, 0), (5, 0), (5, 3), (3, 3)]
    hueco = [(2, 1), (4, 1), (4, 3), (2, 3)]
    pick1 = [(0, 1), (2, 0), (4, 2), (3, 4), (1, 4)]
    ue = [(0, 0), (6, 0), (6, 5), (4, 5), (4, 2), (2, 2), (2, 5), (0, 5)]
    L = [("B", "Calcula el área de la figura. Cada cuadrado mide $1$ cm$^2$.\\\\" + F.m(cuadricula(7, 6, [ue])), "Por descomposición: $6\\cdot2+2\\cdot3+2\\cdot3=" + R(dec(area_poligono(ue))) + "$ cm$^2$"),
         ("B", "Calcula el área sombreada: un rectángulo con un hueco. Cada cuadrado mide $1$ cm$^2$.\\\\" + F.m(cuadricula(7, 5, [[(0, 0), (6, 0), (6, 4), (0, 4)]], [hueco])),
          "$24-4=" + R(20) + "$ cm$^2$"),
         ("B", "Un jardín de $15$ m por $8$ m tiene una piscina de $6$ m por $3$ m. ¿Cuál es el área de pasto?", "$120-18=" + R(102) + "$ m$^2$"),
         ("B", "A un rectángulo de $10$ cm por $6$ cm se le quita un cuadrado de $2$ cm de lado en cada esquina. ¿Qué área queda?", "$60-4\\cdot4=" + R(44) + "$ cm$^2$"),
         ("M", "El frontis de una casa es un rectángulo de $8$ m por $5$ m con un techo triangular de $3$ m de alto, y tiene una puerta de $2$ m por $3$ m que no se pinta. ¿Cuántos m$^2$ se pintan?\\\\"
          + F.m(cuadricula(8, 8, [casa], [puerta], scale=0.35)), "$40+12-6=" + R(46) + "$ m$^2$"),
         ("M", "Un muro de $8$ m por $2{,}5$ m tiene dos ventanas de $1{,}2$ m por $1$ m. ¿Qué área se pinta?", "$20-2{,}4=" + R("17{,}6") + "$ m$^2$"),
         ("M", "Una figura en L se forma con un rectángulo de $8$ cm por $3$ cm y, encima de un extremo, otro de $3$ cm por $4$ cm. Calcula su área.", "$24+12=" + R(36) + "$ cm$^2$"),
         ("M", "Un polígono con vértices en una cuadrícula tiene $7$ nodos en su interior y $12$ en su borde. Calcula su área con el teorema de Pick.", "$7+\\dfrac{12}{2}-1=" + R(12) + "$ unidades cuadradas"),
         ("M", "Calcula el área del pentágono por completación: enciérralo en un rectángulo y resta los triángulos. Cada cuadrado mide $1$ cm$^2$.\\\\" + F.m(cuadricula(5, 5, [pick1])),
          "$16-(1+2+1+1{,}5+1)=" + R(dec(area_poligono(pick1))) + "$ cm$^2$"),
         ("A", "Un polígono con vértices en una cuadrícula tiene $4$ nodos interiores y $10$ en el borde. ¿Cuál es su área?", "$4+5-1=" + R(8) + "$"),
         ("A", "El frontis de la casa del ejercicio anterior tiene techos inclinados de $5$ m. ¿Cuál es el perímetro del contorno exterior?", "$8+5+5+5+5=" + R(28) + "$ m"),
         ("A", "Un huerto rectangular de $12$ m por $8$ m tiene un sendero de $1$ m de ancho por dentro de su borde. ¿Qué área ocupa el sendero?", "$96-10\\cdot6=" + R(36) + "$ m$^2$"),
         ("A", "Un cuadrado de $8$ cm de lado tiene marcados los puntos medios de sus lados, que forman otro cuadrado. ¿Qué área tiene el cuadrado interior?", "Se quitan cuatro triángulos de $8$ cm$^2$: $64-32=" + R(32) + "$ cm$^2$")]
    L.append(("B", "Una figura se forma con dos rectángulos sin superponerse, de $12$ cm$^2$ y $20$ cm$^2$. ¿Cuál es su área?", R(32) + " cm$^2$"))
    K.seccion("Figuras compuestas: descomponer y completar", S(8), "problema_rutinario",
              "Descompón la figura en partes conocidas y suma, o complétala y resta lo que sobra.", L, cols=1, cols_sol=1, hab="Modelar")

    # ================================================================== 9. Relación área-perímetro
    L = [("B", f"Calcula el área de un rectángulo de ${a}$ cm por ${b}$ cm (perímetro $24$ cm).", R(a * b) + " cm$^2$") for a, b in ((11, 1), (8, 4), (6, 6))]
    L += [("B", "¿Dos figuras con el mismo perímetro tienen siempre la misma área?", R("No") + ": por ejemplo, $11\\times1$ y $6\\times6$ tienen perímetro $24$ y áreas $11$ y $36$."),
          ("M", "Si el lado de un cuadrado se duplica, ¿qué pasa con su perímetro y con su área?", "El perímetro se " + R("duplica") + " y el área se " + R("multiplica por $4$") + "."),
          ("M", "Si el lado de un cuadrado se triplica, ¿por cuánto se multiplica su área?", R("Por $9$") + "."),
          ("M", "Con $40$ m de malla, ¿qué rectángulo encierra la mayor área?", "El " + R("cuadrado de $10$ m") + ", con $100$ m$^2$."),
          ("M", "Una figura de área $5$ cm$^2$ se amplía al triple en todas sus medidas. ¿Cuál es su nueva área?", "$5\\cdot9=" + R(45) + "$ cm$^2$"),
          ("M", "Dos rectángulos tienen área $24$ cm$^2$: uno de $1\\times24$ y otro de $4\\times6$. ¿Cuál tiene mayor perímetro?", "El de " + R("$1\\times24$") + ": $50$ cm contra $20$ cm."),
          ("A", "La razón entre los lados de dos cuadrados es $2:5$. Si el área del menor es $12$ cm$^2$, ¿cuál es el área del mayor?", "Las áreas están en razón $4:25$: $" + R(75) + "$ cm$^2$"),
          ("A", "De todos los rectángulos de área $36$ cm$^2$ con lados enteros, ¿cuál tiene el menor perímetro?", "El " + R("cuadrado de $6$ cm") + ", con $24$ cm."),
          ("A", "Si los lados de un rectángulo aumentan un $10\\%$, ¿en qué porcentaje aumenta su área?", "$1{,}1\\cdot1{,}1=1{,}21$: " + R("$21\\%$") + "."),
          ("A", "Un rectángulo de $20$ cm por $15$ cm se reduce a la quinta parte en cada medida. ¿Qué área tiene la reducción?", "$4\\cdot3=" + R(12) + "$ cm$^2$ (la $25$-ava parte).")]
    K.seccion("Relación entre área y perímetro", S(9), "problema_no_rutinario",
              "Compara áreas y perímetros. Si las medidas se multiplican por $k$, el perímetro se multiplica por $k$ y el área por $k^2$.", L, cols=1, cols_sol=1, hab="Argumentar")

    # ================================================================== 10. Problemas
    L = [("B", "¿Cuántos m$^2$ de alfombra se necesitan para una pieza de $4$ m por $3$ m?", R(12) + " m$^2$"),
         ("B", "¿Cuántos cm de moldura se necesitan para enmarcar un cuadro de $50$ cm por $40$ cm?", R(180) + " cm"),
         ("B", "Un terreno cuadrado tiene $25$ m de lado. ¿Cuántos metros de cerca se necesitan?", R(100) + " m"),
         ("B", "Una pared mide $3$ m por $2{,}5$ m. ¿Cuál es su área?", R("7{,}5") + " m$^2$"),
         ("M", "Un jardín de $15$ m por $8$ m tiene una piscina de $6$ m por $3$ m. Si el pasto cuesta \\$$3{.}500$ el m$^2$, ¿cuánto cuesta cubrir el jardín?", "$102\\cdot3{.}500=" + R("\\$357{.}000") + "$"),
         ("M", "Un muro de $20$ m$^2$ tiene ventanas que suman $2{,}4$ m$^2$. Un litro de pintura cubre $8$ m$^2$ y se dan dos manos. ¿Cuántos litros se necesitan?", "$\\dfrac{17{,}6\\cdot2}{8}=" + R("4{,}4") + "$ L"),
         ("M", "Un terreno tiene forma de trapecio de bases $30$ m y $20$ m y altura $15$ m. Calcula su área.", R(375) + " m$^2$"),
         ("M", "Se pinta una cancha rectangular de $28$ m por $15$ m. Un tarro alcanza para $70$ m$^2$. ¿Cuántos tarros se necesitan?", "$420\\div70=" + R(6) + "$ tarros"),
         ("A", "Con $40$ m de malla se quiere cercar un terreno rectangular. Propón tres terrenos y calcula sus áreas. ¿Cuál conviene?",
          "Por ejemplo $15\\times5=75$, $12\\times8=96$ y $10\\times10=100$: conviene el " + R("cuadrado") + "."),
         ("A", "Una baldosa hexagonal regular tiene lado $10$ cm y apotema $8{,}66$ cm. ¿Cuántas baldosas, aproximadamente, se necesitan para $13$ m$^2$?",
          "Cada una: $259{,}8$ cm$^2$; $130{.}000\\div259{,}8\\approx" + R(501) + "$ baldosas."),
         ("A", "Una hoja de $30$ cm por $20$ cm se reduce en fotocopia al $50\\%$ de cada medida. ¿Qué fracción del área original tiene la copia?", R("$\\dfrac14$") + ": $15\\times10=150$ cm$^2$ de $600$."),
         ("A", "El perímetro de un rectángulo es $34$ cm y su largo excede al ancho en $7$ cm. Calcula su área.", "$2(2x+7)=34\\Rightarrow x=5$: $5\\times12=" + R(60) + "$ cm$^2$")]
    L.append(("B", "¿Cuántos metros de guarda se necesitan para el borde de una pieza de $4$ m por $3$ m?", R(14) + " m"))
    K.seccion("Problemas de aplicación", S(10), "problema_rutinario",
              "Resuelve indicando qué fórmula usas y las unidades.", L, cols=1, cols_sol=1, hab="Modelar")

    # ================================================================== Teoría
    K.bloque(S(1), "Polígonos y cuadriláteros",
             "Un \\textbf{polígono} es una figura plana cerrada formada por segmentos que se unen solo por sus extremos. Es \\textbf{regular} si tiene todos sus lados y ángulos iguales. Los cuadriláteros se clasifican en \\textbf{paralelogramos} (dos pares de lados paralelos: cuadrado, rectángulo, rombo y romboide), \\textbf{trapecios} (un par) y \\textbf{trapezoides} (ninguno).",
             definicion="S_i=180^\\circ(n-2)\\qquad D=\\dfrac{n(n-3)}{2}",
             ejemplos=[("Cada ángulo interior de un polígono regular mide $144^\\circ$.", "El exterior mide $36^\\circ$: $n=\\ro{10}$, un decágono."),
                       ("¿Cuántas diagonales tiene un decágono?", "$\\dfrac{10\\cdot7}{2}=\\ro{35}$.")],
             importante=["En todo paralelogramo, los lados y ángulos opuestos son iguales, los consecutivos son suplementarios y las diagonales se cortan en su punto medio."],
             n_ej=5, cols=1)
    K.bloque(S(2), "Perímetro",
             "El \\textbf{perímetro} es la longitud del contorno: la suma de todos sus lados. Se mide en unidades de longitud. En una figura de lados solo horizontales y verticales, los horizontales de arriba suman lo mismo que los de abajo, y los verticales de la izquierda, lo mismo que los de la derecha.",
             definicion="P=n\\cdot a\\ \\text{(polígono regular)}\\qquad P=2b+2h\\ \\text{(rectángulo)}",
             ejemplos=[("Rectángulo de $12$ cm por $7$ cm.", "$P=\\ro{38}$ cm."),
                       ("Figura escalonada dentro de un rectángulo de $9\\times6$.", "$P=9+6+9+6=\\ro{30}$.")],
             n_ej=4, cols=1)
    K.bloque(S(3), "Área y unidades de superficie",
             "El \\textbf{área} indica cuántas veces cabe la unidad cuadrada en la región. Se mide en unidades cuadradas. Si una región se divide en partes que no se superponen, su área es la suma de las áreas de las partes.",
             definicion="1\\text{ m}^2=10{.}000\\text{ cm}^2\\qquad1\\text{ ha}=10{.}000\\text{ m}^2\\qquad1\\text{ km}^2=1{.}000{.}000\\text{ m}^2",
             ejemplos=[("$3{,}5$ m$^2$ en cm$^2$.", "$3{,}5\\cdot10{.}000=\\ro{35{.}000}$ cm$^2$."),
                       ("$320$ mm$^2$ en cm$^2$.", "$\\ro{3{,}2}$ cm$^2$.")],
             observacion=["El perímetro mide una longitud (cm) y el área, una superficie (cm$^2$)."],
             n_ej=4, cols=1)
    K.bloque(S(4), "Área del rectángulo, el cuadrado y el paralelogramo",
             "Un rectángulo de base $b$ y altura $h$ contiene $b\\cdot h$ cuadrados unitarios. Al cortar un triángulo de un extremo de un paralelogramo y llevarlo al otro, se forma un rectángulo de la misma base y altura.",
             definicion="A_{\\text{rectángulo}}=b\\cdot h\\qquad A_{\\text{cuadrado}}=a^2\\qquad A_{\\text{paralelogramo}}=b\\cdot h",
             ejemplos=[("Paralelogramo de base $9$, altura $4$ y lado $5$.", "$A=\\ro{36}$ (la altura no es el lado inclinado)."),
                       ("Cuadrado de perímetro $36$ cm.", "Lado $9$ y $A=\\ro{81}$ cm$^2$.")],
             ilustracion=F.fila([f_rect(), f_paral()]), n_ej=4, cols=1)
    K.bloque(S(5), "Área del triángulo",
             "Dos copias de un triángulo forman un paralelogramo de la misma base y altura, así que el triángulo tiene la mitad de su área. Triángulos de igual base e igual altura tienen igual área.",
             definicion="A=\\dfrac{b\\cdot h}{2}",
             ejemplos=[("Base $10$ cm y altura $6$ cm.", "$A=\\ro{30}$ cm$^2$."),
                       ("Triángulo rectángulo de catetos $6$ y $8$.", "$A=\\ro{24}$.")],
             ilustracion=F.fila([f_tri()]), n_ej=4, cols=1)
    K.bloque(S(6), "Área del rombo y del trapecio",
             "El rombo ocupa la mitad del rectángulo de lados $D$ y $d$ que lo contiene. Dos trapecios iguales, uno girado, forman un paralelogramo de base $a+c$ y altura $h$.",
             definicion="A_{\\text{rombo}}=\\dfrac{D\\cdot d}{2}\\qquad A_{\\text{trapecio}}=\\dfrac{(a+c)\\cdot h}{2}",
             ejemplos=[("Trapecio de bases $12$ y $8$ cm, altura $5$ cm.", "$A=\\ro{50}$ cm$^2$."),
                       ("Rombo de diagonales $10$ y $6$ m.", "$A=\\ro{30}$ m$^2$.")],
             ilustracion=F.fila([f_rombo(), f_trap()]), n_ej=4, cols=1)
    K.bloque(S(7), "Área de polígonos regulares",
             "La \\textbf{apotema} es el segmento perpendicular desde el centro hasta el punto medio de un lado. Al unir el centro con los vértices, el polígono queda dividido en $n$ triángulos iguales de base $a$ y altura $ap$.",
             definicion="A=\\dfrac{P\\cdot ap}{2}",
             ejemplos=[("Pentágono regular de lado $10$ y apotema $6{,}88$.", "$P=50$ y $A=\\ro{172}$."),
                       ("Hexágono regular de lado $4$ y apotema $3{,}46$.", "$A=\\ro{41{,}52}$.")],
             ilustracion=F.fila([f_hex()]), n_ej=4, cols=1)
    K.bloque(S(8), "Figuras compuestas: descomponer y completar",
             "Para el área de una figura compuesta se \\textbf{descompone} en partes conocidas y se suman, o se \\textbf{completa} una figura conocida y se resta lo que sobra. Para el perímetro solo se suman los lados del contorno exterior.",
             definicion="\\text{Pick: }A=I+\\dfrac{B}{2}-1",
             ejemplos=[("Frontis: rectángulo $8\\times5$, techo de $3$ m de alto y puerta de $2\\times3$.", "$40+12-6=\\ro{46}$ m$^2$."),
                       ("Polígono con $I=7$ y $B=12$.", "$A=\\ro{12}$.")],
             n_ej=4, cols=1)
    K.bloque(S(9), "Relación entre área y perímetro",
             "El perímetro y el área son medidas independientes. Entre los rectángulos de igual perímetro, el cuadrado tiene la mayor área. Si todas las medidas se multiplican por $k$, el perímetro se multiplica por $k$ y el área por $k^2$.",
             definicion="P'=k\\cdot P\\qquad A'=k^2\\cdot A",
             ejemplos=[("Perímetro $24$: $11\\times1$, $8\\times4$ y $6\\times6$.", "Áreas $11$, $32$ y $\\ro{36}$."),
                       ("Lado triplicado.", "Perímetro $\\times3$ y área $\\ro{\\times9}$.")],
             n_ej=4, cols=1)
    K.bloque(S(10), "Problemas",
             "En los problemas de área y perímetro: identifica si se pide un borde (perímetro) o una superficie (área), elige la fórmula, cuida las unidades y comprueba.",
             definicion="\\text{borde}\\to P\\qquad\\text{superficie}\\to A",
             ejemplos=[("Sala de $6$ m por $4{,}5$ m con baldosas de $30$ cm.", "$20\\cdot15=\\ro{300}$ baldosas."),
                       ("Jardín de $15\\times8$ con piscina de $6\\times3$.", "Pasto: $\\ro{102}$ m$^2$.")],
             n_ej=4, cols=1)

    # ================================================================== Ítems
    s = S
    K.sm(s(1), "B", "¿Cuál de estos cuadriláteros tiene solo un par de lados paralelos?", "trapecio",
         [("rombo", "tiene dos pares"), ("romboide", "tiene dos pares"), ("trapezoide", "no tiene lados paralelos")], hab="Representar")
    K.sm(s(1), "M", "¿Cuántas diagonales tiene un decágono?", "$35$",
         [("$70$", "no divide por $2$"), ("$7$", "cuenta las de un vértice"), ("$10$", "cuenta los lados")], hab="Resolver problemas")
    K.vf(s(1), "B", "Todo cuadrado es un rombo.", True, "Tiene sus cuatro lados iguales.")
    K.vf(s(1), "M", "Las diagonales de un rombo son siempre iguales.", False, "Son perpendiculares; iguales solo en el cuadrado.")
    K.sm(s(2), "B", "El perímetro de un rectángulo de $12$ cm por $7$ cm es:", "$38$ cm",
         [("$84$ cm", "calcula el área"), ("$19$ cm", "suma solo dos lados"), ("$31$ cm", "suma tres lados")], hab="Resolver problemas")
    K.sm(s(2), "A", "Tres cuadrados de $4$ cm de lado se juntan en fila. El perímetro del rectángulo que forman es:", "$32$ cm",
         [("$48$ cm", "suma los perímetros de los tres cuadrados"), ("$36$ cm", "cuenta un lado interior"), ("$24$ cm", "olvida los lados cortos")], hab="Resolver problemas")
    K.sm(s(3), "M", "$5$ m$^2$ equivalen a:", "$50{.}000$ cm$^2$",
         [("$500$ cm$^2$", "multiplica por $100$"), ("$5{.}000$ cm$^2$", "multiplica por $1{.}000$"), ("$0{,}05$ cm$^2$", "divide")], hab="Representar")
    K.vf(s(3), "B", "El área se mide en unidades de longitud, como cm.", False, "Se mide en unidades cuadradas, como cm$^2$.")
    K.vf(s(3), "M", "Una hectárea equivale a $10{.}000$ m$^2$.", True, "Es un cuadrado de $100$ m de lado.")
    K.sm(s(4), "B", "El área de un paralelogramo de base $9$ cm, altura $4$ cm y lado inclinado $5$ cm es:", "$36$ cm$^2$",
         [("$45$ cm$^2$", "usa el lado inclinado"), ("$18$ cm$^2$", "divide por $2$"), ("$28$ cm$^2$", "calcula el perímetro")], hab="Resolver problemas")
    K.sm(s(4), "A", "Un cuadrado y un rectángulo de $16\\times8$ cm tienen el mismo perímetro. ¿Cuánto más área tiene el cuadrado?", "$16$ cm$^2$",
         [("$0$ cm$^2$", "cree que igual perímetro da igual área"), ("$128$ cm$^2$", "da el área del rectángulo"), ("$8$ cm$^2$", "compara lados")], hab="Resolver problemas")
    K.sm(s(5), "B", "El área de un triángulo de base $10$ cm y altura $6$ cm es:", "$30$ cm$^2$",
         [("$60$ cm$^2$", "no divide por $2$"), ("$16$ cm$^2$", "suma"), ("$15$ cm$^2$", "divide por $4$")], hab="Resolver problemas")
    K.sm(s(5), "M", "Un triángulo tiene área $45$ cm$^2$ y base $10$ cm. Su altura es:", "$9$ cm",
         [("$4{,}5$ cm", "no multiplica por $2$"), ("$35$ cm", "resta"), ("$450$ cm", "multiplica")], hab="Resolver problemas")
    K.vf(s(5), "M", "Triángulos de igual base e igual altura tienen igual área.", True, "$A=\\dfrac{b\\cdot h}{2}$ depende solo de $b$ y $h$.")
    K.sm(s(6), "B", "El área de un rombo de diagonales $10$ y $6$ cm es:", "$30$ cm$^2$",
         [("$60$ cm$^2$", "no divide por $2$"), ("$16$ cm$^2$", "suma"), ("$40$ cm$^2$", "calcula el perímetro de un cuadrado")], hab="Resolver problemas")
    K.sm(s(6), "M", "Un trapecio de bases $7$ y $13$ cm tiene área $60$ cm$^2$. Su altura es:", "$6$ cm",
         [("$3$ cm", "no multiplica por $2$"), ("$12$ cm", "usa solo la suma de las bases"), ("$9$ cm", "divide por $20$ y multiplica por $3$")], hab="Resolver problemas")
    K.vf(s(6), "B", "El área de un rombo es el producto de sus diagonales.", False, "Es la mitad del producto.")
    K.sm(s(7), "M", "Un pentágono regular de lado $10$ cm y apotema $6{,}88$ cm tiene área:", "$172$ cm$^2$",
         [("$344$ cm$^2$", "no divide por $2$"), ("$34{,}4$ cm$^2$", "usa el lado en vez del perímetro"), ("$68{,}8$ cm$^2$", "multiplica lado por apotema")], hab="Resolver problemas")
    K.vf(s(7), "B", "Un polígono regular es equilátero y equiángulo.", True, "Es su definición.")
    K.sm(s(8), "M", "Un polígono en una cuadrícula tiene $7$ nodos interiores y $12$ en el borde. Su área es:", "$12$",
         [("$13$", "suma $1$ en vez de restar"), ("$18$", "no divide $B$ por $2$"), ("$19$", "suma $I+B$")], hab="Resolver problemas")
    K.sm(s(8), "A", "Un jardín de $15\\times8$ m tiene una piscina de $6\\times3$ m. El área de pasto es:", "$102$ m$^2$",
         [("$138$ m$^2$", "suma la piscina"), ("$120$ m$^2$", "no resta la piscina"), ("$28$ m$^2$", "resta perímetros")], hab="Modelar")
    K.sm(s(9), "M", "Si el lado de un cuadrado se triplica, su área:", "se multiplica por $9$",
         [("se triplica", "aplica el factor del perímetro"), ("se multiplica por $6$", "duplica el factor"), ("no cambia", "no relaciona lado y área")], hab="Argumentar")
    K.sm(s(9), "A", "La razón entre los lados de dos cuadrados es $2:5$ y el área del menor es $12$ cm$^2$. El área del mayor es:", "$75$ cm$^2$",
         [("$30$ cm$^2$", "usa la razón de los lados"), ("$60$ cm$^2$", "multiplica por $5$"), ("$48$ cm$^2$", "multiplica por $4$")], hab="Modelar")
    K.vf(s(9), "B", "Dos figuras con igual perímetro tienen igual área.", False, "$11\\times1$ y $6\\times6$ tienen perímetro $24$ y áreas distintas.")
    K.sm(s(10), "M", "¿Cuántas baldosas de $30\\times30$ cm cubren una sala de $6\\times4{,}5$ m?", "$300$",
         [("$30$", "divide $27$ m$^2$ por $0{,}9$"), ("$3$", "no convierte unidades"), ("$90$", "divide el perímetro")], hab="Modelar")
    K.vf(s(10), "M", "Para cercar un terreno se calcula su área.", False, "Se calcula su perímetro.")
    K.vf(s(5), "A", "Si se duplica la base de un triángulo y se reduce su altura a la mitad, su área no cambia.", True, "$\\dfrac{2b\\cdot\\frac{h}{2}}{2}=\\dfrac{b\\cdot h}{2}$.")
    K.sm(s(7), "A", "Un polígono regular tiene área $120$ cm$^2$ y perímetro $40$ cm. Su apotema mide:", "$6$ cm",
         [("$3$ cm", "no multiplica el área por $2$"), ("$12$ cm", "multiplica por $4$"), ("$80$ cm", "resta")], hab="Resolver problemas")
    K.sm(s(3), "A", "Un terreno de $250$ m por $80$ m tiene:", "$2$ ha",
         [("$20$ ha", "divide por $1{.}000$"), ("$0{,}2$ ha", "divide por $100{.}000$"), ("$200$ ha", "divide por $100$")], hab="Representar")
    K.tp(s(4), "B", "Relaciona cada figura con la fórmula de su área.",
         [("rectángulo", "$b\\cdot h$"), ("triángulo", "$\\dfrac{b\\cdot h}{2}$"), ("rombo", "$\\dfrac{D\\cdot d}{2}$"), ("trapecio", "$\\dfrac{(a+c)\\cdot h}{2}$")], ["$4a$"])
    K.tp(s(3), "M", "Relaciona cada medida con su equivalencia.",
         [("$1$ m$^2$", "$10{.}000$ cm$^2$"), ("$1$ cm$^2$", "$100$ mm$^2$"), ("$1$ ha", "$10{.}000$ m$^2$ "), ("$1$ km$^2$", "$1{.}000{.}000$ m$^2$")], ["$100$ cm$^2$"])

    ficha = {"numero": 4, "titulo": "Área y perímetro de figuras planas",
             "oa": {"numero": "11", "texto": "Mostrar que comprenden el área de una superficie en cubos y paralelepípedos, y el área de triángulos, paralelogramos y trapecios, calculándolas y resolviendo problemas."},
             "objetivo": "Calcular perímetros y áreas de polígonos y figuras compuestas, transformar unidades de superficie y relacionar el área con el perímetro.",
             "indicadores": ["Reconocen y clasifican polígonos y cuadriláteros.", "Calculan perímetros, también de figuras con lados que faltan.",
                             "Transforman unidades de superficie.", "Calculan áreas de rectángulos, paralelogramos, triángulos, rombos, trapecios y polígonos regulares.",
                             "Calculan áreas de figuras compuestas por descomposición y completación.", "Analizan cómo cambian el área y el perímetro al ampliar una figura."],
             "definicion": "El \\textbf{perímetro} es la longitud del contorno de una figura y el \\textbf{área} es la medida de su superficie.",
             "ejemplo": "Un rectángulo de $12$ cm por $7$ cm tiene $P=38$ cm y $A=84$ cm$^2$.", "figuras": []}
    K.escribir(ficha)
    F.escribir()
    registrar_catalogo(COD, {"estado": "migrado", "oa_numero": "OA 11",
                             "oa_oficial": "Mostrar que comprenden el área de una superficie en cubos y paralelepípedos, y el área de triángulos, paralelogramos y trapecios, calculándolas y resolviendo problemas.",
                             "oa_resumen": "Perímetro y área de polígonos y figuras compuestas.",
                             "oa_nota": "Borrador: OA asociado por similitud con las Bases Curriculares de 7° básico; falta contrastarlo con curriculumnacional.cl."})


if __name__ == "__main__":
    area()
