"""Teoría ampliada 2M-NUM-POT (Potencias de exponente racional)."""

CONTENIDO = "2M-NUM-POT"
CARPETA = "contenido/numeros/2M/potencias_racionales"

B = {}

B["2M-NUM-POT-01"] = dict(
    objetivo="Calcular raíces enésimas y reconocer cuándo existen en los reales.",
    explicacion=[
        r"La \textbf{raíz enésima} de $a$ es el número $b$ que elevado a $n$ da $a$: $\sqrt[n]a=b$ si y solo si $b^n=a$.",
        r"Con índice \textbf{par}, el radicando debe ser mayor o igual que cero, porque toda potencia par de un número real es "
        r"no negativa. Con índice \textbf{impar}, el radicando puede ser negativo y la raíz conserva el signo.",
        r"Estas raíces son la base para definir potencias con exponente fraccionario.",
    ],
    definiciones=[dict(titulo="Raíz enésima", contenido=r"\sqrt[n]{a}=b\quad\Longleftrightarrow\quad b^n=a")],
    pasos=[
        r"Revisa el índice y el signo del radicando.",
        r"Busca el número que elevado al índice da el radicando.",
        r"Comprueba elevando.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $\sqrt[4]{81}$.",
             pasos=[r"$3^4=81$."],
             resultado=r"$\ro{3}$"),
        dict(enunciado=r"Calcula $\sqrt[3]{-125}$.",
             pasos=[r"Índice impar: el resultado es negativo.", r"$(-5)^3=-125$."],
             resultado=r"$\ro{-5}$"),
        dict(enunciado=r"¿Existe $\sqrt[4]{-16}$ en los reales?",
             pasos=[r"Ninguna cuarta potencia real es negativa."],
             resultado=r"\ro{no existe} en $\mathbb{R}$"),
    ],
    error_frecuente=r"Responder $\sqrt[4]{-16}=-2$: $(-2)^4=16$, no $-16$.",
    consejo=r"Índice par: «solo radicandos positivos o cero».",
)

B["2M-NUM-POT-02"] = dict(
    objetivo=r"Interpretar la potencia de exponente $\dfrac{1}{n}$ como una raíz.",
    explicacion=[
        r"Se quiere que las propiedades de las potencias sigan valiendo con exponentes fraccionarios. Si $a^{\frac1n}$ "
        r"existe, al elevarlo a $n$ debe dar $\left(a^{\frac1n}\right)^n=a^{\frac nn}=a^1=a$.",
        r"Es decir, $a^{\frac1n}$ es el número que elevado a $n$ da $a$: la \textbf{raíz enésima}. Por eso se define "
        r"$a^{\frac1n}=\sqrt[n]a$.",
        r"Así, $25^{\frac12}=\sqrt{25}=5$ y $27^{\frac13}=\sqrt[3]{27}=3$.",
    ],
    definiciones=[dict(titulo="Exponente unitario", contenido=r"a^{\frac{1}{n}}=\sqrt[n]{a}\qquad\text{porque}\qquad\left(a^{\frac{1}{n}}\right)^n=a^{\frac{n}{n}}=a")],
    pasos=[
        r"Escribe la potencia como raíz: el denominador es el índice.",
        r"Calcula la raíz.",
        r"Si la base es fracción, calcula la raíz del numerador y del denominador.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $25^{\frac{1}{2}}$.",
             pasos=[r"$25^{\frac12}=\sqrt{25}$."],
             resultado=r"$\ro{5}$"),
        dict(enunciado=r"Calcula $27^{\frac{1}{3}}$.",
             pasos=[r"$\sqrt[3]{27}$; $3^3=27$."],
             resultado=r"$\ro{3}$"),
        dict(enunciado=r"Calcula $\left(\dfrac{16}{81}\right)^{\frac{1}{4}}$.",
             pasos=[r"$\dfrac{\sqrt[4]{16}}{\sqrt[4]{81}}=\dfrac{2}{3}$."],
             resultado=r"$\ro{\dfrac{2}{3}}$"),
    ],
    error_frecuente=r"Confundir $25^{\frac12}$ con $\dfrac{25}{2}$: el exponente fraccionario no divide la base.",
    consejo=r"Exponente $\dfrac12$ $\to$ raíz cuadrada; $\dfrac13$ $\to$ raíz cúbica.",
)

