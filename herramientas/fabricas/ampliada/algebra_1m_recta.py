"""Teoría ampliada 1M-ALG-RECTA (Ecuación de la recta)."""

CONTENIDO = "1M-ALG-RECTA"
CARPETA = "contenido/algebra/1M/ecuacion_recta"

B = {}

B["1M-ALG-RECTA-01"] = dict(
    objetivo="Ubicar puntos en el plano cartesiano e identificar su cuadrante.",
    explicacion=[
        r"El \textbf{plano cartesiano} está formado por dos rectas numéricas perpendiculares: el eje $X$ (horizontal, de "
        r"las abscisas) y el eje $Y$ (vertical, de las ordenadas). Se cortan en el \textbf{origen} $O(0,0)$.",
        r"Cada punto se representa por un par ordenado $(x,y)$: la \textbf{abscisa} $x$ indica cuánto se avanza en horizontal "
        r"desde el origen (derecha si es positiva, izquierda si es negativa) y la \textbf{ordenada} $y$, cuánto en vertical.",
        r"Los ejes dividen el plano en cuatro \textbf{cuadrantes}, numerados en sentido antihorario: I $(+,+)$, II $(-,+)$, "
        r"III $(-,-)$ y IV $(+,-)$. Un punto con una coordenada igual a $0$ está sobre un eje y no pertenece a ningún cuadrante.",
    ],
    definiciones=[dict(titulo="Punto", contenido=r"P(x,y):\ x\ \text{abscisa},\ y\ \text{ordenada}\qquad\text{origen }O(0,0)")],
    pasos=[
        r"Desde el origen, avanza horizontalmente según $x$.",
        r"Luego avanza verticalmente según $y$.",
        r"Identifica el cuadrante por los signos (o el eje si una coordenada es $0$).",
    ],
    ejemplos=[
        dict(enunciado=r"Ubica $A(3,2)$ e indica su cuadrante.",
             pasos=[r"$3$ unidades a la derecha y $2$ hacia arriba.", r"Signos $(+,+)$."],
             resultado=r"cuadrante \ro{I}"),
        dict(enunciado=r"Ubica $B(-4,-1)$ y $C(0,-3)$.",
             pasos=[r"$B$: $4$ a la izquierda y $1$ hacia abajo; signos $(-,-)$.", r"$C$: abscisa $0$, no se mueve en horizontal."],
             resultado=r"$B$ en el cuadrante \ro{III}; $C$ \ro{sobre el eje $Y$}"),
        dict(enunciado=r"¿En qué cuadrante está un punto con abscisa positiva y ordenada negativa?",
             pasos=[r"Signos $(+,-)$: derecha y abajo."],
             resultado=r"cuadrante \ro{IV}"),
    ],
    error_frecuente=r"Invertir el orden del par: $(3,2)$ no es lo mismo que $(2,3)$. Primero va siempre la abscisa.",
    consejo=r"Recuerda: «primero camino (horizontal), después subo o bajo (vertical)».",
)

B["1M-ALG-RECTA-02"] = dict(
    objetivo="Calcular la distancia entre dos puntos del plano.",
    explicacion=[
        r"La distancia entre $A(x_1,y_1)$ y $B(x_2,y_2)$ se obtiene con el \textbf{teorema de Pitágoras}. Si se dibuja el "
        r"segmento $AB$ y se completa un triángulo rectángulo con lados horizontal y vertical, los catetos miden "
        r"$|x_2-x_1|$ y $|y_2-y_1|$ y la hipotenusa es la distancia buscada.",
        r"Como las diferencias se elevan al cuadrado, el orden de la resta no importa y el signo desaparece.",
    ],
    definiciones=[dict(titulo="Distancia entre dos puntos", contenido=r"d=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}")],
    pasos=[
        r"Calcula la diferencia de las abscisas y la de las ordenadas.",
        r"Eleva al cuadrado y suma.",
        r"Extrae la raíz cuadrada.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula la distancia entre $A(1,1)$ y $B(5,4)$.",
             pasos=[r"Diferencias: $5-1=4$ y $4-1=3$.", r"$d=\sqrt{16+9}=\sqrt{25}=5$."],
             resultado=r"$d=\ro{5}$"),
        dict(enunciado=r"Calcula la distancia entre $A(-2,3)$ y $B(4,-5)$.",
             pasos=[r"Diferencias: $4-(-2)=6$ y $-5-3=-8$.", r"$d=\sqrt{36+64}=\sqrt{100}=10$."],
             resultado=r"$d=\ro{10}$"),
        dict(enunciado=r"Verifica que el triángulo de vértices $P(0,0)$, $Q(4,0)$ y $R(2,3)$ es isósceles.",
             pasos=[r"$\overline{PR}=\sqrt{4+9}=\sqrt{13}$.", r"$\overline{QR}=\sqrt{4+9}=\sqrt{13}$.", r"$\overline{PQ}=4$."],
             resultado=r"\ro{sí}: dos lados miden $\sqrt{13}$"),
    ],
    error_frecuente=r"Restar mal con negativos: entre $-2$ y $4$ hay $6$ unidades, no $2$.",
    consejo=r"Haz un dibujo del triángulo rectángulo: los catetos se cuentan directamente en la cuadrícula.",
)

