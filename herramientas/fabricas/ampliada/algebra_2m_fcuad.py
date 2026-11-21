"""Teoría ampliada 2M-ALG-FCUAD (Función cuadrática)."""

CONTENIDO = "2M-ALG-FCUAD"
CARPETA = "contenido/algebra/2M/funcion_cuadratica"

B = {}

B["2M-ALG-FCUAD-01"] = dict(
    objetivo="Reconocer la función cuadrática y determinar la concavidad de su parábola.",
    explicacion=[
        r"La función $f(x)=ax^2+bx+c$, con $a\neq0$, se llama \textbf{función cuadrática}. Su gráfica es una curva llamada "
        r"\textbf{parábola}, simétrica respecto de una recta vertical, el \textbf{eje de simetría}.",
        r"El signo de $a$ determina la \textbf{concavidad}: si $a>0$, las ramas van hacia arriba (forma de «U») y la "
        r"función tiene un valor mínimo; si $a<0$, las ramas van hacia abajo y la función tiene un valor máximo.",
        r"El punto donde la parábola cambia de dirección es el \textbf{vértice}.",
    ],
    definiciones=[dict(titulo="Función cuadrática", contenido=r"f(x)=ax^2+bx+c,\quad a\ne0")],
    pasos=[
        r"Escribe la función en la forma $ax^2+bx+c$.",
        r"Identifica el signo de $a$.",
        r"Concluye la concavidad.",
    ],
    ejemplos=[
        dict(enunciado=r"Determina la concavidad de $f(x)=x^2+3x-4$.",
             pasos=[r"$a=1>0$."],
             resultado=r"\ro{ramas hacia arriba}"),
        dict(enunciado=r"Determina la concavidad de $f(x)=-x^2-3x+4$.",
             pasos=[r"$a=-1<0$."],
             resultado=r"\ro{ramas hacia abajo}"),
        dict(enunciado=r"Determina la concavidad de $f(x)=5-2x-3x^2$.",
             pasos=[r"Se ordena: $-3x^2-2x+5$; $a=-3<0$."],
             resultado=r"\ro{ramas hacia abajo}"),
    ],
    error_frecuente=r"Leer $a$ como el primer número escrito sin ordenar: en $5-2x-3x^2$, $a=-3$.",
    consejo=r"$a$ positivo: «sonrisa»; $a$ negativo: «ceño fruncido».",
)

B["2M-ALG-FCUAD-02"] = dict(
    objetivo="Determinar la intersección de la parábola con el eje $Y$.",
    explicacion=[
        r"La parábola corta al eje $Y$ cuando $x=0$. Al evaluar, los términos con $x$ se anulan y queda $f(0)=c$.",
        r"Por eso toda parábola corta al eje $Y$ en exactamente un punto, $(0,c)$: el término libre indica la altura de ese "
        r"corte.",
    ],
    definiciones=[dict(titulo="Corte con el eje $Y$", contenido=r"(0,c)")],
    pasos=[
        r"Evalúa la función en $x=0$.",
        r"El resultado es la ordenada del corte.",
        r"Escribe el punto $(0,c)$.",
    ],
    ejemplos=[
        dict(enunciado=r"¿Dónde corta al eje $Y$ la parábola $f(x)=x^2-2x+5$?",
             pasos=[r"$f(0)=5$."],
             resultado=r"en $\ro{(0,5)}$"),
        dict(enunciado=r"¿Dónde corta al eje $Y$ la parábola $f(x)=-3x^2+x-7$?",
             pasos=[r"$f(0)=-7$."],
             resultado=r"en $\ro{(0,-7)}$"),
        dict(enunciado=r"¿Dónde corta al eje $Y$ la parábola $f(x)=(x-2)(x+3)$?",
             pasos=[r"$f(0)=(-2)(3)=-6$."],
             resultado=r"en $\ro{(0,-6)}$"),
    ],
    error_frecuente=r"Escribir el punto como $(c,0)$: ese estaría sobre el eje $X$.",
    consejo=r"En el eje $Y$, la $x$ siempre vale $0$.",
)

