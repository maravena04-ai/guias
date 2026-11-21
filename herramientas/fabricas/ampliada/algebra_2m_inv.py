"""Teoría ampliada 2M-ALG-INV (Función inversa)."""

CONTENIDO = "2M-ALG-INV"
CARPETA = "contenido/algebra/2M/funcion_inversa"

B = {}

B["2M-ALG-INV-01"] = dict(
    objetivo="Comprender la función inversa como el proceso que deshace lo que hace una función.",
    explicacion=[
        r"Una función se puede imaginar como una \textbf{máquina}: a cada número que entra le asigna un único número que sale.",
        r"La \textbf{función inversa} $f^{-1}$ es la máquina que hace el camino de vuelta: recibe la salida de $f$ y devuelve "
        r"la entrada original.",
        r"Para construirla se deshacen las operaciones de $f$ en \textbf{orden inverso}, usando la operación contraria: si "
        r"$f$ multiplica por $2$ y luego suma $3$, $f^{-1}$ primero resta $3$ y luego divide por $2$.",
    ],
    definiciones=[dict(titulo="Idea de inversa", contenido=r"x\ \overset{f}{\rightarrow}\ y\qquad y\ \overset{f^{-1}}{\rightarrow}\ x")],
    pasos=[
        r"Escribe las operaciones de $f$ en orden.",
        r"Invierte el orden.",
        r"Reemplaza cada operación por su contraria.",
    ],
    ejemplos=[
        dict(enunciado=r"$f$ multiplica por $2$ y suma $3$. Describe $f^{-1}$ y aplícala a $13$.",
             pasos=[r"$f^{-1}$: resta $3$ y divide por $2$.", r"$(13-3):2=5$; y en efecto $f(5)=13$."],
             resultado=r"$f^{-1}(13)=\ro{5}$"),
        dict(enunciado=r"$f$ suma $4$ y divide por $3$. Describe $f^{-1}$.",
             pasos=[r"Orden inverso con operaciones contrarias."],
             resultado=r"\ro{multiplica por $3$ y resta $4$}"),
        dict(enunciado=r"$f$ eleva al cubo y resta $1$. ¿Cuánto vale $f^{-1}(7)$?",
             pasos=[r"$f^{-1}$: suma $1$ y saca raíz cúbica.", r"$\sqrt[3]{7+1}=2$."],
             resultado=r"$\ro{2}$"),
    ],
    error_frecuente=r"Deshacer las operaciones en el mismo orden: primero se deshace la última.",
    consejo=r"Piensa en ponerte y quitarte calcetines y zapatos: lo último que se pone es lo primero que se saca.",
)

B["2M-ALG-INV-08"] = dict(
    objetivo="Calcular imágenes y preimágenes, y relacionarlas con la función inversa.",
    explicacion=[
        r"Evaluar una función es reemplazar $x$ por un número: el resultado es la \textbf{imagen} de ese número.",
        r"Buscar la \textbf{preimagen} de $k$ es el camino contrario: encontrar el $x$ que cumple $f(x)=k$. Se resuelve una "
        r"ecuación.",
        r"Calcular preimágenes es justamente lo que hace la función inversa: la preimagen de $k$ es $f^{-1}(k)$.",
    ],
    definiciones=[dict(titulo="Imagen y preimagen", contenido=r"f(a)=b\qquad b\ \text{es la imagen de}\ a\qquad a\ \text{es la preimagen de}\ b")],
    pasos=[
        r"Para la imagen, reemplaza y calcula.",
        r"Para la preimagen, plantea $f(x)=k$ y despeja.",
        r"Comprueba evaluando.",
    ],
    ejemplos=[
        dict(enunciado=r"Si $f(x)=3x-7$, calcula la imagen de $2$.",
             pasos=[r"$f(2)=6-7$."],
             resultado=r"$\ro{-1}$"),
        dict(enunciado=r"Si $g(x)=3x-5$, calcula la preimagen de $7$.",
             pasos=[r"$3x-5=7\Rightarrow x=4$.", r"Comprobación: $g(4)=7$ \checkmark"],
             resultado=r"$\ro{4}$"),
        dict(enunciado=r"Si $h(x)=\dfrac{x+1}{2}$, ¿cuánto vale $h^{-1}(5)$?",
             pasos=[r"Es la preimagen de $5$: $\dfrac{x+1}{2}=5\Rightarrow x=9$."],
             resultado=r"$\ro{9}$"),
    ],
    error_frecuente=r"Evaluar cuando se pide la preimagen.",
    consejo=r"Imagen: dato en $x$. Preimagen: dato en $y$.",
)

