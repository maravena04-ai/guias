"""Teoría ampliada 7B-ALG-PROP (Razones y proporciones)."""

CONTENIDO = "7B-ALG-PROP"
CARPETA = "contenido/algebra/7B/razones_proporciones"

B = {}

B["7B-ALG-PROP-01"] = dict(
    objetivo="Expresar la comparación entre dos cantidades como razón e interpretar su valor.",
    explicacion=[
        r"Una \textbf{razón} es una comparación entre dos cantidades mediante una división. La razón entre $a$ "
        r"(\textbf{antecedente}) y $b$ (\textbf{consecuente}) se escribe $a:b$ o $\dfrac{a}{b}$, con $b\neq0$, y se lee "
        r"«$a$ es a $b$».",
        r"El cociente $\dfrac{a}{b}=k$ es el \textbf{valor de la razón} e indica cuántas veces cabe $b$ en $a$. Por "
        r"ejemplo, si en un curso hay $18$ mujeres y $12$ hombres, la razón es $18:12$, que simplificada es $3:2$: por "
        r"cada $3$ mujeres hay $2$ hombres.",
        r"Las razones se simplifican igual que las fracciones, y el \textbf{orden} importa: $18:12$ (mujeres a hombres) no "
        r"es lo mismo que $12:18$ (hombres a mujeres).",
    ],
    definiciones=[dict(titulo="Razón", contenido=r"a:b=\dfrac{a}{b}=k,\quad b\neq0")],
    pasos=[
        r"Identifica cuál cantidad es el antecedente (la primera que se nombra) y cuál el consecuente.",
        r"Escribe la razón $a:b$ y simplifícala dividiendo por el MCD.",
        r"Calcula su valor $\dfrac{a}{b}$ e interprétalo en el contexto.",
    ],
    ejemplos=[
        dict(enunciado=r"Un rectángulo mide $30$ cm de ancho y $60$ cm de largo. Escribe la razón entre el ancho y el largo "
                       r"e interprétala.",
             pasos=[r"$30:60$; simplificando por $30$: $1:2$.", r"Valor: $\dfrac{1}{2}=0{,}5$."],
             resultado=r"razón \ro{$1:2$}: el largo es el doble del ancho"),
        dict(enunciado=r"En un curso hay $18$ mujeres y $12$ hombres. ¿Cuál es la razón entre mujeres y hombres?",
             pasos=[r"$18:12$; simplificando por $6$: $3:2$.", r"Valor: $\dfrac{3}{2}=1{,}5$."],
             resultado=r"\ro{$3:2$}: hay $1{,}5$ mujeres por cada hombre"),
        dict(enunciado=r"En el mismo curso, ¿cuál es la razón entre hombres y el total de estudiantes?",
             pasos=[r"Total: $18+12=30$.", r"$12:30$; simplificando por $6$: $2:5$."],
             resultado=r"\ro{$2:5$}: $2$ de cada $5$ estudiantes son hombres"),
    ],
    error_frecuente=r"Invertir el orden de la razón. Si se pide «mujeres a hombres», la cantidad de mujeres va primero "
                    r"(antecedente).",
    consejo=r"Lee la razón en voz alta con su significado: «$3$ es a $2$» significa «por cada $3$ de unos hay $2$ de otros».",
)

