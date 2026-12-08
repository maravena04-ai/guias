"""Probabilidad y estadística: preguntas de alternativas de las evaluaciones y fichas de marcelo (02-12-2026).

Se quitaron las preguntas repetidas entre documentos, las que dependen de un gráfico ambiguo y las de desarrollo.
Los gráficos y tablas pasan al enunciado como datos (tabla con array), así que no llevan figura. Cada clave se
recalculó; cuando la original estaba mal o ninguna alternativa era correcta, se corrigió y quedó anotado en «nota».
"""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from evaluaciones_docente_datos import AR, MO, RE, RP, Q, afirm, combo

TABL, MTC, PROB7, POS, COMB8 = "7B-EST-TABL", "7B-EST-MTC", "7B-EST-PROB", "8B-EST-POS", "8B-EST-COMB"
PROB1, AGRU, COMB2, VAD, DISP, COND, BIN, NORM = ("1M-EST-PROB", "1M-EST-AGRU", "2M-EST-COMB", "2M-EST-VAD",
                                                  "3M-EST-DISP", "3M-EST-COND", "4M-EST-BIN", "4M-EST-NORM")
FA = "Evaluación N°3 Probabilidad, 3° y 4° medio"
FB = "Ficha de trabajo N°1 Estadística (tablas de frecuencias), 3° medio electivo"
FC = "Guía de ejercitación Medidas de tendencia central, 3° medio electivo"
FD = "Evaluación N°1 Medidas de tendencia central, 4° medio"
FE = "Evaluación N°3 Medidas de posición y dispersión, 3° medio"
FF = "Evaluación N°2 Medidas de posición y dispersión, 3° medio"
FG = "Ficha de trabajo N°4 Medidas de posición y dispersión, 3° medio"
FH = "Evaluación sumativa Técnicas de conteo, 4° medio"
FI = "Evaluación V.A.D. y distribución binomial, 3° medio"
FJ = "Evaluación Distribución normal, 3° medio"


def tabla(cab, filas):
    """Tabla de datos dentro del enunciado (array de KaTeX y LaTeX)."""
    cols = "|" + "c|" * len(cab)
    f = " \\\\ \\hline ".join(" & ".join(str(x) for x in fila) for fila in filas)
    c = " & ".join(f"\\text{{{x}}}" if not x.startswith("$") else x.strip("$") for x in cab)
    return f" \\newline $\\begin{{array}}{{{cols}}}\\hline {c} \\\\ \\hline {f} \\\\ \\hline\\end{{array}}$ \\newline "


ROM_SI = ["Solo I", "Solo II", "Solo III"]

# =====================================================================================================================
# Probabilidad
# =====================================================================================================================
Q(PROB7, "04", "B", AR, r"Respecto de la probabilidad clásica, ¿cuál de los siguientes enunciados es \underline{falso}?",
  ["La probabilidad de un evento imposible es $0$.", "La probabilidad de un evento seguro es $1$.",
   "La probabilidad de cualquier evento está entre $-1$ y $1$.",
   "La suma de las probabilidades de todos los casos elementales es $1$."], 2,
  ["es verdadero", "es verdadero", "", "es verdadero"], FA, manual=True)
Q(PROB7, "01", "B", RE, r"¿Cuál de los siguientes enunciados representa un evento seguro?",
  ["Lanzar un dado de seis caras y obtener un número mayor que $6$.",
   "Elegir al azar una vocal del conjunto $\\{a, e, i, o, u\\}$ y obtener una consonante.",
   "Que después del lunes venga el martes.", "Lanzar una moneda y obtener cruz."], 2,
  ["es imposible", "es imposible", "", "es posible, no seguro"], FA, manual=True)
Q(PROB7, "01", "B", RE, r"¿Cuál de los siguientes enunciados representa un suceso imposible?",
  ["Que una persona respire aire al caminar por la calle.", "Que una semana tenga más de $10$ días.",
   "Que un estudiante asista a clases un lunes.", "Que un animal beba agua para hidratarse."], 1,
  ["es seguro", "", "es posible", "es seguro"], FA, manual=True)
Q(PROB7, "03", "B", RP, r"En una caja hay $5$ pelotas del mismo tamaño: $2$ rojas, $2$ azules y $1$ verde. Si se extrae una al "
  r"azar, ¿cuál es la probabilidad de que sea roja?", [r"$\dfrac{1}{5}$", r"$\dfrac{2}{5}$", r"$\dfrac{3}{5}$", r"$\dfrac{1}{2}$"], 1,
  ["usa un solo caso favorable", "", "cuenta las que no son rojas", "compara rojas con no rojas mal"], FA,
  v=["1/5", "2/5", "3/5", "1/2"], ans="2/5")
Q(PROB7, "04", "B", RP, r"En una bolsa hay $8$ canicas: $3$ rojas, $2$ verdes y $3$ azules. Si se extrae una al azar, ¿cuál es la "
  r"probabilidad de que \textit{no} sea roja?", [r"$\dfrac{3}{8}$", r"$\dfrac{5}{8}$", r"$\dfrac{2}{5}$", r"$\dfrac{1}{3}$"], 1,
  ["da la probabilidad de roja", "", "compara verdes con no rojas", "compara mal"], FA,
  v=["3/8", "5/8", "2/5", "1/3"], ans="1-3/8")
Q(PROB1, "02", "M", RP, r"En una caja hay $12$ tarjetas numeradas del $1$ al $12$ y se extrae una al azar. ¿Cuál es la probabilidad "
  r"de que el número sea múltiplo de $2$ o múltiplo de $3$?", [r"$\dfrac{2}{3}$", r"$\dfrac{3}{4}$", r"$\dfrac{5}{6}$", r"$\dfrac{7}{12}$"], 0,
  ["", "suma sin restar los múltiplos de $6$ y cuenta mal", "suma sin restar los múltiplos de $6$", "cuenta mal los múltiplos"], FA,
  v=["2/3", "3/4", "5/6", "7/12"], ans="(6+4-2)/12",
  nota="En la original, $\\frac{9}{12}$ y $\\frac{3}{4}$ eran la misma fracción; $\\frac{9}{12}$ se cambió por $\\frac{5}{6}$.")
Q(PROB1, "02", "M", RP, r"En una rifa hay $20$ boletos numerados del $1$ al $20$ y se elige uno al azar. ¿Cuál es la probabilidad "
  r"de que el número sea múltiplo de $4$ o impar?", [r"$\dfrac{3}{4}$", r"$\dfrac{13}{20}$", r"$\dfrac{11}{20}$", r"$\dfrac{9}{20}$"], 0,
  ["", "cuenta mal los múltiplos de $4$", "resta una intersección que no existe", "cuenta mal"], FA,
  v=["3/4", "13/20", "11/20", "9/20"], ans="(5+10)/20")
Q(PROB1, "01", "B", RP, r"En una caja hay $10$ tarjetas numeradas del $1$ al $10$ y se extrae una al azar. ¿Cuál es la probabilidad "
  r"de que el número sea par \textit{y} mayor que $5$?", [r"$\dfrac{1}{2}$", r"$\dfrac{1}{4}$", r"$\dfrac{3}{10}$", r"$\dfrac{3}{4}$"], 2,
  ["da la probabilidad de par", "multiplica $\\frac12\\cdot\\frac12$", "", "suma en vez de intersectar"], FA,
  v=["1/2", "1/4", "3/10", "3/4"], ans="3/10")
Q(PROB1, "03", "M", RP, r"Se lanza una moneda y se extrae una carta al azar de un mazo inglés de $52$ cartas. ¿Cuál es la "
  r"probabilidad de obtener cruz en la moneda \textit{y} una carta de corazones?",
  [r"$\dfrac{1}{4}$", r"$\dfrac{1}{2}$", r"$\dfrac{1}{8}$", r"$\dfrac{1}{26}$"], 2,
  ["da solo la de corazones", "da solo la de la moneda", "", "usa una sola carta"], FA,
  v=["1/4", "1/2", "1/8", "1/26"], ans="1/2*13/52",
  nota="La respuesta correcta ($\\frac18$) no estaba entre las alternativas; se cambió $\\frac{1}{13}$ por $\\frac18$.")
Q(PROB1, "04", "M", RP, r"En una sala hay $10$ estudiantes: $4$ mujeres y $6$ hombres. Se eligen dos al azar, uno después del otro "
  r"y sin reposición. ¿Cuál es la probabilidad de que ambos sean mujeres?",
  [r"$\dfrac{2}{15}$", r"$\dfrac{4}{25}$", r"$\dfrac{3}{25}$", r"$\dfrac{2}{45}$"], 0,
  ["", "lo hace con reposición", "resta mal", "divide de más"], FA, v=["2/15", "4/25", "3/25", "2/45"], ans="4/10*3/9",
  nota="La alternativa $\\frac15$ se cambió por $\\frac{4}{25}$ (el error de hacerlo con reposición).")
Q(PROB1, "01", "B", RE, r"La tabla muestra cuántos estudiantes participaron en un taller de ciencias, según género. Si se elige un "
  r"estudiante al azar, ¿cuál es la probabilidad de que sea mujer y haya participado?"
  + tabla(["", "Participó", "No participó"], [["\\text{Hombres}", 8, 7], ["\\text{Mujeres}", 6, 9]]),
  [r"$\dfrac{5}{30}$", r"$\dfrac{7}{30}$", r"$\dfrac{8}{30}$", r"$\dfrac{6}{30}$"], 3,
  ["lee mal la tabla", "lee mal la tabla", "toma los hombres que participaron", ""], FA,
  v=["5/30", "7/30", "8/30", "6/30"], ans="6/30")
Q(PROB1, "02", "A", RP, r"La tabla muestra si los estudiantes que asistieron a una biblioteca eran de enseñanza básica o media y si "
  r"pidieron libros de matemáticas. Si se elige uno al azar, ¿cuál es la probabilidad de que sea de básica \textit{o} no haya "
  r"pedido libros de matemáticas?" + tabla(["", "Matemáticas", "Otro tipo"], [["\\text{Básica}", 6, 8], ["\\text{Media}", 7, 4]]),
  [r"$\dfrac{18}{25}$", r"$\dfrac{19}{25}$", r"$\dfrac{17}{25}$", r"$\dfrac{26}{25}$"], 0,
  ["", "cuenta uno de más", "cuenta uno de menos", "suma sin restar la intersección"], FA,
  v=["18/25", "19/25", "17/25", "26/25"], ans="(14+12-8)/25",
  nota="La alternativa $\\frac{20}{25}$ se cambió por $\\frac{26}{25}$ (el error de no restar la intersección).")
Q(PROB7, "03", "B", RP, r"En una bolsa hay $12$ caramelos: $5$ de menta, $4$ de frutilla y $3$ de limón. Si se extrae uno al azar, "
  r"¿cuál es la probabilidad de que sea de frutilla?", [r"$\dfrac{1}{4}$", r"$\dfrac{1}{3}$", r"$\dfrac{1}{2}$", r"$\dfrac{2}{5}$"], 1,
  ["toma los de limón", "", "compara mal", "compara frutilla con el resto mal"], FA, v=["1/4", "1/3", "1/2", "2/5"], ans="4/12")
Q(PROB7, "04", "B", AR, r"¿Cuál de las siguientes afirmaciones es una propiedad válida de la probabilidad clásica?",
  ["La probabilidad de un evento puede ser mayor que $1$ si hay muchos casos favorables.",
   "La probabilidad de un evento imposible es $1$.", "La probabilidad de un evento está siempre entre $0$ y $1$.",
   "La suma de los casos favorables y desfavorables siempre es cero."], 2,
  ["nunca supera $1$", "es $0$", "", "suman el total de casos"], FA, manual=True)
Q(PROB7, "04", "B", RE, r"En una encuesta a $120$ estudiantes sobre su música preferida, el $15\%$ eligió clásica, el $15\%$ "
  r"reggaetón, el $25\%$ rock y el $45\%$ pop. Si se elige un estudiante al azar, ¿cuál es la probabilidad de que prefiera rock "
  r"o pop?", [r"$\dfrac{3}{10}$", r"$\dfrac{1}{2}$", r"$\dfrac{7}{10}$", r"$\dfrac{3}{5}$"], 2,
  ["suma clásica y reggaetón", "redondea a la mitad", "", "suma mal"], FA, v=["3/10", "1/2", "7/10", "3/5"], ans="(25+45)/100",
  nota="El gráfico circular de la original se escribió como datos en el enunciado.")
Q(PROB7, "01", "M", AR, r"Considera las siguientes afirmaciones:" + afirm(
    "En el experimento «lanzar tres veces una moneda», el espacio muestral tiene $3$ elementos.",
    "En el experimento «lanzar dos monedas distintas», el espacio muestral tiene $6$ elementos.",
    "El suceso complementario del espacio muestral es el conjunto vacío.") + r"\newline ¿Cuál(es) es (son) verdadera(s)?",
  ["Solo II", "Solo III", "Solo II y III", "Ninguna de ellas"], 1,
  ["tiene $4$ elementos", "", "II es falsa", "III es verdadera"], FA, fijo=True, ok=2 ** 3 == 8 and 2 ** 2 == 4, manual=True)
Q(PROB1, "01", "A", AR, r"En el experimento «lanzar tres monedas», ¿cuál(es) de los siguientes pares son eventos mutuamente "
  r"excluyentes?" + afirm("«Obtener exactamente dos caras» y «obtener exactamente dos sellos».",
                          "«Obtener al menos una cara» y «obtener a lo más un sello».",
                          "«Obtener exactamente un sello» y «obtener al menos una cara»."),
  ["Solo I", "Solo II", "Solo I y III", "Ninguno de ellos"], 0,
  ["", "CCC cumple ambos", "CCS cumple ambos", "I sí son excluyentes"], FA, fijo=True, manual=True,
  nota="En la original solo el par I es excluyente y esa opción no estaba; se ajustaron las alternativas.")
Q(PROB1, "03", "M", RP, r"En una caja hay $5$ dulces de frutilla, $3$ de menta y $2$ de limón. Se extrae uno, se registra su sabor y "
  r"se devuelve; luego se extrae un segundo dulce. ¿Cuál es la probabilidad de que ambos sean de menta?",
  [r"$\dfrac{9}{100}$", r"$\dfrac{3}{10}$", r"$\dfrac{1}{15}$", r"$\dfrac{6}{10}$"], 0,
  ["", "da la de un solo dulce", "lo hace sin reposición", "suma las probabilidades"], FA,
  v=["9/100", "3/10", "1/15", "6/10"], ans="3/10*3/10", nota="Se cambiaron las alternativas $\\frac{9}{25}$ y $\\frac{9}{1000}$ por errores frecuentes.")
Q(COMB2, "07", "A", RP, r"En una prueba de $5$ preguntas de verdadero o falso, un estudiante responde todas al azar. ¿Cuál es la "
  r"probabilidad de que acierte exactamente $4$?", [r"$\dfrac{5}{32}$", r"$\dfrac{1}{16}$", r"$\dfrac{3}{8}$", r"$\dfrac{15}{32}$"], 0,
  ["", "olvida las $5$ posiciones del error", "cuenta mal", "cuenta mal los casos"], FA,
  v=["5/32", "1/16", "3/8", "15/32"], ans="5/32")
Q(COMB2, "07", "M", RP, r"Se lanza una moneda equilibrada tres veces. ¿Cuál es la probabilidad de obtener a lo más $2$ caras?",
  [r"$\dfrac{7}{8}$", r"$\dfrac{3}{8}$", r"$\dfrac{1}{2}$", r"$\dfrac{5}{8}$"], 0,
  ["", "cuenta solo exactamente $2$", "cree que es la mitad", "cuenta mal"], FA, v=["7/8", "3/8", "1/2", "5/8"], ans="1-1/8",
  nota="La alternativa $\\frac68$ se cambió por $\\frac58$.")
Q(PROB7, "07", "M", MO, r"En una urna con fichas azules, blancas, rojas y verdes, la probabilidad de sacar una ficha azul o blanca "
  r"es $0{,}4$. Si hay $15$ fichas y $7$ son verdes, ¿cuántas fichas son rojas?", ["$5$", "$4$", "$3$", "$2$"], 3,
  ["olvida restar las verdes", "resta mal", "resta mal", ""], FA, v=["5", "4", "3", "2"], ans="15-0.4*15-7")
Q(PROB1, "04", "M", RP, r"Se extraen dos cartas, una tras otra y sin reposición, de una baraja inglesa de $52$ cartas. ¿Cuál es la "
  r"probabilidad de que ambas sean de corazones?", [r"$\dfrac{1}{13}$", r"$\dfrac{1}{17}$", r"$\dfrac{1}{16}$", r"$\dfrac{1}{4}$"], 1,
  ["divide mal", "", "lo hace con reposición", "da la de una carta"], FA, v=["1/13", "1/17", "1/16", "1/4"], ans="13/52*12/51",
  nota="La alternativa $\\frac{1}{26}$ se cambió por $\\frac{1}{16}$ (con reposición).")
