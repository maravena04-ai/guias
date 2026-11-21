"""Teoría ampliada 7B-NUM-ENT (Números enteros: adición y sustracción)."""

CONTENIDO = "7B-NUM-ENT"
CARPETA = "contenido/numeros/7B/enteros"

P = "[[fig:7B-NUM-ENT-F003]]"  # ficha +1
N = "[[fig:7B-NUM-ENT-F004]]"  # ficha -1

B = {}

B["7B-NUM-ENT-01"] = dict(
    objetivo="Representar con números enteros situaciones con sentidos opuestos respecto de un punto de referencia.",
    explicacion=[
        r"Muchas situaciones tienen dos \textbf{sentidos opuestos} respecto de un punto de referencia: temperaturas sobre o "
        r"bajo cero, alturas sobre o bajo el nivel del mar, ganancias o pérdidas, pisos sobre o bajo la calle, años después o "
        r"antes de Cristo.",
        r"Para representarlas se usan los \textbf{números enteros}: el punto de referencia es el $0$, un sentido se indica "
        r"con números \textbf{positivos} ($+5$ o simplemente $5$) y el otro con números \textbf{negativos} ($-5$).",
        r"Los enteros son los naturales, sus opuestos y el cero: $\ldots,-3,-2,-1,0,1,2,3,\ldots$ El cero no es positivo "
        r"ni negativo.",
    ],
    pasos=[
        r"Identifica el punto de referencia de la situación: ese valor será el $0$.",
        r"Decide qué sentido es positivo (sobre, ganar, subir, después) y cuál negativo (bajo, perder, bajar, antes).",
        r"Escribe el número con su signo y su unidad.",
    ],
    ejemplos=[
        dict(enunciado=r"Representa con un número entero: un buzo se encuentra a $15$ m de profundidad.",
             pasos=[r"El punto de referencia es el nivel del mar ($0$ m).",
                    r"El buzo está bajo ese nivel, que es el sentido negativo."],
             resultado=r"\ro{$-15$ m}"),
        dict(enunciado=r"En una cuenta bancaria se registra un depósito de $\$\,8{.}000$ y un cargo de $\$\,2{.}500$. "
                       r"Represéntalos con números enteros.",
             pasos=[r"El depósito aumenta el saldo: es positivo.",
                    r"El cargo disminuye el saldo: es negativo."],
             resultado=r"depósito \ro{$+8{.}000$}; cargo \ro{$-2{.}500$}"),
        dict(enunciado=r"Un ascensor sube $4$ pisos y luego baja $4$ pisos. Representa el movimiento y di dónde queda.",
             pasos=[r"Subir $4$ pisos es $+4$ y bajar $4$ pisos es $-4$.",
                    r"Los dos movimientos tienen igual tamaño y sentidos opuestos: se anulan, $(+4)+(-4)=0$."],
             resultado=r"$(+4)+(-4)=\ro{0}$: queda en el mismo piso donde partió"),
    ],
    error_frecuente=r"Elegir el signo por la palabra y no por el sentido. «Perdió $3$ kg» es $-3$, pero «la deuda bajó en "
                    r"$\$\,1{.}000$» mejora el saldo, así que es $+1{.}000$.",
    consejo=r"Dibuja una recta vertical con el $0$ en el punto de referencia (el nivel del mar, la planta baja): ayuda a "
            r"ver qué queda arriba (positivo) y qué abajo (negativo).",
)

