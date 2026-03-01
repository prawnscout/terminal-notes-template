#!/usr/bin/env bash
set -euo pipefail

if pgrep -f "^hugo server" >/dev/null 2>&1; then
  echo "Hugo server is running:"
  pgrep -a -f "^hugo server"
else
  echo "Hugo server is not running."
fi
