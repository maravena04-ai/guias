"""Geometría (2): semejanza, transformaciones isométricas y la evaluación de ángulos y transformaciones (3° medio).

Las medidas pasan al enunciado; las figuras llevan solo nombres y marcas. Las imágenes en cuadrícula se calculan con
las reglas de cada transformación (celda de esquina inferior izquierda (x, y)), y la alternativa correcta se comprueba
comparando conjuntos de celdas.
"""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from evaluaciones_docente_datos import AR, MO, RE, RP, Q, fig, afirm, combo
from geo_dibujo import angulo, coord, paneles_cuadricula, cuadricula, poligono, punto, recto, rot, tz, vertices

SEM, HOM, ISO = "1M-GEO-SEM", "1M-GEO-HOM", "8B-GEO-ISO"
S4 = "Guía de entrenamiento PAES M1 Semejanza y proporcionalidad de figuras"
S5 = "Guía de ejercitación PAES M1 Transformaciones isométricas"
S6 = "Evaluación Ángulos en la circunferencia y transformaciones isométricas, 3° medio"
ROM4 = ["I", "II", "III", "IV"]


# =====================================================================================================================
# 4) Semejanza y proporcionalidad (PAES M1)
# =====================================================================================================================
def f_dos_triangulos(marcas=False):
    P = dict(A=(0, 0), B=(3.2, 0), C=(1.0, 2.0), D=(4.6, 0), E=(8.6, 0), F=(5.85, 2.5))
    out = [coord(**P), poligono("ABC"), poligono("DEF"),
           vertices({k: P[k] for k in "ABC"}, 0.32), vertices({k: P[k] for k in "DEF"}, 0.32)]
    if marcas:
        out += [angulo("B", "A", "C", P, "", "angf", "4mm"), angulo("E", "D", "F", P, "", "angf", "4mm"),
                angulo("C", "B", "A", P, "", "angx", "4mm"), angulo("F", "E", "D", P, "", "angx", "4mm")]
    return tz(out, 0.72)


def f_sombras():
    P = dict(A=(0, 0), B=(0, 1.6), C=(2, 0), D=(3.4, 0), E=(3.4, 6.0), F=(10.9, 0))
    return tz([coord(**P), "\\draw[very thick] (B) -- (A);", "\\draw[thick, naranjo] (B) -- (C);",
               "\\draw[very thick, verde!50!black] (D) -- (E);", "\\draw[thick, naranjo] (E) -- (F);",
               "\\draw (-0.5,0) -- (11.4,0);", recto("B", "A", "C"), recto("E", "D", "F"),
               "\\node[inner sep=1pt] at (0,2.15) {\\small persona};", "\\node[inner sep=1pt] at (2.6,3.0) {$h$};",
               "\\node[inner sep=1pt] at (3.4,6.45) {\\small árbol};"], 0.5)


Q(SEM, "03", "B", AR, r"Un triángulo tiene lados de $4$, $6$ y $8$ unidades, y otro tiene lados de $6$, $9$ y $12$ unidades. "
  r"Un estudiante afirma que son semejantes. ¿Cuál argumento justifica correctamente la afirmación?",
  ["Los perímetros de ambos triángulos son iguales.", "Las razones entre los tres pares de lados homólogos son iguales.",
   "Dos lados de cada triángulo tienen medidas pares.", "Los lados del segundo triángulo miden $2$ unidades más que los del primero."],
  1, ["los perímetros son $18$ y $27$", "", "la paridad no tiene relación con la semejanza", "no es cierto para todos los lados"],
  S4, ok=4 / 6 == 6 / 9 == 8 / 12, manual=True)
Q(SEM, "01", "B", RE, r"Se sabe que $\triangle ABC\sim\triangle DEF$, respetando el orden indicado. ¿Cuál relación debe "
  r"cumplirse necesariamente?" + fig(SEM, f_dos_triangulos()),
  [r"$\dfrac{AB}{EF}=\dfrac{BC}{DE}$", r"$\dfrac{AC}{DE}=\dfrac{BC}{DF}$", r"$\dfrac{AB}{DF}=\dfrac{AC}{DE}$",
   r"$\dfrac{AB}{DE}=\dfrac{BC}{EF}=\dfrac{AC}{DF}$"], 3,
  ["empareja lados no homólogos", "empareja lados no homólogos", "empareja lados no homólogos", ""], S4, manual=True)
Q(SEM, "03", "M", AR, r"En los triángulos de la figura, $\angle A=\angle D=52^\circ$ y $\angle B=\angle E=71^\circ$. Camila afirma "
  r"que esta información basta para asegurar que son semejantes. Tomás señala que sería necesario conocer al menos un "
  r"lado. ¿Quién tiene razón?" + fig(SEM, f_dos_triangulos(True)),
  ["Camila, porque dos pares de ángulos homólogos iguales permiten aplicar el criterio AA.",
   "Tomás, porque toda semejanza requiere conocer al menos un par de lados.",
   "Tomás, porque los triángulos podrían tener distinto tercer ángulo.",
   "Camila, porque los triángulos necesariamente tienen el mismo perímetro."], 0,
  ["", "el criterio AA no usa lados", "el tercer ángulo mide $57^\\circ$ en ambos", "semejantes no implica igual perímetro"],
  S4, manual=True)
Q(SEM, "01", "B", RP, r"Una aplicación cambia el tamaño de una imagen manteniendo su forma. La imagen original mide $18$ cm de "
  r"ancho y $12$ cm de alto. Si la nueva imagen mide $13{,}5$ cm de ancho, ¿cuál debe ser su alto?",
  ["$8$ cm", "$8{,}5$ cm", "$9$ cm", "$10$ cm"], 2,
  ["redondea mal la razón", "resta la diferencia de anchos a medias", "", "resta mal"], S4,
  v=["8", "8.5", "9", "10"], ans="12*13.5/18")
Q(SEM, "03", "M", RE, r"¿Cuál de los siguientes pares de triángulos, dados por las medidas de sus lados, son semejantes por el "
  r"criterio LLL?", [r"$3,\ 4,\ 6$ y $6,\ 8,\ 13$", r"$4,\ 6,\ 8$ y $6,\ 9,\ 12$", r"$5,\ 7,\ 8$ y $10,\ 15,\ 16$",
                     r"$6,\ 8,\ 10$ y $9,\ 12,\ 16$"], 1,
  ["$13\\neq 2\\cdot 6$", "", "$15\\neq 2\\cdot 7$", "$16\\neq 1{,}5\\cdot 10$"], S4,
  ok=4 / 6 == 6 / 9 == 8 / 12 and 6 / 3 != 13 / 6 and 15 / 7 != 2 and 16 / 10 != 1.5)
Q(SEM, "03", "M", AR, r"En dos triángulos, el ángulo comprendido entre los lados de $6$ y $9$ unidades del primero mide "
  r"$60^\circ$, igual que el ángulo comprendido entre los lados de $10$ y $15$ unidades del segundo. ¿Cuál es la "
  r"justificación más adecuada para concluir que son semejantes?",
  ["Tienen un ángulo igual y un par de lados distintos.", "Sus lados conocidos tienen una diferencia constante.",
   "Tienen dos lados proporcionales, aunque el ángulo no interviene.",
   "Los dos pares de lados que forman el ángulo son proporcionales y el ángulo comprendido es igual."], 3,
  ["no es un criterio de semejanza", "las diferencias son $4$ y $6$", "el criterio LAL necesita el ángulo comprendido", ""],
  S4, ok=6 / 10 == 9 / 15, manual=True)
