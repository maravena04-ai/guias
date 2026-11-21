"""Teoría ampliada 8B-EST-COMB (Conteo y probabilidad)."""

CONTENIDO = "8B-EST-COMB"
CARPETA = "contenido/datos/8B/conteo"

B = {}

B["8B-EST-COMB-01"] = dict(
    objetivo="Contar resultados posibles escribiéndolos en forma ordenada, con listas y tablas de doble entrada.",
    explicacion=[
        r"Para contar de cuántas formas puede ocurrir algo, la estrategia más segura es escribir \textbf{todas} las "
        r"posibilidades siguiendo un orden, para no olvidar ninguna ni repetirlas. Por ejemplo, se fija el primer elemento y "
        r"se recorren todas las opciones para el segundo; luego se cambia el primero.",
        r"Cuando hay dos etapas (elegir una polera \textbf{y} un pantalón), sirve una \textbf{tabla de doble entrada}: las "
        r"filas son las opciones de una etapa y las columnas las de la otra. Cada casilla es un resultado, así que una tabla "
        r"de $m$ filas y $n$ columnas tiene $m\cdot n$ resultados.",
        r"Hay que leer si los elementos se pueden \textbf{repetir} o no: en un número de dos cifras distintas, la casilla "
        r"$(1,1)$ no se cuenta.",
    ],
    definiciones=[dict(titulo="Tabla de doble entrada", contenido=r"m\text{ filas}\times n\text{ columnas}\Rightarrow m\cdot n\text{ casillas}")],
    pasos=[
        r"Identifica las etapas y las opciones de cada una.",
        r"Ordena la lista o arma la tabla.",
        r"Elimina los casos no permitidos (repeticiones, restricciones) y cuenta.",
    ],
    ejemplos=[
        dict(enunciado=r"Tienes $3$ poleras (blanca, negra, roja) y $2$ pantalones (jeans, buzo). ¿Cuántas tenidas distintas puedes formar?",
             pasos=[r"Tabla: $3$ filas (poleras) y $2$ columnas (pantalones).", r"Cada casilla es una tenida: $3\cdot2=6$."],
             resultado=r"\ro{$6$ tenidas}"),
        dict(enunciado=r"¿Cuántos números de dos cifras distintas se forman con las cifras $1$, $2$ y $3$?",
             pasos=[r"Empezando con $1$: $12$, $13$. Con $2$: $21$, $23$. Con $3$: $31$, $32$.",
                    r"La tabla de $3\times3$ tiene $9$ casillas, pero se quitan $11$, $22$ y $33$."],
             resultado=r"\ro{$6$ números}"),
        dict(enunciado=r"Se lanzan dos dados. ¿En cuántos resultados la suma es $7$?",
             pasos=[r"En la tabla de $6\times6$ se buscan las casillas con suma $7$.",
                    r"$(1,6),(2,5),(3,4),(4,3),(5,2),(6,1)$."],
             resultado=r"\ro{$6$ resultados} de $36$"),
    ],
    error_frecuente=r"Considerar iguales $(2,5)$ y $(5,2)$ al lanzar dos dados. Son resultados distintos: en uno el primer "
                    r"dado sale $2$ y en el otro sale $5$.",
    consejo=r"Fija el primer elemento y recorre todos los segundos antes de cambiar el primero.",
)

