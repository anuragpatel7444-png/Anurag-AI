"""Serve one local session. Only shortcuts in the Start Menu can be launched."""
import os, json, webbrowser, secrets
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

def shortcuts():
    apps = {}
    for env in ['PROGRAMDATA','APPDATA']:
        if not os.getenv(env):
            continue
        folder = Path(os.environ[env]) / 'Microsoft/Windows/Start Menu/Programs'
        for path in sorted(folder.rglob('*.lnk')):
            if path.is_file() and not path.stem.lower().startswith(('uninstall','remove','setup')):
                name = path.stem
                if name in apps:
                    name += ' (' + path.parent.name + ')'
                apps[name] = path
    return apps

class Handler(BaseHTTPRequestHandler):
    def reply(self, status, data):
        self.send_response(status)
        self.send_header('Content-Type','text/html; charset=utf-8')
        self.send_header('Cache-Control','no-store')
        self.send_header('X-Frame-Options','DENY')
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.headers.get('Host') != self.server.host or self.path != '/':
            return self.reply(404,b'')
        config = json.dumps(dict(token=self.server.token, apps=list(self.server.apps))).replace('<',r'\u003c')
        self.reply(200,self.server.page.replace('/*CONFIG*/null', config).encode())

    def do_POST(self):
        if (self.path != '/launch' or self.headers.get('Host') != self.server.host
            or self.headers.get('Origin') != 'http://' + self.server.host
            or self.headers.get('X-Session') != self.server.token):
            return self.reply(403,b'')
        try:
            size = int(self.headers.get('Content-Length','0'))
            if not 0 < size <= 2048:
                return self.reply(400,b'')
            name = self.rfile.read(size).decode()
            path = self.server.apps[name]
            os.startfile(str(path))
        except (KeyError, ValueError, OSError, AttributeError):
            return self.reply(400,b'')
        self.reply(200,b'ok')

def create():
    s = ThreadingHTTPServer(('127.0.0.1',18764),Handler)
    s.host = '127.0.0.1:%s' % s.server_port
    s.token = secrets.token_hex(24)
    s.apps = shortcuts()
    s.page = Path(__file__).with_name('docs').joinpath('index.html').read_text(encoding='utf8')
    return s

if __name__ == '__main__':
    with create() as server:
        url = 'http://' + server.host + '/'
        print('Open',url,'in your browser. Press Ctrl+C to stop.')
        webbrowser.open(url)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
