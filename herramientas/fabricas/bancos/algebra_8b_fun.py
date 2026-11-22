from aplicar import S, V, T

CARPETA = "contenido/algebra/8B/relaciones_funciones"

ITEMS = [
    S("04", "M", "M", r"¿Cuál de estas relaciones es una función?", r"a cada estudiante le corresponde su RUT", (r"a cada madre le corresponden sus hijos", "un elemento con varias imágenes"), (r"a cada número le corresponden sus divisores", "varias imágenes"), (r"a cada ciudad le corresponden sus calles", "varias imágenes")),
    S("05", "M", "M", r"El costo de imprimir $n$ copias es $C(n)=50n+1.000$. ¿Cuánto cuesta imprimir $40$ copias?", r"$\$\,3.000$", (r"$\$\,2.000$", "olvida el cargo fijo"), (r"$\$\,1.090$", "suma $40+50$"), (r"$\$\,42.000$", "multiplica mal")),
    S("06", "M", "R", r"¿Qué regla corresponde a la tabla $(1,1)$, $(2,4)$, $(3,9)$, $(4,16)$?", r"$f(x)=x^2$", (r"$f(x)=3x-2$", "usa solo dos puntos"), (r"$f(x)=2x$", "ve solo el segundo par"), (r"$f(x)=x+3$", "confunde")),
    S("03", "A", "R", r"Si $f(x)=5-2x$, ¿cuál es la preimagen de $-7$?", r"$6$", (r"$19$", "calcula la imagen"), (r"$1$", "error de signo"), (r"$-6$", "error de signo")),
    V("01", "M", r"El dominio de una relación es el conjunto de las primeras componentes de sus pares.", True, r"Es su definición."),
    V("03", "B", r"Si $f(2)=7$, entonces $7$ es la imagen de $2$.", True, r"La imagen es el valor de llegada."),
    V("05", "A", r"Si $f(x)=x^2-1$, entonces $f(-1)=f(1)$.", True, r"Ambas valen $0$."),
    V("06", "M", r"En el gráfico de una función, cada valor de $x$ tiene a lo más un punto.", True, r"Es la prueba de la recta vertical."),
    T("03", "M", r"Si $f(x)=4x-1$, relaciona.", [("imagen de $2$", "$7$"), ("preimagen de $11$", "$3$"), (r"$f(0)$", "$-1$"), ("preimagen de $-9$", "$-2$")], ["$8$"]),
    T("04", "B", "Relaciona cada relación con su clasificación.", [("cada persona con su fecha de nacimiento", "función"), ("cada persona con sus hermanos", "relación que no es función"), ("cada número real con el número $5$", "función constante")], ["producto cartesiano"]),
    T("02", "M", "Relaciona cada producto cartesiano con su número de elementos.", [(r"$\{1,2\}\times\{a,b,c\}$", "$6$"), (r"$\{1,2,3,4\}\times\{x\}$", "$4$"), (r"$\{0\}\times\{0\}$", "$1$")], ["$5$"]),
    T("05", "A", r"Si $f(x)=x^2-2x$, relaciona.", [(r"$f(3)$", "$3$"), (r"$f(0)$", "$0$"), (r"$f(-2)$", "$8$"), ("preimágenes de $-1$", "$1$")], ["$-1$"]),
    T("06", "M", "Relaciona cada situación con su tabla.", [("un lápiz cuesta $\\$\\,300$".replace("\\\\","\\"), r"$(1,300)$, $(2,600)$"), ("la entrada cuesta $\\$\\,1.000$ más $\\$\\,300$ por juego".replace("\\\\","\\"), r"$(1,1.300)$, $(2,1.600)$"), ("tarifa plana de $\\$\\,1.000$".replace("\\\\","\\"), r"$(1,1.000)$, $(2,1.000)$")], [r"$(1,300)$, $(2,1.300)$"]),
    T("01", "A", r"Para $R=\{(1,5),(2,7),(3,5)\}\subseteq\{1,2,3,4\}\times\{5,6,7\}$, relaciona.", [("dominio", r"$\{1,2,3\}$"), ("recorrido", r"$\{5,7\}$"), ("codominio", r"$\{5,6,7\}$"), ("conjunto de partida", r"$\{1,2,3,4\}$")], [r"$\{5\}$"]),
]
