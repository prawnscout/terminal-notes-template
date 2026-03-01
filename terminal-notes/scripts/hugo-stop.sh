#!/usr/bin/env bash
set -euo pipefail

if pgrep -f "^hugo server" >/dev/null 2>&1; then
  pkill -f "^hugo server"
  echo "Hugo server stopped."
else
  echo "Hugo server is not running."
fi
