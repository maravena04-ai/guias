"""Teoría ampliada 4M-NUM-FIN (Matemática financiera)."""

CONTENIDO = "4M-NUM-FIN"
CARPETA = "contenido/numeros/4M/financiera"

B = {}

B["4M-NUM-FIN-01"] = dict(
    objetivo="Modelar variaciones porcentuales con factores.",
    explicacion=[
        r"Toda variación porcentual se puede expresar con un \textbf{factor}: si un valor aumenta un $r$ (en decimal), se "
        r"multiplica por $1+r$; si disminuye, por $1-r$. Así, subir un $3{,}5\%$ es multiplicar por $1{,}035$.",
        r"Las variaciones sucesivas \textbf{multiplican} sus factores, no suman sus porcentajes, porque cada cambio se aplica "
        r"sobre el valor ya modificado. Por eso una baja y un alza del mismo porcentaje no se compensan.",
    ],
    definiciones=[dict(titulo="Variaciones sucesivas", contenido=r"V_f=V_i\cdot(1+r_1)(1+r_2)\cdots(1+r_n)")],
    pasos=[
        r"Convierte cada porcentaje en factor.",
        r"Multiplica los factores.",
        r"Interpreta: factor $-1$ es la variación total.",
    ],
    ejemplos=[
        dict(enunciado=r"Un arriendo de $\$\,450{.}000$ sube un $3{,}5\%$. ¿Cuál es el nuevo valor?",
             pasos=[r"Factor $1{,}035$: $450{.}000\cdot1{,}035$."],
             resultado=r"$\ro{\$\,465{.}750}$"),
        dict(enunciado=r"Un precio tiene alzas sucesivas de $4\%$, $6\%$ y $3\%$. ¿Cuál es el alza total?",
             pasos=[r"$1{,}04\cdot1{,}06\cdot1{,}03\approx1{,}1355$.", r"No es $13\%$, porque cada alza se aplica sobre la anterior."],
             resultado=r"\ro{$+13{,}55\%$}"),
        dict(enunciado=r"Una acción baja un $20\%$. ¿Qué alza necesita para volver a su valor inicial?",
             pasos=[r"$0{,}8\cdot x=1\Rightarrow x=\dfrac{1}{0{,}8}=1{,}25$."],
             resultado=r"un alza de \ro{$25\%$}"),
    ],
    error_frecuente=r"Sumar porcentajes sucesivos o pensar que $-20\%$ se recupera con $+20\%$.",
    consejo=r"Trabaja siempre con factores: evita sumar porcentajes.",
)

B["4M-NUM-FIN-02"] = dict(
    objetivo="Calcular interés simple.",
    explicacion=[
        r"En el \textbf{interés simple}, el interés de cada período se calcula siempre sobre el \textbf{capital inicial}. "
        r"Por eso cada período se gana lo mismo y el monto crece de forma \textbf{lineal}.",
        r"La tasa y el tiempo deben estar en la misma unidad: si la tasa es mensual, el tiempo va en meses.",
    ],
    definiciones=[dict(titulo="Interés simple", contenido=r"I=C\cdot r\cdot t\qquad M=C(1+r\cdot t)")],
    pasos=[
        r"Expresa la tasa en decimal y en la unidad del tiempo.",
        r"Calcula $I=C\cdot r\cdot t$.",
        r"Si se pide el monto, suma $M=C+I$.",
    ],
    ejemplos=[
        dict(enunciado=r"Se invierten $\$\,800{.}000$ al $6\%$ anual simple durante $3$ años. ¿Cuál es el monto final?",
             pasos=[r"$r\cdot t=0{,}06\cdot3=0{,}18$.", r"$800{.}000\cdot1{,}18$."],
             resultado=r"$M=\ro{\$\,944{.}000}$"),
        dict(enunciado=r"¿Cuánto interés generan $\$\,300{.}000$ al $1{,}5\%$ mensual simple en $8$ meses?",
             pasos=[r"$300{.}000\cdot0{,}015\cdot8$."],
             resultado=r"$I=\ro{\$\,36{.}000}$"),
        dict(enunciado=r"¿En cuánto tiempo $\$\,500{.}000$ al $5\%$ anual simple ganan $\$\,100{.}000$?",
             pasos=[r"Interés anual: $500{.}000\cdot0{,}05=25{.}000$.", r"$t=\dfrac{100{.}000}{25{.}000}$."],
             resultado=r"$\ro{4}$ años"),
    ],
    error_frecuente=r"Mezclar tasa anual con tiempo en meses.",
    consejo=r"En interés simple, el interés es el mismo cada período.",
)

