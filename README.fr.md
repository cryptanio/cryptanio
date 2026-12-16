<p>
<a href="https://cryptanio.com/fr/">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo-reversed.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/logo-primary.svg">
    <img src="assets/logo-primary.svg" width="248" alt="Cryptanio">
  </picture>
</a>
</p>

[English](README.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · **Français** · [Русский](README.ru.md) · [한국어](README.ko.md) · [日本語](README.ja.md)

# À propos de Cryptanio

**[Cryptanio](https://cryptanio.com/fr/) permet aux entreprises, aux développeurs et aux particuliers de recevoir des paiements en cryptomonnaies directement dans leurs propres portefeuilles.** Vous pouvez émettre des factures, gérer des abonnements et suivre les transactions sur les [réseaux pris en charge](https://cryptanio.com/fr/networks/). Vous gardez le contrôle de vos fonds. Cryptanio n’y a pas accès.

## Que faire avec Cryptanio ?

- [Accepter des paiements](https://cryptanio.com/fr/services/payments/). Émettez une facture pour chaque commande. Définissez vous-même l’actif et le réseau ou laissez l’acheteur choisir son mode de paiement.
- [Surveiller des adresses](https://cryptanio.com/fr/services/monitoring/). Recevez des alertes pour les transferts entrants et sortants par e-mail, Telegram, Slack ou Discord.
- [Gérer des abonnements](https://cryptanio.com/fr/services/subscriptions/). Suivez les renouvellements et envoyez des rappels. Chaque abonné autorise ses paiements dans son propre portefeuille.
- [Collecter des dons](https://cryptanio.com/fr/services/donations/). Partagez un lien ou un QR code. Vous pouvez fixer le montant ou laisser chaque personne choisir sa contribution.

## Comment se déroule un paiement ?

Imaginons que vous vendiez une licence de logiciel. Votre boutique crée une facture et envoie un lien de paiement à l’acheteur. Celui-ci transfère les fonds directement vers votre portefeuille. Cryptanio associe le transfert à la facture, vérifie le montant et le délai de paiement, puis envoie un webhook signé à votre serveur.

Votre serveur vérifie la signature et consulte l’état de la facture avant de délivrer la licence. En cas de retard ou de paiement partiel, vous pouvez examiner la commande séparément.

## Pour les développeurs

L’[API REST](https://cryptanio.com/fr/docs.html) permet à votre serveur de créer des factures, de surveiller des adresses et de recevoir des événements. Le [Sandbox](https://cryptanio.com/fr/docs.html#sandbox) vous permet de simuler un paiement sans transférer de fonds. Le [guide MCP](https://cryptanio.com/fr/mcp/) explique comment connecter un assistant IA à Cryptanio.

### Clients de l’API

Le dépôt [Cryptanio API Clients](https://github.com/cryptanio/api-clients/blob/main/README.fr.md) regroupe neuf SDK, des exemples et des tests. Choisissez un langage et envoyez votre première requête sans clé API.

[Python](https://github.com/cryptanio/api-clients/blob/main/clients/python/README.fr.md) · [Node.js](https://github.com/cryptanio/api-clients/blob/main/clients/node/README.fr.md) · [TypeScript](https://github.com/cryptanio/api-clients/blob/main/clients/typescript/README.fr.md) · [PHP](https://github.com/cryptanio/api-clients/blob/main/clients/php/README.fr.md) · [Go](https://github.com/cryptanio/api-clients/blob/main/clients/go/README.fr.md) · [Rust](https://github.com/cryptanio/api-clients/blob/main/clients/rust/README.fr.md) · [Java](https://github.com/cryptanio/api-clients/blob/main/clients/java/README.fr.md) · [C#](https://github.com/cryptanio/api-clients/blob/main/clients/csharp/README.fr.md) · [Bash](https://github.com/cryptanio/api-clients/blob/main/clients/bash/README.fr.md)

[Démarrage rapide](https://github.com/cryptanio/api-clients/blob/main/docs/fr/quick-start.md) · [Exemples](https://github.com/cryptanio/api-clients/blob/main/examples/README.fr.md) · [Webhooks](https://github.com/cryptanio/api-clients/blob/main/docs/fr/webhooks.md) · [OpenAPI](https://github.com/cryptanio/api-clients/blob/main/openapi/openapi.json)

### Guides d’intégration

Chaque guide propose un exemple utilisable sans identifiants et des tests à relancer en local.

- [Accepter un paiement en ETH avec Python et Flask](https://github.com/cryptanio/api-clients/blob/main/guides/python-crypto-payments/README.fr.md)
- [Tester le paiement d’une facture avec un bot Telegram](https://github.com/cryptanio/api-clients/blob/main/guides/telegram-payment-bot/README.fr.md)
- [Confirmer une commande une seule fois avec un webhook signé](https://github.com/cryptanio/api-clients/blob/main/guides/webhook-order-confirmation/README.fr.md)

**[Voir les 10 guides](https://github.com/cryptanio/api-clients/blob/main/guides/README.fr.md)**

---

[Site web](https://cryptanio.com/fr/) · [Wiki](https://cryptanio.com/fr/wiki/) · [Questions fréquentes](https://cryptanio.com/fr/faq/) · [Actualités](https://cryptanio.com/fr/news/) · [Journal des modifications (EN)](https://cryptanio.com/changelog/) · [Contact](https://cryptanio.com/fr/contact/)

© 2026 Cryptanio. La [licence MIT](LICENSE) couvre les textes de ce profil. Elle exclut le nom et les logos de Cryptanio.
