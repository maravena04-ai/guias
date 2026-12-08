# Juegos (separados del generador de guías)

Todo lo de los juegos vive en esta carpeta; el generador de guías está en `web/prototipo/` y solo enlaza aquí. Comparten los ítems de `contenido/`, que se copian con `herramientas/web/exportar_juegos.py`.

## Duelo en clase

Juego de preguntas en vivo con los ítems de selección múltiple del banco (no crea contenido nuevo).
El docente proyecta la pregunta y los estudiantes responden desde el celular; gana puntos quien acierta,
más mientras más rápido responde (500 a 1000 por acierto, más un bono por racha).

- `duelo.html`: la página del duelo (docente y estudiante en el mismo archivo).
- `juegos.html`: sala de juegos independiente: Escalera PAES, Batalla por equipos, Supervivencia, Memorice y Misión semanal (con enlace al duelo). Guarda récords y la racha en el navegador.
- `datos/`: índice de contenidos e ítems por nivel, generados con `herramientas/web/exportar_juegos.py`.
- `fig/<contenido>.json`: las figuras (SVG) que usan los ítems de cada contenido, comprimidas; la página carga solo
  las del contenido que muestra (no van a Git; las genera el mismo script).

```bash
python3 herramientas/web/exportar_app.py
python3 herramientas/web/exportar_juegos.py
```

La sincronización entre celulares usa la sala en vivo de los Artifacts de claude.ai. Si se abre fuera de ahí,
funciona en "modo ensayo": entre pestañas del mismo navegador y con estudiantes de prueba.

## Publicación en claude.ai (07-12-2026)

Cada página se publica como artifact con sus archivos: `index.html` (la página), `datos/*.json` y `fig/*.json`.
Sala de juegos: https://claude.ai/artifact/PTfR3pXxH2cNHndJo5KFVV · Duelo: https://claude.ai/artifact/CBZzrV2gHovBBRQFF3KBM5
(el Duelo declara la capacidad `room`). Al cambiar el banco: `exportar_app.py`, `exportar_juegos.py` y volver a publicar.
