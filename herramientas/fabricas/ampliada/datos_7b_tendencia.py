"""Teoría ampliada 7B-EST-MTC (Medidas de tendencia central y rango)."""

CONTENIDO = "7B-EST-MTC"
CARPETA = "contenido/datos/7B/tendencia"

B = {}

B["7B-EST-MTC-01"] = dict(
    objetivo="Calcular e interpretar la media aritmética de un conjunto de datos.",
    explicacion=[
        r"Las \textbf{medidas de tendencia central} resumen un conjunto de datos en un solo valor representativo. La más "
        r"usada es la \textbf{media aritmética} o \textbf{promedio}, que se anota $\bar x$.",
        r"Se calcula sumando todos los datos y dividiendo por la cantidad de datos $n$. Se puede interpretar como un "
        r"\textbf{reparto equitativo}: es el valor que tendría cada dato si el total se repartiera en partes iguales.",
        r"La media no tiene por qué ser uno de los datos y puede tener decimales aunque los datos sean enteros. Siempre "
        r"queda entre el dato menor y el dato mayor.",
    ],
    definiciones=[dict(titulo="Media aritmética", contenido=r"\bar x=\dfrac{x_1+x_2+\cdots+x_n}{n}")],
    pasos=[
        r"Suma todos los datos.",
        r"Cuenta cuántos datos hay ($n$).",
        r"Divide la suma por $n$ y revisa que el resultado quede entre el menor y el mayor dato.",
        r"Interpreta el resultado en el contexto del problema.",
    ],
    ejemplos=[
        dict(enunciado=r"Cuatro amigos tienen $4$, $7$, $5$ y $8$ láminas. ¿Cuál es el promedio de láminas por persona?",
             pasos=[r"Suma: $4+7+5+8=24$ láminas.", r"Hay $n=4$ datos.",
                    r"$\bar x=\dfrac{24}{4}=6$: si juntaran sus láminas y las repartieran por igual, cada uno tendría $6$."],
             resultado=r"$\bar x=\ro{6}$ láminas"),
        dict(enunciado=r"Las notas de Diego en Matemática son $5{,}5$; $6{,}0$ y $4{,}8$. ¿Cuál es su promedio?",
             pasos=[r"Suma: $5{,}5+6{,}0+4{,}8=16{,}3$.",
                    r"$\bar x=\dfrac{16{,}3}{3}\approx5{,}43$, que redondeado a una décima es $5{,}4$."],
             resultado=r"$\bar x\approx\ro{5{,}4}$"),
        dict(enunciado=r"En cinco días se vendieron $12$, $15$, $9$, $18$ y $16$ empanadas. ¿Cuántas se vendieron en "
                       r"promedio por día?",
             pasos=[r"Suma: $12+15+9+18+16=70$.", r"$\bar x=\dfrac{70}{5}=14$.",
                    r"El resultado queda entre $9$ (menor) y $18$ (mayor), como debe ser."],
             resultado=r"\ro{$14$ empanadas} por día en promedio"),
    ],
    error_frecuente=r"Dividir por un número distinto de la cantidad de datos, por ejemplo por el dato mayor o por $10$. "
                    r"Siempre se divide por $n$, la cantidad de datos sumados.",
    consejo=r"Revisa que la media quede entre el menor y el mayor dato: si no, hay un error en la suma o en la división.",
)

