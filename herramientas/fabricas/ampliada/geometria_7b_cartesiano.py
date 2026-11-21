"""Teoría ampliada 7B-GEO-CART (Plano cartesiano)."""

CONTENIDO = "7B-GEO-CART"
CARPETA = "contenido/geometria/7B/cart"

B = {}

B["7B-GEO-CART-01"] = dict(
    objetivo="Comprender qué es un par ordenado y usar la igualdad de pares para encontrar valores desconocidos.",
    explicacion=[
        r"Un \textbf{par ordenado} $(a,b)$ es una pareja de números en la que \textbf{importa el orden}: $a$ es la "
        r"\textbf{primera componente} y $b$ la \textbf{segunda}. Por eso, en general, $(a,b)\neq(b,a)$: $(2,5)$ y $(5,2)$ "
        r"representan cosas distintas, como «fila $2$, asiento $5$» y «fila $5$, asiento $2$».",
        r"Dos pares ordenados son \textbf{iguales} solo si sus primeras componentes son iguales \textbf{y} sus segundas "
        r"componentes también. Esto permite plantear dos ecuaciones a partir de una igualdad de pares.",
    ],
    definiciones=[dict(titulo="Igualdad de pares", contenido=r"(a,b)=(c,d)\ \Leftrightarrow\ a=c\ \text{y}\ b=d")],
    pasos=[
        r"Iguala las primeras componentes entre sí.",
        r"Iguala las segundas componentes entre sí.",
        r"Resuelve cada ecuación y comprueba reemplazando.",
    ],
    ejemplos=[
        dict(enunciado=r"Encuentra $x$ e $y$ si $(2x-1,\ 5)=(7,\ y+3)$.",
             pasos=[r"Primeras componentes: $2x-1=7\Rightarrow2x=8\Rightarrow x=4$.",
                    r"Segundas componentes: $5=y+3\Rightarrow y=2$.",
                    r"Comprobación: $(2\cdot4-1,\ 5)=(7,\ 5)$ y $(7,\ 2+3)=(7,\ 5)$ \checkmark"],
             resultado=r"$x=\ro{4}$ e $y=\ro{2}$"),
        dict(enunciado=r"¿Es $(2,5)=(5,2)$? Justifica.",
             pasos=[r"Primeras componentes: $2\neq5$.", r"Basta que una componente sea distinta."],
             resultado=r"\ro{no}, el orden importa"),
        dict(enunciado=r"¿Para qué valor de $a$ se cumple $(a+3,\ 2a)=(5,\ 4)$?",
             pasos=[r"Primeras: $a+3=5\Rightarrow a=2$.", r"Segundas: $2a=4\Rightarrow a=2$.",
                    r"Ambas condiciones dan el mismo valor, así que la igualdad es posible."],
             resultado=r"$a=\ro{2}$"),
    ],
    error_frecuente=r"Igualar la primera componente de un par con la segunda del otro. Se comparan siempre las "
                    r"componentes que ocupan la misma posición.",
    consejo=r"Si las dos condiciones dan valores distintos para la misma letra, los pares no pueden ser iguales.",
)

