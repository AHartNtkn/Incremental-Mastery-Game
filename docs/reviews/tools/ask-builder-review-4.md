# Tool review 4: ask-builder (review 3 F1)

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** ee35f1db: `procedure/ask.py` (`draft_hash`, `cmd_review`), `procedure/tests/test_ask.py`,
`docs/research-asks.md` A8; probed in a scratch clone at ee35f1db
**Governing:** note 105 R8; ask-builder review 3 F1; decision 2026-11-30 "Research asks meet note 105's usability
rules (R1-R5, R7, R8)"
**Verdict:** pass

## Review 3 F1 is resolved

`draft_hash` now hashes `render(d)`, which holds each quoted row's enclosing paragraph as its source reads
at that moment. I repeated review 3's probe: build the toy draft, record passing readings A and B, then
edit the decision paragraph the `procedure only` row quotes.

```
before edit, readings pass: True
after edit, readings pass: False
send: ask: send needs two passing readings, by readers A and B, of the draft as it is now, … (R8)
edit reverted, readings pass: True
```

## No other path to send skips the check

- `cmd_send` is the only function that writes a sent note (`render(d, n, title)` then `path.write_text`).
  It calls `readings_pass(d)` first, and that recomputes the hash from the current sources.
- `render` is otherwise called by `draft_hash` and by `ask.py render`, which only prints.
- The text `send` writes differs from the hashed text only in the header: the allocated number in place
  of "NN" and `--title` in place of the slug.
- Hand-writing a note into `docs/theory/` without `ask.py` is outside the tool. It was already a stated
  residual of the construction (R7's residual names notes that never use `ask.py`).

## Nothing else regressed

- `test_ask.py` and `test_check_ask.py` pass (28, one more than review 3: the voided-reading test).
- `ask.units` still gives 11 and 34 for the two rows.
- `verify.py` reports 0 errors.
- The A8 text in research-asks.md now says that an edit of a quoted source voids the readings.

## Also (not counted)

- The hash is taken when `review` is run, not when the reader opened the text. If a source changes
  between the reader's reading and the recording, the reading is bound to text the reader did not see.
  The window is the reader's own session. Rendering inside `review` and storing that text with the
  reading would close it.
