from base import Q
T = "Antecesor, sucesor y consecutivos"
n = -7
Q("¿Cuál es el sucesor del antecesor de −7?", "−7",
  [("−8", "Ese es solo el antecesor de −7. Falta sumar 1 para obtener su sucesor."),
   ("−6", "Ese es el sucesor de −7. El antecesor resta 1 y el sucesor suma 1: se anulan."),
   ("−9", "Restaste 1 dos veces. El sucesor suma 1, no resta.")],
  "El antecesor de −7 es −8 y el sucesor de −8 es −7: restar 1 y luego sumar 1 deja el número igual.",
  v=[-7, -8, -6, -9], calc=(n - 1) + 1)
Q("¿Cuál es el antecesor de −15?", "−16",
  [("−14", "En los negativos el antecesor queda a la izquierda en la recta: −15 − 1 = −16, no −14."),
   ("14", "El antecesor no cambia el signo del número: solo se resta 1."),
   ("16", "El antecesor no cambia el signo del número: −15 − 1 = −16.")],
  "El antecesor siempre es el número menos 1: −15 − 1 = −16.", v=[-16, -14, 14, 16], calc=-15 - 1)
a = 132 // 3 - 1
Q("La suma de tres números enteros consecutivos es 132. ¿Cuál es el mayor de ellos?", "45",
  [("44", "44 es el número del medio. Como la suma es 3 veces el del medio, el mayor es 44 + 1."),
   ("43", "43 es el menor de los tres. Se pide el mayor."),
   ("46", "Si el mayor fuera 46, los números serían 44, 45 y 46, que suman 135.")],
  "Si el del medio es m, la suma es (m − 1) + m + (m + 1) = 3m = 132, así que m = 44 y el mayor es 45.",
  v=[45, 44, 43, 46], calc=a + 2 if a + (a + 1) + (a + 2) == 132 else None)
Q("Si n es un número entero, ¿cuál expresión representa el antecesor del sucesor de 2n?", "2n",
  [("2n − 1", "Ese es solo el antecesor de 2n. Después de restar 1 hay que sumar el 1 del sucesor."),
   ("2n + 1", "Ese es solo el sucesor de 2n. Falta tomar su antecesor."),
   ("2n + 2", "Sumaste 1 dos veces. El antecesor resta 1.")],
  "El sucesor de 2n es 2n + 1, y su antecesor es 2n + 1 − 1 = 2n.",
  alg=["2*n", "2*n-1", "2*n+1", "2*n+2"], meta="(2*n+1)-1")
p = [k for k in range(0, 40, 2) if k + k + 2 + k + 4 == 78][0]
Q("La suma de tres números pares consecutivos es 78. ¿Cuál es el menor?", "24",
  [("26", "26 es el par del medio (78 : 3). El menor es 2 unidades menos."),
   ("25", "Los pares consecutivos van de 2 en 2. 25 no es par."),
   ("22", "Con 22, 24 y 26 la suma es 72, no 78.")],
  "Los pares consecutivos se escriben x, x + 2 y x + 4. Entonces 3x + 6 = 78, x = 24: los números son 24, 26 y 28.",
  v=[24, 26, 25, 22], calc=p)
s = [k + k + 1 for k in range(1, 50) if k * (k + 1) == 156][0]
Q("El producto de dos números naturales consecutivos es 156. ¿Cuánto suman?", "25",
  [("24", "Probaste con 12 y 12. Los números deben ser consecutivos: 12 y 13."),
   ("26", "Usaste 13 y 13. Los números deben ser consecutivos: 12 y 13."),
   ("78", "Dividiste 156 entre 2. Hay que buscar dos naturales consecutivos cuyo producto sea 156.")],
  "12 · 13 = 156, así que los números son 12 y 13, y su suma es 25.", v=[25, 24, 26, 78], calc=s)
Q("Si n es un número entero, ¿cuál expresión representa el sucesor del doble de n?", "2n + 1",
  [("2(n + 1)", "Esa expresión es el doble del sucesor: primero sumaste 1 y luego duplicaste."),
   ("2n − 1", "Ese es el antecesor del doble de n."),
   ("n + 2", "El doble de n es 2n, no n + 2.")],
  "Primero se duplica: 2n. Luego se toma el sucesor: 2n + 1. El orden de las operaciones importa.",
  alg=["2*n+1", "2*(n+1)", "2*n-1", "n+2"], meta="2*n+1")
