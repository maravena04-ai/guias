"""Teoría ampliada 8B-GEO-ISO (Isometrías)."""

CONTENIDO = "8B-GEO-ISO"
CARPETA = "contenido/geometria/8B/iso"

B = {}

B["8B-GEO-ISO-01"] = dict(
    objetivo="Reconocer las isometrías y las propiedades que conservan.",
    explicacion=[
        r"Una \textbf{transformación} del plano asigna a cada punto $P$ un punto imagen $P'$. Es una \textbf{isometría} "
        r"(«igual medida») si conserva las distancias: para cualquier par de puntos, $\overline{P'Q'}=\overline{PQ}$.",
        r"Como las distancias no cambian, una isometría conserva longitudes, medidas de ángulos, paralelismo, perímetro y "
        r"área. La figura original y su imagen son \textbf{congruentes}: solo cambian de posición.",
        r"Las isometrías del plano son la \textbf{traslación}, la \textbf{reflexión} y la \textbf{rotación} (la simetría "
        r"central es una rotación de $180^\circ$). La reflexión \textbf{invierte la orientación} (efecto espejo: el sentido "
        r"$A\to B\to C$ pasa de antihorario a horario); la traslación y la rotación la conservan.",
    ],
    definiciones=[dict(titulo="Isometría", contenido=r"\overline{P'Q'}=\overline{PQ}\quad\text{para todo par de puntos }P,Q")],
    pasos=[
        r"Compara medidas: si alguna longitud o ángulo cambia, no es isometría.",
        r"Revisa la orientación de los vértices para distinguir reflexión de traslación o rotación.",
        r"Recuerda que perímetro y área de la imagen son iguales a los de la figura original.",
    ],
    ejemplos=[
        dict(enunciado=r"Un triángulo de perímetro $18$ cm y área $15$ cm$^2$ se refleja en una recta. ¿Cuáles son el "
                       r"perímetro y el área de su imagen?",
             pasos=[r"La reflexión es isometría: conserva todas las longitudes, luego el perímetro.",
                    r"Las figuras son congruentes, así que también tienen igual área."],
             resultado=r"perímetro \ro{$18$ cm} y área \ro{$15$ cm$^2$}"),
        dict(enunciado=r"¿Cuál de las isometrías invierte la orientación de una figura?",
             pasos=[r"En una traslación o rotación, si $A\to B\to C$ va en sentido antihorario, en la imagen sigue igual.",
                    r"En un espejo, el sentido se invierte."],
             resultado=r"la \ro{reflexión axial}"),
        dict(enunciado=r"Una transformación lleva un cuadrado de lado $3$ cm a un cuadrado de lado $6$ cm. ¿Es una isometría?",
             pasos=[r"La longitud del lado cambió de $3$ a $6$ cm.", r"No conserva distancias (es una ampliación)."],
             resultado=r"\ro{no es isometría}"),
    ],
    error_frecuente=r"Pensar que la imagen debe tener la misma posición u orientación. Lo que se conserva es la forma y el "
                    r"tamaño, no el lugar.",
    consejo=r"Para reconocer una reflexión, nombra los vértices en orden: si el sentido de giro cambió, hubo espejo.",
)

