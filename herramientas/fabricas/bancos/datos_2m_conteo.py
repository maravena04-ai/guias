from aplicar import S, V, T

CARPETA = "contenido/datos/2M/conteo"

ITEMS = [
    S("02", "M", "M", r"¿De cuántas formas pueden ordenarse $5$ corredores en la línea de partida?", r"$120$", (r"$25$", "eleva al cuadrado"), (r"$15$", r"suma $1+\dots+5$"), (r"$5$", "cuenta corredores")),
    S("03", "M", "R", r"¿Cuántas palabras distintas (con o sin sentido) se forman con las letras de ANA?", r"$3$", (r"$6$", "no descuenta repeticiones"), (r"$2$", "cuenta letras distintas"), (r"$1$", "confunde")),
    S("04", "M", "M", r"En un concurso de $10$ participantes se entregan oro, plata y bronce. ¿De cuántas formas se puede premiar?", r"$720$", (r"$120$", "usa combinación"), (r"$1.000$", "permite repetir"), (r"$30$", r"multiplica $10\cdot3$")),
    S("05", "M", "M", r"Un curso de $25$ estudiantes elige una comisión de $3$ integrantes sin cargos. ¿Cuántas comisiones distintas hay?", r"$2.300$", (r"$13.800$", "usa variación"), (r"$75$", r"multiplica $25\cdot3$"), (r"$15.625$", "eleva al cubo")),
    S("07", "A", "M", r"Se eligen $2$ personas al azar de un grupo de $4$ hombres y $3$ mujeres. ¿Cuál es la probabilidad de que ambas sean mujeres?", r"$\dfrac17$", (r"$\dfrac{9}{49}$", "supone reposición"), (r"$\dfrac37$", "considera una persona"), (r"$\dfrac27$", "divide $2$ por $7$")),
    V("01", "M", r"$5!=120$.", True, r"$5\cdot4\cdot3\cdot2\cdot1=120$."),
    V("01", "A", r"$\dfrac{8!}{6!}=56$.", True, r"$\dfrac{8!}{6!}=8\cdot7=56$."),
    V("02", "B", r"El número de formas de ordenar $n$ objetos distintos es $n!$.", True, r"Es la permutación de $n$ elementos."),
    V("02", "M", r"Hay $24$ formas de sentar a $4$ personas en una fila.", True, r"$4!=24$."),
    V("03", "M", r"La palabra CASA tiene $24$ anagramas distintos.", False, r"Tiene $\dfrac{4!}{2!}=12$, porque la A se repite."),
    V("03", "A", r"Con las cifras $1$, $1$, $2$, $2$ se forman $6$ números distintos de cuatro cifras.", True, r"$\dfrac{4!}{2!\,2!}=6$."),
    V("04", "B", r"$V^5_2=20$.", True, r"$5\cdot4=20$."),
    V("05", "B", r"$\dbinom{6}{2}=15$.", True, r"$\dfrac{6\cdot5}{2}=15$."),
    V("05", "M", r"Elegir $3$ delegados sin cargo de un curso es una combinación.", True, r"El orden no importa."),
    V("06", "M", r"Para formar una clave de $4$ dígitos distintos se usa una variación.", True, r"Importa el orden y no se repite."),
    V("06", "A", r"Para contar las manos de $5$ cartas de un naipe se usa una permutación.", False, r"Se usa una combinación: el orden de las cartas no importa."),
    V("07", "M", r"La probabilidad de acertar el orden exacto de llegada de $3$ caballos entre $3$ es $\dfrac16$.", True, r"Hay $3!=6$ órdenes posibles."),
    T("02", "M", "Relaciona cada situación con su número de formas.", [("ordenar $3$ libros", "$6$"), ("ordenar $4$ libros", "$24$"), ("ordenar $5$ libros", "$120$"), ("ordenar $6$ libros", "$720$")], ["$36$"]),
    T("03", "M", "Relaciona cada palabra con su número de anagramas.", [("SOL", "$6$"), ("OSO", "$3$"), ("CASA", "$12$")], ["$24$"]),
    T("04", "A", "Relaciona cada expresión con su valor.", [(r"$V^4_2$", "$12$"), (r"$V^6_3$", "$120$"), (r"$C^6_3$", "$20$"), (r"$P_4$", "$24$")], ["$18$"]),
    T("05", "M", "Relaciona cada coeficiente con su valor.", [(r"$\dbinom{5}{2}$", "$10$"), (r"$\dbinom{7}{3}$", "$35$"), (r"$\dbinom{8}{0}$", "$1$"), (r"$\dbinom{6}{4}$", "$15$")], ["$21$"]),
    T("07", "A", "Se escogen $2$ bolitas de una urna con $3$ rojas y $2$ azules. Relaciona.", [("dos rojas", r"$\dfrac{3}{10}$"), ("dos azules", r"$\dfrac{1}{10}$"), ("una de cada color", r"$\dfrac{6}{10}$")], [r"$\dfrac{4}{10}$"]),
    T("06", "B", "Relaciona cada pregunta con lo que se debe preguntar para elegir la técnica.", [("¿importa el orden?", "decide entre variación y combinación"), ("¿se usan todos los elementos?", "decide si es permutación"), ("¿hay elementos repetidos?", "decide si se divide por factoriales")], ["decide el resultado final"]),
    T("01", "B", "Relaciona cada factorial con su valor.", [("$3!$", "$6$"), ("$4!$", "$24$"), ("$1!$", "$1$"), ("$6!$", "$720$")], ["$12$"]),
    T("07", "M", "Una clave de $3$ dígitos (del $0$ al $9$). Relaciona.", [("claves con repetición", "$1.000$"), ("claves sin repetir dígitos", "$720$"), ("probabilidad de adivinar al primer intento (con repetición)", r"$\dfrac{1}{1.000}$")], [r"$\dfrac{1}{720}$"]),
]
