"""Teoría ampliada 4M-EST-BIN (Distribución binomial)."""

CONTENIDO = "4M-EST-BIN"
CARPETA = "contenido/datos/4M/binomial"

B = {}

B["4M-EST-BIN-01"] = dict(
    objetivo="Reconocer un experimento de Bernoulli y calcular su media y varianza.",
    explicacion=[
        r"Un \textbf{experimento de Bernoulli} tiene solo dos resultados posibles: \textbf{éxito}, con probabilidad $p$, y "
        r"\textbf{fracaso}, con probabilidad $q=1-p$. «Éxito» es solo el resultado que interesa contar, no necesariamente "
        r"algo bueno.",
        r"La variable $X$ vale $1$ si hay éxito y $0$ si no. Su valor esperado es $p$ y su varianza es $pq$.",
    ],
    definiciones=[dict(titulo="Bernoulli", contenido=r"P(X=1)=p\qquad P(X=0)=q=1-p\qquad E(X)=p\qquad V(X)=pq")],
    pasos=[
        r"Define qué es éxito.",
        r"Calcula $p$ y $q=1-p$.",
        r"Calcula $E(X)=p$ y $V(X)=pq$ si se pide.",
    ],
    ejemplos=[
        dict(enunciado=r"Se lanza un dado y el éxito es sacar $6$. Calcula $p$ y $q$.",
             pasos=[r"Un caso favorable de seis."],
             resultado=r"$p=\ro{\dfrac16}$, $q=\ro{\dfrac56}$"),
        dict(enunciado=r"Calcula la varianza de un experimento de Bernoulli con $p=0{,}2$.",
             pasos=[r"$0{,}2\cdot0{,}8$."],
             resultado=r"$V(X)=\ro{0{,}16}$"),
        dict(enunciado=r"¿Es de Bernoulli lanzar un dado y anotar el número que sale?",
             pasos=[r"Tiene seis resultados, no dos."],
             resultado=r"\ro{no}, salvo que se agrupe en éxito y fracaso"),
    ],
    error_frecuente=r"Pensar que «éxito» tiene que ser un resultado favorable para la persona.",
    consejo=r"La varianza $pq$ es máxima cuando $p=0{,}5$.",
)

B["4M-EST-BIN-02"] = dict(
    objetivo="Calcular coeficientes binomiales y relacionarlos con el triángulo de Pascal.",
    explicacion=[
        r"El \textbf{coeficiente binomial} $\dbinom nk$ cuenta las formas de ubicar $k$ éxitos en $n$ ensayos, es decir, de "
        r"elegir cuáles de los $n$ ensayos son éxitos.",
        r"Sus valores forman el \textbf{triángulo de Pascal}: cada número es la suma de los dos que están sobre él. La fila "
        r"$n$ contiene $\dbinom n0,\dbinom n1,\ldots,\dbinom nn$ y es simétrica.",
    ],
    definiciones=[dict(titulo="Coeficiente binomial", contenido=r"\dbinom{n}{k}=\dfrac{n!}{k!\,(n-k)!}\qquad\dbinom{n}{k}=\dbinom{n-1}{k-1}+\dbinom{n-1}{k}")],
    pasos=[
        r"Identifica $n$ y $k$.",
        r"Calcula con la fórmula o lee el triángulo de Pascal.",
        r"Usa la simetría $\dbinom nk=\dbinom n{n-k}$.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $\dbinom52$.",
             pasos=[r"$\dfrac{5\cdot4}{2}$."],
             resultado=r"$\ro{10}$"),
        dict(enunciado=r"Escribe la fila $4$ del triángulo de Pascal.",
             pasos=[r"Fila $3$: $1,3,3,1$; se suman pares vecinos."],
             resultado=r"$\ro{1,\ 4,\ 6,\ 4,\ 1}$"),
        dict(enunciado=r"¿De cuántas formas pueden salir exactamente $3$ caras en $5$ lanzamientos de una moneda?",
             pasos=[r"Elegir cuáles $3$ de los $5$ lanzamientos son cara: $\dbinom53$."],
             resultado=r"$\ro{10}$"),
    ],
    error_frecuente=r"Contar la fila del triángulo desde $1$: la primera fila es la fila $0$.",
    consejo=r"La suma de la fila $n$ es $2^n$.",
)

