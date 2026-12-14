# Revisión de las guías teórico-prácticas de 7° básico

Fecha: 2026-12-14 · Ramas: `mejoras-guias-7B` (PR #63, unido) y `revision-7B-lectura` (segunda lectura)

## Alcance y advertencia

Se leyeron completas, página por página, las cuatro guías de 7° (Números, Álgebra, Geometría,
Datos y azar), armadas con las recetas `recetas/guia_tp_7B_*.json`. La lectura se hizo sobre la
versión del repositorio anterior a los PR #58 y #59, que después agregaron 117 ejercicios a 7° y
fijaron los puestos de los ejercicios de cada tema. Con esos cambios, más de la mitad de los
ejercicios que eligen hoy las recetas son distintos a los leídos (Números 219 de 380, Álgebra 81
de 140, Geometría 108 de 298, Datos 88 de 140). Las correcciones de esta rama se aplican sobre
la versión actual (`validar.py`: ERRORES 0), pero las notas de abajo valen para lo leído, no
para los ejercicios nuevos.

## Notas de la versión leída (escala 1 a 10)

| | Números | Álgebra | Geometría | Datos y azar |
|---|---|---|---|---|
| Antes de los arreglos | 8,8 | 8,7 | 8,9 | 8,9 |

Las dimensiones más bajas fueron calidad de los ejercicios (8,2 a 8,6) y corrección (8,4 a 9,0).

## Cambios aplicados

- `herramientas/latex.py`: «''» después de un número se deja como segundos (40°30'15''), no como
  comilla de cierre; «de \ro{el …}» se escribe «del \ro{…}».
- `herramientas/editorial.py`: un OA compartido por varios contenidos se nombra una vez en el
  recuadro de objetivos; la banda no repite el nivel cuando el OA ya lo dice («OA 1 (6° básico)»)
  y con un solo OA dice «OA 9 (7.º básico): …». La banda es el mismo código que en la rama de 8°.
- Ítems rechazados: `7B-NUM-ENT-E317`, `7B-EST-TABL-E093`.
- Ítems pendientes corregidos: `7B-NUM-POT-E306`, `E350`, `E367`, `7B-NUM-FRAC-E384`,
  `7B-NUM-DIV-E320`, `E321`, `7B-EST-PROB-E290`, `E293`, `E294`, `7B-EST-MTC-E322`, `E323`,
  `E324`, `E342`, `7B-ALG-ECU-E111`, `E218`, `7B-GEO-CIRC-E368`, `E379`, `E380`,
  `7B-GEO-TRI-E360` (separador de miles).
- Ítems aprobados con errores de redacción: no se editan; se agregan copias corregidas
  (pendientes) y el original queda para marcelo: `7B-EST-TABL-E021`, `E022`, `E033`, `E034`,
  `E143`, `E147`, `E149`, `E157`, `E159`, `7B-NUM-FRAC-E275`, `7B-NUM-ENT-E251`,
  `7B-ALG-PROP-E224`, `E225`, `7B-ALG-EXPR-E250`. Las copias llevan en `revision.obs` el código
  del original.
- Teoría ampliada de ecuaciones 7B y gráficas de coordenadas 7B: correcciones de texto.
- Recetas `recetas/guia_tp_7B_*.json` con `excluir` (en Números, además, `7B-NUM-ENT-E168` y
  `E271`).

## Segunda lectura: versión actual de main (con los PR #58, #59 y #63)

Se volvieron a leer completas las cuatro guías armadas desde main con las recetas
`recetas/guia_tp_7B_*.json`, incluidos todos los ejercicios que entraron con los PR #58 y #59
(Números 159 páginas, Álgebra 58, Geometría 194, Datos y azar 90, versión docente). Se revisó
cada cálculo y se revisó el PDF con búsqueda de símbolos sueltos y del registro de LaTeX.

| | Números | Álgebra | Geometría | Datos y azar |
|---|---|---|---|---|
| Versión actual antes de esta rama | 8,8 | 8,8 | 8,6 | 9,0 |
| Después de esta rama | 9,2 | 9,2 | 9,2 | 9,3 |

No se encontraron respuestas matemáticamente erradas. Lo que bajaba la nota:

- **Razonamiento del estudiante mal redactado (16 ejercicios):** en «Explica por qué el
  razonamiento del estudiante es incorrecto…», la cita «Su razonamiento fue: «…»» traía la
  descripción del error en tercera persona («resta sin signo», «no divide») y la solución la
  repetía. Ahora la cita es lo que el estudiante pensó, en primera persona, y la solución explica
  el error con el cálculo: `7B-GEO-CIRC-E391`, `E392`, `E394`, `7B-GEO-AREA-E471`,
  `7B-GEO-ANG-E563`, `E571`, `7B-GEO-CART-E320`, `7B-GEO-SEC-E410`, `E415`, `E416`, `E417`,
  `E418`, `7B-GEO-TRI-E368`, `7B-EST-TABL-E913`, `7B-EST-PROB-E352`, `7B-NUM-POT-E389`,
  `7B-NUM-PORC-E455`, `7B-ALG-PROP-E293`, `E294`.
- **«Desafíos» que eran un cálculo directo (7):** se reescribieron como desafíos reales
  (problema abierto, en contexto o con canje): `7B-NUM-ENT-E343`, `E344`, `7B-NUM-FRAC-E413`,
  `E414`, `7B-NUM-DIV-E396`, `7B-NUM-PORC-E448`, `7B-GEO-ANG-E570`.
- **Soluciones con texto repetido o confuso:** `7B-NUM-DIV-E301` («Hay $1$ impares»),
  `7B-ALG-ECU-E001`, `E135`, `7B-ALG-PROP-E254` (la explicación del error no correspondía),
  `7B-EST-PROB-E324`, `7B-ALG-EXPR-E274` (ahora muestra el cálculo).
- **Separador de miles:** `7B-ALG-ECU-E118`, `E121`, `7B-GEO-CIRC-E376`.
- **Error de LaTeX:** un salto de línea `\\` justo después de una figura centrada daba «There's no
  line here to end» (7 veces en Geometría, 1 en Números). `herramientas/latex.py` ahora lo quita.
  Las cuatro guías compilan sin errores.

Todos los ejercicios editados estaban `pendiente` y siguen así; cada uno lleva en
`revision.obs` la nota «Revisión de 7° (14-12-2026): …».

Queda como nota de calidad, sin cambio: los ejercicios «Explica qué error cometió el estudiante»
tienen soluciones cortas («Suma los valores absolutos», «Calcula la media»), correctas pero
breves para la versión docente. Fuera de las guías hay más ejercicios de 7° con la cita en
tercera persona; no se tocaron porque las recetas no los eligen.

## Pendiente

- Revisión de marcelo de los ítems pendientes y de los originales aprobados listados arriba.

## Revisión del banco completo de 7° (14-12-2026)

Se revisaron los ejercicios e ítems de 7° que no salen en las guías actuales, para que las guías nuevas que arme el
generador no traigan errores. Solo se cambiaron ítems en estado `pendiente` y fuera de `curriculo/huellas.json`; cada
cambio dejó una nota en `revision.obs`.

- **Razonamientos de estudiantes:** reescritos en primera persona y con una explicación real del error (CIRC, AREA,
  ANG, TRI, PORC, ECU, EXPR, PROP).
- **Falsos desafíos:** ejercicios marcados como desafío o dificultad A que eran un cálculo directo pasan a dificultad M
  (EXPR, PROP, ENT, FRAC, POT, PORC, ECU, CART).
- **Notación:** separador de miles `{.}` en números de 5 o más cifras, resultados repetidos («$=18$ $=18$») unidos en
  una sola expresión, fracciones escritas dos veces en la solución, espacios sobrantes al inicio.
- **Redacción:** concordancia y artículos («estudiantes del club», «a 1 unidad»), orden de las operaciones en
  «pienso un número…», referencia a un diagrama que no se muestra.

Quedan con errores menores ítems aprobados o protegidos por huella (por ejemplo, el formato de números en algunos
ítems de TABL y POT). No se tocaron: marcelo puede revisarlos y liberarlos si quiere corregirlos.

## Ítems de 7° y guías de alternativas y ejercitación (14-12-2026)

Las guías de alternativas usan `items.json` y las de ejercitación usan `ejercicios.json`. Se revisaron los 3.458 ítems
de 7° (2.936 de selección múltiple, 358 de verdadero o falso y 164 de términos pareados):

- **Revisión automática:** que la clave exista, que no haya dos alternativas iguales ni con el mismo valor, que cada
  distractor tenga su error descrito, que los pareados no repitan letras y que el LaTeX esté completo. Las preguntas de
  cálculo y de ecuaciones se resolvieron con código y se comparó el resultado con la clave: no hubo claves erradas.
- **Lectura de los 498 ítems pendientes que no salen en las guías:** 19 corregidos. Dos preguntas de números primos
  admitían dos respuestas («entre 71 y 80» ahora dice «ambos incluidos»). Dos ítems tenían dos alternativas que decían lo
  mismo. Dos respuestas de estudiante no calzaban con el error descrito, y un distractor era de otro problema. También
  se completaron resoluciones que terminaban antes del resultado.
- **Compilación:** se armaron y compilaron las 68 fichas, bancos e ítems de 7° (`armar_guia.py nivel 7B --pdf`), sin
  errores. Se arreglaron dos fallas del motor: una sección sin ejercicios dejaba la lista vacía, y una solución con
  `\ro{$…$}` dentro de una fórmula rompía la compilación.

Para marcelo (ítems protegidos, no se tocaron): `7B-GEO-ANG-SM07` tiene dos alternativas con el mismo valor
($45{,}3^\circ$ y $45{,}30^\circ$); `7B-NUM-ENT-SM39` tiene $15$ y $+15$; `7B-NUM-POT-E265` dice «El radio… Escríbela»;
`7B-NUM-POT-E094` usa `\ro{$…$}` dentro de una fórmula (el motor ya lo corrige al compilar).
