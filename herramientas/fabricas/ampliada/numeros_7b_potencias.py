"""Teoría ampliada 7B-NUM-POT (Potencias de base 10 y notación científica)."""

CONTENIDO = "7B-NUM-POT"
CARPETA = "contenido/numeros/7B/potencias"

B = {}

B["7B-NUM-POT-01"] = dict(
    objetivo="Identificar base, exponente y valor de una potencia, y escribir multiplicaciones de factores iguales como potencias.",
    explicacion=[
        r"Una \textbf{potencia} es una forma abreviada de escribir una multiplicación de factores iguales. En $10^5$, el "
        r"$10$ es la \textbf{base} (el factor que se repite) y el $5$ es el \textbf{exponente} (cuántas veces se repite): "
        r"$10^5=10\cdot10\cdot10\cdot10\cdot10$.",
        r"El resultado de la multiplicación es el \textbf{valor} de la potencia: $10^5=100{.}000$. Se lee «diez elevado a "
        r"cinco». Las potencias de exponente $2$ y $3$ tienen nombres especiales: «al cuadrado» y «al cubo».",
        r"El exponente \textbf{no multiplica} a la base: $10^3$ no es $10\cdot3=30$, sino $10\cdot10\cdot10=1{.}000$.",
    ],
    definiciones=[dict(titulo="Potencia",
                       contenido=r"a^n=\underbrace{a\cdot a\cdot\ldots\cdot a}_{n\text{ factores}}\qquad"
                                 r"\ a:\text{ base}\quad n:\text{ exponente}")],
    pasos=[
        r"Identifica el factor que se repite: es la base.",
        r"Cuenta cuántas veces se repite: es el exponente.",
        r"Para obtener el valor, multiplica la base por sí misma esa cantidad de veces.",
    ],
    ejemplos=[
        dict(enunciado=r"Identifica la base, el exponente y el valor de $10^5$. ¿Cómo se lee?",
             pasos=[r"El factor que se repite es $10$: base $\az{10}$. Se repite $5$ veces: exponente $\ro{5}$.",
                    r"$10\cdot10\cdot10\cdot10\cdot10=100{.}000$."],
             resultado=r"base $10$, exponente $5$, valor \ro{$100{.}000$}; «diez elevado a cinco»"),
        dict(enunciado=r"Escribe como potencia: $10\cdot10\cdot10\cdot10\cdot10\cdot10$.",
             pasos=[r"El factor $10$ aparece $6$ veces."],
             resultado=r"\ro{$10^6$}"),
        dict(enunciado=r"Calcula $2^3$ y $3^2$. ¿Son iguales?",
             pasos=[r"$2^3=2\cdot2\cdot2=8$.", r"$3^2=3\cdot3=9$.",
                    r"Cambiar base y exponente cambia el resultado."],
             resultado=r"$2^3=\ro{8}$ y $3^2=\ro{9}$: \ro{no son iguales}"),
    ],
    error_frecuente=r"Multiplicar la base por el exponente: $10^3\neq30$ y $2^3\neq6$. El exponente indica cuántas veces "
                    r"se repite la base como factor.",
    consejo=r"Cuando dudes, escribe la potencia como multiplicación desarrollada antes de calcular.",
)

