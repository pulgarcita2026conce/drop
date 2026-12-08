# Guía de instalación en Shopify

Landing: Walkie-Talkies con Cámara – Pack de 2

## Estado en la tienda (8 de diciembre de 2026)

La landing ya está cargada en la tienda **Llevalo**, pero todavía no es visible para los clientes:

| Qué | Dónde quedó | Estado |
|---|---|---|
| Sección y plantillas | Tema **"Landing blanqueador + walkie-talkies"** (copia del tema en vivo) | Sin publicar |
| Página | `/pages/walkie-talkies` | Creada; se ve en blanco hasta publicar el tema |
| Producto | "Walkie-Talkies con Cámara para Niños – Pack de 2", $36.990 | Borrador |
| Imágenes | Contenido > Archivos, con prefijo `wt-` | Listas |

Para dejarla en vivo faltan dos pasos: **publicar ese tema** y **activar el producto** (y publicarlo en el canal Tienda online).

Particularidades de esta tienda:

- El tema en vivo muestra en blanco todo lo que no sea una landing, por eso las plantillas usan el armazón `landing` (`"layout": "landing"`). En otro tema habría que quitar esa línea.
- La sección carga la tipografía Nunito por sí sola; no hace falta tocar `layout/theme.liquid`.
- La sección de video está oculta (`show_video: false`) hasta tener el video del proveedor.
- Los pasos 1 a 6 de más abajo ya están hechos; quedan como referencia.

## Archivos del proyecto

| Archivo | Destino en el tema de Shopify |
|---|---|
| `shopify/sections/wt-landing.liquid` | `sections/wt-landing.liquid` |
| `shopify/templates/page.walkie-talkie.json` | `templates/page.walkie-talkie.json` |
| `shopify/snippets/wt-buy-button.liquid` | `snippets/wt-buy-button.liquid` (opcional) |
| `images/*.png`, `images/*.webp` | Contenido > Archivos (o directamente desde el editor de temas) |

`index.html` es solo la vista previa independiente. No se sube a Shopify.

## 1. Crear el producto

1. Admin de Shopify > **Productos > Agregar producto**.
2. Título: `Walkie-Talkies con Cámara para Niños – Pack de 2`.
3. Precio: el precio de venta definitivo (ver nota de precio al final).
4. **No completar "Precio de comparación"** salvo que exista un precio anterior real y demostrable.
5. Subir las fotos reales del producto (`product-pack.png`, `product-specs.png`, `product-use.webp`, `product-charging.png`).
6. Inventario: activar seguimiento solo si el proveedor informa stock; si no, marcar "Seguir vendiendo cuando se agote" según tu operación.
7. Estado: **Activo**, y publicado en el canal **Tienda online**.

## 2. Duplicar el tema antes de tocar código

1. **Tienda online > Temas**.
2. En el tema actual: **⋯ > Duplicar**. Trabaja siempre sobre la copia.

## 3. Subir los archivos al tema

1. En el tema duplicado: **⋯ > Editar código**.
2. Carpeta **sections** > *Agregar una nueva sección* > nombre `wt-landing` > pegar el contenido de `wt-landing.liquid` > Guardar.
3. Carpeta **templates** > *Agregar una nueva plantilla* > tipo **page**, formato **JSON**, nombre `walkie-talkie` > pegar el contenido de `page.walkie-talkie.json` > Guardar.
4. (Opcional) Carpeta **snippets** > `wt-buy-button` > pegar el contenido.

## 4. Cargar la tipografía

