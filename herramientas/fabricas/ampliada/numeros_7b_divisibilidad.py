"""Teoría ampliada 7B-NUM-DIV (Divisibilidad, MCD y m.c.m.)."""

CONTENIDO = "7B-NUM-DIV"
CARPETA = "contenido/numeros/7B/divisibilidad"

B = {}

B["7B-NUM-DIV-01"] = dict(
    objetivo="Encontrar múltiplos y divisores de un número y explicar la relación entre ambos conceptos.",
    explicacion=[
        r"Los \textbf{múltiplos} de un número se obtienen multiplicándolo por $1, 2, 3, \ldots$ Por ejemplo, los múltiplos "
        r"de $7$ son $7, 14, 21, 28, \ldots$ Como siempre se puede multiplicar por un número más, un número tiene "
        r"\textbf{infinitos} múltiplos.",
        r"Los \textbf{divisores} de un número son los que lo dividen \textbf{exactamente}, sin resto. Por ejemplo, $6$ es "
        r"divisor de $18$ porque $18:6=3$ con resto $0$. Todo número tiene una cantidad \textbf{finita} de divisores: "
        r"el $1$, él mismo y quizás otros entre ellos.",
        r"Ambas ideas son dos formas de mirar la misma multiplicación: si $18=6\cdot3$, entonces $18$ es múltiplo de $6$ "
        r"y de $3$, y $6$ y $3$ son divisores de $18$.",
    ],
    definiciones=[dict(titulo="Múltiplo y divisor",
                       contenido=r"a=b\cdot k\ \Longrightarrow\ a\text{ es múltiplo de }b\text{ y }b\text{ es divisor de }a")],
    pasos=[
        r"Para listar múltiplos, multiplica el número por $1, 2, 3, \ldots$ (o súmalo a sí mismo una y otra vez).",
        r"Para listar divisores, busca parejas de números que multiplicados den el número: empieza con $1$ y sigue "
        r"probando $2, 3, 4, \ldots$",
        r"Detente cuando las parejas comiencen a repetirse: ya tienes todos los divisores.",
    ],
    ejemplos=[
        dict(enunciado=r"Escribe los cinco primeros múltiplos de $7$.",
             pasos=[r"$7\cdot1=7$, $7\cdot2=14$, $7\cdot3=21$, $7\cdot4=28$, $7\cdot5=35$."],
             resultado=r"\ro{$7$, $14$, $21$, $28$, $35$}"),
        dict(enunciado=r"Encuentra todos los divisores de $18$.",
             pasos=[r"Parejas cuyo producto es $18$: $1\cdot18$, $2\cdot9$, $3\cdot6$.",
                    r"Al probar con $4$ y $5$ no hay división exacta; con $6$ la pareja ($6\cdot3$) ya apareció, así que "
                    r"están todos."],
             resultado=r"\ro{$1$, $2$, $3$, $6$, $9$, $18$}"),
        dict(enunciado=r"¿Es $91$ múltiplo de $7$? ¿Es $4$ divisor de $30$? Justifica.",
             pasos=[r"$91:7=13$ exacto, porque $7\cdot13=91$: sí es múltiplo.",
                    r"$30:4=7$ con resto $2$: la división no es exacta, así que $4$ no es divisor de $30$."],
             resultado=r"\ro{sí} ($91=7\cdot13$); \ro{no} (queda resto $2$)"),
    ],
    error_frecuente=r"Confundir los términos: «$3$ es múltiplo de $12$» está al revés. $12$ es múltiplo de $3$ "
                    r"(porque $12=3\cdot4$), y $3$ es divisor de $12$.",
    consejo=r"Recuerda: el múltiplo es el número «grande» (el resultado de multiplicar) y el divisor es el «chico» que "
            r"cabe exactamente en él.",
)

