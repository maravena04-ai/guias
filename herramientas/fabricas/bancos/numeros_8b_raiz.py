from aplicar import S, V, T

CARPETA = "contenido/numeros/8B/raiz_cuadrada"

ITEMS = [
    S("02", "M", "M", r"Se quiere hacer un mantel cuadrado de $2{,}25$ m$^2$. ¿Cuánto debe medir cada lado?", r"$1{,}5$ m", (r"$1{,}125$ m", "divide por $2$"), (r"$0{,}15$ m", "error de posición"), (r"$5{,}06$ m", "eleva al cuadrado")),
    S("04", "M", "R", r"¿Cuál es el valor de $\sqrt{8.100}$?", r"$90$", (r"$900$", "error de ceros"), (r"$9$", "error de ceros"), (r"$4.050$", "divide por $2$")),
    S("05", "M", "A", r"¿Entre qué enteros consecutivos está $\sqrt{130}$?", r"$11$ y $12$", (r"$12$ y $13$", "estima mal"), (r"$10$ y $11$", "estima mal"), (r"$65$ y $66$", "divide por $2$")),
    S("07", "M", "A", r"¿Cuál de estos números está entre $5$ y $6$ en la recta numérica?", r"$\sqrt{30}$", (r"$\sqrt{20}$", "está entre $4$ y $5$"), (r"$\sqrt{40}$", "está entre $6$ y $7$"), (r"$\sqrt{6}$", "confunde")),
    S("09", "A", "A", r"¿Cuál es el error en $\sqrt{36+64}=6+8=14$?", r"la raíz de una suma no es la suma de las raíces; el resultado es $10$", (r"ninguno, está bien", "no detecta el error"), (r"debió multiplicar: $6\cdot8=48$", "cambia de operación"), (r"debió restar: $8-6=2$", "cambia de operación")),
    S("10", "M", "R", r"¿Cuál es el valor de $\sqrt{49}-2\sqrt{4}+\sqrt{1}$?", r"$4$", (r"$6$", "olvida el $2$"), (r"$2$", "resta el $1$"), (r"$-4$", "error de signo")),
    S("11", "A", "M", r"Una cancha cuadrada tiene $1.225$ m$^2$. ¿Cuántos metros recorre quien da una vuelta completa por el borde?", r"$140$ m", (r"$35$ m", "da el lado"), (r"$306{,}25$ m", "divide el área por $4$"), (r"$70$ m", "suma dos lados")),
    V("02", "M", r"Un cuadrado de área $20$ cm$^2$ tiene lado $\sqrt{20}$ cm, que es aproximadamente $4{,}5$ cm.", True, r"$\sqrt{20}\approx4{,}47$."),
    V("04", "B", r"$\sqrt{10.000}=100$.", True, r"$100^2=10.000$."),
    V("06", "M", r"$\sqrt{10}\approx3{,}2$ (aproximado a la décima).", True, r"$3{,}1^2=9{,}61$ y $3{,}2^2=10{,}24$; está más cerca de $3{,}2$."),
    V("10", "A", r"$\sqrt{100}:\sqrt{4}=\sqrt{25}$.", True, r"$10:2=5=\sqrt{25}$."),
    T("01", "B", "Une cada número con la raíz cuadrada exacta.", [("$144$", "$12$"), ("$196$", "$14$"), ("$225$", "$15$"), ("$400$", "$20$")], ["$13$"]),
    T("04", "M", "Une cada raíz con su valor.", [(r"$\sqrt{2.500}$", "$50$"), (r"$\sqrt{90.000}$", "$300$"), (r"$\sqrt{6.400}$", "$80$")], ["$30$"]),
    T("06", "A", "Une cada raíz con su aproximación a la décima.", [(r"$\sqrt{2}$", r"$1{,}4$"), (r"$\sqrt{5}$", r"$2{,}2$"), (r"$\sqrt{15}$", r"$3{,}9$")], [r"$2{,}5$"]),
    T("09", "M", "Une cada expresión con su valor.", [(r"$\sqrt{4\cdot25}$", "$10$"), (r"$\sqrt{\dfrac{81}{9}}$", "$3$"), (r"$\sqrt{2}\cdot\sqrt{8}$", "$4$")], ["$12$"]),
    T("12", "M", "Une cada situación con su resultado.", [("lado de un cuadrado de $64$ m$^2$", "$8$ m"), ("perímetro de un cuadrado de $64$ m$^2$", "$32$ m"), ("lado de un cuadrado de $0{,}64$ m$^2$", r"$0{,}8$ m")], ["$16$ m"]),
    T("07", "M", "Une cada raíz con los enteros entre los que se ubica en la recta.", [(r"$\sqrt{3}$", "$1$ y $2$"), (r"$\sqrt{12}$", "$3$ y $4$"), (r"$\sqrt{60}$", "$7$ y $8$")], ["$5$ y $6$"]),
]
