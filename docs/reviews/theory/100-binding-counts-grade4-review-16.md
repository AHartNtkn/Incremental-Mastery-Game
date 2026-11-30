# Theory review 16 of note 100: counting binding alternatives in grade 4's evidence (round 9, reader B)

- **Reviewer:** thread "Review note 100 round 9 (reviewer B)", reader B of round 9 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Generalist reading (note 97, GG). Numbered 16, not 15: rounds 7 and 8 numbered reader A
  first (11, 13) and reader B second (12, 14), and reader A of this round, working in parallel,
  takes 15 by the same pattern.
- **Not read:** reader A's round 9 review. None was on main when I started or when I recorded this
  (`origin/main` at `f07a5af1`: reviews 1 to 14).
- **Read:** reviews 10 to 14 (rounds 6 to 8).
- **Reviewed:** [note 100](../../theory/100-binding-counts-grade4-resolution.md) at `3a44614f`.
  That is the defect fix `37aaa43c` (method (a), note 103 R2: §2 item 4 patched for reviews 13
  and 14 F1 to F3) and the side fix `3a44614f` (note 103 R3: scripts for the reverse-order and
  (O′) figures, net weights, the index row). `f07a5af1` (bindings.py counts all five readings)
  landed after the round and is not under review; I use it only as a measuring instrument.