B["8B-EST-COMB-02"] = dict(
    objetivo="Usar diagramas de árbol para representar y contar los resultados de experimentos por etapas.",
    explicacion=[
        r"Un \textbf{diagrama de árbol} representa un experimento que ocurre en etapas. Desde un punto inicial (la raíz) "
        r"salen ramas con las opciones de la primera etapa; desde el final de cada una salen ramas con las opciones de la "
        r"segunda, y así sucesivamente.",
        r"Cada \textbf{camino} desde la raíz hasta un extremo representa un resultado. Por eso, el total de resultados es la "
        r"cantidad de extremos del árbol.",
        r"El árbol es especialmente útil cuando las opciones cambian según lo que ocurrió antes, o cuando se quiere listar "
        r"cada resultado.",
    ],
    definiciones=[dict(titulo="Diagrama de árbol", contenido=r"\text{resultados}=\text{cantidad de extremos del árbol}")],
    pasos=[
        r"Dibuja las ramas de la primera etapa.",
        r"Desde cada rama, dibuja las opciones de la siguiente etapa.",
        r"Cuenta los extremos o lee cada camino.",
    ],
    ejemplos=[
        dict(enunciado=r"Se lanza una moneda tres veces. ¿Cuántos resultados hay? Escribe los que tienen exactamente dos caras.",
             pasos=[r"Cada lanzamiento duplica las ramas: $2\cdot2\cdot2=8$ extremos.", r"Con dos caras: $CCS$, $CSC$, $SCC$."],
             resultado=r"\ro{$8$ resultados}; con dos caras, \ro{$3$}"),
        dict(enunciado=r"Un menú ofrece $2$ entradas (sopa, ensalada) y $3$ fondos (pollo, carne, pasta). ¿Cuántos almuerzos distintos hay?",
             pasos=[r"De cada entrada salen $3$ ramas.", r"$2\cdot3=6$ caminos."],
             resultado=r"\ro{$6$ almuerzos}"),
        dict(enunciado=r"Una urna tiene una bolita roja, una azul y una verde. Se sacan dos sin devolver. ¿Cuántos resultados hay?",
             pasos=[r"Primera extracción: $3$ ramas.", r"Segunda: quedan $2$ bolitas, así que de cada rama salen $2$.", r"$3\cdot2=6$."],
             resultado=r"\ro{$6$ resultados}"),
    ],
    error_frecuente=r"Dibujar en la segunda etapa la misma cantidad de ramas cuando no hay reposición. Si la bolita no se "
                    r"devuelve, hay una opción menos.",
    consejo=r"Usa iniciales en las ramas y escribe el camino completo en cada extremo.",
)

B["8B-EST-COMB-03"] = dict(
    objetivo="Aplicar el principio multiplicativo para contar sin listar todos los casos.",
    explicacion=[
        r"Cuando una tarea se realiza en etapas sucesivas (una etapa \textbf{y} luego otra), con $n_1$ opciones en la "
        r"primera, $n_2$ en la segunda, etc., el total de formas es el \textbf{producto} $n_1\cdot n_2\cdot\ldots$ "
        r"Es lo que muestra el árbol: cada rama se multiplica en las siguientes.",
        r"Las opciones de una etapa pueden depender de las anteriores, siempre que su \textbf{cantidad} no cambie según el "
        r"camino. Por ejemplo, al elegir presidente y luego secretario entre $30$ personas, para el segundo cargo quedan "
        r"$29$ opciones, sea quien sea el presidente.",
        r"Si los elementos se pueden repetir (como los dígitos de una clave), cada etapa conserva todas sus opciones.",
    ],
    definiciones=[dict(titulo="Principio multiplicativo", contenido=r"\text{total}=n_1\cdot n_2\cdot\ldots\cdot n_k")],
    pasos=[
        r"Separa la tarea en etapas.",
        r"Cuenta las opciones de cada etapa, considerando si hay repetición.",
        r"Multiplica.",
    ],
    ejemplos=[
        dict(enunciado=r"¿Cuántas claves de $4$ dígitos ($0$ a $9$) se pueden formar si se pueden repetir?",
             pasos=[r"Cada dígito tiene $10$ opciones.", r"$10\cdot10\cdot10\cdot10=10^4$."],
             resultado=r"\ro{$10{.}000$ claves}"),
        dict(enunciado=r"En un curso de $30$ estudiantes se elige presidente y secretario (personas distintas). ¿De cuántas formas?",
             pasos=[r"Presidente: $30$ opciones. Secretario: $29$.", r"$30\cdot29=870$."],
             resultado=r"\ro{$870$ formas}"),
        dict(enunciado=r"Una patente tiene $4$ letras (de $26$) seguidas de $2$ dígitos. ¿Cuántas patentes distintas hay?",
             pasos=[r"$26^4\cdot10^2=456{.}976\cdot100$."],
             resultado=r"\ro{$45{.}697{.}600$ patentes}"),
    ],
    error_frecuente=r"Sumar las opciones en vez de multiplicarlas cuando las etapas ocurren juntas («y»).",
    consejo=r"Dibuja una casilla por etapa y escribe dentro sus opciones; luego multiplica las casillas.",
)

