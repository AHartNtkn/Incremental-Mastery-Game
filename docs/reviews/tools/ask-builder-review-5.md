# Tool review 5: ask-builder (a reading is of the render its reader was given)

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** b7e67497: `procedure/ask.py` (`cmd_review --rendered`), `procedure/tests/test_ask.py`,
`docs/research-asks.md` A8. Probed through the command line in a scratch clone at b7e67497.
**Governing:** note 105 R8; ask-builder review 4 (its uncounted note); decision 2026-11-30 "Research asks meet
note 105's usability rules (R1-R5, R7, R8)"
**Verdict:** pass

## Review 4's window is closed

`review` now requires `--rendered`, the file given to the reader. It records that file's hash and refuses
the reading unless the hash equals `draft_hash(d)`, the render as it stands now. The probe used the toy
draft and the command line throughout:

```
render toy > r1.md; review --reader A --rendered r1.md        -> reading A recorded: pass
(edit the decision paragraph the `procedure only` row quotes)
review --reader B --rendered r1.md                            -> refused: r1.md is not what the draft renders now … (R8)
review --reader B (no --rendered)                             -> error: the following arguments are required: --rendered
render toy > r2.md; review --reader B --rendered r2.md        -> reading B recorded: pass
readings_pass                                                 -> False (A's reading was of the old text)
```

`ask.py render` writes with `sys.stdout.write`, so a redirected render hashes the same as `draft_hash`.

## No path records a reading without it

`cmd_review` is the only function that appends to `d["reviews"]`. Its `rendered` parameter is
positional and required, and the command line marks `--rendered` as required. Editing a draft's JSON by
hand is outside the tool. Neither the tool nor anything else can show that the reader actually read the
file. That is R8's stated residual.

## Nothing regressed

- `test_ask.py` and `test_check_ask.py` pass (29, one more than review 4).
- `send` still compares `readings_pass` against a fresh render (review 4).
- `verify.py` reports 0 errors.

## Findings

None.