B["7B-NUM-POT-02"] = dict(
    objetivo="Escribir y calcular potencias de base $10$, relacionando el exponente con la cantidad de ceros.",
    explicacion=[
        r"Cada vez que se multiplica por $10$ se agrega un cero al final de un número natural. Por eso $10^n$ es un $1$ "
        r"seguido de $n$ ceros: $10^1=10$, $10^2=100$, $10^3=1{.}000$, y así sucesivamente.",
        r"Al revés, un $1$ seguido de ceros se escribe como potencia de $10$ contando los ceros: $100{.}000=10^5$.",
        r"Las potencias de $10$ permiten escribir con facilidad números grandes que aparecen en la vida diaria: mil es "
        r"$10^3$, un millón es $10^6$ y mil millones es $10^9$.",
    ],
    definiciones=[dict(titulo="Potencias de base 10", contenido=r"10^n=1\underbrace{00\dots0}_{n\text{ ceros}}")],
    pasos=[
        r"Para calcular $10^n$, escribe un $1$ y agrega $n$ ceros.",
        r"Para escribir como potencia, cuenta los ceros que siguen al $1$: ese es el exponente.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $10^3$ y $10^6$.",
             pasos=[r"$10^3$: un $1$ seguido de $3$ ceros.", r"$10^6$: un $1$ seguido de $6$ ceros."],
             resultado=r"$10^3=\ro{1{.}000}$ y $10^6=\ro{1{.}000{.}000}$"),
        dict(enunciado=r"Escribe $100{.}000$ como potencia de $10$.",
             pasos=[r"Después del $1$ hay $5$ ceros."],
             resultado=r"$100{.}000=\ro{10^5}$"),
        dict(enunciado=r"¿Qué potencia de $10$ es mil millones?",
             pasos=[r"Mil millones $=1{.}000\cdot1{.}000{.}000=1{.}000{.}000{.}000$.",
                    r"Tiene $9$ ceros (los $3$ de mil y los $6$ de un millón)."],
             resultado=r"\ro{$10^9$}"),
    ],
    error_frecuente=r"Contar las cifras en vez de los ceros: $1{.}000$ tiene $4$ cifras, pero es $10^3$, porque tiene "
                    r"$3$ ceros.",
    consejo=r"Agrupa los ceros de a tres (miles, millones): un millón tiene dos grupos de tres ceros, es decir, $10^6$.",
)

B["7B-NUM-POT-03"] = dict(
    objetivo="Justificar por qué $10^0=1$ a partir de un patrón.",
    explicacion=[
        r"Observa la secuencia: $10^3=1{.}000$, $10^2=100$, $10^1=10$. Cada vez que el exponente disminuye en $1$, el "
        r"valor se \textbf{divide por $10$}.",
        r"Si se continúa el patrón un paso más, después de $10^1=10$ viene $10^0=10:10=1$. Por eso se define $10^0=1$: es "
        r"el único valor que mantiene la regularidad.",
        r"La misma idea aparece al dividir una potencia por sí misma: $10^3:10^3=1$, y restando exponentes se obtiene "
        r"$10^{3-3}=10^0$. Ambos caminos llevan a que $10^0=1$.",
    ],
    definiciones=[dict(titulo="Exponente cero", contenido=r"10^0=1")],
    pasos=[
        r"Escribe una secuencia de potencias de $10$ con exponentes decrecientes.",
        r"Observa que cada valor es el anterior dividido por $10$.",
        r"Continúa el patrón hasta el exponente $0$.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $7\cdot10^0$.",
             pasos=[r"$10^0=1$.", r"$7\cdot1=7$."],
             resultado=r"\ro{$7$}"),
        dict(enunciado=r"Calcula $10^0+10^1+10^2$.",
             pasos=[r"$10^0=1$, $10^1=10$ y $10^2=100$.", r"$1+10+100=111$."],
             resultado=r"\ro{$111$}"),
        dict(enunciado=r"Muestra de dos maneras que $10^3:10^3=1$.",
             pasos=[r"Calculando: $1{.}000:1{.}000=1$.",
                    r"Restando exponentes: $10^{3-3}=10^0=1$."],
             resultado=r"ambos caminos dan \ro{$1$}"),
    ],
    error_frecuente=r"Creer que $10^0=0$ o que $10^0=10$. El exponente $0$ no significa «multiplicar por cero» ni «dejar la "
                    r"base»; el patrón muestra que vale $1$.",
    consejo=r"Recuerda la secuencia $\ldots,1{.}000,\ 100,\ 10,\ 1$: cada paso hacia la derecha divide por $10$ y baja el "
            r"exponente en $1$.",
)

