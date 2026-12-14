# Evaluación de las guías teórico-prácticas de 8° básico

Fecha: 2026-12-14 · Rama: `mejoras-guias-8B`

Guías evaluadas: una por eje (Números, Álgebra, Geometría, Datos y azar), armadas con el
mismo tipo de receta que usa el generador web (teórico-práctica, todos los subtemas 8B del eje,
6 ejercicios por subtema, dificultad B-M-A, dos columnas, semilla 1).

Cómo se evaluó: revisiones automáticas de las cuatro guías completas (orden de dificultad,
pares de ejercicios casi iguales, ejercicios de razonamiento, ejemplos con comprobación,
recuadros duplicados, figuras faltantes, texto extraído del PDF) y lectura de páginas de muestra.
No fue una lectura completa página por página. La extensión del PDF, la falta de índice y de
solucionario no se penalizan.

## Notas (escala 1 a 10, antes → después)

| Dimensión | Números | Álgebra | Geometría | Datos y azar |
|---|---|---|---|---|
| 1. Corrección matemática | 9,0 → 9,5 | 9,0 → 9,5 | 9,0 → 9,5 | 9,0 → 9,5 |
| 2. Calidad de las explicaciones | 8,5 → 9,3 | 7,5 → 9,3 | 8,5 → 9,3 | 8,0 → 9,3 |
| 3. Ejemplos resueltos | 7,0 → 9,2 | 6,5 → 9,2 | 7,0 → 9,2 | 7,0 → 9,2 |
| 4. Progresión de aprendizajes | 9,0 → 9,4 | 6,5 → 9,3 | 9,0 → 9,4 | 9,0 → 9,4 |
| 5. Calidad de los ejercicios | 8,0 → 9,2 | 8,0 → 9,1 | 6,5 → 9,2 | 7,0 → 9,3 |
| 6. Desarrollo del razonamiento | 6,5 → 9,1 | 6,5 → 9,1 | 6,5 → 9,2 | 6,5 → 9,4 |
| 7. Adecuación al nivel 8° básico | 8,0 → 9,4 | 8,0 → 9,4 | 8,5 → 9,3 | 8,5 → 9,3 |
| 8. Diseño y presentación | 7,5 → 9,4 | 7,5 → 9,4 | 7,5 → 9,4 | 7,5 → 9,4 |
| 9. Organización | 9,0 → 9,4 | 9,0 → 9,4 | 9,0 → 9,4 | 9,0 → 9,4 |
| **Promedio** | **8,1 → 9,3** | **7,6 → 9,3** | **7,9 → 9,3** | **7,9 → 9,4** |

## Datos de las revisiones automáticas

| Guía | Ejercicios | Razonamiento (antes → después) | Pares casi iguales (antes → después) | Ejemplos con comprobación (antes → después) |
|---|---|---|---|---|
| Números | 336 | 53 → 80 | 14 → 0 | 0 → 66 |
| Álgebra | 192 | 31 → 48 | 6 → 0 | 0 → 39 |
| Geometría | 134 | 21 → 37 | 25 → 0 | 0 → 25 |
| Datos y azar | 72 | 13 → 23 | 10 → 0 | 0 → 12 |

## Principales problemas encontrados

- Ningún ejemplo resuelto traía comprobación; en algunos estaba escrita como un paso más.
- Operatoria algebraica traía un solo ejemplo por subtema y recuadros breves.
- El motor elegía pares de ejercicios del mismo molde (mismo planteamiento con otros números).
- Pocos ejercicios de argumentar, detectar errores o modelar (cerca de 16 %).
- Álgebra salía en orden alfabético de unidades: funciones y función afín antes que operatoria
  y ecuaciones.
- Contenidos que van más allá de 8° sin rótulo de ampliación.
- Encabezado con «Prof.» sin nombre, ordinal «8.o» al extraer el texto, «2.◦» en Datos y «.;»
  entre objetivos.
- En Datos, las instrucciones decían «interpolando» y la teoría solo hablaba de promediar.

## Cambios aplicados

