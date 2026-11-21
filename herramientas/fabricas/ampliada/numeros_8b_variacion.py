"""Teoría ampliada 8B-NUM-PORC (Variación porcentual)."""

CONTENIDO = "8B-NUM-PORC"
CARPETA = "contenido/numeros/8B/variacion_porcentual"

B = {}

B["8B-NUM-PORC-01"] = dict(
    objetivo="Calcular porcentajes de una cantidad usando el factor decimal.",
    explicacion=[
        r"Calcular el $p\%$ de una cantidad $C$ es multiplicarla por $\dfrac{p}{100}$. Ese número decimal se llama "
        r"\textbf{factor} del porcentaje: el $8\%$ corresponde al factor $0{,}08$, el $112\%$ al factor $1{,}12$ y el "
        r"$0{,}5\%$ al factor $0{,}005$.",
        r"Usar el factor permite resolver cualquier porcentaje con una sola multiplicación, incluso los mayores que "
        r"$100\%$ (factor mayor que $1$) o menores que $1\%$.",
    ],
    definiciones=[dict(titulo="Porcentaje como factor", contenido=r"p\%\text{ de }C=\dfrac{p}{100}\cdot C")],
    pasos=[
        r"Divide el porcentaje por $100$ para obtener el factor (corre la coma dos lugares a la izquierda).",
        r"Multiplica la cantidad por el factor.",
        r"Revisa si el resultado es razonable.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula el $8\%$ de $\$\,35{.}000$.",
             pasos=[r"Factor: $8:100=0{,}08$.", r"$0{,}08\cdot35{.}000=2{.}800$."],
             resultado=r"\ro{$\$\,2{.}800$}"),
        dict(enunciado=r"Calcula el $112\%$ de $500$.",
             pasos=[r"Factor: $1{,}12$ (mayor que $1$, el resultado supera a $500$).", r"$1{,}12\cdot500=560$."],
             resultado=r"\ro{$560$}"),
        dict(enunciado=r"Calcula el $0{,}5\%$ de $\$\,200{.}000$.",
             pasos=[r"Factor: $0{,}5:100=0{,}005$.", r"$0{,}005\cdot200{.}000=1{.}000$."],
             resultado=r"\ro{$\$\,1{.}000$}"),
    ],
    error_frecuente=r"Escribir mal el factor: el $8\%$ es $0{,}08$, no $0{,}8$ (que sería el $80\%$).",
    consejo=r"Comprueba el factor con el $10\%$: debe ser $0{,}1$. Si el tuyo tiene la coma en otro lugar, revisa.",
)

B["8B-NUM-PORC-02"] = dict(
    objetivo="Calcular el valor final después de un aumento porcentual usando el factor de aumento.",
    explicacion=[
        r"Si una cantidad aumenta en un $p\%$, al valor inicial ($100\%$) se le suma el $p\%$: el valor final es el "
        r"$(100+p)\%$ del inicial.",
        r"Por eso se puede calcular en un solo paso, multiplicando por el \textbf{factor de aumento} $1+\dfrac{p}{100}$. "
        r"Por ejemplo, un aumento del $20\%$ tiene factor $1{,}2$ y uno del $4{,}5\%$ tiene factor $1{,}045$.",
    ],
    definiciones=[dict(titulo="Aumento porcentual", contenido=r"V_f=V_i\cdot\left(1+\dfrac{p}{100}\right)")],
    pasos=[
        r"Calcula el factor de aumento: $1+\dfrac{p}{100}$.",
        r"Multiplica el valor inicial por el factor.",
        r"Comprueba calculando el aumento por separado y sumándolo.",
    ],
    ejemplos=[
        dict(enunciado=r"Un producto de $\$\,4{.}500$ sube un $20\%$. ¿Cuál es su nuevo precio?",
             pasos=[r"Factor: $1{,}2$.", r"$4{.}500\cdot1{,}2=5{.}400$.",
                    r"Comprobación: $20\%$ de $4{.}500$ es $900$ y $4{.}500+900=5{.}400$ \checkmark"],
             resultado=r"\ro{$\$\,5{.}400$}"),
        dict(enunciado=r"Un sueldo de $\$\,650{.}000$ se reajusta en $4{,}5\%$. ¿Cuál es el nuevo sueldo?",
             pasos=[r"Factor: $1{,}045$.", r"$650{.}000\cdot1{,}045=679{.}250$."],
             resultado=r"\ro{$\$\,679{.}250$}"),
        dict(enunciado=r"Una población de $12{.}000$ habitantes crece un $3\%$. ¿Cuántos habitantes tiene ahora?",
             pasos=[r"Factor: $1{,}03$.", r"$12{.}000\cdot1{,}03=12{.}360$."],
             resultado=r"\ro{$12{.}360$ habitantes}"),
    ],
    error_frecuente=r"Multiplicar solo por $0{,}2$ en un aumento del $20\%$: eso da el aumento ($900$), no el precio final.",
    consejo=r"En un aumento, el factor siempre es mayor que $1$ y el resultado mayor que el valor inicial.",
)

