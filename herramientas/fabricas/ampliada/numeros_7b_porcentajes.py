"""Teoría ampliada 7B-NUM-PORC (Porcentajes)."""

CONTENIDO = "7B-NUM-PORC"
CARPETA = "contenido/numeros/7B/porcentajes"

B = {}

B["7B-NUM-PORC-01"] = dict(
    objetivo="Representar porcentajes en cuadrículas y barras, entendiendo el $100\\%$ como el total.",
    explicacion=[
        r"\textbf{Porcentaje} significa «por cada cien». El $p\%$ de un total es la parte que se obtiene al dividir el total "
        r"en $100$ partes iguales y tomar $p$ de ellas. Por eso el $100\%$ representa siempre el \textbf{total completo}.",
        r"Una cuadrícula de $10\times10$ tiene $100$ cuadrados: cada uno representa el $1\%$ y cada fila o columna el "
        r"$10\%$. En una barra dividida en $10$ partes iguales, cada parte es el $10\%$; dividida en $4$, cada parte es "
        r"el $25\%$.",
        r"Como la parte pintada y la no pintada forman el total, sus porcentajes suman $100\%$.",
    ],
    definiciones=[dict(titulo="Porcentaje", contenido=r"p\%=\dfrac{p}{100}\qquad100\%=\text{el total}")],
    pasos=[
        r"Identifica en cuántas partes iguales está dividido el total.",
        r"Calcula qué porcentaje representa cada parte ($100\%$ dividido en esa cantidad de partes).",
        r"Multiplica por la cantidad de partes pintadas.",
    ],
    ejemplos=[
        dict(enunciado=r"¿Qué porcentaje está pintado? \quad [[fig:7B-NUM-PORC-F001]]",
             pasos=[r"La cuadrícula tiene $100$ cuadrados: cada uno es el $1\%$.",
                    r"Hay $4$ filas completas ($40$ cuadrados) y $2$ cuadrados más: $42$ en total."],
             resultado=r"está pintado el \ro{$42\%$}"),
        dict(enunciado=r"¿Qué porcentaje de la barra está pintado? \quad [[fig:7B-NUM-PORC-F002]]",
             pasos=[r"La barra tiene $10$ partes iguales: cada una es $100\%:10=10\%$.",
                    r"Hay $3$ partes pintadas: $3\cdot10\%$."],
             resultado=r"\ro{$30\%$}"),
        dict(enunciado=r"En una cuadrícula de $100$ cuadros hay $13$ sin pintar. ¿Qué porcentaje está pintado?",
             pasos=[r"Los cuadros sin pintar son el $13\%$.",
                    r"Pintado y sin pintar suman el $100\%$: $100\%-13\%$."],
             resultado=r"\ro{$87\%$}"),
    ],
    error_frecuente=r"Contar las partes pintadas y ponerles el signo $\%$ sin mirar en cuántas partes está dividido el "
                    r"total: $3$ partes de $10$ son el $30\%$, no el $3\%$.",
    consejo=r"Pregúntate siempre «¿cuánto vale cada parte?»: en $100$ partes, $1\%$; en $10$, $10\%$; en $4$, $25\%$; en "
            r"$5$, $20\%$.",
)

