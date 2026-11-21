"""Teoría ampliada 7B-EST-TABL (Tablas de frecuencia y gráficos): explicación desarrollada, pasos, ejemplos resueltos
con el razonamiento escrito, error frecuente y consejo. Se fusiona con teoria_ampliada.json (conserva las figuras)."""

CONTENIDO = "7B-EST-TABL"
CARPETA = "contenido/datos/7B/tablas"

B = {}

B["7B-EST-TABL-01"] = dict(
    objetivo="Distinguir población y muestra, y clasificar variables según el tipo de dato que entregan.",
    explicacion=[
        r"La \textbf{estadística} estudia cómo recolectar, organizar, analizar e interpretar datos para tomar decisiones. "
        r"Antes de recoger cualquier dato hay que tener claro \textbf{a quiénes} se quiere estudiar y \textbf{qué} "
        r"característica se va a observar.",
        r"La \textbf{población} es el conjunto completo de personas, objetos o hechos que interesa estudiar. Muchas veces "
        r"es imposible o muy caro observarla entera, por eso se elige una \textbf{muestra}: una parte de la población que "
        r"sí se observa. Si la muestra se elige \textbf{al azar} y es suficientemente grande, sus resultados se parecen "
        r"a los de la población.",
        r"La característica que se observa se llama \textbf{variable}. Es \textbf{cualitativa} cuando sus valores son "
        r"palabras o categorías (color favorito, medio de transporte) y \textbf{cuantitativa} cuando sus valores son "
        r"números con los que tiene sentido calcular (edad, estatura). Las cualitativas son \textbf{nominales} si sus "
        r"categorías no tienen orden y \textbf{ordinales} si lo tienen; las cuantitativas son \textbf{discretas} si se "
        r"\textbf{cuentan} (número de hermanos) y \textbf{continuas} si se \textbf{miden} y pueden tomar valores "
        r"decimales (masa, tiempo).",
    ],
    pasos=[
        r"Para población y muestra, pregúntate: ¿sobre quiénes se quiere concluir? (población) y ¿a quiénes se "
        r"observó realmente? (muestra).",
        r"Para la variable, mira sus posibles respuestas: si son palabras o categorías es cualitativa; si son números "
        r"con los que se puede calcular, es cuantitativa.",
        r"Si es cualitativa, revisa si sus categorías se pueden ordenar (ordinal) o no (nominal). Si es cuantitativa, "
        r"decide si se cuenta (discreta) o se mide (continua).",
    ],
    ejemplos=[
        dict(enunciado=r"Para conocer el deporte favorito de los ${1.200}$ estudiantes de un liceo, se encuesta a $80$ "
                       r"estudiantes elegidos al azar. Identifica la población, la muestra y la variable.",
             pasos=[r"Se quiere concluir sobre todos los estudiantes del liceo: la población son los ${1.200}$ estudiantes.",
                    r"Solo se preguntó a $80$ de ellos: esa es la muestra, una parte de la población.",
                    r"Se observa el deporte favorito, cuyas respuestas son nombres de deportes: es una variable "
                    r"cualitativa nominal, porque los deportes no tienen un orden natural."],
             resultado=r"población: \ro{${1.200}$ estudiantes}; muestra: \ro{$80$ estudiantes}; variable: \ro{cualitativa nominal}"),
        dict(enunciado=r"Clasifica la variable «talla de polera (S, M, L, XL)».",
             pasos=[r"Sus valores son letras que representan categorías, no números para calcular: es cualitativa.",
                    r"Las tallas tienen un orden claro de menor a mayor (S, M, L, XL): es ordinal."],
             resultado=r"\ro{cualitativa ordinal}"),
        dict(enunciado=r"Clasifica las variables «número de hermanos» y «tiempo que demora un estudiante en llegar al "
                       r"colegio».",
             pasos=[r"El número de hermanos es un número que se obtiene \textbf{contando} ($0, 1, 2, \ldots$); no puede "
                    r"valer $1{,}5$: es cuantitativa discreta.",
                    r"El tiempo se obtiene \textbf{midiendo} y puede tomar cualquier valor decimal ($12{,}5$ minutos, "
                    r"por ejemplo): es cuantitativa continua."],
             resultado=r"número de hermanos: \ro{cuantitativa discreta}; tiempo: \ro{cuantitativa continua}"),
    ],
    error_frecuente=r"Creer que toda variable escrita con números es cuantitativa. El número de la camiseta de un "
                    r"jugador o un número de teléfono son \textbf{cualitativos}: son etiquetas, no tiene sentido "
                    r"sumarlos ni sacar su promedio.",
    consejo=r"Para decidir si una variable cuantitativa es discreta o continua, pregúntate «¿esto se cuenta o se "
            r"mide?». Lo que se cuenta es discreto; lo que se mide con un instrumento (regla, balanza, reloj) es continuo.",
)