B["2M-ALG-FCUAD-03"] = dict(
    objetivo="Calcular las intersecciones de la parábola con el eje $X$.",
    explicacion=[
        r"La parábola corta al eje $X$ donde $f(x)=0$. Por eso los cortes son las soluciones de la ecuación cuadrática "
        r"$ax^2+bx+c=0$, también llamadas \textbf{ceros} o \textbf{raíces} de la función.",
        r"Se pueden obtener factorizando, con ecuaciones incompletas o con la fórmula general. Cada solución $x_i$ da el "
        r"punto $(x_i,0)$.",
    ],
    definiciones=[dict(titulo="Ceros de la función", contenido=r"x=\dfrac{-b\pm\sqrt{b^2-4ac}}{2a}")],
    pasos=[
        r"Iguala la función a cero.",
        r"Resuelve la ecuación cuadrática.",
        r"Escribe los puntos $(x_i,0)$.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula los cortes de $f(x)=x^2-3x-4$ con el eje $X$.",
             pasos=[r"$x^2-3x-4=0\Rightarrow(x-4)(x+1)=0$."],
             resultado=r"$\ro{(4,0)}$ y $\ro{(-1,0)}$"),
        dict(enunciado=r"Calcula los cortes de $f(x)=2x^2-8$ con el eje $X$.",
             pasos=[r"$2x^2=8\Rightarrow x^2=4\Rightarrow x=\pm2$."],
             resultado=r"$\ro{(2,0)}$ y $\ro{(-2,0)}$"),
        dict(enunciado=r"Calcula los cortes de $f(x)=x^2-2x-1$ con el eje $X$.",
             pasos=[r"$x=\dfrac{2\pm\sqrt{4+4}}{2}=1\pm\sqrt2$."],
             resultado=r"$\ro{(1+\sqrt2,0)}$ y $\ro{(1-\sqrt2,0)}$"),
    ],
    error_frecuente=r"Dar los ceros como números sueltos cuando se piden puntos: un corte es un par ordenado.",
    consejo=r"El vértice siempre está a mitad de camino entre los dos ceros.",
)

B["2M-ALG-FCUAD-04"] = dict(
    objetivo="Relacionar el discriminante con la cantidad de cortes de la parábola con el eje $X$.",
    explicacion=[
        r"El discriminante $\Delta=b^2-4ac$ indica cuántas soluciones reales tiene $f(x)=0$, y por lo tanto cuántas veces la "
        r"parábola toca el eje $X$.",
        r"Si $\Delta>0$, la parábola corta al eje $X$ en \textbf{dos} puntos. Si $\Delta=0$, lo toca en \textbf{un} punto (es "
        r"tangente al eje, y ese punto es el vértice). Si $\Delta<0$, \textbf{no} lo corta: la parábola está completamente "
        r"sobre o bajo el eje.",
    ],
    definiciones=[dict(titulo="Discriminante y gráfica", contenido=r"\Delta>0:\ \text{dos puntos};\quad \Delta=0:\ \text{tangente};\quad \Delta<0:\ \text{no corta}")],
    pasos=[
        r"Calcula $\Delta=b^2-4ac$.",
        r"Compara con cero.",
        r"Describe la posición de la parábola respecto del eje $X$.",
    ],
    ejemplos=[
        dict(enunciado=r"¿Corta $f(x)=x^2-2x+5$ al eje $X$?",
             pasos=[r"$\Delta=4-20=-16<0$.", r"Como $a>0$, la parábola está completamente sobre el eje."],
             resultado=r"\ro{no corta al eje $X$}"),
        dict(enunciado=r"¿Cuántas veces toca $f(x)=x^2-6x+9$ al eje $X$?",
             pasos=[r"$\Delta=36-36=0$.", r"$f(x)=(x-3)^2$."],
             resultado=r"\ro{una vez}, en $(3,0)$"),
        dict(enunciado=r"¿Cuántas veces corta $f(x)=-x^2+4x+1$ al eje $X$?",
             pasos=[r"$\Delta=16+4=20>0$."],
             resultado=r"\ro{dos veces}"),
    ],
    error_frecuente=r"Pensar que $\Delta<0$ significa que la parábola no existe: existe, pero no toca el eje $X$.",
    consejo=r"Con el signo de $a$ y de $\Delta$ puedes bosquejar la parábola sin calcular nada más.",
)

