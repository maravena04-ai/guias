from aplicar import S, V, T

CARPETA = "contenido/numeros/4M/financiera"

ITEMS = [
    S("02", "M", "M", r"Un préstamo de $\$\,800.000$ cobra $1{,}5\%$ mensual de interés simple. ¿Cuánto interés se paga en $6$ meses?", r"$\$\,72.000$", (r"$\$\,12.000$", "considera un mes"), (r"$\$\,872.000$", "da el monto total"), (r"$\$\,7.200$", "error de posición")),
    S("03", "M", "M", r"Un depósito de $\$\,2.000.000$ al $3\%$ anual compuesto, ¿cuánto vale en $3$ años? (aproximado)", r"$\$\,2.185.454$", (r"$\$\,2.180.000$", "usa interés simple"), (r"$\$\,2.060.000$", "considera un año"), (r"$\$\,185.454$", "da solo el interés")),
    S("05", "A", "R", r"Un capital de $\$\,1.000.000$ al $8\%$ anual capitalizable semestralmente durante $1$ año, ¿en cuánto se convierte?", r"$\$\,1.081.600$", (r"$\$\,1.080.000$", "capitaliza una vez"), (r"$\$\,1.166.400$", r"usa $8\%$ por semestre"), (r"$\$\,1.040.000$", "considera un semestre")),
    S("08", "M", "M", r"Se recibirán $\$\,2.420.000$ en $2$ años. Con una tasa del $10\%$ anual compuesto, ¿cuál es su valor presente?", r"$\$\,2.000.000$", (r"$\$\,2.200.000$", "descuenta un año"), (r"$\$\,1.936.000$", "descuenta con interés simple sobre el monto"), (r"$\$\,2.928.200$", "capitaliza en vez de descontar")),
    S("12", "M", "M", r"Un producto costaba $\$\,50.000$ y la inflación acumulada fue de $8\%$. ¿Cuánto cuesta ahora si sigue la inflación?", r"$\$\,54.000$", (r"$\$\,46.000$", "descuenta"), (r"$\$\,4.000$", "da solo el aumento"), (r"$\$\,50.008$", "suma $8$")),
    S("13", "A", "M", r"Un arriendo de $18$ UF se paga cuando la UF vale $\$\,38.500$. Un mes después la UF vale $\$\,38.700$. ¿Cuánto aumentó el arriendo en pesos?", r"$\$\,3.600$", (r"$\$\,200$", "no multiplica por $18$"), (r"$\$\,696.600$", "da el nuevo arriendo"), (r"$\$\,693.000$", "da el arriendo anterior")),
    S("14", "A", "M", r"Ana tiene $\$\,1.000.000$: puede ganar $5\%$ anual simple por $4$ años o $4{,}5\%$ anual compuesto por $4$ años. ¿Cuál conviene?", r"el simple, con $\$\,1.200.000$ frente a $\approx\$\,1.192.519$", (r"el compuesto, porque siempre gana más", "generaliza"), (r"son iguales", "no calcula"), (r"el compuesto, con $\$\,1.250.000$", "calcula mal")),
    V("02", "M", r"En interés simple, el interés de cada período es el mismo.", True, r"Se calcula siempre sobre el capital inicial."),
    V("04", "A", r"Para un solo período, el interés simple y el compuesto dan el mismo resultado.", True, r"En el primer período ambos se calculan sobre el capital inicial."),
    V("08", "B", r"El valor presente de un monto futuro se obtiene dividiendo por el factor de capitalización.", True, r"$C=\dfrac{M}{(1+r)^n}$."),
    V("12", "A", r"Si un sueldo sube $5\%$ y la inflación es $5\%$, el poder de compra se mantiene.", True, r"El sueldo real no cambia."),
    T("02", "M", "Une cada caso de interés simple con el interés ganado.", [(r"$\$\,100.000$ al $6\%$ anual, $2$ años", r"$\$\,12.000$"), (r"$\$\,500.000$ al $1\%$ mensual, $10$ meses", r"$\$\,50.000$"), (r"$\$\,200.000$ al $4\%$ anual, $3$ años", r"$\$\,24.000$")], [r"$\$\,6.000$"]),
    T("07", "A", "Une cada tasa anual compuesta con el tiempo aproximado para duplicar un capital (regla del $72$).", [(r"$6\%$", "$12$ años"), (r"$9\%$", "$8$ años"), (r"$12\%$", "$6$ años"), (r"$4\%$", "$18$ años")], ["$10$ años"]),
    T("08", "M", r"Une cada monto futuro (al $10\%$ anual compuesto) con su valor presente.", [(r"$\$\,110.000$ en $1$ año", r"$\$\,100.000$"), (r"$\$\,242.000$ en $2$ años", r"$\$\,200.000$"), (r"$\$\,665.500$ en $3$ años", r"$\$\,500.000$")], [r"$\$\,220.000$"]),
    T("10", "M", "Une cada crédito con su costo total.", [(r"$12$ cuotas de $\$\,30.000$", r"$\$\,360.000$"), (r"$24$ cuotas de $\$\,20.000$", r"$\$\,480.000$"), (r"$6$ cuotas de $\$\,55.000$", r"$\$\,330.000$")], [r"$\$\,240.000$"]),
    T("12", "B", "Une cada índice o unidad con su descripción.", [("IPC", "mide la variación de precios de una canasta"), ("UF", "unidad que se reajusta según la inflación"), ("CAE", "costo anual equivalente de un crédito")], ["tasa de desempleo"]),
    T("03", "A", "Une cada depósito (interés compuesto) con su monto final.", [(r"$\$\,100.000$ al $10\%$ anual, $2$ años", r"$\$\,121.000$"), (r"$\$\,100.000$ al $5\%$ anual, $2$ años", r"$\$\,110.250$"), (r"$\$\,100.000$ al $20\%$ anual, $2$ años", r"$\$\,144.000$")], [r"$\$\,140.000$"]),
]
