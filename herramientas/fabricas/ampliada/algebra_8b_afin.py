"""Teoría ampliada 8B-ALG-AFIN (Función afín y lineal)."""

CONTENIDO = "8B-ALG-AFIN"
CARPETA = "contenido/algebra/8B/funcion_afin"

B = {}

B["8B-ALG-AFIN-01"] = dict(
    objetivo="Reconocer la función afín e interpretar su pendiente y su coeficiente de posición.",
    explicacion=[
        r"Una \textbf{función afín} tiene la forma $f(x)=mx+n$, donde $m$ y $n$ son números. Su gráfico es una "
        r"\textbf{recta}.",
        r"La \textbf{pendiente} $m$ indica cuánto cambia $f(x)$ cuando $x$ aumenta en $1$: es la inclinación de la recta. Por "
        r"ejemplo, en $f(x)=-2x+5$, cada vez que $x$ aumenta en $1$, $f(x)$ disminuye en $2$.",
        r"El \textbf{coeficiente de posición} $n$ es el valor de la función cuando $x=0$: $f(0)=n$. Indica dónde la recta "
        r"corta al eje $Y$. En los problemas, suele representar un valor fijo o inicial (un cargo fijo, una cantidad de partida).",
    ],
    definiciones=[dict(titulo="Función afín", contenido=r"f(x)=mx+n\qquad m:\text{ pendiente}\qquad n:\text{ coeficiente de posición}")],
    pasos=[
        r"Escribe la función en la forma $mx+n$ (ordena si es necesario).",
        r"El número que multiplica a $x$ es la pendiente $m$.",
        r"El término sin $x$ es el coeficiente de posición $n$.",
    ],
    ejemplos=[
        dict(enunciado=r"Identifica la pendiente y el coeficiente de posición de $f(x)=-2x+5$.",
             pasos=[r"El coeficiente de $x$ es $-2$.", r"El término libre es $5$: la recta pasa por $(0,5)$."],
             resultado=r"$m=\ro{-2}$ y $n=\ro{5}$"),
        dict(enunciado=r"Identifica la pendiente y el coeficiente de posición de $f(x)=\dfrac{1}{2}x-3$.",
             pasos=[r"Coeficiente de $x$: $\dfrac{1}{2}$.", r"Término libre: $-3$."],
             resultado=r"$m=\ro{\dfrac{1}{2}}$ y $n=\ro{-3}$"),
        dict(enunciado=r"Identifica $m$ y $n$ en $g(x)=7-4x$.",
             pasos=[r"Se ordena: $g(x)=-4x+7$."],
             resultado=r"$m=\ro{-4}$ y $n=\ro{7}$"),
    ],
    error_frecuente=r"Tomar como pendiente el primer número que aparece: en $g(x)=7-4x$ la pendiente es $-4$, no $7$.",
    consejo=r"La pendiente siempre es el número que acompaña a $x$, con su signo.",
)

B["8B-ALG-AFIN-02"] = dict(
    objetivo="Calcular los puntos donde la recta de una función afín corta a los ejes.",
    explicacion=[
        r"La recta corta al \textbf{eje $Y$} donde $x=0$. Como $f(0)=n$, el punto es $(0,n)$.",
        r"La recta corta al \textbf{eje $X$} donde $y=0$. Para encontrarlo se resuelve la ecuación $f(x)=0$, es decir, "
        r"$mx+n=0$, que da $x=-\dfrac{n}{m}$ (si $m\neq0$). El punto es $\left(-\dfrac{n}{m},0\right)$.",
        r"Con estos dos puntos se puede graficar rápidamente la recta.",
    ],
    definiciones=[dict(titulo="Intersecciones", contenido=r"\text{eje }Y:\ (0,n)\qquad\text{eje }X:\ \left(-\dfrac{n}{m},\,0\right)")],
    pasos=[
        r"Eje $Y$: calcula $f(0)$.",
        r"Eje $X$: resuelve $f(x)=0$.",
        r"Escribe ambos puntos como pares ordenados.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula las intersecciones de $f(x)=-2x+5$ con los ejes.",
             pasos=[r"Eje $Y$: $f(0)=5$, punto $(0,5)$.", r"Eje $X$: $-2x+5=0\Rightarrow x=2{,}5$, punto $(2{,}5;\ 0)$."],
             resultado=r"\ro{$(0,5)$} y \ro{$(2{,}5;\ 0)$}"),
        dict(enunciado=r"Calcula las intersecciones de $f(x)=3x-6$ con los ejes.",
             pasos=[r"Eje $Y$: $f(0)=-6$.", r"Eje $X$: $3x-6=0\Rightarrow x=2$."],
             resultado=r"\ro{$(0,-6)$} y \ro{$(2,0)$}"),
        dict(enunciado=r"¿Dónde corta a los ejes $f(x)=4x$?",
             pasos=[r"$f(0)=0$ y $4x=0\Rightarrow x=0$.", r"Ambas intersecciones son el mismo punto."],
             resultado=r"en el \ro{origen $(0,0)$}"),
    ],
    error_frecuente=r"Intercambiar las coordenadas: la intersección con el eje $Y$ es $(0,n)$, no $(n,0)$.",
    consejo=r"En el eje $Y$, la $x$ vale $0$; en el eje $X$, la $y$ vale $0$.",
)

