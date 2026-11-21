"""Teoría ampliada 1M-NUM-RAC (Números racionales)."""

CONTENIDO = "1M-NUM-RAC"
CARPETA = "contenido/numeros/1M/racionales"

B = {}

B["1M-NUM-RAC-01"] = dict(
    objetivo="Comprender la densidad de los números racionales y encontrar racionales entre dos dados.",
    explicacion=[
        r"Los números racionales son \textbf{densos}: entre dos racionales distintos siempre hay otro racional y, por lo tanto, "
        r"infinitos. A diferencia de los enteros, un racional no tiene «sucesor».",
        r"Una forma de encontrar un racional intermedio es calcular el \textbf{promedio} de los dos números: "
        r"$\dfrac{p+q}{2}$ siempre está entre $p$ y $q$.",
        r"Otra forma es \textbf{amplificar} ambas fracciones a un denominador común lo bastante grande para que haya "
        r"numeradores intermedios. Por ejemplo, $\dfrac25=\dfrac{28}{70}$ y $\dfrac37=\dfrac{30}{70}$ dejan espacio para "
        r"$\dfrac{29}{70}$.",
    ],
    definiciones=[dict(titulo="Densidad", contenido=r"p<q\quad\Longrightarrow\quad p<\dfrac{p+q}{2}<q")],
    pasos=[
        r"Iguala denominadores.",
        r"Si no hay numeradores intermedios, amplifica ambas fracciones (por $2$, $10$, …).",
        r"Elige un numerador intermedio, o calcula el promedio.",
    ],
    ejemplos=[
        dict(enunciado=r"Encuentra un racional entre $\dfrac{2}{5}$ y $\dfrac{3}{7}$.",
             pasos=[r"Denominador común $35$: $\dfrac{14}{35}$ y $\dfrac{15}{35}$, sin numeradores intermedios.",
                    r"Se amplifica por $2$: $\dfrac{28}{70}$ y $\dfrac{30}{70}$."],
             resultado=r"$\ro{\dfrac{29}{70}}$"),
        dict(enunciado=r"Calcula el promedio de $-\dfrac{3}{4}$ y $\dfrac{5}{6}$.",
             pasos=[r"$-\dfrac{9}{12}+\dfrac{10}{12}=\dfrac{1}{12}$.", r"$\dfrac12\cdot\dfrac{1}{12}=\dfrac{1}{24}$."],
             resultado=r"$\ro{\dfrac{1}{24}}$, que está entre ambos"),
        dict(enunciado=r"Escribe tres racionales entre $0{,}1$ y $0{,}2$.",
             pasos=[r"Se agrega una cifra decimal: entre $0{,}10$ y $0{,}20$ hay muchos."],
             resultado=r"por ejemplo \ro{$0{,}12$; $0{,}15$; $0{,}18$}"),
    ],
    error_frecuente=r"Decir que entre $\dfrac{14}{35}$ y $\dfrac{15}{35}$ no hay ningún racional. Sí los hay: basta amplificar.",
    consejo=r"El promedio siempre funciona y no requiere probar.",
)

