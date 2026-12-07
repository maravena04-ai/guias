# herramientas/

**Los programas.** Los de uso diario están en esta carpeta; el resto, agrupado por tarea.

| Archivo o carpeta | Para qué |
|---|---|
| `armar_guia.py` | El motor: receta JSON → guía en PDF (versión estudiante y docente). |
| `validar.py` | Revisa todo el contenido; debe decir ERRORES: 0 antes de subir cambios. |
| `figuras_svg.py` | Genera los `.svg` de las figuras. |
| `diagnostico.py` | Diagnóstico del banco en cifras → `docs/DIAGNOSTICO_BANCO.md`. |
| `huellas.py` | Congela lo aprobado y libera cambios (`--liberar ID`). |
| `publicar_biblioteca.py` | Arma la carpeta «vigente» completa de entrega. |
| `latex.py`, `editorial.py`, `guia_tp.py`, `graficas.py`, `graficos_teoria.py`, `secuencia.py`, `objetivos.py`, `ajuste_paginas.py`, `huecos.py`, `planificacion.py`, `muestra.py` | Módulos que usa el motor. |
| `fabricas/` | Fábricas que amplían los bancos: `graficos_complemento.py`, `ampliacion_120.py`, `figuras_ejercicios.py`, `evaluaciones_docente.py`, `graficas_funciones.py`, `graficas_geometria.py`, y los módulos que usan (ver «Fábricas» en `docs/LEEME.md`). |
| `web/` | Exportación para la app, el generador web y los juegos. |
| `aprobacion/` | Menús de aprobación que siguen pendientes: pistas y errores de la app (`menu_app_etapa2.py`) y tiempo y espacio del generador (`menu_estimaciones.py`); `menu_aprobacion_algebra.py` y la plantilla HTML son su base. |

Los demás menús de aprobación, las auditorías, la migración a datos y las fábricas del banco original ya se usaron y se
retiraron el 01-12-2026; siguen en la historia de Git (ver «Limpieza del repositorio» en `docs/LEEME.md`).

Todos se ejecutan desde la raíz del repositorio, por ejemplo `python3 herramientas/validar.py`.