B["7B-NUM-ENT-02"] = dict(
    objetivo="Ubicar números enteros en la recta numérica y compararlos.",
    explicacion=[
        r"En la recta numérica el $0$ está al centro, los enteros positivos a su derecha y los negativos a su izquierda, "
        r"todos separados por la misma distancia.",
        r"Un número es \textbf{mayor} que otro si está \textbf{más a la derecha}. Por eso todo positivo es mayor que el "
        r"cero, y el cero es mayor que todo negativo.",
        r"Entre dos negativos, es mayor el que está \textbf{más cerca del cero}: $-3$ es mayor que $-7$, aunque $7$ sea "
        r"mayor que $3$. Piensa en temperaturas: $-3^\circ$C es menos frío que $-7^\circ$C.",
    ],
    pasos=[
        r"Ubica los números en la recta (o imagínala).",
        r"El que está más a la derecha es el mayor.",
        r"Para ordenar de menor a mayor, escríbelos de izquierda a derecha según su posición.",
    ],
    ejemplos=[
        dict(enunciado=r"Compara $-4$ y $2$ usando los símbolos $<$ o $>$.",
             pasos=[r"$-4$ está a la izquierda del cero y $2$ a la derecha.",
                    r"El que está más a la izquierda es el menor."],
             resultado=r"\ro{$-4<2$}"),
        dict(enunciado=r"Compara $-7$ y $-3$.",
             pasos=[r"Ambos son negativos; $-3$ está a $3$ unidades del cero y $-7$ a $7$ unidades.",
                    r"$-3$ está más cerca del cero, es decir, más a la derecha: es el mayor."],
             resultado=r"\ro{$-7<-3$}"),
        dict(enunciado=r"Ordena de menor a mayor: $3$, $-8$, $0$, $-1$.",
             pasos=[r"Negativos primero, del más lejano al más cercano al cero: $-8$, luego $-1$.",
                    r"Después el $0$ y al final el positivo $3$."],
             resultado=r"\ro{$-8<-1<0<3$}"),
    ],
    error_frecuente=r"Comparar los negativos como si fueran naturales y decir que $-7>-3$ «porque $7$ es mayor que $3$». "
                    r"En los negativos es al revés: el que tiene mayor valor absoluto es el menor.",
    consejo=r"Cuando dudes, piensa en el termómetro: la temperatura más alta es la mayor, y $-2^\circ$C es más alta que "
            r"$-10^\circ$C.",
)

B["7B-NUM-ENT-03"] = dict(
    objetivo="Determinar el opuesto y el valor absoluto de un número entero.",
    explicacion=[
        r"Dos números son \textbf{opuestos} si están a la misma distancia del cero pero en lados distintos de la recta: "
        r"$5$ y $-5$ son opuestos. El opuesto de $a$ se escribe $-a$, así que el opuesto de un negativo es positivo: "
        r"$-(-5)=5$. El opuesto de $0$ es $0$.",
        r"El \textbf{valor absoluto} de un número, que se escribe $|a|$, es su \textbf{distancia al cero}. Como una "
        r"distancia nunca es negativa, el valor absoluto es siempre positivo o cero: $|-5|=5$ y $|5|=5$.",
        r"Dos números opuestos tienen el mismo valor absoluto, y su suma es cero.",
    ],
    definiciones=[dict(titulo="Opuesto y valor absoluto",
                       contenido=r"\text{opuesto de }a=-a\qquad |a|=\text{distancia de }a\text{ al }0")],
    pasos=[
        r"Para el opuesto, cambia el signo del número.",
        r"Para el valor absoluto, cuenta cuántas unidades separan al número del cero (quita el signo).",
    ],
    ejemplos=[
        dict(enunciado=r"Escribe el opuesto de $8$ y el opuesto de $-13$.",
             pasos=[r"$8$ está a $8$ unidades a la derecha del cero; su opuesto está a $8$ unidades a la izquierda: $-8$.",
                    r"$-13$ está a $13$ unidades a la izquierda; su opuesto está a la derecha: $13$."],
             resultado=r"opuesto de $8$: \ro{$-8$}; opuesto de $-13$: \ro{$13$}"),
        dict(enunciado=r"Calcula $|-9|$, $|14|$ y $|0|$.",
             pasos=[r"$-9$ está a $9$ unidades del cero: $|-9|=9$.",
                    r"$14$ está a $14$ unidades: $|14|=14$.", r"El cero está a distancia $0$ de sí mismo: $|0|=0$."],
             resultado=r"\ro{$9$}, \ro{$14$} y \ro{$0$}"),
        dict(enunciado=r"¿Qué números enteros tienen valor absoluto $6$?",
             pasos=[r"Se buscan los números que están a $6$ unidades del cero.",
                    r"Hay uno a cada lado: $6$ y $-6$."],
             resultado=r"\ro{$6$ y $-6$}"),
    ],
    error_frecuente=r"Pensar que el valor absoluto «cambia el signo». $|-9|=9$, pero $|9|$ no es $-9$: el valor absoluto "
                    r"nunca da un número negativo.",
    consejo=r"Lee $|a|$ como «a qué distancia está $a$ del cero»: así nunca te equivocarás de signo.",
)

