# Tool review: `item-compiler` and `gates` (review 3)

**Verdicts: `item-compiler` fail, `gates` fail.** Re-review of two items,
at the builder's request:

- the G2 half of review 1 F1, changed in `f1c6a76` under the decision "G2
  looks for the session mode, not the gesture";
- the offers half of review 1 F4, changed in `6933185` under the decision
  "A compiled move names its step by an opaque key".

Reviewer: "Review the item, gates and graph tools". Earlier reviews:
[1](item-compiler-and-gates-review-1.md), [2](item-compiler-and-gates-review-2.md).

## F4, offers half: fixed

Moves now name their step by an opaque key (`c0`, `c1`, …) in `args[0]`
(`compile.ts:167–169, 254, 278`). No offer carries a result before
commit. Product carrier ids still contain the sig, but a product shows
only after its commit, which §7.18 rule 7(c) allows.

## F1, G2 half: not fixed. The new exemption opens a hole the old test did not have

Before testing, the new test deletes every `mode:` that is an object key
(`gates.ts`, `gesture()`). It does not check what the key belongs to or
what its value is. I planted four module sources with a scratch script
(since deleted) and ran `g2ModeBlind`:

| Planted source | Result |
|---|---|
| `const { mode: m } = ctx` (a destructuring read of a session mode) | **passes G2** |
| `{ kind: 'a', mode: currentSessionMode() }` | **passes G2** |
| `{ mode: ctx.mode }` | caught |
| `ctx.mode` | caught |

The destructuring read is exactly the leak G2 exists to refuse
(review P9: modules "must not be able to see the session mode at all").
The old pattern caught it, because any `\bmode\b` failed. The second case
also gets through: once `mode:` is deleted, the value is only an
identifier containing `SessionMode`, which neither `\bMode\b` nor
`\bSession\b` matches.

For a pass, exempt the gesture by its whole form, not by the key alone:

- `mode: tr.types[<rule>].mode`, the record read;
- `mode: "drag" | "entry"`, the declared type;

or rename the gesture field, so that no exemption is needed. Add the two
leaks above as planted cases in `gates.test.ts`.

## Still open

- **F3:** the research note on offers restricted to trace steps.
- **F4, direction half:** the direction text has no stored source.
- **F5 (W3):** neither stage has run through `pipeline.py`.
- **Grade 4 input:** 80 families have no `layout_id` (review 2, R2-2).
