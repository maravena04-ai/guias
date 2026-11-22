from aplicar import S, V, T

CARPETA = "contenido/datos/1M/probabilidad"

ITEMS = [
    S("01", "M", "R", r"En un curso de $40$, $18$ practican fútbol, $12$ básquetbol y $5$ ambos. ¿Cuántos no practican ninguno de los dos?", r"$15$", (r"$10$", "no descuenta los que practican ambos"), (r"$5$", "confunde con ambos"), (r"$25$", "resta solo fútbol y ambos")),
    S("02", "M", "M", r"El $60\%$ de los clientes compra pan, el $30\%$ compra leche y el $20\%$ compra ambos. ¿Qué porcentaje compra pan o leche?", r"$70\%$", (r"$90\%$", "suma sin restar"), (r"$50\%$", "resta mal"), (r"$110\%$", "suma todo")),
    S("03", "M", "M", r"Un semáforo está en verde el $40\%$ del tiempo. Si un auto pasa por dos semáforos independientes, ¿cuál es la probabilidad de encontrar ambos en verde?", r"$16\%$", (r"$80\%$", "suma"), (r"$40\%$", "considera uno"), (r"$20\%$", "divide por $2$")),
    S("04", "A", "M", r"En una bolsa hay $3$ caramelos de fresa y $2$ de limón. Ana saca uno, se lo come, y luego saca otro. ¿Cuál es la probabilidad de que ambos sean de limón?", r"$\dfrac{1}{10}$", (r"$\dfrac{4}{25}$", "supone reposición"), (r"$\dfrac{2}{5}$", "considera una extracción"), (r"$\dfrac{1}{5}$", "multiplica mal")),
    S("05", "A", "M", r"Un examen tiene $2$ preguntas de $4$ alternativas cada una. Si se responde al azar, ¿cuál es la probabilidad de acertar al menos una?", r"$\dfrac{7}{16}$", (r"$\dfrac{1}{2}$", r"suma $\dfrac14+\dfrac14$"), (r"$\dfrac{1}{16}$", "calcula ambas"), (r"$\dfrac{9}{16}$", "calcula ninguna")),
    S("06", "M", "R", r"En un paseo aleatorio de $2$ pasos (izquierda o derecha, con igual probabilidad) desde $0$, ¿cuál es la probabilidad de terminar en $0$?", r"$\dfrac12$", (r"$\dfrac14$", "cuenta un solo camino"), (r"$\dfrac13$", "usa tres posiciones"), (r"$0$", "cree que es imposible")),
    S("07", "A", "M", r"Un test detecta una falla con probabilidad $0{,}9$. Si se aplica dos veces de forma independiente, ¿cuál es la probabilidad de que la falla no sea detectada ninguna vez?", r"$0{,}01$", (r"$0{,}1$", "considera una vez"), (r"$0{,}81$", "calcula detectar ambas"), (r"$0{,}2$", "suma")),
    V("01", "B", r"$P(A)+P(A^c)=1$.", True, r"Un evento y su complemento cubren todo el espacio muestral."),
    V("01", "M", r"La intersección $A\cap B$ contiene los resultados que están en $A$ o en $B$.", False, r"Contiene los que están en ambos; «en $A$ o en $B$» es la unión."),
    V("02", "M", r"Si $P(A)=0{,}6$ y $P(B)=0{,}5$, entonces $A$ y $B$ no pueden ser mutuamente excluyentes.", True, r"Si lo fueran, $P(A\cup B)=1{,}1>1$."),
    V("03", "M", r"Si $A$ y $B$ son independientes, $P(A\cap B)=P(A)\cdot P(B)$.", True, r"Es la regla multiplicativa para eventos independientes."),
    V("03", "A", r"Al lanzar una moneda, que haya salido cara $4$ veces seguidas cambia la probabilidad del quinto lanzamiento.", False, r"Los lanzamientos son independientes: sigue siendo $\dfrac12$."),
    V("04", "B", r"Al sacar dos cartas sin reposición, el resultado de la primera afecta a la segunda.", True, r"Cambia la composición del mazo."),
    V("04", "M", r"En una urna con $2$ rojas y $2$ azules, la probabilidad de sacar dos rojas sin reposición es $\dfrac14$.", False, r"Es $\dfrac24\cdot\dfrac13=\dfrac16$."),
    V("05", "M", r"En un diagrama de árbol, se multiplican las probabilidades a lo largo de un camino.", True, r"Cada camino es una intersección de eventos sucesivos."),
    V("05", "A", r"En un diagrama de árbol, las probabilidades de todos los caminos suman $1$.", True, r"Los caminos cubren todos los resultados posibles."),
    V("07", "M", r"La probabilidad de «al menos uno» se puede calcular como $1-P(\text{ninguno})$.", True, r"Son eventos complementarios."),
    T("01", "B", "Relaciona cada operación con su significado.", [(r"$A\cup B$", "ocurre $A$ o $B$"), (r"$A\cap B$", "ocurren $A$ y $B$"), (r"$A^c$", "no ocurre $A$")], ["ocurre $A$ pero no $B$"]),
    T("02", "M", r"$P(A)=0{,}5$, $P(B)=0{,}3$ y $P(A\cap B)=0{,}1$. Relaciona.", [(r"$P(A\cup B)$", "$0{,}7$"), (r"$P(A^c)$", "$0{,}5$"), (r"$P(A\cap B)$", "$0{,}1$"), (r"$P(A\cap B^c)$", "$0{,}4$")], ["$0{,}8$"]),
    T("03", "M", "Se lanzan una moneda y un dado. Relaciona cada evento con su probabilidad.", [("cara y $6$", r"$\dfrac{1}{12}$"), ("sello y par", r"$\dfrac14$"), ("cara y número menor que $3$", r"$\dfrac16$")], [r"$\dfrac{1}{8}$"]),
    T("04", "A", "Urna con $3$ rojas y $2$ azules; se sacan dos sin reposición. Relaciona.", [("dos rojas", r"$\dfrac{3}{10}$"), ("dos azules", r"$\dfrac{1}{10}$"), ("una de cada color", r"$\dfrac{6}{10}$")], [r"$\dfrac{9}{25}$"]),
    T("06", "M", "Tabla de Galton de $3$ filas. Relaciona cada casillero (de $0$ a $3$) con su probabilidad.", [("casillero $0$", r"$\dfrac18$"), ("casillero $1$", r"$\dfrac38$"), ("casillero $1$ o $2$", r"$\dfrac34$")], [r"$\dfrac14$"]),
    T("02", "B", "Relaciona cada regla con su fórmula.", [("regla aditiva general", r"$P(A)+P(B)-P(A\cap B)$"), ("eventos excluyentes", r"$P(A)+P(B)$"), ("complemento", r"$1-P(A)$")], [r"$P(A)\cdot P(B)$"]),
    T("07", "A", "Se lanzan $3$ monedas. Relaciona cada evento con su probabilidad.", [("tres caras", r"$\dfrac18$"), ("exactamente dos caras", r"$\dfrac38$"), ("al menos una cara", r"$\dfrac78$")], [r"$\dfrac12$"]),
    T("05", "M", "Relaciona cada situación con la regla que se usa.", [("dos lanzamientos de un dado", "eventos independientes"), ("dos cartas sin reposición", "eventos dependientes"), ("sacar rey o corazón en una carta", "regla aditiva")], ["regla de tres"]),
]