B["7B-NUM-DIV-02"] = dict(
    objetivo="Reconocer números pares e impares y predecir la paridad de sumas y productos.",
    explicacion=[
        r"Un número es \textbf{par} si es múltiplo de $2$, es decir, si se puede escribir como $2k$; sus cifras de las "
        r"unidades son $0, 2, 4, 6$ u $8$. Es \textbf{impar} si al dividirlo por $2$ sobra $1$: se escribe $2k+1$.",
        r"La paridad de una suma se puede \textbf{predecir sin calcular}: par $+$ par es par, impar $+$ impar es par, y par "
        r"$+$ impar es impar. En un producto basta un factor par para que el resultado sea par; solo es impar si todos los "
        r"factores son impares.",
        r"Escribir los números como $2k$ o $2k+1$ permite \textbf{justificar} estas reglas para todos los casos, no solo "
        r"para algunos ejemplos.",
    ],
    definiciones=[dict(titulo="Pares e impares", contenido=r"\text{par: }2k\qquad\text{impar: }2k+1\qquad(k=0,1,2,\ldots)")],
    pasos=[
        r"Mira la cifra de las unidades de cada número para saber si es par o impar.",
        r"Aplica las reglas de paridad para la suma o el producto.",
        r"Para justificar en general, escribe los números como $2k$ o $2k+1$ y opera.",
    ],
    ejemplos=[
        dict(enunciado=r"Sin calcular, decide si $347+589$ es par o impar.",
             pasos=[r"$347$ termina en $7$: es impar. $589$ termina en $9$: es impar.",
                    r"Impar $+$ impar es par. (Efectivamente, $347+589=936$.)"],
             resultado=r"\ro{par}"),
        dict(enunciado=r"Sin calcular, decide si $13\cdot15\cdot17$ es par o impar.",
             pasos=[r"Los tres factores son impares.",
                    r"Un producto es par solo si algún factor es par; aquí ninguno lo es."],
             resultado=r"\ro{impar}"),
        dict(enunciado=r"Demuestra que la suma de tres números naturales consecutivos siempre es múltiplo de $3$.",
             pasos=[r"Tres consecutivos se escriben $n$, $n+1$ y $n+2$.",
                    r"Su suma es $n+(n+1)+(n+2)=3n+3=3\cdot(n+1)$.",
                    r"Es $3$ multiplicado por un natural, así que es múltiplo de $3$ para cualquier $n$."],
             resultado=r"$3n+3=\ro{3\cdot(n+1)}$, que siempre es múltiplo de $3$"),
    ],
    error_frecuente=r"Creer que dos impares suman impar. Al juntar dos impares, los «unos que sobran» forman una pareja: "
                    r"$(2a+1)+(2b+1)=2(a+b+1)$, que es par.",
    consejo=r"Para comprobar una regla, prueba con números pequeños ($3+5$, $2\cdot7$). Para justificarla de verdad, usa "
            r"la escritura $2k$ y $2k+1$.",
)

B["7B-NUM-DIV-03"] = dict(
    objetivo="Aplicar los criterios de divisibilidad por 2, 3, 5, 9 y 10 sin efectuar la división.",
    explicacion=[
        r"Un número es \textbf{divisible} por otro si la división entre ellos es exacta. Los \textbf{criterios de "
        r"divisibilidad} permiten saberlo mirando las cifras, sin dividir.",
        r"Por $2$: si termina en cifra par. Por $5$: si termina en $0$ o $5$. Por $10$: si termina en $0$. Estos tres "
        r"criterios miran solo la \textbf{última cifra}.",
        r"Por $3$: si la \textbf{suma de sus cifras} es múltiplo de $3$. Por $9$: si la suma de sus cifras es múltiplo de "
        r"$9$. Todo número divisible por $9$ también lo es por $3$, pero no al revés.",
    ],
    definiciones=[dict(titulo="Divisibilidad",
                       contenido=r"a\text{ es divisible por }b\iff a=b\cdot k\text{ con }k\text{ natural}")],
    pasos=[
        r"Mira la última cifra para decidir la divisibilidad por $2$, $5$ y $10$.",
        r"Suma las cifras del número.",
        r"Si la suma es múltiplo de $3$, es divisible por $3$; si es múltiplo de $9$, también por $9$.",
    ],
    ejemplos=[
        dict(enunciado=r"¿Por cuáles de los números $2$, $3$, $5$, $9$ y $10$ es divisible $360$?",
             pasos=[r"Termina en $0$: es divisible por $2$, $5$ y $10$.",
                    r"Suma de cifras: $3+6+0=9$, que es múltiplo de $3$ y de $9$."],
             resultado=r"por \ro{$2$, $3$, $5$, $9$ y $10$}"),
        dict(enunciado=r"¿Por cuáles de los números $2$, $3$, $5$, $9$ y $10$ es divisible $1{.}245$?",
             pasos=[r"Termina en $5$: es divisible por $5$, pero no por $2$ ni por $10$.",
                    r"Suma de cifras: $1+2+4+5=12$, múltiplo de $3$ pero no de $9$."],
             resultado=r"solo por \ro{$3$ y $5$}"),
        dict(enunciado=r"¿Qué cifra puede ir en el lugar de $\square$ para que $4\square7$ sea divisible por $9$?",
             pasos=[r"La suma de cifras es $4+\square+7=11+\square$.",
                    r"Debe ser múltiplo de $9$: el siguiente múltiplo de $9$ después de $11$ es $18$, así que "
                    r"$\square=7$ (el siguiente, $27$, pediría $\square=16$, que no es una cifra)."],
             resultado=r"$\square=\ro{7}$, y el número es $477=9\cdot53$"),
    ],
    error_frecuente=r"Aplicar el criterio del $3$ mirando la última cifra: $13$ termina en $3$ y no es divisible por $3$, "
                    r"mientras que $12$ termina en $2$ y sí lo es. Para el $3$ y el $9$ siempre se suman las cifras.",
    consejo=r"Si la suma de cifras da un número grande, vuelve a sumar sus cifras: $9{.}876\to30\to3$, así que es "
            r"divisible por $3$ pero no por $9$.",
)

