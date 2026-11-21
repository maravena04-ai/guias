"""Teoría ampliada 8B-NUM-POT (Potencias de base y exponente natural)."""

CONTENIDO = "8B-NUM-POT"
CARPETA = "contenido/numeros/8B/potencias"

B = {}

B["8B-NUM-POT-01"] = dict(
    objetivo="Escribir multiplicaciones de factores iguales como potencias y calcular su valor.",
    explicacion=[
        r"Cuando un mismo factor se repite varias veces, la multiplicación se puede abreviar como \textbf{potencia}: "
        r"$6\cdot6\cdot6=6^3$. La \textbf{base} ($6$) es el factor que se repite y el \textbf{exponente} ($3$) indica "
        r"cuántas veces se repite.",
        r"El exponente \textbf{cuenta factores}, no multiplica a la base: $5^2=5\cdot5=25$, no $5\cdot2=10$.",
        r"Si el exponente es $1$, hay un solo factor y la potencia es igual a la base: $3^1=3$.",
    ],
    definiciones=[dict(titulo="Potencia", contenido=r"\underbrace{a\cdot a\cdot\ldots\cdot a}_{n\text{ factores}}=a^n")],
    pasos=[
        r"Cuenta cuántas veces se repite el factor: ese es el exponente.",
        r"Escribe la base con el exponente.",
        r"Para calcular, multiplica la base por sí misma esa cantidad de veces.",
    ],
    ejemplos=[
        dict(enunciado=r"Escribe $6\cdot6\cdot6$ como potencia y calcula su valor.",
             pasos=[r"El $6$ se repite $3$ veces: $6^3$.", r"$6\cdot6=36$; $36\cdot6=216$."],
             resultado=r"$\ro{6^3}=216$"),
        dict(enunciado=r"Calcula $5^2$ y explica por qué no es $10$.",
             pasos=[r"$5^2$ son dos factores iguales a $5$: $5\cdot5=25$.",
                    r"$10$ sería $5\cdot2$, que es multiplicar la base por el exponente."],
             resultado=r"$5^2=\ro{25}$"),
        dict(enunciado=r"Calcula $3^1$ y $1^{20}$.",
             pasos=[r"$3^1$ tiene un solo factor: $3$.", r"$1^{20}$ es $1$ multiplicado $20$ veces por sí mismo: siempre $1$."],
             resultado=r"$3^1=\ro{3}$ y $1^{20}=\ro{1}$"),
    ],
    error_frecuente=r"Multiplicar la base por el exponente: $2^5\neq10$. En realidad $2^5=2\cdot2\cdot2\cdot2\cdot2=32$.",
    consejo=r"Escribe la potencia desarrollada cuando el exponente sea pequeño: evita errores y ayuda a ver las propiedades.",
)

B["8B-NUM-POT-02"] = dict(
    objetivo="Calcular cuadrados de números naturales e interpretarlos como áreas.",
    explicacion=[
        r"Un número elevado a $2$ se llama \textbf{cuadrado} porque representa el \textbf{área} de un cuadrado cuyo lado mide "
        r"lo que la base: un cuadrado de lado $a$ tiene $a\cdot a=a^2$ unidades cuadradas.",
        r"Los números que son el cuadrado de un número natural se llaman \textbf{cuadrados perfectos}: $1, 4, 9, 16, 25, 36, "
        r"49, 64, 81, 100, 121, 144, \ldots$ Conocerlos facilita el cálculo mental y, más adelante, las raíces cuadradas.",
        r"Para cuadrados de múltiplos de $10$ se eleva el número sin ceros y se agregan el doble de ceros: $20^2=400$.",
    ],
    definiciones=[dict(titulo="Cuadrado", contenido=r"a^2=a\cdot a=\text{área de un cuadrado de lado }a")],
    pasos=[
        r"Multiplica la base por sí misma.",
        r"Si la base termina en ceros, eleva la parte sin ceros y agrega el doble de ceros.",
        r"Interpreta el resultado como un área si el contexto lo pide.",
    ],
    ejemplos=[
        dict(enunciado=r"Un cuadrado tiene $7$ cm de lado. ¿Cuál es su área?",
             pasos=[r"$A=7^2=7\cdot7=49$."],
             resultado=r"\ro{$49$ cm$^2$}"),
        dict(enunciado=r"Calcula $20^2$.",
             pasos=[r"$2^2=4$ y hay un cero en la base: se agregan dos ceros.", r"$20\cdot20=400$."],
             resultado=r"\ro{$400$}"),
        dict(enunciado=r"¿Es $144$ un cuadrado perfecto? ¿Y $150$?",
             pasos=[r"$12^2=144$: sí.", r"$12^2=144$ y $13^2=169$; $150$ está entre ellos, así que no es cuadrado de un natural."],
             resultado=r"$144=\ro{12^2}$ sí; $150$ \ro{no}"),
    ],
    error_frecuente=r"Calcular el cuadrado como el doble: $7^2\neq14$. El cuadrado es $7\cdot7$, no $7\cdot2$.",
    consejo=r"Aprende de memoria los cuadrados hasta $15^2=225$: los usarás muchísimo.",
)

