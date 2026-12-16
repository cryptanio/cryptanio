<p>
<a href="https://cryptanio.com/pt/">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo-reversed.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/logo-primary.svg">
    <img src="assets/logo-primary.svg" width="248" alt="Cryptanio">
  </picture>
</a>
</p>

[English](README.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · **Português** · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md) · [日本語](README.ja.md)

# Sobre a Cryptanio

**A [Cryptanio](https://cryptanio.com/pt/) permite a empresas, programadores e particulares receber pagamentos em criptomoedas diretamente nas suas carteiras.** Pode emitir faturas, gerir subscrições e acompanhar transações nas [redes suportadas](https://cryptanio.com/pt/networks/). Os fundos permanecem sob o seu controlo. A Cryptanio não tem acesso a eles.

## O que pode fazer com a Cryptanio

- [Receber pagamentos](https://cryptanio.com/pt/services/payments/). Emita uma fatura para cada encomenda. Defina o ativo e a rede ou deixe o cliente escolher como pagar.
- [Monitorizar endereços](https://cryptanio.com/pt/services/monitoring/). Receba alertas sobre transferências recebidas e enviadas por email, Telegram, Slack ou Discord.
- [Gerir subscrições](https://cryptanio.com/pt/services/subscriptions/). Acompanhe as renovações e envie lembretes. Cada subscritor autoriza os pagamentos na sua própria carteira.
- [Receber donativos](https://cryptanio.com/pt/services/donations/). Partilhe um link ou um código QR. Pode fixar o montante ou deixar cada pessoa decidir quanto quer dar.

## Como funciona um pagamento

Imagine que vende uma licença de software. A sua loja cria uma fatura e envia ao cliente um link de pagamento. O cliente transfere os fundos diretamente para a sua carteira. A Cryptanio associa a transferência à fatura, verifica o montante e o prazo de pagamento e envia um webhook assinado para o seu servidor.

Antes de emitir a licença, o servidor verifica a assinatura e consulta o estado da fatura. Se o pagamento chegar fora do prazo ou o montante for insuficiente, pode analisar a encomenda em separado.

## Para programadores

Com a [API REST](https://cryptanio.com/pt/docs.html), o seu servidor pode criar faturas, monitorizar endereços e receber eventos. No [Sandbox](https://cryptanio.com/pt/docs.html#sandbox), pode simular um pagamento sem transferir fundos. O [guia de MCP](https://cryptanio.com/pt/mcp/) explica como ligar um assistente de IA à Cryptanio.

### Clientes da API

O repositório [Cryptanio API Clients](https://github.com/cryptanio/api-clients/blob/main/README.pt.md) inclui nove SDKs, exemplos e testes. Escolha uma linguagem e faça o primeiro pedido sem chave de API.

[Python](https://github.com/cryptanio/api-clients/blob/main/clients/python/README.pt.md) · [Node.js](https://github.com/cryptanio/api-clients/blob/main/clients/node/README.pt.md) · [TypeScript](https://github.com/cryptanio/api-clients/blob/main/clients/typescript/README.pt.md) · [PHP](https://github.com/cryptanio/api-clients/blob/main/clients/php/README.pt.md) · [Go](https://github.com/cryptanio/api-clients/blob/main/clients/go/README.pt.md) · [Rust](https://github.com/cryptanio/api-clients/blob/main/clients/rust/README.pt.md) · [Java](https://github.com/cryptanio/api-clients/blob/main/clients/java/README.pt.md) · [C#](https://github.com/cryptanio/api-clients/blob/main/clients/csharp/README.pt.md) · [Bash](https://github.com/cryptanio/api-clients/blob/main/clients/bash/README.pt.md)

[Início rápido](https://github.com/cryptanio/api-clients/blob/main/docs/pt/quick-start.md) · [Exemplos](https://github.com/cryptanio/api-clients/blob/main/examples/README.pt.md) · [Webhooks](https://github.com/cryptanio/api-clients/blob/main/docs/pt/webhooks.md) · [OpenAPI](https://github.com/cryptanio/api-clients/blob/main/openapi/openapi.json)

### Guias de integração

Cada guia traz um exemplo que funciona sem credenciais e testes que você pode repetir no seu computador.

- [Como receber pagamentos em ETH com Python e Flask](https://github.com/cryptanio/api-clients/blob/main/guides/python-crypto-payments/README.pt.md)
- [Testar o pagamento de uma fatura com um bot do Telegram](https://github.com/cryptanio/api-clients/blob/main/guides/telegram-payment-bot/README.pt.md)
- [Confirmar uma encomenda uma única vez com um webhook assinado](https://github.com/cryptanio/api-clients/blob/main/guides/webhook-order-confirmation/README.pt.md)

**[Ver os 10 guias](https://github.com/cryptanio/api-clients/blob/main/guides/README.pt.md)**

---

[Site](https://cryptanio.com/pt/) · [Wiki](https://cryptanio.com/pt/wiki/) · [Perguntas frequentes](https://cryptanio.com/pt/faq/) · [Notícias](https://cryptanio.com/pt/news/) · [Registo de alterações (EN)](https://cryptanio.com/changelog/) · [Contactos](https://cryptanio.com/pt/contact/)

© 2026 Cryptanio. A [licença MIT](LICENSE) abrange os textos deste perfil. O nome e os logótipos da Cryptanio estão excluídos.
