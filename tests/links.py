"""Run python3 tests/links.py /path/to/api-clients from the profile repository."""
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
URL = 'https://github.com/cryptanio/api-clients/blob/main/'
LANGUAGES = ('en', 'zh-CN', 'es', 'pt', 'de', 'fr', 'ru', 'ko', 'ja')
CLIENTS = ('node', 'typescript', 'python', 'php', 'go', 'rust', 'java', 'csharp', 'bash')
FEATURED = ('python-crypto-payments', 'telegram-payment-bot', 'webhook-order-confirmation')


def readme(locale):
    return 'README.md' if locale == 'en' else f'README.{locale}.md'


def check(clients):
    profiles = {readme(lang) for lang in LANGUAGES}
    count = 0
    for lang in LANGUAGES:
        filename = readme(lang)
        body = (ROOT / filename).read_text(encoding='utf-8')
        docs = 'docs/' if lang == 'en' else f'docs/{lang}/'
        expected = {filename, f'examples/{filename}', f'guides/{filename}', 'openapi/openapi.json',
                    docs + 'quick-start.md', docs + 'webhooks.md'}
        expected.update(f'clients/{client}/{filename}' for client in CLIENTS)
        expected.update(f'guides/{guide}/{filename}' for guide in FEATURED)
        remote, local = set(), set()
        for md, html in re.findall(r'\]\(([^)\s]+)\)|(?:src|srcset)="([^"]+)"', body):
            href = md or html
            url = urlsplit(href)
            if href.startswith(URL):
                path = unquote(href[len(URL):])
                assert path in expected and (clients / path).is_file(), (filename, href)
                remote.add(path)
            elif url.scheme:
                assert url.scheme == 'https' and url.hostname == 'cryptanio.com', (filename, href)
            else:
                path = unquote(url.path)
                assert not url.netloc and (ROOT / path).resolve().is_relative_to(ROOT), (filename, href)
                assert (ROOT / path).is_file(), (filename, href)
                local.add(path)
        assert remote == expected, (filename, expected - remote)
        assert profiles - {filename} <= local, (filename, 'language switch')
        count += len(remote)
    print(f'{len(profiles)} profiles, {count} verified links to api-clients')


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit('Usage: python3 tests/links.py /path/to/api-clients')
    check(Path(sys.argv[1]))
