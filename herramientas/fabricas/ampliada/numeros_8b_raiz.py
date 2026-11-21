"""Teoría ampliada 8B-NUM-RAIZ (Raíz cuadrada)."""

CONTENIDO = "8B-NUM-RAIZ"
CARPETA = "contenido/numeros/8B/raiz_cuadrada"

B = {}

B["8B-NUM-RAIZ-01"] = dict(
    objetivo="Reconocer cuadrados perfectos y decidir si un número lo es.",
    explicacion=[
        r"Un \textbf{cuadrado perfecto} es un número que se obtiene al elevar al cuadrado un número natural: $1=1^2$, "
        r"$4=2^2$, $9=3^2$, $16=4^2$, … Se llaman así porque con esa cantidad de puntos o baldosas se puede armar un "
        r"cuadrado completo.",
        r"Para saber si un número es cuadrado perfecto se busca entre qué cuadrados consecutivos está: si coincide con "
        r"uno, lo es; si queda entre dos, no lo es.",
        r"Un atajo útil: la última cifra de un cuadrado perfecto solo puede ser $0, 1, 4, 5, 6$ o $9$. Si termina en $2$, "
        r"$3$, $7$ u $8$, seguro \textbf{no} es cuadrado perfecto (aunque terminar en esas otras cifras no garantiza que sí lo sea).",
    ],
    definiciones=[dict(titulo="Cuadrados perfectos",
                       contenido=r"n^2:\qquad1,\ 4,\ 9,\ 16,\ 25,\ 36,\ 49,\ 64,\ 81,\ 100,\ 121,\ 144,\dots")],
    pasos=[
        r"Mira la última cifra: si es $2$, $3$, $7$ u $8$, descártalo.",
        r"Busca dos cuadrados consecutivos entre los que esté el número.",
        r"Si coincide con uno de ellos, es cuadrado perfecto.",
    ],
    ejemplos=[
        dict(enunciado=r"¿Es $196$ un cuadrado perfecto?",
             pasos=[r"Termina en $6$: puede serlo.", r"$14^2=196$."],
             resultado=r"\ro{sí}: $196=14^2$"),
        dict(enunciado=r"¿Es $50$ un cuadrado perfecto?",
             pasos=[r"$7^2=49$ y $8^2=64$.", r"$50$ queda entre ellos y no coincide con ninguno."],
             resultado=r"\ro{no}"),
        dict(enunciado=r"Sin calcular, ¿puede ser $378$ un cuadrado perfecto?",
             pasos=[r"Termina en $8$.", r"Ningún cuadrado perfecto termina en $8$."],
             resultado=r"\ro{no}"),
    ],
    error_frecuente=r"Creer que todo número terminado en $1$, $4$, $5$, $6$ o $9$ es cuadrado perfecto: $14$ y $21$ "
                    r"no lo son. La última cifra solo sirve para descartar.",
    consejo=r"Memoriza los cuadrados hasta $20^2=400$: es la herramienta principal de esta unidad.",
)

B["8B-NUM-RAIZ-02"] = dict(
    objetivo="Interpretar la raíz cuadrada como la medida del lado de un cuadrado de área conocida.",
    explicacion=[
        r"Si un cuadrado tiene área $A$, su lado es el número que multiplicado por sí mismo da $A$. Ese número es la "
        r"\textbf{raíz cuadrada} de $A$ y se escribe $\sqrt{A}$. Por ejemplo, un cuadrado de área $81$ cm$^2$ tiene lado "
        r"$\sqrt{81}=9$ cm, porque $9\cdot9=81$.",
        r"Si $A$ es cuadrado perfecto, el lado es un número natural. Si no lo es, el cuadrado existe igual, pero su lado no "
        r"es natural: por ejemplo, un cuadrado de área $30$ tiene lado entre $5$ y $6$.",
    ],
    definiciones=[dict(titulo="Raíz cuadrada", contenido=r"\sqrt{A}=\ell\ \Longleftrightarrow\ \ell^2=A,\quad\ell\geq0")],
    pasos=[
        r"Identifica el área del cuadrado.",
        r"Busca el número que al cuadrado da esa área.",
        r"Si no hay un natural exacto, indica entre qué naturales está el lado.",
    ],
    ejemplos=[
        dict(enunciado=r"Un cuadrado tiene $81$ cm$^2$ de área. ¿Cuánto mide su lado?",
             pasos=[r"$\sqrt{81}$: se busca un número que al cuadrado dé $81$.", r"$9^2=81$."],
             resultado=r"\ro{$9$ cm}"),
        dict(enunciado=r"Con $25$ baldosas cuadradas iguales se quiere armar un cuadrado. ¿Cuántas baldosas van por lado?",
             pasos=[r"$\sqrt{25}=5$, porque $5\cdot5=25$."],
             resultado=r"\ro{$5$ baldosas} por lado"),
        dict(enunciado=r"¿Se puede armar un cuadrado completo con $30$ baldosas?",
             pasos=[r"$5^2=25<30<36=6^2$.", r"$30$ no es cuadrado perfecto: sobran o faltan baldosas."],
             resultado=r"\ro{no}"),
    ],
    error_frecuente=r"Dividir el área por $2$ para obtener el lado: $\sqrt{81}\neq40{,}5$. La raíz busca un número que "
                    r"multiplicado \textbf{por sí mismo} dé el área.",
    consejo=r"Comprueba siempre elevando al cuadrado tu respuesta.",
)

