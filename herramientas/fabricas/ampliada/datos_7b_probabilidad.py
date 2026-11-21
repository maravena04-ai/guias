"""Teoría ampliada 7B-EST-PROB (Probabilidad experimental y teórica)."""

CONTENIDO = "7B-EST-PROB"
CARPETA = "contenido/datos/7B/probabilidad"

B = {}

B["7B-EST-PROB-01"] = dict(
    objetivo="Reconocer experimentos aleatorios, escribir su espacio muestral y clasificar eventos.",
    explicacion=[
        r"Un \textbf{experimento aleatorio} es una acción cuyo resultado no se puede predecir con seguridad, aunque sí se "
        r"conocen todos los resultados posibles: lanzar un dado, sacar una bolita de una urna o girar una ruleta. Si el "
        r"resultado se puede saber de antemano (soltar una piedra y ver si cae), el experimento es \textbf{determinista}.",
        r"El \textbf{espacio muestral}, que se anota $\Omega$, es el conjunto de \textbf{todos} los resultados posibles. "
        r"Por ejemplo, al lanzar un dado común, $\Omega=\{1,2,3,4,5,6\}$.",
        r"Un \textbf{evento} es una parte del espacio muestral: los resultados que cumplen una condición. Un evento es "
        r"\textbf{seguro} si contiene todos los resultados (siempre ocurre), \textbf{imposible} si no contiene ninguno "
        r"(nunca ocurre) y \textbf{posible} si ocurre a veces.",
    ],
    pasos=[
        r"Describe el experimento y escribe entre llaves todos sus resultados posibles: ese es $\Omega$.",
        r"Lee la condición del evento y marca, en $\Omega$, los resultados que la cumplen.",
        r"Clasifica el evento: si están todos es seguro, si no hay ninguno es imposible y en otro caso es posible.",
    ],
    ejemplos=[
        dict(enunciado=r"Al lanzar un dado común, escribe el espacio muestral y el evento $A$: «obtener un número par».",
             pasos=[r"Los resultados posibles son las seis caras: $\Omega=\{1,2,3,4,5,6\}$.",
                    r"De ellos, los pares son el $2$, el $4$ y el $6$.",
                    r"El evento tiene algunos resultados pero no todos: es un evento posible."],
             resultado=r"$\Omega=\{1,2,3,4,5,6\}$ y $A=\ro{\{2,4,6\}}$"),
        dict(enunciado=r"Al lanzar un dado común, clasifica los eventos «obtener $7$» y «obtener un número menor que $7$».",
             pasos=[r"Ninguna cara del dado tiene un $7$: el evento no contiene resultados, es imposible.",
                    r"Todas las caras ($1$ a $6$) son menores que $7$: el evento contiene todo $\Omega$, es seguro."],
             resultado=r"«obtener $7$»: \ro{imposible}; «menor que $7$»: \ro{seguro}"),
        dict(enunciado=r"Se lanzan dos monedas. Escribe el espacio muestral y el evento «obtener al menos una cara».",
             pasos=[r"Cada moneda puede salir cara ($C$) o sello ($S$); hay que anotar qué sale en la primera y qué en la "
                    r"segunda: $\Omega=\{CC,CS,SC,SS\}$.",
                    r"«Al menos una cara» significa una o dos caras: $CC$, $CS$ y $SC$."],
             resultado=r"$\Omega=\{CC,CS,SC,SS\}$; evento: \ro{$\{CC,CS,SC\}$}"),
    ],
    error_frecuente=r"Al lanzar dos monedas, escribir solo $\{2\text{ caras},\ 1\text{ cara},\ 0\text{ caras}\}$. "
                    r"«Una cara» ocurre de dos maneras ($CS$ y $SC$), y si se juntan se pierde información para calcular "
                    r"probabilidades.",
    consejo=r"Antes de calcular cualquier probabilidad, escribe el espacio muestral completo. Es el paso que más errores "
            r"evita en todo el tema.",
)

