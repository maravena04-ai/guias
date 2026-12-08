# Formato para la aplicación (etapa 1)

Los contenidos siguen escritos en LaTeX en `contenido/` (es la fuente de los PDF). Para la app se **exportan** aparte;
nada de esto cambia los archivos de contenido.

## Cómo se genera

```
python3 herramientas/web/exportar_app.py            # escribe salida/app/{algebra,numeros,geometria,datos}.json, formulas.json, resumen.json
node herramientas/web/revisar_katex.js salida/app/formulas.json <node_modules con katex>   # debe dar 0 errores
```

## Qué trae cada ejercicio

| Campo | Contenido |
|---|---|
| `instruccion`, `enunciado`, `solucion` | HTML; fórmulas entre `\( \)` y `\[ \]` para KaTeX, con las macros de `herramientas/web/macros_katex.json`. Un `$` en el texto es un peso. Las figuras van como `<figure data-fig="CÓDIGO">` (el SVG está en `figuras/CÓDIGO.svg`; en la entrega, `app/figuras/CÓDIGO.svg`). En Geometría la figura muestra solo nombres (vértices, lados, ángulos); las medidas van en el enunciado, salvo en cuadrículas y en el plano cartesiano, donde la figura es el dato. |
| `correccion` | `automatica` o `con_pauta`. |
| `respuesta` | Solo si es automática: `partes` (una o más), `unidad` opcional y `forma_exigida` cuando el enunciado pide una forma (simplifica, amplifica, notación científica, forma binomial…): la app debe revisar la forma escrita y no solo el valor. |
| `motivo_pauta` | Solo si es con pauta: por qué no se corrige sola. |

Cada parte tiene `tex` (la respuesta en LaTeX) y `tipo`: `entero`, `decimal`, `fraccion`, `numero`, `raiz`,
`porcentaje`, `dinero`, `complejo` (con `re` e `im`), `par`, `lista`, `conjunto`, `intervalo`, `desigualdad`,
`relacion` (<, > o =), `vf`, `opcion` (respuesta corta en palabras), `dos_valores` (±, con `valores`) o `expresion`.
Las numéricas traen `valor` y, si la solución usa ≈ o el enunciado pide aproximar, `tolerancia`. Si la respuesta
venía como `x=…`, la parte trae `incognita`.

## Ids congelados (regla 13 del validador)

`curriculo/huellas.json` guarda una huella de cada ejercicio e ítem aprobado. Si un generador cambia algo aprobado,
el validador da error. Para cambiarlo a propósito: `python3 herramientas/huellas.py --liberar ID`. Después de
aplicar una aprobación del docente, `python3 herramientas/huellas.py` congela lo recién aprobado.

## Cómo se decide la respuesta

`herramientas/web/respuesta.py`: en Álgebra cada `\ro{…}` es una parte; en Números, la última fórmula de la
solución (lo que sigue al último = o ≈). Es con pauta si el enunciado pide justificar, explicar, representar, comparar
o dar un ejemplo, si la respuesta es una frase o si la solución es una figura.

# Etapa 2: retroalimentación y variedad

| Campo | Dónde | Contenido |
|---|---|---|
| `errores_codigo` | cada ítem de selección múltiple | `{letra: código}` del catálogo de errores para cada distractor. |
| `familia` | cada ejercicio | Sección del banco (`<contenido>-Snn`): ejercicios del mismo tipo. La app no debería dar dos seguidos de la misma familia. |
| `forma` | cada ejercicio | Huella de la forma del enunciado: igual forma = ejercicio casi igual con otros números. |
| `secciones[].pistas` | cada contenido | Dos pistas por sección: `idea` (definición o recuadro) y `ejemplo` (ejemplo resuelto de la teoría). |
| `errores.json` | archivo aparte | Catálogo: código → grupo, nombre y mensaje para el estudiante. |

- Catálogo y clasificador: `herramientas/web/errores.py` (reglas por patrones, de lo específico a lo general).
  Para corregir el código de un distractor puntual: `curriculo/app/errores_asignacion.json` con `{"ID-ÍTEM:LETRA": "CÓDIGO"}`.
- Pistas: `herramientas/web/pistas.py` escribe `curriculo/app/pistas.json`, que es la fuente editable (no pisa lo editado).
- Menú de aprobación: `python3 herramientas/aprobacion/menu_app_etapa2.py`.

# Preparación para el generador de guías (formato versión 3)

