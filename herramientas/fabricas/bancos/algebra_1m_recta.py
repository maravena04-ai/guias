from aplicar import S, V, T

CARPETA = "contenido/algebra/1M/ecuacion_recta"

ITEMS = [
    S("02", "M", "M", r"En un mapa con cuadrícula en km, una casa está en $(2,3)$ y la escuela en $(8,11)$. ¿Qué distancia en línea recta las separa?", r"$10$ km", (r"$14$ km", "suma las diferencias"), (r"$100$ km", "no saca raíz"), (r"$\sqrt{28}$ km", "suma mal")),
    S("03", "M", "M", r"Una rampa sube $1{,}2$ m en un recorrido horizontal de $8$ m. ¿Cuál es su pendiente?", r"$0{,}15$", (r"$6{,}67$", "invierte"), (r"$9{,}2$", "suma"), (r"$1{,}2$", "copia")),
    S("05", "M", "M", r"Un estanque tiene $50$ L a las $0$ h y recibe $8$ L por hora. ¿Qué ecuación da el volumen $V$ a las $t$ horas?", r"$V=8t+50$", (r"$V=50t+8$", "intercambia"), (r"$V=8t-50$", "error de signo"), (r"$V=58t$", "suma constantes")),
    S("06", "A", "M", r"Un técnico cobra $\$\,25.000$ por $2$ horas y $\$\,40.000$ por $5$ horas, con tarifa lineal. ¿Cuánto cobra de cargo fijo?", r"$\$\,15.000$", (r"$\$\,5.000$", "da el valor por hora"), (r"$\$\,12.500$", "divide $25.000$ por $2$"), (r"$\$\,0$", "supone proporcionalidad")),
    S("07", "M", "R", r"¿Cuál es la ecuación general de la recta de pendiente $-\dfrac{2}{3}$ que pasa por $(3,1)$?", r"$2x+3y-9=0$", (r"$2x-3y-3=0$", "error de signo"), (r"$3x+2y-11=0$", "invierte la pendiente"), (r"$2x+3y+9=0$", "error de signo en el término independiente")),
    V("02", "A", r"Los puntos $(0,0)$, $(3,4)$ y $(6,0)$ forman un triángulo isósceles.", True, r"Los lados desde $(3,4)$ miden $5$ cada uno."),
    V("05", "B", r"La ecuación $y-y_1=m(x-x_1)$ es la forma punto-pendiente.", True, r"Usa un punto y la pendiente."),
    V("06", "M", r"Dos puntos distintos determinan una única recta.", True, r"Es un axioma de la geometría."),
    V("09", "M", r"La recta $y=-2x+4$ corta al eje $X$ en $(2,0)$.", True, r"$-2x+4=0\Rightarrow x=2$."),
    T("05", "M", "Relaciona cada punto y pendiente con su recta.", [("$(0,2)$ y $m=3$", r"$y=3x+2$"), ("$(1,1)$ y $m=-1$", r"$y=-x+2$"), ("$(2,0)$ y $m=\\dfrac12$".replace("\\\\","\\"), r"$y=\dfrac12x-1$")], [r"$y=3x-2$"]),
    T("06", "A", "Relaciona cada par de puntos con su recta.", [("$(0,0)$ y $(2,6)$", r"$y=3x$"), ("$(0,5)$ y $(5,0)$", r"$y=-x+5$"), ("$(1,2)$ y $(3,2)$", r"$y=2$"), ("$(4,1)$ y $(4,6)$", r"$x=4$")], [r"$y=x+1$"]),
    T("08", "B", "Relaciona cada recta con su tipo.", [(r"$y=-3$", "horizontal"), (r"$x=5$", "vertical"), (r"$y=2x$", "oblicua que pasa por el origen")], ["curva"]),
    T("09", "M", "Relaciona cada recta con sus intersecciones con los ejes.", [(r"$y=2x-4$", "$(2,0)$ y $(0,-4)$"), (r"$x+y=3$", "$(3,0)$ y $(0,3)$"), (r"$3x+2y=6$", "$(2,0)$ y $(0,3)$")], ["$(0,2)$ y $(3,0)$"]),
    T("01", "B", "Relaciona cada punto con su ubicación.", [("$(4,-1)$", "cuadrante IV"), ("$(-2,6)$", "cuadrante II"), ("$(0,-5)$", "eje $Y$"), ("$(7,0)$", "eje $X$")], ["cuadrante III"]),
    T("03", "A", "Relaciona cada par de puntos con la pendiente de la recta que los une.", [("$(1,2)$ y $(3,8)$", "$3$"), ("$(-1,4)$ y $(1,0)$", "$-2$"), ("$(0,0)$ y $(4,2)$", r"$\dfrac12$")], ["$2$"]),
]