B["7B-NUM-DIV-04"] = dict(
    objetivo="Aplicar los criterios de divisibilidad por 4, 6 y 8.",
    explicacion=[
        r"Por $4$: un número es divisible por $4$ si sus \textbf{dos últimas cifras} forman un múltiplo de $4$ (o son "
        r"$00$). Por $8$: si sus \textbf{tres últimas cifras} forman un múltiplo de $8$. Esto funciona porque $100$ es "
        r"múltiplo de $4$ y $1{.}000$ es múltiplo de $8$: lo que está más a la izquierda ya es divisible.",
        r"Por $6$: como $6=2\cdot3$ y $2$ y $3$ no tienen divisores comunes salvo el $1$, un número es divisible por $6$ "
        r"si lo es \textbf{a la vez} por $2$ y por $3$.",
        r"Esta idea sirve para otros números: divisible por $15$ si lo es por $3$ y por $5$. Pero no sirve con factores "
        r"que comparten divisores: ser divisible por $2$ y por $4$ no asegura serlo por $8$.",
    ],
    definiciones=[dict(titulo="Criterio combinado",
                       contenido=r"\text{divisible por }b\text{ y por }c\text{, con }\mathrm{MCD}(b,c)=1\ \Rightarrow\ "
                                 r"\text{divisible por }b\cdot c")],
    pasos=[
        r"Por $4$: toma las dos últimas cifras y comprueba si forman un múltiplo de $4$.",
        r"Por $8$: toma las tres últimas cifras y divídelas por $8$.",
        r"Por $6$: comprueba que sea par y que la suma de sus cifras sea múltiplo de $3$.",
    ],
    ejemplos=[
        dict(enunciado=r"¿Es $5{.}316$ divisible por $4$?",
             pasos=[r"Sus dos últimas cifras forman $16$.", r"$16=4\cdot4$ es múltiplo de $4$."],
             resultado=r"\ro{sí}, es divisible por $4$"),
        dict(enunciado=r"¿Es $2{.}754$ divisible por $6$?",
             pasos=[r"Termina en $4$: es par, divisible por $2$.",
                    r"Suma de cifras: $2+7+5+4=18$, múltiplo de $3$.",
                    r"Es divisible por $2$ y por $3$, entonces por $6$."],
             resultado=r"\ro{sí}, es divisible por $6$"),
        dict(enunciado=r"¿Es $13{.}120$ divisible por $8$? ¿Y $7{.}444$?",
             pasos=[r"Para $13{.}120$: las tres últimas cifras forman $120=8\cdot15$: sí es divisible.",
                    r"Para $7{.}444$: las tres últimas forman $444=8\cdot55+4$: queda resto $4$, no es divisible."],
             resultado=r"$13{.}120$: \ro{sí}; $7{.}444$: \ro{no}"),
    ],
    error_frecuente=r"Usar solo la última cifra para el $4$: $14$ termina en $4$ y no es divisible por $4$. Hay que mirar "
                    r"las dos últimas cifras.",
    consejo=r"Para el $6$ revisa siempre las dos condiciones: $15$ cumple la del $3$ pero es impar, y $16$ es par pero "
            r"no cumple la del $3$; ninguno es divisible por $6$.",
)

B["7B-NUM-DIV-05"] = dict(
    objetivo="Distinguir números primos y compuestos, y descomponer números en factores primos.",
    explicacion=[
        r"Un número \textbf{primo} tiene exactamente \textbf{dos divisores}: el $1$ y él mismo, como $2$, $3$, $5$, $7$ y "
        r"$11$. Un número \textbf{compuesto} tiene más de dos divisores, como $21$, que es divisible por $1$, $3$, $7$ y "
        r"$21$. El $1$ no es primo ni compuesto, porque tiene un solo divisor.",
        r"Todo número compuesto se puede escribir como un \textbf{producto de números primos}, y esa descomposición es "
        r"única (salvo el orden de los factores). Los primos son como los «ladrillos» con que se construyen todos los números.",
        r"Para descomponer se usa un \textbf{árbol de factores}: se divide el número en dos factores y se sigue dividiendo "
        r"cada factor compuesto hasta que todas las «hojas» sean primos.",
    ],
    pasos=[
        r"Divide el número por el menor primo que lo divida ($2$, $3$, $5$, $7$, …) usando los criterios.",
        r"Repite con el cociente hasta llegar a un primo.",
        r"Escribe el producto de todos los primos obtenidos, agrupando los repetidos como potencias.",
    ],
    ejemplos=[
        dict(enunciado=r"¿Es $13$ primo? ¿Y $21$? Justifica.",
             pasos=[r"$13$ no es divisible por $2$, $3$, $5$ ni $7$: sus únicos divisores son $1$ y $13$, es primo.",
                    r"$21=3\cdot7$: además de $1$ y $21$ tiene los divisores $3$ y $7$, es compuesto."],
             resultado=r"$13$: \ro{primo}; $21$: \ro{compuesto}"),
        dict(enunciado=r"Descompón $84$ en factores primos.",
             pasos=[r"$84$ es par: $84=2\cdot42$.", r"$42$ es par: $42=2\cdot21$.", r"$21=3\cdot7$, ambos primos.",
                    r"$84=2\cdot2\cdot3\cdot7$."],
             resultado=r"$84=\ro{2^2\cdot3\cdot7}$"),
        dict(enunciado=r"Descompón $360$ en factores primos.",
             pasos=[r"$360=2\cdot180=2\cdot2\cdot90=2\cdot2\cdot2\cdot45$.",
                    r"$45=3\cdot15=3\cdot3\cdot5$.",
                    r"$360=2\cdot2\cdot2\cdot3\cdot3\cdot5$."],
             resultado=r"$360=\ro{2^3\cdot3^2\cdot5}$"),
    ],
    error_frecuente=r"Dejar factores compuestos en la descomposición, como $84=4\cdot21$. Aunque el producto sea correcto, "
                    r"no es una descomposición en factores \textbf{primos}: hay que seguir hasta que todos lo sean.",
    consejo=r"Comprueba tu descomposición multiplicando los factores: debes volver al número original.",
)