| Campo | Dónde | Qué es |
|---|---|---|
| `grupo` | cada ejercicio | Grupo de casi clones: `<contenido>-S<sección>-<forma>`. Los ejercicios de un mismo grupo son el mismo ejercicio con otros números (`herramientas/web/forma.py`). |
| `minutos` | cada ejercicio | Tiempo estimado para un estudiante promedio del nivel, en múltiplos de 0,5 (`herramientas/web/estimar.py`). |
| `espacio` | cada ejercicio | Espacio de respuesta en la versión del estudiante: `linea`, `corto` (3 líneas), `medio` (6), `largo` (media página), `recta` (recta numérica) o `grafico` (plano con cuadrícula). |

Las estimaciones se ajustan por sección con `curriculo/app/estimaciones.json` (`{"<contenido>-Snn": {"factor": 1.5, "espacio": "medio"}}`), que se llena con lo que el docente aprueba en el menú `herramientas/aprobacion/menu_estimaciones.py`.

## Reglas del generador (`armar_guia.py receta`)

- **Sin casi clones:** una guía usa a lo más un ejercicio por `grupo`. Si no alcanzan los grupos distintos, completa con hermanos y avisa.
- **Filas A y B:** con `"versiones": 2` en la receta se escriben `<nombre>_A_…` y `<nombre>_B_…`. La fila B cambia cada pregunta por un hermano del mismo grupo y dificultad; si no hay, por otra de la misma sección y dificultad, y después del mismo subtema y dificultad. Con `"version": "B"` se arma solo la fila B.
- **Espacio de respuesta:** con `"espacio_respuesta": true`, la versión del estudiante deja bajo cada ejercicio el espacio que necesita su respuesta (reglas 7 a 9 de `docs/REGLAS_GUIAS.md`), sin pasar del campo `espacio`, y dibuja la recta o el plano cuando corresponde.
- **Cambiar un ejercicio (requisito de la app):** el docente siempre puede cambiar cualquier ejercicio o pregunta de su guía, porque le parece muy complejo o simplemente no le gusta. En la app, la vista previa muestra junto a cada ejercicio un botón «Cambiar» con tres opciones: *Otro similar*, *Uno más fácil* y *Uno más difícil*. Cada cambio se guarda en la receta como `"cambiar": [{"id": "7B-NUM-POT-SM04", "por": "similar" | "facil" | "dificil"}]` y el generador (`aplicar_cambios`) lo reemplaza en su mismo lugar por otro del mismo subtema y tipo que no esté en la guía, con la misma dificultad, una menor o una mayor; si no queda, toma la dificultad más cercana y, si el subtema se agotó, otro subtema de la misma guía. El resto de la guía no cambia.
- **Duración:** el encabezado de talleres y guías con teoría dice «unos N minutos» (suma de `minutos`, redondeada a 5).

## Habilidad y orden de dificultad

- `habilidad` (Resolver problemas, Modelar, Representar o Argumentar) viene en cada ejercicio de los dos ejes, pero es un **dato interno**: sirve para filtrar o para informes, y **no se muestra en las guías**. Las guías TP la muestran solo si la receta trae `"mostrar_habilidad": true`.
- La dificultad se gradúa **por subtema**, no por sección: muchas secciones de Números traen un solo nivel (así venían en las fichas), pero cada subtema tiene los tres. El generador ordena cada subtema de lo básico a lo avanzado: primero los grupos de instrucción más fáciles y, dentro de cada uno, B, M y A.

# Lecturas de las fórmulas (04-12-2026)

| Campo | Dónde | Qué es |
|---|---|---|
| `definicion_concepto`, `recordemos_concepto`, `recuadro.concepto` | bloque de teoría | Frase que define el concepto; va **antes** de la fórmula. |
| `definicion_lectura` | bloque de teoría | Lista de líneas que dicen, en lenguaje natural, qué es cada símbolo de `definicion`. |
| `recordemos_lectura` | bloque de teoría | Lo mismo para `recordemos`. |
| `recuadro.lectura` | bloque de teoría | Lo mismo para el recuadro. |

La app debería mostrar el concepto arriba de la fórmula y las líneas de lectura debajo, una por renglón y en letra algo menor, igual que las guías
(regla 27 de `docs/REGLAS_GUIAS.md`). Fuente editable: `herramientas/fabricas/habilidades/lecturas_formulas.json`.
