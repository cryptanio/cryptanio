<p>
<a href="https://cryptanio.com/ja/">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo-reversed.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/logo-primary.svg">
    <img src="assets/logo-primary.svg" width="248" alt="Cryptanio">
  </picture>
</a>
</p>

[English](README.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md) · **日本語**

# Cryptanio について

**[Cryptanio](https://cryptanio.com/ja/) を使えば、企業も開発者も個人も、暗号資産による支払いを自分のウォレットで直接受け取れます。** 請求書の発行、サブスクリプションの管理、[対応ネットワーク](https://cryptanio.com/ja/networks/)上の取引の追跡ができます。資金はご自身で管理します。Cryptanio がお客様の資金にアクセスすることはありません。

## Cryptanio でできること

- [決済の受付](https://cryptanio.com/ja/services/payments/)。注文ごとに請求書を発行できます。通貨とネットワークを指定することも、購入者に支払い方法を選んでもらうこともできます。
- [アドレスの監視](https://cryptanio.com/ja/services/monitoring/)。入出金の通知をメール、Telegram、Slack、Discord で受け取れます。
- [サブスクリプションの管理](https://cryptanio.com/ja/services/subscriptions/)。更新状況を確認し、リマインダーを送信できます。支払いのたびに、契約者が自分のウォレットで決済を承認します。
- [寄付の受付](https://cryptanio.com/ja/services/donations/)。リンクや QR コードを共有します。金額をあらかじめ設定することも、支援者に決めてもらうこともできます。

## 決済の流れ

ソフトウェアのライセンスを販売する場合を考えてみましょう。オンラインストアが請求書を作成し、購入者に決済リンクを送ります。購入者は販売者のウォレットに直接送金します。Cryptanio は送金と請求書を照合し、金額と支払い期限を確認して、販売者のサーバーに署名付きの Webhook を送信します。

サーバーはライセンスを発行する前に署名を検証し、請求書のステータスを確認します。支払いが期限を過ぎていたり、金額が不足していたりする場合は、その注文を個別に確認できます。

## 開発者向け情報

[REST API](https://cryptanio.com/ja/docs.html) を使うと、サーバーで請求書の作成、アドレスの監視、イベントの受信ができます。[サンドボックス（Sandbox）](https://cryptanio.com/ja/docs.html#sandbox)では、実際に送金せずに決済をシミュレーションできます。AI アシスタントと Cryptanio を接続する方法は [MCP ガイド](https://cryptanio.com/ja/mcp/)をご覧ください。

### API クライアント

[Cryptanio API Clients](https://github.com/cryptanio/api-clients/blob/main/README.ja.md) リポジトリには、9 言語の SDK、サンプル、テストが揃っています。言語を選んで、API キーなしで最初のリクエストを送ってみましょう。

[Python](https://github.com/cryptanio/api-clients/blob/main/clients/python/README.ja.md) · [Node.js](https://github.com/cryptanio/api-clients/blob/main/clients/node/README.ja.md) · [TypeScript](https://github.com/cryptanio/api-clients/blob/main/clients/typescript/README.ja.md) · [PHP](https://github.com/cryptanio/api-clients/blob/main/clients/php/README.ja.md) · [Go](https://github.com/cryptanio/api-clients/blob/main/clients/go/README.ja.md) · [Rust](https://github.com/cryptanio/api-clients/blob/main/clients/rust/README.ja.md) · [Java](https://github.com/cryptanio/api-clients/blob/main/clients/java/README.ja.md) · [C#](https://github.com/cryptanio/api-clients/blob/main/clients/csharp/README.ja.md) · [Bash](https://github.com/cryptanio/api-clients/blob/main/clients/bash/README.ja.md)

[クイックスタート](https://github.com/cryptanio/api-clients/blob/main/docs/ja/quick-start.md) · [サンプル](https://github.com/cryptanio/api-clients/blob/main/examples/README.ja.md) · [Webhook](https://github.com/cryptanio/api-clients/blob/main/docs/ja/webhooks.md) · [OpenAPI](https://github.com/cryptanio/api-clients/blob/main/openapi/openapi.json)

### 連携ガイド

各ガイドには認証情報なしで動くサンプルと、ローカルで繰り返し実行できるテストがあります。

- [Python と Flask で ETH 決済を受け付ける](https://github.com/cryptanio/api-clients/blob/main/guides/python-crypto-payments/README.ja.md)
- [Telegram ボットで請求書の決済をテストする](https://github.com/cryptanio/api-clients/blob/main/guides/telegram-payment-bot/README.ja.md)
- [署名付き Webhook で注文の入金を一度だけ記録する](https://github.com/cryptanio/api-clients/blob/main/guides/webhook-order-confirmation/README.ja.md)

**[全 10 件のガイドを見る](https://github.com/cryptanio/api-clients/blob/main/guides/README.ja.md)**

---

[公式サイト](https://cryptanio.com/ja/) · [Wiki](https://cryptanio.com/ja/wiki/) · [よくある質問](https://cryptanio.com/ja/faq/) · [ニュース](https://cryptanio.com/ja/news/) · [変更履歴（英語）](https://cryptanio.com/changelog/) · [お問い合わせ](https://cryptanio.com/ja/contact/)

© 2026 Cryptanio. このプロフィールの文章には [MIT ライセンス](LICENSE)が適用されます。Cryptanio の名称とロゴは対象外です。