B["8B-NUM-POT-03"] = dict(
    objetivo="Calcular cubos de números naturales e interpretarlos como volúmenes.",
    explicacion=[
        r"Un número elevado a $3$ se llama \textbf{cubo} porque representa el \textbf{volumen} de un cubo cuya arista mide lo "
        r"que la base: un cubo de arista $a$ se arma con $a$ capas de $a\cdot a$ cubitos, en total $a^3$.",
        r"Los \textbf{cubos perfectos} son $1, 8, 27, 64, 125, 216, \ldots, 1{.}000$. Crecen mucho más rápido que los cuadrados.",
        r"Para calcular un cubo conviene multiplicar en dos pasos: primero el cuadrado y luego por la base otra vez.",
    ],
    definiciones=[dict(titulo="Cubo", contenido=r"a^3=a\cdot a\cdot a=\text{volumen de un cubo de arista }a")],
    pasos=[
        r"Calcula $a\cdot a$.",
        r"Multiplica el resultado otra vez por $a$.",
        r"Interpreta el resultado como un volumen (unidades cúbicas) si el contexto lo pide.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $4^3$.",
             pasos=[r"$4\cdot4=16$.", r"$16\cdot4=64$."],
             resultado=r"\ro{$64$}"),
        dict(enunciado=r"Un cubo tiene $5$ cm de arista. ¿Cuál es su volumen?",
             pasos=[r"$V=5^3=5\cdot5\cdot5$.", r"$25\cdot5=125$."],
             resultado=r"\ro{$125$ cm$^3$}"),
        dict(enunciado=r"Escribe $1{.}000$ como cubo de un número natural.",
             pasos=[r"$10\cdot10\cdot10=1{.}000$."],
             resultado=r"$1{.}000=\ro{10^3}$"),
    ],
    error_frecuente=r"Calcular el cubo como el triple: $4^3\neq12$. El cubo es $4\cdot4\cdot4=64$.",
    consejo=r"Para comprobar un volumen, piensa en capas: un cubo de arista $5$ tiene $5$ capas de $25$ cubitos.",
)

B["8B-NUM-POT-04"] = dict(
    objetivo="Comparar potencias calculándolas o razonando con sus bases y exponentes.",
    explicacion=[
        r"Para comparar potencias se pueden calcular sus valores, pero muchas veces basta razonar.",
        r"Con \textbf{igual exponente}, es mayor la potencia de \textbf{mayor base}: $5^3<6^3$ porque se multiplican tres "
        r"factores más grandes. Con \textbf{igual base} mayor que $1$, es mayor la de \textbf{mayor exponente}: $2^5>2^3$, "
        r"porque se multiplican más factores.",
        r"Si cambian la base y el exponente a la vez, no hay regla general: hay que calcular. Por ejemplo, $2^3<3^2$, pero "
        r"$4^2=2^4$.",
    ],
    definiciones=[dict(titulo="Comparación",
                       contenido=r"\text{igual exponente: }a<b\Rightarrow a^n<b^n\qquad\text{igual base }a>1:\ m<n\Rightarrow "
                                 r"a^m<a^n")],
    pasos=[
        r"Mira si tienen igual base o igual exponente y aplica la regla correspondiente.",
        r"Si no, calcula el valor de cada potencia.",
        r"Escribe la relación con $<$, $>$ o $=$.",
    ],
    ejemplos=[
        dict(enunciado=r"Compara $5^3$ y $6^3$ sin calcular.",
             pasos=[r"Igual exponente; $5<6$."],
             resultado=r"\ro{$5^3<6^3$}"),
        dict(enunciado=r"Compara $2^3$ y $3^2$.",
             pasos=[r"Bases y exponentes distintos: se calcula.", r"$2^3=8$ y $3^2=9$."],
             resultado=r"\ro{$2^3<3^2$}"),
        dict(enunciado=r"Compara $4^2$ y $2^4$.",
             pasos=[r"$4^2=16$ y $2^4=16$."],
             resultado=r"\ro{$4^2=2^4$}, aunque bases y exponentes sean distintos"),
    ],
    error_frecuente=r"Creer que la potencia con el exponente más grande siempre es mayor: $2^4=16$ es menor que $5^2=25$.",
    consejo=r"Con bases distintas y exponentes distintos, no adivines: calcula.",
)