Q(SEM, "02", "M", AR, r"Una figura $F$ se amplía para obtener una figura semejante $G$. Un lado de $F$ que mide $8$ cm "
  r"corresponde a uno de $12$ cm en $G$, y el área de $F$ es $40$ cm$^2$. ¿Cuál afirmación sobre $G$ es correcta?",
  ["Su área es $60$ cm$^2$, porque las áreas cambian en la misma razón que los lados.",
   "Su área es $80$ cm$^2$, porque el aumento del lado es de $4$ cm.",
   r"Su área es $90$ cm$^2$, porque el factor lineal es $\frac32$ y el área cambia por $\left(\frac32\right)^2$.",
   "Su área es $120$ cm$^2$, porque se multiplica $40$ por $3$."], 2,
  ["olvida elevar al cuadrado la razón", "relaciona el aumento con el área", "", "multiplica por un factor sin sentido"],
  S4, ok=40 * (12 / 8) ** 2 == 90)
Q(SEM, "02", "M", RE, r"Dos polígonos semejantes tienen perímetros de $36$ cm y $54$ cm. Un estudiante propone que, si un lado "
  r"del primero mide $10$ cm, su homólogo en el segundo mide $15$ cm. ¿Cuál expresión valida directamente su propuesta?",
  [r"$\dfrac{54}{36}=\dfrac{15}{10}$", r"$\dfrac{54-36}{10}=15$", r"$\dfrac{36}{54}=\dfrac{15}{10}$", r"$\dfrac{54}{36}=\dfrac{10}{15}$"], 0,
  ["", "usa la diferencia de perímetros", "invierte una de las razones", "invierte una de las razones"], S4, ok=54 / 36 == 15 / 10)
Q(SEM, "01", "B", RE, r"Dos rectángulos son semejantes: el primero mide $12$ de base y $8$ de altura, y el segundo mide $18$ de "
  r"base y $x$ de altura. Sofía calcula $x=8\cdot\dfrac{18}{12}$. ¿Qué representa el cociente $\dfrac{18}{12}$ en su "
  r"procedimiento?", ["La razón entre las áreas.", "La razón entre las alturas.", "La diferencia entre los perímetros.",
                      "La razón de semejanza del primer rectángulo al segundo."], 3,
  ["la razón de áreas es el cuadrado", "son las bases, no las alturas", "es un cociente, no una diferencia", ""], S4, manual=True)
Q(SEM, "02", "M", RE, r"Una figura se reduce con un factor de semejanza $k=0{,}6$. ¿Por cuánto se multiplican su perímetro y su "
  r"área, respectivamente?", [r"Perímetro $\times 0{,}36$; área $\times 0{,}6$", r"Perímetro $\times 0{,}6$; área $\times 0{,}36$",
                             r"Perímetro $\times 1{,}2$; área $\times 0{,}6$", r"Perímetro $\times 0{,}6$; área $\times 1{,}2$"], 1,
  ["intercambia los factores", "", "duplica el factor", "duplica el factor en el área"], S4, ok=round(0.6 ** 2, 2) == 0.36)
Q(SEM, "03", "M", AR, r"Para decidir si $\triangle ABC$ y $\triangle DEF$ son semejantes se sabe que $AB=6$, $AC=9$, $DE=10$, "
  r"$DF=15$ y $\angle A=\angle D$. ¿Cuál información es innecesaria para aplicar el criterio que corresponde?",
  [r"La medida $AB=6$.", r"La medida $DF=15$.", "La longitud del tercer lado de cada triángulo.", r"La igualdad $\angle A=\angle D$."], 2,
  ["se necesita para la razón", "se necesita para la razón", "", "es el ángulo comprendido del criterio LAL"], S4, manual=True)
Q(SEM, "02", "M", RP, r"Se construyen dos diseños semejantes. El área del primero es $64$ cm$^2$ y la del segundo es $100$ cm$^2$. "
  r"¿Cuál es la razón entre las longitudes homólogas del primer diseño y del segundo?",
  ["$4:5$", "$5:4$", "$16:25$", "$8:100$"], 0,
  ["", "invierte la razón", "da la razón de las áreas", "saca la raíz solo al área del primer diseño"], S4,
  v=["4/5", "5/4", "16/25", "8/100"], ans="sqrt(64/100)",
  nota="En la guía original había dos pares de alternativas equivalentes («4:5» con «8:10» y «16:25» con «32:50»); "
       "«8:10» se cambió por «5:4» y «32:50» por «8:100».")
Q(SEM, "07", "M", AR, r"Se amplía un triángulo manteniendo su forma. En el original, dos lados miden $10$ cm y $14$ cm, y en la "
  r"ampliación el lado homólogo al de $10$ cm mide $15$ cm. Para el lado homólogo al de $14$ cm, Ana propone $19$ cm, Bruno "
  r"$21$ cm y Carla $24$ cm. ¿Quién propone un valor compatible con la semejanza?", ["Ana", "Bruno", "Carla", "Ninguno"], 1,
  ["suma $5$ cm como al otro lado", "", "suma $10$ cm", "sí hay un valor correcto"], S4, ok=14 * 15 / 10 == 21, fijo=True)
Q(SEM, "03", "B", AR, r"Un triángulo tiene lados de $7$, $5$ y $6$ unidades, y otro tiene lados de $14$, $10$ y $12$ unidades. "
  r"¿Cuál conclusión se obtiene directamente de esta información?",
  ["Los triángulos son congruentes.", "Solo se puede asegurar que tienen igual perímetro.",
   "No se puede establecer relación porque no se conocen ángulos.",
   "Son semejantes, pues los tres pares de lados homólogos mantienen la misma razón."], 3,
  ["los lados no son iguales", "los perímetros son $18$ y $36$", "el criterio LLL no usa ángulos", ""], S4,
  ok=14 / 7 == 10 / 5 == 12 / 6, manual=True)
Q(SEM, "02", "M", RE, r"Dos figuras semejantes tienen razón de áreas $9:16$, de la menor a la mayor. ¿Cuál es la razón entre sus "
  r"longitudes homólogas?", ["$9:16$", "$9:4$", "$3:4$", "$3:8$"], 2,
  ["repite la razón de áreas", "mezcla los números", "", "divide por $2$ en vez de sacar raíz"], S4,
  v=["9/16", "9/4", "3/4", "3/8"], ans="sqrt(9/16)")
Q(SEM, "07", "B", MO, r"Una fotografía de $24$ cm de ancho y $16$ cm de alto se imprimirá con $39$ cm de ancho, conservando su "
  r"proporción. El precio depende solo del área impresa. ¿Cuál debe ser la altura de la nueva fotografía?",
  ["$26$ cm", "$28$ cm", "$30$ cm", "$32$ cm"], 0,
  ["", "suma la diferencia de anchos a medias", "aproxima mal la razón", "duplica la altura"], S4,
  v=["26", "28", "30", "32"], ans="16*39/24")
