# Informe · Fase 6 (rama feature/fase6-correcciones)

Validación al cierre: ERRORES: 0 · AVISOS: 874  (regla 7: 38, regla 8: 59, regla 9: 2, regla 11: 687, regla 12: 88)
Los 20 documentos completos de 7° (fichas, bancos e ítems, docente y estudiante) regenerados después de cada tarea
tienen el .tex idéntico al de la versión 7, así que sus PDF no cambian. Solo cambian las guías a pedido (recetas),
como pedían 6.1 y 6.2.

| Tarea | Qué se cambió | Archivos | Resultado |
|---|---|---|---|
| 6.1 | Campos instruccion (vacío) e instruccion_original en los 687 ejercicios; campo opcional ayuda; guías agrupadas por instrucción con marca [instrucción pendiente] en la versión docente; avisos 11 (instrucción vacía) y 12 (depende de la posición) | contenido/numeros/7B/*/ejercicios.json, armar_guia.py, validar.py, migrar.py, migrar_banco_a_mano_7B.py, LEEME.md, ESTANDAR.md | 56 secciones, 36 mezclan tareas (191 grupos); 6 secciones con instrucción que depende de la posición. Lista: docs/PENDIENTES_INSTRUCCIONES_7B.md |
| 6.4 | cambiar excluye la pregunta a cambiar y avisa si no está en la guía | armar_guia.py | E120 en ejemplo_prueba: «esa pregunta no está en la guía»; E131: 6 reemplazos, sin E131 |
| 6.2 | Soluciones calculadas con aritmética exacta, marcadas solucion_origen: motor; opción ejercicios_ficha en recetas de guía con teoría | contenido/numeros/7B/*/teoria.json, armar_guia.py, recetas/ejemplo_teoria.json | 348 calculadas, 118 pendientes. Lista: docs/PENDIENTES_SOLUCIONES_7B.md. Revisada a mano una muestra de unas 90 |
| 6.5 | Documentado: definicion, recordemos y recuadro.contenido son fórmulas en modo matemático | docs/LEEME.md, curriculo/listas.json (solo la nota formato_campos) | Sin cambios en datos ni en latex.py |
| 6.3 | Lista con propuesta de corte; no se aplicó a los datos | docs/PENDIENTES_EJEMPLOS_7B.md | 158 ejemplos, 47 con propuesta |
| 5.5 | Repositorio remoto | origin = github.com/marceloaravena-modopaesmate/guias | Subidas main, develop y feature/fase6-correcciones; salida/ no se subió |

Nota sobre 6.2: la guía con teoría usaba solo ejercicios del banco, así que las soluciones de la ficha no aparecían en
ninguna guía. Con "ejercicios_ficha": true en la receta se agregan la práctica de la ficha y sus soluciones (las que
faltan salen como [solución pendiente]).

## Para el docente

1. Escribir las instrucciones (docs/PENDIENTES_INSTRUCCIONES_7B.md).
2. Completar las 118 soluciones (docs/PENDIENTES_SOLUCIONES_7B.md).
3. Aprobar o corregir el corte de los ejemplos (docs/PENDIENTES_EJEMPLOS_7B.md).
4. Revisar las decisiones 1, 2 y 8 de docs/PROPUESTA_7B.md.