B["8B-NUM-POT-05"] = dict(
    objetivo="Multiplicar potencias de igual base sumando los exponentes y justificar la propiedad.",
    explicacion=[
        r"Al multiplicar $2^3\cdot2^2$ se juntan $3$ factores $2$ con otros $2$ factores $2$: en total hay $5$ factores "
        r"iguales, es decir, $2^5$. Por eso, al multiplicar potencias de \textbf{igual base}, se conserva la base y se "
        r"\textbf{suman los exponentes}.",
        r"Un número sin exponente escrito tiene exponente $1$: $5=5^1$. Así, $5\cdot5^2=5^{1+2}=5^3$.",
        r"La propiedad solo funciona si las bases son iguales: $2^3\cdot3^2$ no se puede escribir como una sola potencia.",
    ],
    definiciones=[dict(titulo="Producto de igual base", contenido=r"a^m\cdot a^n=a^{m+n}")],
    pasos=[
        r"Verifica que las bases sean iguales.",
        r"Conserva la base y suma los exponentes (los que no se escriben valen $1$).",
        r"Calcula el valor si se pide.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $2^3\cdot2^2$ y justifica.",
             pasos=[r"$(2\cdot2\cdot2)\cdot(2\cdot2)$ son $5$ factores $2$.", r"$2^{3+2}=2^5=32$."],
             resultado=r"$\ro{2^5}=32$"),
        dict(enunciado=r"Escribe $5\cdot5^2$ como una potencia.",
             pasos=[r"$5=5^1$.", r"$5^{1+2}=5^3=125$."],
             resultado=r"$\ro{5^3}=125$"),
        dict(enunciado=r"Escribe $3^2\cdot3^4\cdot3$ como una potencia.",
             pasos=[r"Exponentes: $2+4+1=7$."],
             resultado=r"\ro{$3^7$}"),
    ],
    error_frecuente=r"Multiplicar los exponentes: $2^3\cdot2^2\neq2^6$. Al desarrollar se ven $5$ factores, no $6$.",
    consejo=r"Si dudas, desarrolla las potencias y cuenta los factores.",
)

B["8B-NUM-POT-06"] = dict(
    objetivo="Multiplicar potencias de igual exponente multiplicando las bases.",
    explicacion=[
        r"Si dos potencias tienen el \textbf{mismo exponente}, se pueden reagrupar sus factores en pares (o tríos): "
        r"$2^3\cdot5^3=(2\cdot2\cdot2)\cdot(5\cdot5\cdot5)=(2\cdot5)\cdot(2\cdot5)\cdot(2\cdot5)=10^3$.",
        r"Por eso, al multiplicar potencias de \textbf{igual exponente}, se multiplican las bases y se conserva el "
        r"exponente. Esta propiedad es muy útil para el cálculo mental cuando el producto de las bases es un número "
        r"redondo, como $2\cdot5=10$ o $25\cdot4=100$.",
    ],
    definiciones=[dict(titulo="Producto de igual exponente", contenido=r"a^n\cdot b^n=(a\cdot b)^n")],
    pasos=[
        r"Verifica que los exponentes sean iguales.",
        r"Multiplica las bases y conserva el exponente.",
        r"Calcula el valor.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $2^3\cdot5^3$.",
             pasos=[r"Igual exponente: $(2\cdot5)^3$.", r"$10^3=1{.}000$."],
             resultado=r"$\ro{10^3}=1{.}000$"),
        dict(enunciado=r"Calcula $4^2\cdot3^2$.",
             pasos=[r"$(4\cdot3)^2=12^2$.", r"$=144$. (Comprobación: $16\cdot9=144$.)"],
             resultado=r"$\ro{12^2}=144$"),
        dict(enunciado=r"Calcula $25^2\cdot4^2$ mentalmente.",
             pasos=[r"$(25\cdot4)^2=100^2$.", r"$=10{.}000$, más fácil que calcular $625\cdot16$."],
             resultado=r"$\ro{100^2}=10{.}000$"),
    ],
    error_frecuente=r"Sumar los exponentes cuando las bases son distintas: $2^3\cdot5^3\neq10^6$. Con bases distintas e "
                    r"igual exponente, se conserva el exponente.",
    consejo=r"Distingue los dos casos: igual base $\to$ suma exponentes; igual exponente $\to$ multiplica bases.",
)

