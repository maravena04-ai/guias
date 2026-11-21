"""Teoría ampliada 3M-EST-DISP (Medidas de dispersión)."""

CONTENIDO = "3M-EST-DISP"
CARPETA = "contenido/datos/3M/dispersion"

TABLA = (r"$\begin{array}{|c|c|}\hline x_i & f_i\\\hline 0 & 2\\1 & 5\\2 & 3\\\hline \text{Total} & 10\\\hline \end{array}$")

B = {}

B["3M-EST-DISP-01"] = dict(
    objetivo="Calcular e interpretar el rango y el rango intercuartílico.",
    explicacion=[
        r"Las \textbf{medidas de dispersión} indican cuán separados están los datos. Dos grupos pueden tener la misma media "
        r"y comportarse de forma muy distinta.",
        r"El \textbf{rango} es la diferencia entre el mayor y el menor dato. Es fácil de calcular, pero depende solo de los "
        r"extremos: un dato atípico lo altera mucho.",
        r"El \textbf{rango intercuartílico} $RIC=Q_3-Q_1$ mide la amplitud del $50\%$ central de los datos y no se ve "
        r"afectado por los valores extremos.",
    ],
    definiciones=[dict(titulo="Rangos", contenido=r"\text{Rango}=x_{\max}-x_{\min}\qquad RIC=Q_3-Q_1")],
    pasos=[
        r"Ordena los datos.",
        r"Para el rango, resta el mayor menos el menor.",
        r"Para el $RIC$, calcula los cuartiles y réstalos.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula el rango de $4$, $6$, $7$, $9$, $9$.",
             pasos=[r"$9-4$."],
             resultado=r"$\ro{5}$"),
        dict(enunciado=r"Si $Q_1=5$ y $Q_3=9$, calcula el rango intercuartílico.",
             pasos=[r"$9-5$."],
             resultado=r"$RIC=\ro{4}$"),
        dict(enunciado=r"A los datos $4$, $6$, $7$, $9$, $9$ se agrega un $40$. ¿Qué medida cambia más, el rango o el $RIC$?",
             pasos=[r"El rango pasa de $5$ a $36$.", r"El $RIC$ casi no cambia, porque no usa los extremos."],
             resultado=r"\ro{el rango}"),
    ],
    error_frecuente=r"Calcular el rango sin ordenar y restar el último menos el primero de la lista.",
    consejo=r"Si hay datos atípicos, el $RIC$ describe mejor la dispersión.",
)

B["3M-EST-DISP-02"] = dict(
    objetivo="Calcular e interpretar la desviación media.",
    explicacion=[
        r"La \textbf{desviación} de un dato es su diferencia con la media, $x_i-\bar x$. Las desviaciones positivas y "
        r"negativas siempre se cancelan (su suma es $0$), por eso no sirven directamente para medir dispersión.",
        r"La \textbf{desviación media} usa los valores absolutos: es el promedio de las distancias de los datos a la media.",
    ],
    definiciones=[dict(titulo="Desviación media", contenido=r"DM=\dfrac{\sum|x_i-\bar x|}{n}")],
    pasos=[
        r"Calcula la media.",
        r"Calcula la distancia de cada dato a la media.",
        r"Promedia esas distancias.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula la desviación media de $4$, $6$, $7$, $9$, $9$, cuya media es $7$.",
             pasos=[r"Distancias: $3$, $1$, $0$, $2$, $2$.", r"$\dfrac{8}{5}$."],
             resultado=r"$DM=\ro{1{,}6}$"),
        dict(enunciado=r"Calcula la desviación media de $5$, $5$, $5$.",
             pasos=[r"Todas las distancias son $0$."],
             resultado=r"$DM=\ro{0}$: no hay dispersión"),
        dict(enunciado=r"Verifica que las desviaciones (con signo) de $4$, $6$, $7$, $9$, $9$ suman cero.",
             pasos=[r"$-3-1+0+2+2$."],
             resultado=r"$\ro{0}$: por eso se usan valores absolutos"),
    ],
    error_frecuente=r"Olvidar el valor absoluto y obtener siempre $0$.",
    consejo=r"La desviación media se lee como «en promedio, los datos están a tanto de la media».",
)