B["4M-NUM-FIN-03"] = dict(
    objetivo="Calcular interés compuesto.",
    explicacion=[
        r"En el \textbf{interés compuesto}, los intereses de cada período se suman al capital y en el período siguiente "
        r"también generan intereses («interés sobre interés»).",
        r"Cada período el monto se multiplica por el mismo factor $1+r$, por lo que crece de forma \textbf{exponencial}: "
        r"$M=C(1+r)^t$. Así funcionan los depósitos a plazo renovables y también las deudas impagas.",
    ],
    definiciones=[dict(titulo="Interés compuesto", contenido=r"M=C(1+r)^{t}")],
    pasos=[
        r"Identifica $C$, la tasa por período y el número de períodos.",
        r"Calcula $(1+r)^t$.",
        r"Multiplica por $C$.",
    ],
    ejemplos=[
        dict(enunciado=r"Se invierten $\$\,400{.}000$ al $6\%$ anual compuesto durante $3$ años. ¿Cuál es el monto?",
             pasos=[r"$1{,}06^3\approx1{,}191016$.", r"$400{.}000\cdot1{,}191016$."],
             resultado=r"$\ro{\$\,476{.}406}$"),
        dict(enunciado=r"Se invierte $\$\,1{.}000{.}000$ al $10\%$ anual compuesto durante $2$ años. ¿Cuánto se obtiene?",
             pasos=[r"$1{,}1^2=1{,}21$.", r"Año 1: $1{.}100{.}000$; año 2: $1{.}100{.}000\cdot1{,}1$."],
             resultado=r"$\ro{\$\,1{.}210{.}000}$"),
        dict(enunciado=r"Una deuda de $\$\,500{.}000$ al $3\%$ mensual compuesto no se paga durante $4$ meses. ¿Cuánto se debe?",
             pasos=[r"$500{.}000\cdot1{,}03^4$."],
             resultado=r"$\approx\ro{\$\,562{.}754}$"),
    ],
    error_frecuente=r"Multiplicar $r\cdot t$ como en el interés simple.",
    consejo=r"Compuesto: el exponente es el número de períodos.",
)

B["4M-NUM-FIN-04"] = dict(
    objetivo="Comparar interés simple e interés compuesto.",
    explicacion=[
        r"En el \textbf{simple}, el interés se calcula siempre sobre el capital inicial (crecimiento lineal). En el "
        r"\textbf{compuesto}, se calcula sobre el monto acumulado (crecimiento exponencial).",
        r"En un solo período ambos coinciden. Con más de un período, el compuesto siempre da más, y la diferencia crece con "
        r"el tiempo.",
    ],
    definiciones=[dict(titulo="Comparación", contenido=r"M_s=C(1+r\cdot t)\qquad M_c=C(1+r)^t")],
    pasos=[
        r"Calcula el monto con cada fórmula.",
        r"Resta para obtener la diferencia.",
        r"Interpreta.",
    ],
    ejemplos=[
        dict(enunciado=r"Compara el monto de $\$\,1{.}000{.}000$ al $5\%$ anual durante $3$ años con interés simple y compuesto.",
             pasos=[r"Simple: $1{.}000{.}000\cdot1{,}15$.", r"Compuesto: $1{.}000{.}000\cdot1{,}05^3$."],
             resultado=r"simple $\ro{\$\,1{.}150{.}000}$; compuesto $\ro{\$\,1{.}157{.}625}$"),
        dict(enunciado=r"Con $\$\,400{.}000$ al $6\%$ durante $3$ años, ¿cuánto más da el interés compuesto?",
             pasos=[r"Simple: $472{.}000$; compuesto: $476{.}406$."],
             resultado=r"$\ro{\$\,4{.}406}$ más"),
        dict(enunciado=r"¿En qué caso dan lo mismo el interés simple y el compuesto?",
             pasos=[r"Con $t=1$: $C(1+r)=C(1+r)^1$."],
             resultado=r"con \ro{un solo período}"),
    ],
    error_frecuente=r"Pensar que la diferencia es constante: crece cada año.",
    consejo=r"Lineal contra exponencial: a largo plazo, el compuesto se aleja mucho.",
)