B["7B-EST-TABL-02"] = dict(
    objetivo="Estimar porcentajes de una población a partir de una muestra aleatoria y reconocer que es una estimación.",
    explicacion=[
        r"Cuando no se puede preguntar a toda la población, se usa una \textbf{muestra aleatoria}: cada integrante de "
        r"la población tiene la misma posibilidad de ser elegido. Así la muestra no favorece a ningún grupo y sus "
        r"resultados representan razonablemente a la población.",
        r"Con la muestra se calcula el \textbf{porcentaje} de casos que cumplen la característica, y se supone que en la "
        r"población el porcentaje es parecido. Para estimar \textbf{cuántos} casos hay en la población, se aplica ese "
        r"porcentaje al total de la población.",
        r"El resultado es una \textbf{estimación}, no un valor exacto: otra muestra podría dar un porcentaje algo distinto. "
        r"En general, las muestras más grandes y bien elegidas al azar estiman mejor que las pequeñas.",
    ],
    definiciones=[dict(titulo="Estimación a partir de una muestra",
                       contenido=r"\%\ \text{en la muestra}=\dfrac{\text{casos que cumplen}}{\text{tamaño de la muestra}}\cdot100"
                                 r"\qquad \text{estimación}=\dfrac{\%}{100}\cdot\text{población}")],
    pasos=[
        r"Divide los casos que cumplen la característica por el tamaño de la muestra y multiplica por $100$: es el "
        r"porcentaje en la muestra.",
        r"Expresa ese porcentaje como decimal y multiplícalo por el tamaño de la población.",
        r"Redacta la respuesta como estimación («se estima que aproximadamente…»), no como un dato exacto.",
    ],
    ejemplos=[
        dict(enunciado=r"En una muestra al azar de $40$ estudiantes de un colegio de $600$, $14$ viajan en micro. "
                       r"Estima cuántos estudiantes del colegio viajan en micro.",
             pasos=[r"Porcentaje en la muestra: $\dfrac{14}{40}\cdot100=35\%$.",
                    r"Se supone que en el colegio el porcentaje es parecido: $0{,}35\cdot600=210$.",
                    r"Como viene de una muestra, el resultado es una estimación."],
             resultado=r"se estima que \ro{alrededor de $210$ estudiantes} viajan en micro"),
        dict(enunciado=r"Para estimar cuántos vecinos de una comuna reciclan, se hacen dos encuestas al azar: una a $20$ "
                       r"personas da $40\%$ y otra a $200$ personas da $47\%$. ¿Cuál estimación es más confiable? Justifica.",
             pasos=[r"Ambas muestras son aleatorias, así que la diferencia está en su tamaño.",
                    r"Una muestra de $20$ personas puede variar mucho por azar: basta que cambien $2$ respuestas para "
                    r"mover el porcentaje en $10$ puntos.",
                    r"Con $200$ personas cada respuesta pesa mucho menos, así que el porcentaje es más estable."],
             resultado=r"es más confiable la de \ro{$200$ personas ($47\%$)}, por ser una muestra aleatoria más grande"),
        dict(enunciado=r"Para saber si los estudiantes de un liceo quieren más talleres deportivos, se encuesta solo a "
                       r"los integrantes del equipo de fútbol. ¿Es una buena muestra? Explica.",
             pasos=[r"La muestra no se eligió al azar: todos sus integrantes ya practican un deporte.",
                    r"Es probable que ese grupo apoye los talleres deportivos más que el resto del liceo.",
                    r"Por eso sus resultados no representan a toda la población: la muestra está \textbf{sesgada}."],
             resultado=r"\ro{no es una buena muestra}: favorece a quienes ya hacen deporte"),
    ],
    error_frecuente=r"Presentar la estimación como un dato exacto («en el colegio hay exactamente $210$ estudiantes que "
                    r"viajan en micro»). Una muestra solo permite decir que hay \textbf{aproximadamente} esa cantidad.",
    consejo=r"Antes de calcular, revisa cómo se eligió la muestra. Si no fue al azar o es muy pequeña, el cálculo puede "
            r"estar bien hecho y aun así la estimación ser mala.",
)

