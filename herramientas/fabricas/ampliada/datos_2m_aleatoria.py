"""Teoría ampliada 2M-EST-VAD (Variable aleatoria)."""

CONTENIDO = "2M-EST-VAD"
CARPETA = "contenido/datos/2M/aleatoria"

TABLA = (r"$\begin{array}{|c|c|c|c|c|}\hline x & 0 & 1 & 2 & 3\\\hline P(X=x) & \frac{1}{8} & \frac{3}{8} & \frac{3}{8} & \frac{1}{8}\\\hline\end{array}$")

B = {}

B["2M-EST-VAD-01"] = dict(
    objetivo="Definir una variable aleatoria y determinar su recorrido.",
    explicacion=[
        r"Una \textbf{variable aleatoria} $X$ asigna un número a cada resultado de un experimento aleatorio. Por ejemplo, al "
        r"lanzar tres monedas, $X$ puede contar cuántas caras salen: al resultado $CSC$ le asigna el $2$.",
        r"Su \textbf{recorrido} es el conjunto de valores que puede tomar. Es \textbf{discreta} y \textbf{finita} si toma una "
        r"cantidad finita de valores aislados. Varios resultados distintos pueden tener el mismo valor de $X$.",
    ],
    definiciones=[dict(titulo="Variable aleatoria", contenido=r"X:\Omega\to\mathbb{R}")],
    pasos=[
        r"Describe el espacio muestral.",
        r"Aplica la regla de $X$ a cada resultado.",
        r"Reúne los valores distintos: ese es el recorrido.",
    ],
    ejemplos=[
        dict(enunciado=r"Se lanzan $3$ monedas y $X$ es el número de caras. ¿Cuál es el recorrido de $X$?",
             pasos=[r"Puede salir desde ninguna hasta tres caras."],
             resultado=r"$\ro{\{0,1,2,3\}}$"),
        dict(enunciado=r"En el mismo experimento, ¿cuánto vale $X(CSC)$?",
             pasos=[r"Hay dos caras."],
             resultado=r"$X(CSC)=\ro{2}$"),
        dict(enunciado=r"Se lanzan dos dados y $Y$ es la suma de los puntos. ¿Cuál es el recorrido y cuántos resultados dan $Y=4$?",
             pasos=[r"La suma va de $2$ a $12$.", r"$Y=4$: $(1,3)$, $(2,2)$, $(3,1)$."],
             resultado=r"$\{2,\ldots,12\}$; \ro{$3$ resultados}"),
    ],
    error_frecuente=r"Confundir el espacio muestral (resultados) con el recorrido (números).",
    consejo=r"Una variable aleatoria es una regla: «a cada resultado, un número».",
)

B["2M-EST-VAD-02"] = dict(
    objetivo="Construir e interpretar la función de probabilidad de una variable aleatoria.",
    explicacion=[
        r"La \textbf{función de probabilidad} indica la probabilidad de cada valor del recorrido: $f(x)=P(X=x)$. Se obtiene "
        r"sumando las probabilidades de los resultados que dan ese valor.",
        r"Cada valor está entre $0$ y $1$, y todos suman $1$, porque la variable siempre toma algún valor. Se representa con "
        r"una tabla o un gráfico de bastones.",
    ],
    definiciones=[dict(titulo="Función de probabilidad", contenido=r"0\le P(X=x)\le1\qquad\sum P(X=x)=1")],
    pasos=[
        r"Cuenta los resultados que dan cada valor.",
        r"Divide por el total de resultados.",
        r"Verifica que la suma sea $1$.",
    ],
    ejemplos=[
        dict(enunciado=r"Al lanzar $3$ monedas, $X$ cuenta las caras y su función de probabilidad es: \par\smallskip\centerline{" + TABLA + r"}\par\smallskip Calcula $P(X=2)$ y explica de dónde sale.",
             pasos=[r"Hay $8$ resultados equiprobables; con dos caras: $CCS$, $CSC$, $SCC$."],
             resultado=r"$P(X=2)=\ro{\dfrac38}$"),
        dict(enunciado=r"Si en la tabla anterior faltara $P(X=3)$, ¿cómo se calcularía?",
             pasos=[r"Las probabilidades suman $1$: $1-\left(\dfrac18+\dfrac38+\dfrac38\right)$."],
             resultado=r"$P(X=3)=\ro{\dfrac18}$"),
        dict(enunciado=r"¿Puede ser función de probabilidad $P(X=1)=0{,}5$, $P(X=2)=0{,}4$, $P(X=3)=0{,}2$?",
             pasos=[r"Suma: $1{,}1\neq1$."],
             resultado=r"\ro{no}"),
    ],
    error_frecuente=r"Asignar la misma probabilidad a todos los valores: en $3$ monedas, $1$ cara es más probable que $0$.",
    consejo=r"Siempre verifica que la suma dé $1$.",
)