Q("Si n es un número entero, ¿cuál expresión representa el doble del sucesor de n?", "2n + 2",
  [("2n + 1", "Esa expresión es el sucesor del doble. Aquí primero se toma el sucesor y después se duplica."),
   ("n + 2", "Duplicar n + 1 multiplica ambos términos por 2: 2(n + 1) = 2n + 2."),
   ("2n − 2", "Ese es el doble del antecesor de n.")],
  "El sucesor de n es n + 1 y su doble es 2(n + 1) = 2n + 2.",
  alg=["2*n+2", "2*n+1", "n+2", "2*n-2"], meta="2*(n+1)")
m = [k for k in range(-10, 10) if k + k + 1 + k + 2 + k + 3 == 2][0]
Q("La suma de cuatro números enteros consecutivos es 2. ¿Cuál es el menor de ellos?", "−1",
  [("0", "Con 0, 1, 2 y 3 la suma es 6, no 2."),
   ("1", "Con 1, 2, 3 y 4 la suma es 10. Los números pueden ser negativos."),
   ("−2", "Con −2, −1, 0 y 1 la suma es −2, no 2.")],
  "Si el menor es x, la suma es 4x + 6 = 2, así que x = −1. Los números son −1, 0, 1 y 2.",
  v=[-1, 0, 1, -2], calc=m)
assert all((k + k + 1 + k + 2) % 3 == 0 for k in range(-20, 20))
assert any((k + k + 1 + k + 2) % 2 == 1 for k in range(5)) and any((k + k + 1 + k + 2) % 6 != 0 for k in range(5))
Q("¿Cuál afirmación es siempre verdadera para la suma de tres números enteros consecutivos?", "Es múltiplo de 3.",
  [("Es un número par.", "No siempre: 1 + 2 + 3 = 6 es par, pero 2 + 3 + 4 = 9 es impar."),
   ("Es múltiplo de 6.", "No siempre: 2 + 3 + 4 = 9 no es múltiplo de 6."),
   ("Es un número impar.", "No siempre: 1 + 2 + 3 = 6 es par.")],
  "(n − 1) + n + (n + 1) = 3n, que siempre es múltiplo de 3.")
Q("Si n es un número entero, ¿a qué es igual (n + 1)² − n²?", "2n + 1",
  [("1", "(n + 1)² no es n² + 1: falta el término 2n del cuadrado de binomio."),
   ("2n", "Al desarrollar (n + 1)² = n² + 2n + 1 falta restar solo n², y queda también el 1."),
   ("n + 1", "Revisa el desarrollo: (n + 1)² = n² + 2n + 1.")],
  "(n + 1)² − n² = n² + 2n + 1 − n² = 2n + 1. Por ejemplo, 6² − 5² = 11 = 2 · 5 + 1.",
  alg=["2*n+1", "1+0*n", "2*n", "n+1"], meta="(n+1)**2-n**2")
Q("Si n + 3 es el sucesor de m, ¿cuál es el valor de m?", "n + 2",
  [("n + 4", "Ese sería el sucesor de n + 3. Si n + 3 es el sucesor de m, m es una unidad menor."),
   ("n + 3", "m y su sucesor no pueden ser iguales: difieren en 1."),
   ("n − 2", "Restaste mal: (n + 3) − 1 = n + 2.")],
  "Si n + 3 es el sucesor de m, entonces m + 1 = n + 3, y m = n + 2.",
  alg=["n+2", "n+4", "n+3", "n-2"], meta="(n+3)-1")
c = len([k for k in range(-3 + 1, 4)])
Q("¿Cuántos números enteros hay estrictamente entre −3 y 4?", "6",
  [("7", "Contaste 7, pero «estrictamente entre» excluye −3 y 4: son −2, −1, 0, 1, 2 y 3."),
   ("8", "Incluiste −3 y 4. «Estrictamente entre» los deja fuera."),
   ("1", "Restaste 4 − 3 sin considerar el signo de −3.")],
  "Los enteros son −2, −1, 0, 1, 2 y 3: seis números. El 0 también cuenta.", v=[6, 7, 8, 1], calc=c)
