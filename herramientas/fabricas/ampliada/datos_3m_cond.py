"""Teoría ampliada 3M-EST-COND (Probabilidad condicional)."""

CONTENIDO = "3M-EST-COND"
CARPETA = "contenido/datos/3M/condicional"

TABLA = (r"$\begin{array}{|c|c|c|c|}\hline  & \text{Usa lentes} & \text{No usa} & \text{Total}\\\hline "
         r"\text{Hombre} & 8 & 12 & 20\\\text{Mujer} & 6 & 14 & 20\\\hline \text{Total} & 14 & 26 & 40\\\hline \end{array}$")

B = {}

B["3M-EST-COND-01"] = dict(
    objetivo="Calcular probabilidades condicionales a partir de tablas de doble entrada.",
    explicacion=[
        r"La \textbf{probabilidad condicional} $P(A\mid B)$ es la probabilidad de $A$ sabiendo que ocurrió $B$. La "
        r"información «ocurrió $B$» \textbf{reduce el espacio muestral}: ya no interesan todos los casos, solo los de $B$.",
        r"En una tabla de doble entrada, se divide la cantidad de casos que cumplen ambas condiciones por el total de la fila "
        r"o columna de $B$, no por el total general.",
        r"En general $P(A\mid B)$ y $P(B\mid A)$ son distintas, porque se dividen por totales diferentes.",
    ],
    definiciones=[dict(titulo="Probabilidad condicional en tablas", contenido=r"P(A\mid B)=\dfrac{\text{casos de }A\text{ y }B}{\text{casos de }B}")],
    pasos=[
        r"Identifica la condición (lo que se sabe).",
        r"Ubica su total en la tabla.",
        r"Divide los casos favorables dentro de ese total.",
    ],
    ejemplos=[
        dict(enunciado=r"En un curso se registró el uso de lentes según sexo: \par\smallskip\centerline{" + TABLA + r"}\par\smallskip Si se elige una mujer al azar, ¿cuál es la probabilidad de que use lentes?",
             pasos=[r"La condición es «mujer»: total $20$.", r"Mujeres con lentes: $6$."],
             resultado=r"$P(\text{lentes}\mid\text{mujer})=\dfrac{6}{20}=\ro{0{,}3}$"),
        dict(enunciado=r"Con la misma tabla, si se elige al azar una persona que usa lentes, ¿cuál es la probabilidad de que sea mujer?",
             pasos=[r"La condición es «usa lentes»: total $14$."],
             resultado=r"$P(\text{mujer}\mid\text{lentes})=\dfrac{6}{14}=\ro{\dfrac37}$"),
        dict(enunciado=r"Con la misma tabla, compara $P(\text{lentes}\mid\text{hombre})$ con $P(\text{lentes})$.",
             pasos=[r"$\dfrac{8}{20}=0{,}4$ y $\dfrac{14}{40}=0{,}35$."],
             resultado=r"los hombres usan lentes \ro{en mayor proporción} que el total"),
    ],
    error_frecuente=r"Dividir por el total general ($40$) en lugar del total de la condición.",
    consejo=r"La palabra después de «dado» o «si» indica el denominador.",
)

B["3M-EST-COND-02"] = dict(
    objetivo="Calcular probabilidades condicionales con la fórmula.",
    explicacion=[
        r"Si $P(B)>0$, la probabilidad de $A$ dado $B$ es la razón entre la probabilidad de que ocurran ambos y la "
        r"probabilidad de $B$.",
        r"Es la misma idea de la tabla, pero con probabilidades en lugar de frecuencias: dentro de $B$, qué parte corresponde "
        r"también a $A$.",
    ],
    definiciones=[dict(titulo="Probabilidad condicional", contenido=r"P(A\mid B)=\dfrac{P(A\cap B)}{P(B)}")],
    pasos=[
        r"Calcula $P(A\cap B)$.",
        r"Calcula $P(B)$.",
        r"Divide.",
    ],
    ejemplos=[
        dict(enunciado=r"Si $P(B)=0{,}5$ y $P(A\cap B)=0{,}2$, calcula $P(A\mid B)$.",
             pasos=[r"$\dfrac{0{,}2}{0{,}5}$."],
             resultado=r"$\ro{0{,}4}$"),
        dict(enunciado=r"Se lanzan dos dados. ¿Cuál es la probabilidad de que la suma sea $7$ si el primero salió $3$?",
             pasos=[r"$P(\text{primero }3)=\dfrac{6}{36}$; $P(\text{suma }7\text{ y primero }3)=\dfrac1{36}$."],
             resultado=r"$\dfrac{1/36}{6/36}=\ro{\dfrac16}$"),
        dict(enunciado=r"El $30\%$ de los estudiantes practica fútbol y el $12\%$ practica fútbol y básquetbol. ¿Qué porcentaje de los futbolistas juega básquetbol?",
             pasos=[r"$\dfrac{0{,}12}{0{,}30}$."],
             resultado=r"$\ro{40\%}$"),
    ],
    error_frecuente=r"Dividir por $P(A)$ cuando la condición es $B$.",
    consejo=r"El denominador es siempre la probabilidad del evento conocido.",
)