B["7B-NUM-DIV-06"] = dict(
    objetivo="Usar la criba de Eratóstenes para encontrar los números primos hasta un número dado.",
    explicacion=[
        r"La \textbf{criba de Eratóstenes} es un método para encontrar todos los primos hasta cierto número sin probar "
        r"divisiones una por una. Se escriben los números en una tabla y se van eliminando los compuestos.",
        r"Se tacha el $1$. Se encierra el $2$ (primo) y se tachan todos sus múltiplos. El siguiente número sin tachar, el "
        r"$3$, es primo: se encierra y se tachan sus múltiplos. Se repite el proceso con el $5$, el $7$, etc. Los números "
        r"que quedan sin tachar son los primos.",
        r"Para la tabla hasta $100$ basta llegar al $7$: el siguiente primo, $11$, tiene su primer múltiplo sin tachar en "
        r"$11\cdot11=121$, que ya está fuera de la tabla.",
    ],
    pasos=[
        r"Escribe los números del $1$ al límite pedido y tacha el $1$.",
        r"Encierra el primer número sin tachar y tacha todos sus múltiplos.",
        r"Repite hasta que el cuadrado del número encerrado supere el límite: los que quedan sin tachar son primos.",
    ],
    ejemplos=[
        dict(enunciado=r"Usa la criba para encontrar los números primos menores que $30$.",
             pasos=[r"Se tachan los múltiplos de $2$ (pares mayores que $2$), de $3$ ($9$, $15$, $21$, $27$, …) y de $5$ "
                    r"($25$).",
                    r"El siguiente primo es $7$ y $7\cdot7=49>30$: ya no hay que tachar más.",
                    r"Quedan sin tachar los primos."],
             resultado=r"\ro{$2$, $3$, $5$, $7$, $11$, $13$, $17$, $19$, $23$, $29$}"),
        dict(enunciado=r"¿Por qué para encontrar los primos hasta $100$ basta tachar los múltiplos de $2$, $3$, $5$ y $7$?",
             pasos=[r"Un compuesto menor que $100$ tiene algún factor primo menor que $10$; si no, sería al menos "
                    r"$11\cdot11=121$.",
                    r"Los primos menores que $10$ son $2$, $3$, $5$ y $7$, y sus múltiplos ya se tacharon."],
             resultado=r"porque \ro{$11\cdot11=121>100$}"),
        dict(enunciado=r"¿Es primo $91$?",
             pasos=[r"No es divisible por $2$ ni por $3$ (suma de cifras $10$) ni por $5$.",
                    r"Probando con $7$: $91=7\cdot13$."],
             resultado=r"\ro{no}: $91=7\cdot13$"),
    ],
    error_frecuente=r"Pensar que todo número impar es primo. $9$, $15$, $21$, $25$, $27$ y $91$ son impares y compuestos.",
    consejo=r"Para decidir si un número es primo, prueba solo con los primos cuyo cuadrado no supere al número: para "
            r"$91$ basta probar $2$, $3$, $5$ y $7$.",
)