B["7B-EST-PROB-02"] = dict(
    objetivo="Estimar la probabilidad de un evento a partir de la frecuencia relativa obtenida al repetir un experimento.",
    explicacion=[
        r"Hay experimentos en que los resultados \textbf{no} tienen la misma posibilidad: una chinche puede caer con la "
        r"punta hacia arriba o de lado, pero no sabemos de antemano cuál es más probable. En esos casos la probabilidad se "
        r"\textbf{estima} experimentando.",
        r"Se repite el experimento muchas veces y se cuenta cuántas veces ocurre el evento. La \textbf{frecuencia relativa} "
        r"(veces que ocurrió dividido por el número de repeticiones) es la \textbf{probabilidad experimental} del evento.",
        r"Con esa probabilidad se puede predecir cuántas veces ocurrirá el evento en una cantidad mayor de repeticiones: "
        r"se multiplica la probabilidad por el nuevo número de repeticiones. Es una predicción aproximada, no exacta.",
    ],
    definiciones=[dict(titulo="Probabilidad experimental",
                       contenido=r"P(A)\approx\dfrac{\text{veces que ocurre }A}{\text{número de repeticiones}}")],
    pasos=[
        r"Identifica cuántas veces se repitió el experimento y cuántas veces ocurrió el evento.",
        r"Divide: veces que ocurrió entre repeticiones. Ese cociente es la probabilidad experimental.",
        r"Para predecir, multiplica la probabilidad por la nueva cantidad de repeticiones.",
    ],
    ejemplos=[
        dict(enunciado=r"Una chinche se lanzó $40$ veces y cayó con la punta hacia arriba $12$ veces. Estima la "
                       r"probabilidad de que caiga con la punta hacia arriba.",
             pasos=[r"Repeticiones: $40$; veces que ocurrió el evento: $12$.",
                    r"Frecuencia relativa: $\dfrac{12}{40}=\dfrac{3}{10}=0{,}3$."],
             resultado=r"$P\approx\ro{0{,}3}$, es decir, un $30\%$"),
        dict(enunciado=r"Con la estimación anterior, ¿cuántas veces se espera que la chinche caiga con la punta hacia "
                       r"arriba si se lanza $500$ veces?",
             pasos=[r"Veces esperadas = probabilidad por repeticiones: $0{,}3\cdot500=150$.",
                    r"Es una predicción: en la práctica puede salir un número cercano, como $143$ o $158$."],
             resultado=r"\ro{alrededor de $150$ veces}"),
        dict(enunciado=r"Un curso lanzó un vaso plástico $200$ veces: cayó de lado $150$ veces, boca abajo $35$ y boca "
                       r"arriba $15$. Estima la probabilidad de cada posición.",
             pasos=[r"De lado: $\dfrac{150}{200}=0{,}75$.",
                    r"Boca abajo: $\dfrac{35}{200}=0{,}175$; boca arriba: $\dfrac{15}{200}=0{,}075$.",
                    r"Comprobación: $0{,}75+0{,}175+0{,}075=1$, porque siempre ocurre alguna de las tres."],
             resultado=r"\ro{$0{,}75$; $0{,}175$ y $0{,}075$}"),
    ],
    error_frecuente=r"Suponer que todos los resultados son igual de probables sin haberlo comprobado. Para la chinche no se "
                    r"puede decir «son dos posiciones, entonces es $\dfrac{1}{2}$»: los datos muestran que no es así.",
    consejo=r"Mientras más veces se repita el experimento, más confiable es la estimación. Si puedes, junta los "
            r"resultados de todo el curso antes de calcular.",
)