B["8B-EST-COMB-04"] = dict(
    objetivo="Aplicar el principio aditivo y distinguirlo del multiplicativo.",
    explicacion=[
        r"Si una tarea se puede hacer de una forma \textbf{o} de otra, y no se pueden hacer ambas a la vez, el total de "
        r"formas es la \textbf{suma} de las opciones de cada forma. Es el \textbf{principio aditivo}.",
        r"La palabra clave ayuda: «o» (elegir un camino u otro) suma; «y» (hacer una etapa y luego otra) multiplica.",
        r"Muchos problemas combinan ambos principios: se separan los casos excluyentes, se cuenta cada uno con el principio "
        r"multiplicativo y al final se suman.",
    ],
    definiciones=[dict(titulo="Regla", contenido=r"\text{«o»}\Rightarrow+\qquad\text{«y»}\Rightarrow\cdot")],
    pasos=[
        r"Separa la situación en casos que no ocurren a la vez.",
        r"Cuenta cada caso (multiplicando si tiene etapas).",
        r"Suma los resultados de los casos.",
    ],
    ejemplos=[
        dict(enunciado=r"Para viajar de Temuco a Santiago hay $5$ buses o $3$ vuelos disponibles. ¿Cuántas opciones hay?",
             pasos=[r"Se viaja en bus \textbf{o} en avión, no en ambos.", r"$5+3=8$."],
             resultado=r"\ro{$8$ opciones}"),
        dict(enunciado=r"De la casa al colegio hay $2$ caminos directos, o se puede ir a la plaza ($3$ caminos) y de la plaza "
                       r"al colegio ($2$ caminos). ¿Cuántas rutas hay?",
             pasos=[r"Directo: $2$.", r"Pasando por la plaza: $3\cdot2=6$.", r"Total: $2+6=8$."],
             resultado=r"\ro{$8$ rutas}"),
        dict(enunciado=r"¿Cuántos números de una o de dos cifras se pueden formar con los dígitos $1$, $2$, $3$, $4$, con repetición?",
             pasos=[r"Una cifra: $4$.", r"Dos cifras: $4\cdot4=16$.", r"$4+16=20$."],
             resultado=r"\ro{$20$ números}"),
    ],
    error_frecuente=r"Multiplicar opciones excluyentes: con $5$ buses o $3$ vuelos no hay $15$ formas, porque no se viaja en ambos.",
    consejo=r"Lee el problema en voz alta y busca las palabras «o» e «y».",
)

