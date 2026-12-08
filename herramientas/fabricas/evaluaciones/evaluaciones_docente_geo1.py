"""Geometría (1): cuerpos geométricos y área y perímetro de figuras planas, desde las guías de alternativas de marcelo.

Las medidas van en el enunciado y la figura lleva solo nombres y marcas (docs/GEOMETRIA.md, regla 5); las figuras se
calculan con las medidas del enunciado para respetar la proporción.
"""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math

from evaluaciones_docente_datos import AR, MO, RE, RP, Q, fig
from geo_dibujo import (angulo, bloque, coord, cono, cubo_macizo, cilindro, n, polar, poligono, pt, punto, recto,
                        rot, tz, vertices)

PRIS, CONO, PIT, SEM, AREA, CIRC7, CIRC3, ANAL, HOM = ("8B-GEO-PRIS", "1M-GEO-CONO", "8B-GEO-PIT", "1M-GEO-SEM",
                                                      "7B-GEO-AREA", "7B-GEO-CIRC", "3M-GEO-CIRC", "4M-GEO-ANAL",
                                                      "1M-GEO-HOM")
S1 = "Guía de alternativas N°2 Área y volumen de cuerpos geométricos, 2° medio"
S2 = "Guía de alternativas N°1 Área y perímetro de figuras planas (nivel medio), 3° medio"
S3 = "Guía de alternativas N°2 Área y perímetro de figuras planas (nivel medio-alto), 3° medio"
PI = r"Considera $\pi\approx3{,}14$. "


# =====================================================================================================================
# Figuras de cuerpos
# =====================================================================================================================
def f_acuario():
    l, p, h, w = 6, 4, 3, 2.25
    dx, dy = 0.5 * p, 0.35 * p
    agua = (f"\\fill[azul!22] (0,0) -- ({l},0) -- ({n(l + dx)},{n(dy)}) -- ({n(l + dx)},{n(w + dy)}) -- "
            f"({n(dx)},{n(w + dy)}) -- (0,{n(w)}) -- cycle;\n"
            f"\\draw[azul!70!black] (0,{n(w)}) -- ({l},{n(w)}) -- ({n(l + dx)},{n(w + dy)});\n"
            f"\\draw[azul!70!black, dashed] (0,{n(w)}) -- ({n(dx)},{n(w + dy)}) -- ({n(l + dx)},{n(w + dy)});")
    return tz([agua, bloque(0, 0, l, p, h)], 0.42)


def f_cubo_diagonal(letra="d"):
    a = 2.6
    return tz([bloque(0, 0, a, a, a),
               f"\\draw[azul, thick, dashed] (0,0) -- ({n(a + 0.5 * a)},{n(a + 0.35 * a)});",
               f"\\node[azul, inner sep=1pt] at (1.5,1.95) {{${letra}$}};"], 0.6)


def f_caja_diagonal():
    l, p, h = 6, 2, 3
    return tz([bloque(0, 0, l, p, h),
               f"\\draw[azul, thick, dashed] (0,0) -- ({n(l + 0.5 * p)},{n(h + 0.35 * p)});",
               "\\node[azul, inner sep=1pt] at (3.3,2.3) {$D$};"], 0.45)


def f_cubitos(k=4):
    out = [bloque(0, 0, k, k, k, ocultas=False)]
    for i in range(1, k):  # cara frontal
        out.append(f"\\draw[gray] ({i},0) -- ({i},{k}) (0,{i}) -- ({k},{i});")
    for i in range(1, k):  # cara superior
        out.append(f"\\draw[gray] ({i},{k}) -- ({n(i + 0.5 * k)},{n(k + 0.35 * k)});")
        out.append(f"\\draw[gray] ({n(0.5 * i)},{n(k + 0.35 * i)}) -- ({n(k + 0.5 * i)},{n(k + 0.35 * i)});")
    for i in range(1, k):  # cara lateral
        out.append(f"\\draw[gray] ({k},{i}) -- ({n(k + 0.5 * k)},{n(i + 0.35 * k)});")
        out.append(f"\\draw[gray] ({n(k + 0.5 * i)},{n(0.35 * i)}) -- ({n(k + 0.5 * i)},{n(k + 0.35 * i)});")
    out.append(bloque(0, 0, k, k, k, ocultas=False))
    return tz(out, 0.42)


