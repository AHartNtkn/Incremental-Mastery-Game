# Tool review: `book1-translate` (review 1)

**Verdict: fail.** Reviewer: "Review the item, gates and graph tools"
(owners.json). Builder: "Build teaching interfaces for each skill". Build:
`2dd8ab4d` (the `types` stage, `tools/translate.py`, `TRANSLATE.md`),
reviewed on main at `0e06a4dc`.

Judged against note 15 §7.18 (rules 6–9 and 14, and the G14 clause "the
record never overstating e"), the resolution of problem 38 §3 (tests 1–4,
evidence (a), existence (b)), note 69 §§4–5,
`docs/workflow-correction.md` (W1–W11) and note 87. The tool's contract is
`content/euclid-book1/TRANSLATE.md` §§1–2 and §5. Under rule 10 this
review names no Book I content: sites are given as counts and by gesture,
and the site lists went to the builder directly.

Every experiment used scratch scripts outside the repository. They import
`tools/translate.py` and call its own `contexts`, `counts`, `places` and
`responses`. No repository file was changed.

## What was checked and holds

- **The stage reproduces.** `pipeline.py status euclid-book1` shows
  `types` as current. A rerun with `--out` to a scratch file is
  byte-identical to the stored `translation_types.json`. It reports 81
  step types over 1,215 commits, and the point gesture as the one type
  with no candidate where e > 0. These are the builder's figures.
- **The declared inputs are complete.** `translate.py` reads the bank,
  `families.json` and `anchor_families.json`. It imports `trace.py`
  (which loads `productions.py`), `menus.py` and `construct.py`. All of
  these are declared inputs of the stage.
- **The preview reproduces.** For the first family the builder named,
  `--preview` writes 11 step types and 27 commits, and every commit's
  `right` is among its `listed` responses.
- **What follows the text.**
  - The conventions are published as data before any candidate, and list
    no step types (rule 6).
  - Every commit of every stored trace is a context, including those in a
    supposition's scope (rule 8).
  - A typed field is made ineligible where the step's act is a citation,
    and the reason is recorded.
  - Cite m counts every card on every legal binding (note 69 §4 rule 4).
  - The tool selects nothing. Selection is left to `check.py` (rule 11).
  - The point gesture's gap is reported, not hidden. Where the trace takes
    a point anywhere, every place is a right response, so e = 0 (resolution
    §3: no rule gives positive evidence for a step whose one response is
    always accepted).

## Findings

**F1. The published blind law is not the law e is computed under (rule
6, rule 8).**

- `conventions.blind_law` in `translation_types.json` reads "at the step's
  own binding until the item compiler offers every legal binding". The
  module docstring says the same: "m here counts the template's responses
  at the step's own binding".
- `cite_counts` counts m over every legal binding. So does TRANSLATE.md §1.
- Rule 8 computes e "under the declared laws", so the declared law decides
  the value. The two readings give different values. 13 cite types have
  recorded e between 0.9937 and 0.99999, but `e_at_binding` = 0. That is e
  under the published wording, and it is a different sign.
- For a pass: publish the law that is computed, and keep the residual
  (items compiled on the trace binding) beside it, as TRANSLATE.md §1
  already does.

**F2. a leaves out correct acts, so e is overstated (rule 8, note 69 §4
rule 2, G14).**

- Note 69 §4 rule 2: an act is correct when it equals an enabled step of
  any alive method. The resolution's W is every successful alternative at
  h.
- The tool counts only acts that make this commit's own step. It says
  this is "an upper bound on note 69 §4 rule 2's correct acts, so e is not
  overstated" (TRANSLATE.md §2 and the `cite_counts` docstring).
- Measured as a lower bound, using only later steps of the same trace that
  have the same type, distinct results, and every input and `after`
  predecessor already committed:

  | Type | Sites with another enabled step | Recorded e | e with those acts |
  |---|---|---|---|
  | join gesture | 24 of 71 | 0.6667 | 0.3333 |
  | produce gesture | 7 of 21 | 0.9167 | 0.75 |

  At the worst join site, two of the three pairs are correct.
- For cite, 700 of 989 top-level sites have more than one enabled cite
  step, with up to 42. Each one is correct in cite's response space.
- Other alive methods can only add to a.
- For a pass: count W at h as every response that is an enabled step of
  an alive method, or prove the upper-bound claim and state its condition.

**F3. place-on's responses miss the step at 7 commits, and `max(1, a)`
records a = 1 where the count was 0 (rule 9, resolution §3(b)).**

- **Mark gesture.** 4 of 18 commits mark where a circle meets a ray.
  `crossings()` computes only crossings of two straight objects, although
  the published snap says "a crossing taking precedence". At those 4
  commits the nearest place is 7–11 px from the step's point. The a of 2–3
  counts samples on the circle that `_mark_check` refuses, because they are
  not on both objects. The recorded e = 0.94 for the mark gesture comes
  from a response set that cannot make these steps.
- **Point gesture.** 3 commits take a point on a ray beyond the drawn
  reach, which ends 320 px past the far end. The nearest place is
  26, 136 and 232 px away. `place_counts` counts 0 places and records 1.
- **Point gesture, a second issue.** At every point-on-an-object commit, a
  counts only places near the trace's own point. `_point_on_check`
  accepts any place on the object, and the tool's own free-point branch
  counts every place. This changes no stored value today, because the
  type's minimum is already 0 at the free point. It will matter once that
  gap is resolved.
- Rule 9 needs 1 ≤ a, with the reachable image covering the required
  outputs. Here the stored e hides a failed coverage.
- For a pass: compute the crossings of every pair of drawn objects, reach
  every required output or record a = 0, and count a by the production.

**F4. The suppose template cannot express the bank's suppositions, but
a = 1 is recorded at every commit (rule 7(a), rule 9).**

- The published effect is "pick one fact-card or the goal-card; its
  contrary is supposed". So one card gives one supposition.
- Of the 5 suppose commits, 4 are two pairs. Each pair takes the same
  input card and supposes two different things. At least two of these
  commits have no response that makes the step.
- `counts` returns a = 1 without checking any response.
- At all 5 commits the preview's `right` (the step's result) is not among
  its `listed` responses (cards and "goal"). The drafted kit (§5) would
  then give no product for any response.
- For a pass: derive the template's responses and their products, count
  a from them, and record e ≤ 0 or ineligible where none makes the step.

**F5 (minor, preview).** `state` lists the empty set `[]` among its
responses, but the published language is the non-empty sets.

**F6 (W3).** The tool covers two stages, and only `types` has run. The
`translate` stage (the record, layouts, certificates and the joint
selection) has no tool, and owners.json says `partial`. This is stated,
not hidden.

## What the tool refuses in practice

- The stage writes its output on every run. A type with no candidate where
  e > 0 is data, and the refusal belongs to the selection.
- An unknown step type, or a template with no response rule, raises an
  exception and writes nothing.
- F2–F4 matter because what this stage records is what the selection
  trusts. `check.py --stage translate` checks that the recorded evidence
  is positive (§7.18, "Enforced in code"). It cannot see an overstated a.

## For a pass

1. F1: publish the computed blind law.
2. F2: count every enabled correct act in a, or prove the bound.
3. F3: crossings with circles, coverage of every required point, and no
   `max(1, ·)` over a count of 0.
4. F4: suppose responses and their products derived, and a counted from
   them.
5. F6: the `translate` stage built and run through `pipeline.py`.
