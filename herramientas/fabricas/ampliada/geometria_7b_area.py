"""Teoría ampliada 7B-GEO-AREA (Polígonos, perímetro y área)."""

CONTENIDO = "7B-GEO-AREA"
CARPETA = "contenido/geometria/7B/area"

B = {}

B["7B-GEO-AREA-01"] = dict(
    objetivo="Reconocer y clasificar polígonos y cuadriláteros, y calcular sus ángulos y diagonales.",
    explicacion=[
        r"Un \textbf{polígono} es una figura plana cerrada formada por segmentos (\textbf{lados}) que se unen solo por sus "
        r"extremos (\textbf{vértices}). Se nombra según su número de lados: triángulo ($3$), cuadrilátero ($4$), pentágono "
        r"($5$), hexágono ($6$), heptágono ($7$), octágono ($8$), decágono ($10$). Es \textbf{regular} si todos sus lados y "
        r"todos sus ángulos son iguales.",
        r"Los \textbf{cuadriláteros} se clasifican según sus lados paralelos: \textbf{paralelogramos} (dos pares de lados "
        r"paralelos: cuadrado, rectángulo, rombo y romboide), \textbf{trapecios} (un solo par de lados paralelos) y "
        r"\textbf{trapezoides} (ningún par).",
        r"Para todo polígono de $n$ lados, sus ángulos interiores suman $180^\circ(n-2)$ y tiene $\dfrac{n(n-3)}{2}$ "
        r"diagonales: desde cada vértice salen $n-3$ diagonales (a todos menos a sí mismo y a sus dos vecinos), y cada "
        r"diagonal se cuenta dos veces.",
    ],
    definiciones=[dict(titulo="Ángulos y diagonales", contenido=r"S_i=180^\circ(n-2)\qquad D=\dfrac{n(n-3)}{2}")],
    pasos=[
        r"Cuenta los lados para nombrar el polígono.",
        r"En cuadriláteros, revisa cuántos pares de lados paralelos tiene.",
        r"Usa las fórmulas para ángulos o diagonales con el valor de $n$.",
    ],
    ejemplos=[
        dict(enunciado=r"Cada ángulo interior de un polígono regular mide $144^\circ$. ¿Cuántos lados tiene?",
             pasos=[r"Interior y exterior suman $180^\circ$: el exterior mide $36^\circ$.",
                    r"Los exteriores suman $360^\circ$: $n=360^\circ:36^\circ=10$."],
             resultado=r"\ro{$10$ lados}, es un decágono"),
        dict(enunciado=r"¿Cuántas diagonales tiene un decágono?",
             pasos=[r"Desde cada vértice salen $10-3=7$ diagonales.",
                    r"$\dfrac{10\cdot7}{2}=35$ (se divide por $2$ porque cada diagonal une dos vértices)."],
             resultado=r"\ro{$35$ diagonales}"),
        dict(enunciado=r"¿Es todo cuadrado un rombo? ¿Es todo rombo un cuadrado?",
             pasos=[r"Un rombo es un paralelogramo con sus cuatro lados iguales; el cuadrado cumple eso.",
                    r"Un rombo no necesita tener ángulos rectos, así que no siempre es cuadrado."],
             resultado=r"todo cuadrado es rombo (\ro{sí}); no todo rombo es cuadrado (\ro{no})"),
    ],
    error_frecuente=r"Calcular las diagonales como $n(n-3)$ sin dividir por $2$: así cada diagonal se cuenta dos veces "
                    r"(una desde cada extremo).",
    consejo=r"Comprueba la fórmula con el cuadrado: $\dfrac{4\cdot1}{2}=2$ diagonales, que es lo que se ve en el dibujo.",
)