B["7B-EST-MTC-02"] = dict(
    objetivo="Determinar la mediana de un conjunto de datos con cantidad par o impar de datos.",
    explicacion=[
        r"La \textbf{mediana} ($Me$) es el valor que queda en el \textbf{centro} cuando los datos se ordenan de menor a "
        r"mayor: la mitad de los datos queda a su izquierda y la otra mitad a su derecha.",
        r"Si la cantidad de datos $n$ es \textbf{impar}, hay un único dato central, que está en la posición "
        r"$\dfrac{n+1}{2}$. Si $n$ es \textbf{par}, hay dos datos centrales y la mediana es el promedio de ellos.",
        r"A diferencia de la media, la mediana casi no se ve afectada por datos muy grandes o muy pequeños, porque solo "
        r"depende del orden.",
    ],
    definiciones=[dict(titulo="Posición de la mediana",
                       contenido=r"n\text{ impar: posición }\dfrac{n+1}{2}\qquad n\text{ par: promedio de las posiciones }"
                                 r"\dfrac{n}{2}\text{ y }\dfrac{n}{2}+1")],
    pasos=[
        r"Ordena los datos de menor a mayor (sin olvidar los repetidos).",
        r"Cuenta los datos: si $n$ es impar, busca la posición $\dfrac{n+1}{2}$.",
        r"Si $n$ es par, toma los dos datos centrales y promédialos.",
    ],
    ejemplos=[
        dict(enunciado=r"Encuentra la mediana de los datos $3$, $9$, $4$, $7$ y $5$.",
             pasos=[r"Ordenados: $3$, $4$, $5$, $7$, $9$.",
                    r"$n=5$ es impar; posición central: $\dfrac{5+1}{2}=3$.",
                    r"El tercer dato es $5$: hay dos datos menores y dos mayores."],
             resultado=r"$Me=\ro{5}$"),
        dict(enunciado=r"Encuentra la mediana de los datos $12$, $8$, $15$ y $10$.",
             pasos=[r"Ordenados: $8$, $10$, $12$, $15$.",
                    r"$n=4$ es par; los centrales son el segundo y el tercero: $10$ y $12$.",
                    r"$Me=\dfrac{10+12}{2}=11$."],
             resultado=r"$Me=\ro{11}$"),
        dict(enunciado=r"Los minutos que tardan $6$ estudiantes en llegar al colegio son $20$, $15$, $35$, $15$, $10$ y $25$. "
                       r"Encuentra la mediana e interprétala.",
             pasos=[r"Ordenados: $10$, $15$, $15$, $20$, $25$, $35$ (el $15$ se escribe dos veces).",
                    r"$n=6$; los centrales son el tercero y el cuarto: $15$ y $20$.",
                    r"$Me=\dfrac{15+20}{2}=17{,}5$."],
             resultado=r"$Me=\ro{17{,}5}$ minutos: la mitad tarda menos de $17{,}5$ minutos y la otra mitad, más"),
    ],
    error_frecuente=r"Tomar el dato del medio sin ordenar. En $3, 9, 4, 7, 5$ el del medio de la lista es $4$, pero la "
                    r"mediana es $5$: primero hay que ordenar.",
    consejo=r"Después de ordenar, cuenta que tengas la misma cantidad de datos que al principio: es fácil perder un "
            r"dato repetido.",
)

B["7B-EST-MTC-03"] = dict(
    objetivo="Identificar la moda de un conjunto de datos, incluidos los casos bimodales y sin moda.",
    explicacion=[
        r"La \textbf{moda} ($Mo$) es el dato que \textbf{más se repite}, es decir, el de mayor frecuencia.",
        r"Un conjunto puede tener una moda, dos (\textbf{bimodal}) o más; y si todos los datos aparecen la misma cantidad "
        r"de veces, se dice que \textbf{no tiene moda}.",
        r"Es la única medida de tendencia central que se puede usar con variables \textbf{cualitativas}: no se puede "
        r"promediar «colores favoritos», pero sí decir cuál es el más elegido.",
    ],
    definiciones=[dict(titulo="Moda", contenido=r"Mo=\text{dato de mayor frecuencia}")],
    pasos=[
        r"Cuenta cuántas veces aparece cada dato (o lee la columna $f_i$ si están en una tabla).",
        r"Busca la mayor frecuencia.",
        r"La moda es el dato (o los datos) con esa frecuencia; si todos tienen la misma, no hay moda.",
    ],
    ejemplos=[
        dict(enunciado=r"Encuentra la moda de los datos $2$, $5$, $5$, $7$, $5$, $2$.",
             pasos=[r"Frecuencias: el $2$ aparece $2$ veces, el $5$ aparece $3$ veces y el $7$, $1$ vez.",
                    r"La mayor frecuencia es $3$, del dato $5$."],
             resultado=r"$Mo=\ro{5}$"),
        dict(enunciado=r"Encuentra la moda de los datos $1$, $1$, $3$, $3$, $6$.",
             pasos=[r"El $1$ y el $3$ aparecen $2$ veces cada uno; el $6$, solo una vez.",
                    r"Hay dos datos con la frecuencia máxima: el conjunto es bimodal."],
             resultado=r"bimodal: $Mo=\ro{1}$ y $Mo=\ro{3}$"),
        dict(enunciado=r"En una encuesta sobre la fruta favorita, $8$ eligieron manzana, $12$ plátano y $5$ naranja. "
                       r"¿Cuál es la moda? ¿Se puede calcular la media?",
             pasos=[r"La mayor frecuencia es $12$, que corresponde a plátano.",
                    r"La variable es cualitativa (nombres de frutas): no se pueden sumar ni promediar."],
             resultado=r"$Mo=$ \ro{plátano}; la media \ro{no se puede calcular}"),
    ],
    error_frecuente=r"Responder la frecuencia en vez del dato. En el primer ejemplo la moda es $5$ (el dato), no $3$ (las "
                    r"veces que aparece).",
    consejo=r"Si los datos son muchos, ordénalos o haz una tabla de frecuencias antes de buscar la moda: así no se te "
            r"escapa ninguna repetición.",
)

