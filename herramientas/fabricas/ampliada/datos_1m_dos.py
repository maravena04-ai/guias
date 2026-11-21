"""Teoría ampliada 1M-EST-DOS (Dos variables)."""

CONTENIDO = "1M-EST-DOS"
CARPETA = "contenido/datos/1M/dos_variables"

TABLA = (r"$\begin{array}{|c|c|c|c|}\hline  & \text{Fútbol} & \text{Básquetbol} & \text{Total}\\\hline \text{Hombres} & 12 & 5 & 17\\"
         r"\text{Mujeres} & 6 & 9 & 15\\\hline \text{Total} & 18 & 14 & 32\\\hline \end{array}$")

B = {}

B["1M-EST-DOS-01"] = dict(
    objetivo="Leer y completar tablas de doble entrada.",
    explicacion=[
        r"Una \textbf{tabla de doble entrada} registra dos características de una misma población: una en las filas y otra "
        r"en las columnas. Cada celda interior es una \textbf{frecuencia conjunta}: cuántos cumplen a la vez la condición de "
        r"la fila y la de la columna.",
        r"Los totales de cada fila y de cada columna son las \textbf{frecuencias marginales}. En la esquina inferior derecha "
        r"está el total general $n$.",
        r"Como las celdas de una fila suman su total, se pueden completar datos faltantes restando.",
    ],
    definiciones=[dict(titulo="Totales", contenido=r"\sum\text{celdas}=\sum\text{totales de fila}=\sum\text{totales de columna}=n")],
    pasos=[
        r"Identifica qué variable está en las filas y cuál en las columnas.",
        r"Para una frecuencia conjunta, busca la celda de cruce.",
        r"Para completar, usa que cada fila y columna suman su total.",
    ],
    ejemplos=[
        dict(enunciado=r"En la tabla de preferencia deportiva según sexo " + TABLA + r", ¿cuántas mujeres prefieren básquetbol y cuántas personas prefieren fútbol?",
             pasos=[r"Cruce de «Mujeres» y «Básquetbol»: $9$.", r"Total de la columna «Fútbol»: $18$."],
             resultado=r"\ro{$9$ mujeres}; \ro{$18$ personas} prefieren fútbol"),
        dict(enunciado=r"El total de una fila es $17$ y una de sus dos celdas es $12$. ¿Cuánto vale la otra?",
             pasos=[r"$17-12=5$."],
             resultado=r"\ro{$5$}"),
        dict(enunciado=r"En la tabla anterior, ¿cuántos hombres hay y cuántas personas en total?",
             pasos=[r"Total de la fila «Hombres»: $17$.", r"Total general: $32$."],
             resultado=r"\ro{$17$ hombres} de \ro{$32$ personas}"),
    ],
    error_frecuente=r"Confundir una celda (frecuencia conjunta) con un total (frecuencia marginal).",
    consejo=r"Comprueba que la suma de los totales de fila sea igual a la de los totales de columna.",
)

B["1M-EST-DOS-02"] = dict(
    objetivo="Calcular e interpretar porcentajes en tablas de doble entrada.",
    explicacion=[
        r"En una tabla de doble entrada, un porcentaje se puede calcular respecto de tres totales distintos: el \textbf{total "
        r"general}, el \textbf{total de la fila} o el \textbf{total de la columna}. Cada uno responde una pregunta diferente.",
        r"«¿Qué porcentaje de las mujeres prefiere básquetbol?» se calcula sobre el total de mujeres. «¿Qué porcentaje del "
        r"curso son mujeres que prefieren básquetbol?» se calcula sobre el total general.",
        r"Para \textbf{comparar grupos de distinto tamaño}, se usan porcentajes por fila (o por columna), no cantidades.",
    ],
    definiciones=[dict(titulo="Porcentaje por fila", contenido=r"\%\text{ de la fila}=\dfrac{\text{celda}}{\text{total de la fila}}\cdot100")],
    pasos=[
        r"Lee con atención «de quiénes» se pide el porcentaje.",
        r"Elige el total correspondiente como denominador.",
        r"Divide y multiplica por $100$.",
    ],
    ejemplos=[
        dict(enunciado=r"Con la tabla " + TABLA + r", ¿qué porcentaje de las mujeres prefiere básquetbol?",
             pasos=[r"Se calcula sobre el total de mujeres: $\dfrac{9}{15}\cdot100$."],
             resultado=r"\ro{$60\%$}"),
        dict(enunciado=r"Con la misma tabla, ¿qué porcentaje del total son mujeres que prefieren básquetbol?",
             pasos=[r"$\dfrac{9}{32}\cdot100\approx28{,}1$."],
             resultado=r"\ro{$\approx28{,}1\%$}"),
        dict(enunciado=r"¿En qué grupo es más popular el fútbol: hombres o mujeres?",
             pasos=[r"Hombres: $\dfrac{12}{17}\approx70{,}6\%$.", r"Mujeres: $\dfrac{6}{15}=40\%$."],
             resultado=r"entre los \ro{hombres}"),
    ],
    error_frecuente=r"Comparar cantidades de grupos de distinto tamaño: hay que comparar porcentajes.",
    consejo=r"La palabra que sigue a «de los/las» indica el denominador.",
)

