# Prototipo: La pradera de Doña Posi

Dos pasatiempos del mundo 1 para probar en el móvil con niños de 4 a 6 años:

- **Busca las a** (Pulpi): cinco «a» escondidas entre otras vocales, algunas camufladas con el color de la posidonia. Cada «a» encontrada quita un plástico de la pradera.
- **Sopa de vocales** (Doña Posi): cinco rondas, una por vocal; hay que tocar las tres casillas de la vocal que se oye.

Cómo abrirlo: abre `pradera.html` desde un servidor local (por ejemplo `python3 -m http.server` en esta carpeta) o usa la versión publicada. Las instrucciones se oyen con la voz en español del propio navegador; si el dispositivo no tiene voz en español, el texto queda en pantalla.

Probado en un iPhone simulado: las dos partidas se completan sin errores. Pendiente: probarlo con niños de verdad y anotar dónde se atascan.

Límites del prototipo: la voz es la sintética del dispositivo (la definitiva sería grabada, con acento de España y de Latinoamérica); los personajes son recortes de las hojas de concepto generadas con IA; no guarda progreso.

## Versión 2 (2026-11-28)

- Fondo ilustrado de la pradera de posidonia, en el estilo de los personajes; algunas letras quedan sobre la posidonia de los lados, camufladas.
- Plásticos ilustrados (bolsa, botella, red) que suben y desaparecen al encontrar cada «a».
- Música de ambiente submarina con botón para quitarla; baja de volumen cuando habla un personaje.
- Efectos propios: acierto, «prueba otra vez», plástico que se va flotando y celebración final.

Imágenes y sonidos generados con Higgsfield (Nano Banana 2, Seedream 5.5, ElevenLabs Music, Mirelo). Antes de publicar la app, comprobar las condiciones de uso comercial de cada uno.

## Versión 3: voces con acento de España (2026-11-28)

- 30 frases grabadas en `audio/voz/`: Pulpi con voz de niño pequeño y Doña Posi con voz pausada. Si un audio no carga, habla la voz del navegador con el mismo texto.
- Motor: Piper (código abierto, licencia MIT), voz `es_ES-sharvard-medium`, hablante femenina. **Licencia de la voz: CC BY 3.0** (corpus Sharvard, Universidad de Edimburgo): hay que citarla en los créditos de la app.
- Las voces de Higgsfield se descartaron: sus cinco motores usan voces de fondo inglés y sonaban con acento americano.
- Entonación: cada oración se genera por separado; se amplía la melodía (más en Pulpi), las preguntas suben al final, las exclamaciones tienen más energía y las pausas dependen de la puntuación. La voz de niño se obtiene cambiando tono y timbre por separado (WORLD vocoder), no solo el tono.
- Comprobado por medición, no de oído: las 2 preguntas suben al final; 3 frases con tono anómalo se regeneraron.
- Para regenerar o añadir frases: `herramientas/generar_voces.py` con `herramientas/lineas.json` (requiere `pip install piper-tts pyworld soundfile` y el modelo de voz de Piper).
- Para la versión comercial: voces grabadas por actores de doblaje de España.