B["7B-EST-PROB-03"] = dict(
    objetivo="Calcular probabilidades con la regla de Laplace en experimentos con resultados equiprobables.",
    explicacion=[
        r"Cuando todos los resultados de un experimento tienen \textbf{la misma posibilidad} de ocurrir (un dado "
        r"equilibrado, una moneda normal, bolitas del mismo tamaño en una urna), se dice que son \textbf{equiprobables} y la "
        r"probabilidad se puede calcular sin experimentar.",
        r"La \textbf{regla de Laplace} dice que la probabilidad de un evento es la cantidad de \textbf{casos favorables} "
        r"(resultados que cumplen el evento) dividida por la cantidad de \textbf{casos posibles} (todos los resultados del "
        r"espacio muestral).",
        r"Esta probabilidad se llama \textbf{teórica}. Si los resultados no son equiprobables (una ruleta con sectores de "
        r"distinto tamaño), la regla no se aplica directamente.",
    ],
    definiciones=[dict(titulo="Regla de Laplace", contenido=r"P(A)=\dfrac{\text{casos favorables}}{\text{casos posibles}}")],
    pasos=[
        r"Comprueba que los resultados son equiprobables.",
        r"Cuenta los casos posibles: todos los elementos de $\Omega$.",
        r"Cuenta los casos favorables: los que cumplen el evento.",
        r"Divide favorables entre posibles y simplifica la fracción.",
    ],
    ejemplos=[
        dict(enunciado=r"Una urna tiene $3$ bolitas rojas y $5$ azules, todas iguales salvo el color. Se saca una al azar. "
                       r"¿Cuál es la probabilidad de que sea roja?",
             pasos=[r"Las bolitas son iguales en tamaño, así que cada una tiene la misma posibilidad de salir.",
                    r"Casos posibles: $3+5=8$ bolitas. Casos favorables: las $3$ rojas.",
                    r"$P(\text{roja})=\dfrac{3}{8}$."],
             resultado=r"$P(\text{roja})=\ro{\dfrac{3}{8}}$"),
        dict(enunciado=r"Al lanzar un dado común, ¿cuál es la probabilidad de obtener un número primo?",
             pasos=[r"Casos posibles: $6$ caras.",
                    r"Los primos entre $1$ y $6$ son $2$, $3$ y $5$ (el $1$ no es primo): $3$ casos favorables.",
                    r"$P=\dfrac{3}{6}=\dfrac{1}{2}$."],
             resultado=r"$P=\ro{\dfrac{1}{2}}$"),
        dict(enunciado=r"En una bolsa hay fichas numeradas del $1$ al $20$. Se saca una al azar. ¿Cuál es la probabilidad "
                       r"de que sea múltiplo de $3$?",
             pasos=[r"Casos posibles: $20$ fichas.",
                    r"Múltiplos de $3$ hasta $20$: $3, 6, 9, 12, 15, 18$, que son $6$ casos favorables.",
                    r"$P=\dfrac{6}{20}=\dfrac{3}{10}$."],
             resultado=r"$P=\ro{\dfrac{3}{10}}$"),
    ],
    error_frecuente=r"Dividir los favorables por los desfavorables. Con $3$ rojas y $5$ azules, la probabilidad de roja "
                    r"es $\dfrac{3}{8}$ (sobre el total), no $\dfrac{3}{5}$.",
    consejo=r"Escribe la lista de casos favorables, no solo cuántos son: así es fácil revisar si olvidaste uno o "
            r"contaste uno de más (como el $1$ entre los primos).",
)

