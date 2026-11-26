# Tool review 12: pipeline

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 7b469dff, files at 9ae47fe3: `procedure/pipeline.py` (`preview`), `procedure/tests/test_pipeline.py`
**Governing:** decision 2026-11-26 "A family's items can be previewed without a pipeline run"; CLAUDE.md rules 13–14; docs/workflow-correction.md (W8, W9)
**Verdict:** fail

## The change

`pipeline.py preview <subject> <family> [--out DIR]` works like this:

- It copies the tracked and untracked files (`ls-files -co --exclude-standard`) into a temporary folder. Each `node_modules` beside a `package.json` that is not already in the copy is symlinked, not copied.
- It runs the subject's declared `preview.run` commands there, with `{family}` and `{out}` substituted. Arguments are passed as a list, not through a shell.
- It copies the files under `{out}` that carry an image signature to DIR, with `preview.json` (HEAD, whether the tree differs from HEAD, a hash per image).
- It refuses when a command fails, when nothing was rendered, or when the subject declares no preview.

There is a decision with a Licenses line, the kernel is blessed, and a workflow-changes row was added. `test_pipeline.py` passes 24 of 24.

## Trying to break it

- **No preview declared.** grade4 and euclid-book1 name the item-compiler builder, as the decision says. `game` says "the item compiler (no builder assigned)". That is accurate but odd, since the game has no items. This is a note, not a defect.
- **A command fails, or renders nothing:** refused (tested).
- **A command writes to a tracked file by a relative path:** the write stays in the copy (tested).
- **Ignored inputs:** `.gitignore` excludes only `__pycache__` and `*.pyc`. So nothing an item build needs is left out of the copy.
- **Two images in different sub-folders with the same flattened name** (`a/b.png` and `a_b.png`): the second silently replaces the first in DIR and in `preview.json`. This is a minor note.
- **A write through a linked `node_modules`.** This one breaks the property; see finding 1.

## Findings

1. **"Nothing it runs reaches the repository" does not hold through the linked `node_modules`, and the residual does not say so** (the decision's What; W9).
   - The link points at the real folder. So the OS resolves `node_modules/..` to the real package folder, not the copy's.
   - Measured with the same link layout `preview` makes: from inside the copy, `open('node_modules/../escaped.txt','w')` created `escaped.txt` in the *real* package folder, and nothing in the copy.
   - The same happens with any tool that finds its project root from a module's real path. Node resolves modules by real path by default, so a package that writes next to "its" `package.json` writes into the real `game/` or `interfaces/`.
   - The test only covers a write by a relative path from the copy's root, so it passes.
   - Nothing afterwards notices such a write: `tree_differs_from_head` is computed after the run, so a write that escaped would only show up as "dirty".
   - Fix: either make the property hold (copy the modules, or compare the real tree's `git status --porcelain` before and after the run and refuse when it changed), or state the hole as a residual in the decision.

## Notes, not defects

- `interfaces/node_modules` is tracked in git (3,866 files; only `game/.gitignore` ignores its `node_modules`). So `preview` copies that folder file by file instead of linking it. That works, but it is slow, and it is a repository problem outside this tool.