B["7B-NUM-ENT-04"] = dict(
    objetivo="Calcular la distancia entre dos números enteros en la recta numérica.",
    explicacion=[
        r"La \textbf{distancia} entre dos enteros es la cantidad de unidades que los separan en la recta numérica. Como es "
        r"una distancia, nunca es negativa.",
        r"Se calcula restando el menor al mayor. Si los números tienen distinto signo, la distancia es la suma de sus "
        r"distancias al cero; por ejemplo, entre $-4$ y $3$ hay $4+3=7$ unidades.",
        r"También se puede escribir con el valor absoluto de la diferencia, $|a-b|$, que da lo mismo sin importar el orden.",
    ],
    definiciones=[dict(titulo="Distancia entre enteros", contenido=r"d(a,b)=|a-b|=\text{mayor}-\text{menor}")],
    pasos=[
        r"Identifica cuál de los dos números es mayor.",
        r"Resta: mayor menos menor (recuerda que restar un negativo es sumar).",
        r"Si buscas los números a cierta distancia de otro, avanza esa cantidad hacia la derecha y hacia la izquierda.",
    ],
    ejemplos=[
        dict(enunciado=r"¿Cuál es la distancia entre $-4$ y $3$?",
             pasos=[r"El mayor es $3$ y el menor $-4$.",
                    r"$3-(-4)=3+4=7$: hay $4$ unidades de $-4$ al $0$ y $3$ más hasta el $3$."],
             resultado=r"\ro{$7$ unidades}"),
        dict(enunciado=r"¿Cuál es la distancia entre $-9$ y $-2$?",
             pasos=[r"El mayor es $-2$ (está más cerca del cero).",
                    r"$-2-(-9)=-2+9=7$."],
             resultado=r"\ro{$7$ unidades}"),
        dict(enunciado=r"¿Qué enteros están a $5$ unidades de $-1$?",
             pasos=[r"Hacia la derecha: $-1+5=4$.", r"Hacia la izquierda: $-1-5=-6$."],
             resultado=r"\ro{$4$ y $-6$}"),
    ],
    error_frecuente=r"Restar solo los números sin signo: entre $-4$ y $3$ no hay $4-3=1$ unidad, sino $7$. Cuando están a "
                    r"distintos lados del cero, las distancias se suman.",
    consejo=r"Si dudas, dibuja la recta y cuenta los saltos de uno en uno: es la forma más segura de comprobar.",
)

B["7B-NUM-ENT-05"] = dict(
    objetivo="Sumar números enteros con fichas y con la regla de los signos.",
    explicacion=[
        rf"Para sumar enteros se pueden usar \textbf{{fichas}}: {P}\ vale $+1$ y {N}\ vale $-1$. Un par {P}{N}\ es un "
        r"\textbf{par nulo} y vale $0$, porque $(+1)+(-1)=0$. Para sumar se juntan las fichas de ambos números, se "
        r"eliminan los pares nulos y se cuenta lo que queda.",
        r"De las fichas sale la \textbf{regla}: si los números tienen el \textbf{mismo signo}, se suman sus valores absolutos "
        r"y se conserva el signo. Si tienen \textbf{distinto signo}, se restan sus valores absolutos (mayor menos menor) y "
        r"el resultado lleva el signo del que tiene mayor valor absoluto.",
    ],
    definiciones=[dict(titulo="Regla de la adición",
                       contenido=r"\text{igual signo: se suman y se conserva el signo}\\"
                                 r"\text{distinto signo: se restan y gana el signo del mayor valor absoluto}")],
    pasos=[
        r"Mira los signos de los dos sumandos.",
        r"Si son iguales, suma los valores absolutos y deja el signo común.",
        r"Si son distintos, resta el menor valor absoluto al mayor y pon el signo del número con mayor valor absoluto.",
    ],
    ejemplos=[
        dict(enunciado=rf"Calcula $(-3)+5$ con fichas.",
             pasos=[rf"$-3$ son {N}{N}{N}\ y $5$ son {P}{P}{P}{P}{P}.",
                    rf"Se forman $3$ pares nulos, que valen $0$, y quedan {P}{P}."],
             resultado=r"$(-3)+5=\ro{2}$"),
        dict(enunciado=r"Calcula $(-7)+(-5)$.",
             pasos=[r"Ambos son negativos (igual signo): se suman los valores absolutos, $7+5=12$.",
                    r"Se conserva el signo negativo: es como juntar $7$ y $5$ fichas negativas."],
             resultado=r"$(-7)+(-5)=\ro{-12}$"),
        dict(enunciado=r"Calcula $15+(-22)$.",
             pasos=[r"Distinto signo: se restan los valores absolutos, $22-15=7$.",
                    r"Gana el signo de $-22$, que tiene mayor valor absoluto: hay más fichas negativas."],
             resultado=r"$15+(-22)=\ro{-7}$"),
    ],
    error_frecuente=r"Sumar siempre los valores absolutos: $15+(-22)$ no es $37$ ni $-37$. Con signos distintos, los "
                    r"números se «compensan» y se restan.",
    consejo=r"Antes de calcular, anticipa el signo del resultado: ¿hay más «positivo» o más «negativo»? Así detectas "
            r"errores de inmediato.",
)

