"""Teoría ampliada 2M-NUM-LOG (Logaritmos)."""

CONTENIDO = "2M-NUM-LOG"
CARPETA = "contenido/numeros/2M/logaritmos"

B = {}

B["2M-NUM-LOG-01"] = dict(
    objetivo="Relacionar potencias y logaritmos, y pasar de una forma a la otra.",
    explicacion=[
        r"El \textbf{logaritmo} responde a la pregunta «¿a qué exponente hay que elevar la base para obtener cierto número?». "
        r"Así, $\log_3 81=4$ porque $3^4=81$.",
        r"Toda igualdad con potencias se puede escribir con logaritmos y viceversa: la \textbf{base} se mantiene, el "
        r"\textbf{exponente} es el logaritmo y la \textbf{potencia} es el \textbf{argumento}.",
        r"El logaritmo es la operación inversa de la potencia respecto del exponente, así como la raíz es la inversa "
        r"respecto de la base.",
    ],
    definiciones=[dict(titulo="Definición", contenido=r"b^{c}=a\quad\Longleftrightarrow\quad\log_b a=c")],
    pasos=[
        r"Identifica base, exponente y resultado.",
        r"Escribe $\log_{\text{base}}(\text{resultado})=\text{exponente}$.",
        r"Para el camino inverso, escribe $\text{base}^{\text{logaritmo}}=\text{argumento}$.",
    ],
    ejemplos=[
        dict(enunciado=r"Escribe $3^4=81$ como logaritmo.",
             pasos=[r"Base $3$, exponente $4$, resultado $81$."],
             resultado=r"$\ro{\log_3 81=4}$"),
        dict(enunciado=r"Escribe $10^{-2}=0{,}01$ como logaritmo.",
             pasos=[r"En base $10$ no se escribe la base."],
             resultado=r"$\ro{\log 0{,}01=-2}$"),
        dict(enunciado=r"Escribe $\log_{25}5=\dfrac12$ como potencia.",
             pasos=[r"Base $25$, exponente $\dfrac12$, argumento $5$."],
             resultado=r"$\ro{25^{\frac12}=5}$"),
    ],
    error_frecuente=r"Intercambiar base y argumento: $\log_3 81=4$ no es $\log_{81}3=4$.",
    consejo=r"Lee $\log_b a$ como «el exponente de $b$ que da $a$».",
)

B["2M-NUM-LOG-02"] = dict(
    objetivo="Calcular logaritmos escribiendo el argumento como potencia de la base.",
    explicacion=[
        r"Para calcular un logaritmo se escribe el argumento como una potencia de la base; el exponente es el resultado.",
        r"El logaritmo está definido si la base es positiva y distinta de $1$, y el argumento es positivo.",
        r"Si la base es un decimal o una fracción, conviene escribirla como fracción: $0{,}5=\dfrac12$, y $8=\left(\dfrac12\right)^{-3}$.",
    ],
    definiciones=[dict(titulo="Cálculo", contenido=r"\log_b a=c\Leftrightarrow b^c=a\qquad(b>0,\ b\neq1,\ a>0)")],
    pasos=[
        r"Escribe el argumento como potencia de la base.",
        r"Lee el exponente.",
        r"Comprueba elevando.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $\log_3 81$.",
             pasos=[r"$81=3^4$."],
             resultado=r"$\ro{4}$"),
        dict(enunciado=r"Calcula $\log_5 625$.",
             pasos=[r"$625=5^4$."],
             resultado=r"$\ro{4}$"),
        dict(enunciado=r"Calcula $\log_{0{,}5}8$.",
             pasos=[r"$0{,}5=\dfrac12$ y $8=2^3=\left(\dfrac12\right)^{-3}$."],
             resultado=r"$\ro{-3}$"),
    ],
    error_frecuente=r"Dividir el argumento por la base: $\log_3 81\neq27$.",
    consejo=r"Haz una lista de potencias de $2$, $3$ y $5$ para reconocerlas rápido.",
)