B["7B-EST-PROB-04"] = dict(
    objetivo="Expresar probabilidades como fracción, decimal y porcentaje, y calcular la probabilidad del evento contrario.",
    explicacion=[
        r"Una probabilidad es un número entre $0$ y $1$: vale $0$ si el evento es imposible, $1$ si es seguro, y está "
        r"entre ambos si es posible. Mientras más cerca de $1$, más probable es el evento.",
        r"La misma probabilidad puede escribirse como \textbf{fracción}, \textbf{decimal} o \textbf{porcentaje}. Para pasar "
        r"de fracción a decimal se divide el numerador por el denominador, y para pasar a porcentaje se multiplica el "
        r"decimal por $100$.",
        r"El \textbf{evento contrario} de $A$ («no $A$») ocurre justo cuando $A$ no ocurre. Como uno de los dos siempre "
        r"ocurre, sus probabilidades suman $1$ (o $100\%$).",
    ],
    definiciones=[dict(titulo="Rango y evento contrario", contenido=r"0\le P(A)\le1\qquad P(\text{no }A)=1-P(A)")],
    pasos=[
        r"De fracción a decimal: divide numerador entre denominador.",
        r"De decimal a porcentaje: multiplica por $100$.",
        r"Para el evento contrario, resta la probabilidad a $1$ (o a $100\%$).",
    ],
    ejemplos=[
        dict(enunciado=r"Expresa la probabilidad $\dfrac{3}{8}$ como decimal y como porcentaje.",
             pasos=[r"$3\div8=0{,}375$.", r"$0{,}375\cdot100=37{,}5\%$."],
             resultado=r"$\dfrac{3}{8}=\ro{0{,}375}=\ro{37{,}5\%}$"),
        dict(enunciado=r"El pronóstico indica un $35\%$ de probabilidad de lluvia para mañana. ¿Cuál es la probabilidad de "
                       r"que no llueva?",
             pasos=[r"«No llueve» es el evento contrario de «llueve».",
                    r"$P(\text{no llueve})=100\%-35\%=65\%$."],
             resultado=r"\ro{$65\%$}"),
        dict(enunciado=r"En una tómbola, la probabilidad de ganar es $0{,}04$. ¿Es más probable ganar o perder? Expresa "
                       r"ambas en porcentaje.",
             pasos=[r"$P(\text{ganar})=0{,}04=4\%$.",
                    r"$P(\text{perder})=1-0{,}04=0{,}96=96\%$.",
                    r"$96\%$ es mucho mayor que $4\%$."],
             resultado=r"es más probable \ro{perder}: $96\%$ contra $4\%$"),
    ],
    error_frecuente=r"Obtener probabilidades mayores que $1$ o negativas y no notarlo. Si un cálculo da $\dfrac{8}{3}$, "
                    r"seguro se invirtió la fracción: los favorables nunca superan a los posibles.",
    consejo=r"Cuando contar los casos favorables es difícil, cuenta los del evento contrario y resta a $1$: «al menos "
            r"uno» suele ser $1-P(\text{ninguno})$.",
)

B["7B-EST-PROB-05"] = dict(
    objetivo="Usar diagramas de árbol y tablas de doble entrada para contar los resultados de experimentos en dos etapas.",
    explicacion=[
        r"Algunos experimentos tienen \textbf{dos etapas}: lanzar dos monedas, lanzar dos dados o sacar dos bolitas. Para "
        r"no olvidar ni repetir resultados conviene ordenarlos con un esquema.",
        r"En un \textbf{diagrama de árbol}, de un punto inicial salen ramas con los resultados de la primera etapa, y de "
        r"cada una de ellas salen ramas con los de la segunda. Cada camino completo, de la raíz al extremo, es un resultado.",
        r"En una \textbf{tabla de doble entrada}, las filas son los resultados de la primera etapa y las columnas los de la "
        r"segunda; cada casilla es un resultado. Por ejemplo, con dos dados hay $6\cdot6=36$ casillas.",
    ],
    definiciones=[dict(titulo="Resultados en dos etapas",
                       contenido=r"\text{total}=(\text{resultados de la 1.ª})\cdot(\text{resultados de la 2.ª})")],
    pasos=[
        r"Elige el esquema: árbol si hay pocas opciones por etapa, tabla si son muchas (como dos dados).",
        r"Completa el esquema con todos los resultados y cuéntalos: son los casos posibles.",
        r"Marca los resultados que cumplen el evento: son los favorables.",
        r"Aplica la regla de Laplace.",
    ],
    ejemplos=[
        dict(enunciado=r"Se lanzan dos monedas. ¿Cuál es la probabilidad de obtener al menos una cara?",
             pasos=[r"Árbol: la primera moneda da $C$ o $S$, y de cada rama salen $C$ o $S$: resultados $CC$, $CS$, $SC$, $SS$.",
                    r"Casos posibles: $4$. Con al menos una cara: $CC$, $CS$, $SC$, que son $3$.",
                    r"$P=\dfrac{3}{4}$."],
             resultado=r"$P=\ro{\dfrac{3}{4}}$"),
        dict(enunciado=r"Se lanzan dos dados. ¿Cuál es la probabilidad de que la suma sea $7$?",
             pasos=[r"Tabla de doble entrada: $6\cdot6=36$ resultados posibles.",
                    r"Suman $7$: $(1,6)$, $(2,5)$, $(3,4)$, $(4,3)$, $(5,2)$ y $(6,1)$, que son $6$ casos.",
                    r"$P=\dfrac{6}{36}=\dfrac{1}{6}$."],
             resultado=r"$P=\ro{\dfrac{1}{6}}$"),
        dict(enunciado=r"Un menú ofrece $3$ platos de fondo (carne, pollo, vegetariano) y $2$ postres (fruta, helado). "
                       r"Si se elige al azar, ¿cuál es la probabilidad de un almuerzo con pollo y helado?",
             pasos=[r"Total de combinaciones: $3\cdot2=6$ (cada fondo con cada postre).",
                    r"Solo una combinación es pollo con helado."],
             resultado=r"$P=\ro{\dfrac{1}{6}}$"),
    ],
    error_frecuente=r"Contar $(2,5)$ y $(5,2)$ como un solo resultado al lanzar dos dados. Son distintos: en uno el $2$ "
                    r"sale en el primer dado y en el otro, en el segundo.",
    consejo=r"Para dos dados, dibuja la tabla de $6\times6$ y escribe la suma en cada casilla: muchas preguntas se "
            r"responden contando casillas.",
)

