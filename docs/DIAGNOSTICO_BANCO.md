# Diagnóstico automático del banco ModoPAESMate

_Generado por `herramientas/diagnostico.py` (solo lectura). Vuelve a generarse en cada lote; los números de este archivo corresponden al commit en que se generó._

**18.217 ejercicios · 9.930 ítems · 66 contenidos · 4 ejes.** Ítems: 7.920 selección múltiple, 1349 V/F, 661 términos pareados.

## 1. Resumen de hallazgos

| Indicador | Cantidad | % | Nota |
|---|---:|---:|---|
| Ejercicios sin habilidad | 270 | 1,5 % | Números (origen «equilibrar») |
| Ítems sin habilidad | 0 | 0,0 % | todos los ítems tienen una asignada |
| Ejercicios con habilidad **verificada** por docente | 0 | 0,0 % | asignación automática pendiente de revisar |
| Ítems con habilidad **verificada** por docente | 0 | 0,0 % |  |
| Ejercicios sin `verificado` | 0 | 0,0 % | agregados a mano, pendientes de revisión |
| Ítems sin `verificado` | 0 | 0,0 % |  |
| Aprobados sin huella (no congelados) | 6.273 | 22,3 % | correr `huellas.py` |
| Ítems sin `resolucion_completa` | 9.930 | 100,0 % | campo nuevo de la Especificación |
| SM con distractor sin error escrito | 0 | 0,0 % |  |
| SM con error genérico («error de cálculo»…) | 110 | 1,4 % | no sirve para retroalimentar |
| SM con dos distractores con el mismo error | 540 | 6,8 % |  |
| SM sin instrucción (enunciado = solo una expresión) | 0 | 0,0 % | redactar instrucción completa |
| SM con alternativas repetidas | 0 | 0,0 % |  |
| V/F sin justificación | 0 | 0,0 % |  |
| Ejercicios sin solución | 0 | 0,0 % |  |
| Problemas nivel A con solución de < 25 caracteres | 98 | 0,5 % | solo resultado, sin desarrollo |
| Registros con señal LaTeX sospechosa | 0 | 0,0 % |  |
| Figuras citadas que no existen | 0 | 0,0 % |  |
| Ejercicios duplicados exactos (mismo contenido) | 4 | 0,0 % |  |

Claves SM: A 1980, B 1980, C 1980, D 1980. En el 8 % de los SM la clave es la alternativa más larga (azar ≈ 25 %; por encima de 35 % es una pista).
V/F: False 486, True 863.

## 2. Por eje

| Eje | Cont. | Ejercicios | Ítems | Ítems/100 ej. | B/M/A ej. | Res./Mod./Rep./Arg. ej. | Verificado ej. |
|---|---:|---:|---:|---:|---|---|---:|
| Números | 18 | 5.232 | 2.722 | 52.0 | 35/40/25 | 76/10/4/6 | 100,0 % |
| Álgebra | 17 | 3.908 | 2.558 | 65.5 | 35/42/22 | 59/13/18/10 | 100,0 % |
| Geometría | 17 | 5.343 | 2.550 | 47.7 | 36/41/23 | 56/18/18/7 | 100,0 % |
| Datos y azar | 14 | 3.734 | 2.100 | 56.2 | 35/42/24 | 51/19/23/7 | 100,0 % |

Habilidad de los ítems por formato:

- seleccion_multiple: Representar 1526, Resolver problemas 4406, Modelar 1328, Argumentar 660
- verdadero_falso: Argumentar 1349
- terminos_pareados: Representar 661

Origen de los ejercicios: ampliacion 9076, (generador original) 7430, completar 896, equilibrar 270, banco a mano 7° (dificultad y subtema propuestos) 175, guía teórico-práctica del docente 128, banco a mano 8° (dificultad y subtema propuestos) 100, graficos 94, ficha Función inversa del docente (solución calculada, pendiente de revisión) 48.

## 3. Cobertura curricular