B["4M-NUM-FIN-05"] = dict(
    objetivo="Calcular montos con distintos períodos de capitalización.",
    explicacion=[
        r"Muchas tasas se informan como anuales, pero los intereses se capitalizan (se suman al capital) varias veces al "
        r"año: mensual, trimestral o semestralmente.",
        r"Si la tasa anual $r$ se capitaliza $n$ veces al año, se usa la tasa de cada período $\dfrac rn$ durante $n\cdot t$ "
        r"períodos. Mientras más frecuente es la capitalización, mayor es el monto.",
    ],
    definiciones=[dict(titulo="Capitalización", contenido=r"M=C\left(1+\dfrac{r}{n}\right)^{n\cdot t}")],
    pasos=[
        r"Divide la tasa anual por $n$.",
        r"Multiplica los años por $n$.",
        r"Aplica la fórmula del interés compuesto.",
    ],
    ejemplos=[
        dict(enunciado=r"Se invierte $\$\,1{.}000{.}000$ al $12\%$ anual capitalizable mensualmente durante $2$ años. ¿Cuál es el monto?",
             pasos=[r"Tasa mensual $1\%$; $24$ períodos.", r"$1{.}000{.}000\cdot1{,}01^{24}$."],
             resultado=r"$\approx\ro{\$\,1{.}269{.}735}$"),
        dict(enunciado=r"Se invierten $\$\,500{.}000$ al $6\%$ anual capitalizable semestralmente durante $3$ años. ¿Cuál es el monto?",
             pasos=[r"Tasa semestral $3\%$; $6$ períodos."],
             resultado=r"$500{.}000\cdot1{,}03^{6}\approx\ro{\$\,597{.}026}$"),
        dict(enunciado=r"Se invierte $\$\,1{.}000{.}000$ al $8\%$ anual capitalizable trimestralmente durante $1$ año. ¿Rinde más que el $8\%$ anual?",
             pasos=[r"$1{.}000{.}000\cdot1{,}02^4\approx1{.}082{.}432$.", r"Con capitalización anual: $1{.}080{.}000$."],
             resultado=r"\ro{sí}: $\$\,1{.}082{.}432$"),
    ],
    error_frecuente=r"Usar la tasa anual completa en cada mes.",
    consejo=r"Tasa y número de períodos siempre en la misma unidad.",
)

