from aplicar import S, V, T

CARPETA = "contenido/algebra/7B/expresiones"

ITEMS = [
    S("02", "M", "M", r"Una entrada al cine cuesta $\$\,p$ y una bebida $\$\,1.500$. ¿Qué expresión da el costo de $4$ entradas y $3$ bebidas?", r"$4p+4.500$", (r"$7p+1.500$", "suma cantidades"), (r"$4(p+1.500)$", "multiplica todo por $4$"), (r"$4p+1.500$", "olvida multiplicar las bebidas")),
    S("04", "M", "M", r"Un taxi cobra $\$\,500$ de bajada de bandera más $\$\,250$ por cada $200$ m. La expresión $500+250n$ da el costo para $n$ tramos. ¿Cuánto cuesta un viaje de $3$ km?", r"$\$\,4.250$", (r"$\$\,1.250$", "usa $n=3$"), (r"$\$\,3.750$", "olvida la bajada de bandera"), (r"$\$\,750{.}500$", "usa $n=3.000$")),
    S("06", "M", "R", r"¿Cuál es la forma reducida de $4(x-2)-3(2x+1)$?", r"$-2x-11$", (r"$-2x-5$", "no distribuye el $-3$ en el $1$"), (r"$10x-11$", "suma $4x+6x$"), (r"$-2x-7$", "error de signo")),
    S("07", "A", "M", r"El largo de un rectángulo es el doble del ancho $a$, más $3$. ¿Qué expresión da su área?", r"$a(2a+3)=2a^2+3a$", (r"$2a+3$", "da el largo"), (r"$6a+6$", "da el perímetro"), (r"$2a^2+3$", "no distribuye")),
    V("01", "M", r"El término $7$ tiene grado $0$.", True, r"Un término sin parte literal tiene grado cero."),
    V("04", "B", r"Si $x=3$, entonces $2x+1=7$.", True, r"$2\cdot3+1=7$."),
    V("05", "A", r"$3x^2y$ y $3xy^2$ son términos semejantes.", False, r"Tienen distinta parte literal: los exponentes de $x$ e $y$ difieren."),
    V("07", "M", r"Si $n$ es un número, su sucesor es $n+1$ y su antecesor es $n-1$.", True, r"Difieren en una unidad."),
    T("01", "B", "Relaciona cada término con su coeficiente numérico.", [(r"$-5x^2$", "$-5$"), (r"$\dfrac{2}{3}ab$", r"$\dfrac23$"), (r"$y^3$", "$1$"), (r"$-m$", "$-1$")], ["$3$"]),
    T("04", "M", "Si $x=-2$, relaciona cada expresión con su valor.", [(r"$x^2+3$", "$7$"), (r"$-3x$", "$6$"), (r"$x^3$", "$-8$"), (r"$2x-1$", "$-5$")], ["$-1$"]),
    T("06", "M", "Relaciona cada expresión con su forma reducida.", [(r"$-(a-b)+a$", "$b$"), (r"$2(a+b)-b$", "$2a+b$"), (r"$a-(b-a)$", "$2a-b$")], ["$-b$"]),
    T("07", "A", "Relaciona cada situación con su expresión.", [("perímetro de un triángulo equilátero de lado $x+1$", "$3x+3$"), ("área de un cuadrado de lado $2x$", "$4x^2$"), ("costo de $n$ cuadernos a $\\$\\,1.200$ cada uno".replace("\\\\","\\"), "$1.200n$")], ["$2x+2$"]),
    T("03", "B", "Relaciona cada expresión con su clasificación.", [(r"$5xy$", "monomio"), (r"$x+y$", "binomio"), (r"$x^2+x+1$", "trinomio")], ["número"]),
    T("02", "A", "Relaciona cada enunciado con su expresión.", [("el cuadrado de la suma de $a$ y $b$", r"$(a+b)^2$"), ("la suma de los cuadrados de $a$ y $b$", r"$a^2+b^2$"), ("el doble del producto de $a$ y $b$", r"$2ab$")], [r"$(ab)^2$"]),
]
