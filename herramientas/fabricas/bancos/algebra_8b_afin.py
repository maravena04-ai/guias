from aplicar import S, V, T

CARPETA = "contenido/algebra/8B/funcion_afin"

ITEMS = [
    S("01", "M", "A", r"Una función afín tiene pendiente $-2$. ¿Qué significa?", r"por cada unidad que aumenta $x$, $f(x)$ disminuye $2$", (r"la recta corta al eje $Y$ en $-2$", "confunde con el coeficiente de posición"), (r"$f(x)$ siempre es negativa", "confunde"), (r"la recta pasa por $(-2,0)$", "confunde")),
    S("04", "M", "R", r"Si $f(x)=\dfrac{3}{4}x-2$, ¿cuál es la preimagen de $7$?", r"$12$", (r"$\dfrac{13}{4}$", "calcula la imagen"), (r"$\dfrac{27}{4}$", "no suma $2$"), (r"$\dfrac{20}{3}$", "multiplica mal")),
    S("05", "M", "M", r"Un auto recorre $90$ km por cada hora a velocidad constante. ¿Qué función da la distancia $d$ en $t$ horas?", r"$d(t)=90t$", (r"$d(t)=t+90$", "suma en vez de multiplicar"), (r"$d(t)=\dfrac{t}{90}$", "divide"), (r"$d(t)=90$", "confunde con constante")),
    S("07", "M", "R", r"¿Cuál es la función afín que pasa por $(0,-3)$ y $(4,5)$?", r"$f(x)=2x-3$", (r"$f(x)=-2x+3$", "error de signo"), (r"$f(x)=\dfrac12x-3$", "invierte la pendiente"), (r"$f(x)=2x+5$", "toma mal $n$")),
    S("08", "M", "M", r"Un celular tiene $80\%$ de batería y baja $5\%$ cada hora de uso. ¿Cuántas horas dura hasta $0\%$?", r"$16$ horas", (r"$400$ horas", "multiplica"), (r"$75$ horas", "resta"), (r"$20$ horas", r"usa $100\%$")),
    S("08", "A", "M", r"Dos planes: A cobra $\$\,10.000$ fijos más $\$\,50$ por minuto; B, $\$\,100$ por minuto sin cargo fijo. ¿Desde cuántos minutos conviene A?", r"desde más de $200$ minutos", (r"desde más de $100$ minutos", "divide mal"), (r"siempre", "no compara"), (r"nunca", "no compara")),
    V("02", "M", r"La función $f(x)=-x+4$ corta al eje $X$ en $(4,0)$.", True, r"$-x+4=0\Rightarrow x=4$."),
    V("03", "A", r"Si $f(2)<f(5)$ para una función afín, entonces es creciente.", True, r"Al aumentar $x$ aumenta $f(x)$; la pendiente es positiva."),
    V("06", "M", r"Una función constante es un caso particular de función afín con $m=0$.", True, r"$f(x)=0\cdot x+n$."),
    V("07", "M", r"La recta que pasa por $(0,2)$ y $(3,2)$ es constante.", True, r"Ambos puntos tienen la misma ordenada."),
    T("01", "B", "Relaciona cada función con su pendiente.", [(r"$f(x)=5x-2$", "$5$"), (r"$f(x)=-x+3$", "$-1$"), (r"$f(x)=7$", "$0$"), (r"$f(x)=\dfrac{x}{2}$", r"$\dfrac12$")], ["$2$"]),
    T("04", "M", r"Si $f(x)=-3x+6$, relaciona.", [(r"$f(0)$", "$6$"), (r"$f(2)$", "$0$"), (r"$f(-1)$", "$9$"), ("preimagen de $12$", "$-2$")], ["$3$"]),
    T("07", "A", "Relaciona cada par de puntos con la función afín que pasa por ellos.", [("$(0,1)$ y $(1,3)$", r"$f(x)=2x+1$"), ("$(0,4)$ y $(2,0)$", r"$f(x)=-2x+4$"), ("$(1,1)$ y $(3,2)$", r"$f(x)=\dfrac12x+\dfrac12$")], [r"$f(x)=x+1$"]),
    T("05", "M", "Relaciona cada situación con su tipo de función.", [("precio de $x$ kg de pan a $\\$\\,1.800$ el kg".replace("\\\\","\\"), "lineal"), ("costo de un taxi con bajada de bandera", "afín no lineal"), ("tarifa plana de internet", "constante")], ["cuadrática"]),
    T("08", "A", "Una piscina de $5.000$ L se vacía a $250$ L/min. Relaciona.", [("función del volumen", r"$V(t)=5.000-250t$"), ("tiempo en vaciarse", "$20$ min"), ("volumen a los $8$ min", "$3.000$ L")], ["$4.750$ L"]),
    T("02", "M", "Relaciona cada función con su intersección con el eje $Y$.", [(r"$f(x)=3x-5$", "$(0,-5)$"), (r"$f(x)=-x+2$", "$(0,2)$"), (r"$f(x)=4x$", "$(0,0)$")], ["$(-5,0)$"]),
]
