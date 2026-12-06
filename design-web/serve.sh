#!/usr/bin/env bash
# Design Lab is served by the one Studio server (sprite-lab/serve-viewer.sh, port 8765), rooted at the workspace,
# together with the Sprite Lab viewer and the game dashboard (user 2026-12-06: one port for every page).
set -euo pipefail
WS="$(cd "$(dirname "$0")/.." && pwd)"
PORT="${PORT:-${1:-8765}}"
echo "Design Lab:      http://localhost:$PORT/design-web/index.html"
echo "Link một màn:    http://localhost:$PORT/design-web/#<game>/<màn>/<số hướng>"
NO_OPEN=1 exec "$WS/sprite-lab/serve-viewer.sh" "$PORT"
