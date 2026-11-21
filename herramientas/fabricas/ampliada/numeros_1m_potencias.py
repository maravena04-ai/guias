"""Teoría ampliada 1M-NUM-POT (Potencias de base racional y exponente entero)."""

CONTENIDO = "1M-NUM-POT"
CARPETA = "contenido/numeros/1M/potencias"

B = {}

B["1M-NUM-POT-01"] = dict(
    objetivo="Calcular potencias de base entera y determinar el signo del resultado.",
    explicacion=[
        r"Una potencia $a^n$ (con $n$ natural) es una multiplicación abreviada: la \textbf{base} $a$ se multiplica por sí "
        r"misma tantas veces como indica el \textbf{exponente} $n$.",
        r"Si la base es negativa, el signo del resultado depende de la paridad del exponente: cada par de factores negativos "
        r"da un producto positivo. Por eso, con exponente \textbf{par} el resultado es positivo y con exponente "
        r"\textbf{impar} es negativo.",
        r"Hay que distinguir $(-a)^n$ de $-a^n$. En $(-a)^n$ el paréntesis indica que el signo forma parte de la base y se "
        r"eleva; en $-a^n$ solo se eleva $a$ y el signo menos se agrega al final.",
    ],
    definiciones=[dict(titulo="Signo de una potencia",
                       contenido=r"(-a)^n=\begin{cases}a^n & n\text{ par}\\ -a^n & n\text{ impar}\end{cases}\qquad -a^n=-(a^n)")],
    pasos=[
        r"Identifica la base: ¿el signo está dentro del paréntesis?",
        r"Determina el signo según la paridad del exponente.",
        r"Calcula el valor absoluto de la potencia y agrega el signo.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $(-2)^4$ y $-2^4$.",
             pasos=[r"$(-2)^4=(-2)(-2)(-2)(-2)$: cuatro factores negativos, exponente par, resultado positivo: $16$.",
                    r"$-2^4=-(2\cdot2\cdot2\cdot2)$: solo se eleva el $2$ y luego se agrega el signo: $-16$."],
             resultado=r"$(-2)^4=\ro{16}$ y $-2^4=\ro{-16}$"),
        dict(enunciado=r"Calcula $(-3)^3$.",
             pasos=[r"Exponente impar con base negativa: el resultado es negativo.", r"$3^3=27$."],
             resultado=r"$(-3)^3=\ro{-27}$"),
        dict(enunciado=r"Calcula $(-1)^{101}+(-1)^{100}$.",
             pasos=[r"$101$ es impar: $(-1)^{101}=-1$.", r"$100$ es par: $(-1)^{100}=1$.", r"$-1+1=0$."],
             resultado=r"\ro{$0$}"),
    ],
    error_frecuente=r"Calcular $-2^4$ como $16$. Sin paréntesis, el signo menos no forma parte de la base.",
    consejo=r"Antes de calcular, pregúntate «¿qué número se está elevando?»: es lo que está justo bajo el exponente.",
)

