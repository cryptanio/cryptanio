<p>
<a href="https://cryptanio.com/ru/">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo-reversed.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/logo-primary.svg">
    <img src="assets/logo-primary.svg" width="248" alt="Cryptanio">
  </picture>
</a>
</p>

[English](README.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · **Русский** · [한국어](README.ko.md) · [日本語](README.ja.md)

# О Cryptanio

**[Cryptanio](https://cryptanio.com/ru/) помогает компаниям, разработчикам и частным лицам принимать криптоплатежи напрямую на свои кошельки.** Можно выставлять счета, управлять подписками и отслеживать транзакции в [поддерживаемых сетях](https://cryptanio.com/ru/networks/). Средства остаются под вашим контролем. У Cryptanio нет к ним доступа.

## Возможности Cryptanio

- [Приём платежей](https://cryptanio.com/ru/services/payments/). Выставьте счёт за заказ. Укажите актив и сеть сами или позвольте покупателю выбрать способ оплаты.
- [Мониторинг адресов](https://cryptanio.com/ru/services/monitoring/). Получайте уведомления о входящих и исходящих переводах по электронной почте, в Telegram, Slack или Discord.
- [Подписки](https://cryptanio.com/ru/services/subscriptions/). Отслеживайте продления и отправляйте напоминания. Подписчики подтверждают каждый платёж в своём кошельке.
- [Донаты и платёжные ссылки](https://cryptanio.com/ru/services/donations/). Опубликуйте ссылку или QR-код. Можно задать фиксированную сумму или оставить выбор за тем, кто хочет поддержать проект.

## Как проходит платёж

Представьте, что вы продаёте лицензию на программу. Магазин создаёт инвойс и отправляет покупателю ссылку на оплату. Покупатель переводит средства прямо на ваш кошелёк. Cryptanio сопоставляет перевод с инвойсом, проверяет сумму и срок оплаты, а затем отправляет вашему серверу подписанный вебхук.

Сервер проверяет подпись и статус инвойса перед выдачей лицензии. Если покупатель заплатил меньше или опоздал с оплатой, вы можете рассмотреть заказ отдельно.

## Разработчикам

Через [REST API](https://cryptanio.com/ru/docs.html) ваш сервер может выставлять счета, отслеживать адреса и получать события. В [Sandbox](https://cryptanio.com/ru/docs.html#sandbox) можно смоделировать платёж без перевода средств. В [руководстве по MCP](https://cryptanio.com/ru/mcp/) описано, как подключить ИИ-ассистента к Cryptanio.

### Клиенты API

В репозитории [Cryptanio API Clients](https://github.com/cryptanio/api-clients/blob/main/README.ru.md) собраны девять SDK, примеры и тесты. Выберите язык и выполните первый запрос без ключа API.

[Python](https://github.com/cryptanio/api-clients/blob/main/clients/python/README.ru.md) · [Node.js](https://github.com/cryptanio/api-clients/blob/main/clients/node/README.ru.md) · [TypeScript](https://github.com/cryptanio/api-clients/blob/main/clients/typescript/README.ru.md) · [PHP](https://github.com/cryptanio/api-clients/blob/main/clients/php/README.ru.md) · [Go](https://github.com/cryptanio/api-clients/blob/main/clients/go/README.ru.md) · [Rust](https://github.com/cryptanio/api-clients/blob/main/clients/rust/README.ru.md) · [Java](https://github.com/cryptanio/api-clients/blob/main/clients/java/README.ru.md) · [C#](https://github.com/cryptanio/api-clients/blob/main/clients/csharp/README.ru.md) · [Bash](https://github.com/cryptanio/api-clients/blob/main/clients/bash/README.ru.md)

[Быстрый старт](https://github.com/cryptanio/api-clients/blob/main/docs/ru/quick-start.md) · [Примеры](https://github.com/cryptanio/api-clients/blob/main/examples/README.ru.md) · [Вебхуки](https://github.com/cryptanio/api-clients/blob/main/docs/ru/webhooks.md) · [OpenAPI](https://github.com/cryptanio/api-clients/blob/main/openapi/openapi.json)

### Руководства по интеграции

В каждом руководстве есть пример, который запускается без ключей, и тесты для локальной проверки.

- [Как принимать оплату в ETH на Python и Flask](https://github.com/cryptanio/api-clients/blob/main/guides/python-crypto-payments/README.ru.md)
- [Как проверить оплату инвойса в Telegram-боте](https://github.com/cryptanio/api-clients/blob/main/guides/telegram-payment-bot/README.ru.md)
- [Как подтвердить заказ один раз при повторной доставке вебхука](https://github.com/cryptanio/api-clients/blob/main/guides/webhook-order-confirmation/README.ru.md)

**[Все 10 руководств](https://github.com/cryptanio/api-clients/blob/main/guides/README.ru.md)**

---

[Сайт](https://cryptanio.com/ru/) · [Wiki](https://cryptanio.com/ru/wiki/) · [Вопросы и ответы](https://cryptanio.com/ru/faq/) · [Новости](https://cryptanio.com/ru/news/) · [История изменений (EN)](https://cryptanio.com/changelog/) · [Контакты](https://cryptanio.com/ru/contact/)

© 2026 Cryptanio. [Лицензия MIT](LICENSE) распространяется на тексты профиля. Название и логотипы Cryptanio в неё не входят.