B["7B-GEO-CART-02"] = dict(
    objetivo="Ubicar puntos en el plano cartesiano e identificar el cuadrante o eje en que se encuentran.",
    explicacion=[
        r"El \textbf{plano cartesiano} está formado por dos rectas numéricas perpendiculares: el \textbf{eje $X$} o eje de "
        r"las abscisas (horizontal) y el \textbf{eje $Y$} o eje de las ordenadas (vertical). Se cortan en el "
        r"\textbf{origen} $O(0,0)$.",
        r"Cada punto se ubica con un par ordenado $(x,y)$: la \textbf{abscisa} $x$ indica cuánto se avanza en horizontal "
        r"desde el origen (derecha si es positiva, izquierda si es negativa) y la \textbf{ordenada} $y$ cuánto se avanza en "
        r"vertical (arriba si es positiva, abajo si es negativa).",
        r"Los ejes dividen el plano en cuatro \textbf{cuadrantes}, numerados en sentido antihorario desde arriba a la "
        r"derecha. Los puntos con alguna coordenada igual a $0$ están \textbf{sobre un eje} y no pertenecen a ningún cuadrante.",
    ],
    definiciones=[dict(titulo="Signos por cuadrante",
                       contenido=r"\text{I}:(+,+)\quad\text{II}:(-,+)\quad\text{III}:(-,-)\quad\text{IV}:(+,-)")],
    pasos=[
        r"Desde el origen, avanza horizontalmente según $x$.",
        r"Desde ahí, avanza verticalmente según $y$ y marca el punto.",
        r"Determina el cuadrante por los signos (o el eje, si una coordenada es $0$).",
    ],
    ejemplos=[
        dict(enunciado=r"Ubica $P(-3,2)$ e indica su cuadrante.",
             pasos=[r"$x=-3$: $3$ unidades a la izquierda.", r"$y=2$: $2$ unidades hacia arriba.",
                    r"Signos $(-,+)$."],
             resultado=r"cuadrante \ro{II}"),
        dict(enunciado=r"¿Dónde se ubica $R(0,-6)$?",
             pasos=[r"$x=0$: no se avanza en horizontal.", r"$y=-6$: $6$ unidades hacia abajo."],
             resultado=r"sobre el \ro{eje $Y$} (parte negativa)"),
        dict(enunciado=r"Un punto tiene abscisa positiva y ordenada negativa. ¿En qué cuadrante está? Da un ejemplo.",
             pasos=[r"Signos $(+,-)$: a la derecha y hacia abajo."],
             resultado=r"cuadrante \ro{IV}; por ejemplo, $(4,-1)$"),
    ],
    error_frecuente=r"Ubicar primero la ordenada: $(-3,2)$ no es «$3$ arriba y $2$ a la izquierda». La primera coordenada "
                    r"siempre es horizontal.",
    consejo=r"Recuerda «primero caminas ($x$) y después subes o bajas ($y$)».",
)

B["7B-GEO-CART-03"] = dict(
    objetivo="Encontrar el simétrico de un punto respecto de los ejes y del origen.",
    explicacion=[
        r"Reflejar un punto respecto de una recta es como mirarlo en un espejo: el punto reflejado queda a la misma "
        r"distancia del eje, pero al otro lado.",
        r"Al reflejar respecto del \textbf{eje $X$}, el punto pasa de arriba a abajo (o viceversa): cambia el signo de "
        r"la \textbf{ordenada} y la abscisa se mantiene. Al reflejar respecto del \textbf{eje $Y$}, cambia el signo de la "
        r"\textbf{abscisa}.",
        r"La simetría respecto del \textbf{origen} equivale a reflejar en ambos ejes: cambian \textbf{los dos signos}.",
    ],
    definiciones=[dict(titulo="Simétricos de $P(x,y)$",
                       contenido=r"\text{eje }X:\ (x,-y)\qquad\text{eje }Y:\ (-x,y)\qquad\text{origen}:\ (-x,-y)")],
    pasos=[
        r"Identifica respecto de qué se refleja: eje $X$, eje $Y$ u origen.",
        r"Cambia el signo de la coordenada que corresponde (o de ambas).",
        r"Comprueba en el plano que ambos puntos están a la misma distancia del eje o del origen.",
    ],
    ejemplos=[
        dict(enunciado=r"Encuentra los simétricos de $P(3,2)$ respecto del eje $X$, del eje $Y$ y del origen.",
             pasos=[r"Eje $X$: cambia $y$, da $(3,-2)$.", r"Eje $Y$: cambia $x$, da $(-3,2)$.",
                    r"Origen: cambian ambas, da $(-3,-2)$."],
             resultado=r"\ro{$(3,-2)$}, \ro{$(-3,2)$} y \ro{$(-3,-2)$}"),
        dict(enunciado=r"Encuentra el simétrico de $(-4,1)$ respecto del origen.",
             pasos=[r"Cambian ambos signos: $-4\to4$ y $1\to-1$."],
             resultado=r"\ro{$(4,-1)$}"),
        dict(enunciado=r"El simétrico de $A$ respecto del eje $Y$ es $A'(5,-3)$. ¿Cuáles son las coordenadas de $A$?",
             pasos=[r"La simetría respecto del eje $Y$ cambia el signo de $x$; aplicarla de nuevo devuelve el punto original.",
                    r"$A=(-5,-3)$."],
             resultado=r"$A\ro{(-5,-3)}$"),
    ],
    error_frecuente=r"Cambiar la coordenada equivocada: al reflejar en el eje $X$, la $x$ \textbf{no} cambia. El punto "
                    r"se mueve en vertical, así que cambia la $y$.",
    consejo=r"Dibuja el punto y el eje: verás de inmediato si el reflejo se mueve en horizontal o en vertical.",
)