B["1M-NUM-POT-02"] = dict(
    objetivo="Calcular potencias cuya base es una fracción.",
    explicacion=[
        r"Para elevar una fracción a un exponente, se elevan por separado el numerador y el denominador: "
        r"$\left(\dfrac{a}{b}\right)^n=\dfrac{a^n}{b^n}$. Esto se debe a que multiplicar fracciones es multiplicar "
        r"numeradores entre sí y denominadores entre sí.",
        r"El signo se decide igual que con los enteros: una fracción negativa elevada a exponente par da un resultado "
        r"positivo, y a exponente impar, negativo.",
        r"Al igual que antes, $-\left(\dfrac{a}{b}\right)^n$ no es lo mismo que $\left(-\dfrac{a}{b}\right)^n$.",
    ],
    definiciones=[dict(titulo="Potencia de una fracción", contenido=r"\left(\dfrac{a}{b}\right)^n=\dfrac{a^n}{b^n},\quad b\neq0")],
    pasos=[
        r"Determina el signo del resultado.",
        r"Eleva el numerador y el denominador.",
        r"Simplifica si es posible.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $\left(\dfrac{3}{4}\right)^2$.",
             pasos=[r"$\dfrac{3^2}{4^2}=\dfrac{9}{16}$."],
             resultado=r"$\ro{\dfrac{9}{16}}$"),
        dict(enunciado=r"Calcula $\left(-\dfrac{1}{3}\right)^3$.",
             pasos=[r"Exponente impar: resultado negativo.", r"$\dfrac{1^3}{3^3}=\dfrac{1}{27}$."],
             resultado=r"$\ro{-\dfrac{1}{27}}$"),
        dict(enunciado=r"Compara $-\left(\dfrac{2}{5}\right)^2$ con $\left(-\dfrac{2}{5}\right)^2$.",
             pasos=[r"En el primero se eleva $\dfrac25$ y luego se agrega el signo: $-\dfrac{4}{25}$.",
                    r"En el segundo se eleva la fracción negativa con exponente par: $\dfrac{4}{25}$."],
             resultado=r"$\ro{-\dfrac{4}{25}}$ y $\ro{\dfrac{4}{25}}$: son opuestos"),
    ],
    error_frecuente=r"Elevar solo el numerador: $\left(\dfrac34\right)^2\neq\dfrac{9}{4}$.",
    consejo=r"Si la fracción se puede simplificar, simplifícala antes de elevar: los números quedan más pequeños.",
)

B["1M-NUM-POT-03"] = dict(
    objetivo="Calcular potencias de base decimal.",
    explicacion=[
        r"Una potencia de base decimal se puede calcular de dos formas. La primera es multiplicar directamente: el "
        r"resultado tiene $n$ veces la cantidad de decimales de la base. Por ejemplo, $(0{,}3)^2$ tiene $2\cdot1=2$ decimales.",
        r"La segunda es transformar el decimal a fracción y aplicar la potencia de una fracción: "
        r"$(0{,}3)^2=\left(\dfrac{3}{10}\right)^2=\dfrac{9}{100}=0{,}09$. Este camino es útil cuando la fracción es simple, "
        r"como $1{,}5=\dfrac32$.",
        r"El signo se decide igual que con enteros y fracciones.",
    ],
    definiciones=[dict(titulo="Decimal como fracción", contenido=r"(0{,}a)^n=\left(\dfrac{a}{10}\right)^n=\dfrac{a^n}{10^n}")],
    pasos=[
        r"Determina el signo.",
        r"Eleva la parte numérica sin coma.",
        r"Ubica la coma: la cantidad de decimales de la base multiplicada por el exponente.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $(0{,}3)^2$.",
             pasos=[r"$3^2=9$.", r"La base tiene $1$ decimal y el exponente es $2$: el resultado tiene $2$ decimales."],
             resultado=r"$\ro{0{,}09}$"),
        dict(enunciado=r"Calcula $(-0{,}2)^3$.",
             pasos=[r"Exponente impar: negativo.", r"$2^3=8$ con $3$ decimales: $0{,}008$."],
             resultado=r"$\ro{-0{,}008}$"),
        dict(enunciado=r"Calcula $(1{,}5)^2$ transformando a fracción.",
             pasos=[r"$1{,}5=\dfrac32$.", r"$\left(\dfrac32\right)^2=\dfrac94=2{,}25$."],
             resultado=r"$\ro{2{,}25}$"),
    ],
    error_frecuente=r"Escribir $(0{,}3)^2=0{,}9$. Al multiplicar $0{,}3\cdot0{,}3$ los decimales se suman: son dos.",
    consejo=r"Una potencia de un decimal entre $0$ y $1$ es \textbf{menor} que la base: úsalo para revisar.",
)

