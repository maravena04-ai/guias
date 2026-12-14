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
