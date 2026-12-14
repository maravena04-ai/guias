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

7. **El espacio se anticipa a la respuesta y alcanza para resolver.** El motor conoce la solución de cada ejercicio y
   deja el espacio que se necesita para resolverlo (`latex.alto_respuesta`), mirando la instrucción de la sección y
   la resolución. Así es por defecto en todas las guías («espacio suficiente», regla 16):
   - **Desde la resolución** (02-12-2026, pedido del docente: «la de identificar la concavidad no ocupa más de dos
     cuadraditos»): el espacio sale de lo que el estudiante escribe, que es la resolución del solucionario. Un
     renglón manuscrito = 1 cm (dos cuadritos); caben unos 55 caracteres a todo el ancho y 27 en media columna.
   - Respuesta breve (identifica, indica, clasifica, nombra, concavidad, «¿es…?»): solo la respuesta final
     (lo marcado en rojo), normalmente 1 cm.
   - Cálculo: los renglones que ocupa la resolución (y uno cada tres igualdades o desigualdades), o un renglón cada
     tres operaciones de la expresión que hay que operar (a lo más tres), más medio renglón de holgura y medio más si
     hay fracciones; con «espacio suficiente», medio centímetro más. Si la resolución solo trae el resultado de una
     cuenta, un renglón más.
   - Explicar o justificar: un renglón más. Dibujar o construir: lo que estima `estimar.py`, mínimo 2,5 cm.
   - Unir con líneas: sin cuadrícula. Recta numérica o plano cartesiano: se dibujan.
   - Mínimo 1 cm; máximo 6 cm (salvo dibujar); múltiplos de 0,5 cm. Las marcas de figura no cuentan como pasos.
   - **Piso para resolver** (03-12-2026, pedido del docente: «no queda espacio para resolver»). La resolución del
     solucionario suele traer solo el resultado, así que el alto calculado nunca baja de: 2 cm (básica), 2,5 cm
     (media) o 3 cm (alta); medio centímetro más si es problema; 3,5 cm si es un sistema de ecuaciones; 2,5 cm si
     hay que reflejar, rotar o trasladar puntos del plano; 3 cm si pide justificar, explicar o dar un ejemplo.
     Con «optimizar espacio», medio centímetro menos. Solo las respuestas de una palabra o un dato (identifica,
     clasifica, nombra, sin cuenta ni justificación en la resolución) conservan su renglón de 1 cm. «¿Es…?» o
     «¿Son…?» ya no cuentan como respuesta breve: casi siempre piden comprobar. (`latex._piso`, `latex._es_breve`)
   - Con «optimizar espacio» (regla 16) es lo mismo sin el medio centímetro extra y nunca más que la estimación de
     `estimar.py`.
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
    - **Solo la teórico-práctica va en dos columnas** (pedido del docente, 02-12-2026). Las preguntas de alternativas
      (guía de alternativas, prueba, ticket, «Ponte a prueba») y la guía de ejercicios van siempre a todo el ancho,
      una pregunta bajo otra y con las alternativas una bajo otra.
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
    - **La figura no regala la respuesta y se lee bien** (revisión de figuras, 03-12-2026): en una recta numérica
      donde se pregunta por un punto, solo los enteros llevan número (no decimales aproximados como 0,17 por 1/6);
      los ejes van ordenados y de paso constante; ningún rótulo se monta sobre otro ni se sale de su figura.
      `herramientas/fabricas/figuras/corregir_figuras.py` dejó así las figuras que no cumplían.

## Guías de alternativas

19. **Formato del docente.** Las guías de alternativas con hoja usan el formato entregado por el docente
    (`plantillas/alternativas.sty`, `herramientas/alternativas.py`): recuadro de encabezado (eje y nivel, título,
    contenidos, objetivo y Bases Curriculares, con Nombre, Curso y Fecha), indicaciones, cada pregunta en un recuadro
    con «Pregunta n» arriba y su habilidad abajo, y las alternativas a la izquierda del gráfico cuando la pregunta lo
    trae. La versión docente agrega el solucionario: tabla de claves y, por pregunta, habilidad, dificultad, respuesta
    y el error que lleva a cada distractor. `"estilo": "clasico"` en la receta vuelve al formato anterior.