- `teoria_ampliada.json` (8B): campo `comprobacion` en un ejemplo de cada subtema (123
  subtemas); 38 comprobaciones que estaban dentro de los pasos pasaron a ese campo.
- `editorial.py`, `latex.py` y `generador.html`: muestran la comprobación después de la respuesta.
- Operatoria algebraica 8B (OPER-01 a 08): tres ejemplos graduados y recuadros más completos.
- `armar_guia.py`: evita ejercicios del mismo molde en un subtema y reserva un tercio para
  razonamiento cuando el banco lo permite.
- `curriculo/algebra.json`: unidades 8B en orden pedagógico (operatoria, ecuaciones,
  inecuaciones, relaciones y funciones, función afín). Solo se reordenó la lista.
- `teoria.json`: rótulo «(Ampliación)» en raíz de fracciones y decimales, propiedades de la raíz,
  ecuaciones literales y producto cartesiano.
- `modopaes.sty`, `editorial.py`, `latex.py`: sin «Prof.» vacío, ordinal con
  `\textordmasculine`, sin «.;» entre OA.
- Datos 8B: la teoría explica que promediar los datos vecinos se llama interpolar.
- 8 ejercicios nuevos de razonamiento en Datos (conteo y posición), con `verificado: false` y
  revisión pendiente.

## Pendiente

- Revisar y aprobar los 8 ejercicios nuevos de Datos.
- El banco tiene pocas preguntas con figura en Álgebra (16 %) y Geometría (34 %); la regla 18
  pide entre 40 y 60 %.

## Segunda revisión: lectura completa página por página (14-12-2026)

Rama: `revision-completa-8B`. Esta vez se leyeron las cuatro guías completas, en versión docente,
página por página, incluido el solucionario, y después se regeneraron con los arreglos.

### Notas (escala 1 a 10, primera revisión → lectura completa → después de los arreglos)

La lectura completa encontró errores que las revisiones automáticas no veían, por eso la nota
intermedia baja respecto de la primera revisión.

| Dimensión | Números | Álgebra | Geometría | Datos y azar |
|---|---|---|---|---|
| 1. Corrección matemática | 9,5 → 8,8 → 9,5 | 9,5 → 8,0 → 9,4 | 9,5 → 8,6 → 9,2 | 9,5 → 9,3 → 9,4 |
| 2. Calidad de las explicaciones | 9,3 → 9,1 → 9,3 | 9,3 → 8,9 → 9,2 | 9,3 → 9,2 → 9,3 | 9,3 → 9,2 → 9,3 |
| 3. Ejemplos resueltos | 9,2 → 8,9 → 9,3 | 9,2 → 8,8 → 9,2 | 9,2 → 9,1 → 9,2 | 9,2 → 9,1 → 9,2 |
| 4. Progresión de aprendizajes | 9,4 → 9,0 → 9,2 | 9,3 → 9,1 → 9,3 | 9,4 → 9,2 → 9,3 | 9,4 → 9,2 → 9,3 |
| 5. Calidad de los ejercicios | 9,2 → 8,5 → 9,2 | 9,1 → 8,2 → 9,2 | 9,2 → 8,5 → 9,1 | 9,3 → 8,4 → 9,2 |
| 6. Desarrollo del razonamiento | 9,1 → 8,6 → 9,3 | 9,1 → 8,9 → 9,2 | 9,2 → 9,0 → 9,2 | 9,4 → 9,1 → 9,3 |
| 7. Adecuación al nivel 8° básico | 9,4 → 8,9 → 9,1 | 9,4 → 8,7 → 9,3 | 9,3 → 9,2 → 9,3 | 9,3 → 8,8 → 9,2 |
| 8. Diseño y presentación | 9,4 → 8,8 → 9,4 | 9,4 → 8,7 → 9,2 | 9,4 → 8,9 → 9,1 | 9,4 → 9,0 → 9,3 |
| 9. Organización | 9,4 → 9,1 → 9,3 | 9,4 → 8,8 → 9,1 | 9,4 → 9,2 → 9,3 | 9,4 → 9,2 → 9,3 |
| **Promedio** | **9,3 → 8,9 → 9,3** | **9,3 → 8,7 → 9,2** | **9,3 → 8,9 → 9,2** | **9,4 → 9,0 → 9,3** |