B["2M-EST-VAD-03"] = dict(
    objetivo="Calcular e interpretar la función de distribución acumulada.",
    explicacion=[
        r"La \textbf{función de distribución} acumula probabilidades: $F(x)=P(X\le x)$ suma las probabilidades de todos los "
        r"valores menores o iguales que $x$.",
        r"Es creciente, parte en $0$, llega a $1$ y su gráfico es escalonado: da un salto en cada valor del recorrido. Permite "
        r"calcular probabilidades de intervalos: $P(a<X\le b)=F(b)-F(a)$.",
    ],
    definiciones=[dict(titulo="Función de distribución", contenido=r"F(x)=P(X\le x)\qquad P(a<X\le b)=F(b)-F(a)")],
    pasos=[
        r"Suma las probabilidades hasta el valor pedido.",
        r"Para intervalos, resta valores de $F$.",
        r"Cuida si la desigualdad es estricta.",
    ],
    ejemplos=[
        dict(enunciado=r"Con $X$ = número de caras en $3$ monedas, calcula $F(1)$.",
             pasos=[r"$P(X=0)+P(X=1)=\dfrac18+\dfrac38$."],
             resultado=r"$F(1)=\ro{\dfrac12}$"),
        dict(enunciado=r"Con la misma variable, calcula $P(0<X\le2)$.",
             pasos=[r"$F(2)-F(0)=\dfrac78-\dfrac18$."],
             resultado=r"$\ro{\dfrac34}$"),
        dict(enunciado=r"Con la misma variable, calcula $P(X\ge2)$.",
             pasos=[r"$1-F(1)=1-\dfrac12$."],
             resultado=r"$\ro{\dfrac12}$"),
    ],
    error_frecuente=r"Olvidar que $F(x)$ incluye el propio valor $x$.",
    consejo=r"«Al menos» se calcula con el complemento.",
)

B["2M-EST-VAD-04"] = dict(
    objetivo="Calcular el valor esperado e interpretarlo.",
    explicacion=[
        r"El \textbf{valor esperado} $E(X)$ es el promedio ponderado de los valores de $X$ por sus probabilidades. Representa "
        r"el valor medio que se obtendría al repetir muchas veces el experimento; no tiene por qué ser un valor posible de $X$.",
        r"En juegos de azar, si $X$ es la ganancia, un juego es \textbf{justo} si $E(X)=0$; si es negativo, a la larga se "
        r"pierde.",
    ],
    definiciones=[dict(titulo="Valor esperado", contenido=r"E(X)=\sum x\cdot P(X=x)")],
    pasos=[
        r"Multiplica cada valor por su probabilidad.",
        r"Suma los productos.",
        r"Interpreta el resultado en el contexto.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula el número esperado de caras al lanzar $3$ monedas.",
             pasos=[r"$0\cdot\frac18+1\cdot\frac38+2\cdot\frac38+3\cdot\frac18=\dfrac{12}{8}$."],
             resultado=r"$E(X)=\ro{1{,}5}$"),
        dict(enunciado=r"Se paga $\$\,1{.}000$ por lanzar un dado; si sale $6$ se reciben $\$\,6{.}000$. ¿Es justo?",
             pasos=[r"Ganancia neta: $5{.}000$ con probabilidad $\dfrac16$ y $-1{.}000$ con $\dfrac56$.", r"$E=\dfrac{5{.}000}{6}-\dfrac{5{.}000}{6}=0$."],
             resultado=r"\ro{sí es justo}"),
        dict(enunciado=r"Una rifa vende $500$ números a $\$\,2{.}000$ y entrega un premio de $\$\,500{.}000$. ¿Cuál es la ganancia esperada de quien compra un número?",
             pasos=[r"$E=\dfrac{1}{500}\cdot498{.}000-\dfrac{499}{500}\cdot2{.}000=996-1{.}996$."],
             resultado=r"$\ro{-\$\,1{.}000}$: pierde en promedio"),
    ],
    error_frecuente=r"Promediar los valores sin ponderarlos por su probabilidad.",
    consejo=r"El valor esperado es un promedio a largo plazo, no una predicción de un solo intento.",
)

