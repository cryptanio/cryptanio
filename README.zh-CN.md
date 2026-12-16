<p>
<a href="https://cryptanio.com/zh/">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo-reversed.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/logo-primary.svg">
    <img src="assets/logo-primary.svg" width="248" alt="Cryptanio">
  </picture>
</a>
</p>

[English](README.md) · **简体中文** · [Español](README.es.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md) · [日本語](README.ja.md)

# 关于 Cryptanio

**通过 [Cryptanio](https://cryptanio.com/zh/)，企业、开发者和个人都可以用自己的钱包直接收取加密货币。** 你可以开具账单、管理订阅，并跟踪[支持的网络](https://cryptanio.com/zh/networks/)上的交易。资金始终由你掌控，Cryptanio 无法动用你的资金。

## Cryptanio 能做什么

- [收取付款](https://cryptanio.com/zh/services/payments/)。为订单创建账单。你可以指定币种和网络，也可以让买家选择支付方式。
- [监控地址](https://cryptanio.com/zh/services/monitoring/)。通过电子邮件、Telegram、Slack 或 Discord 接收转入和转出通知。
- [管理订阅](https://cryptanio.com/zh/services/subscriptions/)。跟踪续订情况并发送提醒。订阅者在自己的钱包中确认每笔付款。
- [接收捐赠](https://cryptanio.com/zh/services/donations/)。分享链接或二维码。你可以设定固定金额，也可以让支持者自行决定捐赠金额。

## 一笔付款是如何完成的

假设你在销售软件许可证。网店创建账单后，会给买家发送支付链接。买家将资金直接转到你的钱包。Cryptanio 将转账与账单匹配，核对金额和付款期限，然后向你的服务器发送带签名的 Webhook 通知。

服务器验证签名并检查账单状态，确认付款后再发放许可证。如果付款逾期或金额不足，你可以单独审核这笔订单。

## 开发者资源

通过 [REST API](https://cryptanio.com/zh/docs.html)，你的服务器可以创建账单、监控地址和接收事件。使用[沙盒（Sandbox）](https://cryptanio.com/zh/docs.html#sandbox)即可模拟付款，无需实际转账。[MCP 指南](https://cryptanio.com/zh/mcp/)介绍了如何将 AI 助手连接到 Cryptanio。

### API 客户端

[Cryptanio API Clients](https://github.com/cryptanio/api-clients/blob/main/README.zh-CN.md) 仓库提供九种语言的 SDK、示例和测试。选择一种语言即可发送首个请求，无需 API 密钥。

[Python](https://github.com/cryptanio/api-clients/blob/main/clients/python/README.zh-CN.md) · [Node.js](https://github.com/cryptanio/api-clients/blob/main/clients/node/README.zh-CN.md) · [TypeScript](https://github.com/cryptanio/api-clients/blob/main/clients/typescript/README.zh-CN.md) · [PHP](https://github.com/cryptanio/api-clients/blob/main/clients/php/README.zh-CN.md) · [Go](https://github.com/cryptanio/api-clients/blob/main/clients/go/README.zh-CN.md) · [Rust](https://github.com/cryptanio/api-clients/blob/main/clients/rust/README.zh-CN.md) · [Java](https://github.com/cryptanio/api-clients/blob/main/clients/java/README.zh-CN.md) · [C#](https://github.com/cryptanio/api-clients/blob/main/clients/csharp/README.zh-CN.md) · [Bash](https://github.com/cryptanio/api-clients/blob/main/clients/bash/README.zh-CN.md)

[快速入门](https://github.com/cryptanio/api-clients/blob/main/docs/zh-CN/quick-start.md) · [示例](https://github.com/cryptanio/api-clients/blob/main/examples/README.zh-CN.md) · [Webhook](https://github.com/cryptanio/api-clients/blob/main/docs/zh-CN/webhooks.md) · [OpenAPI](https://github.com/cryptanio/api-clients/blob/main/openapi/openapi.json)

### 集成指南

每篇指南都提供无需密钥即可运行的示例和可在本地重复执行的测试。

- [使用 Python 和 Flask 接受 ETH 付款](https://github.com/cryptanio/api-clients/blob/main/guides/python-crypto-payments/README.zh-CN.md)
- [用 Telegram 机器人测试账单支付](https://github.com/cryptanio/api-clients/blob/main/guides/telegram-payment-bot/README.zh-CN.md)
- [通过签名 Webhook 确保同一订单只入账一次](https://github.com/cryptanio/api-clients/blob/main/guides/webhook-order-confirmation/README.zh-CN.md)

**[查看全部 10 篇指南](https://github.com/cryptanio/api-clients/blob/main/guides/README.zh-CN.md)**

---

[官网](https://cryptanio.com/zh/) · [维基](https://cryptanio.com/zh/wiki/) · [常见问题](https://cryptanio.com/zh/faq/) · [新闻](https://cryptanio.com/zh/news/) · [更新日志（英文）](https://cryptanio.com/changelog/) · [联系我们](https://cryptanio.com/zh/contact/)

© 2026 Cryptanio。本页文字采用 [MIT 许可证](LICENSE)。Cryptanio 的名称和标志不在许可范围内。
