# Álgebra 7° básico a 4° medio · estado y lo que falta aprobar

Mismo método que Números: el catálogo son los subtemas de cada ficha del docente, cada sección del banco va a un
subtema y a una actividad, y el contenido queda en `contenido/algebra/<NIVEL>/`. Todo está marcado
`verificado: false` hasta la revisión docente.

## Hecho

| Contenido | Título | OA | Subtemas | Ejercicios del banco original | Ampliación | Total | Ítems | Mezcla % B/M/A |
|---|---|---|---|---|---|---|---|---|
| 7B-ALG-EXPR | Expresiones algebraicas | OA 6 y OA 7 | 7 | 159 | 51 | **210** | 66 | 35/45/20 |
| 7B-ALG-PROP | Razones y proporciones | OA 8 | 7 | 148 | 62 | **210** | 59 | 37/44/19 |
| 8B-ALG-AFIN | Función afín, lineal y constante | OA 10 | 8 | 121 | 89 | **210** | 47 | 35/45/20 |
| 8B-ALG-ECU | Ecuaciones de primer grado | OA 8 | 5 | 142 | 68 | **210** | 56 | 35/45/20 |
| 8B-ALG-FUN | Relaciones y funciones | OA 7 | 6 | 129 | 81 | **210** | 49 | 35/45/20 |
| 8B-ALG-INEC | Inecuaciones lineales | OA 9 | 5 | 124 | 86 | **210** | 49 | 35/45/20 |
| 1M-ALG-FACT | Factorización | OA 3 | 9 | 115 | 95 | **210** | 52 | 34/44/21 |
| 1M-ALG-PNOT | Productos notables | OA 3 | 8 | 138 | 72 | **210** | 52 | 35/45/20 |
| 1M-ALG-RECTA | Ecuación de la recta | OA 5 | 9 | 127 | 83 | **210** | 50 | 35/45/20 |
| 1M-ALG-SIST | Sistemas de ecuaciones lineales | OA 4 | 7 | 86 | 124 | **210** | 50 | 35/45/20 |
| 2M-ALG-ECUAD | Ecuación cuadrática | OA 4 | 10 | 139 | 71 | **210** | 59 | 33/42/25 |
| 2M-ALG-EXP | Cambio porcentual constante | OA 6 | 6 | 96 | 114 | **210** | 58 | 35/45/20 |
| 2M-ALG-FCUAD | Función cuadrática | OA 3 | 11 | 169 | 63 | **232** | 53 | 38/39/23 |
| 2M-ALG-INV | Función inversa | OA 5 | 8 | 151 | 59 | **210** | 61 | 33/43/24 |
| 3M-ALG-FEXP | Función exponencial | OA 3 | 7 | 138 | 72 | **210** | 54 | 35/45/20 |
| 3M-ALG-LOG | Función logarítmica | OA 3 | 8 | 177 | 33 | **210** | 55 | 35/45/20 |
| 4M-ALG-POT | Funciones potencia | OA 3 | 8 | 111 | 99 | **210** | 48 | 35/45/20 |
| **Total** | | | 129 | 2270 | 1322 | **3592** | 918 | |

- **Banco original**: ejercicios de las fichas y guías del docente, más los que armé en la migración.
- **Ampliación**: ejercicios generados con parámetros al azar (semilla fija) y respuesta **calculada** con sympy o
  fracciones, nunca escrita a mano (`herramientas/fabricas/algebra_ampliacion.py` y `amp_*.py`). Son 1.322
  ejercicios en 124 secciones nuevas, al final de cada banco.

Comprobaciones:
- `validar.py`: 0 errores.
- Reglas 8 y 9 en los bancos de Álgebra: 0 avisos. Antes había 85 subtemas con menos de 4 ejercicios en alguna
  dificultad y 14 mezclas fuera del estándar. Ahora todo subtema tiene al menos 5 B, 6 M y 4 A, y cada contenido
  queda dentro de 35/45/20 ± 10.
- Los 17 bancos compilan en PDF.
- No hay enunciados repetidos dentro de un banco (se comparan sin espacios).

## Aprobado en el menú (13-11-2026)