Q(HOM, "06", "B", MO, r"En un plano urbano a escala $1:25.000$, la distancia en línea recta entre una estación y un hospital es "
  r"$7{,}2$ cm. Una ruta vehicular entre ambos lugares mide $2{,}4$ km. ¿Cuál es la distancia real en línea recta?",
  ["$0{,}18$ km", "$18$ km", "$2{,}4$ km", "$1{,}8$ km"], 3,
  ["convierte mal las unidades", "convierte mal las unidades", "usa la ruta vehicular", ""], S4,
  v=["0.18", "18", "2.4", "1.8"], ans="7.2*25000/100000")
Q(HOM, "06", "B", MO, r"Una arquitecta construye una maqueta a escala $1:50$. En el edificio real, una ventana rectangular mide "
  r"$1{,}5$ m de ancho y $2$ m de alto. ¿Cuáles deben ser las dimensiones de la ventana en la maqueta?",
  ["$1{,}5$ cm por $2$ cm", "$3$ cm por $4$ cm", "$7{,}5$ cm por $10$ cm", "$30$ cm por $40$ cm"], 1,
  ["no aplica la escala", "", "divide por $20$", "divide por $5$"], S4, v=["1.5", "3", "7.5", "30"], ans="150/50")
Q(SEM, "07", "M", RP, r"Una pantalla tiene formato $16:9$ (ancho : alto). Hay tres modelos con ese formato: $P$ de $96$ cm de ancho, "
  r"$Q$ de $120$ cm y $R$ de $144$ cm. Si la altura no puede superar los $70$ cm, ¿cuál es el modelo de mayor ancho que "
  r"cabe?", [r"$P$, porque su altura es $54$ cm.", r"$R$, porque su altura es $64$ cm.", r"$Q$, porque su altura es $67{,}5$ cm.",
             r"$R$, porque el ancho no afecta la altura."], 2,
  ["cabe, pero no es el de mayor ancho", "la altura de $R$ es $81$ cm", "", "la altura depende del ancho"], S4,
  ok=120 * 9 / 16 == 67.5 <= 70 < 144 * 9 / 16, manual=True,
  nota="En la alternativa A la guía decía que la altura de $P$ es $60$ cm; se corrigió a $54$ cm.")
Q(SEM, "07", "B", MO, r"En un logotipo, dos segmentos miden $8$ cm y $14$ cm. En la versión ampliada, semejante a la original, el "
  r"primero mide $12$ cm. ¿Cuánto debe medir el segundo segmento en la versión ampliada?",
  ["$21$ cm", "$18$ cm", "$20$ cm", "$24$ cm"], 0, ["", "suma $4$ cm", "aproxima mal", "multiplica por $\\frac{12}{7}$"], S4,
  v=["21", "18", "20", "24"], ans="14*12/8")
Q(SEM, "02", "M", AR, r"Dos señales de tránsito son semejantes. La pequeña tiene $0{,}64$ m$^2$ de área y la grande se obtiene "
  r"multiplicando todas las longitudes por $1{,}5$. ¿Cuál afirmación sobre el área de la señal grande es correcta?",
  [r"Es $0{,}96$ m$^2$, porque el área se multiplica por $1{,}5$.", r"Es $1{,}28$ m$^2$, porque se duplica el área.",
   r"Es $1{,}92$ m$^2$, porque el área se multiplica por $1{,}5+1{,}5$.", r"Es $1{,}44$ m$^2$, porque el área se multiplica por $1{,}5^2$."], 3,
  ["olvida elevar al cuadrado", "duplica en vez de elevar", "suma el factor", ""], S4, ok=abs(0.64 * 1.5 ** 2 - 1.44) < 1e-12,
  nota="En la alternativa C la guía decía $2{,}16$ m$^2$, que no corresponde a $0{,}64\\cdot3$; se cambió por $1{,}92$ m$^2$.")
Q(HOM, "06", "M", MO, r"En una imagen satelital a escala $1:5.000$, una zona rectangular mide $4$ cm por $7$ cm. ¿Cuál es el área "
  r"real de la zona?", ["$7.000$ m$^2$", "$70.000$ m$^2$", "$140.000$ m$^2$", "$700.000$ m$^2$"], 1,
  ["convierte mal las unidades", "", "duplica el área", "convierte mal las unidades"], S4,
  v=["7000", "70000", "140000", "700000"], ans="200*350")
Q(SEM, "07", "M", MO, r"A la misma hora, una persona de $1{,}6$ m de estatura proyecta una sombra de $2$ m y un árbol proyecta una "
  r"sombra de $7{,}5$ m. Si los rayos solares se consideran paralelos, ¿qué altura $h$ tiene el árbol?" + fig(SEM, f_sombras()),
  ["$5{,}4$ m", "$5{,}8$ m", "$6$ m", "$6{,}4$ m"], 2, ["resta mal", "suma la diferencia de sombras", "", "aproxima mal"], S4,
  v=["5.4", "5.8", "6", "6.4"], ans="1.6*7.5/2")
Q(HOM, "06", "B", MO, r"En el plano de una vivienda, a escala $1:100$, un dormitorio rectangular mide $3{,}6$ cm por $4{,}2$ cm. "
  r"El cielo del dormitorio está a $2{,}4$ m de altura. ¿Cuál es el área real del piso del dormitorio?",
  ["$15{,}12$ m$^2$", "$10{,}08$ m$^2$", "$36{,}29$ m$^2$", "$151{,}2$ m$^2$"], 0,
  ["", "usa la altura del cielo", "multiplica también por la altura", "convierte mal las unidades"], S4,
  v=["15.12", "10.08", "36.29", "151.2"], ans="3.6*4.2",
  nota="Se cambió la alternativa C ($36{,}42$ por $36{,}29$) para que corresponda a un error de cálculo identificable.")
Q(SEM, "01", "M", RE, r"Una imagen de $1.200\times800$ píxeles se publicará sin recortarla ni deformarla. ¿Cuál de los siguientes "
  r"tamaños conserva la semejanza con la imagen original?",
  [r"$900\times650$", r"$750\times480$", r"$600\times450$", r"$750\times500$"], 3,
  ["la razón no es $3:2$", "la razón no es $3:2$", "la razón es $4:3$", ""], S4,
  ok=750 / 500 == 1200 / 800 and 900 / 650 != 1.5 and 750 / 480 != 1.5 and 600 / 450 != 1.5)
Q(SEM, "02", "A", RP, r"Dos piezas metálicas semejantes tienen áreas de $225$ cm$^2$ y $400$ cm$^2$. En la pieza menor, una "
  r"perforación está a $12$ cm de uno de los bordes. ¿A qué distancia del borde correspondiente debe estar la perforación "
  r"en la pieza mayor?", ["$15$ cm", "$16$ cm", "$18$ cm", "$21{,}3$ cm"], 1,
  ["suma la diferencia de raíces", "", "usa la razón $\\frac32$", "usa la razón de áreas"], S4,
  v=["15", "16", "18", "21.3"], ans="12*sqrt(400/225)")
