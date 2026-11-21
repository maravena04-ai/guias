"""Teoría ampliada 2M-EST-COMB (Técnicas de conteo)."""

CONTENIDO = "2M-EST-COMB"
CARPETA = "contenido/datos/2M/conteo"

B = {}

B["2M-EST-COMB-01"] = dict(
    objetivo="Calcular y simplificar factoriales.",
    explicacion=[
        r"El \textbf{factorial} de un número natural $n$, escrito $n!$, es el producto de todos los naturales desde $n$ hasta "
        r"$1$. Se define además $0!=1$.",
        r"Los factoriales crecen muy rápido, pero se simplifican fácilmente en cocientes, porque $n!=n\cdot(n-1)!$.",
    ],
    definiciones=[dict(titulo="Factorial", contenido=r"n!=n\cdot(n-1)\cdot(n-2)\cdots2\cdot1\qquad0!=1")],
    pasos=[
        r"Escribe el factorial mayor hasta llegar al menor.",
        r"Simplifica.",
        r"Multiplica lo que queda.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $5!$.",
             pasos=[r"$5\cdot4\cdot3\cdot2\cdot1$."],
             resultado=r"$\ro{120}$"),
        dict(enunciado=r"Calcula $\dfrac{8!}{6!}$.",
             pasos=[r"$\dfrac{8\cdot7\cdot6!}{6!}=8\cdot7$."],
             resultado=r"$\ro{56}$"),
        dict(enunciado=r"Calcula $\dfrac{10!}{8!\cdot2!}$.",
             pasos=[r"$\dfrac{10\cdot9}{2}$."],
             resultado=r"$\ro{45}$"),
    ],
    error_frecuente=r"Simplificar $\dfrac{8!}{6!}$ como $\dfrac86$: los factoriales no se dividen así.",
    consejo=r"Desarrolla el mayor solo hasta el menor.",
)

B["2M-EST-COMB-02"] = dict(
    objetivo="Contar ordenamientos con permutaciones.",
    explicacion=[
        r"Una \textbf{permutación} es una forma de ordenar \textbf{todos} los elementos de un conjunto. Si hay $n$ elementos "
        r"distintos, el primer lugar tiene $n$ opciones, el segundo $n-1$, y así hasta $1$: en total, $n!$ ordenamientos.",
        r"Si algunos elementos deben ir juntos, se tratan como un bloque y luego se multiplica por los ordenamientos dentro "
        r"del bloque.",
    ],
    definiciones=[dict(titulo="Permutaciones", contenido=r"P_n=n!")],
    pasos=[
        r"Verifica que se ordenan todos los elementos.",
        r"Cuenta $n$.",
        r"Calcula $n!$ y ajusta si hay restricciones.",
    ],
    ejemplos=[
        dict(enunciado=r"¿De cuántas formas se pueden ordenar $5$ libros distintos en un estante?",
             pasos=[r"$5!=5\cdot4\cdot3\cdot2\cdot1$."],
             resultado=r"$\ro{120}$"),
        dict(enunciado=r"$5$ personas hacen una fila; dos de ellas deben estar juntas. ¿Cuántas filas hay?",
             pasos=[r"El par es un bloque: $4!$ ordenamientos.", r"Dentro del bloque: $2!$."],
             resultado=r"$2\cdot24=\ro{48}$"),
        dict(enunciado=r"¿Cuántas palabras (con o sin sentido) se forman con todas las letras de LIBRO?",
             pasos=[r"$5$ letras distintas: $5!$."],
             resultado=r"$\ro{120}$"),
    ],
    error_frecuente=r"Olvidar los ordenamientos dentro del bloque.",
    consejo=r"Dibuja casillas: el número de opciones disminuye en uno en cada casilla.",
)

