"""Teoría ampliada 1M-EST-AGRU (Datos agrupados)."""

CONTENIDO = "1M-EST-AGRU"
CARPETA = "contenido/datos/1M/agrupados"

TABLA = (r"$\begin{array}{|c|c|c|c|}\hline \text{Edad} & x_i & f_i & F_i\\\hline {}[4,8) & 6 & 5 & 5\\{}[8,12) & 10 & 8 & 13\\"
         r"{}[12,16) & 14 & 14 & 27\\{}[16,20) & 18 & 9 & 36\\{}[20,24) & 22 & 4 & 40\\\hline \end{array}$")

B = {}

B["1M-EST-AGRU-01"] = dict(
    objetivo="Agrupar datos en intervalos y calcular su amplitud y marca de clase.",
    explicacion=[
        r"Cuando una variable cuantitativa toma muchos valores distintos (estaturas, tiempos, puntajes), una tabla con cada "
        r"valor sería muy larga. Por eso los datos se agrupan en \textbf{intervalos} o clases, generalmente de igual "
        r"\textbf{amplitud} $A$.",
        r"Cada intervalo $[L_i,L_s)$ \textbf{incluye} su límite inferior y \textbf{excluye} el superior, para que cada dato "
        r"pertenezca a un solo intervalo. Así, el dato $155$ va en $[155,160)$, no en $[150,155)$.",
        r"La \textbf{marca de clase} $x_i$ es el punto medio del intervalo y representa a todos sus datos en los cálculos. "
        r"Para elegir la amplitud, se puede dividir el rango de los datos por la cantidad de intervalos deseada.",
    ],
    definiciones=[dict(titulo="Amplitud y marca de clase", contenido=r"A=L_s-L_i\qquad x_i=\dfrac{L_i+L_s}{2}")],
    pasos=[
        r"Calcula el rango (máximo menos mínimo).",
        r"Divide por la cantidad de intervalos y redondea hacia arriba para obtener $A$.",
        r"Arma los intervalos desde el mínimo y calcula cada marca de clase.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula la amplitud y la marca de clase del intervalo $[150,155)$.",
             pasos=[r"$A=155-150=5$.", r"$x_i=\dfrac{150+155}{2}=152{,}5$."],
             resultado=r"$A=\ro{5}$ y $x_i=\ro{152{,}5}$"),
        dict(enunciado=r"Con intervalos $[150,155)$ y $[155,160)$, ¿en cuál se ubica el dato $155$?",
             pasos=[r"El primero excluye su límite superior $155$.", r"El segundo incluye su límite inferior $155$."],
             resultado=r"en \ro{$[155,160)$}"),
        dict(enunciado=r"Los puntajes de un curso van de $32$ a $78$. Se quieren $5$ intervalos de igual amplitud. ¿Qué amplitud conviene?",
             pasos=[r"Rango: $78-32=46$.", r"$46:5=9{,}2$; se redondea hacia arriba a $10$.",
                    r"Intervalos: $[32,42)$, $[42,52)$, …, $[72,82)$."],
             resultado=r"$A=\ro{10}$"),
    ],
    error_frecuente=r"Contar un dato en dos intervalos porque coincide con un límite. Solo pertenece al que lo incluye como límite inferior.",
    consejo=r"Revisa que el último intervalo contenga al dato máximo.",
)