B["7B-EST-PROB-06"] = dict(
    objetivo="Relacionar la frecuencia relativa con la probabilidad teórica al aumentar el número de repeticiones.",
    explicacion=[
        r"La probabilidad teórica de obtener cara con una moneda es $0{,}5$, pero si se lanza $10$ veces no siempre salen "
        r"$5$ caras: pueden salir $7$ o $3$. Con pocas repeticiones, la frecuencia relativa puede alejarse bastante de la "
        r"probabilidad teórica, y eso es normal.",
        r"A medida que el experimento se repite \textbf{más veces}, la frecuencia relativa se acerca cada vez más a la "
        r"probabilidad teórica. Este hecho se conoce como \textbf{ley de los grandes números}.",
        r"Por eso la probabilidad no predice qué saldrá en un lanzamiento, sino cómo se comportan los resultados a la larga. "
        r"Además, cada lanzamiento es independiente: la moneda no «recuerda» los resultados anteriores.",
    ],
    pasos=[
        r"Calcula la frecuencia relativa: veces que ocurrió dividido por repeticiones.",
        r"Calcula la probabilidad teórica con la regla de Laplace.",
        r"Compáralas considerando el número de repeticiones: con pocas, las diferencias son esperables; con muchas, deberían "
        r"ser pequeñas.",
    ],
    ejemplos=[
        dict(enunciado=r"Al lanzar una moneda $10$ veces salieron $7$ caras. ¿Significa que la moneda está cargada?",
             pasos=[r"Frecuencia relativa: $\dfrac{7}{10}=0{,}7$. Probabilidad teórica: $0{,}5$.",
                    r"La diferencia es grande, pero con solo $10$ lanzamientos es común obtener $7$ caras por azar.",
                    r"Para sospechar de la moneda habría que lanzarla muchas más veces."],
             resultado=r"\ro{no necesariamente}: $10$ lanzamientos son muy pocos para concluir"),
        dict(enunciado=r"Al lanzar una moneda ${10.000}$ veces salieron $5{.}012$ caras. Compara con la probabilidad teórica.",
             pasos=[r"Frecuencia relativa: $\dfrac{5{.}012}{10{.}000}=0{,}5012$.",
                    r"Está muy cerca de $0{,}5$, como predice la ley de los grandes números."],
             resultado=r"$fr\approx\ro{0{,}50}$, prácticamente igual a la probabilidad teórica"),
        dict(enunciado=r"Una moneda salió cara $5$ veces seguidas. ¿Es más probable que ahora salga sello?",
             pasos=[r"Cada lanzamiento es independiente de los anteriores.",
                    r"La probabilidad de sello en el próximo lanzamiento sigue siendo $\dfrac{1}{2}$."],
             resultado=r"\ro{no}: sigue siendo $\dfrac{1}{2}$"),
    ],
    error_frecuente=r"Pensar que después de varias caras «le toca» salir sello. La ley de los grandes números habla de "
                    r"muchísimas repeticiones, no de compensar los resultados recientes.",
    consejo=r"Cuando compares frecuencia relativa con probabilidad teórica, menciona siempre cuántas repeticiones hubo: "
            r"es lo que permite decidir si la diferencia es normal o sospechosa.",
)