B["1M-ALG-RECTA-03"] = dict(
    objetivo="Calcular e interpretar la pendiente de una recta.",
    explicacion=[
        r"La \textbf{pendiente} $m$ mide la inclinación de una recta: cuánto cambia $y$ por cada unidad que aumenta $x$. Con "
        r"dos puntos de la recta se calcula como el cociente entre la variación vertical y la horizontal.",
        r"Si $m>0$, la recta sube de izquierda a derecha; si $m<0$, baja; si $m=0$, es horizontal. Una recta vertical no tiene "
        r"pendiente definida, porque la variación de $x$ es $0$.",
        r"Geométricamente, la pendiente es la tangente del ángulo que forma la recta con el eje $X$.",
    ],
    definiciones=[dict(titulo="Pendiente", contenido=r"m=\dfrac{y_2-y_1}{x_2-x_1},\quad x_2\ne x_1")],
    pasos=[
        r"Elige cuál es el primer punto y cuál el segundo.",
        r"Resta las ordenadas y las abscisas en el mismo orden.",
        r"Divide e interpreta el signo.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula la pendiente de la recta que pasa por $(0,0)$ y $(4,3)$.",
             pasos=[r"$m=\dfrac{3-0}{4-0}=\dfrac34$.", r"Por cada $4$ unidades a la derecha, sube $3$."],
             resultado=r"$m=\ro{\dfrac{3}{4}}$"),
        dict(enunciado=r"Calcula la pendiente de la recta que pasa por $(1,5)$ y $(3,1)$.",
             pasos=[r"$m=\dfrac{1-5}{3-1}=\dfrac{-4}{2}=-2$."],
             resultado=r"$m=\ro{-2}$: la recta es decreciente"),
        dict(enunciado=r"¿Están alineados $A(0,1)$, $B(2,5)$ y $C(4,9)$?",
             pasos=[r"$m_{AB}=\dfrac{4}{2}=2$ y $m_{BC}=\dfrac{4}{2}=2$.", r"Igual pendiente y un punto en común."],
             resultado=r"\ro{sí}"),
    ],
    error_frecuente=r"Restar en distinto orden arriba y abajo, lo que cambia el signo de la pendiente.",
    consejo=r"Pendiente $=\dfrac{\text{lo que sube}}{\text{lo que avanza}}$.",
)