B["7B-NUM-ENT-06"] = dict(
    objetivo="Representar la adición de enteros como desplazamientos en la recta numérica.",
    explicacion=[
        r"La adición también se puede ver como un \textbf{desplazamiento} en la recta numérica. Se parte en el "
        r"\textbf{primer sumando} y el segundo sumando indica cuánto y hacia dónde moverse.",
        r"Si el segundo sumando es \textbf{positivo} se avanza hacia la \textbf{derecha}; si es \textbf{negativo}, hacia la "
        r"\textbf{izquierda}. La cantidad de unidades es su valor absoluto. El punto de llegada es el resultado.",
    ],
    definiciones=[dict(titulo="Adición en la recta",
                       contenido=r"a+b:\ \text{desde }a\text{ se avanzan }|b|\text{ unidades}\\"
                                 r"\text{a la derecha si }b>0\text{, a la izquierda si }b<0")],
    pasos=[
        r"Marca el primer sumando en la recta.",
        r"Mira el signo del segundo sumando para saber la dirección.",
        r"Avanza tantas unidades como indica su valor absoluto y lee dónde llegas.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $3+(-7)$ en la recta numérica.",
             pasos=[r"Se parte en $3$.",
                    r"El segundo sumando es $-7$: se avanzan $7$ unidades hacia la izquierda.",
                    r"$3\to2\to1\to0\to-1\to-2\to-3\to-4$."],
             resultado=r"$3+(-7)=\ro{-4}$"),
        dict(enunciado=r"Calcula $(-1)+(-4)$ en la recta numérica.",
             pasos=[r"Se parte en $-1$.", r"Se avanzan $4$ unidades hacia la izquierda: se llega a $-5$."],
             resultado=r"$(-1)+(-4)=\ro{-5}$"),
        dict(enunciado=r"Calcula $(-6)+6$ y explica el resultado.",
             pasos=[r"Se parte en $-6$ y se avanzan $6$ unidades hacia la derecha.",
                    r"Se llega exactamente al $0$, porque $-6$ y $6$ son opuestos."],
             resultado=r"$(-6)+6=\ro{0}$"),
    ],
    error_frecuente=r"Partir desde el cero en vez del primer sumando. En $3+(-7)$ hay que comenzar en $3$; si se parte en "
                    r"$0$ se obtiene $-7$, que es incorrecto.",
    consejo=r"Dibuja flechas: una desde el $0$ hasta el primer sumando y otra, a continuación, del largo del segundo. La "
            r"punta de la segunda flecha es el resultado.",
)

