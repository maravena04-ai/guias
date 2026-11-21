"""Teoría ampliada 3M-ALG-FEXP (Función exponencial)."""

CONTENIDO = "3M-ALG-FEXP"
CARPETA = "contenido/algebra/3M/funcion_exponencial"

B = {}

B["3M-ALG-FEXP-01"] = dict(
    objetivo="Reconocer y evaluar funciones exponenciales.",
    explicacion=[
        r"Una \textbf{función exponencial} básica tiene la forma $f(x)=b^x$, con $b>0$ y $b\neq1$: la variable está en el "
        r"\textbf{exponente}, no en la base. Por eso es distinta de una función potencia como $x^2$.",
        r"Se excluyen las bases negativas, porque no dan valores reales para todo exponente (por ejemplo, $(-4)^{1/2}$), y la "
        r"base $1$, porque $1^x=1$ es constante.",
        r"Para evaluarla se usan las propiedades de las potencias: exponentes negativos invierten la base y exponentes "
        r"fraccionarios son raíces.",
    ],
    definiciones=[dict(titulo="Función exponencial", contenido=r"f(x)=b^x,\quad b>0,\ b\ne1")],
    pasos=[
        r"Reemplaza $x$ por el valor dado.",
        r"Si el exponente es negativo, invierte la base.",
        r"Si es fraccionario, calcula la raíz.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $2^{-2}$, $9^{1/2}$ y $4^{0{,}5}$.",
             pasos=[r"$2^{-2}=\dfrac1{2^2}$; $9^{1/2}=\sqrt9$; $4^{0{,}5}=\sqrt4$."],
             resultado=r"$\ro{\dfrac{1}{4}}$, $\ro{3}$ y $\ro{2}$"),
        dict(enunciado=r"Si $f(x)=\left(\dfrac{1}{2}\right)^x$, calcula $f(3)$ y $f(-2)$.",
             pasos=[r"$f(3)=\dfrac18$.", r"$f(-2)=2^2$."],
             resultado=r"$f(3)=\ro{\dfrac{1}{8}}$; $f(-2)=\ro{4}$"),
        dict(enunciado=r"¿Cuáles son funciones exponenciales: $f(x)=x^3$, $g(x)=3^x$, $h(x)=1^x$?",
             pasos=[r"$f$ tiene la variable en la base; $h$ es constante."],
             resultado=r"solo \ro{$g$}"),
    ],
    error_frecuente=r"Calcular $2^{-2}$ como $-4$: el exponente negativo invierte, no cambia el signo.",
    consejo=r"Una exponencial nunca toma valores negativos ni cero.",
)

B["3M-ALG-FEXP-02"] = dict(
    objetivo="Graficar la función exponencial y analizar su asíntota y monotonía.",
    explicacion=[
        r"Toda función $f(x)=b^x$ tiene dominio $\mathbb R$ y recorrido $\left]0,+\infty\right[$: siempre es positiva. Pasa "
        r"por $(0,1)$, porque $b^0=1$, y no corta al eje $X$.",
        r"La recta $y=0$ es una \textbf{asíntota horizontal}: la gráfica se acerca a ella tanto como se quiera sin tocarla.",
        r"Si $b>1$, la función es \textbf{creciente}; si $0<b<1$, es \textbf{decreciente}. Los puntos "
        r"$\left(-1,\dfrac1b\right)$, $(0,1)$ y $(1,b)$ sirven de referencia para graficar.",
    ],
    definiciones=[dict(titulo="Propiedades de $b^x$", contenido=r"\mathrm{Dom}=\mathbb{R},\ \ \mathrm{Rec}=\left]0,+\infty\right[,\ \ \text{asíntota }y=0,\ \ (0,1)")],
    pasos=[
        r"Compara la base con $1$ para la monotonía.",
        r"Calcula los puntos en $x=-1$, $0$ y $1$.",
        r"Traza la curva acercándose a $y=0$.",
    ],
    ejemplos=[
        dict(enunciado=r"Describe la gráfica de $f(x)=3^x$.",
             pasos=[r"Puntos $\left(-1,\dfrac13\right)$, $(0,1)$, $(1,3)$.", r"$3>1$."],
             resultado=r"\ro{creciente}, asíntota $y=0$"),
        dict(enunciado=r"Describe la gráfica de $f(x)=\left(\dfrac{1}{2}\right)^x$.",
             pasos=[r"Puntos $(-1,2)$, $(0,1)$, $\left(1,\dfrac12\right)$.", r"Base entre $0$ y $1$."],
             resultado=r"\ro{decreciente}, asíntota $y=0$"),
        dict(enunciado=r"¿Tiene solución $5^x=-2$?",
             pasos=[r"El recorrido de $5^x$ es $\left]0,+\infty\right[$."],
             resultado=r"\ro{no}"),
    ],
    error_frecuente=r"Dibujar la curva cortando el eje $X$.",
    consejo=r"$b^x$ y $\left(\dfrac1b\right)^x$ son simétricas respecto del eje $Y$.",
)