Q(SEM, "07", "M", AR, r"Una etiqueta rectangular mide $10$ cm por $6$ cm y se quiere una etiqueta semejante de $15$ cm de ancho. "
  r"¿Cuál análisis es correcto?", [r"Debe medir $8$ cm de alto, porque el ancho aumentó $5$ cm y el alto debe aumentar $2$ cm.",
                                   r"Debe medir $10$ cm de alto, porque ambas dimensiones deben aumentar $5$ cm.",
                                   r"Debe medir $9$ cm de alto, porque ambas dimensiones se multiplican por $\frac{15}{10}$.",
                                   "Cualquier alto sirve, porque todas las etiquetas son rectangulares."], 2,
  ["suma en vez de multiplicar", "suma en vez de multiplicar", "", "no todos los rectángulos son semejantes"], S4,
  ok=6 * 15 / 10 == 9, manual=True)
Q(HOM, "06", "M", RP, r"Una maqueta de un automóvil está a escala $1:18$. El automóvil real mide $4{,}5$ m de largo y $1{,}8$ m de "
  r"ancho, y la caja para guardar la maqueta mide $27$ cm por $12$ cm por dentro. Sin considerar la altura, ¿cuál conclusión "
  r"es correcta?", [r"Cabe, porque la maqueta mide $25$ cm de largo y $10$ cm de ancho.", r"No cabe, porque la maqueta mide $81$ cm de largo.",
                    r"Cabe, porque la maqueta mide $18$ cm de largo y $7{,}2$ cm de ancho.", r"No cabe, porque su ancho es $18$ cm."], 0,
  ["", "multiplica por $18$", "usa la escala al revés", "confunde la escala con el ancho"], S4,
  ok=450 / 18 == 25 <= 27 and 180 / 18 == 10 <= 12, manual=True)
Q(SEM, "02", "M", AR, r"En un videojuego, al pasar del nivel 1 al nivel 2 de zoom, un polígono se transforma en otro semejante y "
  r"su perímetro aumenta de $48$ a $72$ unidades. Un programador afirma: «como el perímetro aumentó un $50\%$, el área "
  r"también aumentó un $50\%$». ¿Cuál evaluación es correcta?",
  ["Es correcta, porque perímetro y área cambian siempre en la misma proporción.",
   r"Es incorrecta, porque el área debería aumentar un $100\%$.", r"Es correcta, porque el factor de semejanza es $0{,}5$.",
   r"Es incorrecta, porque el factor lineal es $1{,}5$ y el área se multiplica por $2{,}25$."], 3,
  ["el área cambia con el cuadrado", "duplica el porcentaje", "el factor es $1{,}5$", ""], S4, ok=(72 / 48) ** 2 == 2.25, manual=True)
Q(SEM, "07", "A", AR, r"Un plano rectangular de $84$ cm de ancho por $60$ cm de alto se imprimirá sin deformarlo. La impresora "
  r"admite un ancho máximo de $63$ cm y una altura máxima de $48$ cm. Se consideran estas estrategias:" + afirm(
      r"Reducir ambas dimensiones al $75\%$.", r"Usar $63$ cm de ancho y $48$ cm de alto.",
      r"Usar $60$ cm de ancho y conservar la razón original.") + r"\newline ¿Cuál estrategia produce la impresión de mayor "
  r"tamaño posible sin deformar el plano ni exceder los límites?",
  ["Solo I", "Solo II", "Solo III", "II y III producen el mismo tamaño máximo."], 0,
  ["", "II deforma el plano: $63:48\\neq 84:60$", "III cumple, pero queda más pequeña", "II deforma el plano"], S4,
  fijo=True, ok=84 * 0.75 == 63 and 60 * 0.75 == 45 <= 48 and 63 / 48 != 84 / 60,
  nota="En la guía la alternativa correcta decía «I»; se escribió «Solo I» para que las cuatro tengan la misma forma.")


# =====================================================================================================================
# 5) Transformaciones isométricas (PAES M1). Celdas por su esquina inferior izquierda.
# =====================================================================================================================
def horario(c):  # 90° horario: (x,y) -> (y,-x); la celda (x,y) pasa a (y,-x-1)
    return {(y, -x - 1) for x, y in c}


def antihorario(c):
    return {(-y - 1, x) for x, y in c}


def refl_x(c):
    return {(x, -y - 1) for x, y in c}


def refl_yx(c):
    return {(y, x) for x, y in c}


def central(c):
    return {(-x - 1, -y - 1) for x, y in c}


def celdas(t):
    return {tuple(int(v) for v in p.split("/")) for p in t.split(",")}


def grilla(enunciado, original, regla, opciones, dif, hab, err, sub, extra=""):
    o = celdas(original)
    ops = [celdas(t) for t in opciones]
    k = [i for i, c in enumerate(ops) if c == regla(o)]
    assert len(k) == 1, enunciado
    Q(ISO, sub, dif, hab, enunciado + extra + fig(ISO, paneles_cuadricula(sorted(o), [sorted(c) for c in ops], lim=6,
                                                                         s_orig=0.28, s_op=0.23)),
      ROM4, k[0], err, S5, fijo=True, ok=True)


grilla(r"La figura está formada por cinco cuadrados de lado $1$. Si se rota $90^\circ$ en sentido horario con centro en el "
       r"origen, ¿cuál opción representa correctamente su imagen?", "-5/1,-5/2,-5/3,-4/1,-3/1", horario,
       ["-5/-4,-5/-3,-5/-2,-4/-2,-3/-2", "2/-2,3/-2,4/-4,4/-3,4/-2", "1/2,1/3,1/4,2/4,3/4", "-4/-5,-3/-5,-2/-5,-2/-4,-2/-3"],
       "M", RE, ["refleja respecto del eje $x$", "rota $180^\\circ$", "", "rota en sentido antihorario"], "05")
grilla(r"La figura escalonada está formada por cuadrados de lado $1$. Si se rota $90^\circ$ en sentido antihorario con centro "
       r"en el origen, ¿cuál opción representa correctamente su imagen?", "1/-4,2/-4,3/-4,1/-3,1/-2,2/-2", antihorario,
       ["-4/-4,-4/-3,-4/-2,-3/-2,-2/-3,-2/-2", "-4/1,-4/2,-4/3,-3/3,-2/3,-2/2", "1/1,1/2,1/3,2/1,2/3,3/3", "1/1,1/2,2/1,3/1,3/2,3/3"],
       "A", RP, ["usa la regla del giro horario", "rota $180^\\circ$", "refleja sin rotar", ""], "05")
grilla(r"La figura con forma de «T» está formada por cinco cuadrados de lado $1$. Si se refleja respecto del eje $x$, ¿cuál "
       r"opción representa correctamente su imagen?", "1/3,2/3,3/3,2/2,2/1", refl_x,
       ["-4/3,-3/1,-3/2,-3/3,-2/3", "-4/-4,-3/-4,-3/-3,-3/-2,-2/-4", "1/-3,2/-3,3/-4,3/-3,3/-2", "1/-4,2/-4,2/-3,2/-2,3/-4"],
       "M", RE, ["refleja respecto del eje $y$", "aplica simetría central", "rota en vez de reflejar", ""], "03")
