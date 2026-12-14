from base import Q
T = "Primos, compuestos y factores primos"
div = lambda n: [d for d in range(1, n + 1) if n % d == 0]
pr = lambda n: n > 1 and len(div(n)) == 2
assert 2**3 * 3**2 * 5 == 360 == 2**2 * 3**2 * 10 == 2**3 * 3 * 15 and 2**2 * 3**3 * 5 == 540
Q("¿Cuál es la descomposición en factores primos de 360?", "2³ · 3² · 5",
  [("2² · 3² · 10", "El producto da 360, pero 10 no es primo (10 = 2 · 5)."),
   ("2³ · 3 · 15", "El producto da 360, pero 15 no es primo (15 = 3 · 5)."),
   ("2² · 3³ · 5", "Ese producto da 540, no 360.")],
  "360 = 2 · 2 · 2 · 3 · 3 · 5 = 2³ · 3² · 5. En la descomposición todos los factores deben ser primos.")
c = len([k for k in range(21, 40) if pr(k)])
Q("¿Cuántos números primos hay entre 20 y 40?", "4",
  [("5", "Revisa: 21, 27, 33 y 39 son múltiplos de 3; 25 y 35 de 5. Los primos son 23, 29, 31 y 37."),
   ("3", "Falta alguno de 23, 29, 31 y 37."),
   ("6", "Revisa: 21 = 3 · 7, 27 = 3 · 9, 33 = 3 · 11 y 39 = 3 · 13 no son primos.")],
  "Los primos entre 20 y 40 son 23, 29, 31 y 37.", v=[4, 5, 3, 6], calc=c)
assert pr(97) and not pr(91) and not pr(87) and not pr(51)
Q("¿Cuál de estos números es primo?", "97",
  [("91", "91 = 7 · 13. Parece primo, pero no lo es."),
   ("87", "87 = 3 · 29: sus cifras suman 15, múltiplo de 3."),
   ("51", "51 = 3 · 17: sus cifras suman 6, múltiplo de 3.")],
  "97 no es divisible por 2, 3, 5 ni 7, y basta probar hasta 7 porque 11² = 121 > 97.")
s = sum(p for p in div(84) if pr(p))
Q("¿Cuánto suman los factores primos distintos de 84?", "12",
  [("14", "Contaste el 2 dos veces. Se piden los factores primos distintos: 2, 3 y 7."),
   ("10", "Falta el 2: 84 = 2² · 3 · 7."),
   ("21", "21 = 3 · 7 no es primo.")],
  "84 = 2² · 3 · 7. Los primos distintos son 2, 3 y 7, que suman 12.", v=[12, 14, 10, 21], calc=s)
Q("¿Cuántos divisores positivos tiene 2³ · 3²?", "12",
  [("6", "Multiplicaste los exponentes (3 · 2). Hay que sumar 1 a cada exponente: (3 + 1)(2 + 1)."),
   ("5", "Sumaste los exponentes. La regla es (3 + 1)(2 + 1)."),
   ("72", "72 es el valor de 2³ · 3², no la cantidad de divisores.")],
  "Cada divisor es 2ᵃ · 3ᵇ con a de 0 a 3 y b de 0 a 2: 4 · 3 = 12 divisores.", v=[12, 6, 5, 72], calc=len(div(72)))
m = min(k for k in range(1, 100) if len(div(k)) == 6)
Q("¿Cuál es el menor número natural que tiene exactamente 6 divisores?", "12",
  [("6", "6 tiene 4 divisores: 1, 2, 3 y 6."),
   ("18", "18 tiene 6 divisores, pero 12 es menor y también los tiene."),
   ("30", "30 tiene 8 divisores.")],
  "12 = 2² · 3 tiene (2 + 1)(1 + 1) = 6 divisores: 1, 2, 3, 4, 6 y 12.", v=[12, 6, 18, 30], calc=m)