B["7B-ALG-PROP-02"] = dict(
    objetivo="Reconocer proporciones y calcular un término desconocido con el teorema fundamental.",
    explicacion=[
        r"Una \textbf{proporción} es una igualdad entre dos razones: $\dfrac{a}{b}=\dfrac{c}{d}$, que se lee «$a$ es a $b$ "
        r"como $c$ es a $d$». Los términos $a$ y $d$ se llaman \textbf{extremos}; $b$ y $c$, \textbf{medios}.",
        r"El \textbf{teorema fundamental} dice que en toda proporción el producto de los extremos es igual al producto de "
        r"los medios: $a\cdot d=b\cdot c$. Esto sirve para comprobar si dos razones forman proporción y para encontrar un "
        r"término desconocido.",
        r"La razón es la misma que en la comparación de fracciones: dos fracciones son equivalentes si sus productos "
        r"cruzados son iguales.",
    ],
    definiciones=[dict(titulo="Teorema fundamental",
                       contenido=r"\dfrac{a}{b}=\dfrac{c}{d}\ \Longleftrightarrow\ a\cdot d=b\cdot c")],
    pasos=[
        r"Escribe la proporción con la incógnita $x$ en el lugar que corresponde.",
        r"Multiplica en cruz: extremos por un lado y medios por el otro.",
        r"Despeja $x$ dividiendo y comprueba reemplazando.",
    ],
    ejemplos=[
        dict(enunciado=r"¿Forman proporción $\dfrac{9}{15}$ y $\dfrac{12}{20}$?",
             pasos=[r"Extremos: $9\cdot20=180$. Medios: $15\cdot12=180$.",
                    r"Los productos son iguales (ambas razones valen $0{,}6$)."],
             resultado=r"\ro{sí}, forman proporción"),
        dict(enunciado=r"Calcula $x$ en $\dfrac{3}{4}=\dfrac{12}{x}$.",
             pasos=[r"Producto cruzado: $3\cdot x=4\cdot12$, es decir, $3x=48$.",
                    r"$x=48:3=16$.", r"Comprobación: $\dfrac{12}{16}=\dfrac{3}{4}$ \checkmark"],
             resultado=r"$x=\ro{16}$"),
        dict(enunciado=r"En un mapa, $2$ cm representan $15$ km. ¿Cuántos km representan $7$ cm?",
             pasos=[r"$\dfrac{2}{15}=\dfrac{7}{x}$.", r"$2x=15\cdot7=105$, así que $x=52{,}5$."],
             resultado=r"\ro{$52{,}5$ km}"),
    ],
    error_frecuente=r"Multiplicar en línea recta en vez de en cruz: en $\dfrac{3}{4}=\dfrac{12}{x}$ no se cumple "
                    r"$3\cdot12=4\cdot x$. Se multiplica numerador de una por denominador de la otra.",
    consejo=r"Comprueba siempre: reemplaza $x$ y simplifica ambas razones; deben dar la misma fracción.",
)

B["7B-ALG-PROP-03"] = dict(
    objetivo="Usar las propiedades de composición y descomposición de proporciones para resolver problemas.",
    explicacion=[
        r"Si $\dfrac{a}{b}=\dfrac{c}{d}$, la proporción se mantiene al sumar o restar el consecuente al antecedente: "
        r"\textbf{composición} $\dfrac{a+b}{b}=\dfrac{c+d}{d}$ y \textbf{descomposición} $\dfrac{a-b}{b}=\dfrac{c-d}{d}$. "
        r"También se cumplen con el antecedente en el denominador.",
        r"Estas propiedades son muy útiles cuando se conoce la \textbf{razón} entre dos números y su \textbf{suma} o su "
        r"\textbf{diferencia}. Si dos números están en la razón $3:4$, se pueden pensar como $3$ partes y $4$ partes de "
        r"igual tamaño $k$: $a=3k$ y $b=4k$. La suma tiene $7$ partes y la diferencia $1$ parte.",
    ],
    definiciones=[dict(titulo="Composición y descomposición",
                       contenido=r"\dfrac{a}{b}=\dfrac{c}{d}\ \Rightarrow\ \dfrac{a+b}{b}=\dfrac{c+d}{d}\quad\text{y}\quad"
                                 r"\dfrac{a-b}{b}=\dfrac{c-d}{d}")],
    pasos=[
        r"Escribe los números como $a=m\cdot k$ y $b=n\cdot k$, según la razón $m:n$.",
        r"Si conoces la suma, divídela por $m+n$; si conoces la diferencia, divídela por $m-n$. Así obtienes $k$.",
        r"Multiplica $k$ por $m$ y por $n$, y comprueba la suma o la diferencia.",
    ],
    ejemplos=[
        dict(enunciado=r"Dos números están en la razón $3:4$ y suman $49$. ¿Cuáles son?",
             pasos=[r"La suma tiene $3+4=7$ partes: $k=49:7=7$.", r"$a=3\cdot7=21$ y $b=4\cdot7=28$.",
                    r"Comprobación: $21+28=49$ y $21:28=3:4$ \checkmark"],
             resultado=r"\ro{$21$ y $28$}"),
        dict(enunciado=r"Dos números están en la razón $5:2$ y su diferencia es $21$. ¿Cuáles son?",
             pasos=[r"La diferencia tiene $5-2=3$ partes: $k=21:3=7$.", r"$a=5\cdot7=35$ y $b=2\cdot7=14$.",
                    r"Comprobación: $35-14=21$ \checkmark"],
             resultado=r"\ro{$35$ y $14$}"),
        dict(enunciado=r"En una bolsa, la razón entre dulces de frutilla y de menta es $2:3$. Si hay $40$ dulces, "
                       r"¿cuántos son de menta?",
             pasos=[r"Total de partes: $2+3=5$; cada parte vale $40:5=8$.", r"Menta: $3\cdot8=24$."],
             resultado=r"\ro{$24$ dulces de menta}"),
    ],
    error_frecuente=r"Dividir la suma por uno solo de los términos de la razón: con razón $3:4$ y suma $49$, no se calcula "
                    r"$49:3$ ni $49:4$, sino $49:7$.",
    consejo=r"Dibuja un modelo de barras: $3$ rectángulos iguales para un número y $4$ para el otro. Así se ve qué "
            r"representa la suma o la diferencia.",
)

