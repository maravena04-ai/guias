"""Datos de equilibrio_geo.py: preguntas de alternativas que equilibran los bancos de geometría (01-12-2026).

Parte 1: preguntas fáciles para Semejanza, Isometrías, Circunferencia (3° medio) y Cono y pirámide; preguntas
difíciles para Ángulos y Triángulos; y más preguntas de Representar y Argumentar en esos bancos. Las de
Circunferencia de 3° medio van sin figura, porque ese banco ya tiene casi todas sus preguntas con figura.

Q(cod, sub, dif, hab, enunciado, alternativas, k, errores, ...): igual que en evaluaciones_docente_datos.py
(v/ans o ok para comprobar la clave con código; manual para afirmaciones conceptuales; fijo para no mover la clave).
"""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math

from geo_dibujo import angulo, coord, n, polar, poligono, pt, recto, rot, tz, vertices

PREGUNTAS = []
FIGS = {}
RP, MO, RE, AR = "Resolver problemas", "Modelar", "Representar", "Argumentar"
FUENTE = "Pregunta nueva para equilibrar el banco (dificultad y habilidades)"


def Q(cod, sub, dif, hab, en, alts, k, err, **kw):
    PREGUNTAS.append(dict(cod=cod, sub=sub, dif=dif, hab=hab, en=en, alts=alts, k=k, err=err, fuente=FUENTE, **kw))


def fig(cod, tikz):
    n_ = sum(1 for k in FIGS if k.startswith(cod + "-EQ")) + 1
    k = f"{cod}-EQ{n_:03d}"
    FIGS[k] = tikz
    return f"\\\\[[fig:{k}]]"


def afirm(*lineas):
    return "".join(f"\\newline {r}) {t}" for r, t in zip(("I", "II", "III"), lineas))


SEM, ISO, CIRC, CONO, ANG, TRI = "1M-GEO-SEM", "8B-GEO-ISO", "3M-GEO-CIRC", "1M-GEO-CONO", "7B-GEO-ANG", "7B-GEO-TRI"

# =====================================================================================================================
# Semejanza (1° medio): preguntas fáciles
# =====================================================================================================================
Q(SEM, "01", "B", RP, r"Un rectángulo mide $4$ cm por $6$ cm y otro, semejante a él, mide $6$ cm por $9$ cm. ¿Cuál es la razón de "
  r"semejanza del primero al segundo?", ["$2:3$", "$3:2$", "$4:9$", "$1:2$"], 0,
  ["", "invierte la razón", "da la razón entre las áreas", "resta los lados"], v=["2/3", "3/2", "4/9", "1/2"], ans="4/6")
Q(SEM, "01", "B", RE, r"Se sabe que $\triangle ABC\sim\triangle PQR$, con $AB=5$ cm y $PQ=15$ cm como lados homólogos. ¿Qué razón "
  r"representa la semejanza de $\triangle ABC$ a $\triangle PQR$?", ["$1:3$", "$3:1$", "$1:10$", "$5:3$"], 0,
  ["", "invierte la razón", "resta los lados", "mezcla los números"], v=["1/3", "3", "1/10", "5/3"], ans="5/15")
Q(SEM, "02", "B", RP, r"Dos polígonos son semejantes con razón $1:2$. Si el perímetro del menor es $20$ cm, ¿cuál es el perímetro "
  r"del mayor?", ["$40$ cm", "$80$ cm", "$22$ cm", "$10$ cm"], 0,
  ["", "eleva la razón al cuadrado", "suma la razón", "divide en vez de multiplicar"], v=["40", "80", "22", "10"], ans="20*2")
Q(SEM, "02", "B", AR, r"Si todas las longitudes de una figura se duplican, ¿qué ocurre con su área?",
  ["Se multiplica por $4$.", "Se multiplica por $2$.", "Se multiplica por $8$.", "No cambia."], 0,
  ["", "cree que el área cambia como los lados", "confunde con el volumen", "cree que la forma fija el área"],
  ok=2 ** 2 == 4, manual=True)
Q(SEM, "03", "B", AR, r"Para asegurar que dos triángulos son semejantes, ¿cuál de las siguientes condiciones basta?",
  ["Que tengan dos pares de ángulos iguales.", "Que tengan un par de lados iguales.", "Que tengan igual perímetro.",
   "Que ambos tengan un ángulo obtuso."], 0,
  ["", "un lado no fija la forma", "el perímetro no fija la forma", "un ángulo obtuso no fija la forma"], manual=True)
Q(SEM, "01", "B", RE, r"¿Cuál de los siguientes pares de figuras son siempre semejantes?",
  ["Dos cuadrados", "Dos rectángulos", "Dos rombos", "Dos triángulos isósceles"], 0,
  ["", "sus lados pueden no ser proporcionales", "sus ángulos pueden ser distintos", "sus ángulos pueden ser distintos"],
  manual=True)