Las 318 tarjetas del menú quedaron aprobadas sin cambios: los 17 OA con su catálogo de subtemas y las 301 secciones
del banco (177 de las fichas y 124 nuevas). Quedó `oa_verificado: true` en los 17 contenidos y `verificado: true` en
los 3.592 ejercicios. Las decisiones están guardadas en `curriculo/aprobaciones/algebra.json`.

## Lo que quedaba por aprobar (los puntos 1, 2 y 4 ya están aprobados)

1. **Ampliación del banco, por sección.** Cada sección nueva sale de un solo modelo: sus ejercicios tienen la misma
   forma y solo cambian los números. Por eso se aprueba el modelo, no ejercicio por ejercicio.
   - Cuaderno: `salida/revision/revision_ampliacion_algebra.pdf`. Muestra las 124 secciones con su subtema,
     actividad, instrucción, cantidad por dificultad y un ejemplo B, M y A con solución, más las casillas «Apruebo» y
     «Corregir».
   - Si marcas «Corregir», se ajusta el modelo y se regeneran todos sus ejercicios.
2. **Catálogo de subtemas**: igual a los subtemas de cada ficha. Tabla completa en `PROPUESTA_ALGEBRA_tablas.md`.
3. **Contenido armado sin ficha tuya**: 4° medio *Funciones potencia* (teoría, banco original e ítems) y los
   ejercicios e ítems que completé donde la ficha tenía pocos.
4. **OA en borrador** (`oa_verificado: false` en los 17). En 3° y 4° medio se usaron los OA de Formación General
   (Decreto 193/2019). Falta confirmar el número del OA de *Funciones potencia*, donde puse OA 3.
5. **Erratas de tus fichas que corregí en los datos**. Solo hay que arreglarlas en tus archivos si los vuelves a usar.
   - 7° *Razones y proporciones*:
     - 9:5 pasa a 9:15.
     - Revisar la fórmula de descomposición en el consecuente.
     - El ejemplo y = 2x pasa a y = x/2.
     - El ejercicio k) no tiene solución.
   - 8° *Ecuaciones*:
     - En el ejemplo 2 va −12x y el resultado es x = −10/11.
     - 20/38 se simplifica a 10/19.
     - Revisar el despeje de a en la ecuación literal.
   - 8° *Inecuaciones*:
     - El ejemplo da x < −10/11, con inversión del signo.
     - El intervalo a ≤ x < b es [a,b[, no ]a,b].
     - El OA citado habla de ángulos y triángulos.
     - Los ejercicios 9 y 10 están repetidos.
   - 8° *Relaciones y funciones*:
     - Donde dice "b y c" sin imagen, son b y d.
     - En "la imagen de 3" corresponde decir preimagen.
   - 1° *Sistemas*:
     - El encabezado dice 3° medio y OA 1, pero es 1° medio, OA 4.
     - Los problemas 2, 5 y 9 dan resultados no enteros.
     - Varios sistemas de reducción y sustitución dan fracciones.
   - 1° *Recta*: el ejercicio 4d es una recta vertical.
   - 2° *Ecuación cuadrática*:
     - 3kx + k = 0 no es cuadrática.
     - El ejercicio j) queda de primer grado.
   - 2° *Función cuadrática*:
     - El encabezado dice "4° Electivo".
     - La pregunta 12 no se entiende.
     - En la pregunta 14 se perdieron las alternativas con fracciones (la respuesta es 5/3).
   - 3° *Guía exponencial*:
     - Hay un `\input{Función logaritmo}` dentro de "Justificación".
     - Usa punto decimal; la guía logarítmica usa coma.
6. **Habilidad de cada ejercicio e ítem**: la asigné por reglas (`habilidad_verificada: false`). En la ampliación,
   los problemas quedan en *Modelar* y las secciones de justificar en *Argumentar*.
7. **Ítems con mezcla de dificultad lejos del estándar** (aviso 9, solo ítems): 1M-FACT, 1M-PNOT, 1M-SIST, 3M-FEXP y
   4M-POT. Se puede equilibrar agregando ítems si lo prefieres.

## Pendiente

- **Teoría**: completé 99 bloques (`herramientas/fabricas/algebra_teoria_complemento.py`): 34 definiciones,
  19 recuadros, 5 explicaciones, 11 resoluciones de problemas y 85 ejemplos nuevos. Ya no queda ningún aviso 7 en
  Álgebra. Aprobado por ti el 13-11-2026 sin cambios (decisiones en `curriculo/aprobaciones/algebra_teoria.json`).
