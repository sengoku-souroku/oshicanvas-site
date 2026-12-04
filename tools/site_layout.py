"""Render shared static navigation. GitHub Pages needs no runtime or build step."""
import argparse
import html
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[1]
PAGES = [(lang, kind) for lang in ('ja', 'en') for kind in ('home', 'guide', 'support', 'privacy')]
STORE = 'https://apps.apple.com/app/id6830176906'
COPY = {
    'ja': {
        'brand': '推しキャンバス', 'tagline': 'OshiCanvas', 'home': 'ホーム',
        'features': '機能紹介', 'guide': '使い方', 'pro': 'Free / Pro', 'local': 'データ保存',
        'support': 'サポート', 'privacy': 'プライバシー', 'language': 'English',
        'menu': 'メニュー', 'nav': 'メインナビゲーション', 'footer': 'フッター',
        'store': 'App Storeでダウンロード', 'message': '推し活の記録を、自分らしく。',
    },
    'en': {
        'brand': 'OshiCanvas', 'tagline': 'YOUR FAVORITES, YOUR WAY', 'home': 'Home',
        'features': 'Features', 'guide': 'Guide', 'pro': 'Free / Pro', 'local': 'Local storage',
        'support': 'Support', 'privacy': 'Privacy', 'language': '日本語',
        'menu': 'Menu', 'nav': 'Main navigation', 'footer': 'Footer',
        'store': 'Download on the App Store', 'message': 'Keep the things you love, your way.',
    },
}


def page_path(lang, kind):
    return pathlib.Path('en' if lang == 'en' else '') / ('' if kind == 'home' else kind) / 'index.html'


def relative_url(source, target):
    import posixpath
    path = posixpath.relpath(target.parent.as_posix(), source.parent.as_posix())
    return './' if path == '.' else path + '/'


def links(lang, kind):
    source = page_path(lang, kind)
    home = relative_url(source, page_path(lang, 'home'))
    other = 'en' if lang == 'ja' else 'ja'
    result = []
    for key in ('home', 'features', 'guide', 'pro', 'local', 'support', 'privacy', 'language'):
        if key in ('features', 'pro', 'local'):
            url = home + '#' + key
        elif key == 'language':
            url = relative_url(source, page_path(other, kind))
        else:
            url = relative_url(source, page_path(lang, key))
        attrs = f' lang="{other}" hreflang="{other}"' if key == 'language' else ''
        if key == kind:
            attrs += ' aria-current="page"'
        result.append(f'<a href="{url}"{attrs}>{html.escape(COPY[lang][key])}</a>')
    return '\n'.join(result)


def layout(lang, kind):
    copy = COPY[lang]
    home = relative_url(page_path(lang, kind), page_path(lang, 'home'))
    items = links(lang, kind)
    header = f'''<header class="site-header"><div class="shell header-inner">
  <a class="brand" href="{home}" aria-label="OshiCanvas {copy['home']}"><span class="brand-symbol" aria-hidden="true">✦</span><span><b>{copy['brand']}</b><small>{copy['tagline']}</small></span></a>
  <nav class="site-nav desktop-nav" aria-label="{copy['nav']}">
{items}
  </nav>
  <details class="mobile-menu">
    <summary><span class="menu-icon" aria-hidden="true"></span>{copy['menu']}</summary>
    <nav class="site-nav" aria-label="{copy['nav']}">
{items}
    </nav>
  </details>
</div></header>'''
    footer = f'''<footer class="site-footer"><div class="shell footer-inner">
  <div><b>{copy['brand']}</b><p>{copy['message']}</p><a class="footer-store" href="{STORE}">{copy['store']}</a></div>
  <nav class="footer-links" aria-label="{copy['footer']}">
{items}
  </nav>
  <p class="copyright">© 2026 OshiCanvas</p>
</div></footer>'''
    return {'header': header, 'footer': footer}


def render(content, lang, kind):
    for name, markup in layout(lang, kind).items():
        start, end = f'<!-- shared:{name}:start -->', f'<!-- shared:{name}:end -->'
        pattern = re.escape(start) + r'.*?' + re.escape(end)
        content, count = re.subn(pattern, lambda _: start + '\n' + markup + '\n' + end,
                                 content, flags=re.S)
        if count != 1:
            raise ValueError(f'{lang}/{kind}: expected one shared {name} region')
    return content


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Check generated HTML without writing')
    args = parser.parse_args()
    stale = []
    for lang, kind in PAGES:
        path = ROOT / page_path(lang, kind)
        current = path.read_text('utf-8')
        expected = render(current, lang, kind)
        if current != expected:
            stale.append(str(path.relative_to(ROOT)))
            if not args.check:
                path.write_text(expected, encoding='utf-8', newline='\n')
    if args.check and stale:
        parser.exit(1, 'Navigation needs regeneration: ' + ', '.join(stale) + '\n')
    print(f'Shared navigation: {len(PAGES)} pages up to date' if args.check else f'Updated {len(stale)} pages')


if __name__ == '__main__':
    main()
