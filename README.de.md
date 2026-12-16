<p>
<a href="https://cryptanio.com/de/">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo-reversed.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/logo-primary.svg">
    <img src="assets/logo-primary.svg" width="248" alt="Cryptanio">
  </picture>
</a>
</p>

[English](README.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português](README.pt.md) · **Deutsch** · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md) · [日本語](README.ja.md)

# Über Cryptanio

**Mit [Cryptanio](https://cryptanio.com/de/) empfangen Unternehmen, Entwickler und Privatpersonen Kryptozahlungen direkt in ihren eigenen Wallets.** Sie können Rechnungen erstellen, Abonnements verwalten und Transaktionen in den [unterstützten Netzwerken](https://cryptanio.com/de/networks/) verfolgen. Sie behalten die Kontrolle über Ihr Guthaben. Cryptanio hat keinen Zugriff darauf.

## Was Sie mit Cryptanio tun können

- [Zahlungen annehmen](https://cryptanio.com/de/services/payments/). Stellen Sie für eine Bestellung eine Rechnung aus. Legen Sie Währung und Netzwerk selbst fest oder lassen Sie den Käufer die Zahlungsart wählen.
- [Adressen überwachen](https://cryptanio.com/de/services/monitoring/). Lassen Sie sich per E-Mail, Telegram, Slack oder Discord über ein- und ausgehende Überweisungen informieren.
- [Abonnements verwalten](https://cryptanio.com/de/services/subscriptions/). Behalten Sie Verlängerungen im Blick und versenden Sie Erinnerungen. Abonnenten bestätigen jede Zahlung in ihrer eigenen Wallet.
- [Spenden sammeln](https://cryptanio.com/de/services/donations/). Teilen Sie einen Link oder QR-Code. Sie können den Betrag vorgeben oder die Spender selbst entscheiden lassen.

## So läuft eine Zahlung ab

Angenommen, Sie verkaufen eine Softwarelizenz. Ihr Shop erstellt eine Rechnung und schickt dem Käufer einen Zahlungslink. Der Käufer überweist den Betrag direkt an Ihre Wallet. Cryptanio ordnet die Überweisung der Rechnung zu, prüft Betrag und Zahlungsfrist und sendet einen signierten Webhook an Ihren Server.

Ihr Server prüft die Signatur und den Rechnungsstatus, bevor er die Lizenz ausstellt. Bei verspäteten Zahlungen oder zu niedrigen Beträgen können Sie die Bestellung gesondert prüfen.

## Für Entwickler

Über die [REST-API](https://cryptanio.com/de/docs.html) kann Ihr Server Rechnungen erstellen, Adressen überwachen und Ereignisse empfangen. In der [Sandbox](https://cryptanio.com/de/docs.html#sandbox) simulieren Sie Zahlungen ohne echte Überweisung. Die [MCP-Anleitung](https://cryptanio.com/de/mcp/) erklärt, wie Sie einen KI-Assistenten mit Cryptanio verbinden.

### API-Clients

Im Repository [Cryptanio API Clients](https://github.com/cryptanio/api-clients/blob/main/README.de.md) finden Sie neun SDKs, Beispiele und Tests. Wählen Sie eine Sprache für Ihre erste Anfrage ohne API-Schlüssel.

[Python](https://github.com/cryptanio/api-clients/blob/main/clients/python/README.de.md) · [Node.js](https://github.com/cryptanio/api-clients/blob/main/clients/node/README.de.md) · [TypeScript](https://github.com/cryptanio/api-clients/blob/main/clients/typescript/README.de.md) · [PHP](https://github.com/cryptanio/api-clients/blob/main/clients/php/README.de.md) · [Go](https://github.com/cryptanio/api-clients/blob/main/clients/go/README.de.md) · [Rust](https://github.com/cryptanio/api-clients/blob/main/clients/rust/README.de.md) · [Java](https://github.com/cryptanio/api-clients/blob/main/clients/java/README.de.md) · [C#](https://github.com/cryptanio/api-clients/blob/main/clients/csharp/README.de.md) · [Bash](https://github.com/cryptanio/api-clients/blob/main/clients/bash/README.de.md)

[Schnellstart](https://github.com/cryptanio/api-clients/blob/main/docs/de/quick-start.md) · [Beispiele](https://github.com/cryptanio/api-clients/blob/main/examples/README.de.md) · [Webhooks](https://github.com/cryptanio/api-clients/blob/main/docs/de/webhooks.md) · [OpenAPI](https://github.com/cryptanio/api-clients/blob/main/openapi/openapi.json)

### Integrationsanleitungen

Jede Anleitung enthält ein Beispiel, das ohne Zugangsdaten läuft, und lokal wiederholbare Tests.

- [ETH-Zahlungen mit Python und Flask annehmen](https://github.com/cryptanio/api-clients/blob/main/guides/python-crypto-payments/README.de.md)
- [Eine Rechnung mit einem Telegram-Bot testen](https://github.com/cryptanio/api-clients/blob/main/guides/telegram-payment-bot/README.de.md)
- [Eine Bestellung per signiertem Webhook nur einmal bestätigen](https://github.com/cryptanio/api-clients/blob/main/guides/webhook-order-confirmation/README.de.md)

**[Alle 10 Anleitungen](https://github.com/cryptanio/api-clients/blob/main/guides/README.de.md)**

---

[Website](https://cryptanio.com/de/) · [Wiki](https://cryptanio.com/de/wiki/) · [Häufige Fragen](https://cryptanio.com/de/faq/) · [Neuigkeiten](https://cryptanio.com/de/news/) · [Änderungsprotokoll (EN)](https://cryptanio.com/changelog/) · [Kontakt](https://cryptanio.com/de/contact/)

© 2026 Cryptanio. Die [MIT-Lizenz](LICENSE) gilt für die Texte dieses Profils. Der Name und die Logos von Cryptanio sind ausgenommen.
