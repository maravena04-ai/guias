from aplicar import S, V, T

CARPETA = "contenido/numeros/2M/logaritmos"

ITEMS = [
    S("05", "M", "M", r"Si $\log 3\approx0{,}477$, ¿cuánto vale aproximadamente $\log 300$?", r"$2{,}477$", (r"$47{,}7$", "multiplica por $100$"), (r"$1{,}431$", "multiplica por $3$"), (r"$4{,}77$", "multiplica por $10$")),
    S("06", "M", "R", r"¿Cuál es el valor de $\log_3 6+\log_3 4{,}5$?", r"$3$", (r"$\log_3 10{,}5$", "suma los argumentos"), (r"$2$", "calcula mal"), (r"$27$", "da el argumento")),
    S("08", "M", "R", r"Si $\log_2 x=3$, ¿cuánto vale $\log_2 x^4$?", r"$12$", (r"$81$", "eleva el logaritmo"), (r"$7$", "suma"), (r"$4{.}096$", "calcula $x^4$")),
    S("10", "M", "R", r"Con calculadora, ¿cuál expresión permite calcular $\log_5 20$?", r"$\dfrac{\log 20}{\log 5}$", (r"$\dfrac{\log 5}{\log 20}$", "invierte"), (r"$\log 20-\log 5$", "confunde con cociente"), (r"$\log 4$", "simplifica mal")),
    S("11", "A", "R", r"¿Cuál es la solución de $\log_2(x+3)=4$?", r"$x=13$", (r"$x=5$", "resta $3$ de $8$"), (r"$x=1$", "resta $3$ de $4$"), (r"$x=16$", "olvida restar")),
    S("12", "A", "M", r"Una población de bacterias se duplica cada hora. ¿Cuántas horas tarda en multiplicarse por $1.000$? (usa $\log2\approx0{,}3$)", r"$10$ horas", (r"$500$ horas", "divide por $2$"), (r"$3$ horas", r"usa $\log1.000$"), (r"$0{,}9$ horas", "multiplica logaritmos")),
    S("12", "M", "M", r"La intensidad sonora en decibeles es $10\log\dfrac{I}{I_0}$. Si $I=10^6\,I_0$, ¿cuántos decibeles son?", r"$60$ dB", (r"$6$ dB", "olvida multiplicar por $10$"), (r"$10^6$ dB", "no aplica el logaritmo"), (r"$16$ dB", "suma")),
    V("02", "B", r"$\log_4 16=2$.", True, r"$4^2=16$."),
    V("05", "B", r"$\log 1.000=3$.", True, r"$10^3=1.000$."),
    V("09", "M", r"$\log 8=3\log 2$.", True, r"$8=2^3$."),
    V("12", "A", r"Un sonido de $80$ dB tiene el doble de intensidad que uno de $40$ dB.", False, r"Tiene $10^4$ veces más intensidad."),
    T("05", "M", "Une cada número con su logaritmo decimal.", [("$100$", "$2$"), ("$0{,}1$", "$-1$"), ("$1$", "$0$"), (r"$\sqrt{10}$", r"$\dfrac12$")], ["$10$"]),
    T("07", "M", "Une cada expresión con su valor.", [(r"$\log_2 24-\log_2 3$", "$3$"), (r"$\log 500-\log 5$", "$2$"), (r"$\log_3 162-\log_3 2$", "$4$")], ["$1$"]),
    T("08", "A", "Une cada expresión con su valor.", [(r"$\log_3 9^4$", "$8$"), (r"$\log_2\sqrt{32}$", r"$\dfrac52$"), (r"$\log 0{,}01^3$", "$-6$")], ["$12$"]),
    T("11", "M", "Une cada ecuación con su solución.", [(r"$2^x=128$", "$7$"), (r"$10^x=0{,}001$", "$-3$"), (r"$\log_3 x=2$", "$9$")], ["$6$"]),
    T("10", "A", "Une cada logaritmo con su valor.", [(r"$\log_4 2$", r"$\dfrac12$"), (r"$\log_{27} 9$", r"$\dfrac23$"), (r"$\log_8 32$", r"$\dfrac53$")], [r"$\dfrac32$"]),
    T("12", "M", "Une cada situación con el logaritmo que la mide.", [("acidez de una solución", "pH"), ("intensidad de un sismo", "escala de Richter"), ("intensidad de un sonido", "decibeles")], ["grados Celsius"]),
]
