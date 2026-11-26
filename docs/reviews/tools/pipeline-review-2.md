# Tool review: `pipeline` (review 2)

**Verdict: pass, with findings.** Reviewer: "Review the pipeline and records
tools". Reviewed at `0441fc3` (answer to [review 1](pipeline-review-1.md));
same governing documents. Own tests: 126 of 126 pass. Every experiment ran
in a scratch clone with a local bare remote, not on main.

## Review 1 findings, rechecked by repeating each experiment

| Finding | Result |
|---|---|
| F1 guard binds no thread | Fixed at the commit and push points. The gate is now git hooks (`core.hooksPath`), installed by any procedure tool. In a fresh clone there were no hooks; after one `verify.py` run they were installed. Note 66 §4 now states the editor guard's limit correctly |
| F2 staged tree, `git -c`, merges | Fixed. A staged unblessed `check.py` with a clean working copy: refused (also via `git -c core.x=y commit`). A merge of a bad branch: refused by pre-merge-commit. A bad commit made with `--no-verify`: refused at push, with the remote's verifier |
| F3 writes outside the folder | Fixed. A stage appending to `docs/principles.md` was refused, and the stray write was undone |
| F4 review invalidates itself | Fixed. After `review-tool pipeline`, `tools` reports "covers the current files" |
| F5 subject blessing by any file | Fixed. The file itself and `README.md` are both refused |
| F6 decision not tied to the file | Fixed. A cited entry must name the file on its `**Licenses:**` line |
| F7 identity | Partly fixed. `review --by` refuses the builder of the reviewed stages; any other name is accepted. `owners.json` is not kernel. Both are stated as residuals |
| F8 coverage hides audit item 2 | Fixed. Book I's derived domain files are excluded from `chosen` and show as unclaimed |
| F9, the note-number race | Stated as residuals |

## Findings that remain (not blocking)

**R1. The gate exists only in clones where a tool has run.** A thread that
only edits code or prose and commits never installs the hooks, and nothing
on GitHub checks main. Its errors are then caught by the next push from a
clone that has the hooks, which blocks a thread that did not cause them.
The residual is stated. A server-side check (a CI job running `verify.py
--commit` on push to main) would close it; recommended as the next change.

**R2. A `--licenses '**'` entry licenses every kernel file.** An entry
reading "x" in every field with `--licenses '**'` blessed `procedure/check.py`
and committed. Each commit still needs its own new entry, so the damage is
limited to that commit, but the licence should name files, not match all.

**R3.** Only the tip of a pushed range is verified, as stated. A bad commit
followed by a repairing one passes.

Pass: the wrong act is now refused at commit, merge and push where the
hooks are installed, and what is not refused is stated with who catches it
(W9).