B["8B-NUM-RAIZ-03"] = dict(
    objetivo="Reconocer la raíz cuadrada como operación inversa de elevar al cuadrado.",
    explicacion=[
        r"Elevar al cuadrado y extraer raíz cuadrada son \textbf{operaciones inversas}: una deshace a la otra. Si a un "
        r"número no negativo se le saca raíz y luego se eleva al cuadrado (o al revés), se vuelve al número inicial.",
        r"Por convención, la raíz cuadrada $\sqrt{a}$ es siempre el valor \textbf{no negativo}. Aunque $(-9)^2=81$, se "
        r"define $\sqrt{81}=9$. Además, los números negativos no tienen raíz cuadrada en los números reales, porque ningún "
        r"número al cuadrado da negativo.",
    ],
    definiciones=[dict(titulo="Operaciones inversas", contenido=r"\sqrt{a^2}=a\qquad\left(\sqrt{a}\right)^2=a\qquad(a\geq0)")],
    pasos=[
        r"Identifica si la raíz y el cuadrado se aplican sobre el mismo número.",
        r"Si es así, se cancelan y queda el número (si es no negativo).",
        r"Recuerda que $\sqrt{\ }$ siempre da un resultado no negativo.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $\sqrt{13^2}$.",
             pasos=[r"La raíz deshace el cuadrado: $\sqrt{169}=13$."],
             resultado=r"\ro{$13$}"),
        dict(enunciado=r"Calcula $\left(\sqrt{7}\right)^2$.",
             pasos=[r"El cuadrado deshace la raíz, aunque $\sqrt{7}$ no sea exacta."],
             resultado=r"\ro{$7$}"),
        dict(enunciado=r"¿Por qué $\sqrt{81}=9$ y no $-9$, si $(-9)^2=81$?",
             pasos=[r"Hay dos números cuyo cuadrado es $81$: $9$ y $-9$.",
                    r"El símbolo $\sqrt{\ }$ indica, por convención, el no negativo."],
             resultado=r"$\sqrt{81}=\ro{9}$ (la raíz es \ro{no negativa})"),
    ],
    error_frecuente=r"Calcular $\sqrt{-16}=-4$. Pero $(-4)^2=16$, no $-16$: la raíz cuadrada de un negativo no existe en "
                    r"los números reales.",
    consejo=r"Piensa en el área: un lado no puede medir un número negativo.",
)