B["3M-EST-COND-03"] = dict(
    objetivo="Aplicar la regla multiplicativa con diagramas de árbol.",
    explicacion=[
        r"Despejando la fórmula se obtiene la \textbf{regla multiplicativa}: $P(A\cap B)=P(A)\cdot P(B\mid A)$.",
        r"En un diagrama de árbol, las probabilidades del segundo nivel son condicionales: dependen de lo que pasó en la rama "
        r"anterior. Por ejemplo, al extraer sin reposición, la composición de la urna cambia. La probabilidad de un camino "
        r"completo es el producto de las probabilidades a lo largo de él.",
    ],
    definiciones=[dict(titulo="Regla multiplicativa", contenido=r"P(A\cap B)=P(A)\cdot P(B\mid A)")],
    pasos=[
        r"Dibuja el árbol con las ramas de cada etapa.",
        r"Ajusta las probabilidades de la segunda etapa según la primera.",
        r"Multiplica a lo largo del camino.",
    ],
    ejemplos=[
        dict(enunciado=r"Una urna tiene $4$ bolitas blancas y $6$ negras. Se sacan dos sin reposición. ¿Cuál es la probabilidad de blanca y luego negra?",
             pasos=[r"$P(B_1)=\dfrac4{10}$; quedan $9$, de ellas $6$ negras.", r"$\dfrac{4}{10}\cdot\dfrac69=\dfrac{24}{90}$."],
             resultado=r"$\ro{\dfrac{4}{15}}$"),
        dict(enunciado=r"En la misma urna, si la primera fue blanca, ¿cuál es la probabilidad de que la segunda sea negra?",
             pasos=[r"Quedan $3$ blancas y $6$ negras."],
             resultado=r"$P(N_2\mid B_1)=\ro{\dfrac69}=\dfrac23$"),
        dict(enunciado=r"En la misma urna, ¿cuál es la probabilidad de sacar dos blancas?",
             pasos=[r"$\dfrac4{10}\cdot\dfrac39=\dfrac{12}{90}$."],
             resultado=r"$\ro{\dfrac{2}{15}}$"),
    ],
    error_frecuente=r"Usar $\dfrac{6}{10}$ en la segunda extracción sin reposición.",
    consejo=r"Las ramas que salen de un mismo nodo deben sumar $1$.",
)