B["7B-NUM-POT-04"] = dict(
    objetivo="Relacionar el valor posicional de una cifra con las potencias de $10$.",
    explicacion=[
        r"En el sistema decimal, cada posición vale \textbf{$10$ veces} la posición que está a su derecha: $10$ unidades "
        r"forman una decena, $10$ decenas una centena, etc. Por eso cada posición corresponde a una potencia de $10$.",
        r"Las unidades corresponden a $10^0=1$, las decenas a $10^1$, las centenas a $10^2$, las unidades de mil a $10^3$, "
        r"las decenas de mil a $10^4$, y así sucesivamente.",
        r"El \textbf{valor} de una cifra es la cifra multiplicada por la potencia de $10$ de su posición. Así, una misma "
        r"cifra puede valer muy distinto según dónde esté: el $8$ de $384{.}512$ vale $80{.}000$.",
    ],
    definiciones=[dict(titulo="Valor de una cifra",
                       contenido=r"\text{valor}=\text{cifra}\cdot10^{\,n}\qquad(n=0\text{ unidades},\ n=1\text{ decenas},"
                                 r"\ n=2\text{ centenas},\ \dots)")],
    pasos=[
        r"Cuenta la posición de la cifra desde la derecha, empezando en $0$ para las unidades.",
        r"Ese número es el exponente de la potencia de $10$.",
        r"Multiplica la cifra por esa potencia.",
    ],
    ejemplos=[
        dict(enunciado=r"¿Cuánto vale el $8$ en $384{.}512$?",
             pasos=[r"Posiciones desde la derecha: $2\to10^0$, $1\to10^1$, $5\to10^2$, $4\to10^3$, $8\to10^4$.",
                    r"El $8$ está en las decenas de mil: $8\cdot10^4$."],
             resultado=r"\ro{$80{.}000$}"),
        dict(enunciado=r"¿Cuánto vale el $6$ en $70{.}261$?",
             pasos=[r"El $6$ está en la segunda posición desde la derecha: las decenas, $10^1$.", r"$6\cdot10=60$."],
             resultado=r"\ro{$60$}"),
        dict(enunciado=r"En $5{.}555$, ¿cuántas veces vale el $5$ de las centenas lo que vale el $5$ de las decenas?",
             pasos=[r"Centenas: $5\cdot10^2=500$. Decenas: $5\cdot10^1=50$.", r"$500:50=10$."],
             resultado=r"\ro{$10$ veces}"),
    ],
    error_frecuente=r"Empezar a contar las posiciones desde $1$: las unidades son $10^0$, no $10^1$. Si te equivocas, "
                    r"cada cifra queda valiendo $10$ veces más.",
    consejo=r"Escribe los nombres de las posiciones sobre el número (UM, C, D, U) antes de asignar potencias.",
)

B["7B-NUM-POT-05"] = dict(
    objetivo="Descomponer números naturales usando potencias de $10$.",
    explicacion=[
        r"\textbf{Descomponer} un número con potencias de $10$ es escribirlo como la suma de los valores de sus cifras: "
        r"cada cifra se multiplica por la potencia de $10$ de su posición.",
        r"Por ejemplo, $3{.}405=3\cdot10^3+4\cdot10^2+0\cdot10^1+5\cdot10^0$. Los términos con cifra $0$ valen $0$, así "
        r"que se pueden omitir: $3{.}405=3\cdot10^3+4\cdot10^2+5\cdot10^0$.",
        r"Esta escritura muestra con claridad el valor de cada cifra y es la base de la notación científica.",
    ],
    definiciones=[dict(titulo="Descomposición",
                       contenido=r"3{.}405=3\cdot10^3+4\cdot10^2+0\cdot10^1+5\cdot10^0")],
    pasos=[
        r"Identifica la posición de cada cifra y su potencia de $10$.",
        r"Escribe cada cifra multiplicada por su potencia.",
        r"Suma los términos (puedes omitir los que tienen cifra $0$).",
    ],
    ejemplos=[
        dict(enunciado=r"Descompón $52{.}718$ usando potencias de $10$.",
             pasos=[r"$5$ en $10^4$, $2$ en $10^3$, $7$ en $10^2$, $1$ en $10^1$ y $8$ en $10^0$."],
             resultado=r"\ro{$5\cdot10^4+2\cdot10^3+7\cdot10^2+1\cdot10^1+8\cdot10^0$}"),
        dict(enunciado=r"Descompón $600{.}090$.",
             pasos=[r"Las cifras distintas de cero: el $6$ en $10^5$ y el $9$ en $10^1$.",
                    r"Los ceros no aportan valor y se omiten."],
             resultado=r"\ro{$6\cdot10^5+9\cdot10^1$}"),
        dict(enunciado=r"Descompón $1{.}020{.}300$.",
             pasos=[r"El $1$ está en $10^6$, el $2$ en $10^4$ y el $3$ en $10^2$."],
             resultado=r"\ro{$1\cdot10^6+2\cdot10^4+3\cdot10^2$}"),
    ],
    error_frecuente=r"Asignar mal las potencias cuando hay ceros intermedios: en $600{.}090$ el $9$ está en las decenas "
                    r"($10^1$), no en las unidades.",
    consejo=r"Comprueba la descomposición calculando cada término y sumando: debes volver al número original.",
)