B["1M-ALG-RECTA-04"] = dict(
    objetivo="Interpretar la ecuación de la recta en forma explícita.",
    explicacion=[
        r"La \textbf{forma explícita} de la ecuación de una recta es $y=mx+b$, con $y$ despejada.",
        r"El coeficiente $m$ es la \textbf{pendiente} y el término libre $b$ es la \textbf{ordenada al origen} (o coeficiente "
        r"de posición): el valor de $y$ cuando $x=0$, es decir, el punto $(0,b)$ donde la recta corta al eje $Y$.",
        r"Para saber si un punto pertenece a la recta, se reemplazan sus coordenadas: si se cumple la igualdad, el punto está "
        r"en la recta.",
    ],
    definiciones=[dict(titulo="Forma explícita", contenido=r"y=mx+b")],
    pasos=[
        r"Despeja $y$ si es necesario.",
        r"Lee $m$ (coeficiente de $x$) y $b$ (término libre).",
        r"Interpreta: inclinación y corte con el eje $Y$.",
    ],
    ejemplos=[
        dict(enunciado=r"Identifica pendiente y ordenada al origen de $y=2x+3$.",
             pasos=[r"$m=2$: sube $2$ por cada unidad en $x$.", r"$b=3$: corta al eje $Y$ en $(0,3)$."],
             resultado=r"$m=\ro{2}$ y corte en $\ro{(0,3)}$"),
        dict(enunciado=r"Identifica pendiente y ordenada al origen de $y=-\dfrac{1}{2}x-4$.",
             pasos=[r"$m=-\dfrac12$: baja $1$ cada $2$ unidades en $x$.", r"$b=-4$."],
             resultado=r"$m=\ro{-\dfrac{1}{2}}$ y corte en $\ro{(0,-4)}$"),
        dict(enunciado=r"¿Pertenece el punto $(2,7)$ a la recta $y=2x+3$?",
             pasos=[r"$2\cdot2+3=7$: se cumple."],
             resultado=r"\ro{sí}"),
    ],
    error_frecuente=r"Leer $m$ y $b$ sin tener $y$ despejada: en $2y=4x+6$, la pendiente es $2$, no $4$.",
    consejo=r"Antes de leer $m$ y $b$, asegúrate de que $y$ esté sola y con coeficiente $1$.",
)

B["1M-ALG-RECTA-05"] = dict(
    objetivo="Determinar la ecuación de una recta conociendo un punto y su pendiente.",
    explicacion=[
        r"Si se conoce un punto $(x_1,y_1)$ de la recta y su pendiente $m$, la ecuación se obtiene con la forma "
        r"\textbf{punto-pendiente}: $y-y_1=m(x-x_1)$.",
        r"Esta fórmula viene de la definición de pendiente: para cualquier punto $(x,y)$ de la recta, "
        r"$\dfrac{y-y_1}{x-x_1}=m$.",
        r"Después se distribuye y se despeja $y$ para llegar a la forma explícita.",
    ],
    definiciones=[dict(titulo="Punto-pendiente", contenido=r"y-y_1=m(x-x_1)")],
    pasos=[
        r"Reemplaza $x_1$, $y_1$ y $m$ en la fórmula.",
        r"Distribuye $m$.",
        r"Despeja $y$ y comprueba con el punto dado.",
    ],
    ejemplos=[
        dict(enunciado=r"Encuentra la ecuación de la recta que pasa por $P(1,4)$ con pendiente $m=-3$.",
             pasos=[r"$y-4=-3(x-1)$.", r"$y-4=-3x+3\Rightarrow y=-3x+7$.", r"Comprobación: $-3+7=4$ \checkmark"],
             resultado=r"$\ro{y=-3x+7}$"),
        dict(enunciado=r"Encuentra la ecuación de la recta que pasa por $P(-2,1)$ con pendiente $m=\dfrac{1}{2}$.",
             pasos=[r"$y-1=\dfrac12(x-(-2))=\dfrac12(x+2)$.", r"$y=\dfrac12x+1+1$."],
             resultado=r"$\ro{y=\dfrac{1}{2}x+2}$"),
        dict(enunciado=r"Encuentra la recta paralela a $y=4x-1$ que pasa por $(0,5)$.",
             pasos=[r"Rectas paralelas tienen igual pendiente: $m=4$.", r"El punto $(0,5)$ da $b=5$."],
             resultado=r"$\ro{y=4x+5}$"),
    ],
    error_frecuente=r"Equivocarse con el signo de $x_1$ negativo: $x-(-2)=x+2$.",
    consejo=r"Comprueba siempre reemplazando el punto dado en la ecuación final.",
)

