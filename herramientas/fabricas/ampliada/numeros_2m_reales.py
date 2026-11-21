"""Teoría ampliada 2M-NUM-REAL (Números reales)."""

CONTENIDO = "2M-NUM-REAL"
CARPETA = "contenido/numeros/2M/reales"

B = {}

B["2M-NUM-REAL-01"] = dict(
    objetivo="Reconocer los conjuntos numéricos y clasificar números según el conjunto al que pertenecen.",
    explicacion=[
        r"Los conjuntos numéricos se fueron ampliando para resolver operaciones que antes no tenían solución. Los "
        r"\textbf{naturales} $\mathbb N$ sirven para contar; los \textbf{enteros} $\mathbb Z$ agregan los negativos y el cero "
        r"para restar siempre; los \textbf{racionales} $\mathbb Q$ agregan las fracciones para dividir siempre (salvo por cero).",
        r"Los \textbf{irracionales} $\mathbb I$ son los números que no se pueden escribir como fracción, como $\sqrt2$ o $\pi$. "
        r"Racionales e irracionales juntos forman los \textbf{reales} $\mathbb R$, que completan la recta numérica.",
        r"Cada conjunto contiene al anterior: un número natural también es entero, racional y real. En cambio, ningún número "
        r"es a la vez racional e irracional.",
    ],
    definiciones=[dict(titulo="Conjuntos numéricos",
                       contenido=r"\mathbb{N}\subset\mathbb{Z}\subset\mathbb{Q}\subset\mathbb{R}\qquad\mathbb{I}\subset\mathbb{R}\qquad\mathbb{Q}\cap\mathbb{I}=\varnothing")],
    pasos=[
        r"Simplifica el número (calcula la fracción o la raíz si es exacta).",
        r"Identifica el conjunto más pequeño al que pertenece.",
        r"Agrega todos los conjuntos que lo contienen.",
    ],
    ejemplos=[
        dict(enunciado=r"¿A qué conjuntos pertenece $-\dfrac{18}{6}$?",
             pasos=[r"$-\dfrac{18}{6}=-3$: es un entero negativo.", r"No es natural; sí es entero, racional y real."],
             resultado=r"$\ro{\mathbb{Z},\ \mathbb{Q},\ \mathbb{R}}$"),
        dict(enunciado=r"¿A qué conjuntos pertenece $\sqrt{49}$?",
             pasos=[r"$\sqrt{49}=7$, un natural."],
             resultado=r"$\ro{\mathbb{N},\ \mathbb{Z},\ \mathbb{Q},\ \mathbb{R}}$"),
        dict(enunciado=r"¿A qué conjuntos pertenece $\sqrt{7}$?",
             pasos=[r"$7$ no es cuadrado perfecto: la raíz no es exacta y no se puede escribir como fracción."],
             resultado=r"$\ro{\mathbb{I}}$ y $\ro{\mathbb{R}}$"),
    ],
    error_frecuente=r"Clasificar $\sqrt{49}$ como irracional por tener raíz: hay que calcularla primero.",
    consejo=r"Dibuja los conjuntos como cajas una dentro de otra, con $\mathbb I$ al lado de $\mathbb Q$.",
)

B["2M-NUM-REAL-02"] = dict(
    objetivo="Relacionar los números racionales con sus expresiones decimales.",
    explicacion=[
        r"Todo número racional tiene una expresión decimal \textbf{finita} (como $0{,}375$) o \textbf{infinita periódica} "
        r"(como $0{,}\overline{45}$ o $1{,}2\overline{3}$). Esto ocurre porque, al dividir, los restos posibles son finitos y "
        r"tarde o temprano se repiten.",
        r"Recíprocamente, todo decimal finito o periódico se puede escribir como fracción: el numerador es el número sin coma "
        r"menos la parte no periódica, y el denominador tiene un $9$ por cada cifra del período y un $0$ por cada cifra del "
        r"anteperíodo.",
    ],
    definiciones=[dict(titulo="Ejemplos de la regla", contenido=r"0{,}\overline{ab}=\dfrac{ab}{99}\qquad 0{,}a\overline{b}=\dfrac{ab-a}{90}")],
    pasos=[
        r"Para pasar a decimal, divide numerador por denominador.",
        r"Para pasar a fracción, aplica la regla de nueves y ceros.",
        r"Simplifica la fracción.",
    ],
    ejemplos=[
        dict(enunciado=r"Escribe $\dfrac{3}{8}$ como decimal.",
             pasos=[r"$3:8=0{,}375$; la división termina."],
             resultado=r"$\ro{0{,}375}$ (finito)"),
        dict(enunciado=r"Escribe $\dfrac{5}{11}$ como decimal.",
             pasos=[r"$5:11=0{,}4545\ldots$: se repite «45»."],
             resultado=r"$\ro{0{,}\overline{45}}$ (periódico)"),
        dict(enunciado=r"Escribe $1{,}2\overline{3}$ como fracción.",
             pasos=[r"$\dfrac{123-12}{90}=\dfrac{111}{90}$.", r"Simplificando por $3$: $\dfrac{37}{30}$."],
             resultado=r"$\ro{\dfrac{37}{30}}$"),
    ],
    error_frecuente=r"Pensar que un decimal infinito siempre es irracional: si es periódico, es racional.",
    consejo=r"Comprueba la fracción dividiendo con calculadora.",
)