B["2M-EST-COMB-03"] = dict(
    objetivo="Contar ordenamientos con elementos repetidos.",
    explicacion=[
        r"Si entre los $n$ elementos hay uno que se repite $a$ veces, otro $b$ veces, etc., al intercambiar elementos iguales "
        r"no se obtiene un ordenamiento nuevo. Por eso se divide $n!$ por los factoriales de las repeticiones.",
        r"Esta técnica también cuenta caminos en una cuadrícula: un camino de $3$ pasos a la derecha y $2$ hacia arriba es un "
        r"ordenamiento de las letras DDDAA.",
    ],
    definiciones=[dict(titulo="Permutaciones con repetición", contenido=r"P_n^{a,b,\ldots}=\dfrac{n!}{a!\cdot b!\cdots}")],
    pasos=[
        r"Cuenta el total de elementos $n$.",
        r"Cuenta cuántas veces se repite cada uno.",
        r"Divide $n!$ por el producto de esos factoriales.",
    ],
    ejemplos=[
        dict(enunciado=r"¿Cuántos anagramas tiene la palabra CASA?",
             pasos=[r"$4$ letras; la A se repite $2$ veces."],
             resultado=r"$\dfrac{4!}{2!}=\ro{12}$"),
        dict(enunciado=r"¿Cuántos caminos hay en una cuadrícula avanzando $3$ pasos a la derecha y $2$ hacia arriba?",
             pasos=[r"Ordenamientos de DDDAA."],
             resultado=r"$\dfrac{5!}{3!\,2!}=\ro{10}$"),
        dict(enunciado=r"¿Cuántos anagramas tiene la palabra BANANA?",
             pasos=[r"$6$ letras: A tres veces, N dos veces."],
             resultado=r"$\dfrac{6!}{3!\,2!}=\ro{60}$"),
    ],
    error_frecuente=r"Dividir solo por una de las repeticiones cuando hay varias.",
    consejo=r"Escribe la palabra y marca las letras repetidas antes de calcular.",
)

B["2M-EST-COMB-04"] = dict(
    objetivo="Contar selecciones ordenadas con variaciones.",
    explicacion=[
        r"Una \textbf{variación} de $n$ elementos tomados de $k$ en $k$ es una selección \textbf{ordenada} de $k$ elementos "
        r"distintos: importa quién queda en cada lugar. Se multiplican $k$ factores decrecientes desde $n$.",
        r"Si los elementos se pueden repetir (como los dígitos de una clave), cada lugar tiene las $n$ opciones y el total es "
        r"$n^k$.",
    ],
    definiciones=[dict(titulo="Variaciones", contenido=r"V^n_k=\dfrac{n!}{(n-k)!}=n(n-1)\cdots(n-k+1)\qquad VR^n_k=n^k")],
    pasos=[
        r"Verifica que importa el orden.",
        r"Decide si se pueden repetir elementos.",
        r"Calcula $V^n_k$ o $n^k$.",
    ],
    ejemplos=[
        dict(enunciado=r"¿De cuántas formas se puede formar el podio (oro, plata, bronce) entre $8$ atletas?",
             pasos=[r"Importa el orden y no se repiten: $8\cdot7\cdot6$."],
             resultado=r"$\ro{336}$"),
        dict(enunciado=r"¿Cuántas claves de $3$ dígitos hay si los dígitos se pueden repetir?",
             pasos=[r"$10$ opciones en cada lugar."],
             resultado=r"$10^3=\ro{1{.}000}$"),
        dict(enunciado=r"¿Cuántos números de $3$ cifras distintas se forman con los dígitos $1$ a $5$?",
             pasos=[r"$V^5_3=5\cdot4\cdot3$."],
             resultado=r"$\ro{60}$"),
    ],
    error_frecuente=r"Usar $n^k$ cuando no se permite repetir.",
    consejo=r"Si cambiar el orden cambia el resultado, es variación.",
)

B["2M-EST-COMB-05"] = dict(
    objetivo="Contar selecciones sin orden con combinaciones.",
    explicacion=[
        r"Una \textbf{combinación} de $n$ elementos tomados de $k$ en $k$ es una selección de $k$ elementos en la que "
        r"\textbf{no importa el orden}: solo interesa quiénes están.",
        r"Cada grupo de $k$ elementos aparece $k!$ veces entre las variaciones, una por cada orden; por eso se divide la "
        r"variación por $k!$. Cuando se eligen grupos de distintos conjuntos, se multiplican las combinaciones.",
    ],
    definiciones=[dict(titulo="Combinaciones", contenido=r"C^n_k=\dbinom{n}{k}=\dfrac{n!}{k!\,(n-k)!}")],
    pasos=[
        r"Verifica que no importa el orden.",
        r"Identifica $n$ y $k$.",
        r"Calcula $\dbinom nk$ y multiplica si hay varios grupos.",
    ],
    ejemplos=[
        dict(enunciado=r"¿Cuántas comisiones de $3$ personas se pueden formar con $10$ personas?",
             pasos=[r"$\dbinom{10}{3}=\dfrac{10\cdot9\cdot8}{3!}=\dfrac{720}{6}$."],
             resultado=r"$\ro{120}$"),
        dict(enunciado=r"Se eligen $2$ hombres de $5$ y $1$ mujer de $4$. ¿Cuántos grupos hay?",
             pasos=[r"$\dbinom52\cdot\dbinom41=10\cdot4$."],
             resultado=r"$\ro{40}$"),
        dict(enunciado=r"En una reunión de $6$ personas, todos se saludan una vez. ¿Cuántos saludos hay?",
             pasos=[r"Cada saludo es un par sin orden: $\dbinom62=\dfrac{6\cdot5}{2}$."],
             resultado=r"$\ro{15}$"),
    ],
    error_frecuente=r"Usar variación en grupos sin cargos: cuenta cada grupo varias veces.",
    consejo=r"$\dbinom nk=\dbinom n{n-k}$: elegir a los que van es elegir a los que no van.",
)