Q(COND, "01", "M", RP, r"En una feria científica participaron $60$ estudiantes: $40$ de media y $20$ de básica. Presentaron proyecto "
  r"$28$ de media y $8$ de básica. Si se elige al azar un estudiante que presentó proyecto, ¿cuál es la probabilidad de que sea de "
  r"media?", [r"$\dfrac{28}{36}$", r"$\dfrac{28}{60}$", r"$\dfrac{28}{40}$", r"$\dfrac{28}{48}$"], 0,
  ["", "usa el total de participantes", "condiciona a los de media", "suma mal"], FA,
  v=["28/36", "28/60", "28/40", "28/48"], ans="28/36")
Q(COND, "01", "M", RE, r"La tabla muestra cuántos estudiantes aprobaron una prueba de ciencias, según género. Si se elige al azar un "
  r"estudiante que aprobó, ¿cuál es la probabilidad de que sea mujer?"
  + tabla(["", "Aprobó", "No aprobó"], [["\\text{Hombres}", 20, 10], ["\\text{Mujeres}", 15, 5]]),
  [r"$\dfrac{15}{35}$", r"$\dfrac{20}{35}$", r"$\dfrac{15}{30}$", r"$\dfrac{15}{50}$"], 0,
  ["", "toma los hombres", "divide por los hombres", "usa el total"], FA, v=["15/35", "20/35", "15/30", "15/50"], ans="15/35")
Q(COND, "02", "M", RP, r"En una biblioteca, de $120$ estudiantes, $70$ leyeron ficción y $50$ no ficción; $30$ de los que leyeron "
  r"ficción también leyeron no ficción. ¿Cuál es la probabilidad de que un estudiante haya leído no ficción, dado que leyó ficción?",
  [r"$\dfrac{30}{70}$", r"$\dfrac{30}{50}$", r"$\dfrac{50}{120}$", r"$\dfrac{70}{120}$"], 0,
  ["", "condiciona al revés", "no condiciona", "no condiciona"], FA, v=["30/70", "30/50", "50/120", "70/120"], ans="30/70")

# =====================================================================================================================
# Tablas de frecuencias
# =====================================================================================================================
Q(TABL, "03", "B", RP, r"En una encuesta sobre el tiempo de espera en una fila (en minutos) se obtuvieron los datos $3$, $5$, $2$, "
  r"$7$, $3$, $5$, $6$, $7$, $3$, $5$. ¿Cuál es la frecuencia absoluta del número $5$?", ["$1$", "$2$", "$3$", "$4$"], 2,
  ["cuenta mal", "cuenta mal", "", "cuenta mal"], FB, v=["1", "2", "3", "4"], ans="3")
Q(TABL, "04", "M", AR, r"Se registraron las edades de $50$ personas en intervalos de $10$ años. ¿Qué medida permite conocer el "
  r"porcentaje de personas menores de $30$ años?", ["Frecuencia absoluta acumulada", "Frecuencia relativa",
                                                   "Frecuencia absoluta", "Frecuencia relativa porcentual acumulada"], 3,
  ["da cantidad, no porcentaje", "es de un solo intervalo", "es de un solo intervalo", ""], FB, manual=True,
  nota="La alternativa «Frecuencia relativa acumulada» se cambió por «Frecuencia absoluta» para que haya una sola respuesta.")
Q(TABL, "04", "B", RE, r"En una tabla de frecuencias, ¿qué columna indica el número acumulado de observaciones hasta un intervalo?",
  ["Frecuencia absoluta acumulada", "Frecuencia relativa acumulada", "Frecuencia relativa porcentual", "Frecuencia absoluta"], 0,
  ["", "da una proporción", "da un porcentaje", "no acumula"], FB, manual=True)
Q(TABL, "04", "B", AR, r"Si la frecuencia relativa porcentual de un intervalo es $25\%$, ¿qué significa?",
  ["Que $25$ personas pertenecen a ese intervalo.", "Que la frecuencia absoluta acumulada es $25$.",
   r"Que el $25\%$ del total de datos está en ese intervalo.", "Que hay $25$ valores distintos en ese intervalo."], 2,
  ["confunde porcentaje con cantidad", "confunde con la acumulada", "", "confunde con valores distintos"], FB, manual=True)
Q(TABL, "04", "M", RP, r"Dados los datos $12$, $15$, $18$, $12$, $14$, $15$, $17$, $12$, $15$, ¿cuál es la frecuencia absoluta "
  r"acumulada del número $15$?", ["$3$", "$5$", "$7$", "$9$"], 2,
  ["da la absoluta", "olvida el $14$", "", "da el total"], FB, v=["3", "5", "7", "9"], ans="3+1+3")
Q(TABL, "03", "B", RE, r"¿Cómo se calcula la frecuencia relativa de un valor o intervalo?",
  ["Dividiendo su frecuencia absoluta por el total de datos.", "Sumando todas las frecuencias absolutas.",
   "Restando la frecuencia acumulada del intervalo anterior.", "Multiplicando la frecuencia absoluta por $100$."], 0,
  ["", "da el total", "da la absoluta", "no divide por el total"], FB, manual=True)
Q(TABL, "04", "B", RE, r"Se registraron las alturas de $80$ estudiantes en intervalos de $5$ cm. ¿Cómo se calcula la frecuencia "
  r"relativa porcentual de un intervalo?", ["Multiplicando su frecuencia absoluta por $100$.",
                                            "Dividiendo su frecuencia absoluta por el total y multiplicando por $100$.",
                                            "Sumando todas las frecuencias relativas.", "Restando la relativa acumulada anterior."], 1,
  ["no divide por el total", "", "da $1$", "da la relativa"], FB, manual=True)
Q(TABL, "03", "B", AR, r"¿Qué se obtiene al sumar todas las frecuencias relativas de una tabla de frecuencias?",
  ["El total de datos.", "La frecuencia absoluta total.", r"$1$, o $100\%$.", "La moda."], 2,
  ["eso da la suma de las absolutas", "eso da la suma de las absolutas", "", "no tiene relación"], FB, manual=True,
  nota="La original decía «frecuencias relativas acumuladas»; se corrigió a «frecuencias relativas».")
Q(TABL, "04", "M", AR, r"Si la frecuencia relativa acumulada de un intervalo es $0{,}85$, ¿qué significa?",
  [r"Que el $85\%$ de los datos es menor o igual al límite superior del intervalo.", "Que hay $85$ datos en ese intervalo.",
   "Que la moda es $85$.", r"Que el número de datos del intervalo es el $85\%$ del total."], 0,
  ["", "confunde con cantidad", "no tiene relación", "confunde con la relativa"], FB, manual=True)
Q(TABL, "04", "B", RP, r"La tabla muestra las horas de estudio semanales de un grupo de estudiantes. ¿Cuántos estudian al menos $8$ "
  r"horas?" + tabla(["Horas", "Frecuencia"], [["0-4", 5], ["5-7", 7], ["8-10", 6], ["11-13", 5]]), ["$9$", "$11$", "$14$", "$16$"], 1,
  ["cuenta mal", "", "cuenta menos de $8$ mal", "cuenta mal"], FB, v=["9", "11", "14", "16"], ans="6+5")
Q(TABL, "03", "B", RP, r"Según la tabla, ¿cuál es la frecuencia relativa del intervalo $10$-$19$?"
  + tabla(["Intervalo", "Frecuencia"], [["0-9", 4], ["10-19", 6], ["20-29", 8], ["30-39", 2]]),
  ["$0{,}15$", "$0{,}20$", "$0{,}25$", "$0{,}30$"], 3, ["divide mal", "divide mal", "divide mal", ""], FB,
  v=["0.15", "0.20", "0.25", "0.30"], ans="6/20")
Q(MTC, "05", "B", RE, r"La tabla muestra la cantidad de libros leídos en un mes. ¿Cuál es la moda?"
  + tabla(["Libros", "Frecuencia"], [[0, 3], [1, 5], [2, 7], [3, 4], [4, 1]]), ["$1$", "$2$", "$3$", "$7$"], 1,
  ["lee mal la tabla", "", "lee mal", "da la frecuencia mayor, no el valor"], FB, v=["1", "2", "3", "7"], ans="2",
  nota="La alternativa $4$ se cambió por $7$ (el error de dar la frecuencia).")
Q(TABL, "04", "B", RP, r"Según la tabla, ¿cuál es la frecuencia absoluta acumulada del intervalo $15$-$19$?"
  + tabla(["Intervalo", "Frecuencia"], [["0-4", 2], ["5-9", 3], ["10-14", 5], ["15-19", 5]]), ["$5$", "$10$", "$13$", "$15$"], 3,
  ["da la absoluta", "acumula hasta el anterior", "suma mal", ""], FB, v=["5", "10", "13", "15"], ans="2+3+5+5")
Q(TABL, "04", "M", RP, r"Según la tabla, ¿cuál es aproximadamente la frecuencia relativa porcentual del intervalo $30$-$39$?"
  + tabla(["Intervalo", "Frecuencia"], [["0-9", 6], ["10-19", 8], ["20-29", 10], ["30-39", 4]]),
  [r"$12{,}4\%$", r"$14{,}3\%$", r"$20\%$", r"$25{,}3\%$"], 1, ["divide mal", "", "divide por $20$", "divide mal"], FB,
  v=["12.4", "14.3", "20", "25.3"], ans="round(4/28*100,1)", nota="La respuesta correcta ($14{,}3\\%$) no estaba; se cambió $15\\%$.")
Q(TABL, "03", "B", RP, r"¿Cuántos datos hay en total en la tabla?" + tabla(["Valor", "Frecuencia"], [[1, 6], [2, 7], [3, 5], [4, 8], [5, 4]]),
  ["$24$", "$30$", "$36$", "$40$"], 1, ["suma mal", "", "suma los valores", "suma mal"], FB, v=["24", "30", "36", "40"], ans="30")
Q(TABL, "05", "B", RE, r"La tabla muestra cuántas personas visitan un parque cada día. ¿Qué día tiene la mayor afluencia?"
  + tabla(["Día", "Frecuencia"], [["\\text{Lunes}", 25], ["\\text{Martes}", 30], ["\\text{Miércoles}", 40], ["\\text{Jueves}", 35],
                                   ["\\text{Viernes}", 50], ["\\text{Sábado}", 60], ["\\text{Domingo}", 70]]),
  ["Lunes", "Miércoles", "Viernes", "Domingo"], 3, ["es el menor", "lee mal", "lee mal", ""], FB, manual=True, ok=True)
Q(TABL, "04", "M", RP, r"Según la tabla, ¿cuál es la frecuencia relativa acumulada del intervalo $20$-$29$?"
  + tabla(["Intervalo", "Frecuencia"], [["0-9", 10], ["10-19", 20], ["20-29", 30], ["30-39", 40]]),
  ["$0{,}30$", "$0{,}60$", "$0{,}75$", "$0{,}90$"], 1, ["da la relativa, no la acumulada", "", "suma mal", "suma mal"], FB,
  v=["0.30", "0.60", "0.75", "0.90"], ans="60/100", nota="La alternativa $0{,}40$ se cambió por $0{,}30$.")
Q(TABL, "04", "M", RE, r"Según la tabla de frecuencias acumuladas, ¿cuántos datos están por debajo del intervalo $40$-$49$?"
  + tabla(["Intervalo", "Frec. acumulada"], [["0-9", 5], ["10-19", 12], ["20-29", 25], ["30-39", 45], ["40-49", 60]]),
  ["$18$", "$30$", "$45$", "$55$"], 2, ["resta mal", "resta mal", "", "suma mal"], FB, v=["18", "30", "45", "55"], ans="45")

# =====================================================================================================================
# Medidas de tendencia central
# =====================================================================================================================
Q(TABL, "01", "B", RE, r"En una encuesta se preguntó el nivel de satisfacción con plataformas digitales: «muy insatisfecho», "
  r"«insatisfecho», «neutral», «satisfecho» o «muy satisfecho». ¿Qué tipo de variable es?",
  ["Cuantitativa continua", "Cuantitativa discreta", "Cualitativa nominal", "Cualitativa ordinal"], 3,
  ["no es numérica", "no es numérica", "sus categorías tienen orden", ""], FC, manual=True)
Q(TABL, "01", "M", RE, r"En un estudio se registró la carrera que estudian, las horas diarias de estudio, si trabajan o no y la "
  r"cantidad de asignaturas reprobadas. ¿Cuál alternativa clasifica correctamente las variables?",
  [r"Carrera: cualitativa ordinal; horas: cuantitativa continua; trabaja: cualitativa nominal; reprobadas: cuantitativa continua.",
   r"Carrera: cualitativa nominal; horas: cuantitativa continua; trabaja: cualitativa nominal; reprobadas: cuantitativa discreta.",
   r"Carrera: cualitativa nominal; horas: cuantitativa discreta; trabaja: cualitativa ordinal; reprobadas: cuantitativa continua.",
   r"Carrera: cualitativa ordinal; horas: cuantitativa discreta; trabaja: cualitativa nominal; reprobadas: cualitativa ordinal."], 1,
  ["la carrera no tiene orden", "", "trabajar no tiene orden", "reprobadas es un conteo"], FC, manual=True)
Q(TABL, "09", "B", AR, r"En una encuesta a $100$ estudiantes sobre su medio de transporte, el $40\%$ usa transporte público, el $35\%$ "
  r"camina, el $15\%$ usa bicicleta y el $10\%$ automóvil. ¿Qué gráfico es el más adecuado para representar estos porcentajes?",
  ["Gráfico de barras agrupadas por intervalo", "Histograma", "Gráfico circular", "Polígono de frecuencias"], 2,
  ["no muestra partes de un todo", "es para datos agrupados", "", "es para datos agrupados"], FC, manual=True)
Q(TABL, "09", "B", AR, r"Una profesora organizó los puntajes de una prueba en intervalos y registró cuántos estudiantes hay en cada "
  r"uno. ¿Qué gráfico es el más adecuado?", ["Gráfico de barras separadas", "Gráfico circular", "Histograma", "Gráfico de puntos"], 2,
  ["es para categorías", "es para partes de un todo", "", "no agrupa en intervalos"], FC, manual=True)
Q(MTC, "01", "B", RP, r"Un apicultor anotó los litros de miel recolectados en $6$ días: $12{,}5$; $14$; $13{,}2$; $11{,}8$; $13{,}5$ y "
  r"$14{,}3$. ¿Cuál fue el promedio diario, aproximado a un decimal?", ["$13{,}1$", "$13{,}2$", "$13{,}3$", "$13{,}5$"], 1,
  ["redondea mal", "", "redondea mal", "toma la mediana"], FC, v=["13.1", "13.2", "13.3", "13.5"], ans="round(79.3/6,1)")
Q(MTC, "02", "B", RP, r"Un mecánico registró los minutos que tardó en cambiar el aceite a seis vehículos: $18$, $22$, $25$, $20$, $21$ "
  r"y $24$. ¿Cuál es la mediana?", ["$21{,}5$", "$22$", "$22{,}5$", "$23$"], 0,
  ["", "no ordena los datos", "ordena mal", "promedia mal"], FC, v=["21.5", "22", "22.5", "23"], ans="(21+22)/2")
Q(MTC, "03", "B", RP, r"Las tallas de zapatos vendidas en una semana fueron $38$, $40$, $39$, $38$, $41$, $38$ y $40$. ¿Cuál es la moda?",
  ["$38$", "$39$", "$40$", "$41$"], 0, ["", "da la mediana", "cuenta mal", "da el máximo"], FC, v=["38", "39", "40", "41"], ans="38")
Q(MTC, "05", "M", AR, r"Una librería vendió en seis días $42$, $48$, $50$, $45$, $48$ y $43$ libros. ¿Cuál(es) de las siguientes "
  r"afirmaciones es (son) verdadera(s)?" + afirm("La media es $46$.", "La moda es mayor que la mediana.", "La mediana es $46{,}5$."),
  ["Solo I", "Solo II", "Solo I y III", "I, II y III"], 3, ["II y III también", "I y III también", "II también", ""], FC,
  fijo=True, ok=276 / 6 == 46 and (45 + 48) / 2 == 46.5 < 48)
Q(MTC, "05", "M", AR, r"Una nutricionista registró los pesos (kg) de seis pacientes: $68$, $66$, $67$, $68$, $64$ y $69$. ¿Cuál(es) de las "
  r"siguientes afirmaciones es (son) verdadera(s)?" + afirm("La media es $67$ kg.", "La moda es $68$ kg.", "La mediana es mayor que la media."),
  ["Solo I", "Solo I y II", "Solo III", "I, II y III"], 3, ["II y III también", "III también: $67{,}5>67$", "I y II también", ""],
  FC, fijo=True, ok=402 / 6 == 67 and (67 + 68) / 2 > 67)
Q(AGRU, "04", "M", RE, r"La tabla muestra la frecuencia acumulada de las horas semanales de estudio de un grupo. ¿Cuál es el intervalo "
  r"modal?" + tabla(["Horas", "Frec. acumulada"], [["[0,5[", 3], ["[5,10[", 10], ["[10,15[", 22], ["[15,20[", 40], ["[20,25[", 50], ["[25,30[", 55]]),
  [r"$[5,10[$", r"$[10,15[$", r"$[15,20[$", r"$[25,30[$"], 2, ["lee mal", "lee mal", "", "toma la acumulada mayor"], FC, ok=40 - 22 == 18, manual=True)
