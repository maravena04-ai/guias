# Juegos (separados del generador de guías)

Todo lo de los juegos vive en esta carpeta; el generador de guías está en `web/prototipo/` y solo enlaza aquí. Comparten los ítems de `contenido/`, que se copian con `herramientas/web/exportar_juegos.py`.

## Duelo en clase

Juego de preguntas en vivo con los ítems de selección múltiple del banco (no crea contenido nuevo).
El docente proyecta la pregunta y los estudiantes responden desde el celular; gana puntos quien acierta,
más mientras más rápido responde (500 a 1000 por acierto, más un bono por racha).

- `duelo.html`: la página del duelo (docente y estudiante en el mismo archivo).
- `juegos.html`: sala de juegos independiente: Escalera PAES, Batalla por equipos, Supervivencia, Memorice y Misión semanal (con enlace al duelo). Guarda récords y la racha en el navegador.
- `datos/`: índice de contenidos e ítems por nivel, generados con `herramientas/web/exportar_juegos.py`.
- `fig/`: copias de las figuras que usan esos ítems (no van a Git; las genera el mismo script).

```bash
python3 herramientas/web/exportar_app.py
python3 herramientas/web/exportar_juegos.py
```

La sincronización entre celulares usa la sala en vivo de los Artifacts de claude.ai. Si se abre fuera de ahí,
funciona en "modo ensayo": entre pestañas del mismo navegador y con estudiantes de prueba.
