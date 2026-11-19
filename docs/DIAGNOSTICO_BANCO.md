# Diagnóstico automático del banco ModoPAESMate

_Generado por `herramientas/diagnostico.py` (solo lectura). Vuelve a generarse en cada lote; los números de este archivo corresponden al commit en que se generó._

**18.123 ejercicios · 3.267 ítems · 66 contenidos · 4 ejes.** Ítems: 2.244 selección múltiple, 825 V/F, 198 términos pareados.

## 1. Resumen de hallazgos

| Indicador | Cantidad | % | Nota |
|---|---:|---:|---|
| Ejercicios sin habilidad | 270 | 1,5 % | Números (origen «equilibrar») |
| Ítems sin habilidad | 0 | 0,0 % | todos los ítems tienen una asignada |
| Ejercicios con habilidad **verificada** por docente | 0 | 0,0 % | asignación automática pendiente de revisar |
| Ítems con habilidad **verificada** por docente | 0 | 0,0 % |  |
| Ejercicios sin `verificado` | 0 | 0,0 % | agregados a mano, pendientes de revisión |
| Ítems sin `verificado` | 0 | 0,0 % |  |
| Aprobados sin huella (no congelados) | 0 | 0,0 % | correr `huellas.py` |
| Ítems sin `resolucion_completa` | 3.267 | 100,0 % | campo nuevo de la Especificación |
| SM con distractor sin error escrito | 0 | 0,0 % |  |
| SM con error genérico («error de cálculo»…) | 22 | 1,0 % | no sirve para retroalimentar |
| SM con dos distractores con el mismo error | 48 | 2,1 % |  |
| SM sin instrucción (enunciado = solo una expresión) | 0 | 0,0 % | redactar instrucción completa |
| SM con alternativas repetidas | 0 | 0,0 % |  |
| V/F sin justificación | 0 | 0,0 % |  |
| Ejercicios sin solución | 0 | 0,0 % |  |
| Problemas nivel A con solución de < 25 caracteres | 98 | 0,5 % | solo resultado, sin desarrollo |
| Registros con señal LaTeX sospechosa | 0 | 0,0 % |  |
| Figuras citadas que no existen | 0 | 0,0 % |  |
| Ejercicios duplicados exactos (mismo contenido) | 0 | 0,0 % |  |

Claves SM: A 579, B 565, C 557, D 543. En el 8 % de los SM la clave es la alternativa más larga (azar ≈ 25 %; por encima de 35 % es una pista).
V/F: False 356, True 469.

## 2. Por eje

| Eje | Cont. | Ejercicios | Ítems | Ítems/100 ej. | B/M/A ej. | Res./Mod./Rep./Arg. ej. | Verificado ej. |
|---|---:|---:|---:|---:|---|---|---:|
| Números | 18 | 5.232 | 1.103 | 21.1 | 35/39/25 | 76/10/4/6 | 100,0 % |
| Álgebra | 17 | 3.849 | 955 | 24.8 | 36/42/22 | 59/13/17/10 | 100,0 % |
| Geometría | 17 | 5.343 | 385 | 7.2 | 36/41/23 | 56/18/18/7 | 100,0 % |
| Datos y azar | 14 | 3.699 | 824 | 22.3 | 35/41/24 | 51/19/23/7 | 100,0 % |

Habilidad de los ítems por formato:

- seleccion_multiple: Representar 208, Resolver problemas 1766, Argumentar 114, Modelar 156
- verdadero_falso: Argumentar 825
- terminos_pareados: Representar 198

Origen de los ejercicios: ampliacion 9076, (generador original) 7430, completar 896, equilibrar 270, banco a mano 7° (dificultad y subtema propuestos) 175, guía teórico-práctica del docente 128, banco a mano 8° (dificultad y subtema propuestos) 100, ficha Función inversa del docente (solución calculada, pendiente de revisión) 48.

## 3. Cobertura curricular