B["2M-NUM-REAL-03"] = dict(
    objetivo="Reconocer números irracionales.",
    explicacion=[
        r"Un número es \textbf{irracional} si su expresión decimal es infinita y \textbf{no periódica}: no se puede escribir "
        r"como fracción.",
        r"Son irracionales las raíces no exactas, como $\sqrt2$ o $\sqrt[3]5$; números famosos como $\pi$, $e$ y el número "
        r"de oro $\varphi=\dfrac{1+\sqrt5}{2}$; y decimales construidos sin período, como $0{,}101001000\ldots$",
        r"Una raíz es racional si el radicando es una potencia exacta del índice, incluso si es fracción: "
        r"$\sqrt{\dfrac94}=\dfrac32$.",
    ],
    definiciones=[dict(titulo="Irracionales", contenido=r"\mathbb{I}:\ \text{decimales infinitos no periódicos}\qquad\mathbb{R}=\mathbb{Q}\cup\mathbb{I}")],
    pasos=[
        r"Si es raíz, revisa si el radicando es potencia exacta del índice.",
        r"Si es decimal, revisa si es finito o tiene período.",
        r"Concluye: racional o irracional.",
    ],
    ejemplos=[
        dict(enunciado=r"¿Es racional o irracional $\sqrt{20}$?",
             pasos=[r"$16<20<25$: $20$ no es cuadrado perfecto."],
             resultado=r"\ro{irracional}"),
        dict(enunciado=r"¿Es racional o irracional $\sqrt{\dfrac{9}{4}}$?",
             pasos=[r"$\dfrac94=\left(\dfrac32\right)^2$: raíz exacta."],
             resultado=r"\ro{racional}: $\dfrac32$"),
        dict(enunciado=r"¿Es racional o irracional $0{,}101001000100001\ldots$ (cada vez un $0$ más)?",
             pasos=[r"El patrón cambia: los bloques de ceros crecen y nunca se repite un mismo grupo."],
             resultado=r"\ro{irracional}"),
    ],
    error_frecuente=r"Creer que $\pi=3{,}14$ o $\pi=\dfrac{22}{7}$: son solo aproximaciones racionales de un irracional.",
    consejo=r"Que un decimal «tenga un patrón» no basta: debe repetirse exactamente el mismo grupo de cifras.",
)