B["8B-NUM-PORC-03"] = dict(
    objetivo="Calcular el valor final después de una disminución porcentual usando el factor de disminución.",
    explicacion=[
        r"Si una cantidad disminuye en un $p\%$, al $100\%$ se le resta el $p\%$: queda el $(100-p)\%$ del valor inicial.",
        r"Se calcula multiplicando por el \textbf{factor de disminución} $1-\dfrac{p}{100}$, que es menor que $1$. Por "
        r"ejemplo, un descuento del $15\%$ tiene factor $0{,}85$: se paga el $85\%$ del precio.",
        r"Una disminución nunca puede superar el $100\%$ si se trata de una cantidad que se descuenta de un total: un "
        r"descuento del $100\%$ deja el precio en $0$.",
    ],
    definiciones=[dict(titulo="Disminución porcentual", contenido=r"V_f=V_i\cdot\left(1-\dfrac{p}{100}\right)")],
    pasos=[
        r"Calcula el factor de disminución: $1-\dfrac{p}{100}$.",
        r"Multiplica el valor inicial por el factor.",
        r"Comprueba restando la disminución calculada por separado.",
    ],
    ejemplos=[
        dict(enunciado=r"Un producto de $\$\,80{.}000$ tiene $15\%$ de descuento. ¿Cuánto se paga?",
             pasos=[r"Factor: $1-0{,}15=0{,}85$.", r"$80{.}000\cdot0{,}85=68{.}000$.",
                    r"Comprobación: descuento $12{.}000$; $80{.}000-12{.}000=68{.}000$ \checkmark"],
             resultado=r"\ro{$\$\,68{.}000$}"),
        dict(enunciado=r"Un estanque de $2{.}000$ L pierde el $35\%$ de su contenido. ¿Cuánto queda?",
             pasos=[r"Factor: $0{,}65$.", r"$2{.}000\cdot0{,}65=1{.}300$."],
             resultado=r"\ro{$1{.}300$ L}"),
        dict(enunciado=r"¿Qué ocurre con un precio si tiene un descuento del $100\%$?",
             pasos=[r"Factor: $1-1=0$.", r"Cualquier precio por $0$ da $0$."],
             resultado=r"queda en \ro{$\$\,0$}"),
    ],
    error_frecuente=r"Usar como factor el porcentaje de descuento: multiplicar por $0{,}15$ da lo que se descuenta, no lo "
                    r"que se paga.",
    consejo=r"Pregúntate «¿qué porcentaje queda?»: con $15\%$ de descuento queda el $85\%$.",
)

