from aplicar import S, V, T

CARPETA = "contenido/algebra/2M/funcion_cuadratica"

ITEMS = [
    V("01", "B", r"La parábola de $f(x)=-2x^2+3$ abre hacia abajo.", True, r"$a=-2<0$."),
    V("05", "M", r"El vértice de $f(x)=(x-1)^2+4$ es $(1,4)$.", True, r"Forma canónica $(x-h)^2+k$."),
    V("07", "M", r"El valor mínimo de $f(x)=x^2-6x+10$ es $1$.", True, r"$f(x)=(x-3)^2+1$."),
    V("03", "M", r"La gráfica de $f(x)=x^2+4$ corta al eje $X$ en dos puntos.", False, r"$x^2+4>0$ siempre; no corta al eje $X$."),
    V("08", "M", r"El recorrido de $f(x)=x^2+2$ es $[2,+\infty[$.", True, r"$x^2\ge0$, luego $f(x)\ge2$."),
    T("05", "M", "Relaciona cada función con su vértice.", [(r"$f(x)=x^2-4x+1$", "$(2,-3)$"), (r"$f(x)=-x^2+2x$", "$(1,1)$"), (r"$f(x)=(x+3)^2-2$", "$(-3,-2)$")], ["$(3,-2)$"]),
    T("02", "B", "Relaciona cada función con su intersección con el eje $Y$.", [(r"$f(x)=2x^2-5x+7$", "$(0,7)$"), (r"$f(x)=(x-1)(x+4)$", "$(0,-4)$"), (r"$f(x)=-x^2+3x$", "$(0,0)$")], ["$(0,3)$"]),
    T("03", "M", "Relaciona cada función con sus ceros.", [(r"$f(x)=x^2-9$", "$-3$ y $3$"), (r"$f(x)=x^2-4x$", "$0$ y $4$"), (r"$f(x)=(x-2)(x+5)$", "$2$ y $-5$")], ["$-2$ y $5$"]),
    T("06", "M", "Relaciona cada función con su eje de simetría.", [(r"$f(x)=x^2-8x+3$", "$x=4$"), (r"$f(x)=2x^2+4x$", "$x=-1$"), (r"$f(x)=-x^2+6x-1$", "$x=3$")], ["$x=-4$"]),
    T("10", "A", "Relaciona cada función con su forma canónica.", [(r"$f(x)=x^2+2x+5$", r"$(x+1)^2+4$"), (r"$f(x)=x^2-6x+5$", r"$(x-3)^2-4$"), (r"$f(x)=x^2-4x+4$", r"$(x-2)^2$")], [r"$(x+3)^2-4$"]),
    T("08", "M", "Relaciona cada función con su recorrido.", [(r"$f(x)=x^2-3$", r"$[-3,+\infty[$"), (r"$f(x)=-(x-1)^2+5$", r"$]-\infty,5]$"), (r"$f(x)=2x^2+1$", r"$[1,+\infty[$")], [r"$]-\infty,-3]$"]),
    T("07", "M", "Relaciona cada función con su valor extremo.", [(r"$f(x)=-x^2+4x$", "máximo $4$"), (r"$f(x)=x^2+2x+3$", "mínimo $2$"), (r"$f(x)=-2x^2+8$", "máximo $8$")], ["mínimo $4$"]),
]
