#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)

if pgrep -f "^hugo server" >/dev/null 2>&1; then
  pkill -f "^hugo server" || true
fi

cd "$ROOT_DIR"
nohup hugo server --bind 0.0.0.0 >/tmp/hugo-terminal-notes.log 2>&1 &

echo "Hugo server restarted. Log: /tmp/hugo-terminal-notes.log"