B["7B-NUM-ENT-07"] = dict(
    objetivo="Aplicar las propiedades de la adición de enteros para calcular de forma más simple.",
    explicacion=[
        r"La adición de enteros cumple las mismas propiedades que la de los naturales, y además una nueva. "
        r"\textbf{Conmutativa}: el orden de los sumandos no altera la suma, $a+b=b+a$. \textbf{Asociativa}: se pueden "
        r"agrupar de distintas formas, $(a+b)+c=a+(b+c)$. \textbf{Elemento neutro}: sumar $0$ no cambia el número.",
        r"La nueva es el \textbf{elemento inverso}: todo entero tiene un opuesto, y la suma de ambos es cero, $a+(-a)=0$.",
        r"Gracias a estas propiedades se pueden \textbf{reordenar y agrupar} los sumandos para formar ceros o números "
        r"redondos, y así calcular mentalmente.",
    ],
    definiciones=[dict(titulo="Propiedades de la adición",
                       contenido=r"a+b=b+a\qquad (a+b)+c=a+(b+c)\qquad a+0=a\qquad a+(-a)=0")],
    pasos=[
        r"Busca pares de opuestos (suman $0$) o números que juntos den una cantidad redonda.",
        r"Reordena los sumandos (conmutativa) y agrúpalos con paréntesis (asociativa).",
        r"Suma los grupos y luego los resultados.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $(-8)+15+8$ usando las propiedades.",
             pasos=[r"$-8$ y $8$ son opuestos: conviene juntarlos.",
                    r"$(-8)+15+8=\az{[(-8)+8]}+15$ (conmutativa y asociativa).",
                    r"$=\az{0}+15=15$ (inverso y neutro)."],
             resultado=r"\ro{$15$}"),
        dict(enunciado=r"Calcula $(-13)+27+(-7)+3$.",
             pasos=[r"Se agrupan los negativos y los positivos: $\az{[(-13)+(-7)]}+\az{[27+3]}$.",
                    r"$(-13)+(-7)=-20$ y $27+3=30$.",
                    r"$(-20)+30=10$."],
             resultado=r"\ro{$10$}"),
        dict(enunciado=r"Calcula $(-25)+17+(-75)+83$.",
             pasos=[r"$(-25)+(-75)=-100$ y $17+83=100$ forman números redondos.",
                    r"$(-100)+100=0$."],
             resultado=r"\ro{$0$}"),
    ],
    error_frecuente=r"Cambiar el signo de un número al moverlo de lugar. Al reordenar, cada número viaja con su signo: el "
                    r"$-7$ sigue siendo $-7$ en su nueva posición.",
    consejo=r"Antes de sumar de izquierda a derecha, mira toda la expresión buscando opuestos o complementos a $10$ o "
            r"$100$: el cálculo se vuelve mental.",
)

B["7B-NUM-ENT-08"] = dict(
    objetivo="Restar números enteros transformando la sustracción en una adición del opuesto.",
    explicacion=[
        r"En los enteros, \textbf{restar un número es lo mismo que sumar su opuesto}. Así, toda sustracción se transforma "
        r"en una adición y se resuelve con la regla de la suma.",
        r"Restar un positivo equivale a sumar un negativo: $5-8=5+(-8)$. Y restar un negativo equivale a sumar un "
        r"positivo: $9-(-5)=9+5$.",
        r"Con fichas se entiende por qué: quitar fichas negativas deja el número más «positivo», igual que agregar fichas "
        r"positivas.",
    ],
    definiciones=[dict(titulo="Sustracción de enteros", contenido=r"a-b=a+(-b)\qquad a-(-b)=a+b")],
    pasos=[
        r"Mantén el primer número (minuendo) tal como está.",
        r"Cambia la resta por suma y el segundo número (sustraendo) por su opuesto.",
        r"Resuelve la adición con la regla de los signos.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $5-8$.",
             pasos=[r"Restar $8$ es sumar $-8$: $5-8=5+(-8)$.",
                    r"Distinto signo: $8-5=3$, y gana el signo negativo."],
             resultado=r"$5-8=\ro{-3}$"),
        dict(enunciado=r"Calcula $(-7)-(-3)$.",
             pasos=[r"Restar $-3$ es sumar su opuesto, $3$: $(-7)+3$.",
                    r"Distinto signo: $7-3=4$, y gana el negativo."],
             resultado=r"$(-7)-(-3)=\ro{-4}$"),
        dict(enunciado=r"Calcula $9-(-5)$.",
             pasos=[r"Restar $-5$ es sumar $5$: $9+5$.", r"$9+5=14$."],
             resultado=r"$9-(-5)=\ro{14}$"),
    ],
    error_frecuente=r"Cambiar el signo de los dos números. En $(-7)-(-3)$ solo cambia el sustraendo: queda $(-7)+3$, no "
                    r"$7+3$.",
    consejo=r"Escribe siempre el paso intermedio $a+(-b)$ antes de calcular: es la línea que evita casi todos los "
            r"errores de signo.",
)

