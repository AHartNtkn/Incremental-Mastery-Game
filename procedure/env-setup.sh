#!/usr/bin/env bash
# Cloud session setup for this repo. The environment's setup script runs it after the clone:
#   if [ -f Incremental-Mastery-Game/procedure/env-setup.sh ]; then bash Incremental-Mastery-Game/procedure/env-setup.sh; fi
# 1. pull.rebase, so a pull before a push replays local commits instead of adding a merge commit.
# 2. Installs the game's and the interfaces' npm packages from their lock files (node_modules is not tracked).
set -e
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
git -C "$ROOT" config pull.rebase true
git -C "$ROOT" config --unset core.hooksPath || true
if command -v npm >/dev/null; then
  for d in interfaces game; do
    npm ci --prefix "$ROOT/$d" --no-audit --no-fund --loglevel=error
  done
fi