B["1M-NUM-POT-04"] = dict(
    objetivo="Comprender y aplicar la potencia de exponente cero.",
    explicacion=[
        r"Al dividir dos potencias iguales con la regla de la división, $a^n:a^n=a^{n-n}=a^0$. Pero cualquier número "
        r"distinto de cero dividido por sí mismo es $1$. Para que ambas cosas coincidan, se define $a^0=1$ cuando $a\neq0$.",
        r"La expresión $0^0$ no está definida, porque implicaría dividir $0$ por $0$.",
        r"Igual que antes, hay que fijarse en la base: $(-5)^0=1$, pero $-5^0=-(5^0)=-1$.",
    ],
    definiciones=[dict(titulo="Exponente cero", contenido=r"a^0=1,\qquad a\neq0\qquad(0^0\text{ no está definido})")],
    pasos=[
        r"Identifica la base que está elevada a cero.",
        r"Reemplaza esa potencia por $1$.",
        r"Aplica el signo o las operaciones que queden fuera.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $\left(-\dfrac{7}{9}\right)^0$.",
             pasos=[r"La base es $-\dfrac79\neq0$ y está completa dentro del paréntesis."],
             resultado=r"$\ro{1}$"),
        dict(enunciado=r"Calcula $-5^0$ y $(-5)^0$.",
             pasos=[r"$-5^0=-(5^0)=-1$.", r"$(-5)^0=1$."],
             resultado=r"$\ro{-1}$ y $\ro{1}$"),
        dict(enunciado=r"Calcula $3^0+3^1+3^2$.",
             pasos=[r"$1+3+9=13$."],
             resultado=r"\ro{$13$}"),
    ],
    error_frecuente=r"Pensar que $a^0=0$. Elevar a cero no anula el número; da $1$.",
    consejo=r"Recuerda la secuencia $3^2=9$, $3^1=3$, $3^0=1$: cada vez se divide por $3$.",
)

B["1M-NUM-POT-05"] = dict(
    objetivo="Calcular potencias con exponente entero negativo.",
    explicacion=[
        r"Siguiendo la secuencia $2^2=4$, $2^1=2$, $2^0=1$, al bajar el exponente en $1$ se divide por $2$; así, "
        r"$2^{-1}=\dfrac12$ y $2^{-2}=\dfrac14$.",
        r"En general, un exponente negativo indica el \textbf{inverso multiplicativo} de la base elevado al exponente "
        r"positivo: $a^{-n}=\dfrac{1}{a^n}$. Para una fracción, se invierte la fracción y el exponente cambia de signo: "
        r"$\left(\dfrac ab\right)^{-n}=\left(\dfrac ba\right)^n$.",
        r"El exponente negativo \textbf{no} cambia el signo del resultado: $2^{-3}$ es positivo.",
    ],
    definiciones=[dict(titulo="Exponente negativo",
                       contenido=r"a^{-n}=\dfrac{1}{a^n}\qquad\left(\dfrac{a}{b}\right)^{-n}=\left(\dfrac{b}{a}\right)^n\qquad(a,b\neq0)")],
    pasos=[
        r"Invierte la base (si es decimal, transfórmala antes a fracción).",
        r"Cambia el exponente a positivo.",
        r"Calcula la potencia con las reglas del signo.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $2^{-3}$.",
             pasos=[r"$2^{-3}=\dfrac{1}{2^3}=\dfrac18$."],
             resultado=r"$\ro{\dfrac{1}{8}}$"),
        dict(enunciado=r"Calcula $\left(\dfrac{2}{5}\right)^{-2}$.",
             pasos=[r"Se invierte la fracción: $\left(\dfrac52\right)^2$.", r"$\dfrac{25}{4}$."],
             resultado=r"$\ro{\dfrac{25}{4}}$"),
        dict(enunciado=r"Calcula $(-3)^{-3}$ y $(0{,}5)^{-2}$.",
             pasos=[r"$(-3)^{-3}=\dfrac{1}{(-3)^3}=\dfrac{1}{-27}=-\dfrac{1}{27}$.",
                    r"$(0{,}5)^{-2}=\left(\dfrac12\right)^{-2}=2^2=4$."],
             resultado=r"$\ro{-\dfrac{1}{27}}$ y $\ro{4}$"),
    ],
    error_frecuente=r"Creer que el exponente negativo hace negativo el resultado: $2^{-3}\neq-8$.",
    consejo=r"Exponente negativo: «da vuelta la fracción».",
)

