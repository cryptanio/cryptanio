<p>
<a href="https://cryptanio.com/ko/">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo-reversed.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/logo-primary.svg">
    <img src="assets/logo-primary.svg" width="248" alt="Cryptanio">
  </picture>
</a>
</p>

[English](README.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · **한국어** · [日本語](README.ja.md)

# Cryptanio 소개

**[Cryptanio](https://cryptanio.com/ko/)를 이용하면 기업, 개발자, 개인 누구나 자신의 지갑으로 암호화폐 결제를 직접 받을 수 있습니다.** 청구서를 발행하고 구독을 관리하며 [지원 네트워크](https://cryptanio.com/ko/networks/)에서 거래를 추적할 수 있습니다. 자금은 사용자가 직접 관리하며 Cryptanio는 사용자의 자금에 접근할 수 없습니다.

## Cryptanio로 할 수 있는 일

- [결제 받기](https://cryptanio.com/ko/services/payments/). 주문별로 청구서를 발행하세요. 자산과 네트워크를 직접 지정하거나 구매자가 결제 수단을 선택하도록 할 수 있습니다.
- [주소 모니터링](https://cryptanio.com/ko/services/monitoring/). 이메일, Telegram, Slack 또는 Discord로 입출금 알림을 받으세요.
- [구독 관리](https://cryptanio.com/ko/services/subscriptions/). 갱신 현황을 확인하고 알림을 보내세요. 구독자가 자신의 지갑에서 결제할 때마다 직접 승인합니다.
- [후원 받기](https://cryptanio.com/ko/services/donations/). 링크나 QR 코드를 공유하세요. 금액을 미리 정하거나 후원자가 원하는 만큼 보낼 수 있게 설정할 수 있습니다.

## 결제 처리 과정

소프트웨어 라이선스를 판매하는 경우를 예로 들어 보겠습니다. 온라인 상점이 청구서를 만들고 구매자에게 결제 링크를 보냅니다. 구매자는 판매자의 지갑으로 직접 송금합니다. Cryptanio는 해당 거래를 청구서와 연결하고 금액과 결제 기한을 확인한 뒤 서명된 웹훅을 판매자의 서버로 보냅니다.

서버는 라이선스를 발급하기 전에 서명과 청구서 상태를 확인합니다. 결제 기한이 지났거나 입금액이 부족한 주문은 별도로 검토할 수 있습니다.

## 개발자 안내

[REST API](https://cryptanio.com/ko/docs.html)를 사용하면 서버에서 청구서를 만들고 주소를 모니터링하며 이벤트를 받을 수 있습니다. [샌드박스(Sandbox)](https://cryptanio.com/ko/docs.html#sandbox)에서는 실제 송금 없이 결제를 시뮬레이션할 수 있습니다. AI 어시스턴트를 Cryptanio에 연결하려면 [MCP 가이드](https://cryptanio.com/ko/mcp/)를 참고하세요.

### API 클라이언트

[Cryptanio API Clients](https://github.com/cryptanio/api-clients/blob/main/README.ko.md) 저장소에는 9개 언어의 SDK와 예제, 테스트가 있습니다. 원하는 언어를 선택해 API 키 없이 첫 요청을 보내 보세요.

[Python](https://github.com/cryptanio/api-clients/blob/main/clients/python/README.ko.md) · [Node.js](https://github.com/cryptanio/api-clients/blob/main/clients/node/README.ko.md) · [TypeScript](https://github.com/cryptanio/api-clients/blob/main/clients/typescript/README.ko.md) · [PHP](https://github.com/cryptanio/api-clients/blob/main/clients/php/README.ko.md) · [Go](https://github.com/cryptanio/api-clients/blob/main/clients/go/README.ko.md) · [Rust](https://github.com/cryptanio/api-clients/blob/main/clients/rust/README.ko.md) · [Java](https://github.com/cryptanio/api-clients/blob/main/clients/java/README.ko.md) · [C#](https://github.com/cryptanio/api-clients/blob/main/clients/csharp/README.ko.md) · [Bash](https://github.com/cryptanio/api-clients/blob/main/clients/bash/README.ko.md)

[빠른 시작](https://github.com/cryptanio/api-clients/blob/main/docs/ko/quick-start.md) · [예제](https://github.com/cryptanio/api-clients/blob/main/examples/README.ko.md) · [웹훅](https://github.com/cryptanio/api-clients/blob/main/docs/ko/webhooks.md) · [OpenAPI](https://github.com/cryptanio/api-clients/blob/main/openapi/openapi.json)

### 연동 가이드

각 가이드에는 인증 정보 없이 실행할 수 있는 예제와 로컬에서 반복할 수 있는 테스트가 있습니다.

- [Python과 Flask로 ETH 결제 받기](https://github.com/cryptanio/api-clients/blob/main/guides/python-crypto-payments/README.ko.md)
- [Telegram 봇으로 청구서 결제 테스트하기](https://github.com/cryptanio/api-clients/blob/main/guides/telegram-payment-bot/README.ko.md)
- [서명된 웹훅으로 주문을 한 번만 결제 처리하기](https://github.com/cryptanio/api-clients/blob/main/guides/webhook-order-confirmation/README.ko.md)

**[가이드 10개 모두 보기](https://github.com/cryptanio/api-clients/blob/main/guides/README.ko.md)**

---

[웹사이트](https://cryptanio.com/ko/) · [위키](https://cryptanio.com/ko/wiki/) · [자주 묻는 질문](https://cryptanio.com/ko/faq/) · [소식](https://cryptanio.com/ko/news/) · [변경 기록(영어)](https://cryptanio.com/changelog/) · [문의](https://cryptanio.com/ko/contact/)

© 2026 Cryptanio. 이 프로필의 글에는 [MIT 라이선스](LICENSE)가 적용됩니다. Cryptanio의 이름과 로고는 적용 대상에서 제외됩니다.