B["2M-ALG-FCUAD-05"] = dict(
    objetivo="Calcular el vértice de una parábola.",
    explicacion=[
        r"El \textbf{vértice} es el punto más bajo de la parábola (si $a>0$) o el más alto (si $a<0$). Está sobre el eje de "
        r"simetría, por lo que su abscisa es el punto medio entre los ceros: $x_v=-\dfrac{b}{2a}$.",
        r"Su ordenada se obtiene evaluando la función en $x_v$: $y_v=f(x_v)$.",
    ],
    definiciones=[dict(titulo="Vértice", contenido=r"V=\left(\dfrac{-b}{2a},\,f\left(\dfrac{-b}{2a}\right)\right)")],
    pasos=[
        r"Calcula $x_v=-\dfrac{b}{2a}$.",
        r"Evalúa $f(x_v)$.",
        r"Escribe $V(x_v,y_v)$ e indica si es mínimo o máximo.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula el vértice de $f(x)=x^2-4x+1$.",
             pasos=[r"$x_v=\dfrac{4}{2}=2$.", r"$f(2)=4-8+1=-3$."],
             resultado=r"$\ro{V(2,-3)}$, un mínimo"),
        dict(enunciado=r"Calcula el vértice de $f(x)=-x^2+6x-5$.",
             pasos=[r"$x_v=\dfrac{-6}{-2}=3$.", r"$f(3)=-9+18-5=4$."],
             resultado=r"$\ro{V(3,4)}$, un máximo porque $a<0$"),
        dict(enunciado=r"Calcula el vértice de $f(x)=2x^2+8x$.",
             pasos=[r"$x_v=\dfrac{-8}{4}=-2$.", r"$f(-2)=8-16=-8$."],
             resultado=r"$\ro{V(-2,-8)}$"),
    ],
    error_frecuente=r"Olvidar el signo menos: $x_v=-\dfrac{b}{2a}$, no $\dfrac{b}{2a}$.",
    consejo=r"Si conoces los ceros, $x_v$ es su promedio: úsalo para comprobar.",
)

B["2M-ALG-FCUAD-06"] = dict(
    objetivo="Determinar el eje de simetría de una parábola.",
    explicacion=[
        r"El \textbf{eje de simetría} es la recta vertical que pasa por el vértice. Divide a la parábola en dos ramas "
        r"congruentes: si se dobla el gráfico por esa recta, ambas ramas coinciden.",
        r"Su ecuación es $x=-\dfrac{b}{2a}$. Puntos de la parábola a la misma distancia del eje tienen la misma altura.",
    ],
    definiciones=[dict(titulo="Eje de simetría", contenido=r"x=\dfrac{-b}{2a}")],
    pasos=[
        r"Identifica $a$ y $b$.",
        r"Calcula $-\dfrac{b}{2a}$.",
        r"Escribe la ecuación $x=\ldots$",
    ],
    ejemplos=[
        dict(enunciado=r"Determina el eje de simetría de $f(x)=x^2+3x-4$.",
             pasos=[r"$-\dfrac{3}{2\cdot1}$."],
             resultado=r"$\ro{x=-\dfrac{3}{2}}$"),
        dict(enunciado=r"Determina el eje de simetría de $f(x)=2x^2-8x+3$.",
             pasos=[r"$-\dfrac{-8}{4}=2$."],
             resultado=r"$\ro{x=2}$"),
        dict(enunciado=r"Una parábola pasa por $(1,5)$ y $(7,5)$. ¿Cuál es su eje de simetría?",
             pasos=[r"Dos puntos a igual altura son simétricos.", r"Punto medio de las abscisas: $\dfrac{1+7}{2}=4$."],
             resultado=r"$\ro{x=4}$"),
    ],
    error_frecuente=r"Escribir el eje como un número o un punto: es una recta, $x=\ldots$",
    consejo=r"Usa la simetría para graficar: cada punto tiene un «gemelo» al otro lado del eje.",
)