20. **Sin fórmulas; resumen breve al inicio.** No lleva recuadro de fórmulas. Al inicio va un resumen del tema: una
    idea por temática de las preguntas elegidas (primeras oraciones de la explicación de `teoria.json`). La receta
    puede traer su propio `resumen` (texto o lista) o `"resumen": false` para omitirlo.
21. **Colores de la paleta, nunca fijos.** Sin color (o `eje`): la paleta azul y morado del diseño original.
    `"#RRGGBB"`: color institucional principal; secundario y acento se derivan de él. `["#principal", "#secundario",
    "#acento"]` o `{"principal": …, "secundario": …, "acento": …}`: varios colores institucionales. `gris`: fotocopia.
    (`alternativas.paleta`)
22. **Tiempo sugerido.** 2 minutos por pregunta en las indicaciones; `minutos_por_pregunta` lo cambia y 0 lo omite.
    `indicaciones` reemplaza el texto completo.

## Fórmulas e impresión

23. **Una fórmula no se corta al final del renglón** (pedido del docente, 03-12-2026: quedaba «y =» arriba y «−1»
    abajo). En el PDF, `\relpenalty` y `\binoppenalty` en 10000, con más tolerancia y estiramiento para que el
    párrafo no se salga del margen (`plantillas/modopaes.sty`, `guiatp.sty`). En la vista previa web, cada fórmula
    corta va en una sola pieza (`white-space: nowrap`); solo una de más de 48 caracteres puede cortarse.
24. **La cuadrícula sale al imprimir desde el navegador.** Las hojas de la vista previa piden imprimir fondos y
    colores (`print-color-adjust: exact`); antes, al imprimir, la cuadrícula desaparecía y el recuadro quedaba en
    blanco.
25. **Instrucciones que dicen qué hacer.** La instrucción de un grupo de ejercicios empieza con un verbo y calza con
    todos sus ejercicios. Una fórmula o una pista de teoría («El eje es la simetral de…», «$V=A_B\cdot h$») no es
    una instrucción. (revisión del 03-12-2026, `herramientas/aprobacion/instrucciones.py`)
26. **La instrucción nunca queda sola al pie.** Antes de escribir la instrucción de un grupo (y el título
    «Ejercicios»), el PDF pide el alto de la fila que la sigue: enunciado, figura y cuadrícula. Si no cabe, la
    instrucción pasa con su fila a la página siguiente. En la vista previa web, si ningún grupo empieza con una fila
    que quepa al pie, se adelanta una fila que sí quepa, con su instrucción repetida. (`editorial._ejercicios`,
    `generador_plantilla.html`, `adelanta`)
27. **Ninguna fórmula queda suelta** (pedido del docente, 04-12-2026). Cada recuadro de fórmula sigue este orden:
    **primero una frase que define el concepto** (campo `concepto`; «no defines nada, das la fórmula y después
    explicas»), **después la fórmula** y **al final** una línea natural por cada símbolo. Es decir, cada recuadro
    lleva debajo de la fórmula una línea natural por cada símbolo («$a$ es cuánto se mueve el punto en horizontal»), sin
    párrafos ni «¿por qué?» (el docente lo pidió así: «quiero que sea natural»). Las lecturas
    están en `herramientas/fabricas/habilidades/lecturas_formulas.json` (se escriben con `lecturas_formulas.py`); una fórmula nueva
    se agrega con su lectura. Un recuadro que repite la fórmula de una definición no se muestra dos veces. La vista
    previa web usa la misma teoría ampliada que el PDF. Vale en **todos los formatos**: teórico-práctica del generador
    (`editorial.py`), fichas y teoría por nivel (`latex.py`, macro `\recuadrol`), recetas `guia_tp` (`guia_tp.py`) y los
    datos de la app (`exportar_app.py`: `definicion_lectura`, `recordemos_lectura`, `recuadro.lectura`).
28. **Generador: nombre de la guía y editor de preguntas** (04-12-2026). El paso «Tipo de guía» propone un título
    referencial que el docente puede cambiar (en la planificación cada clase conserva su título). En la vista previa,
    «Elegir…» abre un panel con 5 preguntas de la misma temática y tipo que no están en la guía (primero las de la
    misma instrucción), con filtro de dificultad y «Ver otras 5» sin repetir las ya mostradas.
