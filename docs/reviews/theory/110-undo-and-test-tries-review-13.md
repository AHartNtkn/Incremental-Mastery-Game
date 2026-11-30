# Theory review 13 of note 110: bounding every act at a commit site, undo and the test's cap (round 7, reader A)

- **Reviewer:** thread "Review note 110 round 7 (reviewer A)", reader A of round 7 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 13: reader A of a round takes the odd number.
- **Not read:** reader B's review of this round. I did not look for it before recording this.
- **Reviewed:** [note 110](../../theory/110-undo-and-test-tries-resolution.md) at `ae1953c4`
  (round 7: defect patch `9affab7e`, note 103 R2 method (a); side commit `baac2af7`, R3; the
  session's citations `ae1953c4`), its index row and its measurement
  [m1](../../theory/110-measurements/m1-test-cap-forms.ts).
- **Checked against:**
  - every finding of reviews [11](110-undo-and-test-tries-review-11.md) (reader A, `da73642`) and
    [12](110-undo-and-test-tries-review-12.md) (reader B, `73c3bae`), one by one (table below);
  - note 103 R2 and R3; note 107 R1; note 46 R3; note 42 Q2 steps 1–3 and Q3; note 68 §1 item 3,
    §4 and §5; note 15 §7.16 rule 5; theory 69 §1, §4 and §5; note 105 as adopted (R5 (c));
    `docs/research-asks.md` A2 and A4 (its exits); CLAUDE.md rule 2;
  - the decisions 2026-11-24 "Interfaces never perform a step that is a skill" (Consequences),
    2026-11-26 "Compiled items take their offers from the display; until then the gate report says
    so", 2026-11-26 "The session log marks each act on its actual inputs after a wrong commit in a
    test" and 2026-11-23 "Assessment is honest, not gentle (and not harsh)";
  - the code: `interfaces/src/engine/compile.ts` (`enabled`, `offers`, `apply`, `grade`),
    `interfaces/src/engine/session.ts` (`commit`, `undo`, `submit`, header), `game/src/core/blame.ts`,
    `game/src/core/review.ts` (header, `policyParts`), `procedure/durations.py`,
    `procedure/owners.json` (`session`).
- **Method.** Reading, plus runs that write nothing:
  - review 12's check 1 rerun with two more counters: of the 31,558 test states at kept = budget,
    failing with no commit offered **0**, passing with none 231. So "31,327 of 31,327 failing
    states" in 4a is exact;
  - [`110-undo-and-test-tries-review-13-check.ts`](110-undo-and-test-tries-review-13-check.ts) (run
    from the repository root as its header says): (1) L8 on all 179 compiled items, at every test
    state with at most one slip, for every step offering a right and a wrong commit: what the offers
    show after each; (2) rule 9 (α) as written, simulated on step identity (a wrong commit marks its
    step done as the right commit would; `alive` as `apply` leaves it after a wrong commit), with up
    to two slips, to kept = budget; (3) as (2), with a wrong commit narrowing `alive` by its step.

## Question

Does round 7 resolve the findings of reviews 11 and 12? Are the author's claims true: 4a evaluates
the cap form and the test's undo jointly as six pairs against note 42 Q2 step 1's corrective
reveal; every pair reveals a slip below the cap through L8; rule 9 (α) closes L8, is derived, and
(β) is excluded by note 15 §7.16 rule 5; 4a then stops at a measurement that waits on theory 69 §4;
the B2 time side is a commit against a Done and 4d says what `review.ts` lacks; the forms partition
the cases with (vii)? Does rule 9 change any lesson or guide behaviour? Read fresh, does the note
follow its governing texts?

## Verdict

**Fail.** Two blocking findings:

- **B1.** L8 lists two of the three ways today's offers show a commit's correctness, and rule 9
  closes only those two. A right commit also narrows `alive` and removes the other methods' steps
  from the offers; a wrong commit does not (1,750 measured pairs on 27 items). Under rule 9 as
  written, 856 test states at kept = budget on those 27 items still offer a commit, every one after
  a slip, so F2's offer at the cap still reveals. With `alive` narrowed by the step as well, 0 of
  424 do. The rule is then complete, and F1 and F2 coincide at the cap, which can be derived now
  from m1 item 1. 4a's wait on theory 69 §4 is not needed for the form.
- **B2.** The note reasons on two offer rules at once. 3c, rule 8, the exclusion of (β) and every
  count use today's offers (a trace step of an alive method). Rule 9 and 4a's deferred measurement
  are for "once theory 69 §4 compiles". But 69 §4, the decided rule for compiled items, computes
  offers from the display, says "No offer depends on the traces or on which method is alive", and
  has untraced acts offered and then judged wrong, not withheld (69 §1). Under it, 3c's lesson
  argument and its counts, (β)'s exclusion by rule 5 and rule 9's step-based wording do not carry
  over unread, and 69 §4 items 1 and 3 already make the offers independent of correctness.

Four editorial findings, E1 to E4. By note 107 R1 they would fail the round on their own.

**What holds.**
- **L8 as stated.** Measured on all 179 items: on all 271,734 (state, step) pairs, the step stays
  offered after the wrong commit and closes after the right one (check 1 (a)). On 155,046 a step
  the right commit opens stays closed after the wrong one (1 (b)). So the reveal is real and
  universal.
- **The reading of note 42 Q2 step 1.** "Make any further teaching or corrective reveal after the
  verdict … both classes persist through the remaining *unaided* attempts": a display before the
  verdict that depends on a commit's correctness, with an act that can follow it, makes a scored
  attempt aided. The note quotes the clause and makes the reading (review 11 B1, review 12 B1
  asked for that).
- **The joint evaluation.** 68 §1 item 3 is now quoted whole, and the six (form, undo) pairs are
  the options (note 105 R5 (c)). F2's offer at the cap reveals on today's offers (31,327 of 31,327
  failing states at kept = budget offer one, 0 passing, confirmed above). F1 stays out of the
  reveal only if its reason is shown on every state at kept = budget, which the note now requires
  (rule 3).
- **Rule 9 changes no lesson or guide behaviour.** `session.ts` `commit` applies a move only when
  it is accepted; a lesson refuses a wrong commit and a guide accepts only the directed move, so
  neither reaches a state with a kept wrong commit. At every state reached by right commits alone,
  (α) offers what today's session offers, because rule 8 already closes a step after a right
  commit. 2.5 is untouched, since the states rule 9 changes are reached by tests alone. This holds
  also with `alive` narrowed as B1 asks.
- **The first half of (α) is derived, within today's offer rule.** The condition is that a step's
  closing must not depend on the commit's correctness; rule 8 closes a step after a right commit;
  so it closes after a wrong one. (β) contradicts rule 8. That is a derivation, not a choice
  (subject to B2 for the other offer rule).
- **The time side** is now one commit against one Done, and 4d says what `review.ts` lacks: it
  takes each unit's outcome as its recall with no g and s, and values a maintenance policy (note 41
  eq. (3)), not a scored item's pass or fail. Both read true against `review.ts`'s header and
  `policyParts`. Q3's unit is now read as a whole item.