B["7B-NUM-POT-06"] = dict(
    objetivo="Componer números a partir de su descomposición en potencias de $10$.",
    explicacion=[
        r"\textbf{Componer} es el proceso inverso de descomponer: se calcula el valor de cada término y se suman.",
        r"Como la suma es conmutativa, el orden en que aparecen los términos no importa. Conviene ordenarlos de mayor a "
        r"menor potencia y completar con ceros las posiciones que no aparecen.",
    ],
    pasos=[
        r"Calcula cada término: cifra por potencia de $10$.",
        r"Ordénalos por posición, de la potencia mayor a la menor.",
        r"Suma, cuidando que las posiciones ausentes queden con $0$.",
    ],
    ejemplos=[
        dict(enunciado=r"Compón $6\cdot10^5+3\cdot10^2+9\cdot10^0$.",
             pasos=[r"$6\cdot10^5=600{.}000$; $3\cdot10^2=300$; $9\cdot10^0=9$.", r"$600{.}000+300+9=600{.}309$."],
             resultado=r"\ro{$600{.}309$}"),
        dict(enunciado=r"Compón $2\cdot10^1+4\cdot10^3+1\cdot10^0$.",
             pasos=[r"Ordenando: $4\cdot10^3+2\cdot10^1+1\cdot10^0=4{.}000+20+1$.",
                    r"Las centenas no aparecen: van con $0$."],
             resultado=r"\ro{$4{.}021$}"),
        dict(enunciado=r"¿Qué número falta? $5{.}080=5\cdot10^3+\square\cdot10^1$.",
             pasos=[r"$5\cdot10^3=5{.}000$; falta $5{.}080-5{.}000=80$.", r"$80=8\cdot10^1$."],
             resultado=r"$\square=\ro{8}$"),
    ],
    error_frecuente=r"Escribir las cifras en el orden en que aparecen, sin mirar las potencias: "
                    r"$2\cdot10^1+4\cdot10^3+1\cdot10^0$ no es $241$.",
    consejo=r"Dibuja una tabla de posiciones y ubica cada cifra en su columna; las columnas vacías llevan $0$.",
)

B["7B-NUM-POT-07"] = dict(
    objetivo="Multiplicar números naturales y decimales por potencias de $10$ desplazando la coma.",
    explicacion=[
        r"Multiplicar por $10$ hace que cada cifra pase a una posición $10$ veces mayor: todas las cifras se mueven un "
        r"lugar a la izquierda, lo que equivale a mover la coma un lugar a la \textbf{derecha}.",
        r"Multiplicar por $10^n$ es multiplicar $n$ veces por $10$, así que la coma avanza $n$ lugares a la derecha. Si "
        r"faltan cifras, se completan con ceros.",
        r"En un número natural la coma está, sin escribirse, después de las unidades: $48=48{,}0$.",
    ],
    definiciones=[dict(titulo="Multiplicar por $10^n$",
                       contenido=r"a\cdot10^n:\ \text{la coma avanza }n\text{ lugares a la derecha}")],
    pasos=[
        r"Identifica el exponente $n$.",
        r"Mueve la coma $n$ lugares a la derecha.",
        r"Completa con ceros si faltan cifras y elimina la coma si no quedan decimales.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $3{,}25\cdot10^3$.",
             pasos=[r"La coma avanza $3$ lugares: $3{,}25\to32{,}5\to325\to3{.}250$ (se agrega un cero)."],
             resultado=r"\ro{$3{.}250$}"),
        dict(enunciado=r"Calcula $48\cdot10^4$.",
             pasos=[r"$48=48{,}0$; la coma avanza $4$ lugares: se agregan $4$ ceros."],
             resultado=r"\ro{$480{.}000$}"),
        dict(enunciado=r"Calcula $0{,}07\cdot10^2$.",
             pasos=[r"La coma avanza $2$ lugares: $0{,}07\to0{,}7\to7$."],
             resultado=r"\ro{$7$}"),
    ],
    error_frecuente=r"Agregar ceros al final de un decimal: $3{,}25\cdot10^3\neq3{,}25000$. En decimales no se agregan "
                    r"ceros al final; se mueve la coma.",
    consejo=r"Al multiplicar por $10^n$ (con $n\geq1$) el resultado debe ser \textbf{mayor} que el número original.",
)

