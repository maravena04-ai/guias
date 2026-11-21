"""Teoría ampliada 3M-ALG-LOG (Función logarítmica)."""

CONTENIDO = "3M-ALG-LOG"
CARPETA = "contenido/algebra/3M/funcion_logaritmica"

B = {}

B["3M-ALG-LOG-01"] = dict(
    objetivo="Comprender el concepto de logaritmo y sus condiciones de existencia.",
    explicacion=[
        r"Los logaritmos aparecen cuando se conoce el resultado de una potencia y se busca el \textbf{exponente}. "
        r"$\log_a b=c$ significa que $a^c=b$: el logaritmo es el exponente al que hay que elevar la base para obtener el "
        r"argumento.",
        r"La base debe cumplir $a>0$ y $a\neq1$, y el argumento debe ser estrictamente positivo, porque una potencia de base "
        r"positiva nunca da $0$ ni un número negativo.",
    ],
    definiciones=[dict(titulo="Logaritmo", contenido=r"\log_a b=c\ \Leftrightarrow\ a^c=b\qquad a>0,\ a\neq1,\ b>0")],
    pasos=[
        r"Pregúntate: ¿a qué exponente elevo la base para obtener el argumento?",
        r"Escribe el argumento como potencia de la base.",
        r"El exponente es el logaritmo.",
    ],
    ejemplos=[
        dict(enunciado=r"Escribe $5^3=125$ en forma logarítmica.",
             pasos=[r"Base $5$, exponente $3$, resultado $125$."],
             resultado=r"$\ro{\log_5 125=3}$"),
        dict(enunciado=r"Calcula $\log_3\left(\dfrac{1}{27}\right)$.",
             pasos=[r"$\dfrac1{27}=3^{-3}$."],
             resultado=r"$\ro{-3}$"),
        dict(enunciado=r"¿Existe $\log_2(-8)$?",
             pasos=[r"Ninguna potencia de $2$ es negativa."],
             resultado=r"\ro{no existe}"),
    ],
    error_frecuente=r"Pensar que un logaritmo no puede ser negativo: el resultado puede ser negativo; el argumento no.",
    consejo=r"Lee $\log_a b$ como «exponente de $a$ que da $b$».",
)

B["3M-ALG-LOG-02"] = dict(
    objetivo="Graficar y describir la función logarítmica básica.",
    explicacion=[
        r"La función $f(x)=\log_a x$ es la \textbf{inversa} de $y=a^x$: su gráfica es la reflexión de la exponencial en la "
        r"recta $y=x$.",
        r"Por eso intercambia dominio y recorrido: dominio $\left]0,+\infty\right[$ y recorrido $\mathbb R$. Pasa por "
        r"$(1,0)$, tiene asíntota vertical $x=0$ y no corta al eje $Y$.",
        r"Es creciente si $a>1$ y decreciente si $0<a<1$.",
    ],
    definiciones=[dict(titulo="Función logarítmica", contenido=r"f(x)=\log_a x:\ \ \mathrm{Dom}=\left]0,+\infty\right[,\ \ \mathrm{Rec}=\mathbb{R},\ \ (1,0)")],
    pasos=[
        r"Compara la base con $1$.",
        r"Calcula puntos en $x=\dfrac1a$, $1$ y $a$.",
        r"Traza la curva acercándose a $x=0$.",
    ],
    ejemplos=[
        dict(enunciado=r"Describe $f(x)=\log_{1/3}x$.",
             pasos=[r"Base entre $0$ y $1$; $f(1)=0$."],
             resultado=r"\ro{decreciente}; pasa por $(1,0)$"),
        dict(enunciado=r"Ubica puntos de $f(x)=\log_2x$ y describe su monotonía.",
             pasos=[r"$\left(\dfrac12,-1\right)$, $(1,0)$, $(2,1)$, $(8,3)$."],
             resultado=r"\ro{creciente}"),
        dict(enunciado=r"Si $(3,81)$ está en la gráfica de $y=a^x$, ¿qué punto está en la de $y=\log_ax$?",
             pasos=[r"La inversa intercambia coordenadas."],
             resultado=r"$\ro{(81,3)}$"),
    ],
    error_frecuente=r"Evaluar el logaritmo en $0$ o en negativos.",
    consejo=r"La asíntota de la exponencial ($y=0$) pasa a ser la del logaritmo ($x=0$).",
)