B["7B-NUM-PORC-02"] = dict(
    objetivo="Transformar entre porcentaje, fracción y número decimal.",
    explicacion=[
        r"Un porcentaje es una fracción de denominador $100$: $p\%=\dfrac{p}{100}$. Por eso se puede escribir como "
        r"\textbf{fracción} (y simplificarla) o como \textbf{decimal} (dividiendo por $100$, es decir, corriendo la coma "
        r"dos lugares a la izquierda).",
        r"Para pasar una fracción a porcentaje se amplifica (o se divide) hasta obtener denominador $100$; para pasar un "
        r"decimal a porcentaje se multiplica por $100$ (se corre la coma dos lugares a la derecha).",
        r"Las tres formas representan el mismo número: $25\%$, $\dfrac{1}{4}$ y $0{,}25$ son lo mismo.",
    ],
    definiciones=[dict(titulo="Equivalencias",
                       contenido=r"25\%=\dfrac{25}{100}=\dfrac{1}{4}=0{,}25\qquad\dfrac{3}{5}=\dfrac{60}{100}=60\%")],
    pasos=[
        r"Porcentaje $\to$ fracción: escribe sobre $100$ y simplifica.",
        r"Porcentaje $\to$ decimal: divide por $100$.",
        r"Fracción o decimal $\to$ porcentaje: lleva a denominador $100$ o multiplica por $100$.",
    ],
    ejemplos=[
        dict(enunciado=r"Escribe $12\%$ como fracción irreductible y como decimal.",
             pasos=[r"$12\%=\dfrac{12}{100}$, y simplificando por $4$: $\dfrac{3}{25}$.",
                    r"Como decimal: $12:100=0{,}12$."],
             resultado=r"$12\%=\ro{\dfrac{3}{25}}=\ro{0{,}12}$"),
        dict(enunciado=r"Escribe $\dfrac{7}{20}$ como porcentaje.",
             pasos=[r"$100:20=5$: amplificamos por $5$.", r"$\dfrac{7\cdot5}{20\cdot5}=\dfrac{35}{100}$."],
             resultado=r"$\dfrac{7}{20}=\ro{35\%}$"),
        dict(enunciado=r"Escribe $0{,}045$ como porcentaje.",
             pasos=[r"Se multiplica por $100$: la coma se corre dos lugares a la derecha.", r"$0{,}045\cdot100=4{,}5$."],
             resultado=r"$0{,}045=\ro{4{,}5\%}$"),
    ],
    error_frecuente=r"Escribir $0{,}5=5\%$. Al multiplicar por $100$, $0{,}5$ es $50\%$ (la mitad); el $5\%$ es $0{,}05$.",
    consejo=r"Usa la mitad como control: $50\%=0{,}5=\dfrac{1}{2}$. Un porcentaje menor que $50\%$ debe dar un decimal "
            r"menor que $0{,}5$.",
)

B["7B-NUM-PORC-03"] = dict(
    objetivo="Calcular porcentajes de referencia ($50\\%$, $25\\%$, $20\\%$, $10\\%$ y $1\\%$) mediante divisiones.",
    explicacion=[
        r"Algunos porcentajes corresponden a fracciones sencillas, así que se calculan con una sola división: el $50\%$ es "
        r"$\dfrac{1}{2}$ (la mitad), el $25\%$ es $\dfrac{1}{4}$ (la cuarta parte), el $20\%$ es $\dfrac{1}{5}$, el $10\%$ "
        r"es $\dfrac{1}{10}$ y el $1\%$ es $\dfrac{1}{100}$.",
        r"Estos porcentajes «de referencia» son la base del cálculo mental: a partir de ellos se pueden obtener muchos "
        r"otros sumando, restando o multiplicando.",
    ],
    definiciones=[dict(titulo="Porcentajes de referencia",
                       contenido=r"50\%=\dfrac12\qquad25\%=\dfrac14\qquad20\%=\dfrac15\qquad10\%=\dfrac{1}{10}\qquad"
                                 r"1\%=\dfrac{1}{100}")],
    pasos=[
        r"Identifica a qué fracción corresponde el porcentaje.",
        r"Divide la cantidad por el denominador de esa fracción.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula el $50\%$ de $86$.",
             pasos=[r"$50\%=\dfrac{1}{2}$: se calcula la mitad.", r"$86:2=43$."],
             resultado=r"\ro{$43$}"),
        dict(enunciado=r"Calcula el $25\%$ de $360$.",
             pasos=[r"$25\%=\dfrac{1}{4}$: se divide por $4$.", r"$360:4=90$."],
             resultado=r"\ro{$90$}"),
        dict(enunciado=r"Calcula el $10\%$ y el $1\%$ de $4{.}500$.",
             pasos=[r"$10\%$: se divide por $10$, $4{.}500:10=450$.",
                    r"$1\%$: se divide por $100$, $4{.}500:100=45$."],
             resultado=r"$10\%=\ro{450}$ y $1\%=\ro{45}$"),
    ],
    error_frecuente=r"Calcular el $25\%$ dividiendo por $25$. El $25\%$ es la cuarta parte: se divide por $4$. Dividir "
                    r"por $25$ da el $4\%$.",
    consejo=r"El $10\%$ se obtiene corriendo la coma un lugar a la izquierda: $10\%$ de $73{,}5$ es $7{,}35$.",
)