def f_escalera():
    cubos = [(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (2, 0)]
    return tz([cubo_macizo(x, y) for x, y in sorted(cubos)], 0.6)


def f_caja_carton():
    a, b, c = 30, 20, 5
    s = 0.12
    contorno = [(c, 0), (a - c, 0), (a - c, c), (a, c), (a, b - c), (a - c, b - c), (a - c, b), (c, b), (c, b - c),
                (0, b - c), (0, c), (c, c)]
    out = ["\\filldraw[fill=azul!8] " + " -- ".join(pt(p) for p in contorno) + " -- cycle;",
           f"\\draw[dashed] ({c},{c}) rectangle ({a - c},{b - c});"]
    for (x, y) in [(0, 0), (a - c, 0), (0, b - c), (a - c, b - c)]:
        out.append(f"\\draw[gray, dashed, thin] ({x},{y}) rectangle ++({c},{c});")
    return tz(out, s)


def f_cilindro_rh():
    return tz([cilindro(0, 0, 1.3, 3), "\\fill (0,0) circle (1.2pt);", "\\draw[aux] (0,0) -- (1.3,0);",
               "\\node[inner sep=1pt] at (0.65,-0.62) {$r$};", "\\node[inner sep=1pt] at (1.62,1.5) {$h$};"], 0.6)


def f_rect_eje():
    return tz(["\\filldraw[fill=azul!10] (0,0) rectangle (4,6);", "\\draw[very thick, dashed] (0,-0.8) -- (0,6.8);",
               "\\node[inner sep=1pt] at (-0.85,6.4) {eje};"], 0.38)


def f_vaso():
    r, h, w1, w2 = 1.3, 3.6, 1.8, 2.5
    e = 0.3 * r
    return tz([f"\\fill[azul!22] ({-r},0) arc (180:360:{r} and {n(e)}) -- ({r},{w2}) arc (0:-180:{r} and {n(e)}) -- cycle;",
               f"\\draw[azul!70!black] (0,{w2}) ellipse ({r} and {n(e)});",
               f"\\draw[azul!70!black, dashed] (0,{w1}) ellipse ({r} and {n(e)});",
               "\\fill[gray!70] (0,0.42) ellipse (0.5 and 0.28);", cilindro(0, 0, r, h)], 0.6)


def f_cilindro_en_cubo():
    a = 3
    t = math.atan(0.5)
    xs = (n(2.25 - 1.5 * math.sqrt(1.25)), n(2.25 + 1.5 * math.sqrt(1.25)))
    y = 0.35 * (1.5 + 1.5 * math.sin(t))
    return tz([bloque(0, 0, a, a, a), f"\\draw[cm={{1,0,0.5,0.35,(0,{a})}}] (1.5,1.5) circle (1.5);",
               "\\draw[oculta, cm={1,0,0.5,0.35,(0,0)}] (1.5,1.5) circle (1.5);",
               f"\\draw[oculta] ({xs[0]},{n(y)}) -- ({xs[0]},{n(y + a)}) ({xs[1]},{n(y)}) -- ({xs[1]},{n(y + a)});"], 0.55)


def f_cono_rgh():
    r, h = 1.8, 2.4
    return tz([cono(0, 0, r, h), "\\fill (0,0) circle (1.2pt);", f"\\draw[aux] (0,0) -- (0,{h}) (0,0) -- ({r},0);",
               "\\coordinate (O) at (0,0); \\coordinate (V) at (0,2.4); \\coordinate (R) at (1.8,0);", recto("V", "O", "R"),
               "\\node[inner sep=1pt] at (0.9,-0.75) {$r$};", "\\node[inner sep=1pt] at (-0.3,1.2) {$h$};",
               "\\node[inner sep=1pt] at (1.22,1.38) {$g$};"], 0.6)


def f_sector(ang=120, R=2.2):
    a0 = 270 - ang / 2
    return tz([f"\\filldraw[fill=azul!10] (0,0) -- ({n(polar(a0, R)[0])},{n(polar(a0, R)[1])}) arc ({n(a0)}:{n(a0 + ang)}:{R}) -- cycle;",
               f"\\draw[thin] ({n(polar(a0, 0.5)[0])},{n(polar(a0, 0.5)[1])}) arc ({n(a0)}:{n(a0 + ang)}:0.5);",
               "\\fill (0,0) circle (1.2pt);"], 0.75)


def f_triangulo_eje():
    return tz([coord(O=(0, 0), A=(5, 0), B=(0, 12)), "\\filldraw[fill=azul!10] (O) -- (A) -- (B) -- cycle;",
               recto("A", "O", "B"), "\\draw[very thick, dashed] (0,-1.2) -- (0,13.2);",
               "\\node[inner sep=1pt] at (-1.9,12.6) {eje};"], 0.26)


def f_cono_a_cilindro():
    r, h = 1.2, 3.2
    e = 0.36
    agua = (f"\\fill[azul!22] (3.3,0) arc (180:360:{r} and {e}) -- (5.7,1.07) arc (0:-180:{r} and {e}) -- cycle;"
            f"\\draw[azul!70!black] (4.5,1.07) ellipse ({r} and {e});")
    return tz([cono(0, 0, r, h), "\\draw[-{Latex[length=2mm]}, very thick] (1.6,1.6) -- (2.8,1.6);", agua,
               cilindro(4.5, 0, r, h)], 0.5)


def techo(r, h, t):
    e = n(0.3 * r)
    return (f"\\fill[white] (-{r},{h}) arc (180:0:{r} and {e}) -- (0,{h + t}) -- cycle;"
            f"\\draw[oculta] (-{r},{h}) arc (180:0:{r} and {e});\\draw (-{r},{h}) -- (0,{h + t}) -- ({r},{h});")


def f_silo():
    r, h, t = 2, 5, 3
    return tz([cilindro(0, 0, r, h), techo(r, h, t)], 0.38)


def f_tubo():
    R, r, L = 2.5, 2.0, 4
    return tz([f"\\draw (-{R},0) -- (-{R},-{L}) ({R},0) -- ({R},-{L});",
               f"\\draw (-{R},-{L}) arc (180:360:{R} and 0.75);",
               f"\\draw[oculta] ({R},-{L}) arc (0:180:{R} and 0.75);",
               f"\\filldraw[fill=azul!15, even odd rule] (0,0) ellipse ({R} and 0.75) (0,0) ellipse ({r} and 0.6);",
               "\\fill (0,0) circle (1.2pt);"], 0.45)


def f_cohete():
    r, h, t = 3, 10, 4
    return tz([cilindro(0, 0, r, h), techo(r, h, t)], 0.27)


# =====================================================================================================================
# 1) Área y volumen de cuerpos geométricos (2° medio)
# =====================================================================================================================
Q(PRIS, "04", "B", MO, r"Un acuario con forma de paralelepípedo mide $60$ cm de largo, $40$ cm de ancho y $30$ cm de alto. "
  r"Si se llena con agua hasta los $\frac{3}{4}$ de su altura, ¿cuántos litros de agua contiene?" + fig(PRIS, f_acuario()),
  ["$72$ L", "$54$ L", "$540$ L", "$5{,}4$ L"], 1,
  ["calcula el volumen completo", "", "convierte mal los cm$^3$ a litros", "convierte mal los cm$^3$ a litros"], S1,
  v=["72", "54", "540", "5.4"], ans="60*40*30*3/4/1000")
Q(PRIS, "04", "B", RP, r"El área total de un cubo es $150$ cm$^2$. ¿Cuál es su volumen?",
  ["$25$ cm$^3$", "$150$ cm$^3$", "$125$ cm$^3$", "$625$ cm$^3$"], 2,
  ["da el área de una cara", "confunde área con volumen", "", "eleva el área de una cara al cuadrado"], S1,
  v=["25", "150", "125", "625"], ans="sqrt(150/6)**3")
Q(PRIS, "04", "M", RP, r"La diagonal $d$ de un cubo mide $6\sqrt{3}$ cm. ¿Cuál es su volumen?" + fig(PRIS, f_cubo_diagonal()),
  ["$216$ cm$^3$", "$36$ cm$^3$", "$648$ cm$^3$", r"$72\sqrt{3}$ cm$^3$"], 0,
  ["", "da el área de una cara", "eleva al cubo sin despejar bien la arista", "multiplica la diagonal por $12$"], S1,
  v=["216", "36", "648", "72*sqrt(3)"], ans="(6*sqrt(3)/sqrt(3))**3")
Q(PRIS, "04", "B", RP, r"La suma de las longitudes de todas las aristas de un cubo es $48$ cm. ¿Cuál es su área total?",
  ["$64$ cm$^2$", "$16$ cm$^2$", "$192$ cm$^2$", "$96$ cm$^2$"], 3,
  ["calcula el volumen", "da el área de una cara", "usa $8$ caras", ""], S1, v=["64", "16", "192", "96"], ans="6*(48/12)**2")
Q(SEM, "02", "M", RP, r"Si la arista de un cubo aumenta en un $50\%$, ¿en qué porcentaje aumenta su volumen?",
  [r"$50\%$", r"$150\%$", r"$237{,}5\%$", r"$337{,}5\%$"], 2,
  ["cree que el volumen cambia igual que la arista", "suma tres veces el $50\\%$", "",
   "da el volumen final ($337{,}5\\%$ del original), no el aumento"], S1, v=["50", "150", "237.5", "337.5"], ans="(1.5**3-1)*100")
Q(PRIS, "04", "M", RP, r"Un cubo de madera de $12$ cm de arista se corta completamente en cubitos de $3$ cm de arista. "
  r"¿Cuál es la suma de las áreas totales de todos los cubitos obtenidos?" + fig(PRIS, f_cubitos()),
  ["$864$ cm$^2$", "$3.456$ cm$^2$", "$1.728$ cm$^2$", "$216$ cm$^2$"], 1,
  ["da el área del cubo grande", "", "usa la mitad de los cubitos", "da el área de cuatro cubitos"], S1,
  v=["864", "3456", "1728", "216"], ans="(12/3)**3*6*9")
Q(PRIS, "04", "A", RP, r"Las dimensiones de un paralelepípedo están en la razón $1:2:3$ y su volumen es $48$ cm$^3$. "
  r"¿Cuál es su área total?", ["$88$ cm$^2$", "$44$ cm$^2$", "$96$ cm$^2$", "$72$ cm$^2$"], 0,
  ["", "suma una sola vez cada tipo de cara", "duplica el volumen", "se equivoca al operar"], S1,
  v=["88", "44", "96", "72"], ans="2*(2*4+2*6+4*6)")
Q(PRIS, "04", "A", RP, r"Las áreas de tres caras distintas de un paralelepípedo son $12$ cm$^2$, $15$ cm$^2$ y $20$ cm$^2$. "
  r"¿Cuál es su volumen?", ["$47$ cm$^3$", "$3.600$ cm$^3$", "$120$ cm$^3$", "$60$ cm$^3$"], 3,
  ["suma las áreas", "multiplica las áreas sin sacar la raíz", "multiplica dos áreas por $\\frac{1}{2}$", ""], S1,
  v=["47", "3600", "120", "60"], ans="sqrt(12*15*20)")
Q(PIT, "06", "M", RP, r"Un paralelepípedo tiene $6$ cm de largo, $2$ cm de ancho y $3$ cm de alto. ¿Cuánto mide su diagonal "
  r"$D$?" + fig(PIT, f_caja_diagonal()), ["$11$ cm", "$7$ cm", r"$\sqrt{40}$ cm", "$6$ cm"], 1,
  ["suma las tres dimensiones", "", "usa solo el largo y el ancho y suma mal", "toma el largo"], S1,
  v=["11", "7", "sqrt(40)", "6"], ans="sqrt(36+4+9)")
Q(PRIS, "02", "M", MO, r"A una lámina rectangular de cartón de $30$ cm por $20$ cm se le recorta un cuadrado de $5$ cm de lado "
  r"en cada esquina. Luego se doblan los bordes hacia arriba para formar una caja sin tapa. ¿Cuál es el volumen de la "
  r"caja?" + fig(PRIS, f_caja_carton()), ["$3.000$ cm$^3$", "$1.500$ cm$^3$", "$1.000$ cm$^3$", "$600$ cm$^3$"], 2,
  ["no descuenta los cuadrados recortados", "descuenta solo un cuadrado por lado", "", "da el área del fondo"], S1,
  v=["3000", "1500", "1000", "600"], ans="(30-10)*(20-10)*5")
Q(PRIS, "08", "M", MO, r"Una piscina con forma de paralelepípedo mide $10$ m de largo, $5$ m de ancho y $1{,}6$ m de "
  r"profundidad. Si se llena con una bomba que entrega $400$ litros por minuto, ¿cuánto tiempo demora en llenarse?",
  ["$3$ horas y $20$ minutos", "$2$ horas", "$20$ minutos", "$200$ horas"], 0,
  ["", "divide mal los minutos", "olvida pasar m$^3$ a litros", "confunde minutos con horas"], S1,
  v=["200", "120", "20", "12000"], ans="10*5*1.6*1000/400")
Q(PRIS, "07", "B", RE, r"El cuerpo de la figura está formado por cubos de $2$ cm de arista. ¿Cuál es su volumen?"
  + fig(PRIS, f_escalera()), ["$6$ cm$^3$", "$24$ cm$^3$", "$96$ cm$^3$", "$48$ cm$^3$"], 3,
  ["cuenta los cubos", "usa $4$ cm$^3$ por cubo", "usa el doble de cubos", ""], S1, v=["6", "24", "96", "48"], ans="6*2**3")
Q(PRIS, "06", "M", RP, r"El área lateral de un cilindro es $60\pi$ cm$^2$ y su altura $h$ mide $6$ cm. ¿Cuál es su volumen?"
  + fig(PRIS, f_cilindro_rh()), [r"$60\pi$ cm$^3$", r"$150\pi$ cm$^3$", r"$300\pi$ cm$^3$", r"$90\pi$ cm$^3$"], 1,
  ["repite el área lateral", "", "usa el diámetro como radio", "multiplica radio, altura y $3\\pi$"], S1,
  v=["60*pi", "150*pi", "300*pi", "90*pi"], ans="pi*5**2*6")
Q(PRIS, "06", "A", RP, r"En un cilindro, la altura mide lo mismo que el diámetro de la base. Si su volumen es $54\pi$ cm$^3$, "
  r"¿cuál es su área total?", [r"$54\pi$ cm$^2$", r"$36\pi$ cm$^2$", r"$27\pi$ cm$^2$", r"$72\pi$ cm$^2$"], 0,
  ["", "da solo el área lateral", "suma el área de una base y la mitad de la lateral", "usa el diámetro como radio en las bases"], S1,
  v=["54*pi", "36*pi", "27*pi", "72*pi"], ans="2*pi*9+2*pi*3*6")
Q(PRIS, "06", "A", RP, r"Un rectángulo de $4$ cm por $6$ cm se hace girar primero en torno a su lado de $6$ cm y luego en torno "
  r"a su lado de $4$ cm. ¿Cuál es la diferencia entre los volúmenes de los cilindros generados?" + fig(PRIS, f_rect_eje()),
  [r"$24\pi$ cm$^3$", "$0$ cm$^3$", r"$48\pi$ cm$^3$", r"$240\pi$ cm$^3$"], 2,
  ["resta los radios por $12\\pi$", "cree que los cilindros tienen igual volumen", "", "suma los volúmenes"], S1,
  v=["24*pi", "0", "48*pi", "240*pi"], ans="pi*36*4-pi*16*6")
Q(PRIS, "06", "M", AR, r"Si el radio de un cilindro se duplica y su altura se reduce a la mitad, entonces su volumen:",
  ["No cambia.", "Se cuadruplica.", "Se reduce a la mitad.", "Se duplica."], 3,
  ["cree que los cambios se compensan", "olvida reducir la altura", "aplica la mitad dos veces", ""], S1,
  v=["1", "4", "0.5", "2"], ans="2**2*0.5")
Q(PRIS, "08", "M", MO, PI + r"Un vaso cilíndrico de $4$ cm de radio contiene agua hasta una altura de $5$ cm. Al sumergir "
  r"completamente una piedra, el nivel del agua sube hasta los $7$ cm. ¿Cuál es el volumen de la piedra?" + fig(PRIS, f_vaso()),
  ["$50{,}24$ cm$^3$", "$100{,}48$ cm$^3$", "$351{,}68$ cm$^3$", "$32$ cm$^3$"], 1,
  ["usa la mitad de la subida", "", "calcula el volumen de agua final", "olvida multiplicar por $\\pi$"], S1,
  v=["50.24", "100.48", "351.68", "32"], ans="3.14*16*2")
Q(PRIS, "07", "M", RP, r"Un cilindro está inscrito en un cubo de $10$ cm de arista, de modo que sus bases están sobre dos caras "
  r"opuestas del cubo. ¿Cuál es el volumen del espacio del cubo que no ocupa el cilindro?" + fig(PRIS, f_cilindro_en_cubo()),
  [r"$(1.000-250\pi)$ cm$^3$", r"$(1.000-100\pi)$ cm$^3$", r"$(1.000-500\pi)$ cm$^3$", r"$250\pi$ cm$^3$"], 0,
  ["", "olvida multiplicar por la altura", "usa el diámetro en el área de la base mal", "da el volumen del cilindro"], S1,
  v=["1000-250*pi", "1000-100*pi", "1000-500*pi", "250*pi"], ans="1000-pi*25*10")
Q(PRIS, "08", "M", MO, PI + r"Un rodillo de pintura tiene forma de cilindro de $5$ cm de radio y $20$ cm de largo. ¿Cuántos "
  r"cm$^2$ de pared pinta el rodillo al dar $10$ vueltas completas?",
  ["$628$ cm$^2$", "$3.140$ cm$^2$", "$6.280$ cm$^2$", "$15.700$ cm$^2$"], 2,
  ["calcula una sola vuelta", "usa $\\pi r^2$ en vez del área lateral", "", "usa el área del círculo por el largo"], S1,
  v=["628", "3140", "6280", "15700"], ans="2*3.14*5*20*10")
Q(PRIS, "08", "M", MO, PI + r"Un estanque cilíndrico tiene $1{,}2$ m de diámetro y $1$ m de altura. ¿Cuántos litros de agua "
  r"puede contener?", ["$4.521{,}6$ L", "$376{,}8$ L", "$113{,}04$ L", "$1.130{,}4$ L"], 3,
  ["usa el diámetro como radio", "usa $2\\pi r h$", "convierte mal los m$^3$ a litros", ""], S1,
  v=["4521.6", "376.8", "113.04", "1130.4"], ans="3.14*0.36*1*1000")
Q(CONO, "05", "M", RP, r"Un cono tiene $6$ cm de radio y $10$ cm de generatriz. ¿Cuál es su volumen?" + fig(CONO, f_cono_rgh()),
  [r"$96\pi$ cm$^3$", r"$120\pi$ cm$^3$", r"$288\pi$ cm$^3$", r"$60\pi$ cm$^3$"], 0,
  ["", "usa la generatriz como altura", "olvida dividir por $3$", "da el área lateral"], S1,
  v=["96*pi", "120*pi", "288*pi", "60*pi"], ans="pi*36*8/3")
Q(CONO, "05", "A", RP, r"El área lateral de un cono es $65\pi$ cm$^2$ y el radio de su base mide $5$ cm. ¿Cuál es su volumen?",
  [r"$325\pi$ cm$^3$", r"$100\pi$ cm$^3$", r"$65\pi$ cm$^3$", r"$300\pi$ cm$^3$"], 1,
  ["multiplica el área lateral por el radio", "", "repite el área lateral", "olvida dividir por $3$"], S1,
  v=["325*pi", "100*pi", "65*pi", "300*pi"], ans="pi*25*12/3")
Q(CONO, "04", "A", RP, r"La superficie lateral de un cono, al desarrollarla en el plano, es un sector circular de $9$ cm de "
  r"radio y $120^\circ$. ¿Cuál es el área total del cono?" + fig(CONO, f_sector()),
  [r"$27\pi$ cm$^2$", r"$81\pi$ cm$^2$", r"$36\pi$ cm$^2$", r"$45\pi$ cm$^2$"], 2,
  ["da solo el área lateral", "usa el círculo completo de radio $9$", "", "suma una base de radio $\\sqrt{18}$"], S1,
  v=["27*pi", "81*pi", "36*pi", "45*pi"], ans="pi*3*9+pi*9")
Q(CONO, "05", "M", AR, r"Un cono y un cilindro tienen bases de igual radio y el mismo volumen. Si la altura del cilindro es "
  r"$4$ cm, ¿cuál es la altura del cono?", [r"$\dfrac{4}{3}$ cm", "$4$ cm", "$8$ cm", "$12$ cm"], 3,
  ["divide por $3$ en vez de multiplicar", "cree que las alturas son iguales", "multiplica por $2$", ""], S1,
  v=["4/3", "4", "8", "12"], ans="3*4")
Q(CONO, "04", "M", RP, r"Un triángulo rectángulo de catetos $5$ cm y $12$ cm gira en torno al cateto de $12$ cm. ¿Cuál es el "
  r"área total del cono generado?" + fig(CONO, f_triangulo_eje()),
  [r"$90\pi$ cm$^2$", r"$65\pi$ cm$^2$", r"$156\pi$ cm$^2$", r"$100\pi$ cm$^2$"], 0,
  ["", "olvida la base", "gira en torno al otro cateto", "usa la altura como generatriz"], S1,
  v=["90*pi", "65*pi", "156*pi", "100*pi"], ans="pi*25+pi*5*13")
Q(CONO, "06", "M", MO, r"Un cono de $3$ cm de radio y $8$ cm de altura está completamente lleno de agua. Si se vacía en un "
  r"vaso cilíndrico de $3$ cm de radio, ¿hasta qué altura llega el agua en el vaso?" + fig(CONO, f_cono_a_cilindro()),
  ["$8$ cm", r"$\dfrac{8}{3}$ cm", "$24$ cm", "$3$ cm"], 1,
  ["cree que llega a la misma altura", "", "multiplica por $3$", "toma el radio"], S1,
  v=["8", "8/3", "24", "3"], ans="(pi*9*8/3)/(pi*9)")
Q(CONO, "06", "M", MO, r"Un silo está formado por un cilindro de $2$ m de radio y $5$ m de altura, coronado por un techo cónico "
  r"de $2$ m de radio y $3$ m de altura. ¿Cuál es el volumen total del silo?" + fig(CONO, f_silo()),
  [r"$32\pi$ m$^3$", r"$20\pi$ m$^3$", r"$24\pi$ m$^3$", r"$28\pi$ m$^3$"], 2,
  ["no divide por $3$ el cono", "olvida el techo", "", "suma la altura total en el cilindro mal"], S1,
  v=["32*pi", "20*pi", "24*pi", "28*pi"], ans="pi*4*5+pi*4*3/3")
Q(PRIS, "07", "M", RP, r"Un tubo de cemento tiene forma de cilindro hueco, de $5$ dm de radio exterior, $4$ dm de radio interior "
  r"y $20$ dm de largo. ¿Cuál es el volumen de cemento del tubo?" + fig(PRIS, f_tubo()),
  [r"$20\pi$ dm$^3$", r"$320\pi$ dm$^3$", r"$500\pi$ dm$^3$", r"$180\pi$ dm$^3$"], 3,
  ["resta los radios antes de elevar", "da el volumen del hueco", "da el volumen exterior", ""], S1,
  v=["20*pi", "320*pi", "500*pi", "180*pi"], ans="pi*(25-16)*20")
Q(CONO, "06", "A", RP, r"Un cohete de juguete está formado por un cilindro de $3$ cm de radio y $10$ cm de altura, y un cono de "
  r"$3$ cm de radio y $4$ cm de altura apoyado sobre la base superior del cilindro. ¿Cuál es el área total exterior del "
  r"cohete?" + fig(CONO, f_cohete()), [r"$84\pi$ cm$^2$", r"$93\pi$ cm$^2$", r"$78\pi$ cm$^2$", r"$75\pi$ cm$^2$"], 0,
  ["", "cuenta también la base de unión", "usa la altura del cono como generatriz", "olvida la base inferior"], S1,
  v=["84*pi", "93*pi", "78*pi", "75*pi"], ans="2*pi*3*10+pi*9+pi*3*5")
Q(CONO, "06", "A", MO, PI + r"Se derrite un cubo de cera de $10$ cm de arista para fabricar velas con forma de cono de $3$ cm "
  r"de radio y $5$ cm de altura. ¿Cuántas velas completas se pueden fabricar como máximo?",
  ["$22$ velas", "$21$ velas", "$63$ velas", "$7$ velas"], 1,
  ["redondea hacia arriba", "", "olvida dividir por $3$ el volumen del cono", "usa cilindros de radio $3$ y altura $15$"], S1,
  v=["22", "21", "63", "7"], ans="math_floor(1000/(3.14*9*5/3))")


# =====================================================================================================================
# Figuras planas
# =====================================================================================================================
def f_jardin(ancho=1, L=12, A=8):
    s = 0.3 if ancho == 1 else 0.27
    T, H = L + 2 * ancho, A + 2 * ancho
    return tz([f"\\filldraw[somb] (0,0) rectangle ({T},{H});",
               f"\\filldraw[fill=verde!15] ({ancho},{ancho}) rectangle ({L + ancho},{A + ancho});",
               f"\\node at ({n(T / 2)},{n(H / 2)}) {{Jardín}};"], s)


def f_cuadrados_medios():
    a = 3.4
    P = dict(A=(0, 0), B=(a, 0), C=(a, a), D=(0, a), E=(a / 2, 0), F=(a, a / 2), G=(a / 2, a), H=(0, a / 2))
    return tz([coord(**P), "\\filldraw[somb] (E) -- (F) -- (G) -- (H) -- cycle;", poligono("ABCD"),
               poligono("EFGH"), vertices(P, 0.3, (a / 2, a / 2))], 0.75)


def f_rect_x():
    return tz([coord(A=(0, 0), B=(4, 0), C=(4, 2.4), D=(0, 2.4)), "\\draw (A) -- (B) -- (C) -- (D) -- cycle;",
               "\\med{A}{B}{$x+4$} \\med{D}{A}{$x$}", recto("B", "A", "D")], 0.8)


def f_triangulo_altura():
    P = dict(A=(0, 0), B=(21, 0), C=(6, 8), D=(6, 0))
    return tz([coord(**P), poligono("ABC"), "\\draw[aux] (C) -- (D);", recto("C", "D", "B"),
               rot("A", P["A"], (9, 3), 1.3), rot("B", P["B"], (9, 3), 1.3), rot("C", P["C"], (9, 3), 1.3),
               "\\node[inner sep=1pt] at (6,-1.1) {$D$};"], 0.24)


def f_rampa():
    P = dict(A=(0, 0), B=(24, 0), C=(24, 10))
    return tz([coord(**P), poligono("ABC"), recto("A", "B", "C")], 0.2)


def f_equilatero_h():
    a = 3.6
    P = dict(A=(0, 0), B=(a, 0), C=(a / 2, a * math.sqrt(3) / 2), H=(a / 2, 0))
    return tz([coord(**P), poligono("ABC"), "\\draw[aux] (C) -- (H);", recto("C", "H", "B"),
               "\\node[inner sep=1pt] at (2.05,1.1) {$h$};"], 0.8)


def f_rombo(d1=4.0, d2=3.0):
    P = dict(A=(0, 0), B=(d1 / 2, -d2 / 2), C=(d1, 0), D=(d1 / 2, d2 / 2), M=(d1 / 2, 0))
    return tz([coord(**P), poligono("ABCD"), "\\draw[aux] (A) -- (C) (B) -- (D);", recto("C", "M", "D")], 0.8)


def f_paralelogramo():
    h, a = 4, 12
    x = h / math.tan(math.radians(30))
    P = dict(A=(0, 0), B=(a, 0), C=(a + x, h), D=(x, h), H=(x, 0))
    return tz([coord(**P), poligono("ABCD"), "\\draw[aux] (D) -- (H);", recto("D", "H", "B"),
               angulo("B", "A", "D", P, r"\alpha", radio="8mm"), vertices({k: P[k] for k in "ABCD"}, 1.1)], 0.26)


def f_trapecio_rect():
    P = dict(A=(0, 0), B=(15, 0), C=(9, 8), D=(0, 8))
    return tz([coord(**P), poligono("ABCD"), recto("B", "A", "D"), recto("A", "D", "C"), vertices(P, 1.2)], 0.24)


def f_trapecio_iso(B=22, b=10, h=8, letra=True):
    s = (B - b) / 2
    P = dict(A=(0, 0), B=(B, 0), C=(B - s, h), D=(s, h), H=(s, 0))
    out = [coord(**P), poligono("ABCD"), "\\draw[aux] (D) -- (H);", recto("D", "H", "B")]
    if letra:
        out.append(f"\\node[inner sep=1pt] at ({n(s + 0.9)},{n(h / 2)}) {{$h$}};")
    return tz(out, 5.0 / B)


def f_poligono_regular(k, apotema=False, con_tri=False, R=1.6):
    a0 = 90 - 180 / k if k % 2 == 0 else 90
    pts = [polar(a0 + 360 * i / k, R) for i in range(k)]
    out = ["\\draw " + " -- ".join(pt(p) for p in pts) + " -- cycle;", "\\fill (0,0) circle (1.2pt);"]
    if apotema:
        m = ((pts[0][0] + pts[1][0]) / 2, (pts[0][1] + pts[1][1]) / 2)
        out.append(f"\\draw[aux] (0,0) -- {pt(m)};")
        q = polar(math.degrees(math.atan2(m[1], m[0])) + 14, R * 0.55)
        out.append(f"\\node[inner sep=1pt] at {pt(q)} {{$a$}};")
    if con_tri:
        out.insert(0, "\\fill[somb] " + " -- ".join(pt(pts[i]) for i in (0, 2, 4)) + " -- cycle;")
        out.append("\\draw " + " -- ".join(pt(pts[i]) for i in (0, 2, 4)) + " -- cycle;")
    return tz(out, 0.85)


def f_circulo_en_cuadrado():
    return tz(["\\draw (0,0) rectangle (3.2,3.2);", "\\filldraw[somb] (1.6,1.6) circle (1.6);", "\\draw (1.6,1.6) circle (1.6);"], 0.8)


def f_sector_aspersor(ang=135, R=1.9):
    return tz([f"\\filldraw[somb] (0,0) -- ({R},0) arc (0:{ang}:{R}) -- cycle;", f"\\draw (0,0) -- ({R},0) arc (0:{ang}:{R}) -- cycle;",
               f"\\draw[thin] (0.45,0) arc (0:{ang}:0.45);", "\\fill (0,0) circle (1.3pt);"], 0.85)


def f_pendulo():
    R = 2.6
    return tz(["\\draw[very thick] (-1,0) -- (1,0);", f"\\draw (0,0) -- (-120:{R}) (0,0) -- (-60:{R});",
               f"\\draw[aux] (0,0) -- (0,-{R});", f"\\fill (-120:{R}) circle (2.5pt) (-60:{R}) circle (2.5pt);",
               f"\\draw[rojo, thick] (-120:{R}) arc (-120:-60:{R});", "\\draw[thin] (-120:0.55) arc (-120:-60:0.55);"], 0.75)


def f_corona(R=1.7, r=1.0):
    return tz([f"\\filldraw[somb, even odd rule] (0,0) circle ({R}) (0,0) circle ({r});",
               f"\\draw (0,0) circle ({R}) (0,0) circle ({r});", "\\fill (0,0) circle (1.2pt);"], 0.8)


def f_ventana():
    return tz(["\\draw[line width=1.2pt] (0,0) -- (120,0) -- (120,150) arc (0:180:60) -- cycle;",
               "\\draw[aux] (0,150) -- (120,150);"], 0.017)


def f_cancha():
    return tz(["\\draw (0,0) -- (100,0) arc (-90:90:30) -- (0,60) arc (90:270:30) -- cycle;",
               "\\draw[aux] (0,0) -- (0,60) (100,0) -- (100,60);"], 0.022)


def f_cuartos(a=10, r=5):
    return tz([f"\\fill[somb] (0,0) rectangle ({a},{a});",
               f"\\fill[white] (0,0) -- ({r},0) arc (0:90:{r}) -- cycle;",
               f"\\fill[white] ({a},0) -- ({a},{r}) arc (90:180:{r}) -- cycle;",
               f"\\fill[white] ({a},{a}) -- ({a - r},{a}) arc (180:270:{r}) -- cycle;",
               f"\\fill[white] (0,{a}) -- (0,{a - r}) arc (270:360:{r}) -- cycle;",
               f"\\draw (0,0) rectangle ({a},{a});",
               f"\\draw ({r},0) arc (0:90:{r}) ({a},{r}) arc (90:180:{r}) ({a - r},{a}) arc (180:270:{r}) (0,{a - r}) arc (270:360:{r});"], 0.3)


def f_rect_triangulo():
    P = dict(A=(0, 0), B=(16, 0), C=(16, 10), D=(0, 10), E=(8, 10), F=(16, 5))
    return tz([coord(**P), "\\filldraw[somb] (A) -- (F) -- (E) -- cycle;", poligono("ABCD"), poligono("AFE"),
               vertices(P, 1.25, (8, 5))], 0.25)


def f_plano_cuad(pts, lims):
    xmin, xmax, ymin, ymax = lims
    nombres = "ABCD"
    c = centro(*pts)
    out = [f"\\plano{{{xmin}}}{{{xmax}}}{{{ymin}}}{{{ymax}}}",
           "\\filldraw[fill=azul!12, line width=0.8pt] " + " -- ".join(pt(p) for p in pts) + " -- cycle;"]
    for k, p in zip(nombres, pts):
        out.append(punto(p))
        out.append(rot(k, p, c, 0.55))
    return tz(out, 0.4)


def centro(*ps):
    return (sum(p[0] for p in ps) / len(ps), sum(p[1] for p in ps) / len(ps))


def f_cuadrado_p():
    P = dict(A=(0, 0), B=(12, 0), C=(12, 12), D=(0, 12), P=(4.5, 0))
    return tz([coord(**P), "\\filldraw[somb] (P) -- (C) -- (D) -- cycle;", poligono("ABCD"), poligono("PCD"),
               vertices({k: P[k] for k in "ABCD"}, 1.3, (6, 6)), "\\node[inner sep=1pt] at (4.5,-1.2) {$P$};"], 0.25)


def f_abanico():
    R = 2.2
    out = [f"\\draw (0,0) -- (15:{R}) arc (15:165:{R}) -- cycle;"]
    for a in range(35, 160, 20):
        out.append(f"\\draw[gray!60] (0,0) -- ({a}:{R});")
    out += ["\\draw[thin] (15:0.45) arc (15:165:0.45);", "\\fill (0,0) circle (1.3pt);"]
    return tz(out, 0.85)


def f_muro():
    return tz(["\\filldraw[fill=naranjo!15] (0,0) rectangle (6,3);", "\\filldraw[fill=white] (1,0) rectangle (1.9,2);",
               "\\filldraw[fill=white] (4.2,1.8) circle (0.5);"], 0.75)


def f_piso():
    out = ["\\fill[azul!8] (0,0) rectangle (4.2,3.6);"]
    out += [f"\\draw[gray!50] ({n(0.3 * i)},0) -- ({n(0.3 * i)},3.6);" for i in range(1, 14)]
    out += [f"\\draw[gray!50] (0,{n(0.3 * j)}) -- (4.2,{n(0.3 * j)});" for j in range(1, 12)]
    out.append("\\draw (0,0) rectangle (4.2,3.6);")
    return tz(out, 0.75)


# =====================================================================================================================
# 2) Área y perímetro de figuras planas, nivel medio (3° medio)
# =====================================================================================================================
Q(AREA, "08", "B", MO, r"Un jardín rectangular de $12$ m de largo y $8$ m de ancho está rodeado por un camino de baldosas de "
  r"$1$ m de ancho, como muestra la figura. ¿Cuál es el área del camino?" + fig(AREA, f_jardin()),
  ["$44$ m$^2$", "$40$ m$^2$", "$48$ m$^2$", "$140$ m$^2$"], 0,
  ["", "suma el perímetro del jardín por $1$", "cuenta las esquinas dos veces", "da el área total"], S2,
  v=["44", "40", "48", "140"], ans="14*10-12*8")
Q(AREA, "04", "M", RP, r"El cuadrado $ABCD$ tiene un perímetro de $48$ cm. Al unir los puntos medios de sus lados se forma el "
  r"cuadrado $EFGH$. ¿Cuál es el área del cuadrado $EFGH$?" + fig(AREA, f_cuadrados_medios()),
  ["$36$ cm$^2$", "$48$ cm$^2$", "$72$ cm$^2$", "$144$ cm$^2$"], 2,
  ["toma un cuarto del área", "confunde área con perímetro", "", "da el área de $ABCD$"], S2,
  v=["36", "48", "72", "144"], ans="(48/4)**2/2")
Q(AREA, "09", "B", MO, r"El largo de un rectángulo excede a su ancho en $4$ cm. Si su perímetro es $40$ cm, ¿cuál es su área?"
  + fig(AREA, f_rect_x()), ["$96$ cm$^2$", "$100$ cm$^2$", "$112$ cm$^2$", "$120$ cm$^2$"], 0,
  ["", "supone un cuadrado de lado $10$", "se equivoca al despejar el ancho", "multiplica $10\\cdot 12$"], S2,
  v=["96", "100", "112", "120"], ans="8*12")
Q(PIT, "06", "M", RP, r"En el triángulo $ABC$, $\overline{CD}$ es la altura sobre el lado $\overline{AB}$. Se sabe que "
  r"$AD=6$ cm, $DB=15$ cm y $CD=8$ cm. ¿Cuál es el perímetro del triángulo $ABC$?" + fig(PIT, f_triangulo_altura()),
  ["$38$ cm", "$44$ cm", "$48$ cm", "$84$ cm"], 2,
  ["olvida el lado $\\overline{AB}$", "usa $CD$ como un lado", "", "calcula el área"], S2,
  v=["38", "44", "48", "84"], ans="10+17+21")
Q(PIT, "06", "B", RP, r"La cara lateral de una rampa tiene forma de triángulo rectángulo. Su base horizontal mide $24$ dm y la "
  r"superficie inclinada mide $26$ dm. ¿Cuál es el área de la cara lateral?" + fig(PIT, f_rampa()),
  ["$60$ dm$^2$", "$120$ dm$^2$", "$130$ dm$^2$", "$312$ dm$^2$"], 1,
  ["divide dos veces por $2$", "", "usa la hipotenusa como altura y $10$ como base", "multiplica $24\\cdot26$ y divide por $2$"], S2,
  v=["60", "120", "130", "312"], ans="24*10/2")
Q(AREA, "05", "M", RP, r"La altura $h$ de un triángulo equilátero mide $6\sqrt{3}$ cm. ¿Cuál es su área?" + fig(AREA, f_equilatero_h()),
  [r"$12\sqrt{3}$ cm$^2$", r"$18\sqrt{3}$ cm$^2$", r"$24\sqrt{3}$ cm$^2$", r"$36\sqrt{3}$ cm$^2$"], 3,
  ["usa la altura como lado y divide por $3$", "usa la altura como lado", "se equivoca al operar", ""], S2,
  v=["12*sqrt(3)", "18*sqrt(3)", "24*sqrt(3)", "36*sqrt(3)"], ans="12*6*sqrt(3)/2")
Q(PIT, "06", "M", RP, r"Un rombo tiene un perímetro de $40$ cm y su diagonal menor mide $12$ cm. ¿Cuál es su área?" + fig(PIT, f_rombo()),
  ["$80$ cm$^2$", "$96$ cm$^2$", "$120$ cm$^2$", "$192$ cm$^2$"], 1,
  ["usa el lado como diagonal mayor", "", "multiplica lado por diagonal", "olvida dividir por $2$"], S2,
  v=["80", "96", "120", "192"], ans="12*16/2")
Q(AREA, "04", "M", RP, r"En el paralelogramo $ABCD$, $AB=12$ cm, $AD=8$ cm y $\alpha=30^\circ$. ¿Cuál es su área? "
  r"\textit{(Recuerda: en un triángulo rectángulo, el cateto opuesto a un ángulo de $30^\circ$ mide la mitad de la "
  r"hipotenusa.)}" + fig(AREA, f_paralelogramo()), ["$48$ cm$^2$", r"$48\sqrt{3}$ cm$^2$", "$96$ cm$^2$", r"$96\sqrt{3}$ cm$^2$"], 0,
  ["", "usa el otro cateto como altura", "multiplica los lados", "multiplica los lados por $\\sqrt{3}$"], S2,
  v=["48", "48*sqrt(3)", "96", "96*sqrt(3)"], ans="12*8/2")
Q(PIT, "06", "M", RP, r"El trapecio $ABCD$ es rectángulo en $A$ y en $D$. Sus bases miden $AB=15$ cm y $DC=9$ cm, y el lado "
  r"oblicuo mide $BC=10$ cm. ¿Cuál es su perímetro?" + fig(PIT, f_trapecio_rect()), ["$34$ cm", "$38$ cm", "$40$ cm", "$42$ cm"], 3,
  ["olvida la altura", "usa $6$ como altura", "usa $6$ y suma mal", ""], S2, v=["34", "38", "40", "42"], ans="15+9+10+8")
Q(PIT, "06", "M", RP, r"Un trapecio isósceles tiene bases de $22$ cm y $10$ cm, y un perímetro de $52$ cm. ¿Cuál es su área?"
  + fig(PIT, f_trapecio_iso()), ["$80$ cm$^2$", "$96$ cm$^2$", "$120$ cm$^2$", "$128$ cm$^2$"], 3,
  ["usa la base menor por la altura", "usa $6$ como altura", "usa el lado oblicuo como altura", ""], S2,
  v=["80", "96", "120", "128"], ans="(22+10)/2*8")
Q(AREA, "07", "M", RP, r"Una baldosa tiene forma de hexágono regular y su perímetro es $36$ cm. ¿Cuál es el área de la baldosa?"
  + fig(AREA, f_poligono_regular(6)), [r"$9\sqrt{3}$ cm$^2$", r"$36\sqrt{3}$ cm$^2$", r"$54\sqrt{3}$ cm$^2$", r"$108\sqrt{3}$ cm$^2$"], 2,
  ["da el área de un triángulo", "usa $4$ triángulos", "", "olvida dividir por $2$"], S2,
  v=["9*sqrt(3)", "36*sqrt(3)", "54*sqrt(3)", "108*sqrt(3)"], ans="6*sqrt(3)/4*36")
Q(AREA, "07", "M", MO, r"Una señal de tránsito «PARE» tiene forma de octágono regular de $30$ cm de lado, y su apotema $a$ "
  r"mide aproximadamente $36{,}2$ cm. ¿Cuál es el área aproximada de la señal?" + fig(AREA, f_poligono_regular(8, apotema=True)),
  ["$1.086$ cm$^2$", "$2.172$ cm$^2$", "$3.258$ cm$^2$", "$4.344$ cm$^2$"], 3,
  ["usa dos lados", "usa cuatro lados", "usa seis lados", ""], S2, v=["1086", "2172", "3258", "4344"], ans="8*30*36.2/2")
Q(CIRC7, "03", "B", MO, PI + r"Un atleta da $5$ vueltas completas a una pista circular y recorre en total $1.570$ m. ¿Cuál es el "
  r"radio de la pista?", ["$25$ m", "$50$ m", "$100$ m", "$157$ m"], 1,
  ["divide por $4\\pi$", "", "da el diámetro", "divide solo por $10$"], S2, v=["25", "50", "100", "157"], ans="1570/5/(2*3.14)")
Q(CIRC7, "04", "B", RP, r"Un círculo está inscrito en un cuadrado cuya área es $100$ cm$^2$. ¿Cuál es el área del círculo?"
  + fig(CIRC7, f_circulo_en_cuadrado()), [r"$25\pi$ cm$^2$", r"$50\pi$ cm$^2$", r"$75\pi$ cm$^2$", r"$100\pi$ cm$^2$"], 0,
  ["", "usa la mitad del área", "usa tres cuartos", "usa el lado como radio"], S2,
  v=["25*pi", "50*pi", "75*pi", "100*pi"], ans="pi*25")
Q(CIRC7, "05", "B", MO, r"Un aspersor gira $135^\circ$ y su chorro alcanza $8$ m de distancia, regando una zona con forma de "
  r"sector circular. ¿Cuál es el área regada?" + fig(CIRC7, f_sector_aspersor()),
  [r"$24\pi$ m$^2$", r"$32\pi$ m$^2$", r"$48\pi$ m$^2$", r"$64\pi$ m$^2$"], 0,
  ["", "usa la mitad del círculo", "usa tres cuartos", "da el círculo completo"], S2,
  v=["24*pi", "32*pi", "48*pi", "64*pi"], ans="pi*64*135/360")
Q(CIRC7, "05", "M", MO, r"Un péndulo de $60$ cm de largo oscila de un extremo al otro, barriendo un ángulo de $60^\circ$. ¿Cuál es "
  r"la longitud del arco que recorre su extremo?" + fig(CIRC7, f_pendulo()),
  [r"$5\pi$ cm", r"$10\pi$ cm", r"$20\pi$ cm", r"$60\pi$ cm"], 2,
  ["usa un cuarto del arco", "usa el radio en vez del diámetro", "", "usa el ángulo como longitud"], S2,
  v=["5*pi", "10*pi", "20*pi", "60*pi"], ans="2*pi*60*60/360")
Q(CIRC7, "06", "M", RP, r"Una golilla metálica tiene forma de corona circular. Su diámetro exterior mide $10$ mm y su diámetro "
  r"interior mide $6$ mm. ¿Cuál es el área de la golilla?" + fig(CIRC7, f_corona()),
  [r"$2\pi$ mm$^2$", r"$4\pi$ mm$^2$", r"$8\pi$ mm$^2$", r"$16\pi$ mm$^2$"], 3,
  ["resta los radios", "resta los radios y eleva", "resta los diámetros y divide por $2$ mal", ""], S2,
  v=["2*pi", "4*pi", "8*pi", "16*pi"], ans="pi*(25-9)")
Q(CIRC7, "08", "M", MO, r"Una ventana está formada por un rectángulo de $120$ cm de ancho y $150$ cm de alto, coronado por un "
  r"semicírculo cuyo diámetro es el ancho de la ventana. ¿Cuántos cm de marco se necesitan para todo su contorno "
  r"exterior?" + fig(CIRC7, f_ventana()),
  [r"$(300+60\pi)$ cm", r"$(420+60\pi)$ cm", r"$(420+120\pi)$ cm", r"$(540+60\pi)$ cm"], 1,
  ["olvida la base", "", "usa la circunferencia completa", "cuenta el diámetro superior"], S2,
  v=["300+60*pi", "420+60*pi", "420+120*pi", "540+60*pi"], ans="120+2*150+pi*60")
Q(CIRC7, "08", "M", MO, r"Una cancha está formada por un rectángulo de $100$ m por $60$ m y dos semicírculos ubicados en los lados "
  r"de $60$ m. ¿Cuál es el área total de la cancha?" + fig(CIRC7, f_cancha()),
  [r"$(6.000+900\pi)$ m$^2$", r"$(6.000+1.800\pi)$ m$^2$", r"$(6.000+3.600\pi)$ m$^2$", r"$(7.800+900\pi)$ m$^2$"], 0,
  ["", "cuenta dos círculos", "usa $60$ como radio", "suma mal el rectángulo"], S2,
  v=["6000+900*pi", "6000+1800*pi", "6000+3600*pi", "7800+900*pi"], ans="100*60+pi*30**2")
Q(CIRC7, "07", "M", RP, r"En cada vértice de un cuadrado de lado $10$ cm se ha dibujado un cuarto de círculo de radio $5$ cm. "
  r"¿Cuál es el área de la región sombreada?" + fig(CIRC7, f_cuartos()),
  [r"$25\pi$ cm$^2$", r"$(100-5\pi)$ cm$^2$", r"$(100-25\pi)$ cm$^2$", r"$(100-50\pi)$ cm$^2$"], 2,
  ["da el área de los cuartos", "resta el radio por $\\pi$", "", "resta dos círculos"], S2,
  v=["25*pi", "100-5*pi", "100-25*pi", "100-50*pi"], ans="100-pi*25")
Q(AREA, "08", "M", RP, r"En el rectángulo $ABCD$, $AB=16$ cm y $BC=10$ cm. Los puntos $E$ y $F$ son los puntos medios de "
  r"$\overline{CD}$ y $\overline{BC}$, respectivamente. ¿Cuál es el área del triángulo $AFE$?" + fig(AREA, f_rect_triangulo()),
  ["$50$ cm$^2$", "$60$ cm$^2$", "$80$ cm$^2$", "$100$ cm$^2$"], 1,
  ["resta mal un triángulo", "", "toma la mitad del rectángulo", "resta solo un triángulo"], S2,
  v=["50", "60", "80", "100"], ans="160-40-20-40")
Q(ANAL, "03", "M", RE, r"Un terreno tiene forma de cuadrilátero y, en un plano cartesiano con unidades en metros, sus vértices "
  r"son $A(1,1)$, $B(9,1)$, $C(11,7)$ y $D(3,9)$. ¿Cuál es el área del terreno?"
  + fig(ANAL, f_plano_cuad([(1, 1), (9, 1), (11, 7), (3, 9)], (0, 12, 0, 10))),
  ["$58$ m$^2$", "$60$ m$^2$", "$64$ m$^2$", "$80$ m$^2$"], 0,
  ["", "resta solo dos triángulos", "aproxima por un paralelogramo", "da el rectángulo que lo contiene"], S2,
  v=["58", "60", "64", "80"], ans="(1*1-9*1+9*7-11*1+11*9-3*7+3*1-1*9)/2")
Q(AREA, "05", "B", AR, r"El cuadrado $ABCD$ tiene lado $12$ cm y $P$ es un punto cualquiera del lado $\overline{AB}$. ¿Cuál es el "
  r"área del triángulo $PCD$?" + fig(AREA, f_cuadrado_p()), ["$36$ cm$^2$", "$48$ cm$^2$", "$60$ cm$^2$", "$72$ cm$^2$"], 3,
  ["toma un cuarto del cuadrado", "depende de dónde está $P$", "se equivoca al operar", ""], S2,
  v=["36", "48", "60", "72"], ans="12*12/2")
Q(CIRC7, "05", "M", MO, r"Un abanico abierto forma un sector circular de $24$ cm de radio y $150^\circ$ de ángulo del centro. "
  r"¿Cuál es el perímetro del abanico?" + fig(CIRC7, f_abanico()),
  [r"$20\pi$ cm", r"$(48+20\pi)$ cm", r"$(24+40\pi)$ cm", r"$(48+40\pi)$ cm"], 1,
  ["olvida los dos radios", "", "usa un radio y el doble del arco", "usa el doble del arco"], S2,
  v=["20*pi", "48+20*pi", "24+40*pi", "48+40*pi"], ans="48+2*pi*24*150/360")
Q(AREA, "10", "M", MO, r"Un terreno rectangular mide $300$ m de largo y $80$ m de ancho. Si $1$ hectárea equivale a "
  r"$10.000$ m$^2$ y la hectárea se vende a $\$15.000.000$, ¿cuál es el precio del terreno?",
  [r"$\$3.600.000$", r"$\$24.000.000$", r"$\$36.000.000$", r"$\$360.000.000$"], 2,
  ["divide de más por $10$", "usa el área en miles como hectáreas", "", "olvida pasar a hectáreas"], S2,
  v=["3600000", "24000000", "36000000", "360000000"], ans="300*80/10000*15000000")
Q(AREA, "10", "A", MO, PI + r"Se pintará con dos manos un muro de $6$ m de largo y $3$ m de alto, que tiene una puerta de "
  r"$0{,}9$ m por $2$ m y una ventana circular de $1$ m de diámetro. Si $1$ L de pintura cubre $5$ m$^2$ y la pintura se "
  r"vende en tarros de $1$ L, ¿cuántos tarros se deben comprar como mínimo?" + fig(AREA, f_muro()),
  ["$4$", "$6$", "$7$", "$8$"], 2,
  ["pinta una sola mano", "redondea hacia abajo", "", "no descuenta la puerta ni la ventana"], S2,
  v=["4", "6", "7", "8"], ans="math_ceil(2*(18-1.8-3.14*0.25)/5)")
Q(AREA, "10", "M", MO, r"El piso de una sala de $4{,}2$ m por $3{,}6$ m se cubrirá con cerámicas cuadradas de $30$ cm de lado, que "
  r"se venden en cajas de $10$ unidades. ¿Cuántas cajas se deben comprar como mínimo?" + fig(AREA, f_piso()),
  ["$16$", "$17$", "$42$", "$168$"], 1,
  ["redondea hacia abajo", "", "cuenta solo las cerámicas de un borde", "da el número de cerámicas"], S2,
  v=["16", "17", "42", "168"], ans="math_ceil(4.2*3.6/0.09/10)")
Q(CIRC7, "08", "M", MO, PI + r"La rueda de una bicicleta tiene $64$ cm de diámetro. ¿Cuántas vueltas completas da "
  r"aproximadamente la rueda al recorrer $2$ km?", ["$498$", "$995$", "$1.990$", "$3.125$"], 1,
  ["usa el doble del diámetro", "", "usa el diámetro como radio al revés", "divide por el diámetro"], S2,
  v=["498", "995", "1990", "3125"], ans="math_floor(200000/(3.14*64))")
Q(HOM, "06", "B", MO, r"En el plano de una casa, dibujado a escala $1:100$, el living es un rectángulo de $5$ cm por $4$ cm. "
  r"¿Cuál es el área real del living?", ["$0{,}02$ m$^2$", "$0{,}2$ m$^2$", "$2$ m$^2$", "$20$ m$^2$"], 3,
  ["no aplica la escala", "aplica la escala solo una vez y convierte mal", "aplica la escala solo una vez", ""], S2,
  v=["0.02", "0.2", "2", "20"], ans="5*4")
Q(CIRC7, "08", "A", AR, PI + r"Con un alambre de $62{,}8$ cm se puede formar una circunferencia o un "
  r"cuadrado. ¿Cuántos cm$^2$ más encierra la circunferencia que el cuadrado?",
  ["$0$ cm$^2$", "$31{,}4$ cm$^2$", "$67{,}51$ cm$^2$", "$246{,}49$ cm$^2$"], 2,
  ["cree que encierran igual área", "resta mal", "", "da el área del cuadrado"], S2,
  v=["0", "31.4", "67.51", "246.49"], ans="round(3.14*100-15.7**2, 2)")


# =====================================================================================================================
# 3) Área y perímetro de figuras planas, nivel medio-alto (3° medio)
# =====================================================================================================================
def f_rect_diag():
    P = dict(A=(0, 0), B=(4, 0), C=(4, 1.7), D=(0, 1.7))
    return tz([coord(**P), poligono("ABCD"), "\\draw[aux] (A) -- (C);", vertices(P, 0.32, (2, 0.85))], 0.85)


def f_rombo_lado():
    P = dict(A=(0, 0), B=(2.4, -1.0), C=(4.8, 0), D=(2.4, 1.0), M=(2.4, 0))
    return tz([coord(**P), poligono("ABCD"), "\\draw[aux] (A) -- (C) (B) -- (D);", recto("C", "M", "D")], 0.8)


def f_trapecio_60():
    h = 3 * math.sqrt(3)
    P = dict(A=(0, 0), B=(14, 0), C=(11, h), D=(3, h), H=(3, 0))
    return tz([coord(**P), poligono("ABCD"), "\\draw[aux] (D) -- (H);", recto("D", "H", "B"),
               angulo("B", "A", "D", P, r"\alpha", radio="5mm"), angulo("C", "B", "A", P, r"\alpha", radio="5mm")], 0.32)


def f_terreno_trapecio():
    P = dict(A=(0, 0), B=(40, 0), C=(25, 20), D=(0, 20))
    return tz([coord(**P), "\\filldraw[fill=verde!12] (A) -- (B) -- (C) -- (D) -- cycle;", recto("B", "A", "D"),
               recto("A", "D", "C")], 0.09)


def f_cuadrado_aef():
    P = dict(A=(0, 0), B=(10, 0), C=(10, 10), D=(0, 10), E=(10, 4), F=(6, 10))
    return tz([coord(**P), "\\filldraw[somb] (A) -- (E) -- (F) -- cycle;", poligono("ABCD"), poligono("AEF"),
               vertices(P, 1.0, (5, 5))], 0.3)


def f_rect_p():
    P = dict(A=(0, 0), B=(12, 0), C=(12, 8), D=(0, 8), P=(4.5, 3.2))
    return tz([coord(**P), "\\fill[somb] (A) -- (B) -- (P) -- cycle; \\fill[somb] (C) -- (D) -- (P) -- cycle;",
               poligono("ABCD"), "\\draw (A) -- (P) -- (B) (D) -- (P) -- (C);", "\\fill (P) circle (4pt);",
               vertices({k: P[k] for k in "ABCD"}, 1.1, (6, 4)), "\\node[inner sep=1pt] at (3.2,3.2) {$P$};"], 0.3)


def f_l_forma():
    return tz(["\\draw (0,0) -- (4.2,0) -- (4.2,1.7) -- (3,1.7) -- (3,2.9) -- (0,2.9) -- cycle;",
               "\\draw[aux] (3,1.7) rectangle (4.2,2.9);", "\\node at (3.6,2.3) {$x$};",
               "\\coordinate (A) at (0,0); \\coordinate (B) at (4.2,0); \\coordinate (D) at (0,2.9);",
               "\\med{A}{B}{$2x+1$} \\med{D}{A}{$x+3$}"], 0.8)


def f_muro_malla():
    return tz(["\\fill[pattern=north east lines] (-0.3,2) rectangle (4.3,2.3);", "\\draw[very thick] (-0.3,2) -- (4.3,2);",
               "\\filldraw[fill=verde!12] (0,2) -- (0,0) -- (4,0) -- (4,2);", "\\node at (2,2.62) {\\scriptsize Muro};",
               "\\coordinate (A) at (0,0); \\coordinate (B) at (4,0); \\coordinate (C) at (4,2); \\coordinate (D) at (0,2);",
               "\\med{D}{A}{$x$} \\med{B}{C}{$x$}"], 0.8)


def f_cuerda_triangulo():
    R = 1.8
    a = math.degrees(math.asin(12 / 13))
    A, B = polar(270 - a, R), polar(270 + a, R)
    P = dict(O=(0, 0), A=A, B=B, M=(0, A[1]))
    return tz([coord(**P), f"\\draw (O) circle ({R});", "\\filldraw[somb] (O) -- (A) -- (B) -- cycle;", poligono("OAB"),
               "\\draw[aux] (O) -- (M);", recto("O", "M", "B"), "\\fill (O) circle (1.3pt);",
               "\\node[inner sep=1pt] at (0,0.3) {$O$};", rot("A", A, (0, 0), 0.3), rot("B", B, (0, 0), 0.3)], 0.85)


def f_equilatero_inscrito():
    R = 1.7
    pts = [polar(90 + 120 * i, R) for i in range(3)]
    return tz([f"\\draw (0,0) circle ({R});", "\\filldraw[somb] " + " -- ".join(pt(p) for p in pts) + " -- cycle;",
               "\\draw " + " -- ".join(pt(p) for p in pts) + " -- cycle;", "\\fill (0,0) circle (1.3pt);",
               f"\\draw[aux] (0,0) -- (0,{R});", "\\node[inner sep=1pt] at (0.25,0.85) {$r$};"], 0.85)


def f_cuadrado_dos_circ():
    a = 1.2
    return tz([f"\\filldraw[somb, even odd rule] (0,0) circle ({n(a * math.sqrt(2))}) (0,0) circle ({a});",
               f"\\draw (0,0) circle ({n(a * math.sqrt(2))}) (0,0) circle ({a});", f"\\draw (-{a},-{a}) rectangle ({a},{a});"], 0.85)


def f_concentricas():
    R, r = 2.0, 1.2
    x = math.sqrt(R * R - r * r)
    return tz([f"\\filldraw[somb, even odd rule] (0,0) circle ({R}) (0,0) circle ({r});", f"\\draw (0,0) circle ({R}) (0,0) circle ({r});",
               f"\\draw[rojo, thick] (-{n(x)},{r}) -- ({n(x)},{r});", "\\fill (0,0) circle (1.3pt);",
               f"\\draw[aux] (0,0) -- (0,{r}) (0,0) -- ({n(x)},{r});",
               f"\\coordinate (O) at (0,0); \\coordinate (T) at (0,{r}); \\coordinate (X) at ({n(x)},{r});", recto("O", "T", "X")], 0.85)


def f_reloj():
    out = ["\\draw (0,0) circle (1.7);"]
    out += [f"\\draw ({a}:1.5) -- ({a}:1.7);" for a in range(0, 360, 30)]
    out += ["\\fill[somb] (0,0) -- (90:1.4) arc (90:-30:1.4) -- cycle;", "\\draw[very thick] (0,0) -- (90:1.4);",
            "\\draw[very thick, dashed] (0,0) -- (-30:1.4);", "\\draw[-{Latex[length=2mm]}, rojo, thick] (80:1.95) arc (80:-20:1.95);",
            "\\fill (0,0) circle (1.6pt);"]
    return tz(out, 0.85)


def f_poleas():
    r1, r2, d = 0.8, 1.2, 3.4
    a = math.acos((r1 - r2) / d)
    p1, p2 = polar(math.degrees(a), r1), polar(math.degrees(a), r2, (d, 0))
    q1, q2 = polar(-math.degrees(a), r1), polar(-math.degrees(a), r2, (d, 0))
    return tz([f"\\draw (0,0) circle ({r1}) ({d},0) circle ({r2});", f"\\fill (0,0) circle (1.3pt) ({d},0) circle (1.3pt);",
               f"\\draw[thick] {pt(p1)} -- {pt(p2)} {pt(q1)} -- {pt(q2)};"], 0.75)


def f_pista():
    return tz(["\\draw (0,0) -- (3,0) arc (-90:90:1) -- (0,2) arc (90:270:1) -- cycle;",
               "\\draw (0,-0.45) -- (3,-0.45) arc (-90:90:1.45) -- (0,2.45) arc (90:270:1.45) -- cycle;"], 0.65)


def f_semicirculo_tri():
    R = 2.5
    C = (-0.7, 2.4)
    P = dict(A=(-R, 0), B=(R, 0), C=C)
    return tz([coord(**P), f"\\fill[somb] (A) -- (B) arc (0:180:{R}) -- cycle;", "\\fill[white] (A) -- (B) -- (C) -- cycle;",
               f"\\draw (A) -- (B) arc (0:180:{R});", "\\draw (A) -- (C) -- (B);", recto("A", "C", "B"),
               rot("A", P["A"], (0, 0.9), 0.32), rot("B", P["B"], (0, 0.9), 0.32), rot("C", C, (0, 0), 0.4)], 0.65)


def f_hexagono_en_circulo():
    R = 1.7
    pts = [polar(60 * i, R) for i in range(6)]
    poly = " -- ".join(pt(p) for p in pts) + " -- cycle"
    return tz([f"\\filldraw[somb, even odd rule] (0,0) circle ({R}) {poly};", f"\\draw (0,0) circle ({R});",
               f"\\draw {poly};", "\\fill (0,0) circle (1.3pt);"], 0.85)


def f_segmento_cuarto():
    P = dict(O=(0, 0), A=(3, 0), B=(0, 3))
    return tz([coord(**P), "\\fill[somb] (3,0) arc (0:90:3) -- cycle;", "\\draw (O) -- (A) arc (0:90:3) -- cycle;",
               "\\draw (A) -- (B);", recto("A", "O", "B"), "\\node[inner sep=1pt] at (-0.3,-0.3) {$O$};",
               "\\node[inner sep=1pt] at (3,-0.32) {$A$};", "\\node[inner sep=1pt] at (-0.32,3) {$B$};"], 0.75)


def f_lente_cuadrado():
    return tz(["\\fill[somb] (4,0) arc (0:90:4) arc (180:270:4);", "\\draw (0,0) rectangle (4,4);",
               "\\draw (4,0) arc (0:90:4) (0,4) arc (180:270:4);"], 0.6)


def f_dos_circulos():
    return tz(["\\fill[somb] (1,1.732) arc (60:-60:2) arc (240:120:2) -- cycle;", "\\draw (0,0) circle (2) (2,0) circle (2);",
               "\\fill (0,0) circle (1.3pt) (2,0) circle (1.3pt);", "\\draw[aux] (0,0) -- (2,0);"], 0.6)


def f_tres_circulos():
    return tz(["\\fill[somb] (1,0) arc (180:120:1) arc (300:240:1) arc (60:0:1) -- cycle;",
               "\\draw (0,0) circle (1) (2,0) circle (1) (1,1.732) circle (1);", "\\draw[aux] (0,0) -- (2,0) -- (1,1.732) -- cycle;",
               "\\fill (0,0) circle (1.3pt) (2,0) circle (1.3pt) (1,1.732) circle (1.3pt);"], 0.75)


Q(PIT, "06", "A", RP, r"La diagonal de un rectángulo mide $13$ cm y su perímetro es $34$ cm. ¿Cuál es su área?" + fig(PIT, f_rect_diag()),
  ["$30$ cm$^2$", "$60$ cm$^2$", "$65$ cm$^2$", "$120$ cm$^2$"], 1,
  ["divide de más por $2$", "", "multiplica la diagonal por $5$", "da $2ab$ en vez de $ab$"], S3,
  v=["30", "60", "65", "120"], ans="12*5")
Q(AREA, "09", "M", AR, r"El largo de un rectángulo aumenta en un $20\%$ y su ancho disminuye en un $20\%$. ¿Qué ocurre con su área?",
  ["No cambia.", r"Aumenta en un $4\%$.", r"Disminuye en un $4\%$.", r"Disminuye en un $40\%$."], 2,
  ["cree que los cambios se compensan", "invierte el sentido del cambio", "", "suma los porcentajes"], S3,
  v=["1", "1.04", "0.96", "0.6"], ans="1.2*0.8")
Q(PIT, "06", "A", RP, r"Un rombo tiene $120$ cm$^2$ de área y su lado mide $13$ cm. ¿Cuánto mide su diagonal mayor?" + fig(PIT, f_rombo_lado()),
  ["$12$ cm", "$13$ cm", "$20$ cm", "$24$ cm"], 3,
  ["da la mitad de la diagonal mayor", "confunde la diagonal con el lado", "se equivoca al operar", ""], S3,
  v=["12", "13", "20", "24"], ans="2*12")
Q(PIT, "05", "A", RP, r"En un trapecio isósceles, la base menor mide $8$ cm, los lados no paralelos miden $6$ cm y los ángulos "
  r"basales miden $\alpha=60^\circ$. ¿Cuál es su área?" + fig(PIT, f_trapecio_60()),
  ["$33$ cm$^2$", r"$33\sqrt{3}$ cm$^2$", r"$42\sqrt{3}$ cm$^2$", r"$66\sqrt{3}$ cm$^2$"], 1,
  ["olvida $\\sqrt{3}$ en la altura", "", "usa $6$ como proyección", "olvida dividir por $2$"], S3,
  v=["33", "33*sqrt(3)", "42*sqrt(3)", "66*sqrt(3)"], ans="(8+14)/2*3*sqrt(3)")
Q(PIT, "07", "M", MO, r"Un terreno tiene forma de trapecio rectángulo: sus bases miden $40$ m y $25$ m, y su lado oblicuo mide "
  r"$25$ m. Si cercarlo cuesta $\$3.500$ por metro lineal, ¿cuánto cuesta cercar todo el terreno?" + fig(PIT, f_terreno_trapecio()),
  [r"$\$385.000$", r"$\$420.000$", r"$\$455.000$", r"$\$2.275.000$"], 0,
  ["", "usa $30$ m como altura", "usa la altura igual al lado oblicuo", "cerca usando el área"], S3,
  v=["385000", "420000", "455000", "2275000"], ans="(40+25+25+20)*3500")
Q(AREA, "08", "A", RP, r"El cuadrado $ABCD$ tiene lado $10$ cm. El punto $E$ está sobre $\overline{BC}$ con $BE=4$ cm, y el punto "
  r"$F$ está sobre $\overline{CD}$ con $CF=4$ cm. ¿Cuál es el área del triángulo $AEF$?" + fig(AREA, f_cuadrado_aef()),
  ["$30$ cm$^2$", "$34$ cm$^2$", "$38$ cm$^2$", "$50$ cm$^2$"], 2,
  ["resta mal un triángulo", "se equivoca en el triángulo $ECF$", "", "toma la mitad del cuadrado"], S3,
  v=["30", "34", "38", "50"], ans="100-20-12-30")
Q(AREA, "05", "M", AR, r"El rectángulo $ABCD$ mide $12$ cm por $8$ cm y $P$ es un punto cualquiera de su interior. ¿Cuánto suman "
  r"las áreas de los triángulos $ABP$ y $CDP$?" + fig(AREA, f_rect_p()),
  ["$24$ cm$^2$", "$48$ cm$^2$", "$96$ cm$^2$", "No se puede determinar."], 1,
  ["toma un cuarto del rectángulo", "", "da el área del rectángulo", "cree que depende de la posición de $P$"], S3,
  ok=12 * 8 / 2 == 48, manual=True)
Q(ANAL, "03", "A", RE, r"En un plano cartesiano, los vértices de un cuadrilátero son $A(1,3)$, $B(7,1)$, $C(9,7)$ y $D(4,9)$. "
  r"¿Cuál es su área, en unidades cuadradas?" + fig(ANAL, f_plano_cuad([(1, 3), (7, 1), (9, 7), (4, 9)], (0, 10, 0, 10))),
  ["$38$", "$42$", "$48$", "$76$"], 0, ["", "resta mal un triángulo", "aproxima por un rectángulo", "olvida dividir por $2$"], S3,
  v=["38", "42", "48", "76"], ans="(1*1-7*3+7*7-9*1+9*9-4*7+4*3-1*9)/2")
Q(AREA, "07", "A", RP, r"En un hexágono regular de lado $4$ cm se unen tres vértices no consecutivos, formando el triángulo "
  r"sombreado. ¿Cuál es el área de ese triángulo?" + fig(AREA, f_poligono_regular(6, con_tri=True)),
  [r"$6\sqrt{3}$ cm$^2$", r"$8\sqrt{3}$ cm$^2$", r"$12\sqrt{3}$ cm$^2$", r"$24\sqrt{3}$ cm$^2$"], 2,
  ["toma un cuarto del hexágono", "toma un tercio del hexágono", "", "da el área del hexágono"], S3,
  v=["6*sqrt(3)", "8*sqrt(3)", "12*sqrt(3)", "24*sqrt(3)"], ans="6*sqrt(3)/4*16/2")
Q(AREA, "08", "M", RE, r"A un rectángulo de lados $(2x+1)$ cm y $(x+3)$ cm se le recorta, en una esquina, un cuadrado de lado "
  r"$x$ cm. ¿Qué expresión representa el área de la figura que queda?" + fig(AREA, f_l_forma()),
  [r"$(2x^2+7x+3)$ cm$^2$", r"$(3x^2+7x+3)$ cm$^2$", r"$(x^2+4x+3)$ cm$^2$", r"$(x^2+7x+3)$ cm$^2$"], 3,
  ["no resta el cuadrado", "suma el cuadrado", "se equivoca al multiplicar", ""], S3,
  v=["2*x**2+7*x+3", "3*x**2+7*x+3", "x**2+4*x+3", "x**2+7*x+3"], ans="(2*x+1)*(x+3)-x**2")
Q(AREA, "10", "A", MO, r"Un jardín rectangular de $10$ m por $6$ m se rodea con un camino de ancho uniforme $x$. Si el área del "
  r"camino es $80$ m$^2$, ¿cuál es el ancho del camino?" + fig(AREA, f_jardin(2, 10, 6)), ["$2$ m", "$3$ m", "$4$ m", "$5$ m"], 0,
  ["", "se equivoca al resolver la ecuación", "usa $4x$ en vez de $2x$", "divide el área por el largo y suma mal"], S3,
  v=["2", "3", "4", "5"], ans="(-8+sqrt(64+80))/2")
Q(AREA, "10", "A", MO, r"Con $40$ m de malla se cercan tres lados de un terreno rectangular, aprovechando un muro como cuarto lado. "
  r"Si el área cercada es $150$ m$^2$ y el lado paralelo al muro es el más largo, ¿cuánto mide ese lado?" + fig(AREA, f_muro_malla()),
  ["$10$ m", "$15$ m", "$25$ m", "$30$ m"], 3,
  ["da el lado perpendicular de la otra solución", "da el lado perpendicular", "se equivoca al despejar", ""], S3,
  v=["10", "15", "25", "30"], ans="40-2*5")
Q(CIRC7, "04", "M", RP, r"Si el radio de un círculo aumenta en un $50\%$, ¿en qué porcentaje aumenta su área?",
  [r"$125\%$", r"$150\%$", r"$200\%$", r"$225\%$"], 0,
  ["", "suma tres veces el $50\\%$", "duplica el área", "da el área final ($225\\%$ del original), no el aumento"], S3,
  v=["125", "150", "200", "225"], ans="(1.5**2-1)*100")
Q(CIRC3, "05", "M", RP, r"En una circunferencia de centro $O$ y radio $13$ cm se traza una cuerda $\overline{AB}$ de $24$ cm. "
  r"¿Cuál es el área del triángulo $AOB$?" + fig(CIRC3, f_cuerda_triangulo()), ["$60$ cm$^2$", "$78$ cm$^2$", "$120$ cm$^2$", "$156$ cm$^2$"], 0,
  ["", "usa el radio como altura y la mitad de la cuerda", "olvida dividir por $2$", "multiplica radio y cuerda y divide por $2$"], S3,
  v=["60", "78", "120", "156"], ans="24*5/2")
Q(CIRC3, "06", "A", RP, r"Un triángulo equilátero está inscrito en una circunferencia de radio $r=6$ cm. ¿Cuál es el área del "
  r"triángulo? \textit{(Recuerda: el lado de un triángulo equilátero inscrito mide $r\sqrt{3}$.)}" + fig(CIRC3, f_equilatero_inscrito()),
  [r"$9\sqrt{3}$ cm$^2$", r"$12\sqrt{3}$ cm$^2$", r"$18\sqrt{3}$ cm$^2$", r"$27\sqrt{3}$ cm$^2$"], 3,
  ["usa el radio como lado", "se equivoca al operar", "usa la mitad del lado", ""], S3,
  v=["9*sqrt(3)", "12*sqrt(3)", "18*sqrt(3)", "27*sqrt(3)"], ans="sqrt(3)/4*108")
Q(CIRC3, "06", "A", RP, r"Un cuadrado de lado $6$ cm tiene una circunferencia inscrita y otra circunscrita. ¿Cuál es el área de la "
  r"corona circular comprendida entre ambas circunferencias?" + fig(CIRC3, f_cuadrado_dos_circ()),
  [r"$3\pi$ cm$^2$", r"$9\pi$ cm$^2$", r"$18\pi$ cm$^2$", r"$27\pi$ cm$^2$"], 1,
  ["resta los radios al cuadrado mal", "", "da el círculo mayor", "suma los círculos"], S3,
  v=["3*pi", "9*pi", "18*pi", "27*pi"], ans="pi*(18-9)")
Q(CIRC3, "05", "A", RP, r"Dos circunferencias son concéntricas. Una cuerda de la circunferencia mayor, tangente a la menor, mide "
  r"$16$ cm. ¿Cuál es el área de la corona circular?" + fig(CIRC3, f_concentricas()),
  [r"$16\pi$ cm$^2$", r"$32\pi$ cm$^2$", r"$64\pi$ cm$^2$", r"$256\pi$ cm$^2$"], 2,
  ["usa la cuerda completa como radio y divide", "usa la mitad de $64$", "", "usa la cuerda como radio"], S3,
  v=["16*pi", "32*pi", "64*pi", "256*pi"], ans="pi*8**2")
Q(CIRC7, "05", "B", MO, r"El minutero de un reloj mide $12$ cm. ¿Qué distancia recorre su punta entre las $10{:}00$ y las $10{:}20$?"
  + fig(CIRC7, f_reloj()), [r"$8\pi$ cm", r"$12\pi$ cm", r"$16\pi$ cm", r"$24\pi$ cm"], 0,
  ["", "toma media vuelta con el radio", "toma dos tercios", "da la circunferencia completa"], S3,
  v=["8*pi", "12*pi", "16*pi", "24*pi"], ans="2*pi*12/3")
Q(CIRC7, "08", "M", MO, r"Dos poleas están unidas por una correa que no resbala. La polea pequeña tiene $10$ cm de radio y la "
  r"grande, $15$ cm. Si la polea pequeña da $30$ vueltas, ¿cuántas vueltas da la grande?" + fig(CIRC7, f_poleas()),
  ["$15$", "$20$", "$30$", "$45$"], 1, ["divide por $2$", "", "cree que dan igual número", "invierte la razón"], S3,
  v=["15", "20", "30", "45"], ans="30*10/15")
Q(CIRC7, "08", "A", AR, PI + r"En una pista atlética, las curvas son semicircunferencias. Un atleta corre por una pista ubicada "
  r"$1{,}22$ m más afuera que la de su compañero, en todo el contorno. ¿Aproximadamente cuántos metros más recorre en una "
  r"vuelta completa?" + fig(CIRC7, f_pista()), ["$1{,}22$ m", "$2{,}44$ m", "$3{,}83$ m", "$7{,}66$ m"], 3,
  ["suma solo la separación", "suma la separación dos veces", "usa media circunferencia", ""], S3,
  v=["1.22", "2.44", "3.83", "7.66"], ans="round(2*3.14*1.22, 2)")
Q(CIRC7, "04", "M", AR, r"Una pizzería ofrece una pizza familiar de $40$ cm de diámetro o dos pizzas medianas de $28$ cm de diámetro "
  r"cada una. ¿Cuál de las siguientes afirmaciones es correcta?",
  ["Las dos medianas juntas tienen más superficie que la familiar.", "Ambas opciones tienen la misma superficie.",
   r"La familiar tiene $8\pi$ cm$^2$ más que las dos medianas juntas.", r"La familiar tiene $12\pi$ cm$^2$ más que las dos medianas juntas."], 2,
  ["compara los diámetros sumados", "cree que $40\\approx2\\cdot28$ compensa", "", "se equivoca al restar"], S3,
  ok=400 - 2 * 196 == 8, manual=True)
Q(HOM, "06", "M", MO, r"En un mapa a escala $1:50.000$, un parque aparece como un rectángulo de $4$ cm por $3$ cm. ¿Cuál es el "
  r"área real del parque?", ["$0{,}003$ km$^2$", "$0{,}03$ km$^2$", "$0{,}3$ km$^2$", "$3$ km$^2$"], 3,
  ["convierte mal las unidades", "aplica la escala una vez", "convierte mal los km", ""], S3,
  v=["0.003", "0.03", "0.3", "3"], ans="2*1.5")
Q(CIRC3, "06", "A", RP, r"El triángulo $ABC$ está inscrito en la semicircunferencia de diámetro $\overline{AB}=10$ cm, con "
  r"$AC=6$ cm. ¿Cuál es el área de la región sombreada?" + fig(CIRC3, f_semicirculo_tri()),
  [r"$(12{,}5\pi-48)$ cm$^2$", r"$(12{,}5\pi-24)$ cm$^2$", r"$(25\pi-48)$ cm$^2$", r"$(25\pi-24)$ cm$^2$"], 1,
  ["no divide por $2$ el triángulo", "", "usa el círculo completo y no divide el triángulo", "usa el círculo completo"], S3,
  v=["12.5*pi-48", "12.5*pi-24", "25*pi-48", "25*pi-24"], ans="pi*25/2-6*8/2")
Q(CIRC3, "06", "A", RP, r"Un hexágono regular está inscrito en una circunferencia de radio $4$ cm. ¿Cuál es el área de la región "
  r"sombreada?" + fig(CIRC3, f_hexagono_en_circulo()),
  [r"$(16\pi-24\sqrt{3})$ cm$^2$", r"$(16\pi-48\sqrt{3})$ cm$^2$", r"$(8\pi-24\sqrt{3})$ cm$^2$", r"$(16\pi-6\sqrt{3})$ cm$^2$"], 0,
  ["", "olvida dividir por $2$ el área del hexágono", "usa el diámetro mal", "resta un solo triángulo"], S3,
  v=["16*pi-24*sqrt(3)", "16*pi-48*sqrt(3)", "8*pi-24*sqrt(3)", "16*pi-6*sqrt(3)"], ans="16*pi-6*sqrt(3)/4*16")
Q(CIRC7, "06", "M", RP, r"En la figura, $O$ es el centro de un cuarto de círculo de radio $6$ cm y $\overline{AB}$ es una cuerda. "
  r"¿Cuál es el área del segmento circular sombreado?" + fig(CIRC7, f_segmento_cuarto()),
  [r"$(9\pi-36)$ cm$^2$", r"$(18\pi-36)$ cm$^2$", r"$(9\pi-18)$ cm$^2$", r"$(36\pi-36)$ cm$^2$"], 2,
  ["no divide el triángulo por $2$", "usa medio círculo", "", "usa el círculo completo"], S3,
  v=["9*pi-36", "18*pi-36", "9*pi-18", "36*pi-36"], ans="pi*36/4-18")
Q(CIRC7, "07", "A", RP, r"En el cuadrado de lado $6$ cm se han trazado dos cuartos de circunferencia, con centros en dos vértices "
  r"opuestos y radio igual al lado. ¿Cuál es el área de la región sombreada?" + fig(CIRC7, f_lente_cuadrado()),
  [r"$(9\pi-18)$ cm$^2$", r"$(18\pi-36)$ cm$^2$", r"$(36-9\pi)$ cm$^2$", r"$(36\pi-36)$ cm$^2$"], 1,
  ["calcula un solo segmento", "", "da la región no sombreada", "usa círculos completos"], S3,
  v=["9*pi-18", "18*pi-36", "36-9*pi", "36*pi-36"], ans="2*(pi*36/4-18)")
Q(CIRC3, "06", "A", RP, r"Dos circunferencias de radio $6$ cm se cortan de modo que cada una pasa por el centro de la otra. ¿Cuál "
  r"es el área de la región común a ambos círculos? \textit{(Sugerencia: los centros y los puntos de corte forman dos "
  r"triángulos equiláteros.)}" + fig(CIRC3, f_dos_circulos()),
  [r"$(12\pi-9\sqrt{3})$ cm$^2$", r"$(12\pi-18\sqrt{3})$ cm$^2$", r"$(24\pi-18\sqrt{3})$ cm$^2$", r"$(24\pi-36\sqrt{3})$ cm$^2$"], 2,
  ["calcula un solo segmento y resta mal", "calcula un solo segmento", "", "resta cuatro triángulos"], S3,
  v=["12*pi-9*sqrt(3)", "12*pi-18*sqrt(3)", "24*pi-18*sqrt(3)", "24*pi-36*sqrt(3)"], ans="2*(pi*36/3-9*sqrt(3))")
Q(CIRC3, "06", "A", RP, r"Tres circunferencias de radio $2$ cm son tangentes entre sí dos a dos, y sus centros son los vértices "
  r"de un triángulo equilátero. ¿Cuál es el área de la región sombreada, comprendida entre las tres circunferencias?"
  + fig(CIRC3, f_tres_circulos()),
  [r"$(4\sqrt{3}-\pi)$ cm$^2$", r"$(8\sqrt{3}-2\pi)$ cm$^2$", r"$(4\sqrt{3}-4\pi)$ cm$^2$", r"$(4\sqrt{3}-2\pi)$ cm$^2$"], 3,
  ["resta un solo sector de $60^\\circ$ por cada uno mal", "olvida dividir por $2$ el triángulo", "resta un círculo", ""], S3,
  v=["4*sqrt(3)-pi", "8*sqrt(3)-2*pi", "4*sqrt(3)-4*pi", "4*sqrt(3)-2*pi"], ans="sqrt(3)/4*16-3*pi*4/6")
Q(AREA, "06", "M", AR, r"Se puede determinar el área de un rombo si: \newline (1) Su perímetro es $40$ cm. \newline (2) Una de sus "
  r"diagonales mide $12$ cm.", ["(1) por sí sola.", "(2) por sí sola.", "Ambas juntas, (1) y (2).", "Se requiere información adicional."], 2,
  ["con el perímetro no se conoce la forma", "falta la otra diagonal", "", "con ambas se calcula la otra diagonal"], S3,
  fijo=True, manual=True)
Q(AREA, "09", "M", AR, r"Considera las siguientes afirmaciones:\newline I) Dos rectángulos de igual área tienen igual perímetro. "
  r"\newline II) Un cuadrado y un rombo de igual lado tienen igual perímetro.\newline III) De todos los rectángulos de "
  r"perímetro $20$ cm, el de mayor área es un cuadrado.\newline ¿Cuál(es) es (son) verdadera(s)?",
  ["Solo II", "Solo III", "Solo I y II", "Solo II y III"], 3,
  ["III también es verdadera", "II también es verdadera", "I es falsa: $1\\times 16$ y $4\\times 4$", ""], S3,
  fijo=True, ok=(2 * (1 + 16) != 2 * (4 + 4)) and 5 * 5 > 4 * 6)