B["2M-NUM-POT-03"] = dict(
    objetivo=r"Calcular potencias de exponente racional $\dfrac{m}{n}$.",
    explicacion=[
        r"Una potencia de exponente $\dfrac mn$ combina una raíz y una potencia: el \textbf{denominador} $n$ es el índice de "
        r"la raíz y el \textbf{numerador} $m$ es el exponente.",
        r"Se puede calcular en cualquier orden, $\left(\sqrt[n]a\right)^m$ o $\sqrt[n]{a^m}$, pero conviene sacar primero la "
        r"raíz: los números quedan más pequeños. Por ejemplo, $16^{\frac34}=\left(\sqrt[4]{16}\right)^3=2^3=8$.",
    ],
    definiciones=[dict(titulo="Exponente racional", contenido=r"a^{\frac{m}{n}}=\left(\sqrt[n]{a}\right)^m=\sqrt[n]{a^m}")],
    pasos=[
        r"Calcula la raíz indicada por el denominador.",
        r"Eleva el resultado al numerador.",
        r"Con decimales, transfórmalos a fracción si ayuda.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $16^{\frac{3}{4}}$.",
             pasos=[r"$\sqrt[4]{16}=2$.", r"$2^3=8$."],
             resultado=r"$\ro{8}$"),
        dict(enunciado=r"Calcula $\left(\dfrac{4}{9}\right)^{\frac{3}{2}}$.",
             pasos=[r"$\sqrt{\dfrac49}=\dfrac23$.", r"$\left(\dfrac23\right)^3=\dfrac{8}{27}$."],
             resultado=r"$\ro{\dfrac{8}{27}}$"),
        dict(enunciado=r"Calcula $(0{,}001)^{\frac{2}{3}}$.",
             pasos=[r"$\sqrt[3]{0{,}001}=0{,}1$.", r"$(0{,}1)^2=0{,}01$."],
             resultado=r"$\ro{0{,}01}$"),
    ],
    error_frecuente=r"Invertir los papeles: en $16^{\frac34}$ el índice es $4$ y el exponente es $3$, no al revés.",
    consejo=r"El denominador «está abajo», como la raíz que se saca primero.",
)

B["2M-NUM-POT-04"] = dict(
    objetivo="Calcular potencias de exponente racional negativo.",
    explicacion=[
        r"Igual que con los enteros, el signo negativo del exponente indica el \textbf{inverso multiplicativo}: "
        r"$a^{-\frac mn}=\dfrac{1}{a^{\frac mn}}$. Si la base es fracción, se invierte la fracción y el exponente pasa a ser "
        r"positivo.",
        r"El exponente negativo \textbf{no} hace negativo el resultado: $16^{-\frac12}=\dfrac14$.",
    ],
    definiciones=[dict(titulo="Exponente racional negativo", contenido=r"a^{-\frac{m}{n}}=\dfrac{1}{a^{\frac{m}{n}}}=\left(\dfrac{1}{a}\right)^{\frac{m}{n}}")],
    pasos=[
        r"Invierte la base y cambia el signo del exponente.",
        r"Calcula la raíz (denominador).",
        r"Eleva al numerador.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $27^{-\frac{2}{3}}$.",
             pasos=[r"$\dfrac{1}{27^{\frac23}}$.", r"$\sqrt[3]{27}=3$ y $3^2=9$."],
             resultado=r"$\ro{\dfrac{1}{9}}$"),
        dict(enunciado=r"Calcula $\left(\dfrac{8}{27}\right)^{-\frac{1}{3}}$.",
             pasos=[r"Se invierte: $\left(\dfrac{27}{8}\right)^{\frac13}$.", r"$\dfrac{\sqrt[3]{27}}{\sqrt[3]{8}}=\dfrac32$."],
             resultado=r"$\ro{\dfrac{3}{2}}$"),
        dict(enunciado=r"Calcula $16^{-\frac{1}{2}}$.",
             pasos=[r"$\dfrac{1}{\sqrt{16}}=\dfrac14$."],
             resultado=r"$\ro{0{,}25}$"),
    ],
    error_frecuente=r"Escribir $16^{-\frac12}=-4$: el signo del exponente invierte la base, no el signo del resultado.",
    consejo=r"Primero «da vuelta» la base; después trabaja con exponente positivo.",
)

