# Estado del proyecto (para retomar en otra sesión)

Última actualización: 2026-12-08

## Dónde está cada cosa
- **Creativos (imágenes y videos):** carpeta `creativos/` de este repositorio y Google Drive, carpeta `drop` (una subcarpeta por pieza).
- **Plan de testeo:** Claude Doc "Plan de testeo Walkie-Talkies con Cámara · Navidad 2026" — https://claude.ai/artifact/DQ6iVdeMMAjHAuNkEYKeDe
- **Reglas fijas:** `CLAUDE.md` (cuenta Meta Oklollevo, modelos de creativos).
- **API de generación:** APIMart, credencial guardada en el entorno de nube "drop".

## Walkie-Talkies con Cámara ($36.990)
| Pieza | Estado | Repo | Drive |
|---|---|---|---|
| Réplica unboxing (sin audio) | Lista | `creativos/walkie-replica/` | `drop/walkie-replica-unboxing` (falta el mp4 final, pesa más de 7,5 MB) |
| C1 "¡Es mío!" v5 (32,5 s, escena de la mamá completa de 4 s; igual al v3 pero el cierre lo dice la voz de la mamá, clonada en Cartesia: voz "Mama C1", id 458bd804-cf48-44ea-8589-f7f725456477) | Listo; versión con música al 49 % en `creativos/c1-es-mio/c1_es_mio_final.mp4` (falta aprobar la música) | `creativos/c1-es-mio/c1_es_mio_v5.mp4` | pendiente de subir (pesa 13,8 MB) |
| C2 "El Viejo Pascuero deja dos" (28,5 s, animado, subtítulos, cierre con voz "Mamá", música `creativos/musica/funky_nodding_groove.mp3` al 49 % con corte en la frase final de Tomás) | **Aprobado y terminado** | `creativos/c2-viejo-pascuero/c2_viejo_pascuero_final.mp4` | pendiente de subir |
| C4 "El regalo que nadie usó" (20,7 s, realista, rótulos y subtítulos, cierre con voz "Mamá", música al 49 %) | **Aprobado y terminado** | `creativos/c4-regalo-que-nadie-uso/c4_regalo_final.mp4` | pendiente de subir |

## Pendientes
- C1: falta agregar la música de fondo que elegirá la usuaria.
- Pixel y VARIANT_ID en la landing.
- Costo del producto para calcular el punto de equilibrio.
- Conectar el Instagram de Oklollevo a la cuenta publicitaria.
- Reclamar en APIMart créditos retenidos de 2 tareas trabadas: task_01M9BT86G3G9EA9RFQ04485TS5 y task_01M9BX3S93F5BED321AN6C23RB (6 créditos cada una).

## Cómo retomar
Abrir una sesión nueva con este repositorio y decir: "lee ESTADO.md y seguimos".

## Campaña Meta (publicada 2026-12-09)

- Cuenta: OkLollevo.com (1151247806837437). Campaña `120254673287530209` "Walkie-Talkies Navidad | Ventas | ABO test creativos", objetivo Ventas, optimiza a Compra (píxel 1470418770805731), sin catálogo.
- 3 conjuntos ABO a $5.000/día c/u, Chile 25+ abierto: C1 `120254673290160209`, C2 `120254673290320209`, C4 `120254673290350209`. Un anuncio de video por conjunto.
- Link directo al producto con UTM (source=meta, medium=paid_social, campaign/term/content = nombres de campaña/conjunto/anuncio). Mejoras Advantage+ del creativo apagadas.
- Videos alojados también en Archivos de Shopify (walkie_c1_es_mio.mp4, walkie_c2_viejo_pascuero.mp4, walkie_c4_regalo.mp4).
- Pendiente: número de WhatsApp de Lucy Bot; el píxel solo registra PageView (verificar evento Purchase con compra de prueba); activar Mercado Pago en Shopify.

### Actualización 2026-12-09 (tarde)

- Público cambiado a **solo Región Metropolitana**, 25+ (los 3 conjuntos).
- Texto de los anuncios con línea de WhatsApp (wa.me/56957414422).
- Tema de Shopify publicado: **"Landing blanqueador + walkie-talkies"** (antes el tema en vivo no tenía la landing de walkie-talkies y el link del anuncio habría salido en blanco).
- Verificado: link de los anuncios = URL del producto en la tienda (`/products/walkie-talkies-con-camara-pack-de-2`, plantilla `walkie-talkie`). Campaña y 3 anuncios ACTIVOS.
- Pendiente: activar Mercado Pago + compra de prueba (el pixel aún no registra compras); revisar la landing desde el celular.