La sección usa **Nunito**. Agrega esto dentro de `<head>` en `layout/theme.liquid`:

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800;900&display=swap" rel="stylesheet">
```

Si no se agrega, la landing usa la fuente del sistema y sigue funcionando.

## 5. Crear la página

1. **Tienda online > Páginas > Agregar página**.
2. Título: `Walkie-Talkies con Cámara`.
3. En **Plantilla del tema** elegir `walkie-talkie`.
4. Guardar. La URL queda como `/pages/walkie-talkies-con-camara` (editable en "Editar SEO").

## 6. Configurar la sección en el editor visual

1. **Tienda online > Temas > Personalizar** (en el tema duplicado).
2. Selector superior > **Páginas > walkie-talkie**.
3. Clic en la sección **Walkie-Talkie Landing** y completar:

| Ajuste | Qué poner |
|---|---|
| Producto Shopify | El producto creado en el paso 1. **Esto activa el precio real y los botones de compra.** |
| Imagen del producto | `fotos/00-pack-de-2-unidades.jpg` (los dos walkie-talkies juntos, sin caja ni accesorios, con el texto "Pack de 2 unidades") |
| Texto destacado / Subtítulo | Dejar por defecto o ajustar |
| Mostrar sección de video | Desactivar si aún no hay video |
| URL del video | URL *embed* de YouTube: `https://www.youtube.com/embed/ID?rel=0` |
| Imagen – Comunicación con video | `fotos/01-hermanos-viendose.jpg` |
| Imagen – Aventuras | `fotos/03-aventura-plaza.jpg` |
| Imagen – Para toda la familia | `fotos/02-mama-e-hijo.jpg` (si queda vacía, la sección no se muestra) |
| Imagen – Funciones (infografía) | `fotos/06-infografia-funciones.jpg` |
| Imagen – Funciones (acercamientos) | `fotos/07-acercamientos.jpg` |
| Imagen – Funciones (diagrama del fabricante) | `images/product-specs.png` |
| Imagen – Qué incluye | `fotos/00-pack-de-2-base.jpg` (los dos dispositivos, sin texto) |
| Imagen – Comparación | `fotos/08-comparacion.jpg` |
| Imagen – Cierre | Dejar vacía: usa la imagen principal con los dos walkie-talkies. Opcional: `fotos/05-momento-regalo.jpg` |

### Campaña de Navidad (ángulo "un regalo, dos niños")

La sección trae el ajuste **Activar campaña de Navidad** (activado por defecto). Con él:

- El hero pasa a "¡Un regalo, dos sonrisas esta Navidad!" y el botón a "Regalar el pack de 2".
- Se agregan tres bloques: "Una sola caja, y juegan los dos", "El regalo que los junta a jugar" y "Dos nietos, dos sobrinos, un solo regalo".
- La oferta y el cierre cambian a su versión navideña.

| Ajuste | Archivo |
|---|---|
| Navidad – Abren la misma caja | `fotos/n1-abren-la-caja-burbuja.webp` |
| Navidad – Juegan los dos | `fotos/n2-juegan-los-dos-burbuja.webp` |
| Navidad – Abrazo con el abuelo | `fotos/n3-abrazo-burbuja.webp` |
| Navidad – Niña pensando | `fotos/g1-nina-feliz-burbuja.webp` |
| Navidad – Conversación (chat) | `creativos/whatsapp-01-tata-e-hija.jpg` (si queda vacía, el bloque no se muestra) |

Las versiones `-burbuja.webp` traen el marco redondeado y la burbuja de pensamiento que sobresale de la foto; por eso esos bloques no les agregan borde ni sombra. Las mismas fotos sin burbuja están en `fotos/` como `.jpg`.

### Plantilla de producto

Además de la plantilla de página, se incluye `templates/product.walkie-talkie.json`. Si se asigna al producto (Productos > el producto > Plantilla de tema), la sección toma el precio y el botón de compra de ese producto sin tener que elegirlo en el ajuste "Producto Shopify".

### Creativos para anuncios (`creativos/`)

Pensados para celular, listos para subir a Meta:

| Archivo | Formato | Uso |
|---|---|---|
| `historia-01-un-regalo-dos-sonrisas.jpg` | 9:16 | Historia / Reel: "uno para ella, uno para él" |
| `historia-02-tata-abrazo.jpg` | 9:16 | Historia: pensamiento del abuelo |
| `historia-03-nina-pensando.jpg` | 9:16 | Historia: pensamiento de la niña |
| `whatsapp-01-tata-e-hija.jpg` | 9:16 | Conversación ilustrativa abuelo–hija |
| `whatsapp-02-grupo-familia.jpg` | 9:16 | Conversación ilustrativa del grupo familiar (regala el hermano mayor) |
| `feed-01-se-ven-mientras-juegan.jpg` | 4:5 | Feed: explica el producto con etiquetas |

- Las conversaciones son ilustrativas: no son mensajes de clientes ni testimonios, y no deben presentarse como tales.
- Meta puede rechazar anuncios que imitan funciones de la interfaz (chats, botones, barras de historia). Si alguno es rechazado, usar las historias 02 y 03 o el feed 01, que no imitan un chat.
- No se revisó ninguna pieza de la cuenta Desechables Chiguayante para hacerlos.

Después de Navidad: desactivar el ajuste y eliminar los dos bloques de preguntas frecuentes navideñas ("¿Sirve como un solo regalo para dos niños?" puede quedarse; "¿Llega antes de Navidad?" se elimina). La página vuelve sola a la versión normal.

