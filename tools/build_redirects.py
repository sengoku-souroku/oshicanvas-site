"""Keep every old public URL and send it to the same page on the official site.

Generates the pages only; it never publishes. `--check` fails when a page is stale. Same method as the Gojoin Book
legacy site (1d0b55a): the script keeps the query and fragment, meta refresh covers browsers without JavaScript
(inside noscript, so the two do not compete), and a link remains when neither runs. GitHub Pages has no per-page
server redirects.
"""
import argparse
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ORIGIN = 'https://oshicanvas.oritsugu.com/'
TITLES = {
    'ja': {'': '推しキャンバス 公式サイト', 'guide/': '使い方', 'support/': 'サポート', 'privacy/': 'プライバシーポリシー'},
    'en': {'': 'OshiCanvas official website', 'guide/': 'Guide', 'support/': 'Support', 'privacy/': 'Privacy Policy'},
}
COPY = {
    'ja': ('{}へ移動します', '公式サイトのページへ移動します', '自動で移動しない場合は、次のリンクを開いてください。', '{}を開く',
           'お使いのアプリを更新せずにご覧いただけます。'),
    'en': ('Moving to {}', 'This page has moved to our official website', 'If you are not redirected automatically, open the link below.',
           'Open {}', 'You do not need to update the app to view it.'),
}


def pages():
    """Old file path -> (language, official URL, title)."""
    for lang, prefix in (('ja', ''), ('en', 'en/')):
        for route, title in TITLES[lang].items():
            yield prefix + route + 'index.html', (lang, ORIGIN + prefix + route, title)


def render(lang, target, title):
    head, heading, body, link, note = COPY[lang]
    url, label = html.escape(target, quote=True), html.escape(title)
    script = (f'const destination = new URL({json.dumps(target)}); destination.search = location.search; '
              'destination.hash = location.hash; location.replace(destination.href);')
    return f'''<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{head.format(label)} | OshiCanvas</title><link rel="canonical" href="{url}">
<script>{script}</script><noscript><meta http-equiv="refresh" content="0;url={url}"></noscript>
</head><body><main><h1>{heading}</h1>
<p>{body}</p>
<p><a href="{url}">{link.format(label)}</a></p><p>{note}</p>
</main></body></html>
'''


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    stale = []
    for name, page in pages():
        path, text = ROOT / name, render(*page)
        if not path.is_file() or path.read_text('utf-8') != text:
            stale.append(name)
            if not args.check:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text, encoding='utf-8', newline='\n')
    if args.check and stale:
        parser.exit(1, 'Stale redirect pages: ' + ', '.join(stale) + '\n')
    print('Redirect pages up to date' if args.check else f'Updated {len(stale)} redirect pages')


if __name__ == '__main__':
    main()
