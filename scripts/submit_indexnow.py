"""Notify IndexNow of explicitly selected public URLs after deployment.

Dry-run by default. Set INDEXNOW_KEY in the environment and pass --submit
to verify the live pages/key and send the notification.
"""
import argparse
import os
import sys
from html.parser import HTMLParser
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from search_indexnow import CANONICAL_HOST, public_url, valid_key


class PageSignals(HTMLParser):
    def __init__(self):
        super().__init__()
        self.noindex = False
        self.canonical = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'meta' and attrs.get('name', '').lower() == 'robots':
            self.noindex |= 'noindex' in attrs.get('content', '').lower()
        if tag == 'link' and attrs.get('rel', '').lower() == 'canonical':
            self.canonical = attrs.get('href')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('urls', nargs='+', help='Canonical HTTPS URLs of changed public pages')
    parser.add_argument('--submit', action='store_true', help='Verify live pages and notify IndexNow')
    args = parser.parse_args()
    urls = list(dict.fromkeys(args.urls))
    if not all(public_url(url) for url in urls):
        parser.error('Only allowlisted canonical public URLs without query strings are accepted')
    if not args.submit:
        print('Dry run. No network requests made.')
        print('\n'.join(urls))
        return

    key = os.getenv('INDEXNOW_KEY', '').strip()
    if not valid_key(key):
        parser.error('Set INDEXNOW_KEY to the same hexadecimal key configured on the server')
    import requests
    try:
        key_response = requests.get(f'https://{CANONICAL_HOST}/{key}.txt', timeout=10, allow_redirects=False)
        if key_response.status_code != 200 or key_response.text.strip() != key:
            raise ValueError('The deployed key file could not be verified')
        for url in urls:
            response = requests.get(url, timeout=15, allow_redirects=False)
            signals = PageSignals()
            signals.feed(response.text)
            if (response.status_code != 200 or signals.noindex or signals.canonical != url
                    or 'noindex' in response.headers.get('X-Robots-Tag', '').lower()):
                raise ValueError(f'Page is not a live, indexable canonical URL: {url}')
        response = requests.post('https://api.indexnow.org/indexnow', timeout=20,
                                 json={'host': CANONICAL_HOST, 'key': key, 'urlList': urls})
        response.raise_for_status()
        print(f'IndexNow received {len(urls)} URL(s), HTTP {response.status_code}. Indexing is not guaranteed.')
    except (requests.RequestException, ValueError) as exc:
        # Avoid printing request URLs containing the ownership key.
        print(f'IndexNow submission failed ({type(exc).__name__}). Check deployment and configuration.', file=sys.stderr)
        raise SystemExit(1)


if __name__ == '__main__':
    main()