B["7B-EST-PROB-07"] = dict(
    objetivo="Resolver problemas de probabilidad en contexto, incluyendo predicciones y juegos justos.",
    explicacion=[
        r"Para resolver un problema de probabilidad conviene seguir siempre el mismo orden: identificar el experimento, "
        r"contar los casos posibles (con una lista, un árbol o una tabla), contar los favorables y calcular.",
        r"Si el experimento se repite muchas veces, la cantidad de veces que se \textbf{espera} que ocurra el evento es la "
        r"probabilidad multiplicada por el número de repeticiones.",
        r"Un juego es \textbf{justo} si todos los jugadores tienen la misma probabilidad de ganar. Si no, favorece a alguno "
        r"y se puede modificar la regla para hacerlo justo.",
    ],
    definiciones=[dict(titulo="Veces esperadas", contenido=r"\text{veces esperadas}=P(A)\cdot\text{repeticiones}")],
    pasos=[
        r"Identifica el experimento y escribe (o cuenta) su espacio muestral.",
        r"Cuenta los casos favorables al evento que pide el problema.",
        r"Calcula la probabilidad y, si se pide, multiplícala por las repeticiones.",
        r"Responde en el contexto, con una oración completa.",
    ],
    ejemplos=[
        dict(enunciado=r"En una rifa se venden $200$ números y Camila compra $5$. ¿Qué probabilidad tiene de ganar? "
                       r"Exprésala en porcentaje.",
             pasos=[r"Casos posibles: $200$ números. Favorables: los $5$ de Camila.",
                    r"$P=\dfrac{5}{200}=\dfrac{1}{40}=0{,}025$.",
                    r"En porcentaje: $0{,}025\cdot100=2{,}5\%$."],
             resultado=r"Camila tiene un \ro{$2{,}5\%$} de probabilidad de ganar"),
        dict(enunciado=r"Si se lanza un dado $60$ veces, ¿cuántas veces se espera obtener un número par?",
             pasos=[r"$P(\text{par})=\dfrac{3}{6}=\dfrac{1}{2}$.",
                    r"Veces esperadas: $\dfrac{1}{2}\cdot60=30$."],
             resultado=r"se esperan \ro{alrededor de $30$ veces}"),
        dict(enunciado=r"Ana y Benja lanzan dos monedas. Ana gana si salen dos caras y Benja si salen una cara y un sello. "
                       r"¿Es justo el juego?",
             pasos=[r"Espacio muestral: $CC$, $CS$, $SC$, $SS$.",
                    r"$P(\text{Ana})=\dfrac{1}{4}$, porque solo $CC$ le sirve.",
                    r"$P(\text{Benja})=\dfrac{2}{4}=\dfrac{1}{2}$, porque le sirven $CS$ y $SC$.",
                    r"Las probabilidades son distintas: el juego favorece a Benja."],
             resultado=r"\ro{no es justo}: Benja tiene el doble de probabilidad que Ana"),
    ],
    error_frecuente=r"Creer que «dos caras» y «una cara y un sello» son igual de probables porque son «dos opciones». Hay "
                    r"que contar en el espacio muestral: una cara y un sello ocurre de dos maneras.",
    consejo=r"Para hacer justo un juego, ajusta las reglas hasta que cada jugador tenga la misma cantidad de casos "
            r"favorables. En el ejemplo, Ana podría ganar con $CC$ o $SS$.",
)