29. **Coordenadas con decimales se separan con punto y coma** (pedido del docente, 07-12-2026: «deberías evitar tantas
    comas»). Si una coordenada lleva coma decimal, el par se escribe $(4{,}5;\,-3{,}5)$ y no $(4{,}5,-3{,}5)$, que se lee
    como cuatro números. Con coordenadas enteras se mantiene la coma: $(2,-2)$. `validar.py` avisa (regla 15b).

## Repetición de problemas

30. **Un mismo problema va a lo más 2 veces en una guía** (pedido del docente, 07-12-2026: en una guía de
    alternativas salía muchas veces el mismo problema del taxi con otros números). Dos preguntas o ejercicios son
    «el mismo problema» si tienen la misma forma: el mismo texto cambiando solo números, letras sueltas o nombres de
    personas (`herramientas/web/forma.py`, grupos de casi clones). Al armar una guía, en el PDF y en la vista previa
    del diseñador, primero se usa uno de cada grupo y solo si no alcanzan un segundo; nunca un tercero. «Otro»,
    «Más fácil», «Más difícil» y «Elegir…» tampoco ofrecen un tercero. Los «disponibles» del diseñador cuentan a lo
    más 2 por grupo. Para que toda guía se pueda armar bajo esta regla, cada temática tiene al menos **20 ejercicios**
    y **10 preguntas de alternativas** que quepan en una guía (contando a lo más 2 por grupo); `validar.py` avisa
    (regla 17) las temáticas que no llegan.

## Figuras e impresión en blanco y negro

31. **Ninguna pregunta depende de los colores** (pedido del docente, 07-12-2026: las guías se imprimen casi siempre
    en blanco y negro). En transformaciones (isometrías, homotecias) la figura original se llama $F$ y su imagen
    $F'$: el nombre va escrito dentro de cada figura, la imagen se dibuja con línea punteada (estilo `img` de
    `modopaes.sty`) y el enunciado dice «transforma la figura $F$ en la figura $F'$», nunca «la azul en la roja». El
    sentido de la pregunta (de $F$ a $F'$) calza con la respuesta: vector de traslación, razón $k$, sentido de giro.
    `herramientas/fabricas/figuras/blanco_negro.py` pone los nombres y la línea punteada; si una fábrica rehace esas figuras
    o textos, se vuelve a correr.
32. **Coordenadas enteras en el plano cartesiano.** Los vértices y puntos que se leen en una cuadrícula tienen
    coordenadas enteras (nada de $(2{,}6;\ 3{,}4)$): el estudiante debe poder leerlos sin estimar.
33. **Lo que se ve en el diseñador es lo que se imprime.** La vista previa no muestra comandos de LaTeX (`\;`,
    `\,`, `\\[3pt]`…) ni códigos internos (`7B-NUM-ENT-F004`); una figura chica (una ficha) va dentro del renglón,
    como en el PDF; y un ejercicio de unir (a), b)… con (i), (ii)…) se muestra en dos columnas enfrentadas, con un
    punto para trazar cada línea, igual que en el PDF.

## Guías de varios contenidos y calidad de los ejercicios (revisión de la Ficha N°1, 07-12-2026)

34. **Cada contenido muestra su OA completo.** El recuadro de objetivos lista el texto oficial completo de cada OA
    (sin recortarlo ni resumirlo). Cuando una guía junta temáticas de más de un contenido, además, al comenzar cada contenido una banda repite
    su título y su OA completo con el nivel. Si el docente escribió un objetivo propio, va primero, y debajo cada
    contenido trae el suyo: así el objetivo nunca cubre solo una parte de la guía. (`herramientas/editorial.py`)
35. **Los ejemplos resueltos no vuelven como ejercicios.** Un ejercicio o una alternativa con los mismos datos que un
    ejemplo resuelto de la teoría (mismos números y mismo contexto, como el cono de $r=3$ y $h=4$) no entra a la
    guía; tampoco entran dos ejercicios con los mismos datos en una misma guía. (`firma` y `mismos_datos` en
    `herramientas/armar_guia.py`; la guía avisa cuántas preguntas dejó fuera por esto.)