B["7B-NUM-ENT-09"] = dict(
    objetivo="Usar la sustracción para calcular variaciones y diferencias en contextos.",
    explicacion=[
        r"Para saber \textbf{cuánto cambió} una cantidad (temperatura, altura, saldo) se calcula la \textbf{variación}: "
        r"valor final menos valor inicial.",
        r"El signo del resultado tiene significado: si la variación es \textbf{positiva}, la cantidad \textbf{aumentó}; si "
        r"es \textbf{negativa}, \textbf{disminuyó}; y si es cero, no cambió.",
        r"Cuando solo interesa \textbf{cuánto} se diferencian dos valores (sin importar si subió o bajó), se usa la "
        r"distancia: el mayor menos el menor.",
    ],
    definiciones=[dict(titulo="Variación", contenido=r"\text{variación}=\text{valor final}-\text{valor inicial}")],
    pasos=[
        r"Identifica cuál es el valor inicial y cuál el final.",
        r"Calcula final menos inicial, transformando la resta en suma del opuesto si hace falta.",
        r"Interpreta el signo: positivo es aumento, negativo es disminución.",
    ],
    ejemplos=[
        dict(enunciado=r"En la mañana la temperatura era $-5^\circ$C y en la tarde $7^\circ$C. ¿Cuánto varió?",
             pasos=[r"Inicial: $-5$; final: $7$.", r"Variación: $7-(-5)=7+5=12$.",
                    r"Es positiva: la temperatura subió."],
             resultado=r"la temperatura \ro{subió $12^\circ$C}"),
        dict(enunciado=r"La temperatura pasó de $4^\circ$C a $-9^\circ$C. ¿Cuánto varió?",
             pasos=[r"Variación: $-9-4=-9+(-4)=-13$.", r"Es negativa: la temperatura bajó."],
             resultado=r"la temperatura \ro{bajó $13^\circ$C}"),
        dict(enunciado=r"Un ascensor va del piso $-2$ (subterráneo) al piso $6$. ¿Cuántos pisos recorrió y en qué sentido?",
             pasos=[r"Variación: $6-(-2)=6+2=8$.", r"Es positiva: subió."],
             resultado=r"\ro{subió $8$ pisos}"),
    ],
    error_frecuente=r"Restar en el orden en que aparecen los datos en el texto y no «final menos inicial». Si se hace "
                    r"$-5-7$ en el primer ejemplo, se obtiene $-12$ y se concluye que bajó, lo que es falso.",
    consejo=r"Comprueba con la recta numérica o el termómetro: de $-5$ a $7$ se sube, así que la variación tiene que "
            r"ser positiva.",
)

B["7B-NUM-ENT-10"] = dict(
    objetivo="Calcular expresiones con varias adiciones y sustracciones de números enteros.",
    explicacion=[
        r"Cuando una expresión tiene varias sumas y restas, conviene transformarla en una \textbf{suma de enteros}: cada "
        r"sustracción se cambia por la suma del opuesto.",
        r"Luego, gracias a las propiedades conmutativa y asociativa, se \textbf{agrupan} todos los positivos por un lado y "
        r"todos los negativos por otro. Se suma cada grupo y, al final, se suman los dos resultados.",
        r"Este método evita ir calculando de a dos números con cambios de signo en cada paso.",
    ],
    pasos=[
        r"Transforma cada sustracción en suma del opuesto.",
        r"Agrupa los positivos y suma; agrupa los negativos y suma.",
        r"Suma ambos resultados con la regla de los signos.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $8-12+5-(-3)-9$.",
             pasos=[r"Como suma: $8+(-12)+5+3+(-9)$.",
                    r"Positivos: $8+5+3=16$. Negativos: $(-12)+(-9)=-21$.",
                    r"$16+(-21)=-5$."],
             resultado=r"\ro{$-5$}"),
        dict(enunciado=r"Calcula $-7+4-10+13$.",
             pasos=[r"Positivos: $4+13=17$. Negativos: $(-7)+(-10)=-17$.", r"$17+(-17)=0$."],
             resultado=r"\ro{$0$}"),
        dict(enunciado=r"Una cuenta tiene $\$\,20{.}000$. Se gastan $\$\,35{.}000$, se depositan $\$\,10{.}000$ y se "
                       r"gastan $\$\,5{.}000$. ¿Cuál es el saldo final?",
             pasos=[r"Como suma de enteros (en miles): $20+(-35)+10+(-5)$.",
                    r"Positivos: $20+10=30$. Negativos: $(-35)+(-5)=-40$.",
                    r"$30+(-40)=-10$: el saldo es negativo, la cuenta queda sobregirada."],
             resultado=r"saldo \ro{$-\$\,10{.}000$}"),
    ],
    error_frecuente=r"Perder el signo de un número al agruparlo. Conviene subrayar o encerrar cada número junto con el "
                    r"signo que tiene adelante antes de reordenar.",
    consejo=r"Cuenta cuántos números había en la expresión original y cuántos agrupaste: si no coinciden, olvidaste uno.",
)

