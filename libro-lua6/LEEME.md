# Lúa y Linda (libro 6 de la serie)

Interior: `interior-KDP.pdf` (80 páginas, 8,5 x 11 in, sin sangrado). Cubierta en acuarela aplanada a 300 ppp: `cubierta-KDP-papel-blanco.pdf` (17,43 x 11,25 in) y `cubierta-KDP-papel-crema.pdf` (17,45 x 11,25 in).

Textos de las escenas en `escenas.py` (TEXTOS). Linda se dibuja con `kind='linda'` en `animales.py` (pecas, corazón en el pecho) y `wave=True` para saludar con la patita. El bicho escondido es Mica, la hormiga. Regenerar:

    python3 libro.py && node render.js && node aplanar_cubierta.js && python3 aplanar_cubierta.py

Para la cubierta de papel crema, cambiar GROSOR_PAPEL a 0,0025 en `libro.py` y el viewport de `aplanar_cubierta.js` a 1676 de ancho.
