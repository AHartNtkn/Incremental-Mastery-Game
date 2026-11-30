# Tool review 17: pipeline

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** f4c62545, files at f4c62545: `procedure/pipeline.py` (`look_errors`, `status --write`, `run`), `procedure/verify.py` (status file), `procedure/hooks/protect.py`, `procedure/tests/test_pipeline.py`, `procedure/tests/test_protect.py`; CLAUDE.md and docs/status.md as written
**Governing:** note 87 R3, R5 and R6; decision 2026-11-26 "The look's image checks warn, and the status block leaves CLAUDE.md"; CLAUDE.md rules 13–14; decision "Reviews of what a player handles look at it rendered"
**Verdict:** pass

## R3, first use

The five kernel files are blessed under the existing entry. In HEAD before this commit (f4c62545~1), that entry's **Licenses:** line already names all five: `pipeline.py`, `verify.py`, `protect.py`, `test_pipeline.py` and `test_protect.py`. The diff does what the entry's text says, and nothing more. This is the R3 case the note describes: no new entry restating the decision.

## R5

`look_errors` now turns three checks into warnings. They are printed, and kept as `look_warnings` in the ledger or tool-review record:

- the image signature;
- an image outside the review's folder;
- an image already committed.

Still refused, as R5 says:

- a linked image that does not exist;
- no image at all;
- a description under 12 words;
- a missing Yes or No;
- a No with a pass.

The tests cover the warnings: an empty file and an outside path are recorded under `look_warnings`, and an already-committed image is warned about. They also cover the remaining refusal, `no such file`. A review linking a missing file gets the specific error rather than also getting "holds no rendered image".

## R6

- `status --write` writes `docs/status.md`: a heading, one line, and the generated block.
- `verify` compares the block there, and reports a missing file only where CLAUDE.md exists, which keeps toy test trees quiet.
- `run` exempts `docs/status.md` from stray changes, in place of CLAUDE.md.
- `protect.py`'s generated region moved with the block.
- CLAUDE.md keeps one link line in "Status of the work".
- No live `--write-claude` remains outside history (grep over `*.md`, `*.py` and `*.json`, excluding reviews, decisions and note 87).

## Checks run

- `pytest procedure/tests`: 165 of 165 pass.
- `verify.py`: 0 errors and 15 warnings, all of them missing reviews elsewhere.

## Findings

None.

## Note

Threads that push at the same time will still both rewrite `docs/status.md`, and so still conflict there. What R6 gains is that the conflict is now in a generated file of its own, and resolving it is mechanical: take either side, then run `status --write`. CLAUDE.md, which every thread reads, no longer churns.
