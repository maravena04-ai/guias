from aplicar import S, V, T

CARPETA = "contenido/numeros/7B/enteros"

ITEMS = [
    S("01", "B", "M", r"¿Qué número entero representa «$15$ metros bajo el nivel del mar»?", r"$-15$", (r"$15$", "ignora el signo"), (r"$+15$", "ignora el sentido"), (r"$0{,}15$", "confunde")),
    S("01", "M", "M", r"En un edificio, el piso $0$ es la entrada. El estacionamiento está $2$ pisos bajo la entrada. ¿Qué número le corresponde?", r"$-2$", (r"$2$", "ignora el signo"), (r"$-1$", "cuenta mal"), (r"$0$", "confunde")),
    S("04", "B", "R", r"¿Cuál es la distancia entre $-6$ y $4$ en la recta numérica?", r"$10$", (r"$2$", "resta sin signo"), (r"$-10$", "da una distancia negativa"), (r"$-2$", "suma")),
    S("04", "M", "R", r"¿Cuál es la distancia entre $-15$ y $-3$?", r"$12$", (r"$18$", "suma los valores absolutos"), (r"$-12$", "da una distancia negativa"), (r"$-18$", "suma con signo")),
    S("06", "B", "P", r"En la recta numérica, sumar $-5$ a un número equivale a:", r"avanzar $5$ unidades hacia la izquierda", (r"avanzar $5$ unidades hacia la derecha", "invierte el sentido"), (r"ir al opuesto del número", "confunde"), (r"quedarse en el mismo lugar", "confunde")),
    S("07", "M", "A", r"¿Qué propiedad se usa en $(-7)+15+7=15+(-7+7)$?", r"conmutativa y asociativa", (r"solo distributiva", "confunde"), (r"elemento neutro", "incompleto"), (r"clausura", "confunde")),
    S("09", "M", "M", r"Un avión vuela a $9.000$ m y un submarino está a $-250$ m. ¿Cuál es la diferencia de altura entre ellos?", r"$9.250$ m", (r"$8.750$ m", "resta sin considerar el signo"), (r"$-9.250$ m", "da una diferencia negativa"), (r"$9.000$ m", "ignora el submarino")),
    S("10", "M", "R", r"¿Cuál es el resultado de $-12+8-(-6)-10+3$?", r"$-5$", (r"$-17$", "trata $-(-6)$ como $-6$"), (r"$5$", "error de signo final"), (r"$-39$", "suma todos como negativos")),
    S("10", "A", "R", r"¿Cuál es el resultado de $-(-3)-(+7)+(-2)-(-9)$?", r"$3$", (r"$-3$", "error de signo"), (r"$-15$", "resta todos"), (r"$21$", "suma todos")),
    S("12", "M", "R", r"Si $x+(-8)=-3$, ¿cuánto vale $x$?", r"$5$", (r"$-11$", "suma $-8$ y $-3$"), (r"$-5$", "error de signo"), (r"$11$", "suma valores absolutos")),
    S("12", "A", "R", r"Si $-12-x=5$, ¿cuánto vale $x$?", r"$-17$", (r"$17$", "error de signo"), (r"$-7$", "suma $-12+5$"), (r"$7$", "resta mal")),
    S("13", "A", "M", r"Una empresa tuvo ganancias de $\$\,8$ millones en enero, pérdidas de $\$\,12$ millones en febrero y ganancias de $\$\,5$ millones en marzo. ¿Cuál fue el resultado del trimestre?", r"una ganancia de $\$\,1$ millón", (r"una pérdida de $\$\,1$ millón", "error de signo"), (r"una ganancia de $\$\,25$ millones", "suma todo"), (r"una pérdida de $\$\,9$ millones", "resta mal")),
    V("01", "B", r"Una deuda de $\$\,5.000$ se puede representar con $-5.000$.", True, r"Las deudas se representan con números negativos."),
    V("04", "M", r"La distancia entre dos enteros es el valor absoluto de su diferencia.", True, r"$d(a,b)=|a-b|$."),
    V("07", "M", r"La adición de números enteros es conmutativa.", True, r"$a+b=b+a$."),
    V("12", "M", r"Si $x-5=-2$, entonces $x=-7$.", False, r"$x=-2+5=3$."),
    T("04", "M", "Une cada par de enteros con su distancia.", [("$-3$ y $5$", "$8$"), ("$-10$ y $-4$", "$6$"), ("$0$ y $-9$", "$9$"), ("$-2$ y $2$", "$4$")], ["$-8$"]),
    T("01", "B", "Une cada situación con el entero que la representa.", [("$3$ pisos bajo la entrada", "$-3$"), ("ganancia de $\\$\\,300$".replace("\\\\","\\"), "$300$"), ("temperatura de $5$ grados bajo cero", "$-5$")], ["$-300$"]),
    T("12", "M", "Une cada ecuación con su solución.", [("$x+4=-1$", "$-5$"), ("$x-6=-2$", "$4$"), ("$-3+x=7$", "$10$")], ["$-10$"]),
    T("07", "M", "Une cada igualdad con la propiedad que ilustra.", [("$-5+3=3+(-5)$", "conmutativa"), ("$(-2+4)+1=-2+(4+1)$", "asociativa"), ("$-8+0=-8$", "elemento neutro"), ("$6+(-6)=0$", "elemento opuesto")], ["distributiva"]),
    T("10", "A", "Une cada expresión con su resultado.", [("$-5+3-(-2)$", "$0$"), ("$4-(-6)+(-12)+3$", "$1$"), ("$-(-7)-10+1$", "$-2$"), ("$-1-1-1$", "$-3$")], ["$2$"]),
    T("09", "M", "Une cada variación de temperatura con su valor.", [("de $-4$ a $6$ grados", "subió $10$"), ("de $3$ a $-5$ grados", "bajó $8$"), ("de $-10$ a $-2$ grados", "subió $8$")], ["bajó $10$"]),
]