Q(AGRU, "04", "M", RP, r"La tabla muestra los minutos diarios de actividad física de un grupo. ¿Cuál es el intervalo mediano?"
  + tabla(["Minutos", "Frecuencia"], [["[0,10[", 2], ["[10,20[", 4], ["[20,30[", 7], ["[30,40[", 12], ["[40,50[", 16], ["[50,60[", 10]]),
  [r"$[20,30[$", r"$[30,40[$", r"$[40,50[$", r"$[50,60[$"], 2, ["acumula mal", "se queda en $25$ datos", "", "acumula mal"], FC,
  ok=2 + 4 + 7 + 12 < 51 / 2 < 2 + 4 + 7 + 12 + 16, manual=True)
Q(AGRU, "03", "M", RP, r"La tabla muestra los minutos diarios que un grupo de niños dedica a leer. ¿Cuál es el promedio de minutos por "
  r"niño?" + tabla(["Minutos", "Frecuencia"], [["[0,20[", 4], ["[20,40[", 6], ["[40,60[", 3], ["[60,80[", 2]]),
  ["$31{,}5$", "$32{,}1$", "$34$", "$36$"], 2, ["usa límites inferiores", "redondea mal", "", "usa límites mal"], FC,
  v=["31.5", "32.1", "34", "36"], ans="(10*4+30*6+50*3+70*2)/15")
Q(AGRU, "04", "A", AR, r"La tabla muestra las horas diarias que un grupo de estudiantes usa herramientas tecnológicas. ¿Cuál(es) de las "
  r"siguientes afirmaciones es (son) verdadera(s)?"
  + tabla(["Horas", "Frecuencia"], [["[0,2[", 2], ["[2,4[", 5], ["[4,6[", 9], ["[6,8[", 7], ["[8,10[", 2]])
  + afirm(r"El intervalo modal es $[4,6[$.", "El intervalo mediano es igual al intervalo modal.", r"El promedio es mayor que $5{,}5$ horas."),
  ["Solo I", "Solo I y II", "Solo II y III", "I, II y III"], 1, ["II también", "", "I es verdadera y III falsa", "III es falsa: $5{,}16$"],
  FC, fijo=True, ok=(1 * 2 + 3 * 5 + 5 * 9 + 7 * 7 + 9 * 2) / 25 < 5.5,
  nota="En la tabla original el encabezado decía «minutos»; se corrigió a «horas».")
Q(AGRU, "06", "M", AR, r"La tabla muestra los minutos de lectura de un grupo de estudiantes durante un día. ¿Cuál(es) de las "
  r"siguientes afirmaciones es (son) verdadera(s)?"
  + tabla(["Minutos", "Frecuencia"], [["[0,20[", 2], ["[20,40[", 5], ["[40,60[", 9], ["[60,80[", 6], ["[80,100]", 3]])
  + afirm("La amplitud de cada intervalo es $10$.", r"La frecuencia relativa de $[20,40[$ es $0{,}2$.", "El rango de los datos es $100$ minutos."),
  ["Solo I", "Solo I y II", "Solo II y III", "I, II y III"], 2, ["la amplitud es $20$", "la amplitud es $20$", "", "I es falsa"], FC,
  fijo=True, ok=5 / 25 == 0.2, nota="El gráfico de barras de la original se escribió como tabla.")
Q(AGRU, "02", "M", RE, r"La tabla muestra la frecuencia relativa de los libros leídos por estudiantes en un mes. ¿Cuál afirmación es "
  r"correcta?" + tabla(["Libros", "Frec. relativa"], [["[0,1[", "0{,}12"], ["[1,3[", "0{,}28"], ["[3,5[", "0{,}30"], ["[5,7[", "0{,}25"], ["[7,9[", "0{,}05"]]),
  [r"La mayoría leyó entre $3$ y $5$ libros.", r"Menos del $10\%$ leyó entre $0$ y $1$ libro.",
   r"Exactamente un cuarto leyó entre $5$ y $7$ libros.", r"La mayor frecuencia relativa es la de $[1,3[$."], 2,
  ["$0{,}30$ no es mayoría", "es el $12\\%$", "", "la mayor es $[3,5[$"], FC, ok=True, manual=True)
Q(AGRU, "05", "A", RE, r"La tabla muestra la frecuencia relativa porcentual acumulada de los minutos diarios de actividad física de un "
  r"grupo. ¿Cuál afirmación es correcta?"
  + tabla(["Minutos", "$F_r\\%$"], [["[45,60[", "8\\%"], ["[60,75[", "32\\%"], ["[75,90[", "68\\%"], ["[90,105[", "90\\%"], ["[105,120[", "100\\%"]]),
  [r"El $50\%$ realiza hasta $75$ minutos.", r"Menos del $75\%$ hace hasta $90$ minutos.",
   r"El intervalo $[90,105[$ contiene al último $10\%$.", r"La mayor concentración está en $[105,120[$."], 1,
  ["hasta $75$ es el $32\\%$", "", "el último $10\\%$ es $[105,120[$", "la mayor es $[75,90[$"], FC, ok=68 < 75, manual=True)
Q(AGRU, "04", "A", RP, r"Las notas de un curso están agrupadas en la tabla. ¿Cuál es la moda?"
  + tabla(["Nota", "Frecuencia"], [["[3{,}5;4{,}0[", 5], ["[4{,}0;4{,}5[", 12], ["[4{,}5;5{,}0[", 9], ["[5{,}0;5{,}5[", 4]]),
  ["$4{,}21$", "$4{,}35$", "$4{,}47$", "$4{,}52$"], 1, ["usa mal las diferencias", "", "usa la mitad del intervalo", "usa mal"], FC,
  v=["4.21", "4.35", "4.47", "4.52"], ans="4+0.5*7/(7+3)")
Q(AGRU, "04", "A", RP, r"La tabla muestra los puntajes de un grupo en una prueba. ¿Cuál es la mediana?"
  + tabla(["Puntaje", "Frecuencia"], [["[50,54[", 4], ["[54,58[", 6], ["[58,62[", 10], ["[62,66[", 5]]),
  ["$58{,}25$", "$59$", "$59{,}25$", "$59{,}75$"], 1, ["calcula mal la fracción", "", "usa $13$ datos", "usa mal la amplitud"], FC,
  v=["58.25", "59", "59.25", "59.75"], ans="58+4*(12.5-10)/10")
Q(MTC, "06", "M", AR, r"Los sueldos mensuales (en miles de pesos) de $7$ trabajadores son $550$, $560$, $570$, $580$, $590$, $600$ y "
  r"$1.200$. ¿Cuál afirmación es correcta?", ["La media y la mediana coinciden, pero la moda es mayor.",
                                             "La moda es igual a la mediana y ambas son mayores que la media.",
                                             "La mediana representa mejor el sueldo típico, porque la media se ve afectada por un valor extremo.",
                                             "Las tres medidas son iguales."], 2,
  ["la media es mayor", "no hay moda", "", "no son iguales"], FC, ok=sum([550, 560, 570, 580, 590, 600, 1200]) / 7 > 580, manual=True)
Q(MTC, "01", "B", RE, r"En una encuesta se registró el color de cabello, la cantidad de hermanos, el puntaje en una prueba y la comuna. "
  r"¿Cuál es una variable cuantitativa discreta?", ["Color de cabello", "Cantidad de hermanos", "Puntaje en la prueba", "Comuna de residencia"], 1,
  ["es cualitativa", "", "puede tomar decimales", "es cualitativa"], FD, manual=True)
Q(TABL, "01", "B", RE, r"Se registró el nivel educacional alcanzado, la altura, el número de libros leídos y el grupo sanguíneo de un "
  r"grupo de adultos. ¿Cuál es una variable cualitativa ordinal?", ["Altura", "Número de libros leídos", "Nivel educacional alcanzado", "Grupo sanguíneo"], 2,
  ["es cuantitativa", "es cuantitativa", "", "no tiene orden"], FD, manual=True)
Q(TABL, "05", "B", RE, r"En un gráfico de barras sobre el transporte de $100$ personas, $30$ usan auto, $40$ transporte público, $20$ "
  r"bicicleta y $10$ caminan. ¿Cuál afirmación es correcta?", ["La mayoría usa automóvil.",
                                                               "El transporte público lo usan menos personas que la bicicleta.",
                                                               "El medio menos usado es caminar.",
                                                               "El transporte público lo usan más personas que el auto y la bicicleta juntos."], 2,
  ["$30$ no es mayoría", "$40>20$", "", "$40<50$"], FD, ok=True, manual=True, nota="El gráfico de la original se escribió como datos.")
Q(TABL, "03", "B", RP, r"Se preguntó cuántas veces fueron al cine en el último mes y se obtuvo: $2, 1, 0, 3, 2, 2, 4, 1, 2, 3, 2, 0, 1, 2, "
  r"3, 4, 0, 2, 1, 3$. ¿Cuál es la frecuencia relativa del número $2$?", ["$0{,}30$", "$0{,}35$", "$0{,}25$", "$0{,}40$"], 1,
  ["cuenta mal", "", "cuenta mal", "cuenta mal"], FD, v=["0.30", "0.35", "0.25", "0.40"], ans="7/20")
Q(AGRU, "02", "B", RP, r"Según la tabla, ¿cuál es la frecuencia acumulada de la clase $[2,3[$?"
  + tabla(["Clase", "Frecuencia"], [["[0,1[", 6], ["[1,2[", 7], ["[2,3[", 8], ["[3,4[", 9], ["[4,5[", 4]]), ["$19$", "$20$", "$21$", "$22$"], 2,
  ["suma mal", "suma mal", "", "suma mal"], FD, v=["19", "20", "21", "22"], ans="6+7+8")
Q(MTC, "03", "B", RP, r"Las edades de los participantes de una competencia fueron $10, 11, 12, 11, 10, 12, 11, 13, 11, 10$. ¿Cuál es la moda?",
  ["$10$", "$11$", "$12$", "$13$"], 1, ["cuenta mal", "", "cuenta mal", "da el máximo"], FD, v=["10", "11", "12", "13"], ans="11")
Q(MTC, "02", "B", RP, r"Nueve estudiantes completaron $2, 3, 4, 5, 6, 5, 3, 4, 5$ proyectos. ¿Cuál es la mediana?", ["$4$", "$4{,}5$", "$5$", "$3$"], 0,
  ["", "promedia mal", "da la moda", "no ordena"], FD, v=["4", "4.5", "5", "3"], ans="4")
Q(AGRU, "04", "M", AR, r"La tabla muestra la estatura de $50$ estudiantes. ¿Cuál(es) de las afirmaciones es (son) verdadera(s)?"
  + tabla(["Estatura (cm)", "Frecuencia"], [["[150,155[", 5], ["[155,160[", 10], ["[160,165[", 15], ["[165,170[", 12], ["[170,175[", 8]])
  + afirm(r"El intervalo modal es $[160,165[$.", r"La mediana está en el intervalo $[160,165[$.",
          r"La frecuencia relativa de los que miden menos de $165$ cm es $60\%$."),
  ["Solo I", "Solo II", "Solo I y II", "I, II y III"], 3, ["II y III también", "I y III también", "III también", ""], FD,
  fijo=True, ok=(5 + 10 + 15) / 50 == 0.6)
Q(AGRU, "04", "M", AR, r"La tabla muestra las horas semanales de entrenamiento de $50$ estudiantes. ¿Cuál(es) de las afirmaciones es (son) "
  r"verdadera(s)?" + tabla(["Horas", "Frecuencia"], [["[0,2[", 2], ["[2,4[", 6], ["[4,6[", 7], ["[6,8[", 8], ["[8,10[", 15], ["[10,12[", 12]])
  + afirm(r"El intervalo modal es $[6,8[$ y coincide con el de la mediana.", r"Los que entrenan menos de $4$ horas son el $16\%$.",
          r"La frecuencia acumulada hasta $[6,8[$ es $23$."),
  ["Solo I", "Solo III", "Solo I y III", "Solo II y III"], 3, ["el modal es $[8,10[$", "II también", "I es falsa", ""], FD,
  fijo=True, ok=8 / 50 == 0.16 and 2 + 6 + 7 + 8 == 23)
Q(MTC, "06", "M", AR, r"Las edades de $9$ asistentes a una charla son $25, 28, 30, 32, 35, 37, 40, 42, 45$. Si $32$ y $35$ se reemplazan por "
  r"$10$ y $15$, ¿cuál afirmación es correcta?", ["La moda cambia.", "La mediana y el promedio cambian.",
                                                  "La media y la moda cambian.", "Ninguna medida cambia."], 1,
  ["no hay moda", "", "no hay moda", "cambian dos"], FD, ok=True, manual=True)
Q(MTC, "05", "M", AR, r"Las horas de estudio de $20$ estudiantes el domingo fueron $2, 3, 4, 2, 5, 3, 2, 6, 4, 3, 3, 2, 5, 3, 4, 2, 3, 6, 2, 3$. "
  r"¿Cuál(es) de las afirmaciones es (son) verdadera(s)?"
  + afirm("La moda es $3$ horas.", r"Los que estudiaron $4$ horas son el $15\%$.", "La frecuencia acumulada hasta $4$ horas es $16$."),
  ["Solo I", "Solo II", "Solo I y III", "I, II y III"], 3, ["II y III también", "I y III también", "II también", ""], FD, fijo=True,
  ok=[2, 3, 4, 2, 5, 3, 2, 6, 4, 3, 3, 2, 5, 3, 4, 2, 3, 6, 2, 3].count(3) == 7 and 6 + 7 + 3 == 16)
Q(TABL, "04", "B", RP, r"Veinte estudiantes bebieron estos vasos de agua en un día: $5, 6, 8, 4, 6, 7, 6, 5, 5, 6, 7, 5, 8, 6, 4, 5, 6, 7, 6, 6$. "
  r"¿Cuál es la frecuencia relativa porcentual de quienes bebieron exactamente $6$ vasos?", [r"$20\%$", r"$30\%$", r"$40\%$", r"$50\%$"], 2,
  ["cuenta mal", "cuenta mal", "", "cuenta mal"], FD, v=["20", "30", "40", "50"], ans="8/20*100")
Q(TABL, "04", "B", RP, r"La tabla muestra los libros leídos por $30$ estudiantes en un semestre. ¿Cuál es la frecuencia relativa "
  r"acumulada de quienes leyeron como máximo $3$ libros?" + tabla(["Libros", "Frecuencia"], [[0, 2], [1, 4], [2, 3], [3, 6], [4, 8], [5, 7]]),
  ["$0{,}30$", "$0{,}40$", "$0{,}50$", "$0{,}60$"], 2, ["acumula mal", "acumula mal", "", "acumula mal"], FD,
  v=["0.30", "0.40", "0.50", "0.60"], ans="15/30")
Q(AGRU, "02", "B", RP, r"La tabla muestra los minutos que $100$ estudiantes usaron redes sociales en un día. ¿Cuál es la frecuencia "
  r"relativa porcentual acumulada hasta el intervalo $[60,90[$?"
  + tabla(["Minutos", "Frecuencia"], [["[0,30[", 10], ["[30,60[", 15], ["[60,90[", 30], ["[90,120[", 25], ["[120,150[", 20]]),
  [r"$25\%$", r"$40\%$", r"$55\%$", r"$65\%$"], 2, ["acumula hasta el anterior", "suma mal", "", "suma mal"], FD,
  v=["25", "40", "55", "65"], ans="10+15+30")
Q(AGRU, "01", "M", RE, r"La tabla muestra los puntajes de $50$ estudiantes. ¿Cuál enunciado es verdadero?"
  + tabla(["Puntaje", "Frecuencia"], [["[10,20[", 5], ["[20,30[", 10], ["[30,40[", 15], ["[40,50[", 18], ["[50,60[", 2]]),
  [r"El intervalo modal es $[30,40[$.", r"La marca de clase de $[30,40[$ es $35$.",
   r"La frecuencia acumulada hasta $[20,30[$ es $25$.", r"La frecuencia relativa porcentual de $[50,60[$ es $10\%$."], 1,
  ["el modal es $[40,50[$", "", "es $15$", "es $4\\%$"], FD, ok=True, manual=True)
Q(TABL, "06", "B", RE, r"En un gráfico circular sobre el videojuego favorito de $100$ estudiantes, $35$ eligieron Fortnite, $25$ Roblox, "
  r"$20$ Minecraft, $10$ Free Fire y $10$ FIFA. ¿Cuál afirmación es correcta?",
  ["Free Fire y Minecraft tienen la misma cantidad.", "Entre Fortnite y Roblox hay $5$ estudiantes de diferencia.",
   "Minecraft tiene menor porcentaje que Free Fire.", r"Free Fire y FIFA juntos representan el $20\%$."], 3,
  ["$10\\neq20$", "la diferencia es $10$", "es mayor", ""], FD, ok=True, manual=True, nota="El gráfico circular de la original se escribió como datos.")