B["8B-NUM-RAIZ-04"] = dict(
    objetivo="Calcular raíces cuadradas exactas de números grandes usando factores primos.",
    explicacion=[
        r"Para calcular la raíz de un número grande se descompone en \textbf{factores primos} y se agrupan los factores en "
        r"\textbf{pares iguales}. Como $\sqrt{p^2}=p$, de cada par sale un solo factor fuera de la raíz.",
        r"Si todos los factores forman pares, el número es cuadrado perfecto y la raíz es el producto de un factor de cada "
        r"par. En potencias: se divide cada exponente por $2$.",
        r"Otra estrategia es separar el número en un producto de cuadrados conocidos: $3{.}600=36\cdot100$.",
    ],
    definiciones=[dict(titulo="Raíz con factores", contenido=r"\sqrt{p^2\cdot q^2}=p\cdot q\qquad\sqrt{p^{2k}}=p^k")],
    pasos=[
        r"Descompón el número en factores primos y escríbelo con potencias.",
        r"Verifica que todos los exponentes sean pares.",
        r"Divide cada exponente por $2$ y multiplica.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $\sqrt{3{.}600}$.",
             pasos=[r"$3{.}600=36\cdot100$, ambos cuadrados perfectos.", r"$\sqrt{36}\cdot\sqrt{100}=6\cdot10=60$."],
             resultado=r"\ro{$60$}"),
        dict(enunciado=r"Calcula $\sqrt{1{.}764}$.",
             pasos=[r"$1{.}764=2^2\cdot3^2\cdot7^2$.", r"Un factor de cada par: $2\cdot3\cdot7=42$.",
                    r"Comprobación: $42^2=1{.}764$ \checkmark"],
             resultado=r"\ro{$42$}"),
        dict(enunciado=r"Calcula $\sqrt{576}$.",
             pasos=[r"$576=2^6\cdot3^2$.", r"Exponentes a la mitad: $2^3\cdot3=8\cdot3=24$."],
             resultado=r"\ro{$24$}"),
    ],
    error_frecuente=r"Sacar la raíz de cada factor por separado sin agruparlos en pares: en $2^6$ la raíz es $2^3$, no $2$.",
    consejo=r"Si al descomponer algún exponente queda impar, el número no es cuadrado perfecto.",
)

B["8B-NUM-RAIZ-05"] = dict(
    objetivo="Estimar raíces cuadradas no exactas ubicándolas entre dos naturales consecutivos.",
    explicacion=[
        r"Si un número no es cuadrado perfecto, su raíz no es natural, pero se puede \textbf{estimar}: si $n$ está entre "
        r"dos cuadrados perfectos consecutivos $a^2$ y $b^2$, su raíz está entre $a$ y $b$.",
        r"Además, se puede decir a cuál de los dos está más cerca, comparando la distancia de $n$ a cada cuadrado. Por "
        r"ejemplo, $99$ está a $1$ de $100$ y a $18$ de $81$: $\sqrt{99}$ está muy cerca de $10$.",
    ],
    definiciones=[dict(titulo="Estimación", contenido=r"a^2<n<b^2\quad\Longrightarrow\quad a<\sqrt{n}<b")],
    pasos=[
        r"Busca los cuadrados perfectos consecutivos entre los que está el número.",
        r"Escribe la desigualdad con sus raíces.",
        r"Indica a qué natural está más cerca.",
    ],
    ejemplos=[
        dict(enunciado=r"Estima $\sqrt{30}$.",
             pasos=[r"$25<30<36$, es decir, $5^2<30<6^2$.", r"$30$ está a $5$ de $25$ y a $6$ de $36$: algo más cerca de $5$."],
             resultado=r"\ro{$5<\sqrt{30}<6$}, más cerca de $5$"),
        dict(enunciado=r"Estima $\sqrt{99}$.",
             pasos=[r"$81<99<100$.", r"$99$ está a solo $1$ de $100$."],
             resultado=r"\ro{$9<\sqrt{99}<10$}, muy cerca de $10$"),
        dict(enunciado=r"Estima $\sqrt{150}$.",
             pasos=[r"$12^2=144$ y $13^2=169$.", r"$144<150<169$."],
             resultado=r"\ro{$12<\sqrt{150}<13$}"),
    ],
    error_frecuente=r"Estimar la raíz dividiendo por $2$: $\sqrt{30}$ no es cerca de $15$. Basta comprobar: $15^2=225$.",
    consejo=r"Usa la lista de cuadrados perfectos como «escalera»: ubica el número entre dos peldaños.",
)