- **The partition.** 3c derives the cases from the tree (offered; kept or refused; continue, end
  failed, end graded; counted, not counted, end), closes (vii) by "a test keeps every commit", and
  places the two kept leaves. Nothing changes the survivors.
- **Note 103.** Round 6 (b), round 7 (a). The citations moved to the side commit (review 11 E4),
  which changes no rule. `ae1953c4` removes brainstorm 07 §5 from `session.ts` and `owners.json`
  (review 11 handed on, review 12 E3).

## Measured

| Check | Result |
|---|---|
| Review 12 check 1, rerun with two counters | 496,863 states; 31,558 at kept = budget: passing with a commit offered 0, failing with one 31,327, **failing with none 0**, passing with none 231. |
| (1) L8, 179 items, at most one slip | 271,734 (state, step) pairs. (a) the step stays offered after the wrong commit, closes after the right: **271,734**. (b) a step the right commit opens stays closed after the wrong: 155,046. (c) a step offered after the wrong commit is gone after the right: **1,750, on 27 items**. |
| (2) Rule 9 as written (wrong commit marks its step done; `alive` kept) | 112,097 states, up to two slips; 1,342 at kept = budget, of which **856 offer a commit, on 27 items**; none past budget. Runs without a slip are m1 item 1's states, where 0 offer one, so all 856 follow a slip. |
| (3) As (2), `alive` narrowed by the step | 62,937 states; 424 at kept = budget; **0 offer a commit**. |

## Blocking findings

### B1. Rule 9 leaves the reveal through `alive`, so F2's offer at the cap still reveals under it

**Where.** L8: "a wrong commit in a test leaves its step offered and its dependents closed, while a
right one closes its step and opens them, so the offers show each commit's correctness before the
verdict". 4a: "After a commit, whether its step stays offered, and whether the steps after it open,
must not depend on whether the commit was right." Rule 9: "Whether a step closes or the next opens
then shows nothing of a commit's correctness before the verdict". 4a: "F2's offer at kept = budget
reveals only if, under (α), a commit there is offered on failing states alone, and that cannot be
measured until 69 §4 compiles."