B["2M-ALG-INV-02"] = dict(
    objetivo="Obtener la inversa de una función dada por tablas o pares ordenados.",
    explicacion=[
        r"Si $f$ transforma $a$ en $b$, la inversa transforma $b$ en $a$. Por eso, para obtener la inversa de una función dada "
        r"por pares ordenados o por una tabla, basta \textbf{intercambiar} las coordenadas de cada par.",
        r"El dominio de $f$ pasa a ser el recorrido de $f^{-1}$, y el recorrido de $f$ pasa a ser el dominio de $f^{-1}$.",
        r"Para que la inversa sea función, $f$ no puede repetir salidas: si dos entradas tuvieran la misma imagen, la inversa "
        r"no sabría a cuál volver.",
    ],
    definiciones=[dict(titulo="Pares de la inversa", contenido=r"f(a)=b\quad\Longleftrightarrow\quad f^{-1}(b)=a")],
    pasos=[
        r"Escribe los pares de $f$.",
        r"Intercambia las coordenadas.",
        r"Verifica que no se repitan primeras coordenadas.",
    ],
    ejemplos=[
        dict(enunciado=r"Escribe la inversa de $f=\{(1,3),(2,5),(3,7)\}$.",
             pasos=[r"Se intercambian las coordenadas."],
             resultado=r"$f^{-1}=\ro{\{(3,1),(5,2),(7,3)\}}$"),
        dict(enunciado=r"Si $f(4)=-1$, ¿cuánto vale $f^{-1}(-1)$?",
             pasos=[r"El par $(4,-1)$ de $f$ se convierte en $(-1,4)$."],
             resultado=r"$f^{-1}(-1)=\ro{4}$"),
        dict(enunciado=r"¿Tiene inversa (que sea función) $g=\{(1,2),(3,2),(5,6)\}$?",
             pasos=[r"Al intercambiar: $(2,1)$ y $(2,3)$: el $2$ tendría dos imágenes."],
             resultado=r"\ro{no}"),
    ],
    error_frecuente=r"Pensar que $f^{-1}(x)=\dfrac{1}{f(x)}$: el exponente $-1$ aquí indica inversa, no recíproco.",
    consejo=r"Una tabla de $f$ leída de abajo hacia arriba es la tabla de $f^{-1}$.",
)

B["2M-ALG-INV-03"] = dict(
    objetivo="Relacionar el gráfico de una función con el de su inversa.",
    explicacion=[
        r"Como la inversa intercambia $x$ con $y$, cada punto $(a,b)$ del gráfico de $f$ se convierte en el punto $(b,a)$ del "
        r"gráfico de $f^{-1}$.",
        r"Geométricamente, intercambiar coordenadas es \textbf{reflejar} respecto de la recta $y=x$. Por eso el gráfico de "
        r"$f^{-1}$ es la reflexión del gráfico de $f$ en esa recta.",
        r"Si $f$ es una recta de pendiente $m$, su inversa es una recta de pendiente $\dfrac1m$.",
    ],
    definiciones=[dict(titulo="Gráfico de la inversa", contenido=r"(a,b)\in f\quad\Longleftrightarrow\quad(b,a)\in f^{-1}")],
    pasos=[
        r"Elige algunos puntos del gráfico de $f$.",
        r"Intercambia sus coordenadas.",
        r"Une los nuevos puntos: es el gráfico de $f^{-1}$.",
    ],
    ejemplos=[
        dict(enunciado=r"$f(x)=2x+1$ pasa por $(0,1)$ y $(1,3)$. ¿Por qué puntos pasa $f^{-1}$?",
             pasos=[r"Se intercambian las coordenadas."],
             resultado=r"por $\ro{(1,0)}$ y $\ro{(3,1)}$"),
        dict(enunciado=r"Si la recta de $f$ tiene pendiente $3$, ¿qué pendiente tiene la de $f^{-1}$?",
             pasos=[r"Al intercambiar los ejes, «subir $3$ y avanzar $1$» pasa a ser «subir $1$ y avanzar $3$»."],
             resultado=r"$\ro{\dfrac{1}{3}}$"),
        dict(enunciado=r"¿Qué puntos quedan fijos al reflejar en $y=x$?",
             pasos=[r"Los que tienen ambas coordenadas iguales."],
             resultado=r"los de la recta \ro{$y=x$}"),
    ],
    error_frecuente=r"Reflejar en el eje $X$ o en el eje $Y$: la reflexión es en la recta $y=x$.",
    consejo=r"Dibuja la recta $y=x$ punteada antes de trazar la inversa.",
)

