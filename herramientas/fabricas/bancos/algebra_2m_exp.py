from aplicar import S, V, T

CARPETA = "contenido/algebra/2M/cambio_porcentual"

ITEMS = [
    V("01", "B", r"Aumentar una cantidad en un $15\%$ equivale a multiplicarla por $1{,}15$.", True, r"$100\%+15\%=115\%$."),
    V("02", "M", r"Subir un precio un $10\%$ y luego bajarlo un $10\%$ lo deja igual.", False, r"$1{,}1\cdot0{,}9=0{,}99$: baja un $1\%$."),
    V("04", "M", r"Con interés compuesto del $5\%$ anual, en $2$ años el capital crece un $10{,}25\%$.", True, r"$1{,}05^2=1{,}1025$."),
    V("05", "B", r"Una población que disminuye un $20\%$ anual se multiplica por $0{,}8$ cada año.", True, r"$100\%-20\%=80\%$."),
    V("03", "M", r"Si $P_{n+1}=1{,}03\,P_n$, la cantidad crece un $3\%$ en cada período.", True, r"El factor es $1{,}03$."),
    T("01", "B", "Relaciona cada cambio con su factor.", [(r"aumento del $25\%$", "$1{,}25$"), (r"disminución del $25\%$", "$0{,}75$"), (r"aumento del $2{,}5\%$", "$1{,}025$")], ["$0{,}25$"]),
    T("02", "M", "Relaciona cada cambio repetido con su efecto total.", [(r"dos aumentos del $10\%$", r"aumento del $21\%$"), (r"dos disminuciones del $10\%$", r"disminución del $19\%$"), (r"aumento del $20\%$ y luego disminución del $20\%$", r"disminución del $4\%$")], [r"aumento del $20\%$"]),
    T("04", "A", "Relaciona cada inversión a interés compuesto por $2$ años con su monto final.", [(r"$\$\,100.000$ al $10\%$", r"$\$\,121.000$"), (r"$\$\,200.000$ al $5\%$", r"$\$\,220.500$"), (r"$\$\,50.000$ al $20\%$", r"$\$\,72.000$")], [r"$\$\,120.000$"]),
    T("05", "M", "Relaciona cada modelo con su interpretación.", [(r"$C\cdot0{,}9^n$", r"decrece un $10\%$ por período"), (r"$C\cdot1{,}1^n$", r"crece un $10\%$ por período"), (r"$C\cdot2^n$", "se duplica en cada período")], [r"decrece un $90\%$ por período"]),
    T("03", "M", "Relaciona cada regla recursiva con su interpretación.", [(r"$P_{n+1}=1{,}05\,P_n$", r"crece un $5\%$ por período"), (r"$P_{n+1}=0{,}95\,P_n$", r"decrece un $5\%$ por período"), (r"$P_{n+1}=P_n+5$", "aumenta $5$ unidades por período")], [r"crece un $50\%$ por período"]),
    T("06", "A", "Relaciona cada situación con su resultado.", [(r"Un auto de $\$\,10.000.000$ se deprecia un $10\%$ anual; valor tras $2$ años", r"$\$\,8.100.000$"), (r"$1.000$ bacterias se duplican cada hora; cantidad tras $3$ h", "$8.000$"), (r"Un sueldo de $\$\,800.000$ sube un $5\%$ dos veces seguidas", r"$\$\,882.000$")], [r"$\$\,8.000.000$"]),
]