B["7B-NUM-POT-08"] = dict(
    objetivo="Dividir números naturales y decimales por potencias de $10$ desplazando la coma.",
    explicacion=[
        r"Dividir por $10$ hace que cada cifra pase a una posición $10$ veces menor: la coma se mueve un lugar a la "
        r"\textbf{izquierda}.",
        r"Dividir por $10^n$ mueve la coma $n$ lugares a la izquierda. Si no hay suficientes cifras, se agregan ceros a la "
        r"izquierda y se escribe un $0$ antes de la coma.",
        r"Es la operación inversa de multiplicar por $10^n$: como $0{,}058\cdot10^3=58$, entonces $58:10^3=0{,}058$.",
    ],
    definiciones=[dict(titulo="Dividir por $10^n$",
                       contenido=r"a:10^n:\ \text{la coma retrocede }n\text{ lugares a la izquierda}")],
    pasos=[
        r"Identifica el exponente $n$ (ubica la coma; en un natural está después de las unidades).",
        r"Mueve la coma $n$ lugares a la izquierda.",
        r"Si faltan cifras, completa con ceros a la izquierda; elimina los ceros finales innecesarios.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $4{.}700:10^2$.",
             pasos=[r"La coma retrocede $2$ lugares: $4{.}700{,}0\to47{,}00$."],
             resultado=r"\ro{$47$}"),
        dict(enunciado=r"Calcula $58:10^3$.",
             pasos=[r"La coma retrocede $3$ lugares, pero $58$ tiene solo $2$ cifras: se agrega un $0$.",
                    r"$58\to5{,}8\to0{,}58\to0{,}058$.",
                    r"Comprobación: $0{,}058\cdot10^3=58$ \checkmark"],
             resultado=r"\ro{$0{,}058$}"),
        dict(enunciado=r"Calcula $3{,}6:10^1$.",
             pasos=[r"La coma retrocede $1$ lugar: $0{,}36$."],
             resultado=r"\ro{$0{,}36$}"),
    ],
    error_frecuente=r"Quitar ceros que no existen: $58:10^3$ no es $58$ ni $0{,}58$. Hay que mover la coma exactamente $3$ "
                    r"lugares, completando con ceros.",
    consejo=r"Comprueba multiplicando el resultado por la misma potencia: debes volver al número inicial.",
)

B["7B-NUM-POT-09"] = dict(
    objetivo="Multiplicar y dividir potencias de base $10$ sumando o restando exponentes.",
    explicacion=[
        r"Al multiplicar $10^3\cdot10^2$ se juntan $3$ factores $10$ con otros $2$: en total hay $5$ factores, así que el "
        r"resultado es $10^5$. Por eso, al \textbf{multiplicar} potencias de igual base, los exponentes se \textbf{suman}.",
        r"Al dividir $10^7:10^4$ se «cancelan» $4$ de los $7$ factores $10$, y quedan $3$: el resultado es $10^3$. Por "
        r"eso, al \textbf{dividir} potencias de igual base, los exponentes se \textbf{restan}.",
        r"Visto con ceros: multiplicar junta ceros ($1{.}000\cdot100=100{.}000$) y dividir los quita.",
    ],
    definiciones=[dict(titulo="Propiedades",
                       contenido=r"10^m\cdot10^n=10^{m+n}\qquad\qquad10^m:10^n=10^{m-n}\ \ (m\geq n)")],
    pasos=[
        r"Comprueba que las potencias tengan la misma base.",
        r"Multiplicación: suma los exponentes. División: resta el del divisor al del dividendo.",
        r"Si hay varias operaciones, resuélvelas de izquierda a derecha.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $10^3\cdot10^2$ y comprueba con los valores.",
             pasos=[r"Sumando exponentes: $10^{3+2}=10^5$.", r"Con valores: $1{.}000\cdot100=100{.}000=10^5$ \checkmark"],
             resultado=r"\ro{$10^5$}"),
        dict(enunciado=r"Calcula $10^7:10^4$.",
             pasos=[r"Restando exponentes: $10^{7-4}=10^3$.", r"Con valores: $10{.}000{.}000:10{.}000=1{.}000$ \checkmark"],
             resultado=r"\ro{$10^3$}"),
        dict(enunciado=r"Calcula $10^2\cdot10^4:10^5$.",
             pasos=[r"Primero la multiplicación: $10^{2+4}=10^6$.", r"Luego la división: $10^{6-5}=10^1$."],
             resultado=r"\ro{$10^1=10$}"),
    ],
    error_frecuente=r"Multiplicar los exponentes en vez de sumarlos: $10^3\cdot10^2\neq10^6$. Basta contar los ceros: "
                    r"$1{.}000\cdot100$ tiene $5$ ceros.",
    consejo=r"Si dudas de la propiedad, escribe los valores con ceros y cuéntalos.",
)

