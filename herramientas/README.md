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
| `fabricas/` | Scripts que crearon o ampliaron contenido. Los últimos: `graficos_complemento.py` y `ampliacion_120.py` (ver `docs/LEEME.md`). |
| `web/` | Exportación para la app, el generador web y los juegos. |
| `aprobacion/` | Menús de aprobación para el docente y scripts que aplicaron sus respuestas (ya usados). |
| `auditoria/`, `validacion/`, `migracion/` | Historial de auditorías, validación de instrucciones y migración a datos (contexto, no uso diario). |

Todos se ejecutan desde la raíz del repositorio, por ejemplo `python3 herramientas/validar.py`.