B["7B-GEO-AREA-02"] = dict(
    objetivo="Calcular el perímetro de polígonos y de figuras compuestas.",
    explicacion=[
        r"El \textbf{perímetro} de una figura es la longitud de su contorno, es decir, la \textbf{suma de todos sus lados}. "
        r"Se mide en unidades de longitud (cm, m, km).",
        r"En figuras conocidas se usan atajos: en un polígono regular de $n$ lados de medida $a$, $P=n\cdot a$; en un "
        r"rectángulo de base $b$ y altura $h$, $P=2b+2h$.",
        r"En una figura formada solo por lados horizontales y verticales (una figura «escalonada»), los tramos horizontales "
        r"de arriba suman lo mismo que los de abajo, y los verticales de la izquierda lo mismo que los de la derecha. Por eso "
        r"su perímetro es igual al del rectángulo que la contiene.",
    ],
    definiciones=[dict(titulo="Perímetro", contenido=r"P=n\cdot a\ \text{(polígono regular)}\qquad P=2b+2h\ \text{(rectángulo)}")],
    pasos=[
        r"Identifica todas las medidas de los lados (calcula las que falten).",
        r"Suma todos los lados del contorno exterior.",
        r"Escribe el resultado con la unidad de longitud.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula el perímetro de un rectángulo de $12$ cm por $7$ cm.",
             pasos=[r"$P=2\cdot12+2\cdot7$.", r"$=24+14=38$."],
             resultado=r"$P=\ro{38}$ cm"),
        dict(enunciado=r"Una figura escalonada, con lados solo horizontales y verticales, cabe exactamente en un rectángulo "
                       r"de $9$ cm por $6$ cm. ¿Cuál es su perímetro?",
             pasos=[r"Los tramos horizontales de arriba suman $9$ y los de abajo también.",
                    r"Los verticales de cada lado suman $6$.", r"$P=9+6+9+6=30$."],
             resultado=r"$P=\ro{30}$ cm"),
        dict(enunciado=r"Un hexágono regular tiene perímetro $48$ cm. ¿Cuánto mide cada lado?",
             pasos=[r"$P=6a$, así que $48=6a$.", r"$a=48:6=8$."],
             resultado=r"\ro{$8$ cm}"),
    ],
    error_frecuente=r"Sumar también los segmentos interiores de una figura compuesta. El perímetro solo considera el "
                    r"\textbf{borde exterior}.",
    consejo=r"Recorre el contorno con el lápiz desde un vértice y anota cada lado hasta volver al inicio: así no olvidas ninguno.",
)

B["7B-GEO-AREA-03"] = dict(
    objetivo="Comprender el área como cantidad de unidades cuadradas y convertir entre unidades de superficie.",
    explicacion=[
        r"El \textbf{área} de una región indica cuántas veces cabe en ella una \textbf{unidad cuadrada} (un cuadrado de "
        r"$1$ cm de lado, de $1$ m de lado, etc.). Por eso se mide en unidades cuadradas: cm$^2$, m$^2$, km$^2$.",
        r"Si una región se divide en partes que no se superponen, su área es la suma de las áreas de las partes.",
        r"Las conversiones de superficie no van de $10$ en $10$: como $1$ m $=100$ cm, un cuadrado de $1$ m de lado tiene "
        r"$100\cdot100=10{.}000$ cm$^2$. En general, entre unidades de longitud consecutivas (cm y mm, m y dm) el factor "
        r"para el área es $10\cdot10=100$.",
    ],
    definiciones=[dict(titulo="Equivalencias",
                       contenido=r"1\text{ cm}^2=100\text{ mm}^2\qquad1\text{ m}^2=10{.}000\text{ cm}^2\qquad"
                                 r"1\text{ ha}=10{.}000\text{ m}^2\qquad1\text{ km}^2=1{.}000{.}000\text{ m}^2")],
    pasos=[
        r"Identifica la equivalencia entre las unidades (eleva al cuadrado la equivalencia de longitud).",
        r"De una unidad mayor a una menor, multiplica; de una menor a una mayor, divide.",
        r"Revisa que el resultado tenga sentido: en unidades más pequeñas el número debe ser mayor.",
    ],
    ejemplos=[
        dict(enunciado=r"Expresa $3{,}5$ m$^2$ en cm$^2$.",
             pasos=[r"$1$ m$^2=100\cdot100=10{.}000$ cm$^2$.", r"$3{,}5\cdot10{.}000=35{.}000$."],
             resultado=r"\ro{$35{.}000$ cm$^2$}"),
        dict(enunciado=r"Expresa $320$ mm$^2$ en cm$^2$.",
             pasos=[r"$1$ cm$^2=10\cdot10=100$ mm$^2$.", r"Se pasa a una unidad mayor: $320:100=3{,}2$."],
             resultado=r"\ro{$3{,}2$ cm$^2$}"),
        dict(enunciado=r"Un terreno rectangular mide $250$ m por $80$ m. ¿Cuántas hectáreas tiene?",
             pasos=[r"Área: $250\cdot80=20{.}000$ m$^2$.", r"$1$ ha $=10{.}000$ m$^2$: $20{.}000:10{.}000=2$."],
             resultado=r"\ro{$2$ ha}"),
    ],
    error_frecuente=r"Convertir áreas multiplicando por $100$ entre m$^2$ y cm$^2$ (como si fueran longitudes). El factor "
                    r"correcto es $100^2=10{.}000$.",
    consejo=r"Dibuja un cuadrado de $1$ cm de lado dividido en milímetros: verás $10$ filas de $10$, es decir, $100$ mm$^2$.",
)

