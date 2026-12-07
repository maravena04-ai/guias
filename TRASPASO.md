# Traspaso del proyecto ModoPAESMate (30-11-2026)

Este documento deja el proyecto listo para seguir desde **otra cuenta de Claude**. La cuenta anterior se cierra junto
con el correo institucional, y con ella se pierden los chats, la carpeta compartida del proyecto, la memoria y las
páginas publicadas en claude.ai. **Lo único que se conserva es este repositorio de GitHub**
(`maravena04-ai/guias`), así que todo lo necesario quedó aquí.

## 1. Qué es la plataforma

ModoPAESMate arma material de matemática para 7° básico a 4° medio, alineado con las Bases Curriculares y la PAES:

- **Guías imprimibles** en dos PDF (estudiante y docente con respuestas): teórico-prácticas, guías de ejercicios,
  alternativas (formato PAES), evaluaciones, tickets de salida, talleres y planificaciones.
- **Un banco de contenidos** de 4 ejes (Números, Álgebra, Geometría, Datos y Azar) y 6 niveles: 66 contenidos, unos
  18.200 ejercicios con solución y unos 11.100 ítems (alternativas, verdadero o falso, términos pareados). Todos los
  ítems quedaron aprobados por el docente el 02-12-2026 (página «Revisión de preguntas»); quedan 247 ejercicios
  pendientes en 2M-ALG-EXP y 2M-ALG-INV.
- **Un diseñador web de guías** (`web/prototipo/generador.html`): el docente elige nivel, contenidos, tipo de guía,
  cantidad, dificultad, disposición y colores, y obtiene una «receta» JSON.
- **Un motor** (`herramientas/armar_guia.py`) que convierte la receta en los PDF.
- **Juegos de práctica** (`web/juegos/`, todavía en el PR #6): Sala de juegos (Escalera PAES, Batalla por equipos,
  Supervivencia, Memorice, Misión semanal) y Duelo en clase.

Idea central: **el contenido es datos (JSON)**; PDF, web y juegos se generan desde ahí.

## 2. Cómo está organizado el repositorio

| Carpeta | Qué tiene |
|---|---|
| `curriculo/` | Catálogos por eje, OA, subtemas con código (`7B-ALG-EXPR-03`), listas cerradas y huellas de lo aprobado. |
| `contenido/<eje>/<nivel>/<contenido>/` | `teoria.json`, `ejercicios.json`, `items.json` y, en funciones, `graficas.json`. |
| `herramientas/` | Motor, validador, exportadores web, menús de aprobación y fábricas que crearon el contenido. |
| `plantillas/` | Estilos LaTeX (`modopaes.sty`, `editorial.sty`) y `logos/` (logo del liceo). |
| `recetas/` | Ejemplos de cada tipo de guía. `recetas/plataforma/usuario/` son guías reales pedidas por marcelo. |
| `figuras/` | Una figura por archivo: TikZ (`.tex`, para PDF) y `.svg` (para la web). |
| `web/prototipo/` | Diseñador de guías. |
| `docs/` | Reglas y especificaciones (ver sección 4). `docs/negocio/` tiene la propuesta de planes y precios. |
| `material_original/` | Fichas `.tex` y archivos que marcelo subió al proyecto (ver `material_original/LEEME.md`). |
| `legado/` | Bancos escritos a mano, solo referencia. |
| `salida/` | Lo generado; no va a Git. |

## 3. Cómo se generan guías, bancos y juegos

Requisitos: Python 3 y LaTeX (`pdflatex` con TikZ, pgfplots y español). En Claude Code en la web el entorno nuevo
**no trae LaTeX**: hay que instalarlo (`apt-get install -y texlive-latex-extra texlive-pictures
texlive-lang-spanish texlive-fonts-extra`), idealmente en el script de configuración del entorno.

```bash
python3 herramientas/validar.py                                   # debe decir ERRORES: 0
python3 herramientas/armar_guia.py receta recetas/ejemplo_prueba.json --pdf   # una guía → salida/guias/
python3 herramientas/armar_guia.py nivel 7B --pdf                 # fichas y bancos de un nivel
python3 herramientas/armar_guia.py cambiar 7B-NUM-FRAC-E120 recetas/ejemplo_prueba.json   # reemplazos de una pregunta
python3 herramientas/web/actualizar_conteos_generador.py          # conteos del diseñador web
python3 herramientas/web/exportar_app.py                          # exportación para la app/web
python3 herramientas/web/exportar_juegos.py                       # datos y figuras de los juegos (tras PR #6)
python3 herramientas/publicar_biblioteca.py --destino <carpeta>   # carpeta «vigente» completa de entrega
```