B["1M-EST-AGRU-02"] = dict(
    objetivo="Construir e interpretar tablas de frecuencias con datos agrupados.",
    explicacion=[
        r"La tabla de datos agrupados tiene una fila por intervalo, con su marca de clase $x_i$, su \textbf{frecuencia "
        r"absoluta} $f_i$ (cuántos datos hay en el intervalo) y su \textbf{frecuencia acumulada} $F_i$ (cuántos datos hay "
        r"hasta ese intervalo, inclusive).",
        r"La última frecuencia acumulada siempre es el total $n$. La frecuencia acumulada permite responder preguntas del tipo "
        r"«¿cuántos datos son menores que…?».",
        r"También se pueden agregar frecuencias relativas $\dfrac{f_i}{n}$, que expresadas en porcentaje indican qué parte "
        r"del total está en cada intervalo.",
    ],
    definiciones=[dict(titulo="Columnas de la tabla", contenido=r"\text{Intervalo}\ \mid\ x_i\ \mid\ f_i\ \mid\ F_i")],
    pasos=[
        r"Cuenta cuántos datos hay en cada intervalo ($f_i$).",
        r"Acumula sumando las frecuencias anteriores ($F_i$).",
        r"Verifica que la última $F_i$ sea $n$.",
    ],
    ejemplos=[
        dict(enunciado=r"Observa la tabla de edades de $40$ personas: " + TABLA + r". ¿Cómo se obtuvo la columna $F_i$?",
             pasos=[r"$F_1=5$; $F_2=5+8=13$; $F_3=13+14=27$; $F_4=27+9=36$; $F_5=36+4=40$."],
             resultado=r"acumulando; la última $F_i$ es $\ro{40}$, el total"),
        dict(enunciado=r"Con la misma tabla, ¿cuántas personas tienen menos de $16$ años?",
             pasos=[r"Menos de $16$ son los tres primeros intervalos.", r"Se lee $F_3$."],
             resultado=r"\ro{$27$ personas}"),
        dict(enunciado=r"Con la misma tabla, ¿qué porcentaje tiene entre $12$ y $16$ años (sin incluir $16$)?",
             pasos=[r"$f_3=14$.", r"$\dfrac{14}{40}\cdot100=35\%$."],
             resultado=r"\ro{$35\%$}"),
    ],
    error_frecuente=r"Leer $f_i$ cuando se pregunta «cuántos tienen menos de…»: esa pregunta se responde con $F_i$.",
    consejo=r"«Menos de» o «hasta» suele pedir frecuencia acumulada.",
)

B["1M-EST-AGRU-03"] = dict(
    objetivo="Calcular la media de datos agrupados en intervalos.",
    explicacion=[
        r"Con datos agrupados no se conoce el valor exacto de cada dato. Para calcular la media se supone que todos los datos "
        r"de un intervalo valen su \textbf{marca de clase}.",
        r"Así, cada intervalo aporta $x_i\cdot f_i$ a la suma total, y la media es esa suma dividida por $n$. El resultado es "
        r"una \textbf{aproximación} de la media real.",
    ],
    definiciones=[dict(titulo="Media de datos agrupados", contenido=r"\bar x=\dfrac{\sum x_i\cdot f_i}{n}")],
    pasos=[
        r"Agrega a la tabla la columna $x_i\cdot f_i$.",
        r"Suma esa columna.",
        r"Divide por $n$.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula la media de edad con la tabla " + TABLA + r".",
             pasos=[r"$x_i\cdot f_i$: $6\cdot5=30$; $10\cdot8=80$; $14\cdot14=196$; $18\cdot9=162$; $22\cdot4=88$.",
                    r"Suma: $556$.", r"$\bar x=\dfrac{556}{40}=13{,}9$."],
             resultado=r"$\bar x=\ro{13{,}9}$ años"),
        dict(enunciado=r"Dos intervalos tienen marcas $5$ y $15$, con frecuencias $3$ y $7$. Calcula la media.",
             pasos=[r"$5\cdot3+15\cdot7=15+105=120$.", r"$\dfrac{120}{10}=12$."],
             resultado=r"$\bar x=\ro{12}$"),
        dict(enunciado=r"¿Por qué la media de datos agrupados es solo una aproximación?",
             pasos=[r"Se reemplaza cada dato por la marca de su intervalo, que puede no coincidir con el valor real."],
             resultado=r"porque \ro{se pierde el valor exacto de cada dato}"),
    ],
    error_frecuente=r"Dividir por la cantidad de intervalos en vez de por el total de datos $n$.",
    consejo=r"La media debe quedar dentro del rango de las marcas: úsalo para revisar.",
)