B["7B-GEO-AREA-04"] = dict(
    objetivo="Calcular el área de rectángulos, cuadrados y paralelogramos, justificando las fórmulas.",
    explicacion=[
        r"Un rectángulo de base $b$ y altura $h$ se puede cubrir con $b$ columnas de $h$ cuadrados unitarios, así que "
        r"contiene $b\cdot h$ cuadrados: $A=b\cdot h$. El cuadrado es un rectángulo con $b=h=a$, por eso $A=a^2$.",
        r"En un \textbf{paralelogramo}, si se corta un triángulo de un extremo y se traslada al otro, se forma un rectángulo "
        r"con la misma base y la misma altura. Por eso su área también es $A=b\cdot h$.",
        r"La \textbf{altura} es la distancia perpendicular entre la base y el lado opuesto, \textbf{no} el lado inclinado.",
    ],
    definiciones=[dict(titulo="Áreas",
                       contenido=r"A_{\text{rectángulo}}=b\cdot h\qquad A_{\text{cuadrado}}=a^2\qquad"
                                 r"\ A_{\text{paralelogramo}}=b\cdot h")],
    pasos=[
        r"Identifica la base y la altura perpendicular a ella.",
        r"Aplica la fórmula.",
        r"Escribe el resultado en unidades cuadradas.",
    ],
    ejemplos=[
        dict(enunciado=r"Un paralelogramo tiene base $9$ cm, altura $4$ cm y lado inclinado $5$ cm. Calcula su área.",
             pasos=[r"Se usa la altura perpendicular, no el lado inclinado.", r"$A=9\cdot4=36$."],
             resultado=r"$A=\ro{36}$ cm$^2$"),
        dict(enunciado=r"Un cuadrado tiene perímetro $36$ cm. Calcula su área.",
             pasos=[r"Lado: $36:4=9$ cm.", r"$A=9^2=81$."],
             resultado=r"$A=\ro{81}$ cm$^2$"),
        dict(enunciado=r"Un rectángulo tiene área $54$ m$^2$ y base $9$ m. ¿Cuánto mide su altura y su perímetro?",
             pasos=[r"$9\cdot h=54$, así que $h=6$ m.", r"$P=2\cdot9+2\cdot6=30$ m."],
             resultado=r"$h=\ro{6}$ m y $P=\ro{30}$ m"),
    ],
    error_frecuente=r"Multiplicar la base por el lado inclinado en un paralelogramo: $9\cdot5=45$ es mayor que el área "
                    r"real, porque el lado inclinado es más largo que la altura.",
    consejo=r"Dibuja la altura con una escuadra, formando ángulo recto con la base, antes de calcular.",
)

