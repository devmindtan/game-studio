#!/usr/bin/env bash
# Studio web, the ONE local web server (port 8765): Sprite Lab viewer (viewer.html), game dashboard (games.html)
# and Design Lab (/design-web/), linked from each other's header.
# The server is rooted at the workspace so the dashboard can show each game's own
# sprites and screenshots (games/<g>/...); pages live in sprite-lab/.
#   GET  /sprite-lab/games-manifest.json     rebuilt on every request (always current)
#   GET  /sprite-lab/sprites-manifest.json   rebuilt on every request too (user 2026-11-21: "luôn cập nhật
#        lên web": new Sprite Lab sprites did not show until the server restarted)
set -euo pipefail
cd "$(dirname "$0")"
PORT="${1:-8765}"
URL="http://localhost:${PORT}/sprite-lab/viewer.html"
echo "Studio: $URL"
echo "Game dashboard: http://localhost:${PORT}/sprite-lab/games.html"
echo "Design Lab:     http://localhost:${PORT}/design-web/"
echo "Nhấn Ctrl+C để dừng."
python3 build_manifest.py
python3 build_games_manifest.py
if [[ -n "${NO_OPEN:-}" ]]; then :   # tests / agents: do not open a browser
elif command -v xdg-open >/dev/null 2>&1; then (sleep 0.5; xdg-open "$URL" >/dev/null 2>&1 || true) &
elif command -v open >/dev/null 2>&1; then (sleep 0.5; open "$URL" >/dev/null 2>&1 || true) & fi
# Serve with "no-store": sprites are re-rendered all the time and a cached PNG/GIF
# would show the previous art (lesson 2026-11-16: the redrawn mage did not appear).
exec python3 -c '
import http.server, importlib, os, sys, urllib.parse
LAB = os.getcwd()
ROOT = os.path.dirname(LAB)
sys.path.insert(0, LAB)
import build_games_manifest
import build_manifest

class Studio(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=ROOT, **k)

    def end_headers(self):
        self.send_header("Cache-Control", "no-store, max-age=0")
        super().end_headers()

    def do_GET(self):
        if self.path in ("/", "/index.html"):
            self.send_response(302); self.send_header("Location", "/sprite-lab/viewer.html"); self.end_headers(); return
        if urllib.parse.urlparse(self.path).path == "/sprite-lab/games-manifest.json":
            try:   # reload: an edited builder takes effect without restarting the server (lesson 2026-11-18)
                importlib.reload(build_games_manifest).build()
            except Exception as e:  # serve the last good manifest, report why
                sys.stderr.write("games manifest: %s\n" % e)
        if urllib.parse.urlparse(self.path).path == "/sprite-lab/sprites-manifest.json":
            try:
                importlib.reload(build_manifest).build()
            except Exception as e:
                sys.stderr.write("sprites manifest: %s\n" % e)
        super().do_GET()

http.server.ThreadingHTTPServer(("127.0.0.1", int(sys.argv[1])), Studio).serve_forever()
' "$PORT"