Q(SEM, "05", "B", RP, r"Tres rectas paralelas cortan a dos transversales. En la primera transversal determinan segmentos de "
  r"$2$ cm y $3$ cm; en la segunda, el segmento correspondiente al de $2$ cm mide $4$ cm. ¿Cuánto mide el otro segmento?",
  ["$6$ cm", "$5$ cm", "$8$ cm", r"$\dfrac{8}{3}$ cm"], 0,
  ["", "suma $2$ cm", "duplica el segmento conocido", "invierte la proporción"], v=["6", "5", "8", "8/3"], ans="3*4/2")


def f_paralela():
    P = dict(A=(1.5, 3.3), B=(0, 0), C=(4.2, 0))
    t = 1 / 3
    P["D"] = (P["A"][0] + t * (P["B"][0] - P["A"][0]), P["A"][1] + t * (P["B"][1] - P["A"][1]))
    P["E"] = (P["A"][0] + t * (P["C"][0] - P["A"][0]), P["A"][1] + t * (P["C"][1] - P["A"][1]))
    return tz([coord(**P), poligono("ABC"), "\\draw (D) -- (E);", vertices({k: P[k] for k in "ABC"}, 0.3),
               rot("D", P["D"], P["E"], 0.32), rot("E", P["E"], P["D"], 0.32)], 0.8)


Q(SEM, "05", "B", RP, r"En el triángulo $ABC$, $\overline{DE}\parallel\overline{BC}$, $AD=3$ cm, $AB=9$ cm y $AE=4$ cm. ¿Cuánto mide "
  r"$AC$?" + fig(SEM, f_paralela()), ["$12$ cm", "$8$ cm", "$10$ cm", r"$\dfrac{4}{3}$ cm"], 0,
  ["", "da $EC$", "suma $6$ cm", "invierte la proporción"], v=["12", "8", "10", "4/3"], ans="4*9/3")
Q(SEM, "06", "B", RP, r"En un triángulo rectángulo, la altura sobre la hipotenusa la divide en segmentos de $2$ cm y $8$ cm. ¿Cuánto "
  r"mide la altura?", ["$4$ cm", "$5$ cm", "$10$ cm", "$16$ cm"], 0,
  ["", "promedia los segmentos", "suma los segmentos", "olvida la raíz"], v=["4", "5", "10", "16"], ans="sqrt(2*8)")
Q(SEM, "06", "B", RE, r"En el triángulo $ABC$ rectángulo en $C$, la altura $\overline{CD}$ divide la hipotenusa en $AD=p$ y $DB=q$. "
  r"¿Cuál igualdad corresponde al teorema de Euclides para la altura $h=CD$?",
  [r"$h^2=p\cdot q$", r"$h=p\cdot q$", r"$h^2=p+q$", r"$h^2=p^2+q^2$"], 0,
  ["", "olvida el cuadrado", "suma las proyecciones", "confunde con Pitágoras"], manual=True)
Q(SEM, "07", "B", MO, r"A la misma hora, un poste de $2$ m proyecta una sombra de $3$ m y un árbol proyecta una sombra de $12$ m. "
  r"¿Cuál es la altura del árbol?", ["$8$ m", "$11$ m", "$18$ m", "$6$ m"], 0,
  ["", "suma la diferencia de sombras", "invierte la razón", "divide por $2$"], v=["8", "11", "18", "6"], ans="2*12/3")
Q(SEM, "04", "B", RE, r"En un triángulo, el segmento que une los puntos medios de dos lados mide $7$ cm. ¿Cuánto mide el tercer lado?",
  ["$14$ cm", r"$3{,}5$ cm", "$7$ cm", "$21$ cm"], 0,
  ["", "divide en vez de multiplicar", "cree que miden lo mismo", "multiplica por $3$"], v=["14", "3.5", "7", "21"], ans="2*7")

# =====================================================================================================================
# Isometrías (8° básico): preguntas fáciles y problemas
# =====================================================================================================================
Q(ISO, "03", "B", RE, r"El punto $P(3,-2)$ se refleja respecto del eje $y$. ¿Cuál es su imagen?",
  ["$(-3,-2)$", "$(3,2)$", "$(-3,2)$", "$(-2,3)$"], 0,
  ["", "refleja respecto del eje $x$", "aplica simetría central", "intercambia las coordenadas"], ok=(-3, -2) == (-3, -2))
Q(ISO, "02", "B", RP, r"Al punto $A(2,5)$ se le aplica la traslación de vector $(-4,1)$. ¿Cuál es su imagen?",
  ["$(-2,6)$", "$(6,4)$", "$(-2,4)$", "$(-8,5)$"], 0,
  ["", "resta el vector", "equivoca un signo", "multiplica en vez de sumar"], v=["-2+6*100", "6+4*100", "-2+4*100", "-8+5*100"],
  ans="(2-4)+(5+1)*100")
Q(ISO, "04", "B", RE, r"¿Cuál es la imagen del punto $(-5,2)$ mediante una simetría central con centro en el origen?",
  ["$(5,-2)$", "$(-5,-2)$", "$(5,2)$", "$(2,-5)$"], 0,
  ["", "solo cambia el signo de $y$", "solo cambia el signo de $x$", "intercambia las coordenadas"], ok=True)