- **Checked against:**
  - `docs/vision/anthony-in-his-own-words.md`, 2026-11-24 19:13 ("When a choice is left open");
  - note 15 §7.18 rules 6, 7, 8, 9, 11 and 14;
  - note 69 §4 rules 1 to 4;
  - note 38 §5 ("Feasibility comes first" and the closing "declared design conventions");
  - note 56 §1 (chosen inputs) and CLAUDE.md rules 1, 2 and 12;
  - note 102's research note, §9.3, and its §9.1 and §10 as the note cites them;
  - `docs/research-asks.md` A1 and A4;
  - decision 2026-11-30 "A family refused under rule 7(d) is a reported obstruction" and the
    note 86 §7 decision (a finding the source does not settle becomes a proposal only by
    derivation);
  - `content/grade4/TRANSLATE.md` §1 (how grade 4's other conventions are sourced);
  - `content/grade4/procedure/tools/bindings.py` and `translation.json`.
- **Method:**
  - I reran `100-measurements/pick_orders.py` and `100-measurements/fallback_s.py` from
    `content/grade4/procedure`, and review 14's check script.
  - I measured two more things with
    [`100-binding-counts-grade4-review-16-check.py`](100-binding-counts-grade4-review-16-check.py)
    (same directory):
    - |B| under each of the five named readings at all 5,329 `ports` contexts, with the counter
      itself (`bindings.count`, all five laws since `f07a5af1`), pair by pair;
    - where a reading strictly between (H₂) and (H⁻) would differ from (H⁻).

## Question

Do the note's claims follow from its inputs? Round 9 claims, in §2 item 4:
- set against ordered is decided by what the set pick refuses, and that comparison is consistent
  with §7.18 rule 6 (note 102 res. §9.3);
- the choice among the ordered readings is a declared convention, and grade 4 declares (H⁻);
- the vision rule is applied to that choice by computing the record under all five readings: if
  they agree on selected templates, certified families and refusals, "the choice changes no
  decision the record takes, and (H⁻) stands as declared"; otherwise it becomes an open problem.

## Verdict

Not accepted (F1, F2 on the question; S1 to S3 are minor and side).

## Findings on the question

**F1. The agreement test checks whether the choice changes a record decision. The vision rule asks
whether the choice matters. The readings always differ in things the test leaves out, and the note
gives no argument that those differences do not matter. This is the unanswered tail of review 14
F3.**

- The vision line the note applies: "Unless you have a clear argument that the choice doesn't
  matter, then the sense in which it does matter should dictate the decision." The note applies it
  as: if the five readings agree on three outputs (selected templates, certified families,
  refusals), (H⁻) stands.
- The note itself says the readings differ "in |B| and through it in m and e". Measured with
  `bindings.count` at the 5,329 `ports` contexts, every pair of named readings gives a different
  |B| somewhere:
  - (H₂)/(H⁻): 17 types, 217 contexts; (H⁻)/(H): 1 type, 4 contexts; (H)/(H*): 44 types, 1,040
    contexts; (H*)/(H_D): 44 types, 1,033 contexts;
  - some pair differs at 61 of the 176 `ports` types, 1,278 contexts.
- So, whatever the three outputs show, the readings differ in at least these:
  - **What the build records.** §7.18 rule 14 records "per-step evidence, per-gate guess rate"
    for every family. Note 69 §4 rule 4 says the m and a of G14, the guess rate and e count the
    bindings. These values differ between readings at those 61 types.
  - **What the player can do.** Under note 69 §4 rule 1 a legal binding is offered, and under
    rule 3 a wrong act is shown, refused, and "counts at the commit site". A carrier at three
    single-input ports is a legal wrong act under (H⁻) and no act at all under (H₂). The same
    holds for a repeat inside a `*` port under (H*) against (H). So the readings give the learner
    different items and different error records.
  - **Later decisions that read the counts.** Note 99 §4 step 2 evaluates its options "on that
    record" (§5's last line). G14's bound check (`item_g`) reads the guess rate; grade 4 declares
    no bound today, so it cannot refuse now, but that is a fact about today's inputs.
- Review 14 F3 named this gap: "the note does not argue that a difference in recorded e is not a
  sense in which the choice matters." Round 9 adds the five-way comparison but keeps the same three
  outputs, and gives no such argument.
- This matters for the declaration itself. The note says no text ranks the readings, and that
  "(H₂) also decodes every step, and nothing here ranks the two". CLAUDE.md rules 1 and 2 forbid
  settling an unsettled question by invention, and the note 86 §7 decision says a finding the
  source does not settle becomes a proposal "only by derivation from the objective". An unranked
  pick is therefore legitimate only through the vision line's first clause: a clear argument that
  the choice does not matter. The agreement test, as scoped, is not that argument.
- **For a pass:** either
  - argue from governing text that recorded m, e and guess rate, and the legality of the extra
    wrong acts, are not senses in which the choice matters (for example, show that every consumer
    of the counts is among the outputs compared, with the gates' bounds and note 99's evaluation
    included); or
  - treat those differences as mattering. Then the vision line says the sense in which it matters
    dictates the choice, or the choice goes to a problem note. In neither case does (H⁻) stand by
    declaration.

**F2. The test evaluates five readings, but the option set the note names is "(H₂), (H⁻), (H),
(H*) and (H_D), with readings between them". Readings between them differ from the five, and
agreement at five points does not cover them. Review 14 F1's pass condition is half met.**

- Review 14 F1 asked: "evaluate every reading the record names. Or show that selection and
  certification are monotone along the nesting, and evaluate the two ends." Round 9 evaluates the
  five named readings. It does not evaluate the readings between them, and gives no monotonicity
  argument.
- The intermediate readings are not empty labels. Take (H₃): a carrier at most three times at
  single-input ports, otherwise at most once. Eleven productions have signatures with four or five
  single-input ports of one sort. At the bank's contexts, (H₃) and (H⁻) give a different |B| at
  **8 types, 141 contexts** (`frac.cmp_like` 41, `frac.via_numerators` 36, `frac.meth_gap` 21,
  `frac.meth_common` 18, `frac.meth_numerators` 17, `frac.meth_half` 5, `frac.meth_one` 2,
  `eq.write_frac_sum` 1). Caps on repetition inside a `*` port lie between (H) and (H*) in the
  same way.
- Monotonicity does not come for free. Along the nesting each `ports` template's per-context e is
  non-decreasing (a is fixed, |B| grows), so its least e is too. But rule 11 compares templates by
  their least e, and two non-decreasing functions can be ordered one way at both ends and the
  other way between them. So the selection at (H₃) is not implied by the selections at (H₂) and
  (H⁻).
- **For a pass:** drop "readings between them" from the option set with a reason, or evaluate
  them, or prove that the selection, certification and refusals at an intermediate reading are
  fixed by those at its neighbours.

## Checked (holds)

- **The figures reproduce.** `pick_orders.py`: 5,329 steps; `repeat_fixed` 147 in 4 types;
  `inv_fixed` 1,142 in 52 types (`inv_fixed_changes` 679 in 35); `inv_variadic` 435 in 20;
  `rev_fixed` 1,346 in 58; `rev_variadic` 381 in 35; `mixed` 125 in 14; 34 types in both value
  orders. `fallback_s.py`: (S) 68 types undecodable, 58 refused, 123 families, 144.75 gross, 119
  and 142.833 net; (O′) 4 types, 50 families, 72.166 gross, 47 and 70.5 net; 1.917 already
  refused. Adding `repeat_fixed` to (S)'s undecodable set changes nothing, as review 14 found.
  Review 14's check script gives its figures again.
- **The net figures** are computed against `translation.json`'s refused families. The weightless
  `step:cnt.choose` entry explains why 123 − 119 = 4 families carry all 1.917 of the weight.
- **Rule 6 and the set-against-ordered comparison.** The quotation from note 102 res. §9.3 is
  exact. I found no text in note 15 §7.18, note 38 or `decisions.md` that states the stronger rule
  §9.3 says would be needed ("A stronger rule prohibiting evidence-based convention selection …
  must be stated as such"). So comparing conventions by their consequences and then fixing one
  before the record runs is consistent with rule 6 as written. This answers review 14 F3's rule 6
  half.
- **The status quo (review 14 F2).** The record now names what runs once the decision is adopted
  ((H⁻)) and what runs until then (the record as now). This answers review 14 F2 for the branch
  where the readings agree (see S3 for the other branch).
- **A declared convention, as a kind.** §7.18 rule 6 does list the pick among the conventions a
  subject declares, and grade 4's `TRANSLATE.md` §1 already sources some conventions as "The
  instrument's declaration" (the canvas). So declaring a pick reading is not foreign to the
  procedure. F1 is about when an unranked declaration is allowed, not whether one can exist.
- **Review 13 F2 and review 14 S1, S3.** The reverse-order and (O′) figures now come from
  committed scripts, and the index row names the pick law.

## Minor (side)

- **S1.** "Every ordered reading below decodes every step and refuses nothing" is still stated
  without "more" (review 14 S2). The five families refused under rule 7(d) for `cnt.choose` and
  `fac.pick_side` are refused under every law, and the claim covers rule 7(a) only; it holds for
  rule 9 because grade 4 declares no bounds.
- **S2.** The stated reason for (H⁻), "it is the ordered pick the measured steps use", does not
  pick it out. The 147 repeating steps each use one carrier exactly twice, and no step repeats a
  carrier in a `*` port, so every one of the five readings is an ordered pick the measured steps
  use, and (H₂) is the narrowest of them. The next clause concedes this. The sentence should say
  what is true: (H⁻) is one reading that admits every measured step, picked without a criterion.
- **S3.** If the readings disagree, "(H⁻) does not take effect" and the record runs as now. The
  set-against-ordered decision then has no reading to run, and (S) keeps running: review 14 F2's
  situation, moved to that branch. The problem note built in that case should carry (S) as its
  status quo (research-asks A1). Saying so now would prevent the defect from returning there.
- §3's "checked against enumeration on 399 random displays" is still not reproduced by a
  committed test (review 14, §3 check). I did not re-check it; review 14's script agrees on 6,000
  of 6,000 cases without symmetries for (H⁻) and (H).

## Handed on

- `types` (grade 4's `tools/bindings.py`): its docstring still says "the pick law is (H-) (§2
  item 4)". Under round 9 (H⁻) is declared conditionally on the five-way agreement, so the
  docstring should say so. The counter covers the five named readings and none between them
  (F2).
