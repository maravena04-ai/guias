"""Teoría ampliada 1M-EST-PROB (Probabilidad)."""

CONTENIDO = "1M-EST-PROB"
CARPETA = "contenido/datos/1M/probabilidad"

B = {}

B["1M-EST-PROB-01"] = dict(
    objetivo="Operar con eventos: unión, intersección y complemento.",
    explicacion=[
        r"Un \textbf{evento} es un conjunto de resultados de un experimento aleatorio. Con los eventos se pueden hacer "
        r"operaciones como con conjuntos.",
        r"La \textbf{unión} $A\cup B$ ocurre si ocurre $A$ \textbf{o} $B$ (o ambos). La \textbf{intersección} $A\cap B$ ocurre "
        r"si ocurren $A$ \textbf{y} $B$ a la vez. El \textbf{complemento} $A^c$ ocurre si \textbf{no} ocurre $A$; por eso "
        r"$P(A^c)=1-P(A)$.",
        r"Dos eventos son \textbf{mutuamente excluyentes} si no pueden ocurrir a la vez, es decir, si $A\cap B=\varnothing$.",
    ],
    definiciones=[dict(titulo="Complemento", contenido=r"P(A^c)=1-P(A)")],
    pasos=[
        r"Escribe cada evento como conjunto de resultados.",
        r"Para la unión, junta todos sin repetir; para la intersección, solo los comunes.",
        r"Para el complemento, toma los resultados que faltan.",
    ],
    ejemplos=[
        dict(enunciado=r"Se lanza un dado. Sean $A$: «sale par» y $B$: «sale mayor que $3$». Escribe $A\cup B$ y $A\cap B$.",
             pasos=[r"$A=\{2,4,6\}$ y $B=\{4,5,6\}$.", r"Unión: todos sin repetir. Intersección: los comunes."],
             resultado=r"$A\cup B=\ro{\{2,4,5,6\}}$ y $A\cap B=\ro{\{4,6\}}$"),
        dict(enunciado=r"Con el mismo dado, escribe $A^c$ y calcula su probabilidad.",
             pasos=[r"$A^c$: no sale par.", r"$P(A^c)=1-\dfrac36=\dfrac12$."],
             resultado=r"$A^c=\ro{\{1,3,5\}}$ y $P=\ro{\dfrac12}$"),
        dict(enunciado=r"¿Son excluyentes los eventos «sale $1$» y «sale par» al lanzar un dado?",
             pasos=[r"$\{1\}\cap\{2,4,6\}=\varnothing$."],
             resultado=r"\ro{sí}"),
    ],
    error_frecuente=r"Repetir resultados en la unión o confundir «o» con «y».",
    consejo=r"«o» $\to$ unión; «y» $\to$ intersección; «no» $\to$ complemento.",
)

B["1M-EST-PROB-02"] = dict(
    objetivo="Aplicar la regla aditiva de probabilidades.",
    explicacion=[
        r"Para calcular la probabilidad de que ocurra $A$ o $B$, se suman sus probabilidades. Pero si $A$ y $B$ tienen "
        r"resultados en común, esos se habrían contado dos veces; por eso se resta una vez la probabilidad de la "
        r"intersección.",
        r"Si los eventos son \textbf{mutuamente excluyentes}, la intersección es vacía y basta con sumar.",
    ],
    definiciones=[dict(titulo="Regla aditiva", contenido=r"P(A\cup B)=P(A)+P(B)-P(A\cap B)")],
    pasos=[
        r"Calcula $P(A)$ y $P(B)$.",
        r"Calcula $P(A\cap B)$ (es $0$ si son excluyentes).",
        r"Aplica la regla.",
    ],
    ejemplos=[
        dict(enunciado=r"Se extrae una carta de una baraja inglesa de $52$ cartas. ¿Cuál es la probabilidad de que sea corazón o figura (J, Q, K)?",
             pasos=[r"Corazones: $13$; figuras: $12$; figuras de corazón: $3$.",
                    r"$\dfrac{13}{52}+\dfrac{12}{52}-\dfrac{3}{52}=\dfrac{22}{52}$."],
             resultado=r"$P=\ro{\dfrac{11}{26}}$"),
        dict(enunciado=r"Una urna tiene $3$ bolitas rojas, $4$ azules y $5$ verdes. ¿Cuál es la probabilidad de sacar roja o azul?",
             pasos=[r"Son excluyentes: $\dfrac{3}{12}+\dfrac{4}{12}$."],
             resultado=r"$P=\ro{\dfrac{7}{12}}$"),
        dict(enunciado=r"Si $P(A)=0{,}5$, $P(B)=0{,}4$ y $P(A\cup B)=0{,}7$, calcula $P(A\cap B)$.",
             pasos=[r"$0{,}7=0{,}5+0{,}4-P(A\cap B)$."],
             resultado=r"$P(A\cap B)=\ro{0{,}2}$"),
    ],
    error_frecuente=r"Sumar sin restar la intersección cuando los eventos no son excluyentes: las figuras de corazón se cuentan dos veces.",
    consejo=r"Pregúntate: ¿puede un resultado estar en ambos eventos? Si sí, resta la intersección.",
)

