"""Teoría ampliada 2M-ALG-EXP (Cambio porcentual constante)."""

CONTENIDO = "2M-ALG-EXP"
CARPETA = "contenido/algebra/2M/cambio_porcentual"

B = {}

B["2M-ALG-EXP-01"] = dict(
    objetivo="Expresar aumentos y disminuciones porcentuales como multiplicaciones por un factor de cambio.",
    explicacion=[
        r"Aumentar una cantidad en un $r\%$ es sumarle $\dfrac{r}{100}$ de sí misma: $C+\dfrac{r}{100}C=C\left(1+\dfrac{r}{100}\right)$. "
        r"Es decir, es lo mismo que \textbf{multiplicarla} por el \textbf{factor de cambio} $1+\dfrac{r}{100}$.",
        r"Disminuir en un $r\%$ equivale a multiplicar por $1-\dfrac{r}{100}$.",
        r"Leyendo el factor se sabe qué pasó: si es mayor que $1$ hubo un aumento; si está entre $0$ y $1$, una disminución. "
        r"Un factor $0{,}93$ significa que queda el $93\%$, o sea, una disminución del $7\%$.",
    ],
    definiciones=[dict(titulo="Factor de cambio", contenido=r"\text{aumento de }r\%:\ 1+\dfrac{r}{100}\qquad\text{disminución de }r\%:\ 1-\dfrac{r}{100}")],
    pasos=[
        r"Escribe el porcentaje como decimal.",
        r"Súmalo a $1$ (aumento) o réstalo de $1$ (disminución).",
        r"Multiplica la cantidad por el factor.",
    ],
    ejemplos=[
        dict(enunciado=r"Un producto de $\$\,24{.}000$ sube un $15\%$. ¿Cuál es el nuevo precio?",
             pasos=[r"Factor: $1+0{,}15=1{,}15$.", r"$24{.}000\cdot1{,}15=27{.}600$."],
             resultado=r"\ro{$\$\,27{.}600$}"),
        dict(enunciado=r"Un artículo de $\$\,8{.}500$ tiene un descuento del $20\%$. ¿Cuánto se paga?",
             pasos=[r"Factor: $1-0{,}20=0{,}8$.", r"$8{.}500\cdot0{,}8=6{.}800$."],
             resultado=r"\ro{$\$\,6{.}800$}"),
        dict(enunciado=r"Una cantidad se multiplica por $0{,}93$. ¿Qué cambio porcentual sufrió?",
             pasos=[r"$0{,}93<1$: disminución.", r"$1-0{,}93=0{,}07$."],
             resultado=r"\ro{disminución de un $7\%$}"),
    ],
    error_frecuente=r"Multiplicar por $0{,}15$ para aumentar un $15\%$: eso da solo el aumento, no el nuevo valor.",
    consejo=r"El factor de cambio te da el resultado en un solo paso.",
)

B["2M-ALG-EXP-02"] = dict(
    objetivo="Modelar un cambio porcentual repetido mediante una potencia.",
    explicacion=[
        r"Si una cantidad cambia el \textbf{mismo porcentaje en cada período} (cada año, mes u hora), se multiplica por el "
        r"mismo factor una y otra vez. Después de $t$ períodos, el factor se aplicó $t$ veces: aparece una potencia.",
        r"La cantidad después de $t$ períodos es $f(t)=C\left(1+\dfrac{r}{100}\right)^t$, donde $C$ es la cantidad inicial.",
        r"Por eso dos aumentos sucesivos del $10\%$ no equivalen a un aumento del $20\%$: $1{,}1^2=1{,}21$, es decir, un $21\%$.",
    ],
    definiciones=[dict(titulo="Cambio repetido", contenido=r"f(t)=C\cdot\left(1+\dfrac{r}{100}\right)^t")],
    pasos=[
        r"Identifica la cantidad inicial $C$ y el factor.",
        r"Escribe $f(t)=C\cdot(\text{factor})^t$.",
        r"Reemplaza el número de períodos pedido.",
    ],
    ejemplos=[
        dict(enunciado=r"Una cantidad de $1{.}000$ crece un $10\%$ anual. Calcula su valor en los primeros $3$ años y escribe la fórmula.",
             pasos=[r"$f(1)=1{.}100$; $f(2)=1{.}100\cdot1{,}1=1{.}210$; $f(3)=1{.}210\cdot1{,}1=1{.}331$."],
             resultado=r"$f(3)=\ro{1{.}331}$ y $f(t)=1{.}000\cdot1{,}1^t$"),
        dict(enunciado=r"Una cantidad de $800$ disminuye un $25\%$ por período. Escribe la fórmula y calcula $f(2)$.",
             pasos=[r"Factor $0{,}75$: $f(t)=800\cdot0{,}75^t$.", r"$f(2)=800\cdot0{,}5625=450$."],
             resultado=r"$f(2)=\ro{450}$"),
        dict(enunciado=r"¿Dos aumentos sucesivos del $10\%$ equivalen a un aumento del $20\%$?",
             pasos=[r"$1{,}1\cdot1{,}1=1{,}21$."],
             resultado=r"\ro{no}: equivalen a un aumento del $21\%$"),
    ],
    error_frecuente=r"Sumar los porcentajes de cada período en vez de multiplicar los factores.",
    consejo=r"Calcula los primeros períodos a mano para comprobar la fórmula.",
)