Q(ISO, "05", "B", RP, r"El punto $(2,0)$ se rota $90^\circ$ en sentido antihorario con centro en el origen. ¿Cuál es su imagen?",
  ["$(0,2)$", "$(0,-2)$", "$(-2,0)$", "$(2,2)$"], 0,
  ["", "rota en sentido horario", "rota $180^\\circ$", "traslada en vez de rotar"], ok=(-0, 2) == (0, 2))
Q(ISO, "01", "B", AR, r"¿Cuál de las siguientes transformaciones NO es una isometría?",
  ["Una homotecia de razón $2$", "Una traslación", "Una rotación", "Una reflexión"], 0,
  ["", "conserva las medidas", "conserva las medidas", "conserva las medidas"], manual=True)
Q(ISO, "01", "B", AR, r"Al reflejar una figura respecto de una recta, ¿cuál de sus características puede cambiar?",
  ["El sentido de recorrido de sus vértices", "La medida de sus lados", "La medida de sus ángulos", "Su área"], 0,
  ["", "las isometrías conservan las medidas", "las isometrías conservan los ángulos", "las isometrías conservan el área"],
  manual=True)
Q(ISO, "07", "B", RE, r"¿Cuántos ejes de simetría tiene un triángulo equilátero?", ["$3$", "$1$", "$6$", "$0$"], 0,
  ["", "confunde con el isósceles", "cuenta lados y vértices", "olvida las alturas"], ok=True)
Q(ISO, "07", "B", RE, r"¿Cuál de las siguientes letras mayúsculas tiene un eje de simetría vertical y otro horizontal?",
  ["H", "A", "E", "N"], 0, ["", "solo tiene eje vertical", "solo tiene eje horizontal", "no tiene ejes, solo centro de simetría"],
  manual=True)
Q(ISO, "02", "B", RP, r"¿Cuál es el vector de la traslación que lleva $A(1,1)$ hasta $B(4,-1)$?",
  ["$(3,-2)$", "$(-3,2)$", "$(5,0)$", "$(3,2)$"], 0,
  ["", "resta en el orden inverso", "suma las coordenadas", "equivoca un signo"], v=["3-2*100", "-3+2*100", "5", "3+2*100"],
  ans="(4-1)+(-1-1)*100")
Q(ISO, "03", "M", RP, r"El punto $(5,1)$ se refleja respecto de la recta vertical $x=2$. ¿Cuál es su imagen?",
  ["$(-1,1)$", "$(-5,1)$", "$(5,-1)$", "$(3,1)$"], 0,
  ["", "refleja respecto del eje $y$", "refleja respecto del eje $x$", "da la distancia a la recta"],
  v=["-1+1*100", "-5+1*100", "5-1*100", "3+1*100"], ans="(2-(5-2))+1*100")
Q(ISO, "01", "B", RE, r"¿Qué transformación desplaza una figura sin girarla ni darla vuelta, conservando su orientación?",
  ["Una traslación", "Una reflexión", "Una rotación de $90^\\circ$", "Una simetría central"], 0,
  ["", "la invierte", "la gira", "la gira $180^\\circ$"], manual=True)
Q(ISO, "04", "M", RP, r"Mediante una simetría central de centro $C(3,2)$, el punto $P(1,4)$ se transforma en $P'$. ¿Cuáles son las "
  r"coordenadas de $P'$?", ["$(5,0)$", "$(-1,-4)$", "$(2,3)$", "$(4,6)$"], 0,
  ["", "usa el origen como centro", "da el punto medio", "suma $P$ y $C$"], v=["5", "-1-4*100", "2+3*100", "4+6*100"],
  ans="(2*3-1)+(2*2-4)*100")
Q(ISO, "08", "M", MO, r"Un robot está en el punto $(2,1)$. Primero gira $180^\circ$ con centro en el origen y luego se traslada según "
  r"el vector $(3,4)$. ¿En qué punto termina?", ["$(1,3)$", "$(5,5)$", "$(-5,-5)$", "$(-1,-3)$"], 0,
  ["", "olvida el giro", "traslada antes de girar", "resta el vector"], v=["1+3*100", "5+5*100", "-5-5*100", "-1-3*100"],
  ans="(-2+3)+(-1+4)*100")
Q(ISO, "08", "A", AR, r"El punto $P(0,2)$ se refleja respecto de la recta $x=1$ y su imagen se refleja luego respecto de la recta "
  r"$x=4$. ¿Cuál es la posición final y qué transformación única produce el mismo efecto?",
  [r"$(6,2)$; una traslación de vector $(6,0)$", r"$(2,2)$; una reflexión respecto de $x=1$",
   r"$(8,2)$; una traslación de vector $(8,0)$", r"$(6,2)$; una rotación de $180^\circ$"], 0,
  ["", "aplica solo la primera reflexión", "suma las rectas", "dos reflexiones paralelas no forman un giro"],
  ok=(lambda x: 8 - x)(2 - 0) == 6, fijo=False)