B["7B-EST-TABL-03"] = dict(
    objetivo="Construir tablas de frecuencias absolutas y relativas a partir de datos y comprobar sus totales.",
    explicacion=[
        r"Cuando hay muchos datos, conviene ordenarlos en una \textbf{tabla de frecuencias}. En la primera columna se "
        r"anotan los valores distintos de la variable ($x_i$) y en las siguientes cuántas veces aparece cada uno.",
        r"La \textbf{frecuencia absoluta} $f_i$ es la cantidad de veces que aparece un valor. Si se suman todas las "
        r"frecuencias absolutas se obtiene el total de datos $n$, lo que sirve para comprobar que no se olvidó ninguno.",
        r"La \textbf{frecuencia relativa} $fr_i$ indica qué parte del total representa cada valor: se calcula dividiendo "
        r"la frecuencia absoluta por $n$. Puede escribirse como fracción o decimal, y todas juntas suman $1$.",
    ],
    definiciones=[dict(titulo="Frecuencias", contenido=r"fr_i=\dfrac{f_i}{n}\qquad f_1+f_2+\cdots=n\qquad fr_1+fr_2+\cdots=1")],
    pasos=[
        r"Escribe en la primera columna los valores distintos, ordenados de menor a mayor (o las categorías).",
        r"Cuenta cuántas veces aparece cada valor (puedes marcar cada dato al contarlo) y anótalo en $f_i$.",
        r"Suma la columna $f_i$ y comprueba que da el total de datos $n$.",
        r"Divide cada $f_i$ por $n$ para obtener $fr_i$, y comprueba que la columna suma $1$.",
    ],
    ejemplos=[
        dict(enunciado=r"Se preguntó a $20$ estudiantes cuántos hermanos tienen: $0$ respondieron $4$, $1$ respondieron $7$, "
                       r"$2$ respondieron $6$ y $3$ respondieron $3$. Construye la tabla de frecuencias absolutas y relativas.",
             pasos=[r"Valores $x_i$: $0$, $1$, $2$ y $3$, con frecuencias absolutas $f_i$: $4$, $7$, $6$ y $3$.",
                    r"Comprobación: $4+7+6+3=20=n$.",
                    r"Frecuencias relativas: $\dfrac{4}{20}=0{,}2$; $\dfrac{7}{20}=0{,}35$; $\dfrac{6}{20}=0{,}3$; "
                    r"$\dfrac{3}{20}=0{,}15$.",
                    r"Comprobación: $0{,}2+0{,}35+0{,}3+0{,}15=1$."],
             resultado=r"$fr_i$: \ro{$0{,}2$; $0{,}35$; $0{,}3$; $0{,}15$}"),
        dict(enunciado=r"En un curso de $36$ estudiantes, $9$ prefieren el básquetbol. ¿Cuál es la frecuencia relativa de "
                       r"esa preferencia? Interprétala.",
             pasos=[r"$fr=\dfrac{f}{n}=\dfrac{9}{36}=\dfrac{1}{4}=0{,}25$.",
                    r"Significa que la cuarta parte del curso prefiere el básquetbol."],
             resultado=r"\ro{$0{,}25$}: uno de cada cuatro estudiantes prefiere el básquetbol"),
        dict(enunciado=r"En una tabla con $n=50$ datos faltan dos frecuencias: los valores $1$, $2$ y $3$ tienen "
                       r"$f=12$, $f=18$ y $f=8$, y el valor $4$ no aparece anotado. ¿Cuál es su frecuencia absoluta?",
             pasos=[r"Las frecuencias absolutas deben sumar $n=50$.",
                    r"Suma de las conocidas: $12+18+8=38$.",
                    r"La que falta es la diferencia: $50-38=12$."],
             resultado=r"$f_4=\ro{12}$"),
    ],
    error_frecuente=r"Dividir por la cantidad de valores distintos en lugar del total de datos. Con los valores $0$, $1$, "
                    r"$2$ y $3$ y $n=20$, la frecuencia relativa de $1$ es $\dfrac{7}{20}$, no $\dfrac{7}{4}$.",
    consejo=r"Cierra siempre la tabla con una fila de totales: si $f_i$ no suma $n$ o $fr_i$ no suma $1$, hay un error "
            r"de conteo o de cálculo antes de seguir.",
)

