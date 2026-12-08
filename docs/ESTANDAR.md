# Estándar de calidad @modopaesmate (v3)

Referencia: banco de enteros 7° básico del docente (formato, tipografía y extensión) y ficha de racionales (formato de guía).

## Bancos de ejercicios
- `article` 11pt, carta, margen 2 cm, tipografía Latin Modern (lmodern).
- Encabezado: "Matemática [nivel]" | tema; título "Banco de ejercicios: [Tema]", subtítulo, línea "nivel • OA • N ejercicios con solucionario"; línea Nombre/Curso/Fecha.
- **Mínimo 100–150 ejercicios por nivel** (meta 150+), 10–14 secciones.
- Secciones numeradas con instrucción breve en cursiva; numeración **continua**.
- Progresión de cada tema: concepto y representaciones → operatoria básica → representación concreta/pictórica (TikZ) → operatoria avanzada → combinadas → número que falta / cálculo mental → significado en contexto → detecta el error → problemas rutinarios → no rutinarios y desafíos.
- Cada ejercicio lleva `\dif{B|M|A}` (básico, medio, avanzado). No se imprime; la plataforma lo lee (también en `salida/meta/*.json`). Mezcla aproximada: 35 % B, 45 % M, 20 % A.
- Contextos chilenos y pesos con punto de miles.
- Solucionario en página nueva, mismas secciones; respuestas cortas en 4–6 columnas; problemas con desarrollo breve.
- Respuestas calculadas por el motor (`herramientas/fabricas/base/mp.py`) siempre que sea posible; problemas verificados con `assert`. En los datos, `verificado: true` marca lo que salió del motor; lo agregado a mano queda en `false` hasta la revisión docente.

## Fichas teórico-prácticas (docente y estudiante)
- Cabecera: logo, marca/establecimiento, docente, ciudad, fecha; "Ficha de trabajo N°X: Tema"; recuadro Nombre/Rut/Curso.
- **OA del nivel** (texto oficial en recuadro) + **un Objetivo de la guía** (una sola oración) + Indicadores de evaluación.
- Definición general + ejemplo.
- **Todos los subtemas necesarios** para cubrir el tema (8–13). Cada uno: explicación → recuadro Definición/Recordemos/Propiedades → **2–4 ejemplos resueltos** con colores (\az, \ro, \ci) → **8–10 ejercicios** en 2–3 columnas.
- Representaciones pictóricas en TikZ (círculos, barras, modelo de área, recta, árboles, cubos).
- Cierre: resolución de problemas en 4 pasos con ejemplo modelado + 6–10 problemas.

## Archivos (v3, desde la reorganización de noviembre 2026)
- `plantillas/modopaes.sty`: la única copia del estilo común.
- `curriculo/`: `progresion.json`, `numeros.json` (catálogo con subtemas codificados) y `listas.json` (listas cerradas).
- `contenido/numeros/<nivel>/<tema>/`: `teoria.json`, `ejercicios.json`, `items.json`. Es la fuente de los niveles migrados (hoy, 7° básico).
- `contenido/<eje>/<nivel>/<unidad>/figuras/`: `<código>.tex` + `<código>.svg` (cada unidad guarda sus figuras).
- `herramientas/`: `validar.py`, `armar_guia.py`, `figuras_svg.py`; `herramientas/fabricas/`: motor (`mp.py`) y un script por contenido, que ya no son la fuente de los niveles migrados.
- `salida/`: .tex y .pdf generados (no va a Git). La antigua `salida/meta/` desaparece: los metadatos están dentro de los JSON de contenido.