B["2M-ALG-INV-04"] = dict(
    objetivo="Calcular la inversa de funciones lineales y afines.",
    explicacion=[
        r"Para calcular algebraicamente la inversa de una función afín: \textbf{1)} se escribe $y=f(x)$; \textbf{2)} se "
        r"despeja $x$ en términos de $y$; \textbf{3)} se intercambian las letras $x$ e $y$ para escribir $f^{-1}(x)$.",
        r"Toda función afín con pendiente distinta de cero tiene inversa, que también es afín: "
        r"$f(x)=ax+b\Rightarrow f^{-1}(x)=\dfrac{x-b}{a}$.",
    ],
    definiciones=[dict(titulo="Inversa de la función afín", contenido=r"f(x)=ax+b\ (a\neq0)\quad\Longrightarrow\quad f^{-1}(x)=\dfrac{x-b}{a}")],
    pasos=[
        r"Escribe $y=f(x)$.",
        r"Despeja $x$.",
        r"Intercambia $x$ e $y$ y comprueba con un valor.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula la inversa de $f(x)=3x-6$.",
             pasos=[r"$y=3x-6\Rightarrow x=\dfrac{y+6}{3}$.", r"Se intercambian las letras.", r"Comprobación: $f(4)=6$ y $f^{-1}(6)=4$ \checkmark"],
             resultado=r"$f^{-1}(x)=\ro{\dfrac{x+6}{3}}$"),
        dict(enunciado=r"Calcula la inversa de $f(x)=-2x+8$.",
             pasos=[r"$y=-2x+8\Rightarrow2x=8-y\Rightarrow x=\dfrac{8-y}{2}$."],
             resultado=r"$f^{-1}(x)=\ro{\dfrac{8-x}{2}}$"),
        dict(enunciado=r"Calcula la inversa de $f(x)=5x$.",
             pasos=[r"$x=\dfrac y5$."],
             resultado=r"$f^{-1}(x)=\ro{\dfrac{x}{5}}$: también es lineal"),
    ],
    error_frecuente=r"Olvidar intercambiar las letras al final y dejar la respuesta en función de $y$.",
    consejo=r"Comprueba con un número: $f^{-1}(f(a))$ debe dar $a$.",
)

B["2M-ALG-INV-05"] = dict(
    objetivo="Comprobar si una función es la inversa de otra.",
    explicacion=[
        r"Para comprobar que $g$ es la inversa de $f$, se aplica $f$ y luego $g$ (o al revés): si siempre se vuelve al "
        r"número de partida, $g$ es la inversa de $f$. En símbolos, $g(f(x))=x$ y $f(g(x))=x$.",
        r"Para descartar que sea la inversa, basta un solo contraejemplo: un número que no vuelva a sí mismo.",
    ],
    definiciones=[dict(titulo="Comprobación", contenido=r"g(f(x))=x\quad\text{y}\quad f(g(x))=x")],
    pasos=[
        r"Prueba con un número: calcula $f(a)$ y luego $g(f(a))$.",
        r"Si no vuelve a $a$, no es la inversa.",
        r"Si vuelve, comprueba en general con la expresión algebraica.",
    ],
    ejemplos=[
        dict(enunciado=r"¿Es $g(x)=\dfrac{x+1}{4}$ la inversa de $f(x)=4x-1$?",
             pasos=[r"$f(2)=7$ y $g(7)=2$ \checkmark", r"En general: $g(f(x))=\dfrac{4x-1+1}{4}=x$."],
             resultado=r"\ro{sí es la inversa}"),
        dict(enunciado=r"¿Es $g(x)=\dfrac{x}{2}-6$ la inversa de $f(x)=2x+6$?",
             pasos=[r"$f(0)=6$ y $g(6)=3-6=-3\neq0$."],
             resultado=r"\ro{no es la inversa}"),
        dict(enunciado=r"¿Son inversas $f(x)=x^3$ y $g(x)=\sqrt[3]{x}$?",
             pasos=[r"$g(f(x))=\sqrt[3]{x^3}=x$ y $f(g(x))=\left(\sqrt[3]x\right)^3=x$."],
             resultado=r"\ro{sí}"),
    ],
    error_frecuente=r"Probar con un solo número y concluir que sí es inversa sin verificar en general.",
    consejo=r"Un contraejemplo basta para decir que no; para decir que sí, hay que verificar en general.",
)