B["8B-GEO-ISO-02"] = dict(
    objetivo="Trasladar puntos y figuras según un vector y determinar el vector de una traslación.",
    explicacion=[
        r"Un \textbf{vector} $\vec v=(a,b)$ indica un desplazamiento: $a$ unidades en horizontal (derecha si $a>0$, izquierda "
        r"si $a<0$) y $b$ unidades en vertical (arriba si $b>0$, abajo si $b<0$). Tiene \textbf{módulo} (longitud), "
        r"\textbf{dirección} y \textbf{sentido}.",
        r"La \textbf{traslación} según $\vec v$ mueve todos los puntos de la figura con ese mismo desplazamiento: "
        r"$(x,y)\mapsto(x+a,\ y+b)$. Todos los segmentos $\overline{PP'}$ son paralelos y miden $|\vec v|$.",
        r"Si se conocen un punto y su imagen, el vector se obtiene restando: $\vec v=(x'-x,\ y'-y)$.",
    ],
    definiciones=[dict(titulo="Traslación", contenido=r"T_{\vec v}(x,y)=(x+a,\ y+b)\qquad|\vec v|=\sqrt{a^2+b^2}")],
    pasos=[
        r"Suma la primera componente del vector a la abscisa.",
        r"Suma la segunda componente a la ordenada.",
        r"Para hallar el vector, resta imagen menos punto original.",
    ],
    ejemplos=[
        dict(enunciado=r"Traslada $P(3,-2)$ según $\vec v=(-5,4)$.",
             pasos=[r"Abscisa: $3+(-5)=-2$.", r"Ordenada: $-2+4=2$."],
             resultado=r"$P'\ro{(-2,2)}$"),
        dict(enunciado=r"Una traslación lleva $P(-2,5)$ a $P'(3,1)$. Determina el vector y su módulo.",
             pasos=[r"$\vec v=(3-(-2),\ 1-5)=(5,-4)$.", r"$|\vec v|=\sqrt{25+16}=\sqrt{41}\approx6{,}4$."],
             resultado=r"$\vec v=\ro{(5,-4)}$, módulo \ro{$\sqrt{41}$}"),
        dict(enunciado=r"Traslada el triángulo $A(0,0)$, $B(2,0)$, $C(1,3)$ según $(4,1)$.",
             pasos=[r"Se suma $(4,1)$ a cada vértice."],
             resultado=r"$A'\ro{(4,1)}$, $B'\ro{(6,1)}$, $C'\ro{(5,4)}$"),
    ],
    error_frecuente=r"Restar al revés al calcular el vector: de $P$ a $P'$ es $P'-P$; si se hace $P-P'$, el sentido queda "
                    r"invertido.",
    consejo=r"Comprueba con un dibujo: el vector debe apuntar desde la figura original hacia la imagen.",
)

B["8B-GEO-ISO-03"] = dict(
    objetivo="Reflejar puntos y figuras respecto de un eje.",
    explicacion=[
        r"La \textbf{reflexión} (o simetría axial) respecto de una recta $L$ lleva cada punto $P$ a un punto $P'$ de modo que "
        r"$L$ es la \textbf{simetral} de $\overline{PP'}$: $P$ y $P'$ están a la misma distancia del eje, en lados opuestos, "
        r"y el segmento que los une es perpendicular al eje.",
        r"Los puntos que están sobre el eje no se mueven (son \textbf{puntos fijos}). La reflexión invierte la orientación.",
        r"En coordenadas: respecto del eje $X$ cambia el signo de $y$; respecto del eje $Y$ cambia el signo de $x$; respecto "
        r"de $y=x$ se intercambian las coordenadas; respecto de la vertical $x=k$, la nueva abscisa es $2k-x$.",
    ],
    definiciones=[dict(titulo="Reflexiones en coordenadas",
                       contenido=r"R_X:(x,-y)\quad R_Y:(-x,y)\quad R_{y=x}:(y,x)\quad R_{x=k}:(2k-x,\ y)")],
    pasos=[
        r"Identifica el eje de reflexión.",
        r"Mide la distancia del punto al eje y cópiala al otro lado, en dirección perpendicular.",
        r"Usa la regla en coordenadas para comprobar.",
    ],
    ejemplos=[
        dict(enunciado=r"Refleja $M(2,3)$ respecto de la recta $x=4$.",
             pasos=[r"$M$ está $2$ unidades a la izquierda del eje.", r"Su imagen queda $2$ unidades a la derecha: $x=6$.",
                    r"Con la regla: $2\cdot4-2=6$; la ordenada no cambia."],
             resultado=r"$M'\ro{(6,3)}$"),
        dict(enunciado=r"Refleja $P(3,2)$ respecto de la recta $y=x$.",
             pasos=[r"La reflexión en $y=x$ intercambia las coordenadas."],
             resultado=r"$P'\ro{(2,3)}$"),
        dict(enunciado=r"Refleja $Q(-4,1)$ respecto del eje $X$ y respecto del eje $Y$.",
             pasos=[r"Eje $X$: cambia el signo de $y$: $(-4,-1)$.", r"Eje $Y$: cambia el signo de $x$: $(4,1)$."],
             resultado=r"$\ro{(-4,-1)}$ y $\ro{(4,1)}$"),
    ],
    error_frecuente=r"Cambiar el signo de la coordenada equivocada: al reflejar en el eje $X$ el punto se mueve en vertical, "
                    r"así que cambia la $y$, no la $x$.",
    consejo=r"Pregúntate hacia dónde se mueve el punto: si cruza un eje horizontal, cambia su $y$; si cruza uno vertical, su $x$.",
)