B["3M-EST-COND-04"] = dict(
    objetivo="Determinar si dos eventos son independientes.",
    explicacion=[
        r"$A$ y $B$ son \textbf{independientes} si saber que ocurrió $B$ no cambia la probabilidad de $A$: $P(A\mid B)=P(A)$.",
        r"De la regla multiplicativa se obtiene una condición equivalente: $P(A\cap B)=P(A)\cdot P(B)$. Basta comprobar "
        r"cualquiera de las dos.",
        r"No se debe confundir independientes con incompatibles: dos eventos incompatibles (que no pueden ocurrir juntos) y "
        r"con probabilidad positiva nunca son independientes.",
    ],
    definiciones=[dict(titulo="Independencia", contenido=r"P(A\mid B)=P(A)\quad\Longleftrightarrow\quad P(A\cap B)=P(A)\cdot P(B)")],
    pasos=[
        r"Calcula $P(A)\cdot P(B)$.",
        r"Compáralo con $P(A\cap B)$.",
        r"Si son iguales, los eventos son independientes.",
    ],
    ejemplos=[
        dict(enunciado=r"Si $P(A)=0{,}5$, $P(B)=0{,}4$ y $P(A\cap B)=0{,}2$, ¿son independientes?",
             pasos=[r"$0{,}5\cdot0{,}4=0{,}2=P(A\cap B)$."],
             resultado=r"\ro{sí, son independientes}"),
        dict(enunciado=r"En la tabla de lentes, $P(\text{lentes}\mid\text{hombre})=0{,}4$ y $P(\text{lentes})=0{,}35$. ¿Usar lentes es independiente del sexo?",
             pasos=[r"$0{,}4\neq0{,}35$: saber que es hombre cambia la probabilidad."],
             resultado=r"\ro{no son independientes}"),
        dict(enunciado=r"Al lanzar un dado, $A$: «sale par» y $B$: «sale $1$». ¿Son independientes?",
             pasos=[r"$P(A\cap B)=0$ y $P(A)P(B)=\dfrac12\cdot\dfrac16\neq0$."],
             resultado=r"\ro{no}: son incompatibles"),
    ],
    error_frecuente=r"Creer que «incompatibles» significa «independientes».",
    consejo=r"Independencia: la información de uno no cambia la probabilidad del otro.",
)

B["3M-EST-COND-05"] = dict(
    objetivo="Calcular probabilidades con el teorema de la probabilidad total.",
    explicacion=[
        r"Si los eventos $A_1, A_2,\ldots$ no se superponen y cubren todo el espacio muestral (por ejemplo, las máquinas que "
        r"fabrican un producto), entonces $B$ ocurre a través de alguno de ellos.",
        r"Por eso la probabilidad de $B$ es la \textbf{suma} de las probabilidades de todos los caminos del árbol que llegan "
        r"a $B$; cada camino se calcula con la regla multiplicativa.",
    ],
    definiciones=[dict(titulo="Probabilidad total", contenido=r"P(B)=P(A_1)\,P(B\mid A_1)+P(A_2)\,P(B\mid A_2)+\cdots")],
    pasos=[
        r"Dibuja el árbol con los $A_i$ en el primer nivel.",
        r"Multiplica en cada camino que termina en $B$.",
        r"Suma los resultados.",
    ],
    ejemplos=[
        dict(enunciado=r"La máquina A fabrica el $60\%$ de las piezas, con $2\%$ defectuosas; la B fabrica el $40\%$, con $5\%$ defectuosas. ¿Qué probabilidad hay de que una pieza sea defectuosa?",
             pasos=[r"$0{,}6\cdot0{,}02=0{,}012$.", r"$0{,}4\cdot0{,}05=0{,}02$."],
             resultado=r"$P(D)=\ro{0{,}032}$"),
        dict(enunciado=r"En el cálculo anterior, ¿qué representa cada sumando?",
             pasos=[r"$0{,}012$: pieza de A y defectuosa; $0{,}02$: pieza de B y defectuosa."],
             resultado=r"un \ro{camino del árbol}"),
        dict(enunciado=r"El $70\%$ de los días va en bus (llega tarde el $10\%$) y el resto en metro (tarde el $5\%$). ¿Qué probabilidad hay de llegar tarde?",
             pasos=[r"$0{,}7\cdot0{,}1+0{,}3\cdot0{,}05=0{,}07+0{,}015$."],
             resultado=r"$\ro{0{,}085}$"),
    ],
    error_frecuente=r"Promediar $2\%$ y $5\%$ sin ponderar por la producción de cada máquina.",
    consejo=r"Suma solo los caminos que terminan en el evento buscado.",
)

