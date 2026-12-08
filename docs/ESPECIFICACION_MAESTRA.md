# Especificación Maestra de calidad · ModoPAESMate (v1, borrador)

Criterios comunes para los cuatro ejes. Rige para **todo ejercicio o ítem nuevo o modificado** desde su aprobación; lo ya aprobado se revisa por lotes (sección 7) y **no se modifica sin el visto bueno del docente** (huellas, regla 13 de `validar.py`).

Estado actual medido: ver [`DIAGNOSTICO_BANCO.md`](DIAGNOSTICO_BANCO.md) (`python3 herramientas/diagnostico.py`).

---

## 1. Los seis pilares como criterios de aprobación

Un registro se aprueba (`verificado: true`) solo si cumple los seis. Cada criterio indica quién lo comprueba: **[auto]** script, **[gen]** `assert` del generador, **[doc]** revisión docente.

| Pilar | Criterio obligatorio | Comprueba |
|---|---|---|
| 1. Exactitud matemática | Datos coherentes; respuesta correcta; la solución justifica el resultado con un procedimiento válido (no basta con que coincida el número); unidades y condiciones de aplicación explícitas; notación correcta. | [gen] en lo generado, [doc] en lo escrito a mano |
| 2. Calidad pedagógica | Propósito declarado mediante `actividad` + `habilidad`; instrucción autónoma (no depende de la posición ni del título de sección). | [auto] reglas 11–12, [doc] |
| 3. Cobertura curricular | `subtema` del catálogo; el contenido tiene ejercicios B, M y A en todos sus subtemas y al menos un ítem por subtema. | [auto] reglas 2, 8 + diagnóstico §3 |
| 4. Diversidad | El contenido no queda dominado por una sola actividad (> 60 %) ni por plantillas repetidas sin propósito; distractores plausibles y distintos. | [auto] diagnóstico, [doc] |
| 5. Retroalimentación | Ejercicio: `solucion` con desarrollo en M y A. Ítem SM: `errores` por distractor (error concreto, no genérico) + `resolucion_completa`. V/F: `justificacion`. | [auto] + [doc] |
| 6. Integridad tecnológica | Solo comandos LaTeX permitidos; delimitadores balanceados; figuras existen (.tex y .svg); lo que está en LaTeX llega igual al JSON de la app. | [auto] regla 6 + diagnóstico §1 |

## 2. Dificultad B / M / A (criterio común a los cuatro ejes)

La dificultad mide **la exigencia de razonamiento**, no el tamaño de los números ni la longitud del cálculo.

| Nivel | Qué exige | Señales típicas | No lo convierte en este nivel |
|---|---|---|---|
| **B** Básico | Un paso o un procedimiento directo, reconocer un concepto o una representación. | «Calcula», «identifica», «escribe con símbolos»; un dato → una operación. | — |
| **M** Medio | Encadenar 2–3 procedimientos, elegir una estrategia, leer información de una tabla/gráfico/figura. | Problema rutinario; combinar propiedades; pasar de un registro a otro. | Números más grandes en un ejercicio B. |
| **A** Avanzado | Razonamiento no inmediato: transferir a una situación nueva, modelar, justificar o generalizar, analizar un procedimiento ajeno. | Problema no rutinario, desafío, detecta el error con justificación, «¿siempre se cumple?». | Más pasos del mismo procedimiento. |

Regla de desempate: si dudas entre dos niveles, gana el que corresponde a la **decisión más difícil** que debe tomar el estudiante, no al cálculo más largo. Mezcla por contenido: 35/45/20 ± 10 (ya en `listas.json`).

## 3. Habilidad (principal y secundaria)

Cada ejercicio e ítem lleva `habilidad` (**principal**, obligatoria) y puede llevar `habilidad_secundaria` (opcional, una). La principal es la exigencia cognitiva predominante: la que, si el estudiante no la tiene, le impide responder.