Q(ISO, "08", "M", AR, r"Un triángulo de $12$ cm$^2$ de área se rota $90^\circ$ y luego se traslada. ¿Cuál es el área del triángulo "
  r"final?", ["$12$ cm$^2$", "$24$ cm$^2$", "$6$ cm$^2$", "Depende del vector de traslación."], 0,
  ["", "cree que el giro duplica el área", "cree que el giro reduce el área", "las isometrías conservan el área"], manual=True)
Q(ISO, "08", "M", RP, r"Una figura se rota $60^\circ$ una y otra vez con el mismo centro. ¿Cuál es el menor número de rotaciones "
  r"necesario para que vuelva a su posición inicial?", ["$6$", "$3$", "$4$", "$60$"], 0,
  ["", "divide $180$ por $60$", "piensa en giros de $90^\\circ$", "confunde el ángulo con el número de giros"],
  v=["6", "3", "4", "60"], ans="360/60")

# =====================================================================================================================
# Circunferencia (3° medio): preguntas fáciles, sin figura
# =====================================================================================================================
Q(CIRC, "01", "B", RE, r"¿Cómo se llama la cuerda que pasa por el centro de una circunferencia?",
  ["Diámetro", "Radio", "Secante", "Tangente"], 0,
  ["", "el radio une el centro con un punto", "la secante es una recta", "la tangente toca en un punto"], manual=True)
Q(CIRC, "01", "B", AR, r"Una recta es tangente a una circunferencia en el punto $T$. ¿Qué ángulo forma con el radio trazado hasta $T$?",
  [r"$90^\circ$", r"$45^\circ$", r"$180^\circ$", "Depende del radio."], 0,
  ["", "lo confunde con la mitad", "lo confunde con un ángulo extendido", "la tangente siempre es perpendicular al radio"],
  manual=True)
Q(CIRC, "02", "B", RP, r"Un ángulo del centro mide $110^\circ$. ¿Cuánto mide un ángulo inscrito que subtiende el mismo arco?",
  [r"$55^\circ$", r"$110^\circ$", r"$220^\circ$", r"$70^\circ$"], 0,
  ["", "iguala ambos ángulos", "duplica en vez de dividir", "da el suplemento"], v=["55", "110", "220", "70"], ans="110/2")
Q(CIRC, "02", "B", RP, r"Un ángulo inscrito mide $40^\circ$. ¿Cuánto mide el arco que subtiende?",
  [r"$80^\circ$", r"$40^\circ$", r"$20^\circ$", r"$140^\circ$"], 0,
  ["", "iguala ángulo y arco", "divide en vez de multiplicar", "resta de $180^\\circ$"], v=["80", "40", "20", "140"], ans="2*40")
Q(CIRC, "02", "B", RP, r"El triángulo $ABC$ está inscrito en una circunferencia y $\overline{AB}$ es diámetro. Si $\angle CAB=35^\circ$, "
  r"¿cuánto mide $\angle CBA$?", [r"$55^\circ$", r"$35^\circ$", r"$90^\circ$", r"$145^\circ$"], 0,
  ["", "cree que el triángulo es isósceles", "da el ángulo en $C$", "resta de $180^\\circ$ sin el recto"],
  v=["55", "35", "90", "145"], ans="180-90-35")
Q(CIRC, "02", "B", AR, r"¿Cuánto mide cualquier ángulo inscrito que subtiende una semicircunferencia?",
  [r"$90^\circ$", r"$180^\circ$", r"$45^\circ$", "Depende del radio."], 0,
  ["", "iguala ángulo y arco", "divide dos veces", "no depende del radio"], v=["90", "180", "45", "1"], ans="180/2")
Q(CIRC, "04", "B", RP, r"En un cuadrilátero $ABCD$ inscrito en una circunferencia, $\angle A=85^\circ$. ¿Cuánto mide $\angle C$?",
  [r"$95^\circ$", r"$85^\circ$", r"$275^\circ$", r"$5^\circ$"], 0,
  ["", "iguala los ángulos opuestos", "resta de $360^\\circ$", "resta de $90^\\circ$"], v=["95", "85", "275", "5"], ans="180-85")
Q(CIRC, "04", "M", AR, r"¿Cuál de los siguientes cuadriláteros se puede inscribir siempre en una circunferencia?",
  ["Rectángulo", "Rombo", "Paralelogramo", "Trapecio rectángulo"], 0,
  ["", "solo si es cuadrado", "solo si es rectángulo", "sus ángulos opuestos no suman $180^\\circ$"],
  ok=90 + 90 == 180, manual=True)
Q(CIRC, "03", "B", RP, r"Un ángulo semiinscrito comprende un arco de $80^\circ$. ¿Cuánto mide el ángulo?",
  [r"$40^\circ$", r"$80^\circ$", r"$160^\circ$", r"$100^\circ$"], 0,
  ["", "iguala ángulo y arco", "duplica", "da el suplemento"], v=["40", "80", "160", "100"], ans="80/2")