B["8B-NUM-PORC-04"] = dict(
    objetivo="Interpretar un factor de variación como aumento o disminución porcentual.",
    explicacion=[
        r"Todo factor de variación $k$ indica un cambio porcentual. Si $k>1$, hubo un \textbf{aumento} de $(k-1)\cdot100\%$. "
        r"Si $k<1$, hubo una \textbf{disminución} de $(1-k)\cdot100\%$. Si $k=1$, no hubo cambio.",
        r"Por ejemplo, multiplicar por $1{,}07$ es aumentar un $7\%$; multiplicar por $0{,}82$ es disminuir un $18\%$; "
        r"multiplicar por $2$ es aumentar un $100\%$ (duplicar).",
    ],
    definiciones=[dict(titulo="Del factor al porcentaje",
                       contenido=r"k>1:\ \text{aumento de }(k-1)\cdot100\%\qquad k<1:\ \text{disminución de }(1-k)\cdot100\%")],
    pasos=[
        r"Compara el factor con $1$.",
        r"Calcula la diferencia con $1$.",
        r"Multiplica por $100$ y escribe si es aumento o disminución.",
    ],
    ejemplos=[
        dict(enunciado=r"¿Qué variación representa el factor $1{,}07$?",
             pasos=[r"$1{,}07>1$: aumento.", r"$(1{,}07-1)\cdot100=7$."],
             resultado=r"\ro{aumento de $7\%$}"),
        dict(enunciado=r"¿Qué variación representa el factor $0{,}82$?",
             pasos=[r"$0{,}82<1$: disminución.", r"$(1-0{,}82)\cdot100=18$."],
             resultado=r"\ro{disminución de $18\%$}"),
        dict(enunciado=r"¿Qué variación representa el factor $2$? ¿Y el factor $0{,}5$?",
             pasos=[r"Factor $2$: $(2-1)\cdot100=100$, aumento de $100\%$.",
                    r"Factor $0{,}5$: $(1-0{,}5)\cdot100=50$, disminución de $50\%$."],
             resultado=r"\ro{aumento de $100\%$} (se duplica) y \ro{disminución de $50\%$} (se reduce a la mitad)"),
    ],
    error_frecuente=r"Leer el factor $1{,}07$ como un aumento del $107\%$. El $107\%$ es el valor final; el aumento es el $7\%$.",
    consejo=r"Lo que el factor tiene «sobre el $1$» es el aumento; lo que le «falta para el $1$» es la disminución.",
)

B["8B-NUM-PORC-05"] = dict(
    objetivo="Calcular la variación porcentual entre un valor inicial y uno final.",
    explicacion=[
        r"La \textbf{variación porcentual} mide cuánto cambió una cantidad \textbf{en relación con su valor inicial}. Se "
        r"calcula dividiendo la diferencia (final menos inicial) por el valor inicial y multiplicando por $100$.",
        r"El \textbf{signo} indica el tipo de cambio: positivo si aumentó, negativo si disminuyó.",
        r"Como siempre se compara con el valor \textbf{inicial}, la variación de $600$ a $800$ no es la misma que de $800$ a "
        r"$600$: en el primer caso la referencia es $600$ y en el segundo es $800$.",
    ],
    definiciones=[dict(titulo="Variación porcentual", contenido=r"\text{Variación}=\dfrac{V_f-V_i}{V_i}\cdot100\%")],
    pasos=[
        r"Identifica el valor inicial y el final.",
        r"Calcula la diferencia $V_f-V_i$ (con signo).",
        r"Divide por el valor inicial y multiplica por $100$.",
    ],
    ejemplos=[
        dict(enunciado=r"Una cantidad pasa de $500$ a $600$. ¿Cuál es su variación porcentual?",
             pasos=[r"Diferencia: $600-500=100$.", r"$\dfrac{100}{500}\cdot100=20$."],
             resultado=r"\ro{$+20\%$}"),
        dict(enunciado=r"Una cantidad pasa de $800$ a $600$. ¿Cuál es su variación porcentual?",
             pasos=[r"Diferencia: $600-800=-200$.", r"$\dfrac{-200}{800}\cdot100=-25$."],
             resultado=r"\ro{$-25\%$}"),
        dict(enunciado=r"Una cantidad pasa de $600$ a $800$. ¿Es la variación $+25\%$?",
             pasos=[r"Diferencia: $200$; referencia: $600$.", r"$\dfrac{200}{600}\cdot100\approx33{,}3$."],
             resultado=r"\ro{no}: es $\approx+33{,}3\%$, porque cambia el valor inicial"),
    ],
    error_frecuente=r"Dividir por el valor final: de $500$ a $600$, $\dfrac{100}{600}\approx16{,}7\%$ es incorrecto. La "
                    r"referencia es siempre el valor inicial.",
    consejo=r"Comprueba con el factor: $500\cdot1{,}2=600$ confirma el aumento del $20\%$.",
)

