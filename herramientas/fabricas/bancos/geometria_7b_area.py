from aplicar import S, V, T

CARPETA = "contenido/geometria/7B/area"

ITEMS = [
    # 01
    S("01", "B", "P", r"¿Qué cuadrilátero tiene sus cuatro lados iguales pero no necesariamente ángulos rectos?", r"el rombo", (r"el rectángulo", "tiene ángulos rectos"), (r"el trapecio", "no tiene lados iguales"), (r"el trapezoide", "no tiene lados paralelos")),
    S("01", "M", "R", r"¿Cuántas diagonales tiene un hexágono?", r"$9$", (r"$6$", "cuenta lados"), (r"$12$", "no divide por $2$"), (r"$18$", r"multiplica $6\cdot3$")),
    S("01", "A", "A", r"¿Cuál de estas afirmaciones es verdadera?", r"todo rectángulo es un paralelogramo", (r"todo rombo es un cuadrado", "invierte la inclusión"), (r"todo trapecio es un paralelogramo", "confunde"), (r"todo paralelogramo es un rectángulo", "invierte la inclusión")),
    # 02 perímetro
    S("02", "B", "R", r"¿Cuál es el perímetro de un triángulo equilátero de lado $8$ cm?", r"$24$ cm", (r"$16$ cm", "suma dos lados"), (r"$64$ cm", "eleva al cuadrado"), (r"$32$ cm", "multiplica por $4$")),
    S("02", "M", "M", r"Se quiere cercar un terreno rectangular de $25\times18$ m dejando un portón de $3$ m. ¿Cuántos metros de cerca se necesitan?", r"$83$ m", (r"$86$ m", "no descuenta el portón"), (r"$40$ m", "suma dos lados y resta"), (r"$450$ m", "calcula el área")),
    S("02", "M", "R", r"Un rectángulo tiene perímetro $36$ cm y largo $11$ cm. ¿Cuánto mide su ancho?", r"$7$ cm", (r"$25$ cm", "resta el largo una vez"), (r"$14$ cm", "resta dos veces el largo y no divide"), (r"$3{,}27$ cm", "divide")),
    S("02", "A", "R", r"Un cuadrado tiene el mismo perímetro que un triángulo equilátero de lado $12$ cm. ¿Cuánto mide el lado del cuadrado?", r"$9$ cm", (r"$12$ cm", "iguala lados"), (r"$36$ cm", "da el perímetro"), (r"$16$ cm", "divide por $3$ y multiplica por $4$")),
    # 03 unidades
    S("03", "B", "R", r"$3$ m$^2$ equivalen a:", r"$30.000$ cm$^2$", (r"$300$ cm$^2$", "multiplica por $100$"), (r"$3.000$ cm$^2$", "multiplica por $1.000$"), (r"$30$ cm$^2$", "multiplica por $10$")),
    S("03", "M", "R", r"$4.500$ cm$^2$ equivalen a:", r"$0{,}45$ m$^2$", (r"$45$ m$^2$", "divide por $100$"), (r"$4{,}5$ m$^2$", "divide por $1.000$"), (r"$0{,}045$ m$^2$", "divide por $100.000$")),
    S("03", "M", "M", r"Un campo mide $2{,}5$ hectáreas. ¿Cuántos m$^2$ son?", r"$25.000$ m$^2$", (r"$2.500$ m$^2$", "multiplica por $1.000$"), (r"$250$ m$^2$", "multiplica por $100$"), (r"$250.000$ m$^2$", "multiplica por $100.000$")),
    # 04 rectángulo etc
    S("04", "B", "R", r"¿Cuál es el área de un cuadrado de perímetro $20$ cm?", r"$25$ cm$^2$", (r"$400$ cm$^2$", "eleva el perímetro"), (r"$20$ cm$^2$", "confunde área con perímetro"), (r"$100$ cm$^2$", "usa lado $10$")),
    S("04", "M", "R", r"Un paralelogramo tiene área $72$ cm$^2$ y altura $8$ cm. ¿Cuánto mide su base?", r"$9$ cm", (r"$576$ cm", "multiplica"), (r"$64$ cm", "resta"), (r"$18$ cm", "divide por $4$")),
    S("04", "M", "M", r"Una pared de $5\times2{,}4$ m tiene una ventana de $1{,}5\times1$ m. ¿Cuántos m$^2$ de pared se pintan?", r"$10{,}5$ m$^2$", (r"$12$ m$^2$", "no resta la ventana"), (r"$1{,}5$ m$^2$", "da la ventana"), (r"$13{,}5$ m$^2$", "suma la ventana")),
    S("04", "A", "A", r"Un rectángulo de $6\times4$ cm se transforma en un paralelogramo inclinando sus lados, sin cambiar la base ni la longitud de los lados. Su área:", r"disminuye, porque la altura se hace menor que $4$ cm", (r"no cambia, porque los lados son iguales", "confunde lado con altura"), (r"aumenta", "sin razón"), (r"se duplica", "sin razón")),
    # 05 triángulo
    S("05", "B", "R", r"Un triángulo rectángulo tiene catetos de $6$ y $9$ cm. ¿Cuál es su área?", r"$27$ cm$^2$", (r"$54$ cm$^2$", "no divide por $2$"), (r"$15$ cm$^2$", "suma"), (r"$7{,}5$ cm$^2$", "suma y divide")),
    S("05", "M", "R", r"Un triángulo tiene área $36$ cm$^2$ y altura $8$ cm. ¿Cuánto mide su base?", r"$9$ cm", (r"$4{,}5$ cm", "no multiplica por $2$"), (r"$288$ cm", "multiplica"), (r"$28$ cm", "resta")),
    S("05", "M", "M", r"Una vela triangular tiene base $3$ m y altura $5$ m. La tela cuesta $\$4.000$ el m$^2$. ¿Cuánto cuesta la tela?", r"$\$30.000$", (r"$\$60.000$", "no divide por $2$"), (r"$\$32.000$", "suma lados"), (r"$\$15.000$", "divide por $4$")),
    S("05", "A", "R", r"En un triángulo de base $12$ cm y altura $8$ cm, se traza el segmento que une los puntos medios de los otros dos lados. ¿Qué área tiene el triángulo pequeño que se forma arriba?", r"$12$ cm$^2$", (r"$24$ cm$^2$", "divide el área por $2$"), (r"$48$ cm$^2$", "da el total"), (r"$6$ cm$^2$", "divide por $8$")),
    # 06 rombo y trapecio
    S("06", "B", "R", r"¿Cuál es el área de un trapecio de bases $8$ y $12$ cm y altura $5$ cm?", r"$50$ cm$^2$", (r"$100$ cm$^2$", "no divide por $2$"), (r"$25$ cm$^2$", "suma y divide mal"), (r"$480$ cm$^2$", "multiplica todo")),
    S("06", "M", "R", r"Un rombo tiene área $48$ cm$^2$ y una diagonal de $12$ cm. ¿Cuánto mide la otra?", r"$8$ cm", (r"$4$ cm", "no multiplica por $2$"), (r"$36$ cm", "resta"), (r"$16$ cm", "divide mal")),
    S("06", "M", "M", r"Un terreno tiene forma de trapecio con lados paralelos de $40$ y $60$ m, separados $30$ m. ¿Cuál es su área?", r"$1.500$ m$^2$", (r"$3.000$ m$^2$", "no divide por $2$"), (r"$130$ m", "suma longitudes"), (r"$72.000$ m$^2$", "multiplica todo")),
    S("06", "A", "R", r"Un trapecio tiene área $90$ cm$^2$, altura $6$ cm y base menor $10$ cm. ¿Cuánto mide la base mayor?", r"$20$ cm", (r"$15$ cm", "no multiplica por $2$"), (r"$30$ cm", "olvida restar"), (r"$5$ cm", "resta al revés")),
    # 07 polígonos regulares
    S("07", "M", "R", r"Un hexágono regular de lado $6$ cm tiene apotema $5{,}2$ cm. ¿Cuál es su área?", r"$93{,}6$ cm$^2$", (r"$187{,}2$ cm$^2$", "no divide por $2$"), (r"$31{,}2$ cm$^2$", "olvida el número de lados"), (r"$36$ cm$^2$", "usa el perímetro")),
    S("07", "A", "A", r"La fórmula $A=\dfrac{P\cdot a}{2}$ del polígono regular se obtiene al:", r"dividirlo en triángulos iguales desde el centro", (r"dividirlo en rectángulos", "confunde"), (r"duplicar un cuadrado", "sin sentido"), (r"medir sus diagonales", "confunde con el rombo")),
    # 08 compuestas
    S("08", "M", "R", r"Una figura en L se forma con un rectángulo de $8\times3$ cm y otro de $3\times5$ cm, sin superponerse. ¿Cuál es su área?", r"$39$ cm$^2$", (r"$24$ cm$^2$", "cuenta uno"), (r"$360$ cm$^2$", "multiplica las áreas"), (r"$19$ cm$^2$", "suma lados")),
    S("08", "M", "M", r"Un marco cuadrado de $30$ cm de lado tiene un hueco cuadrado de $20$ cm. ¿Qué área tiene el marco?", r"$500$ cm$^2$", (r"$100$ cm$^2$", "resta los lados y eleva"), (r"$900$ cm$^2$", "no resta"), (r"$1.300$ cm$^2$", "suma")),
    S("08", "A", "R", r"Un rectángulo de $10\times6$ cm tiene un triángulo recortado en una esquina, con catetos de $4$ y $3$ cm. ¿Qué área queda?", r"$54$ cm$^2$", (r"$48$ cm$^2$", "no divide el triángulo por $2$"), (r"$60$ cm$^2$", "no resta"), (r"$53$ cm$^2$", "resta $7$")),
    # 09 relación
    S("09", "M", "A", r"¿Cuál de estos rectángulos de perímetro $20$ cm tiene mayor área?", r"$5\times5$", (r"$6\times4$", "no compara"), (r"$8\times2$", "no compara"), (r"$9\times1$", "no compara")),
    S("09", "A", "A", r"Un rectángulo de $2\times8$ y un cuadrado de $4\times4$:", r"tienen igual área, pero distinto perímetro", (r"tienen igual perímetro", "no calcula"), (r"tienen igual área e igual perímetro", "no calcula el perímetro"), (r"no tienen nada igual", "no calcula el área")),
    # 10 problemas
    S("10", "M", "M", r"Un saco de semillas alcanza para $25$ m$^2$. ¿Cuántos sacos se necesitan para un jardín de $12\times9$ m?", r"$5$", (r"$4$", "no redondea hacia arriba"), (r"$2$", "usa el perímetro"), (r"$108$", "da el área")),
    S("10", "A", "M", r"Un piso de $4\times3$ m se cubre con baldosas de $40\times40$ cm. ¿Cuántas baldosas se necesitan como mínimo?", r"$75$", (r"$30$", "divide sin convertir bien"), (r"$7{,}5$", "error de conversión"), (r"$750$", "error de conversión")),
    V("02", "B", r"El perímetro de un cuadrado de lado $a$ es $4a$.", True, r"Tiene cuatro lados iguales."),
    V("02", "M", r"Si se duplican los lados de un rectángulo, su perímetro se duplica.", True, r"El perímetro es una suma de longitudes."),
    V("04", "B", r"El área de un rectángulo de $5\times3$ cm es $16$ cm$^2$.", False, r"$5\cdot3=15$ cm$^2$; $16$ es el perímetro."),
    V("04", "M", r"El área de un paralelogramo se calcula multiplicando sus dos lados.", False, r"Se multiplica la base por la altura, no por el lado inclinado."),
    V("06", "M", r"El área del trapecio es la semisuma de las bases por la altura.", True, r"$A=\dfrac{(B+b)h}{2}$."),
    V("07", "M", r"La apotema de un polígono regular va del centro al punto medio de un lado.", True, r"Es perpendicular al lado."),
    V("08", "M", r"El área de una figura compuesta puede calcularse restando áreas.", True, r"Se completa la figura y se resta lo que sobra."),
    V("09", "M", r"Si el lado de un cuadrado se duplica, su área se duplica.", False, r"Se cuadruplica: $(2a)^2=4a^2$."),
    V("10", "B", r"Para saber cuánta pintura cubre una pared se calcula su área.", True, r"La pintura cubre una superficie."),
    V("01", "A", r"Un polígono de $n$ lados tiene $\dfrac{n(n-3)}{2}$ diagonales.", True, r"Cada vértice une con $n-3$ vértices no vecinos y cada diagonal se cuenta dos veces."),
    T("05", "B", "Relaciona cada triángulo (base, altura) con su área.", [("$4$ y $6$", "$12$"), ("$10$ y $3$", "$15$"), ("$8$ y $5$", "$20$")], ["$24$"]),
    T("06", "M", "Relaciona cada figura con su área.", [("rombo de diagonales $6$ y $8$", "$24$"), ("trapecio de bases $4$ y $6$, altura $5$", "$25$"), ("cuadrado de lado $6$", "$36$")], ["$48$"]),
    T("02", "B", "Relaciona cada figura con su perímetro.", [("cuadrado de lado $5$", "$20$"), ("rectángulo de $7\\times4$".replace("\\\\","\\"), "$22$"), ("triángulo equilátero de lado $7$", "$21$")], ["$24$"]),
    T("09", "A", "Relaciona cada cambio en el lado de un cuadrado con el cambio de su área.", [("se duplica", "se multiplica por $4$"), ("se triplica", "se multiplica por $9$"), ("se reduce a la mitad", "se divide por $4$")], ["se multiplica por $2$"]),
    T("10", "M", "Relaciona cada tarea con la medida que se calcula.", [("poner zócalo en una pieza", "perímetro"), ("alfombrar una pieza", "área"), ("llenar un cajón con arena", "volumen")], ["ángulo"]),
    T("07", "M", "Relaciona cada polígono regular con su perímetro (lado $5$).", [("triángulo", "$15$"), ("pentágono", "$25$"), ("hexágono", "$30$"), ("octógono", "$40$")], ["$35$"]),
    T("01", "M", "Relaciona cada polígono con su número de diagonales.", [("cuadrilátero", "$2$"), ("pentágono", "$5$"), ("hexágono", "$9$")], ["$6$"]),
    T("03", "B", "Relaciona cada superficie con su equivalencia.", [("$1$ m$^2$", "$10.000$ cm$^2$"), ("$1$ ha", "$10.000$ m$^2$"), ("$1$ km$^2$", "$1.000.000$ m$^2$")], ["$100$ m$^2$"]),
]