B["8B-GEO-ISO-04"] = dict(
    objetivo="Aplicar la simetría central respecto del origen o de un punto cualquiera.",
    explicacion=[
        r"La \textbf{simetría central} de centro $C$ lleva cada punto $P$ a $P'$ de modo que $C$ es el \textbf{punto medio} "
        r"de $\overline{PP'}$: $P'$ está al otro lado de $C$, a la misma distancia y sobre la misma recta.",
        r"Equivale a una rotación de $180^\circ$ en torno a $C$, por lo que conserva la orientación. Su único punto fijo es "
        r"el centro.",
        r"Con centro en el origen, ambas coordenadas cambian de signo. Con centro $C(h,k)$, se usa que $C$ es punto medio: "
        r"$x'=2h-x$ e $y'=2k-y$.",
    ],
    definiciones=[dict(titulo="Simetría central", contenido=r"S_O(x,y)=(-x,-y)\qquad S_C(x,y)=(2h-x,\ 2k-y)")],
    pasos=[
        r"Calcula el desplazamiento del punto al centro.",
        r"Aplica el mismo desplazamiento una vez más desde el centro.",
        r"Comprueba que el centro es el punto medio.",
    ],
    ejemplos=[
        dict(enunciado=r"Aplica a $R(5,1)$ la simetría de centro $C(2,3)$.",
             pasos=[r"De $R$ a $C$: $(-3,+2)$.", r"Desde $C$ se repite: $(2-3,\ 3+2)=(-1,5)$.",
                    r"Comprobación: punto medio de $(5,1)$ y $(-1,5)$ es $(2,3)$ \checkmark"],
             resultado=r"$R'\ro{(-1,5)}$"),
        dict(enunciado=r"Aplica a $(-5,-3)$ la simetría central con centro en el origen.",
             pasos=[r"Ambas coordenadas cambian de signo."],
             resultado=r"$\ro{(5,3)}$"),
        dict(enunciado=r"La imagen de $P$ por la simetría de centro $C(1,0)$ es $P'(4,-2)$. Encuentra $P$.",
             pasos=[r"$x=2\cdot1-4=-2$ e $y=2\cdot0-(-2)=2$."],
             resultado=r"$P\ro{(-2,2)}$"),
    ],
    error_frecuente=r"Confundir la simetría central con una reflexión: la simetría central gira la figura «de cabeza», no la "
                    r"pone en espejo.",
    consejo=r"El centro siempre es el punto medio entre un punto y su imagen.",
)

B["8B-GEO-ISO-05"] = dict(
    objetivo="Rotar puntos y figuras en $90^\circ$, $180^\circ$ y $270^\circ$ respecto de un centro.",
    explicacion=[
        r"La \textbf{rotación} de centro $O$ y ángulo $\alpha$ lleva cada punto $P$ a $P'$ manteniendo la distancia al centro "
        r"($\overline{OP'}=\overline{OP}$) y formando el ángulo $\angle POP'=\alpha$. Si $\alpha>0$, el giro es en sentido "
        r"\textbf{antihorario}.",
        r"Con centro en el origen hay reglas simples: $90^\circ$ lleva $(x,y)$ a $(-y,x)$; $180^\circ$ a $(-x,-y)$; "
        r"$270^\circ$ a $(y,-x)$.",
        r"Si el centro es otro punto $C$, se trabaja con el desplazamiento desde $C$: se resta $C$ al punto, se aplica la "
        r"regla y se vuelve a sumar $C$.",
    ],
    definiciones=[dict(titulo="Rotaciones con centro en el origen",
                       contenido=r"90^\circ:(-y,x)\qquad180^\circ:(-x,-y)\qquad270^\circ:(y,-x)")],
    pasos=[
        r"Si el centro no es el origen, resta el centro al punto.",
        r"Aplica la regla del ángulo.",
        r"Suma de nuevo el centro y comprueba que la distancia al centro no cambió.",
    ],
    ejemplos=[
        dict(enunciado=r"Rota el triángulo $A(1,1)$, $B(4,1)$, $C(1,3)$ en $90^\circ$ con centro en el origen.",
             pasos=[r"Regla $(x,y)\mapsto(-y,x)$.", r"$A$: $(-1,1)$; $B$: $(-1,4)$; $C$: $(-3,1)$."],
             resultado=r"$A'\ro{(-1,1)}$, $B'\ro{(-1,4)}$, $C'\ro{(-3,1)}$"),
        dict(enunciado=r"Rota $P(5,3)$ en $90^\circ$ con centro $(2,1)$.",
             pasos=[r"Desplazamiento desde el centro: $(5-2,\ 3-1)=(3,2)$.", r"Se rota: $(-2,3)$.",
                    r"Se suma el centro: $(-2+2,\ 3+1)=(0,4)$."],
             resultado=r"$P'\ro{(0,4)}$"),
        dict(enunciado=r"Rota $Q(2,-5)$ en $270^\circ$ con centro en el origen.",
             pasos=[r"Regla $(x,y)\mapsto(y,-x)$: $(-5,-2)$."],
             resultado=r"$Q'\ro{(-5,-2)}$"),
    ],
    error_frecuente=r"Aplicar la regla del origen cuando el centro es otro punto. Primero hay que trasladar el problema al "
                    r"origen restando el centro.",
    consejo=r"Una rotación de $270^\circ$ antihoraria es lo mismo que una de $90^\circ$ en sentido horario.",
)

