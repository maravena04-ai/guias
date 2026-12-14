from base import Q
T = "Pares e impares"
R = range(-30, 31)
par = lambda k: k % 2 == 0
siempre = lambda f, d=R: all(f(k) for k in d)
P = [k for k in R if par(k)]; I = [k for k in R if not par(k)]
assert siempre(lambda n: not par(2*n+1)) and not siempre(lambda n: not par(n+1)) and not siempre(lambda n: not par(3*n)) and not siempre(lambda n: not par(n*n+1))
Q("Si n es un número entero, ¿cuál expresión representa siempre un número impar?", "2n + 1",
  [("n + 1", "Depende de n: si n = 3, n + 1 = 4 es par."),
   ("3n", "Depende de n: si n = 2, 3n = 6 es par."),
   ("n² + 1", "Depende de n: si n = 3, n² + 1 = 10 es par.")],
  "2n es siempre par y al sumarle 1 se obtiene siempre un impar, sea cual sea n.")
assert all(par(a*b) and not par(a+b) and not par(b*b) and not par(a+b*b) for a in P for b in I)
Q("Si a es un número par y b es un número impar, ¿cuál expresión es siempre par?", "a · b",
  [("a + b", "Par más impar da impar. Ejemplo: 2 + 3 = 5."),
   ("b²", "Impar por impar da impar. Ejemplo: 3² = 9."),
   ("a + b²", "b² es impar y par más impar da impar. Ejemplo: 2 + 9 = 11.")],
  "Si un factor es par, el producto es par: a · b tiene el factor 2 de a.")
assert siempre(lambda p: par(p*p+p), I) and not par(9) and not par(9+2)
Q("Si p es un número impar, ¿cuál expresión es siempre par?", "p² + p",
  [("p²", "Impar por impar da impar. Ejemplo: 3² = 9."),
   ("3p", "Impar por impar da impar. Ejemplo: 3 · 3 = 9."),
   ("p² + 2", "p² es impar y al sumar 2 sigue siendo impar. Ejemplo: 9 + 2 = 11.")],
  "p² + p = p(p + 1). Como p + 1 es par, el producto es par. También: impar + impar = par.")
c = len([k for k in range(16, 85) if par(k)])
Q("¿Cuántos números pares hay entre 15 y 85?", "35",
  [("70", "70 es la diferencia 85 − 15. Esa resta no cuenta solo los pares."),
   ("36", "Revisa los extremos: el primer par es 16 y el último es 84."),
   ("34", "Revisa los extremos: de 16 a 84, de 2 en 2, hay (84 − 16) : 2 + 1 números.")],
  "Los pares van de 16 a 84: (84 − 16) : 2 + 1 = 35.", v=[35, 70, 36, 34], calc=c)
s = sum(range(1, 20, 2))
Q("¿Cuánto es la suma de los 10 primeros números impares, 1 + 3 + 5 + … + 19?", "100",
  [("55", "55 es la suma de 1 a 10, no la de los 10 primeros impares."),
   ("110", "110 es la suma de los 10 primeros pares (2 + 4 + … + 20)."),
   ("90", "Revisa la cuenta: agrupa 1 + 19, 3 + 17… son 5 parejas de 20.")],
  "La suma de los n primeros impares es n². Con n = 10: 10² = 100.", v=[100, 55, 110, 90], calc=s)
assert siempre(lambda n: (n*n-1) % 8 == 0, I) and (3*3-1) % 16 and (3*3-1) % 3 and (3*3-1) % 6
Q("Si n es un número impar, n² − 1 es siempre múltiplo de:", "8",
  [("16", "Contraejemplo: con n = 3, n² − 1 = 8, que no es múltiplo de 16."),
   ("3", "Contraejemplo: con n = 3, n² − 1 = 8, que no es múltiplo de 3."),
   ("6", "Contraejemplo: con n = 3, n² − 1 = 8, que no es múltiplo de 6.")],
  "n² − 1 = (n − 1)(n + 1) es el producto de dos pares consecutivos; uno de ellos es múltiplo de 4, así que el producto es múltiplo de 2 · 4 = 8.")
