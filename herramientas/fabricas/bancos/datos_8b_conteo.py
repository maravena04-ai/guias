from aplicar import S, V, T

CARPETA = "contenido/datos/8B/conteo"

ITEMS = [
    V("01", "B", r"Hacer una lista ordenada ayuda a no repetir ni olvidar casos.", True, r"Es la ventaja de enumerar sistemáticamente."),
    V("01", "M", r"Con $3$ poleras y $2$ pantalones se pueden formar $5$ tenidas.", False, r"Se forman $3\cdot2=6$ tenidas."),
    V("02", "B", r"Un diagrama de árbol de dos etapas con $3$ y $4$ ramas tiene $12$ extremos.", True, r"$3\cdot4=12$."),
    V("02", "M", r"El diagrama de árbol solo sirve cuando todas las etapas tienen el mismo número de opciones.", False, r"Sirve también con distinto número de opciones por etapa."),
    V("03", "M", r"Con $4$ dígitos distintos, sin repetir, se forman $24$ números de cuatro cifras.", True, r"$4\cdot3\cdot2\cdot1=24$."),
    V("03", "A", r"Una patente de $2$ letras (de $26$) seguidas de $2$ dígitos tiene $26\cdot26\cdot10\cdot10$ posibilidades si se permite repetir.", True, r"Se multiplican las opciones de cada posición."),
    V("04", "M", r"Para ir de A a C se puede pasar por B (con $2\cdot3$ caminos) o ir directo (con $2$ caminos). Hay $8$ formas.", True, r"$6+2=8$: se suman los casos excluyentes."),
    V("05", "B", r"Al lanzar dos monedas, la probabilidad de dos caras es $\dfrac14$.", True, r"Un caso favorable de $4$."),
    V("05", "M", r"Al lanzar un dado dos veces, la probabilidad de obtener dos $6$ es $\dfrac{2}{6}$.", False, r"Es $\dfrac{1}{36}$."),
    V("05", "A", r"La probabilidad de un evento compuesto se puede calcular contando los caminos favorables del árbol.", True, r"Si los caminos son equiprobables, se aplica Laplace."),
    V("06", "M", r"Un candado de $3$ ruedas con dígitos del $0$ al $9$ tiene $1.000$ combinaciones.", True, r"$10\cdot10\cdot10=1.000$."),
    T("01", "B", "Relaciona cada situación con su número de resultados.", [("lanzar una moneda y un dado", "$12$"), ("elegir una de $3$ frutas y uno de $2$ jugos", "$6$"), ("ordenar $4$ libros", "$24$")], ["$5$"]),
    T("02", "M", "Relaciona cada árbol con su número de caminos.", [("$2$ etapas: $2$ y $5$ ramas", "$10$"), ("$3$ etapas: $2$, $2$ y $2$ ramas", "$8$"), ("$2$ etapas: $4$ y $4$ ramas", "$16$")], ["$9$"]),
    T("03", "A", "Relaciona cada clave con su cantidad de posibilidades.", [("$3$ dígitos con repetición", "$1.000$"), ("$3$ dígitos sin repetición", "$720$"), ("$2$ vocales con repetición", "$25$")], ["$30$"]),
    T("04", "M", "Relaciona cada principio con su uso.", [("principio multiplicativo", "decisiones sucesivas"), ("principio aditivo", "opciones excluyentes de un grupo u otro"), ("diagrama de árbol", "visualizar todos los casos")], ["calcular promedios"]),
    T("05", "M", "Se lanzan dos monedas. Relaciona cada evento con su probabilidad.", [("dos caras", r"$\dfrac14$"), ("una cara y un sello", r"$\dfrac12$"), ("al menos un sello", r"$\dfrac34$")], [r"$\dfrac13$"]),
    T("06", "A", "Relaciona cada problema con su respuesta.", [("menús con $3$ entradas, $4$ fondos y $2$ postres", "$24$"), ("formas de ordenar $5$ personas en fila", "$120$"), ("caminos de A a B ($3$) y de B a C ($5$)", "$15$")], ["$8$"]),
    T("05", "A", "Se lanza un dado dos veces. Relaciona cada evento con su probabilidad.", [("dos números iguales", r"$\dfrac16$"), ("suma $12$", r"$\dfrac{1}{36}$"), ("el primero par", r"$\dfrac12$")], [r"$\dfrac{2}{6}$"]),
    T("01", "M", "Con los dígitos $1$, $2$, $3$ y $4$, sin repetir. Relaciona.", [("números de una cifra", "$4$"), ("números de dos cifras", "$12$"), ("números de tres cifras", "$24$")], ["$16$"]),
]