B["7B-NUM-PORC-04"] = dict(
    objetivo="Calcular mentalmente porcentajes combinando los porcentajes de referencia.",
    explicacion=[
        r"Muchos porcentajes se pueden descomponer en porcentajes de referencia. Por ejemplo: el $5\%$ es la mitad del "
        r"$10\%$; el $30\%$ es el triple del $10\%$; el $15\%$ es $10\%+5\%$; el $75\%$ es $50\%+25\%$; el $90\%$ es "
        r"$100\%-10\%$.",
        r"La estrategia funciona porque el porcentaje de una cantidad se reparte: el $15\%$ de una cantidad es la suma del "
        r"$10\%$ y del $5\%$ de esa misma cantidad.",
    ],
    pasos=[
        r"Calcula el $10\%$ (o el $50\%$, $25\%$) de la cantidad.",
        r"Escribe el porcentaje pedido como suma, resta o múltiplo de porcentajes de referencia.",
        r"Combina los resultados.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula el $30\%$ de $240$.",
             pasos=[r"$10\%$ de $240=24$.", r"$30\%=3\cdot10\%$: $3\cdot24=72$."],
             resultado=r"\ro{$72$}"),
        dict(enunciado=r"Calcula el $15\%$ de $80$.",
             pasos=[r"$10\%$ de $80=8$; $5\%$ es la mitad: $4$.", r"$15\%=10\%+5\%$: $8+4=12$."],
             resultado=r"\ro{$12$}"),
        dict(enunciado=r"Calcula el $95\%$ de $600$.",
             pasos=[r"$5\%$ de $600$: $10\%=60$, su mitad es $30$.", r"$95\%=100\%-5\%$: $600-30=570$."],
             resultado=r"\ro{$570$}"),
    ],
    error_frecuente=r"Sumar los porcentajes a la cantidad: el $15\%$ de $80$ no es $80+15$. Primero se calcula cuánto "
                    r"vale el $10\%$ y el $5\%$ de $80$.",
    consejo=r"Busca siempre el camino más corto: el $75\%$ es más fácil como $100\%-25\%$ que como $7\cdot10\%+5\%$.",
)

B["7B-NUM-PORC-05"] = dict(
    objetivo="Calcular el porcentaje de una cantidad usando fracciones o decimales.",
    explicacion=[
        r"Calcular el $p\%$ de una cantidad $C$ es calcular la fracción $\dfrac{p}{100}$ de $C$, es decir, "
        r"$\dfrac{p}{100}\cdot C$. Se puede hacer de tres maneras equivalentes:",
        r"\textbf{con la fracción decimal}: $\dfrac{p\cdot C}{100}$; \textbf{con la fracción simplificada}: $25\%$ de "
        r"$80=\dfrac{1}{4}\cdot80$; o \textbf{con el decimal}: $30\%$ de $2{.}500=0{,}3\cdot2{.}500$. Conviene elegir la "
        r"que deje los cálculos más sencillos.",
    ],
    definiciones=[dict(titulo="Porcentaje de una cantidad",
                       contenido=r"p\%\text{ de }C=\dfrac{p}{100}\cdot C=\dfrac{p\cdot C}{100}")],
    pasos=[
        r"Escribe el porcentaje como fracción (simplificada si es posible) o como decimal.",
        r"Multiplica por la cantidad.",
        r"Revisa que el resultado tenga sentido (por ejemplo, el $30\%$ debe ser menos que la mitad).",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula el $30\%$ de $2{.}500$ usando decimales.",
             pasos=[r"$30\%=0{,}3$.", r"$0{,}3\cdot2{.}500=750$."],
             resultado=r"\ro{$750$}"),
        dict(enunciado=r"Calcula el $12\%$ de $250$.",
             pasos=[r"$\dfrac{12}{100}\cdot250=\dfrac{12\cdot250}{100}=\dfrac{3{.}000}{100}$.", r"$=30$."],
             resultado=r"\ro{$30$}"),
        dict(enunciado=r"En un colegio de $840$ estudiantes, el $35\%$ usa bicicleta. ¿Cuántos estudiantes son?",
             pasos=[r"$35\%=0{,}35$.", r"$0{,}35\cdot840=294$.",
                    r"Control: el $35\%$ es algo más que un tercio, y $840:3=280$; $294$ es razonable."],
             resultado=r"\ro{$294$ estudiantes}"),
    ],
    error_frecuente=r"Escribir $30\%$ como $0{,}03$. El $30\%$ es $\dfrac{30}{100}=0{,}30$; el $3\%$ es $0{,}03$.",
    consejo=r"Estima primero con un porcentaje de referencia cercano: así detectas si te equivocaste con la coma.",
)