36. **Cada ejercicio se entiende solo y tiene sentido.** Ningún enunciado remite a «el ejercicio anterior», «la
    pirámide anterior» o «la misma figura» (la guía elige al azar y el anterior no aparece): trae sus datos y su
    figura. No se escriben coeficientes 1 de más («$1x$», «$1+1i$»). Las medidas son posibles: en una pirámide
    regular de base cuadrada la apotema es mayor que la mitad del lado, y en un cono la generatriz es mayor que el
    radio y que la altura. `validar.py` (regla 18, `herramientas/sentido.py`) lo revisa como error.
37. **Una ficha, un objetivo.** Se recomienda que una ficha teórico-práctica cubra un solo contenido (o un grupo
    corto de temáticas con el mismo OA) y lleve entre 6 y 8 ejercicios por temática; si junta varios contenidos,
    aplica la regla 34.
38. **Ningún problema casi igual a otro en la misma guía** (revisión de las cuatro fichas, 08-12-2026; vale para
    todos los tipos de guía). Dos enunciados con casi las mismas palabras (el mismo silo o el mismo cono de helado
    con otros números, la misma plantilla con la misma figura) no van juntos, y tampoco entra un ejercicio casi igual
    a un ejemplo resuelto o a la actividad de construcción de su temática. Dos ejercicios que traen figuras
    distintas sí pueden ir juntos: sus datos están en la figura. (`parecidos` en `herramientas/armar_guia.py`.)
39. **La instrucción va siempre fuera del recuadro.** Los ejercicios de una temática se agrupan por instrucción; la
    instrucción va sobre su grupo y, si a un grupo le sobra un ejercicio, ese va a todo el ancho. Nunca se escribe una
    instrucción en cursiva dentro del recuadro de un ejercicio. (`herramientas/editorial.py`)
40. **Figuras que se leen y construcciones con respuesta.** Un ejercicio con plano cartesiano o con dos dibujos lado a
    lado va a todo el ancho, y un plano nunca se dibuja a escala menor que $0{,}5$. Toda actividad de construcción que
    pide calcular algo trae su respuesta escrita en el solucionario (`RESPUESTAS` en
    `herramientas/fabricas/figuras/graficas_geometria.py` y `graficas_funciones.py`).
41. **Español en todo el texto.** Las palabras se cortan con las reglas del español (paquete `texlive-lang-spanish`);
    si ese paquete no está instalado, no se corta ninguna palabra, para no producir cortes del inglés como
    «lat-eral». Los nombres propios van en su forma española: «teorema de Tales».

## Orden académico y enunciados completos (revisión de la guía de 2° medio, 08-12-2026)

42. **No se pregunta materia que se enseña después** (vale para todas las guías). Cada temática enseña los conceptos
    de su nombre: «Seno, coseno y tangente» enseña la tangente; «Vector, componentes y módulo», el módulo; «Producto
    por un escalar», expresiones como $4\vec u+2\vec v$; «Volumen de la esfera», el volumen; «Cuerpos compuestos», fundir
    o derretir un cuerpo para formar otro. Una pregunta que usa un concepto de una temática posterior (de su mismo
    contenido o de un contenido que la guía trae después) pasa a esa temática si la guía la incluye; si no, no se usa.
    Lo que el estudiante ya trae de niveles anteriores no cuenta como materia nueva. (`ordenar_guia` en
    `herramientas/secuencia.py`, aplicado en `datos_receta` de `herramientas/armar_guia.py`.)
    La vista previa del generador web aplica las mismas reglas 35, 38 y 42 (`pvReglas` y `pvRepite` en
    `web/prototipo/generador_plantilla.html`, con los datos que calcula `herramientas/web/exportar_previa.py`).
43. **Ningún enunciado suelto** (vale para todo el banco). Un enunciado se entiende solo, sin otro ejercicio al lado:
    - si cita una pregunta que dice «¿cuál de estas…?», muestra sus opciones;
    - si nombra «la figura», «la tabla» o «el gráfico», los trae;
    - si habla de un objeto («el tubo de las tres pelotas»), da sus medidas;
    - el seno se escribe $\operatorname{sen}$, nunca $\sin$.
    El validador lo revisa como error (regla 18, `incompleto` en `herramientas/sentido.py`) y las fábricas de «Detecta
    el error» copian las opciones de la pregunta original (`con_opciones` en
    `herramientas/fabricas/habilidades/modelar_argumentar.py`).

## Revisión de la guía de 2° medio de álgebra (08-12-2026)