B["2M-NUM-LOG-03"] = dict(
    objetivo="Calcular logaritmos cuyo argumento es una fracción o una raíz.",
    explicacion=[
        r"Si el argumento es una fracción como $\dfrac18$, se escribe como potencia de exponente negativo: $\dfrac18=2^{-3}$.",
        r"Si el argumento es una raíz, se escribe como potencia de exponente fraccionario: $\sqrt[5]9=3^{\frac25}$.",
        r"También puede ocurrir que la base sea potencia del argumento: $\log_4 2=\dfrac12$ porque $2=4^{\frac12}$.",
    ],
    definiciones=[dict(titulo="Casos", contenido=r"\log_b\dfrac{1}{b^n}=-n\qquad\log_b\sqrt[n]{b^m}=\dfrac{m}{n}")],
    pasos=[
        r"Escribe el argumento como potencia de la base, con exponente negativo o fraccionario.",
        r"Lee el exponente.",
        r"Comprueba.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $\log_2\dfrac{1}{8}$.",
             pasos=[r"$\dfrac18=2^{-3}$."],
             resultado=r"$\ro{-3}$"),
        dict(enunciado=r"Calcula $\log_4 2$ y $\log_8 4$.",
             pasos=[r"$4^{\frac12}=2$.", r"$8=2^3$ y $4=2^2=8^{\frac23}$."],
             resultado=r"$\ro{\dfrac{1}{2}}$ y $\ro{\dfrac23}$"),
        dict(enunciado=r"Calcula $\log_3\sqrt[5]{9}$.",
             pasos=[r"$\sqrt[5]9=\sqrt[5]{3^2}=3^{\frac25}$."],
             resultado=r"$\ro{\dfrac{2}{5}}$"),
    ],
    error_frecuente=r"Pensar que el logaritmo de una fracción menor que $1$ es positivo; si la base es mayor que $1$, es negativo.",
    consejo=r"Lleva base y argumento a una misma base prima.",
)

B["2M-NUM-LOG-04"] = dict(
    objetivo="Reconocer cuándo existe un logaritmo y sus valores especiales.",
    explicacion=[
        r"$\log_b a$ existe solo si la base es positiva y distinta de $1$, y el argumento es \textbf{positivo}. No existe el "
        r"logaritmo de $0$ ni de números negativos, porque ninguna potencia de base positiva da $0$ o un negativo.",
        r"Valores que conviene memorizar: $\log_b b=1$ (porque $b^1=b$), $\log_b 1=0$ (porque $b^0=1$), y "
        r"$b^{\log_b a}=a$ (la potencia y el logaritmo se cancelan).",
    ],
    definiciones=[dict(titulo="Valores especiales", contenido=r"\log_b b=1\qquad\log_b1=0\qquad b^{\log_b a}=a")],
    pasos=[
        r"Revisa la base y el argumento.",
        r"Si es un caso especial, aplícalo directamente.",
        r"Si no existe, explica por qué.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $\log_9 9$ y $\log_{13}1$.",
             pasos=[r"$9^1=9$ y $13^0=1$."],
             resultado=r"$\ro{1}$ y $\ro{0}$"),
        dict(enunciado=r"Calcula $5^{\log_5 7}$.",
             pasos=[r"$\log_5 7$ es el exponente de $5$ que da $7$."],
             resultado=r"$\ro{7}$"),
        dict(enunciado=r"¿Existen $\log_2 0$ y $\log_{-3}9$?",
             pasos=[r"Ninguna potencia de $2$ da $0$.", r"La base no puede ser negativa."],
             resultado=r"\ro{no existen} en $\mathbb{R}$"),
    ],
    error_frecuente=r"Responder $\log_{13}1=1$: el exponente que da $1$ es $0$.",
    consejo=r"El argumento debe ser positivo; la base, positiva y distinta de $1$.",
)

