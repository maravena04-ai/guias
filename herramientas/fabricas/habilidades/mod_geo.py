"""mod_geo.py · Preguntas de modelamiento de Geometría (debilidad 3 de la auditoría, 06-12-2026).

Situaciones del entorno (terrenos, cajas, rampas, sombras, piscinas) que se traducen a la expresión que permite
calcular lo pedido. La correcta se arma con los datos; los distractores son errores típicos (fórmula equivocada,
dato olvidado, mitad o doble). Lo usa modelar_argumentar.py."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import os
import sys
from fractions import Fraction as Q

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import est as E  # noqa: E402
from graficos_complemento_datos import SM, m, tres  # noqa: E402

N, FR = E.N, E.FR
MO = "Modelar"


def T(c, *d):
    return tres(m(c), [(m(a), e) for a, e in d])


# ------------------------------------------------------------------ 7B-GEO-ANG / 7B-GEO-TRI
def ang_x(r):
    a = r.randint(2, 5)
    return SM("09", f"Dos ángulos son suplementarios y uno mide ${a}$ veces el otro. Si el menor mide $x$, ¿qué ecuación permite calcularlo?",
              m(f"x+{a}x=180^\\circ"), T(f"x+{a}x=180^\\circ", (f"x+{a}x=90^\\circ", "los trata como complementarios"),
                                         (f"{a}x=180^\\circ", "olvida el ángulo menor"), (f"x+{a}=180^\\circ", "suma en vez de multiplicar")), "M", MO)


def ang_poligono(r):
    s = r.choice([720, 900, 1080, 1260, 1440, 1620, 1800])
    return SM("09", f"La suma de los ángulos interiores de un polígono es ${N(s)}^\\circ$. Si $n$ es su número de lados, ¿qué ecuación permite calcular $n$?",
              m(f"180^\\circ(n-2)={N(s)}^\\circ"), T(f"180^\\circ(n-2)={N(s)}^\\circ", (f"180^\\circ\\cdot n={N(s)}^\\circ", "olvida restar 2"),
                                                     (f"360^\\circ(n-2)={N(s)}^\\circ", "usa 360° en vez de 180°"), (f"\\dfrac{{n(n-3)}}{{2}}={N(s)}", "usa la fórmula de las diagonales")),
              "M", MO)


def tri_iso(r):
    a = r.choice([30, 40, 50, 70, 80, 100, 110, 120])
    return SM("07", f"En un triángulo isósceles el ángulo distinto mide ${a}^\\circ$. Si cada ángulo basal mide $x$, ¿qué ecuación lo representa?",
              m(f"2x+{a}^\\circ=180^\\circ"), T(f"2x+{a}^\\circ=180^\\circ", (f"x+{a}^\\circ=180^\\circ", "usa un solo ángulo basal"),
                                                (f"2x+{a}^\\circ=360^\\circ", "usa 360°"), (f"x+2\\cdot{a}^\\circ=180^\\circ", "duplica el ángulo distinto")), "M", MO)


def tri_cuerda(r):
    L, b = r.choice([40, 48, 54, 60, 72]), r.choice([10, 12, 14, 16, 18])
    return SM("07", f"Con ${L}$ m de cuerda se marca un triángulo isósceles de base ${b}$ m. ¿Qué expresión da la medida de cada lado igual?",
              m(f"\\dfrac{{{L}-{b}}}{{2}}"), T(f"\\dfrac{{{L}-{b}}}{{2}}", (f"{L}-\\dfrac{{{b}}}{{2}}", "divide solo la base"),
                                               (f"\\dfrac{{{L}}}{{3}}", "lo trata como equilátero"), (f"{L}-{b}", "olvida que son dos lados iguales")), "M", MO)


# ------------------------------------------------------------------ 7B-GEO-SEC
def sec_hospital(r):
    return SM("09", r.choice(["Tres pueblos quieren construir un hospital a la misma distancia de los tres.",
                              "Se quiere instalar una antena a la misma distancia de tres casas.",
                              "Se busca un punto para una plaza que quede a igual distancia de tres colegios."])
              + " Si los tres lugares son los vértices de un triángulo, ¿qué punto notable da la ubicación?",
              "El circuncentro", tres("El circuncentro", [("El incentro", "confunde distancia a los vértices con distancia a los lados"),
                                                          ("El baricentro", "confunde con el punto de equilibrio"), ("El ortocentro", "usa las alturas")]),
              "M", MO)


def sec_fuente(r):
    return SM("09", r.choice(["Un parque triangular está limitado por tres calles.", "Un terreno triangular está rodeado por tres cercos rectos."])
              + " Se quiere poner una fuente a la misma distancia de los tres bordes. ¿Qué punto notable da su ubicación?",
              "El incentro", tres("El incentro", [("El circuncentro", "confunde distancia a los lados con distancia a los vértices"),
                                                  ("El baricentro", "confunde con el punto de equilibrio"), ("El ortocentro", "usa las alturas")]),
              "M", MO)


def sec_equilibrio(r):
    return SM("09", r.choice(["Se quiere sostener una placa triangular de madera con un solo dedo, sin que se caiga.",
                              "Un móvil colgará de una pieza triangular y debe quedar horizontal."])
              + " ¿Qué punto notable del triángulo hay que usar?",
              "El baricentro", tres("El baricentro", [("El circuncentro", "usa la equidistancia a los vértices"),
                                                      ("El incentro", "usa la equidistancia a los lados"), ("El ortocentro", "usa las alturas")]),
              "M", MO)


# ------------------------------------------------------------------ 7B-GEO-AREA / 7B-GEO-CIRC
def area_pasto(r):
    a, b, p = r.randint(8, 25), r.randint(5, 15), r.randint(3, 9) * 1000
    return SM("10", f"Un jardín rectangular de ${a}$ m por ${b}$ m se cubrirá con pasto que cuesta ${N(p)}$ pesos el metro cuadrado. "
                    "¿Qué expresión da el costo total?",
              m(f"{a}\\cdot{b}\\cdot{N(p)}"), T(f"{a}\\cdot{b}\\cdot{N(p)}", (f"2({a}+{b})\\cdot{N(p)}", "usa el perímetro en vez del área"),
                                                (f"({a}+{b})\\cdot{N(p)}", "suma los lados"), (f"\\dfrac{{{a}\\cdot{b}}}{{{N(p)}}}", "divide por el precio")), "M", MO)


def area_marco(r):
    a, b = r.choice([(30, 20), (40, 25), (50, 30), (24, 16)])
    return SM("10", f"Un marco cuadrado de ${a}$ cm de lado tiene un hueco cuadrado de ${b}$ cm de lado. ¿Qué expresión da el área del marco?",
              m(f"{a}^2-{b}^2"), T(f"{a}^2-{b}^2", (f"({a}-{b})^2", "eleva la diferencia de lados"), (f"4\\cdot{a}-4\\cdot{b}", "resta perímetros"),
                                   (f"{a}^2+{b}^2", "suma las áreas")), "M", MO)


def circ_rueda(r):
    d, v = r.choice([50, 60, 70, 80]), r.choice([100, 200, 500, 1000])
    return SM("08", f"La rueda de una bicicleta tiene ${d}$ cm de diámetro. ¿Qué expresión da la distancia que avanza la bicicleta al dar ${v}$ vueltas?",
              m(f"{v}\\cdot\\pi\\cdot{d}"), T(f"{v}\\cdot\\pi\\cdot{d}", (f"{v}\\cdot\\pi\\cdot{d}^2", "usa una fórmula de área"),
                                              (f"{v}\\cdot2\\pi\\cdot{d}", "usa el diámetro como radio"), (f"\\pi\\cdot{d}+{v}", "suma las vueltas")), "M", MO)


def circ_pizza(r):
    rr, k = r.choice([15, 18, 20, 24]), r.choice([6, 8, 10, 12])
    return SM("08", f"Una pizza circular de ${rr}$ cm de radio se corta en ${k}$ trozos iguales. ¿Qué expresión da el área de un trozo?",
              m(f"\\dfrac{{\\pi\\cdot{rr}^2}}{{{k}}}"), T(f"\\dfrac{{\\pi\\cdot{rr}^2}}{{{k}}}", (f"\\dfrac{{2\\pi\\cdot{rr}}}{{{k}}}", "usa la longitud de la circunferencia"),
                                                        (f"\\pi\\cdot\\left(\\dfrac{{{rr}}}{{{k}}}\\right)^2", "divide el radio en vez del área"), (f"{k}\\pi\\cdot{rr}^2", "multiplica en vez de dividir")),
              "M", MO)


# ------------------------------------------------------------------ 7B-GEO-CART / 8B-GEO-ISO
def cart_robot(r):
    x, y, a, b = r.randint(-5, 5), r.randint(-5, 5), r.randint(-4, 4), r.randint(-4, 4)
    if a == 0 or b == 0:
        return None
    return SM("06", f"Un robot está en el punto $({x},{y})$ y se mueve según el vector $({a},{b})$. ¿Qué expresión da su nueva posición?",
              m(f"({x}+({a}),\\ {y}+({b}))"), T(f"({x}+({a}),\\ {y}+({b}))", (f"({x}-({a}),\\ {y}-({b}))", "resta el vector"),
                                                (f"({x}\\cdot({a}),\\ {y}\\cdot({b}))", "multiplica las coordenadas"), (f"({x}+({b}),\\ {y}+({a}))", "intercambia las componentes")),
              "M", MO)


def iso_vector(r):
    x1, y1, x2, y2 = r.randint(-5, 5), r.randint(-5, 5), r.randint(-5, 5), r.randint(-5, 5)
    if (x1, y1) == (x2, y2) or x1 == x2 or y1 == y2:
        return None
    return SM("08", f"Una pieza de un diseño se traslada del punto $A({x1},{y1})$ al punto $A'({x2},{y2})$. ¿Qué vector modela esa traslación?",
              m(f"({x2}-({x1}),\\ {y2}-({y1}))"), T(f"({x2}-({x1}),\\ {y2}-({y1}))", (f"({x1}-({x2}),\\ {y1}-({y2}))", "resta en el orden contrario"),
                                                    (f"({x1}+({x2}),\\ {y1}+({y2}))", "suma las coordenadas"), (f"({y2}-({y1}),\\ {x2}-({x1}))", "intercambia las componentes")),
              "M", MO)


def iso_espejo(r):
    return SM("08", r.choice(["Una persona se mira en un espejo plano vertical.", "Un dibujo se dobla por una línea y se calca al otro lado.",
                              "Las huellas de un pie izquierdo y uno derecho son como imágenes una de la otra."])
              + " ¿Qué isometría modela mejor la situación?",
              "Una reflexión", tres("Una reflexión", [("Una traslación", "no considera que se invierte la orientación"),
                                                      ("Una rotación", "confunde girar con reflejar"), ("Una homotecia", "cambia el tamaño, no es isometría")]),
              "B", MO)


def iso_rueda(r):
    return SM("08", r.choice(["Las aspas de un molino giran en torno a su eje.", "El minutero de un reloj avanza 15 minutos.",
                              "Una rueda de la fortuna da un cuarto de vuelta."])
              + " ¿Qué isometría modela el movimiento de cada punto?",
              "Una rotación", tres("Una rotación", [("Una traslación", "cree que todos los puntos se mueven igual en línea recta"),
                                                    ("Una reflexión", "confunde girar con reflejar"), ("Una simetría axial", "confunde girar con reflejar respecto de una recta")]),
              "B", MO)


# ------------------------------------------------------------------ 8B-GEO-PIT / 2M-GEO-TRIG
def pit_escalera(r):
    L, d = r.choice([(5, 3), (10, 6), (13, 5), (6, 2), (8, 3), (7, 2)])
    return SM("07", f"Una escalera de ${L}$ m se apoya en un muro con su base a ${d}$ m del muro. ¿Qué expresión da la altura que alcanza en el muro?",
              m(f"\\sqrt{{{L}^2-{d}^2}}"), T(f"\\sqrt{{{L}^2-{d}^2}}", (f"\\sqrt{{{L}^2+{d}^2}}", "suma los cuadrados como si buscara la hipotenusa"),
                                             (f"{L}-{d}", "resta las medidas"), (f"\\sqrt{{{L}-{d}}}", "saca raíz de la diferencia sin elevar")), "M", MO)


def pit_cancha(r):
    a, b = r.choice([(40, 30), (100, 60), (90, 45), (24, 18), (60, 25)])
    return SM("07", f"Una cancha rectangular mide ${a}$ m por ${b}$ m. ¿Qué expresión da la distancia en diagonal de una esquina a la opuesta?",
              m(f"\\sqrt{{{a}^2+{b}^2}}"), T(f"\\sqrt{{{a}^2+{b}^2}}", (f"{a}+{b}", "suma los lados"), (f"\\sqrt{{{a}^2-{b}^2}}", "resta los cuadrados"),
                                             (f"\\sqrt{{{a}+{b}}}", "saca raíz de la suma sin elevar")), "M", MO)


def trig_rampa(r):
    L, a = r.choice([6, 8, 10, 12, 15, 18]), r.choice([10, 15, 20, 25, 30])
    return SM("07", f"Una rampa de ${L}$ m de largo forma un ángulo de ${a}^\\circ$ con el suelo. ¿Qué expresión da la altura que alcanza?",
              m(f"{L}\\cdot\\operatorname{{sen}}{a}^\\circ"), T(f"{L}\\cdot\\operatorname{{sen}}{a}^\\circ", (f"{L}\\cdot\\cos{a}^\\circ", "usa el coseno"),
                                                                 (f"\\dfrac{{{L}}}{{\\operatorname{{sen}}{a}^\\circ}}", "divide por el seno"), (f"{L}\\cdot\\tan{a}^\\circ", "usa la tangente")),
              "M", MO)


def trig_edificio(r):
    d, a = r.choice([10, 15, 20, 25, 30, 40]), r.choice([30, 35, 40, 45, 50, 60])
    return SM("07", f"Desde un punto a ${d}$ m de un edificio se ve su parte alta con un ángulo de elevación de ${a}^\\circ$. ¿Qué expresión da la altura del edificio?",
              m(f"{d}\\cdot\\tan{a}^\\circ"), T(f"{d}\\cdot\\tan{a}^\\circ", (f"{d}\\cdot\\operatorname{{sen}}{a}^\\circ", "usa el seno con el cateto adyacente"),
                                                (f"\\dfrac{{{d}}}{{\\tan{a}^\\circ}}", "divide por la tangente"), (f"{d}\\cdot\\cos{a}^\\circ", "usa el coseno")), "M", MO)


# ------------------------------------------------------------------ 8B-GEO-PRIS / 1M-GEO-CONO / 2M-GEO-ESF
def pris_piscina(r):
    a, b, h = r.randint(5, 12), r.randint(3, 6), r.choice([Q(3, 2), Q(2), Q(6, 5), Q(9, 5)])
    return SM("08", f"Una piscina con forma de paralelepípedo mide ${a}$ m de largo, ${b}$ m de ancho y ${N(h, 1)}$ m de profundidad. "
                    "¿Qué expresión da los litros de agua que caben? ($1$ m$^3$ $=1{.}000$ L)",
              m(f"{a}\\cdot{b}\\cdot{N(h, 1)}\\cdot1{{.}}000"), T(f"{a}\\cdot{b}\\cdot{N(h, 1)}\\cdot1{{.}}000", (f"{a}\\cdot{b}\\cdot{N(h, 1)}", "olvida convertir a litros"),
                                                                 (f"2({a}\\cdot{b}+{a}\\cdot{N(h, 1)}+{b}\\cdot{N(h, 1)})\\cdot1{{.}}000", "calcula el área total"),
                                                                 (f"({a}+{b}+{N(h, 1)})\\cdot1{{.}}000", "suma las medidas")), "M", MO)


def pris_lata(r):
    rr, h = r.randint(3, 6), r.randint(8, 15)
    return SM("08", f"Se fabrica una lata cilíndrica de ${rr}$ cm de radio y ${h}$ cm de alto. ¿Qué expresión da el área de metal necesaria (con tapas)?",
              m(f"2\\pi\\cdot{rr}^2+2\\pi\\cdot{rr}\\cdot{h}"), T(f"2\\pi\\cdot{rr}^2+2\\pi\\cdot{rr}\\cdot{h}", (f"\\pi\\cdot{rr}^2\\cdot{h}", "calcula el volumen"),
                                                                  (f"2\\pi\\cdot{rr}\\cdot{h}", "olvida las tapas"), (f"\\pi\\cdot{rr}^2+2\\pi\\cdot{rr}\\cdot{h}", "cuenta una sola tapa")),
              "M", MO)


def cono_helado(r):
    rr, h = r.randint(2, 4), r.randint(8, 14)
    return SM("06", f"Un barquillo de helado tiene forma de cono de ${rr}$ cm de radio y ${h}$ cm de altura. ¿Qué expresión da su capacidad?",
              m(f"\\dfrac{{\\pi\\cdot{rr}^2\\cdot{h}}}{{3}}"), T(f"\\dfrac{{\\pi\\cdot{rr}^2\\cdot{h}}}{{3}}", (f"\\pi\\cdot{rr}^2\\cdot{h}", "usa el volumen del cilindro"),
                                                                 (f"\\dfrac{{\\pi\\cdot{rr}\\cdot{h}}}{{3}}", "no eleva el radio al cuadrado"), (f"\\dfrac{{2\\pi\\cdot{rr}\\cdot{h}}}{{3}}", "usa la longitud de la base")),
              "M", MO)


def cono_carpa(r):
    a, h = r.choice([4, 6, 8, 10]), r.randint(3, 6)
    return SM("06", f"Una carpa tiene forma de pirámide de base cuadrada de ${a}$ m de lado y ${h}$ m de altura. ¿Qué expresión da el volumen de aire que encierra?",
              m(f"\\dfrac{{{a}^2\\cdot{h}}}{{3}}"), T(f"\\dfrac{{{a}^2\\cdot{h}}}{{3}}", (f"{a}^2\\cdot{h}", "usa el volumen del prisma"),
                                                      (f"\\dfrac{{{a}\\cdot{h}}}{{3}}", "no eleva el lado al cuadrado"), (f"\\dfrac{{4\\cdot{a}\\cdot{h}}}{{3}}", "usa el perímetro de la base")),
              "M", MO)


def esf_pelota(r):
    rr = r.randint(3, 15)
    return SM("05", f"Se quiere forrar una pelota de ${rr}$ cm de radio con cuero. ¿Qué expresión da la cantidad de cuero necesaria?",
              m(f"4\\pi\\cdot{rr}^2"), T(f"4\\pi\\cdot{rr}^2", (f"\\dfrac{{4}}{{3}}\\pi\\cdot{rr}^3", "calcula el volumen"), (f"\\pi\\cdot{rr}^2", "calcula el área de un círculo"),
                                         (f"2\\pi\\cdot{rr}", "calcula la longitud de una circunferencia")), "M", MO)


def esf_estanque(r):
    rr = r.randint(1, 4)
    return SM("05", f"Un estanque tiene forma de semiesfera de ${rr}$ m de radio. ¿Qué expresión da su capacidad en metros cúbicos?",
              m(f"\\dfrac{{2}}{{3}}\\pi\\cdot{rr}^3"), T(f"\\dfrac{{2}}{{3}}\\pi\\cdot{rr}^3", (f"\\dfrac{{4}}{{3}}\\pi\\cdot{rr}^3", "usa la esfera completa"),
                                                         (f"2\\pi\\cdot{rr}^2", "calcula el área de la semiesfera"), (f"\\dfrac{{2}}{{3}}\\pi\\cdot{rr}^2", "eleva al cuadrado")),
              "M", MO)


# ------------------------------------------------------------------ 1M-GEO-HOM / 1M-GEO-SEM
def hom_maqueta(r):
    e, L = r.choice([50, 100, 200, 500]), r.randint(10, 60)
    return SM("06", f"Una maqueta está a escala $1:{e}$. Si una pieza de la maqueta mide ${L}$ cm, ¿qué expresión da su medida real en metros?",
              m(f"\\dfrac{{{L}\\cdot{e}}}{{100}}"), T(f"\\dfrac{{{L}\\cdot{e}}}{{100}}", (f"\\dfrac{{{L}}}{{{e}}}", "divide por la escala"),
                                                      (f"{L}\\cdot{e}", "olvida convertir a metros"), (f"\\dfrac{{{L}}}{{{e}\\cdot100}}", "divide por la escala y por 100")), "M", MO)


def hom_foto(r):
    a, b, k = r.choice([(10, 15), (9, 13), (13, 18)]) + (r.choice([2, 3, 4]),)
    return SM("06", f"Una foto de ${a}\\times{b}$ cm se amplía por un factor ${k}$. ¿Qué expresión da el área de la foto ampliada?",
              m(f"{k}^2\\cdot{a}\\cdot{b}"), T(f"{k}^2\\cdot{a}\\cdot{b}", (f"{k}\\cdot{a}\\cdot{b}", "multiplica el área solo por el factor"),
                                               (f"2\\cdot{k}({a}+{b})", "calcula el perímetro"), (f"{k}+{a}\\cdot{b}", "suma el factor")), "M", MO)


def sem_sombra(r):
    h, s, S = r.choice([(2, 3), (1, 2), (3, 4), (2, 5)]) + (r.choice([12, 15, 18, 24, 30]),)
    return SM("07", f"A la misma hora, un poste de ${h}$ m proyecta una sombra de ${s}$ m y un árbol, una sombra de ${S}$ m. Si $x$ es la altura del "
                    "árbol, ¿qué proporción la representa?",
              m(f"\\dfrac{{x}}{{{S}}}=\\dfrac{{{h}}}{{{s}}}"), T(f"\\dfrac{{x}}{{{S}}}=\\dfrac{{{h}}}{{{s}}}", (f"\\dfrac{{x}}{{{S}}}=\\dfrac{{{s}}}{{{h}}}", "invierte una de las razones"),
                                                                 (f"x={S}-{s}+{h}", "suma la diferencia de sombras"), (f"x\\cdot{S}={h}\\cdot{s}", "plantea una proporción inversa")),
              "M", MO)


# ------------------------------------------------------------------ 2M-GEO-VEC / 3M-GEO-CIRC / 4M-GEO-ANAL
def vec_bote(r):
    a, b = r.randint(2, 8), r.randint(1, 5)
    return SM("08", f"Un bote avanza hacia el norte a ${a}$ km/h y la corriente lo arrastra hacia el este a ${b}$ km/h. Con el este en el eje $x$ y el norte "
                    "en el eje $y$, ¿qué vector modela su velocidad resultante?",
              m(f"({b},{a})"), T(f"({b},{a})", (f"({a},{b})", "intercambia las componentes"), (f"({a + b},0)", "suma las rapideces en una sola dirección"),
                                 (f"({b},-{a})", "toma el norte como negativo")), "M", MO)


def circ_rueda_angulo(r):
    n = r.choice([5, 6, 8, 9, 10, 12, 15, 18])
    return SM("06", f"Una rueda de la fortuna tiene ${n}$ cabinas repartidas a igual distancia. ¿Qué expresión da el ángulo del centro entre dos cabinas consecutivas?",
              m(f"\\dfrac{{360^\\circ}}{{{n}}}"), T(f"\\dfrac{{360^\\circ}}{{{n}}}", (f"\\dfrac{{180^\\circ}}{{{n}}}", "usa media vuelta"),
                                                    (f"\\dfrac{{180^\\circ({n}-2)}}{{{n}}}", "calcula el ángulo interior del polígono"), (f"360^\\circ\\cdot{n}", "multiplica en vez de dividir")),
              "M", MO)


def anal_antena(r):
    a, b, rr = r.randint(-6, 6), r.randint(-6, 6), r.randint(2, 9)
    if a == 0 or b == 0:
        return None
    sa = f"x-{a}" if a > 0 else f"x+{-a}"
    sb = f"y-{b}" if b > 0 else f"y+{-b}"
    sa2 = f"x+{a}" if a > 0 else f"x-{-a}"
    sb2 = f"y+{b}" if b > 0 else f"y-{-b}"
    return SM("05", f"Una antena ubicada en $({a},{b})$ tiene un alcance de ${rr}$ km. ¿Qué ecuación describe el borde de su zona de cobertura?",
              m(f"({sa})^2+({sb})^2={rr * rr}"), T(f"({sa})^2+({sb})^2={rr * rr}", (f"({sa2})^2+({sb2})^2={rr * rr}", "cambia los signos del centro"),
                                                   (f"({sa})^2+({sb})^2={rr}", "no eleva el radio al cuadrado"), (f"({sa})+({sb})={rr}", "olvida los cuadrados")), "M", MO)


def anal_punto(r):
    x1, y1, x2, y2 = r.randint(-6, 6), r.randint(-6, 6), r.randint(-6, 6), r.randint(-6, 6)
    if x1 == x2 or y1 == y2:
        return None
    return SM("05", f"Dos amigos viven en $({x1},{y1})$ y $({x2},{y2})$ y se juntarán justo a mitad de camino. ¿Qué expresión da ese punto de encuentro?",
              m(f"\\left(\\dfrac{{{x1}+({x2})}}{{2}},\\ \\dfrac{{{y1}+({y2})}}{{2}}\\right)"),
              T(f"\\left(\\dfrac{{{x1}+({x2})}}{{2}},\\ \\dfrac{{{y1}+({y2})}}{{2}}\\right)",
                (f"\\left(\\dfrac{{{x2}-({x1})}}{{2}},\\ \\dfrac{{{y2}-({y1})}}{{2}}\\right)", "resta en vez de sumar"),
                (f"\\left({x1}+({x2}),\\ {y1}+({y2})\\right)", "olvida dividir por 2"),
                (f"\\left(\\dfrac{{{x1}+({y1})}}{{2}},\\ \\dfrac{{{x2}+({y2})}}{{2}}\\right)", "mezcla las coordenadas de cada punto")), "M", MO)


def circ_inscrito(r):
    a = r.choice([40, 50, 60, 70, 80, 100, 110, 120, 130, 140, 150, 160])
    return SM("06", f"Desde el centro de una plaza circular, una estatua y una fuente del borde se ven con un ángulo de ${a}^\\circ$. ¿Qué expresión da el ángulo "
                    "con que se ven desde otro punto del borde, en el arco mayor?",
              m(f"\\dfrac{{{a}^\\circ}}{{2}}"), T(f"\\dfrac{{{a}^\\circ}}{{2}}", (f"{a}^\\circ", "cree que el ángulo es el mismo"), (f"2\\cdot{a}^\\circ", "duplica en vez de dividir"),
                                                 (f"180^\\circ-{a}^\\circ", "usa el suplemento")), "M", MO)


def ang_reloj(r):
    h = r.randint(1, 5)
    return SM("09", f"A las ${h}{{:}}00$ en punto, ¿qué expresión da el ángulo menor que forman las manecillas de un reloj?",
              m(f"{h}\\cdot30^\\circ"), T(f"{h}\\cdot30^\\circ", (f"{h}\\cdot60^\\circ", "usa 60° por hora"), (f"{h}\\cdot6^\\circ", "usa los grados por minuto"),
                                           (f"360^\\circ-{h}\\cdot30^\\circ", "calcula el ángulo mayor")), "M", MO)


def ang_compl(r):
    a = r.randint(2, 5)
    d = r.choice([0, 6, 10, 12, 15])
    extra = f"+{d}^\\circ" if d else ""
    txt = f"${a}$ veces el otro" + (f" más ${d}^\\circ$" if d else "")
    return SM("09", f"Dos ángulos son complementarios y uno mide {txt}. Si el menor mide $x$, ¿qué ecuación permite calcularlo?",
              m(f"x+{a}x{extra}=90^\\circ"), T(f"x+{a}x{extra}=90^\\circ", (f"x+{a}x{extra}=180^\\circ", "los trata como suplementarios"),
                                                (f"{a}x{extra}=90^\\circ", "olvida el ángulo menor"), (f"x+{a}{extra}=90^\\circ", "suma en vez de multiplicar")), "M", MO)


def sec_mediana(r):
    L = r.choice([8, 10, 12, 14, 15, 16, 18, 20, 22, 24, 26, 30])
    return SM("09", f"En un terreno triangular se tiende un cable que une los puntos medios de dos lados. Si el tercer lado mide ${L}$ m, ¿qué expresión da el largo del cable?",
              m(f"\\dfrac{{{L}}}{{2}}"), T(f"\\dfrac{{{L}}}{{2}}", (f"{L}", "cree que mide lo mismo que el lado"), (f"2\\cdot{L}", "duplica el lado"),
                                          (f"\\dfrac{{{L}}}{{3}}", "usa la razón del baricentro")), "M", MO)


def pit_tele(r):
    a, b = r.choice([(80, 60), (120, 90), (40, 30), (48, 36), (160, 90), (64, 48), (72, 54)])
    return SM("07", f"Una pantalla rectangular mide ${a}$ cm de ancho y ${b}$ cm de alto. ¿Qué expresión da la medida de su diagonal?",
              m(f"\\sqrt{{{a}^2+{b}^2}}"), T(f"\\sqrt{{{a}^2+{b}^2}}", (f"{a}+{b}", "suma los lados"), (f"\\sqrt{{{a}^2-{b}^2}}", "resta los cuadrados"),
                                               (f"\\dfrac{{{a}+{b}}}{{2}}", "promedia los lados")), "M", MO)

PLANTILLAS = {
    "7B-GEO-ANG": [ang_x, ang_poligono, ang_reloj, ang_compl],
    "7B-GEO-TRI": [tri_iso, tri_cuerda],
    "7B-GEO-SEC": [sec_hospital, sec_fuente, sec_equilibrio, sec_mediana],
    "7B-GEO-AREA": [area_pasto, area_marco],
    "7B-GEO-CIRC": [circ_rueda, circ_pizza],
    "7B-GEO-CART": [cart_robot],
    "8B-GEO-ISO": [iso_vector, iso_espejo, iso_rueda],
    "8B-GEO-PIT": [pit_escalera, pit_cancha, pit_tele],
    "8B-GEO-PRIS": [pris_piscina, pris_lata],
    "1M-GEO-CONO": [cono_helado, cono_carpa],
    "1M-GEO-HOM": [hom_maqueta, hom_foto],
    "1M-GEO-SEM": [sem_sombra, hom_foto],
    "2M-GEO-ESF": [esf_pelota, esf_estanque],
    "2M-GEO-TRIG": [trig_rampa, trig_edificio],
    "2M-GEO-VEC": [vec_bote],
    "3M-GEO-CIRC": [circ_rueda_angulo, circ_inscrito],
    "4M-GEO-ANAL": [anal_antena, anal_punto],
}
SUBTEMA = {("1M-GEO-SEM", "hom_foto"): "02", ("7B-GEO-SEC", "sec_mediana"): "07", ("7B-GEO-SEC", "sec_fuente"): "09", ("7B-GEO-SEC", "sec_equilibrio"): "09"}
