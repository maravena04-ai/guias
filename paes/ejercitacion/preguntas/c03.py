from base import Q
T = "Múltiplos, divisores y criterios de divisibilidad"
div = lambda n: [d for d in range(1, n + 1) if n % d == 0]
Q("¿Cuántos divisores positivos tiene 36?", "9",
  [("8", "Al formar parejas (1·36, 2·18, 3·12, 4·9, 6·6), el 6 cuenta una sola vez: son 9 divisores."),
   ("18", "18 es la mitad de 36, no la cantidad de divisores."),
   ("6", "Faltan divisores mayores que 6: 9, 12, 18 y 36.")],
  "Los divisores de 36 son 1, 2, 3, 4, 6, 9, 12, 18 y 36: nueve en total.", v=[9, 8, 18, 6], calc=len(div(36)))
ds = [d for d in range(10) if (5 + d + 8) % 9 == 0]; assert ds == [5]
Q("¿Qué dígito debe ir en el espacio de 5_8 para que el número sea divisible por 9?", "5",
  [("2", "Con 2 la suma de cifras es 15: es divisible por 3, pero no por 9."),
   ("4", "Con 4 la suma de cifras es 17, que no es múltiplo de 9."),
   ("1", "Con 1 la suma de cifras es 14, que no es múltiplo de 9.")],
  "Un número es divisible por 9 si la suma de sus cifras lo es: 5 + d + 8 = 13 + d = 18, así que d = 5.",
  v=[5, 2, 4, 1], calc=ds[0])
c = len([k for k in range(100, 201) if k % 7 == 0])
Q("¿Cuántos múltiplos de 7 hay entre 100 y 200?", "14",
  [("15", "Revisa los extremos: el primero es 105 = 7 · 15 y el último es 196 = 7 · 28."),
   ("28", "28 es la cantidad de múltiplos de 7 desde 1 hasta 200, no entre 100 y 200."),
   ("13", "Revisa la cuenta: de 7 · 15 a 7 · 28 hay 28 − 15 + 1 múltiplos.")],
  "El primer múltiplo es 105 = 7 · 15 y el último 196 = 7 · 28: hay 28 − 15 + 1 = 14.", v=[14, 15, 28, 13], calc=c)
assert 7316 % 4 == 0 and all(x % 4 for x in (7326, 7342, 7314))
Q("¿Cuál de estos números es divisible por 4?", "7316",
  [("7326", "Para el 4 se miran las dos últimas cifras: 26 no es múltiplo de 4."),
   ("7342", "Ser par no basta: 42 no es múltiplo de 4."),
   ("7314", "Ser par no basta: 14 no es múltiplo de 4.")],
  "Un número es divisible por 4 si sus dos últimas cifras forman un múltiplo de 4: 16 = 4 · 4.")
assert 4512 % 6 == 0 and all(x % 6 for x in (4515, 4514, 4513))
Q("¿Cuál de estos números es divisible por 6?", "4512",
  [("4515", "Sus cifras suman 15 (divisible por 3), pero es impar, así que no es divisible por 2."),
   ("4514", "Es par, pero sus cifras suman 14, que no es múltiplo de 3."),
   ("4513", "Es impar y sus cifras suman 13: no cumple ninguno de los dos criterios.")],
  "Para ser divisible por 6 debe serlo por 2 y por 3: 4512 es par y sus cifras suman 12.")
assert 1230 % 30 == 0 and all(x % 30 for x in (1235, 1240, 1233))
Q("¿Cuál de estos números es divisible a la vez por 2, por 3 y por 5?", "1230",
  [("1235", "Termina en 5: no es par y sus cifras suman 11, que no es múltiplo de 3."),
   ("1240", "Es divisible por 2 y por 5, pero sus cifras suman 7: no es divisible por 3."),
   ("1233", "Es divisible por 3, pero no termina en 0 ni en 5, y es impar.")],
  "Debe terminar en 0 (por 2 y por 5) y sus cifras deben sumar un múltiplo de 3: 1 + 2 + 3 + 0 = 6.")
s = sum(div(28)) - 28
Q("¿Cuánto suman los divisores de 28 que son menores que 28?", "28",
  [("56", "Incluiste el propio 28. Se piden solo los menores que 28."),
   ("14", "Faltan divisores: 1, 2, 4, 7 y 14."),
   ("27", "Revisa la suma 1 + 2 + 4 + 7 + 14.")],
  "1 + 2 + 4 + 7 + 14 = 28. Por eso 28 se llama número perfecto.", v=[28, 56, 14, 27], calc=s)