B["4M-NUM-FIN-06"] = dict(
    objetivo="Calcular tasas equivalentes y la tasa efectiva anual.",
    explicacion=[
        r"Dos tasas son \textbf{equivalentes} si producen el mismo monto en el mismo tiempo. Una tasa mensual $i$ equivale a "
        r"la tasa anual $r$ que cumple $1+r=(1+i)^{12}$, porque los intereses mensuales se capitalizan.",
        r"Por eso $1\%$ mensual no es $12\%$ anual, sino algo más. La \textbf{tasa efectiva anual} permite comparar ofertas "
        r"con distintos períodos.",
    ],
    definiciones=[dict(titulo="Tasas equivalentes", contenido=r"1+r_{\text{anual}}=(1+i_{\text{mensual}})^{12}\qquad i_{\text{mensual}}=\sqrt[12]{1+r_{\text{anual}}}-1")],
    pasos=[
        r"Escribe el factor del período.",
        r"Elévalo (o saca raíz) según la cantidad de períodos.",
        r"Resta $1$ y expresa en porcentaje.",
    ],
    ejemplos=[
        dict(enunciado=r"¿A qué tasa anual equivale un $1\%$ mensual?",
             pasos=[r"$1{,}01^{12}-1\approx0{,}1268$."],
             resultado=r"$\approx\ro{12{,}68\%}$ anual, no $12\%$"),
        dict(enunciado=r"¿A qué tasa anual equivale un $1{,}5\%$ mensual?",
             pasos=[r"$1{,}015^{12}-1$."],
             resultado=r"$\approx\ro{19{,}56\%}$ anual"),
        dict(enunciado=r"¿Qué tasa mensual equivale a un $10\%$ anual?",
             pasos=[r"$\sqrt[12]{1{,}1}-1$."],
             resultado=r"$\approx\ro{0{,}80\%}$ mensual"),
    ],
    error_frecuente=r"Multiplicar la tasa mensual por $12$.",
    consejo=r"Para comparar ofertas, llévalas todas a tasa efectiva anual.",
)

B["4M-NUM-FIN-07"] = dict(
    objetivo="Calcular el tiempo o la tasa en el interés compuesto.",
    explicacion=[
        r"En $M=C(1+r)^t$ la incógnita puede estar en el exponente o en la base.",
        r"Para despejar el \textbf{tiempo} se aplican logaritmos, porque el tiempo está en el exponente. Para despejar la "
        r"\textbf{tasa} se saca raíz $t$-ésima, porque la tasa está en la base.",
        r"Una aproximación útil es la \textbf{regla del 72}: el tiempo para duplicar un capital es aproximadamente "
        r"$\dfrac{72}{\text{tasa en }\%}$.",
    ],
    definiciones=[dict(titulo="Despejes", contenido=r"t=\dfrac{\log\left(\frac{M}{C}\right)}{\log(1+r)}\qquad r=\left(\dfrac{M}{C}\right)^{\frac{1}{t}}-1")],
    pasos=[
        r"Calcula el cociente $\dfrac MC$.",
        r"Para el tiempo, usa logaritmos; para la tasa, raíces.",
        r"Interpreta en la unidad de los períodos.",
    ],
    ejemplos=[
        dict(enunciado=r"¿Cuánto tarda en duplicarse un capital al $6\%$ anual compuesto?",
             pasos=[r"$1{,}06^t=2\Rightarrow t=\dfrac{\log2}{\log1{,}06}$."],
             resultado=r"$\approx\ro{11{,}9}$ años"),
        dict(enunciado=r"¿Qué tasa anual permite duplicar un capital en $10$ años?",
             pasos=[r"$(1+r)^{10}=2\Rightarrow r=2^{1/10}-1$."],
             resultado=r"$\approx\ro{7{,}18\%}$"),
        dict(enunciado=r"Estima con la regla del 72 cuánto tarda en duplicarse un capital al $6\%$ y compáralo con el valor exacto.",
             pasos=[r"$\dfrac{72}{6}=12$; el exacto es $11{,}9$."],
             resultado=r"$\approx\ro{12}$ años: muy buena aproximación"),
    ],
    error_frecuente=r"Dividir $M$ por $C$ y luego por $r$, como si fuera lineal.",
    consejo=r"Tiempo en el exponente: logaritmo.",
)

