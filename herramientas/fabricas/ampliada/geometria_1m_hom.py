"""Teoría ampliada 1M-GEO-HOM (Homotecia)."""

CONTENIDO = "1M-GEO-HOM"
CARPETA = "contenido/geometria/1M/hom"

B = {}

B["1M-GEO-HOM-01"] = dict(
    objetivo="Resolver razones y proporciones, y calcular la media proporcional.",
    explicacion=[
        r"Una \textbf{razón} compara dos cantidades mediante un cociente: $\dfrac ab$ o $a:b$. Una \textbf{proporción} es una "
        r"igualdad entre dos razones, $\dfrac ab=\dfrac cd$; $a$ y $d$ son los \textbf{extremos}, y $b$ y $c$ los "
        r"\textbf{medios}.",
        r"Propiedad fundamental: en toda proporción, el producto de los extremos es igual al producto de los medios, "
        r"$a\cdot d=b\cdot c$. Con ella se despeja un término desconocido.",
        r"Si los medios son iguales, $\dfrac ax=\dfrac xb$, el valor $x$ es la \textbf{media proporcional} entre $a$ y $b$: "
        r"$x^2=ab$, así que $x=\sqrt{ab}$. Para repartir una cantidad en una razón $m:n$, se divide en $m+n$ partes iguales.",
    ],
    definiciones=[dict(titulo="Proporción", contenido=r"\dfrac{a}{b}=\dfrac{c}{d}\ \Leftrightarrow\ a\cdot d=b\cdot c\qquad x=\sqrt{ab}")],
    pasos=[
        r"Plantea la proporción con los datos.",
        r"Multiplica en cruz.",
        r"Despeja la incógnita.",
    ],
    ejemplos=[
        dict(enunciado=r"Resuelve $\dfrac{3}{5}=\dfrac{x}{20}$.",
             pasos=[r"$5x=3\cdot20=60$.", r"$x=12$."],
             resultado=r"$x=\ro{12}$"),
        dict(enunciado=r"Divide un segmento de $42$ cm en la razón $3:4$.",
             pasos=[r"$3+4=7$ partes: cada parte mide $42:7=6$.", r"$3\cdot6=18$ y $4\cdot6=24$."],
             resultado=r"\ro{$18$ cm} y \ro{$24$ cm}"),
        dict(enunciado=r"Calcula la media proporcional entre $4$ y $9$.",
             pasos=[r"$x^2=4\cdot9=36$.", r"$x=6$."],
             resultado=r"\ro{$6$}"),
    ],
    error_frecuente=r"Repartir $42$ en $3:4$ dividiendo por $3$ y por $4$; hay que dividir por la suma de las partes.",
    consejo=r"Comprueba que las partes suman el total y que su cociente es la razón pedida.",
)

B["1M-GEO-HOM-02"] = dict(
    objetivo="Comprender la homotecia: su centro, su razón y el efecto del signo y del valor de la razón.",
    explicacion=[
        r"La \textbf{homotecia} de centro $O$ y razón $k\neq0$ transforma cada punto $P$ en un punto $P'$ que está sobre la "
        r"recta $OP$, a una distancia de $O$ igual a $|k|$ veces la de $P$: $\overline{OP'}=|k|\cdot\overline{OP}$.",
        r"Si $k>0$, la imagen queda en el mismo rayo que $P$ (homotecia \textbf{directa}); si $k<0$, queda al otro lado de "
        r"$O$ (homotecia \textbf{inversa}, la figura se ve «dada vuelta»).",
        r"Si $|k|>1$ la figura se \textbf{amplía}; si $|k|<1$, se \textbf{reduce}; si $|k|=1$ conserva el tamaño ($k=-1$ es "
        r"la simetría central).",
    ],
    definiciones=[dict(titulo="Homotecia", contenido=r"\overrightarrow{OP'}=k\cdot\overrightarrow{OP}")],
    pasos=[
        r"Mide la distancia del centro al punto.",
        r"Multiplícala por $|k|$.",
        r"Ubica la imagen en el mismo rayo ($k>0$) o en el opuesto ($k<0$).",
    ],
    ejemplos=[
        dict(enunciado=r"En una homotecia de centro $O$, $\overline{OA}=4$ cm y su imagen está en el mismo rayo con $\overline{OA'}=10$ cm. Calcula $k$.",
             pasos=[r"$|k|=\dfrac{10}{4}=2{,}5$.", r"Mismo rayo: $k>0$."],
             resultado=r"$k=\ro{2{,}5}$: ampliación directa"),
        dict(enunciado=r"Con $k=-2$ y $\overline{OP}=3$ cm, ¿dónde está $P'$?",
             pasos=[r"$\overline{OP'}=2\cdot3=6$.", r"$k<0$: al otro lado de $O$."],
             resultado=r"a \ro{$6$ cm} de $O$, en el rayo opuesto"),
        dict(enunciado=r"Clasifica la homotecia de razón $k=-\dfrac{1}{3}$.",
             pasos=[r"$|k|<1$: reducción.", r"$k<0$: inversa."],
             resultado=r"\ro{reducción inversa}"),
    ],
    error_frecuente=r"Pensar que $k$ negativo reduce la figura: el signo indica el lado; el tamaño lo indica $|k|$.",
    consejo=r"Signo $\to$ lado del centro. Valor absoluto $\to$ tamaño.",
)