B["7B-GEO-CART-04"] = dict(
    objetivo="Calcular las componentes de un vector y trasladar puntos según un vector.",
    explicacion=[
        r"Un \textbf{vector} $\overrightarrow{AB}$ representa un \textbf{desplazamiento} desde un punto $A$ (origen) hasta "
        r"un punto $B$ (extremo). Se dibuja como una flecha.",
        r"Sus \textbf{componentes} $(a,b)$ indican cuánto se avanza en horizontal y en vertical para ir de $A$ a $B$: se "
        r"calculan restando las coordenadas del extremo menos las del origen.",
        r"\textbf{Trasladar} un punto según un vector $(a,b)$ es moverlo $a$ unidades en horizontal y $b$ en vertical, es "
        r"decir, sumarle las componentes del vector. Una traslación mueve todos los puntos de una figura de la misma forma, "
        r"así que la figura no cambia de forma ni de tamaño.",
    ],
    definiciones=[dict(titulo="Vector y traslación",
                       contenido=r"\overrightarrow{AB}=(x_B-x_A,\ y_B-y_A)\qquad P(x,y)\to P'(x+a,\ y+b)")],
    pasos=[
        r"Para las componentes: resta extremo menos origen en cada coordenada.",
        r"Para trasladar: suma las componentes del vector a las coordenadas del punto.",
        r"Comprueba contando cuadritos en el plano.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula las componentes de $\overrightarrow{AB}$ si $A(1,1)$ y $B(5,4)$.",
             pasos=[r"Horizontal: $5-1=4$.", r"Vertical: $4-1=3$."],
             resultado=r"$\overrightarrow{AB}=\ro{(4,3)}$"),
        dict(enunciado=r"Traslada $P(3,-1)$ según el vector $(-4,2)$.",
             pasos=[r"$x$: $3+(-4)=-1$.", r"$y$: $-1+2=1$."],
             resultado=r"$P'\ro{(-1,1)}$"),
        dict(enunciado=r"Un punto $Q$ se trasladó según $(2,-5)$ y quedó en $Q'(0,3)$. ¿Dónde estaba $Q$?",
             pasos=[r"Hay que deshacer la traslación: restar las componentes.", r"$x$: $0-2=-2$; $y$: $3-(-5)=8$."],
             resultado=r"$Q\ro{(-2,8)}$"),
    ],
    error_frecuente=r"Restar origen menos extremo: con $A(1,1)$ y $B(5,4)$, $(1-5,\ 1-4)=(-4,-3)$ es el vector "
                    r"$\overrightarrow{BA}$, que apunta al revés.",
    consejo=r"Lee las componentes como instrucciones: $(-4,2)$ significa «$4$ a la izquierda y $2$ hacia arriba».",
)

