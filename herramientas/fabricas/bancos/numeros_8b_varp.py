from aplicar import S, V, T

CARPETA = "contenido/numeros/8B/variacion_porcentual"

ITEMS = [
    S("01", "M", "R", r"¿Por qué número se multiplica una cantidad para aumentarla en un $6\%$?", r"$1{,}06$", (r"$0{,}06$", "da solo el aumento"), (r"$1{,}6$", "error de posición"), (r"$6$", "usa el porcentaje")),
    S("02", "M", "M", r"Una cuenta de la luz de $\$\,32.000$ sube un $12\%$. ¿Cuánto se paga ahora?", r"$\$\,35.840$", (r"$\$\,3.840$", "da solo el aumento"), (r"$\$\,32.012$", "suma $12$"), (r"$\$\,28.160$", "descuenta")),
    S("03", "M", "M", r"En una liquidación, una chaqueta de $\$\,45.000$ se rebaja un $35\%$. ¿Cuál es el precio final?", r"$\$\,29.250$", (r"$\$\,15.750$", "da el descuento"), (r"$\$\,44.965$", "resta $35$"), (r"$\$\,60.750$", "aumenta")),
    S("04", "M", "R", r"Una cantidad se multiplicó por $0{,}88$. ¿Qué variación tuvo?", r"disminuyó un $12\%$", (r"disminuyó un $88\%$", "confunde factor con descuento"), (r"aumentó un $88\%$", "confunde"), (r"aumentó un $12\%$", "error de signo")),
    S("05", "M", "M", r"Un equipo pasó de $40$ a $46$ goles de una temporada a otra. ¿Cuál fue la variación porcentual?", r"$+15\%$", (r"$+6\%$", "usa la diferencia como porcentaje"), (r"$+13\%$", "divide por $46$"), (r"$+115\%$", "da el factor")),
    S("06", "M", "M", r"Tras una rebaja del $40\%$, un juego cuesta $\$\,18.000$. ¿Cuánto costaba antes?", r"$\$\,30.000$", (r"$\$\,25.200$", r"suma el $40\%$ del precio rebajado"), (r"$\$\,45.000$", "divide por $0{,}4$"), (r"$\$\,10.800$", r"calcula el $60\%$")),
    S("07", "M", "M", r"Una boleta indica un neto de $\$\,8.400$. ¿Cuál es el total con IVA ($19\%$)?", r"$\$\,9.996$", (r"$\$\,1.596$", "da solo el IVA"), (r"$\$\,6.804$", "resta el IVA"), (r"$\$\,8.419$", "suma $19$")),
    S("08", "M", "R", r"Un precio baja un $10\%$ y luego otro $10\%$. ¿Cuál es el descuento total?", r"$19\%$", (r"$20\%$", "suma los descuentos"), (r"$1\%$", "multiplica porcentajes"), (r"$10\%$", "considera uno")),
    S("09", "M", "M", r"¿Cuál es el monto final de $\$\,300.000$ al $6\%$ anual de interés simple durante $4$ años?", r"$\$\,372.000$", (r"$\$\,72.000$", "da solo el interés"), (r"$\$\,318.000$", "considera un año"), (r"$\$\,378.743$", "usa interés compuesto")),
    S("10", "A", "M", r"Se depositan $\$\,500.000$ al $4\%$ anual y los intereses se reinvierten. ¿Cuánto hay después de $2$ años?", r"$\$\,540.800$", (r"$\$\,540.000$", "usa interés simple"), (r"$\$\,520.000$", "considera un año"), (r"$\$\,40.800$", "da solo los intereses")),
    S("11", "A", "A", r"Las ventas de una tienda fueron $200$, $240$ y $288$ en tres meses seguidos. ¿Qué se puede afirmar?", r"crecieron un $20\%$ cada mes", (r"crecieron $40$ unidades cada mes", "supone crecimiento lineal"), (r"crecieron un $44\%$ cada mes", "usa la variación total"), (r"crecieron menos el segundo mes", "compara mal")),
    S("12", "A", "M", r"Un sueldo de $\$\,800.000$ sube un $5\%$, pero los precios suben un $8\%$. ¿Qué ocurre con el poder de compra?", r"disminuye, porque los precios suben más que el sueldo", (r"aumenta un $5\%$", "ignora los precios"), (r"no cambia", "no compara"), (r"aumenta un $3\%$", "resta al revés")),
    V("03", "M", r"Rebajar un $25\%$ equivale a multiplicar por $0{,}75$.", True, r"$1-0{,}25=0{,}75$."),
    V("05", "M", r"Si un valor se duplica, su variación porcentual es $+100\%$.", True, r"Aumenta en una vez su valor inicial."),
    V("07", "A", r"El IVA de un producto de $\$\,11.900$ (con IVA incluido) es $\$\,2.261$.", False, r"El neto es $\$\,10.000$, así que el IVA es $\$\,1.900$."),
    V("09", "M", r"En interés simple, el interés se calcula siempre sobre el capital inicial.", True, r"No se suman los intereses al capital."),
    T("04", "M", "Une cada factor con la variación que representa.", [(r"$1{,}15$", r"aumento de $15\%$"), (r"$0{,}85$", r"disminución de $15\%$"), (r"$2$", r"aumento de $100\%$"), (r"$0{,}5$", r"disminución de $50\%$")], [r"aumento de $50\%$"]),
    T("02", "B", "Une cada aumento sobre $\\$\\,10.000$ con el precio final.".replace("\\\\","\\"), [(r"$5\%$", r"$\$\,10.500$"), (r"$20\%$", r"$\$\,12.000$"), (r"$50\%$", r"$\$\,15.000$")], [r"$\$\,10.050$"]),
    T("07", "M", "Une cada precio neto con su precio con IVA ($19\\%$).".replace("\\\\","\\"), [(r"$\$\,1.000$", r"$\$\,1.190$"), (r"$\$\,5.000$", r"$\$\,5.950$"), (r"$\$\,20.000$", r"$\$\,23.800$")], [r"$\$\,5.190$"]),
    T("09", "A", "Une cada depósito a interés simple con el interés ganado.", [(r"$\$\,100.000$ al $5\%$ por $2$ años", r"$\$\,10.000$"), (r"$\$\,200.000$ al $3\%$ por $5$ años", r"$\$\,30.000$"), (r"$\$\,50.000$ al $10\%$ por $1$ año", r"$\$\,5.000$")], [r"$\$\,15.000$"]),
    T("05", "M", "Une cada cambio con su variación porcentual.", [("de $50$ a $60$", r"$+20\%$"), ("de $80$ a $60$", r"$-25\%$"), ("de $40$ a $100$", r"$+150\%$")], [r"$-20\%$"]),
    T("12", "M", "Une cada situación con la operación que la resuelve.", [("precio antes de un aumento conocido", "dividir por el factor"), ("precio después de un descuento", "multiplicar por el factor"), ("porcentaje de cambio entre dos valores", "dividir la diferencia por el valor inicial")], ["sumar los porcentajes"]),
]