Flujo típico de una guía pedida por marcelo: él arma la receta en el diseñador web (o la pega en el chat), Claude
la guarda en `recetas/plataforma/usuario/`, corre `armar_guia.py receta … --pdf` y le entrega los dos PDF.
El logo se indica en la receta como `"logo": "plantillas/logos/liceo_bicentenario_temuco.png"` (ruta relativa a la
raíz del repositorio).

## 4. Reglas y convenciones

- Formato de cada guía (encabezado, objetivo, espacios de respuesta, ajuste al pie, dos columnas, puntajes):
  [`docs/REGLAS_GUIAS.md`](docs/REGLAS_GUIAS.md).
- Calidad de ejercicios e ítems: [`docs/ESPECIFICACION_MAESTRA.md`](docs/ESPECIFICACION_MAESTRA.md),
  [`docs/ESTANDAR.md`](docs/ESTANDAR.md).
- Particularidades por eje: [`docs/GEOMETRIA.md`](docs/GEOMETRIA.md), [`docs/DATOS.md`](docs/DATOS.md).
- Formato de exportación para app/web: [`docs/FORMATO_APP.md`](docs/FORMATO_APP.md).
- Estado del banco en cifras: [`docs/DIAGNOSTICO_BANCO.md`](docs/DIAGNOSTICO_BANCO.md) (datos en `docs/diagnostico.json`).
- Pedidos de marcelo que ya son regla: en unidades de geometría, funciones o gráficos, entre 40 % y 60 % de las
  preguntas de alternativas llevan figura; la cantidad de ejercicios por temática es par, de 6 a 20; el espacio para
  resolver debe ser suficiente; nunca se edita un PDF, se corrige el dato.
- Lo aprobado está protegido por huellas (`curriculo/huellas.json`); para cambiarlo:
  `python3 herramientas/huellas.py --liberar ID`.

## 5. Estado actual (30-11-2026)

- `main` valida con **ERRORES: 0**.
- Los cuatro ejes y seis niveles están migrados a datos y aprobados (ver `docs/DIAGNOSTICO_BANCO.md`).
- **Actualización del 30-11-2026 (cuenta nueva, `maravena04-ai/guias`).** El repositorio se traspasó a la cuenta
  `maravena04-ai`. Los PR #5 y #6 ya están fusionados. Quedan abiertos, en este orden de fusión:

| PR | Qué trae | Estado |
|---|---|---|
| #9 | Bancos de alternativas a **120 preguntas** en los 66 contenidos y figuras en las alternativas (≥40 % en las unidades con gráficos); incluye el #8, que se cierra. | Listo. 4.437 ítems nuevos con revisión pendiente; ningún ítem anterior cambia. |
| #10 | README por carpeta, `herramientas/aprobacion/`, conteos del diseñador web. | Listo; va sobre el #9. |
| #3 | Nuevo formato de guías de alternativas. | Conflicto de `docs/REGLAS_GUIAS.md` resuelto (sus reglas pasan a ser 19 a 22). |
| #7 | Este traspaso. | Listo. |
| #11 | 633 preguntas de las evaluaciones del docente (Números, Álgebra y recta). | Listo; va sobre el #7. |
| #12 | Limpieza y orden del repositorio: bancos ordenados, se retira lo ya usado, `material_original/` por carpetas. | Listo; va sobre el #11. |

- Hilo que quedó esperando a marcelo, «Permitir elegir cantidad de ejercicios por guía»: lo único pendiente era que
  marcelo aprobara y fusionara el PR #5, y revisara las 16 preguntas nuevas con figura de semejanza (1M-GEO-SEM).
  Claude ofreció además completar con figuras los demás bancos de alternativas de geometría y funciones, que hoy
  no llegan al 40 % (la guía se arma igual, pero avisa).
- **Récords de los juegos:** se guardan solo en el navegador de cada estudiante (almacenamiento local). No hay
  servidor ni cuentas: si cambian de equipo o borran los datos del navegador, se pierden.
- **Duelo en clase** sincroniza los celulares usando la sala en vivo de las páginas de claude.ai. Al cambiar de
  cuenta hay que volver a publicarlo como página (Artifact) desde la cuenta nueva; fuera de claude.ai funciona solo
  en «modo ensayo» (pestañas del mismo navegador).

## 6. Pendientes y próximos pasos

1. Fusionar los PR #9, #10, #3, este traspaso (#7), #11 y #12, en ese orden (y cerrar el #8, incluido en el #9).
2. Configurar el entorno nuevo de Claude Code con LaTeX y conectar GitHub a la cuenta nueva.
3. ~~Volver a publicar las páginas de claude.ai~~ Hecho el 07-12-2026 desde la cuenta nueva (los enlaces del
   repositorio ya apuntan aquí):
   - Diseñador de guías: https://claude.ai/artifact/4ZKQvuEYHZrrcP5a5UGr4T (declara `downloads`)
   - Sala de juegos: https://claude.ai/artifact/PTfR3pXxH2cNHndJo5KFVV
   - Duelo en clase: https://claude.ai/artifact/CBZzrV2gHovBBRQFF3KBM5 (declara `room`, la sala en vivo)
   Para que estudiantes u otros docentes las abran, marcelo debe compartirlas desde el menú Compartir de cada página.