B["1M-GEO-HOM-03"] = dict(
    objetivo="Aplicar homotecias en el plano cartesiano.",
    explicacion=[
        r"Con centro en el \textbf{origen}, la homotecia de razón $k$ multiplica ambas coordenadas por $k$: "
        r"$(x,y)\mapsto(kx,\ ky)$.",
        r"Con centro $C(a,b)$ cualquiera, se trabaja con el desplazamiento desde el centro: se resta el centro, se multiplica "
        r"por $k$ y se vuelve a sumar el centro: $(x,y)\mapsto\bigl(a+k(x-a),\ b+k(y-b)\bigr)$.",
    ],
    definiciones=[dict(titulo="Homotecia en coordenadas", contenido=r"H_{(O,k)}(x,y)=(kx,\ ky)\qquad H_{(C,k)}(x,y)=(a+k(x-a),\ b+k(y-b))")],
    pasos=[
        r"Calcula el desplazamiento del punto respecto del centro.",
        r"Multiplícalo por $k$.",
        r"Súmale el centro.",
    ],
    ejemplos=[
        dict(enunciado=r"Aplica a $A(2,1)$ la homotecia de centro en el origen y razón $2$.",
             pasos=[r"$(2\cdot2,\ 2\cdot1)$."],
             resultado=r"$A'\ro{(4,2)}$"),
        dict(enunciado=r"Aplica a $P(3,1)$ la homotecia de centro $C(1,2)$ y razón $3$.",
             pasos=[r"Desplazamiento: $(3-1,\ 1-2)=(2,-1)$.", r"Por $3$: $(6,-3)$.", r"Más el centro: $(7,-1)$."],
             resultado=r"$P'\ro{(7,-1)}$"),
        dict(enunciado=r"Aplica al triángulo $A(2,0)$, $B(4,2)$, $C(0,2)$ la homotecia de centro en el origen y razón $-\dfrac12$.",
             pasos=[r"Se multiplican las coordenadas por $-\dfrac12$."],
             resultado=r"$A'\ro{(-1,0)}$, $B'\ro{(-2,-1)}$, $C'\ro{(0,-1)}$"),
    ],
    error_frecuente=r"Multiplicar directamente las coordenadas por $k$ cuando el centro no es el origen.",
    consejo=r"Comprueba que el centro, el punto y su imagen queden alineados.",
)

B["1M-GEO-HOM-04"] = dict(
    objetivo="Relacionar la razón de homotecia con los perímetros y las áreas.",
    explicacion=[
        r"En una homotecia de razón $k$, cada segmento se transforma en otro \textbf{paralelo} cuya longitud es $|k|$ veces la "
        r"original, y los ángulos se conservan. Por eso la figura y su imagen son \textbf{semejantes}.",
        r"Como todas las longitudes se multiplican por $|k|$, el \textbf{perímetro} también se multiplica por $|k|$. El "
        r"\textbf{área}, en cambio, se multiplica por $k^2$, porque depende de dos longitudes.",
        r"Si $|k|\neq1$, la homotecia no es una isometría: cambia el tamaño.",
    ],
    definiciones=[dict(titulo="Efecto en medidas", contenido=r"\overline{A'B'}=|k|\cdot\overline{AB}\qquad P'=|k|\cdot P\qquad A'=k^2\cdot A")],
    pasos=[
        r"Multiplica las longitudes y el perímetro por $|k|$.",
        r"Multiplica el área por $k^2$.",
        r"Recuerda que los ángulos no cambian.",
    ],
    ejemplos=[
        dict(enunciado=r"A un cuadrado de lado $3$ cm se le aplica una homotecia de razón $-4$. Calcula lado, perímetro y área de la imagen.",
             pasos=[r"Lado: $4\cdot3=12$.", r"Perímetro: $4\cdot12=48$.", r"Área: $(-4)^2\cdot9=144$."],
             resultado=r"lado $12$ cm, perímetro $48$ cm y área \ro{$144$ cm$^2$}"),
        dict(enunciado=r"Una figura de área $36$ cm$^2$ se transforma con $k=-\dfrac12$. ¿Cuál es el área de la imagen?",
             pasos=[r"$k^2=\dfrac14$.", r"$36\cdot\dfrac14=9$."],
             resultado=r"\ro{$9$ cm$^2$}"),
        dict(enunciado=r"Tras una homotecia, el área de una figura se multiplicó por $25$. ¿Cuál puede ser la razón?",
             pasos=[r"$k^2=25$."],
             resultado=r"$k=\ro{5}$ o $k=\ro{-5}$"),
    ],
    error_frecuente=r"Multiplicar el área por $k$ en vez de $k^2$.",
    consejo=r"Longitudes por $k$; áreas por $k^2$; ángulos, iguales.",
)