B["7B-NUM-PORC-06"] = dict(
    objetivo="Resolver problemas de porcentaje planteando una proporción entre la parte y el total.",
    explicacion=[
        r"Un porcentaje expresa una \textbf{proporción}: la parte es al total como $p$ es a $100$. Esta igualdad de razones "
        r"permite encontrar cualquiera de los datos que falte: la parte, el total o el porcentaje.",
        r"Se puede organizar en una \textbf{tabla} de dos columnas (cantidad y porcentaje) o con la \textbf{regla de "
        r"tres}: se multiplica en cruz y se divide por el número que queda.",
    ],
    definiciones=[dict(titulo="Proporción del porcentaje", contenido=r"\dfrac{\text{parte}}{\text{total}}=\dfrac{p}{100}")],
    pasos=[
        r"Escribe la proporción $\dfrac{\text{parte}}{\text{total}}=\dfrac{p}{100}$ y ubica la incógnita $x$.",
        r"Multiplica en cruz.",
        r"Despeja $x$ dividiendo y comprueba.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula el $18\%$ de $350$ con una proporción.",
             pasos=[r"$\dfrac{x}{350}=\dfrac{18}{100}$.", r"$x=\dfrac{18\cdot350}{100}=\dfrac{6{.}300}{100}=63$."],
             resultado=r"\ro{$63$}"),
        dict(enunciado=r"Usa la tabla para calcular el $40\%$ de $65$. \quad [[fig:7B-NUM-PORC-F010]]",
             pasos=[r"$100\%\leftrightarrow65$; dividiendo por $10$: $10\%\leftrightarrow6{,}5$.",
                    r"Multiplicando por $4$: $40\%\leftrightarrow26$."],
             resultado=r"el $40\%$ de $65$ es \ro{$26$}"),
        dict(enunciado=r"Si el $45\%$ de una cantidad es $27$, ¿cuál es la cantidad?",
             pasos=[r"$\dfrac{27}{x}=\dfrac{45}{100}$.", r"$x=\dfrac{27\cdot100}{45}=\dfrac{2{.}700}{45}=60$.",
                    r"Comprobación: $0{,}45\cdot60=27$ \checkmark"],
             resultado=r"la cantidad es \ro{$60$}"),
    ],
    error_frecuente=r"Ubicar mal los datos en la proporción, por ejemplo $\dfrac{350}{x}=\dfrac{18}{100}$. La parte "
                    r"debe ir arriba en ambas razones y el total ($100\%$) abajo.",
    consejo=r"En la tabla, haz lo mismo en ambas columnas: si divides el $100\%$ por $10$, divide también la cantidad por $10$.",
)

B["7B-NUM-PORC-07"] = dict(
    objetivo="Calcular qué porcentaje representa una parte respecto de un total.",
    explicacion=[
        r"Para saber qué porcentaje es una parte de un total, se forma la fracción $\dfrac{\text{parte}}{\text{total}}$ y "
        r"se expresa en centésimos: se amplifica hasta denominador $100$ o se divide y se multiplica por $100$.",
        r"Si la parte es mayor que el total, el porcentaje resulta \textbf{mayor que $100\%$}. Esto ocurre, por ejemplo, "
        r"al comparar una cantidad nueva con una anterior que era menor.",
    ],
    definiciones=[dict(titulo="Porcentaje que representa una parte",
                       contenido=r"p=\dfrac{\text{parte}}{\text{total}}\cdot100")],
    pasos=[
        r"Identifica cuál es la parte y cuál es el total (la cantidad de referencia).",
        r"Escribe la fracción parte/total y simplifícala.",
        r"Multiplica por $100$ (o amplifica a denominador $100$).",
    ],
    ejemplos=[
        dict(enunciado=r"¿Qué porcentaje de $60$ es $15$?",
             pasos=[r"$\dfrac{15}{60}=\dfrac{1}{4}$.", r"$\dfrac{1}{4}\cdot100=25$."],
             resultado=r"\ro{$25\%$}"),
        dict(enunciado=r"En una prueba de $20$ preguntas, Tomás contestó bien $13$. ¿Qué porcentaje de logro obtuvo?",
             pasos=[r"$\dfrac{13}{20}$; para tener denominador $100$ se amplifica por $5$.", r"$\dfrac{65}{100}=65\%$."],
             resultado=r"\ro{$65\%$} de logro"),
        dict(enunciado=r"Una tienda vendió $120$ unidades este mes y $80$ el mes anterior. ¿Qué porcentaje de las ventas "
                       r"anteriores representan las de este mes?",
             pasos=[r"La referencia (total) es el mes anterior: $\dfrac{120}{80}=\dfrac{3}{2}=1{,}5$.",
                    r"$1{,}5\cdot100=150$."],
             resultado=r"\ro{$150\%$} (vendió la mitad más)"),
    ],
    error_frecuente=r"Invertir la fracción: $\dfrac{60}{15}\cdot100=400\%$. Si la parte es menor que el total, el "
                    r"porcentaje debe ser menor que $100\%$.",
    consejo=r"Lee la frase «¿qué porcentaje de \textbf{A} es \textbf{B}?»: \textbf{A} (lo que va después de «de») es el "
            r"total y va en el denominador.",
)