B["7B-NUM-ENT-11"] = dict(
    objetivo="Resolver operaciones combinadas de adición y sustracción con paréntesis.",
    explicacion=[
        r"Cuando una expresión tiene paréntesis $(\ )$ o corchetes $[\ ]$, primero se resuelve lo que está \textbf{dentro}, "
        r"comenzando por los más interiores. Después se hacen las adiciones y sustracciones de izquierda a derecha.",
        r"Un signo $-$ delante de un paréntesis indica que se resta todo su resultado: por eso cambia el signo de cada "
        r"término de su interior. Un signo $+$ delante del paréntesis no cambia nada.",
    ],
    definiciones=[dict(titulo="Signo delante de un paréntesis",
                       contenido=r"-(a-b)=-a+b\qquad -(-a)=a\qquad +(a-b)=a-b")],
    pasos=[
        r"Resuelve el paréntesis más interior y escribe su resultado.",
        r"Repite con los corchetes u otros paréntesis.",
        r"Con la expresión sin paréntesis, transforma las restas en sumas del opuesto y calcula.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $10-(4-9)$.",
             pasos=[r"Paréntesis: $4-9=-5$.", r"Queda $10-(-5)=10+5$.", r"$10+5=15$."],
             resultado=r"\ro{$15$}"),
        dict(enunciado=r"Calcula $15-[8-(-3)]$.",
             pasos=[r"Dentro del corchete: $8-(-3)=8+3=11$.", r"Queda $15-11=4$."],
             resultado=r"\ro{$4$}"),
        dict(enunciado=r"Calcula $-6-[(-2)+(7-12)]$.",
             pasos=[r"Paréntesis interior: $7-12=-5$.",
                    r"Corchete: $(-2)+(-5)=-7$.",
                    r"Queda $-6-(-7)=-6+7=1$."],
             resultado=r"\ro{$1$}"),
    ],
    error_frecuente=r"Cambiar solo el signo del primer término del paréntesis: $-(4-9)$ es $-4+9$, no $-4-9$. El $-$ de "
                    r"afuera afecta a todos los términos.",
    consejo=r"Resolver primero el interior del paréntesis, como en los ejemplos, suele ser más seguro que eliminar "
            r"paréntesis cambiando signos.",
)

B["7B-NUM-ENT-12"] = dict(
    objetivo="Encontrar el término desconocido en adiciones y sustracciones de enteros usando operaciones inversas.",
    explicacion=[
        r"En una igualdad como $\square+(-8)=-3$ falta un número. Para encontrarlo se usan las \textbf{operaciones inversas}: "
        r"la adición y la sustracción se «deshacen» entre sí.",
        r"Si falta un \textbf{sumando}, se resta al resultado el sumando conocido. Si falta el \textbf{minuendo} "
        r"(el primer número de una resta), se suma el sustraendo al resultado. Si falta el \textbf{sustraendo}, se resta el "
        r"resultado al minuendo.",
        r"Siempre se puede \textbf{comprobar} reemplazando el número encontrado en la igualdad original.",
    ],
    definiciones=[dict(titulo="Término desconocido",
                       contenido=r"\square+a=b\Rightarrow\square=b-a\qquad \square-a=b\Rightarrow\square=b+a\qquad "
                                 r"a-\square=b\Rightarrow\square=a-b")],
    pasos=[
        r"Identifica qué término falta: sumando, minuendo o sustraendo.",
        r"Aplica la operación inversa correspondiente.",
        r"Comprueba reemplazando en la igualdad original.",
    ],
    ejemplos=[
        dict(enunciado=r"Encuentra el número que falta: $\square+(-8)=-3$.",
             pasos=[r"Falta un sumando: $\square=-3-(-8)=-3+8=5$.",
                    r"Comprobación: $5+(-8)=-3$ \checkmark"],
             resultado=r"$\square=\ro{5}$"),
        dict(enunciado=r"Encuentra el número que falta: $\square-6=-10$.",
             pasos=[r"Falta el minuendo: se suma el sustraendo al resultado, $\square=-10+6=-4$.",
                    r"Comprobación: $-4-6=-10$ \checkmark"],
             resultado=r"$\square=\ro{-4}$"),
        dict(enunciado=r"Encuentra el número que falta: $-4-\square=7$.",
             pasos=[r"Falta el sustraendo: $\square=-4-7=-11$.",
                    r"Comprobación: $-4-(-11)=-4+11=7$ \checkmark"],
             resultado=r"$\square=\ro{-11}$"),
    ],
    error_frecuente=r"Aplicar la misma regla para el minuendo y el sustraendo. En $-4-\square=7$ no se suma: el número "
                    r"que falta es $-4-7$. La comprobación muestra de inmediato si la regla fue la correcta.",
    consejo=r"Haz siempre la comprobación: toma segundos y te asegura el resultado.",
)

