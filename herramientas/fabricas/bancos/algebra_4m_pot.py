from aplicar import S, V, T

CARPETA = "contenido/algebra/4M/funcion_potencia"

ITEMS = [
    S("01", "M", "R", r"Si $f(x)=2x^3$, ¿cuánto es $f(-2)$?", r"$-16$", (r"$16$", "error de signo"), (r"$-64$", "eleva también el $2$"), (r"$-12$", "multiplica por $3$")),
    S("04", "M", "R", r"Si $f(x)=x^{-2}$, ¿cuánto es $f\left(\dfrac12\right)$?", r"$4$", (r"$\dfrac14$", "ignora el exponente negativo"), (r"$-4$", "cree que el exponente negativo da negativo"), (r"$-\dfrac14$", "combina ambos errores")),
    S("05", "M", "R", r"La gráfica de $f(x)=ax^2$ pasa por $(3,18)$. ¿Cuánto vale $a$?", r"$2$", (r"$6$", "divide $18$ por $3$"), (r"$9$", "calcula $3^2$"), (r"$\dfrac12$", "invierte")),
    S("07", "M", "R", r"¿Cuál es el centro de simetría de $g(x)=(x-1)^3+2$?", r"$(1,2)$", (r"$(-1,2)$", "error de signo horizontal"), (r"$(1,-2)$", "error de signo vertical"), (r"$(2,1)$", "intercambia")),
    S("08", "A", "M", r"El volumen de una esfera es $V=\dfrac43\pi r^3$. Si el radio se triplica, ¿por cuánto se multiplica el volumen?", r"por $27$", (r"por $3$", "cree que es proporcional"), (r"por $9$", "eleva al cuadrado"), (r"por $81$", "eleva a la cuarta")),
    S("08", "A", "M", r"La potencia de una turbina eólica es $P=kv^3$. Si la rapidez del viento se duplica, ¿por cuánto se multiplica la potencia?", r"por $8$", (r"por $2$", "cree que es proporcional"), (r"por $4$", "eleva al cuadrado"), (r"por $6$", "multiplica $2$ por $3$")),
    S("06", "M", "R", r"¿Cuál de estas funciones es impar?", r"$f(x)=x^5$", (r"$f(x)=x^4$", "confunde par con impar"), (r"$f(x)=x^2+1$", "confunde con traslación"), (r"$f(x)=x^{-2}$", "mira el signo del exponente")),
    V("02", "B", r"La gráfica de $f(x)=x^4$ es simétrica respecto del eje $Y$.", True, r"$f(-x)=f(x)$."),
    V("03", "M", r"La función $f(x)=x^3$ es creciente en todos los reales.", True, r"Exponente natural impar."),
    V("04", "M", r"La función $f(x)=x^{-1}$ está definida en $x=0$.", False, r"$\dfrac10$ no está definido."),
    V("07", "M", r"La gráfica de $g(x)=(x+2)^2$ es la de $x^2$ trasladada $2$ unidades a la derecha.", False, r"Se traslada $2$ unidades a la izquierda."),
    V("05", "B", r"Si $a<0$, la gráfica de $f(x)=ax^2$ abre hacia abajo.", True, r"Se refleja respecto del eje $X$."),
    T("01", "B", "Relaciona cada evaluación con su valor.", [(r"$x^3$ en $x=-3$", "$-27$"), (r"$x^4$ en $x=-2$", "$16$"), (r"$x^{-3}$ en $x=2$", r"$\dfrac18$")], ["$-16$"]),
    T("06", "M", "Relaciona cada función con una de sus características.", [(r"$f(x)=x^2$", r"par, recorrido $[0,+\infty[$"), (r"$f(x)=x^3$", r"impar, recorrido $\mathbb{R}$"), (r"$f(x)=x^{-1}$", r"impar, no definida en $0$")], [r"par, recorrido $\mathbb{R}$"]),
    T("07", "M", "Relaciona cada función con su traslación respecto de la función básica.", [(r"$(x-3)^2$", "$3$ unidades a la derecha"), (r"$x^2-3$", "$3$ unidades hacia abajo"), (r"$(x+3)^3$", "$3$ unidades a la izquierda")], ["$3$ unidades hacia arriba"]),
    T("04", "M", "Relaciona cada potencia con su forma de fracción.", [(r"$x^{-2}$", r"$\dfrac1{x^2}$"), (r"$x^{-1}$", r"$\dfrac1x$"), (r"$2x^{-3}$", r"$\dfrac2{x^3}$")], [r"$\dfrac1{2x^3}$"]),
    T("08", "A", "Relaciona cada modelo con el exponente de su función potencia.", [("área de un cuadrado según su lado", "exponente $2$"), ("volumen de un cubo según su arista", "exponente $3$"), ("intensidad de la luz según la distancia", "exponente $-2$")], [r"exponente $\dfrac12$"]),
    T("05", "M", "Relaciona cada función con su efecto respecto de $x^2$.", [(r"$3x^2$", "dilatación vertical por $3$"), (r"$\dfrac12x^2$", "contracción vertical a la mitad"), (r"$-x^2$", "reflexión respecto del eje $X$")], ["traslación horizontal"]),
]