B["1M-EST-PROB-03"] = dict(
    objetivo="Aplicar la regla multiplicativa para eventos independientes.",
    explicacion=[
        r"Dos eventos son \textbf{independientes} si que ocurra uno no cambia la probabilidad del otro. Ejemplos: lanzar una "
        r"moneda y un dado, lanzar dos veces una moneda, o extraer \textbf{con reposición}.",
        r"Para eventos independientes, la probabilidad de que ocurran ambos es el \textbf{producto} de sus probabilidades.",
        r"La regla se extiende a más eventos: la probabilidad de que ocurran todos es el producto de todas.",
    ],
    definiciones=[dict(titulo="Regla multiplicativa", contenido=r"P(A\cap B)=P(A)\cdot P(B)")],
    pasos=[
        r"Verifica que los eventos sean independientes.",
        r"Calcula la probabilidad de cada uno.",
        r"Multiplica.",
    ],
    ejemplos=[
        dict(enunciado=r"Se lanzan una moneda y un dado. ¿Cuál es la probabilidad de obtener cara y un $5$?",
             pasos=[r"Son independientes.", r"$\dfrac12\cdot\dfrac16$."],
             resultado=r"$P=\ro{\dfrac{1}{12}}$"),
        dict(enunciado=r"Un arquero acierta un penal con probabilidad $0{,}8$. Si patea dos, ¿cuál es la probabilidad de fallar ambos?",
             pasos=[r"Fallar uno: $1-0{,}8=0{,}2$.", r"$0{,}2\cdot0{,}2=0{,}04$."],
             resultado=r"$P=\ro{0{,}04}$"),
        dict(enunciado=r"Se lanza una moneda $3$ veces. ¿Cuál es la probabilidad de obtener tres caras?",
             pasos=[r"$\dfrac12\cdot\dfrac12\cdot\dfrac12$."],
             resultado=r"$P=\ro{\dfrac18}$"),
    ],
    error_frecuente=r"Sumar las probabilidades cuando se pide que ocurran ambos eventos («y»).",
    consejo=r"Con reposición, las probabilidades no cambian de una extracción a otra.",
)

B["1M-EST-PROB-04"] = dict(
    objetivo="Calcular probabilidades de eventos dependientes (extracciones sin reposición).",
    explicacion=[
        r"Si se extrae \textbf{sin reposición}, lo que sale primero cambia la composición de la urna: quedan menos elementos "
        r"en total y, a veces, menos del color que salió. Los eventos son \textbf{dependientes}.",
        r"La probabilidad de que ocurran ambos sigue siendo un producto, pero la segunda probabilidad se calcula con lo que "
        r"\textbf{queda} después de la primera extracción.",
    ],
    definiciones=[dict(titulo="Eventos dependientes", contenido=r"P(A\cap B)=P(A)\cdot P(B\text{ dado que ocurrió }A)")],
    pasos=[
        r"Calcula la probabilidad de la primera extracción.",
        r"Actualiza la urna: un elemento menos.",
        r"Calcula la segunda probabilidad con la urna actualizada y multiplica.",
    ],
    ejemplos=[
        dict(enunciado=r"Una urna tiene $4$ bolitas rojas y $6$ azules. Se sacan dos sin reposición. ¿Cuál es la probabilidad de que ambas sean rojas?",
             pasos=[r"Primera roja: $\dfrac{4}{10}$.", r"Quedan $3$ rojas de $9$: $\dfrac39$.", r"$\dfrac{4}{10}\cdot\dfrac39=\dfrac{12}{90}$."],
             resultado=r"$P=\ro{\dfrac{2}{15}}$"),
        dict(enunciado=r"Con la misma urna, ¿cuál es la probabilidad de sacar primero roja y luego azul?",
             pasos=[r"$\dfrac{4}{10}\cdot\dfrac{6}{9}=\dfrac{24}{90}$."],
             resultado=r"$P=\ro{\dfrac{4}{15}}$"),
        dict(enunciado=r"Compara la probabilidad de dos rojas si la extracción fuera con reposición.",
             pasos=[r"$\dfrac{4}{10}\cdot\dfrac{4}{10}=\dfrac{16}{100}=0{,}16$.", r"Sin reposición era $\dfrac{2}{15}\approx0{,}13$."],
             resultado=r"con reposición es \ro{mayor}"),
    ],
    error_frecuente=r"Usar la misma probabilidad en la segunda extracción, como si se hubiera devuelto la bolita.",
    consejo=r"Después de cada extracción sin reposición, el denominador baja en $1$.",
)

