# Evaluación de las guías de 3° medio

## Revisión completa del nivel (14-12-2026)

Se revisaron uno por uno los 215 ítems y los 445 ejercicios pendientes de revisión (los únicos que se pueden
cambiar). El resto del banco está protegido por huellas: se revisó con los mismos controles y sus hallazgos quedan
abajo para marcelo. Cada cambio queda anotado en `revision.obs` del ejercicio o ítem.

### Lo que se corrigió

- **Error de escritura en modelos exponenciales:** `3M-ALG-FEXP-E867` a `E869` mostraban $f(x)=22^x$ y
  $f(x)=32^x$ donde debía decir $2\cdot2^x$ y $3\cdot2^x$; en `E868` y `E869` era además la respuesta.
- **Ítems con más de una alternativa defendible** (19 ítems):
  - División de complejos (`3M-NUM-COMP-SM139` a `SM142`): «Multiplica en vez de dividir» y «Multiplica por el
    conjugado mal» describían el mismo error. Ahora la clave dice qué hizo el estudiante («Amplifica por el
    denominador en vez de por su conjugado» o «Da el conjugado del resultado») y no quedan alternativas repetidas.
    `SM138` ofrecía un error que también daba el valor marcado.
  - `3M-ALG-FEXP-SM249`: «Error de signo» y «Olvida el signo» eran casi iguales. `SM250`: «Subestima el
    crecimiento» también explicaba la respuesta marcada.
  - Distractores ajenos a la pregunta («Da la ordenada del corte», «Ve solo uno de los puntos de corte», «Da la
    producción de B», «Es correcta (potencia)», «Triplica dos veces», entre otros) cambiados por errores
    plausibles en `3M-ALG-FEXP-SM243`, `SM248`, `3M-ALG-LOG-SM256`, `SM259`, `SM265`, `SM266`, `SM268` y
    `3M-EST-COND-SM220`, `SM221`.
  - Forma: `3M-EST-COND-SM231` escribía $\$-300$ (ahora $-\$300$) y `SM222` tenía doble punto.
    `3M-NUM-COMP-SM155` ahora termina su resolución en la clave.
- **Ejercicios** (35): miles con `{.}` en las soluciones, respuesta marcada en rojo en 14 soluciones que no la
  tenían, «$1$ blancas/negras» en `3M-EST-COND-E295` y `E300`, el mismo ajuste de errores de división en
  `3M-NUM-COMP-E326`, `E327`, `E330`, `E335`, `E331` (doble punto), `3M-GEO-CIRC-E264` (el error descrito no daba
  el valor marcado), `E256` (raíz simplificada) y la pregunta b de `3M-ALG-FEXP-E838` (las dos curvas son
  crecientes).

### Para marcelo (contenido protegido, sin cambios)

- **Claves:** se recalcularon con `sympy`. No apareció ninguna clave incorrecta en lo protegido.
- Enunciados que nombran «el plano» sin dibujarlo (el dato va en el texto): `3M-NUM-COMP-E038` a `E042`, `E135`
  a `E142` y `E168` a `E176`; y el ítem `3M-ALG-FEXP-SM202`.
- Miles sin `{.}` en `3M-ALG-FEXP-E052` y `3M-ALG-LOG-E027`; «$1$ …s» en `3M-ALG-LOG-E216` y `3M-EST-DISP-E178`.
- Desafíos con solución de una sola línea: `3M-NUM-COMP-E121` a `E125`.
- 768 ítems protegidos de selección múltiple no tienen resolución completa (sí clave y errores).