B["2M-ALG-FCUAD-07"] = dict(
    objetivo="Determinar el valor máximo o mínimo de una función cuadrática.",
    explicacion=[
        r"La segunda coordenada del vértice es el \textbf{valor extremo} de la función. Si $a>0$, es el \textbf{mínimo}: "
        r"ningún valor de la función es menor. Si $a<0$, es el \textbf{máximo}.",
        r"Este valor es la clave para resolver problemas de optimización: máxima altura, mínimo costo, máxima área.",
    ],
    definiciones=[dict(titulo="Valor extremo", contenido=r"a>0:\ \text{mínimo}\ f\!\left(-\dfrac{b}{2a}\right)\qquad a<0:\ \text{máximo}\ f\!\left(-\dfrac{b}{2a}\right)")],
    pasos=[
        r"Determina si es máximo o mínimo según $a$.",
        r"Calcula $x_v$.",
        r"Evalúa $f(x_v)$.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula el valor extremo de $f(x)=-2x^2+4x+1$.",
             pasos=[r"$a<0$: máximo.", r"$x_v=1$; $f(1)=-2+4+1=3$."],
             resultado=r"\ro{máximo $3$}, en $x=1$"),
        dict(enunciado=r"Calcula el valor extremo de $f(x)=x^2+2x-8$.",
             pasos=[r"$a>0$: mínimo.", r"$x_v=-1$; $f(-1)=1-2-8=-9$."],
             resultado=r"\ro{mínimo $-9$}, en $x=-1$"),
        dict(enunciado=r"¿Qué dos números que suman $10$ tienen el mayor producto?",
             pasos=[r"$P(x)=x(10-x)=-x^2+10x$.", r"$x_v=5$; $P(5)=25$."],
             resultado=r"\ro{$5$ y $5$}, con producto $25$"),
    ],
    error_frecuente=r"Responder con $x_v$ cuando se pide el valor máximo: el valor es $f(x_v)$.",
    consejo=r"Distingue «dónde» ocurre el extremo ($x_v$) de «cuánto» vale ($y_v$).",
)

B["2M-ALG-FCUAD-08"] = dict(
    objetivo="Determinar el dominio y el recorrido de una función cuadrática.",
    explicacion=[
        r"Una función cuadrática se puede evaluar en cualquier número real, así que su \textbf{dominio} es $\mathbb R$.",
        r"El \textbf{recorrido} depende del vértice $V(h,k)$ y de la concavidad. Si $a>0$, la función toma todos los valores "
        r"desde el mínimo $k$ hacia arriba: $[k,+\infty[$. Si $a<0$, toma todos los valores desde el máximo $k$ hacia abajo: "
        r"$]-\infty,k]$.",
    ],
    definiciones=[dict(titulo="Dominio y recorrido", contenido=r"\mathrm{Dom}\,f=\mathbb{R}\qquad a>0:\ \mathrm{Rec}\,f=\left[k,+\infty\right[\qquad a<0:\ \mathrm{Rec}\,f=\left]-\infty,k\right]")],
    pasos=[
        r"Calcula la ordenada del vértice $k$.",
        r"Mira el signo de $a$.",
        r"Escribe el recorrido como intervalo.",
    ],
    ejemplos=[
        dict(enunciado=r"Determina dominio y recorrido de $f(x)=-2x^2+4x+1$.",
             pasos=[r"Vértice $(1,3)$ y $a<0$."],
             resultado=r"$\mathrm{Dom}\,f=\mathbb{R}$; $\mathrm{Rec}\,f=\ro{\left]-\infty,\,3\right]}$"),
        dict(enunciado=r"Determina el recorrido de $f(x)=x^2-4x+7$.",
             pasos=[r"$x_v=2$; $f(2)=3$; $a>0$."],
             resultado=r"$\mathrm{Rec}\,f=\ro{\left[3,+\infty\right[}$"),
        dict(enunciado=r"¿Pertenece $-5$ al recorrido de $f(x)=x^2+1$?",
             pasos=[r"Mínimo $1$: la función nunca toma valores menores que $1$."],
             resultado=r"\ro{no}"),
    ],
    error_frecuente=r"Usar la abscisa del vértice para el recorrido: el recorrido depende de la ordenada $k$.",
    consejo=r"Mira el gráfico «de lado»: el recorrido son las alturas que alcanza.",
)