P = [p for p in range(3, 200) if pr(p)]
assert all(p % 2 for p in P) and not pr(3 + 1) and not pr(9) and 5 in P
Q("Si p es un número primo mayor que 2, ¿qué afirmación es siempre verdadera?", "p es impar.",
  [("p + 1 es primo.", "Con p = 3, p + 1 = 4 no es primo."),
   ("p² es primo.", "p² tiene tres divisores (1, p y p²), así que no es primo."),
   ("p termina en 1, 3, 7 o 9.", "El 5 es primo, mayor que 2, y termina en 5.")],
  "Todo par mayor que 2 es divisible por 2, así que no es primo. Por eso los primos mayores que 2 son impares.")
Q("¿Cuántos números primos pares existen?", "Exactamente uno.",
  [("Ninguno.", "El 2 es par y es primo: sus únicos divisores son 1 y 2."),
   ("Infinitos.", "Todo par mayor que 2 tiene al 2 como divisor, así que no es primo."),
   ("Dos.", "Solo el 2. El 4 ya tiene tres divisores.")],
  "El 2 es el único primo par: cualquier otro par tiene al menos tres divisores: 1, 2 y él mismo.")
assert len(div(1)) == 1
Q("¿Qué afirmación sobre el número 1 es correcta?", "No es primo ni compuesto.",
  [("Es primo.", "Un primo tiene exactamente dos divisores. El 1 tiene solo uno."),
   ("Es compuesto.", "Un compuesto tiene más de dos divisores. El 1 tiene solo uno."),
   ("Es el menor número primo.", "El menor primo es 2.")],
  "El 1 tiene un único divisor, así que no cumple la definición de primo (dos divisores) ni la de compuesto (más de dos).")
par = [(a, 25 - a) for a in range(2, 13) if pr(a) and pr(25 - a)]; assert par == [(2, 23)]
Q("La suma de dos números primos es 25. ¿Cuál es el mayor de ellos?", "23",
  [("13", "13 + 12 = 25, pero 12 no es primo."),
   ("19", "19 + 6 = 25, pero 6 no es primo."),
   ("17", "17 + 8 = 25, pero 8 no es primo.")],
  "25 es impar, así que un sumando es par. El único primo par es 2: 2 + 23 = 25.", v=[23, 13, 19, 17], calc=par[0][1])
f = [p for p in div(105) if pr(p)]; assert f == [3, 5, 7]
Q("105 es el producto de tres números primos distintos. ¿Cuánto suman esos tres primos?", "15",
  [("35", "35 = 5 · 7 no es primo. 105 = 3 · 5 · 7."),
   ("12", "Revisa la descomposición: 105 = 3 · 5 · 7."),
   ("105", "105 es el producto, no la suma.")],
  "105 = 3 · 35 = 3 · 5 · 7, y 3 + 5 + 7 = 15.", v=[15, 35, 12, 105], calc=sum(f))
assert 221 % 13 == 0 and all(221 % p for p in (11, 7, 3))
Q("221 no es primo. ¿Cuál de estos números es divisor de 221?", "13",
  [("11", "221 : 11 = 20,09…, no es exacto."),
   ("7", "221 : 7 = 31,57…, no es exacto."),
   ("3", "Sus cifras suman 5, que no es múltiplo de 3.")],
  "221 = 13 · 17. Para saber si un número es primo basta probar con los primos hasta su raíz cuadrada (unos 14,9).")
assert (2**4 * 3) % 9 and all((2**4 * 3) % d == 0 for d in (16, 12, 24))
Q("Si n = 2⁴ · 3, ¿cuál de estos números NO es divisor de n?", "9",
  [("16", "16 = 2⁴ aparece completo en n."),
   ("12", "12 = 2² · 3 usa factores que n tiene."),
   ("24", "24 = 2³ · 3 usa factores que n tiene.")],
  "9 = 3² necesita dos factores 3, y n solo tiene uno.")
