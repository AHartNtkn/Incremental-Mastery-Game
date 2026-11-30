# Theory review 20 of note 98: ranking where every in-range response is correct (round 10, reader K)

**Reviewer:** "Review note 98 round 10 (reviewer K)", one of the two
independent readers of round 10 (decision 2026-11-30 "Two independent
reviewers read each review round of a theory note"). I read no review of
note 98 numbered 9 to 19 before recording this one. Of the other
reader's review 19 I saw only its commit title in the log, after my
checks were written; it changed none of them.
Earlier reviews were opened only for the file's form. It is numbered 20
because the other reader took 19 first.
**Reviewed:** [note 98](../../theory/98-ranking-degenerate-contexts-resolution.md)
in full at `dd8f2b00` (the whole artefact, decision 2026-11-30 "Reviews
run until clean"), with the diff from `43341162`, against note 78 §7.2
and rules 4–5, [note 91](../../theory/91-free-commits-carry-no-evidence-resolution.md)
§§1–2 and rules 4–5, note 69 §4 rules 1, 2 and 4, grade 4's
`productions.py` (ports of `sub.self`, `div.self`, `frac.as_whole`),
`interfaces/src/engine/compile.ts` (`enabled`), the bank trace
`MCAS-2026-36`, and grade 4's `translation.json` and `ranks/` at
`dd8f2b00`, and [note 99](../../theory/99-ranking-one-result-many-bindings-resolution.md)
(`1913ab41`, committed after `dd8f2b00`) for §7's hand-off.
**Declared question:** do the note's claims follow from its inputs, and
does the text it cites (notably notes 78, 91, 69) give the rule it
proposes?
**Verdict:** pass. No finding; one residual on §7's hand-off, which held
only once note 99 landed.

## What holds

- **The round-10 changes follow.** §2's close, §3 and §4 option 2 now
  say that with |R_T| = 1 the range condition holds at a context with
  one legal binding and not at one with more. Note 69 §4 rule 2 makes an
  act correct only when its binding equals an enabled step of an alive
  method (`compile.ts`, `enabled`), and rule 4 counts bindings in e. At
  `MCAS-2026-36` s5 (`div.self` on `step:s4#0`, `step:s4#1`, sorts
  `number, number`), the visible numeric carriers include `s2` and `s3`
  (both 10) and `s1`'s parts, so (b, 1) with b ≠ (s4#0, s4#1) is a legal,
  wrong act, and rule 4's e_h is positive there, as §3 now says ("can be
  above 0").
- **Option 2 against §7.2 at |R_T| = 1.** Option 2 switches a template
  only if it has a required context at which every act (b, v), v ∈ R_T,
  is accepted. With |R_T| = 1 that is a required one-binding context, a
  subset of the templates §7.2 switches (the whole type, rule 4's "For
  |R_T| = 1 it uses rule 8's declared law"). "Narrower than §7.2 as
  written" is correct, and §5's restriction to |R_T| ≥ 2 leaves rule 4's
  |R_T| = 1 clause as adopted, so the rule does not contradict note 78.
- **§5 from its inputs.** The trigger (a required context, under that
  template, accepting every value of R_T on every legal binding, by the
  item's verdict) uses note 91 §2's freeness per commit over Θ with rule
  4's one-binding condition and note 69 §4's acts, as §2 defines them.
  The "one binding" clauses in §2 and §4 are implied by the "every legal
  binding" condition (a context with a second legal binding has a wrong
  one, as at s5 above), so they are redundant, not wrong.
- **§1 and §6 on the stored record.** At `dd8f2b00` grade 4's `ranks/`
  have a ranking e of 0 only at `card.largest_left|card-drop` and
  `card.smallest_left|card-drop` (`round_cards.json`), and
  `translation.json` has no `refused` entry, as §1 states. The claim
  that the rule changes nothing on grade 4 beyond |R_T| = 1 follows.

## Residuals (W9; not findings)

- **§7's hand-off.** At `dd8f2b00` the new §7 bullet said the
  |R_T| = 1 multi-binding question "is handed to" note 78's rule and the
  rank stage, and nothing stored held it: note 78 had no open item on
  bindings, grade 4's `tools/rank.py` none, and `docs/theory/` ended at
  98. I had it as a finding (CLAUDE.md rule 2: an unsettled question about
  an adopted rule goes to research, and a rule or stage cannot receive
  it). Two minutes after `dd8f2b00`, `1913ab41` opened
  [note 99](../../theory/99-ranking-one-result-many-bindings-resolution.md),
  which governs note 78 §7.2 at contexts with more than one legal binding
  and grade 4's rank stage and says "Handed on by note 98 §7". On main the
  bullet's claim is therefore true, and by W1 (note 87 R1) it does not
  fail this round. Note 98 §7 should name note 99 in its next revision so
  a reader can follow it. The question's per-context framing ("keep rule
  8's law at the others", which mixes laws inside one template's
  minimum, the thing note 98's option 3 sets aside) is carried into note
  99's question and belongs to its review.
- The bullet's count "one has no other numeric carrier" is cited from
  reviews 17 and 18, which I did not read. "No other numeric carrier"
  gives one legal binding only if the template's pick law takes the two
  inputs as one unordered group; with ordered ports (`number, number`),
  (a, b) and (b, a) are two legal bindings. Either way the bullet's
  direction (the reason fails almost everywhere) stands; the count is not
  re-measured here.