B["7B-ALG-PROP-04"] = dict(
    objetivo="Repartir una cantidad en partes proporcionales usando una serie de razones.",
    explicacion=[
        r"Una \textbf{serie de razones} es una igualdad de tres o más razones: $\dfrac{a}{x}=\dfrac{b}{y}=\dfrac{c}{z}=k$. "
        r"Se escribe también $a:b:c=x:y:z$.",
        r"Su propiedad principal es que la suma de los antecedentes dividida por la suma de los consecuentes es igual al "
        r"valor común $k$. Esto permite hacer \textbf{repartos proporcionales}: si $72{.}000$ se reparten en la razón "
        r"$1:2:3$, hay $1+2+3=6$ partes iguales, y cada parte vale $72{.}000:6=12{.}000$.",
    ],
    definiciones=[dict(titulo="Serie de razones",
                       contenido=r"a:b:c=x:y:z\ \Leftrightarrow\ \dfrac{a}{x}=\dfrac{b}{y}=\dfrac{c}{z}=\dfrac{a+b+c}{x+y+z}=k")],
    pasos=[
        r"Suma los números de la razón para obtener el total de partes.",
        r"Divide la cantidad total por esa suma: obtienes $k$, el valor de una parte.",
        r"Multiplica $k$ por cada número de la razón y comprueba que todo suma la cantidad total.",
    ],
    ejemplos=[
        dict(enunciado=r"Tres números suman $60$ y están en la razón $5:3:2$. ¿Cuáles son?",
             pasos=[r"Partes: $5+3+2=10$; $k=60:10=6$.", r"$5\cdot6=30$, $3\cdot6=18$, $2\cdot6=12$.",
                    r"Comprobación: $30+18+12=60$ \checkmark"],
             resultado=r"\ro{$30$, $18$ y $12$}"),
        dict(enunciado=r"Tres hermanos se reparten $\$\,72{.}000$ en la razón $1:2:3$. ¿Cuánto recibe cada uno?",
             pasos=[r"Partes: $1+2+3=6$; $k=72{.}000:6=12{.}000$.",
                    r"$1\cdot12{.}000$, $2\cdot12{.}000$ y $3\cdot12{.}000$."],
             resultado=r"\ro{$\$\,12{.}000$, $\$\,24{.}000$ y $\$\,36{.}000$}"),
        dict(enunciado=r"Los ángulos de un triángulo están en la razón $2:3:4$. ¿Cuánto mide cada uno?",
             pasos=[r"Los ángulos interiores suman $180^\circ$. Partes: $2+3+4=9$; $k=180^\circ:9=20^\circ$.",
                    r"$2\cdot20^\circ=40^\circ$, $3\cdot20^\circ=60^\circ$, $4\cdot20^\circ=80^\circ$."],
             resultado=r"\ro{$40^\circ$, $60^\circ$ y $80^\circ$}"),
    ],
    error_frecuente=r"Dividir la cantidad por $3$ porque hay tres personas. En un reparto proporcional las partes no son "
                    r"iguales: se divide por la suma de la razón.",
    consejo=r"La comprobación es inmediata: las partes deben sumar la cantidad total y conservar la razón.",
)