B["8B-NUM-PORC-06"] = dict(
    objetivo="Calcular el valor inicial conociendo el valor final y el porcentaje de variación.",
    explicacion=[
        r"Si se conoce el valor final y el porcentaje de variación, el valor inicial se obtiene \textbf{deshaciendo} la "
        r"multiplicación: se \textbf{divide} el valor final por el factor.",
        r"No sirve restar (o sumar) el mismo porcentaje al valor final, porque ese porcentaje se calculó sobre el valor "
        r"inicial, no sobre el final. Por ejemplo, si tras un alza del $25\%$ algo cuesta $5{.}000$, el precio original "
        r"no es $5{.}000$ menos su $25\%$.",
    ],
    definiciones=[dict(titulo="Valor inicial", contenido=r"V_i=\dfrac{V_f}{1\pm\dfrac{p}{100}}")],
    pasos=[
        r"Calcula el factor de la variación (aumento o disminución).",
        r"Divide el valor final por ese factor.",
        r"Comprueba aplicando la variación al resultado.",
    ],
    ejemplos=[
        dict(enunciado=r"Después de un alza del $25\%$, un producto cuesta $\$\,5{.}000$. ¿Cuánto costaba antes?",
             pasos=[r"Factor: $1{,}25$.", r"$V_i=5{.}000:1{,}25=4{.}000$.",
                    r"Comprobación: $4{.}000\cdot1{,}25=5{.}000$ \checkmark"],
             resultado=r"\ro{$\$\,4{.}000$}"),
        dict(enunciado=r"Con $20\%$ de descuento pagué $\$\,9{.}600$. ¿Cuál era el precio original?",
             pasos=[r"Factor: $0{,}8$.", r"$V_i=9{.}600:0{,}8=12{.}000$."],
             resultado=r"\ro{$\$\,12{.}000$}"),
        dict(enunciado=r"¿Por qué restar el $25\%$ a $\$\,5{.}000$ no da el precio anterior al alza del ejemplo 1?",
             pasos=[r"$5{.}000\cdot0{,}75=3{.}750$.", r"Pero $3{.}750\cdot1{,}25=4{.}687{,}5\neq5{.}000$."],
             resultado=r"porque el $25\%$ se calculó sobre \ro{el valor inicial}, no sobre el final"),
    ],
    error_frecuente=r"Restar el porcentaje al valor final para «volver atrás». Hay que dividir por el factor.",
    consejo=r"Plantea la ecuación $V_i\cdot\text{factor}=V_f$ y despeja $V_i$.",
)