B["3M-ALG-LOG-03"] = dict(
    objetivo="Aplicar las propiedades de los logaritmos para desarrollar y condensar expresiones.",
    explicacion=[
        r"Como los logaritmos son exponentes, las propiedades de las potencias se traducen en propiedades de los logaritmos: "
        r"al multiplicar potencias se suman exponentes, por eso el logaritmo de un producto es la suma de los logaritmos.",
        r"Del mismo modo, el logaritmo de un cociente es la diferencia, y el de una potencia baja el exponente como factor.",
        r"Estas propiedades permiten \textbf{desarrollar} una expresión (separarla) o \textbf{condensarla} (juntarla en un "
        r"solo logaritmo).",
    ],
    definiciones=[dict(titulo="Propiedades", contenido=r"\log_a(MN)=\log_aM+\log_aN\qquad \log_a\dfrac{M}{N}=\log_aM-\log_aN\qquad \log_a(M^k)=k\log_aM")],
    pasos=[
        r"Identifica productos, cocientes y potencias.",
        r"Aplica la propiedad correspondiente.",
        r"Calcula los logaritmos exactos que aparezcan.",
    ],
    ejemplos=[
        dict(enunciado=r"Desarrolla $\log_2\left(\dfrac{8x^3}{y}\right)$.",
             pasos=[r"$\log_28+\log_2x^3-\log_2y$."],
             resultado=r"$\ro{3+3\log_2x-\log_2y}$"),
        dict(enunciado=r"Condensa $2\log_3x+\log_3y-\log_3z$.",
             pasos=[r"$\log_3x^2+\log_3y-\log_3z$."],
             resultado=r"$\ro{\log_3\left(\dfrac{x^2y}{z}\right)}$"),
        dict(enunciado=r"Calcula $\log_612+\log_63$.",
             pasos=[r"$\log_6(12\cdot3)=\log_636$."],
             resultado=r"$\ro{2}$"),
    ],
    error_frecuente=r"Escribir $\log(M+N)=\log M+\log N$: no hay propiedad para la suma.",
    consejo=r"Producto se vuelve suma; cociente, resta; potencia, factor.",
)

B["3M-ALG-LOG-04"] = dict(
    objetivo="Usar el cambio de base y los logaritmos decimal y natural.",
    explicacion=[
        r"$\log x$ (sin base escrita) es el logaritmo \textbf{decimal}, de base $10$, y $\ln x$ es el logaritmo "
        r"\textbf{natural}, de base $e\approx2{,}71828$. Son los que tiene la calculadora.",
        r"Con la fórmula de \textbf{cambio de base} se puede calcular un logaritmo de cualquier base dividiendo dos "
        r"logaritmos de una base conocida.",
    ],
    definiciones=[dict(titulo="Cambio de base", contenido=r"\log_a b=\dfrac{\log_c b}{\log_c a}")],
    pasos=[
        r"Elige una base conveniente ($10$ o $e$).",
        r"Divide el logaritmo del argumento por el de la base.",
        r"Calcula o simplifica.",
    ],
    ejemplos=[
        dict(enunciado=r"Expresa $\log_2 7$ con logaritmos decimales y aproxímalo.",
             pasos=[r"$\dfrac{\log7}{\log2}\approx\dfrac{0{,}845}{0{,}301}$."],
             resultado=r"$\ro{\dfrac{\log 7}{\log 2}}\approx2{,}81$"),
        dict(enunciado=r"Calcula $\log_5125$ con cambio de base.",
             pasos=[r"$\dfrac{\log125}{\log5}=\dfrac{3\log5}{\log5}$."],
             resultado=r"$\ro{3}$; en efecto, $5^3=125$"),
        dict(enunciado=r"Calcula $\log1{.}000$ y $\ln e^4$.",
             pasos=[r"$10^3=1{.}000$ y $e^4=e^4$."],
             resultado=r"$\ro{3}$ y $\ro{4}$"),
    ],
    error_frecuente=r"Simplificar $\dfrac{\log7}{\log2}$ como $\log\dfrac72$.",
    consejo=r"Arriba el argumento, abajo la base.",
)