B["7B-NUM-DIV-07"] = dict(
    objetivo="Encontrar divisores comunes, múltiplos comunes, el MCD y el m.c.m. de dos números por listado.",
    explicacion=[
        r"Los \textbf{divisores comunes} de dos números son los que dividen a ambos. El mayor de ellos es el "
        r"\textbf{máximo común divisor} (MCD).",
        r"Los \textbf{múltiplos comunes} de dos números son los que son múltiplos de ambos. El menor de ellos (sin contar "
        r"el $0$) es el \textbf{mínimo común múltiplo} (m.c.m.). Como los múltiplos son infinitos, también hay infinitos "
        r"múltiplos comunes; todos son múltiplos del m.c.m.",
        r"Con números pequeños, la forma más directa de encontrarlos es \textbf{listar} divisores o múltiplos de cada "
        r"número y buscar los que coinciden.",
    ],
    definiciones=[dict(titulo="MCD y m.c.m.",
                       contenido=r"\mathrm{MCD}(a,b)=\text{mayor divisor común}\qquad "
                                 r"\mathrm{m.c.m.}(a,b)=\text{menor múltiplo común distinto de }0")],
    pasos=[
        r"Para el MCD: lista los divisores de cada número, marca los comunes y elige el mayor.",
        r"Para el m.c.m.: lista los primeros múltiplos de cada número hasta encontrar uno que se repita.",
        r"Comprueba: el MCD divide a ambos números y el m.c.m. es divisible por ambos.",
    ],
    ejemplos=[
        dict(enunciado=r"Encuentra los divisores comunes de $12$ y $18$, y su MCD.",
             pasos=[r"Divisores de $12$: $1, 2, 3, 4, 6, 12$. Divisores de $18$: $1, 2, 3, 6, 9, 18$.",
                    r"Comunes: $1, 2, 3, 6$. El mayor es $6$."],
             resultado=r"$\mathrm{MCD}(12,18)=\ro{6}$"),
        dict(enunciado=r"Encuentra el m.c.m. de $4$ y $6$.",
             pasos=[r"Múltiplos de $4$: $4, 8, 12, 16, 20, 24, \ldots$ Múltiplos de $6$: $6, 12, 18, 24, \ldots$",
                    r"Comunes: $12, 24, \ldots$ El menor es $12$."],
             resultado=r"$\mathrm{m.c.m.}(4,6)=\ro{12}$"),
        dict(enunciado=r"Encuentra el MCD y el m.c.m. de $9$ y $15$.",
             pasos=[r"Divisores de $9$: $1, 3, 9$; de $15$: $1, 3, 5, 15$. Comunes: $1, 3$, así que el MCD es $3$.",
                    r"Múltiplos de $15$: $15, 30, 45, \ldots$ El primero que también es múltiplo de $9$ es $45$."],
             resultado=r"$\mathrm{MCD}=\ro{3}$ y $\mathrm{m.c.m.}=\ro{45}$"),
    ],
    error_frecuente=r"Responder el producto $4\cdot6=24$ como m.c.m. Es un múltiplo común, pero no siempre el menor: aquí "
                    r"el m.c.m. es $12$.",
    consejo=r"Para el m.c.m. es más rápido listar los múltiplos del número \textbf{mayor} y detenerse en el primero que "
            r"sea divisible por el menor.",
)

B["7B-NUM-DIV-08"] = dict(
    objetivo="Calcular el MCD y el m.c.m. de dos o más números con la tabla de divisiones sucesivas.",
    explicacion=[
        r"Cuando los números son grandes, listar divisores o múltiplos es lento. La \textbf{tabla de divisiones} es un "
        r"método ordenado: se escriben los números en una fila y se dividen por primos (empezando por el $2$) hasta que "
        r"todos lleguen a $1$. Si un número no es divisible por el primo, se baja igual.",
        r"El \textbf{m.c.m.} es el producto de \textbf{todos} los primos usados. El \textbf{MCD} es el producto solo de "
        r"los primos que dividieron a \textbf{todos} los números a la vez.",
        r"Para dos números se cumple además que el producto del MCD por el m.c.m. es igual al producto de los números, lo "
        r"que sirve para comprobar.",
    ],
    definiciones=[dict(titulo="Comprobación para dos números",
                       contenido=r"\mathrm{MCD}(a,b)\cdot\mathrm{m.c.m.}(a,b)=a\cdot b")],
    pasos=[
        r"Escribe los números en una fila y traza una línea vertical a su derecha.",
        r"Divide por el menor primo que divida al menos a uno; anota el primo y los cocientes (los no divisibles bajan igual).",
        r"Repite hasta que todos sean $1$.",
        r"m.c.m.: multiplica todos los primos. MCD: multiplica solo los que dividieron a todos a la vez.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula el MCD y el m.c.m. de $12$ y $18$ con la tabla.",
             pasos=[r"Por $\az{2}$ (divide a ambos): $6$ y $9$. Por $\az{3}$ (ambos): $2$ y $3$.",
                    r"Por $2$ (solo al primero): $1$ y $3$. Por $3$: $1$ y $1$.",
                    r"MCD: primos que dividieron a ambos, $2\cdot3=6$. m.c.m.: todos, $2\cdot3\cdot2\cdot3=36$.",
                    r"Comprobación: $6\cdot36=216=12\cdot18$ \checkmark"],
             resultado=r"$\mathrm{MCD}=\ro{6}$; $\mathrm{m.c.m.}=\ro{36}$"),
        dict(enunciado=r"Calcula el MCD y el m.c.m. de $8$, $12$ y $20$.",
             pasos=[r"Por $\az{2}$ (todos): $4, 6, 10$. Por $\az{2}$ (todos): $2, 3, 5$.",
                    r"Por $2$: $1, 3, 5$. Por $3$: $1, 1, 5$. Por $5$: $1, 1, 1$.",
                    r"MCD: $2\cdot2=4$. m.c.m.: $2\cdot2\cdot2\cdot3\cdot5=120$."],
             resultado=r"$\mathrm{MCD}=\ro{4}$; $\mathrm{m.c.m.}=\ro{120}$"),
        dict(enunciado=r"Calcula el MCD y el m.c.m. de $30$ y $45$.",
             pasos=[r"Por $3$ (ambos): $10$ y $15$. Por $5$ (ambos): $2$ y $3$.",
                    r"Por $2$: $1$ y $3$. Por $3$: $1$ y $1$.",
                    r"MCD: $3\cdot5=15$. m.c.m.: $3\cdot5\cdot2\cdot3=90$.",
                    r"Comprobación: $15\cdot90=1{.}350=30\cdot45$ \checkmark"],
             resultado=r"$\mathrm{MCD}=\ro{15}$; $\mathrm{m.c.m.}=\ro{90}$"),
    ],
    error_frecuente=r"Incluir en el MCD un primo que dividió solo a uno de los números. Conviene marcar (por ejemplo, en "
                    r"color) los primos que dividieron a todos a la vez.",
    consejo=r"Usa la comprobación $\mathrm{MCD}\cdot\mathrm{m.c.m.}=a\cdot b$ cuando trabajes con dos números: detecta "
            r"casi cualquier error de la tabla.",
)