B["1M-NUM-RAC-02"] = dict(
    objetivo="Resolver operaciones combinadas con números racionales respetando la prioridad.",
    explicacion=[
        r"En una operación combinada se resuelven primero los signos de agrupación, \textbf{desde el más interior}: "
        r"paréntesis $(\,)$, luego corchetes $[\,]$ y luego llaves $\{\,\}$.",
        r"Dentro de cada agrupación se respeta la prioridad: primero potencias, luego multiplicaciones y divisiones (de "
        r"izquierda a derecha) y al final adiciones y sustracciones.",
        r"Conviene trabajar con fracciones en lugar de decimales y simplificar en cada paso para mantener los números pequeños.",
    ],
    pasos=[
        r"Resuelve el paréntesis más interior.",
        r"Dentro de cada nivel, multiplica y divide antes de sumar y restar.",
        r"Sigue hacia afuera y simplifica el resultado final.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $\dfrac{2}{3}-\dfrac{1}{2}\cdot\left[\dfrac{5}{6}-\left(-\dfrac{1}{3}\right)\right]$.",
             pasos=[r"Corchete: $\dfrac56+\dfrac13=\dfrac56+\dfrac26=\dfrac76$.",
                    r"Multiplicación: $\dfrac12\cdot\dfrac76=\dfrac{7}{12}$.", r"$\dfrac{8}{12}-\dfrac{7}{12}=\dfrac{1}{12}$."],
             resultado=r"$\ro{\dfrac{1}{12}}$"),
        dict(enunciado=r"Calcula $4-\left(\dfrac{1}{3}-\dfrac{13}{12}\right):\dfrac{1}{2}$.",
             pasos=[r"Paréntesis: $\dfrac{4}{12}-\dfrac{13}{12}=-\dfrac{9}{12}=-\dfrac34$.",
                    r"División: $-\dfrac34:\dfrac12=-\dfrac34\cdot2=-\dfrac32$.", r"$4-\left(-\dfrac32\right)=4+\dfrac32=\dfrac{11}{2}$."],
             resultado=r"$\ro{\dfrac{11}{2}}$"),
        dict(enunciado=r"Calcula $\dfrac{5}{6}-\left\{\dfrac{1}{2}-\left[\dfrac{2}{3}-\left(\dfrac{1}{4}+\dfrac{1}{6}\right)\right]\right\}$.",
             pasos=[r"Paréntesis: $\dfrac{3}{12}+\dfrac{2}{12}=\dfrac{5}{12}$.", r"Corchete: $\dfrac{8}{12}-\dfrac{5}{12}=\dfrac14$.",
                    r"Llave: $\dfrac12-\dfrac14=\dfrac14$.", r"$\dfrac56-\dfrac14=\dfrac{10}{12}-\dfrac{3}{12}=\dfrac{7}{12}$."],
             resultado=r"$\ro{\dfrac{7}{12}}$"),
    ],
    error_frecuente=r"Restar antes de multiplicar: en $\dfrac23-\dfrac12\cdot[\ldots]$, primero se multiplica.",
    consejo=r"Reescribe la expresión completa en cada paso, reemplazando solo lo que resolviste.",
)

B["1M-NUM-RAC-03"] = dict(
    objetivo="Simplificar fracciones compuestas.",
    explicacion=[
        r"Una \textbf{fracción compuesta} tiene fracciones en su numerador, en su denominador o en ambos. La raya de fracción "
        r"principal es una división: $\dfrac{\ \frac ab\ }{\ \frac cd\ }=\dfrac ab:\dfrac cd$.",
        r"Se resuelven \textbf{desde la parte más interior hacia afuera}: primero la fracción más pequeña y escondida, luego "
        r"la que la contiene, y así hasta llegar a la raya principal.",
        r"Dividir por una fracción es multiplicar por su recíproco: $\dfrac{1}{\frac23}=\dfrac32$.",
    ],
    definiciones=[dict(titulo="Fracción compuesta",
                       contenido=r"\dfrac{\ \dfrac{a}{b}\ }{\ \dfrac{c}{d}\ }=\dfrac{a}{b}:\dfrac{c}{d}=\dfrac{a\cdot d}{b\cdot c}")],
    pasos=[
        r"Ubica la operación más interior y resuélvela.",
        r"Reemplaza y avanza hacia afuera.",
        r"Resuelve la raya principal como una división.",
    ],
    ejemplos=[
        dict(enunciado=r"Simplifica $\dfrac{1}{1-\dfrac{1}{3}}$.",
             pasos=[r"Denominador: $1-\dfrac13=\dfrac23$.", r"$1:\dfrac23=\dfrac32$."],
             resultado=r"$\ro{\dfrac{3}{2}}$"),
        dict(enunciado=r"Simplifica $\dfrac{1}{1-\dfrac{1}{1+\dfrac{1}{2}}}$.",
             pasos=[r"Lo más interior: $1+\dfrac12=\dfrac32$.", r"$\dfrac{1}{\frac32}=\dfrac23$.",
                    r"$1-\dfrac23=\dfrac13$.", r"$\dfrac{1}{\frac13}=3$."],
             resultado=r"$\ro{3}$"),
        dict(enunciado=r"Simplifica $\dfrac{\dfrac{1}{2}+\dfrac{1}{3}}{\dfrac{1}{2}-\dfrac{1}{3}}$.",
             pasos=[r"Numerador: $\dfrac56$. Denominador: $\dfrac16$.", r"$\dfrac56:\dfrac16=5$."],
             resultado=r"$\ro{5}$"),
    ],
    error_frecuente=r"Empezar por la raya principal: hay que resolver primero lo más interior.",
    consejo=r"Marca con colores cada nivel de la fracción y resuélvelos de adentro hacia afuera.",
)

