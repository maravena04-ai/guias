"""Teoría ampliada 8B-EST-POS (Medidas de posición)."""

CONTENIDO = "8B-EST-POS"
CARPETA = "contenido/datos/8B/posicion"

B = {}

B["8B-EST-POS-01"] = dict(
    objetivo="Calcular e interpretar los cuartiles de un conjunto de datos.",
    explicacion=[
        r"Las \textbf{medidas de posición} indican qué lugar ocupa un valor respecto del resto de los datos. Los "
        r"\textbf{cuartiles} dividen los datos \textbf{ordenados} en cuatro partes con la misma cantidad de datos.",
        r"$Q_1$ deja bajo él el $25\%$ de los datos, $Q_2$ (que es la mediana) el $50\%$ y $Q_3$ el $75\%$. Para ubicarlos se "
        r"calcula su posición con $i\cdot\dfrac{n+1}{4}$, donde $n$ es la cantidad de datos.",
        r"Si la posición es un número entero, el cuartil es el dato que está en ese lugar. Si es decimal (por ejemplo "
        r"$2{,}5$), el cuartil está entre dos datos consecutivos y se toma el promedio de ellos.",
    ],
    definiciones=[dict(titulo="Posición del cuartil", contenido=r"\text{posición de }Q_i=i\cdot\dfrac{n+1}{4}")],
    pasos=[
        r"Ordena los datos de menor a mayor.",
        r"Calcula la posición del cuartil.",
        r"Ubica el dato (o el promedio de los dos datos vecinos si la posición termina en $,5$) e interprétalo.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $Q_1$ para los datos $12$; $15$; $18$; $20$; $21$; $25$; $28$; $30$; $33$.",
             pasos=[r"$n=9$. Posición: $1\cdot\dfrac{10}{4}=2{,}5$.", r"Está entre el $2.^\circ$ dato ($15$) y el $3.^\circ$ ($18$).",
                    r"$Q_1=\dfrac{15+18}{2}=16{,}5$."],
             resultado=r"$Q_1=\ro{16{,}5}$: el $25\%$ de los datos es menor o igual que $16{,}5$"),
        dict(enunciado=r"Con los mismos datos, calcula $Q_2$ y $Q_3$.",
             pasos=[r"$Q_2$: posición $5$, el quinto dato es $21$.", r"$Q_3$: posición $7{,}5$, entre $28$ y $30$: $29$."],
             resultado=r"$Q_2=\ro{21}$ y $Q_3=\ro{29}$"),
        dict(enunciado=r"Las notas de un curso tienen $Q_3=6{,}1$. Interpreta este valor.",
             pasos=[r"$Q_3$ deja bajo él el $75\%$ de los datos."],
             resultado=r"el \ro{$75\%$} tiene nota $6{,}1$ o menos; el $25\%$ tiene más"),
    ],
    error_frecuente=r"Calcular la posición sin ordenar antes los datos: los cuartiles solo tienen sentido con datos ordenados.",
    consejo=r"$Q_2$ siempre coincide con la mediana: úsalo para comprobar tus cálculos.",
)

