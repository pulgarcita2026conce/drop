# C2 · "El Viejo Pascuero espía" (animado) — borrador de guion y prompts

## Contexto
- Producto: pack de 2 walkie-talkies con cámara para niños (uno rosado pastel, uno celeste pastel), $36.990 CLP. Tienda chilena (Oklollevo). Anuncio de Meta, tráfico frío, vertical 9:16, Navidad 2026.
- Público: mamás/papás/abuelos en Chile, 25 a 65 años. En Chile se dice **Viejo Pascuero** (o "Viejito Pascuero"), nunca "Papá Noel".
- Concepto del plan: el Viejo Pascuero vigila con su walkie con cámara a un niño portándose mal ("Te estoy viendo, Tomás"); los duendes le reportan por video desde distintas casas; giro: el niño encuentra el walkie bajo el árbol y ahora él espía a su hermana; cierre: "Este año, el Viejo Pascuero deja dos" + precio.
- Método (Viral Commerce): entretener primero, abrir en el conflicto, formato distinto al C1 (que es live-action realista con una mamá y dos hermanos).
- Producción: una imagen fija por toma (Nano Banana 2, con fotos reales del producto como referencia) y luego se anima cada imagen con Gemini Omni Flash 1.2 (clips de 4 s con audio y voces generadas, labios sincronizados). Cada clip de 4 s cuesta ~2,2 créditos; cada imagen ~0,5–1. Saldo: ~102 créditos. La usuaria quiere gastar lo mínimo y que salga bien a la primera.
- Lecciones del C1: (a) una frase quedó cortada por recortar el clip: las frases deben ser cortas y terminar antes de los 4 s; (b) el modelo de video a veces deforma el producto; (c) cada clip genera su propia voz, así que un mismo personaje puede sonar distinto entre clips; (d) yo no puedo escuchar el audio, solo medir volumen.
- Cierre: tarjeta estática animada estilo landing (HTML → PNG → ffmpeg), 6 s aprox., con voz en off de Cartesia "Tiktok Mujer" (regla del proyecto).

## Estilo visual
Animación 3D estilizada tipo película familiar navideña (personajes redondeados, ojos grandes, luz cálida). Los walkies deben verse idénticos al producto real.

## Tomas (total ≈ 30 s)
| # | Dur | Imagen | Acción y diálogo (español chileno) |
|---|---|---|---|
| 1 | 4 s | Oficina del Viejo Pascuero en el Polo Norte, de noche. Él sostiene el walkie celeste; en la pantalla se ve a Tomás rayando la pared. | Levanta una ceja y dice al walkie: «Te estoy viendo, Tomás.» |
| 2 | 4 s | Living de noche, árbol de Navidad. Tomás (7 años, pijama rojo) con un crayón, pared rayada detrás. | Se congela, mira para todos lados asustado: «¿Quién dijo eso?» |
| 3 | 4 s | Un duende escondido entre las ramas del árbol de esa casa, con el walkie rosado. | Susurra: «Aquí duende siete. Tomás rayó la pared. Cambio.» |
| 4 | 4 s | Otro duende en el techo nevado de otra casa, mirando por una ventana, con un walkie celeste. | «Duende tres: la Sofi se comió todas las galletas. Cambio.» |
| 5 | 4 s | Mañana de Navidad. Tomás abre una caja bajo el árbol con los dos walkies (rosado y celeste). | Feliz: «¡Un walkie con cámara!» |
| 6 | 4 s | Tomás escondido detrás del sillón con el celeste; en su pantalla se ve a su hermana Sofi comiendo una galleta a escondidas. | Susurra riéndose: «Te estoy viendo, Sofi.» |
| 7 | ~6 s | Tarjeta de cierre estilo landing: titular «ESTE AÑO, EL VIEJO PASCUERO DEJA DOS», foto del pack, «PACK DE 2 UNIDADES», $36.990, botón «¡COMPRA AHORA!». | Voz en off: «Este año, el Viejo Pascuero deja dos. Pack de dos por solo treinta y seis mil novecientos noventa. ¡Compra ahora!» |

## Prompts de imagen (en inglés, para Nano Banana 2)
Prefijo común: "Vertical 9:16 frame from a high-quality stylized 3D animated family Christmas film: soft rounded cartoon characters with big expressive eyes, warm cinematic lighting, rich detail. No text, no logos, no watermark."
Bloque producto (con fotos reales como referencia): "The kids' video walkie-talkie must look EXACTLY like the product reference photos: rounded rectangular pastel plastic body, one antenna on the top left, small front camera lens centered at the top, square screen, speaker grille with vertical slots at the bottom, side buttons. Keep shape, proportions and colors identical."
- T1: Santa Claus (classic red suit, white beard, round glasses) sitting at a wooden desk in his cozy North Pole office at night, snow outside the window, holding the pastel light-blue walkie-talkie in one hand looking at its screen with one eyebrow raised; the screen shows the boy from the reference image drawing on a wall with a crayon. Medium close-up.
- T2 (ya generada, sirve de referencia de Tomás): niño latino de 7 años, pelo castaño desordenado, pecas, pijama rojo con estrellas, crayón azul, pared rayada, árbol de Navidad.
- T3: small Christmas elf (green suit, pointy hat and ears) hiding among the branches of the Christmas tree, whispering into the pastel pink walkie-talkie; blurred in the background the boy from the reference next to the scribbled wall.
- T4: another elf (different look, red scarf) lying on a snowy rooftop at night peeking down through a skylight, holding a pastel light-blue walkie-talkie; through the window below a little girl in yellow pajamas eating cookies from a plate.
- T5: Christmas morning, daylight; the boy from the reference kneeling at the tree over an open white gift box with a tray holding the pink and the light-blue walkie-talkie; amazed smile.
- T6: the boy hiding behind a sofa holding the light-blue walkie-talkie close, grinning mischievously; its screen shows a little girl in yellow pajamas eating a cookie; the same girl small in the background near the tree, back turned.

## Prompts de video
"Animate this exact image in the same 3D animated film style. [acción + frase entre comillas]. Speech in Chilean Spanish, lips synced, the line fully finished before the clip ends. Keep the walkie-talkie's shape and colors exactly as in the image. Soft natural ambience, no music, no subtitles, no on-screen text."

## Costo estimado
6 imágenes (~5 créditos) + 6 clips de 4 s (~13 créditos) ≈ 18–20 créditos si todo sale a la primera; hasta ~30 si hay que repetir 2 o 3 tomas.
