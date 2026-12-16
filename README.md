<p>
<a href="https://cryptanio.com/">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo-reversed.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/logo-primary.svg">
    <img src="assets/logo-primary.svg" width="248" alt="Cryptanio">
  </picture>
</a>
</p>

**English** · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md) · [日本語](README.ja.md)

# About Cryptanio

**[Cryptanio](https://cryptanio.com/) helps businesses, developers and individuals accept crypto payments directly into their own wallets.** You can issue invoices, manage subscriptions and track transactions across [supported networks](https://cryptanio.com/networks/). Your funds stay under your control. Cryptanio has no access to them.

## What you can do with Cryptanio

- [Accept payments](https://cryptanio.com/services/payments/). Issue an invoice for an order and let the buyer choose how to pay, or specify the asset and network yourself.
- [Monitor addresses](https://cryptanio.com/services/monitoring/). Get alerts about incoming and outgoing transfers by email, Telegram, Slack or Discord.
- [Manage subscriptions](https://cryptanio.com/services/subscriptions/). Track renewals and send reminders. Subscribers approve each payment in their own wallets.
- [Collect donations](https://cryptanio.com/services/donations/). Share a link or QR code for a fixed payment or let supporters choose an amount.

## How a payment works

Suppose you sell a software license. Your store creates an invoice and sends the buyer a payment link. The buyer sends funds directly to your wallet. Cryptanio matches the transfer to the invoice, checks the amount and deadline, and sends your server a signed webhook.

Your server verifies the signature and checks the invoice status before issuing the license. If a payment arrives late or falls short, you can review the order separately.

## For developers

The [REST API](https://cryptanio.com/docs.html) lets your server create invoices, monitor addresses and receive events. Use the [Sandbox](https://cryptanio.com/docs.html#sandbox) to simulate a payment without moving funds. The [MCP guide](https://cryptanio.com/mcp/) explains how to connect an AI assistant to Cryptanio.

### API clients

[Cryptanio API Clients](https://github.com/cryptanio/api-clients/blob/main/README.md) includes nine SDKs, examples and tests. Choose a language to run your first request without an API key.

[Python](https://github.com/cryptanio/api-clients/blob/main/clients/python/README.md) · [Node.js](https://github.com/cryptanio/api-clients/blob/main/clients/node/README.md) · [TypeScript](https://github.com/cryptanio/api-clients/blob/main/clients/typescript/README.md) · [PHP](https://github.com/cryptanio/api-clients/blob/main/clients/php/README.md) · [Go](https://github.com/cryptanio/api-clients/blob/main/clients/go/README.md) · [Rust](https://github.com/cryptanio/api-clients/blob/main/clients/rust/README.md) · [Java](https://github.com/cryptanio/api-clients/blob/main/clients/java/README.md) · [C#](https://github.com/cryptanio/api-clients/blob/main/clients/csharp/README.md) · [Bash](https://github.com/cryptanio/api-clients/blob/main/clients/bash/README.md)

[Quick start](https://github.com/cryptanio/api-clients/blob/main/docs/quick-start.md) · [Examples](https://github.com/cryptanio/api-clients/blob/main/examples/README.md) · [Webhooks](https://github.com/cryptanio/api-clients/blob/main/docs/webhooks.md) · [OpenAPI](https://github.com/cryptanio/api-clients/blob/main/openapi/openapi.json)

### Integration guides

Each guide includes an example you can run without credentials and tests you can repeat locally.

- [Accept an ETH payment with Python and Flask](https://github.com/cryptanio/api-clients/blob/main/guides/python-crypto-payments/README.md)
- [Test a Telegram payment bot with a Cryptanio invoice](https://github.com/cryptanio/api-clients/blob/main/guides/telegram-payment-bot/README.md)
- [Confirm an order once with a signed webhook](https://github.com/cryptanio/api-clients/blob/main/guides/webhook-order-confirmation/README.md)

**[All 10 guides](https://github.com/cryptanio/api-clients/blob/main/guides/README.md)**

---

[Website](https://cryptanio.com/) · [Wiki](https://cryptanio.com/wiki/) · [FAQ](https://cryptanio.com/faq/) · [News](https://cryptanio.com/news/) · [Changelog](https://cryptanio.com/changelog/) · [Contact](https://cryptanio.com/contact/)

© 2026 Cryptanio. The [MIT License](LICENSE) covers the text of this profile. It excludes the Cryptanio name and logos.
