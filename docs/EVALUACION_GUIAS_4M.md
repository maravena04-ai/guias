# Evaluación de las guías de 4° medio

## Revisión completa del nivel (14-12-2026)

Se revisaron uno por uno los 363 ítems y los 642 ejercicios pendientes de revisión (los únicos que se pueden
cambiar). El resto del banco está protegido por huellas: se revisó con los mismos controles y sus hallazgos quedan
abajo para marcelo. Cada cambio queda anotado en `revision.obs` del ejercicio o ítem.

### Lo que se corrigió

- **Guías que no se armaban:** el banco de función potencia se detenía en LaTeX por los exponentes escritos como
  caracteres (`x⁴` en el título de una sección). `plantillas/modopaes.sty` ahora reconoce los superíndices
  ⁰ ¹ ⁴ … ⁹, ˣ y ⁿ, igual que ya reconocía ² y ³. Las 24 guías del nivel se arman.
- **Ítems con dos respuestas válidas o sin error real** (binomial):
  - `4M-EST-BIN-SM221`, `SM224` y `SM228`: con $p=\frac12$ un distractor valía lo mismo que la clave. Se cambió
    ese distractor.
  - `SM235`, `SM237` y `SM238` preguntaban por $0$ o por todos los éxitos: ahí el coeficiente binomial vale $1$,
    así que la respuesta «sin coeficiente» era correcta. Ahora piden $1$, $3$ y $2$ éxitos.
  - `SM239`: con $p=\frac12$ intercambiar los exponentes no cambia el valor. Ahora $p=\frac14$.
  - «Olvida los fracasos» repetía «Olvida la probabilidad de fracaso»; `SM233` tenía dos alternativas iguales
    («Supone que todos los valores son igualmente probables» y «Confunde con equiprobable»). `SM259` decía «$10$
    o más caras» en $10$ lanzamientos.
- **Función potencia:** `4M-ALG-POT-SM137` y `SM139` no mostraban las opciones de la pregunta original; ahora sí,
  y sus alternativas describen errores distintos. `SM141` y `SM142` tenían distractores vagos o defendibles.
  En `4M-ALG-POT-E824` el exponente se «deducía» del punto $(1,1)$, que sirve para cualquier $n$: ahora el
  enunciado da $f(2)=\frac14$. Se corrigió también la fábrica (`m4_alg_pot.py`) para que no vuelva a pasar.
- **Funciones trigonométricas:** alternativas sin simplificar ($\frac{6\pi}{2}$, $\frac{4\pi}{2}$,
  $0{,}6666666667$), «hora(s)» y «vuelta(s)», coordenadas sin simplificar en `4M-GEO-FTRIG-E136` y `E143`,
  «$1$ unidades» en `E270`, y la resolución de `SM19` ahora termina en la clave.
- **Matemática financiera:** «baja un $6{,}2\%$» (es $6{,}25\%$) en `4M-NUM-FIN-SM145`; las resoluciones de
  `SM144`, `SM148` y `SM163` terminaban en un valor intermedio que además era un distractor; distractores
  repetidos en `SM141` y `SM142`; redacción y miles en `E372`, `E375` y `E417`.
- **Otros ejercicios:** `4M-EST-BIN-E264` y `E271` (el error descrito no cambiaba el resultado), `E276` (ejemplo
  de «sale 6» para la estatura), `4M-EST-NORM-E318` (con la regla empírica es $2{,}5\%$), `E344` y `E345`
  ($0{,}125$, no $0{,}12$), `4M-GEO-ANAL-E228` y `E231` (el error descrito no daba el valor marcado), paréntesis
  innecesarios como $4+(3)$ en las soluciones de geometría analítica, y preguntas sin opciones en
  `4M-ALG-POT-E811` y `E817`.

### Para marcelo (contenido protegido, sin cambios)

- **Claves:** se recalcularon. No apareció ninguna clave incorrecta en lo protegido.
- 98 ejercicios protegidos (potencia, binomial y normal) nombran una figura o un gráfico que la guía no dibuja.
- «$1$ …s» en `4M-EST-BIN-E182` a `E188` y `4M-EST-NORM-E009`; miles sin `{.}` en `4M-NUM-FIN-E056` y `E109`.
- 545 ítems protegidos de selección múltiple no tienen resolución completa (sí clave y errores).