B["8B-ALG-AFIN-03"] = dict(
    objetivo="Determinar si una función afín es creciente, decreciente o constante a partir de su pendiente.",
    explicacion=[
        r"El signo de la pendiente indica el comportamiento de la función. Si $m>0$, al aumentar $x$ también aumenta $f(x)$: "
        r"la función es \textbf{creciente} y la recta sube de izquierda a derecha.",
        r"Si $m<0$, al aumentar $x$ disminuye $f(x)$: la función es \textbf{decreciente} y la recta baja. Si $m=0$, $f(x)$ no "
        r"cambia: la función es \textbf{constante} y la recta es horizontal.",
        r"El valor absoluto $|m|$ indica la inclinación: mientras mayor es, más empinada es la recta.",
    ],
    definiciones=[dict(titulo="Signo de la pendiente",
                       contenido=r"m>0:\ \text{creciente}\qquad m<0:\ \text{decreciente}\qquad m=0:\ \text{constante}")],
    pasos=[
        r"Identifica la pendiente $m$.",
        r"Mira su signo.",
        r"Concluye y, si quieres, compruébalo evaluando dos valores de $x$.",
    ],
    ejemplos=[
        dict(enunciado=r"¿Es creciente o decreciente $f(x)=-2x+5$?",
             pasos=[r"$m=-2<0$.", r"Comprobación: $f(0)=5$ y $f(1)=3$: al aumentar $x$, $f$ disminuye."],
             resultado=r"\ro{decreciente}"),
        dict(enunciado=r"¿Es creciente o decreciente $f(x)=3x$?",
             pasos=[r"$m=3>0$."],
             resultado=r"\ro{creciente}"),
        dict(enunciado=r"Ordena de menos a más inclinada: $f(x)=2x$, $g(x)=-5x$, $h(x)=\dfrac{1}{2}x$.",
             pasos=[r"Valores absolutos de las pendientes: $\dfrac{1}{2}$, $2$ y $5$."],
             resultado=r"\ro{$h$, $f$, $g$}"),
    ],
    error_frecuente=r"Decidir el crecimiento por el signo de $n$: $f(x)=-2x+5$ tiene $n$ positivo y aun así es decreciente.",
    consejo=r"Lee la recta de izquierda a derecha, como un texto: si sube, es creciente.",
)