i = [k for k in range(1, 50, 2) if k + k + 2 + k + 4 == 57][0]
Q("La suma de tres números impares consecutivos es 57. ¿Cuál es el mayor?", "21",
  [("19", "19 es el impar del medio (57 : 3). El mayor está 2 unidades más arriba."),
   ("20", "Los impares consecutivos van de 2 en 2. 20 no es impar."),
   ("23", "Con 19, 21 y 23 la suma es 63, no 57.")],
  "Los impares son x, x + 2 y x + 4. Entonces 3x + 6 = 57 y x = 17: los números son 17, 19 y 21.",
  v=[21, 19, 20, 23], calc=i + 4)
pg = [k for k in range(1, 300) if k + k + 1 == 245][0]
Q("Al abrir un libro, la suma de los números de las dos páginas que se ven es 245. ¿Cuál es el número mayor?", "123",
  [("122", "122 es la página menor. Se pide la mayor."),
   ("124", "Con 123 y 124 la suma es 247, no 245."),
   ("245", "245 es la suma de las dos páginas, no una de ellas.")],
  "Las páginas son consecutivas: x + (x + 1) = 245, así que x = 122. Las páginas son 122 y 123.",
  v=[123, 122, 124, 245], calc=pg + 1)
sol = sorted(k for k in range(-5, 6) if k * (k + 1) == 0)
assert sol == [-1, 0]
Q("Si el producto de un número entero por su sucesor es 0, ¿qué valores puede tener ese número?", "0 o −1",
  [("Solo 0", "Falta un caso: si el número es −1, su sucesor es 0 y el producto también es 0."),
   ("0 o 1", "Si el número es 1, su sucesor es 2 y el producto es 2, no 0."),
   ("−1 o 1", "Si el número es 1, el producto es 1 · 2 = 2.")],
  "Un producto es 0 cuando un factor es 0: n = 0, o n + 1 = 0, es decir, n = −1.")
Q("Si n es un número natural, ¿cuál es el antecesor de −n?", "−n − 1",
  [("−n + 1", "Ese es el sucesor de −n. El antecesor resta 1."),
   ("n − 1", "El antecesor de −n no cambia el signo de n: se resta 1 a −n."),
   ("n + 1", "Cambiaste el signo. A −n se le resta 1: −n − 1.")],
  "El antecesor de cualquier número se obtiene restando 1: −n − 1. Por ejemplo, el antecesor de −5 es −6.",
  alg=["-n-1", "-n+1", "n-1", "n+1"], meta="(-n)-1")
x = [k for k in range(-30, 30) if (k - 1) + k + (k + 1) == -36][0]
Q("La suma de un número entero, su antecesor y su sucesor es −36. ¿Cuál es el sucesor?", "−11",
  [("−13", "−13 es el antecesor. En los negativos, el sucesor es el que está más a la derecha."),
   ("−12", "−12 es el número del medio."),
   ("11", "Los tres números son negativos porque la suma es negativa.")],
  "3n = −36, así que n = −12. El antecesor es −13 y el sucesor es −11.", v=[-11, -13, -12, 11], calc=x + 1)
Q("Si n es un número natural mayor que 1, ¿a qué es igual n² − (n − 1)(n + 1)?", "1",
  [("0", "(n − 1)(n + 1) no es n²: es n² − 1."),
   ("−1", "Cuidado con el signo: n² − (n² − 1) = n² − n² + 1 = 1."),
   ("2n", "No aparece ningún término 2n: (n − 1)(n + 1) = n² − 1.")],
  "(n − 1)(n + 1) = n² − 1, así que n² − (n² − 1) = 1. Por ejemplo, 5² − 4 · 6 = 25 − 24 = 1.",
  alg=["1+0*n", "0*n", "-1+0*n", "2*n"], meta="n**2-(n-1)*(n+1)")
d = [k for k in range(1, 100) if k + (k + 1) + (k + 2) + (k + 3) + (k + 4) == 5 * 23][0]
Q("El promedio de cinco números naturales consecutivos es 23. ¿Cuál es el mayor?", "25",
  [("23", "23 es el número del medio. En cinco consecutivos, el mayor está 2 unidades más arriba."),
   ("27", "Con 23 como menor, el promedio sería 25, no 23."),
   ("24", "24 es el sucesor del promedio, no el mayor de los cinco.")],
  "En números consecutivos el promedio es el del medio: 21, 22, 23, 24 y 25. El mayor es 25.",
  v=[25, 23, 27, 24], calc=d + 4)