B["4M-NUM-FIN-08"] = dict(
    objetivo="Calcular el valor presente y comparar dineros en fechas distintas.",
    explicacion=[
        r"Un peso hoy vale más que un peso en el futuro, porque hoy se puede invertir. El \textbf{valor presente} es el "
        r"capital que hoy, invertido a una tasa $r$, alcanza un monto $M$ en $t$ períodos.",
        r"Se obtiene despejando $C$ del interés compuesto. Permite comparar dineros recibidos en fechas distintas llevándolos "
        r"todos a hoy.",
    ],
    definiciones=[dict(titulo="Valor presente", contenido=r"C=\dfrac{M}{(1+r)^t}=M(1+r)^{-t}")],
    pasos=[
        r"Identifica el monto futuro, la tasa y el tiempo.",
        r"Divide por $(1+r)^t$.",
        r"Compara con otras opciones en la misma fecha.",
    ],
    ejemplos=[
        dict(enunciado=r"¿Cuánto hay que invertir hoy al $5\%$ anual para tener $\$\,1{.}000{.}000$ en $3$ años?",
             pasos=[r"$C=\dfrac{1{.}000{.}000}{1{,}05^3}$."],
             resultado=r"$\approx\ro{\$\,863{.}838}$"),
        dict(enunciado=r"¿Cuánto valen hoy $\$\,2{.}000{.}000$ que se recibirán en $4$ años, si la tasa es $6\%$ anual?",
             pasos=[r"$\dfrac{2{.}000{.}000}{1{,}06^4}$."],
             resultado=r"$\approx\ro{\$\,1{.}584{.}187}$"),
        dict(enunciado=r"¿Qué conviene: $\$\,1{.}000{.}000$ hoy o $\$\,1{.}100{.}000$ en $2$ años, si la tasa es $6\%$ anual?",
             pasos=[r"Valor presente de la segunda: $\dfrac{1{.}100{.}000}{1{,}06^2}\approx978{.}996$.", r"Es menor que $1{.}000{.}000$."],
             resultado=r"conviene recibirlo \ro{hoy}"),
    ],
    error_frecuente=r"Comparar montos de fechas distintas sin llevarlos a la misma fecha.",
    consejo=r"Para comparar, trae todo a hoy.",
)

B["4M-NUM-FIN-09"] = dict(
    objetivo="Calcular el monto de un ahorro periódico.",
    explicacion=[
        r"Si se deposita una cantidad fija $A$ al final de cada período a una tasa $i$, cada depósito gana intereses durante "
        r"un tiempo distinto: el primero, $n-1$ períodos; el último, ninguno.",
        r"Al sumar todos los montos se obtiene una suma geométrica, cuyo resultado es la fórmula del ahorro periódico. El "
        r"monto final supera lo depositado gracias a los intereses.",
    ],
    definiciones=[dict(titulo="Ahorro periódico", contenido=r"M=A\cdot\dfrac{(1+i)^n-1}{i}")],
    pasos=[
        r"Identifica el depósito $A$, la tasa por período $i$ y el número de depósitos $n$.",
        r"Calcula $(1+i)^n$.",
        r"Aplica la fórmula (o despeja $A$ si se conoce $M$).",
    ],
    ejemplos=[
        dict(enunciado=r"Se depositan $\$\,50{.}000$ mensuales al $0{,}5\%$ mensual durante $12$ meses. ¿Cuánto se acumula?",
             pasos=[r"$M=50{.}000\cdot\dfrac{1{,}005^{12}-1}{0{,}005}$.", r"Se depositaron $\$\,600{.}000$."],
             resultado=r"$\approx\ro{\$\,616{.}778}$"),
        dict(enunciado=r"Se depositan $\$\,100{.}000$ anuales al $4\%$ durante $5$ años. ¿Cuánto se acumula?",
             pasos=[r"$100{.}000\cdot\dfrac{1{,}04^5-1}{0{,}04}$."],
             resultado=r"$\approx\ro{\$\,541{.}632}$"),
        dict(enunciado=r"¿Cuánto hay que depositar cada mes, al $0{,}5\%$ mensual, para juntar $\$\,2{.}000{.}000$ en $24$ meses?",
             pasos=[r"$A=\dfrac{2{.}000{.}000\cdot0{,}005}{1{,}005^{24}-1}$."],
             resultado=r"$\approx\ro{\$\,78{.}641}$ al mes"),
    ],
    error_frecuente=r"Aplicar el interés compuesto a la suma total de depósitos, como si se hubiera depositado todo al inicio.",
    consejo=r"Compara siempre con lo depositado: la diferencia son los intereses.",
)