B["3M-ALG-LOG-05"] = dict(
    objetivo="Analizar las transformaciones de la función logarítmica.",
    explicacion=[
        r"En $f(x)=A\log_b(x-h)+k$: $h$ traslada horizontalmente (el signo interior se lee al revés) y mueve la asíntota "
        r"vertical a $x=h$; $k$ traslada verticalmente.",
        r"$|A|$ estira o comprime verticalmente, y $A<0$ refleja la gráfica respecto de una recta horizontal, invirtiendo la "
        r"monotonía.",
    ],
    definiciones=[dict(titulo="Forma general", contenido=r"f(x)=A\log_b(x-h)+k\qquad\text{asíntota }x=h")],
    pasos=[
        r"Identifica $A$, $h$ y $k$.",
        r"Escribe la asíntota $x=h$.",
        r"Determina la monotonía con la base y el signo de $A$.",
    ],
    ejemplos=[
        dict(enunciado=r"Describe las transformaciones de $g(x)=-2\log_3(x+1)+4$.",
             pasos=[r"$h=-1$, $A=-2$, $k=4$.", r"Base $3>1$, pero $A<0$ invierte."],
             resultado=r"izquierda $1$, reflexión y estiramiento por $2$, arriba $4$; asíntota $x=-1$; \ro{decreciente}"),
        dict(enunciado=r"Describe $f(x)=\log_2(x-3)+1$.",
             pasos=[r"$h=3$, $k=1$, $A=1$."],
             resultado=r"derecha $3$, arriba $1$; dominio $\left]3,+\infty\right[$; \ro{creciente}"),
        dict(enunciado=r"Escribe la función que resulta de trasladar $y=\log x$ cuatro unidades a la derecha.",
             pasos=[r"$h=4$."],
             resultado=r"$\ro{y=\log(x-4)}$, con asíntota $x=4$"),
    ],
    error_frecuente=r"Trasladar a la derecha cuando dice $x+1$.",
    consejo=r"La asíntota está donde el argumento vale $0$.",
)

B["3M-ALG-LOG-06"] = dict(
    objetivo="Determinar dominio, asíntota e intersecciones de una función logarítmica.",
    explicacion=[
        r"El argumento del logaritmo debe ser positivo. En $A\log_b(x-h)+k$, eso exige $x>h$: el dominio es "
        r"$\left]h,+\infty\right[$ y la asíntota es $x=h$.",
        r"El corte con el eje $X$ se obtiene igualando la función a cero y pasando a forma exponencial. El corte con el eje "
        r"$Y$ existe solo si $0$ pertenece al dominio.",
    ],
    definiciones=[dict(titulo="Dominio y asíntota", contenido=r"f(x)=A\log_b(x-h)+k:\ \ \mathrm{Dom}=\left]h,+\infty\right[,\ \ \text{asíntota }x=h")],
    pasos=[
        r"Plantea argumento $>0$ para el dominio.",
        r"Iguala a cero para el corte con el eje $X$.",
        r"Evalúa en $0$ si está en el dominio.",
    ],
    ejemplos=[
        dict(enunciado=r"Determina los cortes con los ejes de $f(x)=\log_2(x-1)-3$.",
             pasos=[r"$\log_2(x-1)=3\Rightarrow x-1=8$.", r"Dominio $x>1$: $0$ no pertenece."],
             resultado=r"corta al eje $X$ en $\ro{(9,0)}$; no corta al eje $Y$"),
        dict(enunciado=r"Analiza $f(x)=\log_3(x+9)-2$.",
             pasos=[r"Dominio $x>-9$; asíntota $x=-9$.", r"$\log_3(x+9)=2\Rightarrow x=0$; y $f(0)=0$."],
             resultado=r"corta a ambos ejes en el \ro{origen}"),
        dict(enunciado=r"Determina el dominio de $f(x)=\log(6-2x)$.",
             pasos=[r"$6-2x>0\Rightarrow x<3$."],
             resultado=r"$\ro{\left]-\infty,3\right[}$"),
    ],
    error_frecuente=r"Incluir el valor de la asíntota en el dominio.",
    consejo=r"Siempre empieza por el dominio.",
)