B["3M-EST-DISP-03"] = dict(
    objetivo="Calcular la varianza de un conjunto de datos.",
    explicacion=[
        r"La \textbf{varianza} es el promedio de los cuadrados de las desviaciones. Elevar al cuadrado evita que se cancelen "
        r"y da más peso a los datos lejanos.",
        r"Su unidad es el cuadrado de la unidad de los datos (por ejemplo, cm$^2$). Si se suma una constante a todos los "
        r"datos, la varianza no cambia, porque la media se desplaza igual y las desviaciones se mantienen.",
    ],
    definiciones=[dict(titulo="Varianza", contenido=r"\sigma^2=\dfrac{\sum(x_i-\bar x)^2}{n}=\dfrac{\sum x_i^2}{n}-\bar x^2")],
    pasos=[
        r"Calcula la media.",
        r"Eleva al cuadrado cada desviación.",
        r"Promedia.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula la varianza de $4$, $6$, $7$, $9$, $9$ (media $7$).",
             pasos=[r"Cuadrados: $9$, $1$, $0$, $4$, $4$.", r"$\dfrac{18}{5}$."],
             resultado=r"$\sigma^2=\ro{3{,}6}$"),
        dict(enunciado=r"Si a cada dato anterior se le suma $10$, ¿cómo cambia la varianza?",
             pasos=[r"La media pasa a $17$ y las desviaciones son las mismas."],
             resultado=r"\ro{no cambia}"),
        dict(enunciado=r"Calcula la varianza de $2$, $4$, $6$ con la fórmula abreviada.",
             pasos=[r"$\bar x=4$; $\dfrac{4+16+36}{3}=\dfrac{56}{3}$.", r"$\dfrac{56}{3}-16=\dfrac{8}{3}$."],
             resultado=r"$\sigma^2=\ro{\dfrac83}\approx2{,}67$"),
    ],
    error_frecuente=r"Elevar al cuadrado la suma de las desviaciones en lugar de cada desviación.",
    consejo=r"Comprueba con las dos fórmulas: deben coincidir.",
)

B["3M-EST-DISP-04"] = dict(
    objetivo="Calcular e interpretar la desviación estándar.",
    explicacion=[
        r"La \textbf{desviación estándar} $\sigma$ es la raíz cuadrada de la varianza. Tiene la misma unidad que los datos y "
        r"se interpreta como una distancia típica de los datos a la media.",
        r"En muchas distribuciones, la mayoría de los datos está entre $\bar x-\sigma$ y $\bar x+\sigma$. Una $\sigma$ "
        r"pequeña indica datos concentrados; una grande, datos dispersos.",
    ],
    definiciones=[dict(titulo="Desviación estándar", contenido=r"\sigma=\sqrt{\sigma^2}")],
    pasos=[
        r"Calcula la varianza.",
        r"Saca la raíz.",
        r"Interpreta con el intervalo $[\bar x-\sigma,\ \bar x+\sigma]$.",
    ],
    ejemplos=[
        dict(enunciado=r"Si la varianza es $3{,}6$, calcula la desviación estándar.",
             pasos=[r"$\sqrt{3{,}6}$."],
             resultado=r"$\sigma\approx\ro{1{,}90}$"),
        dict(enunciado=r"Con $\bar x=7$ y $\sigma\approx1{,}9$, ¿entre qué valores está la mayoría de los datos?",
             pasos=[r"$7-1{,}9$ y $7+1{,}9$."],
             resultado=r"$\ro{[5{,}1;\ 8{,}9]}$"),
        dict(enunciado=r"Dos cursos tienen promedio $5{,}5$; uno con $\sigma=0{,}3$ y otro con $\sigma=1{,}2$. ¿Cuál es más homogéneo?",
             pasos=[r"Menor $\sigma$: notas más cercanas al promedio."],
             resultado=r"el de \ro{$\sigma=0{,}3$}"),
    ],
    error_frecuente=r"Informar la varianza con la unidad de los datos: es la desviación estándar la que tiene esa unidad.",
    consejo=r"$\sigma$ responde «¿cuánto se alejan típicamente de la media?».",
)

B["3M-EST-DISP-05"] = dict(
    objetivo="Calcular medidas de dispersión a partir de tablas de frecuencia.",
    explicacion=[
        r"Si los datos están en una tabla de frecuencias, cada valor $x_i$ aparece $f_i$ veces. Por eso cada desviación "
        r"al cuadrado se multiplica por su frecuencia antes de sumar, y se divide por el total $n=\sum f_i$.",
        r"La fórmula abreviada suele ser más rápida: se calcula $\sum f_ix_i^2$ y se resta el cuadrado de la media.",
    ],
    definiciones=[dict(titulo="Varianza con frecuencias", contenido=r"\sigma^2=\dfrac{\sum f_i(x_i-\bar x)^2}{n}=\dfrac{\sum f_ix_i^2}{n}-\bar x^2")],
    pasos=[
        r"Calcula $\bar x=\dfrac{\sum f_ix_i}{n}$.",
        r"Calcula $\sum f_ix_i^2$.",
        r"Aplica la fórmula y saca raíz para $\sigma$.",
    ],
    ejemplos=[
        dict(enunciado=r"Se preguntó a $10$ estudiantes cuántos hermanos tienen: \par\smallskip\centerline{" + TABLA + r"}\par\smallskip Calcula la varianza.",
             pasos=[r"$\bar x=\dfrac{0+5+6}{10}=1{,}1$.", r"$\sum f_ix_i^2=0+5+12=17$.", r"$\dfrac{17}{10}-1{,}21$."],
             resultado=r"$\sigma^2=\ro{0{,}49}$"),
        dict(enunciado=r"Con el resultado anterior, calcula la desviación estándar.",
             pasos=[r"$\sqrt{0{,}49}$."],
             resultado=r"$\sigma=\ro{0{,}7}$ hermanos"),
        dict(enunciado=r"Si en la tabla anterior se hubiera dividido por $3$ (cantidad de valores) en lugar de $10$, ¿qué error se cometería?",
             pasos=[r"Se ignorarían las frecuencias."],
             resultado=r"se \ro{sobrestimaría} la dispersión"),
    ],
    error_frecuente=r"Dividir por la cantidad de filas en lugar del total de datos.",
    consejo=r"Agrega columnas $f_ix_i$ y $f_ix_i^2$ a la tabla.",
)