B["1M-NUM-POT-06"] = dict(
    objetivo="Multiplicar potencias de igual base o de igual exponente.",
    explicacion=[
        r"Al multiplicar potencias de \textbf{igual base}, se conserva la base y se \textbf{suman} los exponentes: "
        r"$a^m\cdot a^n=a^{m+n}$. Por ejemplo, $2^3\cdot2^2=(2\cdot2\cdot2)(2\cdot2)=2^5$. La regla vale también con "
        r"exponentes negativos.",
        r"Al multiplicar potencias de \textbf{igual exponente}, se multiplican las bases y se conserva el exponente: "
        r"$a^n\cdot b^n=(a\cdot b)^n$.",
        r"Si no hay igual base ni igual exponente, primero se intenta escribir las bases como potencias de un mismo número.",
    ],
    definiciones=[dict(titulo="Multiplicación", contenido=r"a^m\cdot a^n=a^{m+n}\qquad a^n\cdot b^n=(a\cdot b)^n")],
    pasos=[
        r"Revisa si las potencias tienen igual base o igual exponente.",
        r"Aplica la propiedad correspondiente.",
        r"Calcula o simplifica el resultado.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $\left(\dfrac{2}{3}\right)^5\cdot\left(\dfrac{2}{3}\right)^{-3}$.",
             pasos=[r"Igual base: $5+(-3)=2$.", r"$\left(\dfrac23\right)^2=\dfrac49$."],
             resultado=r"$\ro{\dfrac{4}{9}}$"),
        dict(enunciado=r"Calcula $(0{,}5)^3\cdot2^3$.",
             pasos=[r"Igual exponente: $(0{,}5\cdot2)^3$.", r"$1^3=1$."],
             resultado=r"$\ro{1}$"),
        dict(enunciado=r"Calcula $5^{-2}\cdot5^{-1}\cdot5^4$.",
             pasos=[r"$-2-1+4=1$.", r"$5^1=5$."],
             resultado=r"$\ro{5}$"),
    ],
    error_frecuente=r"Multiplicar los exponentes en vez de sumarlos: $2^3\cdot2^2=2^5$, no $2^6$.",
    consejo=r"Si dudas, escribe los factores: $2^3\cdot2^2$ son cinco doses multiplicados.",
)

B["1M-NUM-POT-07"] = dict(
    objetivo="Dividir potencias de igual base o de igual exponente.",
    explicacion=[
        r"Al dividir potencias de \textbf{igual base}, se conserva la base y se \textbf{restan} los exponentes (el del "
        r"dividendo menos el del divisor): $a^m:a^n=a^{m-n}$. Con exponentes negativos hay que cuidar el signo: restar un "
        r"negativo es sumar.",
        r"Al dividir potencias de \textbf{igual exponente}, se dividen las bases y se conserva el exponente: $a^n:b^n=(a:b)^n$.",
        r"Si el resultado tiene exponente negativo, se puede transformar con $a^{-n}=\dfrac{1}{a^n}$.",
    ],
    definiciones=[dict(titulo="División", contenido=r"a^m:a^n=a^{m-n}\qquad a^n:b^n=(a:b)^n")],
    pasos=[
        r"Revisa si hay igual base o igual exponente.",
        r"Resta exponentes (dividendo menos divisor) o divide las bases.",
        r"Calcula, cuidando los signos de los exponentes.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $\left(\dfrac{3}{2}\right)^{-2}:\left(\dfrac{3}{2}\right)^{-4}$.",
             pasos=[r"$-2-(-4)=-2+4=2$.", r"$\left(\dfrac32\right)^2=\dfrac94$."],
             resultado=r"$\ro{\dfrac{9}{4}}$"),
        dict(enunciado=r"Calcula $\dfrac{3^7\cdot3^{-2}}{3^3}$.",
             pasos=[r"Numerador: $3^{7+(-2)}=3^5$.", r"$3^{5-3}=3^2=9$."],
             resultado=r"$\ro{9}$"),
        dict(enunciado=r"Calcula $(1{,}5)^3:(0{,}5)^3$.",
             pasos=[r"Igual exponente: $(1{,}5:0{,}5)^3$.", r"$3^3=27$."],
             resultado=r"$\ro{27}$"),
    ],
    error_frecuente=r"Restar mal un exponente negativo: $a^{-2}:a^{-4}=a^{2}$, no $a^{-6}$.",
    consejo=r"Escribe siempre la resta completa con paréntesis: $-2-(-4)$.",
)