B["1M-EST-AGRU-04"] = dict(
    objetivo="Calcular la moda y la mediana de datos agrupados.",
    explicacion=[
        r"El \textbf{intervalo modal} es el de mayor frecuencia. Dentro de él, la moda se ajusta hacia el intervalo vecino "
        r"con más datos, usando las diferencias con la frecuencia anterior $f_a$ y la siguiente $f_b$.",
        r"El \textbf{intervalo mediano} es el primero cuya frecuencia acumulada alcanza $\dfrac n2$. La mediana se estima "
        r"\textbf{interpolando}: se calcula cuántos datos faltan para llegar a $\dfrac n2$ desde el inicio del intervalo "
        r"($\dfrac n2-F_a$) y se avanza esa fracción de la amplitud.",
        r"En las fórmulas, $L$ es el límite inferior del intervalo, $f_m$ su frecuencia, $F_a$ la acumulada anterior y $A$ la "
        r"amplitud.",
    ],
    definiciones=[dict(titulo="Moda y mediana",
                       contenido=r"Mo=L+\dfrac{f_m-f_a}{(f_m-f_a)+(f_m-f_b)}\cdot A\qquad Me=L+\dfrac{\frac{n}{2}-F_a}{f_m}\cdot A")],
    pasos=[
        r"Identifica el intervalo modal (mayor $f_i$) o el mediano (primera $F_i\ge\frac n2$).",
        r"Reemplaza los datos en la fórmula.",
        r"Comprueba que el resultado quede dentro del intervalo.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula la moda con la tabla " + TABLA + r".",
             pasos=[r"Intervalo modal: $[12,16)$, con $f_m=14$, $f_a=8$ y $f_b=9$.",
                    r"$Mo=12+\dfrac{6}{6+5}\cdot4=12+\dfrac{24}{11}\approx14{,}18$."],
             resultado=r"$Mo\approx\ro{14{,}18}$ años"),
        dict(enunciado=r"Con la misma tabla, calcula la mediana.",
             pasos=[r"$\dfrac n2=20$; la primera $F_i\ge20$ es $27$: intervalo $[12,16)$.",
                    r"$Me=12+\dfrac{20-13}{14}\cdot4=12+2=14$."],
             resultado=r"$Me=\ro{14}$ años"),
        dict(enunciado=r"Interpreta $Me=14$ en el contexto.",
             pasos=[r"La mediana deja la mitad de los datos a cada lado."],
             resultado=r"\ro{la mitad} de las personas tiene menos de $14$ años"),
    ],
    error_frecuente=r"Usar en la mediana la frecuencia acumulada del propio intervalo en lugar de la del anterior ($F_a$).",
    consejo=r"La moda y la mediana siempre deben quedar dentro del intervalo elegido.",
)

