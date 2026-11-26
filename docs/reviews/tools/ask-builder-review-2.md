# Tool review: `ask-builder` (review 2)

**Verdict: pass, with one finding.** Reviewer: "Review the pipeline and
records tools". Reviewed at `0441fc3` (answer to [review 1](ask-builder-review-1.md)).
A throwaway ask was built through the command line, A1 to send, in a
scratch clone, with `ASK_SNAPSHOT_DIR` pointing at the scratchpad.

| Finding | Result |
|---|---|
| F1 `set A1` crashes | Fixed. A1 to A7 store, and the CLI is now tested |
| F2 degenerate A6 | Fixed. Both sides selecting one option is refused as A6's exit |
| F3 in-flight source, model row | Fixed. A source in note 67 ("Being applied") is refused, with or without an anchor, and A2 needs a model input |
| F4 snapshot before send | Fixed. `send` writes nothing outside the repo. The post-commit hook wrote the snapshot when the commit landed on `main` |
| F5 grade | Fixed. Note 9999 is refused, and regrading note 21 needs `--reason`. An HTML comment appended at the end of `research-asks.md` no longer counts as an amendment |
| F6 A8 freeze | Fixed. Editing the committed ask's decision record is a verify error |

**R1.** The amendment check looks at where a change is, not what it
says. A comment placed inside A5's section satisfies `--amends A5`.
Whether an amendment repairs the step is judgment for the grading review,
and this should be stated as the residual.