B["2M-ALG-EXP-03"] = dict(
    objetivo="Describir el cambio porcentual constante en forma recursiva.",
    explicacion=[
        r"El cambio porcentual constante también se puede describir paso a paso: lo que cambia de un período al siguiente, "
        r"$f(t+1)-f(t)$, es siempre la misma fracción $a$ de la cantidad que había, $a\cdot f(t)$.",
        r"Despejando, $f(t+1)=(1+a)f(t)$: cada valor es el anterior multiplicado por el factor $1+a$. Si $a>0$ hay "
        r"crecimiento; si $a<0$, decrecimiento.",
        r"Para reconocer este tipo de cambio en una tabla, se dividen valores consecutivos: si el cociente es constante, el "
        r"cambio porcentual es constante.",
    ],
    definiciones=[dict(titulo="Forma recursiva", contenido=r"f(t+1)-f(t)=a\cdot f(t)\quad\Longleftrightarrow\quad f(t+1)=(1+a)\cdot f(t)")],
    pasos=[
        r"Identifica $a$ (la fracción de cambio) o calcula el cociente entre valores consecutivos.",
        r"El factor es $1+a$.",
        r"Calcula los valores siguientes multiplicando por el factor.",
    ],
    ejemplos=[
        dict(enunciado=r"Si $f(t+1)-f(t)=0{,}05\cdot f(t)$ y $f(0)=200$, calcula $f(1)$ y $f(2)$.",
             pasos=[r"Factor $1{,}05$.", r"$f(1)=210$; $f(2)=210\cdot1{,}05=220{,}5$."],
             resultado=r"$f(2)=\ro{220{,}5}$"),
        dict(enunciado=r"Los valores de una cantidad son $2{.}000$, $1{.}600$, $1{.}280$. Escribe la relación recursiva.",
             pasos=[r"$\dfrac{1{.}600}{2{.}000}=0{,}8$ y $\dfrac{1{.}280}{1{.}600}=0{,}8$: factor constante.", r"$a=0{,}8-1=-0{,}2$."],
             resultado=r"$f(t+1)-f(t)=\ro{-0{,}2}\cdot f(t)$: disminuye un $20\%$"),
        dict(enunciado=r"¿Tienen cambio porcentual constante los valores $100$, $120$, $140$?",
             pasos=[r"$\dfrac{120}{100}=1{,}2$ y $\dfrac{140}{120}\approx1{,}17$: no es constante.", r"Lo constante es la diferencia ($20$)."],
             resultado=r"\ro{no}: el cambio es lineal, no porcentual"),
    ],
    error_frecuente=r"Confundir crecimiento lineal (se suma lo mismo) con crecimiento porcentual (se multiplica por lo mismo).",
    consejo=r"En una tabla, divide valores consecutivos: cociente constante significa cambio porcentual constante.",
)

B["2M-ALG-EXP-04"] = dict(
    objetivo="Calcular el monto final con interés compuesto y compararlo con el interés simple.",
    explicacion=[
        r"En el \textbf{interés compuesto}, los intereses de cada período se suman al capital y, en el período siguiente, "
        r"también ganan intereses. Por eso el capital se multiplica por $1+\dfrac{i}{100}$ en cada período.",
        r"En el \textbf{interés simple}, los intereses se calculan siempre sobre el capital inicial, y se suma la misma "
        r"cantidad cada período.",
        r"Con el tiempo, el interés compuesto genera más dinero que el simple, porque crece de forma exponencial.",
    ],
    definiciones=[dict(titulo="Interés compuesto", contenido=r"M=C\cdot\left(1+\dfrac{i}{100}\right)^t")],
    pasos=[
        r"Identifica capital $C$, tasa $i$ por período y número de períodos $t$.",
        r"Calcula el factor $1+\dfrac{i}{100}$ y elévalo a $t$.",
        r"Multiplica por el capital.",
    ],
    ejemplos=[
        dict(enunciado=r"Se depositan $\$\,100{.}000$ al $10\%$ anual compuesto durante $2$ años. ¿Cuál es el monto final?",
             pasos=[r"$M=100{.}000\cdot1{,}1^2=100{.}000\cdot1{,}21$."],
             resultado=r"$M=\ro{\$\,121{.}000}$"),
        dict(enunciado=r"Con interés simple, ¿cuánto se tendría? ¿Cuánto más gana el compuesto?",
             pasos=[r"Interés anual: $10{.}000$; en $2$ años, $20{.}000$.", r"Monto simple: $120{.}000$.", r"$121{.}000-120{.}000$."],
             resultado=r"el compuesto gana \ro{$\$\,1{.}000$} más"),
        dict(enunciado=r"¿Cuánto se tendrá con $\$\,500{.}000$ al $2\%$ mensual compuesto en $3$ meses?",
             pasos=[r"$500{.}000\cdot1{,}02^3=500{.}000\cdot1{,}061208$."],
             resultado=r"\ro{$\$\,530{.}604$}"),
    ],
    error_frecuente=r"Calcular el interés compuesto como $C\cdot(1+i\cdot t)$: esa es la fórmula del interés simple.",
    consejo=r"La tasa y los períodos deben estar en la misma unidad de tiempo.",
)