B["8B-ALG-AFIN-04"] = dict(
    objetivo="Calcular imágenes y preimágenes en una función afín.",
    explicacion=[
        r"La \textbf{imagen} de un número $a$ se obtiene \textbf{evaluando}: se reemplaza $x$ por $a$ y se calcula $f(a)$.",
        r"La \textbf{preimagen} de un número $k$ es el valor de $x$ cuya imagen es $k$. Para encontrarla se plantea y "
        r"resuelve la \textbf{ecuación} $f(x)=k$.",
        r"En una función afín con $m\neq0$, cada número tiene exactamente una preimagen.",
    ],
    definiciones=[dict(titulo="Imagen y preimagen", contenido=r"\text{imagen de }a:\ f(a)\qquad\text{preimagen de }k:\ \text{resolver }f(x)=k")],
    pasos=[
        r"Para la imagen, reemplaza y calcula.",
        r"Para la preimagen, iguala la regla a $k$ y resuelve la ecuación.",
        r"Comprueba evaluando la preimagen encontrada.",
    ],
    ejemplos=[
        dict(enunciado=r"Si $f(x)=-2x+5$, calcula la imagen de $3$ y la preimagen de $1$.",
             pasos=[r"$f(3)=-6+5=-1$.", r"$-2x+5=1\Rightarrow-2x=-4\Rightarrow x=2$.", r"Comprobación: $f(2)=1$ \checkmark"],
             resultado=r"imagen \ro{$-1$}; preimagen \ro{$2$}"),
        dict(enunciado=r"Si $f(x)=4x-1$, calcula la imagen de $-2$ y la preimagen de $11$.",
             pasos=[r"$f(-2)=-8-1=-9$.", r"$4x-1=11\Rightarrow4x=12\Rightarrow x=3$."],
             resultado=r"imagen \ro{$-9$}; preimagen \ro{$3$}"),
        dict(enunciado=r"Si $f(x)=\dfrac{1}{2}x+4$, ¿qué valor de $x$ tiene imagen $0$?",
             pasos=[r"$\dfrac{1}{2}x+4=0\Rightarrow\dfrac{1}{2}x=-4\Rightarrow x=-8$."],
             resultado=r"$x=\ro{-8}$"),
    ],
    error_frecuente=r"Evaluar cuando se pide la preimagen: la preimagen de $1$ no es $f(1)$, sino el $x$ que cumple $f(x)=1$.",
    consejo=r"Imagen: dato en $x$, respuesta en $y$. Preimagen: dato en $y$, respuesta en $x$.",
)

B["8B-ALG-AFIN-05"] = dict(
    objetivo="Reconocer la función lineal y relacionarla con la proporcionalidad directa.",
    explicacion=[
        r"Una \textbf{función lineal} es de la forma $f(x)=mx$: es una función afín con coeficiente de posición $n=0$. Por "
        r"eso su gráfico es una recta que \textbf{pasa por el origen} $(0,0)$.",
        r"La función lineal modela la \textbf{proporcionalidad directa}: el cociente $\dfrac{f(x)}{x}$ es siempre $m$, la "
        r"constante de proporcionalidad. Si $x$ se duplica, $f(x)$ también se duplica.",
        r"Esto no ocurre en una función afín con $n\neq0$: en $f(x)=2x+3$, duplicar $x$ no duplica $f(x)$.",
    ],
    definiciones=[dict(titulo="Función lineal", contenido=r"f(x)=mx\qquad\dfrac{f(x)}{x}=m\ \ (x\neq0)")],
    pasos=[
        r"Verifica que la función no tenga término independiente ($n=0$).",
        r"Identifica la constante de proporcionalidad $m$.",
        r"Usa $f(x)=mx$ para calcular valores.",
    ],
    ejemplos=[
        dict(enunciado=r"Analiza $f(x)=3x$: ¿pasa por el origen?, ¿es creciente?, ¿cuánto vale $f(2)$?",
             pasos=[r"$f(0)=0$: pasa por el origen.", r"$m=3>0$: creciente.", r"$f(2)=6$."],
             resultado=r"pasa por \ro{$(0,0)$}, es \ro{creciente} y $f(2)=\ro{6}$"),
        dict(enunciado=r"Un auto avanza a $80$ km/h. Escribe la distancia $d$ en función del tiempo $t$ (en horas) y "
                       r"calcula la distancia en $3$ horas.",
             pasos=[r"Distancia y tiempo son directamente proporcionales: $d(t)=80t$.", r"$d(3)=240$."],
             resultado=r"$\ro{d(t)=80t}$; en $3$ h, \ro{$240$ km}"),
        dict(enunciado=r"¿Es lineal $f(x)=2x+3$? Justifica con $x=1$ y $x=2$.",
             pasos=[r"$f(1)=5$ y $f(2)=7$.", r"Al duplicar $x$, $f(x)$ no se duplica ($7\neq10$); además $f(0)=3\neq0$."],
             resultado=r"\ro{no}, es afín pero no lineal"),
    ],
    error_frecuente=r"Llamar «lineal» a toda función cuyo gráfico es una recta. Solo es lineal si la recta pasa por el origen.",
    consejo=r"Revisa $f(0)$: si no es $0$, la función no es lineal.",
)