- Subtemas del catálogo **sin ejercicios**: 0
- Subtemas **sin ítems evaluativos**: 0
- Subtemas a los que les falta algún nivel B/M/A: 0
- Contenidos con menos de 40 ítems: 0 — 
- Contenidos con la mezcla B/M/A fuera de 35/45/20 ± 10: 2 — 7B-EST-PROB (37/35/28), 3M-EST-DISP (31/33/36)
- Contenidos con poca diversidad de actividades (≤ 3 tipos o una actividad > 60 %): 58 — 7B-ALG-PROP (practica 83 %), 8B-ALG-AFIN (practica 73 %), 8B-ALG-ECU (practica 80 %), 8B-ALG-FUN (practica 73 %), 8B-ALG-INEC (practica 61 %), 1M-ALG-FACT (practica 96 %), 1M-ALG-PNOT (practica 95 %), 1M-ALG-RECTA (practica 66 %), 1M-ALG-SIST (practica 76 %), 2M-ALG-ECUAD (practica 69 %), 2M-ALG-EXP (practica 61 %), 2M-ALG-FCUAD (practica 78 %), 2M-ALG-INV (practica 64 %), 3M-ALG-FEXP (practica 71 %), 3M-ALG-LOG (practica 71 %), 4M-ALG-POT (practica 62 %), 7B-EST-MTC (practica 66 %), 8B-EST-COMB (practica 49 %), 1M-EST-AGRU (practica 66 %), 1M-EST-DOS (representacion 64 %), 2M-EST-COMB (practica 58 %), 2M-EST-VAD (practica 67 %), 3M-EST-COND (practica 43 %), 3M-EST-DISP (practica 88 %), 4M-EST-BIN (practica 67 %), 4M-EST-NORM (practica 62 %), 7B-GEO-AREA (practica 62 %), 7B-GEO-CART (practica 63 %), 7B-GEO-CIRC (practica 73 %), 7B-GEO-SEC (practica 64 %), 8B-GEO-ISO (practica 70 %), 8B-GEO-PIT (practica 78 %), 8B-GEO-PRIS (practica 77 %), 1M-GEO-CONO (practica 82 %), 1M-GEO-HOM (practica 61 %), 1M-GEO-SEM (practica 86 %), 2M-GEO-ESF (practica 80 %), 2M-GEO-TRIG (practica 75 %), 2M-GEO-VEC (practica 78 %), 3M-GEO-CIRC (practica 85 %), 4M-GEO-ANAL (practica 67 %), 7B-NUM-DIV (practica 83 %), 7B-NUM-ENT (practica 65 %), 7B-NUM-FRAC (practica 72 %), 7B-NUM-POT (practica 77 %), 8B-NUM-ENT (practica 69 %), 8B-NUM-PORC (practica 85 %), 8B-NUM-POT (practica 73 %), 8B-NUM-RAC (practica 64 %), 8B-NUM-RAIZ (practica 71 %), 1M-NUM-POT (practica 83 %), 1M-NUM-RAC (practica 80 %), 2M-NUM-LOG (practica 86 %), 2M-NUM-POT (practica 85 %), 2M-NUM-RAIZ (practica 91 %), 2M-NUM-REAL (practica 81 %), 3M-NUM-COMP (practica 85 %), 4M-NUM-FIN (practica 90 %)

## 4. Tabla por contenido

Rep. = % de ejercicios que pertenecen a una plantilla usada 5 veces o más (mismo enunciado, solo cambian los números). Es una señal para revisar, no un error: la práctica de procedimientos necesita repetición.