B["1M-NUM-RAC-04"] = dict(
    objetivo="Obtener la representación decimal de una fracción y predecir su tipo.",
    explicacion=[
        r"Al dividir el numerador por el denominador de una fracción se obtiene un decimal de uno de tres tipos: "
        r"\textbf{finito} (la división termina), \textbf{periódico puro} (un grupo de cifras se repite desde la coma) o "
        r"\textbf{semiperiódico} (hay cifras que no se repiten, el \textbf{anteperíodo}, antes del período).",
        r"Se puede predecir el tipo mirando el denominador de la fracción \textbf{irreducible}: si solo tiene factores $2$ "
        r"y $5$, el decimal es finito; si no tiene ni $2$ ni $5$, es periódico puro; si tiene $2$ o $5$ junto con otros "
        r"factores, es semiperiódico.",
        r"Todo racional tiene un decimal finito o periódico. Los decimales infinitos \textbf{no} periódicos (como $\pi$) no "
        r"son racionales.",
    ],
    definiciones=[dict(titulo="Criterio del denominador",
                       contenido=r"\text{solo }2,5\to\text{finito}\qquad\text{sin }2,5\to\text{periódico}\qquad\text{mixto}\to\text{semiperiódico}")],
    pasos=[
        r"Simplifica la fracción.",
        r"Descompón el denominador en factores primos.",
        r"Aplica el criterio y comprueba dividiendo.",
    ],
    ejemplos=[
        dict(enunciado=r"¿Qué tipo de decimal es $\dfrac{7}{20}$?",
             pasos=[r"$20=2^2\cdot5$: solo factores $2$ y $5$.", r"$7:20=0{,}35$."],
             resultado=r"\ro{finito}: $0{,}35$"),
        dict(enunciado=r"¿Qué tipo de decimal es $\dfrac{8}{9}$?",
             pasos=[r"$9=3^2$: no tiene $2$ ni $5$.", r"$8:9=0{,}888\ldots$"],
             resultado=r"\ro{periódico}: $0{,}\overline{8}$"),
        dict(enunciado=r"¿Qué tipo de decimal es $\dfrac{5}{18}$?",
             pasos=[r"$18=2\cdot3^2$: tiene $2$ y también $3$.", r"$5:18=0{,}2777\ldots$"],
             resultado=r"\ro{semiperiódico}: $0{,}2\overline{7}$"),
    ],
    error_frecuente=r"Aplicar el criterio sin simplificar: $\dfrac{3}{6}=\dfrac12$ es finito aunque $6$ tenga el factor $3$.",
    consejo=r"El criterio te permite saber el tipo de decimal sin hacer la división.",
)