B["7B-EST-TABL-04"] = dict(
    objetivo="Calcular frecuencias acumuladas y porcentuales, y usarlas para responder preguntas del tipo «hasta» o «más de».",
    explicacion=[
        r"La \textbf{frecuencia absoluta acumulada} $F_i$ de un valor es la suma de su frecuencia y la de todos los "
        r"valores menores. Responde preguntas como «¿cuántos datos hay \textbf{hasta} este valor?» o «¿cuántos tienen "
        r"\textbf{a lo más}…?». La última frecuencia acumulada siempre es el total $n$.",
        r"La \textbf{frecuencia relativa porcentual} es la frecuencia relativa multiplicada por $100$: dice qué porcentaje "
        r"del total corresponde a cada valor. La \textbf{acumulada porcentual} suma esos porcentajes y termina en $100\%$.",
        r"Para preguntas del tipo «\textbf{más de}» un valor se usa el complemento: total menos los acumulados hasta ese valor.",
    ],
    definiciones=[dict(titulo="Frecuencias acumuladas y porcentuales",
                       contenido=r"F_i=f_1+f_2+\cdots+f_i\qquad fr_i\%=\dfrac{f_i}{n}\cdot100")],
    pasos=[
        r"Copia la columna $f_i$ y, fila por fila, suma la frecuencia de esa fila con la acumulada anterior.",
        r"Comprueba que la última $F_i$ es igual a $n$.",
        r"«Hasta» o «a lo más» un valor: lee directamente $F_i$ de ese valor. «Más de» un valor: calcula $n-F_i$.",
        r"Para expresarlo en porcentaje, divide por $n$ y multiplica por $100$.",
    ],
    ejemplos=[
        dict(enunciado=r"En $20$ estudiantes, el número de hermanos $0$, $1$, $2$ y $3$ tiene frecuencias $4$, $7$, $6$ y $3$. "
                       r"Calcula la columna de frecuencias acumuladas.",
             pasos=[r"$F_1=4$.", r"$F_2=4+7=11$.", r"$F_3=11+6=17$.", r"$F_4=17+3=20$, que coincide con $n$."],
             resultado=r"$F_i$: \ro{$4$; $11$; $17$; $20$}"),
        dict(enunciado=r"Con la tabla anterior, ¿cuántos estudiantes tienen a lo más $1$ hermano?",
             pasos=[r"«A lo más $1$» incluye a los que tienen $0$ o $1$ hermano.",
                    r"Eso es justamente la frecuencia acumulada hasta $1$: $F_2=4+7=11$."],
             resultado=r"\ro{$11$ estudiantes}"),
        dict(enunciado=r"Con la misma tabla, ¿qué porcentaje de los estudiantes tiene más de $1$ hermano?",
             pasos=[r"«Más de $1$» son los que tienen $2$ o $3$: $n-F_2=20-11=9$ estudiantes.",
                    r"En porcentaje: $\dfrac{9}{20}\cdot100=45\%$."],
             resultado=r"\ro{$45\%$}"),
    ],
    error_frecuente=r"Leer la frecuencia absoluta cuando se pregunta «hasta» un valor. «¿Cuántos tienen a lo más $1$ "
                    r"hermano?» no es $f_2=7$, sino $F_2=11$: hay que incluir también a los que tienen $0$.",
    consejo=r"Subraya en la pregunta las palabras «hasta», «a lo más», «como máximo» (usa $F_i$) o «más de», «al menos» "
            r"(usa el complemento o suma desde ese valor): deciden qué columna leer.",
)