B["3M-EST-DISP-06"] = dict(
    objetivo="Comparar dispersiones con el coeficiente de variación.",
    explicacion=[
        r"La desviación estándar depende de la unidad y del tamaño de los datos: una $\sigma$ de $5$ kg es grande para "
        r"recién nacidos y pequeña para camiones.",
        r"Para comparar variables con distinta unidad o con medias muy diferentes se usa el \textbf{coeficiente de "
        r"variación}: la desviación estándar como porcentaje de la media. Es adimensional. A menor $CV$, más homogéneos son "
        r"los datos.",
    ],
    definiciones=[dict(titulo="Coeficiente de variación", contenido=r"CV=\dfrac{\sigma}{\bar x}\cdot100\%")],
    pasos=[
        r"Calcula media y desviación estándar de cada grupo.",
        r"Divide $\sigma$ por $\bar x$ y multiplica por $100$.",
        r"Compara: menor $CV$, menor dispersión relativa.",
    ],
    ejemplos=[
        dict(enunciado=r"Un grupo tiene media $50$ y $\sigma=5$. Calcula el $CV$.",
             pasos=[r"$\dfrac{5}{50}\cdot100\%$."],
             resultado=r"$CV=\ro{10\%}$"),
        dict(enunciado=r"En un curso, la estatura tiene $CV=5\%$ y la masa $CV=15\%$. ¿Qué variable es más dispersa?",
             pasos=[r"Se pueden comparar aunque tengan distinta unidad."],
             resultado=r"la masa es \ro{relativamente más dispersa}"),
        dict(enunciado=r"Grupo A: media $20$, $\sigma=4$. Grupo B: media $200$, $\sigma=20$. ¿Cuál es más homogéneo?",
             pasos=[r"$CV_A=20\%$; $CV_B=10\%$."],
             resultado=r"el \ro{grupo B}, aunque su $\sigma$ sea mayor"),
    ],
    error_frecuente=r"Comparar directamente desviaciones estándar de variables con distinta unidad.",
    consejo=r"El $CV$ responde «¿qué tan grande es la dispersión respecto del promedio?».",
)

B["3M-EST-DISP-07"] = dict(
    objetivo="Tomar decisiones considerando la media y la dispersión.",
    explicacion=[
        r"La media no basta para decidir. Entre opciones con la misma media, se prefiere la de \textbf{menor dispersión} "
        r"cuando se busca regularidad o poco riesgo; la de mayor dispersión ofrece resultados más extremos, buenos y malos.",
        r"Los diagramas de cajón permiten comparar a la vez la mediana y la dispersión ($RIC$ y rango) de dos o más grupos.",
    ],
    definiciones=[dict(titulo="Criterio", contenido=r"\text{misma media: menor }\sigma\Rightarrow\text{más regularidad}")],
    pasos=[
        r"Compara las medias.",
        r"Compara las dispersiones.",
        r"Decide según el objetivo: regularidad o posibilidad de valores altos.",
    ],
    ejemplos=[
        dict(enunciado=r"Dos máquinas llenan bolsas de $500$ g en promedio; una con $\sigma=2$ g y otra con $\sigma=9$ g. ¿Cuál es más confiable?",
             pasos=[r"Misma media; la primera varía menos."],
             resultado=r"la de \ro{$\sigma=2$ g}"),
        dict(enunciado=r"Dos fondos tienen igual rentabilidad media, pero uno es mucho más disperso. ¿Qué implica?",
             pasos=[r"Mayor dispersión: más años muy buenos y muy malos."],
             resultado=r"el más disperso tiene \ro{más riesgo}"),
        dict(enunciado=r"Para un torneo se elige un tirador. A: media $8$, $\sigma=0{,}5$. B: media $8{,}5$, $\sigma=3$. ¿A quién elegir si se necesita asegurar al menos $7$ puntos?",
             pasos=[r"A casi siempre está entre $7{,}5$ y $8{,}5$.", r"B puede bajar mucho de $7$."],
             resultado=r"a \ro{A}, por su regularidad"),
    ],
    error_frecuente=r"Decidir solo por la media e ignorar la dispersión.",
    consejo=r"Pregúntate si importa más el promedio o la seguridad.",
)