B["2M-NUM-LOG-05"] = dict(
    objetivo="Calcular y estimar logaritmos decimales.",
    explicacion=[
        r"El logaritmo en base $10$ se llama \textbf{logaritmo decimal} y se escribe sin base: $\log a=\log_{10}a$.",
        r"Para potencias de $10$ es directamente el exponente: $\log1{.}000{.}000=6$. Para otros números se puede "
        r"\textbf{estimar}: si $10^k<a<10^{k+1}$, el logaritmo está entre $k$ y $k+1$.",
        r"Con calculadora se obtienen valores aproximados, como $\log2\approx0{,}301$.",
    ],
    definiciones=[dict(titulo="Logaritmo decimal", contenido=r"\log10^n=n\qquad 10^k<a<10^{k+1}\Rightarrow k<\log a<k+1")],
    pasos=[
        r"Si es potencia de $10$, cuenta ceros o lugares decimales.",
        r"Si no, ubícalo entre dos potencias de $10$.",
        r"Usa calculadora si se pide más precisión.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $\log 1{.}000{.}000$ y $\log 0{,}001$.",
             pasos=[r"$10^6$ y $10^{-3}$."],
             resultado=r"$\ro{6}$ y $\ro{-3}$"),
        dict(enunciado=r"¿Entre qué enteros está $\log350$?",
             pasos=[r"$100<350<1{.}000$, o sea $10^2<350<10^3$."],
             resultado=r"$\ro{2<\log350<3}$"),
        dict(enunciado=r"Si $\log2\approx0{,}301$, ¿qué potencia de $10$ es aproximadamente $2$?",
             pasos=[r"Por definición, $10^{0{,}301}\approx2$."],
             resultado=r"$\ro{2\approx10^{0{,}301}}$"),
    ],
    error_frecuente=r"Contar mal los lugares en decimales: $0{,}001=10^{-3}$, no $10^{-2}$.",
    consejo=r"El logaritmo decimal entero indica cuántas cifras tiene el número (menos una).",
)

B["2M-NUM-LOG-06"] = dict(
    objetivo="Aplicar la propiedad del logaritmo de un producto.",
    explicacion=[
        r"El logaritmo de un producto es la \textbf{suma} de los logaritmos: $\log_b(xy)=\log_b x+\log_b y$.",
        r"La razón es que al multiplicar potencias de igual base se suman los exponentes: si $x=b^m$ e $y=b^n$, entonces "
        r"$xy=b^{m+n}$, y los logaritmos son justamente esos exponentes.",
        r"La propiedad se usa en ambos sentidos: para separar un logaritmo o para juntar una suma en uno solo.",
    ],
    definiciones=[dict(titulo="Producto", contenido=r"\log_b(x\cdot y)=\log_b x+\log_b y")],
    pasos=[
        r"Verifica que los logaritmos tengan la misma base.",
        r"Junta la suma como logaritmo del producto (o sepáralo).",
        r"Calcula.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $\log_2 4+\log_2 8$.",
             pasos=[r"$\log_2(4\cdot8)=\log_2 32$.", r"$2^5=32$."],
             resultado=r"$\ro{5}$"),
        dict(enunciado=r"Calcula $\log 50+\log 2$.",
             pasos=[r"$\log(50\cdot2)=\log100$."],
             resultado=r"$\ro{2}$"),
        dict(enunciado=r"Calcula $\log_3(9\cdot27)$ separando.",
             pasos=[r"$\log_3 9+\log_3 27=2+3$."],
             resultado=r"$\ro{5}$"),
    ],
    error_frecuente=r"Escribir $\log(x+y)=\log x+\log y$: la propiedad es para productos, no para sumas.",
    consejo=r"Producto adentro $\leftrightarrow$ suma afuera.",
)