### Problemas encontrados y cómo se resolvieron

**Números**
- Los ejercicios del mismo patrón de signos («(−a)·(−b)», «(−a)·b»…) salían varios seguidos:
  se marcaron con `molde: patron-signos` (17 ítems de enteros) y el motor elige uno por grupo.
- Instrucciones genéricas («Resuelve») en 50 ítems: se reemplazaron por instrucciones que dicen
  qué hacer (también en 83 ítems de otros ejes de 8°). Solo se tocaron ítems pendientes.
- Faltaban desafíos: 16 desafíos nuevos (enteros, potencias, raíces, racionales y variación
  porcentual), pendientes de revisión.
- `POT-E169` (aprobado) usa raíz cuadrada antes de verla: se le agregó `requiere: 8B-NUM-RAIZ-02`.
- Cuatro comprobaciones de la teoría ampliada (enteros 1, potencias 3) terminaban con un
  paréntesis suelto: corregido.
- `RAIZ-E391`: «40000» sin separador de miles: ahora «40.000».
- `PORC-E405`: el desafío no era de variación porcentual; ahora compara interés compuesto y simple.
- `POT-E003` (aprobado) es un cuadrado y salía en el tema de cubos: excluido en la receta.

**Álgebra**
- La banda del contenido decía «(8.º básico): OA 6: …»; ahora dice «OA 6 (8.º básico): …»
  (`editorial.py`).
- El tema de ecuaciones con fracciones mostraba dos recuadros con la misma idea («Coeficientes
  fraccionarios» y «Eliminar denominadores»): `editorial.py` ya no repite un recuadro con el
  mismo concepto.
- `ECU-E240`: el resultado no era entero con 79; ahora 78. `ECU-E244` y `ECU-E247`: la
  solución tenía texto de plantilla; ahora explica el error y da la respuesta.
- `AFIN-E830`: la pregunta no traía las rectas a comparar; ahora las incluye.
- Gráfica de función afín: «$2 000» con espacio; ahora «$2.000».
- Excluidos en la receta (aprobados, para que marcelo decida): `ECU-E109` repite el ejemplo
  resuelto; `ECU-E140`, `INEC-E123` e `INEC-E124` dicen «en la ficha» y no hay ficha;
  `ECU-E142` tiene el enunciado roto; `FUN-E167` pide una ecuación cuadrática.

**Geometría**
- `PIT-E322`: desafío reescrito; `PIT-E317` e `ISO-E373`: soluciones corregidas; molde
  `suma-lados-pitagoras` en `PIT-E013`, `E316` y `E317` para que no salgan juntos.
- Excluidos (aprobados): `PRIS-E115`, `E118`, `E122`.

**Datos y azar**
- `POS-E310` y `POS-E312`: la instrucción no hablaba del diagrama de cajón; corregida.
- Excluidos (aprobados): `POS-E030`, `E078`, `E081`, `COMB-E205`, `E209`.

**Herramientas**
- `herramientas/web/forma.py`: los ítems con el mismo `molde` cuentan como un solo grupo.
- `web/prototipo/generador_plantilla.html`: la vista previa muestra fórmulas en `\[…\]` y `\(…\)`.

### Para marcelo (ítems aprobados que no se editaron)

- Excluidos de las guías y por revisar: `8B-ALG-ECU-E109`, `E140`, `E142`, `8B-ALG-INEC-E123`,
  `E124`, `8B-ALG-FUN-E167`, `8B-NUM-POT-E003`, `8B-GEO-PRIS-E115`, `E118`, `E122`,
  `8B-EST-POS-E030`, `E078`, `E081`, `COMB-E205`, `E209`.