B["8B-NUM-POT-07"] = dict(
    objetivo="Dividir potencias de igual base restando los exponentes y justificar que $a^0=1$.",
    explicacion=[
        r"Al dividir $5^3:5^2$ se puede escribir como fracción y simplificar: $\dfrac{5\cdot5\cdot5}{5\cdot5}$; se cancelan "
        r"dos factores $5$ y queda uno: $5^1$. Por eso, al dividir potencias de \textbf{igual base}, se conserva la base y "
        r"se \textbf{restan los exponentes}.",
        r"Si los exponentes son iguales, por ejemplo $7^3:7^3$, el resultado es $1$ (todo número dividido por sí mismo). "
        r"Pero la regla da $7^{3-3}=7^0$. Para que ambos resultados coincidan se define $a^0=1$ para todo $a\neq0$.",
    ],
    definiciones=[dict(titulo="Cociente de igual base", contenido=r"a^m:a^n=a^{m-n}\qquad a^0=1\quad(a\neq0)")],
    pasos=[
        r"Verifica que las bases sean iguales.",
        r"Conserva la base y resta los exponentes (dividendo menos divisor).",
        r"Calcula el valor si se pide.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $5^3:5^2$ y justifica simplificando.",
             pasos=[r"$\dfrac{5\cdot5\cdot5}{5\cdot5}$: se cancelan dos factores.", r"$5^{3-2}=5^1=5$."],
             resultado=r"$\ro{5^1}=5$"),
        dict(enunciado=r"Calcula $2^6:2^2$.",
             pasos=[r"$2^{6-2}=2^4$.", r"$=16$. (Comprobación: $64:4=16$.)"],
             resultado=r"$\ro{2^4}=16$"),
        dict(enunciado=r"Explica por qué $7^0=1$.",
             pasos=[r"$7^3:7^3=343:343=1$.", r"Por la regla, $7^3:7^3=7^{3-3}=7^0$.", r"Ambos resultados deben coincidir."],
             resultado=r"$\ro{7^0=1}$"),
    ],
    error_frecuente=r"Dividir los exponentes: $2^6:2^2\neq2^3$. Se cancelan $2$ de los $6$ factores, y quedan $4$.",
    consejo=r"Escribe la división como fracción y tacha factores iguales: verás cuántos quedan.",
)

