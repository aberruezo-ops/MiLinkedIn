# SERIE LÚA · Estado del proyecto (traspaso)

Cuentos para colorear de 4 a 8 años, firmados como Alex Berruezo. Descripción de la serie en `serie-lua.md`.

## Volumen I · «Lúa, la gatita gris» (`libro-lua/`)
- Unificado con el formato del volumen II: tipografía, maquetación, «Volumen I» en portadilla y créditos, 20 páginas de pasatiempos (76 páginas en total) y cubierta en acuarela de Higgsfield con la misma Lúa que el II.
- Listo para KDP: `interior-KDP.pdf`, `cubierta-KDP-papel-blanco.pdf` y `-papel-crema.pdf`. Ficha completa en `libro-lua/ficha-amazon.md`.

## Volumen II · «Lúa y el jardín de todos» (`libro-lua2/`)
- Listo para KDP: `interior-KDP.pdf` (80 páginas, 8,5 x 11 in, sin sangrado) y cubierta en acuarela aplanada a 300 ppp: `cubierta-KDP-papel-blanco.pdf` (17,43 x 11,25 in) y `cubierta-KDP-papel-crema.pdf` (17,45 x 11,25 in). Arte en `libro-lua2/arte/`.
- Ficha completa en `libro-lua2/ficha-amazon.md` (subtítulo, descripción, 7 palabras clave, categorías, precio 8,99 €, declaración de IA). Contenido completo en `libro-lua2/contenido-libro.md` y `.pdf`.
- Raspi es gata (unificado). Regenerar: `python3 libro.py && node render.js && node aplanar_cubierta.js && python3 aplanar_cubierta.py`.
- Última incidencia en KDP: la miniatura de la cubierta salía recortada porque el tamaño de impresión seguía en 6 x 9. Solución indicada: elegir 8,5 x 11, papel blanco, volver a subir interior y cubierta de papel blanco.
- Ojo: en la portada en acuarela del II, Neu sale de pelo largo, y es de pelo corto. Sin corregir; corregirla costaría unos 2,75 créditos.
- Pendiente de decisión del autor: cambiar «Texto e ilustraciones: Alex Berruezo» de la portadilla, porque las ilustraciones son de IA.

## Volumen III · «Lúa y el vecino nuevo» (`libro-lua3/`)
- Escrito y maquetado. Interior listo: `interior-KDP.pdf` (80 páginas, 8,5 x 11 in). Cubierta en acuarela (Higgsfield) aplanada a 300 ppp: `cubierta-KDP-papel-blanco.pdf` (17,43 x 11,25 in) y `cubierta-KDP-papel-crema.pdf` (17,45 x 11,25 in). Arte en `libro-lua3/arte/`.
- Personaje nuevo: Tilo, el erizo (`erizo.py`). Bicho escondido: Chispa, la luciérnaga. Texto completo en `contenido-libro.md`, ficha en `ficha-amazon.md`.
- Pendiente: que el autor lea y apruebe el cuento; decidir el crédito de la portadilla (ahora solo pone «Alex Berruezo»).
- Regenerar: `python3 libro.py && node render.js && node aplanar_cubierta.js && python3 aplanar_cubierta.py`.

## Volumen IV · «Lúa y la Navidad» (`libro-lua4/`)
- PUBLICADO en KDP (confirmado por el autor el 30-11-2026) con el interior y la cubierta de papel blanco de esta carpeta. No cambiar nada de este libro sin avisar: cualquier cambio exige volver a subir los archivos a KDP.
- Escrito, maquetado y con cubierta en acuarela (Higgsfield, 5,5 créditos). Listo para KDP: `interior-KDP.pdf` (80 páginas), `cubierta-KDP-papel-blanco.pdf` y `-papel-crema.pdf`. Ficha en `ficha-amazon.md`, contenido en `contenido-libro.md` y `.pdf`.
- Bicho escondido: Rojillo, el petirrojo. Tilo aparece dormido (los erizos hibernan; la guía lo explica).
- Pendiente: que el autor lea y apruebe el cuento. Para una Navidad es mejor publicarlo antes de mediados de noviembre, así que si no entra este año, dejarlo para el siguiente.
- Continuidad: Robin sale en este libro (IV), ya publicado, pero el V cuenta su llegada al jardín. Solución propuesta, sin tocar el IV: ajustar los dos primeros textos del V para que Robin ya viviera en el jardín desde el invierno. Pendiente de OK del autor.

## Volumen V · «Lúa y Robin, la más pequeña» (`libro-lua5/`)
- Escrito, maquetado y con cubierta en acuarela (Higgsfield, 5,5 créditos). Listo para KDP: `interior-KDP.pdf` (80 páginas), `cubierta-KDP-papel-blanco.pdf` y `-papel-crema.pdf`. Ficha en `ficha-amazon.md`, contenido en `contenido-libro.md` y `.pdf`.
- Personaje nuevo: Robin (`kind='robin'` en `animales.py`). Bicho escondido: Tato, el caracol.
- Pendiente: que el autor lea y apruebe el cuento; confirmar que Robin es de pelo corto (se supuso); volumen VI, todavía sin escribir.

## Volumen VI · «Lúa y Linda» (`libro-lua6/`)
- Escrito, maquetado y con cubierta en acuarela (Higgsfield, 5,5 créditos). Listo para KDP: `interior-KDP.pdf` (80 páginas), `cubierta-KDP-papel-blanco.pdf` y `-papel-crema.pdf`. Ficha en `ficha-amazon.md`, contenido en `contenido-libro.md` y `.pdf`.
- Personaje nuevo: Linda (`kind='linda'` y `wave=True` en `animales.py`). Bicho escondido: Mica, la hormiga.
- Suposiciones del autor sin confirmar: Linda es de pelo corto; el tema (decir que no con cariño) lo eligió el asistente a partir de que Linda es muy buena y sale a saludar.
- Pendiente: que el autor lea y apruebe el cuento.

## Personajes
Lúa, gatita gris. Raspi, gata parda atigrada. Neu, gata blanca de pelo corto. Hera, labradora color chocolate con el hocico canoso y collar rojo. Tilo, erizo (volumen III). Robin, gatita blanca y negra muy menuda, de pelo corto, mancha negra en el ojo y la oreja izquierdos y en el lomo, sin colmillos de arriba (se presenta en el volumen V). Tato, caracol escondido (V). Linda, gatita de pelo corto parda muy clarita, con pecas y un corazón en el pecho, que sale a saludar (volumen VI).

## Preferencias del autor
Español, tono conversacional y directo, sin rayas «—» ni iconos. Decir siempre la verdad y avisar del coste en créditos. No afirmar que lo hecho con IA es humano.