**The defect.**
- **A third channel.** `compile.ts` `apply` narrows `alive` to the methods containing the step on a
  right commit only. A wrong commit returns `{ ...s, wrong: [...] }` with `alive` unchanged. Since
  `enabled` reads only alive methods, a right commit removes the other methods' steps from the
  offers and a wrong one leaves them. That shows correctness before the verdict exactly as L8 does.
  Check 1 (c): 1,750 pairs on 27 items.
- **Rule 9 does not close it.** (α) speaks of the step and "the steps after a wrong commit", not of
  the other methods' steps. Simulated as written (check 2), 856 states at kept = budget offer a
  commit, all after a slip, and none on a run without one. So F2's offer at the cap still reveals,
  and rule 9's sentence "shows nothing of a commit's correctness" is false on 27 items.
- **What closes it is derivable, and so is 4a's input.** The constraint the note derives (nothing
  shown before the verdict depends on correctness) applies to `alive` as to the step: a wrong
  commit must narrow `alive` by its step as a right one does. Then every commit changes the done
  steps and `alive` as the right commit at its step would, so the steps offered in a test are
  those of right-only runs. m1 item 1 measured those: 0 of 212 states at kept = budget offer a
  commit. Check 3 confirms it with up to two slips: 0 of 424. So under the completed rule no commit
  is offered at kept = budget, kept ≤ `budget`, and F1 and F2 are the same, the case the note
  already names ("the two forms are the same, and the pairs reduce to the undo option (4d)").
  What 69 §4 adds is the steps' values, and which steps are offered does not depend on those in
  today's compiled items. A4 and CLAUDE.md rule 2 ask that this be derived, not deferred as an A2
  input.

**Against.** Note 42 Q2 step 1 (as the note reads it); `compile.ts` `apply` and `enabled`;
`docs/research-asks.md` A2 and A4; CLAUDE.md rule 2; m1 item 1.

**For a pass.** Add the `alive` channel to L8, measured. Derive the `alive` clause of rule 9 from
the same constraint. Then either derive 4a's cap form from right-only runs (F1 = F2 at the cap,
the pairs reduce to the undo option) or state why the steps offered under (α) depend on values that
only 69 §4 computes. Restate the status line, 4a, rule 3, rule 9 and 4e to match. This is subject
to B2, which decides under which offer rule the derivation is made.

### B2. Rule 9 is stated for theory 69 §4's offers, and 3c's derivation for today's

**Where.** Rule 9: "It needs theory 69 §4 compiled." 4a: "the test's offers under (α), which
compiling 69 §4 makes measurable." 3c: "every kept commit is a step of every alive method …, so at
kept = budget every alive method has all its steps done … The compiled session neither offers nor
takes one. 0 of 212 lesson states at kept = budget offer a commit." 4a on (β): "(β) takes a second
commit at a step whose first commit was right. On a route that then passes, that is 'a graded
commit with no trace step' (note 15 §7.16 rule 5)". "What would change it": "A conforming item with
a passing test state at kept = budget that offers a commit would reopen 2026-11-23's exclusion of F2
there."

**The defect.**
- **The decided offer rule is 69 §4's.** The decision 2026-11-26 "Compiled items take their offers
  from the display; until then the gate report says so": "Theory 69 §4 is the rule for compiled
  items. Offers come from the display: every legal binding of visible carriers to a step type's
  ports, each with every response of its template. The verdict alone uses the traces, and an
  untraced but production-correct act is refused there". 69 §4 item 1: "No offer depends on the
  traces or on which method is alive." 69 §1: T3 "allows an untraced method's acts to be offered
  and then refused. It does not allow them to be withheld from the offers." An offer set needing
  "to know which act is correct" is a guard.
- **3c's argument and counts use the other rule.** "Nothing at kept = budget is offered" follows
  from offers being the enabled steps of alive methods. Under 69 §4, a finished state offers every
  legal binding its display still has. In a lesson such a commit is refused and counted (v); in a
  test it is kept. Whether a lesson state at kept = budget offers one is then a question about the
  pick and drop laws, which grade 4 now states as data (decision 2026-11-26 "Grade 4's productions declare their port sorts":
  "translate.py's published conventions state each template's pick and drop law as data"). If one
  does, 2.5 binds the cap's form at a state both modes reach, and a passing test state at kept =
  budget offers a commit, which by the note's own "What would change it" reopens the 2026-11-23
  exclusion of F2. The note withdraws round 5's assignments and that exclusion on counts taken
  from the rule that 69 §4 replaces.
- **(β)'s exclusion uses the other rule too.** Under 69 §4 item 2, a second commit at a step whose
  first was right is on no enabled step of an alive method, so it is wrong: refused in a lesson,
  kept and marked wrong in a test. It is not "a graded commit with no trace step" on a passing
  route. Rule 5 then does not exclude (β) by the argument given.
