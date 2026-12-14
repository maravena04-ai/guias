# Evaluación de las guías de 2° medio

## Revisión completa del nivel (14-12-2026)

Todo el contenido de 2° medio está aprobado o protegido por huellas (4.412 ejercicios y 2.731 ítems; 1 ejercicio y
6 ítems rechazados, que no salen en las guías). Por la regla de huellas no se cambió ningún texto: se revisó y se
dejan aquí los hallazgos para marcelo.

- **Compilación:** el banco de números reales no se armaba. Escribía `\,\%` dentro de una fórmula y el español de
  LaTeX ya pone ese espacio, lo que daba el error «Incompatible glue units». Se corrigió en el motor
  (`herramientas/latex.py`, función `tx`), sin tocar el contenido; también sirve para el banco de 4° medio que usa
  la misma escritura. Ahora `armar_guia.py nivel 2M --pdf` arma las 52 guías (fichas teórico-prácticas, bancos de
  ejercitación e ítems de alternativas) sin errores.
- **Claves:** se recalcularon con `sympy` las claves de selección múltiple verificables. No apareció ninguna clave
  incorrecta: `2M-NUM-RAIZ-SM31` y `SM32` piden aproximaciones y `2M-ALG-EXP-SM70` y `SM120` se leen del gráfico.
  Las alternativas que parecían repetidas (`2M-ALG-INV-SM15`, `SM37`, `SM90`, `SM95`, `2M-NUM-LOG-SM213`) son
  distintas.
- **Para marcelo, solo forma:**
  - Enunciados que nombran una tabla o un gráfico que no se dibuja (el dato va en el texto, así que se pueden
    resolver): `2M-ALG-EXP-E037` a `E040` y `E077` a `E080`, `2M-ALG-FCUAD-E941` a `E952`, `2M-ALG-INV-E104` a
    `E119`, `E159` a `E165` y `E809`, `2M-EST-VAD-E154` a `E161`, `2M-GEO-ESF-E007`, `2M-GEO-VEC-E107`, y los ítems
    `2M-ALG-EXP-VF10`, `2M-ALG-INV-SM25`, `SM26`, `SM219` y `SM222`.
  - «$1$ casos» en `2M-EST-VAD-E155` y `E156`.
  - Miles sin `{.}` en `2M-ALG-EXP-E851`, `E873`, `E877`, `E884`, `E886`, `E889`, `E891`, `E893`,
    `2M-ALG-INV-E886` a `E888` y `2M-NUM-POT-E212`.
  - Resoluciones de ítems que terminan en un valor intermedio y no en la clave: `2M-ALG-FCUAD-SM296`, `SM299`,
    `2M-ALG-INV-SM258`, `2M-EST-VAD-SM240`, `2M-EST-COMB-SM267`, `2M-NUM-LOG-SM275`, `SM278`, `SM283`,
    `2M-NUM-POT-SM273` y `2M-NUM-RAIZ-SM299`. La clave es correcta; solo la explicación queda corta.
  - Nueve desafíos con una solución de una sola línea (`2M-NUM-LOG-E039`, `E150`, `2M-NUM-POT-E040`, `E088`, entre
    otros); valdría la pena desarrollarlos más.