B["8B-GEO-ISO-06"] = dict(
    objetivo="Componer isometrías y reconocer la isometría resultante.",
    explicacion=[
        r"\textbf{Componer} dos isometrías es aplicar la primera y, a la imagen obtenida, aplicar la segunda. El resultado "
        r"siempre es una isometría, pero el \textbf{orden importa}: en general, cambiar el orden cambia el resultado.",
        r"Algunas composiciones conocidas: dos traslaciones equivalen a una traslación por la suma de los vectores; dos "
        r"reflexiones en ejes paralelos equivalen a una traslación del doble de la distancia entre los ejes; dos "
        r"reflexiones en ejes que se cortan en un ángulo $\theta$ equivalen a una rotación de $2\theta$.",
        r"En particular, reflejar en el eje $X$ y luego en el eje $Y$ da la simetría central respecto del origen.",
    ],
    definiciones=[dict(titulo="Composiciones", contenido=r"T_{\vec u}\circ T_{\vec w}=T_{\vec u+\vec w}\qquad R_Y\circ R_X=S_O")],
    pasos=[
        r"Aplica la primera isometría y anota la imagen.",
        r"Aplica la segunda a esa imagen.",
        r"Compara el punto inicial con el final para reconocer la isometría equivalente.",
    ],
    ejemplos=[
        dict(enunciado=r"A $P(2,5)$ se le aplica la reflexión en el eje $X$ y luego la traslación $(-3,1)$. ¿Y en orden inverso?",
             pasos=[r"Reflexión: $(2,-5)$; traslación: $(-1,-4)$.",
                    r"Orden inverso: traslación $(-1,6)$; reflexión $(-1,-6)$.", r"Los resultados son distintos."],
             resultado=r"$\ro{(-1,-4)}$; en orden inverso, $\ro{(-1,-6)}$"),
        dict(enunciado=r"$P(1,2)$ se refleja en $x=3$ y luego en $x=7$. ¿Qué isometría equivale a la composición?",
             pasos=[r"En $x=3$: $(5,2)$. En $x=7$: $(9,2)$.", r"Se movió $(8,0)$: el doble de la distancia $7-3=4$."],
             resultado=r"traslación según \ro{$(8,0)$}"),
        dict(enunciado=r"Aplica a $A(3,1)$ las traslaciones $(2,-4)$ y $(-1,6)$.",
             pasos=[r"Vector suma: $(1,2)$.", r"$A'=(4,3)$."],
             resultado=r"$A'\ro{(4,3)}$"),
    ],
    error_frecuente=r"Suponer que el orden no importa. Con una reflexión y una traslación, cambiar el orden suele cambiar "
                    r"la imagen final.",
    consejo=r"Haz cada paso por separado y anota la imagen intermedia; no intentes hacer las dos a la vez.",
)

