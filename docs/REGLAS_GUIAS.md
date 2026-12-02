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
   institucional. (`latex.colores_tex`)
4. **Logo.** `hoja.logo` con la ruta de la imagen. Si el archivo no existe, la guía sale sin logo.

## Objetivo y Bases Curriculares

5. **Objetivo breve (pruebas, tickets, alternativas y talleres).** Una oración desde los contenidos, no desde cada
   temática: «Resolver ejercicios y problemas de …». Si la receta trae `objetivo`, se usa el del docente.
   (`editorial.objetivo_breve`)
6. **Bases Curriculares en una línea.** Número de cada OA con su resumen (`oa_resumen` del catálogo), y el nivel
   entre paréntesis si la guía mezcla niveles. Si la receta trae `oa`, se usa el del docente. (`editorial.bases_breve`)
   Las guías teórico-prácticas mantienen su recuadro con viñetas de logros.

## Espacio para responder

7. **El espacio se anticipa a la respuesta y alcanza para resolver.** El motor conoce la solución de cada ejercicio y
   deja el espacio que se necesita para resolverlo (`latex.alto_respuesta`), mirando la instrucción de la sección y
   el enunciado. Así es por defecto en todas las guías («espacio suficiente», regla 16):
   - Respuesta directa (indica, escribe, clasifica, identifica, ¿cuál…?): lo que ocupa la respuesta escrita,
     1 cm por cada línea de unos 60 caracteres más medio cm de holgura (en la práctica, 1,5 cm). En media columna
     (regla 14) la línea tiene unos 27 caracteres, así que la misma respuesta pide más líneas.
   - Cálculo (reduce, valoriza, resuelve, elimina paréntesis): la respuesta más 0,75 cm (una fila y media de la
     cuadrícula) por cada paso (operación, paréntesis o reemplazo) que hay que escribir.
   - Problema con contexto: la respuesta, el planteamiento y los pasos; mínimo 2,5 cm.
   - Explicar o justificar: la respuesta más una línea; mínimo 2 cm.
   - Dibujar o construir: lo que estima `herramientas/web/estimar.py`, mínimo 2,5 cm.
   - Unir con líneas: sin cuadrícula. Recta numérica o plano cartesiano: se dibujan.
   - Ninguna cuadrícula baja de 1,5 cm ni pasa de 6 cm (salvo dibujar); siempre en múltiplos de 0,5 cm.
     (Ajustado el 02-12-2026 a pedido del docente: con 1 cm por paso y sin tope había cuadros de 8 a 16 cm.)
   - Las marcas de figura (`[[fig:…]]`) no cuentan como pasos.
   - Con «optimizar espacio» (regla 16) se usa la estimación ajustada: 0,5 cm por paso, mínimos de 2 cm en
     problemas y justificaciones, y nunca más que la estimación de `estimar.py`.
8. **Desarrollo en evaluaciones.** Las preguntas de desarrollo de una prueba tienen al menos 3,5 cm, porque el
   procedimiento se evalúa con puntaje. (`armar_guia.tex_receta`)
9. **Ajuste al pie de página.** Con «optimizar espacio», si una pregunta salta de página, su cuadrícula se achica
   (hasta la mitad, mínimo 1 cm) para que quepa; con el espacio suficiente (por defecto) nunca se achica. Si no alcanza, la cuadrícula de la pregunta anterior se extiende hasta el pie: el espacio
   libre queda siempre cuadriculado, nunca en blanco. (`herramientas/ajuste_paginas.py`)

## Selección de preguntas

10. **Sin casi clones.** A lo más un ejercicio por grupo de casi clones; la misma `semilla` da la misma guía.
11. **Dificultad graduada por subtema:** de lo básico a lo avanzado.
12. **Puntaje de la prueba.** 1 punto por alternativa, verdadero o falso y cada par de términos pareados; 3 puntos
    por pregunta de desarrollo.
13. **Versiones.** Cada receta produce la versión del estudiante (con espacios) y la del docente (con respuestas y
    sin espacios).

## Ejercicios después de la explicación

14. **Cantidad elegida por el docente, en dos columnas o a todo el ancho.** Después de la explicación de cada temática van los
    ejercicios que el docente elige: un número **par de 6 a 20** (`ejercicios_por_subtema` en la receta de una
    teórico-práctica; `ejercicios` de cada lección en una `guia_tp`). Otro valor detiene la guía con un mensaje
    claro. En el generador web se elige en el paso «Tipo de guía» y muestra cuántos hay en la temática con menos.
    (`latex.cantidad_ejercicios`, `armar_guia.elegir_par`)
    - Si en la dificultad pedida no alcanzan, se completa con otras dificultades de la misma temática; si el banco
      entero no alcanza, se usa el mayor número par disponible y el motor avisa.
    - El docente elige la disposición (`disposicion`): `dos_columnas` (por defecto) o `una_columna` (a todo el
      ancho, un ejercicio por fila, en su orden). Vale para la teórico-práctica y la guía de ejercicios.
    - En dos columnas, los ejercicios van en filas de dos recuadros. **Antes de dibujar la cuadrícula se mide** el alto de cada
      enunciado en su media columna: cada pregunta recibe el espacio que necesita su respuesta (regla 7) y la más
      baja de la fila completa con cuadrícula hasta que ambos recuadros terminan a la misma altura, sin blanco.
      (`editorial._ejercicios`, `\edfila` en `plantillas/editorial.sty`)
    - La figura de un ejercicio va bajo su enunciado, a lo más de 4 cm de alto. La instrucción va sobre la fila
      que la abre; si la pregunta de la derecha trae otra instrucción, va en cursiva dentro de su recuadro.
    - Van a todo el ancho, al final de la temática, las preguntas que no caben en media columna (tabla de datos,
      unir con líneas, recta numérica o plano cartesiano) y la que quede sin pareja.
    - El ajuste al pie de página (regla 9) trata cada fila como una pregunta: sus dos cuadrículas crecen o se
      achican juntas.