B["7B-NUM-DIV-09"] = dict(
    objetivo="Calcular el MCD y el m.c.m. a partir de la descomposición en factores primos.",
    explicacion=[
        r"Otra forma de calcular el MCD y el m.c.m. es descomponer cada número en factores primos y comparar las potencias.",
        r"El \textbf{MCD} se forma con los factores primos \textbf{comunes} a todos los números, cada uno con su "
        r"\textbf{menor} exponente: es lo que todos «tienen en común».",
        r"El \textbf{m.c.m.} se forma con \textbf{todos} los factores primos que aparecen, cada uno con su \textbf{mayor} "
        r"exponente: es lo mínimo que se necesita para contener a cada número.",
    ],
    definiciones=[dict(titulo="Con factores primos",
                       contenido=r"\mathrm{MCD}:\ \text{primos comunes, menor exponente}\qquad "
                                 r"\mathrm{m.c.m.}:\ \text{todos los primos, mayor exponente}")],
    pasos=[
        r"Descompón cada número en factores primos y escríbelos como potencias.",
        r"MCD: toma solo los primos que están en todos, con el menor exponente, y multiplica.",
        r"m.c.m.: toma todos los primos, con el mayor exponente, y multiplica.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula el MCD y el m.c.m. de $72$ y $60$.",
             pasos=[r"$72=2^3\cdot3^2$ y $60=2^2\cdot3\cdot5$.",
                    r"Comunes: $2$ y $3$, con menor exponente: $2^2\cdot3=12$.",
                    r"Todos con mayor exponente: $2^3\cdot3^2\cdot5=8\cdot9\cdot5=360$.",
                    r"Comprobación: $12\cdot360=4{.}320=72\cdot60$ \checkmark"],
             resultado=r"$\mathrm{MCD}=\ro{12}$; $\mathrm{m.c.m.}=\ro{360}$"),
        dict(enunciado=r"Calcula el MCD y el m.c.m. de $2^4\cdot5$ y $2^2\cdot3\cdot5^2$.",
             pasos=[r"Comunes: $2$ (exponentes $4$ y $2$) y $5$ (exponentes $1$ y $2$): $\mathrm{MCD}=2^2\cdot5=20$.",
                    r"Todos con mayor exponente: $2^4\cdot3\cdot5^2=16\cdot3\cdot25=1{.}200$."],
             resultado=r"$\mathrm{MCD}=\ro{20}$; $\mathrm{m.c.m.}=\ro{1{.}200}$"),
        dict(enunciado=r"Calcula el MCD de $45$ y $28$.",
             pasos=[r"$45=3^2\cdot5$ y $28=2^2\cdot7$.",
                    r"No tienen ningún factor primo en común: el único divisor común es $1$."],
             resultado=r"$\mathrm{MCD}=\ro{1}$"),
    ],
    error_frecuente=r"Elegir los exponentes al revés: para el MCD se usa el \textbf{menor} exponente (lo que comparten) y "
                    r"para el m.c.m. el \textbf{mayor}. Si el MCD resulta mayor que alguno de los números, se invirtió.",
    consejo=r"El MCD nunca es mayor que el menor de los números y el m.c.m. nunca es menor que el mayor: úsalo para "
            r"revisar tus resultados.",
)

