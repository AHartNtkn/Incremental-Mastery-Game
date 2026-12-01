#!/usr/bin/env bash
# Cloud session setup for this repo. The environment's setup script runs it after the clone:
#   if [ -f Incremental-Mastery-Game/procedure/env-setup.sh ]; then bash Incremental-Mastery-Game/procedure/env-setup.sh; fi
# 1. pull.rebase, so a pull before a push replays local commits instead of adding a merge commit.
# 2. Points git at procedure/githooks, whose only hook is the answers check (docs/questions.md,
#    decision 2026-12-01 "Answers to standing questions are protected"), and removes the withdrawn
#    edit guard from user settings that installed it (decision 2026-12-01 "Process has to earn its place").
# 3. Installs the game's and the interfaces' npm packages from their lock files (node_modules is not tracked).
set -e
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
git -C "$ROOT" config pull.rebase true
git -C "$ROOT" config core.hooksPath procedure/githooks
if [ -f "$HOME/.claude/settings.json" ]; then
python3 - "$HOME/.claude/settings.json" <<'PY'
import json, sys
f = sys.argv[1]
s = json.load(open(f))
pre = s.get("hooks", {}).get("PreToolUse", [])
keep = [h for h in pre if not any("procedure/hooks/protect.py" in x.get("command", "") for x in h.get("hooks", []))]
if keep != pre:
    s["hooks"]["PreToolUse"] = keep
    json.dump(s, open(f, "w"), indent=2)
PY
fi
if command -v npm >/dev/null; then
  for d in interfaces game; do
    npm ci --prefix "$ROOT/$d" --no-audit --no-fund --loglevel=error
  done
fi