B["4M-NUM-FIN-10"] = dict(
    objetivo="Calcular la cuota de un crédito y su costo total.",
    explicacion=[
        r"Un crédito de capital $C$ a una tasa $i$ por período, pagado en $n$ cuotas iguales, tiene una cuota tal que el "
        r"valor presente de todas las cuotas es igual al capital prestado.",
        r"El \textbf{costo total} es la suma de las cuotas, y los \textbf{intereses} pagados son la diferencia entre ese "
        r"costo y el capital. Mientras más cuotas, menor la cuota pero mayor el costo total.",
    ],
    definiciones=[dict(titulo="Crédito en cuotas", contenido=r"\text{Cuota}=\dfrac{C\cdot i}{1-(1+i)^{-n}}\qquad\text{Intereses}=n\cdot\text{Cuota}-C")],
    pasos=[
        r"Identifica $C$, $i$ y $n$.",
        r"Calcula la cuota.",
        r"Calcula el costo total y los intereses.",
    ],
    ejemplos=[
        dict(enunciado=r"Un crédito de $\$\,1{.}000{.}000$ al $2\%$ mensual se paga en $12$ cuotas. Calcula la cuota y el costo total.",
             pasos=[r"$\dfrac{1{.}000{.}000\cdot0{,}02}{1-1{,}02^{-12}}\approx94{.}560$.", r"$12\cdot94{.}560$."],
             resultado=r"cuota $\approx\ro{\$\,94{.}560}$; total $\approx\ro{\$\,1{.}134{.}715}$"),
        dict(enunciado=r"Un crédito de $\$\,3{.}000{.}000$ al $1{,}5\%$ mensual se paga en $24$ cuotas. ¿Cuánto se paga en intereses?",
             pasos=[r"Cuota $\approx149{.}772$.", r"$24\cdot149{.}772-3{.}000{.}000$."],
             resultado=r"$\approx\ro{\$\,594{.}535}$"),
        dict(enunciado=r"Un crédito automotriz de $\$\,10{.}000{.}000$ al $0{,}9\%$ mensual se paga en $48$ cuotas. Calcula la cuota.",
             pasos=[r"$\dfrac{10{.}000{.}000\cdot0{,}009}{1-1{,}009^{-48}}$."],
             resultado=r"$\approx\ro{\$\,257{.}485}$"),
    ],
    error_frecuente=r"Calcular la cuota dividiendo el capital por el número de cuotas, sin intereses.",
    consejo=r"Mira el costo total, no solo la cuota.",
)

B["4M-NUM-FIN-11"] = dict(
    objetivo="Comparar créditos usando el costo total y la CAE.",
    explicacion=[
        r"Para comparar créditos no basta con la cuota: una cuota baja suele significar más cuotas y un costo total mayor.",
        r"En Chile, la \textbf{CAE} (carga anual equivalente) resume en una tasa anual todos los costos del crédito, "
        r"incluidos seguros y comisiones. Para el mismo monto y plazo, el crédito con menor CAE es el más barato.",
    ],
    definiciones=[dict(titulo="Comparación", contenido=r"\text{Costo total}=n\cdot\text{Cuota}+\text{gastos}\qquad\text{a menor CAE, crédito más barato}")],
    pasos=[
        r"Calcula el costo total de cada opción.",
        r"Compara la CAE si se informa.",
        r"Considera también si la cuota es pagable.",
    ],
    ejemplos=[
        dict(enunciado=r"Por $\$\,1{.}000{.}000$ se ofrecen $12$ cuotas de $\$\,95{.}000$ o $24$ cuotas de $\$\,52{.}000$. ¿Cuál es más barata?",
             pasos=[r"$12\cdot95{.}000=1{.}140{.}000$.", r"$24\cdot52{.}000=1{.}248{.}000$."],
             resultado=r"la de \ro{$12$ cuotas}, aunque su cuota sea mayor"),
        dict(enunciado=r"Los créditos A y B son por el mismo monto y plazo; A tiene CAE $28\%$ y B, CAE $22\%$. ¿Cuál conviene?",
             pasos=[r"La CAE incluye todos los costos."],
             resultado=r"conviene \ro{B}"),
        dict(enunciado=r"Un crédito tiene tasa $1{,}5\%$ mensual y además cobra un seguro de $\$\,3{.}000$ mensuales. ¿Es su costo real el que indica la tasa?",
             pasos=[r"El seguro se suma a cada cuota."],
             resultado=r"\ro{no}: su costo efectivo es mayor"),
    ],
    error_frecuente=r"Elegir el crédito solo por la cuota más baja.",
    consejo=r"Pide siempre la CAE y el costo total.",
)