## Catálogo, subtemas y actividades (v3)
- Cada contenido tiene código `nivel-eje-tema` (`7B-NUM-FRAC`) y cada subtema `contenido-número` (`7B-NUM-FRAC-03`). Un código no cambia aunque cambie el nombre.
- Los subtemas del catálogo son los subtemas de la ficha (un bloque de teoría por subtema), incluido el bloque final de resolución de problemas.
- Cada ejercicio del banco lleva `subtema`, `actividad`, `dificultad` e `instruccion` propia (completa, sin depender de la posición ni del título de la sección; la aprueba el docente). Las estrategias van en el campo opcional `ayuda`. Las secciones del banco quedan solo como orden de impresión del banco completo.
- **Instrucción completa** (criterio definido por el docente). Cada instrucción cumple cinco condiciones:
  1. una acción concreta (calcula, escribe, ordena, representa, explica);
  2. sobre qué se hace (el producto de las fracciones, el porcentaje indicado de la cantidad);
  3. cómo se entrega la respuesta (como fracción irreductible, con su unidad, con una oración, mostrando el procedimiento);
  4. se entiende sola: no depende de la posición («en los seis primeros», «1 a 6») ni del título de la sección;
  5. no es solo una ayuda: una estrategia o un recordatorio («Recuerda que…», «Usa el m.c.m.») va en `ayuda`.
  Ejemplo: «Calcula.» no sirve; «Calcula el porcentaje indicado de la cantidad y escribe el resultado con su unidad.» sí.
- Actividades (lista cerrada en `curriculo/listas.json`): práctica, representación, cálculo mental, número que falta, detecta el error, problema rutinario, problema no rutinario, desafío.
- Cada ítem lleva el código del subtema; la etiqueta docente imprime su nombre del catálogo.
- `validar.py` aplica las 10 reglas del plan de mejoras; con errores, el contenido no pasa a la app.

## Recuadros destacados (v2.1)
- `\importante{...}` (rojo, "¡Importante!"): errores frecuentes y reglas que no se deben olvidar.
- `\observacion{...}` (azul, "Observación"): matices, interpretaciones y conexiones.
- 2–3 recuadros por ficha como mínimo, ubicados antes de los ejemplos del subtema. En los niveles migrados están en los campos `importante` y `observacion` del bloque de teoría (antes se insertaban con `destacados.py`, que solo admitía uno por subtema).

## Bancos de ítems (formatos derivados, v5)
- Uno por contenido y nivel (18 en total), en `N_nivel/items/`: `items_<nivel>_<tema>.tex` (docente) e `items_<nivel>_<tema>_estudiante.tex` (sin etiquetas ni solucionario). En los niveles migrados se arman desde `items.json` con `armar_guia.py items`.
- Estructura (igual en los 18 bancos): I. Selección múltiple (38 ítems), II. Verdadero o falso (16), III. Términos pareados (4 ejercicios de 4–6 pares, con 0–2 opciones sobrantes en la columna B). Dentro de cada sección los ítems se agrupan por contenido, en el orden de la ficha.
- Selección múltiple: enunciado en negrita y 4 alternativas A)–D) en vertical, una bajo otra, como en la PAES. **Nunca en horizontal ni en 2×2**, en ninguna guía (preferencia explícita del docente). Si la pregunta trae gráfico, primero va el enunciado a todo el ancho y, debajo, las alternativas a la izquierda, centradas verticalmente respecto del gráfico, y el gráfico a la derecha (`\ejfigalt`), sin cuadrícula de trabajo. La sección de selección múltiple lleva la instrucción completa `latex.INSTR_SM` (leer, resolver en el espacio en blanco, encerrar en un círculo la letra, una sola respuesta correcta), nunca una instrucción vaga. Entre pregunta y pregunta va siempre 2 mm más que el espaciado base de LaTeX (`itemsep=\dimexpr…+2mm`, y `after skip` en las preguntas del modelo editorial), en todos los formatos: alternativas, V/F, términos pareados, ejercicios y modelo editorial. Toda pregunta lleva en el banco una instrucción completa y específica (p. ej. «Calcula el valor de la potencia $10^3$.»), nunca solo una expresión. Un ítem no se corta entre páginas (`\needspace` antes de cada ítem). Cada distractor proviene de un error típico (recuadros ¡Importante! de la ficha) y el error queda escrito en el solucionario. Las claves se reparten en partes iguales entre A, B, C y D (bloques barajados). Las alternativas se calculan y se verifican con `assert`; el motor rechaza alternativas repetidas.
- Verdadero o falso: se justifica en el solucionario (contraejemplo o cálculo para las falsas).
- Etiquetas: cada ítem lleva `\dif{B|M|A}` y `\etiq{contenido}{dificultad}`. El contenido es el nombre exacto del subtema de la ficha. La etiqueta se imprime solo en la versión docente (`\docentetrue`).
- Solucionario (solo docente): tabla de claves como en el material PAES, análisis de distractores, justificaciones V/F, claves de pareados y tabla de especificaciones (contenido × tipo × B/M/A).
- Datos: `items.json` con id, subtema, tipo, dificultad, enunciado y, según el tipo, alternativas + clave + errores, valor + justificación, o columnas + pares.