- Subtemas del catálogo **sin ejercicios**: 0
- Subtemas **sin ítems evaluativos**: 17 (4M-EST-NORM-08, 7B-NUM-DIV-02, 7B-NUM-DIV-04, 7B-NUM-DIV-06, 7B-NUM-DIV-07, 7B-NUM-DIV-09, 7B-NUM-DIV-10, 7B-NUM-DIV-11, 7B-NUM-ENT-01, 7B-NUM-ENT-04, 7B-NUM-ENT-06, 7B-NUM-ENT-07, 7B-NUM-ENT-09, 7B-NUM-ENT-10, 7B-NUM-ENT-12, 7B-NUM-POT-06, 8B-NUM-ENT-08)
- Subtemas a los que les falta algún nivel B/M/A: 0
- Contenidos con menos de 40 ítems: 16 — 1M-GEO-SEM (15), 2M-GEO-ESF (15), 2M-GEO-TRIG (15), 3M-GEO-CIRC (15), 4M-GEO-ANAL (15), 1M-GEO-HOM (16), 1M-GEO-CONO (17), 2M-GEO-VEC (17), 8B-GEO-PIT (20), 7B-GEO-CART (21), 8B-GEO-ISO (22), 8B-GEO-PRIS (24), 7B-GEO-CIRC (26), 7B-GEO-AREA (31), 7B-GEO-SEC (32), 7B-GEO-TRI (32)
- Contenidos con la mezcla B/M/A fuera de 35/45/20 ± 10: 2 — 7B-EST-PROB (37/35/28), 3M-EST-DISP (31/33/36)
- Contenidos con poca diversidad de actividades (≤ 3 tipos o una actividad > 60 %): 58 — 7B-ALG-PROP (practica 83 %), 8B-ALG-AFIN (practica 76 %), 8B-ALG-ECU (practica 80 %), 8B-ALG-FUN (practica 75 %), 8B-ALG-INEC (practica 61 %), 1M-ALG-FACT (practica 96 %), 1M-ALG-PNOT (practica 95 %), 1M-ALG-RECTA (practica 68 %), 1M-ALG-SIST (practica 76 %), 2M-ALG-ECUAD (practica 69 %), 2M-ALG-EXP (practica 62 %), 2M-ALG-FCUAD (practica 80 %), 2M-ALG-INV (practica 66 %), 3M-ALG-FEXP (practica 73 %), 3M-ALG-LOG (practica 73 %), 4M-ALG-POT (practica 64 %), 7B-EST-MTC (practica 66 %), 8B-EST-COMB (practica 49 %), 1M-EST-AGRU (practica 66 %), 1M-EST-DOS (representacion 64 %), 2M-EST-COMB (practica 58 %), 2M-EST-VAD (practica 67 %), 3M-EST-COND (practica 43 %), 3M-EST-DISP (practica 88 %), 4M-EST-BIN (practica 67 %), 4M-EST-NORM (practica 62 %), 7B-GEO-AREA (practica 62 %), 7B-GEO-CART (practica 63 %), 7B-GEO-CIRC (practica 73 %), 7B-GEO-SEC (practica 64 %), 8B-GEO-ISO (practica 70 %), 8B-GEO-PIT (practica 78 %), 8B-GEO-PRIS (practica 77 %), 1M-GEO-CONO (practica 82 %), 1M-GEO-HOM (practica 61 %), 1M-GEO-SEM (practica 86 %), 2M-GEO-ESF (practica 80 %), 2M-GEO-TRIG (practica 75 %), 2M-GEO-VEC (practica 78 %), 3M-GEO-CIRC (practica 85 %), 4M-GEO-ANAL (practica 67 %), 7B-NUM-DIV (practica 83 %), 7B-NUM-ENT (practica 65 %), 7B-NUM-FRAC (practica 72 %), 7B-NUM-POT (practica 77 %), 8B-NUM-ENT (practica 69 %), 8B-NUM-PORC (practica 85 %), 8B-NUM-POT (practica 73 %), 8B-NUM-RAC (practica 64 %), 8B-NUM-RAIZ (practica 71 %), 1M-NUM-POT (practica 83 %), 1M-NUM-RAC (practica 80 %), 2M-NUM-LOG (practica 86 %), 2M-NUM-POT (practica 85 %), 2M-NUM-RAIZ (practica 91 %), 2M-NUM-REAL (practica 81 %), 3M-NUM-COMP (practica 85 %), 4M-NUM-FIN (practica 90 %)

## 4. Tabla por contenido

Rep. = % de ejercicios que pertenecen a una plantilla usada 5 veces o más (mismo enunciado, solo cambian los números). Es una señal para revisar, no un error: la práctica de procedimientos necesita repetición.

