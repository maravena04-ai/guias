from aplicar import S, V, T

CARPETA = "contenido/algebra/1M/sistemas_ecuaciones"

ITEMS = [
    S("01", "B", "R", r"¿Cuál par ordenado es solución del sistema $x+y=9$, $x-y=3$?", r"$(6,3)$", (r"$(3,6)$", "intercambia"), (r"$(5,4)$", "cumple solo la primera"), (r"$(4,1)$", "cumple solo la segunda")),
    S("01", "M", "R", r"¿Cuál par ordenado es solución del sistema $2x+y=1$, $x-3y=11$?", r"$(2,-3)$", (r"$(-3,2)$", "intercambia"), (r"$(1,-1)$", "cumple solo la primera"), (r"$(5,-2)$", "cumple solo la segunda")),
    S("02", "M", "R", r"El sistema $3x-y=4$, $6x-2y=8$ tiene:", r"infinitas soluciones", (r"una única solución", "no compara las ecuaciones"), (r"ninguna solución", "confunde con rectas paralelas"), (r"exactamente dos soluciones", "no conoce la clasificación")),
    S("02", "M", "R", r"El sistema $x+2y=5$, $2x+4y=7$ es:", r"incompatible, sin solución", (r"compatible determinado", "no compara las ecuaciones"), (r"compatible indeterminado", "solo mira los coeficientes de las incógnitas"), (r"incompatible con una solución", "contradice la definición")),
    S("03", "A", "R", r"¿Para qué valor de $k$ el sistema $2x+ky=3$, $4x+6y=1$ no tiene solución?", r"$k=3$", (r"$k=6$", "copia el coeficiente"), (r"$k=12$", "multiplica mal"), (r"$k=-3$", "error de signo")),
    S("04", "M", "R", r"Al resolver por sustitución el sistema $y=2x-1$, $3x+y=14$, ¿cuál es el valor de $x$?", r"$3$", (r"$5$", "da el valor de $y$"), (r"$2{,}6$", "olvida restar $1$"), (r"$13$", "no divide por $5$")),
    S("05", "M", "R", r"Al resolver por igualación $y=3x+2$ e $y=-x+10$, ¿cuál es la solución?", r"$(2,8)$", (r"$(8,2)$", "intercambia"), (r"$(3,7)$", "despeja mal"), (r"$(2,12)$", "calcula mal $y$")),
    S("06", "M", "R", r"Al resolver por reducción $3x+2y=16$, $5x-2y=0$, ¿cuál es el valor de $y$?", r"$5$", (r"$2$", "da el valor de $x$"), (r"$8$", "divide mal"), (r"$-5$", "error de signo")),
    S("07", "M", "M", r"En un estacionamiento hay autos y motos, con $30$ vehículos y $100$ ruedas en total. ¿Cuántas motos hay?", r"$10$", (r"$20$", "da los autos"), (r"$15$", "reparte por igual"), (r"$25$", "divide $100$ por $4$")),
    S("07", "M", "M", r"Dos entradas de adulto y tres de niño cuestan $\$\,16.000$; una de adulto y una de niño, $\$\,7.000$. ¿Cuánto cuesta una entrada de adulto?", r"$\$\,5.000$", (r"$\$\,2.000$", "da la de niño"), (r"$\$\,3.500$", "divide $7.000$ por $2$"), (r"$\$\,4.000$", "calcula mal")),
    S("07", "A", "M", r"La suma de dos números es $48$ y uno es el triple del otro. ¿Cuál es el mayor?", r"$36$", (r"$12$", "da el menor"), (r"$16$", "divide $48$ por $3$"), (r"$32$", "divide mal")),
    S("07", "A", "M", r"Un bote recorre $36$ km río abajo en $2$ h y regresa en $3$ h. ¿Cuál es la rapidez de la corriente?", r"$3$ km/h", (r"$15$ km/h", "da la rapidez del bote"), (r"$6$ km/h", "resta las rapideces sin dividir"), (r"$12$ km/h", "usa solo el regreso")),
    S("07", "A", "M", r"Una mezcla de $10$ kg combina café de $\$\,6.000$/kg y de $\$\,9.000$/kg, y vale $\$\,7.200$/kg. ¿Cuántos kg del café más caro lleva?", r"$4$ kg", (r"$6$ kg", "da el más barato"), (r"$5$ kg", "reparte por igual"), (r"$3$ kg", "calcula mal")),
    S("01", "A", "M", r"Las rectas $y=x+1$ e $y=-2x+7$ se cortan en un punto. ¿Cuál es?", r"$(2,3)$", (r"$(3,2)$", "intercambia"), (r"$(1,2)$", "cumple solo la primera"), (r"$(3,1)$", "cumple solo la segunda")),
    V("01", "B", r"El par $(1,2)$ es solución de $x+y=3$, $2x-y=0$.", True, r"$1+2=3$ y $2-2=0$."),
    V("03", "A", r"El sistema $x+ay=2$, $3x+6y=6$ tiene infinitas soluciones si $a=2$.", True, r"La segunda ecuación es el triple de la primera."),
    V("05", "M", r"El método de igualación consiste en despejar la misma incógnita en ambas ecuaciones e igualar las expresiones.", True, r"Es su definición."),
    V("06", "M", r"En el método de reducción se suman o restan ecuaciones para eliminar una incógnita.", True, r"Es su definición."),
    T("01", "M", "Relaciona cada sistema con su solución.", [(r"$x+y=7,\ x-y=1$", r"$(4,3)$"), (r"$x+y=5,\ x-y=5$", r"$(5,0)$"), (r"$2x+y=8,\ x=3$", r"$(3,2)$")], [r"$(3,4)$"]),
    T("02", "M", "Relaciona cada sistema con su clasificación.", [(r"$x+y=2,\ x-y=0$", "compatible determinado"), (r"$x+y=2,\ 2x+2y=4$", "compatible indeterminado"), (r"$x+y=2,\ x+y=5$", "incompatible")], ["compatible con dos soluciones"]),
    T("04", "M", "Relaciona cada sistema con el valor de $x$ que se obtiene.", [(r"$y=x,\ x+y=10$", "$5$"), (r"$y=2x,\ x+y=12$", "$4$"), (r"$y=x+1,\ x+y=7$", "$3$")], ["$6$"]),
    T("07", "A", "Relaciona cada problema con su sistema.", [("Dos números suman $20$ y difieren en $4$", r"$x+y=20,\ x-y=4$"), ("Un número es el doble de otro y suman $15$", r"$x=2y,\ x+y=15$"), ("Gallinas y conejos: $20$ cabezas y $56$ patas", r"$x+y=20,\ 2x+4y=56$")], [r"$x+y=4,\ x-y=20$"]),
    T("06", "M", "Relaciona cada sistema con la operación que elimina una incógnita.", [(r"$x+y=5,\ x-y=1$", "sumar las ecuaciones"), (r"$2x+y=7,\ x+y=4$", "restar las ecuaciones"), (r"$x+2y=5,\ 3x+y=5$", "multiplicar la primera por $3$ y restar")], ["dividir las ecuaciones"]),
    T("03", "A", "Relaciona cada sistema con el valor de $k$ que lo hace incompatible.", [(r"$x+ky=1,\ 2x+4y=5$", "$k=2$"), (r"$kx+y=3,\ 6x+2y=1$", "$k=3$"), (r"$x+y=2,\ kx+5y=4$", "$k=5$")], ["$k=4$"]),
]