Q(AGRU, "04", "A", AR, r"La tabla muestra las horas semanales en redes sociales de $30$ adolescentes (A) y $25$ adultos jóvenes (AJ). "
  r"¿Cuál(es) de las afirmaciones es (son) verdadera(s)?"
  + tabla(["Horas", "[5,10[", "[10,15[", "[15,20[", "[20,25["], [["A", 5, 8, 12, 5], ["AJ", 6, 10, 7, 2]])
  + afirm(r"El intervalo modal de A es $[15,20[$ y el de AJ es $[10,15[$.", r"El promedio de AJ es $12{,}5$ horas.",
          r"La mediana de A está en $[10,15[$."),
  ["Solo I", "Solo II", "Solo I y III", "I, II y III"], 0, ["", "el promedio es $13{,}5$", "la mediana está en $[15,20[$", "II y III son falsas"],
  FD, fijo=True, ok=(7.5 * 6 + 12.5 * 10 + 17.5 * 7 + 22.5 * 2) / 25 == 13.5)
Q(MTC, "05", "A", MO, r"En la tabla, el promedio de libros leídos es $3{,}5$. ¿Cuál es el valor de $n$?"
  + tabla(["Libros", "Frecuencia"], [[0, 1], [1, 2], [2, 4], [3, 2], [4, "n"], [5, 9]]), ["$3$", "$4$", "$5$", "$6$"], 1,
  ["despeja mal", "", "despeja mal", "despeja mal"], FD, v=["3", "4", "5", "6"], ans="(63-61)/(4-3.5)")

# =====================================================================================================================
# Medidas de posición
# =====================================================================================================================
Q(POS, "02", "B", AR, r"¿Cuál de las siguientes afirmaciones sobre medidas de posición es verdadera?",
  ["El cuartil $3$ equivale al percentil $50$.", "El percentil $10$ siempre es el valor más bajo.",
   "El cuartil $1$ es igual al percentil $25$.", "El percentil $75$ es el dato que más se repite."], 2,
  ["$Q_3=P_{75}$", "no es el mínimo", "", "confunde con la moda"], FE, manual=True)
Q(POS, "02", "M", AR, r"En una prueba nacional, Tomás obtuvo un puntaje en el percentil $63$. ¿Qué interpretación es correcta?",
  [r"El $63\%$ obtuvo el mismo puntaje que Tomás.", "Su puntaje fue el más bajo del curso.",
   r"Solo el $37\%$ obtuvo un puntaje menor que Tomás.", r"Tomás superó aproximadamente al $63\%$ de los estudiantes."], 3,
  ["no es igualdad", "no es el mínimo", "invierte los porcentajes", ""], FE, manual=True)
Q(POS, "02", "M", AR, r"En un examen, Carla alcanzó el percentil $85$. ¿Qué significa este resultado?",
  [r"El $85\%$ obtuvo exactamente su puntaje.", r"Carla superó al $85\%$ de los puntajes más altos.",
   r"Aproximadamente el $15\%$ tuvo un puntaje igual o mayor que el de Carla.", r"Carla obtuvo un puntaje menor que el $85\%$."], 2,
  ["no es igualdad", "no tiene sentido", "", "invierte el sentido"], FF, manual=True,
  nota="En la original estaba marcada la alternativa D, que invierte el sentido del percentil; la correcta es C.")
Q(MTC, "02", "B", RP, r"Siete amigos estudiaron $2, 5, 3, 7, 4, 6$ y $1$ horas. ¿Cuál es la mediana?", ["$3$ horas", "$4$ horas", "$5$ horas", "$6$ horas"], 1,
  ["ordena mal", "", "no ordena", "no ordena"], FF, v=["3", "4", "5", "6"], ans="4")
Q(MTC, "02", "B", RP, r"Las edades de $10$ estudiantes de un taller son $13, 14, 13, 15, 16, 14, 15, 13, 14, 15$. ¿Cuál es la mediana?",
  ["$14$", "$14{,}5$", "$15$", "$13{,}5$"], 0, ["", "promedia mal", "ordena mal", "ordena mal"], FE, v=["14", "14.5", "15", "13.5"], ans="(14+14)/2")
Q(MTC, "02", "B", RP, r"Las estaturas (cm) de $8$ estudiantes de ballet son $152, 155, 158, 160, 162, 163, 165, 168$. ¿Cuál es la mediana?",
  ["$160$ cm", "$161$ cm", "$162$ cm", "$163$ cm"], 1, ["toma un solo dato", "", "toma un solo dato", "toma mal"], FF,
  v=["160", "161", "162", "163"], ans="(160+162)/2")
Q(POS, "01", "M", RP, r"Las notas de una estudiante en $7$ evaluaciones son $4{,}5$; $5{,}0$; $6{,}2$; $5{,}5$; $4{,}8$; $6{,}0$ y $5{,}3$. "
  r"Usando la posición $\frac{n+1}{4}$, ¿cuál es el cuartil $1$?", ["$4{,}5$", "$4{,}8$", "$5{,}0$", "$5{,}3$"], 1,
  ["toma el mínimo", "", "toma el tercer dato", "da la mediana"], FE, v=["4.5", "4.8", "5.0", "5.3"], ans="4.8")
Q(POS, "01", "M", RP, r"Las páginas leídas por $9$ estudiantes fueron $20, 35, 40, 30, 25, 45, 50, 40, 30$. Usando la posición "
  r"$\frac{3(n+1)}{4}$, ¿cuál es el cuartil $3$?", ["$40$", "$45$", "$42{,}5$", "$35$"], 2, ["toma un solo dato", "toma un solo dato", "", "da la mediana"],
  FE, v=["40", "45", "42.5", "35"], ans="(40+45)/2")
Q(POS, "01", "M", RP, r"Las temperaturas máximas (°C) de $9$ días fueron $22{,}1$; $23{,}5$; $24{,}3$; $25{,}0$; $25{,}8$; $26{,}2$; $27{,}0$; "
  r"$28{,}4$ y $29{,}1$. Usando la posición $\frac{3(n+1)}{4}$, ¿cuál es el cuartil $3$?", ["$23{,}9$ °C", "$27{,}0$ °C", "$27{,}7$ °C", "$28{,}4$ °C"], 2,
  ["calcula $Q_1$", "toma un solo dato", "", "toma un solo dato"], FF, v=["23.9", "27.0", "27.7", "28.4"], ans="(27.0+28.4)/2")
Q(POS, "04", "M", RE, r"En un diagrama de cajón de los puntajes de una prueba, el mínimo es $10$, $Q_1=25$, la mediana es $35$, $Q_3=42$ "
  r"y el máximo es $50$. ¿Cuál afirmación es correcta?", ["Todos obtuvieron entre $25$ y $42$ puntos.",
                                                          r"El $75\%$ obtuvo menos de $25$ puntos.", "El rango intercuartílico es $17$ puntos.",
                                                          "La mediana es el puntaje más frecuente."], 2,
  ["solo el $50\\%$ central", "es el $25\\%$", "", "confunde con la moda"], FE, v=["0", "1", "17", "2"], ans="42-25",
  nota="El diagrama de la original se escribió como datos.")
Q(POS, "04", "M", RE, r"En un diagrama de cajón de las notas de un examen, el mínimo es $3{,}0$, $Q_1=4{,}5$, la mediana es $5{,}2$, "
  r"$Q_3=6{,}0$ y el máximo es $7{,}0$. ¿Qué se puede concluir?", ["La distribución es simétrica porque la mediana coincide con el promedio.",
                                                                   r"La mitad de los estudiantes obtuvo entre $4{,}5$ y $6{,}0$.",
                                                                   r"La mayoría obtuvo menos de $4{,}5$.", "Hay asimetría positiva porque el mínimo está alejado."], 1,
  ["no se conoce el promedio", "", "solo el $25\\%$", "el bigote largo es el inferior"], FE, manual=True)
Q(POS, "04", "M", RE, r"En un diagrama de cajón de los minutos que tardaron $50$ estudiantes en un examen, el mínimo es $15$, $Q_1=25$, "
  r"la mediana es $35$, $Q_3=50$ y el máximo es $70$. ¿Qué conclusión es correcta?",
  [r"El $25\%$ tardó más de $50$ minutos.", "El rango intercuartílico es $30$ minutos.", "La distribución es simétrica.",
   r"El $50\%$ central tardó entre $15$ y $70$ minutos."], 0, ["", "es $25$", "no lo es", "confunde con el rango"], FF, manual=True)
Q(POS, "04", "B", RE, r"En un diagrama de cajón de las edades de un concurso, el mínimo es $10$, $Q_1=12$, la mediana es $14$, $Q_3=16$ y "
  r"el máximo es $18$. ¿Cuál afirmación es correcta?", [r"El $50\%$ tenía entre $12$ y $16$ años.", "Tiene asimetría negativa.",
                                                        "La mediana coincide con el promedio.", "Hay valores atípicos bajo $10$ años."], 0,
  ["", "es simétrico", "no se conoce el promedio", "el mínimo es $10$"], FF, manual=True)
Q(POS, "02", "M", RP, r"Las edades de $10$ estudiantes de una olimpiada son $13, 15, 14, 12, 16, 14, 13, 17, 15, 14$. ¿Cuál es el percentil $40$?",
  ["$13$", "$14$", "$15$", "$14{,}5$"], 1, ["toma un dato antes", "", "toma un dato después", "promedia mal"], FE,
  v=["13", "14", "15", "14.5"], ans="14")
Q(POS, "03", "M", RP, r"La tabla muestra los puntajes de un grupo en una prueba. ¿Cuál es el percentil $90$?"
  + tabla(["Puntaje", "$f_i$"], [[15, 2], [16, 3], [17, 4], [18, 5], [19, 3], [20, 2], [21, 1]]), ["$18$", "$19$", "$20$", "$21$"], 2,
  ["acumula mal", "acumula mal", "", "toma el máximo"], FE, v=["18", "19", "20", "21"], ans="20")
Q(POS, "03", "M", RP, r"La tabla muestra los puntajes de un grupo en una prueba. ¿Cuál es el percentil $70$?"
  + tabla(["Puntaje", "$f_i$"], [[14, 2], [15, 4], [16, 6], [17, 5], [18, 3], [19, 2], [20, 1]]), ["$17$", "$18$", "$19$", "$20$"], 0,
  ["", "acumula mal", "acumula mal", "toma el máximo"], FF, v=["17", "18", "19", "20"], ans="17")
Q(AGRU, "05", "A", RP, r"La tabla muestra los minutos que tardaron los estudiantes en una prueba. ¿Cuál es el percentil $80$?"
  + tabla(["Minutos", "$f_i$"], [["40-45", 4], ["45-50", 6], ["50-55", 10], ["55-60", 8], ["60-65", 2]]),
  ["$53{,}5$", "$55{,}2$", "$56{,}0$", "$57{,}5$"], 3, ["usa otro intervalo", "calcula mal", "calcula mal", ""], FE,
  v=["53.5", "55.2", "56.0", "57.5"], ans="55+5*(24-20)/8")
Q(AGRU, "04", "A", RP, r"Las edades de los asistentes a una charla están agrupadas así: $[20,25[$: $5$; $[25,30[$: $8$; $[30,35[$: $12$; "
  r"$[35,40[$: $10$; $[40,45[$: $5$. ¿Cuál es aproximadamente la mediana?", ["$30$", "$32{,}9$", "$35$", "$37{,}5$"], 1,
  ["toma el límite", "", "toma el límite", "usa otro intervalo"], FE, v=["30", "32.9", "35", "37.5"], ans="round(30+5*(20-13)/12,1)",
  nota="El histograma de la original se escribió como datos.")
Q(POS, "02", "B", RP, r"En un grupo, $P_{70}=120$. Si a todos los datos se les suma $25$, ¿cuál es el nuevo $P_{70}$?",
  ["$145$", "$120$", "$95$", "$70$"], 0, ["", "cree que no cambia", "resta", "confunde con el percentil"], FE, v=["145", "120", "95", "70"], ans="120+25")
Q(POS, "02", "B", RP, r"En un conjunto de datos, $P_{60}=75$. Si todos los datos se multiplican por $2$, ¿cuál es el nuevo $P_{60}$?",
  ["$37{,}5$", "$75$", "$150$", "No se puede determinar."], 2, ["divide", "cree que no cambia", "", "sí se puede"], FE,
  v=["37.5", "75", "150", "0"], ans="150")
Q(POS, "02", "M", MO, r"En una empresa, el sueldo del percentil $40$ es $\$850.000$. Si todos los sueldos aumentan un $15\%$, ¿cuál es el "
  r"nuevo $P_{40}$?", [r"$\$977.500$", r"$\$850.000$", r"$\$722.500$", r"$\$865.000$"], 0,
  ["", "cree que no cambia", "resta el $15\\%$", "suma $15.000$"], FF, v=["977500", "850000", "722500", "865000"], ans="850000*1.15",
  nota="La alternativa «no cambiará» repetía a la B; se cambió por $\\$865.000$.")
Q(MTC, "02", "B", RP, r"Las edades de $12$ estudiantes de una olimpiada son $14, 13, 16, 15, 14, 17, 15, 13, 14, 16, 15, 16$. ¿Cuál es la mediana?",
  ["$14{,}5$", "$15$", "$15{,}5$", "$16$"], 1, ["ordena mal", "", "ordena mal", "da la moda"], FG, v=["14.5", "15", "15.5", "16"], ans="15")
Q(POS, "02", "B", AR, r"Los puntajes de una prueba se ordenaron y dividieron en cinco grupos iguales. Si un estudiante está en el primer "
  r"quintil, ¿qué afirmación es correcta?", [r"Está entre el $20\%$ con puntajes más altos.", "Está justo en el promedio.",
                                            r"Está entre el $20\%$ con puntajes más bajos.", r"Superó al $80\%$ de los estudiantes."], 2,
  ["invierte el orden", "no tiene relación", "", "invierte el orden"], FG, manual=True)
Q(POS, "03", "M", RP, r"La tabla muestra los libros leídos por $20$ estudiantes en abril. ¿Cuál es el tercer cuartil?"
  + tabla(["Libros", "Frecuencia"], [[3, 2], [4, 3], [5, 4], [6, 5], [7, 3], [8, 2], [9, 1]]), ["$6$", "$7$", "$8$", "$9$"], 1,
  ["acumula mal", "", "acumula mal", "toma el máximo"], FG, v=["6", "7", "8", "9"], ans="7")
Q(POS, "02", "M", RP, r"Los puntajes de $20$ estudiantes son $45, 51, 62, 58, 49, 70, 66, 60, 54, 53, 68, 55, 52, 64, 59, 48, 61, 47, 50, 56$. "
  r"Promediando los datos de las posiciones $4$ y $5$, ¿cuál es el percentil $20$?", ["$49$", "$48{,}5$", "$49{,}5$", "$50$"], 2,
  ["toma un solo dato", "usa otras posiciones", "", "toma un solo dato"], FG, v=["49", "48.5", "49.5", "50"], ans="(49+50)/2")
Q(POS, "04", "M", RE, r"En un diagrama de cajón de un test, el mínimo es $12$, $Q_1=20$, la mediana es $30$, $Q_3=38$ y el máximo es $50$. "
  r"¿Cuál afirmación es verdadera?", ["El rango es $48$ puntos.", r"El $75\%$ obtuvo menos de $30$ puntos.",
                                     "El rango intercuartílico es $18$ puntos.", "La mediana es el valor más bajo."], 2,
  ["es $38$", "es el $50\\%$", "", "no lo es"], FG, v=["48", "0", "18", "1"], ans="38-20")
Q(POS, "04", "M", RE, r"En un diagrama de cajón de una evaluación, el mínimo es $3{,}0$, $Q_1=4{,}0$, la mediana es $5{,}0$, $Q_3=6{,}8$ y el "
  r"máximo es $7{,}5$. ¿Cuál conclusión es correcta?", [r"La mitad obtuvo entre $4{,}0$ y $6{,}8$.", "El mínimo está muy cerca de la mediana.",
                                                        "La mediana está más cerca de $Q_3$.", "El puntaje más frecuente fue $5{,}0$."], 0,
  ["", "está lejos", "está más cerca de $Q_1$", "confunde con la moda"], FG, manual=True)
Q(POS, "02", "B", RP, r"En un conjunto de datos, el percentil $60$ es $72$. Si a todos los datos se les suma $8$, ¿cuál es el nuevo $P_{60}$?",
  ["$64$", "$72$", "$80$", "$88$"], 2, ["resta", "cree que no cambia", "", "suma dos veces"], FG, v=["64", "72", "80", "88"], ans="80")
Q(MTC, "06", "B", RP, r"La mediana de un conjunto de datos es $36$. Si todos los valores se multiplican por $2$, ¿cuál es la nueva mediana?",
  ["$18$", "$36$", "$72$", "$74$"], 2, ["divide", "cree que no cambia", "", "suma $38$"], FG, v=["18", "36", "72", "74"], ans="72")