B["7B-NUM-PORC-08"] = dict(
    objetivo="Calcular el total conociendo una parte y el porcentaje que representa.",
    explicacion=[
        r"Si se sabe que cierta cantidad corresponde al $p\%$ del total, se puede reconstruir el total pasando primero por "
        r"un porcentaje sencillo: el $1\%$, el $10\%$ o el $25\%$, y luego multiplicando hasta llegar al $100\%$.",
        r"Por ejemplo, si el $20\%$ son $13$ personas, el $1\%$ es $13:20=0{,}65$ y el $100\%$ es $0{,}65\cdot100=65$. Lo "
        r"mismo se resume en la fórmula $\text{total}=\dfrac{\text{parte}}{p}\cdot100$.",
    ],
    definiciones=[dict(titulo="Cálculo del total", contenido=r"\text{total}=\dfrac{\text{parte}}{p}\cdot100")],
    pasos=[
        r"Identifica la parte conocida y su porcentaje.",
        r"Calcula el valor de un porcentaje sencillo ($1\%$, $10\%$ o $25\%$).",
        r"Multiplica para obtener el $100\%$ y comprueba.",
    ],
    ejemplos=[
        dict(enunciado=r"El $20\%$ de los asistentes a un taller son $13$ personas. ¿Cuántos asistentes hay?",
             pasos=[r"$20\%$ es $\dfrac{1}{5}$ del total: el total es $5$ veces la parte.", r"$5\cdot13=65$."],
             resultado=r"\ro{$65$ asistentes}"),
        dict(enunciado=r"El $75\%$ de una cantidad es $600$. ¿Cuál es la cantidad?",
             pasos=[r"$75\%=3\cdot25\%$: el $25\%$ es $600:3=200$.", r"$100\%=4\cdot25\%=4\cdot200=800$.",
                    r"Comprobación: $0{,}75\cdot800=600$ \checkmark"],
             resultado=r"\ro{$800$}"),
        dict(enunciado=r"Ana pagó $\$\,35{.}000$ de pie, que corresponde al $10\%$ del precio de una bicicleta. ¿Cuánto "
                       r"cuesta la bicicleta?",
             pasos=[r"El $10\%$ es $35{.}000$.", r"$100\%=10\cdot35{.}000=350{.}000$."],
             resultado=r"\ro{$\$\,350{.}000$}"),
    ],
    error_frecuente=r"Calcular el porcentaje de la parte en vez del total: el $75\%$ de $600$ es $450$, pero lo que se "
                    r"pide es el número cuyo $75\%$ es $600$. El total debe ser \textbf{mayor} que la parte.",
    consejo=r"Comprueba siempre calculando el porcentaje del total que obtuviste: debe devolver la parte conocida.",
)