B["1M-EST-PROB-05"] = dict(
    objetivo="Combinar las reglas aditiva y multiplicativa con diagramas de árbol.",
    explicacion=[
        r"En un \textbf{diagrama de árbol con probabilidades}, cada rama lleva la probabilidad de esa opción, y las ramas que "
        r"salen de un mismo punto suman $1$.",
        r"La probabilidad de un camino completo es el \textbf{producto} de las probabilidades de sus ramas (regla "
        r"multiplicativa). Si varios caminos cumplen el evento, sus probabilidades se \textbf{suman} (regla aditiva), porque "
        r"los caminos son excluyentes.",
    ],
    definiciones=[dict(titulo="Árbol", contenido=r"P(\text{evento})=\sum\left(\text{producto de cada camino favorable}\right)")],
    pasos=[
        r"Dibuja el árbol con las probabilidades en cada rama.",
        r"Marca los caminos que cumplen el evento.",
        r"Multiplica en cada camino y suma los resultados.",
    ],
    ejemplos=[
        dict(enunciado=r"Una urna tiene $3$ bolitas rojas y $2$ azules. Se sacan dos con reposición. ¿Cuál es la probabilidad de obtener una de cada color?",
             pasos=[r"Caminos favorables: RA y AR.", r"$\dfrac35\cdot\dfrac25+\dfrac25\cdot\dfrac35=2\cdot\dfrac{6}{25}$."],
             resultado=r"$P=\ro{\dfrac{12}{25}}$"),
        dict(enunciado=r"Con la misma urna, pero sin reposición.",
             pasos=[r"RA: $\dfrac35\cdot\dfrac24=\dfrac{6}{20}$.", r"AR: $\dfrac25\cdot\dfrac34=\dfrac{6}{20}$.", r"Suma: $\dfrac{12}{20}$."],
             resultado=r"$P=\ro{\dfrac35}$"),
        dict(enunciado=r"Con la urna anterior y sin reposición, ¿cuál es la probabilidad de que ambas sean del mismo color?",
             pasos=[r"Es el complemento de «una de cada color»: $1-\dfrac35$."],
             resultado=r"$P=\ro{\dfrac25}$"),
    ],
    error_frecuente=r"Considerar solo el camino RA cuando el evento «una de cada color» también incluye AR.",
    consejo=r"Comprueba que la suma de todos los caminos del árbol sea $1$.",
)

