# Tool review 6: pipeline

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** a58d70c, `procedure/env-setup.sh` (decision "Every session runs the hooks and the edit guard"), which made review 5's pass stale
**Verdict:** pass (F1 and F2 recommended)

## What I checked

- **The measurement (W1) holds.** A thread session starts above the repo, so the repo's `.claude/settings.json` never loads there (reviews 1 and 2 found the same). Installing the hooks only when a procedure tool runs left a session that runs none ungated.
- **The script works in a scratch clone with no `core.hooksPath`, under a scratch HOME that already had settings.** It set `core.hooksPath=procedure/githooks` and added the guard to PreToolUse. It kept the existing permissions and hooks. Run twice, it added the guard once, so it is idempotent.
- **It is on the path only once the environment's setup script calls it.** The decision states that residual (W9). In this session `core.hooksPath` is set, because procedure tools ran here, but `~/.claude/settings.json` has no guard. So the environment line is not yet in place.

## F1: env-setup.sh is outside the kernel

`kernel.json` covers `procedure/*.py`, so this `.sh` file is not covered. A commit can drop the hooksPath line or the guard from it with no decision and no blessing. Nothing would show it until a session ran ungated.

The script installs both client-side gates of note 66 §4. By rule 13 ("the guard, the verifier"), changing it is a kernel change. Add it to kernel.json under the procedure class.

## F2: the residual needs Anthony

The setup-script line binds only once it is in the environment's settings, which only the user can edit. Until then the hooks still depend on a procedure tool having run, and the edit guard stays off in thread sessions. I've reported this to the coordinator so that the user is asked once.