B["2M-NUM-REAL-04"] = dict(
    objetivo="Comprender la demostración por contradicción de que $\sqrt2$ es irracional.",
    explicacion=[
        r"Para demostrar que $\sqrt2$ es irracional se razona \textbf{por contradicción}: se supone lo contrario y se llega a "
        r"algo imposible.",
        r"Supongamos que $\sqrt2=\dfrac pq$, con la fracción \textbf{irreducible}. Elevando al cuadrado, $p^2=2q^2$: $p^2$ es "
        r"par, y por eso $p$ es par (si $p$ fuera impar, $p^2$ sería impar). Escribiendo $p=2k$, queda $4k^2=2q^2$, o sea "
        r"$q^2=2k^2$: también $q$ es par.",
        r"Pero entonces $p$ y $q$ tienen el factor común $2$, y la fracción no era irreducible. Esta contradicción muestra que "
        r"la suposición era falsa: $\sqrt2$ no es racional.",
    ],
    pasos=[
        r"Supón que el número es una fracción irreducible.",
        r"Deduce consecuencias con propiedades de los números.",
        r"Llega a una contradicción y concluye.",
    ],
    ejemplos=[
        dict(enunciado=r"Justifica: si $p^2$ es par, entonces $p$ es par.",
             pasos=[r"Si $p$ fuera impar, $p=2m+1$ y $p^2=4m^2+4m+1$, que es impar.", r"Por ejemplo, $7^2=49$ es impar."],
             resultado=r"\ro{$p$ debe ser par}"),
        dict(enunciado=r"¿Se puede adaptar el argumento para $\sqrt3$?",
             pasos=[r"Se usa que si $p^2$ es múltiplo de $3$, entonces $p$ también lo es.",
                    r"Se llega a que $p$ y $q$ son múltiplos de $3$, una contradicción."],
             resultado=r"\ro{sí}: $\sqrt3$ es irracional"),
        dict(enunciado=r"Demuestra que $\sqrt2+1$ es irracional.",
             pasos=[r"Si fuera un racional $r$, entonces $\sqrt2=r-1$.", r"Pero $r-1$ es racional y $\sqrt2$ no lo es: contradicción."],
             resultado=r"$\sqrt2+1$ es \ro{irracional}"),
    ],
    error_frecuente=r"Pensar que mostrar muchos decimales de $\sqrt2$ demuestra que es irracional; solo la demostración lo asegura.",
    consejo=r"En una demostración por contradicción, la clave es encontrar qué propiedad se «rompe».",
)

B["2M-NUM-REAL-05"] = dict(
    objetivo="Aproximar números irracionales por truncamiento, por exceso y por redondeo.",
    explicacion=[
        r"Como un irracional tiene infinitas cifras decimales, en los cálculos se usa una \textbf{aproximación}.",
        r"Por \textbf{defecto} (truncamiento) se cortan las cifras después de la posición elegida: el resultado es menor que "
        r"el número. Por \textbf{exceso} se aumenta en $1$ la última cifra conservada: el resultado es mayor.",
        r"Por \textbf{redondeo} se mira la cifra siguiente: si es $5$ o más, se sube la última cifra conservada; si es menor "
        r"que $5$, se deja igual. Es la aproximación más cercana.",
    ],
    pasos=[
        r"Identifica la posición hasta la que se aproxima.",
        r"Mira la cifra siguiente.",
        r"Aplica la regla: truncar, subir (exceso) o redondear.",
    ],
    ejemplos=[
        dict(enunciado=r"Si $\sqrt{2}=1{,}41421\ldots$, trúncalo a la centésima y redondéalo a la milésima.",
             pasos=[r"Truncado a la centésima: $1{,}41$.", r"A la milésima: la cifra siguiente es $2<5$: se deja $1{,}414$."],
             resultado=r"$1{,}41$ y $\ro{1{,}414}$"),
        dict(enunciado=r"Si $\pi=3{,}14159\ldots$, redondéalo a la centésima y a la diezmilésima.",
             pasos=[r"Centésima: la siguiente es $1<5$: $3{,}14$.", r"Diezmilésima: la siguiente es $9\ge5$: $3{,}1416$."],
             resultado=r"$\ro{3{,}14}$ y $\ro{3{,}1416}$"),
        dict(enunciado=r"Si $\sqrt{5}=2{,}23606\ldots$, aproxímalo a la centésima por defecto y por exceso.",
             pasos=[r"Defecto: $2{,}23$.", r"Exceso: $2{,}24$."],
             resultado=r"$\ro{2{,}23}<\sqrt5<\ro{2{,}24}$"),
    ],
    error_frecuente=r"Redondear mirando una cifra que no es la siguiente: para redondear a la centésima se mira la milésima.",
    consejo=r"Subraya la última cifra que conservas y mira solo la de su derecha.",
)