B["7B-EST-TABL-05"] = dict(
    objetivo="Leer, construir e interpretar gráficos de barras simples y dobles.",
    explicacion=[
        r"El \textbf{gráfico de barras} representa cada categoría o valor con una barra. La \textbf{altura} de la barra "
        r"es la frecuencia, que se lee en el eje vertical; en el eje horizontal van las categorías. Todas las barras "
        r"tienen el mismo ancho y van separadas, porque las categorías no son continuas.",
        r"Sirve para \textbf{comparar} frecuencias de variables cualitativas o cuantitativas discretas: de un vistazo se "
        r"ve cuál es la categoría más frecuente y cuál la menos frecuente.",
        r"En un \textbf{gráfico de barras doble} cada categoría tiene dos barras de colores distintos (por ejemplo, dos "
        r"cursos), y la leyenda indica qué representa cada color. Permite comparar los dos grupos categoría por categoría.",
    ],
    pasos=[
        r"Lee el título y los nombres de los ejes: qué se representa y en qué unidad.",
        r"Revisa la escala del eje vertical (de cuánto en cuánto avanza) antes de leer cualquier altura.",
        r"Lee la altura de cada barra siguiendo con la vista una línea horizontal hasta el eje.",
        r"Responde con las frecuencias leídas: compara, suma o resta según lo que pide la pregunta.",
    ],
    ejemplos=[
        dict(enunciado=r"En un gráfico de barras sobre el deporte favorito de un curso, las barras miden: Fútbol $12$, "
                       r"Tenis $5$ y Vóleibol $8$. ¿Cuál es el deporte más elegido y cuántos estudiantes respondieron?",
             pasos=[r"La barra más alta es la de Fútbol, con $12$: es la categoría más frecuente.",
                    r"Cada estudiante elige un deporte, así que el total es la suma de las alturas: $12+5+8=25$."],
             resultado=r"\ro{Fútbol}, y respondieron \ro{$25$ estudiantes}"),
        dict(enunciado=r"Con el mismo gráfico, ¿cuántos estudiantes más prefieren fútbol que tenis? ¿Qué porcentaje del "
                       r"curso prefiere vóleibol?",
             pasos=[r"Diferencia de alturas: $12-5=7$.",
                    r"Vóleibol: $\dfrac{8}{25}\cdot100=32\%$."],
             resultado=r"\ro{$7$ estudiantes más}; vóleibol: \ro{$32\%$}"),
        dict(enunciado=r"Construye un gráfico de barras para la tabla de transporte de un curso: Micro $10$, Auto $6$, "
                       r"Caminando $8$, Bicicleta $4$.",
             pasos=[r"Eje horizontal: las cuatro categorías, separadas y con el mismo ancho.",
                    r"Eje vertical: la frecuencia, de $0$ a $10$ (la mayor), con una escala de $2$ en $2$.",
                    r"Se dibuja cada barra hasta su frecuencia y se agrega un título: «Medio de transporte de un curso»."],
             resultado=r"\ro{cuatro barras de alturas $10$, $6$, $8$ y $4$}, con título y ejes rotulados"),
    ],
    error_frecuente=r"Leer las alturas sin mirar la escala. Si el eje vertical avanza de $5$ en $5$, una barra que llega "
                    r"a la cuarta línea vale $20$, no $4$.",
    consejo=r"En un gráfico de barras doble, antes de comparar mira la leyenda: confundir los colores invierte toda la "
            r"conclusión.",
)

