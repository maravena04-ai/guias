# Videos de la Unidad 0 (PAES M1) con Pitágoras

- `motor.js`: personaje (Pitágoras modernizado), globo de diálogo y piezas de pizarra.
- `c1.js` … `c5.js`: guion de cada clase (0.1 a 0.5).
- `prev.py cN i:t …`: hoja de contacto para revisar escenas (`prev0.png`).
- `ren.py cN salida.mp4`: video 1920×1080 a 30 fps (deja `_cN.json` con las escenas).
- `aud.py _cN.json audio.wav semilla`: música y efectos sincronizados.
- Mezcla: `ffmpeg -i video.mp4 -i audio.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -movflags +faststart clase-0-N.mp4`.

Los videos terminados están en `paes/videos/` (con su portada `.jpg`) y aparecen en el paso 1 de cada clase de la Unidad 0.

## Revisión automática de superposiciones

`python3 chk.py cN` recorre cada escena cada medio segundo y avisa si un texto queda tapado por una caja o una línea, si dos textos se pisan, si un texto se sale de su recuadro o de la pizarra, o si un globo de diálogo tiene más de 4 líneas. Debe decir `0 problemas` antes de renderizar.

Render completo: `./rend.sh cN N semilla` (deja `clase-0-N.mp4`).