Q(POS, "02", "B", RP, r"El quintil $3$ de un conjunto de datos es $45$. Si todos los datos se dividen por $3$, ¿cuál es el nuevo quintil $3$?",
  ["$15$", "$30$", "$45$", "$48$"], 0, ["", "resta $15$", "cree que no cambia", "suma $3$"], FG, v=["15", "30", "45", "48"], ans="45/3")
Q(AGRU, "05", "A", RP, r"La tabla muestra los minutos de estudio de $50$ estudiantes. ¿Cuál es aproximadamente el percentil $40$?"
  + tabla(["Minutos", "Frecuencia"], [["[20,25[", 6], ["[25,30[", 12], ["[30,35[", 18], ["[35,40[", 9], ["[40,45[", 5]]),
  ["$30{,}6$", "$32{,}8$", "$33$", "$33{,}2$"], 0, ["", "calcula mal", "calcula mal", "calcula mal"], FG,
  v=["30.6", "32.8", "33", "33.2"], ans="round(30+5*(20-18)/18,1)", nota="La alternativa $30{,}5$ se ajustó a $30{,}6$ (valor exacto $30{,}56$).")
Q(AGRU, "05", "A", RP, r"La tabla muestra las horas semanales de deporte de $40$ estudiantes. ¿Cuál es el percentil $25$?"
  + tabla(["Horas", "Frecuencia"], [["[4,6[", 6], ["[6,8[", 10], ["[8,10[", 12], ["[10,12[", 8], ["[12,14[", 4]]),
  ["$6{,}0$", "$6{,}5$", "$6{,}8$", "$7{,}0$"], 2, ["toma el límite", "calcula mal", "", "calcula mal"], FG,
  v=["6.0", "6.5", "6.8", "7.0"], ans="6+2*(10-6)/10")

# =====================================================================================================================
# Dispersión
# =====================================================================================================================
Q(DISP, "01", "B", RE, r"¿Cuál de las siguientes NO es una medida de dispersión?", ["Varianza", "Desviación estándar", "Rango", "Moda"], 3,
  ["sí lo es", "sí lo es", "sí lo es", ""], FE, manual=True)
Q(DISP, "01", "B", RE, r"Al estudiar la variabilidad del pH en un río, ¿cuál de estos indicadores NO refleja dispersión?",
  ["Amplitud entre los valores extremos", "Varianza de las muestras", "pH promedio", "Desviación media"], 2,
  ["es el rango", "sí la refleja", "", "sí la refleja"], FF, manual=True)
Q(DISP, "01", "B", RP, r"Las edades de $8$ participantes de un taller son $34, 28, 31, 29, 36, 33, 32, 30$. ¿Cuál es el rango?",
  ["$6$", "$7$", "$8$", "$9$"], 2, ["resta mal", "resta mal", "", "resta mal"], FE, v=["6", "7", "8", "9"], ans="36-28")
Q(DISP, "01", "B", RP, r"Las velocidades máximas (km/h) de $8$ corredores son $32, 28, 35, 30, 37, 33, 34, 31$. ¿Cuál es el rango?",
  ["$7$", "$8$", "$9$", "$10$"], 2, ["resta mal", "resta mal", "", "resta mal"], FF, v=["7", "8", "9", "10"], ans="37-28")
Q(DISP, "01", "B", RP, r"Las edades de $25$ personas varían entre $27$ y $36$ años. ¿Cuál es el rango?", ["$7$", "$9$", "$8$", "$10$"], 1,
  ["resta mal", "", "resta mal", "suma uno"], FG, v=["7", "9", "8", "10"], ans="36-27")
Q(DISP, "02", "B", RP, r"En el conjunto $4$, $6$, $7$, $8$, $10$, ¿cuál es la desviación respecto de la media del dato $4$?",
  ["$-3$", "$-2$", "$3$", "$4$"], 0, ["", "usa la mediana mal", "olvida el signo", "da el dato"], FE, v=["-3", "-2", "3", "4"], ans="4-7")
Q(DISP, "02", "B", RP, r"Cinco emprendimientos invirtieron $12$, $15$, $18$, $20$ y $25$ mil dólares. ¿Cuál es la desviación respecto de la "
  r"media del dato $12$?", ["$-6$", "$-4$", "$4$", "$6$"], 0, ["", "usa otra media", "invierte el signo", "olvida el signo"], FF,
  v=["-6", "-4", "4", "6"], ans="12-18")
Q(DISP, "05", "M", RP, r"La tabla muestra las horas diarias de estudio de un grupo. ¿Cuál es la desviación media?"
  + tabla(["Horas", "Frecuencia"], [[2, 3], [4, 4], [6, 3]]), ["$0{,}8$", "$1$", "$1{,}2$", "$1{,}4$"], 2,
  ["divide mal", "divide mal", "", "suma mal"], FE, v=["0.8", "1", "1.2", "1.4"], ans="(3*2+0+3*2)/10")
Q(DISP, "05", "A", RP, r"La tabla muestra las horas de sueño de un grupo de adultos. ¿Cuál es aproximadamente la desviación media?"
  + tabla(["Horas", "Frecuencia"], [[6, 2], [7, 5], [8, 3], [9, 1]]), ["$0{,}71$", "$0{,}92$", "$1{,}05$", "$1{,}15$"], 0,
  ["", "calcula mal", "calcula mal", "calcula mal"], FF, v=["0.71", "0.92", "1.05", "1.15"],
  ans="round((2*Abs(6-80/11)+5*Abs(7-80/11)+3*Abs(8-80/11)+Abs(9-80/11))/11,2)")
Q(DISP, "03", "M", RP, r"¿Cuál es la varianza (poblacional) de los datos $3$, $7$ y $8$?", ["$7$", r"$\dfrac{29}{3}$", r"$\dfrac{19}{3}$", r"$\dfrac{14}{3}$"], 3,
  ["divide por $2$", "calcula mal", "calcula mal", ""], FE, v=["7", "29/3", "19/3", "14/3"], ans="(9+1+4)/3")
Q(DISP, "03", "M", RP, r"Las temperaturas máximas de tres días fueron $15$, $18$ y $22$ °C. ¿Cuál es aproximadamente la varianza poblacional?",
  ["$4{,}67$", "$6{,}33$", "$8{,}22$", "$9{,}50$"], 2, ["calcula mal", "calcula mal", "", "calcula mal"], FF,
  v=["4.67", "6.33", "8.22", "9.50"], ans="round(((15-55/3)**2+(18-55/3)**2+(22-55/3)**2)/3,2)")
Q(DISP, "03", "M", RP, r"Un estudiante tardó $10$, $12$, $14$ y $14$ segundos en cuatro ejercicios. ¿Cuál es la varianza poblacional?",
  ["$2$", "$2{,}5$", "$2{,}75$", "$3{,}5$"], 2, ["calcula mal", "calcula mal", "", "calcula mal"], FG,
  v=["2", "2.5", "2.75", "3.5"], ans="(6.25+0.25+2.25+2.25)/4", nota="La respuesta correcta ($2{,}75$) no estaba; se cambió $3$.")
Q(DISP, "04", "M", RP, r"¿Cuál es la desviación estándar poblacional de $2$, $4$, $6$, $8$ y $10$?", ["$2$", "$3$", r"$2\sqrt{3}$", r"$2\sqrt{2}$"], 3,
  ["calcula mal", "calcula mal", "calcula mal", ""], FE, v=["2", "3", "2*sqrt(3)", "2*sqrt(2)"], ans="sqrt(8)")
Q(DISP, "04", "M", RP, r"Las ventas diarias (miles de dólares) de una tienda fueron $10$, $13$, $16$, $19$ y $22$. ¿Cuál es aproximadamente la "
  r"desviación estándar poblacional?", ["$3{,}24$", "$4{,}00$", "$4{,}24$", "$5{,}10$"], 2, ["calcula mal", "calcula mal", "", "calcula mal"], FF,
  v=["3.24", "4.00", "4.24", "5.10"], ans="round(sqrt(18),2)")
Q(DISP, "04", "M", RP, r"Cinco estudiantes obtuvieron $6$, $8$, $10$, $10$ y $6$ puntos. ¿Cuál es aproximadamente la desviación estándar poblacional?",
  ["$1{,}41$", "$1{,}67$", "$1{,}79$", "$2{,}24$"], 2, ["calcula mal", "calcula mal", "", "calcula mal"], FG,
  v=["1.41", "1.67", "1.79", "2.24"], ans="round(sqrt(16/5),2)", nota="La respuesta correcta ($1{,}79$) no estaba; se cambió $2$.")
Q(DISP, "05", "M", RP, r"La tabla muestra los libros leídos por estudiantes en un mes. ¿Cuál es aproximadamente la varianza poblacional?"
  + tabla(["Libros", "Frecuencia"], [[2, 2], [3, 3], [4, 4], [5, 3], [6, 2]]), ["$1{,}6$", "$1{,}8$", "$2$", "$2{,}2$"], 0,
  ["", "calcula mal", "calcula mal", "calcula mal"], FG, v=["1.6", "1.8", "2", "2.2"], ans="round(22/14,1)")
Q(DISP, "05", "M", RP, r"La tabla muestra los minutos que tardan estudiantes en llegar al colegio. ¿Cuál es aproximadamente la desviación "
  r"estándar poblacional?" + tabla(["Minutos", "Frecuencia"], [[10, 2], [12, 3], [15, 4], [18, 3], [20, 2]]),
  ["$3{,}3$", "$3{,}8$", "$4$", "$4{,}2$"], 0, ["", "calcula mal", "calcula mal", "calcula mal"], FG,
  v=["3.3", "3.8", "4", "4.2"], ans="round(sqrt(154/14),1)", nota="La respuesta correcta ($3{,}3$) no estaba; se cambió $3{,}6$.")
Q(DISP, "05", "A", RE, r"La tabla muestra cuántos libros leyeron unos estudiantes. ¿Qué expresión permite calcular la varianza poblacional?"
  + tabla(["Libros", "$f_i$"], [[2, 2], [3, 3], [4, 4], [5, 1]]),
  [r"$\dfrac{(2-\bar{x})^2+(3-\bar{x})^2+(4-\bar{x})^2+(5-\bar{x})^2}{4}$",
   r"$\dfrac{2(2-\bar{x})^2+3(3-\bar{x})^2+4(4-\bar{x})^2+(5-\bar{x})^2}{10}$", r"$\dfrac{2+3+4+1}{4}$",
   r"$\dfrac{2\cdot 2^2+3\cdot 3^2+4\cdot 4^2+5^2}{10}$"], 1,
  ["olvida las frecuencias", "", "promedia las frecuencias", "olvida restar la media"], FE, manual=True)
Q(DISP, "05", "A", RE, r"Diez personas tardaron en resolver una prueba: $[0,10[$: $2$; $[10,20[$: $4$; $[20,30[$: $4$ (media $17$). ¿Qué "
  r"expresión permite calcular la desviación estándar muestral?",
  [r"$\sqrt{\dfrac{2(5-17)^2+4(15-17)^2+4(25-17)^2}{10}}$", r"$\sqrt{\dfrac{2(5-17)^2+4(15-17)^2+4(25-17)^2}{9}}$",
   r"$\sqrt{\dfrac{(5-17)^2+(15-17)^2+(25-17)^2}{3}}$", r"$\dfrac{2(5-17)^2+4(15-17)^2+4(25-17)^2}{9}$"], 1,
  ["es la poblacional", "", "olvida las frecuencias", "es la varianza"], FE, manual=True)
Q(DISP, "03", "B", AR, r"La varianza de los ingresos de un grupo es $225$. Si a todos se les suma $10$ mil pesos, ¿cuál es la nueva varianza?",
  ["$225$", "$235$", "$15$", "No se puede determinar."], 0, ["", "suma $10$", "da la desviación", "sí se puede"], FE,
  v=["225", "235", "15", "0"], ans="225")
Q(DISP, "03", "M", AR, r"La varianza de unos puntajes es $12$. Si todos se multiplican por $3$, ¿cuál es la nueva varianza?",
  ["$36$", "$27$", "$12$", "$108$"], 3, ["multiplica por $3$", "calcula mal", "cree que no cambia", ""], FE, v=["36", "27", "12", "108"], ans="12*9")
Q(DISP, "04", "M", AR, r"La varianza de unos tiempos es $36$. Si todos los datos se dividen por $4$, ¿cuál es la nueva desviación estándar?",
  ["$1{,}5$", "$2$", "$3$", "$4{,}5$"], 0, ["", "calcula mal", "calcula mal", "calcula mal"], FE, v=["1.5", "2", "3", "4.5"], ans="6/4")
Q(DISP, "04", "M", AR, r"La varianza de unos puntajes es $100$. Si todos los datos se dividen por $5$, ¿cuál es la nueva desviación estándar?",
  ["$2$", "$3$", "$4$", "$5$"], 0, ["", "calcula mal", "divide la varianza", "cree que no cambia"], FF, v=["2", "3", "4", "5"], ans="10/5")
Q(DISP, "04", "B", AR, r"En una encuesta todos respondieron exactamente el mismo valor. ¿Cuál es la desviación estándar?",
  ["$0$", "$1$", "Depende del valor respondido.", "No se puede calcular."], 0, ["", "no hay variación", "no depende", "sí se puede"], FE, manual=True)
Q(DISP, "05", "A", RP, r"La tabla muestra los puntajes de una prueba. Usando las marcas de clase, ¿cuál es la varianza poblacional, "
  r"aproximada a un decimal?" + tabla(["Puntaje", "Frecuencia"], [["[10,20[", 4], ["[20,30[", 6], ["[30,40[", 10], ["[40,50[", 8], ["[50,60[", 2]]),
  ["$126{,}2$", "$96{,}3$", "$112{,}5$", "$88{,}1$"], 0, ["", "calcula mal", "calcula mal", "calcula mal"], FE,
  v=["126.2", "96.3", "112.5", "88.1"], ans="round(39150/30-(1030/30)**2,1)", nota="La alternativa $125{,}9$ se ajustó al valor exacto $126{,}2$.")
Q(DISP, "05", "A", RP, r"La tabla muestra los minutos que demoraron unos repartidores. Usando las marcas de clase, ¿cuál es la desviación "
  r"estándar poblacional, aproximada a un decimal?" + tabla(["Minutos", "Frecuencia"], [["[10,20[", 2], ["[20,30[", 5], ["[30,40[", 9], ["[40,50[", 6], ["[50,60[", 3]]),
  ["$10{,}3$", "$11{,}1$", "$12{,}0$", "$13{,}4$"], 1, ["calcula mal", "", "calcula mal", "calcula mal"], FE,
  v=["10.3", "11.1", "12.0", "13.4"], ans="round(sqrt(35825/25-(905/25)**2),1)")
Q(DISP, "07", "M", AR, r"La tabla muestra promedio y desviación estándar de los puntajes de cuatro cursos. ¿Cuál afirmación es correcta?"
  + tabla(["Curso", "Promedio", "Desv. estándar"], [["A", 65, 12], ["B", 65, 5], ["C", 70, 15], ["D", 70, 4]]),
  ["A rinde más que C porque su desviación es menor.", "B y D rinden igual porque ambos tienen baja dispersión.",
   "D tiene el mejor desempeño y la mayor homogeneidad.", "C es el más parejo porque su desviación es la más alta."], 2,
  ["el promedio de C es mayor", "sus promedios difieren", "", "es el menos parejo"], FE, manual=True)
Q(DISP, "06", "M", RP, r"Dos sucursales tienen un rendimiento mensual promedio de $20$ y $18$ millones, con desviaciones estándar de $2{,}4$ y "
  r"$2{,}7$, respectivamente. ¿Cuál tiene mayor variabilidad relativa?", [r"Norte, con un CV de $12\%$.", r"Sur, con un CV de $15\%$.",
                                                                           "Ambas tienen igual variabilidad relativa.", "No se puede determinar sin conocer los meses."], 1,
  ["$12\\%<15\\%$", "", "son distintas", "sí se puede"], FF, ok=2.7 / 18 > 2.4 / 20)
Q(DISP, "06", "M", AR, r"La glucosa en ayunas tiene promedio $95$ y desviación $10$ en el centro A, y promedio $100$ y desviación $8$ en el "
  r"centro B. ¿Qué se puede concluir?", [r"A tiene menor dispersión relativa, con CV $10{,}5\%$.", r"B tiene mayor dispersión relativa, con CV $8\%$.",
                                          "B es más homogéneo en sus niveles de glucosa.", "No se puede calcular el CV sin el número de pacientes."], 2,
  ["$10{,}5\\%>8\\%$", "$8\\%$ es menor", "", "sí se puede"], FF, ok=8 / 100 < 10 / 95, manual=True)
Q(DISP, "04", "A", RP, r"La desviación estándar de $3a+1$, $3b+1$ y $3c+1$ es $4{,}2$. ¿Cuál es la desviación estándar de $5a$, $5b$ y $5c$?",
  ["$6{,}0$", "$6{,}5$", "$7{,}0$", "$7{,}5$"], 2, ["calcula mal", "calcula mal", "", "calcula mal"], FG, v=["6.0", "6.5", "7.0", "7.5"], ans="4.2/3*5")