B["4M-NUM-FIN-12"] = dict(
    objetivo="Interpretar la inflación, el IPC y la UF, y calcular rentabilidades reales.",
    explicacion=[
        r"La \textbf{inflación} es el alza sostenida de precios y se mide con el \textbf{IPC} (índice de precios al "
        r"consumidor). Con inflación, el dinero pierde poder adquisitivo.",
        r"Por eso una rentabilidad nominal del $6\%$ con inflación del $4\%$ no es una ganancia real del $2\%$ exacto: se "
        r"dividen los factores. La \textbf{UF} es una unidad que se reajusta con la inflación y mantiene su poder "
        r"adquisitivo; se usa en arriendos, créditos hipotecarios y seguros.",
    ],
    definiciones=[dict(titulo="Rentabilidad real", contenido=r"r_{\text{real}}=\dfrac{1+r_{\text{nominal}}}{1+\text{inflación}}-1")],
    pasos=[
        r"Escribe los factores nominal e inflación.",
        r"Divide.",
        r"Resta $1$ e interpreta el signo.",
    ],
    ejemplos=[
        dict(enunciado=r"Un ahorro rinde $6\%$ anual y la inflación es $4\%$. ¿Cuál es la rentabilidad real?",
             pasos=[r"$\dfrac{1{,}06}{1{,}04}-1$."],
             resultado=r"$\approx\ro{1{,}92\%}$ real"),
        dict(enunciado=r"Un arriendo cuesta $12$ UF y la UF vale $\$\,39{.}000$. ¿Cuánto se paga en pesos?",
             pasos=[r"$12\cdot39{.}000$."],
             resultado=r"$\ro{\$\,468{.}000}$"),
        dict(enunciado=r"Un sueldo sube $3\%$ en un año con inflación de $5\%$. ¿Gana o pierde poder adquisitivo?",
             pasos=[r"$\dfrac{1{,}03}{1{,}05}-1$."],
             resultado=r"pierde: $\approx\ro{-1{,}9\%}$"),
    ],
    error_frecuente=r"Restar los porcentajes: la rentabilidad real es un cociente de factores.",
    consejo=r"Rentabilidad real negativa: el dinero compra menos que antes.",
)