B["2M-ALG-INV-06"] = dict(
    objetivo="Determinar la inversa de una función cuadrática restringiendo su dominio.",
    explicacion=[
        r"La función $f(x)=x^2$ repite salidas: $f(2)=f(-2)=4$. Por eso, en todos los reales, no tiene inversa: la inversa no "
        r"sabría si devolver $2$ o $-2$.",
        r"Si se \textbf{restringe el dominio} a una sola rama de la parábola (por ejemplo, $x\ge0$), cada salida proviene de "
        r"una única entrada y la inversa existe: es la raíz cuadrada.",
        r"En general, se restringe el dominio desde el vértice hacia un lado, se despeja $x$ eligiendo el signo de la raíz "
        r"que corresponde a esa rama y se intercambian las letras.",
    ],
    definiciones=[dict(titulo="Inversa de la cuadrática", contenido=r"f(x)=x^2,\ x\ge0\quad\Longrightarrow\quad f^{-1}(x)=\sqrt{x},\ x\ge0")],
    pasos=[
        r"Restringe el dominio a una rama (desde el vértice).",
        r"Escribe en forma canónica y despeja $x$, eligiendo el signo de la raíz según la rama.",
        r"Intercambia las letras e indica el dominio de la inversa.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula la inversa de $f(x)=x^2+3$, con $x\ge0$.",
             pasos=[r"$y=x^2+3\Rightarrow x^2=y-3\Rightarrow x=\sqrt{y-3}$ (rama positiva).", r"El recorrido de $f$ es $y\ge3$."],
             resultado=r"$f^{-1}(x)=\ro{\sqrt{x-3}}$, con $x\ge3$"),
        dict(enunciado=r"Calcula la inversa de $f(x)=(x-1)^2$, con $x\ge1$.",
             pasos=[r"$x-1=\sqrt y$ (positivo porque $x\ge1$).", r"$x=\sqrt y+1$."],
             resultado=r"$f^{-1}(x)=\ro{\sqrt{x}+1}$, con $x\ge0$"),
        dict(enunciado=r"Calcula la inversa de $f(x)=-(x-1)^2+4$, con $x\le1$.",
             pasos=[r"$(x-1)^2=4-y$.", r"Como $x\le1$, $x-1\le0$: $x-1=-\sqrt{4-y}$.", r"El recorrido de $f$ es $y\le4$."],
             resultado=r"$f^{-1}(x)=\ro{1-\sqrt{4-x}}$, con $x\le4$"),
    ],
    error_frecuente=r"Elegir siempre la raíz positiva: en la rama izquierda ($x\le h$) corresponde la negativa.",
    consejo=r"Comprueba con un punto de la tabla: si $f(-1)=0$, debe cumplirse $f^{-1}(0)=-1$.",
)

B["2M-ALG-INV-07"] = dict(
    objetivo="Resolver problemas usando la función inversa.",
    explicacion=[
        r"Aplica los cuatro pasos: \textbf{1)} identificar qué se pregunta, \textbf{2)} reconocer los datos útiles, "
        r"\textbf{3)} plantear una estrategia y llevarla a cabo, \textbf{4)} comprobar la solución.",
        r"La inversa es útil cuando una fórmula da $y$ a partir de $x$, pero se necesita el camino contrario: por ejemplo, "
        r"conociendo el precio pagado, saber cuánto se consumió; o convertir temperaturas en sentido contrario.",
    ],
    definiciones=[dict(titulo="Uso de la inversa", contenido=r"y=f(x)\ \Leftrightarrow\ x=f^{-1}(y)")],
    pasos=[
        r"Identifica la función y qué dato se conoce.",
        r"Calcula la inversa (o resuelve $f(x)=k$).",
        r"Evalúa e interpreta.",
    ],
    ejemplos=[
        dict(enunciado=r"El costo de una carrera en una aplicación es $C(k)=600k+900$ pesos por $k$ kilómetros. ¿Cuántos kilómetros se recorrieron si se pagaron $\$\,7{.}500$?",
             pasos=[r"$C^{-1}(y)=\dfrac{y-900}{600}$.", r"$C^{-1}(7{.}500)=\dfrac{6{.}600}{600}=11$."],
             resultado=r"\ro{$11$ km}"),
        dict(enunciado=r"La temperatura en grados Fahrenheit es $F(c)=1{,}8c+32$. Encuentra la inversa y convierte $77$ °F a °C.",
             pasos=[r"$F^{-1}(f)=\dfrac{f-32}{1{,}8}$.", r"$\dfrac{77-32}{1{,}8}=\dfrac{45}{1{,}8}=25$."],
             resultado=r"\ro{$25$ °C}"),
        dict(enunciado=r"El área de un cuadrado es $A(l)=l^2$, con $l>0$. ¿Qué lado tiene un cuadrado de $49$ cm$^2$?",
             pasos=[r"$A^{-1}(a)=\sqrt a$.", r"$\sqrt{49}=7$."],
             resultado=r"\ro{$7$ cm}"),
    ],
    error_frecuente=r"Evaluar la función original con el dato de salida.",
    consejo=r"Pregúntate qué conoces: si conoces la salida, necesitas la inversa.",
)