B["1M-NUM-POT-08"] = dict(
    objetivo="Aplicar la propiedad de potencia de una potencia.",
    explicacion=[
        r"Cuando una potencia se eleva a otro exponente, se conserva la base y se \textbf{multiplican} los exponentes: "
        r"$(a^m)^n=a^{m\cdot n}$. Por ejemplo, $(2^3)^2=2^3\cdot2^3=2^6$.",
        r"Con exponentes negativos se aplica la regla de los signos de la multiplicación: $(4^{-1})^{-2}=4^{(-1)(-2)}=4^2$.",
        r"Atención: $(2^3)^2$ no es lo mismo que $2^{3^2}$. En el segundo caso se calcula primero $3^2=9$ y el resultado es "
        r"$2^9$.",
    ],
    definiciones=[dict(titulo="Potencia de una potencia", contenido=r"\left(a^m\right)^n=a^{m\cdot n}")],
    pasos=[
        r"Multiplica los exponentes con su signo.",
        r"Si el exponente resultante es negativo, invierte la base.",
        r"Calcula.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $(4^{-1})^{-2}$.",
             pasos=[r"$(-1)\cdot(-2)=2$.", r"$4^2=16$."],
             resultado=r"$\ro{16}$"),
        dict(enunciado=r"Calcula $\left[\left(-\dfrac{1}{2}\right)^{2}\right]^{-3}$.",
             pasos=[r"$2\cdot(-3)=-6$: $\left(-\dfrac12\right)^{-6}$.", r"Se invierte: $(-2)^6=64$ (exponente par)."],
             resultado=r"$\ro{64}$"),
        dict(enunciado=r"Compara $(2^3)^2$ con $2^{3^2}$.",
             pasos=[r"$(2^3)^2=2^6=64$.", r"$2^{3^2}=2^9=512$."],
             resultado=r"\ro{$64\neq512$}: no son iguales"),
    ],
    error_frecuente=r"Sumar los exponentes en una potencia de potencia: $(2^3)^2=2^6$, no $2^5$.",
    consejo=r"Paréntesis con exponente afuera $\to$ multiplica. Misma base multiplicada $\to$ suma.",
)