B["1M-NUM-RAC-05"] = dict(
    objetivo="Transformar decimales finitos, periódicos y semiperiódicos a fracción.",
    explicacion=[
        r"Un \textbf{decimal finito} se escribe como fracción con denominador $10$, $100$, $1{.}000$, … según la cantidad "
        r"de decimales: $0{,}35=\dfrac{35}{100}=\dfrac{7}{20}$.",
        r"Para un \textbf{decimal periódico o semiperiódico}, el numerador es el número escrito sin coma (hasta el final del "
        r"primer período) menos la parte que no se repite (también sin coma). El denominador tiene un $9$ por cada cifra del "
        r"período, seguido de un $0$ por cada cifra del anteperíodo.",
        r"Por ejemplo, en $1{,}3\overline{16}$: sin coma es $1316$; la parte que no se repite es $13$; hay dos cifras en el "
        r"período y una en el anteperíodo, así que el denominador es $990$.",
    ],
    definiciones=[dict(titulo="Regla", contenido=r"\dfrac{\text{número sin coma}-\text{parte no periódica}}{\underbrace{9\ldots9}_{\text{período}}\underbrace{0\ldots0}_{\text{anteperíodo}}}")],
    pasos=[
        r"Escribe el número sin coma hasta el final del primer período.",
        r"Resta la parte que no se repite.",
        r"Arma el denominador con nueves y ceros, y simplifica.",
    ],
    ejemplos=[
        dict(enunciado=r"Transforma $1{,}\overline{6}$ a fracción.",
             pasos=[r"Sin coma: $16$; parte no periódica: $1$.", r"Período de $1$ cifra, sin anteperíodo: denominador $9$.",
                    r"$\dfrac{16-1}{9}=\dfrac{15}{9}=\dfrac53$."],
             resultado=r"$\ro{\dfrac{5}{3}}$"),
        dict(enunciado=r"Transforma $1{,}3\overline{16}$ a fracción.",
             pasos=[r"$\dfrac{1316-13}{990}=\dfrac{1{.}303}{990}$.", r"No se puede simplificar."],
             resultado=r"$\ro{\dfrac{1{.}303}{990}}$"),
        dict(enunciado=r"Transforma $-2{,}5\overline{7}$ a fracción.",
             pasos=[r"Se trabaja sin el signo: $\dfrac{257-25}{90}=\dfrac{232}{90}$.", r"Simplificando por $2$: $\dfrac{116}{45}$.",
                    r"Se agrega el signo."],
             resultado=r"$\ro{-\dfrac{116}{45}}$"),
    ],
    error_frecuente=r"Poner solo nueves en el denominador de un semiperiódico: el anteperíodo aporta ceros.",
    consejo=r"Comprueba dividiendo: $1{.}303:990$ debe dar $1{,}31616\ldots$",
)

B["1M-NUM-RAC-06"] = dict(
    objetivo="Operar con decimales periódicos y semiperiódicos.",
    explicacion=[
        r"No se puede operar directamente con decimales de infinitas cifras: al sumarlos o multiplicarlos «a mano» habría que "
        r"cortarlos y el resultado sería aproximado.",
        r"Para obtener un resultado \textbf{exacto}, primero se transforma cada decimal a fracción y luego se opera con las "
        r"reglas de las fracciones. Al final, si se pide, el resultado se vuelve a escribir como decimal.",
        r"Un caso curioso: $0{,}\overline{9}=\dfrac99=1$.",
    ],
    pasos=[
        r"Transforma cada decimal periódico a fracción.",
        r"Opera con fracciones.",
        r"Simplifica y, si se pide, vuelve a decimal.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $0{,}\overline{3}+0{,}\overline{6}$.",
             pasos=[r"$0{,}\overline{3}=\dfrac39$ y $0{,}\overline{6}=\dfrac69$.", r"$\dfrac39+\dfrac69=\dfrac99=1$."],
             resultado=r"$\ro{1}$"),
        dict(enunciado=r"Calcula $0{,}1\overline{6}:0{,}\overline{3}$.",
             pasos=[r"$0{,}1\overline{6}=\dfrac{16-1}{90}=\dfrac{15}{90}=\dfrac16$ y $0{,}\overline{3}=\dfrac13$.",
                    r"$\dfrac16:\dfrac13=\dfrac16\cdot3=\dfrac12$."],
             resultado=r"$\ro{\dfrac{1}{2}}$"),
        dict(enunciado=r"Calcula $1{,}\overline{2}\cdot0{,}9$.",
             pasos=[r"$1{,}\overline{2}=\dfrac{12-1}{9}=\dfrac{11}{9}$ y $0{,}9=\dfrac{9}{10}$.", r"$\dfrac{11}{9}\cdot\dfrac{9}{10}=\dfrac{11}{10}$."],
             resultado=r"$\ro{1{,}1}$"),
    ],
    error_frecuente=r"Sumar truncando: $0{,}33+0{,}66=0{,}99$, pero el resultado exacto es $1$.",
    consejo=r"Con decimales periódicos, la regla es simple: «primero a fracción».",
)