B["8B-NUM-PORC-07"] = dict(
    objetivo="Calcular el IVA, el precio neto y el precio total de un producto.",
    explicacion=[
        r"El \textbf{IVA} (Impuesto al Valor Agregado) en Chile es el $19\%$ del \textbf{precio neto} (el precio sin "
        r"impuesto). El precio total que se paga es el neto más el IVA, es decir, el neto multiplicado por $1{,}19$.",
        r"Si se conoce el total, el neto se obtiene dividiendo por $1{,}19$, y el IVA es la diferencia entre total y neto.",
        r"Como el $19\%$ se calcula sobre el neto, el IVA representa aproximadamente el $16\%$ del total, no el $19\%$.",
    ],
    definiciones=[dict(titulo="IVA", contenido=r"\text{Total}=\text{Neto}\cdot1{,}19\qquad\text{Neto}=\dfrac{\text{Total}}{1{,}19}"
                                                r"\qquad\text{IVA}=\text{Total}-\text{Neto}")],
    pasos=[
        r"Identifica si conoces el neto o el total.",
        r"Del neto al total, multiplica por $1{,}19$; del total al neto, divide por $1{,}19$.",
        r"Calcula el IVA como la diferencia.",
    ],
    ejemplos=[
        dict(enunciado=r"Un producto tiene un precio neto de $\$\,25{.}000$. ¿Cuál es el total con IVA?",
             pasos=[r"$25{.}000\cdot1{,}19=29{.}750$.", r"IVA: $29{.}750-25{.}000=4{.}750$."],
             resultado=r"\ro{$\$\,29{.}750$}"),
        dict(enunciado=r"Una boleta indica un total de $\$\,59{.}500$. ¿Cuál es el neto y cuánto es el IVA?",
             pasos=[r"Neto: $59{.}500:1{,}19=50{.}000$.", r"IVA: $59{.}500-50{.}000=9{.}500$."],
             resultado=r"neto \ro{$\$\,50{.}000$} e IVA \ro{$\$\,9{.}500$}"),
        dict(enunciado=r"¿Qué porcentaje del total representa el IVA en el ejemplo anterior?",
             pasos=[r"$9{.}500:59{.}500\approx0{,}16$."],
             resultado=r"\ro{$\approx16\%$} del total (es el $19\%$ del neto)"),
    ],
    error_frecuente=r"Calcular el neto restando el $19\%$ del total: $59{.}500\cdot0{,}81=48{.}195$, que no es el neto "
                    r"correcto. Hay que dividir por $1{,}19$.",
    consejo=r"Comprueba: neto $\cdot1{,}19$ debe dar el total.",
)

B["8B-NUM-PORC-08"] = dict(
    objetivo="Calcular el efecto de variaciones porcentuales sucesivas multiplicando factores.",
    explicacion=[
        r"Cuando una cantidad sufre dos o más variaciones seguidas, cada una se calcula sobre el resultado de la anterior. "
        r"Por eso el efecto total se obtiene \textbf{multiplicando los factores}, no sumando los porcentajes.",
        r"Por ejemplo, un alza del $10\%$ seguida de una baja del $10\%$ da $1{,}1\cdot0{,}9=0{,}99$: el valor final es el "
        r"$99\%$ del inicial, una baja del $1\%$. Y dos alzas del $10\%$ dan $1{,}21$: un alza del $21\%$, no del $20\%$.",
    ],
    definiciones=[dict(titulo="Variaciones sucesivas",
                       contenido=r"V_f=V_i\cdot\left(1\pm\dfrac{p_1}{100}\right)\cdot\left(1\pm\dfrac{p_2}{100}\right)")],
    pasos=[
        r"Escribe el factor de cada variación.",
        r"Multiplica todos los factores.",
        r"Interpreta el factor total como un único aumento o disminución.",
    ],
    ejemplos=[
        dict(enunciado=r"Un precio sube $10\%$ y luego baja $10\%$. ¿Cuál es la variación total?",
             pasos=[r"Factores: $1{,}1$ y $0{,}9$.", r"$1{,}1\cdot0{,}9=0{,}99$."],
             resultado=r"\ro{baja $1\%$}"),
        dict(enunciado=r"Un producto tiene un descuento de $25\%$ y luego otro de $10\%$. ¿Cuál es el descuento total?",
             pasos=[r"Factores: $0{,}75$ y $0{,}9$.", r"$0{,}75\cdot0{,}9=0{,}675$: se paga el $67{,}5\%$."],
             resultado=r"\ro{descuento total de $32{,}5\%$} (no $35\%$)"),
        dict(enunciado=r"Un arriendo sube $10\%$ dos años seguidos. ¿Cuánto subió en total?",
             pasos=[r"$1{,}1\cdot1{,}1=1{,}21$."],
             resultado=r"\ro{alza total de $21\%$} (no $20\%$)"),
    ],
    error_frecuente=r"Sumar los porcentajes: $25\%+10\%=35\%$ de descuento es incorrecto, porque el segundo descuento se "
                    r"aplica sobre un precio ya rebajado.",
    consejo=r"Prueba con $\$\,100$: después de los cambios, el resultado te dice directamente el porcentaje total.",
)