B["2M-NUM-REAL-06"] = dict(
    objetivo="Estimar raíces no exactas con intervalos encajados.",
    explicacion=[
        r"Sin calculadora, una raíz cuadrada no exacta se puede encerrar entre dos números cada vez más cercanos. Se usa que, "
        r"para números positivos, si $a^2<n<b^2$, entonces $a<\sqrt n<b$.",
        r"Primero se encierra entre dos enteros consecutivos; luego se prueban décimas, centésimas, …, elevando al cuadrado "
        r"para comprobar. Cada intervalo está dentro del anterior: por eso se llaman \textbf{intervalos encajados}.",
    ],
    definiciones=[dict(titulo="Criterio", contenido=r"a^2<n<b^2\ \Rightarrow\ a<\sqrt{n}<b\qquad(a,b\ge0)")],
    pasos=[
        r"Encuentra dos enteros consecutivos cuyos cuadrados encierren a $n$.",
        r"Prueba décimas dentro de ese intervalo, elevando al cuadrado.",
        r"Repite con centésimas si se necesita más precisión.",
    ],
    ejemplos=[
        dict(enunciado=r"Encierra $\sqrt2$ entre dos décimas consecutivas.",
             pasos=[r"$1^2=1<2<4=2^2$: está entre $1$ y $2$.", r"$1{,}4^2=1{,}96<2<2{,}25=1{,}5^2$."],
             resultado=r"$\ro{1{,}4<\sqrt2<1{,}5}$"),
        dict(enunciado=r"Encierra $\sqrt2$ entre dos centésimas consecutivas.",
             pasos=[r"$1{,}41^2=1{,}9881<2$ y $1{,}42^2=2{,}0164>2$."],
             resultado=r"$\ro{1{,}41<\sqrt{2}<1{,}42}$"),
        dict(enunciado=r"Encierra $\sqrt{10}$ entre dos décimas consecutivas.",
             pasos=[r"$3^2=9<10<16$.", r"$3{,}1^2=9{,}61$ y $3{,}2^2=10{,}24$."],
             resultado=r"$\ro{3{,}1<\sqrt{10}<3{,}2}$"),
    ],
    error_frecuente=r"Comparar la raíz con el número sin elevar al cuadrado: hay que comparar $a^2$ con $n$.",
    consejo=r"Si $n$ está más cerca de $a^2$ que de $b^2$, empieza probando décimas pequeñas.",
)

B["2M-NUM-REAL-07"] = dict(
    objetivo="Ubicar raíces cuadradas en la recta numérica con regla y compás.",
    explicacion=[
        r"Con el teorema de Pitágoras se puede construir un segmento de longitud exacta $\sqrt n$: basta encontrar catetos "
        r"enteros $a$ y $b$ con $a^2+b^2=n$. La hipotenusa mide $\sqrt n$.",
        r"Para ubicarlo en la recta, se dibuja el triángulo con un cateto sobre la recta desde el $0$, y con un compás "
        r"centrado en $0$ se traslada la hipotenusa hasta la recta.",
        r"Así se ubican con exactitud números irracionales que no se pueden escribir con todas sus cifras.",
    ],
    definiciones=[dict(titulo="Construcción", contenido=r"\sqrt{a^2+b^2}=\text{hipotenusa del triángulo rectángulo de catetos }a\text{ y }b")],
    pasos=[
        r"Busca dos cuadrados que sumen $n$.",
        r"Dibuja el triángulo rectángulo con esos catetos, uno sobre la recta.",
        r"Con el compás en $0$, lleva la hipotenusa a la recta.",
    ],
    ejemplos=[
        dict(enunciado=r"¿Qué triángulo permite ubicar $\sqrt{2}$?",
             pasos=[r"$1^2+1^2=2$."],
             resultado=r"catetos \ro{$1$ y $1$}"),
        dict(enunciado=r"¿Qué triángulo permite ubicar $\sqrt{5}$?",
             pasos=[r"$2^2+1^2=5$."],
             resultado=r"catetos \ro{$2$ y $1$}"),
        dict(enunciado=r"¿Qué triángulos permiten ubicar $\sqrt{10}$ y $\sqrt{13}$?",
             pasos=[r"$3^2+1^2=10$.", r"$3^2+2^2=13$."],
             resultado=r"catetos \ro{$3$ y $1$}; catetos \ro{$3$ y $2$}"),
    ],
    error_frecuente=r"Llevar con el compás un cateto en vez de la hipotenusa.",
    consejo=r"Si $n$ no es suma de dos cuadrados, construye primero otra raíz y úsala como cateto.",
)