assert siempre(lambda n: not par(n + n + 1))
Q("Si n es un número entero, ¿qué se puede afirmar de la suma n + (n + 1)?", "Siempre es impar.",
  [("Siempre es par.", "Ejemplo: 2 + 3 = 5, que es impar."),
   ("Es par solo si n es par.", "Si n = 2, la suma es 5, impar. Nunca es par."),
   ("Depende del valor de n.", "No depende: n + (n + 1) = 2n + 1, siempre impar.")],
  "n + (n + 1) = 2n + 1: un par más 1. Dos consecutivos siempre son un par y un impar.")
assert siempre(lambda n: par(n*(n+1))) and not par(2*2+1) and not par(3*1)
Q("Si n es un número entero, ¿cuál expresión es siempre par?", "n(n + 1)",
  [("n² + 1", "Depende de n: si n = 2, n² + 1 = 5 es impar."),
   ("2n + 1", "2n es par, así que 2n + 1 es siempre impar."),
   ("3n", "Depende de n: si n = 1, 3n = 3 es impar.")],
  "n y n + 1 son consecutivos: uno de ellos es par, así que su producto es par.")
assert all(par(a) != par(b) for a in R for b in R if not par(a+b))
Q("Si a y b son números enteros y a + b es impar, ¿qué se puede asegurar?", "Uno es par y el otro es impar.",
  [("Ambos son impares.", "Impar más impar da par. Ejemplo: 3 + 5 = 8."),
   ("Ambos son pares.", "Par más par da par. Ejemplo: 2 + 4 = 6."),
   ("a · b es impar.", "Como uno de los dos es par, el producto a · b es par.")],
  "La suma solo es impar cuando se juntan un par y un impar.")
assert all(not par(a) and not par(b) for a in R for b in R if not par(a*b))
Q("Si a y b son números enteros y a · b es impar, ¿qué se puede asegurar?", "a y b son impares.",
  [("Uno es par y el otro impar.", "Si uno fuera par, el producto sería par."),
   ("a + b es impar.", "Impar más impar da par. Ejemplo: 3 + 5 = 8."),
   ("Al menos uno es par.", "Si alguno fuera par, el producto sería par.")],
  "Basta un factor par para que el producto sea par. Para que sea impar, ambos deben ser impares.")
s = sum(range(2, 41, 2))
Q("¿Cuánto es la suma de los números pares desde 2 hasta 40?", "420",
  [("820", "820 es la suma de todos los números de 1 a 40, no solo de los pares."),
   ("400", "400 = 20², pero esa fórmula es para los impares. Con pares, 2 + 4 + … + 40 = 2(1 + … + 20)."),
   ("210", "210 es la suma de 1 a 20. Falta multiplicar por 2.")],
  "2 + 4 + … + 40 = 2(1 + 2 + … + 20) = 2 · 210 = 420.", v=[420, 820, 400, 210], calc=s)
Q("¿Cuál es el decimoquinto número impar (contando desde el 1)?", "29",
  [("31", "31 es el impar número 16. El impar que ocupa el lugar n es 2n − 1."),
   ("30", "30 es par."),
   ("15", "15 es el octavo impar, no el decimoquinto.")],
  "El impar que ocupa el lugar n es 2n − 1. Con n = 15: 2 · 15 − 1 = 29.", v=[29, 31, 30, 15], calc=list(range(1, 100, 2))[14])
Q("En una fila hay 37 personas numeradas del 1 al 37. Se retiran todas las que tienen número par. ¿Cuántas personas quedan?", "19",
  [("18", "18 es la cantidad de números pares entre 1 y 37, que son los que se retiran."),
   ("17", "Revisa la cuenta de impares: 1, 3, 5, …, 37."),
   ("20", "Revisa la cuenta: de 1 a 37 hay (37 + 1) : 2 impares.")],
  "Quedan los impares 1, 3, …, 37: son (37 + 1) : 2 = 19.", v=[19, 18, 17, 20], calc=len([k for k in range(1, 38) if not par(k)]))
