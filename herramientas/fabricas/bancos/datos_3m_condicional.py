from aplicar import S, V, T

CARPETA = "contenido/datos/3M/condicional"

ITEMS = [
    S("01", "M", "M", r"En un colegio, de $200$ estudiantes, $80$ usan lentes; de ellos, $50$ son mujeres. Si se elige al azar a alguien que usa lentes, ¿cuál es la probabilidad de que sea mujer?", r"$0{,}625$", (r"$0{,}25$", "divide por el total"), (r"$0{,}4$", r"da $P(\text{lentes})$"), (r"$0{,}5$", "supone mitad")),
    S("03", "M", "M", r"El $30\%$ de los días llueve. Si llueve, el bus se atrasa con probabilidad $0{,}6$. ¿Cuál es la probabilidad de que llueva y el bus se atrase?", r"$0{,}18$", (r"$0{,}9$", "suma"), (r"$0{,}6$", "da la condicional"), (r"$0{,}3$", "da la lluvia")),
    S("05", "A", "M", r"Una fábrica tiene dos máquinas: A produce el $60\%$ con $2\%$ de fallas y B el $40\%$ con $5\%$ de fallas. ¿Qué porcentaje de la producción total falla?", r"$3{,}2\%$", (r"$7\%$", "suma las tasas"), (r"$3{,}5\%$", "promedia sin ponderar"), (r"$1{,}2\%$", "considera solo A")),
    S("06", "A", "M", r"Con los datos anteriores (A: $60\%$, $2\%$ fallas; B: $40\%$, $5\%$ fallas), si una pieza falla, ¿cuál es la probabilidad de que venga de B?", r"$0{,}625$", (r"$0{,}4$", "da la producción de B"), (r"$0{,}05$", "da la tasa de B"), (r"$0{,}375$", "calcula para A")),
    V("01", "B", r"$P(A\mid B)$ se lee «probabilidad de $A$ dado $B$».", True, r"Es la notación de probabilidad condicional."),
    V("01", "M", r"En una tabla de doble entrada, $P(A\mid B)$ se calcula dividiendo por el total de la columna o fila de $B$.", True, r"Se restringe el espacio muestral a $B$."),
    V("02", "M", r"$P(A\mid B)=\dfrac{P(A\cap B)}{P(B)}$, con $P(B)>0$.", True, r"Es la definición de probabilidad condicional."),
    V("02", "A", r"Si $P(A\cap B)=0{,}12$ y $P(B)=0{,}4$, entonces $P(A\mid B)=0{,}048$.", False, r"$P(A\mid B)=\dfrac{0{,}12}{0{,}4}=0{,}3$."),
    V("03", "B", r"En un árbol, las ramas que salen de un mismo nodo suman $1$.", True, r"Representan todos los resultados posibles desde ese punto."),
    V("03", "M", r"Para obtener la probabilidad de un camino del árbol se suman las probabilidades de sus ramas.", False, r"Se multiplican."),
    V("04", "M", r"Dos eventos mutuamente excluyentes con probabilidades positivas no son independientes.", True, r"$P(A\cap B)=0\neq P(A)P(B)$."),
    V("04", "A", r"Si $A$ y $B$ son independientes, también lo son $A$ y $B^c$.", True, r"$P(A\cap B^c)=P(A)-P(A)P(B)=P(A)P(B^c)$."),
    V("05", "M", r"La probabilidad total suma las probabilidades de un evento a través de todos los caminos que llevan a él.", True, r"$P(B)=\sum P(A_i)P(B\mid A_i)$."),
    V("05", "A", r"Para usar la probabilidad total, los eventos $A_i$ deben formar una partición del espacio muestral.", True, r"Deben ser excluyentes y cubrir todos los casos."),
    V("06", "M", r"Si una enfermedad es muy rara, un test positivo puede tener baja probabilidad de indicar enfermedad, aunque el test sea bueno.", True, r"Los falsos positivos pueden superar a los verdaderos."),
    V("07", "M", r"$P(A\mid B)$ y $P(B\mid A)$ son iguales cuando $P(A)=P(B)$.", True, r"Ambas valen $\dfrac{P(A\cap B)}{P(A)}$."),
    V("07", "A", r"Confundir $P(A\mid B)$ con $P(B\mid A)$ es un error frecuente en la interpretación de pruebas judiciales y médicas.", True, r"Es la llamada falacia del fiscal."),
    T("01", "M", "Tabla: Hombres (fuma $10$, no fuma $40$); Mujeres (fuma $6$, no fuma $44$). Relaciona.", [(r"$P(\text{fuma}\mid\text{hombre})$", r"$0{,}2$"), (r"$P(\text{fuma}\mid\text{mujer})$", r"$0{,}12$"), (r"$P(\text{hombre}\mid\text{fuma})$", r"$0{,}625$"), (r"$P(\text{fuma})$", r"$0{,}16$")], [r"$0{,}1$"]),
    T("02", "M", r"$P(A)=0{,}5$, $P(B)=0{,}4$ y $P(A\cap B)=0{,}1$. Relaciona.", [(r"$P(A\mid B)$", r"$0{,}25$"), (r"$P(B\mid A)$", r"$0{,}2$"), (r"$P(A\cup B)$", r"$0{,}8$")], [r"$0{,}9$"]),
    T("03", "A", "Urna con $4$ rojas y $6$ azules; se sacan dos sin reposición. Relaciona.", [("roja y luego roja", r"$\dfrac{2}{15}$"), ("azul y luego azul", r"$\dfrac{1}{3}$"), ("roja y luego azul", r"$\dfrac{4}{15}$")], [r"$\dfrac{4}{25}$"]),
    T("04", "M", "Relaciona cada condición con su conclusión.", [(r"$P(A\mid B)=P(A)$", "$A$ y $B$ son independientes"), (r"$P(A\cap B)=0$", "$A$ y $B$ son excluyentes"), (r"$P(A\mid B)>P(A)$", "$B$ favorece a $A$")], ["$A$ es imposible"]),
    T("06", "A", r"Enfermedad con prevalencia $1\%$; test con $90\%$ de sensibilidad y $5\%$ de falsos positivos. Relaciona.", [("positivos verdaderos (por cada $1.000$)", "$9$"), ("falsos positivos (por cada $1.000$)", r"$\approx50$"), (r"$P(\text{enfermo}\mid\text{positivo})$", r"$\approx15\%$")], [r"$90\%$"]),
    T("05", "M", r"Dos urnas: se elige una al azar. Urna 1: $P(\text{roja})=0{,}3$; urna 2: $P(\text{roja})=0{,}7$. Relaciona.", [(r"$P(\text{roja})$", r"$0{,}5$"), (r"$P(\text{urna 1 y roja})$", r"$0{,}15$"), (r"$P(\text{urna 2 y roja})$", r"$0{,}35$")], [r"$1$"]),
    T("01", "B", "Relaciona cada frase con su notación.", [("probabilidad de $A$ sabiendo que ocurrió $B$", r"$P(A\mid B)$"), ("probabilidad de que ocurran $A$ y $B$", r"$P(A\cap B)$"), ("probabilidad de que ocurra $A$ o $B$", r"$P(A\cup B)$")], [r"$P(A^c)$"]),
    T("07", "M", "Relaciona cada situación con el concepto que la explica.", [("un test positivo en una enfermedad rara", "teorema de Bayes"), ("dos lanzamientos de una moneda", "independencia"), ("sacar cartas sin devolverlas", "dependencia")], ["regla de Laplace con reposición"]),
]
