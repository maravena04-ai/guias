# Propuesta para 7° básico: decisiones docentes (tareas [Tú])

Noviembre 2026. Todo lo técnico del plan está aplicado a 7°. Las decisiones docentes quedaron tomadas como **propuesta**,
ya cargadas en los datos para que el sistema funcione de punta a punta. Para corregir una, se edita el dato
(ver "Cómo corregir") y se vuelve a validar. Las tablas completas, subtema por subtema, están en `PROPUESTA_7B_tablas.md`.

## Resultado técnico

- Los PDF regenerados desde los JSON coinciden con los de la v6: 22 de 23 documentos de 7° tienen exactamente el mismo
  texto y número de páginas. El único distinto es el banco de ítems de fracciones (versión docente), y solo por las 13
  etiquetas de subtema corregidas (decisión 4).
- `validar.py`: 0 errores, 99 avisos de cobertura (38 de teoría, 59 de ejercicios por subtema y dificultad, 2 de mezcla).
- 7° en datos: 5 contenidos, 63 subtemas, 63 bloques de teoría, 687 ejercicios de banco, 290 ítems y 77 figuras SVG.

## Decisiones propuestas

1. **Catálogo de subtemas = subtemas de la ficha (1.1 y 1.4).** Cada subtema de la ficha es un subtema del catálogo,
   incluido el bloque final "Resolución de problemas". Así la teoría, el banco y los ítems usan el mismo código. En
   fracciones pasa de 9 a 13 subtemas: "Amplificación y simplificación" queda como dos subtemas (02 y 03), y se suman
   representaciones, operaciones con decimales, operaciones combinadas y resolución de problemas. Alternativa: agrupar
   subtemas, pero entonces un subtema tendría dos bloques de teoría.
2. **Sección del banco → subtema y actividad (1.2).** 46 secciones de los bancos de fracciones, porcentajes y potencias
   (y las 10 del banco de enteros escrito a mano). Las secciones que son un solo tema van completas a un subtema. Las
   mezcladas ("Detecta y corrige el error", "Número que falta", "Comparación y producto en notación científica",
   "Fracciones equivalentes", etc.) se asignaron ejercicio por ejercicio: 122 ejercicios.
3. **Lista de actividades (1.3).** Las 8 del plan, sin cambios. Reglas aplicadas: un ejercicio con `\square` es
   "número que falta" y uno con `\desafio` es "desafío", aunque esté en otra sección. Revisar: las 8 tablas
   "Completa la tabla" de porcentajes quedaron como número que falta.
4. **Etiquetas de ítems (1.5).** Con el catálogo de la decisión 1, en 7° solo 13 ítems de fracciones no calzaban:
   "Fracciones y decimales" (6) pasa a "Fracciones y decimales finitos", y "Amplificación y simplificación" (7) se separó
   ítem por ítem entre amplificación (4) y simplificación (3). Los otros desajustes que contaba el plan eran contra el
   catálogo antiguo, y desaparecen con la decisión 1.
5. **Divisibilidad 7° = nivelación.** Queda marcada `nivelacion: true` (fase C, línea enteros). No tiene celda en la
   progresión y el validador lo informa sin marcarlo como error.
6. **Reales 2° medio (1.7): línea "Irracionales y reales", fase C.** Ya aplicado en el catálogo, porque el validador
   necesita una sola línea principal.
7. **Enteros 1° medio (1.6) y cambio porcentual 2° medio (3.3)** no se registraron. El validador los lista como celdas
   de la progresión sin contenido. Recomendación para 1.6: un subtema de 1M-NUM-RAC ("Operatoria combinada con enteros"),
   porque la celda dice "dentro de los racionales".
8. **Banco de enteros 7° escrito a mano (3.2).** Pasado a datos: secciones 1 a 8 a enteros (125 ejercicios) y 9 y 10 a
   divisibilidad (50), lo que deja un primer banco de divisibilidad (3.1). El subtema salió por palabras clave y la
   **dificultad por posición dentro de la sección** (primer 40 % B, siguiente 40 % M, último 20 % A). Eso es una
   aproximación que hay que revisar: por ejemplo, los 5 ejercicios de "término desconocido" quedaron todos en A por estar
   al final de su sección. Todos quedan con `verificado: false`.
9. **Ejemplos y ejercicios de la ficha.** Los ejemplos de la ficha no separan enunciado y resolución, así que el texto
   completo quedó en `enunciado` y `resolucion` va vacía. Los 8 a 10 ejercicios de cada subtema de la ficha quedaron
   dentro del bloque de teoría (para reproducir la ficha), no en `ejercicios.json`, porque no tienen dificultad. Si
   prefieres que cuenten como banco, hay que darles dificultad.
10. **Comandos propios nuevos:** `\desafio` (marca de desafío) y `\cuadrorespuesta` (recuadro de respuesta) se agregaron
    a la lista permitida, porque ya se usan. La web tendrá que definirlos.
11. **Tablas como figuras.** 6 tablas (criterios de divisibilidad, tabla de valor posicional, etc.) quedaron como figuras
    SVG. Más adelante conviene pasarlas a tablas de datos, que se leen mejor en el teléfono.
12. **Verificado.** Todo lo que viene de las fábricas quedó `verificado: true` (el motor calcula la respuesta o un
    `assert` la comprueba). Lo escrito a mano, `false`.

## Lo que el validador encontró (fase 3)

- Subtemas sin ningún ejercicio de banco: enteros (propiedades de la adición, sustracción como variación, varios
  términos), divisibilidad (6 de 12: pares e impares, criterios por 4, 6 y 8, criba, divisores y múltiplos comunes,
  MCD y m.c.m. con factores primos, primos entre sí) y porcentajes (porcentajes de referencia).
- 59 subtemas tienen menos de 4 ejercicios en alguna dificultad. Lo más frecuente: faltan ejercicios A en los subtemas
  de cálculo y faltan B en los de problemas.
- Mezcla: porcentajes tiene 55 % M en el banco y potencias 49 % B (meta 45 % y 35 %).
- **"Cambiar una pregunta" casi no tiene reemplazos en los ítems:** con 38 de selección múltiple repartidas en 12 o 13
  subtemas, hay 1 o 2 por subtema y dificultad. `armar_guia.py cambiar` ofrece entonces el mismo subtema con otra
  dificultad. Para que la función sirva en la app, cada subtema necesita al menos 3 o 4 ítems por dificultad.
- `destacados.py` acepta un solo recuadro por subtema: un segundo recuadro para el mismo subtema nunca se imprimía.
  En los datos ya se pueden poner varios.

## Cómo corregir

- Un subtema, actividad o dificultad de un ejercicio o ítem: se edita en `contenido/numeros/7B/<tema>/ejercicios.json`
  o `items.json` y se corre `python3 herramientas/validar.py`.
- El nombre de un subtema: en `curriculo/numeros.json` (el código no cambia).
- Separar o juntar subtemas: se edita el catálogo y luego los registros que lo usan; el validador avisa si queda alguno
  apuntando a un código que no existe.