z = len(str(2**5 * 5**3)) - len(str(2**5 * 5**3).rstrip("0"))
Q("¿Con cuántos ceros termina el número 2⁵ · 5³?", "3",
  [("5", "Cada cero necesita un par 2 · 5. Solo hay tres factores 5."),
   ("8", "Sumaste los exponentes. Cada cero viene de un par 2 · 5."),
   ("2", "Hay tres pares 2 · 5: 2⁵ · 5³ = 2² · 10³ = 4000.")],
  "2⁵ · 5³ = 2² · (2 · 5)³ = 4 · 1000 = 4000: tres ceros.", v=[3, 5, 8, 2], calc=z)
g = max(p for p in div(2024) if pr(p))
Q("¿Cuál es el mayor factor primo de 2024?", "23",
  [("11", "11 es factor primo, pero hay uno mayor: 2024 = 2³ · 11 · 23."),
   ("253", "253 = 11 · 23 no es primo."),
   ("46", "46 = 2 · 23 no es primo.")],
  "2024 = 2³ · 253 = 2³ · 11 · 23. El mayor factor primo es 23.", v=[23, 11, 253, 46], calc=g)
c = len([k for k in range(91, 100) if pr(k)])
Q("¿Cuántos números primos hay entre 90 y 100?", "1",
  [("0", "97 es primo."),
   ("2", "91 = 7 · 13 parece primo, pero no lo es. Solo 97."),
   ("3", "Revisa: 91 = 7 · 13, 93 = 3 · 31, 99 = 9 · 11. Solo 97 es primo.")],
  "Solo 97. Los impares 91, 93, 95 y 99 son compuestos.", v=[1, 0, 2, 3], calc=c)
assert all(len(div(p*q)) == 4 for p in P[:6] for q in P[:6] if p != q)
Q("Si p y q son números primos distintos, ¿cuántos divisores positivos tiene p · q?", "4",
  [("2", "p · q no es primo: además de 1 y p · q, lo dividen p y q."),
   ("3", "Faltó un divisor: 1, p, q y p · q."),
   ("p · q", "Eso es el número, no la cantidad de divisores.")],
  "Los divisores de p · q son 1, p, q y p · q. Por ejemplo, 15 = 3 · 5 tiene 1, 3, 5 y 15.")
lados = [(a, 91 // a) for a in range(2, 10) if 91 % a == 0]; assert lados == [(7, 13)]
Q("Un rectángulo tiene 91 cm² de área y sus lados miden un número entero de centímetros, mayor que 1. ¿Cuál es su perímetro?", "40 cm",
  [("20 cm", "20 es la suma de los lados 7 y 13. El perímetro suma los cuatro lados."),
   ("184 cm", "Usaste lados de 1 y 91 cm, pero los lados deben ser mayores que 1."),
   ("91 cm", "91 es el área, no el perímetro.")],
  "91 = 7 · 13, así que los lados miden 7 cm y 13 cm. Perímetro: 2(7 + 13) = 40 cm.", v=[40, 20, 184, 91], calc=2 * sum(lados[0]))
assert pr(2*3*5*7 + 1) and (211 % 7) and (211 % 2) and (211 % 11)
Q("¿Qué afirmación es correcta sobre el número 2 · 3 · 5 · 7 + 1?", "Es primo.",
  [("Es divisible por 7.", "Al dividir por 7 queda resto 1: 7 divide a 2 · 3 · 5 · 7, pero no al 1 que se suma."),
   ("Es divisible por 2.", "2 · 3 · 5 · 7 es par y al sumar 1 queda impar."),
   ("Es divisible por 11.", "211 : 11 = 19,18…, no es exacto.")],
  "2 · 3 · 5 · 7 + 1 = 211. No es divisible por 2, 3, 5, 7, 11 ni 13 (y 17² > 211), así que es primo.")
assert len(div(5**3)) == 4
Q("Si p es un número primo, ¿cuántos divisores positivos tiene p³?", "4",
  [("3", "Faltó un divisor: 1, p, p² y p³."),
   ("2", "p³ no es primo: también lo dividen p y p²."),
   ("6", "Los divisores de p³ son solo las potencias de p: 1, p, p² y p³.")],
  "Los divisores de p³ son 1, p, p² y p³. Por ejemplo, 8 = 2³ tiene 1, 2, 4 y 8.")