B["7B-ALG-PROP-05"] = dict(
    objetivo="Reconocer magnitudes directamente proporcionales y resolver problemas con la constante de proporcionalidad.",
    explicacion=[
        r"Dos magnitudes son \textbf{directamente proporcionales} si al multiplicar una por un número, la otra queda "
        r"multiplicada por el mismo número. Por ejemplo, si $1$ kg de pan cuesta $\$\,1{.}800$, $2$ kg cuestan el doble y "
        r"$3$ kg el triple.",
        r"Esto equivale a que su \textbf{cociente es constante}: $\dfrac{y}{x}=k$, o bien $y=k\cdot x$. La constante $k$ "
        r"es el valor por unidad (precio por kilo, kilómetros por hora, etc.).",
        r"En un gráfico, los puntos de una relación directamente proporcional quedan sobre una \textbf{recta que pasa por "
        r"el origen}.",
    ],
    definiciones=[dict(titulo="Proporcionalidad directa", contenido=r"\dfrac{y}{x}=k\quad\Longleftrightarrow\quad y=k\cdot x")],
    pasos=[
        r"Verifica que al aumentar una magnitud la otra aumente en la misma razón.",
        r"Calcula la constante $k=\dfrac{y}{x}$ con un par de datos conocidos.",
        r"Usa $y=k\cdot x$ (o una proporción) para encontrar el valor pedido.",
    ],
    ejemplos=[
        dict(enunciado=r"$3$ kg de pan cuestan $\$\,5{.}400$. ¿Cuánto cuestan $5$ kg?",
             pasos=[r"Precio y peso son directamente proporcionales.",
                    r"$k=\dfrac{5{.}400}{3}=1{.}800$ pesos por kg.", r"$y=1{.}800\cdot5=9{.}000$."],
             resultado=r"\ro{$\$\,9{.}000$}"),
        dict(enunciado=r"Un litro ($1{.}000$ c.c.) de bebida tiene $500$ calorías. ¿Cuántas calorías tienen $250$ c.c.?",
             pasos=[r"$\dfrac{500}{1{.}000}=\dfrac{x}{250}$.", r"$1{.}000x=500\cdot250$, así que $x=125$.",
                    r"La constante es $k=\dfrac{1}{2}$ caloría por c.c."],
             resultado=r"\ro{$125$ calorías}"),
        dict(enunciado=r"¿Es directamente proporcional la tabla $x$: $2, 4, 6$; $y$: $5, 10, 16$?",
             pasos=[r"$\dfrac{5}{2}=2{,}5$; $\dfrac{10}{4}=2{,}5$; $\dfrac{16}{6}\approx2{,}67$.",
                    r"El cociente no es constante."],
             resultado=r"\ro{no} es directamente proporcional"),
    ],
    error_frecuente=r"Creer que toda relación en que «ambas aumentan» es directamente proporcional. Deben aumentar en la "
                    r"\textbf{misma razón}: la edad y la estatura aumentan juntas, pero no son proporcionales.",
    consejo=r"Calcula el cociente $\dfrac{y}{x}$ para todos los pares de una tabla: si siempre da lo mismo, es "
            r"proporcionalidad directa.",
)

B["7B-ALG-PROP-06"] = dict(
    objetivo="Reconocer magnitudes inversamente proporcionales y resolver problemas con el producto constante.",
    explicacion=[
        r"Dos magnitudes son \textbf{inversamente proporcionales} si al multiplicar una por un número, la otra queda "
        r"\textbf{dividida} por el mismo número. Por ejemplo, si $4$ pintores tardan $9$ días, $8$ pintores (el doble) "
        r"tardan la mitad: $4{,}5$ días.",
        r"Esto equivale a que su \textbf{producto es constante}: $x\cdot y=k$, o bien $y=\dfrac{k}{x}$. La constante "
        r"representa la cantidad total que no cambia (el trabajo total, la cantidad de líneas de un libro, etc.).",
        r"Su gráfico es una curva llamada \textbf{hipérbola}, que no pasa por el origen.",
    ],
    definiciones=[dict(titulo="Proporcionalidad inversa", contenido=r"x\cdot y=k\quad\Longleftrightarrow\quad y=\dfrac{k}{x}")],
    pasos=[
        r"Verifica que al aumentar una magnitud la otra disminuya en la misma razón.",
        r"Calcula la constante $k=x\cdot y$ con un par de datos conocidos.",
        r"Divide $k$ por el nuevo valor de $x$ para obtener $y$.",
    ],
    ejemplos=[
        dict(enunciado=r"$4$ pintores tardan $9$ días en pintar una casa. ¿Cuánto tardan $6$ pintores al mismo ritmo?",
             pasos=[r"Más pintores, menos días: es inversa.",
                    r"$k=4\cdot9=36$ (días-pintor de trabajo).", r"$y=36:6=6$."],
             resultado=r"\ro{$6$ días}"),
        dict(enunciado=r"Un libro tiene $75$ páginas de $40$ líneas. Una nueva edición tiene $50$ líneas por página. "
                       r"¿Cuántas páginas tendrá?",
             pasos=[r"El total de líneas es constante: $k=75\cdot40=3{.}000$.", r"$3{.}000:50=60$."],
             resultado=r"\ro{$60$ páginas}"),
        dict(enunciado=r"Un viaje de $240$ km dura $3$ horas a $80$ km/h. ¿Cuánto dura a $60$ km/h?",
             pasos=[r"Menor rapidez, más tiempo: es inversa (la distancia es constante).",
                    r"$k=80\cdot3=240$; $y=240:60=4$."],
             resultado=r"\ro{$4$ horas}"),
    ],
    error_frecuente=r"Resolver con una proporción directa: $\dfrac{4}{9}=\dfrac{6}{x}$ da $13{,}5$ días, es decir, más "
                    r"pintores tardarían más, lo que no tiene sentido.",
    consejo=r"Pregúntate qué cantidad total se conserva (el trabajo, la distancia, el total de líneas): esa es la "
            r"constante $k$.",
)

