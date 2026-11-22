from aplicar import S, V, T

CARPETA = "contenido/numeros/8B/racionales"

ITEMS = [
    S("01", "M", "R", r"¿Cuál es la fracción irreductible de $-0{,}35$?", r"$-\dfrac{7}{20}$", (r"$-\dfrac{35}{10}$", "error de posición"), (r"$\dfrac{7}{20}$", "pierde el signo"), (r"$-\dfrac{3}{5}$", "lee mal")),
    S("02", "M", "M", r"Las temperaturas de tres ciudades son $-2{,}5^\circ$C, $-\dfrac{9}{4}\,^\circ$C y $-2{,}75^\circ$C. ¿Cuál es la más fría?", r"$-2{,}75^\circ$C", (r"$-2{,}5^\circ$C", "compara sin signo"), (r"$-\dfrac94\,^\circ$C", "compara mal"), (r"son iguales", "no convierte")),
    S("03", "M", "R", r"¿Cuál es el inverso multiplicativo de $-1{,}25$?", r"$-\dfrac45$", (r"$\dfrac45$", "cambia el signo"), (r"$1{,}25$", "da el opuesto"), (r"$-\dfrac54$", "copia")),
    S("04", "M", "M", r"Una acción valía $\$\,1.200$; bajó $\$\,85{,}5$ el lunes y subió $\$\,40{,}25$ el martes. ¿Cuánto vale ahora?", r"$\$\,1.154{,}75$", (r"$\$\,1.074{,}25$", "resta ambas"), (r"$\$\,1.325{,}75$", "suma ambas"), (r"$\$\,1.245{,}25$", "invierte las variaciones")),
    S("05", "M", "R", r"¿Cuál es el resultado de $\left(-\dfrac{5}{6}\right)\cdot\left(-\dfrac{3}{10}\right)$?", r"$\dfrac14$", (r"$-\dfrac14$", "error de signo"), (r"$\dfrac{15}{16}$", "suma denominadores"), (r"$\dfrac{25}{9}$", "divide")),
    S("05", "A", "M", r"Un buzo desciende $1{,}5$ m cada minuto. ¿Qué número representa su variación de posición en $4{,}5$ minutos?", r"$-6{,}75$ m", (r"$6{,}75$ m", "olvida el signo"), (r"$-3$ m", "divide"), (r"$-6$ m", "suma")),
    S("06", "M", "R", r"¿Cuál es el resultado de $-\dfrac{9}{10}:\left(-\dfrac{3}{5}\right)$?", r"$\dfrac32$", (r"$-\dfrac32$", "error de signo"), (r"$\dfrac{27}{50}$", "multiplica"), (r"$\dfrac23$", "invierte el resultado")),
    S("06", "A", "M", r"Una deuda se registra como $-\$\,22.500$ y se paga en cuotas iguales de $\$\,4.500$. ¿Cuántas cuotas se necesitan?", r"$5$", (r"$-5$", "da un número negativo de cuotas"), (r"$4{,}5$", "divide mal"), (r"$18.000$", "resta")),
    S("07", "M", "R", r"¿Cuál es el resultado de $\dfrac{3}{4}-\left(-\dfrac{1}{2}\right)^2\cdot3$?", r"$0$", (r"$\dfrac{3}{2}$", r"eleva $-\dfrac12$ como $-\dfrac14$"), (r"$-\dfrac34$", "no eleva al cuadrado"), (r"$\dfrac{9}{4}$", "suma")),
    S("07", "A", "R", r"¿Cuál es el resultado de $\left(-0{,}2+\dfrac{1}{2}\right):\left(-\dfrac{3}{5}\right)$?", r"$-\dfrac12$", (r"$\dfrac12$", "error de signo"), (r"$-\dfrac{9}{50}$", "multiplica"), (r"$-\dfrac{7}{6}$", "suma mal")),
    S("08", "M", "M", r"Una receta para $4$ personas usa $\dfrac{3}{4}$ kg de carne. ¿Cuánta carne se necesita para $6$ personas?", r"$1\dfrac18$ kg", (r"$\dfrac12$ kg", "invierte la proporción"), (r"$\dfrac{9}{4}$ kg", "multiplica por $3$"), (r"$1$ kg", r"suma $\dfrac14$")),
    S("08", "A", "M", r"Un estanque pierde $\dfrac{2}{5}$ de su agua el lunes y $\dfrac{1}{3}$ de lo que quedaba el martes. ¿Qué fracción del total original queda?", r"$\dfrac{2}{5}$", (r"$\dfrac{4}{15}$", "resta las fracciones del total"), (r"$\dfrac{11}{15}$", "da lo perdido"), (r"$\dfrac{1}{5}$", "multiplica mal")),
    V("01", "B", r"$-1{,}5=-\dfrac{3}{2}$.", True, r"$1{,}5=\dfrac{15}{10}=\dfrac32$."),
    V("04", "M", r"$-\dfrac{1}{4}+\dfrac{3}{4}=\dfrac{1}{2}$.", True, r"$\dfrac{-1+3}{4}=\dfrac24=\dfrac12$."),
    V("06", "A", r"El cociente de dos racionales negativos es negativo.", False, r"Es positivo, como en la multiplicación."),
    V("07", "M", r"$\left(-\dfrac{1}{2}\right)^2=-\dfrac{1}{4}$.", False, r"$\left(-\dfrac12\right)^2=\dfrac14$."),
    T("01", "B", "Une cada fracción con su decimal.", [(r"$-\dfrac14$", r"$-0{,}25$"), (r"$-\dfrac{3}{5}$", r"$-0{,}6$"), (r"$-\dfrac{7}{8}$", r"$-0{,}875$"), (r"$-\dfrac{3}{2}$", r"$-1{,}5$")], [r"$-0{,}35$"]),
    T("06", "M", "Une cada división con su resultado.", [(r"$-\dfrac12:\dfrac14$", "$-2$"), (r"$-\dfrac34:\left(-\dfrac38\right)$", "$2$"), (r"$\dfrac12:(-2)$", r"$-\dfrac14$")], [r"$\dfrac12$"]),
    T("07", "A", "Une cada expresión con su valor.", [(r"$-\dfrac12+\dfrac14\cdot2$", "$0$"), (r"$\left(-\dfrac23\right)\cdot\dfrac{3}{4}-\dfrac12$", "$-1$"), (r"$1-\left(-\dfrac12\right):\dfrac14$", "$3$")], ["$-3$"]),
    T("08", "M", "Une cada situación con el número racional que la representa.", [("bajar $2{,}5$ grados", r"$-2{,}5$"), ("deber la mitad de una cuota", r"$-\dfrac12$"), ("subir tres cuartos de metro", r"$\dfrac34$")], [r"$-\dfrac34$"]),
    T("03", "M", "Une cada número con su opuesto.", [(r"$-\dfrac{5}{7}$", r"$\dfrac{5}{7}$"), (r"$0{,}4$", r"$-0{,}4$"), (r"$-3\dfrac12$", r"$3\dfrac12$")], [r"$-\dfrac{7}{5}$"]),
    T("05", "A", "Une cada producto con su resultado.", [(r"$-\dfrac23\cdot\dfrac{6}{5}$", r"$-\dfrac45$"), (r"$-0{,}5\cdot(-0{,}4)$", r"$0{,}2$"), (r"$\dfrac{3}{8}\cdot(-4)$", r"$-\dfrac32$")], [r"$\dfrac45$"]),
]
