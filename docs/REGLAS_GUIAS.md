# Reglas de las guías de la plataforma

Reglas que sigue el motor (`herramientas/armar_guia.py receta`) al armar una guía con hoja de establecimiento
(teórico-prácticas, evaluaciones, tickets, talleres y alternativas). Cada regla dice dónde está en el código. Cuando el
docente pida un cambio de formato, se agrega aquí como regla nueva y se aplica a todas las guías, no a una sola.

## Encabezado y portada

1. **Encabezado.** Logo del establecimiento a la izquierda; nombre del establecimiento y «Prof. …» a la derecha.
   No lleva la línea de nivel y tema. (`plantillas/modopaes.sty`, `\datoshoja`)
2. **Título.** El que escribe el docente en la receta (`titulo`), en la banda de color. Para una evaluación por eje
   basta el nombre del eje, por ejemplo «Geometría».
3. **Color.** `color` de la receta: `eje` (color de cada eje, por defecto), `gris` (fotocopia) o un `#RRGGBB`
   institucional. (`latex.colores_tex`) En las guías de alternativas también se aceptan varios colores institucionales
   (ver regla 14).
4. **Logo.** `hoja.logo` con la ruta de la imagen. Si el archivo no existe, la guía sale sin logo.

## Objetivo y Bases Curriculares

5. **Objetivo breve (pruebas, tickets, alternativas y talleres).** Una oración desde los contenidos, no desde cada
   temática: «Resolver ejercicios y problemas de …». Si la receta trae `objetivo`, se usa el del docente.
   (`editorial.objetivo_breve`)
6. **Bases Curriculares en una línea.** Número de cada OA con su resumen (`oa_resumen` del catálogo), y el nivel
   entre paréntesis si la guía mezcla niveles. Si la receta trae `oa`, se usa el del docente. (`editorial.bases_breve`)
   Las guías teórico-prácticas mantienen su recuadro con viñetas de logros.

## Espacio para responder

7. **El espacio se anticipa a la respuesta.** El motor conoce la solución de cada ejercicio y deja solo el espacio
   que se necesita para escribirla (`latex.alto_respuesta`), mirando la instrucción de la sección y el enunciado:
   - Respuesta directa (indica, escribe, clasifica, identifica, ¿cuál…?): lo que ocupa la respuesta escrita,
     1 cm por cada línea de unos 60 caracteres más medio cm de holgura (en la práctica, 1,5 cm).
   - Cálculo (reduce, valoriza, resuelve, elimina paréntesis): la respuesta más 0,5 cm por cada paso
     (operación, paréntesis o reemplazo) que hay que escribir.
   - Problema con contexto: la respuesta, el planteamiento y los pasos; mínimo 2 cm.
   - Explicar o justificar: la respuesta más una línea; mínimo 2 cm.
   - Unir con líneas: sin cuadrícula. Recta numérica o plano cartesiano: se dibujan. Dibujar o construir: lo que
     estima `herramientas/web/estimar.py`.
   - Nunca más que la estimación de `estimar.py`, siempre en múltiplos de 0,5 cm.
8. **Desarrollo en evaluaciones.** Las preguntas de desarrollo de una prueba tienen al menos 3,5 cm, porque el
   procedimiento se evalúa con puntaje. (`armar_guia.tex_receta`)
9. **Ajuste al pie de página.** Si una pregunta salta de página, su cuadrícula se achica (hasta la mitad, mínimo
   1 cm) para que quepa. Si no alcanza, la cuadrícula de la pregunta anterior se extiende hasta el pie: el espacio
   libre queda siempre cuadriculado, nunca en blanco. (`herramientas/ajuste_paginas.py`)

## Selección de preguntas

10. **Sin casi clones.** A lo más un ejercicio por grupo de casi clones; la misma `semilla` da la misma guía.
11. **Dificultad graduada por subtema:** de lo básico a lo avanzado.
12. **Puntaje de la prueba.** 1 punto por alternativa, verdadero o falso y cada par de términos pareados; 3 puntos
    por pregunta de desarrollo.
13. **Versiones.** Cada receta produce la versión del estudiante (con espacios) y la del docente (con respuestas y
    sin espacios).

## Guías de alternativas

14. **Formato del docente.** Las guías de alternativas con hoja usan el formato entregado por el docente
    (`plantillas/alternativas.sty`, `herramientas/alternativas.py`): recuadro de encabezado (eje y nivel, título,
    contenidos, objetivo y Bases Curriculares, con Nombre, Curso y Fecha), indicaciones, cada pregunta en un recuadro
    con «Pregunta n» arriba y su habilidad abajo, y las alternativas a la izquierda del gráfico cuando la pregunta lo
    trae. La versión docente agrega el solucionario: tabla de claves y, por pregunta, habilidad, dificultad, respuesta
    y el error que lleva a cada distractor. `"estilo": "clasico"` en la receta vuelve al formato anterior.
15. **Sin fórmulas; resumen breve al inicio.** No lleva recuadro de fórmulas. Al inicio va un resumen del tema: una
    idea por temática de las preguntas elegidas (primeras oraciones de la explicación de `teoria.json`). La receta
    puede traer su propio `resumen` (texto o lista) o `"resumen": false` para omitirlo.
16. **Colores de la paleta, nunca fijos.** Sin color (o `eje`): la paleta azul y morado del diseño original.
    `"#RRGGBB"`: color institucional principal; secundario y acento se derivan de él. `["#principal", "#secundario",
    "#acento"]` o `{"principal": …, "secundario": …, "acento": …}`: varios colores institucionales. `gris`: fotocopia.
    (`alternativas.paleta`)
17. **Tiempo sugerido.** 2 minutos por pregunta en las indicaciones; `minutos_por_pregunta` lo cambia y 0 lo omite.
    `indicaciones` reemplaza el texto completo.
