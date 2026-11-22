from aplicar import S, V, T

CARPETA = "contenido/geometria/7B/sec"

ITEMS = [
    # 01
    S("01", "B", "R", r"$M$ es punto medio de $\overline{AB}$ y $\overline{AM}=7{,}5$ cm. ¿Cuánto mide $\overline{AB}$?", r"$15$ cm", (r"$7{,}5$ cm", "copia"), (r"$3{,}75$ cm", "divide"), (r"$22{,}5$ cm", "triplica")),
    S("01", "M", "A", r"Un punto $P$ está sobre la simetral de $\overline{AB}$. ¿Qué se puede asegurar?", r"$\overline{PA}=\overline{PB}$", (r"$P$ es el punto medio de $\overline{AB}$", "solo si está en el segmento"), (r"$\overline{PA}=\overline{AB}$", "confunde"), (r"$P$ está sobre $\overline{AB}$", "confunde")),
    S("01", "M", "P", r"La distancia de un punto a una recta se mide:", r"por la perpendicular trazada desde el punto a la recta", (r"por cualquier segmento hasta la recta", "no es la mínima"), (r"por un segmento paralelo a la recta", "confunde"), (r"siempre en forma horizontal", "confunde")),
    S("01", "A", "R", r"La bisectriz de un ángulo de $84^\circ 30'$ forma ángulos de:", r"$42^\circ 15'$", (r"$42^\circ 30'$", "divide solo los grados"), (r"$42{,}15^\circ$", "mezcla sistemas"), (r"$169^\circ$", "duplica")),
    # 02 construcciones
    S("02", "B", "P", r"¿Qué instrumentos se usan en las construcciones clásicas?", r"regla sin marcas y compás", (r"transportador y escuadra", "no son clásicos"), (r"solo regla graduada", "confunde"), (r"compás y transportador", "confunde")),
    S("02", "M", "P", r"Para construir un ángulo de $60^\circ$ con regla y compás se dibuja:", r"un triángulo equilátero", (r"un cuadrado", r"da $90^\circ$"), (r"la bisectriz de un ángulo recto", r"da $45^\circ$"), (r"un hexágono", r"da $120^\circ$")),
    S("02", "M", "P", r"Para construir un ángulo de $45^\circ$ con regla y compás se puede:", r"trazar la bisectriz de un ángulo recto", (r"trazar la bisectriz de $60^\circ$", r"da $30^\circ$"), (r"trazar un triángulo equilátero", r"da $60^\circ$"), (r"trazar la simetral de un segmento", r"da $90^\circ$")),
    S("02", "A", "A", r"¿Qué construcción permite trazar una perpendicular a una recta por un punto de ella?", r"marcar dos puntos a igual distancia del punto y trazar la simetral entre ellos", (r"trazar la bisectriz de un ángulo agudo", "no da perpendicular"), (r"trazar un arco cualquiera", "incompleto"), (r"medir $90^\circ$ con el compás", "el compás no mide ángulos")),
    # 03 alturas
    S("03", "B", "P", r"La altura de un triángulo es el segmento:", r"perpendicular desde un vértice al lado opuesto o su prolongación", (r"desde un vértice al punto medio del lado opuesto", "es la transversal de gravedad"), (r"que divide un ángulo en dos iguales", "es la bisectriz"), (r"perpendicular a un lado por su punto medio", "es la simetral")),
    S("03", "M", "A", r"¿Dónde está el ortocentro de un triángulo rectángulo?", r"en el vértice del ángulo recto", (r"en el punto medio de la hipotenusa", "lo confunde con el circuncentro"), (r"fuera del triángulo", "confunde con obtusángulo"), (r"en el centro del triángulo", "generaliza")),
    S("03", "M", "R", r"Un triángulo tiene lados $a=10$ y $b=15$ cm, y $h_a=12$ cm. ¿Cuánto mide $h_b$?", r"$8$ cm", (r"$18$ cm", "invierte la proporción"), (r"$12$ cm", "copia"), (r"$7$ cm", "resta")),
    S("03", "A", "R", r"Un triángulo equilátero tiene lado $6$ cm. ¿Cuánto mide cada altura?", r"$3\sqrt3$ cm", (r"$6$ cm", "iguala al lado"), (r"$3$ cm", "toma la mitad"), (r"$6\sqrt3$ cm", "olvida dividir")),
    # 04 circuncentro
    S("04", "B", "P", r"El circuncentro es el punto de intersección de:", r"las simetrales", (r"las alturas", "es el ortocentro"), (r"las bisectrices", "es el incentro"), (r"las transversales de gravedad", "es el baricentro")),
    S("04", "M", "A", r"¿Dónde está el circuncentro de un triángulo obtusángulo?", r"fuera del triángulo", (r"dentro del triángulo", "generaliza el acutángulo"), (r"en un vértice", "confunde"), (r"en el punto medio del lado mayor", "confunde con el rectángulo")),
    S("04", "M", "R", r"El radio de la circunferencia circunscrita a un triángulo rectángulo de catetos $6$ y $8$ cm es:", r"$5$ cm", (r"$10$ cm", "da la hipotenusa"), (r"$7$ cm", "promedia los catetos"), (r"$2$ cm", "da el radio inscrito")),
    S("04", "A", "M", r"Se quiere ubicar una antena a igual distancia de tres casas. El punto se encuentra:", r"en la intersección de las simetrales del triángulo que forman", (r"en la intersección de las bisectrices", "da el incentro"), (r"en el baricentro", "no equidista"), (r"en el punto medio de la casa central", "confunde")),
    # 05 incentro
    S("05", "B", "P", r"El incentro es el centro de la circunferencia:", r"inscrita, tangente a los tres lados", (r"circunscrita", "confunde"), (r"que pasa por los puntos medios", "confunde"), (r"de radio igual a un lado", "confunde")),
    S("05", "M", "R", r"Si $\gamma=50^\circ$, ¿cuánto mide $\angle AIB$?", r"$115^\circ$", (r"$130^\circ$", r"usa $180^\circ-\gamma$"), (r"$25^\circ$", r"da $\gamma/2$"), (r"$100^\circ$", r"duplica $\gamma$")),
    S("05", "M", "R", r"Un triángulo tiene área $60$ cm$^2$ y perímetro $40$ cm. ¿Cuánto mide el radio inscrito?", r"$3$ cm", (r"$1{,}5$ cm", "usa el perímetro"), (r"$6$ cm", "duplica"), (r"$20$ cm", "da el semiperímetro")),
    S("05", "A", "M", r"Se quiere ubicar una fuente en un parque triangular a igual distancia de los tres caminos (lados). Se usa:", r"el incentro", (r"el circuncentro", "equidista de vértices"), (r"el ortocentro", "no equidista"), (r"el baricentro", "no equidista")),
    # 06 baricentro
    S("06", "B", "P", r"El baricentro divide cada transversal de gravedad en razón:", r"$2:1$ desde el vértice", (r"$1:1$", "cree que la divide por la mitad"), (r"$1:2$ desde el vértice", "invierte"), (r"$3:1$", "confunde")),
    S("06", "M", "R", r"Si $\overline{GM_c}=4$ cm, ¿cuánto mide la transversal $t_c$?", r"$12$ cm", (r"$8$ cm", r"da $\overline{CG}$"), (r"$6$ cm", "suma $2$"), (r"$16$ cm", "multiplica por $4$")),
    S("06", "M", "R", r"El baricentro del triángulo $A(1,2)$, $B(5,2)$, $C(3,8)$ es:", r"$(3,4)$", (r"$(9,12)$", "suma sin dividir"), (r"$(3,6)$", "divide por $2$"), (r"$(4,4)$", "suma mal")),
    S("06", "A", "M", r"Para equilibrar una placa triangular sobre la punta de un lápiz, ¿en qué punto se apoya?", r"en el baricentro", (r"en el incentro", "confunde"), (r"en el circuncentro", "confunde"), (r"en un vértice", "sin sentido")),
    # 07 medianas
    S("07", "B", "R", r"En un triángulo, la mediana paralela al lado $a=14$ cm mide:", r"$7$ cm", (r"$14$ cm", "copia"), (r"$28$ cm", "duplica"), (r"$3{,}5$ cm", "divide por $4$")),
    S("07", "M", "R", r"Un triángulo tiene lados $8$, $10$ y $12$ cm. ¿Cuál es el perímetro de su triángulo medial?", r"$15$ cm", (r"$30$ cm", "da el original"), (r"$7{,}5$ cm", "divide por $4$"), (r"$60$ cm", "duplica")),
    S("07", "A", "A", r"Las tres medianas dividen al triángulo en:", r"cuatro triángulos congruentes", (r"tres triángulos iguales", "cuenta mal"), (r"dos triángulos y un trapecio", "traza una"), (r"seis triángulos de igual área", "lo confunde con las transversales")),
    # 08 casos especiales
    S("08", "M", "A", r"En un triángulo equilátero, la altura, la bisectriz, la simetral y la transversal desde un mismo vértice:", r"coinciden", (r"son paralelas", "confunde"), (r"se cortan en cuatro puntos distintos", "confunde"), (r"solo coinciden la altura y la bisectriz", "incompleto")),
    S("08", "A", "R", r"En la recta de Euler de un triángulo, $\overline{HG}=10$ cm. ¿Cuánto mide $\overline{GO}$?", r"$5$ cm", (r"$10$ cm", "iguala"), (r"$20$ cm", "invierte"), (r"$15$ cm", "suma")),
    S("08", "A", "A", r"¿Qué punto notable no pertenece a la recta de Euler en general?", r"el incentro", (r"el ortocentro", "sí pertenece"), (r"el baricentro", "sí pertenece"), (r"el circuncentro", "sí pertenece")),
    # 09
    S("09", "M", "M", r"Un triángulo rectángulo tiene catetos $5$ y $12$ y la hipotenusa $13$. ¿Cuánto mide el radio de la circunferencia circunscrita?", r"$6{,}5$", (r"$13$", "da la hipotenusa"), (r"$2$", "da el radio inscrito"), (r"$8{,}5$", "promedia los catetos")),
    # VF
    V("01", "M", r"Todo punto de la bisectriz de un ángulo equidista de sus lados.", True, r"Es la propiedad que define a la bisectriz."),
    V("02", "M", r"Con regla y compás se puede construir un ángulo de $30^\circ$.", True, r"Se construye $60^\circ$ y se traza su bisectriz."),
    V("03", "B", r"Todo triángulo tiene tres alturas.", True, r"Una por cada vértice."),
    V("03", "A", r"El ortocentro siempre está dentro del triángulo.", False, r"En el obtusángulo está fuera y en el rectángulo, en un vértice."),
    V("04", "A", r"En un triángulo rectángulo, el circuncentro es el punto medio de la hipotenusa.", True, r"La hipotenusa es diámetro de la circunferencia circunscrita."),
    V("05", "M", r"El incentro siempre está dentro del triángulo.", True, r"Las bisectrices interiores se cortan dentro."),
    V("06", "M", r"El baricentro siempre está dentro del triángulo.", True, r"Las transversales de gravedad se cortan en el interior."),
    V("07", "B", r"Una mediana une los puntos medios de dos lados.", True, r"Es la definición de mediana."),
    V("08", "A", r"En la recta de Euler, el baricentro está entre el ortocentro y el circuncentro.", True, r"$H$, $G$ y $O$ están alineados con $\overline{HG}=2\,\overline{GO}$."),
    V("09", "M", r"Para encontrar el centro de una mesa redonda rota se pueden trazar simetrales de dos cuerdas.", True, r"Las simetrales de cuerdas pasan por el centro."),
    # TP
    T("03", "M", "Relaciona cada tipo de triángulo con la ubicación de su ortocentro.", [("acutángulo", "dentro del triángulo"), ("rectángulo", "en el vértice del ángulo recto"), ("obtusángulo", "fuera del triángulo")], ["en el punto medio de un lado"]),
    T("04", "M", "Relaciona cada tipo de triángulo con la ubicación de su circuncentro.", [("acutángulo", "dentro"), ("rectángulo", "en el punto medio de la hipotenusa"), ("obtusángulo", "fuera")], ["en un vértice"]),
    T("01", "B", "Relaciona cada elemento con su definición.", [("punto medio", "divide un segmento en dos partes iguales"), ("simetral", "perpendicular a un segmento por su punto medio"), ("bisectriz", "divide un ángulo en dos iguales")], ["une un vértice con el lado opuesto"]),
    T("06", "A", r"Transversal $t_a=18$ cm. Relaciona.", [(r"$\overline{AG}$", "$12$ cm"), (r"$\overline{GM_a}$", "$6$ cm"), (r"$\dfrac{\overline{AG}}{\overline{GM_a}}$", "$2$")], ["$9$ cm"]),
    T("05", "M", r"Relaciona cada ángulo $\gamma$ con $\angle AIB=90^\circ+\dfrac{\gamma}{2}$.", [(r"$\gamma=40^\circ$", r"$110^\circ$"), (r"$\gamma=60^\circ$", r"$120^\circ$"), (r"$\gamma=90^\circ$", r"$135^\circ$")], [r"$150^\circ$"]),
    T("07", "M", "Triángulo de lados $6$, $8$ y $10$. Relaciona cada mediana con su medida.", [("paralela al lado $6$", "$3$"), ("paralela al lado $8$", "$4$"), ("paralela al lado $10$", "$5$")], ["$12$"]),
    T("09", "A", "Relaciona cada problema con el punto notable que lo resuelve.", [("antena a igual distancia de tres pueblos", "circuncentro"), ("fuente a igual distancia de tres caminos", "incentro"), ("punto de equilibrio de una placa triangular", "baricentro")], ["ortocentro"]),
    T("02", "B", "Relaciona cada ángulo con su construcción con regla y compás.", [(r"$90^\circ$", "simetral de un segmento"), (r"$60^\circ$", "triángulo equilátero"), (r"$45^\circ$", "bisectriz de un ángulo recto"), (r"$30^\circ$", "bisectriz de un ángulo de $60^\\circ$".replace("\\\\","\\"))], [r"$120^\circ$"]),
]