B["8B-NUM-RAIZ-06"] = dict(
    objetivo="Aproximar raíces cuadradas a la décima mediante tanteo.",
    explicacion=[
        r"Para aproximar una raíz no exacta a la décima, primero se ubica entre dos naturales. Luego se prueban decimales "
        r"(\textbf{tanteo}), elevándolos al cuadrado, hasta encontrar dos décimas consecutivas cuyos cuadrados encierren "
        r"al número.",
        r"Para elegir la aproximación, se mira cuál de los dos cuadrados está más cerca del número. Así se obtiene la "
        r"raíz con una cifra decimal.",
    ],
    pasos=[
        r"Ubica la raíz entre dos naturales.",
        r"Prueba décimas, elevando al cuadrado, hasta encerrar el número.",
        r"Elige la décima cuyo cuadrado está más cerca del número.",
    ],
    ejemplos=[
        dict(enunciado=r"Aproxima $\sqrt{20}$ a la décima.",
             pasos=[r"$4^2=16$ y $5^2=25$: está entre $4$ y $5$, más cerca de $4$.",
                    r"$4{,}4^2=19{,}36$ y $4{,}5^2=20{,}25$: está entre $4{,}4$ y $4{,}5$.",
                    r"$20{,}25$ está a $0{,}25$ de $20$ y $19{,}36$ está a $0{,}64$: más cerca de $4{,}5$."],
             resultado=r"$\sqrt{20}\approx\ro{4{,}5}$"),
        dict(enunciado=r"Aproxima $\sqrt{2}$ a la décima.",
             pasos=[r"$1{,}4^2=1{,}96$ y $1{,}5^2=2{,}25$.", r"$1{,}96$ está más cerca de $2$."],
             resultado=r"$\sqrt{2}\approx\ro{1{,}4}$"),
        dict(enunciado=r"Aproxima $\sqrt{60}$ a la décima.",
             pasos=[r"$7^2=49$ y $8^2=64$: más cerca de $8$.", r"$7{,}7^2=59{,}29$ y $7{,}8^2=60{,}84$.",
                    r"Distancias: $0{,}71$ y $0{,}84$: más cerca de $7{,}7$."],
             resultado=r"$\sqrt{60}\approx\ro{7{,}7}$"),
    ],
    error_frecuente=r"Elevar al cuadrado mal los decimales: $4{,}5^2$ no es $16{,}25$, es $4{,}5\cdot4{,}5=20{,}25$.",
    consejo=r"Empieza probando por la décima que crees más cercana según la estimación: ahorras pasos.",
)

B["8B-NUM-RAIZ-07"] = dict(
    objetivo="Ubicar raíces cuadradas en la recta numérica y ordenarlas.",
    explicacion=[
        r"Una raíz no exacta se ubica en la recta entre los naturales que la encierran: como $4<7<9$, $\sqrt{7}$ está entre "
        r"$2$ y $3$, y más cerca de $3$ porque $7$ está más cerca de $9$.",
        r"Algunas raíces se pueden ubicar \textbf{exactamente} con regla y compás. La diagonal de un cuadrado de lado $1$ "
        r"mide $\sqrt{2}$: si se apoya el compás en el $0$ y se abre hasta el otro extremo de la diagonal, al girarlo se "
        r"marca $\sqrt{2}$ en la recta.",
        r"Para ordenar raíces basta comparar los números que están dentro: si $a<b$, entonces $\sqrt{a}<\sqrt{b}$. Un "
        r"natural se puede escribir como raíz para compararlo: $3=\sqrt{9}$.",
    ],
    definiciones=[dict(titulo="Ubicación", contenido=r"n^2<a<(n+1)^2\ \Rightarrow\ n<\sqrt{a}<n+1\qquad a<b\Rightarrow\sqrt{a}<\sqrt{b}")],
    pasos=[
        r"Encierra la raíz entre dos naturales consecutivos.",
        r"Estima su posición según la cercanía a cada cuadrado.",
        r"Para ordenar, escribe todo como raíz y compara los radicandos.",
    ],
    ejemplos=[
        dict(enunciado=r"Explica cómo ubicar $\sqrt{2}$ exactamente en la recta.",
             pasos=[r"Se dibuja un cuadrado de lado $1$ sobre la recta, con un vértice en $0$.",
                    r"Su diagonal mide $\sqrt{2}$; con el compás se lleva esa medida a la recta desde el $0$."],
             resultado=r"$\sqrt{2}$ queda \ro{entre $1$ y $2$}, cerca de $1{,}4$"),
        dict(enunciado=r"¿Entre qué naturales está $\sqrt{7}$? ¿A cuál está más cerca?",
             pasos=[r"$4<7<9$, así que $2<\sqrt{7}<3$.", r"$7$ está a $2$ de $9$ y a $3$ de $4$: más cerca de $3$."],
             resultado=r"\ro{entre $2$ y $3$}, más cerca de $3$"),
        dict(enunciado=r"Ordena de menor a mayor: $3$, $\sqrt{10}$, $\sqrt{5}$, $\sqrt{8}$.",
             pasos=[r"$3=\sqrt{9}$.", r"Radicandos: $5<8<9<10$."],
             resultado=r"\ro{$\sqrt{5}<\sqrt{8}<3<\sqrt{10}$}"),
    ],
    error_frecuente=r"Ubicar $\sqrt{7}$ cerca del $7$ en la recta. La raíz de $7$ es un número mucho menor: entre $2$ y $3$.",
    consejo=r"Para comparar un natural con una raíz, eleva el natural al cuadrado y compara los radicandos.",
)

