from base import Q
from math import gcd, lcm
T = "m.c.m. y M.C.D."
Q("¿Cuál es el M.C.D. de 84 y 126?", "42",
  [("14", "14 divide a ambos, pero no es el mayor: 42 también los divide."),
   ("21", "21 divide a ambos, pero 42 es mayor y también los divide."),
   ("252", "252 es el m.c.m., el menor múltiplo común. El M.C.D. es un divisor.")],
  "84 = 2² · 3 · 7 y 126 = 2 · 3² · 7. El M.C.D. toma los factores comunes con el menor exponente: 2 · 3 · 7 = 42.",
  v=[42, 14, 21, 252], calc=gcd(84, 126))
Q("¿Cuál es el m.c.m. de 12 y 18?", "36",
  [("216", "216 = 12 · 18 es múltiplo común, pero no el menor."),
   ("6", "6 es el M.C.D. El m.c.m. es un múltiplo, mayor o igual que ambos."),
   ("72", "72 es múltiplo común, pero 36 es menor.")],
  "Múltiplos de 18: 18, 36… El 36 ya es múltiplo de 12. Con factores: 2² · 3² = 36.", v=[36, 216, 6, 72], calc=lcm(12, 18))
Q("Dos buses salen juntos del terminal a las 8:00. Uno sale cada 12 minutos y el otro cada 15 minutos. ¿A qué hora vuelven a salir juntos por primera vez?", "9:00",
  [("8:27", "Sumaste 12 + 15. Hay que buscar el primer múltiplo común."),
   ("11:00", "Usaste 12 · 15 = 180 minutos, que es común, pero no el primero."),
   ("8:03", "3 es el M.C.D. Aquí se busca un múltiplo común, no un divisor.")],
  "Coinciden cada m.c.m.(12, 15) = 60 minutos, así que vuelven a salir juntos a las 9:00.",
  v=[60, 27, 180, 3], calc=lcm(12, 15))
Q("Se quieren cortar dos cintas de 48 cm y 72 cm en trozos del mismo largo, lo más largos posible y sin que sobre nada. ¿Cuánto mide cada trozo?", "24 cm",
  [("12 cm", "12 cm sirve, pero no es el largo mayor posible."),
   ("144 cm", "144 es el m.c.m., más largo que las cintas. Se busca un divisor común."),
   ("6 cm", "6 cm sirve, pero hay trozos más largos que también caben exacto.")],
  "El largo debe dividir a 48 y a 72, y ser el mayor: M.C.D.(48, 72) = 24 cm.", v=[24, 12, 144, 6], calc=gcd(48, 72))
t = 60 // gcd(60, 84) + 84 // gcd(60, 84)
Q("Dos tablas de 60 cm y 84 cm se cortan en trozos iguales, del mayor largo posible y sin que sobre madera. ¿Cuántos trozos se obtienen en total?", "12",
  [("5", "5 son solo los trozos de la tabla de 60 cm. Falta sumar los de la de 84 cm."),
   ("7", "7 son solo los trozos de la tabla de 84 cm. Falta sumar los de la de 60 cm."),
   ("24", "Revisa: cada trozo mide M.C.D.(60, 84) = 12 cm, y la pregunta es cuántos trozos hay.")],
  "Cada trozo mide M.C.D.(60, 84) = 12 cm. Salen 60 : 12 = 5 y 84 : 12 = 7 trozos: 12 en total.", v=[12, 5, 7, 24], calc=t)