| Habilidad | Se asigna cuando la tarea central es… | Ejemplo |
|---|---|---|
| Resolver problemas | seleccionar y ejecutar una estrategia para llegar a un resultado. | Calcular el área de una figura compuesta. |
| Modelar | traducir una situación a una expresión, ecuación, función o modelo, o elegir el modelo adecuado. | «¿Qué ecuación representa…?» |
| Representar | interpretar o transformar información entre registros (numérico, gráfico, algebraico, geométrico, tabla). | Leer un gráfico; escribir con símbolos; términos pareados de registros. |
| Argumentar | justificar, evaluar una afirmación, detectar y explicar un error, fundamentar un procedimiento. | V/F con justificación; «detecta el error». |

Reglas:
- **No hay cuotas** de 25 % por habilidad. Señal de alerta (no error): un contenido con < 5 % en alguna habilidad que su OA menciona.
- La asignación automática por palabras clave es solo una **propuesta**; queda `habilidad_verificada: false` hasta que el docente la confirma.
- **Revisión por criterio (06-12-2026):** `herramientas/fabricas/habilidades/habilidades.py` revisó los 30.205 registros con esta tabla
  y corrigió 11.200 (por ejemplo, los V/F de un cálculo concreto pasan a «Resolver problemas» y los problemas con
  contexto que solo piden calcular dejan de ser «Modelar»). Cada registro lleva `habilidad_revision`
  (`estado: revisada`, `anterior`) y, si corresponde, `habilidad_secundaria` («Representar» cuando los datos vienen
  en un gráfico o tabla; «Argumentar» cuando se pide justificar un cálculo). El docente confirma por contenido con
  `habilidades.py --confirmar <contenido>`, que deja `habilidad_verificada: true`.
- Los V/F no son «Argumentar» por defecto: lo son solo si piden juzgar una afirmación general; un V/F de cálculo es «Resolver problemas».

### Dificultad: estimada y medida (06-12-2026)

- La dificultad B/M/A de las fábricas es una **estimación**. `herramientas/fabricas/habilidades/dificultad.py` ajustó la mezcla de
  los 40 contenidos que se alejaban de 35/45/20, moviendo un nivel solo las preguntas más extremas según un puntaje de
  complejidad (900 cambios, con `dificultad_revision.anterior`). Sigue siendo una estimación.
- La dificultad **medida** sale de `herramientas/calibrar.py`: con las respuestas de los estudiantes (CSV, una fila
  por estudiante y una columna por ítem) calcula p (proporción de aciertos) y la discriminación, y lo acumula en
  `dificultad_empirica`. Con `--aplicar` y 30 o más respuestas, la dificultad pasa a la medida
  (B si p ≥ 0,70; M si 0,40 ≤ p < 0,70; A si p < 0,40).

## 4. Tipos de pregunta (diversidad)

Se mantiene la lista cerrada `actividades` de `listas.json` (práctica, representación, cálculo mental, número que falta, detecta el error, problema rutinario, problema no rutinario, desafío). Criterio por contenido:
- Al menos **5 actividades distintas** y ninguna sobre el **60 %** del banco del contenido.
- Al menos un ejercicio de *detecta el error* y uno de *problema no rutinario* por subtema que lo admita.
- «Plantilla repetida» (mismo enunciado, solo cambian los números): se acepta en *práctica*; en otras actividades, ≤ 5 por plantilla.

## 5. Campos

### Ejercicio (`ejercicios.json`)
| Campo | Estado | Regla |
|---|---|---|
| id, subtema, actividad, dificultad, instruccion, enunciado, solucion, verificado | obligatorio (existe) | — |
| habilidad, habilidad_verificada | **obligatorio** (faltan 270 de Números) | sección 3 |
| habilidad_secundaria | opcional (nuevo) | sección 3 |
| solucion con desarrollo | obligatorio en M y A cuando la actividad es problema/desafío/detecta el error | ≥ 1 paso intermedio, no solo el resultado |
| familia | derivado al exportar (`<contenido>-Snn`) | no se guarda en el JSON |