B["7B-NUM-DIV-10"] = dict(
    objetivo="Reconocer números primos entre sí y usar esta propiedad para calcular el m.c.m.",
    explicacion=[
        r"Dos números son \textbf{primos entre sí} (o \textbf{coprimos}) si su único divisor común es el $1$, es decir, si "
        r"su MCD es $1$. No necesitan ser primos: $8$ y $15$ son compuestos y, sin embargo, son primos entre sí.",
        r"Si dos números son primos entre sí, no comparten ningún factor primo, así que su m.c.m. es simplemente su "
        r"\textbf{producto}.",
        r"Dos números consecutivos siempre son primos entre sí, y dos primos distintos también.",
    ],
    definiciones=[dict(titulo="Primos entre sí",
                       contenido=r"\mathrm{MCD}(a,b)=1\ \Rightarrow\ \mathrm{m.c.m.}(a,b)=a\cdot b")],
    pasos=[
        r"Descompón ambos números en factores primos (o lista sus divisores).",
        r"Si no tienen ningún primo en común, son primos entre sí.",
        r"En ese caso, su m.c.m. es el producto de los dos números.",
    ],
    ejemplos=[
        dict(enunciado=r"¿Son $8$ y $15$ primos entre sí? Calcula su m.c.m.",
             pasos=[r"$8=2^3$ y $15=3\cdot5$: no comparten ningún primo, su MCD es $1$.",
                    r"Por ser primos entre sí, $\mathrm{m.c.m.}=8\cdot15=120$."],
             resultado=r"\ro{sí}; $\mathrm{m.c.m.}=\ro{120}$"),
        dict(enunciado=r"¿Son $14$ y $21$ primos entre sí?",
             pasos=[r"$14=2\cdot7$ y $21=3\cdot7$.", r"Ambos son divisibles por $7$: su MCD es $7$, no $1$."],
             resultado=r"\ro{no}, comparten el divisor $7$"),
        dict(enunciado=r"Sin calcular su MCD, explica por qué $35$ y $36$ son primos entre sí.",
             pasos=[r"Un divisor común de $35$ y $36$ también dividiría a su diferencia, $36-35=1$.",
                    r"El único número que divide a $1$ es el $1$."],
             resultado=r"\ro{son primos entre sí} por ser consecutivos"),
    ],
    error_frecuente=r"Pensar que solo los números primos pueden ser primos entre sí. Lo que importa es que no compartan "
                    r"factores: $9$ y $10$ son compuestos y primos entre sí.",
    consejo=r"Antes de multiplicar dos números para obtener su m.c.m., asegúrate de que sean primos entre sí; si no lo "
            r"son, el producto será un múltiplo común, pero no el mínimo.",
)

B["7B-NUM-DIV-11"] = dict(
    objetivo="Decidir si un problema se resuelve con el MCD o con el m.c.m.",
    explicacion=[
        r"Antes de calcular, hay que decidir \textbf{qué se busca}. Muchos errores en estos problemas no son de cálculo, "
        r"sino de elegir la herramienta equivocada.",
        r"Se usa el \textbf{MCD} cuando se quiere \textbf{repartir, cortar o agrupar} cantidades en partes iguales lo "
        r"\textbf{más grandes posible}, sin que sobre nada. La respuesta es menor o igual que las cantidades dadas.",
        r"Se usa el \textbf{m.c.m.} cuando sucesos que se repiten periódicamente deben \textbf{volver a coincidir}, o "
        r"cuando se busca la \textbf{menor cantidad} que se pueda dividir exactamente en grupos de distintos tamaños. La "
        r"respuesta es mayor o igual que las cantidades dadas.",
    ],
    pasos=[
        r"Pregúntate si se está dividiendo algo en partes (MCD) o esperando que algo se repita y coincida (m.c.m.).",
        r"Busca palabras clave: «mayor posible», «repartir», «cortar» (MCD); «coinciden», «nuevamente», «menor cantidad» (m.c.m.).",
        r"Anticipa el tamaño de la respuesta: menor que los datos (MCD) o mayor (m.c.m.).",
    ],
    ejemplos=[
        dict(enunciado=r"Se quieren armar bolsas iguales con $24$ manzanas y $36$ peras, con la mayor cantidad de fruta "
                       r"posible en cada una y sin que sobre. ¿MCD o m.c.m.?",
             pasos=[r"Se reparte la fruta en partes iguales lo más grandes posible: es el MCD.",
                    r"$\mathrm{MCD}(24,36)=12$: se arman $12$ bolsas, cada una con $2$ manzanas y $3$ peras."],
             resultado=r"\ro{MCD}: $12$ bolsas"),
        dict(enunciado=r"Dos alarmas suenan juntas; una suena cada $15$ minutos y otra cada $20$. ¿MCD o m.c.m. para saber "
                       r"cuándo vuelven a sonar juntas?",
             pasos=[r"Son sucesos que se repiten y se busca cuándo coinciden: es el m.c.m.",
                    r"$\mathrm{m.c.m.}(15,20)=60$: vuelven a sonar juntas a los $60$ minutos."],
             resultado=r"\ro{m.c.m.}: a los $60$ minutos"),
        dict(enunciado=r"¿Cuál es la menor cantidad de láminas que se puede repartir exactamente entre $6$ o entre $8$ niños?",
             pasos=[r"La cantidad debe ser múltiplo de $6$ y de $8$, y la menor posible: es el m.c.m.",
                    r"$\mathrm{m.c.m.}(6,8)=24$."],
             resultado=r"\ro{m.c.m.}: $24$ láminas"),
    ],
    error_frecuente=r"Usar el MCD para «¿cuándo vuelven a coincidir?». El MCD de $15$ y $20$ es $5$, pero a los $5$ "
                    r"minutos solo ha sonado la primera alarma.",
    consejo=r"Comprueba la respuesta en el contexto: si las alarmas coincidieran a los $5$ minutos, la de $20$ ya "
            r"habría sonado, y eso no es posible.",
)