B["2M-NUM-REAL-08"] = dict(
    objetivo="Construir la espiral de raíces y justificar su funcionamiento.",
    explicacion=[
        r"La \textbf{espiral de Teodoro} se construye uniendo triángulos rectángulos: el primero tiene catetos $1$ y $1$, y "
        r"cada nuevo triángulo usa como cateto la hipotenusa anterior y como otro cateto un segmento de longitud $1$.",
        r"Si la hipotenusa anterior es $\sqrt n$, la nueva es $\sqrt{n+1}$, porque $\left(\sqrt n\right)^2+1^2=n+1$. Así se "
        r"obtienen sucesivamente $\sqrt2$, $\sqrt3$, $\sqrt4$, $\sqrt5$, …",
    ],
    definiciones=[dict(titulo="Paso de la espiral", contenido=r"\left(\sqrt{n}\right)^2+1^2=n+1\ \Rightarrow\ \text{nueva hipotenusa}=\sqrt{n+1}")],
    pasos=[
        r"Dibuja el triángulo de catetos $1$ y $1$.",
        r"Sobre su hipotenusa, levanta un segmento perpendicular de longitud $1$.",
        r"Une los extremos: es la nueva hipotenusa. Repite.",
    ],
    ejemplos=[
        dict(enunciado=r"Justifica que si la hipotenusa anterior es $\sqrt{n}$, la siguiente es $\sqrt{n+1}$.",
             pasos=[r"Catetos $\sqrt n$ y $1$.", r"$\left(\sqrt n\right)^2+1^2=n+1$."],
             resultado=r"la nueva hipotenusa es \ro{$\sqrt{n+1}$}"),
        dict(enunciado=r"¿Aparece algún número racional en la espiral?",
             pasos=[r"En el tercer triángulo aparece $\sqrt4$."],
             resultado=r"sí: $\sqrt{4}=\ro{2}$"),
        dict(enunciado=r"¿Cuánto mide la hipotenusa del sexto triángulo?",
             pasos=[r"El primer triángulo da $\sqrt2$; el $k$-ésimo da $\sqrt{k+1}$."],
             resultado=r"$\ro{\sqrt{7}}$"),
    ],
    error_frecuente=r"Confundir el número del triángulo con el radicando: el triángulo $k$ tiene hipotenusa $\sqrt{k+1}$.",
    consejo=r"Anota la hipotenusa junto a cada triángulo mientras construyes.",
)

B["2M-NUM-REAL-09"] = dict(
    objetivo="Ordenar y comparar números reales, incluidas raíces.",
    explicacion=[
        r"Para comparar dos raíces cuadradas de números positivos basta comparar sus radicandos: si $a<b$, entonces "
        r"$\sqrt a<\sqrt b$. Si las raíces tienen coeficientes, primero se introducen en la raíz.",
        r"Para comparar una raíz con un número decimal, se pueden elevar ambos al cuadrado o aproximar la raíz.",
        r"Con números negativos, el orden se invierte: si $\sqrt5>2$, entonces $-\sqrt5<-2$.",
    ],
    definiciones=[dict(titulo="Orden de raíces", contenido=r"0\le a<b\quad\Longleftrightarrow\quad\sqrt{a}<\sqrt{b}")],
    pasos=[
        r"Escribe los números en una forma comparable (todo bajo raíz, o todo decimal).",
        r"Compara los cuadrados o las aproximaciones.",
        r"Si son negativos, invierte el orden.",
    ],
    ejemplos=[
        dict(enunciado=r"Compara $\sqrt{10}$ y $\pi$.",
             pasos=[r"$\left(\sqrt{10}\right)^2=10$ y $\pi^2\approx9{,}87$.", r"$9{,}87<10$."],
             resultado=r"$\ro{\pi<\sqrt{10}}$"),
        dict(enunciado=r"Compara $2\sqrt3$ y $3\sqrt2$.",
             pasos=[r"$2\sqrt3=\sqrt{12}$ y $3\sqrt2=\sqrt{18}$.", r"$12<18$."],
             resultado=r"$\ro{2\sqrt3<3\sqrt2}$"),
        dict(enunciado=r"Compara $-\sqrt{5}$ y $-2$.",
             pasos=[r"$\sqrt5>\sqrt4=2$.", r"Al cambiar de signo, el orden se invierte."],
             resultado=r"$\ro{-\sqrt{5}<-2}$"),
    ],
    error_frecuente=r"Comparar $2\sqrt3$ y $3\sqrt2$ mirando solo los coeficientes o solo los radicandos.",
    consejo=r"Introduce los coeficientes en la raíz: así comparas un solo número.",
)