B["2M-ALG-FCUAD-09"] = dict(
    objetivo="Describir el efecto del coeficiente $a$ en la abertura de la parábola.",
    explicacion=[
        r"Al comparar $f(x)=ax^2$ con $g(x)=x^2$, el coeficiente $a$ multiplica todas las alturas. Si $|a|>1$, las alturas "
        r"crecen más rápido y la parábola se ve \textbf{más cerrada} (contracción horizontal). Si $0<|a|<1$, crecen más lento "
        r"y la parábola se ve \textbf{más abierta} (dilatación).",
        r"El signo de $a$ indica hacia dónde abre: si $a<0$, la parábola se refleja respecto del eje $X$ y abre hacia abajo.",
    ],
    definiciones=[dict(titulo="Efecto de $a$", contenido=r"|a|>1:\ \text{más cerrada}\qquad0<|a|<1:\ \text{más abierta}\qquad a<0:\ \text{abre hacia abajo}")],
    pasos=[
        r"Calcula $|a|$ y compáralo con $1$.",
        r"Mira el signo de $a$.",
        r"Describe la parábola respecto de $y=x^2$.",
    ],
    ejemplos=[
        dict(enunciado=r"Compara $f(x)=2x^2$ y $g(x)=0{,}5x^2$ con $y=x^2$.",
             pasos=[r"$|2|>1$ y $|0{,}5|<1$.", r"En $x=2$: $f=8$, $x^2=4$, $g=2$."],
             resultado=r"$f$ es \ro{más cerrada} y $g$ \ro{más abierta} que $x^2$"),
        dict(enunciado=r"Describe $h(x)=-\dfrac{1}{3}x^2$.",
             pasos=[r"$|a|=\dfrac13<1$.", r"$a<0$."],
             resultado=r"\ro{más abierta} que $x^2$ y \ro{abre hacia abajo}"),
        dict(enunciado=r"Ordena de más cerrada a más abierta: $y=3x^2$, $y=-x^2$, $y=\dfrac14x^2$.",
             pasos=[r"$|a|$: $3$, $1$ y $\dfrac14$."],
             resultado=r"\ro{$3x^2$, $-x^2$, $\dfrac14x^2$}"),
    ],
    error_frecuente=r"Creer que un $a$ grande abre más la parábola: ocurre lo contrario.",
    consejo=r"Evalúa en $x=1$: la altura es $a$; mientras más alta, más cerrada.",
)