B["3M-EST-COND-06"] = dict(
    objetivo="Aplicar el teorema de Bayes.",
    explicacion=[
        r"El \textbf{teorema de Bayes} permite «invertir» la condición: si se conoce $P(B\mid A_i)$, calcula $P(A_i\mid B)$, "
        r"la probabilidad de la causa sabiendo que se observó el efecto.",
        r"Es la probabilidad del camino que pasa por $A_i$ y llega a $B$, dividida por la probabilidad total de $B$. Cuando "
        r"la causa es poco frecuente, $P(A_i\mid B)$ puede ser baja aunque $P(B\mid A_i)$ sea alta.",
    ],
    definiciones=[dict(titulo="Teorema de Bayes", contenido=r"P(A_i\mid B)=\dfrac{P(A_i)\,P(B\mid A_i)}{P(B)}")],
    pasos=[
        r"Calcula $P(B)$ con probabilidad total.",
        r"Identifica el camino de $A_i$ a $B$.",
        r"Divide ese camino por $P(B)$.",
    ],
    ejemplos=[
        dict(enunciado=r"Con las máquinas A y B anteriores, una pieza resultó defectuosa. ¿Cuál es la probabilidad de que venga de A?",
             pasos=[r"$\dfrac{0{,}012}{0{,}032}$."],
             resultado=r"$\ro{0{,}375}$"),
        dict(enunciado=r"Una enfermedad afecta al $1\%$. Un test detecta al $99\%$ de los enfermos y da falso positivo en el $5\%$ de los sanos. Si alguien da positivo, ¿qué probabilidad hay de que esté enfermo?",
             pasos=[r"$P(+)=0{,}01\cdot0{,}99+0{,}99\cdot0{,}05=0{,}0099+0{,}0495=0{,}0594$.", r"$\dfrac{0{,}0099}{0{,}0594}\approx0{,}17$."],
             resultado=r"solo $\ro{17\%}$: la mayoría de los positivos son sanos"),
        dict(enunciado=r"En el ejemplo del bus y el metro, si llegó tarde, ¿qué probabilidad hay de que haya ido en metro?",
             pasos=[r"$\dfrac{0{,}015}{0{,}085}$."],
             resultado=r"$\approx\ro{0{,}18}$"),
    ],
    error_frecuente=r"Confundir $P(\text{positivo}\mid\text{enfermo})$ con $P(\text{enfermo}\mid\text{positivo})$.",
    consejo=r"Bayes: el camino que interesa dividido por todos los caminos que llevan al dato.",
)

B["3M-EST-COND-07"] = dict(
    objetivo="Interpretar información probabilística para tomar decisiones.",
    explicacion=[
        r"Para decidir con información probabilística hay que identificar \textbf{qué condicional se informa} y \textbf{cuál "
        r"se necesita}. Confundir $P(A\mid B)$ con $P(B\mid A)$ es un error frecuente en noticias, juicios y diagnósticos.",
        r"Además, hay que considerar la frecuencia base del evento: un test muy preciso para una enfermedad rara produce "
        r"muchos falsos positivos.",
    ],
    definiciones=[dict(titulo="Cuidado", contenido=r"P(A\mid B)\ne P(B\mid A)\ \text{en general}")],
    pasos=[
        r"Traduce la afirmación a una probabilidad condicional.",
        r"Pregúntate cuál es la condición.",
        r"Compara con lo que se necesita para decidir.",
    ],
    ejemplos=[
        dict(enunciado=r"Una noticia dice: «el $80\%$ de los accidentados en bicicleta no usaba casco». ¿Qué probabilidad informa?",
             pasos=[r"La condición es haber tenido un accidente."],
             resultado=r"$\ro{P(\text{sin casco}\mid\text{accidente})}$, no el riesgo de accidentarse sin casco"),
        dict(enunciado=r"Un test tiene $99\%$ de acierto y la enfermedad es rara. ¿Qué conviene hacer con un resultado positivo?",
             pasos=[r"Por Bayes, muchos positivos son falsos."],
             resultado=r"\ro{confirmar} con un segundo examen"),
        dict(enunciado=r"«El $90\%$ de los ganadores de la lotería compró boleto en el mismo local». ¿Conviene comprar ahí?",
             pasos=[r"Informa $P(\text{local}\mid\text{gana})$; si ese local vende el $90\%$ de los boletos, la probabilidad de ganar es la misma."],
             resultado=r"\ro{no necesariamente}"),
    ],
    error_frecuente=r"Leer «el $80\%$ de los accidentados no usaba casco» como «sin casco hay $80\%$ de accidentarse».",
    consejo=r"Antes de decidir, pregunta: ¿dado qué?",
)