Q("El producto de dos números naturales es 432 y su M.C.D. es 6. ¿Cuál es su m.c.m.?", "72",
  [("2592", "Multiplicaste 432 · 6. La relación es M.C.D. · m.c.m. = producto, así que se divide."),
   ("426", "Restaste 432 − 6. La relación es multiplicativa."),
   ("36", "Revisa la división 432 : 6.")],
  "M.C.D. · m.c.m. = a · b, así que m.c.m. = 432 : 6 = 72. Por ejemplo, 18 y 24 cumplen esto.", v=[72, 2592, 426, 36], calc=432 // 6)
assert gcd(18, 24) == 6 and lcm(18, 24) == 72
x = min(k for k in range(2, 1000) if all(k % d == 1 for d in (4, 6, 10)))
Q("¿Cuál es el menor número mayor que 1 que, al dividirlo por 4, por 6 y por 10, deja siempre resto 1?", "61",
  [("60", "60 es divisible por 4, 6 y 10, así que deja resto 0. Falta sumar 1."),
   ("241", "241 = 4 · 6 · 10 + 1 cumple, pero no es el menor."),
   ("59", "59 deja resto 3 al dividir por 4. El resto debe ser 1.")],
  "Si le restamos 1, debe ser múltiplo común de 4, 6 y 10. El menor es m.c.m. = 60, así que el número es 61.",
  v=[61, 60, 241, 59], calc=x)
y = min(k for k in range(100, 1000) if k % lcm(6, 8, 9) == 0)
Q("¿Cuál es el menor número de tres cifras divisible por 6, por 8 y por 9?", "144",
  [("72", "72 es el m.c.m. y es divisible por los tres, pero tiene dos cifras."),
   ("432", "432 = 6 · 8 · 9 cumple, pero no es el menor de tres cifras."),
   ("216", "216 cumple, pero 144 es menor y también tiene tres cifras.")],
  "Los números divisibles por 6, 8 y 9 son los múltiplos de m.c.m. = 72: 72, 144… El primero de tres cifras es 144.",
  v=[144, 72, 432, 216], calc=y)
a, b = 2**2 * 3 * 5, 2 * 3**2 * 7
Q("Si a = 2² · 3 · 5 y b = 2 · 3² · 7, ¿cuál es el m.c.m. de a y b?", "2² · 3² · 5 · 7",
  [("2 · 3", "2 · 3 es el M.C.D.: factores comunes con el menor exponente."),
   ("2³ · 3³ · 5 · 7", "Eso es a · b. El m.c.m. usa cada primo una vez, con su mayor exponente."),
   ("2² · 3²", "Faltan el 5 y el 7: el m.c.m. incluye también los factores no comunes.")],
  "El m.c.m. toma todos los primos que aparecen, cada uno con su mayor exponente: 2² · 3² · 5 · 7 = 1260.",
  v=[2**2 * 3**2 * 5 * 7, 6, a * b, 36], calc=lcm(a, b))
Q("Si a = 2³ · 3 · 5² y b = 2 · 3² · 5, ¿cuál es el M.C.D. de a y b?", "2 · 3 · 5",
  [("2³ · 3² · 5²", "Eso es el m.c.m.: el M.C.D. usa el menor exponente de los factores comunes."),
   ("2 · 3", "El 5 también es factor común: aparece en a y en b."),
   ("2⁴ · 3³ · 5³", "Eso es a · b.")],
  "El M.C.D. toma los primos comunes con el menor exponente: 2 · 3 · 5 = 30.",
  v=[30, lcm(600, 90), 6, 600 * 90], calc=gcd(2**3 * 3 * 5**2, 2 * 3**2 * 5))
pares = [(p, 90 // p) for p in range(1, 91) if 90 % p == 0 and gcd(p, 90 // p) == 1]; assert all(lcm(*q) == 90 for q in pares)
Q("Dos números naturales tienen M.C.D. igual a 1 y su producto es 90. ¿Cuál es su m.c.m.?", "90",
  [("1", "1 es el M.C.D. El m.c.m. es un múltiplo de ambos."),
   ("45", "Revisa la relación M.C.D. · m.c.m. = producto: 1 · m.c.m. = 90."),
   ("180", "Como no tienen factores comunes, el m.c.m. es exactamente el producto.")],
  "M.C.D. · m.c.m. = producto, así que 1 · m.c.m. = 90. Por ejemplo, 9 y 10.", v=[90, 1, 45, 180], calc=90 // 1)
l = gcd(120, 84); n = (120 // l) * (84 // l)
Q("Un piso rectangular de 120 cm por 84 cm se cubre con baldosas cuadradas iguales, lo más grandes posible y sin cortar ninguna. ¿Cuántas baldosas se necesitan?", "70",
  [("12", "12 cm es el lado de cada baldosa, no la cantidad."),
   ("17", "Sumaste 10 + 7. Las baldosas forman 10 columnas y 7 filas: se multiplican."),
   ("10080", "10080 es el área del piso en cm². Falta dividir por el área de una baldosa (144 cm²).")],
  "El lado de la baldosa es M.C.D.(120, 84) = 12 cm. Caben 120 : 12 = 10 por 84 : 12 = 7, es decir, 70 baldosas.",
  v=[70, 12, 17, 10080], calc=n)
k = 300 // lcm(6, 10, 15)
Q("Tres luces se encienden juntas. Una parpadea cada 6 segundos, otra cada 10 y otra cada 15. ¿Cuántas veces vuelven a parpadear juntas durante los 5 minutos siguientes?", "10",
  [("30", "30 segundos es cada cuánto coinciden, no cuántas veces."),
   ("5", "Revisa: 5 minutos son 300 segundos, y 300 : 30 = 10."),
   ("1", "Coinciden cada m.c.m.(6, 10, 15) = 30 segundos, muchas veces en 5 minutos.")],
  "Coinciden cada m.c.m.(6, 10, 15) = 30 segundos. En 300 segundos eso ocurre 300 : 30 = 10 veces.", v=[10, 30, 5, 1], calc=k)
assert all(gcd(a, a*m) == a and lcm(a, a*m) == a*m for a in range(1, 15) for m in range(1, 8))
Q("Si a es divisor de b, ¿cuáles son el M.C.D. y el m.c.m. de a y b?", "M.C.D. = a y m.c.m. = b",
  [("M.C.D. = 1 y m.c.m. = a · b", "Eso ocurre cuando no tienen factores comunes, no cuando uno divide al otro."),
   ("M.C.D. = b y m.c.m. = a", "Al revés: el M.C.D. no puede ser mayor que a, y el m.c.m. no puede ser menor que b."),
   ("M.C.D. = a y m.c.m. = a · b", "a · b es múltiplo común, pero b ya es múltiplo de a y es menor.")],
  "a divide a sí mismo y a b, y ningún divisor de a es mayor que a. Además b es múltiplo de a. Ejemplo: 4 y 12 tienen M.C.D. 4 y m.c.m. 12.")
assert all(gcd(m, m + 1) == 1 for m in range(1, 200))
Q("Si n es un número natural, ¿cuál es el M.C.D. de n y n + 1?", "1",
  [("n", "n no divide a n + 1 (salvo n = 1)."),
   ("2", "n y n + 1 no son ambos pares: uno de ellos es impar."),
   ("Depende de n.", "No depende: siempre es 1. Prueba con 8 y 9, o con 14 y 15.")],
  "Un divisor común de n y n + 1 también divide a su diferencia, que es 1. Por eso el M.C.D. es 1.")
Q("¿Cuál es el m.c.m. de 8, 12 y 20?", "120",
  [("240", "240 es múltiplo común, pero no el menor."),
   ("4", "4 es el M.C.D. de los tres."),
   ("1920", "1920 = 8 · 12 · 20. Como comparten factores, el m.c.m. es menor.")],
  "8 = 2³, 12 = 2² · 3 y 20 = 2² · 5. m.c.m. = 2³ · 3 · 5 = 120.", v=[120, 240, 4, 1920], calc=lcm(8, 12, 20))
Q("Dos ciclistas parten juntos de la meta. Uno da una vuelta cada 6 minutos y el otro cada 8. Cuando vuelven a coincidir en la meta por primera vez, ¿cuántas vueltas ha dado el más rápido?", "4",
  [("3", "3 vueltas son las del ciclista lento (24 : 8)."),
   ("24", "24 minutos es cuándo coinciden, no cuántas vueltas."),
   ("2", "Revisa: coinciden a los 24 minutos y el rápido tarda 6 por vuelta.")],
  "Coinciden a los m.c.m.(6, 8) = 24 minutos. El más rápido da 24 : 6 = 4 vueltas.", v=[4, 3, 24, 2], calc=lcm(6, 8) // 6)
g = gcd(36, 48)
Q("Se reparten 36 manzanas y 48 peras en bolsas iguales (todas con lo mismo), usando la mayor cantidad posible de bolsas y sin que sobre fruta. ¿Cuántas frutas lleva cada bolsa?", "7",
  [("12", "12 es la cantidad de bolsas, no las frutas de cada una."),
   ("84", "84 es el total de frutas."),
   ("3", "3 son solo las manzanas de cada bolsa; faltan las 4 peras.")],
  "La cantidad de bolsas es M.C.D.(36, 48) = 12. Cada bolsa lleva 36 : 12 = 3 manzanas y 48 : 12 = 4 peras: 7 frutas.",
  v=[7, 12, 84, 3], calc=36 // g + 48 // g)
b = 8 * 96 // 32; assert gcd(32, b) == 8 and lcm(32, b) == 96
Q("Dos números tienen M.C.D. 8 y m.c.m. 96. Si uno de ellos es 32, ¿cuál es el otro?", "24",
  [("3", "Dividiste 96 : 32. La relación es 32 · b = 8 · 96."),
   ("64", "Con 64, el m.c.m. de 32 y 64 sería 64, no 96."),
   ("768", "768 = 8 · 96 es el producto de los dos números, no el otro número.")],
  "M.C.D. · m.c.m. = 32 · b, así que 8 · 96 = 32 · b y b = 768 : 32 = 24.", v=[24, 3, 64, 768], calc=b)
assert lcm(8, 15) == 120 and lcm(6, 9) != 54 and lcm(4, 10) != 40 and lcm(12, 15) != 180
Q("¿En cuál de estos pares el m.c.m. es igual al producto de los dos números?", "8 y 15",
  [("6 y 9", "6 y 9 comparten el 3: su m.c.m. es 18, no 54."),
   ("4 y 10", "4 y 10 comparten el 2: su m.c.m. es 20, no 40."),
   ("12 y 15", "12 y 15 comparten el 3: su m.c.m. es 60, no 180.")],
  "El m.c.m. es el producto solo cuando los números no tienen factores comunes (M.C.D. = 1), como 8 = 2³ y 15 = 3 · 5.")