- **Rule 9's wording withholds by trace step.** "A step with a kept commit takes no further
  commit" names a trace step. Under 69 §4 an offer is a binding of visible carriers, and
  withholding must be computable from the display. Whether the pick and drop law already makes a
  used binding unavailable, or whether rule 9 adds to 69 §4, is not said. Rule 9's second half is
  69 §4 item 3 ("A wrong act sets the product it expresses … In a test it stays: later acts may
  bind it"), and items 1 and 3 together already make the offers independent of correctness. So
  under 69 §4, L8 is closed by 69 itself, and the note does not cite it for that.
- **So the note mixes two regimes.** Its derivation of what the cap binds (3c) is on today's
  offers. Its closing rule (rule 9) and the measurement 4a waits on are under 69 §4. Neither set of
  results is shown to hold under the other rule.

**Against.** Theory 69 §1, §4 items 1–3; the decision 2026-11-26 "Compiled items take their offers
from the display; until then the gate report says so"; note 15 §7.16 rule 5; 2.5; the 2026-11-23
decision as the note's "What would change it" uses it.

**For a pass.** Fix which offer rule the note derives under, and derive 3c, rule 8, rule 9 and 4a
under it. If it is 69 §4, the decided rule: read 3c's lesson argument and (β) against 69 §1 and §4,
say what the stored pick and drop laws offer at a finished state (or why that waits on 69 §5's
remaining inputs), cite 69 §4 items 1 and 3 for what closes L8, and restate rule 9 on bindings. If
the note keeps today's offers as an interim rule, say so and state which results carry over to
69 §4 and which reopen.

## Editorial findings

- **E1. "Six" after seven forms.** 3c now lists (i)–(vii), but still says "So the six forms do the
  same thing in a lesson", "*A test.* Of the six:" and "then the same six apply at that count".
  (The "six pairs" of 4a are another six, which is right.)
- **E2. 4d's U3 sentences predate rule 9.** "Under U3 it stays, and under F1 it spends a slot" and
  "U3 with the right commit at the same step passes 7" describe the same-step re-commit, which rule
  9 removes in a test. Say that this measurement is of today's session and that under rule 9 a slip
  under U3 cannot be corrected at its step.
- **E3. 3b's dropped text now argues against rule 9 without a pointer.** 3b: "It also removed a
  correction the session allows (a slip, then the right commit at the same step, passes within the
  budget) … Whether a test may re-commit at a site is part of the open test question in §4." Rule 9
  now answers that question (no). Add the pointer, so that two live versions do not stand
  (CLAUDE.md, repo conventions).
- **E4. 4a's "31,327 of 31,327" cites a check that did not count its denominator.** Review 12 check
  1 counted failing states *with* a commit offered, not failing states without one. The figure is
  exact (rerun above: failing with none 0), but cite a run that counts it.

## Handed on

- **Durations builder:** none yet. If B1's completed rule 9 is adopted, a test keeps at most
  `budget` commits, and `durations.py`'s `budget + 1` follows the note when 4a settles.
- **Item compiler (69 §4):** check 1 (c) is a reveal in today's offers that 69 §4 item 1 removes;
  the compiler's gate report already says G10, G12 and G14 ran on the trace-restricted space.

## Earlier rounds' findings

| Finding | Status at `ae1953c4` |
|---|---|
| Review 11 B1 (forms compared without undo; quote cut) | Resolved in form: 68 §1 item 3 quoted whole, six pairs, F1's reason read against Q2 step 1. The rule that closes the reveal is incomplete (B1) and its regime unstated (B2). |
| Review 11 B2 (`review.ts` computes Q3) | Resolved: 4d states what `review.ts` lacks (no g and s; values a maintenance policy, not a pass or fail). |
| Review 11 E1 (forms adopted, not enumerated) | Resolved: the partition is stated and (vii) closed. "Six" remains in three places (E1). |
| Review 11 E2 ("none passes" from one slip) | Resolved: cites review 12's exhaustive count. |
| Review 11 E3 (Governs omits the stubs) | Resolved in the status line and the index row. |
| Review 11 E4 (citations in the defect commit) | Resolved: round 7's citations are in `baac2af7`. |
| Review 11, handed on (session's governs and header) | Resolved by `ae1953c4`. |
| Review 12 B1 (4a with undo set aside) | Resolved in form, as review 11 B1. |
| Review 12 B2 (Q3's unit; the time side) | Resolved: Q3 read as a whole item; the time side is a commit against a Done. |
| Review 12 E1 (the partition; two kept leaves) | Resolved. |
| Review 12 E2 (cite an exhaustive count) | Resolved (E4 on the denominator). |
| Review 12 E3 (session's governs entry) | Resolved by `ae1953c4`. |
| Review 12, handed on (Done not priced in a test) | Open with 4a; nothing to do until it settles. |