B["7B-NUM-PORC-09"] = dict(
    objetivo="Interpretar y calcular porcentajes mayores que $100\\%$ y menores que $1\\%$.",
    explicacion=[
        r"Un porcentaje \textbf{mayor que $100\%$} representa \textbf{más que el total}: el $200\%$ es el doble, el "
        r"$150\%$ es una vez y media. Aparecen al comparar con una cantidad de referencia menor, por ejemplo en aumentos.",
        r"Un porcentaje \textbf{menor que $1\%$} representa una parte muy pequeña: el $0{,}5\%$ es la mitad del $1\%$. Se "
        r"usan, por ejemplo, en tasas de interés o en concentraciones.",
        r"Ambos se calculan igual que cualquier porcentaje: $p\%$ de $C=\dfrac{p}{100}\cdot C$.",
    ],
    definiciones=[dict(titulo="Interpretación",
                       contenido=r"p>100:\ \text{resultado mayor que }C\qquad p<1:\ \text{resultado menor que el }1\%"
                                 r"\text{ de }C")],
    pasos=[
        r"Escribe el porcentaje como decimal: $150\%=1{,}5$; $0{,}5\%=0{,}005$.",
        r"Multiplica por la cantidad.",
        r"Comprueba el tamaño: mayor que $C$ si $p>100$; muy pequeño si $p<1$.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula el $150\%$ de $60$.",
             pasos=[r"$150\%=1{,}5$: es una vez y media la cantidad.", r"$1{,}5\cdot60=90$ (el total $60$ más su mitad $30$)."],
             resultado=r"\ro{$90$}"),
        dict(enunciado=r"Calcula el $200\%$ de $35$.",
             pasos=[r"$200\%=2$: es el doble.", r"$2\cdot35=70$."],
             resultado=r"\ro{$70$}"),
        dict(enunciado=r"Calcula el $0{,}5\%$ de $1{.}000$.",
             pasos=[r"El $1\%$ de $1{.}000$ es $10$.", r"El $0{,}5\%$ es la mitad: $5$."],
             resultado=r"\ro{$5$}"),
    ],
    error_frecuente=r"Creer que un porcentaje no puede ser mayor que $100\%$. Sí puede, cuando la cantidad comparada supera "
                    r"a la de referencia; lo que no puede superar el $100\%$ es la parte de un total que se reparte.",
    consejo=r"Relaciona con frases cotidianas: «el doble» es $200\%$, «el triple» $300\%$, «la mitad más» $150\%$.",
)

B["7B-NUM-PORC-10"] = dict(
    objetivo="Comparar porcentajes, fracciones y cantidades expresándolos en una misma forma.",
    explicacion=[
        r"Para comparar números escritos de distinta manera (porcentaje, fracción o decimal), se escriben todos en la "
        r"\textbf{misma forma} y luego se comparan.",
        r"Para comparar grupos de distinto tamaño, no basta mirar las cantidades: hay que comparar los porcentajes, porque "
        r"expresan la parte en relación con su total. $18$ de $40$ y $15$ de $32$ no se comparan por $18>15$, sino por la "
        r"proporción que representan.",
        r"Una propiedad curiosa: el $a\%$ de $b$ es igual al $b\%$ de $a$, porque ambos valen $\dfrac{a\cdot b}{100}$.",
    ],
    pasos=[
        r"Elige una forma común (por ejemplo, porcentaje).",
        r"Transforma cada número o calcula el porcentaje de cada grupo.",
        r"Compara y responde según el contexto.",
    ],
    ejemplos=[
        dict(enunciado=r"¿Qué es mayor, $\dfrac{2}{5}$ o $45\%$?",
             pasos=[r"$\dfrac{2}{5}=\dfrac{40}{100}=40\%$.", r"$40\%<45\%$."],
             resultado=r"\ro{$45\%$} es mayor"),
        dict(enunciado=r"Compara el $30\%$ de $50$ con el $50\%$ de $30$.",
             pasos=[r"$30\%$ de $50=0{,}3\cdot50=15$.", r"$50\%$ de $30=30:2=15$."],
             resultado=r"son \ro{iguales}, ambos valen $15$"),
        dict(enunciado=r"En el curso A, $18$ de $40$ estudiantes practican deporte; en el B, $15$ de $32$. ¿En qué curso "
                       r"es mayor la proporción?",
             pasos=[r"A: $\dfrac{18}{40}=0{,}45=45\%$.", r"B: $\dfrac{15}{32}\approx0{,}469\approx46{,}9\%$.",
                    r"Aunque A tiene más deportistas, en B representan una parte mayor de su curso."],
             resultado=r"mayor proporción en el \ro{curso B}"),
    ],
    error_frecuente=r"Comparar solo las cantidades absolutas entre grupos de distinto tamaño. $18>15$, pero el curso A "
                    r"también es más grande.",
    consejo=r"Cuando los totales son distintos, la pregunta «¿dónde hay más?» casi siempre se responde con porcentajes.",
)

