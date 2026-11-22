from aplicar import S, V, T

CARPETA = "contenido/geometria/7B/ang"

ITEMS = [
    S("01", "B", "P", r"¿Qué figura tiene un origen y se extiende indefinidamente en un solo sentido?", r"un rayo", (r"un segmento", "tiene dos extremos"), (r"una recta", "no tiene origen"), (r"un ángulo", "confunde")),
    S("01", "M", "A", r"¿Cuántas rectas distintas pasan por dos puntos distintos?", r"exactamente una", (r"dos", "confunde"), (r"infinitas", "confunde con un punto"), (r"ninguna", "sin sentido")),
    S("02", "B", "R", r"Un ángulo de una vuelta completa mide:", r"$360^\circ$", (r"$180^\circ$", "da media vuelta"), (r"$90^\circ$", "da un cuarto"), (r"$100^\circ$", "usa base decimal")),
    S("02", "M", "R", r"La bisectriz de un ángulo lo divide en dos ángulos de $37^\circ 30'$. ¿Cuánto mide el ángulo?", r"$75^\circ$", (r"$74^\circ 60'$", "no convierte"), (r"$37^\circ 30'$", "copia"), (r"$18^\circ 45'$", "divide")),
    S("03", "M", "R", r"$120^\circ-45^\circ 35'$ es igual a:", r"$74^\circ 25'$", (r"$75^\circ 35'$", "no pide prestado"), (r"$75^\circ 25'$", "resta mal los minutos"), (r"$74^\circ 35'$", "olvida restar los minutos")),
    S("03", "A", "R", r"$\dfrac{100^\circ 30'}{3}$ es igual a:", r"$33^\circ 30'$", (r"$33^\circ 10'$", "divide solo los minutos"), (r"$33{,}3^\circ$", "ignora los minutos"), (r"$34^\circ$", "redondea")),
    S("04", "B", "R", r"Un ángulo de $90^\circ$ se llama:", r"recto", (r"agudo", "confunde"), (r"llano", r"confunde con $180^\circ$"), (r"obtuso", "confunde")),
    S("04", "M", "A", r"Si $\alpha$ es agudo, entonces $180^\circ-\alpha$ es:", r"obtuso", (r"agudo", "no razona"), (r"recto", "confunde"), (r"cóncavo", "confunde")),
    S("05", "M", "R", r"Dos ángulos adyacentes miden $3x$ y $x+20^\circ$. ¿Cuánto mide el mayor?", r"$120^\circ$", (r"$40^\circ$", "da $x$"), (r"$60^\circ$", "da el menor"), (r"$135^\circ$", r"iguala a $90^\circ$")),
    S("05", "A", "A", r"Dos rectas se cortan y uno de los ángulos mide $70^\circ$. ¿Cuánto miden los otros tres?", r"$110^\circ$, $70^\circ$ y $110^\circ$", (r"$70^\circ$, $70^\circ$ y $70^\circ$", "cree que todos son iguales"), (r"$20^\circ$, $70^\circ$ y $20^\circ$", "usa complementos"), (r"$110^\circ$, $110^\circ$ y $110^\circ$", "no usa opuestos")),
    S("06", "B", "R", r"El suplemento de $48^\circ$ es:", r"$132^\circ$", (r"$42^\circ$", "da el complemento"), (r"$312^\circ$", "da el conjugado"), (r"$142^\circ$", "resta mal")),
    S("06", "M", "R", r"El conjugado de $215^\circ$ es:", r"$145^\circ$", (r"$35^\circ$", r"resta de $180^\circ$ al revés"), (r"$125^\circ$", "resta mal"), (r"no tiene", "confunde")),
    S("06", "A", "R", r"Un ángulo mide el doble de su complemento. ¿Cuánto mide?", r"$60^\circ$", (r"$30^\circ$", "da el complemento"), (r"$120^\circ$", "usa el suplemento"), (r"$45^\circ$", "iguala")),
    S("07", "B", "A", r"Con $L_1\parallel L_2$ cortadas por una transversal, los ángulos alternos internos son:", r"congruentes", (r"suplementarios", "confunde con colaterales"), (r"complementarios", "confunde"), (r"siempre rectos", "confunde")),
    S("07", "M", "R", r"Con $L_1\parallel L_2$, dos ángulos colaterales internos miden $x$ y $2x$. ¿Cuánto mide $x$?", r"$60^\circ$", (r"$90^\circ$", r"iguala a $180^\circ$ mal"), (r"$120^\circ$", "da el otro"), (r"$30^\circ$", "usa complemento")),
    S("08", "B", "R", r"La suma de los ángulos interiores de un octógono es:", r"$1.080^\circ$", (r"$1.440^\circ$", r"usa $n\cdot180^\circ$"), (r"$900^\circ$", "usa $n-3$"), (r"$360^\circ$", "da los exteriores")),
    S("08", "M", "R", r"El ángulo exterior de un hexágono regular mide:", r"$60^\circ$", (r"$120^\circ$", "da el interior"), (r"$720^\circ$", "da la suma"), (r"$30^\circ$", "divide por $12$")),
    S("08", "A", "R", r"¿Cuántos lados tiene un polígono cuyos ángulos interiores suman $1.800^\circ$?", r"$12$", (r"$10$", r"divide por $180^\circ$ sin sumar $2$"), (r"$11$", "suma $1$"), (r"$5$", r"divide por $360^\circ$")),
    S("09", "M", "M", r"¿Qué ángulo recorre el minutero en $20$ minutos?", r"$120^\circ$", (r"$20^\circ$", "un grado por minuto"), (r"$60^\circ$", r"un tercio de $180^\circ$"), (r"$200^\circ$", r"$10^\circ$ por minuto")),
    S("09", "M", "M", r"Un barco gira $35^\circ$ a babor y luego $80^\circ$ más en el mismo sentido. ¿Cuánto le falta para dar media vuelta?", r"$65^\circ$", (r"$115^\circ$", "da lo girado"), (r"$245^\circ$", "usa la vuelta completa"), (r"$45^\circ$", "resta mal")),
    S("09", "A", "M", r"Una rampa forma $18^\circ$ con el suelo. ¿Qué ángulo forma con una pared vertical en el punto donde se apoya?", r"$72^\circ$", (r"$162^\circ$", "usa suplemento"), (r"$18^\circ$", "copia"), (r"$108^\circ$", r"suma $90^\circ$")),
    S("09", "A", "M", r"¿Qué ángulo forman las manecillas a las 9:00?", r"$90^\circ$", (r"$270^\circ$", "da el conjugado como respuesta única"), (r"$45^\circ$", "confunde"), (r"$180^\circ$", "confunde con las 6:00")),
    V("04", "A", r"Un ángulo cóncavo mide más de $180^\circ$ y menos de $360^\circ$.", True, r"Es la definición de ángulo cóncavo."),
    T("05", "M", "Relaciona cada par de ángulos con su propiedad.", [("opuestos por el vértice", "son congruentes"), ("adyacentes", "suman $180^\\circ$".replace("\\\\","\\")), ("consecutivos", "comparten vértice y un lado")], ["suman $90^\\circ$".replace("\\\\","\\")]),
    T("03", "M", "Relaciona cada medida con su equivalente.", [(r"$12{,}5^\circ$", r"$12^\circ 30'$"), (r"$40{,}25^\circ$", r"$40^\circ 15'$"), (r"$7{,}75^\circ$", r"$7^\circ 45'$")], [r"$12^\circ 50'$"]),
    T("09", "B", "Relaciona cada hora con el ángulo menor entre las manecillas.", [("3:00", r"$90^\circ$"), ("6:00", r"$180^\circ$"), ("2:00", r"$60^\circ$"), ("1:00", r"$30^\circ$")], [r"$45^\circ$"]),
    T("01", "B", "Relaciona cada figura con su descripción.", [("recta", "no tiene extremos"), ("rayo", "tiene un origen"), ("segmento", "tiene dos extremos")], ["tiene tres extremos"]),
    T("02", "M", "Relaciona cada fracción de vuelta con su medida.", [(r"$\dfrac14$ de vuelta", r"$90^\circ$"), (r"$\dfrac12$ de vuelta", r"$180^\circ$"), (r"$\dfrac13$ de vuelta", r"$120^\circ$")], [r"$60^\circ$"]),
]