B["7B-NUM-ENT-13"] = dict(
    objetivo="Resolver problemas con adiciones y sustracciones de números enteros siguiendo cuatro pasos.",
    explicacion=[
        r"Para resolver un problema con enteros conviene seguir cuatro pasos: \textbf{1)} entender qué se pregunta, "
        r"\textbf{2)} identificar los datos y representarlos con su signo, \textbf{3)} plantear y resolver la operación, y "
        r"\textbf{4)} comprobar que la respuesta tiene sentido en la situación.",
        r"Representar los datos con signo es la clave: subir, ganar o depositar son positivos; bajar, perder o gastar son "
        r"negativos. Así el problema se convierte en una suma de enteros.",
    ],
    pasos=[
        r"Lee el problema y escribe con tus palabras qué se pregunta.",
        r"Representa cada dato con un entero: valor inicial y cada cambio con su signo.",
        r"Suma todos los enteros (o calcula la variación) y resuelve.",
        r"Responde con una oración completa y revisa si el resultado es razonable.",
    ],
    ejemplos=[
        dict(enunciado=r"Un buzo está a $18$ m bajo el nivel del mar. Sube $7$ m y luego baja $12$ m. ¿A qué profundidad "
                       r"queda?",
             pasos=[r"Posición inicial: $-18$; sube $7$: $+7$; baja $12$: $-12$.",
                    r"$-18+7+(-12)=-11+(-12)=-23$.",
                    r"Comprobación: bajó más de lo que subió, así que debe quedar más abajo que al inicio."],
             resultado=r"queda a \ro{$23$ m bajo el nivel del mar} ($-23$ m)"),
        dict(enunciado=r"A las 6:00 en Calama la temperatura era $-4^\circ$C. Al mediodía había subido $15^\circ$C y a las "
                       r"22:00 había bajado $9^\circ$C respecto del mediodía. ¿Qué temperatura marcaba a las 22:00?",
             pasos=[r"Mediodía: $-4+15=11^\circ$C.", r"22:00: $11-9=2^\circ$C.",
                    r"Comprobación: en total subió $15$ y bajó $9$, es decir, $6$ grados más que a las 6:00: $-4+6=2$."],
             resultado=r"marcaba \ro{$2^\circ$C}"),
        dict(enunciado=r"Arquímedes nació el año $287$ a. C. y murió el año $212$ a. C. ¿Cuántos años vivió?",
             pasos=[r"Antes de Cristo es negativo: nació en $-287$ y murió en $-212$.",
                    r"Años vividos = año de muerte menos año de nacimiento: $-212-(-287)=-212+287=75$."],
             resultado=r"vivió \ro{$75$ años}"),
    ],
    error_frecuente=r"En fechas antes de Cristo, restar los números como si fueran positivos y obtener un resultado "
                    r"negativo de años vividos. Representar los años con signo negativo evita la confusión.",
    consejo=r"Termina siempre con una oración que responda la pregunta e incluya la unidad (metros, grados, años): "
            r"así revisas que respondiste lo que se pedía.",
)
