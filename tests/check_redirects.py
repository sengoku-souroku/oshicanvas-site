"""Static check: every HTML page here is a redirect to the matching official page, and no old URL disappears."""
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
import build_redirects  # noqa: E402

# Opened by every released app (v1.0.0-v1.2.0) and by v1.3.0, or listed as the store URLs. Never remove.
FIXED = {'index.html', 'support/index.html', 'privacy/index.html', 'en/index.html', 'en/support/index.html', 'en/privacy/index.html'}


class RedirectTests(unittest.TestCase):
    def test_only_generated_redirects_are_published(self):
        published = {p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*.html')}
        self.assertEqual(published, set(dict(build_redirects.pages())))
        self.assertLessEqual(FIXED, published)
        subprocess.run([sys.executable, str(ROOT / 'tools/build_redirects.py'), '--check'], check=True, capture_output=True)

    def test_each_old_url_keeps_its_path_and_language(self):
        for name in dict(build_redirects.pages()):
            text = (ROOT / name).read_text('utf-8')
            expected = 'https://oshicanvas.oritsugu.com/' + name.removesuffix('index.html')
            self.assertEqual(re.findall(r'rel="canonical" href="([^"]+)"', text), [expected])
            self.assertEqual(re.findall(r'new URL\("([^"]+)"\)', text), [expected])
            self.assertEqual(re.findall(r'content="0;url=([^"]+)"', text), [expected])
            self.assertEqual(re.findall(r'<a href="([^"]+)"', text), [expected])
            self.assertIn(f'<html lang="{"en" if name.startswith("en/") else "ja"}">', text)


if __name__ == '__main__':
    unittest.main()