Q(CIRC, "03", "M", RP, r"Desde un punto $P$ se trazan dos tangentes a una circunferencia de centro $O$, que la tocan en $A$ y $B$. "
  r"Si $\angle APB=50^\circ$, ¿cuánto mide $\angle AOB$?", [r"$130^\circ$", r"$50^\circ$", r"$100^\circ$", r"$310^\circ$"], 0,
  ["", "iguala los ángulos", "duplica el ángulo", "resta de $360^\\circ$"], v=["130", "50", "100", "310"], ans="360-90-90-50")
Q(CIRC, "05", "M", RP, r"Dos cuerdas de una circunferencia se cortan en un punto $P$. Una queda dividida en segmentos de $3$ cm y "
  r"$8$ cm, y la otra en un segmento de $4$ cm y otro de $x$ cm. ¿Cuánto vale $x$?", ["$6$", "$7$", r"$\dfrac{3}{2}$", "$12$"], 0,
  ["", "suma la diferencia", "invierte la proporción", "suma los segmentos"], v=["6", "7", "3/2", "12"], ans="3*8/4")
Q(CIRC, "01", "B", RE, r"Una circunferencia tiene radio $5$ cm y una recta está a $3$ cm de su centro. ¿Cuál es la posición de la "
  r"recta respecto de la circunferencia?", ["Secante", "Tangente", "Exterior", "Pasa por el centro"], 0,
  ["", "sería tangente a $5$ cm", "sería exterior a más de $5$ cm", "estaría a $0$ cm"], ok=3 < 5)

# =====================================================================================================================
# Cono y pirámide (1° medio): preguntas fáciles
# =====================================================================================================================
Q(CONO, "01", "B", RE, r"¿Cuántas aristas tiene una pirámide de base cuadrada?", ["$8$", "$5$", "$4$", "$12$"], 0,
  ["", "cuenta los vértices", "cuenta solo las de la base", "confunde con el cubo"], v=["8", "5", "4", "12"], ans="4+4")
Q(CONO, "01", "B", RE, r"¿Cuántas caras tiene una pirámide de base hexagonal?", ["$7$", "$6$", "$12$", "$8$"], 0,
  ["", "olvida la base", "cuenta las aristas", "confunde con el prisma"], v=["7", "6", "12", "8"], ans="6+1")
Q(CONO, "02", "B", RP, r"Una pirámide tiene una base de $36$ cm$^2$ de área y $5$ cm de altura. ¿Cuál es su volumen?",
  ["$60$ cm$^3$", "$180$ cm$^3$", "$90$ cm$^3$", "$30$ cm$^3$"], 0,
  ["", "olvida dividir por $3$", "divide por $2$", "divide por $6$"], v=["60", "180", "90", "30"], ans="36*5/3")
Q(CONO, "02", "M", RP, r"Una pirámide de base cuadrada tiene $6$ cm de lado basal y $4$ cm de altura. ¿Cuál es su área lateral?",
  ["$60$ cm$^2$", "$48$ cm$^2$", "$96$ cm$^2$", "$120$ cm$^2$"], 0,
  ["", "usa la altura como apotema", "suma la base", "olvida dividir por $2$"], v=["60", "48", "96", "120"],
  ans="4*6*sqrt(9+16)/2")
Q(CONO, "03", "B", RP, r"Un cono tiene $3$ cm de radio y $4$ cm de altura. ¿Cuánto mide su generatriz?",
  ["$5$ cm", "$7$ cm", r"$\sqrt{7}$ cm", "$12$ cm"], 0,
  ["", "suma radio y altura", "resta los cuadrados", "multiplica"], v=["5", "7", "sqrt(7)", "12"], ans="sqrt(9+16)")
Q(CONO, "03", "B", RE, r"¿Qué figuras forman la red (desarrollo plano) de un cono?",
  ["Un sector circular y un círculo", "Un rectángulo y dos círculos", "Un triángulo y un círculo", "Dos sectores circulares"], 0,
  ["", "es la red del cilindro", "la cara lateral es curva", "tiene una sola cara lateral"], manual=True)
Q(CONO, "04", "B", RP, r"Un cono tiene $4$ cm de radio y $10$ cm de generatriz. ¿Cuál es su área lateral?",
  [r"$40\pi$ cm$^2$", r"$80\pi$ cm$^2$", r"$56\pi$ cm$^2$", r"$160\pi$ cm$^2$"], 0,
  ["", "usa $2\\pi r g$", "suma la base", "usa $\\pi r^2 g$"], v=["40*pi", "80*pi", "56*pi", "160*pi"], ans="pi*4*10")
Q(CONO, "05", "B", RP, r"Un cono tiene $3$ cm de radio y $10$ cm de altura. ¿Cuál es su volumen?",
  [r"$30\pi$ cm$^3$", r"$90\pi$ cm$^3$", r"$10\pi$ cm$^3$", r"$60\pi$ cm$^3$"], 0,
  ["", "olvida dividir por $3$", "divide por $9$", "usa el diámetro y divide mal"], v=["30*pi", "90*pi", "10*pi", "60*pi"],
  ans="pi*9*10/3")