B["2M-EST-COMB-06"] = dict(
    objetivo="Elegir la técnica de conteo adecuada a cada situación.",
    explicacion=[
        r"Para decidir, hazte dos preguntas. \textbf{¿Se usan todos los elementos?} Si sí y se ordenan, es permutación (si hay "
        r"repetidos, se divide).",
        r"Si se eligen \textbf{algunos}, pregunta \textbf{¿importa el orden?} Si sí (cargos, lugares, posiciones), es "
        r"variación; si no (grupos, comisiones), es combinación.",
    ],
    definiciones=[dict(titulo="Elegir la técnica", contenido=r"\text{todos: }P_n\qquad\text{algunos con orden: }V^n_k\qquad\text{algunos sin orden: }C^n_k")],
    pasos=[
        r"¿Todos o algunos?",
        r"¿Importa el orden?",
        r"¿Se pueden repetir?",
    ],
    ejemplos=[
        dict(enunciado=r"Se eligen $3$ delegados de un curso de $30$ estudiantes. ¿Qué técnica corresponde?",
             pasos=[r"Algunos; los delegados no tienen cargos distintos."],
             resultado=r"\ro{combinación}: $\dbinom{30}{3}$"),
        dict(enunciado=r"Se elige un presidente y un secretario de un curso de $30$. ¿Qué técnica corresponde?",
             pasos=[r"Algunos; los cargos son distintos."],
             resultado=r"\ro{variación}: $30\cdot29$"),
        dict(enunciado=r"Se sientan $7$ amigos en $7$ butacas de cine. ¿Qué técnica corresponde?",
             pasos=[r"Todos; importa el orden."],
             resultado=r"\ro{permutación}: $7!$"),
    ],
    error_frecuente=r"Elegir la técnica por las palabras «formas» o «maneras», en vez de analizar si importa el orden.",
    consejo=r"Intercambia dos elementos: si el resultado cambia, importa el orden.",
)

B["2M-EST-COMB-07"] = dict(
    objetivo="Calcular probabilidades usando técnicas de conteo.",
    explicacion=[
        r"Cuando los casos son equiprobables, la probabilidad es la razón entre casos favorables y casos posibles (regla de "
        r"Laplace).",
        r"Ambos se cuentan con la \textbf{misma} técnica de combinatoria: si los posibles se cuentan sin orden, los "
        r"favorables también.",
    ],
    definiciones=[dict(titulo="Regla de Laplace", contenido=r"P(A)=\dfrac{\text{casos favorables}}{\text{casos posibles}}")],
    pasos=[
        r"Cuenta los casos posibles.",
        r"Cuenta los favorables con la misma técnica.",
        r"Divide y simplifica.",
    ],
    ejemplos=[
        dict(enunciado=r"De $5$ hombres y $4$ mujeres se eligen $2$ al azar. ¿Cuál es la probabilidad de que ambas sean mujeres?",
             pasos=[r"Posibles: $\dbinom92=36$. Favorables: $\dbinom42=6$."],
             resultado=r"$\dfrac{6}{36}=\ro{\dfrac16}$"),
        dict(enunciado=r"$6$ personas se ordenan al azar en una fila. ¿Cuál es la probabilidad de que Ana quede primera?",
             pasos=[r"Posibles: $6!$. Favorables: $5!$ (Ana fija)."],
             resultado=r"$\dfrac{5!}{6!}=\ro{\dfrac16}$"),
        dict(enunciado=r"Se forma al azar un número con los dígitos $1$, $2$, $3$ y $4$ sin repetir. ¿Cuál es la probabilidad de que sea par?",
             pasos=[r"Posibles: $4!=24$.", r"Favorables: termina en $2$ o $4$: $2\cdot3!=12$."],
             resultado=r"$\ro{\dfrac12}$"),
    ],
    error_frecuente=r"Contar los favorables con orden y los posibles sin orden.",
    consejo=r"Comprueba que la probabilidad esté entre $0$ y $1$.",
)
