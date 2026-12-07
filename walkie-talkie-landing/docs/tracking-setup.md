# Configuración de tracking (Meta Pixel + API de Conversiones)

**Cuenta de Meta:** usar únicamente la cuenta publicitaria y el píxel de **Oklollevo**. Verificar el nombre de la cuenta antes de copiar cualquier ID.

## Eventos del embudo

| Evento | Dónde ocurre | Quién lo envía |
|---|---|---|
| `PageView` | Carga de la landing | Integración de Shopify |
| `ViewContent` | Carga de la landing | Integración de Shopify (página de producto) / snippet opcional abajo |
| `AddToCart` | Clic en cualquier botón de compra | La sección `wt-landing.liquid` |
| `InitiateCheckout` | Llegada a `/checkout` | Integración de Shopify |
| `AddPaymentInfo` | Paso de pago | Integración de Shopify |
| `Purchase` | Página de gracias | Integración de Shopify (navegador + servidor) |

## 1. Instalar el píxel con la integración oficial (recomendado)

Es el único método que cubre el checkout y la API de Conversiones sin código.

1. Admin de Shopify > **Canales de venta > Facebook e Instagram** (instalar la app "Facebook & Instagram" de Meta si no está).
2. Conectar la cuenta de Facebook, el Business Manager, la página y la cuenta publicitaria de **Oklollevo**.
3. En **Configuración > Uso compartido de datos**: activar y elegir nivel **Máximo**. Este nivel envía eventos por navegador y por servidor (API de Conversiones) con deduplicación automática.
4. Seleccionar el píxel de Oklollevo y guardar.

Con esto no hace falta pegar el código base del píxel en el tema. **No lo pegues dos veces**: duplicaría todos los eventos.

## 2. AddToCart de la landing

La sección ya dispara `fbq('track','AddToCart', …)` en cada botón de compra, siempre que `fbq` exista en la página (lo carga la integración del paso 1).

El valor, la moneda, el nombre y el ID del producto se leen del producto conectado en la sección, así que no hay números fijos que mantener: si cambias el precio en Shopify, el evento envía el nuevo valor.

Si falla el agregado al carrito (por ejemplo, producto agotado), el botón lleva a la página del producto en vez de quedarse sin respuesta.

## 3. ViewContent en la landing (opcional)

La integración de Shopify envía `ViewContent` en páginas de producto, no en páginas (`/pages/...`). Para medirlo en la landing, agrega esto al final de `wt-landing.liquid`, antes de `{% schema %}`:

```liquid
{% if product_ref %}
<script>
  window.addEventListener('load', function () {
    if (typeof fbq === 'undefined') return;
    fbq('track', 'ViewContent', {
      content_name: {{ product_ref.title | json }},
      content_ids: [{{ product_ref.id | json }}],
      content_type: 'product_group',
      value: {{ product_ref.price | divided_by: 100.0 }},
      currency: {{ cart.currency.iso_code | json }}
    });
  });
</script>
{% endif %}
```

## 4. Vista previa independiente (`index.html`)

Solo aplica si se usa el HTML fuera de Shopify. Tiene dos valores por reemplazar:

- `'TU_PIXEL_ID'` → ID del píxel de Oklollevo.
- `var VARIANT_ID = null;` → ID numérico de la variante.

Mientras `TU_PIXEL_ID` no se reemplace, el píxel no se carga.

## 5. Verificar

1. Instalar la extensión **Meta Pixel Helper** en Chrome.
2. Abrir la landing: deben aparecer `PageView` (y `ViewContent` si agregaste el paso 3), una sola vez cada uno.
3. Clic en un botón de compra: `AddToCart`.
4. En el checkout: `InitiateCheckout`.
5. Hacer un pedido de prueba (Configuración > Pagos > modo de prueba): `Purchase` con valor y moneda `CLP`.
6. En **Administrador de eventos > Probar eventos** confirmar que `Purchase` llega por **Navegador** y por **Servidor** y que aparece como deduplicado.

## 6. Configuración en Meta

- **Dominio:** verificar el dominio de la tienda en Configuración del negocio > Seguridad de la marca > Dominios.
- **Medición de eventos agregados:** priorizar `Purchase` primero, luego `InitiateCheckout`, `AddToCart`, `ViewContent`.
- **Campaña:** objetivo Ventas, evento de conversión `Purchase`, destino la URL de la landing.
- **UTM sugeridos** en los anuncios:

```
utm_source=meta&utm_medium=paid&utm_campaign={{campaign.name}}&utm_content={{ad.name}}
```

## Consentimiento

Shopify aplica la configuración de **Configuración > Privacidad del cliente** al píxel de la integración. Revísala según la normativa chilena de protección de datos antes de lanzar.