B["7B-GEO-AREA-05"] = dict(
    objetivo="Calcular el área de un triángulo justificando su fórmula.",
    explicacion=[
        r"Dos copias iguales de un triángulo, una de ellas girada, forman un paralelogramo con la misma base $b$ y la misma "
        r"altura $h$. Por eso el área del triángulo es la \textbf{mitad} del área del paralelogramo: $A=\dfrac{b\cdot h}{2}$.",
        r"Cualquier lado puede ser la base, pero la altura debe ser la que corresponde a esa base: el segmento perpendicular "
        r"desde el vértice opuesto hasta la base (o su prolongación).",
        r"En un triángulo rectángulo, los catetos son perpendiculares, así que uno sirve de base y el otro de altura: "
        r"$A=\dfrac{c_1\cdot c_2}{2}$. Además, triángulos con igual base e igual altura tienen igual área, aunque su forma "
        r"sea distinta.",
    ],
    definiciones=[dict(titulo="Área del triángulo", contenido=r"A=\dfrac{b\cdot h}{2}")],
    pasos=[
        r"Elige una base e identifica su altura perpendicular.",
        r"Multiplica base por altura.",
        r"Divide por $2$ y escribe la unidad cuadrada.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula el área de un triángulo de base $10$ cm y altura $6$ cm.",
             pasos=[r"$b\cdot h=10\cdot6=60$.", r"$A=60:2=30$."],
             resultado=r"$A=\ro{30}$ cm$^2$"),
        dict(enunciado=r"Calcula el área de un triángulo rectángulo de catetos $6$ cm y $8$ cm.",
             pasos=[r"Los catetos son perpendiculares: uno es base y el otro altura.", r"$A=\dfrac{6\cdot8}{2}=24$."],
             resultado=r"$A=\ro{24}$ cm$^2$"),
        dict(enunciado=r"Un triángulo tiene área $45$ m$^2$ y base $15$ m. ¿Cuánto mide su altura?",
             pasos=[r"$\dfrac{15\cdot h}{2}=45$, así que $15h=90$.", r"$h=90:15=6$."],
             resultado=r"$h=\ro{6}$ m"),
    ],
    error_frecuente=r"Olvidar dividir por $2$. Sin dividir se obtiene el área del paralelogramo, que es el doble.",
    consejo=r"En triángulos obtusángulos, la altura puede quedar fuera del triángulo: se prolonga la base para trazarla.",
)

B["7B-GEO-AREA-06"] = dict(
    objetivo="Calcular el área de rombos y trapecios justificando sus fórmulas.",
    explicacion=[
        r"Un \textbf{rombo} cabe dentro de un rectángulo cuyos lados miden lo mismo que sus diagonales $D$ y $d$. Las "
        r"diagonales dividen ese rectángulo en $8$ triángulos iguales, y el rombo ocupa $4$ de ellos: la mitad. Por eso "
        r"$A=\dfrac{D\cdot d}{2}$.",
        r"Dos \textbf{trapecios} iguales, uno girado, forman un paralelogramo de base $a+c$ (la suma de las bases paralelas) "
        r"y altura $h$. El trapecio es la mitad de ese paralelogramo: $A=\dfrac{(a+c)\cdot h}{2}$.",
    ],
    definiciones=[dict(titulo="Áreas",
                       contenido=r"A_{\text{rombo}}=\dfrac{D\cdot d}{2}\qquad A_{\text{trapecio}}=\dfrac{(a+c)\cdot h}{2}")],
    pasos=[
        r"Rombo: identifica las dos diagonales.",
        r"Trapecio: identifica las dos bases paralelas y la altura (la distancia entre ellas).",
        r"Aplica la fórmula y escribe la unidad cuadrada.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula el área de un trapecio de bases $12$ cm y $8$ cm, y altura $5$ cm.",
             pasos=[r"Suma de bases: $12+8=20$.", r"$A=\dfrac{20\cdot5}{2}=\dfrac{100}{2}=50$."],
             resultado=r"$A=\ro{50}$ cm$^2$"),
        dict(enunciado=r"Calcula el área de un rombo de diagonales $10$ m y $6$ m.",
             pasos=[r"$A=\dfrac{10\cdot6}{2}=\dfrac{60}{2}=30$."],
             resultado=r"$A=\ro{30}$ m$^2$"),
        dict(enunciado=r"Un trapecio tiene área $63$ cm$^2$, altura $7$ cm y una base de $11$ cm. ¿Cuánto mide la otra base?",
             pasos=[r"$\dfrac{(11+c)\cdot7}{2}=63$, así que $(11+c)\cdot7=126$.", r"$11+c=18$, entonces $c=7$."],
             resultado=r"\ro{$7$ cm}"),
    ],
    error_frecuente=r"Usar el lado del rombo en lugar de sus diagonales. La fórmula $\dfrac{D\cdot d}{2}$ requiere las "
                    r"diagonales, que se cortan perpendicularmente.",
    consejo=r"Para el trapecio, piensa en «el promedio de las bases por la altura»: $\dfrac{a+c}{2}\cdot h$.",
)

