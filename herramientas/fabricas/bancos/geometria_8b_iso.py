from aplicar import S, V, T

CARPETA = "contenido/geometria/8B/iso"

ITEMS = [
    # 01 transformaciones
    S("01", "B", "P", r"¿Qué conserva toda isometría?", r"la forma y el tamaño de la figura", (r"solo la forma", "confunde con semejanza"), (r"solo la posición", "confunde"), (r"solo la orientación", "la reflexión no la conserva")),
    S("01", "B", "P", r"¿Cuál de estas transformaciones no es una isometría?", r"una ampliación al triple", (r"una traslación", "no reconoce la isometría"), (r"una rotación", "no reconoce la isometría"), (r"una reflexión", "no reconoce la isometría")),
    S("01", "M", "A", r"Un triángulo de área $12$ cm$^2$ se rota $90^\circ$. ¿Qué área tiene la imagen?", r"$12$ cm$^2$", (r"$24$ cm$^2$", "cree que cambia el área"), (r"$6$ cm$^2$", "cree que cambia el área"), (r"depende del centro de rotación", "no sabe que se conserva")),
    S("01", "M", "A", r"Se escribe la palabra «ROMA» y se le aplica una transformación; el resultado se lee como en un espejo. ¿Qué isometría se aplicó?", r"una reflexión", (r"una traslación", "no reconoce el cambio de orientación"), (r"una rotación de $90^\circ$", "confunde"), (r"una rotación de $360^\circ$", "es la identidad")),
    S("01", "A", "A", r"Una figura y su imagen tienen la misma orientación y ningún punto fijo. La isometría es:", r"una traslación", (r"una reflexión", "la reflexión invierte la orientación"), (r"una rotación", "la rotación tiene un punto fijo"), (r"una simetría central", "tiene un punto fijo")),
    # 02 traslación
    S("02", "B", "R", r"El punto $A(-1,4)$ se traslada según el vector $(3,-2)$. ¿Dónde queda?", r"$(2,2)$", (r"$(-4,6)$", "resta el vector"), (r"$(2,6)$", "suma mal la segunda coordenada"), (r"$(-3,-8)$", "multiplica")),
    S("02", "B", "R", r"¿Qué vector traslada $P(2,1)$ hasta $P'(7,-3)$?", r"$(5,-4)$", (r"$(-5,4)$", "resta al revés"), (r"$(9,-2)$", "suma"), (r"$(5,4)$", "error de signo")),
    S("02", "M", "R", r"El módulo del vector $(6,8)$ es:", r"$10$", (r"$14$", "suma las coordenadas"), (r"$100$", "no saca raíz"), (r"$48$", "multiplica")),
    S("02", "M", "R", r"Un triángulo con vértices $(0,0)$, $(2,0)$ y $(0,3)$ se traslada según $(-4,1)$. ¿Cuál es un vértice de la imagen?", r"$(-2,1)$", (r"$(6,-1)$", "resta el vector"), (r"$(-4,4)$", "suma mal"), (r"$(-2,0)$", "olvida la segunda coordenada")),
    S("02", "M", "M", r"Una pieza de ajedrez avanza $3$ casillas a la derecha y $2$ hacia abajo. Si estaba en $(4,5)$, ¿qué vector describe el movimiento y dónde queda?", r"$(3,-2)$; queda en $(7,3)$",
      (r"$(3,2)$; queda en $(7,7)$", "error de signo"), (r"$(-3,2)$; queda en $(1,7)$", "invierte las direcciones"), (r"$(2,-3)$; queda en $(6,2)$", "intercambia coordenadas")),
    S("02", "A", "R", r"Se aplica $T_{(2,-5)}$ y luego $T_{(-6,3)}$. ¿Qué traslación única equivale?", r"$T_{(-4,-2)}$", (r"$T_{(8,-8)}$", "resta los vectores"), (r"$T_{(-12,-15)}$", "multiplica"), (r"$T_{(4,2)}$", "error de signo")),
    # 03 reflexión axial
    S("03", "B", "R", r"La imagen de $(-4,3)$ por la reflexión respecto del eje $Y$ es:", r"$(4,3)$", (r"$(-4,-3)$", "refleja en el eje $X$"), (r"$(4,-3)$", "cambia ambos signos"), (r"$(3,-4)$", "intercambia")),
    S("03", "M", "R", r"La imagen de $(2,5)$ por la reflexión respecto de la recta $y=x$ es:", r"$(5,2)$", (r"$(-2,5)$", "refleja en el eje $Y$"), (r"$(-5,-2)$", "refleja en $y=-x$"), (r"$(2,-5)$", "refleja en el eje $X$")),
    S("03", "M", "R", r"La imagen de $(1,-2)$ por la reflexión respecto de la recta $y=1$ es:", r"$(1,4)$", (r"$(1,2)$", "refleja en el eje $X$"), (r"$(1,0)$", "suma $2$"), (r"$(1,3)$", "suma mal")),
    S("03", "M", "A", r"Un punto y su imagen por una reflexión son $(3,1)$ y $(3,7)$. ¿Cuál es el eje de reflexión?", r"$y=4$", (r"$x=3$", "toma la coordenada común"), (r"$y=6$", "usa la distancia"), (r"$y=3$", "promedia mal")),
    S("03", "A", "A", r"En una reflexión axial, el segmento que une un punto con su imagen es:", r"perpendicular al eje y es dividido por él en dos partes iguales",
      (r"paralelo al eje", "confunde"), (r"siempre horizontal", "depende del eje"), (r"de la misma longitud que el eje", "sin sentido")),
    S("03", "A", "M", r"Desde $A(1,2)$ se quiere llegar a $B(5,2)$ tocando el eje $X$ por el camino más corto. Se refleja $B$ en el eje $X$. ¿Qué punto se obtiene?", r"$(5,-2)$", (r"$(-5,2)$", "refleja en el eje $Y$"), (r"$(2,5)$", "intercambia"), (r"$(-5,-2)$", "cambia ambos signos")),
    # 04 simetría central
    S("04", "B", "R", r"La imagen de $(3,-5)$ por la simetría central respecto del origen es:", r"$(-3,5)$", (r"$(3,5)$", "cambia un signo"), (r"$(-3,-5)$", "cambia un signo"), (r"$(5,-3)$", "intercambia")),
    S("04", "M", "R", r"Un punto $P$ y su simétrico $P'$ respecto de un centro $C$ son $P(1,2)$ y $P'(7,8)$. ¿Cuál es $C$?", r"$(4,5)$", (r"$(6,6)$", "resta"), (r"$(8,10)$", "suma sin dividir"), (r"$(3,3)$", "divide la diferencia")),
    S("04", "M", "R", r"La imagen de $A(0,4)$ por la simetría de centro $C(1,1)$ es:", r"$(2,-2)$", (r"$(-1,3)$", "resta mal"), (r"$(1,5)$", "suma"), (r"$(0,-4)$", "usa el origen")),
    S("04", "A", "A", r"¿Cuál de estas letras tiene simetría central?", r"S", (r"A", "solo tiene eje vertical"), (r"E", "solo tiene eje horizontal"), (r"T", "solo tiene eje vertical")),
    S("04", "B", "A", r"La simetría central de $180^\circ$:", r"conserva la orientación", (r"invierte la orientación", "la confunde con la reflexión"), (r"cambia el tamaño", "no es isometría"), (r"no tiene puntos fijos", "el centro es fijo")),
    # 05 rotación
    S("05", "B", "R", r"$P(2,5)$ se rota $180^\circ$ con centro en el origen. ¿Dónde queda?", r"$(-2,-5)$", (r"$(-5,2)$", r"rota $90^\circ$"), (r"$(5,-2)$", r"rota $270^\circ$"), (r"$(2,-5)$", "refleja en el eje $X$")),
    S("05", "M", "R", r"$P(4,-1)$ se rota $90^\circ$ en sentido antihorario con centro en el origen. ¿Dónde queda?", r"$(1,4)$", (r"$(-1,-4)$", "rota en sentido horario"), (r"$(-4,1)$", r"rota $180^\circ$"), (r"$(-1,4)$", "error de signo")),
    S("05", "M", "R", r"$P(3,2)$ se rota $270^\circ$ en sentido antihorario con centro en el origen. ¿Dónde queda?", r"$(2,-3)$", (r"$(-2,3)$", r"rota $90^\circ$"), (r"$(-3,-2)$", r"rota $180^\circ$"), (r"$(3,-2)$", "refleja")),
    S("05", "M", "M", r"La manecilla de los minutos de un reloj avanza de las 12 a las 3. ¿Qué rotación describe?", r"$90^\circ$ en sentido horario", (r"$90^\circ$ en sentido antihorario", "confunde el sentido"), (r"$30^\circ$ en sentido horario", r"usa $30^\circ$ por número"), (r"$180^\circ$", "confunde")),
    S("05", "A", "R", r"$P(4,2)$ se rota $180^\circ$ con centro $C(1,1)$. ¿Dónde queda?", r"$(-2,0)$", (r"$(-4,-2)$", "usa el origen"), (r"$(3,1)$", "resta"), (r"$(-3,-1)$", "olvida sumar el centro")),
    S("05", "A", "R", r"¿Cuál es el menor ángulo de una rotación, con centro en el centro de un hexágono regular, que lo deja en la misma posición?", r"$60^\circ$", (r"$120^\circ$", "usa el ángulo interior"), (r"$90^\circ$", "lo confunde con el cuadrado"), (r"$30^\circ$", "divide por $12$")),
    # 06 composición
    S("06", "B", "A", r"Reflejar una figura dos veces en el mismo eje da:", r"la figura original", (r"una traslación", "confunde con ejes paralelos distintos"), (r"una rotación de $90^\circ$", "confunde"), (r"una figura invertida", "no compone")),
    S("06", "M", "A", r"La composición de dos reflexiones en ejes perpendiculares que se cortan en $O$ es:", r"una simetría central de centro $O$", (r"una traslación", "corresponde a ejes paralelos"), (r"una reflexión", "no compone"), (r"la identidad", "confunde")),
    S("06", "M", "R", r"$P(1,3)$ se refleja en el eje $X$ y luego en el eje $Y$. ¿Dónde queda?", r"$(-1,-3)$", (r"$(1,-3)$", "aplica una sola"), (r"$(-1,3)$", "aplica una sola"), (r"$(3,1)$", "intercambia")),
    S("06", "A", "R", r"$P(2,1)$ se rota $90^\circ$ antihorario en torno al origen y luego se traslada según $(3,0)$. ¿Dónde queda?", r"$(2,2)$", (r"$(5,1)$", "solo traslada"), (r"$(-1,5)$", "traslada primero"), (r"$(1,2)$", "rota mal")),
    S("06", "A", "A", r"Reflejar en $x=1$ y luego en $x=5$ equivale a trasladar según:", r"$(8,0)$", (r"$(4,0)$", "no duplica la distancia"), (r"$(6,0)$", "suma los ejes"), (r"$(0,8)$", "cambia la dirección")),
    # 07 simetrías de figuras y teselaciones
    S("07", "B", "R", r"¿Cuántos ejes de simetría tiene un triángulo equilátero?", r"$3$", (r"$1$", "piensa en el isósceles"), (r"$6$", "cuenta mal"), (r"$0$", "no los ve")),
    S("07", "B", "R", r"¿Cuántos ejes de simetría tiene un rectángulo que no es cuadrado?", r"$2$", (r"$4$", "lo confunde con el cuadrado"), (r"$1$", "cuenta uno"), (r"$0$", "no los ve")),
    S("07", "M", "A", r"¿Cuál de estos polígonos regulares no tesela el plano por sí solo?", r"el octógono", (r"el triángulo", "sí tesela"), (r"el cuadrado", "sí tesela"), (r"el hexágono", "sí tesela")),
    S("07", "M", "A", r"Un polígono regular tesela el plano si su ángulo interior:", r"divide exactamente a $360^\circ$", (r"es mayor que $90^\circ$", "criterio falso"), (r"es agudo", "criterio falso"), (r"divide a $180^\circ$", "usa el ángulo llano")),
    S("07", "A", "R", r"¿De qué orden es la simetría de rotación de un pentágono regular, y cuál es su ángulo mínimo?", r"orden $5$, $72^\circ$", (r"orden $5$, $108^\circ$", "usa el ángulo interior"), (r"orden $10$, $36^\circ$", "duplica"), (r"orden $4$, $90^\circ$", "lo confunde con el cuadrado")),
    # 08 problemas
    S("08", "M", "M", r"En un videojuego, un robot en $(0,0)$ ejecuta: trasladar $(2,3)$, reflejar en el eje $Y$. ¿Dónde termina?", r"$(-2,3)$", (r"$(2,-3)$", "refleja en el eje $X$"), (r"$(-2,-3)$", "simetría central"), (r"$(3,2)$", "intercambia")),
    S("08", "M", "M", r"Un logo cuadrado se gira $90^\circ$ cuatro veces seguidas. ¿Qué resultado se obtiene?", r"la posición original", (r"una rotación de $90^\circ$", "no suma"), (r"una reflexión", "confunde"), (r"una figura cuatro veces mayor", "confunde con homotecia")),
    S("08", "A", "M", r"Un diseñador traslada una baldosa según $(4,0)$ repetidas veces para cubrir una franja. Si la primera está en $x=1$, ¿en qué $x$ queda la quinta?", r"$x=17$", (r"$x=21$", "cuenta cinco traslaciones"), (r"$x=20$", r"multiplica $4\cdot5$"), (r"$x=5$", "suma una vez")),
    # VF
    V("02", "B", r"Una traslación conserva la orientación de la figura.", True, r"Solo desplaza la figura, sin girarla ni reflejarla."),
    V("02", "M", r"El vector que traslada $A$ a $B$ es el opuesto al que traslada $B$ a $A$.", True, r"$\overrightarrow{BA}=-\overrightarrow{AB}$."),
    V("03", "M", r"En una reflexión axial, los puntos del eje quedan fijos.", True, r"Su distancia al eje es cero."),
    V("03", "A", r"La reflexión en la recta $y=x$ transforma $(a,b)$ en $(-b,-a)$.", False, r"La transforma en $(b,a)$; $(-b,-a)$ es la reflexión en $y=-x$."),
    V("04", "M", r"En la simetría central, el centro es el punto medio entre cada punto y su imagen.", True, r"Por definición, $C$ es el punto medio de $\overline{PP'}$."),
    V("05", "B", r"Toda rotación tiene un punto que no se mueve.", True, r"El centro de rotación queda fijo."),
    V("05", "M", r"Una rotación de $90^\circ$ en torno al origen lleva $(x,y)$ a $(-y,x)$.", True, r"Es la regla para el sentido antihorario."),
    V("06", "M", r"La composición de dos reflexiones en ejes paralelos es una rotación.", False, r"Es una traslación; con ejes que se cortan es una rotación."),
    V("06", "A", r"El orden en que se aplican dos isometrías siempre da el mismo resultado.", False, r"La composición en general no es conmutativa; por ejemplo, rotar y trasladar."),
    V("07", "B", r"Un círculo tiene infinitos ejes de simetría.", True, r"Todo diámetro es eje de simetría."),
    V("07", "M", r"El hexágono regular tesela el plano.", True, r"Su ángulo interior de $120^\circ$ cabe $3$ veces en $360^\circ$."),
    V("08", "M", r"Un paso de baile «media vuelta» equivale a una rotación de $180^\circ$.", True, r"Media vuelta es la mitad de $360^\circ$."),
    # TP
    T("03", "B", r"Relaciona cada reflexión con la imagen de $P(2,5)$.", [("eje $X$", "$(2,-5)$"), ("eje $Y$", "$(-2,5)$"), ("recta $y=x$", "$(5,2)$"), ("recta $y=-x$", "$(-5,-2)$")], ["$(-2,-5)$"]),
    T("05", "M", r"Relaciona cada rotación antihoraria con centro en el origen con la imagen de $P(1,3)$.", [(r"$90^\circ$", "$(-3,1)$"), (r"$180^\circ$", "$(-1,-3)$"), (r"$270^\circ$", "$(3,-1)$")], ["$(3,1)$"]),
    T("02", "B", "Relaciona cada traslación de $P(0,0)$ con su imagen.", [("$T_{(3,1)}$", "$(3,1)$"), ("$T_{(-2,4)}$", "$(-2,4)$"), ("$T_{(0,-5)}$", "$(0,-5)$")], ["$(5,0)$"]),
    T("06", "M", "Relaciona cada composición con la isometría que resulta.", [("dos reflexiones en ejes paralelos", "una traslación"), ("dos reflexiones en ejes que se cortan", "una rotación"), ("dos traslaciones", "otra traslación")], ["una homotecia"]),
    T("07", "B", "Relaciona cada figura con su número de ejes de simetría.", [("cuadrado", "$4$"), ("triángulo equilátero", "$3$"), ("rectángulo", "$2$"), ("triángulo isósceles no equilátero", "$1$")], ["$6$"]),
    T("01", "M", "Relaciona cada isometría con una propiedad.", [("traslación", "no tiene puntos fijos"), ("reflexión", "invierte la orientación"), ("rotación", "tiene un único punto fijo")], ["cambia el tamaño"]),
    T("07", "A", "Relaciona cada polígono regular con su ángulo interior.", [("triángulo", r"$60^\circ$"), ("cuadrado", r"$90^\circ$"), ("pentágono", r"$108^\circ$"), ("hexágono", r"$120^\circ$")], [r"$135^\circ$"]),
    T("04", "M", "Relaciona cada punto con su imagen por la simetría de centro $C(1,1)$.", [("$(3,1)$", "$(-1,1)$"), ("$(1,4)$", "$(1,-2)$"), ("$(0,0)$", "$(2,2)$")], ["$(-3,-1)$"]),
]
