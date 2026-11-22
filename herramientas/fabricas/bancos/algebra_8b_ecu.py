from aplicar import S, V, T

CARPETA = "contenido/algebra/8B/ecuaciones"

ITEMS = [
    S("01", "M", "R", r"¿Cuál es la solución de $8-3x=2x-12$?", r"$x=4$", (r"$x=-4$", "error de signo"), (r"$x=20$", "no divide"), (r"$x=0{,}8$", "suma mal")),
    S("01", "M", "A", r"¿Cuál de estas ecuaciones tiene como solución $x=-3$?", r"$2x+9=3$", (r"$2x-9=3$", "error de signo"), (r"$x+3=6$", "no verifica"), (r"$-x+3=-6$", "no verifica")),
    S("02", "M", "R", r"¿Cuál es la solución de $4(x+2)-x=2(x-1)+15$?", r"$x=5$", (r"$x=9$", "distribuye mal"), (r"$x=-5$", "error de signo"), (r"$x=1$", "olvida el $15$")),
    S("03", "M", "R", r"¿Cuál es la solución de $\dfrac{x}{4}-\dfrac{x}{6}=2$?", r"$x=24$", (r"$x=12$", "divide mal"), (r"$x=-24$", "error de signo"), (r"$x=4$", "resta denominadores")),
    S("03", "A", "R", r"¿Cuál es la solución de $\dfrac{2x+1}{3}-\dfrac{x-2}{2}=1$?", r"$x=-2$", (r"$x=2$", "error de signo"), (r"$x=-8$", "no distribuye el signo"), (r"$x=4$", "suma en vez de restar")),
    S("04", "M", "R", r"En la fórmula del área del trapecio $A=\dfrac{(B+b)h}{2}$, ¿cuál es el despeje de $h$?", r"$h=\dfrac{2A}{B+b}$", (r"$h=\dfrac{A}{2(B+b)}$", "invierte el $2$"), (r"$h=2A-(B+b)$", "resta en vez de dividir"), (r"$h=\dfrac{2A}{B}+b$", "divide solo por $B$")),
    S("05", "M", "M", r"Un plan de celular cuesta $\$\,8.000$ fijos más $\$\,30$ por minuto. Si la cuenta fue $\$\,14.600$, ¿cuántos minutos se hablaron?", r"$220$", (r"$486{,}7$", "no resta el fijo"), (r"$752$", "suma el fijo"), (r"$22$", "error de posición")),
    S("05", "M", "M", r"El perímetro de un rectángulo es $46$ cm y el largo mide $5$ cm más que el ancho. ¿Cuánto mide el ancho?", r"$9$ cm", (r"$14$ cm", "da el largo"), (r"$20{,}5$ cm", "no divide por $2$"), (r"$11{,}5$ cm", "divide por $4$")),
    S("05", "M", "M", r"Pedro tiene el triple de dinero que Juan. Si entre los dos tienen $\$\,24.000$, ¿cuánto tiene Juan?", r"$\$\,6.000$", (r"$\$\,8.000$", "divide por $3$"), (r"$\$\,18.000$", "da lo de Pedro"), (r"$\$\,12.000$", "divide por $2$")),
    S("05", "A", "M", r"Un padre tiene $40$ años y su hijo $10$. ¿En cuántos años la edad del padre será el doble de la del hijo?", r"$20$", (r"$10$", "iguala diferencias"), (r"$30$", "resta las edades"), (r"$15$", "promedia")),
    S("05", "A", "M", r"Se mezclan $x$ litros de jugo al $20\%$ con $6$ litros al $50\%$ para obtener una mezcla al $30\%$. ¿Cuánto vale $x$?", r"$12$", (r"$6$", "iguala cantidades"), (r"$3$", "divide por $2$"), (r"$18$", "suma")),
    S("05", "A", "M", r"Dos autos parten a la vez desde ciudades a $360$ km, uno hacia el otro, a $80$ y $100$ km/h. ¿En cuántas horas se encuentran?", r"$2$ horas", (r"$4{,}5$ horas", "usa solo el primero"), (r"$3{,}6$ horas", "usa solo el segundo"), (r"$18$ horas", "resta velocidades")),
    S("02", "A", "A", r"Al resolver $2(x-1)=2x+5$ se llega a $-2=5$. ¿Qué significa?", r"la ecuación no tiene solución", (r"$x=0$", "confunde"), (r"tiene infinitas soluciones", "confunde"), (r"se cometió un error de cálculo", "no reconoce el caso")),
    S("04", "A", "R", r"En $V=\pi r^2h$, ¿cuál es el despeje de $h$?", r"$h=\dfrac{V}{\pi r^2}$", (r"$h=V-\pi r^2$", "resta"), (r"$h=\dfrac{\pi r^2}{V}$", "invierte"), (r"$h=\dfrac{V}{2\pi r}$", "confunde la fórmula")),
    V("02", "M", r"La ecuación $3(x-2)=3x-6$ tiene infinitas soluciones.", True, r"Ambos lados son idénticos."),
    V("03", "M", r"La solución de $\dfrac{x}{5}=-2$ es $x=-10$.", True, r"$x=-2\cdot5$."),
    V("05", "M", r"Si un número aumentado en su tercera parte es $24$, el número es $18$.", True, r"$x+\dfrac x3=24\Rightarrow\dfrac{4x}{3}=24\Rightarrow x=18$."),
    V("05", "A", r"Para que las edades de dos hermanos de $5$ y $9$ años estén en razón $2:3$ deben pasar $3$ años.", True, r"$\dfrac{8}{12}=\dfrac23$."),
    T("02", "M", "Relaciona cada ecuación con su solución.", [(r"$3(x+1)=12$", "$3$"), (r"$-2(x-4)=6$", "$1$"), (r"$5(x-2)=2x+2$", "$4$"), (r"$2(3-x)=x$", "$2$")], ["$-1$"]),
    T("03", "A", "Relaciona cada ecuación con su solución.", [(r"$\dfrac{x}{2}+3=7$", "$8$"), (r"$\dfrac{x-1}{3}=2$", "$7$"), (r"$\dfrac{2x}{5}=4$", "$10$")], ["$5$"]),
    T("05", "M", "Relaciona cada problema con su ecuación.", [("tres números consecutivos suman $48$", "$3x+3=48$"), ("un número y su doble suman $48$", "$3x=48$"), ("el doble de un número menos $2$ es $48$", "$2x-2=48$")], ["$x+2=48$"]),
    T("04", "B", "Relaciona cada fórmula con el despeje de la letra indicada.", [(r"$A=b\cdot h$, despejar $b$", r"$b=\dfrac{A}{h}$"), (r"$P=4\ell$, despejar $\ell$", r"$\ell=\dfrac{P}{4}$"), (r"$y=x+k$, despejar $k$", r"$k=y-x$")], [r"$k=x-y$"]),
    T("01", "B", "Relaciona cada ecuación con su clasificación.", [(r"$2x+1=2x+1$", "infinitas soluciones"), (r"$2x+1=2x+3$", "sin solución"), (r"$2x+1=5$", "solución única")], ["dos soluciones"]),
    T("05", "A", "Relaciona cada problema con su respuesta.", [("número cuyo triple menos $7$ es $20$", "$9$"), ("número que sumado a su mitad da $27$", "$18$"), ("número cuyo cuádruple es $12$ más que su doble", "$6$")], ["$12$"]),
]