B["2M-NUM-LOG-07"] = dict(
    objetivo="Aplicar la propiedad del logaritmo de un cociente.",
    explicacion=[
        r"El logaritmo de un cociente es la \textbf{resta} de los logaritmos: el del dividendo menos el del divisor, "
        r"$\log_b\dfrac xy=\log_b x-\log_b y$.",
        r"Viene de que al dividir potencias de igual base se restan los exponentes.",
        r"En particular, $\log_b\dfrac1y=0-\log_b y=-\log_b y$.",
    ],
    definiciones=[dict(titulo="Cociente", contenido=r"\log_b\dfrac{x}{y}=\log_b x-\log_b y")],
    pasos=[
        r"Verifica que tengan la misma base.",
        r"Junta la resta como logaritmo del cociente (o sepáralo).",
        r"Calcula.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $\log_2 80-\log_2 5$.",
             pasos=[r"$\log_2\dfrac{80}{5}=\log_2 16$."],
             resultado=r"$\ro{4}$"),
        dict(enunciado=r"Calcula $\log 5{.}000-\log 5$.",
             pasos=[r"$\log1{.}000$."],
             resultado=r"$\ro{3}$"),
        dict(enunciado=r"Calcula $\log_3\dfrac{1}{81}$.",
             pasos=[r"$\log_3 1-\log_3 81=0-4$."],
             resultado=r"$\ro{-4}$"),
    ],
    error_frecuente=r"Escribir $\dfrac{\log x}{\log y}=\log x-\log y$: el cociente debe estar dentro del logaritmo.",
    consejo=r"Cociente adentro $\leftrightarrow$ resta afuera.",
)

B["2M-NUM-LOG-08"] = dict(
    objetivo="Aplicar la propiedad del logaritmo de una potencia y de una raíz.",
    explicacion=[
        r"El exponente del argumento «baja» multiplicando al logaritmo: $\log_b x^n=n\log_b x$. Esto sale de aplicar la "
        r"propiedad del producto $n$ veces.",
        r"Una raíz se escribe como potencia de exponente fraccionario, así que $\log_b\sqrt[n]x=\dfrac1n\log_b x$.",
        r"Con esta propiedad, conociendo $\log2$ se pueden calcular los logaritmos de todas las potencias de $2$.",
    ],
    definiciones=[dict(titulo="Potencia y raíz", contenido=r"\log_b x^n=n\log_b x\qquad\log_b\sqrt[n]{x}=\dfrac{1}{n}\log_b x")],
    pasos=[
        r"Escribe el argumento como potencia.",
        r"Baja el exponente multiplicando.",
        r"Calcula.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $\log_3 9^5$.",
             pasos=[r"$5\log_3 9=5\cdot2$."],
             resultado=r"$\ro{10}$"),
        dict(enunciado=r"Calcula $\log\sqrt[3]{100}$.",
             pasos=[r"$\dfrac13\log100=\dfrac13\cdot2$."],
             resultado=r"$\ro{\dfrac{2}{3}}$"),
        dict(enunciado=r"Si $\log2\approx0{,}301$, calcula $\log 32$.",
             pasos=[r"$32=2^5$: $5\log2\approx5\cdot0{,}301$."],
             resultado=r"$\approx\ro{1{,}505}$"),
    ],
    error_frecuente=r"Confundir $\log x^2=2\log x$ con $(\log x)^2$, que es otra cosa.",
    consejo=r"El exponente que está «dentro» del logaritmo sale como factor.",
)