B["2M-NUM-REAL-10"] = dict(
    objetivo="Comprender la densidad de los números reales.",
    explicacion=[
        r"Entre dos números reales distintos siempre hay infinitos racionales e infinitos irracionales. Por eso se dice que "
        r"los reales son \textbf{densos}.",
        r"El \textbf{promedio} de dos números da un racional intermedio (si ambos son racionales). Para encontrar un "
        r"irracional intermedio, se puede buscar una raíz cuyo cuadrado esté entre los cuadrados de los extremos.",
        r"Para encontrar un racional entre dos irracionales, se aproximan con decimales y se elige un decimal intermedio.",
    ],
    definiciones=[dict(titulo="Promedio", contenido=r"a<b\quad\Longrightarrow\quad a<\dfrac{a+b}{2}<b")],
    pasos=[
        r"Escribe los extremos de forma comparable.",
        r"Calcula un promedio o busca un decimal o raíz intermedios.",
        r"Comprueba que el número encontrado esté entre ambos.",
    ],
    ejemplos=[
        dict(enunciado=r"Encuentra un racional entre $\dfrac{1}{3}$ y $\dfrac{1}{2}$.",
             pasos=[r"Promedio: $\dfrac12\left(\dfrac26+\dfrac36\right)=\dfrac12\cdot\dfrac56$."],
             resultado=r"$\ro{\dfrac{5}{12}}$"),
        dict(enunciado=r"Encuentra un irracional entre $1{,}4$ y $1{,}5$.",
             pasos=[r"$1{,}4^2=1{,}96$ y $1{,}5^2=2{,}25$.", r"$2$ está entre ambos y no es cuadrado perfecto."],
             resultado=r"$\ro{\sqrt{2}}\approx1{,}414$"),
        dict(enunciado=r"Encuentra un racional entre $\sqrt2$ y $\sqrt3$.",
             pasos=[r"$1{,}5^2=2{,}25$, que está entre $2$ y $3$."],
             resultado=r"$\ro{1{,}5}$"),
    ],
    error_frecuente=r"Decir que entre dos números muy cercanos no hay ningún otro: siempre hay infinitos.",
    consejo=r"Elevar al cuadrado es la herramienta clave para trabajar con raíces.",
)

B["2M-NUM-REAL-11"] = dict(
    objetivo="Analizar si las operaciones entre racionales e irracionales dan resultados racionales o irracionales.",
    explicacion=[
        r"Los racionales son \textbf{cerrados} para la suma, la resta, la multiplicación y la división (salvo por $0$): "
        r"operando racionales se obtienen racionales.",
        r"Los irracionales \textbf{no} son cerrados: la suma o el producto de dos irracionales \textbf{puede} ser racional, "
        r"como $\sqrt2\cdot\sqrt2=2$ o $(1+\sqrt3)+(1-\sqrt3)=2$.",
        r"En cambio, la suma de un racional y un irracional siempre es irracional, y el producto de un racional distinto de "
        r"cero por un irracional también.",
    ],
    pasos=[
        r"Simplifica la operación lo más posible.",
        r"Revisa si quedan raíces no exactas.",
        r"Concluye si el resultado es racional o irracional.",
    ],
    ejemplos=[
        dict(enunciado=r"¿Es racional $\sqrt{2}\cdot\sqrt{2}$?",
             pasos=[r"$\sqrt2\cdot\sqrt2=\sqrt4=2$."],
             resultado=r"\ro{sí}: $2\in\mathbb{Q}$"),
        dict(enunciado=r"¿Es racional $(1+\sqrt3)+(1-\sqrt3)$?",
             pasos=[r"Las raíces se cancelan: $1+1=2$."],
             resultado=r"\ro{sí}: $2\in\mathbb{Q}$"),
        dict(enunciado=r"Clasifica $3+\sqrt{5}$ y $\dfrac{\sqrt{8}}{\sqrt{3}}$.",
             pasos=[r"Racional más irracional: irracional.", r"$\dfrac{\sqrt8}{\sqrt3}=\sqrt{\dfrac83}=\dfrac{2\sqrt6}{3}$: queda una raíz no exacta."],
             resultado=r"ambos son \ro{irracionales}"),
    ],
    error_frecuente=r"Asumir que operar dos irracionales siempre da un irracional.",
    consejo=r"Si las raíces se cancelan o se vuelven exactas, el resultado es racional.",
)