B["8B-NUM-POT-08"] = dict(
    objetivo="Dividir potencias de igual exponente dividiendo las bases.",
    explicacion=[
        r"Si dos potencias tienen el \textbf{mismo exponente}, la división se puede escribir como un producto de fracciones "
        r"iguales: $\dfrac{6^3}{2^3}=\dfrac{6\cdot6\cdot6}{2\cdot2\cdot2}=\dfrac{6}{2}\cdot\dfrac{6}{2}\cdot\dfrac{6}{2}=3^3$.",
        r"Por eso, al dividir potencias de \textbf{igual exponente}, se dividen las bases y se conserva el exponente. "
        r"Conviene usarla cuando una base es múltiplo de la otra.",
    ],
    definiciones=[dict(titulo="Cociente de igual exponente", contenido=r"a^n:b^n=(a:b)^n")],
    pasos=[
        r"Verifica que los exponentes sean iguales.",
        r"Divide las bases y conserva el exponente.",
        r"Calcula el valor.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $12^2:4^2$.",
             pasos=[r"$(12:4)^2=3^2$.", r"$=9$. (Comprobación: $144:16=9$.)"],
             resultado=r"$\ro{3^2}=9$"),
        dict(enunciado=r"Calcula $\dfrac{6^3}{2^3}$.",
             pasos=[r"$\left(\dfrac{6}{2}\right)^3=3^3$.", r"$=27$."],
             resultado=r"$\ro{3^3}=27$"),
        dict(enunciado=r"Calcula $100^3:50^3$.",
             pasos=[r"$(100:50)^3=2^3$.", r"$=8$."],
             resultado=r"$\ro{2^3}=8$"),
    ],
    error_frecuente=r"Restar los exponentes cuando las bases son distintas: $12^2:4^2\neq3^0$. Con igual exponente se "
                    r"dividen las bases.",
    consejo=r"Antes de aplicar una propiedad, pregúntate qué es igual: ¿la base o el exponente?",
)

B["8B-NUM-POT-09"] = dict(
    objetivo="Resolver operaciones combinadas con potencias respetando la prioridad.",
    explicacion=[
        r"En las operaciones combinadas con potencias se respeta la prioridad: \textbf{1)} paréntesis, \textbf{2)} potencias, "
        r"\textbf{3)} multiplicaciones y divisiones de izquierda a derecha, \textbf{4)} sumas y restas de izquierda a derecha.",
        r"Las potencias se calculan antes que las multiplicaciones porque son, en sí mismas, una multiplicación abreviada. "
        r"Además, la potencia afecta solo a lo que está inmediatamente debajo del exponente: en $2\cdot3^2$ solo el $3$ está "
        r"al cuadrado, mientras que en $(2\cdot3)^2$ lo está todo el paréntesis.",
    ],
    pasos=[
        r"Resuelve los paréntesis.",
        r"Calcula las potencias.",
        r"Multiplica y divide; luego suma y resta.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $5^2-2^3\cdot2$.",
             pasos=[r"Potencias: $25-8\cdot2$.", r"Multiplicación: $25-16$.", r"$=9$."],
             resultado=r"\ro{$9$}"),
        dict(enunciado=r"Calcula $(2+3)^2-2^2-3^2$.",
             pasos=[r"Paréntesis: $5^2-2^2-3^2$.", r"Potencias: $25-4-9$.", r"$=12$."],
             resultado=r"\ro{$12$}"),
        dict(enunciado=r"Compara $2\cdot3^2$ con $(2\cdot3)^2$.",
             pasos=[r"$2\cdot3^2=2\cdot9=18$.", r"$(2\cdot3)^2=6^2=36$."],
             resultado=r"\ro{$18\neq36$}: el paréntesis cambia el resultado"),
    ],
    error_frecuente=r"Pensar que $(2+3)^2=2^2+3^2$. El cuadrado de una suma no es la suma de los cuadrados: $25\neq13$.",
    consejo=r"Escribe un paso por línea y resuelve un solo tipo de operación por vez.",
)

