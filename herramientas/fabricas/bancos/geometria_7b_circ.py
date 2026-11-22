from aplicar import S, V, T

CARPETA = "contenido/geometria/7B/circ"

ITEMS = [
    # 01
    S("01", "B", "P", r"¿Qué es la circunferencia?", r"el conjunto de puntos que están a la misma distancia de un centro", (r"la región encerrada por una línea curva", "la confunde con el círculo"), (r"un polígono de muchos lados", "confunde"), (r"el diámetro de un círculo", "confunde")),
    S("01", "B", "R", r"Una circunferencia tiene radio $6$ cm. Un punto a $4$ cm del centro es:", r"interior", (r"exterior", "invierte"), (r"de la circunferencia", "confunde"), (r"el centro", "confunde")),
    S("01", "M", "A", r"Una antena de radio cubre $8$ km a la redonda. Una casa está a $8$ km de la antena. ¿Dónde se ubica respecto de la zona de cobertura?", r"justo en el borde", (r"fuera de la zona", "no ve la igualdad"), (r"en el interior", "confunde"), (r"en el centro", "confunde")),
    S("01", "M", "R", r"Un punto está en una circunferencia de diámetro $14$ cm. ¿A qué distancia del centro está?", r"$7$ cm", (r"$14$ cm", "usa el diámetro"), (r"$28$ cm", "duplica"), (r"$3{,}5$ cm", "divide por $4$")),
    # 02 elementos
    S("02", "B", "P", r"El segmento que une dos puntos de la circunferencia se llama:", r"cuerda", (r"radio", "une el centro"), (r"tangente", "es una recta"), (r"arco", "es una parte de la curva")),
    S("02", "B", "R", r"Si el radio mide $9$ cm, el diámetro mide:", r"$18$ cm", (r"$4{,}5$ cm", "divide"), (r"$81$ cm", "eleva al cuadrado"), (r"$9\pi$ cm", r"multiplica por $\pi$")),
    S("02", "M", "A", r"¿Cuál es la cuerda de mayor longitud en una circunferencia?", r"el diámetro", (r"el radio", "no es cuerda"), (r"la tangente", "no es cuerda"), (r"todas miden lo mismo", "confunde")),
    S("02", "M", "A", r"Una recta que corta a la circunferencia en dos puntos se llama:", r"secante", (r"tangente", "la toca en un punto"), (r"exterior", "no la toca"), (r"radio", "es un segmento")),
    S("02", "A", "A", r"¿Qué ángulo forma una recta tangente con el radio en el punto de tangencia?", r"$90^\circ$", (r"$45^\circ$", "confunde"), (r"$180^\circ$", "confunde"), (r"depende del radio", "no conoce la propiedad")),
    # 03 longitud
    S("03", "B", "R", r"La longitud de una circunferencia de diámetro $10$ cm es:", r"$10\pi$ cm", (r"$20\pi$ cm", "usa el diámetro como radio"), (r"$25\pi$ cm", "calcula el área"), (r"$5\pi$ cm", "usa el radio sin multiplicar por $2$")),
    S("03", "M", "R", r"Con $\pi\approx3{,}14$, ¿cuánto mide una circunferencia de radio $4$ cm?", r"$25{,}12$ cm", (r"$12{,}56$ cm", "olvida multiplicar por $2$"), (r"$50{,}24$ cm", "calcula el área"), (r"$7{,}14$ cm", "suma")),
    S("03", "M", "R", r"Una circunferencia mide $31{,}4$ cm. Con $\pi\approx3{,}14$, ¿cuál es su diámetro?", r"$10$ cm", (r"$5$ cm", "da el radio"), (r"$20$ cm", "duplica"), (r"$98{,}6$ cm", "multiplica")),
    S("03", "A", "A", r"Si se mide el contorno y el diámetro de cualquier objeto circular y se divide uno por otro, siempre se obtiene aproximadamente:", r"$3{,}14$", (r"$2$", "confunde con radio y diámetro"), (r"$6{,}28$", "divide por el radio"), (r"depende del tamaño", r"no conoce $\pi$")),
    S("03", "A", "R", r"Si el radio de una circunferencia aumenta en $1$ cm, ¿cuánto aumenta su longitud?", r"$2\pi$ cm", (r"$1$ cm", "aumento lineal directo"), (r"$\pi$ cm", "olvida el $2$"), (r"depende del radio inicial", "no razona")),
    # 04 área
    S("04", "B", "R", r"El área de un círculo de radio $3$ cm es:", r"$9\pi$ cm$^2$", (r"$6\pi$ cm$^2$", "calcula la longitud"), (r"$3\pi$ cm$^2$", "no eleva"), (r"$36\pi$ cm$^2$", "usa el diámetro")),
    S("04", "M", "R", r"Un círculo tiene área $49\pi$ cm$^2$. ¿Cuánto mide su diámetro?", r"$14$ cm", (r"$7$ cm", "da el radio"), (r"$24{,}5$ cm", "divide por $2$"), (r"$49$ cm", "copia")),
    S("04", "M", "M", r"Un aspersor riega en círculo hasta $5$ m de distancia. Con $\pi\approx3{,}14$, ¿qué superficie riega?", r"$78{,}5$ m$^2$", (r"$31{,}4$ m$^2$", "calcula la longitud"), (r"$15{,}7$ m$^2$", r"usa $\pi r$"), (r"$314$ m$^2$", "usa el diámetro")),
    S("04", "A", "A", r"Si el radio de un círculo se triplica, su área:", r"se multiplica por $9$", (r"se triplica", "aplica factor lineal"), (r"se multiplica por $6$", "duplica el factor"), (r"se multiplica por $27$", "eleva al cubo")),
    S("04", "A", "R", r"Una circunferencia mide $12\pi$ cm. ¿Cuál es el área del círculo?", r"$36\pi$ cm$^2$", (r"$144\pi$ cm$^2$", "usa $12$ como radio"), (r"$12\pi$ cm$^2$", "copia"), (r"$6\pi$ cm$^2$", "da el radio")),
    # 05 arco y sector
    S("05", "B", "R", r"¿Qué fracción del círculo es un sector de $60^\circ$?", r"$\dfrac16$", (r"$\dfrac13$", r"divide por $180^\circ$"), (r"$\dfrac{1}{60}$", "confunde"), (r"$\dfrac14$", r"confunde con $90^\circ$")),
    S("05", "M", "R", r"Un arco de $90^\circ$ en una circunferencia de radio $8$ cm mide:", r"$4\pi$ cm", (r"$16\pi$ cm", "da la circunferencia"), (r"$8\pi$ cm", "divide por $2$"), (r"$2\pi$ cm", "divide por $8$")),
    S("05", "M", "R", r"El área de un sector de $45^\circ$ con radio $4$ cm es:", r"$2\pi$ cm$^2$", (r"$16\pi$ cm$^2$", "da el círculo"), (r"$4\pi$ cm$^2$", "divide por $4$"), (r"$\pi$ cm$^2$", "divide por $16$")),
    S("05", "M", "M", r"Una pizza de $30$ cm de diámetro se corta en $8$ trozos iguales. Con $\pi\approx3{,}14$, ¿qué área tiene cada trozo?", r"$\approx88{,}3$ cm$^2$", (r"$\approx353{,}3$ cm$^2$", "usa el diámetro como radio"), (r"$\approx706{,}5$ cm$^2$", "da la pizza entera"), (r"$\approx11{,}8$ cm$^2$", "divide la longitud")),
    S("05", "A", "R", r"Un sector de radio $6$ cm tiene área $6\pi$ cm$^2$. ¿Cuánto mide su ángulo del centro?", r"$60^\circ$", (r"$36^\circ$", "divide por $6$"), (r"$30^\circ$", "divide mal"), (r"$120^\circ$", "duplica")),
    # 06 segmento, corona
    S("06", "M", "R", r"Una corona circular tiene radios $6$ y $4$ cm. ¿Cuál es su área?", r"$20\pi$ cm$^2$", (r"$4\pi$ cm$^2$", "resta radios y eleva"), (r"$52\pi$ cm$^2$", "suma"), (r"$2\pi$ cm$^2$", "resta radios")),
    S("06", "M", "M", r"Un CD tiene radio exterior $6$ cm y un agujero de radio $1$ cm. ¿Cuál es el área del disco?", r"$35\pi$ cm$^2$", (r"$25\pi$ cm$^2$", "resta y eleva"), (r"$36\pi$ cm$^2$", "no resta el agujero"), (r"$37\pi$ cm$^2$", "suma")),
    S("06", "A", "R", r"Un trapecio circular de $90^\circ$ está entre radios $4$ y $2$ cm. ¿Cuál es su área?", r"$3\pi$ cm$^2$", (r"$12\pi$ cm$^2$", "no toma la fracción"), (r"$\pi$ cm$^2$", "resta y eleva"), (r"$4\pi$ cm$^2$", "usa solo el radio mayor")),
    S("06", "A", "A", r"Un camino circular de $1$ m de ancho rodea una fuente de radio $3$ m. ¿Cómo se calcula su área?", r"$\pi\cdot4^2-\pi\cdot3^2$", (r"$\pi\cdot1^2$", "usa el ancho"), (r"$\pi\cdot(4-3)$", "resta sin elevar"), (r"$2\pi\cdot4$", "calcula una longitud")),
    # 07 regiones sombreadas
    S("07", "M", "R", r"Un círculo de radio $5$ cm está inscrito en un cuadrado. ¿Cuál es el área del cuadrado?", r"$100$ cm$^2$", (r"$25$ cm$^2$", "usa lado $5$"), (r"$25\pi$ cm$^2$", "da el círculo"), (r"$50$ cm$^2$", r"usa $2\cdot5^2$")),
    S("07", "M", "R", r"Un semicírculo de radio $4$ cm, ¿qué área tiene?", r"$8\pi$ cm$^2$", (r"$16\pi$ cm$^2$", "da el círculo"), (r"$4\pi$ cm$^2$", "divide por $4$"), (r"$2\pi$ cm$^2$", "divide de más")),
    S("07", "A", "R", r"Dentro de un círculo de radio $6$ cm se dibujan dos círculos de radio $3$ cm, tangentes entre sí. ¿Qué área queda sombreada fuera de los pequeños?", r"$18\pi$ cm$^2$", (r"$27\pi$ cm$^2$", "resta uno"), (r"$0$", "cree que lo llenan"), (r"$9\pi$ cm$^2$", "da uno pequeño")),
    S("07", "A", "R", r"Un rectángulo de $10\times4$ cm tiene un semicírculo de diámetro $4$ cm en cada extremo, por dentro. Con $\pi\approx3$, ¿qué área queda sin cubrir?", r"$28$ cm$^2$", (r"$34$ cm$^2$", "resta un semicírculo"), (r"$16$ cm$^2$", "usa radio $4$"), (r"$40$ cm$^2$", "no resta")),
    # 08 problemas
    S("08", "M", "M", r"Una rueda de bicicleta tiene $60$ cm de diámetro. ¿Cuánto avanza en una vuelta? (usa $\pi\approx3{,}14$)", r"$188{,}4$ cm", (r"$376{,}8$ cm", "usa el diámetro como radio"), (r"$94{,}2$ cm", r"usa $\pi r$"), (r"$2.826$ cm", "calcula el área")),
    S("08", "M", "M", r"Una pista circular tiene $50$ m de radio. ¿Cuántas vueltas completas da un corredor en $1$ km aproximadamente? (usa $\pi\approx3{,}14$)", r"$3$ vueltas", (r"$10$ vueltas", "usa el diámetro"), (r"$20$ vueltas", "divide por $50$"), (r"$6$ vueltas", r"usa $\pi r$")),
    S("08", "A", "M", r"Una mesa redonda de $1{,}2$ m de diámetro se cubre con un mantel que cuelga $20$ cm por todo el borde. ¿Qué diámetro debe tener el mantel?", r"$1{,}6$ m", (r"$1{,}4$ m", "suma una vez"), (r"$1{,}22$ m", "suma mal las unidades"), (r"$2$ m", "suma de más")),
    # VF
    V("02", "B", r"El diámetro mide el doble que el radio.", True, r"$d=2r$."),
    V("02", "M", r"El radio es una cuerda.", False, r"Une el centro con la circunferencia; una cuerda une dos puntos de la circunferencia."),
    V("02", "A", r"Una tangente es perpendicular al radio en el punto de tangencia.", True, r"Es una propiedad de la tangente."),
    V("03", "M", r"La longitud de la circunferencia es $\pi$ veces el diámetro.", True, r"$L=2\pi r=\pi d$."),
    V("03", "A", r"Si el diámetro se duplica, la longitud de la circunferencia se cuadruplica.", False, r"Se duplica; la longitud es proporcional al diámetro."),
    V("04", "B", r"El área de un círculo de radio $r$ es $\pi r^2$.", True, r"Es la fórmula del área del círculo."),
    V("04", "M", r"Un círculo de radio $2$ tiene área $4\pi$ y longitud $4\pi$.", True, r"$\pi\cdot2^2=4\pi$ y $2\pi\cdot2=4\pi$."),
    V("05", "M", r"El área de un sector de $180^\circ$ es la mitad del área del círculo.", True, r"$\dfrac{180}{360}=\dfrac12$."),
    V("06", "B", r"Una corona circular se forma entre dos circunferencias concéntricas.", True, r"Es la región entre ellas."),
    V("07", "M", r"El área sombreada entre un cuadrado y su círculo inscrito es $a^2-\pi\left(\dfrac a2\right)^2$.", True, r"El radio del círculo inscrito es la mitad del lado."),
    V("08", "M", r"El número de vueltas de una rueda se calcula dividiendo la distancia por la longitud de la rueda.", True, r"Cada vuelta avanza una circunferencia."),
    # TP
    T("02", "B", "Relaciona cada elemento con su descripción.", [("radio", "une el centro con un punto de la circunferencia"), ("cuerda", "une dos puntos de la circunferencia"), ("diámetro", "cuerda que pasa por el centro"), ("tangente", "recta que toca la circunferencia en un punto")], ["recta que no la toca"]),
    T("04", "M", "Relaciona cada círculo con su área.", [("radio $2$", r"$4\pi$"), ("radio $5$", r"$25\pi$"), ("diámetro $6$", r"$9\pi$"), ("diámetro $2$", r"$\pi$")], [r"$10\pi$"]),
    T("03", "M", "Relaciona cada circunferencia con su longitud.", [("radio $3$", r"$6\pi$"), ("diámetro $8$", r"$8\pi$"), ("radio $7$", r"$14\pi$")], [r"$49\pi$"]),
    T("01", "B", "Radio $5$ cm. Relaciona cada distancia al centro con la posición del punto.", [("$3$ cm", "interior"), ("$5$ cm", "en la circunferencia"), ("$8$ cm", "exterior")], ["en el centro"]),
    T("06", "M", "Relaciona cada región con la fórmula de su área.", [("corona", r"$\pi(R^2-r^2)$"), (r"sector de $\alpha$", r"$\dfrac{\alpha}{360^\circ}\pi r^2$"), ("semicírculo", r"$\dfrac{\pi r^2}{2}$")], [r"$2\pi r$"]),
    T("07", "A", "Cuadrado de lado $4$ con figuras circulares. Relaciona cada área.", [("círculo inscrito", r"$4\pi$"), ("semicírculo de diámetro igual al lado", r"$2\pi$"), ("cuadrado", "$16$"), ("cuadrado menos el círculo inscrito", r"$16-4\pi$")], [r"$16\pi$"]),
    T("08", "M", "Relaciona cada pregunta con lo que se calcula.", [("cuánto avanza una rueda en una vuelta", "longitud de la circunferencia"), ("cuánto pasto hay en un jardín circular", "área del círculo"), ("qué parte de una pizza es un trozo de $45^\\circ$", "un octavo del círculo")], ["volumen"]),
    T("05", "B", "Relaciona cada ángulo del centro con la fracción de la circunferencia.", [(r"$30^\circ$", r"$\dfrac{1}{12}$"), (r"$72^\circ$", r"$\dfrac15$"), (r"$240^\circ$", r"$\dfrac23$")], [r"$\dfrac{1}{30}$"]),
]