B["4M-EST-BIN-03"] = dict(
    objetivo="Calcular probabilidades con la distribución binomial.",
    explicacion=[
        r"Si se repite $n$ veces, de forma independiente, un experimento de Bernoulli con probabilidad de éxito $p$, el "
        r"número de éxitos $X$ tiene \textbf{distribución binomial} $B(n;p)$.",
        r"Cada secuencia con $k$ éxitos y $n-k$ fracasos tiene probabilidad $p^kq^{n-k}$, y hay $\dbinom nk$ secuencias así. "
        r"Por eso se multiplican.",
    ],
    definiciones=[dict(titulo="Distribución binomial", contenido=r"P(X=k)=\dbinom{n}{k}\,p^k\,q^{\,n-k},\quad k=0,1,\ldots,n")],
    pasos=[
        r"Verifica: $n$ ensayos independientes con igual $p$.",
        r"Identifica $n$, $p$ y $k$.",
        r"Aplica la fórmula.",
    ],
    ejemplos=[
        dict(enunciado=r"Se lanzan $4$ monedas. ¿Cuál es la probabilidad de obtener exactamente $2$ caras?",
             pasos=[r"$\dbinom42\left(\dfrac12\right)^2\left(\dfrac12\right)^2=6\cdot\dfrac{1}{16}$."],
             resultado=r"$\ro{\dfrac38}$"),
        dict(enunciado=r"Si $X\sim B(5;\,0{,}2)$, calcula $P(X=1)$.",
             pasos=[r"$5\cdot0{,}2\cdot0{,}8^4=5\cdot0{,}2\cdot0{,}4096$."],
             resultado=r"$\ro{0{,}4096}$"),
        dict(enunciado=r"El $10\%$ de las piezas de una fábrica es defectuoso. Se revisan $3$. ¿Cuál es la probabilidad de que exactamente una sea defectuosa?",
             pasos=[r"$\dbinom31\cdot0{,}1\cdot0{,}9^2=3\cdot0{,}1\cdot0{,}81$."],
             resultado=r"$\ro{0{,}243}$"),
    ],
    error_frecuente=r"Olvidar el coeficiente binomial y calcular solo $p^kq^{n-k}$.",
    consejo=r"Los exponentes de $p$ y $q$ suman $n$.",
)

B["4M-EST-BIN-04"] = dict(
    objetivo="Calcular probabilidades acumuladas en la distribución binomial.",
    explicacion=[
        r"Para «a lo más $k$» éxitos se suman las probabilidades desde $0$ hasta $k$. Para «al menos $k$» conviene usar el "
        r"complemento, porque suele tener menos términos.",
        r"En particular, la probabilidad de al menos un éxito es $1$ menos la probabilidad de ningún éxito: $1-q^n$.",
    ],
    definiciones=[dict(titulo="Probabilidades acumuladas", contenido=r"P(X\le k)=\sum_{j=0}^{k}P(X=j)\qquad P(X\ge1)=1-q^n")],
    pasos=[
        r"Traduce la frase: «a lo más», «al menos», «más de».",
        r"Decide si es más corto sumar o usar el complemento.",
        r"Calcula cada término y suma.",
    ],
    ejemplos=[
        dict(enunciado=r"Si $X\sim B(4;\,0{,}5)$, calcula $P(X\le1)$.",
             pasos=[r"$P(X=0)=\dfrac{1}{16}$; $P(X=1)=\dfrac{4}{16}$."],
             resultado=r"$\ro{\dfrac{5}{16}}$"),
        dict(enunciado=r"Si $X\sim B(3;\,0{,}1)$, calcula la probabilidad de al menos un éxito.",
             pasos=[r"$1-P(X=0)=1-0{,}9^3$."],
             resultado=r"$\ro{0{,}271}$"),
        dict(enunciado=r"Si $X\sim B(4;\,0{,}5)$, calcula $P(X\ge2)$.",
             pasos=[r"$1-P(X\le1)=1-\dfrac5{16}$."],
             resultado=r"$\ro{\dfrac{11}{16}}$"),
    ],
    error_frecuente=r"Calcular «al menos $2$» como $1-P(X\le2)$: el $2$ sí se incluye.",
    consejo=r"Escribe los valores que cumplen la condición antes de sumar.",
)