B["1M-NUM-POT-09"] = dict(
    objetivo="Reducir expresiones combinando las propiedades de las potencias.",
    explicacion=[
        r"Para reducir una expresión con potencias de bases distintas, primero se intenta escribir todas las bases como "
        r"potencias de un \textbf{mismo número primo}. Por ejemplo, $4=2^2$, $8=2^3$, $9=3^2$ y $27=3^3$.",
        r"Luego se aplican las propiedades: potencia de potencia para «abrir» los paréntesis, suma de exponentes en las "
        r"multiplicaciones y resta en las divisiones.",
        r"Si en la expresión hay sumas o restas de potencias, cada potencia se calcula por separado: no existe una regla "
        r"para $a^m+a^n$.",
    ],
    pasos=[
        r"Escribe cada base como potencia de un número primo.",
        r"Aplica potencia de potencia.",
        r"Suma y resta exponentes; calcula el resultado final.",
    ],
    ejemplos=[
        dict(enunciado=r"Reduce $\dfrac{4^3\cdot8^{-1}}{2^2}$.",
             pasos=[r"$4^3=(2^2)^3=2^6$ y $8^{-1}=(2^3)^{-1}=2^{-3}$.", r"$\dfrac{2^6\cdot2^{-3}}{2^2}=2^{6-3-2}=2^1$."],
             resultado=r"$\ro{2}$"),
        dict(enunciado=r"Reduce $\dfrac{9^2\cdot27^{-1}}{3^{-2}}$.",
             pasos=[r"$9^2=3^4$ y $27^{-1}=3^{-3}$.", r"$\dfrac{3^{4-3}}{3^{-2}}=3^{1-(-2)}=3^3$."],
             resultado=r"$\ro{27}$"),
        dict(enunciado=r"Calcula $\left(\dfrac{1}{2}\right)^{-2}+2^{-1}$.",
             pasos=[r"Son sumas: cada potencia se calcula aparte.", r"$\left(\dfrac12\right)^{-2}=4$ y $2^{-1}=\dfrac12$.",
                    r"$4+\dfrac12=\dfrac92$."],
             resultado=r"$\ro{\dfrac{9}{2}}$"),
    ],
    error_frecuente=r"Sumar exponentes en una suma de potencias: $2^3+2^2\neq2^5$ ($12\neq32$).",
    consejo=r"Aprende de memoria las potencias de $2$ hasta $2^{10}$ y las de $3$ hasta $3^5$.",
)

B["1M-NUM-POT-10"] = dict(
    objetivo="Escribir números muy grandes y muy pequeños en notación científica.",
    explicacion=[
        r"La \textbf{notación científica} escribe un número como $a\cdot10^n$, donde $1\le a<10$ y $n$ es un número entero. "
        r"Sirve para escribir y comparar cantidades muy grandes (distancias astronómicas) o muy pequeñas (tamaño de células).",
        r"Para números grandes, la coma se mueve hacia la izquierda y $n$ es positivo. Para números entre $0$ y $1$, la coma "
        r"se mueve hacia la derecha y $n$ es negativo. En ambos casos, $|n|$ es la cantidad de lugares que se movió la coma.",
        r"Para pasar de notación científica a decimal, se hace el camino inverso.",
    ],
    definiciones=[dict(titulo="Notación científica", contenido=r"a\cdot10^{n},\quad 1\le a<10,\quad n\in\mathbb{Z}")],
    pasos=[
        r"Mueve la coma hasta que quede una sola cifra distinta de cero a su izquierda.",
        r"Cuenta los lugares que se movió: ese es $|n|$.",
        r"El exponente es negativo si el número original era menor que $1$.",
    ],
    ejemplos=[
        dict(enunciado=r"El diámetro de un glóbulo rojo es $0{,}000007$ m. Escríbelo en notación científica.",
             pasos=[r"La coma se mueve $6$ lugares a la derecha hasta $7$.", r"El número es menor que $1$: exponente negativo."],
             resultado=r"$\ro{7\cdot10^{-6}}$ m"),
        dict(enunciado=r"Escribe $0{,}000402$ en notación científica.",
             pasos=[r"La coma se mueve $4$ lugares hasta $4{,}02$."],
             resultado=r"$\ro{4{,}02\cdot10^{-4}}$"),
        dict(enunciado=r"Escribe $3{,}1\cdot10^{-3}$ como número decimal y $150{.}000{.}000$ km en notación científica.",
             pasos=[r"Exponente $-3$: la coma va $3$ lugares a la izquierda: $0{,}0031$.",
                    r"$150{.}000{.}000$: la coma se mueve $8$ lugares a la izquierda: $1{,}5\cdot10^8$."],
             resultado=r"$\ro{0{,}0031}$ y $\ro{1{,}5\cdot10^{8}}$ km"),
    ],
    error_frecuente=r"Dejar $a$ fuera del intervalo: $40{,}2\cdot10^{-5}$ no está en notación científica; se escribe "
                    r"$4{,}02\cdot10^{-4}$.",
    consejo=r"Número pequeño, exponente negativo; número grande, exponente positivo.",
)