B["7B-GEO-AREA-07"] = dict(
    objetivo="Calcular el área de polígonos regulares usando el perímetro y la apotema.",
    explicacion=[
        r"La \textbf{apotema} de un polígono regular es el segmento perpendicular que va desde el centro hasta el punto "
        r"medio de un lado.",
        r"Al unir el centro con todos los vértices, el polígono queda dividido en $n$ triángulos iguales. Cada uno tiene "
        r"base $a$ (el lado) y altura $ap$ (la apotema), así que su área es $\dfrac{a\cdot ap}{2}$.",
        r"Sumando los $n$ triángulos: $A=n\cdot\dfrac{a\cdot ap}{2}=\dfrac{(n\cdot a)\cdot ap}{2}=\dfrac{P\cdot ap}{2}$, "
        r"donde $P$ es el perímetro.",
    ],
    definiciones=[dict(titulo="Área de un polígono regular", contenido=r"A=\dfrac{P\cdot ap}{2}")],
    pasos=[
        r"Calcula el perímetro: $P=n\cdot a$.",
        r"Multiplica el perímetro por la apotema.",
        r"Divide por $2$.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula el área de un pentágono regular de lado $10$ cm y apotema $6{,}88$ cm.",
             pasos=[r"$P=5\cdot10=50$ cm.", r"$A=\dfrac{50\cdot6{,}88}{2}=\dfrac{344}{2}=172$."],
             resultado=r"$A=\ro{172}$ cm$^2$"),
        dict(enunciado=r"Calcula el área de un hexágono regular de lado $4$ cm y apotema $3{,}46$ cm.",
             pasos=[r"$P=6\cdot4=24$ cm.", r"$A=\dfrac{24\cdot3{,}46}{2}=12\cdot3{,}46=41{,}52$."],
             resultado=r"$A=\ro{41{,}52}$ cm$^2$"),
        dict(enunciado=r"Un octágono regular tiene área $120$ cm$^2$ y perímetro $40$ cm. ¿Cuánto mide su apotema?",
             pasos=[r"$\dfrac{40\cdot ap}{2}=120$, es decir, $20\cdot ap=120$.", r"$ap=6$."],
             resultado=r"$ap=\ro{6}$ cm"),
    ],
    error_frecuente=r"Confundir la apotema con el radio (la distancia del centro a un vértice). La apotema llega al punto "
                    r"medio de un lado y es perpendicular a él; el radio es más largo.",
    consejo=r"Si no recuerdas la fórmula, divide el polígono en triángulos desde el centro y suma sus áreas.",
)