Q(DISP, "03", "A", RP, r"La varianza de $2x+3$, $2y+3$ y $2z+3$ es $16$. ¿Cuál es la varianza de $5x$, $5y$ y $5z$?", ["$100$", "$64$", "$50$", "$40$"], 0,
  ["", "calcula mal", "calcula mal", "multiplica por $\\frac52$"], FG, v=["100", "64", "50", "40"], ans="16/4*25")
Q(DISP, "04", "B", RP, r"La varianza de una muestra es $6{,}25$. ¿Cuál es la desviación estándar?", ["$2{,}25$", "$2{,}5$", "$2{,}75$", "$3$"], 1,
  ["calcula mal", "", "calcula mal", "calcula mal"], FG, v=["2.25", "2.5", "2.75", "3"], ans="sqrt(6.25)")
Q(DISP, "04", "B", RP, r"La desviación estándar poblacional de un conjunto es $1{,}8$. ¿Cuál es la varianza?", ["$2{,}8$", "$3{,}24$", "$3{,}6$", "$4$"], 1,
  ["calcula mal", "", "duplica", "calcula mal"], FG, v=["2.8", "3.24", "3.6", "4"], ans="1.8**2")
Q(DISP, "06", "M", RP, r"Dos cursos tienen promedios $5{,}0$ y $4{,}5$, con desviaciones estándar $0{,}6$ y $0{,}9$. ¿Cuál tuvo mayor dispersión relativa?",
  [r"El A, con CV de $12\%$.", r"El B, con CV de $20\%$.", "Ambos tienen el mismo CV.", "No se puede determinar."], 1,
  ["$12\\%<20\\%$", "", "son distintos", "sí se puede"], FG, ok=0.9 / 4.5 == 0.2)
Q(DISP, "07", "M", AR, r"Los tiempos de viaje tienen promedio $35$ y desviación $4$ minutos en la comuna X, y promedio $30$ y desviación $6$ "
  r"en la comuna Y. ¿Qué se puede concluir respecto de la variabilidad?", ["En X demoran más en promedio, por eso es más variable.",
                                                                          "X presenta mayor dispersión que Y.", "Y presenta mayor dispersión que X.",
                                                                          "No se puede concluir sin los datos individuales."], 2,
  ["mezcla promedio con dispersión", "es al revés", "", "sí se puede"], FG, manual=True)

# =====================================================================================================================
# Técnicas de conteo
# =====================================================================================================================
Q(COMB2, "06", "B", RE, r"Para calcular de cuántas formas se elige un grupo de $5$ personas entre $20$, sin importar el orden, ¿qué técnica se usa?",
  ["Combinaciones", "Permutaciones", "Variaciones", "Principio aditivo"], 0, ["", "el orden no importa", "el orden no importa", "no suma casos"], FH, manual=True)
Q(COMB2, "06", "M", AR, r"¿Cuál de las siguientes afirmaciones sobre técnicas de conteo es FALSA?",
  ["En permutaciones y variaciones importa el orden.", "En variaciones y combinaciones se usan solo algunos elementos.",
   "En una permutación se usan todos los elementos.", "Para contar variaciones se usa el principio aditivo."], 3,
  ["es verdadera", "es verdadera", "es verdadera", ""], FH, manual=True)
Q(COMB2, "06", "B", AR, r"¿Cómo se decide si un problema se resuelve con variaciones o con combinaciones?",
  ["Si los grupos tienen más de la mitad de los elementos.", "Si los elementos se pueden repetir.",
   "Si se usan todos los elementos.", "Si importa el orden de los elementos."], 3,
  ["no influye", "eso distingue con o sin repetición", "eso es permutación", ""], FH, manual=True)
Q(COMB2, "05", "M", RP, r"¿Cuál es el valor de $C^6_3+V^4_2+P_3$?", ["$38$", "$40$", "$42$", "$44$"], 0,
  ["", "calcula mal un término", "calcula mal", "calcula mal"], FH, v=["38", "40", "42", "44"], ans="20+12+6",
  nota="En la original estaba marcada la alternativa $40$; el valor correcto es $38$.")
Q(COMB2, "05", "A", RP, r"Si $VR^n_k$ es una variación con repetición y $CR^n_k$ una combinación con repetición, ¿cuál es el valor de "
  r"$VR^4_2-CR^3_2$?", ["$10$", "$12$", "$14$", "$16$"], 0, ["", "usa $C^3_2$", "calcula mal", "olvida restar"], FH,
  v=["10", "12", "14", "16"], ans="16-6")
Q(COMB2, "02", "B", RP, r"¿De cuántas maneras distintas se pueden ordenar las letras de la palabra PLUMA?", ["$60$", "$100$", "$120$", "$240$"], 2,
  ["divide por $2$", "calcula mal", "", "duplica"], FH, v=["60", "100", "120", "240"], ans="120")
Q(COMB8, "04", "B", RP, r"En una biblioteca hay $12$ libros de matemáticas y $8$ de física. ¿De cuántas formas se puede escoger un libro que "
  r"sea de matemáticas o de física?", ["$4$", "$12$", "$20$", "$96$"], 2, ["resta", "olvida los de física", "", "multiplica"], FH,
  v=["4", "12", "20", "96"], ans="12+8", nota="En la original estaba marcada la alternativa $4$; el valor correcto es $20$.")
Q(COMB8, "04", "M", RP, r"En un taller de álgebra hay $25$ inscritos, en uno de geometría $18$, y $7$ están en ambos. ¿Cuántos estudiantes "
  r"están inscritos en al menos uno?", ["$43$", "$50$", "$36$", "$32$"], 2, ["no resta la intersección", "suma la intersección", "", "resta dos veces"], FH,
  v=["43", "50", "36", "32"], ans="25+18-7")
Q(COMB8, "03", "B", RP, r"Una clave se forma con una letra (A, B, C o D) seguida de un número de dos cifras, del $10$ al $99$. ¿Cuántas "
  r"claves distintas hay?", ["$360$", "$400$", "$180$", "$350$"], 0, ["", "usa $100$ números", "usa la mitad", "calcula mal"], FH,
  v=["360", "400", "180", "350"], ans="4*90")
Q(COMB2, "04", "B", RP, r"En un concurso hay $10$ finalistas. ¿De cuántas maneras se pueden asignar el primer, segundo y tercer lugar?",
  ["$120$", "$720$", "$1.000$", "$5.040$"], 1, ["usa combinaciones", "", "permite repetir", "usa cuatro lugares"], FH,
  v=["120", "720", "1000", "5040"], ans="10*9*8")
Q(COMB8, "03", "M", RP, r"¿Cuántos códigos de $3$ cifras se pueden formar con los dígitos del $0$ al $5$, si se permite repetir y el código "
  r"puede empezar con $0$?", ["$60$", "$125$", "$180$", "$216$"], 3, ["no permite repetir", "olvida el $0$", "no permite el $0$ inicial", ""], FH,
  v=["60", "125", "180", "216"], ans="6**3", nota="Se aclaró que el código puede empezar con $0$; así la respuesta es $216$.")
Q(COMB2, "03", "B", RP, r"¿De cuántas formas distintas se pueden ordenar las letras de la palabra PAPA?", ["$12$", "$24$", "$6$", "$8$"], 2,
  ["divide una sola vez", "no divide", "", "calcula mal"], FH, v=["12", "24", "6", "8"], ans="24/4")
Q(COMB2, "02", "M", RP, r"¿De cuántas maneras se pueden sentar $6$ personas alrededor de una mesa redonda?", ["$120$", "$24$", "$720$", "$20$"], 0,
  ["", "usa $4!$", "usa una fila", "calcula mal"], FH, v=["120", "24", "720", "20"], ans="5*4*3*2",
  nota="En la original estaba marcada la alternativa $24$; el valor correcto es $(6-1)!=120$. La alternativa $60$ se cambió por $720$.")
Q(COMB2, "05", "B", RP, r"¿De cuántas maneras se pueden elegir $3$ estudiantes de un grupo de $10$ para una comisión, sin importar el orden?",
  ["$30$", "$120$", "$360$", "$720$"], 1, ["multiplica $3\\cdot 10$", "", "calcula mal", "usa variaciones"], FH,
  v=["30", "120", "360", "720"], ans="10*9*8/6", nota="En la original estaba marcada la alternativa $720$; el valor correcto es $120$.")
Q(COMB2, "05", "A", RP, r"¿De cuántas maneras se pueden escoger $3$ dulces de $5$ tipos distintos, si se pueden repetir tipos y el orden no importa?",
  ["$35$", "$20$", "$15$", "$10$"], 0, ["", "calcula mal", "calcula mal", "no permite repetir"], FH, v=["35", "20", "15", "10"], ans="7*6*5/6")
Q(COMB2, "02", "A", RE, r"¿De cuántas maneras se pueden ordenar $3$ mujeres y $3$ niños en una fila si los $3$ niños deben quedar juntos?",
  ["$6!$", r"$3!\cdot 3!$", r"$4!\cdot 3!$", r"$3!+3!$"], 2, ["no exige que estén juntos", "olvida mover el bloque", "", "suma en vez de multiplicar"], FH,
  v=["720", "36", "144", "12"], ans="24*6")
Q(COMB8, "06", "A", RP, r"¿Cuántos números pares de $4$ cifras distintas se pueden formar con los dígitos del $1$ al $7$?",
  ["$180$", "$240$", "$300$", "$360$"], 3, ["calcula mal", "calcula mal", "calcula mal", ""], FH, v=["180", "240", "300", "360"], ans="3*6*5*4")
Q(COMB2, "05", "M", RP, r"En una circunferencia hay $6$ puntos, sin tres colineales. ¿Cuántos triángulos se pueden formar con esos puntos como vértices?",
  ["$20$", "$30$", "$120$", "$720$"], 0, ["", "calcula mal", "usa variaciones", "usa permutaciones"], FH, v=["20", "30", "120", "720"], ans="20")
Q(COMB2, "04", "A", MO, r"Un torneo de $6$ equipos se juega todos contra todos, de ida y vuelta. Si se inscriben $2$ equipos más, ¿cuántos "
  r"partidos extra hay que agendar?", ["$30$", "$26$", "$16$", "$13$"], 1, ["da los partidos de $6$ equipos", "", "calcula mal", "solo ida"], FH,
  v=["30", "26", "16", "13"], ans="8*7-6*5")
Q(COMB2, "05", "M", MO, r"En una reunión, cada una de las $15$ personas saluda una vez a todas las demás. ¿Cuántos saludos hay en total?",
  ["$105$", "$210$", "$225$", "$120$"], 0, ["", "cuenta dos veces", "eleva al cuadrado", "calcula mal"], FH, v=["105", "210", "225", "120"], ans="15*14/2")
Q(COMB2, "04", "A", AR, r"Se forman palabras de $5$ letras distintas (con o sin significado) con las letras de CAMINO. ¿Cuál(es) de las "
  r"afirmaciones es (son) verdadera(s)?" + afirm("$60$ palabras tienen solo consonantes.", "$48$ palabras tienen C y O en los extremos.",
                                                  "$120$ palabras empiezan con A."),
  ["Solo I", "Solo II", "Solo III", "Solo II y III"], 3, ["solo hay $3$ consonantes", "III también", "II también", ""], FH, fijo=True,
  ok=2 * 4 * 3 * 2 == 48 and 5 * 4 * 3 * 2 == 120, nota="Se dejaron cuatro alternativas (la original tenía cinco).")
Q(COMB2, "06", "B", RE, r"¿Cuál de las siguientes situaciones se resuelve con una variación sin repetición?",
  ["Formar comités de $4$ personas entre $10$, sin importar el orden.", "Asignar $4$ cargos distintos a $10$ candidatos.",
   "Escoger $4$ frutas de $10$ tipos, pudiendo repetir.", "Repartir $4$ dulces iguales entre $10$ niños."], 1,
  ["es combinación", "", "es con repetición", "es combinación con repetición"], FH, manual=True)
Q(COMB8, "03", "B", RP, r"Con los dígitos $1, 2, 3, 4, 5, 6$, ¿cuántos números de dos cifras distintas se pueden formar?", ["$12$", "$24$", "$30$", "$36$"], 2,
  ["suma", "calcula mal", "", "permite repetir"], FH, v=["12", "24", "30", "36"], ans="6*5", nota="Se dejaron cuatro alternativas.")
Q(COMB8, "06", "M", RP, r"Con los dígitos $1, 2, 3, 4, 5, 6$, ¿cuántos números pares de tres cifras distintas se pueden formar?", ["$60$", "$72$", "$90$", "$108$"], 0,
  ["", "calcula mal", "calcula mal", "permite repetir"], FH, v=["60", "72", "90", "108"], ans="3*5*4", nota="Se dejaron cuatro alternativas.")
Q(COMB2, "04", "B", RP, r"En un concurso hay $12$ proyectos finalistas. ¿De cuántas maneras se pueden asignar el primer y el segundo lugar?",
  ["$132$", "$110$", "$156$", "$144$"], 0, ["", "calcula mal", "calcula mal", "permite repetir"], FH, v=["132", "110", "156", "144"], ans="12*11",
  nota="En la original las alternativas A y D eran iguales ($132$); la D se cambió por $144$.")
Q(COMB2, "06", "B", RE, r"¿Qué técnica permite calcular de cuántas formas se asignan oro, plata y bronce en una competencia de $12$ participantes?",
  ["Combinaciones", "Permutaciones", "Variaciones", "Principio aditivo"], 2, ["el orden importa", "no se usan todos", "", "no suma casos"], FH, manual=True)
Q(COMB2, "06", "M", AR, r"Una profesora debe elegir a $4$ de los $15$ estudiantes de su curso para un equipo. ¿Por qué se resuelve con una combinación?",
  ["Porque los elegidos tendrán funciones distintas.", "Porque se eligen uno a uno, en orden.",
   "Porque basta saber quiénes fueron elegidos, sin importar el orden.", "Porque se eligen todos los estudiantes."], 2,
  ["eso sería variación", "eso sería variación", "", "eso sería permutación"], FH, manual=True)
Q(COMB2, "06", "B", RE, r"¿Cuál de las siguientes situaciones corresponde a una permutación?",
  ["Repartir oro, plata y bronce entre $10$ participantes.", "Formar tríos con $10$ personas sin importar el orden.",
   "Ordenar $7$ libros distintos en un estante.", "Elegir $4$ personas de $12$ para un comité de iguales."], 2,
  ["es variación", "es combinación", "", "es combinación"], FH, manual=True)
Q(COMB8, "04", "B", RE, r"¿En cuál situación se aplica el principio aditivo?",
  ["Un estudiante elige entre $3$ jugos o $4$ bebidas para su almuerzo.", "Se asignan $2$ cargos distintos entre $10$ estudiantes.",
   "Se ordenan $5$ libros en una repisa.", "Se forman claves con $3$ de $6$ letras, sin repetir."], 0,
  ["", "es variación", "es permutación", "es variación"], FH, manual=True)
Q(COMB8, "04", "B", RP, r"Un estudiante puede inscribirse en robótica, con $6$ formas de inscripción, o en astronomía, con $8$, pero solo en uno. "
  r"¿Cuántas formas tiene de inscribirse?", ["$6$", "$12$", "$14$", "$48$"], 2, ["olvida astronomía", "calcula mal", "", "multiplica"], FH,
  v=["6", "12", "14", "48"], ans="6+8")
Q(COMB8, "03", "B", MO, r"Ámbar elige uno de $4$ restaurantes, uno de $3$ regalos y una de $2$ actividades para un aniversario. ¿De cuántas maneras "
  r"puede organizar la sorpresa?", ["$9$", "$12$", "$18$", "$24$"], 3, ["suma", "olvida las actividades", "calcula mal", ""], FH,
  v=["9", "12", "18", "24"], ans="4*3*2", nota="En la original estaba marcada la alternativa $12$; el valor correcto es $24$.")
Q(COMB2, "02", "B", RE, r"Un jugador ubica a sus $11$ futbolistas favoritos en las $11$ posiciones distintas de su equipo. ¿De cuántas formas puede organizarlos?",
  ["$10!$", r"$11\cdot 10$", "$11!$", "$10!+1$"], 2, ["deja fijo al arquero", "solo dos puestos", "", "suma en vez de multiplicar"], FH,
  v=["3628800", "110", "39916800", "3628801"], ans="39916800")
Q(COMB2, "03", "M", MO, r"Se pintarán $6$ franjas: $2$ azules, $2$ blancas y $2$ verdes. ¿De cuántas formas distintas se puede ordenar la secuencia?",
  ["$48$", "$90$", "$120$", "$720$"], 1, ["calcula mal", "", "divide mal", "no divide por las repetidas"], FH, v=["48", "90", "120", "720"], ans="720/8")
Q(COMB2, "04", "B", RP, r"Un código tiene $3$ letras distintas elegidas de $8$, y el orden importa. ¿Cuántos códigos hay?", ["$24$", "$56$", "$336$", "$512$"], 2,
  ["multiplica $3\\cdot 8$", "usa combinaciones", "", "permite repetir"], FH, v=["24", "56", "336", "512"], ans="8*7*6")