B["2M-NUM-POT-05"] = dict(
    objetivo="Escribir raíces como potencias de exponente racional.",
    explicacion=[
        r"Toda raíz enésima se puede escribir como potencia de exponente racional: el exponente del radicando va al "
        r"numerador y el índice al denominador, $\sqrt[n]{a^m}=a^{\frac mn}$.",
        r"Si la raíz está en un denominador, el exponente queda negativo: $\dfrac{1}{\sqrt7}=7^{-\frac12}$.",
        r"Escribir raíces como potencias permite operarlas con las propiedades de las potencias.",
    ],
    definiciones=[dict(titulo="Raíz como potencia", contenido=r"\sqrt[n]{a^m}=a^{\frac{m}{n}}\qquad\dfrac{1}{\sqrt[n]{a^m}}=a^{-\frac{m}{n}}")],
    pasos=[
        r"Identifica el índice y el exponente del radicando.",
        r"Escribe la base con exponente $\dfrac{\text{exponente}}{\text{índice}}$.",
        r"Si está en el denominador, cambia el signo del exponente.",
    ],
    ejemplos=[
        dict(enunciado=r"Escribe $\sqrt[5]{x^3}$ como potencia.",
             pasos=[r"Exponente $3$, índice $5$."],
             resultado=r"$\ro{x^{\frac{3}{5}}}$"),
        dict(enunciado=r"Escribe $\dfrac{1}{\sqrt{7}}$ como potencia.",
             pasos=[r"$\sqrt7=7^{\frac12}$; en el denominador, exponente negativo."],
             resultado=r"$\ro{7^{-\frac{1}{2}}}$"),
        dict(enunciado=r"Escribe $\sqrt[3]{2^6}$ como potencia y calcula.",
             pasos=[r"$2^{\frac63}=2^2$."],
             resultado=r"$\ro{2^2}=4$"),
    ],
    error_frecuente=r"Poner el índice en el numerador: $\sqrt[5]{x^3}\neq x^{\frac53}$.",
    consejo=r"La raíz «está afuera», como el denominador.",
)

B["2M-NUM-POT-06"] = dict(
    objetivo="Escribir potencias de exponente racional como raíces.",
    explicacion=[
        r"Una potencia de exponente racional se escribe como raíz: el denominador del exponente es el índice y el numerador "
        r"es el exponente del radicando, $a^{\frac mn}=\sqrt[n]{a^m}$.",
        r"Antes de transformar conviene \textbf{simplificar} la fracción del exponente: $5^{\frac46}=5^{\frac23}$. Si el "
        r"exponente es negativo, la raíz queda en el denominador.",
    ],
    definiciones=[dict(titulo="Potencia como raíz", contenido=r"a^{\frac{m}{n}}=\sqrt[n]{a^m}\qquad a^{-\frac{m}{n}}=\dfrac{1}{\sqrt[n]{a^m}}")],
    pasos=[
        r"Simplifica la fracción del exponente.",
        r"El denominador es el índice; el numerador, el exponente del radicando.",
        r"Si el exponente es negativo, escribe la raíz en el denominador.",
    ],
    ejemplos=[
        dict(enunciado=r"Escribe $7^{\frac{2}{3}}$ como raíz.",
             pasos=[r"Índice $3$, exponente $2$."],
             resultado=r"$\ro{\sqrt[3]{7^2}}=\sqrt[3]{49}$"),
        dict(enunciado=r"Escribe $5^{\frac{4}{6}}$ como raíz.",
             pasos=[r"Se simplifica: $\dfrac46=\dfrac23$.", r"$\sqrt[3]{5^2}$."],
             resultado=r"$\ro{\sqrt[3]{25}}$"),
        dict(enunciado=r"Escribe $x^{-\frac{1}{2}}$ como raíz.",
             pasos=[r"Exponente negativo: va al denominador.", r"$x^{\frac12}=\sqrt x$."],
             resultado=r"$\ro{\dfrac{1}{\sqrt{x}}}$"),
    ],
    error_frecuente=r"No simplificar el exponente y trabajar con índices innecesariamente grandes.",
    consejo=r"Comprueba volviendo a escribir la raíz como potencia.",
)