B["8B-NUM-PORC-09"] = dict(
    objetivo="Calcular interés simple, monto final y tasa de interés.",
    explicacion=[
        r"Cuando se deposita o se presta un \textbf{capital} $C$, se cobra o se gana un \textbf{interés}. En el "
        r"\textbf{interés simple}, el interés se calcula siempre sobre el capital inicial, así que es el \textbf{mismo en "
        r"cada período}.",
        r"Si la tasa es $r\%$ por período y pasan $t$ períodos, el interés total es $I=C\cdot\dfrac{r}{100}\cdot t$ y el "
        r"\textbf{monto} final es $M=C+I$. La tasa y el tiempo deben estar en la misma unidad (anual con años, mensual con meses).",
    ],
    definiciones=[dict(titulo="Interés simple", contenido=r"I=C\cdot\dfrac{r}{100}\cdot t\qquad\qquad M=C+I")],
    pasos=[
        r"Identifica el capital, la tasa y el tiempo (en la misma unidad).",
        r"Calcula el interés de un período y multiplícalo por la cantidad de períodos.",
        r"Suma el interés al capital para obtener el monto.",
    ],
    ejemplos=[
        dict(enunciado=r"Se depositan $\$\,500{.}000$ al $4\%$ anual simple durante $3$ años. Calcula el interés y el monto.",
             pasos=[r"Interés anual: $500{.}000\cdot0{,}04=20{.}000$.", r"En $3$ años: $3\cdot20{.}000=60{.}000$.",
                    r"Monto: $500{.}000+60{.}000=560{.}000$."],
             resultado=r"$I=\ro{\$\,60{.}000}$ y $M=\ro{\$\,560{.}000}$"),
        dict(enunciado=r"Un préstamo de $\$\,200{.}000$ cobra $2\%$ mensual simple por $6$ meses. ¿Cuánto se paga de interés?",
             pasos=[r"Interés mensual: $200{.}000\cdot0{,}02=4{.}000$.", r"$6\cdot4{.}000=24{.}000$."],
             resultado=r"\ro{$\$\,24{.}000$}"),
        dict(enunciado=r"¿Qué tasa anual simple produce $\$\,30{.}000$ de interés a un capital de $\$\,250{.}000$ en $2$ años?",
             pasos=[r"Interés por año: $30{.}000:2=15{.}000$.", r"$r=\dfrac{15{.}000}{250{.}000}\cdot100=6$."],
             resultado=r"\ro{$6\%$ anual}"),
    ],
    error_frecuente=r"Mezclar unidades de tiempo: una tasa del $2\%$ mensual durante $1$ año son $12$ períodos, no $1$.",
    consejo=r"Calcula primero el interés de un solo período: luego solo multiplicas.",
)