Q(COMB2, "04", "M", RP, r"Una tienda ofrece $5$ tipos de regalo. Un cliente recibe $3$ regalos, uno tras otro, pudiendo repetir tipo. ¿De cuántas "
  r"formas puede recibirlos si importa el orden?", ["$20$", "$60$", "$125$", "$243$"], 2, ["calcula mal", "no permite repetir", "", "usa $3^5$"], FH,
  v=["20", "60", "125", "243"], ans="5**3")
Q(COMB2, "05", "B", RP, r"Un jugador arma un mazo con $4$ cartas distintas de $10$ disponibles. ¿De cuántas formas puede construirlo?",
  ["$10.000$", "$210$", "$24$", "$5.040$"], 1, ["permite repetir", "", "usa $4!$", "usa variaciones"], FH, v=["10000", "210", "24", "5040"], ans="210",
  nota="La alternativa $40$ se cambió por $5.040$ (el error de usar variaciones).")
Q(COMB2, "05", "A", RP, r"Una persona compra $4$ productos de $6$ tipos de snacks, pudiendo repetir tipos y sin importar el orden. ¿De cuántas "
  r"formas puede hacer su compra?", ["$1.296$", "$126$", "$24$", "$15$"], 1, ["importa el orden", "", "usa $4!$", "no permite repetir"], FH,
  v=["1296", "126", "24", "15"], ans="9*8*7*6/24")
Q(COMB2, "05", "M", RP, r"¿Cuál es el valor de $C^5_2+V^3_2+P_4$?", ["$38$", "$40$", "$44$", "$46$"], 1, ["calcula mal", "", "calcula mal", "calcula mal"], FH,
  v=["38", "40", "44", "46"], ans="10+6+24")
Q(COMB2, "05", "A", RP, r"Si $VR^n_k$ es una variación con repetición y $CR^n_k$ una combinación con repetición, ¿cuál es el valor de $VR^3_3+CR^4_2$?",
  ["$35$", "$36$", "$37$", "$38$"], 2, ["calcula mal", "calcula mal", "", "calcula mal"], FH, v=["35", "36", "37", "38"], ans="27+10")
Q(COMB2, "03", "B", RP, r"¿Cuántas palabras distintas, con o sin significado, se forman reordenando las letras de TETE?", ["$12$", "$24$", "$6$", "$8$"], 2,
  ["divide una vez", "no divide", "", "calcula mal"], FH, v=["12", "24", "6", "8"], ans="6")

# =====================================================================================================================
# Variable aleatoria discreta y binomial
# =====================================================================================================================
Q(VAD, "01", "B", RE, r"¿Cuál de los siguientes enunciados describe una variable aleatoria discreta?",
  ["El tiempo de vida de una ampolleta.", "La cantidad de estudiantes que aprueban un examen.", "La altura de los árboles de un bosque.",
   "La temperatura ambiente."], 1, ["es continua", "", "es continua", "es continua"], FI, manual=True)
Q(VAD, "01", "M", RE, r"Se lanza un dado hasta que sale un $6$, y $X$ es el número de lanzamientos. ¿Cuál es el recorrido de $X$?",
  [r"$\{1,2,3,4,5,6\}$", r"$\{1,2,3,\ldots\}$", r"$\{0,1,2,3,\ldots\}$", r"$\{1,2,3,\ldots,100\}$"], 1,
  ["confunde con el resultado del dado", "", "incluye el $0$", "no tiene límite"], FI, manual=True)
Q(VAD, "01", "B", RE, r"Una moneda se lanza $5$ veces y $Y$ es el número de caras. ¿Cuál es el recorrido de $Y$?",
  [r"$\{0,1,2,3,4,5\}$", r"$\{1,2,3,4,5\}$", r"$\{0,1,2,3,4\}$", r"$\{1,2,3,4,5,6\}$"], 0, ["", "olvida el $0$", "olvida el $5$", "calcula mal"], FI, manual=True)
Q(VAD, "02", "M", RP, r"La función de probabilidad de $X$ es $P(X=x)=kx$ para $x=1,2,3,4$. ¿Cuál es el valor de $k$?",
  [r"$\dfrac{1}{10}$", r"$\dfrac{1}{4}$", r"$\dfrac{1}{6}$", r"$\dfrac{1}{8}$"], 0, ["", "divide por la cantidad de valores", "calcula mal", "calcula mal"], FI,
  v=["1/10", "1/4", "1/6", "1/8"], ans="1/10")
Q(VAD, "02", "M", RP, r"La probabilidad de que un producto salga defectuoso es $\frac{3}{10}$. Se eligen dos productos de forma independiente y "
  r"$X$ es el número de defectuosos. ¿Cuál es la función de probabilidad de $X$?",
  [r"$P(X=0)=\frac{9}{100}$, $P(X=1)=\frac{42}{100}$, $P(X=2)=\frac{49}{100}$", r"$P(X=0)=\frac{49}{100}$, $P(X=1)=\frac{42}{100}$, $P(X=2)=\frac{9}{100}$",
   r"$P(X=0)=\frac{25}{100}$, $P(X=1)=\frac{50}{100}$, $P(X=2)=\frac{25}{100}$", r"$P(X=0)=\frac{16}{100}$, $P(X=1)=\frac{48}{100}$, $P(X=2)=\frac{36}{100}$"], 1,
  ["invierte los extremos", "", "usa $p=\\frac12$", "usa $p=0{,}6$"], FI, ok=0.7 ** 2 == 0.49 or abs(0.7 ** 2 - 0.49) < 1e-12)
Q(VAD, "02", "M", RP, r"El $40\%$ de los clientes de una cafetería pide café especial. Dos clientes deciden de forma independiente y $X$ es el "
  r"número que pide café especial. ¿Cuál es la función de probabilidad de $X$?",
  [r"$P(X=0)=\frac{9}{25}$, $P(X=1)=\frac{12}{25}$, $P(X=2)=\frac{4}{25}$", r"$P(X=0)=\frac{16}{25}$, $P(X=1)=\frac{8}{25}$, $P(X=2)=\frac{1}{25}$",
   r"$P(X=0)=\frac13$, $P(X=1)=\frac13$, $P(X=2)=\frac13$", r"$P(X=0)=\frac14$, $P(X=1)=\frac12$, $P(X=2)=\frac14$"], 0,
  ["", "suma más de $1$", "supone equiprobables", "usa $p=\\frac12$"], FI, ok=abs(0.36 + 0.48 + 0.16 - 1) < 1e-12)
Q(VAD, "03", "M", RP, r"La función de distribución acumulada $F$ de una variable discreta $X$ salta en $x=1$, $2$ y $3$, con $F(1)=\frac{1}{5}$, "
  r"$F(2)=\frac{1}{2}$ y $F(3)=1$. ¿Cuál es $P(X=2)$?", [r"$\dfrac{1}{5}$", r"$\dfrac{3}{10}$", r"$\dfrac{1}{2}$", r"$\dfrac{4}{5}$"], 1,
  ["da $P(X=1)$", "", "da $F(2)$", "da $1-F(1)$"], FI, v=["1/5", "3/10", "1/2", "4/5"], ans="1/2-1/5")
Q(VAD, "02", "B", RE, r"Para que $p(x)$ sea una función de probabilidad de una variable aleatoria discreta, debe cumplir:",
  [r"$p(x)\geq 0$ para todo $x$ y $\sum p(x)=1$", r"$p(x)\leq 1$ para todo $x$ y $\sum p(x)=1$",
   r"$p(x)>0$ para todo $x$ y $\sum p(x)=1$", r"$p(x)\geq 0$ para todo $x$ y $\sum p(x)\leq 1$"], 0,
  ["", "permite valores negativos", "excluye el $0$", "la suma debe ser $1$"], FI, manual=True)
Q(VAD, "01", "B", RE, r"En una caja hay $10$ bolas rojas y $5$ azules. Se extraen $3$ sin reposición y $Z$ es el número de rojas. ¿Cuál es el recorrido de $Z$?",
  [r"$\{0,1,2,3\}$", r"$\{1,2,3\}$", r"$\{0,1,2\}$", r"$\{1,2,3,4\}$"], 0, ["", "olvida el $0$", "olvida el $3$", "calcula mal"], FI, manual=True)
Q(VAD, "03", "A", RP, r"La función de distribución de $X$ es $F(x)=0$ si $x<1$; $F(x)=\frac{3}{10}$ si $1\leq x<2$; $F(x)=\frac{7}{10}$ si "
  r"$2\leq x<3$; y $F(x)=1$ si $x\geq 3$. ¿Cuál es $P(1{,}5\leq X<2{,}5)$?",
  [r"$\dfrac{3}{10}$", r"$\dfrac{4}{10}$", r"$\dfrac{5}{10}$", r"$\dfrac{7}{10}$"], 1, ["da $F(1{,}5)$", "", "calcula mal", "da $F(2{,}5)$"], FI,
  v=["3/10", "4/10", "5/10", "7/10"], ans="7/10-3/10")
Q(VAD, "02", "B", RP, r"Una variable aleatoria toma los valores $1$, $2$, $3$ y $4$ con probabilidades $0{,}30$; $0{,}25$; $p$ y $0{,}10$. ¿Cuál es $p$?",
  ["$0{,}25$", "$0{,}30$", "$0{,}35$", "$0{,}40$"], 2, ["calcula mal", "calcula mal", "", "calcula mal"], FI, v=["0.25", "0.30", "0.35", "0.40"], ans="1-0.65")
Q(VAD, "03", "M", RP, r"En la tabla de distribución de $X$, ¿cuáles son los valores de $a$ y $b$, respectivamente?"
  + tabla(["$X$", "$P(X)$", "$P(X\\leq x)$"], [[0, "0{,}15", "0{,}15"], [1, "0{,}25", "0{,}40"], [2, "a", "b"], [3, "0{,}22", "0{,}82"], [4, "0{,}18", 1]]),
  [r"$0{,}18$ y $0{,}58$", r"$0{,}22$ y $0{,}62$", r"$0{,}20$ y $0{,}60$", r"$0{,}25$ y $0{,}65$"], 2, ["calcula mal", "calcula mal", "", "calcula mal"], FI,
  ok=abs(0.82 - 0.22 - 0.40 - 0.20) < 1e-9)
Q(VAD, "04", "M", RP, r"Una variable $X$ toma los valores $2$, $5$ y $8$ con probabilidades $0{,}25$; $0{,}45$ y $0{,}30$. ¿Cuál es su valor esperado?",
  ["$4{,}93$", "$5{,}15$", "$5{,}80$", "$6{,}18$"], 1, ["calcula mal", "", "calcula mal", "calcula mal"], FI, v=["4.93", "5.15", "5.80", "6.18"], ans="0.5+2.25+2.4")
Q(VAD, "05", "A", RP, r"Una variable $X$ toma los valores $1$, $3$ y $6$ con probabilidades $0{,}20$; $0{,}50$ y $0{,}30$. ¿Cuál es su varianza?",
  ["$2{,}0$", "$2{,}5$", "$3{,}25$", "$3{,}75$"], 2, ["calcula mal", "calcula mal", "", "calcula mal"], FI, v=["2.0", "2.5", "3.25", "3.75"], ans="15.5-3.5**2")
Q(VAD, "05", "A", RP, r"Una variable $X$ toma los valores $2$, $4$ y $9$ con probabilidades $0{,}25$; $0{,}40$ y $0{,}35$. ¿Cuál es aproximadamente su "
  r"desviación estándar?", ["$0{,}85$", "$1{,}12$", "$2{,}12$", "$2{,}86$"], 3, ["calcula mal", "calcula mal", "calcula mal", ""], FI,
  v=["0.85", "1.12", "2.12", "2.86"], ans="round(sqrt(35.75-5.25**2),2)",
  nota="En la original estaba marcada la alternativa $1{,}12$; el valor correcto es $2{,}86$.")
Q(BIN, "01", "B", RE, r"¿En cuál de las siguientes situaciones se puede aplicar un modelo binomial?",
  ["Se mide el tiempo que demora un estudiante en un ejercicio.", "Se lanza una moneda $8$ veces y se cuenta cuántas caras salen.",
   "Se registra la temperatura cada hora.", "Se mide la estatura de un curso y se promedia."], 1, ["es continua", "", "es continua", "es continua"], FI, manual=True)
Q(BIN, "01", "B", RE, r"La probabilidad de que una ampolleta sea defectuosa es $0{,}1$. Se eligen $10$ y $X$ es el número de defectuosas. ¿Qué es el «éxito»?",
  ["Que una ampolleta no esté defectuosa.", "Que una ampolleta esté defectuosa.", "Que todas funcionen.", "Que al menos una falle."], 1,
  ["es el fracaso", "", "no es un ensayo", "no es un ensayo"], FI, manual=True)
Q(BIN, "03", "M", RE, r"Se lanza un dado $5$ veces y $X$ es el número de veces que sale $4$. ¿Qué expresión es la función de probabilidad de $X$?",
  [r"$P(X=k)=\dfrac{1}{6^5}$", r"$P(X=k)=\dfrac{1}{6}\left(\dfrac{5}{6}\right)^{5-k}$", r"$P(X=k)=\dbinom{5}{k}\left(\dfrac{1}{6}\right)^k\left(\dfrac{5}{6}\right)^{5-k}$",
   r"$P(X=k)=\dfrac{1}{5}\left(\dfrac{1}{6}\right)^k$"], 2, ["no depende de $k$", "olvida el coeficiente", "", "no es binomial"], FI, manual=True)
Q(BIN, "03", "M", RE, r"El $20\%$ de unos reactivos tiene impurezas. Se eligen $8$ y $X$ es el número con impurezas. ¿Qué expresión es la función de probabilidad?",
  [r"$\dbinom{8}{k}(0{,}2)^{8-k}(0{,}8)^k$", r"$\dbinom{8}{k}(0{,}8)^k(0{,}2)^{8-k}$", r"$\dbinom{8}{k}(0{,}2)^k(0{,}8)^{8-k}$", r"$\dbinom{k}{8}(0{,}2)^k(0{,}8)^{8-k}$"], 2,
  ["invierte los exponentes", "invierte éxito y fracaso", "", "invierte el coeficiente"], FI, manual=True)
Q(BIN, "04", "A", RP, r"El $70\%$ de los envíos llega a tiempo. Si se eligen $5$ envíos, ¿cuál es aproximadamente la probabilidad de que al menos "
  r"$4$ lleguen a tiempo?", ["$0{,}36$", "$0{,}53$", "$0{,}64$", "$0{,}78$"], 1, ["da solo exactamente $4$", "", "calcula mal", "calcula mal"], FI,
  v=["0.36", "0.53", "0.64", "0.78"], ans="round(5*0.7**4*0.3+0.7**5,2)", nota="En la original estaba marcada la alternativa $0{,}64$; el valor correcto es $0{,}53$.")
Q(BIN, "01", "B", RE, r"Si $X\sim B(10;\,0{,}4)$ es el número de estudiantes que aprueban de un grupo de $10$, ¿cuál afirmación es correcta?",
  [r"Hay $10$ ensayos y la probabilidad de éxito es $0{,}4$.", r"Hay $4$ ensayos y la probabilidad de éxito es $0{,}10$.",
   r"$X$ es normal de media $10$ y desviación $0{,}4$.", "$X$ cuenta cuántos reprueban en promedio."], 0,
  ["", "intercambia los parámetros", "no es normal", "cuenta los que aprueban"], FI, manual=True)
Q(BIN, "03", "M", RP, r"La probabilidad de que una persona llegue puntual es $0{,}7$. Si se observan $8$ personas independientes, ¿cuál es "
  r"aproximadamente la probabilidad de que exactamente $6$ lleguen puntuales?", ["$0{,}35$", "$0{,}32$", "$0{,}30$", "$0{,}21$"], 2,
  ["calcula mal", "calcula mal", "", "calcula mal"], FI, v=["0.35", "0.32", "0.30", "0.21"], ans="round(28*0.7**6*0.3**2,2)",
  nota="En la original estaba marcada la alternativa $0{,}32$; el valor correcto es $0{,}30$ (la alternativa $0{,}29$ se ajustó).")
Q(BIN, "04", "B", RE, r"Si $X\sim B(5;\,0{,}3)$, ¿qué expresión representa $P(X\leq 2)$?",
  [r"$P(X=0)+P(X=1)+P(X=2)$", r"$P(X=2)+P(X=3)+P(X=4)$", r"$1-[P(X=4)+P(X=5)]$", r"$P(X=1)+P(X=2)$"], 0,
  ["", "suma los mayores", "olvida $P(X=3)$", "olvida $P(X=0)$"], FI, manual=True)
Q(BIN, "05", "B", RP, r"Si $X\sim B(12;\,0{,}25)$, ¿cuál es el valor esperado de $X$?", ["$2{,}5$", "$3$", "$3{,}5$", "$4$"], 1,
  ["calcula mal", "", "calcula mal", "calcula mal"], FI, v=["2.5", "3", "3.5", "4"], ans="12*0.25",
  nota="En la original estaba marcada la alternativa $3{,}5$; el valor correcto es $3$.")