B["7B-GEO-AREA-08"] = dict(
    objetivo="Calcular áreas de figuras compuestas descomponiendo o completando, y aplicar el teorema de Pick.",
    explicacion=[
        r"Para calcular el área de una figura compuesta hay dos estrategias. \textbf{Descomponer}: dividirla en figuras "
        r"conocidas (rectángulos, triángulos, trapecios) que no se superpongan y sumar sus áreas. \textbf{Completar}: "
        r"encerrarla en una figura conocida y restar las partes que sobran.",
        r"Para el perímetro, en cambio, solo se suman los lados del contorno exterior.",
        r"En una cuadrícula de puntos, el \textbf{teorema de Pick} permite calcular el área de un polígono con vértices en "
        r"los puntos: se cuentan los puntos interiores $I$ y los puntos del borde $B$, y $A=I+\dfrac{B}{2}-1$.",
    ],
    definiciones=[dict(titulo="Teorema de Pick", contenido=r"A=I+\dfrac{B}{2}-1")],
    pasos=[
        r"Decide si conviene descomponer (sumar partes) o completar (restar lo que sobra).",
        r"Dibuja las líneas auxiliares y calcula las medidas que falten.",
        r"Calcula cada área parcial y súmalas o réstalas.",
    ],
    ejemplos=[
        dict(enunciado=r"El frontis de una casa es un rectángulo de $8$ m por $5$ m con un techo triangular de $3$ m de "
                       r"altura encima. Tiene una puerta de $2$ m por $3$ m. ¿Cuánta superficie hay que pintar?",
             pasos=[r"Rectángulo: $8\cdot5=40$ m$^2$. Techo: $\dfrac{8\cdot3}{2}=12$ m$^2$.",
                    r"Puerta (se resta): $2\cdot3=6$ m$^2$.", r"$40+12-6=46$."],
             resultado=r"\ro{$46$ m$^2$}"),
        dict(enunciado=r"Una figura en forma de L se obtiene quitando a un rectángulo de $10$ cm por $6$ cm un rectángulo "
                       r"de $4$ cm por $3$ cm en una esquina. Calcula su área.",
             pasos=[r"Completando: $10\cdot6=60$ cm$^2$.", r"Se resta la esquina: $4\cdot3=12$ cm$^2$.", r"$60-12=48$."],
             resultado=r"\ro{$48$ cm$^2$}"),
        dict(enunciado=r"Un polígono dibujado en una cuadrícula de puntos tiene $7$ puntos interiores y $12$ en el borde. "
                       r"Calcula su área.",
             pasos=[r"$A=I+\dfrac{B}{2}-1=7+\dfrac{12}{2}-1$.", r"$=7+6-1=12$."],
             resultado=r"\ro{$12$ unidades cuadradas}"),
    ],
    error_frecuente=r"Contar dos veces una zona al descomponer, o restar algo que no estaba dentro de la figura. Las "
                    r"partes no deben superponerse.",
    consejo=r"En una figura en L, el perímetro es el mismo que el del rectángulo completo, pero el área es menor: no "
            r"confundas ambas medidas.",
)

B["7B-GEO-AREA-09"] = dict(
    objetivo="Analizar la relación entre el área y el perímetro, y el efecto de ampliar una figura.",
    explicacion=[
        r"El perímetro y el área son medidas \textbf{independientes}: dos figuras pueden tener igual perímetro y distinta "
        r"área, o igual área y distinto perímetro. Por ejemplo, entre los rectángulos de perímetro $24$, el de $11\times1$ "
        r"tiene área $11$ y el cuadrado de $6\times6$ tiene área $36$. Entre los rectángulos de igual perímetro, el "
        r"\textbf{cuadrado} tiene la mayor área.",
        r"Si todas las medidas de una figura se multiplican por $k$, el perímetro se multiplica por $k$ (es una longitud), "
        r"pero el área se multiplica por $k^2$: si el lado se duplica, caben $2\cdot2=4$ copias de la figura original.",
    ],
    definiciones=[dict(titulo="Ampliación por un factor $k$", contenido=r"P'=k\cdot P\qquad A'=k^2\cdot A")],
    pasos=[
        r"Para comparar figuras, calcula por separado el perímetro y el área de cada una.",
        r"Si se amplía una figura, identifica el factor $k$.",
        r"Multiplica el perímetro por $k$ y el área por $k^2$.",
    ],
    ejemplos=[
        dict(enunciado=r"Compara las áreas de los rectángulos de perímetro $24$ cm con medidas $11\times1$, $8\times4$ y $6\times6$.",
             pasos=[r"Todos tienen perímetro $24$: $2(11+1)=2(8+4)=2(6+6)=24$.",
                    r"Áreas: $11\cdot1=11$; $8\cdot4=32$; $6\cdot6=36$."],
             resultado=r"áreas $11$, $32$ y $36$ cm$^2$: la mayor es la del \ro{cuadrado}"),
        dict(enunciado=r"Se triplica el lado de un cuadrado. ¿Qué pasa con su perímetro y su área?",
             pasos=[r"El perímetro es una longitud: se multiplica por $3$.",
                    r"El área se multiplica por $3^2=9$: caben $9$ cuadrados originales en el nuevo."],
             resultado=r"perímetro \ro{$\times3$} y área \ro{$\times9$}"),
        dict(enunciado=r"Un rectángulo de $4\times3$ cm se amplía al doble. Calcula su nuevo perímetro y su nueva área.",
             pasos=[r"Nuevas medidas: $8\times6$ cm.",
                    r"$P'=2(8+6)=28$ cm $=2\cdot14$. $A'=8\cdot6=48$ cm$^2=4\cdot12$."],
             resultado=r"$P'=\ro{28}$ cm y $A'=\ro{48}$ cm$^2$"),
    ],
    error_frecuente=r"Creer que al duplicar las medidas el área también se duplica. Se multiplica por $4$.",
    consejo=r"Dibuja la figura ampliada sobre cuadrícula y cuenta cuántas copias de la original caben.",
)