B["3M-ALG-FEXP-03"] = dict(
    objetivo="Analizar el efecto de los parámetros en $f(x)=A\cdot b^{x-h}+k$.",
    explicacion=[
        r"En $f(x)=A\cdot b^{x-h}+k$: $h$ traslada la gráfica horizontalmente ($h>0$, a la derecha) y $k$ la traslada "
        r"verticalmente, por lo que la asíntota pasa a ser $y=k$.",
        r"$|A|$ estira o comprime verticalmente, y si $A<0$ la gráfica se refleja respecto de la asíntota: el recorrido queda "
        r"bajo ella, $\left]-\infty,k\right[$. El dominio sigue siendo $\mathbb R$.",
    ],
    definiciones=[dict(titulo="Forma general", contenido=r"f(x)=A\cdot b^{x-h}+k\qquad\text{asíntota }y=k")],
    pasos=[
        r"Identifica $A$, $h$ y $k$.",
        r"Escribe la asíntota $y=k$.",
        r"Según el signo de $A$, el recorrido está sobre o bajo la asíntota.",
    ],
    ejemplos=[
        dict(enunciado=r"Para $f(x)=2^{x-3}+4$, determina asíntota, recorrido y $f(0)$.",
             pasos=[r"$k=4$ y $A=1>0$.", r"$f(0)=2^{-3}+4=\dfrac18+4$."],
             resultado=r"asíntota $y=4$; recorrido $\left]4,+\infty\right[$; $f(0)=\ro{\dfrac{33}{8}}$"),
        dict(enunciado=r"Para $f(x)=-3^x+2$, determina recorrido y $f(0)$.",
             pasos=[r"$A=-1$ refleja: la gráfica queda bajo $y=2$.", r"$f(0)=-1+2$."],
             resultado=r"recorrido $\ro{\left]-\infty,2\right[}$; $f(0)=\ro{1}$"),
        dict(enunciado=r"Escribe la función que resulta de trasladar $y=2^x$ dos unidades a la izquierda y una hacia abajo.",
             pasos=[r"$h=-2$ y $k=-1$."],
             resultado=r"$\ro{f(x)=2^{x+2}-1}$"),
    ],
    error_frecuente=r"Leer $2^{x-3}$ como traslación a la izquierda: el signo interior se lee al revés.",
    consejo=r"Dibuja primero la asíntota $y=k$ con línea punteada.",
)