Q(CONO, "05", "B", AR, r"Un cono y un cilindro tienen la misma base y la misma altura. ¿Cuál afirmación es correcta?",
  ["El volumen del cilindro es el triple del volumen del cono.", "Tienen el mismo volumen.",
   "El volumen del cono es el triple del volumen del cilindro.", "El volumen del cilindro es el doble del volumen del cono."], 0,
  ["", "olvida el factor $\\frac13$", "invierte la relación", "usa $\\frac12$ en vez de $\\frac13$"], manual=True)
Q(CONO, "05", "B", AR, r"Si la altura de un cono se duplica y su radio no cambia, ¿qué ocurre con su volumen?",
  ["Se duplica.", "Se cuadruplica.", "No cambia.", "Se triplica."], 0,
  ["", "eleva al cuadrado la altura", "cree que solo importa el radio", "confunde con el factor $\\frac13$"],
  ok=2 * 1 == 2, manual=True)
Q(CONO, "06", "B", MO, r"Un barquillo de helado tiene forma de cono de $2$ cm de radio y $9$ cm de altura. ¿Cuánto helado cabe "
  r"dentro del barquillo, sin contar lo que sobresale?", [r"$12\pi$ cm$^3$", r"$36\pi$ cm$^3$", r"$6\pi$ cm$^3$", r"$18\pi$ cm$^3$"], 0,
  ["", "olvida dividir por $3$", "usa el radio sin elevar", "divide por $2$"], v=["12*pi", "36*pi", "6*pi", "18*pi"], ans="pi*4*9/3")
Q(CONO, "02", "B", MO, r"Una maqueta de pirámide tiene base cuadrada de $10$ cm de lado y $6$ cm de altura. ¿Cuánta arena se "
  r"necesita para llenarla?", ["$200$ cm$^3$", "$600$ cm$^3$", "$300$ cm$^3$", "$20$ cm$^3$"], 0,
  ["", "olvida dividir por $3$", "divide por $2$", "usa el lado sin elevar"], v=["200", "600", "300", "20"], ans="100*6/3")

# =====================================================================================================================
# Ángulos (7° básico): preguntas difíciles
# =====================================================================================================================
Q(ANG, "06", "A", AR, r"Dos ángulos adyacentes son suplementarios. ¿Cuánto mide el ángulo formado por sus bisectrices?",
  [r"$90^\circ$", r"$45^\circ$", r"$180^\circ$", "Depende de la medida de cada ángulo."], 0,
  ["", "divide dos veces por $2$", "no divide por $2$", "la suma de las mitades siempre es $90^\\circ$"],
  ok=all((a / 2 + (180 - a) / 2) == 90 for a in (30, 70, 125)), manual=True)
Q(ANG, "09", "A", MO, r"¿Qué ángulo forman las manecillas de un reloj a las $3{:}40$? (Considera el menor de los dos ángulos.)",
  [r"$130^\circ$", r"$140^\circ$", r"$120^\circ$", r"$150^\circ$"], 0,
  ["", "deja fijo el horario en el $3$ y suma mal", "cree que el horario está en el $4$", "deja fijo el horario en el $3$"],
  v=["130", "140", "120", "150"], ans="40*6-(3*30+40*0.5)")
Q(ANG, "08", "A", RP, r"La suma de los ángulos interiores de un polígono convexo es $1.440^\circ$. ¿Cuántas diagonales tiene?",
  ["$35$", "$10$", "$70$", "$20$"], 0,
  ["", "da el número de lados", "olvida dividir por $2$", "usa $n(n-6)/2$"], v=["35", "10", "70", "20"],
  ans="(1440/180+2)*((1440/180+2)-3)/2")
Q(ANG, "08", "A", RP, r"En un polígono regular, cada ángulo interior mide el cuádruple de cada ángulo exterior. ¿Cuántos lados "
  r"tiene?", ["$10$", "$8$", "$9$", "$12$"], 0,
  ["", "resuelve con el triple", "se equivoca al despejar", "usa el quíntuple"], v=["10", "8", "9", "12"], ans="360/(180/5)")
Q(ANG, "07", "A", RP, r"Dos rectas paralelas son cortadas por una transversal. Dos ángulos conjugados internos miden $3x+15^\circ$ y "
  r"$5x-3^\circ$. ¿Cuánto mide el mayor de ellos?", [r"$102^\circ$", r"$78^\circ$", r"$21^\circ$", r"$90^\circ$"], 0,
  ["", "da el menor", "da el valor de $x$", "supone que son iguales"], v=["102", "78", "21", "90"], ans="5*21-3")
Q(ANG, "05", "A", RP, r"Tres ángulos consecutivos completan una vuelta alrededor de un punto y sus medidas están en la razón "
  r"$2:3:4$. ¿Cuánto mide el suplemento del menor?", [r"$100^\circ$", r"$80^\circ$", r"$140^\circ$", r"$10^\circ$"], 0,
  ["", "da el menor", "usa $180^\\circ$ para la vuelta", "da el complemento"], v=["100", "80", "140", "10"], ans="180-360*2/9")