B["1M-NUM-POT-11"] = dict(
    objetivo="Multiplicar y dividir números en notación científica.",
    explicacion=[
        r"Para multiplicar o dividir números en notación científica, se operan por separado los números $a$ y $b$, y las "
        r"potencias de $10$ (con las propiedades de igual base: se suman o restan los exponentes).",
        r"Si el número resultante no queda entre $1$ y $10$, se ajusta: por ejemplo, $12\cdot10^3=1{,}2\cdot10^4$ (la coma se "
        r"movió un lugar a la izquierda, así que el exponente sube en $1$), y $0{,}3\cdot10^{-5}=3\cdot10^{-6}$.",
    ],
    definiciones=[dict(titulo="Operaciones",
                       contenido=r"(a\cdot10^m)(b\cdot10^n)=(a\cdot b)\cdot10^{m+n}\qquad\dfrac{a\cdot10^m}{b\cdot10^n}=\dfrac{a}{b}\cdot10^{m-n}")],
    pasos=[
        r"Opera los números $a$ y $b$.",
        r"Opera las potencias de $10$.",
        r"Ajusta el resultado para que quede en notación científica.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $(3\cdot10^{5})\cdot(4\cdot10^{-2})$.",
             pasos=[r"$3\cdot4=12$ y $10^{5+(-2)}=10^3$.", r"$12\cdot10^3=1{,}2\cdot10^4$."],
             resultado=r"$\ro{1{,}2\cdot10^4}$"),
        dict(enunciado=r"Calcula $\dfrac{8\cdot10^{4}}{2\cdot10^{-2}}$.",
             pasos=[r"$8:2=4$ y $10^{4-(-2)}=10^6$."],
             resultado=r"$\ro{4\cdot10^{6}}$"),
        dict(enunciado=r"Calcula $\dfrac{1{,}5\cdot10^{-3}}{5\cdot10^{2}}$.",
             pasos=[r"$1{,}5:5=0{,}3$ y $10^{-3-2}=10^{-5}$.", r"$0{,}3\cdot10^{-5}=3\cdot10^{-6}$."],
             resultado=r"$\ro{3\cdot10^{-6}}$"),
    ],
    error_frecuente=r"Ajustar el exponente en el sentido equivocado: al pasar de $12$ a $1{,}2$ el número se divide por "
                    r"$10$, así que la potencia debe multiplicarse por $10$.",
    consejo=r"Si $a$ se achica, el exponente crece; si $a$ crece, el exponente baja.",
)