B["7B-ALG-PROP-07"] = dict(
    objetivo="Decidir si un problema es de proporcionalidad directa o inversa y resolverlo.",
    explicacion=[
        r"Antes de calcular hay que decidir el \textbf{tipo de proporcionalidad}. Si al aumentar una magnitud la otra "
        r"aumenta en la misma razón, es \textbf{directa} (cociente constante). Si al aumentar una la otra disminuye en la "
        r"misma razón, es \textbf{inversa} (producto constante).",
        r"Una forma práctica es preguntarse: «si duplico esta cantidad, ¿la otra se duplica o se reduce a la mitad?». "
        r"También hay situaciones que no son proporcionales, como el precio de un taxi con tarifa fija inicial.",
        r"Para resolver se siguen los cuatro pasos: entender, identificar datos, elegir la estrategia (directa o inversa) "
        r"y comprobar que la respuesta tiene sentido.",
    ],
    pasos=[
        r"Identifica las dos magnitudes que se relacionan.",
        r"Decide si es directa o inversa con la pregunta «¿si una se duplica, la otra se duplica o se divide a la mitad?».",
        r"Aplica cociente constante (directa) o producto constante (inversa).",
        r"Comprueba que la respuesta sea razonable.",
    ],
    ejemplos=[
        dict(enunciado=r"$6$ máquinas hacen un trabajo en $10$ horas. ¿Cuánto tardan $4$ máquinas?",
             pasos=[r"Menos máquinas, más horas: es inversa.", r"$6\cdot10=4\cdot x$, así que $x=60:4=15$.",
                    r"Tiene sentido: con menos máquinas se tarda más."],
             resultado=r"\ro{$15$ horas}"),
        dict(enunciado=r"Una receta para $4$ personas usa $300$ g de harina. ¿Cuánta harina se necesita para $10$ personas?",
             pasos=[r"Más personas, más harina en la misma razón: es directa.",
                    r"$\dfrac{300}{4}=\dfrac{x}{10}$, así que $x=\dfrac{300\cdot10}{4}=750$."],
             resultado=r"\ro{$750$ g}"),
        dict(enunciado=r"Un taxi cobra $\$\,500$ de bajada de bandera y $\$\,200$ por kilómetro. ¿Son proporcionales el "
                       r"costo y los kilómetros?",
             pasos=[r"$1$ km: $500+200=700$. $2$ km: $500+400=900$.",
                    r"Al duplicar los kilómetros el costo no se duplica ($900\neq1{.}400$)."],
             resultado=r"\ro{no} son proporcionales"),
    ],
    error_frecuente=r"Usar siempre la regla de tres directa sin analizar la situación. En el problema de las máquinas, la "
                    r"regla directa daría $6{,}7$ horas: menos máquinas tardarían menos, lo que es absurdo.",
    consejo=r"Antes de calcular, anticipa si la respuesta debe ser mayor o menor que el dato que se conoce.",
)