B["7B-EST-MTC-04"] = dict(
    objetivo="Calcular el rango e interpretarlo como una medida de dispersión de los datos.",
    explicacion=[
        r"Las medidas de tendencia central dicen dónde se ubica el centro de los datos, pero no si los datos están "
        r"\textbf{juntos} o \textbf{dispersos}. Para eso se usan las medidas de dispersión.",
        r"La más simple es el \textbf{rango}: la diferencia entre el dato mayor y el dato menor. Un rango pequeño indica "
        r"datos parecidos entre sí; uno grande, datos muy distintos.",
        r"El rango solo usa dos datos, así que un único dato muy extremo puede agrandarlo mucho.",
    ],
    definiciones=[dict(titulo="Rango", contenido=r"R=x_{\text{máx}}-x_{\text{mín}}")],
    pasos=[
        r"Identifica el dato mayor y el dato menor.",
        r"Resta: mayor menos menor (con cuidado si hay números negativos).",
        r"Interpreta: mientras mayor el rango, más dispersos están los datos.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula el rango de los datos $12$, $5$, $20$ y $9$.",
             pasos=[r"Mayor: $20$. Menor: $5$.", r"$R=20-5=15$."],
             resultado=r"$R=\ro{15}$"),
        dict(enunciado=r"En una ciudad, la temperatura mínima de un día fue $-3^\circ$C y la máxima $14^\circ$C. ¿Cuál fue "
                       r"el rango de temperaturas?",
             pasos=[r"$R=14-(-3)=14+3=17$.",
                    r"Restar un número negativo es sumar su opuesto."],
             resultado=r"$R=\ro{17^\circ\text{C}}$"),
        dict(enunciado=r"Dos cursos tienen notas con media $5{,}5$. En el 7.°A van de $5{,}0$ a $6{,}0$ y en el 7.°B, de "
                       r"$3{,}5$ a $7{,}0$. ¿Qué curso tiene resultados más parejos?",
             pasos=[r"Rango del 7.°A: $6{,}0-5{,}0=1{,}0$.",
                    r"Rango del 7.°B: $7{,}0-3{,}5=3{,}5$.",
                    r"Con la misma media, el rango menor indica notas más parecidas entre sí."],
             resultado=r"el \ro{7.°A}, con rango $1{,}0$"),
    ],
    error_frecuente=r"Restar los datos en el orden en que aparecen (el primero menos el último). El rango siempre es el "
                    r"mayor menos el menor, así que nunca es negativo.",
    consejo=r"Para comparar dos grupos no basta la media: dos cursos con igual promedio pueden ser muy distintos. "
            r"Acompaña siempre la media con el rango.",
)