B["1M-EST-AGRU-05"] = dict(
    objetivo="Calcular cuartiles y percentiles de datos agrupados.",
    explicacion=[
        r"Las medidas de posición de datos agrupados se calculan igual que la mediana, pero con otra posición. Para el "
        r"cuantil $k$ de un total de $K$ partes ($K=4$ en cuartiles, $10$ en deciles, $100$ en percentiles), la posición es "
        r"$k\cdot\dfrac nK$.",
        r"Se busca el intervalo cuya frecuencia acumulada alcanza esa posición y se interpola dentro de él.",
        r"Por ejemplo, $Q_1$ tiene posición $\dfrac n4$ y $Q_3$ tiene posición $\dfrac{3n}{4}$.",
    ],
    definiciones=[dict(titulo="Medida de posición", contenido=r"P=L+\dfrac{k\cdot\frac{n}{K}-F_a}{f_i}\cdot A")],
    pasos=[
        r"Calcula la posición $k\cdot\dfrac nK$.",
        r"Ubica el intervalo con la frecuencia acumulada.",
        r"Interpola con la fórmula.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $Q_3$ con la tabla " + TABLA + r".",
             pasos=[r"Posición: $\dfrac{3\cdot40}{4}=30$; primera $F_i\ge30$ es $36$: intervalo $[16,20)$.",
                    r"$Q_3=16+\dfrac{30-27}{9}\cdot4\approx17{,}33$."],
             resultado=r"$Q_3\approx\ro{17{,}33}$ años"),
        dict(enunciado=r"Con la misma tabla, calcula $Q_1$.",
             pasos=[r"Posición $10$; primera $F_i\ge10$ es $13$: intervalo $[8,12)$.", r"$Q_1=8+\dfrac{10-5}{8}\cdot4=10{,}5$."],
             resultado=r"$Q_1=\ro{10{,}5}$ años"),
        dict(enunciado=r"Con la misma tabla, calcula el percentil $90$.",
             pasos=[r"Posición: $90\cdot\dfrac{40}{100}=36$; está en $[16,20)$, con $F=36$.",
                    r"$P_{90}=16+\dfrac{36-27}{9}\cdot4=20$."],
             resultado=r"$P_{90}=\ro{20}$ años"),
    ],
    error_frecuente=r"Calcular la posición con $\dfrac{n+1}{4}$ como en datos no agrupados; en datos agrupados se usa $\dfrac n4$.",
    consejo=r"$Q_1\le Me\le Q_3$: si no se cumple, revisa los cálculos.",
)

B["1M-EST-AGRU-06"] = dict(
    objetivo="Interpretar histogramas y ojivas, y relacionar la forma de la distribución con las medidas de tendencia central.",
    explicacion=[
        r"El \textbf{histograma} es un gráfico de barras \textbf{contiguas}: cada barra ocupa el ancho de un intervalo y su "
        r"altura es la frecuencia. La \textbf{ojiva} es una línea que une los puntos (límite superior, frecuencia acumulada) "
        r"y permite leer cuántos datos son menores que un valor.",
        r"La forma del histograma da información. Si es \textbf{simétrico}, la media, la mediana y la moda son parecidas. Si "
        r"tiene una \textbf{cola a la derecha} (pocos valores muy altos), esos valores «tiran» la media hacia arriba y "
        r"$\bar x>Me$; con cola a la izquierda, $\bar x<Me$.",
        r"Por eso, en distribuciones asimétricas, como los ingresos, la mediana representa mejor al dato típico.",
    ],
    definiciones=[dict(titulo="Asimetría", contenido=r"\text{cola a la derecha: }\bar x>Me\qquad\text{cola a la izquierda: }\bar x<Me")],
    pasos=[
        r"Observa dónde está la barra más alta y hacia dónde se extiende la cola.",
        r"Relaciona la cola con la posición de la media respecto de la mediana.",
        r"En la ojiva, lee la frecuencia acumulada en el valor pedido.",
    ],
    ejemplos=[
        dict(enunciado=r"El histograma de los ingresos de una población tiene la mayoría de los datos a la izquierda y una cola larga a la derecha. ¿Qué relación hay entre media y mediana?",
             pasos=[r"Unos pocos ingresos muy altos elevan la media.", r"La mediana no se ve afectada por esos extremos."],
             resultado=r"la \ro{media es mayor que la mediana}"),
        dict(enunciado=r"En la ojiva de la tabla de edades, ¿qué valor se lee en $16$ años?",
             pasos=[r"El punto de la ojiva en el límite $16$ es la frecuencia acumulada hasta ese límite."],
             resultado=r"$F=\ro{27}$: hay $27$ personas menores de $16$ años"),
        dict(enunciado=r"En un histograma simétrico, la media es $50$. ¿Cuánto vale aproximadamente la mediana?",
             pasos=[r"En una distribución simétrica, media y mediana coinciden aproximadamente."],
             resultado=r"\ro{cerca de $50$}"),
    ],
    error_frecuente=r"Dejar espacios entre las barras del histograma: los intervalos son contiguos.",
    consejo=r"La media «sigue» a la cola: se desplaza hacia donde están los valores extremos.",
)
