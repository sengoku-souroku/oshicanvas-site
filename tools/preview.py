"""Local-only preview; never serves Git files or repository tooling."""
import argparse
import http.server
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
PREFIX = '/oshicanvas-site'

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--port', type=int, default=8765)
    parser.add_argument('--qa-dir', type=Path, help='Optional local QA artifacts, outside the site')
    args = parser.parse_args()

    class Handler(http.server.SimpleHTTPRequestHandler):
        def translate_path(self, path):
            path = unquote(urlsplit(path).path)
            if path.startswith('/__qa/') and args.qa_dir:
                base, relative = args.qa_dir.resolve(), path[len('/__qa/'):]
            elif path.startswith(PREFIX + '/'):
                base, relative = ROOT, path[len(PREFIX) + 1:]
                if any(p.startswith('.') for p in Path(relative).parts) or relative.startswith(('tools/', 'tests/', 'docs/')):
                    return str(ROOT / '__not_served__')
            else:
                return str(ROOT / '__not_served__')
            target = (base / relative).resolve()
            if not target.is_relative_to(base):
                return str(ROOT / '__not_served__')
            return str(target)

        def do_GET(self):
            if urlsplit(self.path).path == '/':
                self.send_response(302)
                self.send_header('Location', PREFIX + '/')
                self.end_headers()
                return
            super().do_GET()

        def end_headers(self):
            self.send_header('Cache-Control', 'no-store')
            super().end_headers()

        def list_directory(self, path):
            self.send_error(404)

        def do_POST(self):
            if self.path != '/__qa/report' or not args.qa_dir:
                self.send_error(404)
                return
            size = int(self.headers.get('Content-Length', 0))
            if not 0 < size < 1000000:
                self.send_error(400)
                return
            import json
            body = self.rfile.read(size)
            json.loads(body)
            (args.qa_dir / 'browser-report.json').write_bytes(body)
            self.send_response(204)
            self.end_headers()

    server = http.server.ThreadingHTTPServer(('127.0.0.1', args.port), Handler)
    print(f'Preview: http://localhost:{args.port}{PREFIX}/', flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()

if __name__ == '__main__':
    main()