B["8B-EST-COMB-05"] = dict(
    objetivo="Calcular probabilidades de eventos compuestos usando técnicas de conteo.",
    explicacion=[
        r"En un experimento compuesto (lanzar una moneda y un dado, formar una clave al azar), los casos posibles se cuentan "
        r"con el \textbf{principio multiplicativo}, y los favorables también, considerando solo las opciones que cumplen la "
        r"condición en cada etapa.",
        r"Si todos los resultados son igualmente probables, se aplica la \textbf{regla de Laplace}: probabilidad igual a "
        r"casos favorables dividido por casos posibles.",
    ],
    definiciones=[dict(titulo="Regla de Laplace", contenido=r"P(A)=\dfrac{\text{casos favorables}}{\text{casos posibles}}")],
    pasos=[
        r"Cuenta los casos posibles multiplicando las opciones de cada etapa.",
        r"Cuenta los favorables con las opciones que cumplen la condición.",
        r"Divide y simplifica.",
    ],
    ejemplos=[
        dict(enunciado=r"Se lanzan una moneda y un dado. ¿Cuál es la probabilidad de obtener cara y un número par?",
             pasos=[r"Posibles: $2\cdot6=12$.", r"Favorables: $1\cdot3=3$ (cara con $2$, $4$ o $6$).", r"$\dfrac{3}{12}=\dfrac14$."],
             resultado=r"$P=\ro{\dfrac14}$"),
        dict(enunciado=r"Se forma al azar una clave de $3$ dígitos (con repetición). ¿Cuál es la probabilidad de que todos sean pares?",
             pasos=[r"Posibles: $10^3=1{.}000$.", r"Favorables: $5^3=125$ (dígitos $0,2,4,6,8$).", r"$\dfrac{125}{1{.}000}=\dfrac18$."],
             resultado=r"$P=\ro{\dfrac18}$"),
        dict(enunciado=r"Se lanzan dos dados. ¿Cuál es la probabilidad de que la suma sea $7$?",
             pasos=[r"Posibles: $36$.", r"Favorables: $6$.", r"$\dfrac{6}{36}=\dfrac16$."],
             resultado=r"$P=\ro{\dfrac16}$"),
    ],
    error_frecuente=r"Contar mal los casos posibles al olvidar una etapa: con moneda y dado hay $12$ resultados, no $8$.",
    consejo=r"Calcula primero el denominador (casos posibles) y verifica que la probabilidad quede entre $0$ y $1$.",
)

B["8B-EST-COMB-06"] = dict(
    objetivo="Resolver problemas de conteo con repeticiones y restricciones.",
    explicacion=[
        r"Para resolver un problema de conteo: identifica las \textbf{etapas}, decide si las opciones se suman («o») o se "
        r"multiplican («y»), y revisa si los elementos se pueden \textbf{repetir}.",
        r"Si hay una \textbf{restricción}, conviene empezar por la etapa más restringida. Por ejemplo, un número de tres "
        r"cifras no puede empezar con $0$: la primera cifra tiene $9$ opciones.",
        r"Si importa el orden (primer, segundo y tercer lugar), cada posición es una etapa distinta.",
    ],
    definiciones=[dict(titulo="Estrategia", contenido=r"\text{etapas}\to\text{opciones por etapa}\to\text{producto}")],
    pasos=[
        r"Identifica las etapas y las restricciones.",
        r"Empieza por la etapa con más restricciones.",
        r"Multiplica (o suma si hay casos separados) y revisa el resultado.",
    ],
    ejemplos=[
        dict(enunciado=r"En una carrera compiten $6$ atletas. ¿De cuántas formas se puede formar el podio (oro, plata, bronce)?",
             pasos=[r"Oro: $6$; plata: $5$; bronce: $4$.", r"$6\cdot5\cdot4=120$."],
             resultado=r"\ro{$120$ formas}"),
        dict(enunciado=r"¿Cuántos números de tres cifras distintas hay?",
             pasos=[r"Primera cifra: $9$ opciones (no puede ser $0$).",
                    r"Segunda: $9$ (ahora sí el $0$, pero no la primera).", r"Tercera: $8$.", r"$9\cdot9\cdot8=648$."],
             resultado=r"\ro{$648$ números}"),
        dict(enunciado=r"¿Cuántos números pares de dos cifras se pueden formar con los dígitos $1$ a $5$, con repetición?",
             pasos=[r"Última cifra (restringida): $2$ o $4$, es decir $2$ opciones.", r"Primera cifra: $5$ opciones.", r"$5\cdot2=10$."],
             resultado=r"\ro{$10$ números}"),
    ],
    error_frecuente=r"Olvidar la restricción del $0$ inicial: $10\cdot9\cdot8=720$ incluye números como $012$, que no tienen tres cifras.",
    consejo=r"Dibuja las casillas y llena primero la que tiene la condición.",
)