B["8B-EST-POS-02"] = dict(
    objetivo="Calcular e interpretar percentiles, deciles y quintiles.",
    explicacion=[
        r"Así como los cuartiles dividen los datos en $4$ partes, los \textbf{quintiles} los dividen en $5$, los "
        r"\textbf{deciles} en $10$ y los \textbf{percentiles} en $100$. El percentil $P_k$ deja bajo él el $k\%$ de los datos.",
        r"Hay equivalencias útiles: $Q_1=P_{25}$, $Me=Q_2=D_5=P_{50}$, $Q_3=P_{75}$ y $D_1=P_{10}$.",
        r"Estas medidas se usan mucho: los puntajes de la PAES se informan con percentiles, las curvas de crecimiento infantil "
        r"usan percentiles y las ayudas sociales se asignan por quintiles de ingreso.",
    ],
    definiciones=[dict(titulo="Posición", contenido=r"\text{posición}=i\cdot\dfrac{n+1}{k}\qquad k=100\ (P_i),\ 10\ (D_i),\ 5\ (\text{quintil } i)")],
    pasos=[
        r"Ordena los datos.",
        r"Calcula la posición con la fórmula según el tipo de medida.",
        r"Ubica el dato e interpreta con el porcentaje correspondiente.",
    ],
    ejemplos=[
        dict(enunciado=r"En una prueba, el percentil $90$ es $720$ puntos. Interpreta este valor.",
             pasos=[r"$P_{90}$ deja bajo él el $90\%$ de los datos."],
             resultado=r"el \ro{$90\%$} obtuvo $720$ puntos o menos; solo el $10\%$ superó ese puntaje"),
        dict(enunciado=r"En un conjunto de $n=19$ datos ordenados, ¿qué lugar ocupa el decil $D_3$?",
             pasos=[r"Posición: $3\cdot\dfrac{19+1}{10}=3\cdot2=6$."],
             resultado=r"el \ro{sexto dato}"),
        dict(enunciado=r"Una familia está en el primer quintil de ingresos. ¿Qué significa?",
             pasos=[r"El primer quintil reúne al $20\%$ de menores ingresos."],
             resultado=r"está en el \ro{$20\%$ de menores ingresos}"),
    ],
    error_frecuente=r"Confundir percentil con porcentaje de respuestas correctas. Estar en el percentil $80$ no significa "
                    r"tener el $80\%$ de logro, sino superar o igualar al $80\%$ del grupo.",
    consejo=r"Traduce cualquier medida de posición a percentil: $D_3=P_{30}$, quintil $2=P_{40}$.",
)

B["8B-EST-POS-03"] = dict(
    objetivo="Calcular medidas de posición a partir de tablas de frecuencia.",
    explicacion=[
        r"Cuando los datos están en una tabla de frecuencias, no hace falta escribirlos todos. Se agrega la columna de "
        r"\textbf{frecuencia absoluta acumulada} $F_i$, que indica cuántos datos hay hasta ese valor inclusive.",
        r"Se calcula la posición de la medida y se busca el \textbf{primer} valor de $F_i$ que es mayor o igual a esa "
        r"posición. El dato de esa fila es la medida buscada.",
        r"Por ejemplo, si $F$ pasa de $3$ a $9$ en la fila del valor $1$, los datos que están entre el lugar $4$ y el $9$ "
        r"valen todos $1$.",
    ],
    definiciones=[dict(titulo="Regla", contenido=r"\text{primer }F_i\ \ge\ \text{posición}")],
    pasos=[
        r"Completa la columna de frecuencia acumulada $F_i$.",
        r"Calcula la posición de la medida.",
        r"Busca la primera fila cuya $F_i$ alcanza la posición y lee el valor.",
    ],
    ejemplos=[
        dict(enunciado=r"En una encuesta a $23$ familias sobre su número de hijos, la frecuencia acumulada es $3$, $9$, $17$, "
                       r"$21$, $23$ para $0$, $1$, $2$, $3$ y $4$ hijos. Calcula $Q_1$.",
             pasos=[r"Posición: $1\cdot\dfrac{24}{4}=6$.", r"El primer $F_i\ge6$ es $9$, en la fila de $1$ hijo."],
             resultado=r"$Q_1=\ro{1}$ hijo"),
        dict(enunciado=r"Con la misma tabla, calcula la mediana.",
             pasos=[r"Posición: $2\cdot\dfrac{24}{4}=12$.", r"El primer $F_i\ge12$ es $17$, en la fila de $2$ hijos."],
             resultado=r"$Me=\ro{2}$ hijos"),
        dict(enunciado=r"Con la misma tabla, calcula $Q_3$.",
             pasos=[r"Posición: $3\cdot\dfrac{24}{4}=18$.", r"El primer $F_i\ge18$ es $21$, en la fila de $3$ hijos."],
             resultado=r"$Q_3=\ro{3}$ hijos"),
    ],
    error_frecuente=r"Buscar la posición en la columna de frecuencia absoluta $f_i$ en vez de la acumulada $F_i$.",
    consejo=r"La última frecuencia acumulada debe ser igual a $n$: si no, revisa la suma.",
)