B["7B-NUM-PORC-11"] = dict(
    objetivo="Relacionar porcentajes con los ángulos de un gráfico circular.",
    explicacion=[
        r"En un \textbf{gráfico circular} el círculo completo representa el $100\%$ de los datos y mide $360^\circ$. Cada "
        r"sector es proporcional a la parte que representa.",
        r"Como $360^\circ:100=3{,}6^\circ$, cada $1\%$ corresponde a un ángulo de $3{,}6^\circ$. Para construir un sector "
        r"se multiplica el porcentaje por $3{,}6^\circ$; para leerlo, se divide el ángulo por $360^\circ$ y se multiplica "
        r"por $100$.",
        r"Algunos ángulos se reconocen a simple vista: $180^\circ$ es el $50\%$, $90^\circ$ (ángulo recto) es el $25\%$.",
    ],
    definiciones=[dict(titulo="Porcentaje y ángulo",
                       contenido=r"\text{ángulo}=p\cdot3{,}6^\circ\qquad p=\dfrac{\text{ángulo}}{360^\circ}\cdot100")],
    pasos=[
        r"Si tienes cantidades, calcula primero el porcentaje de cada categoría.",
        r"Multiplica cada porcentaje por $3{,}6^\circ$ para obtener el ángulo del sector.",
        r"Comprueba que los ángulos suman $360^\circ$ (y los porcentajes $100\%$).",
    ],
    ejemplos=[
        dict(enunciado=r"¿Qué ángulo corresponde a un sector del $35\%$?",
             pasos=[r"Cada $1\%$ son $3{,}6^\circ$.", r"$35\cdot3{,}6^\circ=126^\circ$."],
             resultado=r"\ro{$126^\circ$}"),
        dict(enunciado=r"Un sector mide $90^\circ$. ¿Qué porcentaje representa?",
             pasos=[r"$\dfrac{90}{360}=\dfrac{1}{4}$.", r"$\dfrac{1}{4}=25\%$."],
             resultado=r"\ro{$25\%$}"),
        dict(enunciado=r"De $200$ encuestados, $70$ prefieren fútbol. ¿Qué ángulo tendrá ese sector?",
             pasos=[r"$\dfrac{70}{200}=\dfrac{35}{100}=35\%$.", r"$35\cdot3{,}6^\circ=126^\circ$."],
             resultado=r"\ro{$126^\circ$}"),
    ],
    error_frecuente=r"Usar la cantidad como si fuera el ángulo: $70$ personas no son $70^\circ$. Primero hay que calcular "
                    r"qué parte del total representan.",
    consejo=r"Si los porcentajes redondeados no suman exactamente $100\%$, ajusta el sector más grande para cerrar el círculo.",
)

B["7B-NUM-PORC-12"] = dict(
    objetivo="Calcular precios con aumentos y descuentos porcentuales.",
    explicacion=[
        r"En un \textbf{descuento} del $p\%$ se resta al precio el $p\%$ de ese precio. En un \textbf{aumento} del $p\%$ se "
        r"suma el $p\%$ del precio.",
        r"También se puede calcular directamente el precio final: con un descuento del $25\%$ se paga el $75\%$ del precio "
        r"($100\%-25\%$); con un aumento del $10\%$ se paga el $110\%$ ($100\%+10\%$). Esta forma ahorra un paso.",
    ],
    definiciones=[dict(titulo="Precio final",
                       contenido=r"\text{descuento de }p\%:\ C\cdot\dfrac{100-p}{100}\qquad"
                                 r"\text{aumento de }p\%:\ C\cdot\dfrac{100+p}{100}")],
    pasos=[
        r"Calcula el monto del descuento o del aumento ($p\%$ del precio).",
        r"Réstalo o súmalo al precio original.",
        r"Comprueba con el camino directo: $(100\mp p)\%$ del precio.",
    ],
    ejemplos=[
        dict(enunciado=r"Una polera de $\$\,12{.}000$ tiene $25\%$ de descuento. ¿Cuánto se paga?",
             pasos=[r"Descuento: $25\%$ de $12{.}000=12{.}000:4=3{.}000$.", r"Precio final: $12{.}000-3{.}000=9{.}000$.",
                    r"Comprobación: $75\%$ de $12{.}000=0{,}75\cdot12{.}000=9{.}000$ \checkmark"],
             resultado=r"se paga \ro{$\$\,9{.}000$}"),
        dict(enunciado=r"Un pasaje de $\$\,700$ sube un $10\%$. ¿Cuál es el nuevo precio?",
             pasos=[r"Aumento: $10\%$ de $700=70$.", r"Nuevo precio: $700+70=770$ (es el $110\%$ de $700$)."],
             resultado=r"\ro{$\$\,770$}"),
        dict(enunciado=r"En una oferta «$2\times1$» se llevan $2$ productos pagando $1$. ¿Qué porcentaje de descuento "
                       r"equivale por unidad?",
             pasos=[r"Se paga el precio de $1$ producto por $2$: cada uno sale a la mitad.",
                    r"Pagar la mitad es pagar el $50\%$, es decir, un descuento del $50\%$."],
             resultado=r"\ro{$50\%$} de descuento por unidad"),
    ],
    error_frecuente=r"Restar el porcentaje como si fuera dinero: con $25\%$ de descuento la polera no cuesta "
                    r"$12{.}000-25$. El $25\%$ debe calcularse sobre el precio.",
    consejo=r"El precio con descuento siempre es menor que el original y el precio con aumento siempre es mayor: úsalo "
            r"para revisar.",
)