grilla(r"La figura escalonada se refleja respecto de la recta $y=x$. ¿Cuál opción representa correctamente su imagen?",
       "1/1,2/1,2/2,3/2,3/3", refl_yx,
       ["1/-2,2/-3,2/-2,3/-4,3/-3", "-4/-4,-4/-3,-3/-3,-3/-2,-2/-2", "1/1,1/2,2/2,2/3,3/3", "-4/3,-3/2,-3/3,-2/1,-2/2"],
       "A", RP, ["refleja respecto del eje $x$", "aplica simetría central", "", "refleja respecto del eje $y$"], "03")
grilla(r"Se aplica una simetría central con centro en el origen a la figura. ¿Cuál opción representa correctamente su imagen?",
       "1/1,1/2,2/1,3/1,3/2", central,
       ["-4/-3,-4/-2,-3/-2,-2/-3,-2/-2", "-4/1,-4/2,-3/1,-2/1,-2/2", "1/-3,1/-2,2/-2,3/-3,3/-2", "-3/1,-3/3,-2/1,-2/2,-2/3"],
       "M", RE, ["", "refleja respecto del eje $y$", "refleja respecto del eje $x$", "rota $90^\\circ$"], "04")
grilla(r"La figura del segundo cuadrante se somete a una simetría central respecto del origen, que equivale a una rotación de "
       r"$180^\circ$. ¿Cuál opción representa la imagen correcta?", "-5/1,-4/1,-3/1,-5/2,-5/3,-4/3", central,
       ["1/2,1/3,1/4,2/4,3/3,3/4", "2/-2,3/-4,3/-2,4/-4,4/-3,4/-2", "2/1,3/1,3/3,4/1,4/2,4/3", "-4/-5,-4/-4,-3/-5,-2/-5,-2/-4,-2/-3"],
       "A", AR, ["rota $90^\\circ$ horario", "", "refleja respecto del eje $y$", "refleja respecto del eje $x$"], "04")


def f_traslacion(c1, c2, r1, r2):
    out = [cuadricula(sorted(celdas(c1)), 6, otras=sorted(celdas(c2)))]
    out += [f"\\node[font=\\small] at {r1[0]} {{${r1[1]}$}};", f"\\node[font=\\small] at {r2[0]} {{${r2[1]}$}};"]
    return tz(out, 0.32)


Q(ISO, "02", "M", MO, r"La figura pixelada aparece en dos posiciones, $A$ y $B$, con la misma forma y orientación, por lo que el "
  r"cambio corresponde a una traslación. ¿Qué vector describe el desplazamiento desde $A$ hasta $B$?"
  + fig(ISO, f_traslacion("-5/-3,-4/-3,-3/-3,-5/-1,-4/-1,-3/-1,-4/-2", "2/1,3/1,4/1,2/3,3/3,4/3,3/2",
                          ((-3.5, -3.75), "A"), ((3.5, 4.75), "B"))),
  ["$(7,-4)$", "$(7,4)$", "$(-7,4)$", "$(4,7)$"], 1,
  ["cambia el signo vertical", "", "resta en el orden inverso", "intercambia las componentes"], S5,
  v=["7-4*1000", "7+4*1000", "-7+4*1000", "4+7*1000"], ans="(2-(-5))+(1-(-3))*1000")
Q(ISO, "02", "M", MO, r"La figura con forma de flecha aparece en la posición $P$ y luego en la posición $P'$, sin cambiar su "
  r"orientación. ¿Cuál es el vector de la traslación que lleva $P$ hasta $P'$?"
  + fig(ISO, f_traslacion("1/-3,2/-3,3/-3,3/-2,3/-4", "-4/3,-3/3,-2/3,-2/4,-2/2", ((2.5, -4.55), "P"), ((-3.5, 5.6), "P'"))),
  ["$(-5,6)$", "$(5,6)$", "$(-6,5)$", "$(6,-5)$"], 0,
  ["", "olvida que se mueve hacia la izquierda", "intercambia las componentes", "invierte el vector"], S5,
  v=["-5+6*1000", "5+6*1000", "-6+5*1000", "6-5*1000"], ans="(-4-1)+(3-(-3))*1000")


def puntos(ps):  # coordenadas como número único para comprobar con 'v'
    return "+".join(f"({x})*{10 ** (2 * i)}+({y})*{10 ** (2 * i + 1)}" for i, (x, y) in enumerate(ps))


def ah(p):
    return (-p[1], p[0])


def h(p):
    return (p[1], -p[0])


Q(ISO, "06", "A", RP, r"El punto $P(-5,2)$ se rota $90^\circ$ en sentido horario con centro en el origen y luego se rota "
  r"$180^\circ$ con el mismo centro. ¿Cuáles son las coordenadas de su imagen final?",
  ["$(-2,5)$", "$(2,5)$", "$(-2,-5)$", "$(5,-2)$"], 2,
  ["cambia mal los signos", "aplica solo el primer giro", "", "intercambia mal las coordenadas"], S5,
  ok=(lambda p: (-p[0], -p[1]))(h((-5, 2))) == (-2, -5))
Q(ISO, "05", "M", RE, r"El triángulo $ABC$ tiene vértices $A(1,2)$, $B(4,1)$ y $C(3,4)$. Después de una rotación de $180^\circ$ "
  r"con centro en el origen, ¿cuáles son las coordenadas de $A'$, $B'$ y $C'$?",
  [r"$A'(-2,1)$, $B'(-1,4)$, $C'(-4,3)$", r"$A'(-1,-2)$, $B'(-4,-1)$, $C'(-3,-4)$", r"$A'(1,-2)$, $B'(4,-1)$, $C'(3,-4)$",
   r"$A'(2,-1)$, $B'(1,-4)$, $C'(4,-3)$"], 1,
  ["rota $90^\\circ$ antihorario", "", "refleja respecto del eje $x$", "rota $90^\\circ$ horario"], S5, ok=True)
Q(ISO, "05", "M", AR, r"Un estudiante sostiene que una rotación de $270^\circ$ en sentido antihorario produce siempre el mismo "
  r"resultado que una rotación de $90^\circ$ en sentido horario, ambas con centro en el origen. ¿Cuál justificación es "
  r"correcta?", ["La afirmación es falsa, porque los sentidos de giro son distintos.",
                 r"La afirmación es verdadera, porque ambos giros difieren en $180^\circ$.",
                 "La afirmación es falsa, salvo para puntos ubicados sobre los ejes coordenados.",
                 r"La afirmación es verdadera, porque $270^\circ$ antihorario y $90^\circ$ horario llevan a la misma posición final."], 3,
  ["el sentido no impide que coincidan", "difieren en $360^\\circ$", "vale para todo punto", ""], S5, manual=True)
Q(ISO, "05", "A", RP, r"Una rotación con centro en el origen transforma $A(a,-4)$ en $A'(4,7)$. ¿Cuál es el valor de $a$ y qué "
  r"rotación se aplicó?", [r"$a=7$ y rotación de $90^\circ$ antihoraria", r"$a=-7$ y rotación de $90^\circ$ horaria",
                           r"$a=7$ y rotación de $90^\circ$ horaria", r"$a=-7$ y rotación de $180^\circ$"], 0,
  ["", "usa la regla horaria y fuerza $a$", "la regla horaria da $(-4,-7)$", "la rotación de $180^\\circ$ da $(7,4)$"], S5,
  ok=ah((7, -4)) == (4, 7))