B["8B-EST-POS-04"] = dict(
    objetivo="Construir e interpretar diagramas de cajón.",
    explicacion=[
        r"El \textbf{diagrama de cajón} (o de caja y bigotes) resume un conjunto de datos con cinco valores: el mínimo, $Q_1$, "
        r"la mediana, $Q_3$ y el máximo. La caja va de $Q_1$ a $Q_3$, con una línea en la mediana, y los «bigotes» llegan "
        r"hasta el mínimo y el máximo.",
        r"Cada una de las cuatro partes (bigote izquierdo, dos mitades de la caja, bigote derecho) contiene el $25\%$ de los "
        r"datos. La caja contiene el $50\%$ central y su largo es el \textbf{rango intercuartílico} $RIC=Q_3-Q_1$.",
        r"Una parte más larga no significa más datos, sino que esos datos están \textbf{más dispersos}.",
    ],
    definiciones=[dict(titulo="Rango intercuartílico", contenido=r"RIC=Q_3-Q_1\qquad\text{Rango}=\text{máx}-\text{mín}")],
    pasos=[
        r"Calcula los cinco valores: mínimo, $Q_1$, $Me$, $Q_3$ y máximo.",
        r"Dibuja la caja de $Q_1$ a $Q_3$ con la mediana y agrega los bigotes.",
        r"Calcula $RIC$ y rango e interpreta.",
    ],
    ejemplos=[
        dict(enunciado=r"Un diagrama de cajón tiene mínimo $10$, $Q_1=16{,}5$, $Me=21$, $Q_3=29$ y máximo $33$. Calcula el $RIC$ y el rango.",
             pasos=[r"$RIC=29-16{,}5=12{,}5$.", r"Rango $=33-10=23$."],
             resultado=r"$RIC=\ro{12{,}5}$ y rango \ro{$23$}"),
        dict(enunciado=r"En el mismo diagrama, ¿qué porcentaje de los datos está entre $Q_1$ y el máximo?",
             pasos=[r"Desde $Q_1$ hasta el máximo hay tres de las cuatro partes.", r"$3\cdot25\%=75\%$."],
             resultado=r"el \ro{$75\%$}"),
        dict(enunciado=r"En un diagrama, el bigote derecho es mucho más largo que el izquierdo. ¿Significa que hay más datos a la derecha?",
             pasos=[r"Cada bigote contiene el $25\%$ de los datos.", r"Un bigote largo indica datos más dispersos."],
             resultado=r"\ro{no}: hay la misma cantidad, pero más dispersa"),
    ],
    error_frecuente=r"Creer que la parte más larga de la caja tiene más datos. Todas las partes tienen el $25\%$.",
    consejo=r"Lee el diagrama de izquierda a derecha: mín, $Q_1$, $Me$, $Q_3$, máx.",
)

