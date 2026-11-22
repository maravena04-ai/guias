from aplicar import S, V, T

CARPETA = "contenido/geometria/7B/cart"

ITEMS = [
    # 01 pares ordenados
    S("01", "B", "P", r"En el par ordenado $(4,-3)$, la abscisa es:", r"$4$", (r"$-3$", "confunde con la ordenada"), (r"$1$", "suma"), (r"$(4,-3)$", "no distingue componentes")),
    S("01", "B", "P", r"¿Qué indica la segunda coordenada de un punto?", r"su posición vertical", (r"su posición horizontal", "confunde el orden"), (r"su distancia al origen", "confunde"), (r"el cuadrante", "confunde")),
    S("01", "M", "R", r"Si $(2a,\ b-1)=(8,\ 3)$, ¿cuánto valen $a$ y $b$?", r"$a=4$, $b=4$", (r"$a=8$, $b=3$", "copia los valores"), (r"$a=16$, $b=2$", "opera al revés"), (r"$a=4$, $b=2$", "resta en vez de sumar")),
    S("01", "M", "A", r"¿Por qué $(3,1)$ y $(1,3)$ son puntos distintos?", r"porque en un par ordenado importa el orden", (r"no son distintos", "ignora el orden"), (r"porque suman distinto", "suman igual"), (r"porque están en distintos cuadrantes", "ambos están en el I")),
    S("01", "A", "R", r"Si $(x+y,\ x-y)=(10,\ 4)$, ¿cuánto vale $x$?", r"$7$", (r"$3$", "da $y$"), (r"$10$", "copia"), (r"$14$", "suma sin dividir")),
    # 02 cuadrantes
    S("02", "B", "R", r"El punto $(-4,6)$ está en el cuadrante:", r"II", (r"I", "ignora el signo"), (r"III", "confunde"), (r"IV", "invierte")),
    S("02", "B", "R", r"El punto $(5,0)$ está:", r"sobre el eje $X$", (r"sobre el eje $Y$", "confunde los ejes"), (r"en el cuadrante I", "no ve el cero"), (r"en el origen", "confunde")),
    S("02", "M", "A", r"Un punto tiene abscisa positiva y ordenada negativa. ¿En qué cuadrante está?", r"IV", (r"II", "invierte los signos"), (r"III", "confunde"), (r"I", "ignora el signo")),
    S("02", "M", "A", r"Si $P(a,b)$ está en el cuadrante III, ¿dónde está $Q(-a,b)$?", r"en el cuadrante IV", (r"en el cuadrante I", "cambia ambos signos"), (r"en el cuadrante II", "cambia el signo de $b$"), (r"en el cuadrante III", "no cambia")),
    S("02", "A", "A", r"¿Para qué valores de $k$ el punto $(3,\ k+4)$ está en el cuadrante IV?", r"$k<-4$", (r"$k>-4$", "invierte la desigualdad"), (r"$k<4$", "error de signo"), (r"$k=-4$", "confunde con el eje")),
    S("02", "M", "M", r"En un mapa con cuadrícula, la plaza está en el origen y el colegio en $(-3,-2)$. ¿Hacia dónde está el colegio respecto de la plaza?", r"$3$ cuadras al oeste y $2$ al sur", (r"$3$ al este y $2$ al norte", "ignora los signos"), (r"$2$ al oeste y $3$ al sur", "intercambia"), (r"$3$ al oeste y $2$ al norte", "ignora un signo")),
    # 03 simetrías
    S("03", "B", "R", r"El simétrico de $(-2,5)$ respecto del eje $Y$ es:", r"$(2,5)$", (r"$(-2,-5)$", "usa el eje $X$"), (r"$(2,-5)$", "usa el origen"), (r"$(5,-2)$", "intercambia")),
    S("03", "B", "R", r"El simétrico de $(4,-3)$ respecto del origen es:", r"$(-4,3)$", (r"$(4,3)$", "cambia un signo"), (r"$(-4,-3)$", "cambia un signo"), (r"$(-3,4)$", "intercambia")),
    S("03", "M", "R", r"El simétrico de $A$ respecto del eje $X$ es $(6,1)$. ¿Cuál es $A$?", r"$(6,-1)$", (r"$(-6,1)$", "usa el eje $Y$"), (r"$(-6,-1)$", "usa el origen"), (r"$(1,6)$", "intercambia")),
    S("03", "M", "A", r"¿Qué puntos coinciden con su simétrico respecto del eje $X$?", r"los que están sobre el eje $X$", (r"los que están sobre el eje $Y$", "confunde los ejes"), (r"solo el origen", "se queda con un caso"), (r"ninguno", "no razona")),
    S("03", "A", "R", r"$P(2,3)$ se refleja en el eje $Y$ y luego en el eje $X$. ¿Dónde queda?", r"$(-2,-3)$", (r"$(-2,3)$", "aplica solo una"), (r"$(2,-3)$", "aplica solo una"), (r"$(3,2)$", "intercambia")),
    # 04 vectores
    S("04", "B", "R", r"¿Cuáles son las componentes del vector que va de $A(1,5)$ a $B(4,2)$?", r"$(3,-3)$", (r"$(-3,3)$", "resta al revés"), (r"$(5,7)$", "suma"), (r"$(3,3)$", "ignora el signo")),
    S("04", "M", "R", r"$P(-2,4)$ se traslada según $(5,-6)$. ¿Dónde queda?", r"$(3,-2)$", (r"$(-7,10)$", "resta"), (r"$(3,10)$", "resta solo la segunda"), (r"$(-10,-24)$", "multiplica")),
    S("04", "M", "M", r"Un dron parte de $(0,0)$ y vuela según $(4,3)$. ¿Dónde queda y a qué distancia del origen?", r"en $(4,3)$, a $5$ unidades", (r"en $(4,3)$, a $7$ unidades", "suma las componentes"), (r"en $(3,4)$, a $5$ unidades", "intercambia"), (r"en $(4,3)$, a $12$ unidades", "multiplica")),
    S("04", "A", "R", r"Un vector traslada $(1,1)$ a $(4,-1)$. ¿A dónde traslada el punto $(0,5)$?", r"$(3,3)$", (r"$(3,7)$", "error de signo"), (r"$(4,4)$", "suma mal"), (r"$(-3,7)$", "usa el vector opuesto")),
    S("04", "A", "A", r"Un vector tiene componentes $(0,-5)$. ¿Qué movimiento describe?", r"$5$ unidades hacia abajo", (r"$5$ unidades a la izquierda", "confunde la componente"), (r"$5$ hacia arriba", "ignora el signo"), (r"ningún movimiento", "ve el $0$")),
    # 05 figuras
    S("05", "B", "R", r"¿Cuál es la distancia entre $(3,-2)$ y $(3,6)$?", r"$8$", (r"$4$", "resta sin signo"), (r"$6$", "suma mal"), (r"$0$", "resta las abscisas")),
    S("05", "M", "R", r"Un rectángulo tiene vértices $(1,1)$, $(6,1)$, $(6,4)$ y $(1,4)$. ¿Cuál es su perímetro?", r"$16$", (r"$15$", "calcula el área"), (r"$8$", "suma dos lados"), (r"$20$", "usa lados $5$ y $5$")),
    S("05", "M", "R", r"Tres vértices de un cuadrado son $(0,0)$, $(4,0)$ y $(4,4)$. ¿Cuál es el cuarto?", r"$(0,4)$", (r"$(4,8)$", "sigue la dirección"), (r"$(8,4)$", "sigue la dirección"), (r"$(0,-4)$", "error de signo")),
    S("05", "M", "R", r"¿Cuál es el área del triángulo de vértices $(0,0)$, $(6,0)$ y $(0,4)$?", r"$12$", (r"$24$", "no divide por $2$"), (r"$10$", "suma"), (r"$20$", "calcula el perímetro aproximado")),
    S("05", "A", "R", r"¿Cuál es el área del paralelogramo de vértices $(0,0)$, $(5,0)$, $(7,3)$ y $(2,3)$?", r"$15$", (r"$21$", r"usa $7\cdot3$"), (r"$7{,}5$", "divide por $2$"), (r"$10$", r"usa $5\cdot2$")),
    S("05", "A", "R", r"¿Cuál es el punto medio entre $(2,7)$ y $(8,-1)$?", r"$(5,3)$", (r"$(10,6)$", "suma sin dividir"), (r"$(3,4)$", "resta y divide"), (r"$(6,-8)$", "resta")),
    S("05", "M", "A", r"Los puntos $(1,2)$, $(4,2)$ y $(4,6)$ forman un triángulo:", r"rectángulo", (r"equilátero", "no calcula"), (r"obtusángulo", "no ve el ángulo recto"), (r"isósceles rectángulo", "lados $3$ y $4$ distintos")),
    # 06 problemas
    S("06", "B", "M", r"En un juego de batalla naval, un barco ocupa $(2,3)$, $(3,3)$ y $(4,3)$. ¿Cuál es su orientación?", r"horizontal", (r"vertical", "confunde"), (r"diagonal", "confunde"), (r"no se puede saber", "no lee")),
    S("06", "M", "M", r"En un plano de la ciudad cada unidad es $100$ m. ¿Qué distancia hay, en línea recta, entre $(0,0)$ y $(6,8)$?", r"$1.000$ m", (r"$1.400$ m", "suma las componentes"), (r"$10$ m", "no aplica la escala"), (r"$100$ m", "confunde")),
    S("06", "M", "M", r"Una tortuga robot parte de $(-1,-1)$ y avanza $5$ a la derecha y $3$ hacia arriba. ¿Dónde queda?", r"$(4,2)$", (r"$(2,4)$", "intercambia"), (r"$(5,3)$", "olvida el punto de partida"), (r"$(-6,-4)$", "resta")),
    S("06", "A", "M", r"Una huerta rectangular tiene esquinas en $(-2,1)$ y $(4,5)$ (en metros) y lados paralelos a los ejes. ¿Cuántos metros de cerca necesita?", r"$20$ m", (r"$24$ m", "calcula el área"), (r"$10$ m", "suma dos lados"), (r"$16$ m", "usa ancho $2$")),
    S("06", "A", "M", r"Un taxi solo puede moverse por calles horizontales y verticales. ¿Cuántas cuadras recorre como mínimo de $(1,2)$ a $(5,-1)$?", r"$7$", (r"$5$", "usa la distancia en línea recta"), (r"$3$", "resta mal"), (r"$9$", "suma coordenadas")),
    S("01", "M", "M", r"En un teatro, el asiento «fila 5, butaca 8» se anota $(5,8)$. ¿Qué indica $(8,5)$?", r"fila $8$, butaca $5$", (r"el mismo asiento", "ignora el orden"), (r"fila $5$, butaca $8$", "ignora el orden"), (r"fila $13$", "suma")),
    S("03", "M", "M", r"Para diseñar una mariposa simétrica respecto del eje $Y$, un ala tiene un punto en $(3,2)$. ¿Dónde va el punto correspondiente de la otra ala?", r"$(-3,2)$", (r"$(3,-2)$", "usa el eje $X$"), (r"$(-3,-2)$", "usa el origen"), (r"$(2,3)$", "intercambia")),
    S("04", "M", "A", r"Si $\overrightarrow{AB}=(2,5)$, entonces $\overrightarrow{BA}$ es:", r"$(-2,-5)$", (r"$(2,5)$", "no cambia el sentido"), (r"$(5,2)$", "intercambia"), (r"$(-2,5)$", "cambia un signo")),
    S("05", "M", "R", r"¿Cuál es el área del rectángulo de vértices $(-2,-1)$, $(3,-1)$, $(3,2)$ y $(-2,2)$?", r"$15$", (r"$16$", "calcula el perímetro"), (r"$3$", "usa $3-(-2)=1$"), (r"$5$", "multiplica mal")),
    # VF
    V("01", "M", r"Los pares $(a,b)$ y $(b,a)$ son iguales solo si $a=b$.", True, r"Dos pares son iguales si sus componentes correspondientes lo son."),
    V("01", "B", r"El origen tiene coordenadas $(0,0)$.", True, r"Es el punto donde se cortan los ejes."),
    V("02", "B", r"El punto $(-1,-1)$ está en el cuadrante III.", True, r"Ambas coordenadas son negativas."),
    V("02", "M", r"Todos los puntos del cuadrante II tienen abscisa positiva.", False, r"En el cuadrante II la abscisa es negativa."),
    V("02", "A", r"El punto $(0,-3)$ está en el cuadrante IV.", False, r"Está sobre el eje $Y$, no en un cuadrante."),
    V("03", "B", r"El simétrico de $(a,b)$ respecto del eje $Y$ es $(-a,b)$.", True, r"Cambia el signo de la abscisa."),
    V("03", "M", r"El simétrico de un punto respecto del origen se obtiene cambiando los dos signos.", True, r"$(a,b)\to(-a,-b)$."),
    V("04", "M", r"Trasladar según $(3,-2)$ y luego según $(-3,2)$ deja el punto donde estaba.", True, r"Los vectores son opuestos y se anulan."),
    V("04", "A", r"Las componentes de $\overrightarrow{AB}$ se obtienen restando $A-B$.", False, r"Se calcula $B-A$: final menos inicial."),
    V("05", "M", r"La distancia entre $(1,4)$ y $(1,9)$ es $5$.", True, r"Misma abscisa: $|9-4|=5$."),
    V("05", "A", r"El punto medio entre $(0,0)$ y $(6,4)$ es $(3,2)$.", True, r"Se promedian las coordenadas."),
    V("05", "B", r"Los puntos $(1,1)$, $(2,2)$ y $(3,3)$ forman un triángulo.", False, r"Están alineados sobre la recta $y=x$."),
    V("06", "M", r"En un mapa con cuadrícula, ir de $(0,0)$ a $(3,4)$ por las calles exige recorrer $5$ cuadras.", False, r"Por las calles son $3+4=7$; $5$ es la distancia en línea recta."),
    V("06", "A", r"Si cada unidad del plano es $2$ m, un rectángulo de $3\times4$ unidades tiene $48$ m$^2$.", True, r"Mide $6\times8$ m, es decir, $48$ m$^2$."),
    # TP
    T("02", "M", "Relaciona cada condición con la ubicación del punto $(x,y)$.", [("$x>0$, $y>0$", "cuadrante I"), ("$x<0$, $y>0$", "cuadrante II"), ("$x<0$, $y<0$", "cuadrante III"), ("$x>0$, $y<0$", "cuadrante IV")], ["eje $X$"]),
    T("04", "B", "Relaciona cada vector con el movimiento que describe.", [("$(3,0)$", "$3$ a la derecha"), ("$(0,-2)$", "$2$ hacia abajo"), ("$(-4,0)$", "$4$ a la izquierda"), ("$(0,5)$", "$5$ hacia arriba")], ["$3$ hacia arriba"]),
    T("05", "M", "Relaciona cada par de puntos con su distancia.", [("$(1,2)$ y $(7,2)$", "$6$"), ("$(-3,0)$ y $(-3,4)$", "$4$"), ("$(0,0)$ y $(3,4)$", "$5$")], ["$7$"]),
    T("03", "B", "Relaciona cada transformación de $P(-3,2)$ con su imagen.", [("simetría respecto del eje $X$", "$(-3,-2)$"), ("simetría respecto del eje $Y$", "$(3,2)$"), ("simetría respecto del origen", "$(3,-2)$")], ["$(2,-3)$"]),
    T("01", "B", "Relaciona cada parte del plano cartesiano con su nombre.", [("eje horizontal", "eje de las abscisas"), ("eje vertical", "eje de las ordenadas"), ("punto $(0,0)$", "origen")], ["cuadrante"]),
    T("05", "A", "Relaciona cada polígono con su área.", [("rectángulo $(0,0)$, $(5,0)$, $(5,2)$, $(0,2)$", "$10$"), ("triángulo $(0,0)$, $(4,0)$, $(0,3)$", "$6$"), ("cuadrado $(1,1)$, $(4,1)$, $(4,4)$, $(1,4)$", "$9$")], ["$12$"]),
    T("04", "M", "Relaciona cada traslación de $P(1,1)$ con su imagen.", [("$(2,3)$", "$(3,4)$"), ("$(-1,-1)$", "$(0,0)$"), ("$(-3,2)$", "$(-2,3)$")], ["$(2,2)$"]),
    T("06", "M", "Relaciona cada situación con la herramienta del plano que la resuelve.", [("ubicar un asiento en un estadio", "par ordenado"), ("describir el desplazamiento de un robot", "vector"), ("diseñar un logo simétrico", "simetría respecto de un eje")], ["área de un círculo"]),
]