B["7B-NUM-POT-10"] = dict(
    objetivo="Escribir números grandes en notación científica.",
    explicacion=[
        r"La \textbf{notación científica} permite escribir números muy grandes de forma breve, como el producto de un "
        r"número $a$ mayor o igual que $1$ y menor que $10$ por una potencia de $10$.",
        r"Para obtenerla se ubica la coma después de la primera cifra distinta de cero y se cuenta cuántos lugares se "
        r"movió la coma: esa cantidad es el exponente. Por ejemplo, en $150{.}000{.}000$ la coma se mueve $8$ lugares "
        r"para quedar en $1{,}5$, así que el número es $1{,}5\cdot10^8$.",
        r"La condición $1\leq a<10$ es importante: $38\cdot10^3$ representa un número correctamente, pero no está en "
        r"notación científica porque $38\geq10$.",
    ],
    definiciones=[dict(titulo="Notación científica", contenido=r"a\cdot10^n,\qquad1\leq a<10")],
    pasos=[
        r"Pon la coma después de la primera cifra distinta de cero y elimina los ceros finales.",
        r"Cuenta cuántos lugares se movió la coma hacia la izquierda: ese es el exponente.",
        r"Escribe $a\cdot10^n$ y comprueba que $1\leq a<10$.",
    ],
    ejemplos=[
        dict(enunciado=r"La distancia de la Tierra al Sol es de unos $150{.}000{.}000$ km. Escríbela en notación científica.",
             pasos=[r"La coma queda después del $1$: $1{,}5$.",
                    r"Desde el final del número hasta después del $1$ hay $8$ lugares."],
             resultado=r"\ro{$1{,}5\cdot10^8$} km"),
        dict(enunciado=r"Escribe $7{.}200{.}000$ en notación científica.",
             pasos=[r"La coma queda después del $7$: $7{,}2$.", r"Se movió $6$ lugares."],
             resultado=r"\ro{$7{,}2\cdot10^6$}"),
        dict(enunciado=r"¿Está $38\cdot10^3$ en notación científica? Si no, corrígelo.",
             pasos=[r"$38\geq10$: no cumple la condición.",
                    r"$38=3{,}8\cdot10$, así que $38\cdot10^3=3{,}8\cdot10\cdot10^3=3{,}8\cdot10^4$."],
             resultado=r"\ro{no}; se escribe \ro{$3{,}8\cdot10^4$}"),
    ],
    error_frecuente=r"Contar los ceros en vez de los lugares que se movió la coma: $7{.}200{.}000$ tiene $5$ ceros, pero "
                    r"es $7{,}2\cdot10^6$, porque la coma se mueve $6$ lugares.",
    consejo=r"Comprueba volviendo a la forma estándar: $7{,}2\cdot10^6$ es mover la coma $6$ lugares a la derecha.",
)