B["7B-EST-TABL-06"] = dict(
    objetivo="Calcular los ángulos de un gráfico circular y leer frecuencias y porcentajes a partir de él.",
    explicacion=[
        r"El \textbf{gráfico circular} muestra cómo se reparte un total entre sus partes. El círculo completo representa "
        r"el $100\%$ de los datos y cada \textbf{sector} representa una categoría.",
        r"El tamaño de cada sector es \textbf{proporcional} a su frecuencia: si una categoría tiene la cuarta parte de los "
        r"datos, su sector ocupa la cuarta parte del círculo. Como el círculo completo mide $360^\circ$, el ángulo de cada "
        r"sector es su frecuencia relativa multiplicada por $360^\circ$.",
        r"Es el gráfico adecuado para mostrar \textbf{partes de un todo}; los porcentajes de todos los sectores suman "
        r"$100\%$ y los ángulos suman $360^\circ$.",
    ],
    definiciones=[dict(titulo="Ángulo de un sector",
                       contenido=r"\text{ángulo}=\dfrac{f_i}{n}\cdot360^\circ=\dfrac{\%}{100}\cdot360^\circ")],
    pasos=[
        r"Calcula la frecuencia relativa de cada categoría: $\dfrac{f_i}{n}$.",
        r"Multiplícala por $360^\circ$ para obtener el ángulo del sector (o por $100$ para el porcentaje).",
        r"Comprueba que los ángulos suman $360^\circ$ (o los porcentajes $100\%$).",
        r"Para pasar de un porcentaje a personas, multiplica el porcentaje (como decimal) por el total.",
    ],
    ejemplos=[
        dict(enunciado=r"En una encuesta a $36$ personas, $9$ prefieren el gato como mascota. ¿Cuánto mide el ángulo de ese "
                       r"sector en un gráfico circular?",
             pasos=[r"Frecuencia relativa: $\dfrac{9}{36}=\dfrac{1}{4}$.",
                    r"Ángulo: $\dfrac{1}{4}\cdot360^\circ=90^\circ$, es decir, un cuarto del círculo."],
             resultado=r"\ro{$90^\circ$}"),
        dict(enunciado=r"En un gráfico circular de una encuesta a $400$ personas, el sector «Playa» corresponde al $25\%$. "
                       r"¿Cuántas personas eligieron playa y cuánto mide su ángulo?",
             pasos=[r"Personas: $0{,}25\cdot400=100$.",
                    r"Ángulo: $0{,}25\cdot360^\circ=90^\circ$."],
             resultado=r"\ro{$100$ personas} y un ángulo de \ro{$90^\circ$}"),
        dict(enunciado=r"Un sector de un gráfico circular mide $72^\circ$ y representa a $30$ personas. ¿Cuántas personas "
                       r"respondieron la encuesta?",
             pasos=[r"El sector es $\dfrac{72^\circ}{360^\circ}=\dfrac{1}{5}$ del círculo, o sea, el $20\%$ del total.",
                    r"Si la quinta parte son $30$ personas, el total es $5\cdot30=150$."],
             resultado=r"\ro{$150$ personas}"),
    ],
    error_frecuente=r"Usar la frecuencia absoluta como si fueran grados: $9$ personas no son $9^\circ$. Primero se "
                    r"divide por el total y luego se multiplica por $360^\circ$.",
    consejo=r"Usa las fracciones conocidas del círculo para revisar tus cálculos: la mitad son $180^\circ$, un cuarto "
            r"$90^\circ$, un tercio $120^\circ$ y un quinto $72^\circ$.",
)

B["7B-EST-TABL-07"] = dict(
    objetivo="Agrupar datos continuos en intervalos, calcular marcas de clase y leer histogramas y polígonos de frecuencias.",
    explicacion=[
        r"Cuando la variable es \textbf{continua} (estatura, tiempo, puntaje) casi no hay datos repetidos, así que se "
        r"agrupan en \textbf{intervalos} de igual \textbf{amplitud}. El intervalo $[150,155)$ incluye el $150$ pero no el "
        r"$155$, que pertenece al intervalo siguiente; así ningún dato se cuenta dos veces.",
        r"El \textbf{histograma} dibuja un rectángulo por intervalo: la base es el intervalo y la altura es su frecuencia. "
        r"A diferencia del gráfico de barras, los rectángulos van \textbf{juntos}, sin espacios, porque los intervalos "
        r"son consecutivos.",
        r"La \textbf{marca de clase} es el punto medio de un intervalo y lo representa en los cálculos. El "
        r"\textbf{polígono de frecuencias} se obtiene uniendo con segmentos los puntos (marca de clase, frecuencia), que "
        r"están en el centro del borde superior de cada rectángulo.",
    ],
    definiciones=[dict(titulo="Marca de clase y amplitud",
                       contenido=r"\text{marca de clase}=\dfrac{\text{límite inferior}+\text{límite superior}}{2}\qquad "
                                 r"\text{amplitud}=\text{límite superior}-\text{límite inferior}")],
    pasos=[
        r"Identifica los intervalos en el eje horizontal y su amplitud.",
        r"Lee la frecuencia de cada intervalo en el eje vertical (altura del rectángulo).",
        r"Calcula la marca de clase de cada intervalo con el promedio de sus límites.",
        r"Para el polígono, ubica los puntos (marca de clase, frecuencia) y únelos en orden.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula la amplitud y la marca de clase del intervalo $[150,155)$ de estaturas en cm.",
             pasos=[r"Amplitud: $155-150=5$ cm.",
                    r"Marca de clase: $\dfrac{150+155}{2}=\dfrac{305}{2}=152{,}5$ cm."],
             resultado=r"amplitud \ro{$5$ cm}; marca de clase \ro{$152{,}5$ cm}"),
        dict(enunciado=r"Un histograma de estaturas tiene los intervalos $[145,150)$, $[150,155)$, $[155,160)$ y "
                       r"$[160,165)$ con alturas $3$, $8$, $12$ y $5$. ¿Cuántas personas se midieron y cuántas miden "
                       r"menos de $155$ cm?",
             pasos=[r"Total: suma de las alturas, $3+8+12+5=28$ personas.",
                    r"Menos de $155$ cm son los dos primeros intervalos (el $155$ ya está en el tercero): $3+8=11$."],
             resultado=r"\ro{$28$ personas}; \ro{$11$} miden menos de $155$ cm"),
        dict(enunciado=r"Con el histograma anterior, ¿qué puntos se unen para dibujar el polígono de frecuencias?",
             pasos=[r"Marcas de clase: $147{,}5$; $152{,}5$; $157{,}5$ y $162{,}5$.",
                    r"Cada una se acompaña de la frecuencia de su intervalo."],
             resultado=r"\ro{$(147{,}5;\,3)$, $(152{,}5;\,8)$, $(157{,}5;\,12)$ y $(162{,}5;\,5)$}"),
    ],
    error_frecuente=r"Contar un dato que coincide con un límite en los dos intervalos. Una persona de $155$ cm va solo "
                    r"en $[155,160)$, porque el corchete $[$ incluye el límite y el paréntesis $)$ lo excluye.",
    consejo=r"Si los rectángulos tienen espacios entre ellos, no es un histograma sino un gráfico de barras: el "
            r"histograma se usa solo con intervalos consecutivos de una variable continua.",
)