B["8B-EST-POS-05"] = dict(
    objetivo="Comparar dos o más poblaciones con diagramas de cajón y medidas de posición.",
    explicacion=[
        r"Para comparar grupos se dibujan sus diagramas de cajón sobre un \textbf{mismo eje}. Así se ve de inmediato cuál "
        r"tiene valores más altos y cuál es más homogéneo.",
        r"La \textbf{mediana} indica el centro: el grupo con mayor mediana tiene, en general, valores más altos. El "
        r"\textbf{rango intercuartílico} indica la dispersión del $50\%$ central: el grupo con mayor $RIC$ es más disperso o "
        r"heterogéneo.",
        r"También se pueden comparar porcentajes: si $Q_1$ de un grupo es mayor que $Q_3$ del otro, el $75\%$ del primero "
        r"supera al $75\%$ del segundo.",
    ],
    definiciones=[dict(titulo="Comparación", contenido=r"\text{mayor mediana: valores más altos}\qquad\text{mayor }RIC\text{: más dispersión}")],
    pasos=[
        r"Compara las medianas para el nivel general.",
        r"Compara los $RIC$ (o el largo de las cajas) para la dispersión.",
        r"Concluye en el contexto del problema.",
    ],
    ejemplos=[
        dict(enunciado=r"En una prueba, el curso A tiene mediana $55$ puntos y el curso B, $45$. ¿Qué curso obtuvo mejores resultados?",
             pasos=[r"La mediana de A es mayor: la mitad de A supera los $55$ puntos, mientras que la mitad de B no supera los $45$."],
             resultado=r"el \ro{curso A} tiene puntajes más altos"),
        dict(enunciado=r"El curso A tiene $RIC=10$ y el curso B, $RIC=25$. ¿Cuál es más disperso?",
             pasos=[r"El $50\%$ central de B se reparte en un intervalo más largo."],
             resultado=r"el \ro{curso B} es más disperso; A es más homogéneo"),
        dict(enunciado=r"En el grupo X, $Q_1=60$. En el grupo Y, $Q_3=58$. Compara.",
             pasos=[r"El $75\%$ de X está sobre $60$.", r"El $75\%$ de Y está bajo $58$."],
             resultado=r"\ro{X tiene valores claramente más altos} que Y"),
    ],
    error_frecuente=r"Comparar solo los máximos. Un valor extremo no representa al grupo; la mediana es más confiable.",
    consejo=r"Dibuja los diagramas uno sobre otro con la misma escala antes de comparar.",
)

B["8B-EST-POS-06"] = dict(
    objetivo="Elegir el gráfico adecuado para un conjunto de datos y detectar gráficos engañosos.",
    explicacion=[
        r"Un mismo conjunto de datos puede representarse con distintos gráficos, y cada uno tiene su fortaleza: las barras "
        r"comparan categorías, el circular muestra partes de un total, el de líneas muestra cambios en el tiempo y el de "
        r"cajón resume la distribución.",
        r"Un gráfico puede \textbf{engañar}, a propósito o sin querer, si el eje vertical no parte en $0$ (exagera "
        r"diferencias), si la escala no es uniforme, si se usan dibujos que crecen en dos dimensiones (el área crece más que "
        r"el dato) o si se comparan grupos de tamaños muy distintos sin usar porcentajes.",
        r"Antes de sacar conclusiones, hay que revisar los ejes, la escala y la fuente de los datos.",
    ],
    pasos=[
        r"Revisa dónde parte el eje vertical y si la escala es uniforme.",
        r"Compara los valores numéricos, no solo la altura visual.",
        r"Decide si el gráfico representa bien la información o la exagera.",
    ],
    ejemplos=[
        dict(enunciado=r"Las ventas de A son $90$ y las de B son $100$. En un gráfico de barras, el eje vertical parte en $80$. "
                       r"¿Qué impresión da y cuál es la realidad?",
             pasos=[r"Visualmente, A mide $10$ y B mide $20$: B parece el doble.", r"En realidad $\dfrac{100}{90}\approx1{,}11$."],
             resultado=r"parece el \ro{doble}, pero B vende solo \ro{$\approx11\%$ más}"),
        dict(enunciado=r"Para representar que una producción se duplicó, se dibuja un saco con el doble de alto y el doble de "
                       r"ancho. ¿Cuántas veces mayor se ve?",
             pasos=[r"El área se multiplica por $2\cdot2=4$."],
             resultado=r"se ve \ro{$4$ veces} mayor, aunque el dato solo se duplicó"),
        dict(enunciado=r"¿Qué gráfico conviene para mostrar la temperatura de una ciudad durante una semana?",
             pasos=[r"Es una variable que cambia en el tiempo."],
             resultado=r"un \ro{gráfico de líneas}"),
    ],
    error_frecuente=r"Sacar conclusiones mirando solo la altura de las barras sin leer los números del eje.",
    consejo=r"Ante un gráfico sorprendente, pregúntate: ¿dónde parte el eje?",
)