B["1M-EST-DOS-03"] = dict(
    objetivo="Representar dos variables cuantitativas con una nube de puntos.",
    explicacion=[
        r"Cuando se miden dos variables \textbf{cuantitativas} en cada persona u objeto (horas de estudio y nota, estatura y "
        r"masa), cada par $(x,y)$ se representa como un punto en el plano.",
        r"El conjunto de todos los puntos es la \textbf{nube de puntos} o diagrama de dispersión. En el eje $X$ se ubica "
        r"habitualmente la variable que podría explicar a la otra.",
        r"Rectas horizontales o verticales ayudan a contar puntos que cumplen una condición, como «nota mayor que $5$».",
    ],
    definiciones=[dict(titulo="Nube de puntos", contenido=r"(x_i,y_i)\ \to\ \text{un punto por cada dato}")],
    pasos=[
        r"Define qué variable va en cada eje y elige escalas adecuadas.",
        r"Ubica un punto por cada par de datos.",
        r"Observa la forma general de la nube.",
    ],
    ejemplos=[
        dict(enunciado=r"Un estudiante estudió $3$ horas y obtuvo nota $6$. ¿Qué punto lo representa si $x$ son horas e $y$ la nota?",
             pasos=[r"El par ordenado es (horas, nota)."],
             resultado=r"$\ro{(3,6)}$"),
        dict(enunciado=r"En una nube de notas, ¿cómo se cuentan los estudiantes con nota mayor que $5$?",
             pasos=[r"Se traza la recta horizontal $y=5$.", r"Se cuentan los puntos que quedan por encima."],
             resultado=r"los puntos \ro{sobre la recta $y=5$}"),
        dict(enunciado=r"Datos: $(1,4)$, $(2,5)$, $(3,6)$, $(4,6{,}5)$, $(5,7)$. Describe la nube.",
             pasos=[r"Al aumentar $x$, $y$ también aumenta.", r"Los puntos suben de izquierda a derecha."],
             resultado=r"nube \ro{ascendente}"),
    ],
    error_frecuente=r"Intercambiar los ejes al ubicar los puntos: primero va $x$ (horizontal).",
    consejo=r"Rotula los ejes con el nombre de la variable y su unidad.",
)

B["1M-EST-DOS-04"] = dict(
    objetivo="Reconocer el tipo de relación entre dos variables y estimar valores con una recta de tendencia.",
    explicacion=[
        r"En una nube de puntos, si al aumentar $x$ la variable $y$ tiende a aumentar, la relación es \textbf{positiva} "
        r"(la nube sube). Si tiende a disminuir, es \textbf{negativa} (la nube baja). Si no se ve ningún patrón, no hay "
        r"relación lineal.",
        r"Una \textbf{recta de tendencia}, trazada a mano por el centro de la nube, resume la relación y permite "
        r"\textbf{estimar} valores. Las estimaciones son confiables solo dentro del rango de los datos observados.",
        r"Que dos variables estén relacionadas no significa que una cause la otra.",
    ],
    definiciones=[dict(titulo="Tipos de relación", contenido=r"\text{relación positiva, negativa o nula}")],
    pasos=[
        r"Observa si la nube sube, baja o no tiene forma.",
        r"Si hay tendencia, traza una recta por el centro de la nube.",
        r"Usa la recta para estimar, solo dentro del rango de los datos.",
    ],
    ejemplos=[
        dict(enunciado=r"¿Qué relación esperas entre la temperatura del día y la venta de helados?",
             pasos=[r"Días más calurosos tienden a tener más ventas."],
             resultado=r"relación \ro{positiva}"),
        dict(enunciado=r"La recta de tendencia de unos datos es $y=3x+20$, con $x$ entre $0$ y $15$. Estima $y$ para $x=10$.",
             pasos=[r"$y=3\cdot10+20=50$.", r"$x=10$ está dentro del rango: la estimación es razonable."],
             resultado=r"$y\approx\ro{50}$"),
        dict(enunciado=r"¿Qué relación esperas entre la cantidad de horas frente a una pantalla y las horas de sueño?",
             pasos=[r"Más horas de pantalla suelen asociarse a menos horas de sueño."],
             resultado=r"relación \ro{negativa}"),
    ],
    error_frecuente=r"Usar la recta para estimar muy lejos de los datos (por ejemplo, $x=100$ cuando los datos llegan a $15$).",
    consejo=r"Al trazar la recta a mano, deja más o menos la misma cantidad de puntos a cada lado.",
)