### Ítem (`items.json`)
| Campo | Estado | Regla |
|---|---|---|
| id, subtema, tipo, dificultad, enunciado, habilidad, verificado | obligatorio (existe) | — |
| SM: alternativas (4), clave, errores {letra: texto} | obligatorio (existe) | cada distractor con un error **concreto y distinto** (hoy 22 genéricos y 48 con error repetido) |
| `resolucion_completa` | **obligatorio en SM (nuevo)** | desarrollo paso a paso + por qué la clave es correcta; 2–6 líneas |
| errores_codigo | derivado al exportar (catálogo de errores) | se conserva; se revisa la clasificación automática |
| V/F: valor, justificacion | obligatorio (existe) | falsas: contraejemplo o cálculo |
| `uso` | opcional (nuevo): `formativo` \| `evaluativo` | ver sección 6 |

`resolucion_completa` se genera desde el motor cuando el ítem sale de un generador (los pasos ya existen en el `assert`), y a mano solo para los ítems escritos a mano. Es un campo **nuevo**: agregarlo no cambia la huella (la huella cubre enunciado, alternativas y clave), así que no obliga a reaprobar el ítem.

## 6. Banco formativo y banco evaluativo

- **Formativo**: todos los ejercicios y todos los ítems. Sirve para practicar y diagnosticar. V/F y términos pareados se quedan aquí.
- **Evaluativo PAES**: subconjunto de ítems SM marcados `uso: evaluativo` que cumplen además: enunciado autónomo, 4 alternativas, distractores de errores distintos, `resolucion_completa`, habilidad verificada.
- ⚠️ Antes de construir ensayos con formato M1/M2 (número de preguntas, alternativas, habilidades, contenidos por prueba) hay que contrastarlo con el **temario oficial vigente del DEMRE** ([temario M2 Admisión 2026](https://portaldemre.demre.cl/publicaciones/pdf/2026-25-03-20-temario-paes-regular-m2.pdf)) y confirmar si hay versión para Admisión 2027. Esta especificación no fija nada del formato PAES hasta esa verificación.

## 7. Validación en tres capas y trabajo por lotes

| Capa | Qué revisa | Herramienta | Bloquea publicación |
|---|---|---|---|
| Técnica | estructura, listas cerradas, LaTeX, figuras, huellas | `validar.py` (reglas 1–6, 13) + `diagnostico.py` | sí |
| Matemática | exactitud y coherencia solución ↔ respuesta | `assert` de generadores (auditoría por generador) + **muestra** del 5 % por contenido (mín. 10) revisada a mano; revisión completa de lo escrito a mano | sí |
| Pedagógica | dificultad, habilidad, actividad, distractores, retroalimentación | menú de aprobación por lote; foco en lo que el diagnóstico marca | no (aviso), salvo habilidad sin asignar |

**Lote** = un contenido. Orden sugerido por el diagnóstico:
1. Rellenar lo faltante sin tocar lo aprobado: habilidad de los 270 de Números, `resolucion_completa` de los SM, 17 subtemas sin ítems.
2. Ampliar ítems de Geometría (16 contenidos con 15–32 ítems; 7,2 ítems por cada 100 ejercicios frente a 21–25 en los otros ejes).
3. Corregir los 70 SM con errores genéricos o repetidos y los 98 problemas A sin desarrollo (propuesta → visto bueno → id nuevo o `--liberar`).
4. Diversificar actividades en los 58 contenidos dominados por *práctica*.
5. Confirmar habilidad (docente) contenido por contenido.

Cada lote termina con: `diagnostico.py` (antes/después), `validar.py` sin errores, `huellas.py`, y aprobación del docente en el menú. Lo aprobado nunca se sobrescribe en silencio.

## 8. Correcciones a la propuesta original

- Los **2.244 ítems SM sí tienen habilidad** asignada; lo que falta es que el docente la confirme (0 verificadas en ejercicios e ítems).
- Los 270 ejercicios de Números sin habilidad son los del lote «equilibrar».
- Las claves SM ya están equilibradas (A 579, B 565, C 557, D 543) y no hay alternativas repetidas.
