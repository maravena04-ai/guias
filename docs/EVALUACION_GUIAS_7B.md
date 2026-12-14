# Revisión de las guías teórico-prácticas de 7° básico

Fecha: 2026-12-14 · Rama: `mejoras-guias-7B`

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

## Pendiente

- Leer los ejercicios que entraron con los PR #58 y #59 y dar notas sobre la versión actual.
- Revisión de marcelo de los ítems pendientes y de los originales aprobados listados arriba.