B["2M-NUM-LOG-09"] = dict(
    objetivo="Combinar las propiedades para desarrollar o reducir expresiones logarítmicas.",
    explicacion=[
        r"Las propiedades del producto, del cociente y de la potencia permiten \textbf{desarrollar} un logaritmo complejo en "
        r"sumas y restas de logaritmos simples, o \textbf{reducir} varias expresiones a un solo logaritmo.",
        r"Para desarrollar: primero cociente (resta), luego productos (sumas) y al final potencias (factores). Para reducir, "
        r"se hace al revés: primero los coeficientes suben como exponentes.",
        r"Conociendo $\log2$ y $\log3$ se pueden calcular los logaritmos de $4$, $6$, $8$, $9$, $12$, …",
    ],
    pasos=[
        r"Identifica productos, cocientes y potencias.",
        r"Aplica las propiedades en orden.",
        r"Calcula o simplifica.",
    ],
    ejemplos=[
        dict(enunciado=r"Desarrolla $\log\dfrac{x^2y}{z}$.",
             pasos=[r"Cociente: $\log(x^2y)-\log z$.", r"Producto: $\log x^2+\log y-\log z$.", r"Potencia: $2\log x+\log y-\log z$."],
             resultado=r"$\ro{2\log x+\log y-\log z}$"),
        dict(enunciado=r"Reduce y calcula $2\log 5+\log 4$.",
             pasos=[r"$2\log5=\log25$.", r"$\log25+\log4=\log100$."],
             resultado=r"$\ro{2}$"),
        dict(enunciado=r"Si $\log2\approx0{,}301$ y $\log3\approx0{,}477$, calcula $\log 12$.",
             pasos=[r"$12=2^2\cdot3$.", r"$2\log2+\log3\approx0{,}602+0{,}477$."],
             resultado=r"$\approx\ro{1{,}079}$"),
    ],
    error_frecuente=r"Aplicar la potencia a todo el producto: en $\log(x^2y)$ el $2$ afecta solo a $x$.",
    consejo=r"Descompón el número en factores primos antes de aplicar propiedades.",
)

B["2M-NUM-LOG-10"] = dict(
    objetivo="Aplicar el cambio de base.",
    explicacion=[
        r"Las calculadoras suelen tener solo logaritmo decimal. Para calcular un logaritmo en otra base se usa el "
        r"\textbf{cambio de base}: $\log_b a=\dfrac{\log a}{\log b}$.",
        r"La fórmula vale con cualquier base común $c$: $\log_b a=\dfrac{\log_c a}{\log_c b}$. Conviene elegir una base en la "
        r"que ambos logaritmos sean fáciles.",
    ],
    definiciones=[dict(titulo="Cambio de base", contenido=r"\log_b a=\dfrac{\log_c a}{\log_c b}=\dfrac{\log a}{\log b}")],
    pasos=[
        r"Elige una base conveniente (generalmente $10$).",
        r"Escribe el cociente de logaritmos.",
        r"Calcula o simplifica.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $\log_2 10$ usando $\log2\approx0{,}301$.",
             pasos=[r"$\dfrac{\log10}{\log2}=\dfrac{1}{0{,}301}$."],
             resultado=r"$\approx\ro{3{,}32}$"),
        dict(enunciado=r"Calcula $\log_8 32$.",
             pasos=[r"Se cambia a base $2$: $\dfrac{\log_2 32}{\log_2 8}=\dfrac53$."],
             resultado=r"$\ro{\dfrac{5}{3}}$"),
        dict(enunciado=r"Calcula $\log_3 7\cdot\log_7 9$.",
             pasos=[r"$\dfrac{\log7}{\log3}\cdot\dfrac{\log9}{\log7}=\dfrac{\log9}{\log3}=\dfrac{2\log3}{\log3}$."],
             resultado=r"$\ro{2}$"),
    ],
    error_frecuente=r"Invertir el cociente: $\log_2 10=\dfrac{\log10}{\log2}$, no $\dfrac{\log2}{\log10}$.",
    consejo=r"El argumento va arriba y la base abajo, igual que en $\log_b a$ la base está abajo.",
)