Q(ANG, "06", "A", RE, r"Si $x$ es la medida de un ángulo obtuso, ¿qué expresión representa el complemento de su suplemento?",
  [r"$x-90^\circ$", r"$90^\circ-x$", r"$180^\circ-x$", r"$270^\circ-x$"], 0,
  ["", "resta en el orden inverso", "da solo el suplemento", "suma en vez de restar"],
  v=["x-90", "90-x", "180-x", "270-x"], ans="90-(180-x)")
Q(ANG, "06", "A", AR, r"Se puede determinar la medida del ángulo $\alpha$ si:\newline (1) $\alpha$ y $\beta$ son complementarios.\newline "
  r"(2) $\beta$ mide $20^\circ$ más que $\alpha$.",
  ["(1) por sí sola.", "(2) por sí sola.", "Ambas juntas, (1) y (2).", "Se requiere información adicional."], 2,
  ["falta la relación entre $\\alpha$ y $\\beta$", "falta la suma de los ángulos", "", "con ambas: $\\alpha=35^\\circ$"],
  fijo=True, ok=(90 - 20) / 2 == 35)
Q(ANG, "06", "A", RP, r"El suplemento de un ángulo es el quíntuple de su complemento. ¿Cuánto mide el ángulo?",
  [r"$67{,}5^\circ$", r"$22{,}5^\circ$", r"$45^\circ$", r"$112{,}5^\circ$"], 0,
  ["", "da el complemento", "supone ángulos iguales", "da el suplemento"], v=["67.5", "22.5", "45", "112.5"], ans="270/4")
Q(ANG, "09", "A", AR, r"Considera las siguientes afirmaciones:" + afirm(
    "La suma de dos ángulos agudos siempre es un ángulo agudo.",
    "El suplemento de un ángulo agudo siempre es obtuso.",
    "Los ángulos opuestos por el vértice siempre son iguales.") + r"\newline ¿Cuál(es) es (son) verdadera(s)?",
  ["Solo II y III", "Solo III", "Solo I y III", "I, II y III"], 0,
  ["", "II también es verdadera", "I es falsa: $50^\\circ+60^\\circ=110^\\circ$", "I es falsa"],
  fijo=True, ok=50 + 60 > 90 and 180 - 89 > 90, manual=True)


# =====================================================================================================================
# Triángulos (7° básico): preguntas difíciles
# =====================================================================================================================
def f_cadena():
    A, C = (0, 0), (5.0, 0)
    a, c = math.radians(70), math.radians(35)
    AB = 5.0 * math.sin(c) / math.sin(math.radians(75))
    B = (AB * math.cos(a), AB * math.sin(a))
    M = ((B[0] + C[0]) / 2, (B[1] + C[1]) / 2)
    dx, dy = C[0] - B[0], C[1] - B[1]
    D = (M[0] + M[1] * dy / dx, 0)  # pie de la simetral de BC sobre AC (y = 0)
    P = dict(A=A, B=B, C=C, D=D)
    return tz([coord(**P), "\\draw (A) -- (C); \\draw[l1] (A) -- (B); \\draw[l1] (B) -- (D); \\draw[l1] (D) -- (C);",
               "\\draw (B) -- (C);", angulo("C", "A", "B", P, "x", radio="5mm"), vertices({k: P[k] for k in "ABC"}, 0.3),
               f"\\node[inner sep=1pt] at {pt((D[0], D[1] - 0.32))} {{$D$}};"], 0.8)


def f_altura_bisectriz():
    a, b = 70, 30
    AB = 5.0
    AC = AB * math.sin(math.radians(b)) / math.sin(math.radians(180 - a - b))
    A, B = (0, 0), (AB, 0)
    C = polar(a, AC)
    H = (C[0], 0)
    t = AC / (AC + math.dist(B, C))
    D = (AB * t, 0)
    P = dict(A=A, B=B, C=C, H=H, D=D)
    return tz([coord(**P), poligono("ABC"), "\\draw[aux] (C) -- (H); \\draw (C) -- (D);", recto("C", "H", "B"),
               angulo("H", "C", "D", P, "x", radio="9mm"), vertices({k: P[k] for k in "ABC"}, 0.3),
               f"\\node[inner sep=1pt] at {pt((H[0], -0.32))} {{$H$}};", f"\\node[inner sep=1pt] at {pt((D[0], -0.32))} {{$D$}};"], 0.8)


Q(TRI, "04", "A", RP, r"En el triángulo $ABC$, el punto $D$ está sobre $\overline{AC}$ y se cumple $AB=BD=DC$ (marcas iguales). Si "
  r"$\angle ABC=75^\circ$, ¿cuánto mide el ángulo $x=\angle BAC$?" + fig(TRI, f_cadena()),
  [r"$70^\circ$", r"$35^\circ$", r"$75^\circ$", r"$52{,}5^\circ$"], 0,
  ["", "da $\\angle ACB$", "copia el ángulo dado", "reparte $105^\\circ$ en partes iguales"],
  v=["70", "35", "75", "52.5"], ans="2*(180-75)/3")