Q(ISO, "05", "M", MO, r"La punta de una pieza mecánica está en $P(6,-2)$. El mecanismo gira alrededor del origen hasta que el punto "
  r"queda en $P'(2,6)$. ¿Qué giro modela este movimiento?",
  [r"$180^\circ$", r"$90^\circ$ en sentido horario", r"$90^\circ$ en sentido antihorario", r"$270^\circ$ en sentido antihorario"], 2,
  ["daría $(-6,2)$", "daría $(-2,-6)$", "", "equivale a $90^\\circ$ horario"], S5, ok=ah((6, -2)) == (2, 6))
Q(ISO, "03", "M", RE, r"El punto $A(-3,5)$ se refleja respecto de la recta $y=x$. ¿Cuál es su imagen $A'$?",
  ["$(-5,3)$", "$(5,3)$", "$(3,-5)$", "$(5,-3)$"], 3,
  ["cambia los signos al intercambiar", "olvida el signo", "refleja respecto de $y=-x$ mal", ""], S5, ok=True)
Q(ISO, "03", "A", RP, r"El triángulo $ABC$ tiene vértices $A(2,1)$, $B(5,1)$ y $C(3,4)$, y se refleja respecto del eje $y$. ¿Cuál es "
  r"el perímetro del triángulo imagen $A'B'C'$?", [r"$6+\sqrt{10}$", r"$3+\sqrt{10}+\sqrt{13}$", r"$3+2\sqrt{10}$", r"$6+\sqrt{13}$"], 1,
  ["calcula mal un lado", "", "supone isósceles", "calcula mal un lado"], S5,
  v=["6+sqrt(10)", "3+sqrt(10)+sqrt(13)", "3+2*sqrt(10)", "6+sqrt(13)"], ans="3+sqrt(1+9)+sqrt(4+9)")
Q(ISO, "03", "M", AR, r"Una reflexión respecto de la recta $y=-x$ transforma $P(a,b)$ en $P'(-b,-a)$. Si $P$ está sobre la recta "
  r"$y=-x$, ¿qué ocurre con su imagen?", [r"$P'=P$, porque los puntos del eje de reflexión permanecen fijos.",
                                          r"$P'$ queda siempre en el cuadrante opuesto.", r"$P'$ coincide con $(-a,-b)$.",
                                          r"$P'$ queda necesariamente en el origen."], 0,
  ["", "solo pasa con otros puntos", "eso es la simetría central", "solo si $P$ es el origen"], S5, manual=True)


def f_tri_plano():
    P = {"A": (-4, 2), "B": (-1, 5), "C": (2, 1)}
    return tz(["\\plano{-5}{3}{-1}{6}", "\\draw[line width=0.8pt] (-4,2) -- (-1,5) -- (2,1) -- cycle;",
               *[punto(p) for p in P.values()], vertices(P, 0.55)], 0.45)


Q(ISO, "03", "M", RE, r"En el plano cartesiano se muestra el triángulo $ABC$. Si se refleja respecto del eje $x$, ¿cuáles son las "
  r"coordenadas de su imagen?" + fig(ISO, f_tri_plano()),
  [r"$A'(4,-2)$, $B'(1,-5)$, $C'(-2,-1)$", r"$A'(4,2)$, $B'(1,5)$, $C'(-2,1)$", r"$A'(-4,2)$, $B'(-1,5)$, $C'(2,1)$",
   r"$A'(-4,-2)$, $B'(-1,-5)$, $C'(2,-1)$"], 3,
  ["aplica simetría central", "refleja respecto del eje $y$", "repite el triángulo original", ""], S5, ok=True)
Q(ISO, "04", "A", RP, r"Una simetría central con centro en el origen transforma $M(2a-1,5)$ en $M'(-7,-5)$. ¿Cuál es el valor de $a$?",
  ["$-4$", "$-3$", "$4$", "$3$"], 2, ["olvida el signo", "resuelve $2a-1=-7$", "", "resuelve mal la ecuación"], S5,
  v=["-4", "-3", "4", "3"], ans="(7+1)/2")
Q(ISO, "06", "A", RP, r"El punto $P(3,-2)$ se refleja respecto del eje $x$ y luego se rota $90^\circ$ en sentido antihorario con "
  r"centro en el origen. ¿Cuál es su posición final?", ["$(-2,3)$", "$(2,3)$", "$(-3,2)$", "$(3,-2)$"], 0,
  ["", "olvida un signo", "invierte el orden", "cree que vuelve al inicio"], S5, ok=ah((3, 2)) == (-2, 3))
Q(ISO, "06", "M", AR, r"A un punto $P(x,y)$ se le aplica una reflexión respecto del eje $x$ y luego una reflexión respecto del eje "
  r"$y$. ¿Qué transformación única produce el mismo resultado?",
  [r"Una rotación de $90^\circ$ en sentido horario.", r"Una rotación de $180^\circ$ con centro en el origen.",
   r"Una reflexión respecto de $y=x$.", r"Una traslación de vector $(-x,-y)$."], 1,
  ["daría $(y,-x)$", "", "daría $(y,x)$", "un vector no puede depender del punto"], S5, manual=True)
Q(ISO, "06", "A", RP, r"El punto $A(-2,5)$ se rota $90^\circ$ en sentido horario respecto del origen y luego se refleja respecto de la "
  r"recta $y=x$. ¿Cuál es su posición final?", ["$(2,-5)$", "$(5,-2)$", "$(2,5)$", "$(-5,2)$"], 2,
  ["cambia los signos", "intercambia mal", "", "invierte el orden de las transformaciones"], S5,
  ok=(lambda p: (p[1], p[0]))(h((-2, 5))) == (2, 5))
Q(ISO, "06", "A", MO, r"Un robot parte desde $P(1,4)$. Su programa ejecuta, en este orden, una traslación de vector $(3,-2)$, una "
  r"rotación de $180^\circ$ con centro en el origen y una reflexión respecto del eje $x$. ¿En qué posición termina?",
  ["$(-4,-2)$", "$(4,-2)$", "$(4,2)$", "$(-4,2)$"], 3,
  ["olvida la reflexión", "refleja respecto del eje $y$", "olvida la rotación", ""], S5, ok=(-(1 + 3), (4 - 2)) == (-4, 2))
Q(ISO, "06", "M", RP, r"Una figura se rota $90^\circ$ en sentido antihorario y luego $270^\circ$ en el mismo sentido, ambas veces con "
  r"centro en el origen. ¿Cuál afirmación describe la transformación compuesta?",
  [r"Equivale a una rotación de $180^\circ$.", "La figura vuelve exactamente a su posición inicial.",
   r"Equivale a una reflexión respecto del eje $x$.", r"Equivale a una rotación de $90^\circ$ en sentido horario."], 1,
  ["resta los ángulos", "", "una composición de giros no es reflexión", "resta mal los ángulos"], S5, ok=(90 + 270) % 360 == 0, manual=True)