B["7B-GEO-CART-05"] = dict(
    objetivo="Calcular distancias horizontales y verticales, perímetros y áreas de figuras en el plano cartesiano.",
    explicacion=[
        r"Si dos puntos tienen la \textbf{misma ordenada}, están en una línea horizontal y su distancia es la diferencia "
        r"entre sus abscisas (en valor absoluto). Si tienen la \textbf{misma abscisa}, están en una línea vertical y su "
        r"distancia es la diferencia entre sus ordenadas.",
        r"Con estas distancias se pueden calcular los lados de rectángulos, la base y la altura de triángulos, y con ellos "
        r"perímetros y áreas de figuras dibujadas en el plano.",
        r"Si un punto tiene coordenada negativa, la diferencia sigue funcionando: de $-2$ a $5$ hay $5-(-2)=7$ unidades.",
    ],
    definiciones=[dict(titulo="Distancias", contenido=r"d=|x_2-x_1|\ \text{(horizontal)}\qquad d=|y_2-y_1|\ \text{(vertical)}")],
    pasos=[
        r"Identifica qué puntos están en la misma horizontal o vertical.",
        r"Calcula las longitudes restando las coordenadas que cambian.",
        r"Usa esas longitudes en la fórmula de perímetro o área.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula la distancia entre $A(-2,4)$ y $B(5,4)$.",
             pasos=[r"Misma ordenada ($4$): la distancia es horizontal.", r"$d=5-(-2)=7$."],
             resultado=r"$d=\ro{7}$ unidades"),
        dict(enunciado=r"Calcula el área del triángulo de vértices $(1,1)$, $(7,1)$ y $(4,5)$.",
             pasos=[r"Base horizontal entre $(1,1)$ y $(7,1)$: $7-1=6$.",
                    r"Altura: distancia vertical desde $(4,5)$ hasta la recta $y=1$: $5-1=4$.",
                    r"$A=\dfrac{6\cdot4}{2}=12$."],
             resultado=r"$A=\ro{12}$ unidades cuadradas"),
        dict(enunciado=r"Calcula el perímetro del rectángulo de vértices $(-3,-1)$, $(5,-1)$, $(5,4)$ y $(-3,4)$.",
             pasos=[r"Base: $5-(-3)=8$. Altura: $4-(-1)=5$.", r"$P=2\cdot8+2\cdot5=26$."],
             resultado=r"$P=\ro{26}$ unidades"),
    ],
    error_frecuente=r"Sumar las coordenadas en vez de restarlas, o restar mal con negativos: de $-3$ a $5$ no hay $2$ "
                    r"unidades, sino $5-(-3)=8$.",
    consejo=r"Cuenta los cuadritos en el dibujo para comprobar la distancia que calculaste.",
)

B["7B-GEO-CART-06"] = dict(
    objetivo="Resolver problemas de ubicación y desplazamiento usando coordenadas y vectores.",
    explicacion=[
        r"En los problemas con mapas, robots o juegos como la batalla naval, cada \textbf{lugar} se representa con un punto "
        r"$(x,y)$ y cada \textbf{movimiento} con un vector $(a,b)$.",
        r"Si se aplican varios movimientos seguidos, el efecto total es la \textbf{suma de los vectores}: se suman todas las "
        r"componentes horizontales y todas las verticales. Esto permite saber dónde termina un recorrido sin dibujar cada paso.",
    ],
    definiciones=[dict(titulo="Modelo", contenido=r"\text{lugar}\to(x,y)\qquad\text{movimiento}\to(a,b)")],
    pasos=[
        r"Identifica el punto de partida y cada movimiento como vector.",
        r"Suma los vectores (o aplica uno a uno los movimientos).",
        r"Calcula la posición final o la medida pedida y responde.",
    ],
    ejemplos=[
        dict(enunciado=r"Un robot parte en $(1,2)$ y recibe las órdenes $(3,0)$, $(0,-4)$ y $(-2,1)$. ¿Dónde termina?",
             pasos=[r"Desplazamiento total: $(3+0-2,\ 0-4+1)=(1,-3)$.", r"Posición final: $(1+1,\ 2-3)=(2,-1)$."],
             resultado=r"termina en \ro{$(2,-1)$}"),
        dict(enunciado=r"Un terreno rectangular tiene esquinas opuestas en $(-3,-1)$ y $(5,4)$, con unidades en metros. "
                       r"¿Cuál es su área?",
             pasos=[r"Largo: $5-(-3)=8$ m. Ancho: $4-(-1)=5$ m.", r"$A=8\cdot5=40$."],
             resultado=r"\ro{$40$ m$^2$}"),
        dict(enunciado=r"En un mapa, la casa de Ana está en $(2,3)$ y el colegio en $(-4,7)$. ¿Qué vector describe el "
                       r"trayecto de la casa al colegio?",
             pasos=[r"Extremo menos origen: $(-4-2,\ 7-3)$."],
             resultado=r"\ro{$(-6,4)$}: $6$ cuadras al oeste y $4$ al norte"),
    ],
    error_frecuente=r"Aplicar los movimientos sobre el origen $(0,0)$ en vez de sobre el punto de partida.",
    consejo=r"Haz una tabla con la posición después de cada orden: así puedes revisar el recorrido paso a paso.",
)
