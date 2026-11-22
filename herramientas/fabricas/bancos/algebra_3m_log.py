from aplicar import S, V, T

CARPETA = "contenido/algebra/3M/funcion_logaritmica"

ITEMS = [
    S("04", "M", "R", r"Usando cambio de base, ¿cuánto vale $\log_4 8$?", r"$\dfrac32$", (r"$\dfrac23$", "invierte el cociente"), (r"$2$", "divide $8$ por $4$"), (r"$\dfrac12$", r"calcula $\log_8 4$ mal")),
    S("08", "M", "M", r"En la escala de Richter, un sismo de magnitud $7$ tiene una amplitud cuántas veces mayor que uno de magnitud $5$?", r"$100$ veces", (r"$2$ veces", "resta magnitudes"), (r"$20$ veces", "multiplica la diferencia por $10$"), (r"$10^7$ veces", "usa solo la magnitud mayor")),
    S("08", "M", "M", r"El pH de una solución es $-\log[H^+]$. Si $[H^+]=10^{-3}$ mol/L, ¿cuál es su pH?", r"$3$", (r"$-3$", "olvida el signo menos"), (r"$1.000$", "calcula $10^3$"), (r"$\dfrac13$", "invierte")),
    S("07", "M", "R", r"¿Cuál es la solución de $\log_2(x+1)=3$?", r"$x=7$", (r"$x=8$", "olvida restar $1$"), (r"$x=5$", r"calcula $2\cdot3-1$"), (r"$x=9$", "calcula $3^2$")),
    S("03", "A", "R", r"Si $\log2\approx0{,}301$ y $\log3\approx0{,}477$, ¿cuál es el valor aproximado de $\log6$?", r"$0{,}778$", (r"$0{,}144$", "multiplica los logaritmos"), (r"$0{,}176$", "resta los logaritmos"), (r"$0{,}903$", r"calcula $\log8$")),
    V("01", "B", r"$\log_3 81=4$.", True, r"$3^4=81$."),
    V("01", "M", r"$\log_2(-8)$ no existe en los números reales.", True, r"El argumento debe ser positivo."),
    V("03", "M", r"$\log(a+b)=\log a+\log b$ para todo $a,b>0$.", False, r"La propiedad es para el producto: $\log(ab)$."),
    V("06", "M", r"La función $f(x)=\log(x-2)$ tiene asíntota vertical $x=2$.", True, r"El argumento se anula en $x=2$."),
    V("05", "M", r"La gráfica de $g(x)=\log_2x+3$ es la de $\log_2x$ desplazada $3$ unidades hacia arriba.", True, r"Se suma $3$ a la función."),
    T("01", "B", "Relaciona cada logaritmo con su valor.", [(r"$\log_2 32$", "$5$"), (r"$\log_5 1$", "$0$"), (r"$\log 0{,}01$", "$-2$")], ["$-5$"]),
    T("03", "M", "Relaciona cada expresión con su propiedad.", [(r"$\log(ab)$", r"$\log a+\log b$"), (r"$\log\dfrac ab$", r"$\log a-\log b$"), (r"$\log a^n$", r"$n\log a$")], [r"$\log a\cdot\log b$"]),
    T("06", "M", "Relaciona cada función con su dominio.", [(r"$\log(x-3)$", "$x>3$"), (r"$\log(x+1)$", "$x>-1$"), (r"$\log(5-x)$", "$x<5$")], ["$x>5$"]),
    T("07", "M", "Relaciona cada ecuación con su solución.", [(r"$\log x=2$", "$100$"), (r"$\log_3x=-1$", r"$\dfrac13$"), (r"$\ln x=0$", "$1$")], ["$0$"]),
    T("04", "A", "Relaciona cada logaritmo con su valor.", [(r"$\ln e^2$", "$2$"), (r"$\log0{,}1$", "$-1$"), (r"$\log_8 2$", r"$\dfrac13$")], ["$3$"]),
    T("02", "M", "Relaciona cada evaluación con su valor.", [(r"$\log_2 8$", "$3$"), (r"$\log_3\dfrac19$", "$-2$"), (r"$\log 1$", "$0$")], ["$9$"]),
]