Q(ISO, "06", "A", RP, r"El triángulo de vértices $A(1,1)$, $B(4,1)$ y $C(2,3)$ se refleja respecto de $y=x$ y luego se rota $90^\circ$ "
  r"en sentido horario con centro en el origen. ¿Cuáles son las coordenadas finales?",
  [r"$A''(1,-1)$, $B''(4,-1)$, $C''(2,-3)$", r"$A''(1,1)$, $B''(4,1)$, $C''(2,3)$", r"$A''(-1,-1)$, $B''(-4,-1)$, $C''(-2,-3)$",
   r"$A''(-1,1)$, $B''(-1,4)$, $C''(-3,2)$"], 0,
  ["", "cree que vuelve al inicio", "aplica simetría central", "rota en sentido contrario"], S5,
  ok=[h((y, x)) for x, y in [(1, 1), (4, 1), (2, 3)]] == [(1, -1), (4, -1), (2, -3)])
Q(ISO, "05", "M", MO, r"En un programa de animación, un objeto ubicado en $P(-4,-1)$ debe terminar en $P'(1,-4)$ mediante una única "
  r"rotación con centro en el origen. ¿Qué instrucción debe programarse?",
  [r"Rotar $270^\circ$ en sentido antihorario.", r"Rotar $90^\circ$ en sentido horario.", r"Rotar $180^\circ$.",
   r"Rotar $90^\circ$ en sentido antihorario."], 3,
  ["equivale a $90^\\circ$ horario", "daría $(-1,4)$", "daría $(4,1)$", ""], S5, ok=ah((-4, -1)) == (1, -4))
Q(ISO, "05", "A", RP, r"El triángulo $ABC$ tiene vértices $A(-1,2)$, $B(3,2)$ y $C(1,5)$. Una rotación con centro en el origen lleva "
  r"$A$ a $(2,1)$ y $B$ a $(2,-3)$. ¿Dónde queda $C'$?", ["$(5,1)$", "$(-5,1)$", "$(5,-1)$", "$(-1,-5)$"], 2,
  ["intercambia sin cambiar signo", "usa el giro antihorario", "", "aplica simetría central"], S5,
  ok=h((-1, 2)) == (2, 1) and h((3, 2)) == (2, -3) and h((1, 5)) == (5, -1))
Q(ISO, "04", "M", AR, r"Una transformación lleva $A(2,5)$ a $A'(-2,-5)$ y $B(-3,1)$ a $B'(3,-1)$. Camila afirma que es una simetría "
  r"central respecto del origen; Diego afirma que es una rotación de $180^\circ$ respecto del origen. ¿Quién tiene razón?",
  ["Ambos, porque las dos descripciones corresponden a la misma transformación.",
   r"Solo Diego, porque una rotación de $180^\circ$ cambia ambos signos.", "Solo Camila, porque una simetría central no es una rotación.",
   "Ninguno, porque los segmentos correspondientes deberían ser perpendiculares."], 0,
  ["", "la simetría central también cambia ambos signos", "la simetría central es un giro de $180^\\circ$",
   "eso ocurre en un giro de $90^\\circ$"], S5, manual=True)
Q(ISO, "05", "A", MO, r"En un programa de diseño se rota el cuadrilátero de vértices $A(1,1)$, $B(5,1)$, $C(4,4)$ y $D(1,3)$ en $90^\circ$ "
  r"en sentido antihorario con centro en el origen. ¿Cuál es el área de la figura obtenida?",
  ["$8$ u$^2$", "$10$ u$^2$", "$9$ u$^2$", "$12$ u$^2$"], 2, ["se equivoca al descomponer", "aproxima por un rectángulo",
                                                             "", "da el rectángulo que la contiene"], S5,
  v=["8", "10", "9", "12"], ans="(1*1-5*1+5*4-4*1+4*3-1*4+1*1-1*3)/2")
Q(ISO, "06", "A", RE, r"Una transformación lleva $A(4,2)$ a $A'(-2,-4)$ y $B(-1,3)$ a $B'(-3,1)$. ¿Cuál regla representa la "
  r"transformación?", [r"$(x,y)\mapsto(-y,x)$", r"$(x,y)\mapsto(-y,-x)$", r"$(x,y)\mapsto(-x,-y)$", r"$(x,y)\mapsto(y,-x)$"], 1,
  ["sirve para un punto, no para ambos", "", "no da $(-2,-4)$", "no da $(-2,-4)$"], S5,
  ok=[(-p[1], -p[0]) for p in [(4, 2), (-1, 3)]] == [(-2, -4), (-3, 1)] and (-3, -1) != (-2, -4))
Q(ISO, "06", "A", RP, r"Una figura se somete sucesivamente, respecto del origen, a una reflexión respecto del eje $y$, una rotación de "
  r"$90^\circ$ en sentido antihorario y una reflexión respecto de la recta $y=x$. ¿Cuál transformación única equivale a la "
  r"composición?", ["La identidad: cada punto vuelve a su posición inicial.", r"Una rotación de $90^\circ$ en sentido horario.",
                    r"Una reflexión respecto del eje $x$.", r"Una rotación de $180^\circ$."], 3,
  ["cree que las reflexiones se anulan", "omite una reflexión", "se equivoca en un paso", ""], S5,
  ok=(lambda p: (p[1], p[0]))(ah((-2, 7))) == (-2, -7))


# =====================================================================================================================
# 6) Evaluación Ángulos en la circunferencia y transformaciones isométricas (preguntas sin imagen)
# =====================================================================================================================
Q(ISO, "02", "B", RP, r"Al punto $A(1,5)$ se le aplica una traslación y su imagen es $A'(3,6)$. ¿Qué vector de traslación se aplicó?",
  ["$T(2,-1)$", "$T(-2,-1)$", "$T(2,1)$", "$T(-2,1)$"], 2, ["equivoca un signo", "resta en el orden inverso", "", "equivoca un signo"],
  S6, v=["2-1*100", "-2-1*100", "2+1*100", "-2+1*100"], ans="(3-1)+(6-5)*100")
Q(ISO, "05", "M", RP, r"Al triángulo de vértices $A(1,2)$, $B(3,-1)$ y $C(6,0)$ se le aplica una rotación de $90^\circ$ en sentido "
  r"antihorario con centro en el origen. ¿Cuáles son las coordenadas de $B'$?",
  ["$B'(3,-1)$", "$B'(1,3)$", "$B'(-1,-3)$", "$B'(-3,1)$"], 1,
  ["repite el punto", "", "rota en sentido horario", "aplica simetría central"], S6, ok=ah((3, -1)) == (1, 3),
  nota="Se agregó «en sentido antihorario», que la pregunta original no indicaba.")
Q(ISO, "06", "M", RP, r"Al segmento de extremos $A(0,-3)$ y $B(-4,8)$ se le aplica una reflexión respecto del eje $x$ y luego una "
  r"reflexión respecto del eje $y$. ¿Cuáles son las nuevas coordenadas de sus extremos?",
  [r"$A'(0,3)$ y $B'(4,8)$", r"$A'(0,-3)$ y $B'(-4,-8)$", r"$A'(0,-3)$ y $B'(4,8)$", r"$A'(0,3)$ y $B'(4,-8)$"], 3,
  ["olvida un signo en $B$", "aplica solo una reflexión", "olvida un signo", ""], S6, ok=(-(-4), -8) == (4, -8) and (0, 3) == (0, 3))