B["8B-NUM-POT-10"] = dict(
    objetivo="Modelar situaciones de crecimiento multiplicativo con potencias.",
    explicacion=[
        r"Cuando una cantidad se \textbf{multiplica por el mismo número en cada etapa}, después de $n$ etapas se ha "
        r"multiplicado $n$ veces por ese número: si parte de $1$ y se multiplica por $a$ en cada etapa, en la etapa $n$ hay "
        r"$a^n$.",
        r"Un \textbf{diagrama de árbol} ayuda a verlo: si cada rama se divide en $3$, en la primera etapa hay $3$ ramas, en "
        r"la segunda $3\cdot3=9$, en la tercera $27$. Este crecimiento es muy rápido: se llama crecimiento exponencial.",
        r"Si se parte de una cantidad inicial $C$ distinta de $1$, en la etapa $n$ hay $C\cdot a^n$.",
    ],
    definiciones=[dict(titulo="Crecimiento por etapas", contenido=r"\text{etapa }n:\ C\cdot a^n\qquad(C\text{: cantidad inicial})")],
    pasos=[
        r"Identifica la cantidad inicial y por cuánto se multiplica en cada etapa.",
        r"Cuenta el número de etapas: es el exponente.",
        r"Calcula $C\cdot a^n$.",
    ],
    ejemplos=[
        dict(enunciado=r"En un árbol, cada rama se divide en $3$. ¿Cuántas ramas hay en la etapa $2$ y en la $3$?",
             pasos=[r"Etapa $2$: $3^2=9$.", r"Etapa $3$: $3^3=27$."],
             resultado=r"\ro{$9$} y \ro{$27$} ramas"),
        dict(enunciado=r"Una bacteria se duplica cada hora. ¿Cuántas hay después de $5$ horas?",
             pasos=[r"Se multiplica por $2$ cada hora, $5$ veces: $2^5$.", r"$=32$."],
             resultado=r"\ro{$32$ bacterias}"),
        dict(enunciado=r"En una cadena de mensajes, cada persona envía a $5$ personas nuevas. Si empieza $1$ persona, "
                       r"¿cuántas reciben el mensaje en la tercera ronda?",
             pasos=[r"Ronda $1$: $5$; ronda $2$: $5^2=25$; ronda $3$: $5^3$.", r"$=125$."],
             resultado=r"\ro{$125$ personas}"),
    ],
    error_frecuente=r"Confundir crecimiento multiplicativo con aditivo: duplicar $5$ veces no es $2\cdot5=10$, sino $2^5=32$.",
    consejo=r"Haz una tabla etapa por etapa al comienzo: verás el patrón y el exponente.",
)

B["8B-NUM-POT-11"] = dict(
    objetivo="Resolver problemas con potencias siguiendo cuatro pasos.",
    explicacion=[
        r"Para resolver un problema conviene seguir cuatro pasos: \textbf{1)} identificar qué se pregunta, \textbf{2)} "
        r"identificar los datos útiles, \textbf{3)} pensar una estrategia y llevarla a cabo, y \textbf{4)} comprobar la "
        r"solución.",
        r"Las potencias aparecen cuando hay \textbf{multiplicaciones repetidas}: un cuadrado o un cubo armado con piezas "
        r"iguales, una cantidad que se duplica o triplica por etapas. Para comprobar, se puede contar de otra forma (por "
        r"capas o etapa por etapa).",
    ],
    pasos=[
        r"Identifica qué se pregunta.",
        r"Reconoce la multiplicación repetida y escríbela como potencia.",
        r"Calcula.",
        r"Comprueba contando de otra manera y responde.",
    ],
    ejemplos=[
        dict(enunciado=r"Una bacteria se divide en dos cada hora. Si al inicio hay $1$ bacteria, ¿cuántas hay después de "
                       r"$3$ horas?",
             pasos=[r"Cada hora se multiplica por $2$: $1\cdot2\cdot2\cdot2=2^3=8$. [[fig:8B-NUM-POT-F004]]",
                    r"Comprobación etapa por etapa: $1\to2\to4\to8$ \checkmark"],
             resultado=r"\ro{$8$ bacterias}"),
        dict(enunciado=r"Un cubo grande está armado con cubitos iguales, con $5$ cubitos en cada arista. ¿Cuántos cubitos "
                       r"tiene en total?",
             pasos=[r"Largo, ancho y alto tienen $5$ cubitos: $5\cdot5\cdot5=5^3=125$.",
                    r"Comprobación por capas: cada capa tiene $5^2=25$ y hay $5$ capas: $25\cdot5=125$ \checkmark"],
             resultado=r"\ro{$125$ cubitos}"),
        dict(enunciado=r"Un piso cuadrado se cubre con $15$ baldosas por lado. Si cada caja trae $10$ baldosas, ¿cuántas "
                       r"cajas se necesitan?",
             pasos=[r"Baldosas: $15^2=225$.", r"Cajas: $225:10=22{,}5$; como no se venden medias cajas, se necesitan $23$."],
             resultado=r"\ro{$23$ cajas}"),
    ],
    error_frecuente=r"Responder solo la potencia sin interpretarla: en el problema de las cajas, $22{,}5$ no es una "
                    r"respuesta válida; hay que redondear hacia arriba.",
    consejo=r"Siempre que puedas, comprueba contando por capas o etapas: es otra forma de calcular la misma potencia.",
)