B["8B-NUM-RAIZ-08"] = dict(
    objetivo="Calcular raíces cuadradas de fracciones y decimales.",
    explicacion=[
        r"La raíz cuadrada de una fracción es la raíz del numerador dividida por la raíz del denominador: "
        r"$\sqrt{\dfrac{25}{64}}=\dfrac{5}{8}$, porque $\left(\dfrac{5}{8}\right)^2=\dfrac{25}{64}$.",
        r"Para un decimal, se escribe primero como fracción decimal: $0{,}49=\dfrac{49}{100}$, y entonces "
        r"$\sqrt{0{,}49}=\dfrac{7}{10}=0{,}7$. Un decimal tiene raíz exacta cuando su fracción decimal tiene numerador y "
        r"denominador cuadrados perfectos (el denominador debe ser $100$, $10{.}000$, …, es decir, una cantidad par de decimales).",
        r"Observa que la raíz de un número entre $0$ y $1$ es \textbf{mayor} que el número: $\sqrt{0{,}49}=0{,}7>0{,}49$.",
    ],
    definiciones=[dict(titulo="Raíz de una fracción", contenido=r"\sqrt{\dfrac{a}{b}}=\dfrac{\sqrt{a}}{\sqrt{b}}")],
    pasos=[
        r"Si es decimal, escríbelo como fracción decimal.",
        r"Calcula la raíz del numerador y la del denominador.",
        r"Escribe el resultado como fracción o decimal y compruébalo elevando al cuadrado.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $\sqrt{\dfrac{25}{64}}$.",
             pasos=[r"$\sqrt{25}=5$ y $\sqrt{64}=8$."],
             resultado=r"\ro{$\dfrac{5}{8}$}"),
        dict(enunciado=r"Calcula $\sqrt{0{,}49}$.",
             pasos=[r"$0{,}49=\dfrac{49}{100}$.", r"$\dfrac{\sqrt{49}}{\sqrt{100}}=\dfrac{7}{10}=0{,}7$.",
                    r"Comprobación: $0{,}7^2=0{,}49$ \checkmark"],
             resultado=r"\ro{$0{,}7$}"),
        dict(enunciado=r"Calcula $\sqrt{1{,}44}$.",
             pasos=[r"$1{,}44=\dfrac{144}{100}$.", r"$\dfrac{12}{10}=1{,}2$."],
             resultado=r"\ro{$1{,}2$}"),
    ],
    error_frecuente=r"Pensar que $\sqrt{0{,}49}=0{,}07$. Al elevar $0{,}07$ al cuadrado se obtiene $0{,}0049$, no $0{,}49$.",
    consejo=r"La raíz de un decimal tiene la mitad de cifras decimales: $0{,}49$ (dos) $\to0{,}7$ (una).",
)