B["8B-GEO-ISO-07"] = dict(
    objetivo="Identificar ejes y centros de simetría de figuras y reconocer teselaciones.",
    explicacion=[
        r"Una figura tiene un \textbf{eje de simetría} si al reflejarla en ese eje queda igual (sus dos mitades coinciden "
        r"al doblarla). Tiene \textbf{centro de simetría} si la simetría central respecto de ese punto la deja igual.",
        r"Un polígono regular de $n$ lados tiene $n$ ejes de simetría, y tiene centro de simetría solo si $n$ es par.",
        r"Una \textbf{teselación} cubre el plano con figuras sin dejar huecos ni superponerlas. Con un solo tipo de polígono "
        r"regular, solo teselan el triángulo equilátero ($6\cdot60^\circ$), el cuadrado ($4\cdot90^\circ$) y el hexágono "
        r"regular ($3\cdot120^\circ$), porque sus ángulos interiores completan exactamente $360^\circ$ en cada vértice.",
    ],
    definiciones=[dict(titulo="Polígono regular de $n$ lados", contenido=r"n\ \text{ejes de simetría};\ \text{centro de simetría si }n\text{ es par}")],
    pasos=[
        r"Busca rectas que dividan la figura en dos mitades reflejadas.",
        r"Gira la figura $180^\circ$ mentalmente: si coincide, tiene centro de simetría.",
        r"Para teselar, verifica que los ángulos en un vértice sumen $360^\circ$.",
    ],
    ejemplos=[
        dict(enunciado=r"¿Cuántos ejes de simetría tiene un rectángulo (no cuadrado)? ¿Tiene centro de simetría?",
             pasos=[r"Las rectas que unen puntos medios de lados opuestos son ejes.",
                    r"Las diagonales no son ejes (al doblar no coinciden).", r"Girado $180^\circ$ coincide consigo mismo."],
             resultado=r"\ro{$2$ ejes} y \ro{sí} tiene centro"),
        dict(enunciado=r"¿Tesela el plano el hexágono regular?",
             pasos=[r"Ángulo interior: $120^\circ$.", r"$3\cdot120^\circ=360^\circ$: tres hexágonos llenan un vértice."],
             resultado=r"\ro{sí}"),
        dict(enunciado=r"¿Tesela el plano el pentágono regular?",
             pasos=[r"Ángulo interior: $108^\circ$.", r"$3\cdot108^\circ=324^\circ$ y $4\cdot108^\circ=432^\circ$: ninguno da $360^\circ$."],
             resultado=r"\ro{no}"),
    ],
    error_frecuente=r"Creer que las diagonales de un rectángulo son ejes de simetría. Solo lo son en el cuadrado.",
    consejo=r"Calca la figura y dóblala: si las mitades coinciden, el pliegue es un eje.",
)

B["8B-GEO-ISO-08"] = dict(
    objetivo="Resolver problemas de contexto usando isometrías.",
    explicacion=[
        r"Muchas situaciones cotidianas son isometrías: deslizar un objeto es una \textbf{traslación}, verse en un espejo es "
        r"una \textbf{reflexión} y girar una rueda o una manilla es una \textbf{rotación}.",
        r"Para resolver un problema, primero identifica qué isometría describe el movimiento, luego escribe su regla en "
        r"coordenadas y por último aplícala a los puntos dados.",
    ],
    definiciones=[dict(titulo="Situaciones", contenido=r"\text{deslizar}\to T\qquad\text{espejo}\to R\qquad\text{girar}\to\text{rotación}")],
    pasos=[
        r"Identifica la isometría.",
        r"Escribe su regla en coordenadas.",
        r"Aplícala y responde en el contexto del problema.",
    ],
    ejemplos=[
        dict(enunciado=r"Un robot está en $(2,3)$ y se desplaza según el vector $(4,-1)$. ¿Dónde queda?",
             pasos=[r"Es una traslación: $(2+4,\ 3-1)$."],
             resultado=r"en \ro{$(6,2)$}"),
        dict(enunciado=r"Una pelota en $(1,3)$ se refleja en una pared ubicada en la recta $x=5$. ¿Dónde queda su imagen?",
             pasos=[r"Reflexión en $x=5$: $x'=2\cdot5-1=9$.", r"La ordenada no cambia."],
             resultado=r"en \ro{$(9,3)$}"),
        dict(enunciado=r"La punta del minutero de un reloj con centro en el origen está en $(0,4)$ y avanza $15$ minutos. ¿Dónde queda?",
             pasos=[r"$15$ minutos son $90^\circ$ en sentido horario, es decir, $270^\circ$ antihorario.",
                    r"Regla $(x,y)\mapsto(y,-x)$: $(4,0)$."],
             resultado=r"en \ro{$(4,0)$}"),
    ],
    error_frecuente=r"Olvidar que el reloj gira en sentido horario, contrario al sentido positivo de las rotaciones.",
    consejo=r"Haz un dibujo aproximado para confirmar que la respuesta tiene sentido.",
)