B["2M-ALG-FCUAD-10"] = dict(
    objetivo="Escribir la función cuadrática en forma canónica.",
    explicacion=[
        r"La \textbf{forma canónica} $f(x)=a(x-h)^2+k$ muestra directamente el vértice $V(h,k)$. Como $(x-h)^2\ge0$, el valor "
        r"extremo se alcanza cuando $x=h$.",
        r"Se obtiene \textbf{completando el cuadrado}: se agrupan los términos con $x$, se suma y resta el cuadrado de la "
        r"mitad del coeficiente de $x$, y se forma un cuadrado de binomio.",
        r"Atención con el signo: en $(x+3)^2$, $h=-3$.",
    ],
    definiciones=[dict(titulo="Forma canónica", contenido=r"f(x)=a(x-h)^2+k\qquad V(h,k)")],
    pasos=[
        r"Si $a\neq1$, factoriza $a$ en los términos con $x$.",
        r"Suma y resta el cuadrado de la mitad del coeficiente de $x$.",
        r"Escribe el cuadrado de binomio y reduce los números.",
    ],
    ejemplos=[
        dict(enunciado=r"Escribe $f(x)=x^2+6x+5$ en forma canónica.",
             pasos=[r"$(x^2+6x+9)-9+5$.", r"$(x+3)^2-4$."],
             resultado=r"$\ro{(x+3)^2-4}$, con $V(-3,-4)$"),
        dict(enunciado=r"Escribe $f(x)=x^2-8x+10$ en forma canónica.",
             pasos=[r"$(x^2-8x+16)-16+10$."],
             resultado=r"$\ro{(x-4)^2-6}$, con $V(4,-6)$"),
        dict(enunciado=r"Escribe $f(x)=2x^2-12x+7$ en forma canónica.",
             pasos=[r"$2(x^2-6x)+7=2\left[(x-3)^2-9\right]+7$.", r"$2(x-3)^2-18+7$."],
             resultado=r"$\ro{2(x-3)^2-11}$, con $V(3,-11)$"),
    ],
    error_frecuente=r"Leer mal el signo de $h$: en $(x+3)^2$ el vértice está en $x=-3$.",
    consejo=r"Comprueba con $x_v=-\dfrac{b}{2a}$.",
)

B["2M-ALG-FCUAD-11"] = dict(
    objetivo="Analizar completamente una función cuadrática y resolver problemas de optimización.",
    explicacion=[
        r"Para analizar una función cuadrática se determinan: concavidad, cortes con los ejes, vértice, eje de simetría, "
        r"valor máximo o mínimo y recorrido. Con estos datos se puede bosquejar la parábola.",
        r"En problemas de contexto, el \textbf{vértice} indica el valor óptimo de la situación: la altura máxima de un "
        r"lanzamiento, el costo mínimo, la mayor área posible.",
    ],
    pasos=[
        r"Identifica la función y el significado de cada variable.",
        r"Calcula el vértice.",
        r"Interpreta sus coordenadas en el contexto.",
    ],
    ejemplos=[
        dict(enunciado=r"El costo de operación de una máquina (en miles de pesos) según su velocidad $v$ es $C(v)=6v^2-240v+3{.}000$. ¿A qué velocidad el costo es mínimo?",
             pasos=[r"$a=6>0$: el vértice es un mínimo.", r"$v=\dfrac{240}{2\cdot6}=20$."],
             resultado=r"a velocidad \ro{$20$}"),
        dict(enunciado=r"Se lanza una pelota hacia arriba y su altura, en metros, es $h(t)=-5t^2+20t$, con $t$ en segundos. ¿Cuál es la altura máxima y cuándo se alcanza?",
             pasos=[r"$t_v=\dfrac{-20}{-10}=2$ s.", r"$h(2)=-20+40=20$."],
             resultado=r"\ro{$20$ m a los $2$ s}"),
        dict(enunciado=r"Con $40$ m de malla se quiere cercar un terreno rectangular. ¿Qué dimensiones dan la mayor área?",
             pasos=[r"Si un lado mide $x$, el otro mide $20-x$: $A(x)=x(20-x)=-x^2+20x$.", r"$x_v=10$; $A(10)=100$."],
             resultado=r"un cuadrado de \ro{$10\times10$ m}, con $100$ m$^2$"),
    ],
    error_frecuente=r"Responder solo el tiempo cuando se pregunta la altura máxima (o al revés).",
    consejo=r"Escribe qué representa cada coordenada del vértice antes de responder.",
)