B["8B-ALG-AFIN-06"] = dict(
    objetivo="Reconocer la función constante y su gráfico.",
    explicacion=[
        r"Una \textbf{función constante} es de la forma $f(x)=n$: todos los valores de $x$ tienen la \textbf{misma imagen} "
        r"$n$. Es una función afín con pendiente $m=0$.",
        r"Su gráfico es una recta \textbf{horizontal} que corta al eje $Y$ en $(0,n)$. Su recorrido tiene un solo elemento: "
        r"$\{n\}$.",
        r"Modela situaciones en que una cantidad no depende de la otra, como una tarifa fija.",
    ],
    definiciones=[dict(titulo="Función constante", contenido=r"f(x)=n\qquad m=0\qquad\mathrm{Rec}(f)=\{n\}")],
    pasos=[
        r"Verifica que la regla no tenga $x$ (o que su coeficiente sea $0$).",
        r"Todas las imágenes valen $n$.",
        r"El gráfico es una recta horizontal a la altura $n$.",
    ],
    ejemplos=[
        dict(enunciado=r"Si $f(x)=3$, calcula $f(-5)$, $f(0)$ y $f(8)$, y su recorrido.",
             pasos=[r"La regla no depende de $x$: todas las imágenes son $3$."],
             resultado=r"$f(-5)=f(0)=f(8)=\ro{3}$; recorrido $\ro{\{3\}}$"),
        dict(enunciado=r"Un estacionamiento cobra $\$\,2{.}000$ por día, sin importar cuántas horas se use. Escribe el "
                       r"cobro $C$ según las horas $h$.",
             pasos=[r"El cobro no cambia con las horas."],
             resultado=r"$\ro{C(h)=2{.}000}$, una recta horizontal"),
        dict(enunciado=r"¿Qué tipo de función es $f(x)=0\cdot x+4$?",
             pasos=[r"$m=0$: $f(x)=4$ para todo $x$."],
             resultado=r"\ro{constante}"),
    ],
    error_frecuente=r"Confundir la recta horizontal $y=n$ con la vertical $x=n$. La vertical no es función (un mismo $x$ "
                    r"tendría infinitas imágenes).",
    consejo=r"Constante $\to$ pendiente $0$ $\to$ recta «plana».",
)

B["8B-ALG-AFIN-07"] = dict(
    objetivo="Determinar la función afín que pasa por dos puntos dados.",
    explicacion=[
        r"Dos puntos determinan una única recta. Si la recta pasa por $(x_1,y_1)$ y $(x_2,y_2)$, su pendiente es la "
        r"\textbf{razón de cambio} entre ellos: cuánto cambia $y$ dividido por cuánto cambia $x$, $m=\dfrac{y_2-y_1}{x_2-x_1}$.",
        r"Conocida la pendiente, se obtiene $n$ reemplazando las coordenadas de uno de los puntos en $y=mx+n$ y despejando.",
        r"Si uno de los puntos tiene $x=0$, su coordenada $y$ es directamente $n$.",
    ],
    definiciones=[dict(titulo="Pendiente entre dos puntos", contenido=r"m=\dfrac{y_2-y_1}{x_2-x_1}\qquad n=y_1-m\,x_1")],
    pasos=[
        r"Calcula la pendiente con los dos puntos.",
        r"Reemplaza un punto en $y=mx+n$ y despeja $n$.",
        r"Escribe $f(x)=mx+n$ y comprueba con el otro punto.",
    ],
    ejemplos=[
        dict(enunciado=r"Encuentra la función afín que pasa por $(0,1)$ y $(2,5)$.",
             pasos=[r"$m=\dfrac{5-1}{2-0}=2$.", r"El punto $(0,1)$ indica $n=1$."],
             resultado=r"$f(x)=\ro{2x+1}$"),
        dict(enunciado=r"Encuentra la función afín que pasa por $(1,4)$ y $(3,0)$.",
             pasos=[r"$m=\dfrac{0-4}{3-1}=-2$.", r"$4=-2\cdot1+n\Rightarrow n=6$.", r"Comprobación: $f(3)=-6+6=0$ \checkmark"],
             resultado=r"$f(x)=\ro{-2x+6}$"),
        dict(enunciado=r"Un resorte mide $12$ cm con $2$ kg colgados y $18$ cm con $5$ kg. Si la relación es afín, "
                       r"¿cuánto mide sin peso?",
             pasos=[r"$m=\dfrac{18-12}{5-2}=2$ cm por kg.", r"$12=2\cdot2+n\Rightarrow n=8$."],
             resultado=r"mide \ro{$8$ cm} sin peso"),
    ],
    error_frecuente=r"Restar las coordenadas en distinto orden arriba y abajo: $\dfrac{0-4}{1-3}$ mezcla el orden y cambia "
                    r"el signo. Usa el mismo punto como «segundo» en numerador y denominador.",
    consejo=r"Comprueba siempre la función con el punto que no usaste para calcular $n$.",
)