B["1M-GEO-HOM-05"] = dict(
    objetivo="Determinar el centro y la razón de una homotecia a partir de una figura y su imagen.",
    explicacion=[
        r"La \textbf{razón} se obtiene comparando longitudes homólogas: $|k|=\dfrac{\overline{A'B'}}{\overline{AB}}$. El signo "
        r"es negativo si la imagen quedó al otro lado del centro (figura invertida).",
        r"El \textbf{centro} es el punto donde se cortan las rectas que unen cada punto con su imagen ($AA'$, $BB'$, …).",
        r"En coordenadas, conocida $k$, el centro se despeja de la regla $x'=a+k(x-a)$ (y lo mismo con $y$).",
    ],
    definiciones=[dict(titulo="Centro y razón", contenido=r"|k|=\dfrac{\overline{A'B'}}{\overline{AB}}\qquad O=AA'\cap BB'")],
    pasos=[
        r"Calcula $k$ comparando un segmento con su imagen.",
        r"Despeja el centro con la regla, o traza las rectas $AA'$ y $BB'$.",
        r"Comprueba con otro punto.",
    ],
    ejemplos=[
        dict(enunciado=r"Una homotecia lleva $A(1,1)$ a $A'(3,5)$ y $B(2,1)$ a $B'(5,5)$. Encuentra la razón y el centro.",
             pasos=[r"$\overline{AB}=1$ y $\overline{A'B'}=2$; misma orientación: $k=2$.",
                    r"$3=a+2(1-a)\Rightarrow a=-1$.", r"$5=b+2(1-b)\Rightarrow b=-3$."],
             resultado=r"$k=\ro{2}$ y centro $\ro{(-1,-3)}$"),
        dict(enunciado=r"Una homotecia de centro en el origen lleva $A(2,3)$ a $A'(6,9)$. Encuentra la razón.",
             pasos=[r"$6=2k$ y $9=3k$: $k=3$."],
             resultado=r"$k=\ro{3}$"),
        dict(enunciado=r"Con centro en el origen, $P(4,-2)$ va a $P'(-2,1)$. Encuentra la razón.",
             pasos=[r"$-2=4k\Rightarrow k=-\dfrac12$.", r"Comprobación: $-2\cdot\left(-\dfrac12\right)=1$ \checkmark"],
             resultado=r"$k=\ro{-\dfrac{1}{2}}$"),
    ],
    error_frecuente=r"Olvidar el signo de la razón cuando la imagen está invertida.",
    consejo=r"Comprueba el centro con el segundo punto: también debe cumplir la regla.",
)

B["1M-GEO-HOM-06"] = dict(
    objetivo="Resolver problemas con escalas, mapas, planos y maquetas.",
    explicacion=[
        r"Mapas, planos, maquetas, fotos ampliadas y proyecciones son homotecias. Una \textbf{escala} $1:n$ indica que $1$ "
        r"unidad en el modelo equivale a $n$ unidades en la realidad.",
        r"Las longitudes reales son $n$ veces las del modelo; las \textbf{áreas} reales son $n^2$ veces las del modelo.",
        r"Conviene transformar las unidades al final (por ejemplo, cm a m o a km).",
    ],
    definiciones=[dict(titulo="Escala", contenido=r"\text{escala }1:n\ \Rightarrow\ \text{longitud real}=n\cdot\text{modelo},\ \text{área real}=n^2\cdot\text{modelo}")],
    pasos=[
        r"Multiplica la medida del modelo por $n$ (o por $n^2$ si es área).",
        r"Convierte unidades.",
        r"Responde con unidades adecuadas.",
    ],
    ejemplos=[
        dict(enunciado=r"En un mapa a escala $1:50{.}000$, dos ciudades están a $8$ cm. ¿Cuál es la distancia real?",
             pasos=[r"$8\cdot50{.}000=400{.}000$ cm.", r"$400{.}000$ cm $=4$ km."],
             resultado=r"\ro{$4$ km}"),
        dict(enunciado=r"En un plano a escala $1:200$, una sala mide $3\times2{,}5$ cm. ¿Cuál es su área real?",
             pasos=[r"Medidas reales: $6$ m y $5$ m.", r"Área: $30$ m$^2$."],
             resultado=r"\ro{$30$ m$^2$}"),
        dict(enunciado=r"Una distancia real de $15$ km mide $3$ cm en un mapa. ¿Cuál es la escala?",
             pasos=[r"$15$ km $=1{.}500{.}000$ cm.", r"$1{.}500{.}000:3=500{.}000$."],
             resultado=r"\ro{$1:500{.}000$}"),
    ],
    error_frecuente=r"Calcular el área real multiplicando el área del plano solo por $n$.",
    consejo=r"Convierte primero cada medida a su valor real y luego calcula el área.",
)