B["1M-EST-DOS-05"] = dict(
    objetivo="Comparar dos poblaciones representadas en una misma nube de puntos.",
    explicacion=[
        r"Si en una misma nube se dibujan dos poblaciones con colores o símbolos distintos, se puede observar si ocupan "
        r"zonas diferentes del plano.",
        r"Una recta trazada a mano que deje la mayoría de los puntos de cada color a un lado ayuda a \textbf{separarlas}. Esa "
        r"recta permite \textbf{clasificar} un dato nuevo según el lado en que quede.",
        r"Es la idea básica de muchos métodos de clasificación usados en ciencia de datos.",
    ],
    definiciones=[dict(titulo="Clasificación", contenido=r"\text{sobre la recta: grupo 1}\qquad\text{bajo la recta: grupo 2}")],
    pasos=[
        r"Observa en qué zona se concentra cada grupo.",
        r"Traza una recta que los separe lo mejor posible.",
        r"Clasifica los datos nuevos según su lado.",
    ],
    ejemplos=[
        dict(enunciado=r"En una nube con $x$: horas de deporte semanales e $y$: horas de pantalla, el curso A está arriba a la izquierda y el curso B abajo a la derecha. ¿Qué curso hace más deporte?",
             pasos=[r"El curso B está más a la derecha, con valores de $x$ mayores."],
             resultado=r"el \ro{curso B}"),
        dict(enunciado=r"Con la recta que separa ambos cursos, un estudiante nuevo queda bajo la recta. ¿A qué grupo se parece?",
             pasos=[r"Bajo la recta están principalmente los puntos del curso B."],
             resultado=r"al \ro{curso B}"),
        dict(enunciado=r"Si hay muchos puntos de ambos colores mezclados en la misma zona, ¿sirve la recta para clasificar?",
             pasos=[r"La recta no logra separar los grupos."],
             resultado=r"\ro{no es confiable}"),
    ],
    error_frecuente=r"Clasificar con seguridad un dato que cae justo en la zona donde los grupos se mezclan.",
    consejo=r"Describe cada grupo con palabras («más deporte, menos pantalla») antes de concluir.",
)

B["1M-EST-DOS-06"] = dict(
    objetivo="Resolver problemas que involucran dos variables.",
    explicacion=[
        r"Para resolver problemas con dos variables, primero decide cómo organizar los datos: si son \textbf{cualitativas} "
        r"(sexo, preferencia), en una tabla de doble entrada; si son \textbf{cuantitativas} (estatura, masa), en una nube de "
        r"puntos.",
        r"Calcula los porcentajes respecto del grupo adecuado y concluye con cuidado: que dos variables estén asociadas no "
        r"significa que una cause la otra.",
        r"Un porcentaje de un porcentaje se calcula multiplicando: el $40\%$ del $60\%$ es $0{,}4\cdot0{,}6=0{,}24$.",
    ],
    definiciones=[dict(titulo="Organización", contenido=r"\text{cualitativas: tabla}\qquad\text{cuantitativas: nube}")],
    pasos=[
        r"Identifica el tipo de variables y organiza los datos.",
        r"Calcula frecuencias o porcentajes respecto del grupo correcto.",
        r"Concluye en el contexto, sin afirmar causas.",
    ],
    ejemplos=[
        dict(enunciado=r"En un curso, el $60\%$ son mujeres y el $40\%$ de ellas usa lentes. ¿Qué porcentaje del curso son mujeres con lentes?",
             pasos=[r"$0{,}40\cdot0{,}60=0{,}24$."],
             resultado=r"\ro{$24\%$} del curso"),
        dict(enunciado=r"¿Cómo conviene representar la relación entre estatura y masa corporal de un grupo?",
             pasos=[r"Ambas variables son cuantitativas."],
             resultado=r"con una \ro{nube de puntos}"),
        dict(enunciado=r"Se observa que en las ciudades con más bomberos hay más incendios. ¿Los bomberos causan incendios?",
             pasos=[r"Ambas cantidades crecen con el tamaño de la ciudad.", r"Hay asociación, pero no causa."],
             resultado=r"\ro{no}: la asociación se explica por una tercera variable"),
    ],
    error_frecuente=r"Concluir causalidad a partir de una asociación entre variables.",
    consejo=r"Pregúntate siempre si hay otra variable que explique la relación.",
)
