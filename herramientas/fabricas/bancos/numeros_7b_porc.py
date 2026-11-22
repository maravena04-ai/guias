from aplicar import S, V, T

CARPETA = "contenido/numeros/7B/porcentajes"

ITEMS = [
    S("01", "B", "R", r"En una cuadrícula de $100$ cuadrados, $42$ son azules y $18$ rojos. ¿Qué porcentaje no está pintado?", r"$40\%$", (r"$60\%$", "da lo pintado"), (r"$58\%$", "resta solo los azules"), (r"$82\%$", "resta solo los rojos")),
    S("03", "B", "R", r"El $75\%$ de $120$ es:", r"$90$", (r"$30$", r"calcula el $25\%$"), (r"$75$", "copia"), (r"$160$", "divide por $0{,}75$")),
    S("04", "M", "P", r"Para calcular mentalmente el $15\%$ de una cantidad, se puede:", r"calcular el $10\%$ y sumarle la mitad de ese valor", (r"dividir por $15$", "confunde"), (r"calcular el $10\%$ y sumarle $5$", "suma un número fijo"), (r"multiplicar por $15$", "olvida dividir por $100$")),
    S("05", "M", "M", r"En una elección votaron $2.400$ personas y el candidato A obtuvo el $45\%$. ¿Cuántos votos obtuvo?", r"$1.080$", (r"$1.320$", "da el complemento"), (r"$108$", "error de posición"), (r"$533$", "divide por $4{,}5$")),
    S("06", "M", "R", r"Si $3$ de cada $8$ estudiantes prefieren el cine, ¿qué porcentaje es?", r"$37{,}5\%$", (r"$38\%$", "redondea"), (r"$3{,}8\%$", "error de posición"), (r"$62{,}5\%$", "da el complemento")),
    S("07", "M", "M", r"Un jugador encestó $27$ de $45$ lanzamientos. ¿Qué porcentaje de efectividad tuvo?", r"$60\%$", (r"$40\%$", "da los fallos"), (r"$27\%$", "usa los aciertos"), (r"$166\%$", "divide al revés")),
    S("08", "M", "M", r"Un celular se vende en $\$\,180.000$, que es el $80\%$ de su precio original. ¿Cuál era el precio original?", r"$\$\,225.000$", (r"$\$\,144.000$", r"calcula el $80\%$"), (r"$\$\,216.000$", r"suma el $20\%$ de lo pagado"), (r"$\$\,200.000$", "redondea")),
    S("09", "M", "R", r"El $0{,}2\%$ de $15.000$ es:", r"$30$", (r"$300$", r"usa $2\%$"), (r"$3.000$", r"usa $20\%$"), (r"$3$", r"usa $0{,}02\%$")),
    S("10", "A", "M", r"En la tienda A una mochila de $\$\,24.000$ tiene $25\%$ de descuento; en la B, otra de $\$\,21.000$ tiene $10\%$. ¿Dónde se paga menos?", r"en A, se pagan $\$\,18.000$", (r"en B, se pagan $\$\,18.900$", "elige mal tras calcular"), (r"en B, porque el precio es menor", "no aplica descuentos"), (r"en A, se pagan $\$\,6.000$", "da el descuento")),
    S("11", "M", "R", r"En un gráfico circular, un sector de $72^\circ$ representa:", r"$20\%$", (r"$72\%$", "copia el ángulo"), (r"$25\%$", r"confunde con $90^\circ$"), (r"$7{,}2\%$", "divide por $10$")),
    S("12", "M", "M", r"Un pasaje de $\$\,40.000$ sube un $15\%$. ¿Cuál es el nuevo precio?", r"$\$\,46.000$", (r"$\$\,6.000$", "da el aumento"), (r"$\$\,34.000$", "resta"), (r"$\$\,40.015$", "suma $15$")),
    S("13", "A", "M", r"En un colegio de $800$ estudiantes, el $60\%$ son de básica y, de ellos, el $25\%$ está en 7° básico. ¿Cuántos estudiantes de 7° hay?", r"$120$", (r"$200$", r"calcula el $25\%$ del total"), (r"$480$", "da los de básica"), (r"$680$", "suma porcentajes")),
    V("01", "B", r"El $100\%$ representa el total.", True, r"Es la cantidad completa."),
    V("04", "M", r"El $5\%$ de una cantidad es la mitad de su $10\%$.", True, r"$5\%=\dfrac{10\%}{2}$."),
    V("09", "M", r"El $200\%$ de un número es su doble.", True, r"$200\%=2$."),
    V("12", "A", r"Si un precio sube un $10\%$ y luego baja un $10\%$, vuelve al valor inicial.", False, r"Queda en el $99\%$: $1{,}1\cdot0{,}9=0{,}99$."),
    T("04", "B", "Une cada porcentaje con una forma rápida de calcularlo.", [(r"$50\%$", "dividir por $2$"), (r"$25\%$", "dividir por $4$"), (r"$10\%$", "dividir por $10$"), (r"$20\%$", "dividir por $5$")], ["dividir por $20$"]),
    T("07", "M", "Une cada situación con su porcentaje.", [("$6$ de $24$", r"$25\%$"), ("$18$ de $30$", r"$60\%$"), ("$7$ de $35$", r"$20\%$")], [r"$35\%$"]),
    T("08", "M", "Une cada dato con el total.", [(r"$10\%$ es $7$", "$70$"), (r"$25\%$ es $30$", "$120$"), (r"$40\%$ es $60$", "$150$")], ["$240$"]),
    T("11", "M", "Une cada porcentaje con el ángulo del sector circular.", [(r"$10\%$", r"$36^\circ$"), (r"$50\%$", r"$180^\circ$"), (r"$75\%$", r"$270^\circ$"), (r"$5\%$", r"$18^\circ$")], [r"$75^\circ$"]),
    T("12", "M", "Precio $\\$\\,20.000$. Une cada cambio con el precio final.".replace("\\\\","\\"), [(r"sube $10\%$", r"$\$\,22.000$"), (r"baja $10\%$", r"$\$\,18.000$"), (r"baja $25\%$", r"$\$\,15.000$")], [r"$\$\,19.000$"]),
    T("09", "A", "Une cada cálculo con su resultado.", [(r"$150\%$ de $60$", "$90$"), (r"$0{,}5\%$ de $600$", "$3$"), (r"$300\%$ de $5$", "$15$")], ["$30$"]),
]
