from aplicar import S, V, T

CARPETA = "contenido/numeros/8B/enteros"

ITEMS = [
    S("03", "M", "A", r"Multiplicar un entero por $-1$ da como resultado:", r"su opuesto", (r"el mismo número", "confunde con el neutro"), (r"$0$", "confunde con el absorbente"), (r"su valor absoluto", "confunde")),
    S("04", "M", "R", r"¿Qué signo tiene el producto $(-1)\cdot(-2)\cdot(-3)\cdot(-4)\cdot(-5)\cdot0$?", r"no tiene signo, porque es $0$", (r"negativo", "cuenta factores negativos e ignora el $0$"), (r"positivo", "cuenta mal"), (r"depende del orden", "confunde")),
    S("08", "M", "R", r"¿Cuántos divisores enteros (positivos y negativos) tiene $6$?", r"$8$", (r"$4$", "cuenta solo positivos"), (r"$6$", "cuenta hasta $6$"), (r"$2$", "solo $1$ y $6$")),
    S("11", "M", "M", r"Las temperaturas mínimas de una semana fueron $-3$, $-5$, $0$, $2$, $-4$, $-1$ y $-3$ grados. ¿Cuál fue el promedio?", r"$-2$ grados", (r"$-14$ grados", "no divide"), (r"$2$ grados", "error de signo"), (r"$-3$ grados", "da la moda")),
    S("12", "M", "R", r"En la secuencia $-2$, $6$, $-18$, $54$, $\dots$, ¿cuál es el término siguiente?", r"$-162$", (r"$162$", "olvida el cambio de signo"), (r"$-72$", "suma"), (r"$108$", "duplica")),
    S("10", "A", "R", r"¿Cuál es el resultado de $-[-(-2)-(3-8)]$?", r"$-7$", (r"$7$", "olvida el signo exterior"), (r"$-3$", "trata $-(-2)$ como $-2$"), (r"$3$", "error de signos")),
    V("03", "B", r"Todo número entero multiplicado por $0$ da $0$.", True, r"El $0$ es elemento absorbente."),
    V("04", "M", r"Un producto con un número par de factores negativos, sin ceros, es positivo.", True, r"Los signos negativos se cancelan de a pares."),
    V("11", "M", r"El promedio de $-4$ y $4$ es $0$.", True, r"$\dfrac{-4+4}{2}=0$."),
    V("12", "A", r"En la secuencia $5$, $2$, $-1$, $-4$, $\dots$ se resta $3$ cada vez.", True, r"La diferencia entre términos es $-3$."),
    T("04", "M", "Une cada producto con su signo.", [(r"$(-2)\cdot(-3)\cdot(-1)$", "negativo"), (r"$(-5)\cdot(-5)$", "positivo"), (r"$(-7)\cdot0\cdot(-1)$", "nulo")], ["indefinido"]),
    T("09", "A", "Une cada expresión con su valor.", [(r"$-3\cdot(-2)-4$", "$2$"), (r"$12:(-4)+1$", "$-2$"), (r"$-(5-8)\cdot2$", "$6$"), (r"$(-1)\cdot(-1)\cdot(-1)$", "$-1$")], ["$-6$"]),
    T("11", "M", "Une cada conjunto con su promedio.", [("$-2$, $4$, $-8$", "$-2$"), ("$-6$, $-4$", "$-5$"), ("$-10$, $0$, $10$, $4$", "$1$")], ["$-1$"]),
    T("12", "M", "Une cada secuencia con su término siguiente.", [("$3$, $-6$, $12$, $\\dots$".replace("\\\\","\\"), "$-24$"), ("$10$, $6$, $2$, $\\dots$".replace("\\\\","\\"), "$-2$"), ("$-1$, $1$, $-1$, $\\dots$".replace("\\\\","\\"), "$1$")], ["$24$"]),
    T("06", "B", "Une cada multiplicación con la división relacionada.", [(r"$(-4)\cdot6=-24$", r"$(-24):6=-4$"), (r"$(-3)\cdot(-5)=15$", r"$15:(-5)=-3$"), (r"$7\cdot(-2)=-14$", r"$(-14):(-2)=7$")], [r"$24:(-6)=4$"]),
    T("10", "M", "Une cada expresión con su forma sin paréntesis.", [(r"$-(a+b)$", r"$-a-b$"), (r"$-(a-b)$", r"$-a+b$"), (r"$-(-a+b)$", r"$a-b$")], [r"$a+b$"]),
]