B["2M-NUM-POT-07"] = dict(
    objetivo="Aplicar las propiedades de las potencias con exponentes racionales.",
    explicacion=[
        r"Las propiedades de las potencias se mantienen con exponentes racionales: al multiplicar potencias de igual base se "
        r"\textbf{suman} los exponentes y al dividir se \textbf{restan}.",
        r"La diferencia es que ahora se operan fracciones: hay que igualar denominadores para sumar o restar exponentes.",
        r"Esta propiedad permite multiplicar raíces de distinto índice: $\sqrt2\cdot\sqrt[3]2=2^{\frac12+\frac13}=2^{\frac56}$.",
    ],
    definiciones=[dict(titulo="Propiedades", contenido=r"a^{\frac{m}{n}}\cdot a^{\frac{p}{q}}=a^{\frac{m}{n}+\frac{p}{q}}\qquad a^{\frac{m}{n}}:a^{\frac{p}{q}}=a^{\frac{m}{n}-\frac{p}{q}}")],
    pasos=[
        r"Escribe todo como potencias de la misma base.",
        r"Suma o resta los exponentes como fracciones.",
        r"Simplifica y calcula.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $2^{\frac{1}{2}}\cdot2^{\frac{3}{2}}$.",
             pasos=[r"$\dfrac12+\dfrac32=2$.", r"$2^2=4$."],
             resultado=r"$\ro{4}$"),
        dict(enunciado=r"Escribe $\sqrt{2}\cdot\sqrt[3]{2}$ como una potencia.",
             pasos=[r"$2^{\frac12}\cdot2^{\frac13}$.", r"$\dfrac36+\dfrac26=\dfrac56$."],
             resultado=r"$\ro{2^{\frac{5}{6}}}=\sqrt[6]{32}$"),
        dict(enunciado=r"Calcula $\dfrac{10^{\frac{3}{4}}\cdot10^{\frac{1}{2}}}{10^{\frac{1}{4}}}$.",
             pasos=[r"$\dfrac34+\dfrac24-\dfrac14=\dfrac44=1$."],
             resultado=r"$\ro{10}$"),
    ],
    error_frecuente=r"Sumar fracciones sumando numeradores y denominadores: $\dfrac12+\dfrac13\neq\dfrac25$.",
    consejo=r"Escribe los exponentes con denominador común antes de operar.",
)