B["7B-EST-TABL-08"] = dict(
    objetivo="Leer gráficos de líneas, calcular variaciones entre períodos y describir tendencias.",
    explicacion=[
        r"El \textbf{gráfico de líneas} muestra cómo cambia una variable a lo largo del \textbf{tiempo}. En el eje "
        r"horizontal van los períodos (días, meses, años) en orden, y en el vertical los valores; cada punto se une con "
        r"el siguiente mediante un segmento.",
        r"La inclinación de cada segmento indica qué ocurrió entre dos períodos: si sube, la variable \textbf{aumentó}; "
        r"si baja, \textbf{disminuyó}; si es horizontal, se \textbf{mantuvo}. Mientras más inclinado, mayor fue el cambio.",
        r"La \textbf{variación} entre dos períodos es el valor final menos el inicial: si es positiva hubo un aumento y si "
        r"es negativa, una disminución.",
    ],
    definiciones=[dict(titulo="Variación", contenido=r"\text{variación}=\text{valor final}-\text{valor inicial}")],
    pasos=[
        r"Lee el título, la unidad del eje vertical y los períodos del eje horizontal.",
        r"Lee el valor de cada punto que necesitas.",
        r"Calcula la variación restando valor final menos valor inicial, y di si fue aumento o disminución.",
        r"Para describir la tendencia, mira si la línea en general sube, baja o se mantiene.",
    ],
    ejemplos=[
        dict(enunciado=r"Un gráfico de líneas muestra la temperatura media de Temuco: $12^\circ$C en marzo y $9^\circ$C en "
                       r"abril. ¿Cuál fue la variación?",
             pasos=[r"Variación: $9-12=-3$.",
                    r"Es negativa, así que la temperatura disminuyó."],
             resultado=r"la temperatura \ro{bajó $3^\circ$C}"),
        dict(enunciado=r"Las ventas de un almacén fueron $40$, $55$ y $70$ unidades en enero, febrero y marzo. Describe la "
                       r"tendencia y estima las ventas de abril si se mantiene.",
             pasos=[r"De enero a febrero: $55-40=15$; de febrero a marzo: $70-55=15$.",
                    r"Aumentan $15$ unidades cada mes, así que la línea sube de forma constante.",
                    r"Si la tendencia se mantiene, en abril serían $70+15=85$."],
             resultado=r"tendencia creciente de \ro{$15$ por mes}; abril: \ro{alrededor de $85$}"),
        dict(enunciado=r"La asistencia a un taller fue $18$, $22$, $22$ y $16$ estudiantes en cuatro semanas. ¿Entre qué "
                       r"semanas hubo el mayor cambio?",
             pasos=[r"Variaciones: $22-18=4$; $22-22=0$; $16-22=-6$.",
                    r"El mayor cambio es el de mayor valor sin importar el signo: $6$, una disminución."],
             resultado=r"entre \ro{la tercera y la cuarta semana}, con una baja de $6$"),
    ],
    error_frecuente=r"Restar en el orden inverso y perder el sentido del cambio: de $12^\circ$ a $9^\circ$ la variación es "
                    r"$9-12=-3$ (bajó), no $+3$.",
    consejo=r"Usa el gráfico de líneas solo cuando el eje horizontal sea el tiempo: unir con líneas categorías como "
            r"«fútbol» y «tenis» no tiene sentido.",
)