B["1M-NUM-POT-12"] = dict(
    objetivo="Modelar situaciones de crecimiento y decrecimiento con potencias.",
    explicacion=[
        r"Si una cantidad inicial $C$ se multiplica por un mismo factor $k$ en cada período (hora, día, año), después de $n$ "
        r"períodos vale $C\cdot k^n$.",
        r"Si $k>1$ la cantidad \textbf{crece} (por ejemplo, se duplica: $k=2$). Si $0<k<1$ la cantidad \textbf{decrece} "
        r"(por ejemplo, se reduce a la mitad: $k=\dfrac12$).",
        r"Un exponente negativo permite «retroceder» en el tiempo: $C\cdot k^{-2}$ es la cantidad que había dos períodos antes.",
    ],
    definiciones=[dict(titulo="Modelo", contenido=r"N=C\cdot k^{n}")],
    pasos=[
        r"Identifica la cantidad inicial $C$ y el factor $k$.",
        r"Cuenta cuántos períodos $n$ pasan (negativo si se retrocede).",
        r"Calcula $C\cdot k^n$ y responde con unidades.",
    ],
    ejemplos=[
        dict(enunciado=r"Un cultivo de $200$ bacterias se duplica cada hora. ¿Cuántas hay a las $4$ horas?",
             pasos=[r"$C=200$, $k=2$, $n=4$.", r"$200\cdot2^4=200\cdot16=3{.}200$."],
             resultado=r"\ro{$3{.}200$ bacterias}"),
        dict(enunciado=r"Una sustancia de $96$ g pierde la mitad de su masa cada día. ¿Cuánto queda a los $3$ días?",
             pasos=[r"$k=\dfrac12$, $n=3$.", r"$96\cdot\dfrac18=12$."],
             resultado=r"\ro{$12$ g}"),
        dict(enunciado=r"Hoy hay $3{.}200$ bacterias que se duplican cada hora. ¿Cuántas había hace $2$ horas?",
             pasos=[r"Se retrocede: $n=-2$.", r"$3{.}200\cdot2^{-2}=\dfrac{3{.}200}{4}=800$."],
             resultado=r"\ro{$800$ bacterias}"),
    ],
    error_frecuente=r"Multiplicar $C\cdot k\cdot n$ en lugar de $C\cdot k^n$: el factor se aplica una vez por cada período.",
    consejo=r"Comprueba con los primeros períodos: $200\to400\to800\to1{.}600\to3{.}200$.",
)

B["1M-NUM-POT-13"] = dict(
    objetivo="Resolver problemas que involucran potencias.",
    explicacion=[
        r"Para resolver un problema con potencias, aplica los cuatro pasos: \textbf{1)} identificar qué se pregunta, "
        r"\textbf{2)} reconocer los datos útiles, \textbf{3)} plantear una estrategia y llevarla a cabo, \textbf{4)} "
        r"comprobar la solución.",
        r"Una señal de que hay una potencia es una cantidad que se multiplica \textbf{repetidamente} por el mismo número: "
        r"«se duplica», «se reduce a la mitad», «se triplica cada…».",
    ],
    pasos=[
        r"Identifica la cantidad inicial y el factor que se repite.",
        r"Cuenta cuántas veces se repite.",
        r"Calcula con la potencia y comprueba con los primeros períodos.",
    ],
    ejemplos=[
        dict(enunciado=r"Un medicamento pierde la mitad de su efecto cada $6$ horas. Si una dosis tiene $800$ mg activos, "
                       r"¿cuántos mg quedan activos después de $24$ horas?",
             pasos=[r"$24$ horas son $4$ períodos de $6$ horas.", r"$800\cdot\left(\dfrac12\right)^4=\dfrac{800}{16}=50$.",
                    r"Comprobación: $800\to400\to200\to100\to50$ \checkmark"],
             resultado=r"quedan \ro{$50$ mg}"),
        dict(enunciado=r"Una hoja de $0{,}1$ mm de grosor se dobla por la mitad $5$ veces seguidas. ¿Qué grosor tiene el papel doblado?",
             pasos=[r"Cada doblez duplica el grosor.", r"$0{,}1\cdot2^5=0{,}1\cdot32=3{,}2$."],
             resultado=r"\ro{$3{,}2$ mm}"),
        dict(enunciado=r"Un rumor lo conoce $1$ persona; cada hora, cada persona que lo sabe se lo cuenta a otras $2$ que no "
                       r"lo sabían. ¿Cuántas personas lo saben al cabo de $5$ horas?",
             pasos=[r"Cada hora, la cantidad se triplica (cada persona más dos nuevas).", r"$1\cdot3^5=243$."],
             resultado=r"\ro{$243$ personas}"),
    ],
    error_frecuente=r"Usar como exponente el tiempo total (24) en vez de la cantidad de períodos (4).",
    consejo=r"Haz una pequeña tabla con los primeros valores para confirmar el patrón.",
)