B["3M-ALG-LOG-07"] = dict(
    objetivo="Resolver ecuaciones logarítmicas.",
    explicacion=[
        r"Hay dos estrategias. Si queda un solo logaritmo igual a un número, se pasa a forma exponencial: "
        r"$\log_aM=c\Leftrightarrow M=a^c$. Si queda un logaritmo a cada lado con la misma base, se igualan los argumentos.",
        r"Las propiedades permiten juntar varios logaritmos en uno. Al final \textbf{siempre} se verifica que los argumentos "
        r"originales queden positivos, porque pueden aparecer soluciones falsas.",
    ],
    definiciones=[dict(titulo="Ecuaciones logarítmicas", contenido=r"\log_aM=c\Leftrightarrow M=a^c\qquad \log_aM=\log_aN\Rightarrow M=N")],
    pasos=[
        r"Junta los logaritmos con las propiedades.",
        r"Pasa a forma exponencial o iguala argumentos.",
        r"Resuelve y descarta soluciones con argumentos no positivos.",
    ],
    ejemplos=[
        dict(enunciado=r"Resuelve $\log_3(2x+1)=2$.",
             pasos=[r"$2x+1=3^2=9$.", r"Argumento $9>0$ \checkmark"],
             resultado=r"$\ro{x=4}$"),
        dict(enunciado=r"Resuelve $\log_2x+\log_2(x-2)=3$.",
             pasos=[r"$\log_2[x(x-2)]=3\Rightarrow x^2-2x-8=0$.", r"$x=4$ o $x=-2$; con $-2$, $\log_2(-2)$ no existe."],
             resultado=r"$\ro{x=4}$"),
        dict(enunciado=r"Resuelve $\log(x+3)=\log(2x-1)$.",
             pasos=[r"$x+3=2x-1\Rightarrow x=4$.", r"Argumentos $7$ y $7$ \checkmark"],
             resultado=r"$\ro{x=4}$"),
    ],
    error_frecuente=r"No verificar: se aceptan soluciones que hacen negativo un argumento.",
    consejo=r"Reemplaza cada solución en la ecuación original.",
)

B["3M-ALG-LOG-08"] = dict(
    objetivo="Aplicar logaritmos en escalas logarítmicas y en modelos exponenciales.",
    explicacion=[
        r"Las \textbf{escalas logarítmicas} comprimen rangos muy amplios en números manejables: el pH, los decibeles y la "
        r"escala de Richter. Aumentar una unidad en la escala significa multiplicar la magnitud por $10$.",
        r"Además, al despejar el tiempo en un modelo exponencial $Q_0a^t=Q$, aparece un logaritmo: $t=\log_a\dfrac{Q}{Q_0}$.",
    ],
    definiciones=[dict(titulo="Escalas", contenido=r"\mathrm{pH}=-\log[H^+]\qquad L=10\log\left(\dfrac{I}{I_0}\right)")],
    pasos=[
        r"Identifica la fórmula del contexto.",
        r"Reemplaza los datos.",
        r"Calcula usando propiedades de logaritmos e interpreta.",
    ],
    ejemplos=[
        dict(enunciado=r"Una solución tiene $[H^+]=10^{-4}$ mol/L. ¿Cuál es su pH?",
             pasos=[r"$-\log10^{-4}=-(-4)$."],
             resultado=r"$\mathrm{pH}=\ro{4}$: ácida"),
        dict(enunciado=r"Un sonido tiene intensidad $I=10^6I_0$. ¿Cuál es su nivel en decibeles?",
             pasos=[r"$L=10\log10^6=10\cdot6$."],
             resultado=r"$\ro{60}$ dB"),
        dict(enunciado=r"Un capital se duplica cada año. ¿En cuántos años se multiplica por $32$?",
             pasos=[r"$2^t=32\Rightarrow t=\log_232$."],
             resultado=r"$\ro{5}$ años"),
    ],
    error_frecuente=r"Pensar que un pH $3$ es apenas más ácido que un pH $4$: es $10$ veces más ácido.",
    consejo=r"En escala logarítmica, sumar $1$ es multiplicar por $10$.",
)
