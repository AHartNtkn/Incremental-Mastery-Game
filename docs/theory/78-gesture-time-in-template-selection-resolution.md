# 78. The time a gesture takes, in choosing drag or entry

**Status:** research (Claude, 2026-11-26); revised after [review 1](../reviews/theory/78-gesture-time-review-1.md) (fail: F1–F7). The proposed rule in §4 awaits re-review before it is adopted (CLAUDE.md rule 3). Governs: which step types may take a drag template (note 15 §7.18 rules 6, 9, 11); which inputs of the declared commit-time model decide it. Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

2026-11-26. Claude's research. Procedure only.

**The question.** §7.18 rule 11 (resolution of problem 38, §5) selects
each step type's template by, in order: feasibility; fewest auxiliary
families; **most types assigned a drag**; fewest types needing fields;
largest least evidence e; fewest medium commits; fewest visible
sentences; cheapest certification. Nothing in it, or in note 38's
criteria C1–C5, prices the time a commit takes. Should time constrain
which templates are feasible?

Measured on main, 2026-11-26 (`content/grade4/procedure/translation.json`,
`TRANSLATE.md` §1): of 214 grade 4 step types, 47 take the `number-board`
drag, the detents 0 to 434 in a 29 × 15 grid of 44 px cells. Each could
instead take a `number-field`, whose language (whole numbers of at most 7
digits) gives e ≈ 0.999999 against the board's 1 − 1/435 ≈ 0.9977. The
board wins only because the drag count is ranked before e.

## 1. What the texts already fix

- **§7.18 rule 6**: the instrument declares its conventions (carriers,
  templates, editors, laws, bounds), with no list of types. **Rule 9**:
  bounds ε, N, d on a drag. **Rule 11**: the order above.
- **Decision 2026-11-24, "Skill tests use declarative dragging by
  default"**, and note 38 H1: drag is the default; its own wording kept
  typing "where the answer is a number".
- **The declared commit-time model.** The durations stage (note 44,
  `content/grade4/procedure/durations.json`) already declares, from Card,
  Moran & Newell (1980, 1983) and Kieras (1993), the box
  `commit:drag` = M + P + B + P + B and `commit:entry` from M + K + K up to
  M + P + BB + (n+1)K, with M 0.6–1.35 s, P 0.8–1.5 s, B 0.1 s and K
  0.12–1.2 s, plus `extra_options` (up to one M per option considered).
  This note uses that model and declares no second one (review F2).
- **The course is planned in study minutes** (§7.6 Proposition 8, note
  44, the game's day plan), so time is already the cost unit the
  learning is bought with.

## 2. What the declared model can and cannot decide

For a two-digit result, the declared box gives the number-field
0.84 to 6.65 s (M + K + K up to M + P + BB + 3K at K = 1.2) and the
board drag 2.4 to 4.6 s before any cost of finding the target. The two
intervals overlap, so the model as declared cannot say which is faster
(review F1: the earlier comparison left out pointing at the field, which
the declared entry model includes).

Three inputs decide it, and none is declared for this instrument's user:

1. **K for 9- to 10-year-olds** typing digits on the declared device.
   KLM's 1.2 s is an adult value ("worst typist, unfamiliar with the
   keyboard"); nothing shows a fourth-grader is inside KLM's range (F3).
2. **Which keys are physical** (F6). The number-field's editor is
   "keypad 0-9, backspace, enter" on a mouse-driven canvas. If the keypad
   is on screen, each digit is P + BB, not K, and a two-digit entry costs
   M + 3(P + BB), 3.6 to 6.45 s.
3. **The cost of locating one detent among m.** The declared drag box has
   no term growing with the number of destinations; `extra_options`
   charges up to one M per option considered, which on 435 detents is
   unbounded in practice. Choice-time laws (Hick 1952; Hyman 1953) were
   fitted on small stimulus sets; no source in the repo covers an ordered
   two-dimensional grid of 435 numbers (F4). The earlier b = 0.15 s per
   bit is withdrawn.

So whether the board is slower than the field for grade 4 is **not
determined** by what is declared. The note does not assert it.

## 3. When a drag is dominated

Where, at a commit, the field's e is at least the drag's and the field's
whole time interval lies below the drag's whole interval under the
declared model, the drag costs the learner more of the study budget and
separates less. Preferring it does not serve the drag default, which
exists to make tasks hands-on, not slower (§1). Where the intervals
overlap, nothing is shown and the default stands.

This adds a constraint to rule 11's feasible set. It is not read out of
the existing text: C1–C5 contain no time (F7). It is admissible as a
declared instrument convention under rule 6 and C1, since it is computed
from declared operators without learner data. It narrows the 2026-11-24
default only where dominance is shown.

## 4. Rule (proposed)

1. The instrument declares which inputs are physical keys and which are
   on-screen targets, and the commit-time model is the durations stage's
   box, with operators sourced for the instrument's user population where
   a population source exists, and a sourced locate term for any template
   whose destinations number more than the options a choice-time source
   covers (F3, F4, F6).
2. **New feasibility condition in rule 11** (not a bound N under rule 9,
   F5): a drag template is infeasible at a step type when, at every
   required commit of every instance, the type's entry template has e at
   least the drag's and an upper time bound below the drag's lower time
   bound, both from the declared box with that commit's response length.
3. Rule 11's ordering is otherwise unchanged and runs on the feasible
   templates.

## 5. What this leaves

For grade 4 the rule changes nothing until inputs 1–3 of §2 are
declared from sources, because the intervals overlap. Those inputs belong
to the instrument (grade4-tools, `TRANSLATE.md` §1) and the durations box
(durations stage). Once declared, the record stage (`tools/translate.py`),
which already counts responses at every commit, can apply rule 2.

Residual: KLM predicts error-free practised time, not a learner's first
meeting with a layout. It says nothing about whether a layout shows the
structure a method works on, such as columns for column addition. That is
§7.18 rule 10's initial layout, left to the translation review.
