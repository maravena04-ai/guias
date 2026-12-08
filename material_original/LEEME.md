# Material original de marcelo

Copia de lo que estaba en la carpeta del proyecto de claude.ai (30-11-2026), ordenada el 01-12-2026. Es la **fuente**
de la que se migraron los bancos y material de referencia; no se edita: el contenido vigente está en `contenido/`.

**Importante:** el repositorio debe seguir siendo privado. `referencias/` tiene material de terceros
(preuniversitarios y textos) usado solo como referencia.

## `fuentes_tex/`: fichas en LaTeX

| Carpeta | Qué tiene |
|---|---|
| `geometria/` | Fichas 01 a 10 de Geometría: ángulos, triángulos, elementos secundarios, área y perímetro, círculo, cuerpos, plano cartesiano, isometrías, homotecia y semejanza, vectores. |
| `datos_azar/` | Fichas de Datos y Azar: tablas de frecuencia, tipos de gráficos, medidas de tendencia central y de posición (datos agrupados y no agrupados), técnicas de conteo, variable aleatoria discreta, distribución binomial, distribución normal y aproximación de la binomial a la normal; `ficha_trabajo_1` y `ficha_trabajo_2`. |
| `algebra/` | `3M_guia_tp_funcion_logaritmica.tex`: guía teórico-práctica de función logarítmica (modelo de diseño). |
| `numeros/` | `bancos_originales_numeros.zip`: los 146 archivos `.tex` originales del eje Números. |

## `fichas_docente/`: fichas y guías de marcelo en PDF

El nombre parte con el curso para el que se hicieron (por ejemplo, `1M_ficha1_factorizacion.pdf`): ecuaciones de
primer grado, lenguaje algebraico, multiplicación algebraica, factorización y ecuación de la recta (1° medio);
ecuación cuadrática, función inversa y semejanza (2° medio); sistemas de ecuaciones y área y perímetro (3° medio);
función afín, función cuadrática, razones y proporciones, relaciones y funciones e inecuaciones (4° medio); y la
ficha 1 de Geometría (ángulos).

## `referencias/`: material de consulta

Bases Curriculares (7° básico a 2° medio y 3° y 4° medio), teorema de Pitágoras (Preuniversitario Pedro de Valdivia),
áreas y volúmenes de cuerpos (J. A. Jiménez Nieto), sistema cartesiano, ángulos en la circunferencia (teoría y
ejercicios), áreas y perímetros de figuras planas (escaneado) y el temario PAES de Números M1 (`.tex`).

## `proyecto/`

`brief_auditoria_banco.docx`: brief técnico-pedagógico para auditar y fortalecer el banco de preguntas (es la base de
`docs/ESPECIFICACION_MAESTRA.md`).

## `pendientes/`: por revisar o aplicar

- `propuesta_alternativas_4M_geometria_analitica.pdf` y `.json`: 150 alternativas de geometría analítica de 4° medio
  que esperan la aprobación del docente.
- `opciones_generador.png` y `selector_ejercicios_pares.png`: capturas con opciones pedidas para el diseñador web.
- `banco_1m_enteros_docente.tex`: banco de números enteros de 1° medio escrito a mano (venía de la antigua
  carpeta `legado/`). Todavía no pasa a datos: 1° medio no tiene un contenido de enteros donde ponerlo.

## Qué se retiró en la limpieza del 01-12-2026

Las copias exactas de las fichas de `fuentes_tex/` que también estaban en la antigua carpeta `subidas/` (23
archivos), las capturas de pantalla enviadas en los chats (ya atendidas), la instrucción técnica de la fase 6 y la
tabla de instrucciones de alternativas (ya aplicadas). Siguen en la historia de Git: `git checkout 443d208 -- <ruta>`.