M6 = range(6, 300, 6)
assert all(a % 3 == 0 for a in M6) and any(a % 12 for a in M6) and any(a % 4 for a in M6) and any((a // 6) % 2 for a in M6)
Q("Si a es un múltiplo de 6, ¿qué afirmación es siempre verdadera?", "a es múltiplo de 3.",
  [("a es múltiplo de 12.", "Contraejemplo: 6 es múltiplo de 6, pero no de 12."),
   ("a es múltiplo de 4.", "Contraejemplo: 18 es múltiplo de 6, pero no de 4."),
   ("a : 6 es par.", "Contraejemplo: 18 : 6 = 3, que es impar.")],
  "Si a = 6k, entonces a = 3 · (2k): todo múltiplo de 6 es múltiplo de 3 (y de 2).")
assert 12 % 8 and all(12 % d == 0 for d in (3, 4, 6))
Q("Si 12 es divisor de n, ¿cuál de estos números NO es necesariamente divisor de n?", "8",
  [("3", "3 divide a 12, y 12 divide a n, así que 3 siempre divide a n."),
   ("4", "4 divide a 12, y 12 divide a n, así que 4 siempre divide a n."),
   ("6", "6 divide a 12, y 12 divide a n, así que 6 siempre divide a n.")],
  "Los divisores de 12 (1, 2, 3, 4, 6, 12) dividen a n. El 8 no divide a 12; por ejemplo, n = 12 no es divisible por 8.")
f = len([d for d in div(48) if d >= 2 and 48 // d >= 2])
Q("Se quieren ordenar 48 sillas en filas, todas con la misma cantidad, con al menos 2 filas y al menos 2 sillas por fila. ¿De cuántas formas distintas se puede hacer?", "8",
  [("10", "48 tiene 10 divisores, pero 1 fila de 48 y 48 filas de 1 no cumplen la condición."),
   ("4", "6 filas de 8 sillas no es lo mismo que 8 filas de 6: cada orden cuenta."),
   ("9", "Revisa qué divisores quedan fuera: solo el 1 y el 48.")],
  "Las filas deben ser un divisor de 48 entre 2 y 24: 2, 3, 4, 6, 8, 12, 16 y 24. Son 8 formas.", v=[8, 10, 4, 9], calc=f)
g = max(k for k in range(100, 1000) if k % 13 == 0)
Q("¿Cuál es el mayor número de tres cifras que es múltiplo de 13?", "988",
  [("999", "999 : 13 no es exacto (deja resto 11)."),
   ("975", "975 = 13 · 75 es múltiplo, pero 988 = 13 · 76 también tiene tres cifras y es mayor."),
   ("1001", "1001 es múltiplo de 13, pero tiene cuatro cifras.")],
  "999 = 13 · 76 + 11, así que el mayor múltiplo es 13 · 76 = 988.", v=[988, 999, 975, 1001], calc=g)
assert len(div(49)) == 3 and len(div(15)) == 4 and len(div(27)) == 4 and len(div(12)) == 6
Q("¿Cuál de estos números tiene exactamente 3 divisores?", "49",
  [("15", "15 tiene 4 divisores: 1, 3, 5 y 15."),
   ("27", "27 tiene 4 divisores: 1, 3, 9 y 27."),
   ("12", "12 tiene 6 divisores: 1, 2, 3, 4, 6 y 12.")],
  "49 tiene solo 1, 7 y 49. Los números con exactamente 3 divisores son los cuadrados de números primos.")
N = [k for k in range(1, 2000) if k % 36 == 0]
assert all(k % 9 == 0 and k % 4 == 0 for k in N) and 36 % 72 and 36 % 24 and 36 % 27
Q("Un número es divisible por 9 y por 4. ¿Por cuál de estos números es necesariamente divisible?", "36",
  [("72", "Contraejemplo: 36 es divisible por 9 y por 4, pero no por 72."),
   ("24", "Contraejemplo: 36 es divisible por 9 y por 4, pero no por 24."),
   ("27", "Contraejemplo: 36 es divisible por 9 y por 4, pero no por 27.")],
  "9 y 4 no tienen factores comunes, así que un número divisible por ambos es divisible por 9 · 4 = 36.")
assert 12 % 4 == 0 and 12 % 6 == 0 and 12 % 24
Q("Si un número es múltiplo de 4 y de 6, ¿es siempre múltiplo de 24?", "No: 12 es múltiplo de 4 y de 6, pero no de 24.",
  [("Sí, porque 4 · 6 = 24.", "Multiplicar solo sirve si los números no tienen factores comunes; 4 y 6 comparten el 2."),
   ("Sí, porque 24 es múltiplo de 4 y de 6.", "Que 24 sea múltiplo común no significa que sea el menor; 12 también lo es."),
   ("No, porque ningún múltiplo de 4 y de 6 es múltiplo de 24.", "24 y 48 son múltiplos de 4, de 6 y de 24. Solo algunos lo son.")],
  "Los múltiplos comunes de 4 y 6 son los múltiplos de 12: 12, 24, 36… El 12 y el 36 no son múltiplos de 24.")
Q("¿Cuál es el resto de dividir 1000 por 7?", "6",
  [("1", "Revisa: 7 · 142 = 994 y 1000 − 994 = 6."),
   ("142", "142 es el cociente, no el resto."),
   ("4", "Revisa: 7 · 142 = 994 y 1000 − 994 = 6.")],
  "7 · 142 = 994 y 1000 − 994 = 6. El resto siempre es menor que el divisor.", v=[6, 1, 142, 4], calc=1000 % 7)
c = len([k for k in range(10, 100) if k % 3 == 0 and k % 5 == 0])
Q("¿Cuántos números de dos cifras son múltiplos de 3 y de 5 a la vez?", "6",
  [("48", "Sumaste los múltiplos de 3 (30) y los de 5 (18). Se piden los que cumplen ambos."),
   ("5", "Revisa la lista: 15, 30, 45, 60, 75 y 90."),
   ("7", "105 ya tiene tres cifras.")],
  "Ser múltiplo de 3 y de 5 es ser múltiplo de 15: 15, 30, 45, 60, 75 y 90.", v=[6, 48, 5, 7], calc=c)
assert 72 % 16 and all(72 % d == 0 for d in (8, 9, 24))
Q("¿Cuál de estos números NO es divisor de 72?", "16",
  [("8", "72 = 8 · 9, así que 8 sí es divisor."),
   ("9", "72 = 9 · 8, así que 9 sí es divisor."),
   ("24", "72 = 24 · 3, así que 24 sí es divisor.")],
  "72 = 2³ · 3². El 16 = 2⁴ necesita cuatro factores 2, y 72 solo tiene tres.")
R = range(-20, 21)
assert all((n*(n+1)*(n+2)) % 6 == 0 for n in R) and (1*2) % 6 and 3 % 6 and (2+6) % 6
Q("Si n es un número entero, ¿cuál expresión es siempre múltiplo de 6?", "n(n + 1)(n + 2)",
  [("n(n + 1)", "Con n = 1 da 2, que no es múltiplo de 6. Es siempre par, pero no siempre múltiplo de 3."),
   ("3n", "Con n = 1 da 3, que no es múltiplo de 6."),
   ("2n + 6", "Con n = 1 da 8, que no es múltiplo de 6.")],
  "En tres enteros consecutivos siempre hay un par y un múltiplo de 3, así que el producto es múltiplo de 6.")
assert all(k % 10 == 0 for k in range(1, 500) if k % 2 == 0 and k % 5 == 0)
Q("Si un número natural es divisible por 2 y por 5, ¿cuál es su cifra de las unidades?", "0",
  [("5", "Si termina en 5 es impar, así que no es divisible por 2."),
   ("0 o 5", "Terminar en 5 sirve para el 5, pero no para el 2."),
   ("Cualquier cifra par", "Para el 5 debe terminar en 0 o en 5; de las pares solo sirve el 0.")],
  "Divisible por 2: termina en cifra par. Divisible por 5: termina en 0 o 5. Lo único común es el 0.")
ds = [d for d in range(10) if int(f"7{d}5") % 15 == 0]; assert ds == [0, 3, 6, 9]
Q("El número de tres cifras 7_5 es divisible por 15. ¿Cuántos valores puede tomar la cifra del medio?", "4",
  [("3", "Olvidaste el 0: 705 también es divisible por 15."),
   ("1", "Hay más de una opción: 705, 735, 765 y 795."),
   ("10", "No sirve cualquier cifra: la suma 7 + d + 5 debe ser múltiplo de 3.")],
  "Ya termina en 5, así que basta que sea divisible por 3: 12 + d múltiplo de 3, d = 0, 3, 6 o 9.", v=[4, 3, 1, 10], calc=len(ds))