- Geometría usa «≈» en resultados exactos en `ISO-E098`, `E316`, `E318`, `E319` y `E321`, y el
  tema 23 da «≈ 1000 m» en la solución 6.
- Varias preguntas SM de `items.json` de álgebra traen la solución de plantilla con «k»; no
  salen en estas guías.
- Solo se agregaron datos que no cambian el ítem: `molde` (enteros y Pitágoras) y `requiere`
  en `POT-E169`.

### Detalles menores que quedan

- Números: tema 22 usa exponentes mayores que 3 (el OA dice «hasta 3»); tema 4 usa división
  antes del tema de división; tema 36 tiene «2200» sin separador.
- Álgebra: los temas 21 y 28 se llaman igual («Imagen y preimagen»); en la figura del ejercicio
  5 del tema 25 la etiqueta B(−1, 0) queda encima de los números del eje.
- Separadores de miles disparejos en algunos ítems aprobados de geometría.

### Ítems nuevos o editados, pendientes de revisión

- Nuevos: `8B-NUM-ENT-E353` a `E357`, `POT-E361` a `E363`, `RAIZ-E392` a `E394`,
  `RAC-E265`, `E266`, `PORC-E403` a `E405`.
- Editados: `8B-ALG-ECU-E240`, `E244`, `E247`, `AFIN-E830`, `8B-GEO-PIT-E317`, `E322`,
  `ISO-E373`, `8B-NUM-RAIZ-E391`, y las instrucciones de los ítems pendientes de 8°.

## Ítems de 8° y guías de alternativas y ejercitación (14-12-2026)

Se revisaron uno por uno los 722 ítems pendientes de 8° (selección múltiple, verdadero o falso y términos
pareados), con revisión de clave, distractores y que haya una sola respuesta válida, además de comprobaciones
automáticas en todo el banco (claves con `sympy`, alternativas repetidas o de igual valor, LaTeX, resoluciones).
Después se compiló el nivel completo (`armar_guia.py nivel 8B --pdf`).

Corregido (64 ítems pendientes, cada uno con nota en `revision.obs`):

- **Dos respuestas válidas:** `8B-ALG-ECU-SM246` (dividir en partes iguales y dividir por $2$ eran lo mismo),
  `8B-GEO-ISO-SM539` («gira en sentido contrario» y «rota en sentido antihorario»), `8B-GEO-PIT-SM234`
  («mitad del lado» y «mitad de la base» en un triángulo equilátero), `8B-GEO-PIT-SM236`, `8B-NUM-RAC-SM233`,
  `8B-NUM-RAC-SM229` (la persona marcaba $0$, que no era opción), y los ítems de conteo con tamaños
  (`8B-EST-COMB-SM233`, `SM240` a `SM242`), donde «suma las opciones» y «suma las ramas» no se distinguían.
  En potencias, «se equivoca al operar los exponentes» también podía describir «confunde la propiedad»: ambas
  quedaron redactadas de forma excluyente.
- **Dato que no calzaba:** `8B-NUM-RAIZ-SM224` (la respuesta marcada no correspondía al error clave).
- **Distractores ajenos al problema** (cajas, Ester, operario, inscripción, semanas, comisión, etc.) cambiados por
  errores propios de cada problema.
- **Formato:** miles con `{.}` (`8B-ALG-ECU-SM250`, `8B-EST-COMB-SM249`, `8B-GEO-PRIS-E377` a `E379`) y
  resoluciones que terminaban antes del resultado (13 ítems).

Para marcelo (ítems aprobados o protegidos; no se tocaron):

- `8B-EST-POS-SM11`, `SM15`, `SM16`, `SM28`, `SM49`: preguntan un porcentaje y tienen a la vez $90\%$ y $90$
  (o equivalentes) como alternativas; un estudiante puede defender las dos.
- `8B-NUM-RAIZ-SM45`: escribe `8.100` y `4.050` sin `{.}`.
- 393 ítems pendientes de selección múltiple no tienen `resolucion_completa`; no es un error (la guía usa la clave),
  pero conviene completarla si se quiere solucionario desarrollado.