### Campaña copia con pixel "juguetes" (9-dic-2026)

- Campaña nueva `120254691160310209` "Walkie-Talkies Navidad | Ventas | ABO test creativos | pixel juguetes": copia de la original con el pixel **juguetes** (`1705347558032575`). Publicada y activa; anuncios en revisión al momento de crearla.
- Conjuntos ($5.000/día, RM 25+): C1 `120254691168040209`, C2 `120254691168120209`, C4 `120254691168480209`. Anuncios: C1 `120254691170750209`, C2 `120254691170910209`, C4 `120254691171160209` (mismos creativos que la original).
- La original (`120254673287530209`, pixel de OkLollevo) sigue activa: entre las dos gastan $30.000/día. Pendiente que la usuaria decida si se pausa.
- El pixel juguetes no había recibido ningún evento al crear la campaña: confirmar que esté instalado en Shopify.
- Reportes programados (9:50, 14:50, 17:50, 20:50) cubren ambas campañas.

## Blanqueador apagado (9-dic-2026)

- A pedido de la usuaria se pausaron las dos campañas del blanqueador: "ABO-WEB BLANQUEADOR - REMARKETING" (120254269616310209) y "ABO-WA BLANQUEADOR VIÑA STGO" (120254271152050209). No vendían y casi no gastaban.
- Siguen activas las dos de walkie-talkies (original y "pixel juguetes").
- "Peluche - Copia REMARKETING" (120240756707570209) también se pausó a pedido de la usuaria (10-dic). Solo quedan activas las dos de walkie-talkies.

## Campaña "pixel juguetes" apagada (10-dic-2026)

- A pedido de la usuaria se pausó "Walkie-Talkies Navidad | ... | pixel juguetes" (120254691160310209): el pixel juguetes nunca recibió datos y la mitad de sus clics venía de anuncios dentro de apps/juegos.
- Única campaña activa en la cuenta: la original de walkie-talkies (120254673287530209), 3 conjuntos a $5.000/día. No se cambiaron presupuestos.
- Diagnóstico del 9-dic (Shopify): 68 visitas, 6 carritos, 5 llegaron al pago, 0 compras reales. Mostrar el anuncio sale caro ($12.000–$30.000 por mil vistas). Pendiente que la usuaria pruebe el pago desde el celular; hay 2 pagos abandonados de walkie-talkies por recuperar.
- Ideas conversadas y no hechas: conjunto de prueba con público de padres; subir C2 a $10.000.

## Todo apagado (12-dic-2026)

- Otra sesión creó dos campañas más de walkie-talkies: "ABO Padres" (120254708637770209; conjuntos C1, C2, C4) y "CBO" (120254707994920209; un conjunto con 3 anuncios).
- El 12-dic a las 07:59 (hora de Chile) quedaron en pausa las tres campañas de walkie-talkies (original, Padres y CBO). No fue esta sesión. Al 14-dic no hay ninguna campaña prendida en la cuenta.
- Balance final (desde el 9-dic): $101.102 gastados, 16 carritos, 9 inicios de pago, 0 compras. Mejor video: C2 "Viejo Pascuero" (10 carritos, 5 inicios de pago con $22.861). C1 "Es mío" no trajo carritos.
- Sospecha principal: problema en el pago (9 personas llegaron a pagar y ninguna compró). Pendiente que la usuaria pruebe una compra desde el celular entrando por el anuncio.
- La conexión de Shopify con Claude pide iniciar sesión de nuevo (desde el 12-dic).
- Reportes programados (9:50, 14:50, 17:50, 20:50) siguen corriendo; pendiente que la usuaria diga si se detienen mientras todo esté apagado.

## 16 y 17-dic-2026
- 16-dic: la conexión de Shopify con Claude volvió, pero quedó conectada a la tienda equivocada (Desechables Chiguayante), no a Llevalo. No se usó esa información. Pendiente que la usuaria la reconecte a Llevalo.
- 17-dic: a pedido de la usuaria se detuvieron los reportes programados (9:50, 14:50, 17:50, 20:50). Quedaron en pausa, no borrados: se pueden volver a prender cuando haya una campaña activa.
- Siguen todas las campañas en pausa y $0 de gasto desde el 12-dic.