Q(ISO, "06", "M", RP, r"El punto $A(-2,5)$ se traslada según el vector $T(1,-1)$ y luego se refleja respecto del eje $x$. ¿Qué punto "
  r"se obtiene?", ["$(-1,4)$", "$(-3,6)$", "$(-3,-6)$", "$(-1,-4)$"], 3,
  ["olvida la reflexión", "resta el vector", "resta el vector y refleja", ""], S6, ok=(-2 + 1, -(5 - 1)) == (-1, -4))
Q(ISO, "07", "B", RE, r"¿Cuántos ejes de simetría tiene un rectángulo que no es cuadrado?", ["$2$", "$4$", "$6$", "$8$"], 0,
  ["", "cuenta también las diagonales", "confunde con el hexágono", "cuenta lados y vértices"], S6, ok=True, manual=True,
  nota="Se agregó «que no es cuadrado», porque el cuadrado también es un rectángulo y tiene 4 ejes.")
Q(ISO, "07", "M", AR, r"¿Con cuál de los siguientes polígonos regulares NO es posible teselar completamente el plano?",
  ["Triángulo equilátero", "Cuadrado", "Hexágono regular", "Pentágono regular"], 3,
  ["$6\\cdot 60^\\circ=360^\\circ$", "$4\\cdot 90^\\circ=360^\\circ$", "$3\\cdot 120^\\circ=360^\\circ$", ""], S6,
  ok=360 % 60 == 0 and 360 % 90 == 0 and 360 % 120 == 0 and 360 % 108 != 0,
  nota="En la original había tres figuras que sí teselan (triángulo isósceles, cuadrilátero y hexágono regular); se "
       "reformuló para que haya una sola respuesta.")
Q(ISO, "07", "A", AR, r"Considera el cuadrilátero de vértices $A(0,-5)$, $B(5,0)$, $C(3,0)$ y $D(0,-3)$. ¿Cuál(es) de las siguientes "
  r"afirmaciones es (son) verdadera(s)?" + afirm("El cuadrilátero es un trapecio isósceles.",
                                                 "Tiene un único eje de simetría, que pasa por el origen.",
                                                 "Su centro de simetría es la intersección de sus diagonales."),
  ["Solo I y II", "Solo I y III", "Solo II y III", "I, II y III"],
  combo([True, True, False], ["Solo I y II", "Solo I y III", "Solo II y III", "I, II y III"]),
  ["", "un trapecio isósceles no tiene centro de simetría", "I es verdadera", "III es falsa"], S6, fijo=True,
  ok=(0 + 5) / (5 - 0) == (0 + 3) / (3 - 0) and abs(-5 - -3) == abs(5 - 3), manual=True)
Q(ISO, "06", "M", RP, r"Al punto $A(0,-1)$ se le aplican dos traslaciones consecutivas y se obtiene $A''(5,9)$. ¿Cuál de las siguientes "
  r"opciones describe correctamente esas traslaciones?",
  [r"$T_1(-1,-5)$ y $T_2(4,10)$", r"$T_1(3,2)$ y $T_2(2,9)$", r"$T_1(1,5)$ y $T_2(4,5)$", r"$T_1(2,3)$ y $T_2(4,7)$"], 2,
  ["suman $(3,5)$", "suman $(5,11)$", "", "suman $(6,10)$"], S6,
  v=["3+5*100", "5+11*100", "5+10*100", "6+10*100"], ans="5+10*100")
Q(ISO, "06", "M", RP, r"Al punto $A(3,4)$ se le aplica una rotación de $90^\circ$ en sentido antihorario con centro en el origen y "
  r"luego una traslación $T(5,-2)$. ¿Cuál es el punto que se obtiene?", ["$(1,6)$", "$(6,4)$", "$(11,-3)$", "$(1,1)$"], 3,
  ["equivoca la segunda coordenada", "rota mal", "rota en sentido horario y suma mal", ""], S6,
  ok=(ah((3, 4))[0] + 5, ah((3, 4))[1] - 2) == (1, 1), nota="Se agregó «en sentido antihorario», que la original no indicaba.")
Q(ISO, "03", "B", RE, r"El triángulo de vértices $A(2,0)$, $B(2,7)$ y $C(5,4)$ se refleja respecto del eje $y$. ¿Cuáles son los "
  r"vértices del triángulo imagen?",
  [r"$A'(0,0)$, $B'(0,7)$, $C'(2,4)$", r"$A'(2,0)$, $B'(2,-7)$, $C'(5,-4)$", r"$A'(-2,0)$, $B'(2,7)$, $C'(5,4)$",
   r"$A'(-2,0)$, $B'(-2,7)$, $C'(-5,4)$"], 3,
  ["traslada en vez de reflejar", "refleja respecto del eje $x$", "refleja solo un vértice", ""], S6, ok=True,
  nota="En la original las alternativas A y B eran iguales; la B se cambió por la reflexión respecto del eje $x$.")
Q(ISO, "01", "B", AR, r"¿Cuál de las siguientes afirmaciones es FALSA?",
  ["En toda transformación isométrica las medidas de los lados no cambian.", "Si una figura se traslada según un vector, su área no varía.",
   r"Una simetría central respecto del origen es lo mismo que una rotación de $90^\circ$.",
   r"Si un punto $(x,y)$ se refleja respecto del eje $y$, se obtiene $(-x,y)$."], 2,
  ["es verdadera", "es verdadera", "", "es verdadera"], S6, manual=True)
Q(ISO, "03", "M", AR, r"En una reflexión respecto de una recta (simetría axial), ¿cuál(es) de las siguientes afirmaciones es (son) "
  r"verdadera(s)?" + afirm("La figura y su imagen tienen sentidos de recorrido opuestos (horario y antihorario).",
                           "La figura y su imagen siempre se pueden superponer mediante una traslación o una rotación.",
                           "La figura y su imagen son congruentes."),
  ["Solo I", "Solo III", "Solo I y III", "I, II y III"],
  combo([True, False, True], ["Solo I", "Solo III", "Solo I y III", "I, II y III"]),
  ["III también es verdadera", "I también es verdadera", "", "II es falsa: la reflexión invierte la orientación"], S6,
  fijo=True, manual=True,
  nota="En la original eran verdaderas I y III, combinación que no estaba entre las alternativas; se ajustaron las opciones.")
Q(ISO, "05", "A", RP, r"El triángulo de vértices $A(-2,0)$, $B(2,0)$ y $C(0,2)$ se rota $90^\circ$ en sentido antihorario con centro "
  r"en el punto $C$. ¿Cuáles son las nuevas coordenadas de $A$?", ["$(2,0)$", "$(-1,0)$", "$(0,0)$", "$(-2,4)$"], 0,
  ["", "se equivoca al rotar", "toma el punto medio", "rota en sentido horario"], S6,
  ok=(0 + 2, 2 - 2) == (2, 0),
  nota="Se agregó «en sentido antihorario» y la alternativa D se cambió por $(-2,4)$, la imagen con giro horario.")