B["3M-ALG-FEXP-04"] = dict(
    objetivo="Resolver ecuaciones exponenciales.",
    explicacion=[
        r"Como la función exponencial es inyectiva (no repite valores), si dos potencias de igual base son iguales, sus "
        r"exponentes también lo son: $b^u=b^v\Rightarrow u=v$.",
        r"Por eso, si ambos lados se pueden escribir con la \textbf{misma base}, se igualan los exponentes. Si la potencia "
        r"aparece varias veces, se factoriza o se sustituye $u=b^x$. Si no hay base común, se usan logaritmos.",
    ],
    definiciones=[dict(titulo="Igualdad de potencias", contenido=r"b^u=b^v\Rightarrow u=v")],
    pasos=[
        r"Escribe ambos lados con la misma base.",
        r"Iguala los exponentes.",
        r"Resuelve y comprueba.",
    ],
    ejemplos=[
        dict(enunciado=r"Resuelve $4^x=8$.",
             pasos=[r"$2^{2x}=2^3\Rightarrow2x=3$."],
             resultado=r"$\ro{x=\dfrac32}$"),
        dict(enunciado=r"Resuelve $2^x+2^{x+1}=24$.",
             pasos=[r"$2^x+2\cdot2^x=3\cdot2^x=24$.", r"$2^x=8$."],
             resultado=r"$\ro{x=3}$"),
        dict(enunciado=r"Resuelve $9^{x-1}=27^x$.",
             pasos=[r"$3^{2x-2}=3^{3x}$.", r"$2x-2=3x$."],
             resultado=r"$\ro{x=-2}$"),
    ],
    error_frecuente=r"Igualar exponentes cuando las bases son distintas.",
    consejo=r"Busca la base común más pequeña: $4$, $8$, $16$ son potencias de $2$.",
)

B["3M-ALG-FEXP-05"] = dict(
    objetivo="Determinar un modelo exponencial a partir de datos.",
    explicacion=[
        r"En $f(x)=C\cdot a^x$, el valor inicial es $C=f(0)$, porque $a^0=1$.",
        r"El factor $a$ se obtiene comparando dos valores: al dividir $f(x_2)$ por $f(x_1)$ se cancela $C$ y queda una "
        r"potencia de $a$. En una tabla con $x$ consecutivos, el cociente entre valores sucesivos es constante e igual a $a$.",
    ],
    definiciones=[dict(titulo="Modelo exponencial", contenido=r"f(x)=C\cdot a^x\qquad C=f(0)\qquad a=\dfrac{f(x+1)}{f(x)}")],
    pasos=[
        r"Lee $C=f(0)$.",
        r"Plantea $C\cdot a^{x}=f(x)$ con otro dato.",
        r"Despeja $a$ (positivo).",
    ],
    ejemplos=[
        dict(enunciado=r"Encuentra $f(x)=C\cdot a^x$ si $f(0)=4$ y $f(2)=36$.",
             pasos=[r"$C=4$; $4a^2=36\Rightarrow a^2=9$."],
             resultado=r"$\ro{f(x)=4\cdot3^x}$"),
        dict(enunciado=r"Encuentra $f(x)=C\cdot a^x$ si $f(0)=80$ y $f(2)=20$.",
             pasos=[r"$C=80$; $80a^2=20\Rightarrow a^2=\dfrac14$."],
             resultado=r"$\ro{f(x)=80\cdot\left(\dfrac{1}{2}\right)^x}$"),
        dict(enunciado=r"Una tabla muestra $f(1)=6$, $f(2)=18$ y $f(3)=54$. Encuentra el modelo.",
             pasos=[r"$a=\dfrac{18}{6}=3$.", r"$C=\dfrac{f(1)}{a}=2$."],
             resultado=r"$\ro{f(x)=2\cdot3^x}$"),
    ],
    error_frecuente=r"Calcular $a$ como diferencia entre valores: en lo exponencial se divide.",
    consejo=r"Cociente constante: exponencial; diferencia constante: lineal.",
)