B["2M-NUM-POT-08"] = dict(
    objetivo="Calcular potencias de potencias y raíces de raíces con exponentes racionales.",
    explicacion=[
        r"Al elevar una potencia de exponente racional a otro exponente, se \textbf{multiplican} los exponentes: "
        r"$\left(a^{\frac mn}\right)^{\frac pq}=a^{\frac{mp}{nq}}$.",
        r"Una raíz de una raíz es una raíz cuyo índice es el producto de los índices; en potencias, $\sqrt[m]{\sqrt[n]a}=a^{\frac{1}{mn}}$.",
        r"Si dentro de la raíz hay un producto con raíces, primero se escribe todo como potencia de la misma base.",
    ],
    definiciones=[dict(titulo="Potencia de potencia", contenido=r"\left(a^{\frac{m}{n}}\right)^{\frac{p}{q}}=a^{\frac{m\cdot p}{n\cdot q}}\qquad\sqrt[m]{\sqrt[n]{a}}=\sqrt[m\cdot n]{a}=a^{\frac{1}{mn}}")],
    pasos=[
        r"Escribe raíces como potencias.",
        r"Multiplica los exponentes.",
        r"Simplifica y calcula.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $\left(9^{\frac{3}{4}}\right)^{\frac{2}{3}}$.",
             pasos=[r"$\dfrac34\cdot\dfrac23=\dfrac12$.", r"$9^{\frac12}=3$."],
             resultado=r"$\ro{3}$"),
        dict(enunciado=r"Calcula $\sqrt{\sqrt{256}}$.",
             pasos=[r"$\sqrt[4]{256}$; $4^4=256$."],
             resultado=r"$\ro{4}$"),
        dict(enunciado=r"Escribe $\sqrt{2\sqrt{2}}$ como potencia de $2$.",
             pasos=[r"$2\sqrt2=2^1\cdot2^{\frac12}=2^{\frac32}$.", r"$\left(2^{\frac32}\right)^{\frac12}=2^{\frac34}$."],
             resultado=r"$\ro{2^{\frac{3}{4}}}$"),
    ],
    error_frecuente=r"Sumar los exponentes en una potencia de potencia.",
    consejo=r"Paréntesis con exponente afuera: multiplica. Misma base multiplicada: suma.",
)

B["2M-NUM-POT-09"] = dict(
    objetivo="Comparar y ordenar potencias de exponente racional.",
    explicacion=[
        r"Para comparar potencias de exponente racional hay varias estrategias: calcularlas si son exactas, aproximarlas, o "
        r"llevarlas a la misma base o al mismo índice.",
        r"Una estrategia útil es elevar ambas a un número que elimine los denominadores de los exponentes: si dos números "
        r"positivos se elevan al mismo exponente positivo, el orden se mantiene.",
        r"Ubicarlas en la recta numérica ayuda a visualizar el orden.",
    ],
    pasos=[
        r"Calcula las que sean exactas.",
        r"Para las demás, eleva ambas al m.c.m. de los denominadores o aproxima.",
        r"Compara y ordena.",
    ],
    ejemplos=[
        dict(enunciado=r"Compara $8^{\frac{1}{3}}$ y $2^{\frac{1}{2}}$.",
             pasos=[r"$8^{\frac13}=2$.", r"$2^{\frac12}\approx1{,}41$."],
             resultado=r"$\ro{2^{\frac{1}{2}}<8^{\frac{1}{3}}}$"),
        dict(enunciado=r"Compara $4^{\frac{1}{3}}$ y $2^{\frac{1}{2}}$.",
             pasos=[r"Se elevan ambos a $6$: $\left(4^{\frac13}\right)^6=4^2=16$ y $\left(2^{\frac12}\right)^6=2^3=8$.", r"$16>8$."],
             resultado=r"$\ro{4^{\frac{1}{3}}>2^{\frac{1}{2}}}$"),
        dict(enunciado=r"Ubica $27^{\frac{1}{3}}$ respecto de $8^{\frac{1}{2}}$ y $16^{\frac{1}{2}}$.",
             pasos=[r"$27^{\frac13}=3$; $8^{\frac12}\approx2{,}83$; $16^{\frac12}=4$."],
             resultado=r"$\ro{8^{\frac{1}{2}}<27^{\frac{1}{3}}<16^{\frac{1}{2}}}$"),
    ],
    error_frecuente=r"Comparar solo las bases o solo los exponentes: $4^{\frac13}$ y $2^{\frac12}$ tienen ambos distintos.",
    consejo=r"Elevar a un número que elimine los denominadores convierte el problema en enteros.",
)