B["1M-EST-PROB-06"] = dict(
    objetivo="Calcular probabilidades en la tabla de Galton y en paseos aleatorios.",
    explicacion=[
        r"En la \textbf{tabla de Galton}, una bolita cae a través de $n$ filas de clavos; en cada clavo va a la izquierda o "
        r"a la derecha con probabilidad $\dfrac12$. Llega al casillero $k$ si va exactamente $k$ veces a la derecha.",
        r"Todos los caminos tienen la misma probabilidad, $\left(\dfrac12\right)^n$, así que la probabilidad de un casillero "
        r"es la cantidad de caminos que llegan a él dividida por $2^n$. Esas cantidades son los números del \textbf{triángulo "
        r"de Pascal}.",
        r"Los casilleros centrales reciben más bolitas porque hay más caminos que llegan a ellos. Un \textbf{paseo aleatorio} "
        r"funciona igual: en cada paso se avanza $+1$ o $-1$ al azar.",
    ],
    definiciones=[dict(titulo="Tabla de Galton", contenido=r"P(\text{casillero }k)=\dfrac{\text{caminos con }k\text{ pasos a la derecha}}{2^n}")],
    pasos=[
        r"Identifica el número de filas $n$.",
        r"Cuenta los caminos que llegan al casillero (fila $n$ del triángulo de Pascal).",
        r"Divide por $2^n$.",
    ],
    ejemplos=[
        dict(enunciado=r"En una tabla de Galton de $4$ filas, ¿cuál es la probabilidad de que una bolita llegue al casillero $2$ (dos veces a la derecha)?",
             pasos=[r"Fila $4$ de Pascal: $1,4,6,4,1$; al casillero $2$ llegan $6$ caminos.", r"Total: $2^4=16$."],
             resultado=r"$P=\dfrac{6}{16}=\ro{\dfrac38}$"),
        dict(enunciado=r"En un paseo aleatorio de $2$ pasos que parte en $0$, ¿cuál es la probabilidad de terminar en $0$?",
             pasos=[r"Caminos: II, ID, DI, DD.", r"Terminan en $0$: ID y DI."],
             resultado=r"$P=\dfrac24=\ro{\dfrac12}$"),
        dict(enunciado=r"En una tabla de $4$ filas, ¿cuál es la probabilidad de llegar a un casillero extremo (izquierdo o derecho)?",
             pasos=[r"Un camino a cada extremo: $\dfrac{1}{16}+\dfrac{1}{16}$."],
             resultado=r"$P=\ro{\dfrac{1}{8}}$"),
    ],
    error_frecuente=r"Pensar que todos los casilleros son igualmente probables: los centrales tienen muchos más caminos.",
    consejo=r"Escribe el triángulo de Pascal hasta la fila que necesites.",
)

B["1M-EST-PROB-07"] = dict(
    objetivo="Resolver problemas de probabilidad combinando reglas y el complemento.",
    explicacion=[
        r"Para resolver un problema de probabilidad: define los eventos; decide si se pide «y» (multiplicar) u «o» (sumar, "
        r"restando la intersección); revisa si hay independencia o dependencia.",
        r"Cuando se pregunta por «\textbf{al menos uno}», suele ser más fácil calcular el complemento: «al menos uno» es lo "
        r"contrario de «ninguno», así que $P(\text{al menos uno})=1-P(\text{ninguno})$.",
    ],
    definiciones=[dict(titulo="Al menos uno", contenido=r"P(\text{al menos uno})=1-P(\text{ninguno})")],
    pasos=[
        r"Define los eventos y sus probabilidades.",
        r"Si piden «al menos uno», calcula la probabilidad de «ninguno».",
        r"Resta de $1$.",
    ],
    ejemplos=[
        dict(enunciado=r"Un estudiante responde al azar tres preguntas de verdadero o falso. ¿Cuál es la probabilidad de acertar al menos una?",
             pasos=[r"Ninguna correcta: $\left(\dfrac12\right)^3=\dfrac18$.", r"$1-\dfrac18$."],
             resultado=r"$P=\ro{\dfrac78}$"),
        dict(enunciado=r"Dos alarmas independientes funcionan con probabilidades $0{,}9$ y $0{,}8$. ¿Cuál es la probabilidad de que suene al menos una?",
             pasos=[r"Ninguna suena: $0{,}1\cdot0{,}2=0{,}02$.", r"$1-0{,}02$."],
             resultado=r"$P=\ro{0{,}98}$"),
        dict(enunciado=r"Se lanza un dado $2$ veces. ¿Cuál es la probabilidad de obtener al menos un $6$?",
             pasos=[r"Ningún $6$: $\dfrac56\cdot\dfrac56=\dfrac{25}{36}$.", r"$1-\dfrac{25}{36}$."],
             resultado=r"$P=\ro{\dfrac{11}{36}}$"),
    ],
    error_frecuente=r"Sumar $\dfrac16+\dfrac16=\dfrac13$ para «al menos un $6$ en dos lanzamientos»: se cuenta dos veces el caso de dos seis.",
    consejo=r"«Al menos uno» $\to$ piensa en el complemento.",
)