B["4M-NUM-FIN-13"] = dict(
    objetivo="Interpretar índices económicos y calcular variaciones.",
    explicacion=[
        r"Un \textbf{índice} compara un valor con un período base, que vale $100$. Si el índice es $120$, los precios son un "
        r"$20\%$ mayores que en el año base.",
        r"La variación entre dos fechas se calcula como cociente de índices menos $1$. Para expresar un valor en «pesos del "
        r"año base» (valor real), se divide por el índice y se multiplica por $100$.",
    ],
    definiciones=[dict(titulo="Índices", contenido=r"\text{Variación}=\dfrac{\text{Índice final}}{\text{Índice inicial}}-1\qquad\text{Valor real}=\dfrac{\text{Valor nominal}}{\text{Índice}}\cdot100")],
    pasos=[
        r"Identifica los índices de cada fecha.",
        r"Divide final por inicial y resta $1$.",
        r"Para valores reales, divide por el índice y multiplica por $100$.",
    ],
    ejemplos=[
        dict(enunciado=r"El IPC pasó de $112{,}4$ a $117{,}5$ en un año. ¿Cuál fue la inflación?",
             pasos=[r"$\dfrac{117{,}5}{112{,}4}-1$."],
             resultado=r"$\approx\ro{4{,}54\%}$"),
        dict(enunciado=r"Un sueldo de $\$\,900{.}000$ se recibe cuando el índice vale $120$. ¿A cuánto equivale en pesos del año base?",
             pasos=[r"$\dfrac{900{.}000}{120}\cdot100$."],
             resultado=r"$\ro{\$\,750{.}000}$"),
        dict(enunciado=r"El índice de precios de la vivienda subió de $100$ a $145$ en $5$ años. ¿Cuál fue la variación total y la anual promedio?",
             pasos=[r"Total: $1{,}45-1$.", r"Anual: $1{,}45^{1/5}-1$, no $\dfrac{45\%}{5}$."],
             resultado=r"total $\ro{45\%}$; anual $\approx\ro{7{,}7\%}$"),
    ],
    error_frecuente=r"Restar índices y llamar a la diferencia «porcentaje»: $117{,}5-112{,}4$ no es $5{,}1\%$.",
    consejo=r"Las variaciones promedio anuales se calculan con raíces, no dividiendo.",
)

B["4M-NUM-FIN-14"] = dict(
    objetivo="Resolver problemas de decisión financiera.",
    explicacion=[
        r"Aplica los cuatro pasos: \textbf{1)} identificar qué se pregunta, \textbf{2)} identificar los datos útiles, "
        r"\textbf{3)} pensar una estrategia y llevarla a cabo, \textbf{4)} comprobar la solución.",
        r"En decisiones financieras, la estrategia clave es llevar todos los pagos a la \textbf{misma fecha} (valor presente "
        r"o futuro) antes de compararlos.",
    ],
    definiciones=[dict(titulo="Pasos", contenido=r"\text{1) Pregunta.}\ \ \text{2) Datos.}\ \ \text{3) Estrategia.}\ \ \text{4) Comprobación.}")],
    pasos=[
        r"Identifica las opciones.",
        r"Llévalas a la misma fecha.",
        r"Compara y decide.",
    ],
    ejemplos=[
        dict(enunciado=r"Un televisor cuesta $\$\,400{.}000$ al contado o $12$ cuotas de $\$\,38{.}000$. ¿Qué conviene si el dinero está ahorrado al $0{,}5\%$ mensual?",
             pasos=[r"Valor presente de las cuotas: $38{.}000\cdot\dfrac{1-1{,}005^{-12}}{0{,}005}\approx441{.}519$.", r"Es mayor que $400{.}000$."],
             resultado=r"conviene \ro{pagar al contado}"),
        dict(enunciado=r"Se deposita $\$\,1{.}000{.}000$ al $0{,}5\%$ mensual compuesto. ¿Cuánto hay después de $12$ meses y cuánto interés se ganó?",
             pasos=[r"$1{.}000{.}000\cdot1{,}005^{12}\approx1{.}061{.}678$.", r"Con interés simple serían $60{.}000$ \checkmark"],
             resultado=r"\ro{$\$\,1{.}061{.}678$}; interés \ro{$\$\,61{.}678$}"),
        dict(enunciado=r"Una deuda de tarjeta crece al $1\%$ mensual compuesto. ¿En cuántos meses se duplica si no se paga?",
             pasos=[r"$1{,}01^t=2\Rightarrow t=\dfrac{\log2}{\log1{,}01}\approx69{,}7$."],
             resultado=r"en unos \ro{$70$ meses}, casi $6$ años"),
    ],
    error_frecuente=r"Comparar la suma de las cuotas con el precio contado sin considerar la tasa.",
    consejo=r"Dinero de distintas fechas solo se compara en una misma fecha.",
)