| Contenido | Título | Subt. | Ej. | Ítems (SM/VF/TP) | B/M/A % | Res/Mod/Rep/Arg % | Act. | Rep. % | Verif. % |
|---|---|---:|---:|---|---|---|---:|---:|---:|
| 7B-ALG-EXPR | Expresiones algebraicas | 7 | 226 | 66 (46/16/4) | 36/43/21 | 53/12/32/3 | 4 | 3 | 100 |
| 7B-ALG-PROP | Razones y proporciones | 7 | 229 | 59 (39/16/4) | 38/41/21 | 59/30/11/0 | 3 | 54 | 100 |
| 8B-ALG-AFIN | Función afín, lineal y constante | 8 | 222 | 47 (27/16/4) | 37/43/20 | 56/14/17/13 | 3 | 18 | 100 |
| 8B-ALG-ECU | Ecuaciones de primer grado | 5 | 225 | 56 (36/16/4) | 35/43/22 | 68/18/12/3 | 3 | 31 | 100 |
| 8B-ALG-FUN | Relaciones y funciones | 6 | 216 | 49 (29/16/4) | 35/45/20 | 52/0/32/16 | 2 | 10 | 100 |
| 8B-ALG-INEC | Inecuaciones lineales | 5 | 217 | 49 (29/16/4) | 36/45/19 | 44/18/18/19 | 4 | 14 | 100 |
| 1M-ALG-FACT | Factorización | 9 | 224 | 57 (37/16/4) | 33/42/25 | 96/2/0/3 | 3 | 47 | 100 |
| 1M-ALG-PNOT | Productos notables | 8 | 218 | 65 (45/16/4) | 35/44/21 | 90/2/5/3 | 3 | 29 | 100 |
| 1M-ALG-RECTA | Ecuación de la recta | 9 | 223 | 50 (30/16/4) | 38/42/20 | 64/1/33/2 | 4 | 21 | 100 |
| 1M-ALG-SIST | Sistemas de ecuaciones lineales | 7 | 222 | 57 (37/16/4) | 36/43/21 | 57/11/0/32 | 4 | 5 | 100 |
| 2M-ALG-ECUAD | Ecuación cuadrática | 10 | 240 | 59 (39/16/4) | 35/38/27 | 72/8/8/12 | 5 | 40 | 100 |
| 2M-ALG-EXP | Cambio porcentual constante | 6 | 212 | 58 (38/16/4) | 35/44/21 | 18/50/25/6 | 3 | 58 | 100 |
| 2M-ALG-FCUAD | Función cuadrática | 11 | 274 | 53 (33/16/4) | 40/35/25 | 69/4/15/12 | 4 | 64 | 100 |
| 2M-ALG-INV | Función inversa | 8 | 238 | 61 (41/16/4) | 32/41/27 | 53/11/26/11 | 4 | 8 | 100 |
| 3M-ALG-FEXP | Función exponencial | 7 | 221 | 61 (41/16/4) | 34/44/22 | 50/24/15/10 | 4 | 17 | 100 |
| 3M-ALG-LOG | Función logarítmica | 8 | 230 | 55 (35/16/4) | 37/43/21 | 55/11/27/7 | 4 | 10 | 100 |
| 4M-ALG-POT | Funciones potencia | 8 | 212 | 53 (33/16/4) | 36/44/20 | 49/14/23/15 | 4 | 16 | 100 |
| 7B-EST-MTC | Medidas de tendencia central y rango | 7 | 267 | 63 (51/10/2) | 35/45/20 | 63/25/5/7 | 3 | 56 | 100 |
| 7B-EST-PROB | Probabilidad experimental y teórica | 7 | 270 | 44 (31/11/2) | 37/35/28 | 62/8/20/10 | 4 | 34 | 100 |
| 7B-EST-TABL | Tablas de frecuencia y gráficos | 9 | 336 | 66 (50/14/2) | 35/45/20 | 25/12/57/6 | 4 | 5 | 100 |
| 8B-EST-COMB | Principio multiplicativo | 6 | 261 | 61 (50/9/2) | 36/44/20 | 49/20/31/0 | 3 | 45 | 100 |
| 8B-EST-POS | Medidas de posición y diagrama de cajó | 6 | 246 | 62 (50/10/2) | 36/43/21 | 45/19/20/17 | 4 | 26 | 100 |
| 1M-EST-AGRU | Datos agrupados en intervalos | 6 | 231 | 58 (47/9/2) | 36/39/25 | 62/0/34/4 | 2 | 21 | 100 |
| 1M-EST-DOS | Tablas de doble entrada y nubes de pun | 6 | 234 | 60 (48/10/2) | 36/43/21 | 16/13/64/7 | 3 | 34 | 100 |
| 1M-EST-PROB | Reglas de la probabilidad y azar | 7 | 264 | 61 (49/10/2) | 31/39/30 | 47/22/27/4 | 4 | 60 | 100 |
| 2M-EST-COMB | Permutaciones y combinaciones | 7 | 282 | 56 (46/8/2) | 35/43/22 | 57/34/0/9 | 2 | 47 | 100 |
| 2M-EST-VAD | Variable aleatoria discreta | 6 | 234 | 59 (47/10/2) | 35/45/20 | 59/16/13/12 | 3 | 46 | 100 |
| 3M-EST-COND | Probabilidad condicional | 7 | 261 | 58 (49/7/2) | 36/37/27 | 32/27/31/10 | 3 | 74 | 100 |
| 3M-EST-DISP | Medidas de dispersión | 7 | 264 | 60 (50/8/2) | 31/33/36 | 82/8/5/5 | 2 | 45 | 100 |
| 4M-EST-BIN | Distribución binomial | 6 | 246 | 57 (46/9/2) | 36/43/21 | 63/25/0/13 | 3 | 74 | 100 |
| 4M-EST-NORM | Distribución normal | 8 | 303 | 59 (48/9/2) | 35/45/20 | 53/33/14/0 | 3 | 33 | 100 |
| 7B-GEO-ANG | Ángulos, rectas paralelas y polígonos | 9 | 516 | 52 (28/19/5) | 35/45/20 | 54/25/17/4 | 5 | 54 | 100 |
| 7B-GEO-AREA | Área y perímetro de figuras planas | 10 | 420 | 31 (19/10/2) | 35/45/20 | 55/19/23/3 | 4 | 39 | 100 |
| 7B-GEO-CART | Plano cartesiano y vectores | 6 | 276 | 21 (13/6/2) | 36/43/21 | 41/16/43/0 | 3 | 29 | 100 |
| 7B-GEO-CIRC | Círculo y circunferencia: perímetro y  | 8 | 342 | 26 (15/9/2) | 38/38/23 | 65/16/19/0 | 3 | 54 | 100 |
| 7B-GEO-SEC | Construcciones y elementos secundarios | 9 | 366 | 32 (20/10/2) | 35/45/20 | 61/21/10/7 | 4 | 46 | 100 |
| 7B-GEO-TRI | Triángulos: clasificación, ángulos y c | 7 | 315 | 32 (17/12/3) | 36/43/21 | 57/16/17/10 | 5 | 41 | 100 |
| 8B-GEO-ISO | Vectores y transformaciones isométrica | 8 | 351 | 22 (12/8/2) | 34/40/26 | 39/19/34/9 | 3 | 27 | 100 |
| 8B-GEO-PIT | Teorema de Pitágoras | 7 | 315 | 20 (12/6/2) | 36/40/24 | 65/13/9/12 | 3 | 60 | 100 |
| 8B-GEO-PRIS | Área y volumen de prismas y cilindros | 8 | 342 | 24 (13/9/2) | 36/44/21 | 64/23/13/0 | 2 | 44 | 100 |
| 1M-GEO-CONO | Pirámide y cono | 6 | 255 | 17 (10/6/1) | 32/40/28 | 71/18/11/0 | 2 | 64 | 100 |
| 1M-GEO-HOM | Homotecia | 6 | 255 | 16 (9/6/1) | 37/42/22 | 44/16/34/5 | 3 | 56 | 100 |
| 1M-GEO-SEM | Semejanza y Teorema de Tales | 7 | 288 | 15 (9/5/1) | 38/40/23 | 53/14/5/28 | 2 | 59 | 100 |
| 2M-GEO-ESF | Esfera | 5 | 210 | 15 (9/5/1) | 35/36/29 | 66/20/7/7 | 2 | 62 | 100 |
| 2M-GEO-TRIG | Razones trigonométricas | 7 | 294 | 15 (9/5/1) | 37/37/26 | 54/15/20/12 | 3 | 51 | 100 |
| 2M-GEO-VEC | Vectores: operaciones y combinación li | 8 | 336 | 17 (11/5/1) | 38/38/23 | 53/13/26/8 | 3 | 30 | 100 |
| 3M-GEO-CIRC | Ángulos y relaciones métricas en la ci | 6 | 252 | 15 (9/5/1) | 36/42/21 | 63/15/0/22 | 2 | 59 | 100 |
| 4M-GEO-ANAL | Geometría analítica: distancia, punto  | 5 | 210 | 15 (9/5/1) | 37/40/22 | 60/20/20/0 | 3 | 29 | 100 |
| 7B-NUM-DIV | Divisibilidad, MCD y m.c.m. | 12 | 218 | 58 (38/16/4) | 34/43/23 | 69/15/0/16 | 4 | 67 | 100 |
| 7B-NUM-ENT | Números enteros: adición y sustracción | 13 | 256 | 58 (38/16/4) | 38/39/23 | 71/15/12/2 | 4 | 14 | 100 |
| 7B-NUM-FRAC | Fracciones y decimales positivos | 13 | 321 | 58 (38/16/4) | 37/36/26 | 74/9/13/1 | 6 | 45 | 100 |
| 7B-NUM-PORC | Porcentajes | 13 | 323 | 58 (38/16/4) | 32/40/28 | 71/9/9/6 | 8 | 70 | 100 |
| 7B-NUM-POT | Potencias de base 10 | 12 | 278 | 58 (38/16/4) | 36/39/25 | 76/12/3/6 | 6 | 44 | 100 |
| 8B-NUM-ENT | Números enteros: multiplicación y divi | 13 | 242 | 64 (44/16/4) | 38/39/23 | 68/17/6/10 | 5 | 17 | 100 |
| 8B-NUM-PORC | Variaciones porcentuales | 12 | 318 | 58 (38/16/4) | 35/38/27 | 79/6/2/5 | 5 | 54 | 100 |
| 8B-NUM-POT | Potencias de base y exponente natural | 11 | 304 | 58 (38/16/4) | 41/36/24 | 72/13/0/6 | 5 | 69 | 100 |
| 8B-NUM-RAC | Números racionales: multiplicación y d | 8 | 233 | 58 (38/16/4) | 34/40/25 | 73/13/8/4 | 7 | 15 | 100 |
| 8B-NUM-RAIZ | Raíz cuadrada | 12 | 304 | 63 (43/16/4) | 40/39/20 | 60/15/3/12 | 6 | 65 | 100 |
| 1M-NUM-POT | Potencias de base racional y exponente | 13 | 327 | 62 (42/16/4) | 35/40/25 | 79/11/0/6 | 5 | 34 | 100 |
| 1M-NUM-RAC | Números racionales: operatoria y repre | 7 | 224 | 72 (52/16/4) | 32/43/25 | 80/11/0/8 | 5 | 29 | 100 |
| 2M-NUM-LOG | Logaritmos | 12 | 315 | 63 (43/16/4) | 32/41/28 | 81/8/0/3 | 4 | 39 | 100 |
| 2M-NUM-POT | Potencias de exponente racional | 11 | 281 | 65 (45/16/4) | 33/40/27 | 85/5/0/5 | 6 | 52 | 100 |
| 2M-NUM-RAIZ | Raíces enésimas | 13 | 349 | 63 (43/16/4) | 36/37/28 | 78/5/0/3 | 4 | 55 | 100 |
| 2M-NUM-REAL | Números irracionales y reales | 13 | 309 | 61 (41/16/4) | 38/39/23 | 70/5/10/7 | 4 | 44 | 100 |
| 3M-NUM-COMP | Números complejos | 14 | 288 | 63 (43/16/4) | 34/41/24 | 85/5/8/2 | 4 | 14 | 100 |
| 4M-NUM-FIN | Matemática financiera | 14 | 342 | 63 (43/16/4) | 34/38/28 | 85/4/0/2 | 5 | 38 | 100 |

La matriz completa subtema × B/M/A × ítems de cada contenido está en `salida/diagnostico.json` (`por_contenido.<id>.matriz`).

## 5. Lo que este diagnóstico NO comprueba

- Que la respuesta sea matemáticamente correcta: eso lo garantizan los `assert` de los generadores (auditoría de generadores + muestra) y la revisión docente de lo escrito a mano (`verificado: false`).
- Que la habilidad o la dificultad asignadas sean las adecuadas: solo cuenta cuántas están confirmadas por un docente.
- Que el PDF y la app se vean bien: eso lo revisan `validar.py` (comandos LaTeX permitidos) y la vista previa.