B["3M-ALG-FEXP-06"] = dict(
    objetivo="Modelar crecimiento y decrecimiento porcentual con funciones exponenciales.",
    explicacion=[
        r"Si una cantidad cambia en un porcentaje fijo en cada periodo, se multiplica siempre por el mismo factor $a$: "
        r"$Q(t)=Q_0\cdot a^t$, donde $Q_0$ es el valor inicial.",
        r"Si aumenta $r\%$, $a=1+\dfrac{r}{100}$; si disminuye $r\%$, $a=1-\dfrac{r}{100}$. Como el porcentaje se aplica "
        r"sobre el valor ya cambiado, el crecimiento no es lineal.",
    ],
    definiciones=[dict(titulo="Cambio porcentual", contenido=r"Q(t)=Q_0\cdot a^t\qquad a=1\pm\dfrac{r}{100}")],
    pasos=[
        r"Identifica el valor inicial.",
        r"Calcula el factor $a$.",
        r"Escribe el modelo y evalúa.",
    ],
    ejemplos=[
        dict(enunciado=r"Un cultivo de $400$ bacterias aumenta un $25\%$ por hora. ¿Cuántas hay a las $3$ horas?",
             pasos=[r"$Q(t)=400\cdot1{,}25^t$.", r"$400\cdot1{,}953125$."],
             resultado=r"$Q(3)=\ro{781{,}25}$, es decir, unas $781$"),
        dict(enunciado=r"Un auto de $\$\,10{.}000{.}000$ pierde un $20\%$ de su valor cada año. ¿Cuánto vale a los $2$ años?",
             pasos=[r"$V(t)=10{.}000{.}000\cdot0{,}8^t$.", r"$10{.}000{.}000\cdot0{,}64$."],
             resultado=r"$\ro{\$\,6{.}400{.}000}$"),
        dict(enunciado=r"Un precio sube $10\%$ y luego baja $10\%$. ¿Vuelve al valor original?",
             pasos=[r"$1{,}1\cdot0{,}9=0{,}99$."],
             resultado=r"\ro{no}: queda en el $99\%$"),
    ],
    error_frecuente=r"Usar $a=0{,}2$ para una disminución del $20\%$: el factor es $0{,}8$.",
    consejo=r"El factor responde a «¿qué porcentaje queda?».",
)

B["3M-ALG-FEXP-07"] = dict(
    objetivo="Modelar duplicación, vida media y crecimiento continuo.",
    explicacion=[
        r"Si una cantidad se \textbf{duplica} cada $T$ unidades de tiempo, después de $t$ unidades se ha duplicado "
        r"$\dfrac tT$ veces: $Q(t)=Q_0\cdot2^{t/T}$.",
        r"Si se reduce a la mitad cada $T$ (la \textbf{vida media}), $Q(t)=Q_0\cdot\left(\dfrac12\right)^{t/T}$.",
        r"Con la base $e\approx2{,}718$, el modelo $Q(t)=Q_0e^{kt}$ describe un crecimiento continuo si $k>0$ y un "
        r"decrecimiento continuo si $k<0$.",
    ],
    definiciones=[dict(titulo="Modelos", contenido=r"Q_0\cdot2^{t/T}\qquad Q_0\cdot\left(\dfrac12\right)^{t/T}\qquad Q_0e^{kt}")],
    pasos=[
        r"Identifica $Q_0$ y el periodo $T$.",
        r"Elige base $2$ o $\dfrac12$.",
        r"Calcula $\dfrac tT$ y evalúa.",
    ],
    ejemplos=[
        dict(enunciado=r"Una población de $120$ bacterias se duplica cada $4$ horas. Escribe el modelo y calcula la población a las $12$ horas.",
             pasos=[r"$Q(t)=120\cdot2^{t/4}$.", r"$Q(12)=120\cdot2^3$."],
             resultado=r"$\ro{960}$ bacterias"),
        dict(enunciado=r"Una sustancia de $80$ g tiene una vida media de $5$ años. ¿Cuánto queda a los $15$ años?",
             pasos=[r"$\dfrac{15}{5}=3$ vidas medias.", r"$80\cdot\dfrac18$."],
             resultado=r"$\ro{10}$ g"),
        dict(enunciado=r"Una inversión crece según $Q(t)=1{.}000e^{0{,}05t}$. ¿Crece o decrece? ¿Cuánto vale al inicio?",
             pasos=[r"$k=0{,}05>0$.", r"$Q(0)=1{.}000e^0$."],
             resultado=r"\ro{crece}; vale $\ro{1{.}000}$ al inicio"),
    ],
    error_frecuente=r"Usar $2^t$ en lugar de $2^{t/T}$: eso duplicaría en cada unidad de tiempo.",
    consejo=r"Cuenta cuántos periodos completos pasaron.",
)
