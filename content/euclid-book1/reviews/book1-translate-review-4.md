# Tool review: `book1-translate` (review 4)

**Verdict: fail**, on two findings:

- **R4-1.** The record's commits are keyed by step id, and those ids
  repeat inside suppositions. So 38 of 1,215 contexts are lost, and some
  top-level steps carry another step's commit.
- **The look answers No (R4-2).** Method-decision chips show internal
  identifiers.

F6 of review 1 is answered. The `translate` stage now has a tool, runs
through `pipeline.py`, and reproduces byte for byte. The rest of the
record holds:

- the selection;
- the refusals and their lost mass;
- the free commits;
- the outstanding supports;
- the translate check.

This review sits beside the content because its look shows Book I items
(CLAUDE.md rule 10).

- **Reviewer:** "Review the item, gates and graph tools". **Builder:**
  "Build teaching interfaces for each skill".
- **Reviewed:** `7714faf5` (the record tool, `translation.json`, the kit
  and the pipeline entry), on main at `95931b49`, under decision
  2026-11-30 "Book I record stage: tools/record.py writes translation.json,
  with supports outstanding until cell proofs exist".
- **Method:**
  - `git archive` of HEAD into a scratch tree;
  - `tools/record.py` and `check.py --stage translate` run there;
  - scratch scripts that import `record.py` and `translate.py`;
  - `compile_items.ts` and `preview.ts` with the committed kit.

  Nothing in the repository was written except this review and its
  images.

## What holds

- **Reproduction.** `pipeline.py status euclid-book1` shows `translate`
  as current. A rerun in the scratch tree writes a `translation.json`
  byte-identical to the stored one. It reports 81 step types and 158
  families, of which 34 are sampled and 124 are written anchors.
- **Inputs.** `record.py` reads the declared inputs. It imports
  `translate.py`, and through it `trace.py`, `menus.py`, `productions.py`
  and `construct.py`, all of which are declared.
- **The selection (rule 11).**
  - `construct.select` is called over the candidates that are not
    ineligible. Its `_feasible` applies rule 8.
  - Every kept type's selected candidate is its best feasible one. No
    selected type has e ≤ 0. The least is 0.667, for `plan`, over its one
    required commit.
  - `plan` carries its 18 free commits (note 91 rule 1). The record marks
    the same 18 commits `free`.
- **Refusals (rule 7(d)).**
  - `g.point` is refused, with the types stage's reason.
  - The families that use it are refused too: angles_about_point_four_right,
    bisector_bisects_reentrant, exterior_angles_four_right,
    no_common_segment and square_opposite_sides_parallel.
  - Their lost mass is 2.411 of 25.0 (9.6%). This is the figure theory
    review 3 of note 91 measured.
- **Supports.**
  - The 34 sampled families are "outstanding", with the reason given.
  - The 124 anchors are enumerated over their one instance.
  - `check.py --stage translate` exits 1 with exactly 29 findings, all
    outstanding supports of kept sampled families, and nothing else. An
    uncovered obligation is reported, not passed.
- **Layouts.** Each family gets one candidate, the figure layout (the
  TRANSLATE.md §1 convention), and it is selected.

## Findings

**R4-1. Commit keys collide inside suppositions, so the record drops
commits and overwrites some with another step's (rule 14).**

- `record()` writes `commits[problem][trace][step id]`. Step ids are
  reused inside a supposition's scope: s1, s2 and so on appear again in
  each branch.
- `contexts()` gives 1,215 contexts, but they fall on 1,177 distinct
  keys. 13 keys hold 51 contexts, and in 12 of those keys the steps have
  different results. The later write wins.
- The record's 1,168 commits are therefore 1,177 keys less the 9 `g.point`
  commits. So 38 contexts have no commit of their own.
- In a kept family, `cop1889_2` (equiangular_is_equilateral) trace 0 has
  9 colliding keys, s1 to s9, holding 43 contexts. Two examples:
  - At `s3`, the stored commit is a nested `fig.same_angle`'s, not the
    `ax.not_unequal` step's.
  - At `s1`, the stored commit is the top-level supposition's. The four
    nested `c.I3.on` steps have no commit.