## Hecho en v3 (octubre 2026)
- Fichas de potencias (7°, 8°, 1°M, 2°M), raíz cuadrada, raíces, reales, logaritmos, porcentajes, variación porcentual, financiera y complejos ampliadas a 11–14 subtemas, con 3–4 ejemplos resueltos, 8–10 ejercicios por subtema y 4–5 recuadros Importante/Observación (`fichas_*.py` + `destacados.py`).
- Los 12 bancos que tenían 100–130 ejercicios ahora tienen 150 (`bancos_150.py`).
- OA contrastados con la redacción oficial: ver `oa_verificado` y `oa_nota` en `numeros.json`.
- `9_generador_python/construir.py` regenera todo en orden y copia a las carpetas (`--pdf` también compila).

## Hecho en v5 (noviembre 2026)
- Alternativas de selección múltiple en vertical en todos los bancos de ítems.
- Los 17 bancos de ítems que tenían 24/12/3 llevados a la extensión del piloto: 38 de selección múltiple, 16 de verdadero o falso y 4 de términos pareados.

## Hecho en v6 (noviembre 2026)
- Fichas de enteros 7° (12 subtemas), divisibilidad 7° (11) y enteros 8° (12) ampliadas al nivel de las de racionales, con 7, 5 y 5 recuadros Importante/Observación. Los subtemas anteriores se mantienen con el mismo nombre, así que las etiquetas de bancos e ítems siguen siendo válidas.
- `fichas_enteros.py` (duplicado antiguo) se eliminó; las fichas de enteros se generan solo con `n_enteros_fichas.py`.

- Revisión contra `progresion_matematica.pdf`: las 18 guías calzan con la progresión. Potencias 8° trabaja exponentes mayores que 3 como **ampliación** (decisión del docente); el OA llega hasta 3. Fase de 2M-reales corregida a C en `numeros.json`.

## Pendiente (próxima sesión)
- Confirmar en la Base Curricular impresa: 8° OA 2 (frase "en el contexto de la resolución de problemas") y 8° OA 3 ("la multiplicación y la división" o "la multiplicación y división").
- Verificar OA de 3° medio (complejos) y 4° medio (financiera), que no estaban en la lista.
- Solucionario explicado paso a paso para los ejercicios de desarrollo (hoy ~90 % trae solo el resultado). Partir por dificultad M y A. Acordado con el docente el 19-11-2026; hacerlo en una sesión dedicada.
- Ampliar el banco con IA en tres etapas (acordado el 19-11-2026): (1) plantillas paramétricas que calculan respuesta y distractores, partiendo por los contenidos con menos ítems; (2) IA que propone preguntas en contexto, verificador automático y aprobación del docente antes de entrar al banco; (3) IA en vivo en la app solo para plan premium, marcada «generado por IA», cuando lo demás funcione.
- Revisar y aprobar las 150 alternativas propuestas de 4M geometría analítica (/mnt/project-files/plataforma/plan_4m_geometria_analitica/propuesta_alternativas_4M_geometria_analitica.pdf) y regenerar la planificación 4M con clases de alternativas.

## Hecho en v3 (noviembre 2026, reorganización)
- Proyecto en Git, una sola copia de `modopaes.sty`, lo generado fuera del repositorio.
- `progresion.json` con las 4 tablas de la progresión; `numeros.json` con códigos nuevos y subtemas codificados en 7°.
- 7° básico migrado a datos: 5 contenidos, 63 bloques de teoría, 687 ejercicios, 290 ítems y 77 figuras. Las guías regeneradas desde los JSON coinciden con las de la v6 (ver `docs/PROPUESTA_7B.md`).
- Banco de enteros 7° escrito a mano pasado a datos (secciones 1 a 8 a enteros, 9 y 10 a divisibilidad), con subtema y dificultad propuestos y `verificado: false`.