## Tipos de guía

15. **Guía de ejercicios** (`"tipo": "ejercicios"`). Práctica sin teoría ni ejemplos: por cada temática, un título y
    `ejercicios_por_subtema` ejercicios (6 por defecto; número par de 6 a 20, como en la teórico-práctica) graduados de básico a avanzado, con cuadrícula para responder. `desarrollo_tipo`
    elige `problemas`, `ejercicios` o `mixto`; si una temática no tiene suficientes del tipo pedido, se completa con
    otros de la misma temática. Con `ponte_a_prueba: n` agrega n alternativas al final con hoja de respuestas. Lleva el
    objetivo breve (reglas 5 y 6). Aprovecha el banco de desarrollo, que es mucho más grande que el de alternativas.
    (`armar_guia.armar`, `editorial.guia`)

## Opciones de espacio

16. **Espacio para responder, elegido por el docente** (`espacio` en la receta; en el generador web, paso «Tipo de
    guía», junto a la disposición):
    - `suficiente` (por defecto, criterio para todas las guías): cada ejercicio lleva la cuadrícula que necesita para
      resolverlo (regla 7) y el ajuste al pie solo la agranda, nunca la achica.
    - `optimizado`: cuadrícula más justa y el ajuste al pie puede achicarla hasta la mitad, para usar menos hojas.
    - `solo_enunciados`: sin cuadrícula; la guía se desarrolla en el cuaderno y lo indica bajo el objetivo. En dos
      columnas los recuadros de cada fila igual quedan del mismo alto.
    (`latex.modo_espacio`, `latex.alto_respuesta`, `ajuste_paginas.ajustar`, `editorial.guia`)
17. **Vista previa en el generador web.** Antes de generar, el docente ve páginas reales de una guía de muestra con
    la disposición, el espacio y el papel que eligió (botón «Ver vista previa de la guía»). Las imágenes se arman con
    `herramientas/web/previas_generador.py` cada vez que cambia el formato de los ejercicios.
    Además, la vista previa real (botón de vista previa con las preguntas del banco) arma la guía con el mismo estilo
    editorial del PDF y es lo que se imprime al descargarla. Sus reglas de armado (`generador_plantilla.html`, pvPaginas):
    - **Sin saltos que pierdan hoja** (pedido del docente, 02-12-2026): una página no puede terminar con más de 2,5 cm
      en blanco si queda material. Antes de pasar a la hoja siguiente se intenta, en este orden: traer otro grupo de
      ejercicios de la misma temática (con su instrucción) que quepa; achicar la figura del ejercicio (hasta 64 % de su
      tamaño en pantalla) y su cuadrícula (hasta 2 cm, nunca bajo 1,5 cm); y, si aún sobra, alargar las cuadrículas de
      la página (a lo más 1 cm cada una).
    - Un título (tema, «Ejercicios», instrucción) nunca queda solo al pie.
    - **Dos columnas parejas** (pedido del docente): en dos columnas los ejercicios van por filas de dos, del mismo
      grupo (misma instrucción) y de alto parecido (se emparejan por el espacio que pide cada uno); los dos recuadros de
      una fila terminan a la misma altura. La instrucción va a todo el ancho; si un grupo queda impar, el último
      ejercicio ocupa la fila completa.
    - **Numeración por temática:** cada tema numera sus ejercicios desde 1 (6 por temática → del 1 al 6).
    - **Ilustraciones de la teoría en cuadros:** cada dibujo en su propio cuadro con un rótulo breve debajo (el nombre
      que trae el dibujo o el de `curriculo/rotulos_ilustraciones.json`; un solo dibujo lleva el nombre del tema).
    - Las figuras se agrandan para que se lean (al menos 1,3 veces, unos 5 cm de ancho; tope 4,8 cm de alto) y van
      centradas bajo el enunciado.

## Figuras en unidades con gráficos

18. **Entre 40 % y 60 % de las preguntas con dibujo.** En unidades de geometría, funciones, gráficos o problemas de
    aplicación, la guía no puede quedar sin figuras. `armar_guia.py` detecta la unidad: todo Geometría, los contenidos
    con gráficas obligatorias (los que tienen `graficas.json`, es decir, funciones), los de Datos y Azar de la lista
    `contenidos_con_figuras` de `curriculo/listas.json` y cualquier otro con al menos 15 % del banco con figura. Al sortear elige al azar entre el 40 % y el 60 % de las preguntas entre las
    que tienen figura (`[[fig:…]]` o `tikzpicture`). Si el banco no alcanza, la guía se arma igual y el script avisa
    cuántas lleva, para completar el banco. La receta puede desactivarlo con `"figuras": false`.