B["7B-EST-MTC-05"] = dict(
    objetivo="Calcular media, mediana y moda cuando los datos están organizados en una tabla de frecuencias.",
    explicacion=[
        r"Cuando los datos vienen en una tabla de frecuencias, no hace falta escribirlos uno por uno. Para la \textbf{media} "
        r"se multiplica cada valor por su frecuencia (así se suma ese valor tantas veces como aparece) y se divide por $n$.",
        r"La \textbf{moda} es el valor con la mayor frecuencia absoluta.",
        r"Para la \textbf{mediana} se calcula la posición central y se busca con la \textbf{frecuencia acumulada}: la "
        r"mediana es el primer valor cuya $F_i$ alcanza o supera esa posición.",
    ],
    definiciones=[dict(titulo="Media en una tabla", contenido=r"\bar x=\dfrac{x_1f_1+x_2f_2+\cdots+x_kf_k}{n}")],
    pasos=[
        r"Agrega una columna $x_i\cdot f_i$ y súmala; divide por $n$ para obtener la media.",
        r"Mira la columna $f_i$: el valor con la mayor frecuencia es la moda.",
        r"Agrega la columna $F_i$, calcula la posición central y busca el primer valor que la alcanza: es la mediana.",
    ],
    ejemplos=[
        dict(enunciado=r"La tabla registra el número de hermanos de $20$ estudiantes: $x_i$: $0, 1, 2, 3$ con $f_i$: "
                       r"$4, 7, 6, 3$. Calcula la media y la moda.",
             pasos=[r"Productos $x_i f_i$: $0\cdot4=0$; $1\cdot7=7$; $2\cdot6=12$; $3\cdot3=9$.",
                    r"Suma: $0+7+12+9=28$; $\bar x=\dfrac{28}{20}=1{,}4$.",
                    r"La mayor frecuencia es $7$, que corresponde a $x=1$."],
             resultado=r"$\bar x=\ro{1{,}4}$ hermanos; $Mo=\ro{1}$"),
        dict(enunciado=r"Con la misma tabla, calcula la mediana.",
             pasos=[r"$n=20$ es par: los datos centrales están en las posiciones $10$ y $11$.",
                    r"Frecuencias acumuladas: $F=4, 11, 17, 20$.",
                    r"Las posiciones $5$ a $11$ corresponden a $x=1$ (porque $F$ pasa de $4$ a $11$), así que los datos "
                    r"$10$ y $11$ valen ambos $1$."],
             resultado=r"$Me=\ro{1}$"),
        dict(enunciado=r"En una tabla de goles por partido, $x_i$: $0, 1, 2, 3$ tienen $f_i$: $2, 5, 2, 1$. ¿Cuál es el "
                       r"promedio de goles por partido?",
             pasos=[r"$n=2+5+2+1=10$ partidos.",
                    r"$\sum x_if_i=0+5+4+3=12$ goles.",
                    r"$\bar x=\dfrac{12}{10}=1{,}2$."],
             resultado=r"\ro{$1{,}2$ goles} por partido"),
    ],
    error_frecuente=r"Sumar solo los valores $x_i$ y dividir por cuántos valores distintos hay: en el primer ejemplo daría "
                    r"$\dfrac{0+1+2+3}{4}=1{,}5$, que ignora cuántas veces aparece cada valor.",
    consejo=r"En la mediana, la posición central se calcula con $n$ (el total de datos), no con la cantidad de filas de "
            r"la tabla.",
)

B["7B-EST-MTC-06"] = dict(
    objetivo="Reconocer datos atípicos y elegir la medida de tendencia central más representativa.",
    explicacion=[
        r"Un \textbf{dato atípico} es un valor muy alejado de los demás, como un sueldo muy alto en un grupo de sueldos "
        r"normales. Puede ser un error de registro o un caso real pero excepcional.",
        r"La \textbf{media} usa todos los datos, así que un dato atípico la cambia mucho. La \textbf{mediana} depende solo "
        r"del orden, por eso casi no cambia. La \textbf{moda} no se ve afectada salvo que el atípico se repita.",
        r"Por eso, con datos atípicos (sueldos, precios de casas) se prefiere la \textbf{mediana}; para variables "
        r"cualitativas o para saber «lo más común» (la talla más vendida) se usa la \textbf{moda}; y si los datos son "
        r"parejos, la \textbf{media} es una buena representante.",
    ],
    pasos=[
        r"Revisa si hay algún dato muy alejado del resto.",
        r"Calcula media y mediana y compáralas: si son muy distintas, probablemente hay un atípico.",
        r"Elige: mediana si hay atípicos, moda para datos cualitativos o «lo más frecuente», media si los datos son parejos.",
    ],
    ejemplos=[
        dict(enunciado=r"Los datos $10$, $12$, $11$ y $13$ tienen media y mediana $11{,}5$. Se agrega el dato $60$. "
                       r"¿Cómo cambian la media y la mediana?",
             pasos=[r"Nueva media: $\dfrac{10+12+11+13+60}{5}=\dfrac{106}{5}=21{,}2$.",
                    r"Nueva mediana: ordenados $10, 11, 12, 13, 60$; el central es $12$.",
                    r"La media casi se duplicó, mientras que la mediana cambió solo de $11{,}5$ a $12$."],
             resultado=r"media: $11{,}5\to\ro{21{,}2}$; mediana: $11{,}5\to\ro{12}$"),
        dict(enunciado=r"En una pyme, cuatro trabajadores ganan $600$ mil pesos y el gerente gana $3$ millones. ¿Qué medida "
                       r"representa mejor el sueldo típico?",
             pasos=[r"Media: $\dfrac{4\cdot600+3{.}000}{5}=\dfrac{5{.}400}{5}=1{.}080$ mil pesos, que nadie gana.",
                    r"Mediana: ordenados, el dato central es $600$ mil pesos.",
                    r"El sueldo del gerente es atípico y eleva la media."],
             resultado=r"la \ro{mediana}, $600$ mil pesos"),
        dict(enunciado=r"Una tienda quiere saber qué talla de zapatilla debe tener en mayor cantidad. ¿Qué medida le sirve?",
             pasos=[r"Le interesa la talla que más se vende, no un promedio de tallas.",
                    r"La medida que indica el valor más frecuente es la moda."],
             resultado=r"la \ro{moda}"),
    ],
    error_frecuente=r"Usar siempre la media «porque es el promedio». Con un dato atípico, la media puede quedar lejos de "
                    r"casi todos los datos y no representar a nadie.",
    consejo=r"Si la media y la mediana son muy distintas, sospecha de un dato atípico y revisa si es un error de registro.",
)