B["4M-EST-BIN-05"] = dict(
    objetivo="Calcular el valor esperado y la varianza de una variable binomial.",
    explicacion=[
        r"Una variable binomial es la suma de $n$ variables de Bernoulli independientes. Por eso su valor esperado es $n$ "
        r"veces $p$ y su varianza es $n$ veces $pq$.",
        r"$E(X)=np$ indica cuántos éxitos se esperan en promedio; $\sigma=\sqrt{npq}$ indica cuánto suele alejarse el "
        r"resultado de ese valor.",
    ],
    definiciones=[dict(titulo="Media y varianza", contenido=r"E(X)=np\qquad V(X)=npq\qquad\sigma=\sqrt{npq}")],
    pasos=[
        r"Identifica $n$, $p$ y $q$.",
        r"Calcula $np$ y $npq$.",
        r"Saca raíz para $\sigma$ e interpreta.",
    ],
    ejemplos=[
        dict(enunciado=r"Si $X\sim B(100;\,0{,}3)$, calcula $E(X)$ y $V(X)$.",
             pasos=[r"$100\cdot0{,}3$ y $100\cdot0{,}3\cdot0{,}7$."],
             resultado=r"$E=\ro{30}$, $V=\ro{21}$"),
        dict(enunciado=r"Con la misma variable, calcula $\sigma$.",
             pasos=[r"$\sqrt{21}$."],
             resultado=r"$\sigma\approx\ro{4{,}58}$"),
        dict(enunciado=r"Un examen tiene $40$ preguntas con $4$ alternativas. ¿Cuántas acierta en promedio alguien que responde al azar?",
             pasos=[r"$np=40\cdot\dfrac14$."],
             resultado=r"$\ro{10}$ preguntas"),
    ],
    error_frecuente=r"Calcular $\sigma=npq$ sin la raíz.",
    consejo=r"El valor esperado no tiene que ser un número entero.",
)

B["4M-EST-BIN-06"] = dict(
    objetivo="Interpretar el gráfico de la binomial y evaluar resultados sorprendentes.",
    explicacion=[
        r"El gráfico de bastones de $B(n;p)$ tiene su máximo cerca de $np$. Es simétrico si $p=0{,}5$, tiene cola a la "
        r"derecha si $p<0{,}5$ y cola a la izquierda si $p>0{,}5$.",
        r"Un resultado alejado más de $2$ o $3$ desviaciones estándar de $np$ es poco probable. Si ocurre, hace dudar de que "
        r"el modelo (por ejemplo, «responde al azar» o «la moneda es justa») sea correcto.",
    ],
    definiciones=[dict(titulo="Resultado sorprendente", contenido=r"|x-np|>2\sigma")],
    pasos=[
        r"Calcula $np$ y $\sigma$.",
        r"Mide la distancia del resultado observado a $np$.",
        r"Si supera $2\sigma$, el resultado es poco probable bajo el modelo.",
    ],
    ejemplos=[
        dict(enunciado=r"Describe el gráfico de $B(4;\,0{,}5)$.",
             pasos=[r"$p=0{,}5$; probabilidades $\dfrac1{16},\dfrac4{16},\dfrac6{16},\dfrac4{16},\dfrac1{16}$."],
             resultado=r"simétrico, con máximo en $\ro{X=2}$"),
        dict(enunciado=r"Alguien dice adivinar caras o sellos y acierta $9$ o más de $10$. ¿Es creíble que sea suerte?",
             pasos=[r"$P(X\ge9)=\dfrac{10+1}{1{.}024}$."],
             resultado=r"$P\approx\ro{0{,}0107}$: muy poco probable"),
        dict(enunciado=r"En $100$ lanzamientos de una moneda salieron $65$ caras. ¿Es sospechoso?",
             pasos=[r"$np=50$; $\sigma=\sqrt{25}=5$.", r"$65-50=15=3\sigma$."],
             resultado=r"\ro{sí}: está a $3$ desviaciones de lo esperado"),
    ],
    error_frecuente=r"Concluir que algo es imposible porque es poco probable.",
    consejo=r"Lo poco probable no demuestra nada, pero hace dudar del modelo.",
)