Q(TRI, "03", "A", RP, r"En el triángulo $ABC$, $\angle BAC=50^\circ$. Las bisectrices de los ángulos exteriores en $B$ y en $C$ se "
  r"cortan en el punto $E$. ¿Cuánto mide $\angle BEC$?", [r"$65^\circ$", r"$115^\circ$", r"$130^\circ$", r"$25^\circ$"], 0,
  ["", "usa las bisectrices interiores", "da la suma de los otros dos ángulos", "da la mitad de $\\angle A$"],
  v=["65", "115", "130", "25"], ans="90-50/2")
Q(TRI, "04", "A", RP, r"En el triángulo isósceles $ABC$, $AB=AC$ y $\angle BAC=40^\circ$. El punto $D$ está sobre $\overline{AB}$ y "
  r"cumple $CD=CB$. ¿Cuánto mide $\angle ACD$?", [r"$30^\circ$", r"$40^\circ$", r"$70^\circ$", r"$20^\circ$"], 0,
  ["", "da $\\angle BCD$", "da un ángulo basal", "divide $40^\\circ$ por $2$"], v=["30", "40", "70", "20"], ans="70-(180-2*70)")
Q(TRI, "05", "A", AR, r"Dos lados de un triángulo isósceles miden $4$ cm y $9$ cm. ¿Cuál es su perímetro?",
  ["$22$ cm", "$17$ cm", "$17$ cm o $22$ cm", "$13$ cm"], 0,
  ["", "con lados $4$, $4$ y $9$ no se forma triángulo", "$4+4<9$: solo vale $22$", "olvida el tercer lado"],
  ok=4 + 4 < 9 and 4 + 9 > 9, fijo=True)
Q(TRI, "06", "A", AR, r"¿Cuál de las siguientes informaciones NO garantiza que dos triángulos sean congruentes?",
  ["Sus tres ángulos son respectivamente iguales.", "Sus tres lados son respectivamente iguales.",
   "Dos lados y el ángulo comprendido son respectivamente iguales.", "Un lado y sus dos ángulos adyacentes son respectivamente iguales."], 0,
  ["", "es el criterio LLL", "es el criterio LAL", "es el criterio ALA"], manual=True)
Q(TRI, "06", "A", AR, r"Los segmentos $\overline{AE}$ y $\overline{BD}$ se cortan en $C$, que es punto medio de ambos. ¿Qué criterio "
  r"permite afirmar que $\triangle ABC\cong\triangle EDC$?", ["LAL", "LLL", "AAA", "ALA"], 0,
  ["", "no se conocen los terceros lados", "AAA no es un criterio de congruencia", "solo se conoce un ángulo"], manual=True)
Q(TRI, "03", "A", RP, r"En el triángulo $ABC$, $\angle A=x+10^\circ$, $\angle B=2x-20^\circ$ y el ángulo exterior en $C$ mide "
  r"$140^\circ$. ¿Cuánto mide el menor ángulo interior del triángulo?", [r"$40^\circ$", r"$50^\circ$", r"$60^\circ$", r"$80^\circ$"], 0,
  ["", "da el valor de $x$", "da $\\angle A$", "da $\\angle B$"], v=["40", "50", "60", "80"], ans="180-140")
Q(TRI, "07", "A", RP, r"Dos de los ángulos exteriores de un triángulo (uno por vértice) miden $110^\circ$ y $130^\circ$. ¿Cuánto mide el "
  r"ángulo interior del tercer vértice?", [r"$60^\circ$", r"$120^\circ$", r"$70^\circ$", r"$50^\circ$"], 0,
  ["", "da el ángulo exterior", "da un interior conocido", "da otro interior conocido"], v=["60", "120", "70", "50"],
  ans="180-(360-110-130)")
Q(TRI, "05", "A", RP, r"Los lados de un triángulo miden $x$, $x+3$ y $12$ cm, donde $x$ es un número natural. ¿Cuál es el menor "
  r"valor posible de $x$?", ["$5$", "$4$", "$9$", "$6$"], 0,
  ["", "con $4$: $4+7<12$", "usa $x+3>12$", "no prueba con $5$"], v=["5", "4", "9", "6"], ans="9//2+1")
Q(TRI, "03", "A", RP, r"En el triángulo $ABC$, $\angle A=70^\circ$ y $\angle B=30^\circ$. Desde $C$ se trazan la altura "
  r"$\overline{CH}$ y la bisectriz $\overline{CD}$. ¿Cuánto mide el ángulo $x$ entre ellas?" + fig(TRI, f_altura_bisectriz()),
  [r"$20^\circ$", r"$40^\circ$", r"$10^\circ$", r"$50^\circ$"], 0,
  ["", "resta los ángulos sin dividir", "divide de más", "da la mitad de $\\angle C$ más $10^\\circ$"],
  v=["20", "40", "10", "50"], ans="(70-30)/2")