B["7B-EST-MTC-07"] = dict(
    objetivo="Comparar grupos con medidas de tendencia central y rango, y resolver problemas con la media.",
    explicacion=[
        r"Para comparar dos grupos se usan juntas una medida de tendencia central (¿cuál tiene valores más altos?) y el "
        r"rango (¿cuál es más regular?). Una conclusión completa menciona ambas.",
        r"Si se conocen la media y la cantidad de datos, se conoce la \textbf{suma total}, porque $\bar x=\dfrac{\text{suma}}{n}$ "
        r"implica $\text{suma}=\bar x\cdot n$.",
        r"Con esa idea se resuelven problemas como «¿qué nota necesito para tener promedio $5{,}5$?»: se calcula la suma "
        r"necesaria y se resta lo que ya se tiene.",
    ],
    definiciones=[dict(titulo="Suma a partir de la media", contenido=r"\text{suma}=\bar x\cdot n")],
    pasos=[
        r"Escribe qué media se quiere y cuántos datos habrá en total.",
        r"Multiplica para obtener la suma necesaria.",
        r"Resta la suma de los datos conocidos: la diferencia es el dato que falta.",
        r"Comprueba calculando el promedio con el dato encontrado.",
    ],
    ejemplos=[
        dict(enunciado=r"Las notas de Sofía son $5{,}0$; $4{,}5$ y $6{,}0$. ¿Qué nota necesita en la cuarta prueba para "
                       r"terminar con promedio $5{,}5$?",
             pasos=[r"Suma necesaria con $4$ notas: $5{,}5\cdot4=22{,}0$.",
                    r"Suma actual: $5{,}0+4{,}5+6{,}0=15{,}5$.",
                    r"Nota que falta: $22{,}0-15{,}5=6{,}5$.",
                    r"Comprobación: $\dfrac{15{,}5+6{,}5}{4}=\dfrac{22}{4}=5{,}5$."],
             resultado=r"necesita un \ro{$6{,}5$}"),
        dict(enunciado=r"El promedio de $5$ números es $12$. Si se elimina el número $20$, ¿cuál es el promedio de los "
                       r"que quedan?",
             pasos=[r"Suma de los $5$ números: $12\cdot5=60$.",
                    r"Sin el $20$: suma $60-20=40$, con $4$ números.",
                    r"Nuevo promedio: $\dfrac{40}{4}=10$."],
             resultado=r"\ro{$10$}"),
        dict(enunciado=r"Dos equipos anotaron goles en $5$ partidos: A: $2, 3, 2, 3, 2$ y B: $0, 5, 1, 6, 0$. Compáralos.",
             pasos=[r"Media de A: $\dfrac{12}{5}=2{,}4$; media de B: $\dfrac{12}{5}=2{,}4$.",
                    r"Rango de A: $3-2=1$; rango de B: $6-0=6$.",
                    r"Ambos anotan en promedio lo mismo, pero A es mucho más regular."],
             resultado=r"igual media ($2{,}4$), pero \ro{A es más regular} (rango $1$ contra $6$)"),
    ],
    error_frecuente=r"Calcular el dato que falta promediando la media deseada con las notas actuales. La forma correcta es "
                    r"trabajar con sumas: suma necesaria menos suma actual.",
    consejo=r"Cuando un problema da una media, conviértela de inmediato en una suma ($\bar x\cdot n$): casi todos los "
            r"problemas de «dato que falta» se resuelven así.",
)
