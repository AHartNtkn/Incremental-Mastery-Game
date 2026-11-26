# Theory review: note 78, the time a gesture takes, in choosing drag or entry (review 4)

**Verdict: fail, on the common-sense check.** Review 3's findings are
resolved, and inside its own scope the note is now right: rule 2 is
sound, the bound in §4 is argued from sources used within their range,
and under the current rules the board stays. But the result those rules
produce is one no careful designer would ship: a single board of 435
numbered cells, covering most of the canvas, used to enter results that
are mostly single digits. The note presents "the board stays feasible" as
its verdict and calls what remains a narrow question about time before
practice. It should say plainly that the rule set yields an unacceptable
interface, and name the criteria it is missing (R1). Reviewer: the
thread that wrote reviews 1 to 3, not note 78 (CLAUDE.md rule 3,
workflow-correction.md W8). Reviewed at `2046e86`
([note 78](../../theory/78-gesture-time-in-template-selection-resolution.md)).
No tool records reviews of theory notes, so this file is the record.

## What was checked against what

- §§2–5 against note 15 §7.18 rules 6, 7(d), 8, 9 and 11; the resolution
  of problem 38 §§3 and 5; `content/grade4/TRANSLATE.md` §1 (ε, N: "None
  declared", because "the selection maximizes the least e anyway"; able
  law "always a legal correct response"; blind law uniform on the
  template's responses); `translation.json`.
- The board's types against their results: for each of the 47
  `number-board` types, the largest result over every family certificate
  (`certificates/*.json`, `largest_result`).
- Anthony's instruction for interactable reviews (2026-11-26, relayed in
  this thread): look at the result and ask whether it is acceptable,
  whether you would be proud of it.

## Review 3's findings

| Finding | Status |
|---|---|
| Q1 sources not supporting their uses | Resolved: the UCI notes and the practised-user claim are gone; Hornof & Kieras is used at 22 items, within about three times their 3- to 9-item data, and the note says the slopes come from other displays |
| Q2 the board's search | Resolved: §4 uses the row-start search and needs no practice |
| Q3 the layout move | Resolved: §4 states the open question and why a ten-wide board is not a free choice |
| Q4 the record of the box's population gap | Resolved: §3 names the owner and says the note is the record until then |

## Common-sense look

Picture the item. A child adding 7 + 8 in the ones column drags the two
digits onto a wall of 435 numbered 44-px squares, 29 across and 15 down,
and finds 15 on it. Measured on the certificates:

- 17 of the 47 board types never give a result above 9, and 5 give only
  0 or 1 (`pv.all_zero`, `pv.zero_out`, `sub.self` always 0; `div.self`,
  `frac.as_whole` at most 1);
- 31 never exceed 20, and 40 never exceed 99; only 7 (angles, place-value
  counts, a scale) go past 99.

No sensible designer ships that. They would use a small set of targets
sized to what the step can give, or have the digit written where it is
written by hand (in the column), and type the large numbers. The
arithmetic of §§2–4 is right; the outcome is still wrong, so the rules
that select it are missing something. That is the finding.

## Findings

**R1 (the rule set yields an interface no one would ship; name what is
missing). Must fix.** The note should say this plainly and trace it to
the rules, rather than end on "the board stays feasible". Four things in
the current rules produce the board, and each is a missing or undeclared
criterion:

1. **No bound on destinations (N).** §7.18 rules 6 and 9 already provide
   N, a declared cap on a drag's reachable destinations. Grade 4 declares
   none, on the reasoning that rule 11 maximizes e anyway. A cap from a
   source on how many targets a display should offer (menu-breadth and
   visual-search literature) is the existing lever; with it, rule 9's
   parametrized drag (an image that covers the type's results) gives
   small boards for small results and fields for large ones.
2. **e rewards more destinations.** Under the blind law (uniform over the
   template's distinct responses), e = 1 − a/m grows with m, so rule 11's
   "largest least e" prefers the 435-cell board to a board of 0 to 18 for
   a column sum. The evidence measure counts foils no guesser would
   choose. Whether e should be computed against a declared model of
   plausible wrong answers, or rule 11 should not rank on it past some
   level, is open.
3. **Slips are zero.** The able law is "always a legal correct
   response", so a mis-drop onto the next of 435 small cells costs
   nothing in the selection, though it is a wrong answer the learner did
   not mean. Error rate is not priced.
4. **Fit to how the operation is written, and learnability.** Rule 8
   says entry is faithful when the assessed act is producing the written
   string. For a column step the act by hand is writing a digit in its
   column; the board neither looks like that nor teaches it. The time
   before practice (the note's open question) is one part of this, not
   all of it.

So the open question the note states is too narrow. State the outcome
plainly, list these four, and frame the research question as which
criteria rule 11 is missing (destination bound, evidence measure, slips,
fit and learnability), with N as the existing rule that a sourced value
would apply. Rule 2 can stay as a sound part of that, but on its own it
never fires (§3), so adopting it alone changes nothing a player sees.

## The rule after the fix

Rule 2 is sound and can be adopted with the broader question opened
beside it. The note passes once it reports the common-sense failure and
names the missing criteria instead of presenting the board as settled.
