from aplicar import S, V, T

CARPETA = "contenido/numeros/8B/potencias"

ITEMS = [
    S("01", "B", "P", r"En la potencia $6^4$, ¿qué indica el $4$?", r"cuántas veces se multiplica el $6$ por sí mismo", (r"por cuánto se multiplica el $6$", r"confunde con $6\cdot4$"), (r"el resultado", "confunde"), (r"la base", "confunde términos")),
    S("01", "M", "R", r"¿Cuánto vale $2^6-6^2$?", r"$28$", (r"$0$", "cree que son iguales"), (r"$-28$", "invierte"), (r"$64$", "olvida restar")),
    S("02", "M", "M", r"Un jardín cuadrado tiene $15$ m de lado. ¿Cuántos m$^2$ de pasto se necesitan para cubrirlo?", r"$225$ m$^2$", (r"$30$ m$^2$", "multiplica por $2$"), (r"$60$ m$^2$", "calcula el perímetro"), (r"$3.375$ m$^2$", "eleva al cubo")),
    S("03", "M", "M", r"Un dado tiene $2$ cm de arista. ¿Cuántos dados caben en una caja cúbica de $10$ cm de arista?", r"$125$", (r"$5$", "divide aristas"), (r"$25$", "divide áreas"), (r"$500$", "divide $1.000$ por $2$")),
    S("04", "M", "A", r"¿Cuál es mayor: $3^5$ o $5^3$?", r"$3^5$, porque $243>125$", (r"$5^3$, porque la base es mayor", "compara solo bases"), (r"son iguales", "confunde"), (r"$5^3$, porque $125>81$", "calcula mal")),
    S("05", "M", "R", r"¿Cuál es el valor de $x$ si $2^x\cdot2^3=128$?", r"$4$", (r"$7$", "da el exponente total"), (r"$5$", "calcula mal"), (r"$16$", "divide $128$ por $8$")),
    S("06", "M", "R", r"¿Cuánto vale $2^5\cdot5^5$?", r"$100.000$", (r"$10^{10}$", "suma exponentes"), (r"$7^5$", "suma bases"), (r"$10.000$", "cuenta mal los ceros")),
    S("07", "M", "R", r"¿Cuál es el valor de $\dfrac{5^9}{5^7}$?", r"$25$", (r"$5^{16}$", "suma exponentes"), (r"$1$", "simplifica mal"), (r"$\dfrac97$", "divide exponentes")),
    S("08", "M", "R", r"¿Cuánto vale $\dfrac{36^2}{9^2}$?", r"$16$", (r"$4$", "no eleva"), (r"$27^2$", "resta bases"), (r"$8$", "duplica")),
    S("09", "A", "R", r"¿Cuánto vale $2^3\cdot3^2-4^2:2^3$?", r"$70$", (r"$7$", "opera de izquierda a derecha sin prioridad"), (r"$72$", "olvida restar"), (r"$56$", "resta antes de dividir")),
    S("10", "A", "M", r"Un archivo se comparte con $2$ personas; cada una lo reenvía a $2$ nuevas, y así sucesivamente. ¿Cuántas personas lo reciben en el sexto reenvío?", r"$64$", (r"$12$", r"multiplica $2\cdot6$"), (r"$32$", "cuenta un paso menos"), (r"$126$", "suma todos los pasos")),
    S("11", "M", "M", r"Un club tiene $3$ equipos, cada equipo $3$ grupos y cada grupo $3$ jugadores. ¿Cuántos jugadores hay?", r"$27$", (r"$9$", "multiplica dos niveles"), (r"$12$", "suma"), (r"$81$", "multiplica cuatro veces")),
    V("01", "M", r"$4^3=4\cdot3$.", False, r"$4^3=4\cdot4\cdot4=64$."),
    V("06", "A", r"$a^n\cdot b^n=(a\cdot b)^n$.", True, r"Es la multiplicación de potencias de igual exponente."),
    V("07", "B", r"$9^4:9^4=1$.", True, r"Todo número distinto de $0$ dividido por sí mismo da $1$."),
    V("10", "M", r"Si una población se triplica cada año, en $4$ años se multiplica por $81$.", True, r"$3^4=81$."),
    T("02", "B", "Une cada número con su cuadrado.", [("$11$", "$121$"), ("$13$", "$169$"), ("$15$", "$225$"), ("$20$", "$400$")], ["$144$"]),
    T("03", "B", "Une cada número con su cubo.", [("$2$", "$8$"), ("$3$", "$27$"), ("$5$", "$125$"), ("$10$", "$1.000$")], ["$9$"]),
    T("07", "M", "Une cada expresión con su forma reducida.", [(r"$3^7:3^2$", r"$3^5$"), (r"$7^5\cdot7$", r"$7^6$"), (r"$10^8:10^5$", r"$10^3$")], [r"$3^9$"]),
    T("08", "A", "Une cada expresión con su valor.", [(r"$\dfrac{6^3}{2^3}$", "$27$"), (r"$\dfrac{10^4}{5^4}$", "$16$"), (r"$4^3\cdot\left(\dfrac{1}{2}\right)^3$", "$8$")], ["$64$"]),
    T("10", "M", "Une cada situación con la potencia que la representa.", [("una bacteria que se duplica $8$ veces", r"$2^8$"), ("una hoja doblada $4$ veces (capas)", r"$2^4$"), ("$5$ niveles de $5$ ramas cada uno", r"$5^5$")], [r"$4^2$"]),
    T("04", "M", "Une cada par con su comparación.", [(r"$2^{10}$ y $10^3$", r"$2^{10}>10^3$"), (r"$4^2$ y $2^4$", r"$4^2=2^4$"), (r"$3^3$ y $5^2$", r"$3^3>5^2$")], [r"$3^3<5^2$"]),
]