44. **Una misma función, un mismo gráfico: una sola vez** (vale para todas las guías, PDF y generador web). Una
    función o ecuación (por ejemplo $x^2+6x+5$, se escriba como $f(x)=\ldots$ o como $\ldots=0$) va a lo más una vez en
    la guía y nunca igual a un ejemplo resuelto. Un mismo gráfico, o uno idéntico con otro nombre, tampoco se repite;
    las figuras genéricas que el banco usa en muchas preguntas (un triángulo rotulado, un cono) no cuentan.
    (`expresiones` y `figuras_propias` en `herramientas/armar_guia.py`; `fx` y `fh` en la vista previa.)
45. **Gráficos de funciones que se leen** (todas las fábricas que usan `alg_graficos.py`). Cada curva se ve en al menos
    la mitad del lado menor del plano (nada de «un trocito en el borde»); dos paneles de una figura no son iguales;
    dos curvas con nombre tienen trazos distintos (continuo, segmentado, punteado), nunca solo otro color o grosor, y
    la muestra de la leyenda dibuja ese trazo. Una figura que va después de incisos a), b)… se dibuja a todo el ancho.
    Revisión: `python3 herramientas/revisar_graficos.py`; reparación de figuras antiguas:
    `herramientas/fabricas/figuras/arreglar_trazos.py`.
46. **Orden de las temáticas y encabezado completo.** Las temáticas se muestran en el orden de `curriculo/` (no en el
    del código): «Imagen y preimagen» va ahora justo después de «La función como máquina», antes de la inversa. La
    forma canónica no se usa antes de su tema (regla 42). El recuadro de objetivos de la vista previa nombra todos los
    contenidos de la guía con su OA. Un título de tema nunca queda solo al pie de una página. Dos instrucciones casi
    iguales de un mismo tema («Resuelve la ecuación…» y «Resuelve las ecuaciones…») se unen en una
    (`unificar_instrucciones`).

## Seis mejoras del generador (08-12-2026)

47. **Vista previa y PDF con las mismas preguntas.** La receta que se copia del generador trae `fijos` (las preguntas
    exactas de la vista previa, con los cambios del docente) y `solo_fijos: true`; con eso `armar_guia.py` usa esas
    mismas y avisa si alguna ya no está en el banco. Lo rechazado por el docente no sale en la vista previa.
48. **Aviso de guía larga.** Sobre 20 páginas, la vista previa sugiere dividir la guía (una por contenido o menos
    ejercicios por temática).
49. **Orden académico con conceptos automáticos.** La regla 42 suma a su lista escrita a mano las palabras técnicas de
    los nombres de todas las temáticas (`herramientas/conceptos.py` → `curriculo/conceptos_auto.json`). Lo de 1° a 6°
    básico (dividir, fracciones, potencias…) no cuenta como materia nueva.
50. **Revisión de figuras para todos los ejes.** `revisar_graficos.py` también revisa el tamaño de cualquier figura y
    `fabricas/figuras/arreglar_rotulos.py` quita el número del eje que tapa el rótulo de un punto.
51. **Revisión del docente ordenada.** `herramientas/revision.py --exportar 1M 2M` ordena lo pendiente por prioridad y
    `herramientas/web/exportar_revision.py` arma la página de revisión (aprobar, rechazar, aprobar todas las de una
    lista, descargar decisiones). `revision.py --aplicar decisiones.csv` lleva esas decisiones al banco. El validador
    avisa cuando dos ejercicios de un contenido tienen el mismo enunciado y la misma instrucción.


## Reglas de la revisión de geometría de 1° medio (14-12-2026)

- Todo ejercicio de «encuentra el error» tiene de verdad un error: la respuesta del estudiante es distinta de la correcta.
- La figura de un ejercicio no muestra la respuesta (por ejemplo, la imagen de una homotecia que se pide calcular).
- La instrucción corresponde al contenido del ejercicio (centro en el origen o en $C(a,b)$; AA solo si hay triángulos).
- Ningún ejercicio usa un contenido de un tema posterior: si lo usa, lleva `requiere` con el subtema donde se enseña.
- Nada de ejercicios casi iguales a los ejemplos o a otros del mismo tema; los resultados de Euclides y similares son exactos.
- Sin logo, el espacio del logo queda en blanco (sin recuadro).