B["8B-NUM-PORC-10"] = dict(
    objetivo="Calcular el crecimiento de un ahorro cuando el interés se suma cada año (interés compuesto).",
    explicacion=[
        r"En una cuenta de ahorro, el interés de cada año normalmente se \textbf{suma al capital}, y al año siguiente se gana "
        r"interés sobre ese total. Así, cada año el dinero se multiplica por el \textbf{mismo factor} $1+\dfrac{r}{100}$.",
        r"Después de $t$ años, el monto es $M=C\cdot\left(1+\dfrac{r}{100}\right)^t$. Este interés se llama "
        r"\textbf{compuesto} y siempre da más que el interés simple a la misma tasa, porque se gana «interés sobre el interés».",
    ],
    definiciones=[dict(titulo="Interés compuesto", contenido=r"M=C\cdot\left(1+\dfrac{r}{100}\right)^{t}")],
    pasos=[
        r"Calcula el factor anual $1+\dfrac{r}{100}$.",
        r"Multiplica el capital por el factor tantas veces como años (o eleva el factor al número de años).",
        r"Resta el capital si se pide solo el interés ganado.",
    ],
    ejemplos=[
        dict(enunciado=r"Se ahorran $\$\,100{.}000$ al $10\%$ anual compuesto. ¿Cuánto se gana en $2$ años?",
             pasos=[r"Año $1$: $100{.}000\cdot1{,}1=110{.}000$.", r"Año $2$: $110{.}000\cdot1{,}1=121{.}000$.",
                    r"Ganancia: $121{.}000-100{.}000=21{.}000$ (con interés simple serían $20{.}000$)."],
             resultado=r"\ro{$\$\,21{.}000$}"),
        dict(enunciado=r"Se ahorran $\$\,200{.}000$ al $5\%$ anual compuesto. ¿Cuánto hay después de $3$ años?",
             pasos=[r"$200{.}000\cdot1{,}05^3$.", r"$200{.}000\to210{.}000\to220{.}500\to231{.}525$."],
             resultado=r"\ro{$\$\,231{.}525$}"),
        dict(enunciado=r"¿Cuánto hay después de $2$ años si se ahorran $\$\,500{.}000$ al $2\%$ anual compuesto?",
             pasos=[r"$500{.}000\cdot1{,}02=510{.}000$.", r"$510{.}000\cdot1{,}02=520{.}200$."],
             resultado=r"\ro{$\$\,520{.}200$}"),
    ],
    error_frecuente=r"Calcular el interés de todos los años sobre el capital inicial: eso es interés simple, y da menos "
                    r"que el interés compuesto.",
    consejo=r"Haz una tabla año a año: verás que el interés de cada año es un poco mayor que el del anterior.",
)

B["8B-NUM-PORC-11"] = dict(
    objetivo="Calcular variaciones porcentuales a partir de datos en tablas y gráficos.",
    explicacion=[
        r"En tablas y gráficos con datos de varios períodos se puede calcular la variación de un período al siguiente. Cada "
        r"variación se calcula respecto del valor \textbf{anterior} (el inicial de ese tramo).",
        r"La variación total entre el primer y el último período \textbf{no} es la suma de las variaciones parciales: se "
        r"calcula directamente con el primer y el último valor (o multiplicando los factores).",
    ],
    definiciones=[dict(titulo="Variación entre períodos",
                       contenido=r"\text{variación}=\dfrac{V_{\text{final}}-V_{\text{inicial}}}{V_{\text{inicial}}}\cdot100\%")],
    pasos=[
        r"Lee los valores de los dos períodos que se comparan.",
        r"Calcula la variación respecto del período anterior.",
        r"Para la variación total, usa el primer y el último valor.",
    ],
    ejemplos=[
        dict(enunciado=r"Las ventas de una tienda fueron $120$ en 2022 y $150$ en 2023. ¿Cuál fue la variación?",
             pasos=[r"$\dfrac{150-120}{120}=\dfrac{30}{120}=0{,}25$."],
             resultado=r"\ro{$+25\%$}"),
        dict(enunciado=r"Las ventas fueron $150$ en 2023 y $135$ en 2024. ¿Cuál fue la variación?",
             pasos=[r"$\dfrac{135-150}{150}=\dfrac{-15}{150}=-0{,}1$."],
             resultado=r"\ro{$-10\%$}"),
        dict(enunciado=r"En 2025 las ventas fueron $162$. Calcula la variación de 2024 a 2025 y de 2022 a 2025.",
             pasos=[r"2024 a 2025: $\dfrac{162-135}{135}=0{,}2$, es decir, $+20\%$.",
                    r"2022 a 2025: $\dfrac{162-120}{120}=0{,}35$, es decir, $+35\%$.",
                    r"Comprobación con factores: $1{,}25\cdot0{,}9\cdot1{,}2=1{,}35$ \checkmark"],
             resultado=r"\ro{$+20\%$} y \ro{$+35\%$}"),
    ],
    error_frecuente=r"Sumar las variaciones parciales para obtener la total. A veces coincide por casualidad, pero en "
                    r"general no: hay que multiplicar factores o usar los valores extremos.",
    consejo=r"Marca en el gráfico cuál es el valor de referencia de cada tramo antes de calcular.",
)