B["2M-EST-VAD-05"] = dict(
    objetivo="Calcular la varianza y la desviación estándar de una variable aleatoria.",
    explicacion=[
        r"La \textbf{varianza} mide cuánto se alejan, en promedio, los valores de $X$ de su valor esperado. Se calcula con "
        r"$V(X)=E(X^2)-E(X)^2$, donde $E(X^2)=\sum x^2P(X=x)$.",
        r"La \textbf{desviación estándar} $\sigma$ es la raíz de la varianza y tiene la misma unidad que $X$. Mientras mayor "
        r"es, más dispersos y más riesgosos son los resultados.",
    ],
    definiciones=[dict(titulo="Varianza y desviación", contenido=r"V(X)=E(X^2)-E(X)^2\qquad\sigma=\sqrt{V(X)}")],
    pasos=[
        r"Calcula $E(X)$.",
        r"Calcula $E(X^2)$.",
        r"Resta $E(X)^2$ y saca raíz para $\sigma$.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula la varianza del número de caras en $3$ monedas, si $E(X)=1{,}5$.",
             pasos=[r"$E(X^2)=0+1\cdot\frac38+4\cdot\frac38+9\cdot\frac18=\dfrac{24}{8}=3$.", r"$3-1{,}5^2$."],
             resultado=r"$V(X)=\ro{0{,}75}$"),
        dict(enunciado=r"Con el resultado anterior, calcula la desviación estándar.",
             pasos=[r"$\sqrt{0{,}75}$."],
             resultado=r"$\sigma\approx\ro{0{,}87}$ caras"),
        dict(enunciado=r"$X$ toma $0$ y $10$ con probabilidad $\dfrac12$ cada uno. Calcula $\sigma$.",
             pasos=[r"$E(X)=5$; $E(X^2)=50$.", r"$V=50-25=25$."],
             resultado=r"$\sigma=\ro{5}$"),
    ],
    error_frecuente=r"Calcular $E(X)^2$ en lugar de $E(X^2)$ o al revés.",
    consejo=r"La varianza nunca es negativa: si da negativa, hay un error.",
)

B["2M-EST-VAD-06"] = dict(
    objetivo="Usar probabilidades para tomar decisiones y analizar afirmaciones.",
    explicacion=[
        r"Las probabilidades ayudan a tomar decisiones (seguros, juegos, tratamientos): se comparan valores esperados y "
        r"riesgos.",
        r"Hay que leerlas con cuidado: un evento probable puede no ocurrir, y uno improbable puede ocurrir. Los lanzamientos "
        r"independientes no tienen memoria. Además, una misma probabilidad puede usarse para defender posturas opuestas, y "
        r"las noticias pueden omitir información clave.",
    ],
    definiciones=[dict(titulo="Decidir", contenido=r"\text{comparar valores esperados y riesgos}")],
    pasos=[
        r"Identifica las opciones y sus resultados posibles.",
        r"Calcula o compara probabilidades y valores esperados.",
        r"Argumenta considerando el riesgo.",
    ],
    ejemplos=[
        dict(enunciado=r"El pronóstico decía $70\%$ de lluvia y no llovió. ¿Falló el pronóstico?",
             pasos=[r"Un $70\%$ deja un $30\%$ de que no llueva."],
             resultado=r"\ro{no necesariamente}"),
        dict(enunciado=r"Una moneda equilibrada salió cara cinco veces seguidas. ¿Cuál es la probabilidad de sello en el siguiente lanzamiento?",
             pasos=[r"Los lanzamientos son independientes."],
             resultado=r"$\ro{\dfrac12}$"),
        dict(enunciado=r"El juego A paga $\$\,10$ seguro. El B paga $\$\,30$ con probabilidad $0{,}4$ y $\$\,0$ en otro caso. ¿Cuál conviene a largo plazo?",
             pasos=[r"$E(A)=10$; $E(B)=12$.", r"B tiene mayor valor esperado, pero también más riesgo."],
             resultado=r"\ro{el juego B}, aceptando el riesgo"),
    ],
    error_frecuente=r"Creer que después de muchas caras «le toca» sello.",
    consejo=r"Distingue entre lo que conviene en promedio y lo que ocurre en un solo intento.",
)