B["8B-NUM-RAIZ-09"] = dict(
    objetivo="Aplicar las propiedades de la raíz cuadrada en productos y cocientes, y reconocer que no se distribuye en sumas.",
    explicacion=[
        r"La raíz de un \textbf{producto} es el producto de las raíces: $\sqrt{a\cdot b}=\sqrt{a}\cdot\sqrt{b}$. La raíz de "
        r"un \textbf{cociente} es el cociente de las raíces. Estas propiedades permiten calcular raíces separando en "
        r"factores conocidos, o juntar raíces que por separado no son exactas: $\sqrt{2}\cdot\sqrt{8}=\sqrt{16}=4$.",
        r"En cambio, la raíz \textbf{no} se distribuye en sumas ni restas: $\sqrt{9+16}=\sqrt{25}=5$, mientras que "
        r"$\sqrt{9}+\sqrt{16}=3+4=7$.",
    ],
    definiciones=[dict(titulo="Propiedades",
                       contenido=r"\sqrt{a\cdot b}=\sqrt{a}\cdot\sqrt{b}\qquad\sqrt{a:b}=\sqrt{a}:\sqrt{b}\qquad"
                                 r"\sqrt{a+b}\neq\sqrt{a}+\sqrt{b}")],
    pasos=[
        r"Si hay un producto o cociente, puedes separar o juntar las raíces.",
        r"Si hay una suma o resta dentro de la raíz, calcula primero la operación interior.",
        r"Calcula la raíz final.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $\sqrt{4\cdot25}$ de dos maneras.",
             pasos=[r"Separando: $\sqrt{4}\cdot\sqrt{25}=2\cdot5=10$.", r"Directamente: $\sqrt{100}=10$ \checkmark"],
             resultado=r"\ro{$10$}"),
        dict(enunciado=r"Calcula $\sqrt{2}\cdot\sqrt{8}$.",
             pasos=[r"Por separado no son exactas; se juntan: $\sqrt{2\cdot8}=\sqrt{16}$.", r"$=4$."],
             resultado=r"\ro{$4$}"),
        dict(enunciado=r"¿Es $\sqrt{9+16}=\sqrt{9}+\sqrt{16}$?",
             pasos=[r"$\sqrt{9+16}=\sqrt{25}=5$.", r"$\sqrt{9}+\sqrt{16}=3+4=7$."],
             resultado=r"\ro{no son iguales}: $5\neq7$"),
    ],
    error_frecuente=r"Distribuir la raíz en una suma: $\sqrt{9+16}\neq3+4$. Primero se suma lo que está dentro de la raíz.",
    consejo=r"La raíz actúa como un paréntesis: lo de adentro se resuelve primero, salvo que sea un producto o un cociente.",
)

B["8B-NUM-RAIZ-10"] = dict(
    objetivo="Resolver operaciones combinadas que incluyen raíces cuadradas.",
    explicacion=[
        r"En las operaciones combinadas, las raíces tienen la misma prioridad que las potencias: se calculan antes que las "
        r"multiplicaciones, divisiones, sumas y restas.",
        r"Lo que está \textbf{bajo el signo de raíz} se resuelve primero, como si estuviera entre paréntesis. Lo mismo ocurre "
        r"con el numerador y el denominador de una fracción.",
    ],
    pasos=[
        r"Resuelve lo que está dentro de las raíces y paréntesis.",
        r"Calcula potencias y raíces.",
        r"Multiplica y divide; luego suma y resta.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $3\cdot\sqrt{49}-2^3$.",
             pasos=[r"Raíz y potencia: $3\cdot7-8$.", r"$21-8=13$."],
             resultado=r"\ro{$13$}"),
        dict(enunciado=r"Calcula $\sqrt{5^2-4^2}$.",
             pasos=[r"Dentro de la raíz: $25-16=9$.", r"$\sqrt{9}=3$."],
             resultado=r"\ro{$3$}"),
        dict(enunciado=r"Calcula $\dfrac{\sqrt{81}+\sqrt{9}}{\sqrt{16}}$.",
             pasos=[r"Numerador: $9+3=12$. Denominador: $4$.", r"$12:4=3$."],
             resultado=r"\ro{$3$}"),
    ],
    error_frecuente=r"Calcular $\sqrt{5^2-4^2}$ como $5-4=1$. La raíz no se distribuye en la resta: primero se calcula $25-16$.",
    consejo=r"Escribe un paso por línea: primero «lo de adentro», después las raíces, después el resto.",
)

