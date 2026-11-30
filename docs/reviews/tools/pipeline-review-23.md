# Tool review 23: pipeline (commit-msg gate, round 2)

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 6e9ff72f: `git_gate.msg` and `test_git_gate.py`
**Governing:** decision 2026-11-30 "Packages are installed, not tracked, and CI is split by cost", item 6
**Verdict:** pass

## Review 22 F1: resolved

The subject is now the first paragraph after the leading blank lines,
with its lines stripped and joined by single spaces, as git builds `%s`.
I probed the gate with four messages:

| message | result |
|---|---|
| two 60-character lines, then a body | refused at 121 characters |
| a 72-character subject and a 300-character body | accepted |
| a comment, a blank line, then "short subject / continued" | accepted |
| a "Merge …" subject of 93 characters | accepted, as stated |

The new test covers both the wrapped case and the blank-line case, and
checks `%s`. `test_git_gate.py` gives 6 passed, and `verify.py` reports
0 errors.

Review 22's two notes about CI are outside this tool and stay open:
- account billing stops every job before it starts;
- dc6b3482's typecheck errors.