B["7B-EST-TABL-09"] = dict(
    objetivo="Elegir el gráfico adecuado para un conjunto de datos y detectar gráficos que pueden inducir a error.",
    explicacion=[
        r"Cada gráfico responde mejor a una pregunta distinta. El de \textbf{barras} sirve para \textbf{comparar} "
        r"categorías; el \textbf{circular}, para mostrar \textbf{partes de un todo}; el \textbf{histograma}, para una "
        r"variable \textbf{continua} agrupada en intervalos; y el de \textbf{líneas}, para ver la \textbf{variación en el tiempo}.",
        r"Para elegir, primero identifica el tipo de variable y luego qué se quiere mostrar: una comparación, un reparto "
        r"o un cambio. Un buen gráfico tiene título, ejes rotulados con su unidad y una escala pareja.",
        r"Al leer gráficos de medios de comunicación, revisa si el eje vertical \textbf{parte en $0$}: si parte en un "
        r"valor mayor, las diferencias se ven mucho más grandes de lo que son.",
    ],
    pasos=[
        r"Identifica la variable: ¿es cualitativa, cuantitativa discreta o continua?",
        r"Decide qué se quiere mostrar: comparar categorías, partes de un total o cambios en el tiempo.",
        r"Elige el gráfico que corresponde y justifica con esas dos razones.",
        r"Si analizas un gráfico ya hecho, revisa título, ejes, escala y si el eje vertical parte en $0$.",
    ],
    ejemplos=[
        dict(enunciado=r"Una familia quiere mostrar qué porcentaje de su presupuesto mensual destina a alimentación, "
                       r"arriendo, transporte y otros. ¿Qué gráfico conviene? Justifica.",
             pasos=[r"Los gastos son las partes de un total: el presupuesto completo.",
                    r"El gráfico que muestra cómo se reparte un todo es el circular, y sus porcentajes suman $100\%$."],
             resultado=r"un \ro{gráfico circular}"),
        dict(enunciado=r"Se registró la temperatura máxima de una ciudad cada día de una semana. ¿Qué gráfico conviene? "
                       r"Justifica.",
             pasos=[r"La variable cambia a lo largo del tiempo (los días de la semana, en orden).",
                    r"Para ver si sube, baja o se mantiene de un día a otro se usa el gráfico de líneas."],
             resultado=r"un \ro{gráfico de líneas}"),
        dict(enunciado=r"Un gráfico de barras compara las ventas de dos marcas: $102$ y $108$ unidades. Su eje vertical "
                       r"empieza en $100$, y la barra de la segunda marca se ve cuatro veces más alta. ¿Es correcta esa "
                       r"impresión?",
             pasos=[r"Como el eje parte en $100$, las barras muestran solo $2$ y $8$ unidades sobre ese valor.",
                    r"La diferencia real es $108-102=6$ unidades, cerca de un $6\%$ de $102$.",
                    r"El gráfico exagera la diferencia porque su eje vertical no parte en $0$."],
             resultado=r"\ro{no}: la diferencia real es de solo $6$ unidades"),
    ],
    error_frecuente=r"Elegir el gráfico circular para datos que no forman un total (por ejemplo, la temperatura de cada "
                    r"día): sumar temperaturas no tiene sentido, así que no hay un «todo» que repartir.",
    consejo=r"Justifica tu elección con dos razones: el tipo de variable y lo que se quiere mostrar. Con eso la elección "
            r"del gráfico deja de ser una adivinanza.",
)