B["2M-NUM-POT-10"] = dict(
    objetivo=r"Resolver ecuaciones del tipo $x^{\frac{m}{n}}=c$.",
    explicacion=[
        r"Para despejar $x$ en $x^{\frac mn}=c$ (con $x>0$), se elevan ambos lados al \textbf{exponente inverso} "
        r"$\dfrac nm$, porque $\left(x^{\frac mn}\right)^{\frac nm}=x^1=x$.",
        r"Así, $x=c^{\frac nm}$. Si el exponente es negativo, el inverso también lo es.",
        r"Conviene comprobar reemplazando la solución en la ecuación original.",
    ],
    definiciones=[dict(titulo="Despeje", contenido=r"x^{\frac{m}{n}}=c\quad\Longrightarrow\quad x=c^{\frac{n}{m}}")],
    pasos=[
        r"Identifica el exponente de $x$.",
        r"Eleva ambos lados a su inverso.",
        r"Calcula y comprueba.",
    ],
    ejemplos=[
        dict(enunciado=r"Resuelve $x^{\frac{1}{3}}=5$.",
             pasos=[r"Se eleva a $3$: $x=5^3$."],
             resultado=r"$x=\ro{125}$"),
        dict(enunciado=r"Resuelve $x^{\frac{2}{3}}=9$.",
             pasos=[r"Se eleva a $\dfrac32$: $x=9^{\frac32}=\left(\sqrt9\right)^3=27$.", r"Comprobación: $27^{\frac23}=3^2=9$ \checkmark"],
             resultado=r"$x=\ro{27}$"),
        dict(enunciado=r"Resuelve $x^{-\frac{1}{2}}=\dfrac{1}{4}$.",
             pasos=[r"Se eleva a $-2$: $x=\left(\dfrac14\right)^{-2}=4^2$."],
             resultado=r"$x=\ro{16}$"),
    ],
    error_frecuente=r"Elevar al mismo exponente en vez de a su inverso.",
    consejo=r"El exponente inverso «deshace» la potencia, como la división deshace la multiplicación.",
)

B["2M-NUM-POT-11"] = dict(
    objetivo="Resolver problemas con potencias de exponente racional.",
    explicacion=[
        r"Aplica los cuatro pasos: \textbf{1)} identificar qué se pregunta, \textbf{2)} reconocer los datos útiles, "
        r"\textbf{3)} plantear una estrategia y llevarla a cabo, \textbf{4)} comprobar la solución.",
        r"Las potencias de exponente racional aparecen al despejar medidas: el lado de un cuadrado es $A^{\frac12}$ y la "
        r"arista de un cubo es $V^{\frac13}$.",
    ],
    pasos=[
        r"Escribe la fórmula con el exponente racional.",
        r"Reemplaza el dato y calcula.",
        r"Comprueba con la fórmula original.",
    ],
    ejemplos=[
        dict(enunciado=r"El lado de un cuadrado de área $A$ cm$^2$ mide $A^{\frac{1}{2}}$ cm. Si el área es $\dfrac{49}{4}$ cm$^2$, ¿cuánto mide el lado?",
             pasos=[r"$\left(\dfrac{49}{4}\right)^{\frac12}=\dfrac72$.", r"Comprobación: $\left(\dfrac72\right)^2=\dfrac{49}{4}$ \checkmark"],
             resultado=r"\ro{$\dfrac72=3{,}5$ cm}"),
        dict(enunciado=r"La arista de un cubo de volumen $V$ cm$^3$ mide $V^{\frac{1}{3}}$ cm. Si $V=\dfrac{27}{8}$, ¿cuánto mide la arista?",
             pasos=[r"$\left(\dfrac{27}{8}\right)^{\frac13}=\dfrac32$."],
             resultado=r"\ro{$\dfrac32=1{,}5$ cm}"),
        dict(enunciado=r"El radio de una esfera de volumen $V$ es $r=\left(\dfrac{3V}{4\pi}\right)^{\frac13}$. Si $V=36\pi$ cm$^3$, calcula $r$.",
             pasos=[r"$\dfrac{3\cdot36\pi}{4\pi}=27$.", r"$27^{\frac13}=3$."],
             resultado=r"$r=\ro{3}$ cm"),
    ],
    error_frecuente=r"Calcular $\dfrac{49}{4}\cdot\dfrac12$ en vez de $\left(\dfrac{49}{4}\right)^{\frac12}$.",
    consejo=r"Comprueba siempre elevando el resultado.",
)