B["1M-ALG-RECTA-06"] = dict(
    objetivo="Determinar la ecuación de la recta que pasa por dos puntos.",
    explicacion=[
        r"Dos puntos distintos determinan una única recta. Para encontrar su ecuación, primero se calcula la "
        r"\textbf{pendiente} con ambos puntos y luego se usa la forma punto-pendiente con \textbf{cualquiera} de ellos.",
        r"El resultado es el mismo con cualquiera de los dos puntos; el otro sirve para comprobar.",
    ],
    definiciones=[dict(titulo="Recta por dos puntos", contenido=r"y-y_1=\dfrac{y_2-y_1}{x_2-x_1}\,(x-x_1)")],
    pasos=[
        r"Calcula la pendiente.",
        r"Usa la forma punto-pendiente con uno de los puntos.",
        r"Despeja $y$ y comprueba con el otro punto.",
    ],
    ejemplos=[
        dict(enunciado=r"Encuentra la ecuación de la recta que pasa por $A(1,2)$ y $B(3,6)$.",
             pasos=[r"$m=\dfrac{6-2}{3-1}=2$.", r"$y-2=2(x-1)\Rightarrow y=2x$.", r"Comprobación con $B$: $2\cdot3=6$ \checkmark"],
             resultado=r"$\ro{y=2x}$"),
        dict(enunciado=r"Encuentra la ecuación de la recta que pasa por $A(-1,5)$ y $B(2,-1)$.",
             pasos=[r"$m=\dfrac{-1-5}{2-(-1)}=\dfrac{-6}{3}=-2$.", r"$y-5=-2(x+1)\Rightarrow y=-2x+3$.",
                    r"Comprobación con $B$: $-4+3=-1$ \checkmark"],
             resultado=r"$\ro{y=-2x+3}$"),
        dict(enunciado=r"Un taxi cobra $\$\,2{.}300$ por $3$ km y $\$\,3{.}300$ por $5$ km. Si el cobro es lineal, escribe "
                       r"la ecuación del costo $y$ según los km $x$.",
             pasos=[r"$m=\dfrac{3{.}300-2{.}300}{5-3}=500$.", r"$y-2{.}300=500(x-3)\Rightarrow y=500x+800$."],
             resultado=r"$\ro{y=500x+800}$"),
    ],
    error_frecuente=r"Usar la pendiente correcta pero reemplazar mal el punto en la forma punto-pendiente.",
    consejo=r"El punto que no usaste es tu comprobación gratuita.",
)

B["1M-ALG-RECTA-07"] = dict(
    objetivo="Transformar la ecuación de una recta entre la forma general y la explícita.",
    explicacion=[
        r"La \textbf{forma general} de la ecuación de una recta es $Ax+By+C=0$, con $A$ y $B$ no ambos nulos. Es útil porque "
        r"incluye también las rectas verticales ($B=0$) y usa coeficientes enteros.",
        r"Para pasar a la forma explícita se despeja $y$: se obtiene $m=-\dfrac{A}{B}$ y $b=-\dfrac{C}{B}$.",
        r"Para pasar de explícita a general, se lleva todo a un lado y, si hay fracciones, se multiplica por el denominador.",
    ],
    definiciones=[dict(titulo="Forma general", contenido=r"Ax+By+C=0\qquad m=-\dfrac{A}{B},\quad b=-\dfrac{C}{B}")],
    pasos=[
        r"Deja el término con $y$ solo en un lado.",
        r"Divide por el coeficiente de $y$.",
        r"Lee $m$ y $b$.",
    ],
    ejemplos=[
        dict(enunciado=r"Escribe en forma explícita $3x-2y+6=0$.",
             pasos=[r"$-2y=-3x-6$.", r"Dividiendo por $-2$: $y=\dfrac32x+3$."],
             resultado=r"$\ro{y=\dfrac{3}{2}x+3}$"),
        dict(enunciado=r"Escribe en forma explícita $4x+2y-8=0$ e indica $m$ y $b$.",
             pasos=[r"$2y=-4x+8$.", r"$y=-2x+4$."],
             resultado=r"$\ro{y=-2x+4}$: $m=-2$ y $b=4$"),
        dict(enunciado=r"Escribe en forma general $y=\dfrac{2}{3}x-1$.",
             pasos=[r"Multiplicando por $3$: $3y=2x-3$.", r"$2x-3y-3=0$."],
             resultado=r"$\ro{2x-3y-3=0}$"),
    ],
    error_frecuente=r"Olvidar dividir todos los términos por el coeficiente de $y$: de $2y=-4x+8$ no sale $y=-4x+8$.",
    consejo=r"Usa $m=-\dfrac AB$ para comprobar la pendiente rápidamente.",
)

