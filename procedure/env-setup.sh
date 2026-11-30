#!/usr/bin/env bash
# Cloud session setup for this repo (pipeline tool; decisions.md "Every session runs the hooks and the edit guard").
# The environment's setup script runs it after the clone:
#   if [ -f Incremental-Mastery-Game/procedure/env-setup.sh ]; then bash Incremental-Mastery-Game/procedure/env-setup.sh; fi
# 1. core.hooksPath -> procedure/githooks: the commit, merge and push gates run from the first commit,
#    not only after some procedure tool has installed them.
#    pull.rebase: a pull before a push replays this clone's commits on origin/main instead of adding an
#    empty merge commit (decision 2026-11-30 "Packages are installed, not tracked, and CI is split by cost").
# 2. The edit guard (procedure/hooks/protect.py) in the user's Claude settings: the repo's own
#    .claude/settings.json loads only in sessions started inside the repo, and threads start above it.
# 3. The game's and the interfaces' npm packages, from their lock files: node_modules is not tracked
#    (decision 2026-11-30 "Packages are installed, not tracked, and CI is split by cost"), and the interfaces, gates and game
#    stages and both test suites need them.
set -e
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
git -C "$ROOT" config core.hooksPath procedure/githooks
git -C "$ROOT" config pull.rebase true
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
if command -v npm >/dev/null; then
  for d in interfaces game; do
    npm ci --prefix "$ROOT/$d" --no-audit --no-fund --loglevel=error
  done
else
  echo "env-setup: npm not found; the interfaces' and game's packages are not installed" >&2
fi
# 4. Record the Python tests' read set on HEAD in the background (git_gate.py trace), so the first push
#    of prose the tests do not read skips the suites (decision 2026-11-30 "An environment failure is not
#    held against the code, and a fresh clone traces its read set at setup").
if [ -d "$ROOT/procedure/tests" ]; then
  (cd "$ROOT" && nohup python3 procedure/hooks/git_gate.py trace >/dev/null 2>&1 &)
fi