B["8B-NUM-PORC-12"] = dict(
    objetivo="Resolver problemas de variación porcentual siguiendo cuatro pasos.",
    explicacion=[
        r"Para resolver un problema conviene seguir cuatro pasos: \textbf{1)} identificar qué se pregunta, \textbf{2)} "
        r"identificar los datos útiles, \textbf{3)} pensar una estrategia y llevarla a cabo, y \textbf{4)} comprobar la "
        r"solución.",
        r"En variación porcentual, la estrategia casi siempre es escribir el \textbf{factor} de cada cambio y multiplicar. "
        r"Si se conoce el resultado y se busca el inicio, se divide por el factor.",
    ],
    pasos=[
        r"Identifica qué se pregunta y el valor de referencia.",
        r"Escribe el factor de cada variación.",
        r"Multiplica (o divide) y redondea si corresponde.",
        r"Comprueba y responde con una oración.",
    ],
    ejemplos=[
        dict(enunciado=r"Una polera de $\$\,15{.}990$ tiene $20\%$ de descuento y además se paga con un cupón de $10\%$ "
                       r"adicional. ¿Cuánto se paga?",
             pasos=[r"Factores: $0{,}8$ y $0{,}9$.", r"$15{.}990\cdot0{,}8\cdot0{,}9=15{.}990\cdot0{,}72=11{.}512{,}8$.",
                    r"Se redondea al peso."],
             resultado=r"se pagan \ro{$\$\,11{.}513$}"),
        dict(enunciado=r"Un celular cuesta $\$\,200{.}000$. En diciembre sube un $10\%$ y en enero baja un $10\%$. ¿Cuánto "
                       r"cuesta en enero? ¿Volvió a su precio original?",
             pasos=[r"$200{.}000\cdot1{,}1=220{.}000$; $220{.}000\cdot0{,}9=198{.}000$.",
                    r"Comprobación: $200{.}000\cdot0{,}99=198{.}000$ \checkmark"],
             resultado=r"cuesta \ro{$\$\,198{.}000$}: \ro{no} vuelve al original"),
        dict(enunciado=r"Un sueldo aumentó un $6\%$ y ahora es $\$\,742{.}000$. ¿Cuál era el sueldo anterior?",
             pasos=[r"Factor: $1{,}06$.", r"$742{.}000:1{,}06=700{.}000$.", r"Comprobación: $700{.}000\cdot1{,}06=742{.}000$ \checkmark"],
             resultado=r"\ro{$\$\,700{.}000$}"),
    ],
    error_frecuente=r"Sumar los descuentos ($20\%+10\%=30\%$) en lugar de multiplicar los factores. El descuento real es "
                    r"del $28\%$.",
    consejo=r"Antes de responder, verifica si el resultado debe ser mayor o menor que el valor inicial.",
)