B["7B-GEO-AREA-10"] = dict(
    objetivo="Resolver problemas de perímetro y área, distinguiendo cuándo se pide cada uno.",
    explicacion=[
        r"En los problemas, lo primero es decidir si se pide el \textbf{borde} de una región (perímetro: una cerca, un "
        r"marco, un guardapolvo) o su \textbf{superficie} (área: pintura, pasto, baldosas, alfombra).",
        r"Luego se elige la fórmula, se cuida que todas las medidas estén en la \textbf{misma unidad} y se comprueba que el "
        r"resultado sea razonable. Al cubrir una superficie con piezas (baldosas, losetas), a veces conviene contar cuántas "
        r"caben por lado en lugar de dividir áreas.",
    ],
    definiciones=[dict(titulo="Clave", contenido=r"\text{borde}\to P\qquad\text{superficie}\to A")],
    pasos=[
        r"Decide si se pide perímetro (borde) o área (superficie).",
        r"Expresa todas las medidas en la misma unidad.",
        r"Calcula, comprueba y responde con una oración y su unidad.",
    ],
    ejemplos=[
        dict(enunciado=r"Una sala de $6$ m por $4{,}5$ m se cubrirá con baldosas cuadradas de $30$ cm de lado. ¿Cuántas "
                       r"baldosas se necesitan?",
             pasos=[r"Misma unidad: $6$ m $=600$ cm y $4{,}5$ m $=450$ cm.",
                    r"Por el largo caben $600:30=20$ baldosas y por el ancho $450:30=15$.",
                    r"Total: $20\cdot15=300$."],
             resultado=r"\ro{$300$ baldosas}"),
        dict(enunciado=r"Un jardín rectangular de $15$ m por $8$ m tiene una piscina de $6$ m por $3$ m. ¿Cuántos m$^2$ de "
                       r"pasto hay?",
             pasos=[r"Jardín: $15\cdot8=120$ m$^2$. Piscina: $6\cdot3=18$ m$^2$.", r"Pasto: $120-18=102$ m$^2$."],
             resultado=r"\ro{$102$ m$^2$}"),
        dict(enunciado=r"Se quiere cercar el mismo jardín con $3$ vueltas de alambre. ¿Cuántos metros de alambre se necesitan?",
             pasos=[r"Es un borde: perímetro $P=2\cdot15+2\cdot8=46$ m.", r"Tres vueltas: $3\cdot46=138$ m."],
             resultado=r"\ro{$138$ m} de alambre"),
    ],
    error_frecuente=r"Mezclar unidades: dividir $6$ m entre $30$ cm da $0{,}2$, un resultado absurdo. Antes de calcular, "
                    r"todas las medidas deben estar en la misma unidad.",
    consejo=r"Pregúntate «¿esto se cubre o se rodea?». Si se cubre, es área; si se rodea, es perímetro.",
)
