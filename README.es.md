<p>
<a href="https://cryptanio.com/es/">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo-reversed.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/logo-primary.svg">
    <img src="assets/logo-primary.svg" width="248" alt="Cryptanio">
  </picture>
</a>
</p>

[English](README.md) · [简体中文](README.zh-CN.md) · **Español** · [Português](README.pt.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md) · [日本語](README.ja.md)

# Acerca de Cryptanio

**[Cryptanio](https://cryptanio.com/es/) permite a empresas, desarrolladores y particulares recibir pagos en criptomonedas directamente en sus propias carteras.** Puedes emitir facturas, gestionar suscripciones y seguir las transacciones en las [redes compatibles](https://cryptanio.com/es/networks/). Conservas el control de tus fondos en todo momento. Cryptanio no tiene acceso a ellos.

## Qué puedes hacer con Cryptanio

- [Aceptar pagos](https://cryptanio.com/es/services/payments/). Emite una factura por cada pedido. Puedes indicar el activo y la red o dejar que el comprador elija cómo pagar.
- [Supervisar direcciones](https://cryptanio.com/es/services/monitoring/). Recibe avisos de las transferencias entrantes y salientes por correo electrónico, Telegram, Slack o Discord.
- [Gestionar suscripciones](https://cryptanio.com/es/services/subscriptions/). Lleva el control de las renovaciones y envía recordatorios. Cada suscriptor autoriza los pagos en su cartera.
- [Recibir donaciones](https://cryptanio.com/es/services/donations/). Comparte un enlace o un código QR con un importe fijo o deja que cada persona decida cuánto aportar.

## Cómo funciona un pago

Imagina que vendes una licencia de software. Tu tienda genera una factura y envía al comprador un enlace de pago. El comprador transfiere los fondos directamente a tu cartera. Cryptanio asocia la transferencia a la factura, comprueba el importe y el plazo de pago y envía un webhook firmado a tu servidor.

Antes de entregar la licencia, tu servidor verifica la firma y consulta el estado de la factura. Si el pago llega tarde o el importe es insuficiente, puedes revisar el pedido por separado.

## Para desarrolladores

Con la [API REST](https://cryptanio.com/es/docs.html) tu servidor puede crear facturas, supervisar direcciones y recibir eventos. En [Sandbox](https://cryptanio.com/es/docs.html#sandbox) puedes simular un pago sin transferir fondos. La [guía de MCP](https://cryptanio.com/es/mcp/) explica cómo conectar un asistente de IA a Cryptanio.

### Clientes de la API

En [Cryptanio API Clients](https://github.com/cryptanio/api-clients/blob/main/README.es.md) encontrarás nueve SDK, ejemplos y pruebas. Elige un lenguaje y haz tu primera solicitud sin clave de API.

[Python](https://github.com/cryptanio/api-clients/blob/main/clients/python/README.es.md) · [Node.js](https://github.com/cryptanio/api-clients/blob/main/clients/node/README.es.md) · [TypeScript](https://github.com/cryptanio/api-clients/blob/main/clients/typescript/README.es.md) · [PHP](https://github.com/cryptanio/api-clients/blob/main/clients/php/README.es.md) · [Go](https://github.com/cryptanio/api-clients/blob/main/clients/go/README.es.md) · [Rust](https://github.com/cryptanio/api-clients/blob/main/clients/rust/README.es.md) · [Java](https://github.com/cryptanio/api-clients/blob/main/clients/java/README.es.md) · [C#](https://github.com/cryptanio/api-clients/blob/main/clients/csharp/README.es.md) · [Bash](https://github.com/cryptanio/api-clients/blob/main/clients/bash/README.es.md)

[Inicio rápido](https://github.com/cryptanio/api-clients/blob/main/docs/es/quick-start.md) · [Ejemplos](https://github.com/cryptanio/api-clients/blob/main/examples/README.es.md) · [Webhooks](https://github.com/cryptanio/api-clients/blob/main/docs/es/webhooks.md) · [OpenAPI](https://github.com/cryptanio/api-clients/blob/main/openapi/openapi.json)

### Guías de integración

Cada guía incluye un ejemplo que funciona sin credenciales y pruebas que puedes repetir en tu equipo.

- [Cómo aceptar pagos en ETH con Python y Flask](https://github.com/cryptanio/api-clients/blob/main/guides/python-crypto-payments/README.es.md)
- [Cómo probar un pago con factura desde un bot de Telegram](https://github.com/cryptanio/api-clients/blob/main/guides/telegram-payment-bot/README.es.md)
- [Cómo confirmar un pedido una sola vez con un webhook firmado](https://github.com/cryptanio/api-clients/blob/main/guides/webhook-order-confirmation/README.es.md)

**[Ver las 10 guías](https://github.com/cryptanio/api-clients/blob/main/guides/README.es.md)**

---

[Sitio web](https://cryptanio.com/es/) · [Wiki](https://cryptanio.com/es/wiki/) · [Preguntas frecuentes](https://cryptanio.com/es/faq/) · [Noticias](https://cryptanio.com/es/news/) · [Registro de cambios (EN)](https://cryptanio.com/changelog/) · [Contacto](https://cryptanio.com/es/contact/)

© 2026 Cryptanio. La [licencia MIT](LICENSE) se aplica a los textos de este perfil. Quedan excluidos el nombre y los logotipos de Cryptanio.