B["1M-NUM-RAC-07"] = dict(
    objetivo="Resolver problemas con números racionales.",
    explicacion=[
        r"Para resolver un problema con fracciones, aplica los cuatro pasos: \textbf{1)} identificar qué se pregunta, "
        r"\textbf{2)} reconocer los datos útiles, \textbf{3)} plantear una estrategia y llevarla a cabo, \textbf{4)} "
        r"comprobar la solución.",
        r"Una estrategia muy útil es encontrar \textbf{qué fracción del total} corresponde a una cantidad conocida. Si se "
        r"sabe que $\dfrac{4}{15}$ del total son $24$ km, entonces $\dfrac{1}{15}$ son $6$ km y el total es $15\cdot6$.",
    ],
    pasos=[
        r"Identifica la incógnita (generalmente el total).",
        r"Calcula qué fracción del total corresponde al dato conocido.",
        r"Obtén el total y comprueba con los datos del enunciado.",
    ],
    ejemplos=[
        dict(enunciado=r"Un estanque contiene $\dfrac{1}{6}$ de su capacidad. Si se agregan $64$ litros, llega a la mitad. "
                       r"¿Cuál es su capacidad?",
             pasos=[r"Los $64$ L equivalen a $\dfrac12-\dfrac16=\dfrac13$ del estanque.", r"Capacidad: $64\cdot3=192$ L.",
                    r"Comprobación: $\dfrac{192}{6}+64=32+64=96=\dfrac{192}{2}$ \checkmark"],
             resultado=r"\ro{$192$ L}"),
        dict(enunciado=r"Un ciclista recorre $\dfrac{2}{5}$ de una ruta el primer día y $\dfrac{1}{3}$ el segundo. Si le "
                       r"faltan $24$ km, ¿cuánto mide la ruta?",
             pasos=[r"Recorrió $\dfrac25+\dfrac13=\dfrac{11}{15}$; falta $\dfrac{4}{15}$.", r"$\dfrac{4}{15}$ son $24$ km: $\dfrac{1}{15}$ son $6$ km.",
                    r"Ruta: $15\cdot6=90$ km. Comprobación: $36+30+24=90$ \checkmark"],
             resultado=r"\ro{$90$ km}"),
        dict(enunciado=r"Ana gasta $\dfrac{1}{4}$ de su dinero en un libro y $\dfrac{2}{3}$ de lo que le queda en ropa. Si le "
                       r"quedan $\$\,5{.}000$, ¿cuánto tenía?",
             pasos=[r"Tras el libro le quedan $\dfrac34$.", r"En ropa gasta $\dfrac23\cdot\dfrac34=\dfrac12$ del total.",
                    r"Le queda $1-\dfrac14-\dfrac12=\dfrac14$, que son $\$\,5{.}000$: tenía $\$\,20{.}000$."],
             resultado=r"\ro{$\$\,20{.}000$}"),
    ],
    error_frecuente=r"Calcular «$\dfrac23$ de lo que le queda» como $\dfrac23$ del total. Hay que fijarse de qué cantidad es la fracción.",
    consejo=r"Un dibujo de barra dividida en partes iguales ayuda mucho en estos problemas.",
)
