#!/usr/bin/env bash
# Cloud session setup for this repo (pipeline tool; decisions.md "Every session runs the hooks and the edit guard").
# The environment's setup script runs it after the clone:
#   if [ -f Incremental-Mastery-Game/procedure/env-setup.sh ]; then bash Incremental-Mastery-Game/procedure/env-setup.sh; fi
# 1. core.hooksPath -> procedure/githooks: the commit, merge and push gates run from the first commit,
#    not only after some procedure tool has installed them.
# 2. The edit guard (procedure/hooks/protect.py) in the user's Claude settings: the repo's own
#    .claude/settings.json loads only in sessions started inside the repo, and threads start above it.
set -e
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
git -C "$ROOT" config core.hooksPath procedure/githooks
mkdir -p "$HOME/.claude"
python3 - "$ROOT/procedure/hooks/protect.py" "$HOME/.claude/settings.json" <<'PY'
import json, os, sys
p, f = sys.argv[1], sys.argv[2]
s = json.load(open(f)) if os.path.exists(f) else {}
h = {"matcher": "Edit|Write|MultiEdit|NotebookEdit|Bash",
     "hooks": [{"type": "command", "command": f'python3 "{p}"', "timeout": 600}]}
pre = s.setdefault("hooks", {}).setdefault("PreToolUse", [])
if h not in pre:
    pre.append(h)
json.dump(s, open(f, "w"), indent=2)
PY