assert not par(3**5 + 2**4) and par(3**5 + 5**2) and par(2**5 * 7) and par(7**3 - 1)
Q("¿Cuál de los siguientes números es impar?", "3⁵ + 2⁴",
  [("3⁵ + 5²", "Impar más impar da par: 243 + 25 = 268."),
   ("2⁵ · 7", "Tiene el factor 2, así que es par."),
   ("7³ − 1", "7³ es impar y al restar 1 queda par: 342.")],
  "3⁵ es impar y 2⁴ es par; impar más par da impar (243 + 16 = 259). Se decide sin calcular, solo con la paridad.")
assert all(not par((a+1)*(b+2)) and par(a*(b+1)) and par((a+b)*(b+1)) and par(b*b+1) for a in P for b in I)
Q("Si a es par y b es impar, ¿cuál expresión es siempre impar?", "(a + 1)(b + 2)",
  [("a(b + 1)", "a es par, así que el producto es par."),
   ("(a + b)(b + 1)", "b + 1 es par, así que el producto es par."),
   ("b² + 1", "b² es impar y al sumar 1 queda par.")],
  "a + 1 es impar y b + 2 es impar. El producto de dos impares es impar.")
x = [k for k in range(1, 40, 2) if 5*k + 20 == 75][0]
Q("La suma de cinco números impares consecutivos es 75. ¿Cuál es el menor?", "11",
  [("15", "15 es el número del medio (75 : 5). El menor está 4 unidades más abajo."),
   ("13", "13 es el segundo. Los impares van de 2 en 2: 11, 13, 15, 17, 19."),
   ("7", "Con 7, 9, 11, 13 y 15 la suma es 55.")],
  "Los cinco impares son x, x + 2, x + 4, x + 6, x + 8: 5x + 20 = 75, x = 11.", v=[11, 15, 13, 7], calc=x)
Q("Si 2k es un número par, ¿cuál es el número par anterior a él?", "2k − 2",
  [("2k − 1", "2k − 1 es impar. Los pares están separados de 2 en 2."),
   ("k − 2", "Restaste 2 a k, pero el número es 2k: el par anterior es 2k − 2."),
   ("2k − 4", "2k − 4 está dos pares más atrás.")],
  "Los pares van de 2 en 2, así que el anterior a 2k es 2k − 2 = 2(k − 1).",
  alg=["2*n-2", "2*n-1", "n-2", "2*n-4"], meta="2*(n-1)")
assert all(sum(par(n+j) for j in range(4)) == 2 for n in R)
Q("Si n es un número entero, ¿cuántos de los números n, n + 1, n + 2 y n + 3 son pares?", "Exactamente 2.",
  [("Exactamente 1.", "Pares e impares se alternan: en 4 consecutivos siempre hay 2 de cada tipo."),
   ("Exactamente 3.", "Ejemplo: 2, 3, 4, 5 tiene solo dos pares."),
   ("Depende de n.", "Prueba con n par y con n impar: siempre salen 2 pares.")],
  "Pares e impares se alternan, así que en cuatro enteros consecutivos hay exactamente 2 pares y 2 impares.")
Q("¿Cuál es el número par que ocupa el lugar 25 (contando desde el 2)?", "50",
  [("48", "48 ocupa el lugar 24. El par del lugar n es 2n."),
   ("49", "49 es impar."),
   ("25", "25 es el lugar, no el número. El par del lugar n es 2n.")],
  "El par que ocupa el lugar n es 2n. Con n = 25: 50.", v=[50, 48, 49, 25], calc=list(range(2, 200, 2))[24])
Q("Si n es un número impar, ¿cuál es el siguiente número impar?", "n + 2",
  [("n + 1", "n + 1 es par. Entre dos impares hay un par."),
   ("2n + 1", "2n + 1 es impar, pero no es el siguiente de n (con n = 3 da 7, y el siguiente es 5)."),
   ("2n", "2n es par.")],
  "Los impares van de 2 en 2: el siguiente a n es n + 2.", alg=["n+2", "n+1", "2*n+1", "2*n"], meta="n+2")
