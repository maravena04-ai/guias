from aplicar import S, V, T

CARPETA = "contenido/numeros/7B/divisibilidad"

ITEMS = [
    S("02", "B", "A", r"La suma de dos números impares siempre es:", r"par", (r"impar", "generaliza mal"), (r"primo", "confunde"), (r"múltiplo de $3$", "confunde")),
    S("02", "M", "A", r"Si $n$ es un número natural, ¿cuál expresión es siempre impar?", r"$2n+1$", (r"$2n$", "es par"), (r"$n+1$", "depende de $n$"), (r"$3n$", "depende de $n$")),
    S("04", "M", "R", r"¿Cuál de estos números es divisible por $8$?", r"$3.120$", (r"$3.140$", "mira solo las dos últimas cifras"), (r"$3.004$", "confunde con el criterio del $4$"), (r"$3.180$", "confunde")),
    S("04", "M", "R", r"¿Qué cifra completa $52\square$ para que sea divisible por $6$?", r"$8$", (r"$5$", "solo cumple el $3$ y no el $2$"), (r"$4$", "solo cumple el $2$"), (r"$6$", "solo cumple el $2$")),
    S("06", "B", "P", r"En la criba de Eratóstenes, ¿qué números se tachan después de dejar el $2$?", r"los múltiplos de $2$ mayores que $2$", (r"todos los números pares e impares", "confunde"), (r"los divisores de $2$", "confunde"), (r"los números terminados en $2$", "confunde")),
    S("07", "M", "R", r"¿Cuáles son los divisores comunes de $12$ y $20$?", r"$1$, $2$ y $4$", (r"$1$, $2$, $3$ y $4$", "incluye el $3$"), (r"$4$ y $60$", "mezcla MCD y m.c.m."), (r"$2$ y $4$", "olvida el $1$")),
    S("09", "M", "R", r"Con $90=2\cdot3^2\cdot5$ y $84=2^2\cdot3\cdot7$, ¿cuál es el MCD?", r"$6$", (r"$36$", "toma los exponentes mayores"), (r"$1.260$", "da el m.c.m."), (r"$2$", "olvida el $3$")),
    S("10", "M", "A", r"¿Cuál de estos pares de números son primos entre sí?", r"$9$ y $16$", (r"$12$ y $18$", "comparten $6$"), (r"$15$ y $25$", "comparten $5$"), (r"$14$ y $21$", "comparten $7$")),
    S("11", "M", "M", r"Se quieren envasar $60$ duraznos y $84$ manzanas en cajas con la misma cantidad de fruta y sin mezclar, lo más grandes posible. ¿Qué se calcula?", r"el MCD de $60$ y $84$, que es $12$", (r"el m.c.m. de $60$ y $84$, que es $420$", "confunde"), (r"la suma $60+84$", "no usa divisibilidad"), (r"el MCD, que es $6$", "calcula mal")),
    S("11", "A", "M", r"Dos luces parpadean cada $8$ y cada $14$ segundos. Si parpadean juntas ahora, ¿cuándo vuelven a coincidir?", r"en $56$ segundos", (r"en $112$ segundos", "multiplica"), (r"en $2$ segundos", "usa el MCD"), (r"en $22$ segundos", "suma")),
    S("12", "M", "M", r"Un número de estudiantes entre $30$ y $50$ puede formarse en filas de $6$ y de $8$ sin que sobre nadie. ¿Cuántos estudiantes son?", r"$48$", (r"$24$", "fuera del rango"), (r"$42$", "solo múltiplo de $6$"), (r"$40$", "solo múltiplo de $8$")),
    S("12", "A", "M", r"Un terreno de $84$ m por $120$ m se divide en parcelas cuadradas iguales, lo más grandes posible. ¿Cuántas parcelas resultan?", r"$70$", (r"$12$", "da el lado"), (r"$10.080$", "da el área"), (r"$35$", "divide mal")),
    V("02", "B", r"El producto de dos números impares es impar.", True, r"$(2a+1)(2b+1)=2(\dots)+1$."),
    V("04", "M", r"Un número es divisible por $4$ si sus dos últimas cifras forman un múltiplo de $4$.", True, r"Es el criterio de divisibilidad por $4$."),
    V("09", "M", r"El MCD se obtiene con los factores comunes elevados al menor exponente.", True, r"Es la regla con descomposición prima."),
    V("10", "A", r"Dos números consecutivos son siempre primos entre sí.", True, r"Un divisor común dividiría su diferencia, que es $1$."),
    T("04", "M", "Une cada número con el mayor de estos divisores que tiene: $4$, $6$ u $8$.", [("$816$", "$8$"), ("$126$", "$6$"), ("$100$", "$4$")], ["ninguno"]),
    T("09", "A", "Une cada par con su m.c.m.", [("$6$ y $10$", "$30$"), ("$9$ y $12$", "$36$"), ("$8$ y $20$", "$40$"), ("$7$ y $5$", "$35$")], ["$60$"]),
    T("11", "B", "Une cada situación con la herramienta que la resuelve.", [("cuándo vuelven a coincidir dos buses", "m.c.m."), ("repartir en grupos iguales lo más grandes posible", "MCD"), ("saber si un número se reparte en partes iguales", "criterios de divisibilidad")], ["valor absoluto"]),
    T("10", "M", "Une cada par con su MCD.", [("$8$ y $15$", "$1$"), ("$18$ y $24$", "$6$"), ("$20$ y $30$", "$10$")], ["$3$"]),
    T("02", "B", "Une cada expresión con su paridad ($n$ natural).", [("$2n$", "siempre par"), ("$2n+1$", "siempre impar"), ("$n+1$", "depende de $n$")], ["siempre primo"]),
    T("06", "M", "Une cada intervalo con la cantidad de primos que contiene.", [("del $1$ al $10$", "$4$"), ("del $1$ al $20$", "$8$"), ("del $21$ al $30$", "$2$"), ("del $40$ al $50$", "$3$")], ["$5$"]),
]