B["2M-NUM-REAL-12"] = dict(
    objetivo="Calcular con aproximaciones y estimar el error cometido.",
    explicacion=[
        r"Al reemplazar un irracional por una aproximación se comete un \textbf{error}. El \textbf{error absoluto} es la "
        r"diferencia, en valor absoluto, entre el valor exacto y el aproximado.",
        r"Cuando la aproximación se multiplica por un número, el error también se multiplica. Por eso, en cálculos con "
        r"números grandes conviene usar más decimales.",
    ],
    definiciones=[dict(titulo="Error absoluto", contenido=r"E_a=\left|\,\text{valor exacto}-\text{valor aproximado}\,\right|")],
    pasos=[
        r"Calcula con el valor más preciso disponible.",
        r"Calcula con la aproximación.",
        r"Resta y toma valor absoluto.",
    ],
    ejemplos=[
        dict(enunciado=r"¿Qué error se comete al usar $\pi\approx3{,}14$ en vez de $3{,}14159\ldots$?",
             pasos=[r"$3{,}14159-3{,}14=0{,}00159$."],
             resultado=r"$E_a\approx\ro{0{,}0016}$"),
        dict(enunciado=r"El perímetro de una circunferencia de radio $10$ cm es $20\pi$. ¿Qué error se comete si se usa $\pi\approx3$?",
             pasos=[r"$20\pi\approx62{,}83$ cm.", r"Con $\pi\approx3$: $60$ cm.", r"$62{,}83-60=2{,}83$."],
             resultado=r"error de \ro{$\approx2{,}83$ cm}"),
        dict(enunciado=r"Si $\sqrt2\approx1{,}4$ (error $\approx0{,}014$), ¿qué error se comete al calcular $100\sqrt2$?",
             pasos=[r"El error se multiplica por $100$."],
             resultado=r"$E_a\approx\ro{1{,}4}$"),
    ],
    error_frecuente=r"Pensar que un error pequeño en la aproximación siempre produce un error pequeño en el resultado.",
    consejo=r"Aproxima solo al final del cálculo, no en los pasos intermedios.",
)

B["2M-NUM-REAL-13"] = dict(
    objetivo="Resolver problemas que involucran números reales.",
    explicacion=[
        r"Aplica los cuatro pasos: \textbf{1)} identificar qué se pregunta, \textbf{2)} reconocer los datos útiles, "
        r"\textbf{3)} plantear una estrategia y llevarla a cabo, \textbf{4)} comprobar la solución.",
        r"En geometría aparecen irracionales con frecuencia: diagonales de cuadrados, hipotenusas, perímetros de "
        r"circunferencias. Conviene dar primero el valor exacto y después una aproximación.",
    ],
    pasos=[
        r"Plantea la medida pedida con una expresión exacta.",
        r"Simplifica y decide si es racional o irracional.",
        r"Aproxima si se pide y responde con unidades.",
    ],
    ejemplos=[
        dict(enunciado=r"Un cuadrado tiene lado $1$ m. ¿Su diagonal es un número racional?",
             pasos=[r"$d=\sqrt{1^2+1^2}=\sqrt2$.", r"$\sqrt2$ es irracional."],
             resultado=r"\ro{no}: mide $\sqrt2\approx1{,}41$ m"),
        dict(enunciado=r"Un triángulo rectángulo tiene catetos de $1$ cm y $3$ cm. ¿Su hipotenusa es racional o irracional?",
             pasos=[r"$\sqrt{1+9}=\sqrt{10}$.", r"$10$ no es cuadrado perfecto."],
             resultado=r"\ro{irracional}: $\sqrt{10}\approx3{,}16$ cm"),
        dict(enunciado=r"Un círculo tiene área $25\pi$ cm$^2$. ¿Su radio es racional?",
             pasos=[r"$\pi r^2=25\pi\Rightarrow r^2=25\Rightarrow r=5$."],
             resultado=r"\ro{sí}: $r=5$ cm"),
    ],
    error_frecuente=r"Aproximar demasiado pronto y perder el valor exacto.",
    consejo=r"Responde con el valor exacto y, entre paréntesis, su aproximación.",
)