4. Revisar las 16 alternativas nuevas de semejanza y aprobar las 150 alternativas propuestas de 4M geometría
   analítica (`material_original/pendientes/propuesta_alternativas_4M_geometria_analitica.pdf`).
5. ~~Revisar las preguntas nuevas de la ampliación~~ (aprobadas el 02-12-2026; falta proteger sus huellas con
   `python3 herramientas/huellas.py`, que debe correr el docente). Siguen pendientes las ~30 preguntas originales que mencionan una figura que no traen (aviso de la regla 15 de `validar.py`).
6. Decidir planes, precios y límites de descarga (`docs/negocio/PLANES_Y_LIMITES.md`) y, con eso, construir el
   servicio real: PDF compilado en servidor, cuentas, cupos y pagos. Hoy el diseñador trae el banco completo dentro
   de la página, así que no sirve todavía para vender.
7. `legado/bancos_a_mano/`: el banco de enteros de 1° medio escrito a mano sigue sin pasar a datos (el de 8° ya está en
   `contenido/numeros/8B/enteros/`).

## 7. Qué NO quedó en el repositorio (descargar antes de cerrar la cuenta)

Todo lo que sigue se puede **regenerar** desde el repositorio, así que no es indispensable, pero si marcelo quiere
conservar las copias exactas debe descargarlas desde la carpeta del proyecto en claude.ai antes de perder la cuenta:

- `entregas/modopaesmate_entrega_2026-11-16.zip` y `entregas/modopaesmate_entrega_2026-11-17.zip` (38,7 MB y
  76,5 MB): paquetes de entrega ya armados. Se regeneran con `publicar_biblioteca.py`.
- La carpeta `vigente/` (unos 150 MB: PDF, LaTeX y exportación de la app de los cuatro ejes). Se regenera con
  `publicar_biblioteca.py`.
- Todos los PDF generados de `geometria/`, `graficos_funciones/`, `datos_azar/graficos_7b/`, `guias/`, `plataforma/`
  (guías de muestra, evaluaciones de potencias, alternativas de semejanza, opciones de dos columnas, colores, etc.)
  y `geometria/figuras_preguntas_geometria.pdf` (muestrario de las 295 figuras). Se regeneran con `armar_guia.py`.
- `plataforma/plan_4m_geometria_analitica/clases_docente_y_estudiante.zip` y los PDF de esa planificación.
- Las páginas publicadas en claude.ai (diseñador, Sala de juegos, Duelo, menús de aprobación, auditorías,
  instrucciones por nivel, cronograma de Números). Su código fuente está en el repositorio, salvo los menús
  antiguos de aprobación y auditoría, que ya se aplicaron al banco.
- Los chats y la memoria del proyecto: no se pueden exportar a GitHub. Este documento resume lo importante.

Lo que **sí se copió** al repositorio desde la carpeta del proyecto:

- Las fichas originales `.tex` de Geometría y Datos y Azar → `material_original/fuentes_tex/`.
- Los 77 archivos que marcelo subió a los chats (fichas `.tex`, PDF de referencia, imágenes, un `.docx` y un `.zip`
  con los bancos originales de Números) → `material_original/` (el 01-12-2026 se ordenaron en `fichas_docente/`,
  `referencias/`, `fuentes_tex/` y `proyecto/`, y se quitaron las copias repetidas y las capturas).
- Logo del liceo → `plantillas/logos/`; `diagnostico.json` → `docs/`; propuestas pendientes de revisión →
  `material_original/pendientes/`; la propuesta de planes y precios → `docs/negocio/`.
- Los documentos de la carpeta (`README.md`, `REGLAS_GUIAS.md`, `ESPECIFICACION_MAESTRA.md`,
  `DIAGNOSTICO_BANCO.md`, `ESTRUCTURA_GEOMETRIA.md`) ya estaban en `docs/`, en una versión igual o más nueva.

**Importante:** el repositorio debe seguir siendo **privado**. `material_original/referencias/` incluye material de
terceros (preuniversitarios y textos) usado solo como referencia.

## 8. Para empezar en la cuenta nueva

1. Entrar a claude.ai con la cuenta nueva y conectar GitHub (https://claude.ai/connect-github), dando acceso a
   `maravena04-ai/guias`.
2. Crear un proyecto o sesión de Claude Code con este repositorio. Claude leerá `CLAUDE.md` y este archivo solo.
3. Primer pedido sugerido: «Lee TRASPASO.md, instala LaTeX en el entorno, corre validar.py y genera una guía de
   prueba para confirmar que todo funciona».