B["7B-NUM-DIV-12"] = dict(
    objetivo="Resolver problemas de divisibilidad, MCD y m.c.m. siguiendo cuatro pasos.",
    explicacion=[
        r"Para resolver un problema conviene seguir cuatro pasos: \textbf{1)} entender qué se pregunta, \textbf{2)} "
        r"identificar los datos útiles, \textbf{3)} decidir la estrategia (¿MCD o m.c.m.?) y calcular, y \textbf{4)} "
        r"comprobar que la respuesta cumple las condiciones del problema.",
        r"En estos problemas la comprobación es muy concreta: repartir de verdad las cantidades o contar cuándo coinciden "
        r"los sucesos. Además, la respuesta muchas veces no es el MCD o el m.c.m. mismo, sino algo que se calcula con él "
        r"(una hora, una cantidad de trozos).",
    ],
    pasos=[
        r"Subraya qué se pregunta y los datos numéricos.",
        r"Decide si es un reparto (MCD) o una coincidencia (m.c.m.) y calcula.",
        r"Usa el resultado para responder exactamente lo que se pregunta.",
        r"Comprueba en el contexto y responde con una oración completa.",
    ],
    ejemplos=[
        dict(enunciado=r"Dos buses salen juntos del terminal a las 8:00. Uno sale cada $12$ minutos y el otro cada $18$. "
                       r"¿A qué hora vuelven a salir juntos?",
             pasos=[r"Sucesos que se repiten y deben coincidir: m.c.m.",
                    r"$12=2^2\cdot3$ y $18=2\cdot3^2$: $\mathrm{m.c.m.}=2^2\cdot3^2=36$ minutos.",
                    r"$8{:}00+36$ minutos $=8{:}36$.",
                    r"Comprobación: $36=12\cdot3=18\cdot2$."],
             resultado=r"vuelven a salir juntos a las \ro{8:36}"),
        dict(enunciado=r"Se quieren cortar dos cintas de $48$ cm y $72$ cm en trozos iguales, lo más largos posible, sin "
                       r"que sobre. ¿Cuánto medirá cada trozo y cuántos trozos se obtendrán?",
             pasos=[r"Cortar en partes iguales lo más grandes posible: MCD.",
                    r"$\mathrm{MCD}(48,72)=24$ cm.",
                    r"Trozos: $48:24=2$ y $72:24=3$, en total $5$.",
                    r"Comprobación: $2\cdot24=48$ y $3\cdot24=72$, no sobra nada."],
             resultado=r"trozos de \ro{$24$ cm}; se obtienen \ro{$5$ trozos}"),
        dict(enunciado=r"Un faro se enciende cada $6$ segundos, otro cada $10$ y otro cada $15$. Si se encienden juntos, "
                       r"¿cuántas veces vuelven a encenderse juntos en $3$ minutos?",
             pasos=[r"Coincidencias: m.c.m. de $6$, $10$ y $15$, que es $30$ segundos.",
                    r"$3$ minutos son $180$ segundos: $180:30=6$."],
             resultado=r"\ro{$6$ veces} más"),
    ],
    error_frecuente=r"Responder el MCD o el m.c.m. cuando se pregunta otra cosa. En el problema de los buses la respuesta "
                    r"es una hora (8:36), no «$36$».",
    consejo=r"Relee la pregunta después de calcular: ¿pide una hora, un tamaño o una cantidad de grupos? Ajusta la "
            r"respuesta a lo que se pidió.",
)