B["8B-NUM-RAIZ-11"] = dict(
    objetivo="Usar raíces cuadradas para resolver situaciones geométricas con cuadrados.",
    explicacion=[
        r"Cuando se conoce el área $A$ de un cuadrado, su lado es $\sqrt{A}$. Con el lado se pueden calcular otras medidas: "
        r"el perímetro ($4\sqrt{A}$), la cantidad de piezas que caben por lado o las dimensiones de figuras formadas por "
        r"varios cuadrados.",
        r"Si el área no es un cuadrado perfecto, el lado se aproxima (por ejemplo, a la décima) y el resultado final también "
        r"queda aproximado.",
    ],
    definiciones=[dict(titulo="Cuadrado de área $A$", contenido=r"\text{lado}=\sqrt{A}\qquad P=4\sqrt{A}")],
    pasos=[
        r"Calcula el lado con la raíz del área.",
        r"Usa el lado para calcular la medida pedida.",
        r"Si la raíz no es exacta, aproxima y explícalo en la respuesta.",
    ],
    ejemplos=[
        dict(enunciado=r"Un huerto cuadrado tiene $64$ m$^2$. ¿Cuál es su perímetro?",
             pasos=[r"Lado: $\sqrt{64}=8$ m.", r"$P=4\cdot8=32$ m."],
             resultado=r"\ro{$32$ m}"),
        dict(enunciado=r"Un cuadrado tiene $50$ cm$^2$ de área. Aproxima su lado a la décima.",
             pasos=[r"$7^2=49$: el lado es un poco más de $7$.", r"$7{,}1^2=50{,}41$ y $7{,}0^2=49$: más cerca de $7{,}1$."],
             resultado=r"lado $\approx\ro{7{,}1}$ cm"),
        dict(enunciado=r"Dos cuadrados de áreas $9$ y $16$ cm$^2$ se ponen uno al lado del otro, alineados por la base. "
                       r"¿Cuánto mide el largo total?",
             pasos=[r"Lados: $\sqrt{9}=3$ cm y $\sqrt{16}=4$ cm.", r"Largo: $3+4=7$ cm."],
             resultado=r"\ro{$7$ cm}"),
    ],
    error_frecuente=r"Sumar las áreas y sacar la raíz: $\sqrt{9+16}=5$ no es el largo total de los dos cuadrados juntos.",
    consejo=r"Haz un dibujo con las medidas: te ayudará a decidir qué se suma y qué se multiplica.",
)

B["8B-NUM-RAIZ-12"] = dict(
    objetivo="Resolver problemas con raíces cuadradas siguiendo cuatro pasos.",
    explicacion=[
        r"Para resolver un problema conviene seguir cuatro pasos: \textbf{1)} identificar qué se pregunta, \textbf{2)} "
        r"identificar los datos útiles, \textbf{3)} pensar una estrategia y llevarla a cabo, y \textbf{4)} comprobar la "
        r"solución.",
        r"La raíz cuadrada aparece cuando se conoce un área (o una cantidad que forma un cuadrado) y se necesita el lado. "
        r"Para comprobar, se eleva el lado al cuadrado y se verifica que dé el área original.",
    ],
    pasos=[
        r"Identifica qué se pregunta.",
        r"Obtén el lado con la raíz cuadrada.",
        r"Usa el lado para responder (perímetro, piezas, distancias).",
        r"Comprueba elevando al cuadrado y responde.",
    ],
    ejemplos=[
        dict(enunciado=r"Un terreno cuadrado tiene $196$ m$^2$ de área. ¿Cuántos metros de malla se necesitan para cercarlo?",
             pasos=[r"Se pide el perímetro.", r"Lado: $\sqrt{196}=14$ m. Perímetro: $4\cdot14=56$ m.",
                    r"Comprobación: $14^2=196$ \checkmark"],
             resultado=r"se necesitan \ro{$56$ m} de malla"),
        dict(enunciado=r"Un patio cuadrado de $64$ m$^2$ se cubre con baldosas cuadradas de $50$ cm de lado. ¿Cuántas "
                       r"baldosas van por lado y cuántas en total?",
             pasos=[r"Lado del patio: $\sqrt{64}=8$ m. Baldosa: $0{,}5$ m.", r"Por lado: $8:0{,}5=16$. Total: $16^2=256$.",
                    r"Comprobación: cada baldosa cubre $0{,}25$ m$^2$ y $256\cdot0{,}25=64$ \checkmark"],
             resultado=r"\ro{$16$ por lado} y \ro{$256$ baldosas}"),
        dict(enunciado=r"Un curso de $36$ estudiantes se ordena en un cuadrado para una foto. ¿Cuántos estudiantes van por fila?",
             pasos=[r"Filas y columnas iguales: $\sqrt{36}=6$."],
             resultado=r"\ro{$6$ estudiantes} por fila"),
    ],
    error_frecuente=r"Calcular el perímetro multiplicando el área por $4$: $4\cdot196$ no tiene sentido. Primero hay que "
                    r"obtener el lado con la raíz.",
    consejo=r"Cuida las unidades: si la baldosa está en cm y el patio en m, conviértelas antes de dividir.",
)