B["7B-NUM-PORC-13"] = dict(
    objetivo="Resolver problemas cotidianos con porcentajes siguiendo cuatro pasos.",
    explicacion=[
        r"Para resolver un problema conviene seguir cuatro pasos: \textbf{1)} identificar qué se pregunta, \textbf{2)} "
        r"identificar los datos útiles, \textbf{3)} pensar una estrategia y llevarla a cabo, y \textbf{4)} comprobar la "
        r"solución.",
        r"Con porcentajes es importante tener claro \textbf{cuál es el total} ($100\%$) de cada porcentaje. Si varios "
        r"porcentajes se refieren al mismo total, se pueden sumar antes de calcular; si se refieren a totales distintos, "
        r"hay que calcularlos por separado.",
    ],
    pasos=[
        r"Identifica qué se pregunta y cuál es el total de referencia.",
        r"Decide si conviene sumar porcentajes o calcularlos por separado.",
        r"Calcula y responde con una oración completa.",
        r"Comprueba que las partes sumen el total.",
    ],
    ejemplos=[
        dict(enunciado=r"De $\$\,48{.}000$ de mesada, Sofía ahorra el $15\%$ y gasta el $40\%$ en transporte. ¿Cuánto le "
                       r"queda para otros gastos?",
             pasos=[r"Ambos porcentajes son de la misma mesada: usa $15\%+40\%=55\%$ y le queda el $45\%$.",
                    r"$45\%$ de $48{.}000=0{,}45\cdot48{.}000=21{.}600$.",
                    r"Comprobación: $7{.}200+19{.}200+21{.}600=48{.}000$ \checkmark"],
             resultado=r"le quedan \ro{$\$\,21{.}600$}"),
        dict(enunciado=r"En un curso de $40$ estudiantes, el $45\%$ eligió la playa, el $35\%$ la montaña y el resto un "
                       r"parque. ¿Cuántos eligieron el parque?",
             pasos=[r"Parque: $100\%-45\%-35\%=20\%$.", r"$20\%$ de $40=40:5=8$."],
             resultado=r"\ro{$8$ estudiantes}"),
        dict(enunciado=r"Un celular costaba $\$\,200{.}000$; subió un $10\%$ y luego tuvo un descuento del $10\%$ sobre "
                       r"el nuevo precio. ¿Volvió a costar lo mismo?",
             pasos=[r"Con el aumento: $110\%$ de $200{.}000=220{.}000$.",
                    r"Con el descuento: $90\%$ de $220{.}000=198{.}000$.",
                    r"El descuento se calculó sobre un precio mayor, por eso se descontó más de lo que se aumentó."],
             resultado=r"\ro{no}: quedó en $\$\,198{.}000$"),
    ],
    error_frecuente=r"Suponer que un aumento y un descuento del mismo porcentaje se anulan. Cada porcentaje se calcula "
                    r"sobre un total distinto.",
    consejo=r"Escribe al lado de cada porcentaje «de qué» es: «$10\%$ \textit{del precio nuevo}». Así evitas mezclar totales.",
)
