# Checklist de pruebas antes de publicar

## Veracidad del contenido

- [ ] El precio mostrado coincide con el precio del producto en Shopify.
- [ ] No hay precio tachado, descuento ni "oferta por tiempo limitado" sin respaldo real.
- [ ] No hay contadores de stock, urgencia falsa ni temporizadores.
- [ ] No hay reseñas, calificaciones ni cifras de ventas inventadas.
- [ ] Todas las características mencionadas coinciden con la ficha del proveedor (video en vivo, pantalla HD, cambiador de voz, filtros, emparejamiento privado, hasta 100 m, hasta 7 días en espera, 63 g, USB-C, medidas 5,5 × 2,3 × 12,5 cm).
- [ ] No se afirma edad recomendada, resistencia al agua, batería en uso continuo ni resolución de cámara sin confirmación.
- [ ] La lista "qué incluye" coincide con lo que llega en la caja.
- [ ] El plazo de entrega dice "estimado" y "en Santiago"; no se menciona stock ni envío "desde Chile".
- [ ] Las imágenes generadas con IA no muestran funciones que el producto no tiene.

## Compra

- [ ] El producto está conectado en los ajustes de la sección.
- [ ] Cada botón de compra (hero, oferta, cierre) agrega 1 unidad y lleva al checkout.
- [ ] El checkout muestra el producto, la cantidad y el precio correctos.
- [ ] El costo de envío en el checkout coincide con lo que promete la landing.
- [ ] Pedido de prueba completo, con correo de confirmación recibido.
- [ ] Con el producto agotado o en borrador, el botón no deja un error silencioso.

## Móvil (prioridad: tráfico de Meta)

- [ ] iPhone (Safari) y Android (Chrome), en dispositivo real.
- [ ] Navegador interno de Instagram y de Facebook.
- [ ] Sin scroll horizontal en ninguna sección.
- [ ] Titular, precio y botón del hero visibles sin hacer scroll.
- [ ] Botones con al menos 44 px de alto y fáciles de tocar con el pulgar.
- [ ] Texto legible sin zoom.
- [ ] El video no se reproduce con sonido automáticamente.

## Escritorio

- [ ] Chrome, Safari, Firefox y Edge.
- [ ] Anchos de 1280 px y 1920 px sin elementos estirados ni cortados.

## Rendimiento

- [ ] PageSpeed Insights móvil: LCP bajo 2,5 s, CLS bajo 0,1.
- [ ] Imágenes subidas en un tamaño razonable (menos de 300 KB cada una idealmente).
- [ ] Solo la imagen del hero carga de inmediato; el resto usa carga diferida.

## Tracking

- [ ] `PageView` se dispara una sola vez (Meta Pixel Helper).
- [ ] `AddToCart` al hacer clic en comprar.
- [ ] `InitiateCheckout` al entrar al checkout.
- [ ] `Purchase` con valor y moneda CLP, por navegador y por servidor.
- [ ] El píxel pertenece a la cuenta **Oklollevo**.
- [ ] No hay código del píxel pegado dos veces.

## Enlaces y legal

- [ ] Los cuatro enlaces de políticas abren páginas con contenido.
- [ ] Hay un medio de contacto visible (correo o WhatsApp) en la tienda.
- [ ] Datos de la empresa completos en el pie o en las políticas.

## Accesibilidad

- [ ] Todas las imágenes tienen texto alternativo.
- [ ] Las preguntas frecuentes se abren con teclado (Tab + Enter).
- [ ] Contraste suficiente en textos secundarios.
- [ ] Con "reducir movimiento" activado en el sistema, la página sigue siendo usable.

## SEO y compartir

- [ ] Título y descripción SEO de la página completos.
- [ ] Imagen para compartir en redes definida.
- [ ] La URL es corta y legible.