B["1M-ALG-RECTA-08"] = dict(
    objetivo="Reconocer rectas horizontales y verticales y escribir sus ecuaciones.",
    explicacion=[
        r"Una recta \textbf{horizontal} tiene todos sus puntos a la misma altura: su ordenada es siempre la misma, $c$. Su "
        r"ecuación es $y=c$ y su pendiente es $0$.",
        r"Una recta \textbf{vertical} tiene todos sus puntos con la misma abscisa $a$. Su ecuación es $x=a$. Su pendiente no "
        r"está definida, porque al calcularla habría que dividir por $0$.",
        r"Los ejes coordenados son casos particulares: el eje $X$ es $y=0$ y el eje $Y$ es $x=0$.",
    ],
    definiciones=[dict(titulo="Casos especiales", contenido=r"\text{horizontal: }y=c\ \ (m=0)\qquad\text{vertical: }x=a\ \ (m\ \text{no definida})")],
    pasos=[
        r"Mira qué coordenada se mantiene igual en todos los puntos.",
        r"Si es la $y$, la recta es horizontal: $y=c$.",
        r"Si es la $x$, es vertical: $x=a$.",
    ],
    ejemplos=[
        dict(enunciado=r"Describe la recta $y=5$.",
             pasos=[r"Todos sus puntos tienen ordenada $5$: $(0,5)$, $(3,5)$, $(-2,5)$, …"],
             resultado=r"\ro{horizontal}, a $5$ unidades sobre el eje $X$, con $m=0$"),
        dict(enunciado=r"Describe la recta $x=-2$.",
             pasos=[r"Todos sus puntos tienen abscisa $-2$."],
             resultado=r"\ro{vertical}, $2$ unidades a la izquierda del eje $Y$"),
        dict(enunciado=r"Escribe la ecuación de la recta que pasa por $(3,1)$ y $(3,-4)$.",
             pasos=[r"Ambos tienen abscisa $3$.", r"La pendiente daría $\dfrac{-5}{0}$: no está definida."],
             resultado=r"$\ro{x=3}$"),
    ],
    error_frecuente=r"Confundir $y=5$ con una recta vertical. La ecuación dice que la \textbf{altura} es fija: es horizontal.",
    consejo=r"$y=$ número: horizontal. $x=$ número: vertical.",
)

B["1M-ALG-RECTA-09"] = dict(
    objetivo="Graficar rectas a partir de su ecuación.",
    explicacion=[
        r"Para graficar una recta bastan \textbf{dos puntos}. Un método rápido es partir de la ordenada al origen $(0,b)$ y "
        r"usar la pendiente para encontrar el segundo punto.",
        r"Si $m=\dfrac pq$, desde $(0,b)$ se avanzan $q$ unidades a la derecha y $p$ unidades hacia arriba (o hacia abajo si "
        r"$p$ es negativo). Si $m$ es entero, se piensa como $\dfrac m1$.",
        r"Otro método es calcular las intersecciones con ambos ejes. Conviene marcar un tercer punto para verificar.",
    ],
    definiciones=[dict(titulo="Uso de la pendiente", contenido=r"m=\dfrac{p}{q}:\ \text{desde }(0,b)\text{ avanza }q\text{ en }x\text{ y }p\text{ en }y")],
    pasos=[
        r"Marca el punto $(0,b)$.",
        r"Desde él, avanza según la pendiente y marca el segundo punto.",
        r"Traza la recta que pasa por ambos y verifica con un tercer punto.",
    ],
    ejemplos=[
        dict(enunciado=r"Encuentra dos puntos para graficar $y=2x+1$.",
             pasos=[r"Ordenada al origen: $(0,1)$.", r"$m=\dfrac21$: avanzar $1$ a la derecha y subir $2$."],
             resultado=r"$(0,1)$ y $\ro{(1,3)}$"),
        dict(enunciado=r"Encuentra dos puntos para graficar $y=-\dfrac{2}{3}x+2$.",
             pasos=[r"Desde $(0,2)$, avanzar $3$ a la derecha y bajar $2$."],
             resultado=r"$(0,2)$ y $\ro{(3,0)}$"),
        dict(enunciado=r"Calcula las intersecciones con los ejes de $2x+5y=10$.",
             pasos=[r"Con $x=0$: $5y=10\Rightarrow y=2$.", r"Con $y=0$: $2x=10\Rightarrow x=5$."],
             resultado=r"$\ro{(0,2)}$ y $\ro{(5,0)}$"),
    ],
    error_frecuente=r"Avanzar $p$ en $x$ y $q$ en $y$: el numerador de la pendiente es el movimiento vertical.",
    consejo=r"Verifica con un tercer punto: si no queda alineado, hay un error.",
)