| Contenido | Título | Subt. | Ej. | Ítems (SM/VF/TP) | B/M/A % | Res/Mod/Rep/Arg % | Act. | Rep. % | Verif. % |
|---|---|---:|---:|---|---|---|---:|---:|---:|
| 7B-ALG-EXPR | Expresiones algebraicas | 7 | 226 | 150 (120/20/10) | 36/43/21 | 53/12/32/3 | 4 | 3 | 100 |
| 7B-ALG-PROP | Razones y proporciones | 7 | 229 | 150 (120/20/10) | 38/41/21 | 59/30/11/0 | 3 | 54 | 100 |
| 8B-ALG-AFIN | Función afín, lineal y constante | 8 | 232 | 150 (120/20/10) | 35/44/21 | 54/15/19/12 | 3 | 18 | 100 |
| 8B-ALG-ECU | Ecuaciones de primer grado | 5 | 225 | 150 (120/20/10) | 35/43/22 | 68/18/12/3 | 3 | 31 | 100 |
| 8B-ALG-FUN | Relaciones y funciones | 6 | 223 | 150 (120/20/10) | 35/44/21 | 50/0/34/16 | 2 | 9 | 100 |
| 8B-ALG-INEC | Inecuaciones lineales | 5 | 217 | 150 (120/20/10) | 36/45/19 | 44/18/18/19 | 4 | 14 | 100 |
| 1M-ALG-FACT | Factorización | 9 | 224 | 151 (120/21/10) | 33/42/25 | 96/2/0/3 | 3 | 47 | 100 |
| 1M-ALG-PNOT | Productos notables | 8 | 218 | 150 (120/20/10) | 35/44/21 | 90/2/5/3 | 3 | 29 | 100 |
| 1M-ALG-RECTA | Ecuación de la recta | 9 | 230 | 150 (120/20/10) | 37/41/22 | 62/1/35/2 | 4 | 20 | 100 |
| 1M-ALG-SIST | Sistemas de ecuaciones lineales | 7 | 222 | 150 (120/20/10) | 36/43/21 | 57/11/0/32 | 4 | 5 | 100 |
| 2M-ALG-ECUAD | Ecuación cuadrática | 10 | 240 | 150 (120/20/10) | 35/38/27 | 72/8/8/12 | 5 | 40 | 100 |
| 2M-ALG-EXP | Cambio porcentual constante | 6 | 218 | 151 (120/21/10) | 35/44/20 | 17/50/26/6 | 3 | 56 | 100 |
| 2M-ALG-FCUAD | Función cuadrática | 11 | 281 | 152 (120/21/11) | 39/36/26 | 68/5/16/12 | 4 | 62 | 100 |
| 2M-ALG-INV | Función inversa | 8 | 245 | 151 (120/21/10) | 31/40/29 | 52/10/28/10 | 4 | 7 | 100 |
| 3M-ALG-FEXP | Función exponencial | 7 | 228 | 151 (120/21/10) | 33/45/21 | 49/25/17/10 | 4 | 16 | 100 |
| 3M-ALG-LOG | Función logarítmica | 8 | 234 | 151 (120/21/10) | 36/42/22 | 54/11/28/7 | 4 | 10 | 100 |
| 4M-ALG-POT | Funciones potencia | 8 | 216 | 151 (120/21/10) | 35/44/21 | 48/13/24/15 | 4 | 16 | 100 |
| 7B-EST-MTC | Medidas de tendencia central y rango | 7 | 267 | 150 (120/20/10) | 35/45/20 | 63/25/5/7 | 3 | 56 | 100 |
| 7B-EST-PROB | Probabilidad experimental y teórica | 7 | 270 | 150 (120/20/10) | 37/35/28 | 62/8/20/10 | 4 | 34 | 100 |
| 7B-EST-TABL | Tablas de frecuencia y gráficos | 9 | 371 | 150 (120/20/10) | 32/48/20 | 27/11/54/7 | 5 | 5 | 100 |
| 8B-EST-COMB | Principio multiplicativo | 6 | 261 | 150 (120/20/10) | 36/44/20 | 49/20/31/0 | 3 | 45 | 100 |
| 8B-EST-POS | Medidas de posición y diagrama de cajó | 6 | 246 | 150 (120/20/10) | 36/43/21 | 45/19/20/17 | 4 | 26 | 100 |
| 1M-EST-AGRU | Datos agrupados en intervalos | 6 | 231 | 150 (120/20/10) | 36/39/25 | 62/0/34/4 | 2 | 21 | 100 |
| 1M-EST-DOS | Tablas de doble entrada y nubes de pun | 6 | 234 | 150 (120/20/10) | 36/43/21 | 16/13/64/7 | 3 | 34 | 100 |
| 1M-EST-PROB | Reglas de la probabilidad y azar | 7 | 264 | 150 (120/20/10) | 31/39/30 | 47/22/27/4 | 4 | 60 | 100 |
| 2M-EST-COMB | Permutaciones y combinaciones | 7 | 282 | 150 (120/20/10) | 35/43/22 | 57/34/0/9 | 2 | 47 | 100 |
| 2M-EST-VAD | Variable aleatoria discreta | 6 | 234 | 150 (120/20/10) | 35/45/20 | 59/16/13/12 | 3 | 46 | 100 |
| 3M-EST-COND | Probabilidad condicional | 7 | 261 | 150 (120/20/10) | 36/37/27 | 32/27/31/10 | 3 | 74 | 100 |
| 3M-EST-DISP | Medidas de dispersión | 7 | 264 | 150 (120/20/10) | 31/33/36 | 82/8/5/5 | 2 | 45 | 100 |
| 4M-EST-BIN | Distribución binomial | 6 | 246 | 150 (120/20/10) | 36/43/21 | 63/25/0/13 | 3 | 74 | 100 |
| 4M-EST-NORM | Distribución normal | 8 | 303 | 150 (120/20/10) | 35/45/20 | 53/33/14/0 | 3 | 33 | 100 |
| 7B-GEO-ANG | Ángulos, rectas paralelas y polígonos | 9 | 516 | 150 (120/20/10) | 35/45/20 | 54/25/17/4 | 5 | 54 | 100 |
| 7B-GEO-AREA | Área y perímetro de figuras planas | 10 | 420 | 150 (120/20/10) | 35/45/20 | 55/19/23/3 | 4 | 39 | 100 |
| 7B-GEO-CART | Plano cartesiano y vectores | 6 | 276 | 150 (120/20/10) | 36/43/21 | 41/16/43/0 | 3 | 29 | 100 |
| 7B-GEO-CIRC | Círculo y circunferencia: perímetro y  | 8 | 342 | 150 (120/20/10) | 38/38/23 | 65/16/19/0 | 3 | 54 | 100 |
| 7B-GEO-SEC | Construcciones y elementos secundarios | 9 | 366 | 150 (120/20/10) | 35/45/20 | 61/21/10/7 | 4 | 46 | 100 |
| 7B-GEO-TRI | Triángulos: clasificación, ángulos y c | 7 | 315 | 150 (120/20/10) | 36/43/21 | 57/16/17/10 | 5 | 41 | 100 |
| 8B-GEO-ISO | Vectores y transformaciones isométrica | 8 | 351 | 150 (120/20/10) | 34/40/26 | 39/19/34/9 | 3 | 27 | 100 |
| 8B-GEO-PIT | Teorema de Pitágoras | 7 | 315 | 150 (120/20/10) | 36/40/24 | 65/13/9/12 | 3 | 60 | 100 |
| 8B-GEO-PRIS | Área y volumen de prismas y cilindros | 8 | 342 | 150 (120/20/10) | 36/44/21 | 64/23/13/0 | 2 | 44 | 100 |
| 1M-GEO-CONO | Pirámide y cono | 6 | 255 | 150 (120/20/10) | 32/40/28 | 71/18/11/0 | 2 | 64 | 100 |
| 1M-GEO-HOM | Homotecia | 6 | 255 | 150 (120/20/10) | 37/42/22 | 44/16/34/5 | 3 | 56 | 100 |
| 1M-GEO-SEM | Semejanza y Teorema de Tales | 7 | 288 | 150 (120/20/10) | 38/40/23 | 53/14/5/28 | 2 | 59 | 100 |
| 2M-GEO-ESF | Esfera | 5 | 210 | 150 (120/20/10) | 35/36/29 | 66/20/7/7 | 2 | 62 | 100 |
| 2M-GEO-TRIG | Razones trigonométricas | 7 | 294 | 150 (120/20/10) | 37/37/26 | 54/15/20/12 | 3 | 51 | 100 |
| 2M-GEO-VEC | Vectores: operaciones y combinación li | 8 | 336 | 150 (120/20/10) | 38/38/23 | 53/13/26/8 | 3 | 30 | 100 |
| 3M-GEO-CIRC | Ángulos y relaciones métricas en la ci | 6 | 252 | 150 (120/20/10) | 36/42/21 | 63/15/0/22 | 2 | 59 | 100 |
| 4M-GEO-ANAL | Geometría analítica: distancia, punto  | 5 | 210 | 150 (120/20/10) | 37/40/22 | 60/20/20/0 | 3 | 29 | 100 |
| 7B-NUM-DIV | Divisibilidad, MCD y m.c.m. | 12 | 218 | 150 (120/20/10) | 34/43/23 | 69/15/0/16 | 4 | 67 | 100 |
| 7B-NUM-ENT | Números enteros: adición y sustracción | 13 | 256 | 150 (120/20/10) | 39/42/19 | 71/15/12/2 | 4 | 14 | 100 |
| 7B-NUM-FRAC | Fracciones y decimales positivos | 13 | 321 | 150 (120/20/10) | 37/39/24 | 74/9/13/1 | 6 | 45 | 100 |
| 7B-NUM-PORC | Porcentajes | 13 | 323 | 150 (120/20/10) | 32/40/28 | 71/9/9/6 | 8 | 70 | 100 |
| 7B-NUM-POT | Potencias de base 10 | 12 | 278 | 172 (120/42/10) | 36/39/25 | 76/12/3/6 | 6 | 44 | 100 |
| 8B-NUM-ENT | Números enteros: multiplicación y divi | 13 | 242 | 150 (120/20/10) | 36/42/22 | 68/17/6/10 | 5 | 17 | 100 |
| 8B-NUM-PORC | Variaciones porcentuales | 12 | 318 | 150 (120/20/10) | 35/38/27 | 79/6/2/5 | 5 | 54 | 100 |
| 8B-NUM-POT | Potencias de base y exponente natural | 11 | 304 | 150 (120/20/10) | 41/36/24 | 72/13/0/6 | 5 | 69 | 100 |
| 8B-NUM-RAC | Números racionales: multiplicación y d | 8 | 233 | 150 (120/20/10) | 34/40/25 | 73/13/8/4 | 7 | 15 | 100 |
| 8B-NUM-RAIZ | Raíz cuadrada | 12 | 304 | 150 (120/20/10) | 40/39/20 | 60/15/3/12 | 6 | 65 | 100 |
| 1M-NUM-POT | Potencias de base racional y exponente | 13 | 327 | 150 (120/20/10) | 35/40/25 | 79/11/0/6 | 5 | 34 | 100 |
| 1M-NUM-RAC | Números racionales: operatoria y repre | 7 | 224 | 150 (120/20/10) | 32/43/25 | 80/11/0/8 | 5 | 29 | 100 |
| 2M-NUM-LOG | Logaritmos | 12 | 315 | 150 (120/20/10) | 32/41/28 | 81/8/0/3 | 4 | 39 | 100 |
| 2M-NUM-POT | Potencias de exponente racional | 11 | 281 | 150 (120/20/10) | 33/40/27 | 85/5/0/5 | 6 | 52 | 100 |
| 2M-NUM-RAIZ | Raíces enésimas | 13 | 349 | 150 (120/20/10) | 36/37/28 | 78/5/0/3 | 4 | 55 | 100 |
| 2M-NUM-REAL | Números irracionales y reales | 13 | 309 | 150 (120/20/10) | 38/39/23 | 70/5/10/7 | 4 | 44 | 100 |
| 3M-NUM-COMP | Números complejos | 14 | 288 | 150 (120/20/10) | 34/41/24 | 85/5/8/2 | 4 | 14 | 100 |
| 4M-NUM-FIN | Matemática financiera | 14 | 342 | 150 (120/20/10) | 34/38/28 | 85/4/0/2 | 5 | 38 | 100 |

La matriz completa subtema × B/M/A × ítems de cada contenido está en `salida/diagnostico.json` (`por_contenido.<id>.matriz`).

## 5. Lo que este diagnóstico NO comprueba

- Que la respuesta sea matemáticamente correcta: eso lo garantizan los `assert` de los generadores (auditoría de generadores + muestra) y la revisión docente de lo escrito a mano (`verificado: false`).
- Que la habilidad o la dificultad asignadas sean las adecuadas: solo cuenta cuántas están confirmadas por un docente.
- Que el PDF y la app se vean bien: eso lo revisan `validar.py` (comandos LaTeX permitidos) y la vista previa.