B["7B-NUM-POT-11"] = dict(
    objetivo="Escribir en forma estándar números dados en notación científica y compararlos.",
    explicacion=[
        r"Para pasar de notación científica a forma estándar, se mueve la coma de $a$ hacia la derecha tantos lugares "
        r"como indica el exponente, completando con ceros.",
        r"Para comparar números en notación científica se mira primero el \textbf{exponente}: como $a$ siempre está entre "
        r"$1$ y $10$, un exponente mayor indica un número mayor, sin importar $a$. Por ejemplo, $1{,}2\cdot10^6$ "
        r"(más de un millón) es mayor que $9\cdot10^5$ (menos de un millón).",
        r"Solo si los exponentes son iguales se comparan los valores de $a$.",
    ],
    definiciones=[dict(titulo="Comparación",
                       contenido=r"a\cdot10^m>b\cdot10^n\ \text{si }m>n;\qquad\text{si }m=n,\ \text{se comparan }a\text{ y }b")],
    pasos=[
        r"Forma estándar: mueve la coma a la derecha tantos lugares como el exponente.",
        r"Comparación: compara primero los exponentes.",
        r"Si son iguales, compara los números que acompañan a la potencia.",
    ],
    ejemplos=[
        dict(enunciado=r"Escribe $4{,}02\cdot10^6$ en forma estándar.",
             pasos=[r"La coma se mueve $6$ lugares a la derecha: $4{,}02\to402$ (2 lugares) y se agregan $4$ ceros."],
             resultado=r"\ro{$4{.}020{.}000$}"),
        dict(enunciado=r"Compara $9\cdot10^5$ y $1{,}2\cdot10^6$.",
             pasos=[r"Exponentes: $5<6$.",
                    r"Comprobación: $9\cdot10^5=900{.}000$ y $1{,}2\cdot10^6=1{.}200{.}000$."],
             resultado=r"\ro{$9\cdot10^5<1{,}2\cdot10^6$}"),
        dict(enunciado=r"Compara $3{,}7\cdot10^8$ y $3{,}1\cdot10^8$.",
             pasos=[r"Los exponentes son iguales.", r"Se comparan $3{,}7$ y $3{,}1$: $3{,}7>3{,}1$."],
             resultado=r"\ro{$3{,}7\cdot10^8>3{,}1\cdot10^8$}"),
    ],
    error_frecuente=r"Comparar solo el número que acompaña a la potencia: $9>1{,}2$, pero $9\cdot10^5<1{,}2\cdot10^6$ "
                    r"porque el exponente pesa más.",
    consejo=r"Interpreta el exponente como «cuántas cifras hay después de la primera»: $10^6$ indica un número de $7$ cifras.",
)

B["7B-NUM-POT-12"] = dict(
    objetivo="Resolver problemas con números grandes usando potencias de $10$ y notación científica.",
    explicacion=[
        r"Para resolver un problema conviene seguir cuatro pasos: \textbf{1)} identificar qué se pregunta, \textbf{2)} "
        r"identificar los datos útiles, \textbf{3)} pensar una estrategia y llevarla a cabo, y \textbf{4)} comprobar la "
        r"solución.",
        r"Las potencias de $10$ y la notación científica sirven para escribir y comparar cantidades muy grandes (poblaciones, "
        r"distancias, presupuestos) sin errores al contar ceros. Al terminar, conviene volver a la forma estándar para "
        r"comprobar.",
    ],
    pasos=[
        r"Identifica las cantidades y qué forma de escritura se pide.",
        r"Transforma cada cantidad (estándar, descompuesta o notación científica).",
        r"Opera o compara según lo que se pregunte.",
        r"Comprueba volviendo a la forma estándar y responde con una oración.",
    ],
    ejemplos=[
        dict(enunciado=r"Chile tiene aproximadamente $19{.}600{.}000$ habitantes. Escribe esa cantidad en notación "
                       r"científica y descompuesta con potencias de $10$.",
             pasos=[r"Notación científica: la coma después del $1$ da $1{,}96$, movida $7$ lugares: $1{,}96\cdot10^7$.",
                    r"Descompuesta: $1\cdot10^7+9\cdot10^6+6\cdot10^5$."],
             resultado=r"\ro{$1{,}96\cdot10^7$} $=$ \ro{$1\cdot10^7+9\cdot10^6+6\cdot10^5$}"),
        dict(enunciado=r"La distancia de la Tierra a la Luna es $3{,}84\cdot10^5$ km y la de la Tierra al Sol es "
                       r"$1{,}5\cdot10^8$ km. ¿Cuál es mayor? Escribe ambas en forma estándar.",
             pasos=[r"Exponentes: $8>5$, así que la distancia al Sol es mayor.",
                    r"$3{,}84\cdot10^5=384{.}000$ km y $1{,}5\cdot10^8=150{.}000{.}000$ km."],
             resultado=r"es mayor la distancia al \ro{Sol}"),
        dict(enunciado=r"Una fábrica produce $10^4$ tornillos por día. ¿Cuántos produce en $10^2$ días?",
             pasos=[r"Se multiplica: $10^4\cdot10^2=10^{4+2}=10^6$.",
                    r"Comprobación: $10{.}000\cdot100=1{.}000{.}000$."],
             resultado=r"\ro{$10^6$}, un millón de tornillos"),
    ],
    error_frecuente=r"Perder la cuenta de los ceros al trabajar en forma estándar. La notación científica evita ese "
                    r"error: compara exponentes antes de escribir los números completos.",
    consejo=r"Separa las cifras en grupos de tres con puntos (miles, millones) para leer y escribir los números grandes.",
)