- **Ítems**: agregué 37 ítems de selección múltiple (`herramientas/fabricas/algebra_items_complemento.py`) y ya no
  queda ningún aviso 9 de ítems en Álgebra. Los 955 ítems quedaron aprobados por ti el 13-11-2026 sin cambios
  (`curriculo/aprobaciones/algebra_items.json`). La habilidad de cada ejercicio (punto 6) sigue sin revisar.
- Las 17 guías TP de Álgebra se regeneraron el 13-11-2026 con el banco ampliado, la teoría completa y los ítems
  aprobados.

## Cómo se rehace

```
python3 herramientas/fabricas/algebra_7b.py      # (y 8b, 1m, 2m, 2m_cuad, 3m, 4m): reescriben teoría, banco original e ítems
python3 herramientas/fabricas/algebra_ampliacion.py   # agrega la ampliación al final de cada banco (idempotente)
python3 herramientas/fabricas/algebra_teoria_complemento.py  # completa la teoría (idempotente)
python3 herramientas/fabricas/algebra_items_complemento.py   # equilibra la dificultad de los ítems (idempotente)
python3 herramientas/aprobacion/aplicar_aprobacion_algebra.py  # vuelve a marcar verificado / oa_verificado según tus decisiones
python3 herramientas/validar.py
python3 herramientas/armar_guia.py banco 1M-ALG-SIST --pdf
python3 herramientas/aprobacion/revision_algebra.py --pdf         # cuaderno de aprobación de la ampliación
```

Importante: si se vuelve a correr una fábrica de nivel, hay que correr después `algebra_ampliacion.py`, porque la
fábrica reescribe `ejercicios.json` sin la ampliación.

## Gráficas en los bancos de funciones (encargo del 20-11-2026)

Diagnóstico: en los 9 contenidos de funciones (8B-AFIN, 8B-FUN, 1M-RECTA, 2M-FCUAD, 2M-INV, 2M-EXP, 3M-FEXP, 3M-LOG,
4M-POT) ninguno de los 2.048 ejercicios ni de los 487 ítems traía una gráfica. `algebra_graficos.py` (con el motor
`alg_graficos.py`) agrega, con datos al azar (semilla fija) y respuestas calculadas:

- 138 ítems de selección múltiple con gráfica: leer la gráfica (pendiente, cortes, vértice, asíntota, imagen y
  preimagen, valor inicial y factor), identificar la función a partir de su gráfica y elegir entre cuatro gráficas
  (I a IV).
- 59 ejercicios en 17 secciones nuevas: desarrollo con gráfica (varias preguntas sobre la misma gráfica), problemas en
  contexto con gráfica y ejercicios de construir la gráfica (la solución trae la gráfica correcta).
- La gráfica en la solución de 118 ejercicios existentes que piden graficar, construir la ficha de la función o
  describir sus transformaciones (lista `existentes` de cada contenido). Sus ids se liberaron en `huellas.json`.

Reglas de dibujo (las mismas de Datos y Azar): ningún texto tapa la curva; los números de los ejes que chocarían con
una curva o un punto se omiten; los rótulos de los puntos buscan la posición libre; las fórmulas van en una leyenda
debajo, fuera del gráfico; los puntos que se leen caen en la cuadrícula; el enunciado no repite lo que se lee en la
gráfica. Lo agregado lleva `"origen": "graficos"`, figuras `-Hnnn` y `verificado: true`.

Orden (pedido del docente): en `items.json` los ítems van por tipo, subtema (orden de la ficha) y dificultad B, M, A;
en `ejercicios.json` las secciones van agrupadas por subtema (primero las de la ficha, luego la ampliación y luego las
de gráficas). Los ids y los números de sección no cambian (las aprobaciones los usan); los PDF numeran por posición.
`verificar_graficos.py` comprueba que cada pregunta nueva aparece en el PDF, que cada figura citada está dibujada y
que el orden de los datos y del PDF es el esperado.

```
python3 herramientas/fabricas/algebra_graficos.py        # después de la ampliación y del complemento de ítems
python3 herramientas/figuras_svg.py
python3 herramientas/armar_guia.py items 2M-ALG-FCUAD --pdf   # y banco, para cada contenido
python3 herramientas/fabricas/verificar_graficos.py
```