B["8B-ALG-AFIN-08"] = dict(
    objetivo="Modelar situaciones con funciones afines y resolver problemas con ellas.",
    explicacion=[
        r"Muchas situaciones tienen un \textbf{valor fijo} más un \textbf{valor por unidad}: tarifas de taxi, planes de "
        r"celular, arriendos con cargo inicial. Se modelan con una función afín $f(x)=mx+n$, donde $n$ es el valor fijo y "
        r"$m$ el valor por unidad.",
        r"Con el modelo se pueden responder dos tipos de preguntas: conociendo $x$, calcular el costo (\textbf{evaluar}); o "
        r"conociendo el costo, calcular $x$ (\textbf{resolver una ecuación}).",
    ],
    pasos=[
        r"Identifica el valor fijo ($n$) y el valor por unidad ($m$).",
        r"Escribe la función, indicando qué representa $x$.",
        r"Evalúa o resuelve la ecuación según lo que se pregunte.",
        r"Responde con una oración y unidades.",
    ],
    ejemplos=[
        dict(enunciado=r"Un taxi cobra $\$\,800$ de bajada de bandera y $\$\,500$ por km. ¿Cuánto cuesta un viaje de $7$ km?",
             pasos=[r"$f(x)=500x+800$, con $x$ en km.", r"$f(7)=3{.}500+800=4{.}300$."],
             resultado=r"\ro{$\$\,4{.}300$}"),
        dict(enunciado=r"Un plan de celular cobra $\$\,9{.}000$ fijos más $\$\,40$ por minuto adicional. Si un mes se pagaron "
                       r"$\$\,11{.}000$, ¿cuántos minutos adicionales se usaron?",
             pasos=[r"$f(x)=40x+9{.}000$.", r"$40x+9{.}000=11{.}000\Rightarrow40x=2{.}000\Rightarrow x=50$."],
             resultado=r"\ro{$50$ minutos}"),
        dict(enunciado=r"Dos gimnasios: A cobra $\$\,20{.}000$ de matrícula y $\$\,15{.}000$ al mes; B no cobra matrícula y "
                       r"cobra $\$\,19{.}000$ al mes. ¿Desde cuántos meses conviene A?",
             pasos=[r"$A(x)=15{.}000x+20{.}000$ y $B(x)=19{.}000x$.",
                    r"Igualando: $15{.}000x+20{.}000=19{.}000x\Rightarrow x=5$: a los $5$ meses cuestan lo mismo.",
                    r"Con $6$ meses: $A=110{.}000$ y $B=114{.}000$."],
             resultado=r"conviene A \ro{desde el sexto mes}"),
    ],
    error_frecuente=r"Confundir el valor fijo con el valor por unidad: en el taxi, $f(x)=800x+500$ es incorrecto.",
    consejo=r"Pregúntate «¿qué se paga aunque $x$ sea $0$?»: ese es el coeficiente de posición.",
)