No prometer "llega antes de Navidad" en la página ni en los anuncios sin una fecha límite de pedido confirmada por el proveedor.

### Sobre las fotos de la carpeta `fotos/`

- Son imágenes referenciales generadas con IA a partir de las fotos reales del producto. No son fotos de clientes ni testimonios.
- `04-primer-plano-manos.jpg` (9:16) no se usa en la landing: está pensada para anuncios e historias de Meta.
- Los archivos `-base.jpg` son las versiones sin texto de la infografía, los acercamientos y la comparación, por si se quieren rotular de otra forma.
- Regla usada en todas las escenas: el dispositivo tiene **solo cámara frontal**, por lo que quien lo usa siempre tiene la pantalla hacia su propia cara. Si se generan fotos nuevas, mantener esa regla.
| Barra fija de compra | Activada por defecto; aparece al pasar el hero |
| Tabla comparativa | Activada por defecto |

4. Las funciones y las preguntas frecuentes son bloques: se pueden agregar, editar, reordenar o eliminar. Mantén en "Función" solo lo que el proveedor haya confirmado.

## 7. Cómo funcionan los botones de compra

- Con un producto conectado, cada botón agrega **1 unidad** de la primera variante disponible al carrito (`/cart/add.js`) y redirige a `/checkout`.
- Sin producto conectado, los botones son enlaces a la "URL del botón de compra". Úsalo solo como respaldo.
- El precio mostrado sale del producto, así que cambiarlo en Shopify lo actualiza en toda la landing.

## 8. Ocultar encabezado y pie del tema (opcional, recomendado para tráfico de Meta)

Para que la landing no tenga fugas de navegación, agrega en `layout/theme.liquid`, justo antes de `</head>`:

```liquid
{% if template.suffix == 'walkie-talkie' %}
  <style>
    .shopify-section-group-header-group,
    .shopify-section-group-footer-group,
    #shopify-section-header, #shopify-section-footer,
    #shopify-section-announcement-bar { display: none !important; }
  </style>
{% endif %}
```

Los selectores cubren Dawn y la mayoría de temas OS 2.0. Si tu tema usa otros, revisa con el inspector del navegador.

## 9. Políticas

La landing enlaza a `/policies/refund-policy`, `/policies/shipping-policy`, `/policies/privacy-policy` y `/policies/terms-of-service`. Complétalas en **Configuración > Políticas** antes de publicar; si están vacías, esos enlaces dan error 404.

### Medios de pago

La sección de confianza muestra las etiquetas **Mercado Pago, Visa, Débito y MACH**, hay una línea de pago bajo el botón de la oferta y una pregunta frecuente sobre cómo pagar. Los textos se editan en el editor visual, grupo **Medios de pago** (dejar la lista vacía oculta las etiquetas).

Las etiquetas son solo informativas: para que el cliente pueda pagar así, Mercado Pago debe estar activado en **Configuración > Pagos** de la tienda. Si más adelante se suma o se quita un medio, hay que actualizar la lista y la pregunta frecuente para que la página diga lo mismo que el checkout.

## 10. Publicar

1. Revisar con `docs/qa-checklist.md`.
2. **Temas > ⋯ > Publicar** en el tema duplicado.
3. Usar la URL de la página como destino de los anuncios de Meta.

## Pendientes antes de publicar

- **Precio.** El brief menciona dos valores: $34.990 (información del negocio y sección de oferta) y $36.990 CLP (hero, cierre y objetivo final). La vista previa usa $36.990. En Shopify el precio sale del producto, así que basta con fijarlo ahí. No mostrar uno tachado junto al otro: no hay un precio anterior real.
- **Datos ya incorporados (según la ficha del proveedor):** video en vivo, pantalla HD, cambiador de voz con 4 modos, filtros de video, emparejamiento privado, alcance de hasta 100 m, hasta 7 días en espera, 63 g por unidad.
- **Datos aún sin confirmar:** edad recomendada, resistencia al agua, duración de la batería en uso continuo y resolución de la cámara. La landing no afirma ninguno.
- **"Cámara HD":** el nombre del producto dice HD, pero la resolución no está confirmada. La landing dice solo "cámara integrada"; confirmar antes de usar "HD" en el título del producto o en anuncios.
- **Adaptador de pared:** la landing indica que no está incluido porque las fotos del pack solo muestran los cables. Confirmar.
- **Reseñas:** no hay sección de reseñas activa. Agregarla solo con reseñas reales de compradores.
- **Imágenes de las secciones 3 y 4** y **video demostrativo.**