- The kit reads `commits[problem][trace][id]`, so it would pose those
  steps with the wrong responses and the wrong `right`.
- Today this is hidden only because `compile_items` refuses a suppose
  step ("not compiled yet", note 56 §5).
- The record is what the selection and the kit trust. A record that
  writes one step's responses under another step's name does not "name
  the binding, display, move or route" (rule 14).
- **For a pass:** key each commit by its scope path as well as its id, or
  by another key unique within a trace, and have the kit read the same
  key. The record then carries one commit per context: 1,215 less the
  refused type's.

**R4-2. The look: method-decision chips show internal identifiers (G13,
TRANSLATE.md §5 "an option by what it says").**

- The kit's `face` gives an option-chip its words only when the option is
  "same" or "opposite", or is a card in `conventions.faces`. Otherwise it
  gives none, and the renderer shows the raw value.
- The method decision's options take 18 distinct values in the record.
  Only 2 (I.16, I.17) have a face.
- The other 16 are identifiers such as `I.1_and_I.8`,
  `parallel_through_C`, `produce_AB` and `equal_and_parallel`. The end
  screenshot below shows one as the committed chip.
- **For a pass:** give each method option words a player can read, from a
  sourced wording. The chosen input is the trace's method name or the
  method's statement. Then `face` returns them.

**R4-3 (minor, W-records).** Some entries still describe the stage before
the record existed.

- **owners.json.** The `book1-translate` entry still says `"status":
  "partial"`. Its note says "the record (translation.json …) is not"
  built. Its `files` lists neither `tools/record.py` nor the kit.
- **TRANSLATE.md §5.** It still says the kit "is committed … once Book
  I's `translation.json` exists".

## What I saw

I compiled one kept family that has free commits, `square_on_diagonal`,
with `compile_items.ts --family` and the committed kit. I rendered it with
`preview.ts`. In review 3 this family's preview was refused by R3-1.

![The item as posed: the goal, the figure with the given segment, the operand strip, the point-maker and tool tray, and the card shelf in its own column beside the figure](img/book1-translate-review-4-start.png)

The goal sentence is on top. The figure has the given segment, with room
around it. The card shelf now runs in its own scrolling column to the
right of the figure, so the figure stays in view while choosing a card.
No option chip is shown at the start, so nothing names a point before it
is made. Below the strip are the point-maker and the three tool cards.

![The item after its worked example: the figure with the constructed points, lines and circle; fact-cards in the side column, with the committed method chip among them](img/book1-translate-review-4-end.png)

After the worked example, the figure is redrawn to fit the constructed
points: the circle, the square and the equilateral point above it. The
side column holds the products as fact-cards, which read as sentences.
Among them is the committed method chip, which reads `I.1_and_I.8`. One
produced line runs off the bottom of the figure, as a produced line does.

## Would I be proud of it?

No, but it is close.

- **What is fixed.** The two things review 3 could not accept are fixed:
  - the shelf sits beside the figure;
  - chips appear only at their decision.
- **What is not.** A player choosing how to go about the problem is shown
  `parallel_through_C` or `I.1_and_I.8`. Those are names from the
  worked-solution files, not words. Once R4-2 gives those options their
  words, this would be a Yes.

## For other tools (not findings here)

- **The item compiler.**
  - `compile_items.ts` over the whole record refuses 125 of 158 problems.
  - 124 of them are written anchors, refused because "family … declares
    no requested result in domain/families.json". The compiler reads goals
    only from `families.json`, and anchors live in `anchor_families.json`.
  - The 125th is `cop1889_2`, refused at its suppose step (note 56 §5). So
    "compile_items --family compiles every kept family" holds for 28 of
    the 29 kept sampled families.
- **Free commits.** Note 91 rule 2 keeps them unscored. Neither the kit
  nor `compile.ts` reads the record's `free` mark yet.

## Still open

- **Supports.** The cell proofs over the real ranges (resolution of
  problem 38 §6) are the stage's remaining obligation. They are recorded
  as outstanding, and the check names them.

## For a pass

1. **R4-1:** one commit per context, keyed uniquely, with the kit reading
   the same key.
2. **R4-2:** method options with words, and a look that is a Yes.
3. **R4-3:** owners.json and TRANSLATE.md §5 brought up to date.
