from aplicar import S, V, T

CARPETA = "contenido/algebra/2M/ecuacion_cuadratica"

ITEMS = [
    S("01", "M", "R", r"Al escribir $(x+2)(x-3)=6$ en la forma $ax^2+bx+c=0$, ¿cuánto vale $c$?", r"$-12$", (r"$-6$", "olvida restar $6$"), (r"$6$", "copia el lado derecho"), (r"$0$", "no desarrolla")),
    S("02", "B", "R", r"¿Cuáles son las soluciones de $3x^2-48=0$?", r"$x=\pm4$", (r"$x=4$", "olvida la solución negativa"), (r"$x=\pm16$", "no saca raíz"), (r"$x=\pm\sqrt{45}$", "resta en vez de dividir")),
    S("02", "M", "R", r"¿Cuáles son las soluciones de $x^2-7x=0$?", r"$x=0$ o $x=7$", (r"$x=7$", "divide por $x$ y pierde una solución"), (r"$x=\pm\sqrt7$", "lo trata como incompleta pura"), (r"$x=0$ o $x=-7$", "error de signo")),
    S("03", "M", "R", r"¿Cuáles son las soluciones de $x^2-5x-14=0$?", r"$x=7$ o $x=-2$", (r"$x=-7$ o $x=2$", "signos intercambiados"), (r"$x=7$ o $x=2$", "producto positivo"), (r"$x=14$ o $x=-1$", "busca solo el producto")),
    S("04", "M", "R", r"Para resolver $x^2+6x=7$ completando cuadrados, ¿qué número se suma a ambos lados?", r"$9$", (r"$3$", "no eleva al cuadrado"), (r"$36$", "eleva el coeficiente completo"), (r"$6$", "copia el coeficiente")),
    S("05", "M", "R", r"¿Cuáles son las soluciones de $2x^2-3x-2=0$?", r"$x=2$ o $x=-\dfrac12$", (r"$x=-2$ o $x=\dfrac12$", "error de signo en $-b$"), (r"$x=4$ o $x=-1$", "no divide por $2a$"), (r"$x=2$ o $x=\dfrac12$", "error de signo")),
    S("06", "M", "R", r"¿Qué se puede afirmar de las soluciones de $x^2-4x+5=0$?", r"No tiene soluciones reales", (r"Tiene dos soluciones reales distintas", "calcula mal el discriminante"), (r"Tiene una solución real doble", "cree que el discriminante es $0$"), (r"Tiene soluciones $1$ y $5$", "busca solo el producto")),
    S("06", "A", "R", r"¿Para qué valor positivo de $k$ la ecuación $x^2+kx+9=0$ tiene una única solución real?", r"$k=6$", (r"$k=3$", "olvida el doble"), (r"$k=9$", "copia $c$"), (r"$k=36$", "usa $k^2$")),
    S("07", "M", "R", r"¿Cuál es la suma de las soluciones de $3x^2-12x+5=0$?", r"$4$", (r"$-4$", "error de signo"), (r"$12$", "no divide por $a$"), (r"$\dfrac53$", "da el producto")),
    S("08", "M", "R", r"¿Qué ecuación tiene soluciones $3$ y $-5$?", r"$x^2+2x-15=0$", (r"$x^2-2x-15=0$", "error de signo en la suma"), (r"$x^2+2x+15=0$", "error de signo en el producto"), (r"$x^2-8x+15=0$", "usa $3$ y $5$")),
    S("09", "A", "R", r"¿Para qué valores de $m$ la ecuación $x^2-2x+m=0$ tiene dos soluciones reales distintas?", r"$m<1$", (r"$m>1$", "invierte la desigualdad"), (r"$m=1$", "da el caso de solución doble"), (r"$m<4$", "olvida el factor $4$")),
    S("10", "M", "M", r"Un rectángulo tiene el largo $3$ m mayor que el ancho y un área de $40$ m$^2$. ¿Cuánto mide el ancho?", r"$5$ m", (r"$8$ m", "da el largo"), (r"$10$ m", "divide $40$ por $4$"), (r"$4$ m", "resta mal")),
    S("10", "A", "M", r"Una pelota lanzada hacia arriba tiene altura $h=20t-5t^2$ (m, s). ¿Cuándo vuelve al suelo?", r"a los $4$ s", (r"a los $2$ s", "da el tiempo de altura máxima"), (r"a los $20$ s", "usa el coeficiente"), (r"a los $5$ s", "usa el otro coeficiente")),
    S("10", "A", "M", r"El producto de dos números enteros positivos consecutivos es $156$. ¿Cuál es el mayor?", r"$13$", (r"$12$", "da el menor"), (r"$78$", "divide por $2$"), (r"$14$", "calcula mal")),
    V("02", "B", r"La ecuación $x^2+9=0$ no tiene soluciones reales.", True, r"$x^2=-9$ no tiene solución real."),
    V("06", "A", r"Si $a$ y $c$ tienen signos opuestos, $ax^2+bx+c=0$ tiene dos soluciones reales distintas.", True, r"$-4ac>0$, luego $\Delta>0$."),
    V("07", "M", r"La suma de las soluciones de $x^2-5x+6=0$ es $-5$.", False, r"La suma es $-\dfrac ba=5$."),
    V("05", "B", r"La fórmula general permite resolver cualquier ecuación cuadrática.", True, r"Vale para todo $a\neq0$."),
    T("02", "M", "Relaciona cada ecuación incompleta con sus soluciones.", [(r"$x^2-25=0$", r"$x=\pm5$"), (r"$x^2-5x=0$", r"$x=0$ o $x=5$"), (r"$5x^2=0$", r"$x=0$")], [r"$x=\pm25$"]),
    T("03", "M", "Relaciona cada ecuación con sus soluciones.", [(r"$x^2-3x+2=0$", "$1$ y $2$"), (r"$x^2+x-12=0$", "$3$ y $-4$"), (r"$x^2-9x+20=0$", "$4$ y $5$")], ["$-1$ y $-2$"]),
    T("06", "M", "Relaciona cada ecuación con la naturaleza de sus soluciones.", [(r"$x^2-6x+9=0$", "una solución real doble"), (r"$x^2+x+1=0$", "sin soluciones reales"), (r"$x^2-x-2=0$", "dos soluciones reales distintas")], ["tres soluciones reales"]),
    T("07", "A", "Relaciona cada ecuación con la suma y el producto de sus soluciones.", [(r"$x^2-7x+10=0$", "suma $7$, producto $10$"), (r"$x^2+2x-8=0$", "suma $-2$, producto $-8$"), (r"$2x^2-6x+4=0$", "suma $3$, producto $2$")], ["suma $7$, producto $-10$"]),
    T("08", "M", "Relaciona cada par de soluciones con su ecuación.", [("$2$ y $3$", r"$x^2-5x+6=0$"), ("$-1$ y $4$", r"$x^2-3x-4=0$"), ("$6$ y $-6$", r"$x^2-36=0$")], [r"$x^2+5x+6=0$"]),
    T("01", "B", "Relaciona cada ecuación con sus coeficientes.", [(r"$3x^2-x+2=0$", "$a=3,\\ b=-1,\\ c=2$"), (r"$x^2-4=0$", "$a=1,\\ b=0,\\ c=-4$"), (r"$-2x^2+5x=0$", "$a=-2,\\ b=5,\\ c=0$")], ["$a=3,\\ b=1,\\ c=2$"]),
]