Q(BIN, "05", "M", RP, r"Si $X\sim B(15;\,0{,}4)$, ¿cuál es la varianza de $X$?", ["$3{,}2$", "$3{,}4$", "$3{,}6$", "$6$"], 2,
  ["calcula mal", "calcula mal", "", "da el valor esperado"], FI, v=["3.2", "3.4", "3.6", "6"], ans="15*0.4*0.6",
  nota="La respuesta correcta ($3{,}6$) no estaba; se ajustaron las alternativas.")
Q(BIN, "05", "M", RP, r"Si $X\sim B(20;\,0{,}3)$, ¿cuál es aproximadamente la desviación estándar de $X$?", ["$1{,}5$", "$1{,}8$", "$2{,}05$", "$4{,}2$"], 2,
  ["calcula mal", "calcula mal", "", "da la varianza"], FI, v=["1.5", "1.8", "2.05", "4.2"], ans="round(sqrt(4.2),2)",
  nota="La alternativa $2{,}1$ se ajustó a $2{,}05$ y $2{,}5$ se cambió por $4{,}2$ (la varianza).")
Q(BIN, "03", "M", RP, r"Si $X\sim B(10;\,0{,}5)$, ¿cuál es aproximadamente la probabilidad de obtener exactamente $4$ éxitos?",
  ["$0{,}10$", "$0{,}15$", "$0{,}21$", "$0{,}32$"], 2, ["calcula mal", "calcula mal", "", "calcula mal"], FI, v=["0.10", "0.15", "0.21", "0.32"], ans="round(210/1024,2)")
Q(BIN, "05", "B", RP, r"Si $X\sim B(12;\,0{,}4)$, ¿cuál es el valor esperado de $X$?", ["$4{,}2$", "$4{,}6$", "$4{,}8$", "$5$"], 2,
  ["calcula mal", "calcula mal", "", "calcula mal"], FI, v=["4.2", "4.6", "4.8", "5"], ans="12*0.4")
Q(BIN, "05", "M", RP, r"Si $X\sim B(16;\,0{,}25)$, ¿cuál es aproximadamente la desviación estándar de $X$?", ["$0{,}6$", "$1{,}1$", "$1{,}7$", "$3$"], 2,
  ["calcula mal", "calcula mal", "", "da la varianza"], FI, v=["0.6", "1.1", "1.7", "3"], ans="round(sqrt(3),1)")

# =====================================================================================================================
# Distribución normal
# =====================================================================================================================
Q(NORM, "01", "B", RE, r"¿Cuál de las siguientes situaciones corresponde a una variable aleatoria continua?",
  ["El número de autos que pasan por un peaje en $10$ minutos.", "El número de libros vendidos en un día.",
   "Las horas que tarda un programa en actualizarse.", "La cantidad de correos recibidos en una mañana."], 2,
  ["es discreta", "es discreta", "", "es discreta"], FJ, manual=True)
Q(NORM, "01", "M", RP, r"La función $f(x)=k(3-x)$, con $0\leq x\leq 3$, es una función de densidad. ¿Cuál es el valor de $k$?",
  [r"$\dfrac{1}{4}$", r"$\dfrac{1}{3}$", r"$\dfrac{2}{9}$", r"$\dfrac{2}{3}$"], 2, ["calcula mal el área", "usa el largo del intervalo", "", "olvida dividir por $2$"], FJ,
  v=["1/4", "1/3", "2/9", "2/3"], ans="1/4.5", nota="En la original estaba marcada la alternativa $\\frac23$; el valor correcto es $\\frac29$.")
Q(NORM, "02", "M", RE, r"Si $X\sim N(10;\,5)$, con media $10$ y desviación estándar $5$, ¿cuál es su función de densidad?",
  [r"$\dfrac{1}{5\sqrt{2\pi}}\exp\left(-\dfrac{(x-10)^2}{50}\right)$", r"$\dfrac{1}{\sqrt{2\pi}}\exp\left(-\dfrac{(x-10)^2}{2}\right)$",
   r"$\dfrac{1}{25\sqrt{2\pi}}\exp\left(-\dfrac{(x-10)^2}{25}\right)$", r"$\dfrac{1}{5}\exp\left(-(x-10)^2\right)$"], 0,
  ["", "usa $\\sigma=1$", "usa la varianza mal", "no es normal"], FJ, manual=True)
Q(NORM, "03", "M", RP, r"Si $X\sim N(120;\,8)$, según la regla empírica, ¿cuál es aproximadamente $P(X<112)$?",
  [r"$13{,}59\%$", r"$15{,}87\%$", r"$34{,}13\%$", r"$49{,}86\%$"], 1, ["solo una franja", "", "da la franja central", "calcula mal"], FJ,
  v=["13.59", "15.87", "34.13", "49.86"], ans="50-34.13", nota="La alternativa $15{,}73\\%$ se corrigió a $15{,}87\\%$ ($50\\%-34{,}13\\%$).")
Q(NORM, "03", "M", RP, r"Si $Y\sim N(300;\,20)$, según la regla empírica, ¿cuál es aproximadamente $P(Y>340)$?",
  [r"$13{,}59\%$", r"$34{,}13\%$", r"$15{,}87\%$", r"$2{,}28\%$"], 3, ["usa una franja", "usa la central", "usa una desviación", ""], FJ,
  v=["13.59", "34.13", "15.87", "2.28"], ans="2.14+0.14", nota="La alternativa $2{,}14\\%$ se corrigió a $2{,}28\\%$ (incluye lo que queda más allá de $3\\sigma$).")
Q(NORM, "03", "M", RP, r"La duración de un dispositivo sigue $T\sim N(500;\,50)$. Según la regla empírica, ¿cuál es aproximadamente $P(450<T<600)$?",
  [r"$34{,}13\%$", r"$47{,}72\%$", r"$68{,}26\%$", r"$81{,}85\%$"], 3, ["una franja", "solo el lado derecho", "solo $\\pm\\sigma$", ""], FJ,
  v=["34.13", "47.72", "68.26", "81.85"], ans="34.13+34.13+13.59")
Q(NORM, "04", "M", RP, r"Usando la tabla de la normal estándar, ¿cuál es $P(Z<-0{,}92)$?", ["$0{,}1788$", "$0{,}8212$", "$0{,}3622$", "$0{,}0894$"], 0,
  ["", "olvida el complemento", "calcula mal", "divide por $2$"], FJ, v=["0.1788", "0.8212", "0.3622", "0.0894"], ans="1-0.8212")
Q(NORM, "04", "M", RP, r"Usando la tabla de la normal estándar, ¿cuál es $P(Z>1{,}47)$?", ["$0{,}9292$", "$0{,}0708$", "$0{,}0301$", "$0{,}1470$"], 1,
  ["olvida el complemento", "", "calcula mal", "confunde con $z$"], FJ, v=["0.9292", "0.0708", "0.0301", "0.1470"], ans="1-0.9292")
Q(NORM, "04", "B", RP, r"Usando la tabla de la normal estándar, ¿cuál es $P(Z<0{,}58)$?", ["$0{,}2810$", "$0{,}7190$", "$0{,}5620$", "$0{,}6413$"], 1,
  ["da el complemento", "", "calcula mal", "lee mal"], FJ, v=["0.2810", "0.7190", "0.5620", "0.6413"], ans="0.7190")
Q(NORM, "04", "M", RP, r"Si $Z\sim N(0;\,1)$, ¿cuál es la probabilidad de obtener un valor mayor que $-0{,}33$?", ["$0{,}3707$", "$0{,}6293$", "$0{,}7413$", "$0{,}2810$"], 1,
  ["da $P(Z<-0{,}33)$", "", "lee mal", "lee mal"], FJ, v=["0.3707", "0.6293", "0.7413", "0.2810"], ans="0.6293")
Q(NORM, "04", "M", RP, r"Usando la tabla de la normal estándar, ¿cuál es $P(0{,}75<Z<2{,}04)$?", ["$0{,}2059$", "$0{,}7734$", "$0{,}9793$", "$0{,}4108$"], 0,
  ["", "da $P(Z<0{,}75)$", "da $P(Z<2{,}04)$", "calcula mal"], FJ, v=["0.2059", "0.7734", "0.9793", "0.4108"], ans="0.9793-0.7734")
Q(NORM, "04", "M", RP, r"Usando la tabla de la normal estándar, ¿cuál es el valor de $z$ tal que $P(Z<z)=0{,}9154$?", ["$1{,}26$", "$1{,}37$", "$1{,}48$", "$1{,}62$"], 1,
  ["lee mal", "", "lee mal", "lee mal"], FJ, v=["1.26", "1.37", "1.48", "1.62"], ans="1.37")
Q(NORM, "04", "M", RP, r"Usando la tabla de la normal estándar, ¿cuál es el valor de $z$ tal que $P(Z>z)=0{,}0675$?", ["$1{,}33$", "$1{,}42$", "$1{,}49$", "$1{,}58$"], 2,
  ["lee mal", "lee mal", "", "lee mal"], FJ, v=["1.33", "1.42", "1.49", "1.58"], ans="1.49")
Q(NORM, "04", "A", MO, r"En una prueba, el $8\%$ de los estudiantes supera el puntaje de un estudiante destacado. ¿Qué valor de $z$ lo representa?",
  ["$1{,}28$", "$1{,}34$", "$1{,}41$", "$1{,}55$"], 2, ["usa el $10\\%$", "lee mal", "", "lee mal"], FJ, v=["1.28", "1.34", "1.41", "1.55"], ans="1.41")
Q(NORM, "04", "M", MO, r"Un entrenador selecciona a los deportistas sobre el percentil $70$. ¿Qué valor de $z$ es ese límite?", ["$0{,}42$", "$0{,}52$", "$0{,}67$", "$0{,}74$"], 1,
  ["lee mal", "", "usa el percentil $75$", "lee mal"], FJ, v=["0.42", "0.52", "0.67", "0.74"], ans="0.52")
Q(NORM, "04", "A", MO, r"Una empresa rechaza el $3\%$ de los productos con mayor impureza. ¿Qué valor de $z$ es el punto de corte?",
  ["$1{,}65$", "$1{,}75$", "$1{,}88$", "$2{,}05$"], 2, ["usa el $5\\%$", "lee mal", "", "usa el $2\\%$"], FJ, v=["1.65", "1.75", "1.88", "2.05"], ans="1.88")
Q(NORM, "05", "B", RE, r"Si $X\sim N(82;\,7)$, ¿cuál es el cambio de variable correcto para obtener la normal estándar $Z$?",
  [r"$Z=\dfrac{X-7}{82}$", r"$Z=\dfrac{X-82}{49}$", r"$Z=\dfrac{82-X}{7}$", r"$Z=\dfrac{X-82}{7}$"], 3,
  ["intercambia los parámetros", "divide por la varianza", "invierte la resta", ""], FJ, manual=True)
Q(NORM, "05", "M", RP, r"Si $X\sim N(64;\,6)$, usando la estandarización y la tabla, ¿cuál es aproximadamente $P(X<60)$?",
  ["$0{,}1587$", "$0{,}2514$", "$0{,}3085$", "$0{,}4013$"], 1, ["usa $z=-1$", "", "usa $z=-0{,}5$", "usa $z=-0{,}25$"], FJ,
  v=["0.1587", "0.2514", "0.3085", "0.4013"], ans="1-0.7486")
Q(NORM, "05", "M", RP, r"Si $X\sim N(95;\,9)$, ¿cuál es aproximadamente $P(X>110)$?", ["$0{,}0475$", "$0{,}0668$", "$0{,}0918$", "$0{,}1587$"], 0,
  ["", "usa $z=1{,}5$", "calcula mal", "usa $z=1$"], FJ, v=["0.0475", "0.0668", "0.0918", "0.1587"], ans="1-0.9525")
Q(NORM, "05", "A", RP, r"Si $X\sim N(180;\,15)$, ¿cuál es aproximadamente $P(170<X<210)$?", ["$0{,}6247$", "$0{,}7422$", "$0{,}7258$", "$0{,}9030$"], 2,
  ["calcula mal", "resta mal", "", "calcula mal"], FJ, v=["0.6247", "0.7422", "0.7258", "0.9030"], ans="0.9772-0.2514",
  nota="En la original estaba marcada la alternativa $0{,}7422$; el valor correcto es $0{,}7258$.")
Q(NORM, "05", "M", MO, r"La masa de un producto sigue $X\sim N(500;\,20)$. ¿Cuál es la probabilidad de que pese menos de $480$ g?",
  ["$0{,}1056$", "$0{,}1587$", "$0{,}2266$", "$0{,}3085$"], 1, ["usa $z=-1{,}25$", "", "usa $z=-0{,}75$", "usa $z=-0{,}5$"], FJ,
  v=["0.1056", "0.1587", "0.2266", "0.3085"], ans="1-0.8413")
Q(NORM, "05", "M", MO, r"Los puntajes de un examen siguen $X\sim N(300;\,25)$. ¿Cuál es la probabilidad de obtener más de $350$ puntos?",
  ["$0{,}0228$", "$0{,}0475$", "$0{,}0668$", "$0{,}0918$"], 0, ["", "usa $z=1{,}67$", "usa $z=1{,}5$", "calcula mal"], FJ,
  v=["0.0228", "0.0475", "0.0668", "0.0918"], ans="1-0.9772")
Q(NORM, "05", "A", MO, r"La frecuencia cardiaca de un grupo sigue $X\sim N(120;\,12)$. ¿Cuál es aproximadamente $P(110<X<150)$?",
  ["$0{,}6826$", "$0{,}7340$", "$0{,}7905$", "$0{,}9544$"], 2, ["usa $\\pm\\sigma$", "calcula mal", "", "usa $\\pm 2\\sigma$"], FJ,
  v=["0.6826", "0.7340", "0.7905", "0.9544"], ans="0.9938-0.2033")
Q(NORM, "06", "M", AR, r"Una variable binomial tiene $n=120$ y $p=0{,}06$. Para aproximarla por una normal se exige $np\geq 5$ y $n(1-p)\geq 5$. "
  r"¿Cuál afirmación es correcta?", [r"No se puede, porque $n(1-p)$ no cumple la condición.", r"No se puede, porque $np<5$.",
                                    "Sí se puede, porque se cumplen ambas condiciones.", r"Siempre se puede cuando $n>100$."], 2,
  ["$n(1-p)=112{,}8$", "$np=7{,}2\\geq5$", "", "depende de $p$"], FJ, ok=120 * 0.06 >= 5 and 120 * 0.94 >= 5,
  nota="En la original estaba marcada la alternativa B; como $np=7{,}2$, la correcta es C.")
Q(NORM, "06", "M", RP, r"El $12\%$ de los lápices de una fábrica tiene una falla. Si se eligen $300$ y $X$ es la cantidad defectuosa, ¿qué normal "
  r"aproxima mejor a $X$?", [r"$N(36;\,3{,}46)$", r"$N(36;\,5{,}63)$", r"$N(264;\,5{,}63)$", r"$N(264;\,3{,}46)$"], 1,
  ["calcula mal la desviación", "", "usa los no defectuosos", "usa los no defectuosos"], FJ, ok=abs((300 * 0.12 * 0.88) ** 0.5 - 5.63) < 0.01)
Q(NORM, "06", "A", RP, r"El $25\%$ de una población tiene alergias. Se eligen $200$ personas y $X$ es la cantidad con alergias. Usando la "
  r"aproximación normal (sin corrección de continuidad), ¿cuál es aproximadamente $P(X>62)$?", ["$0{,}0107$", "$0{,}0250$", "$0{,}0668$", "$0{,}1587$"], 1,
  ["calcula mal", "", "calcula mal", "usa $z=1$"], FJ, v=["0.0107", "0.0250", "0.0668", "0.1587"], ans="1-0.9750")
Q(NORM, "06", "A", RP, r"El $35\%$ de los usuarios presenta reclamos. Se eligen $300$ y $X$ es la cantidad con reclamos. Usando la aproximación "
  r"normal (sin corrección de continuidad), ¿cuál es aproximadamente $P(95<X<120)$?", ["$0{,}6222$", "$0{,}7389$", "$0{,}8525$", "$0{,}9123$"], 2,
  ["calcula mal", "calcula mal", "", "calcula mal"], FJ, v=["0.6222", "0.7389", "0.8525", "0.9123"], ans="0.9656-0.1131",
  nota="La alternativa $0{,}8544$ se ajustó al valor obtenido con la tabla, $0{,}8525$.")
Q(NORM, "07", "M", RP, r"Con $100$ mediciones, la media muestral es $60$ y $\sigma=10$. ¿Cuál es el intervalo de confianza del $95\%$ para $\mu$?",
  [r"$(57{,}50;\,62{,}50)$", r"$(58{,}04;\,61{,}96)$", r"$(59{,}00;\,61{,}00)$", r"$(56{,}20;\,63{,}80)$"], 1,
  ["usa $z=2{,}5$", "", "usa $z=1$", "calcula mal"], FJ, ok=abs(60 - 1.96 * 10 / 10 - 58.04) < 1e-9)
