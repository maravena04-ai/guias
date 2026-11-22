from aplicar import S, V, T

CARPETA = "contenido/numeros/1M/potencias"

ITEMS = [
    S("03", "M", "M", r"Un terreno cuadrado mide $0{,}8$ km de lado. ¿Cuál es su área?", r"$0{,}64$ km$^2$", (r"$1{,}6$ km$^2$", "multiplica por $2$"), (r"$6{,}4$ km$^2$", "error de posición"), (r"$0{,}064$ km$^2$", "error de posición")),
    S("05", "M", "A", r"¿Cuál de estas expresiones es igual a $\dfrac{1}{1.000}$?", r"$10^{-3}$", (r"$-10^3$", "confunde exponente negativo con número negativo"), (r"$10^{-4}$", "cuenta mal los ceros"), (r"$-1.000$", "confunde")),
    S("08", "M", "R", r"¿Cuál es el valor de $\left(2^{-2}\right)^{-2}$?", r"$16$", (r"$\dfrac{1}{16}$", "un solo signo negativo"), (r"$2^{-4}$", "suma los exponentes"), (r"$1$", "cancela los exponentes")),
    S("10", "M", "M", r"El diámetro de un glóbulo rojo es $0{,}000007$ m. ¿Cómo se escribe en notación científica?", r"$7\cdot10^{-6}$ m", (r"$7\cdot10^{-7}$ m", "cuenta mal los ceros"), (r"$7\cdot10^{6}$ m", "pierde el signo"), (r"$0{,}7\cdot10^{-5}$ m", "no es notación científica")),
    S("11", "A", "M", r"La luz recorre $3\cdot10^5$ km por segundo. ¿Cuántos km recorre en $5\cdot10^2$ segundos?", r"$1{,}5\cdot10^8$ km", (r"$15\cdot10^{10}$ km", "suma mal los exponentes"), (r"$8\cdot10^7$ km", "suma los coeficientes"), (r"$1{,}5\cdot10^{10}$ km", "multiplica los exponentes")),
    S("12", "A", "M", r"Un medicamento pierde un tercio de su concentración cada hora, es decir, queda $\dfrac23$ de lo que había. Si parte con $81$ mg, ¿cuánto queda tras $4$ horas?", r"$16$ mg", (r"$27$ mg", "considera la pérdida de un tercio como dividir por $3$"), (r"$54$ mg", "considera una hora"), (r"$0$ mg", "resta $4$ tercios")),
    S("13", "M", "M", r"Un archivo pesa $2^{10}$ KB. ¿Cuántos archivos iguales caben en $2^{20}$ KB?", r"$2^{10}$", (r"$2^2$", "divide los exponentes"), (r"$2^{30}$", "suma exponentes"), (r"$10$", "resta y no eleva")),
    S("13", "A", "M", r"Una hoja de $0{,}1$ mm de grosor se dobla por la mitad $10$ veces. ¿Qué grosor alcanza aproximadamente?", r"$\approx10$ cm", (r"$1$ mm", "multiplica por $10$"), (r"$2$ mm", "multiplica por $20$"), (r"$\approx1$ m", "error de conversión")),
    V("02", "A", r"$\left(-\dfrac{1}{2}\right)^{4}=\dfrac{1}{16}$.", True, r"Exponente par: el resultado es positivo."),
    V("10", "M", r"$25\cdot10^3$ está escrito en notación científica.", False, r"El coeficiente debe estar entre $1$ y $10$: $2{,}5\cdot10^4$."),
    V("12", "M", r"Una cantidad que se multiplica por $1{,}5$ cada año crece en forma exponencial.", True, r"Se multiplica por un mismo factor en cada período."),
    V("13", "M", r"Si una población se triplica cada año, después de $3$ años es $27$ veces la inicial.", True, r"$3^3=27$."),
    T("03", "M", "Une cada potencia decimal con su valor.", [(r"$0{,}5^2$", r"$0{,}25$"), (r"$0{,}1^3$", r"$0{,}001$"), (r"$1{,}2^2$", r"$1{,}44$"), (r"$0{,}3^3$", r"$0{,}027$")], [r"$0{,}09$"]),
    T("06", "M", "Une cada expresión con su forma reducida.", [(r"$a^5\cdot a^{-3}$", r"$a^2$"), (r"$a^{-2}\cdot a^{-4}$", r"$a^{-6}$"), (r"$a^{-1}\cdot a$", r"$a^0=1$")], [r"$a^{-8}$"]),
    T("11", "A", "Une cada operación con su resultado en notación científica.", [(r"$(2\cdot10^3)\cdot(4\cdot10^2)$", r"$8\cdot10^5$"), (r"$(6\cdot10^8):(2\cdot10^3)$", r"$3\cdot10^5$"), (r"$(5\cdot10^{-2})\cdot(3\cdot10^{4})$", r"$1{,}5\cdot10^3$")], [r"$15\cdot10^2$"]),
    T("12", "M", "Une cada situación con la expresión que la modela tras $n$ períodos.", [("$100$ que se duplica", r"$100\cdot2^n$"), ("$100$ que se reduce a la mitad", r"$100\cdot2^{-n}$"), ("$100$ que se triplica", r"$100\cdot3^n$")], [r"$100\cdot n^2$"]),
    T("04", "B", "Une cada expresión con su valor.", [(r"$5^0$", "$1$"), (r"$-5^0$", "$-1$"), (r"$0^5$", "$0$")], ["$5$"]),
    T("07", "M", "Une cada división con su forma reducida.", [(r"$3^4:3^{-2}$", r"$3^6$"), (r"$3^{-4}:3^{2}$", r"$3^{-6}$"), (r"$3^{-1}:3^{-1}$", r"$3^0$")], [r"$3^{-2}$"]),
]
