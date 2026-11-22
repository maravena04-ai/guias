from aplicar import S, V, T

CARPETA = "contenido/numeros/7B/fracciones"

ITEMS = [
    S("01", "M", "M", r"De una torta, Pedro come $\dfrac{1}{8}$ y su hermana $\dfrac{2}{8}$. ¿Qué fracción de la torta queda?", r"$\dfrac{5}{8}$", (r"$\dfrac{3}{8}$", "da lo comido"), (r"$\dfrac{3}{16}$", "suma denominadores"), (r"$\dfrac{6}{8}$", "resta mal")),
    S("03", "M", "R", r"¿Cuál es la forma irreductible de $\dfrac{84}{126}$?", r"$\dfrac{2}{3}$", (r"$\dfrac{42}{63}$", "simplifica solo por $2$"), (r"$\dfrac{14}{21}$", "simplifica solo por $6$"), (r"$\dfrac{4}{6}$", "no termina")),
    S("05", "M", "M", r"Una receta usa $2\dfrac{3}{4}$ tazas de harina. ¿Cuántos cuartos de taza son?", r"$11$", (r"$9$", r"multiplica $2\cdot3+3$"), (r"$8$", r"multiplica $2\cdot4$"), (r"$5$", "suma $2+3$")),
    S("06", "M", "R", r"En una recta numérica, entre $0$ y $1$ hay $5$ espacios iguales. ¿Qué número marca la cuarta raya después del $0$?", r"$\dfrac45$", (r"$\dfrac14$", "invierte"), (r"$\dfrac46$", "cuenta rayas como partes"), (r"$4$", "confunde")),
    S("07", "M", "M", r"Un corredor completa $\dfrac{2}{5}$ de la carrera en la primera hora y $\dfrac{1}{3}$ en la segunda. ¿Qué fracción le falta?", r"$\dfrac{4}{15}$", (r"$\dfrac{11}{15}$", "da lo recorrido"), (r"$\dfrac{3}{8}$", "suma numeradores y denominadores"), (r"$\dfrac{5}{8}$", "resta mal")),
    S("08", "M", "M", r"Un curso de $36$ estudiantes: $\dfrac{3}{4}$ fue al paseo y de ellos $\dfrac{1}{3}$ llevó almuerzo. ¿Cuántos llevaron almuerzo?", r"$9$", (r"$12$", r"calcula $\dfrac13$ del curso"), (r"$27$", "da los que fueron"), (r"$18$", "suma fracciones")),
    S("09", "A", "M", r"¿Cuántos vasos de $\dfrac{2}{9}$ L se llenan con $4$ L de leche?", r"$18$", (r"$\dfrac{8}{9}$", "multiplica"), (r"$8$", "divide por $2$ sin invertir"), (r"$36$", "multiplica por $9$")),
    S("10", "M", "R", r"¿Cuál es la fracción irreductible de $1{,}25$?", r"$\dfrac{5}{4}$", (r"$\dfrac{125}{10}$", "error de posición"), (r"$\dfrac{1}{25}$", "lee mal"), (r"$\dfrac{25}{100}$", "olvida el entero")),
    S("11", "M", "M", r"Se compran $2{,}5$ kg de pan a $\$\,1.800$ el kilo. ¿Cuánto se paga?", r"$\$\,4.500$", (r"$\$\,3.600$", "multiplica por $2$"), (r"$\$\,720$", "divide"), (r"$\$\,4.050$", "multiplica mal")),
    S("11", "A", "R", r"¿Cuál es el resultado de $0{,}6\cdot0{,}05$?", r"$0{,}03$", (r"$0{,}3$", "error de posición"), (r"$0{,}003$", "error de posición"), (r"$3$", "ignora decimales")),
    S("12", "M", "R", r"¿Cuál es el resultado de $\dfrac{3}{5}:\dfrac{3}{10}+\dfrac12$?", r"$\dfrac52$", (r"$\dfrac{9}{50}+\dfrac12$", "multiplica en vez de dividir"), (r"$\dfrac{3}{4}$", "suma antes de dividir"), (r"$2$", "olvida sumar")),
    S("13", "A", "M", r"Un estanque tiene $\dfrac{3}{8}$ de agua. Se agregan $45$ L y queda en $\dfrac{3}{4}$. ¿Cuál es su capacidad total?", r"$120$ L", (r"$60$ L", r"divide por $\dfrac34$"), (r"$90$ L", "duplica"), (r"$168{,}75$ L", "multiplica mal")),
    V("05", "B", r"$\dfrac{7}{2}=3\dfrac12$.", True, r"$7=2\cdot3+1$."),
    V("07", "M", r"Para sumar fracciones de distinto denominador se busca un denominador común.", True, r"Se amplifican a un común denominador."),
    V("10", "M", r"$\dfrac{1}{4}=0{,}25$.", True, r"$1:4=0{,}25$."),
    V("12", "A", r"En $\dfrac12+\dfrac12\cdot4$ primero se suma y luego se multiplica.", False, r"La multiplicación se resuelve antes: $\dfrac12+2=\dfrac52$."),
    T("07", "M", "Une cada operación con su resultado.", [(r"$\dfrac12+\dfrac14$", r"$\dfrac34$"), (r"$\dfrac23-\dfrac16$", r"$\dfrac12$"), (r"$\dfrac15+\dfrac{3}{10}+\dfrac15$", r"$\dfrac{7}{10}$")], [r"$\dfrac{4}{15}$"]),
    T("08", "B", "Une cada cálculo con su resultado.", [(r"$\dfrac12$ de $40$", "$20$"), (r"$\dfrac34$ de $40$", "$30$"), (r"$\dfrac25$ de $40$", "$16$"), (r"$\dfrac18$ de $40$", "$5$")], ["$10$"]),
    T("09", "M", "Une cada división con su resultado.", [(r"$\dfrac12:\dfrac14$", "$2$"), (r"$3:\dfrac34$", "$4$"), (r"$\dfrac23:2$", r"$\dfrac13$")], [r"$\dfrac43$"]),
    T("04", "M", "Une cada par con el signo que corresponde.", [(r"$\dfrac35\ \square\ \dfrac47$", "$>$"), (r"$\dfrac29\ \square\ \dfrac14$", "$<$"), (r"$\dfrac{6}{8}\ \square\ \dfrac{9}{12}$", "$=$")], [r"$\ge$ y $\le$"]),
    T("11", "A", "Une cada operación con su resultado.", [(r"$1{,}2\cdot0{,}5$", r"$0{,}6$"), (r"$4{,}8:0{,}4$", "$12$"), (r"$3{,}05+1{,}9$", r"$4{,}95$")], [r"$4{,}14$"]),
    T("13", "M", "Une cada situación con la operación que la resuelve.", [("repartir $3$ L en vasos de $\\dfrac14$ L".replace("\\\\","\\"), "división"), ("calcular $\\dfrac23$ de un curso".replace("\\\\","\\"), "multiplicación"), ("juntar $\\dfrac12$ kg y $\\dfrac13$ kg".replace("\\\\","\\"), "adición")], ["potencia"]),
]