B["2M-ALG-EXP-05"] = dict(
    objetivo="Reconocer funciones de crecimiento y decrecimiento exponencial.",
    explicacion=[
        r"La función $f(t)=C\cdot b^t$, con $C>0$, $b>0$ y $b\neq1$, modela el cambio porcentual constante. $C$ es el valor "
        r"inicial ($f(0)=C$) y $b$ es el factor de cambio.",
        r"Si $b>1$, es un \textbf{crecimiento exponencial}: la cantidad aumenta un $(b-1)\cdot100\%$ por período. Si $0<b<1$, "
        r"es un \textbf{decrecimiento exponencial}: disminuye un $(1-b)\cdot100\%$.",
        r"A la larga, un crecimiento exponencial supera a cualquier crecimiento lineal, aunque al principio sea más lento.",
    ],
    definiciones=[dict(titulo="Función exponencial", contenido=r"f(t)=C\cdot b^t\qquad b>1:\ \text{crece}\qquad 0<b<1:\ \text{decrece}")],
    pasos=[
        r"Identifica $C$ y $b$.",
        r"Compara $b$ con $1$.",
        r"Calcula el porcentaje de cambio por período.",
    ],
    ejemplos=[
        dict(enunciado=r"Analiza $f(t)=500\cdot1{,}03^t$.",
             pasos=[r"$b=1{,}03>1$.", r"$1{,}03-1=0{,}03$."],
             resultado=r"\ro{crece} un $3\%$ por período, desde $500$"),
        dict(enunciado=r"Analiza $f(t)=2{.}000\cdot0{,}85^t$.",
             pasos=[r"$b=0{,}85<1$.", r"$1-0{,}85=0{,}15$."],
             resultado=r"\ro{decrece} un $15\%$ por período"),
        dict(enunciado=r"Compara $g(t)=100+50t$ con $h(t)=100\cdot1{,}5^t$ para $t=1$ y $t=6$.",
             pasos=[r"$t=1$: $g=150$ y $h=150$.", r"$t=6$: $g=400$ y $h\approx1{.}139$."],
             resultado=r"a la larga, \ro{la exponencial supera a la lineal}"),
    ],
    error_frecuente=r"Leer $0{,}85$ como «disminuye un $85\%$»: en realidad queda el $85\%$ y disminuye el $15\%$.",
    consejo=r"El factor indica cuánto \textbf{queda}; el cambio es la distancia entre el factor y $1$.",
)

B["2M-ALG-EXP-06"] = dict(
    objetivo="Resolver problemas de cambio porcentual constante.",
    explicacion=[
        r"Aplica los cuatro pasos: \textbf{1)} identificar qué se pregunta, \textbf{2)} reconocer los datos útiles, "
        r"\textbf{3)} plantear una estrategia y llevarla a cabo, \textbf{4)} comprobar la solución.",
        r"En estos problemas, identifica la cantidad inicial, el factor de cambio por período y la cantidad de períodos; "
        r"luego aplica $f(t)=C\cdot b^t$.",
    ],
    pasos=[
        r"Determina $C$, el factor $b$ y $t$.",
        r"Calcula $C\cdot b^t$.",
        r"Redondea según el contexto y responde con unidades.",
    ],
    ejemplos=[
        dict(enunciado=r"Una ciudad de $50{.}000$ habitantes crece un $4\%$ anual. ¿Cuántos habitantes tendrá en $3$ años?",
             pasos=[r"Factor $1{,}04$.", r"$50{.}000\cdot1{,}04^3=50{.}000\cdot1{,}124864\approx56{.}243$."],
             resultado=r"\ro{unos $56{.}243$ habitantes}"),
        dict(enunciado=r"Un auto de $\$\,12{.}000{.}000$ pierde un $15\%$ de su valor cada año. ¿Cuánto valdrá en $2$ años?",
             pasos=[r"Factor $0{,}85$.", r"$12{.}000{.}000\cdot0{,}7225=8{.}670{.}000$."],
             resultado=r"\ro{$\$\,8{.}670{.}000$}"),
        dict(enunciado=r"Un precio sube un $20\%$ y luego baja un $20\%$. ¿Vuelve al valor original?",
             pasos=[r"$1{,}2\cdot0{,}8=0{,}96$."],
             resultado=r"\ro{no}: queda un $4\%$ más bajo"),
    ],
    error_frecuente=r"Pensar que subir y bajar el mismo porcentaje deja el valor igual.",
    consejo=r"Multiplica los factores para obtener el cambio total.",
)