B["2M-NUM-LOG-11"] = dict(
    objetivo="Resolver ecuaciones exponenciales y logarítmicas simples.",
    explicacion=[
        r"En una \textbf{ecuación exponencial} la incógnita está en el exponente. Si ambos lados se pueden escribir como "
        r"potencias de la misma base, se igualan los exponentes. Si no, se aplica logaritmo: $b^x=a\Rightarrow x=\log_b a$.",
        r"En una \textbf{ecuación logarítmica} simple, como $\log_3(x-1)=2$, se usa la definición para pasar a potencia: "
        r"$x-1=3^2$. Hay que comprobar que el argumento quede positivo.",
    ],
    definiciones=[dict(titulo="Herramientas", contenido=r"b^x=b^y\Leftrightarrow x=y\qquad b^x=a\Leftrightarrow x=\log_b a=\dfrac{\log a}{\log b}")],
    pasos=[
        r"Intenta escribir ambos lados con la misma base.",
        r"Si no se puede, aplica logaritmo o la definición.",
        r"Despeja y comprueba.",
    ],
    ejemplos=[
        dict(enunciado=r"Resuelve $2^x=64$.",
             pasos=[r"$64=2^6$.", r"Se igualan exponentes."],
             resultado=r"$\ro{x=6}$"),
        dict(enunciado=r"Resuelve $\log_3(x-1)=2$.",
             pasos=[r"$x-1=3^2=9$.", r"$x=10$; el argumento $9$ es positivo \checkmark"],
             resultado=r"$\ro{x=10}$"),
        dict(enunciado=r"Resuelve $3^x=20$.",
             pasos=[r"$20$ no es potencia de $3$.", r"$x=\dfrac{\log20}{\log3}\approx\dfrac{1{,}301}{0{,}477}$."],
             resultado=r"$x\approx\ro{2{,}73}$"),
    ],
    error_frecuente=r"Dividir $20:3$ para resolver $3^x=20$; hay que usar logaritmos.",
    consejo=r"Estima antes: $3^2=9$ y $3^3=27$, así que $x$ debe estar entre $2$ y $3$.",
)

B["2M-NUM-LOG-12"] = dict(
    objetivo="Resolver problemas de crecimiento usando logaritmos.",
    explicacion=[
        r"Aplica los cuatro pasos: \textbf{1)} identificar qué se pregunta, \textbf{2)} reconocer los datos útiles, "
        r"\textbf{3)} plantear una estrategia y llevarla a cabo, \textbf{4)} comprobar la solución.",
        r"Los logaritmos permiten despejar el \textbf{tiempo} en situaciones de crecimiento o decrecimiento: si una cantidad "
        r"se multiplica por $k$ en cada período, se plantea $C\cdot k^n=N$ y se despeja $n=\log_k\dfrac NC$.",
    ],
    pasos=[
        r"Plantea la ecuación $C\cdot k^n=N$.",
        r"Divide por $C$ y aplica logaritmo.",
        r"Calcula $n$ e interpreta en el contexto.",
    ],
    ejemplos=[
        dict(enunciado=r"Una colonia de bacterias se duplica cada hora. ¿Cuántas horas pasan para que $1$ bacteria llegue a $1{.}024$?",
             pasos=[r"$2^n=1{.}024=2^{10}$."],
             resultado=r"\ro{$10$ horas}"),
        dict(enunciado=r"Una población de aves crece un $10\%$ cada año. ¿En cuántos años se duplica?",
             pasos=[r"Factor anual: $1{,}1$. Se plantea $1{,}1^n=2$.", r"$n=\dfrac{\log2}{\log1{,}1}\approx\dfrac{0{,}301}{0{,}0414}\approx7{,}3$."],
             resultado=r"en \ro{poco más de $7$ años}"),
        dict(enunciado=r"Una sustancia pierde la mitad de su masa cada $5$ días. ¿Cuántos días pasan para que quede $\dfrac{1}{8}$ de la masa inicial?",
             pasos=[r"$\left(\dfrac12\right)^n=\dfrac18\Rightarrow n=3$ períodos.", r"$3\cdot5=15$ días."],
             resultado=r"\ro{$15$ días}"),
    ],
    error_frecuente=r"Responder con el número de períodos sin convertirlo a la unidad de tiempo pedida.",
    consejo=r"Comprueba con la potencia: $1{,}1^7\approx1{,}95$ y $1{,}1^8\approx2{,}14$.",
)
