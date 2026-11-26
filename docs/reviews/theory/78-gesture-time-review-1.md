# Theory review: note 78, the time a gesture takes, in choosing drag or entry (review 1)

**Verdict: fail.** The question is real and the measurements are right,
but the time comparison that decides grade 4 omits an operator, uses a
second commit-time model beside the one the repo already declares, and
decides with adult values the note itself says must be sourced for the
user population. Reviewer: the "Review skill-per-decision and drag-speed
rules" thread, which did not write note 78 (CLAUDE.md rule 3,
workflow-correction.md W8). Reviewed at `379a2fd`
([note 78](../../theory/78-gesture-time-in-template-selection-resolution.md)).
No tool records reviews of theory notes, so this file is the record.

F1 to F4 must be answered before adoption; F5 to F7 are corrections.

## What was checked against what

- The note against note 15 §7.18 rules 6, 8, 9 and 11; the resolution of
  problem 38 §§3 and 5; note 38's H1 and C1–C5; the decision of
  2026-11-24 "Skill tests use declarative dragging by default"; note 44's
  resolution (features of a commit).
- The measurements against `content/grade4/procedure/translation.json`,
  `content/grade4/TRANSLATE.md` §1 and `content/grade4/procedure/durations.json`.
- KLM's operators against Card, Moran & Newell (1980, 1983) as tabulated
  in the Keystroke-level model article (K .08 to 1.20 s with .28 for the
  average non-secretary typist, P 1.1, B 0.1, H 0.4, M 1.35). Landauer &
  Nachbar (1985) could not be retrieved past its bibliographic record, so
  the range of menu sizes it tested was not checked (F4).

## What holds

- 214 step types; 47 take `number-board`, a board of the detents 0..434
  in 29 × 15 cells of 44 px; the number-field's language is every whole
  number of at most 7 digits, so its e (0.999999) exceeds the board's
  (1 − 1/435 ≈ 0.9977). Rule 11 ranks "most types assigned a drag" before
  e, so the board wins on the drag count. All confirmed.
- Rule 11 and C1–C5 contain no time term; the course is planned in study
  minutes (§7.6, note 44, the game's day). So the question is well posed.
- The drag operator sum M + P + B + P + B = 3.75 s is KLM's, and matches
  `durations.json`'s `commit:drag`.

## Findings

**F1 (the field's time omits homing or focusing; the grade 4 conclusion
does not follow). Must fix.** The field is modelled as M + (c+1)K "with
the field focused". The instrument is a mouse-driven canvas
(TRANSLATE.md §1: "A desktop window and a mouse"), and every other commit
on an item is a drag, so a typed commit needs at least KLM's H (0.40 s,
hand from mouse to keyboard), and the repo's own duration model charges
M + P + BB + (n+1)K for an entry (pointing at the field to focus it). For
a two-digit result at K = 1.20: M + H + 3K = 5.35 s, or M + P + BB + 3K =
6.25 s, both above the board's 5.07 s. So "the field is faster across
KLM's whole range of K" is false once the omitted operator is included,
and §5's "it decides the board question for grade 4 … with any K in KLM's
range" does not hold: the board, like the chips, turns on K.

**F2 (two live time models). Must fix.** `durations.json` (the durations
stage, note 44) already declares a KLM model for `commit:drag` and
`commit:entry`, from Card, Moran & Newell and Kieras (1993), as ranges
(M .6–1.35, P .8–1.5, K .12–1.2) and with the focusing term. Note 78 rule
1 has the instrument declare a second model with point values and a
different entry formula, and does not mention the first. CLAUDE.md:
never leave two live versions. The rule should use the one declared
model, and say how a comparison is decided when the model gives ranges
(over the whole box the board and the field overlap: field 0.96–6.65 s,
board about 3.7–5.9 s at b = 0.15).

**F3 (population). Must fix.** Rule 1 requires the operators "sourced
for the instrument's user population", and §5 says the chips depend on K
for 9- to 10-year-olds, which "must be sourced". The board verdict uses
KLM's adult range instead. KLM's slowest K (1.20 s, "worst typist,
unfamiliar with the keyboard") is an adult value; nothing shows a
fourth-grader's K for digits on a keyboard is inside it. The board needs
the same sourced value as the chips.

**F4 (the locate term is unsourced). Must fix.** The note prescribes b as
"declared" and then uses b = 0.15 s per bit with no source, and applies a
log₂ m law to m = 435 targets on a two-dimensional grid. Hick (1952) and
Hyman (1953) measured choice reaction among small sets of stimuli; the
note cites Landauer & Nachbar (1985) for ordered numeric menus, but did
not show that its law was measured near 435 alternatives or on a grid
(this review could not retrieve the paper to check). Source b and the
range the law was fitted on, or bound the term another way.

**F5 ("equivalently, N per type" is not equivalent).** Rule 9's N is an
instrument convention (rule 6, which "contains no list of types"). Rule 2
is a per-type, per-commit comparison (it depends on the digit count c at
each commit) with an "or its e is larger" disjunct that no bound on m
expresses. Drop "equivalently" or state the rule as a new feasibility
condition in rule 11, and say it is one.

**F6 (the device is not declared enough to apply the rule).** The
number-field's editor is "keypad 0-9, backspace, enter" and the declared
device is a mouse. If the keypad is on screen, each digit is a pointed
click (P + BB ≈ 1.3 s in KLM's units), and a two-digit entry is
M + 3(P + BB) ≈ 5.25 s, again above the board. Rule 1 should require the
instrument to declare which keys are physical, since K and P + BB differ
by a factor of four or more.

**F7 (say what changes in problem 38's resolution).** Adding a time
condition changes the feasible set the resolution's §5 optimum is taken
over, under criteria C1–C5 that contain no time. That is admissible as a
declared instrument convention (rule 6, C1), but the note should say that
it adds a constraint rather than reading one out of the existing text,
and should cite H1 and the 2026-11-24 decision (drag by default, whose
own wording kept typing "where the answer is a number"), since the rule
narrows that default.

## What a passing version needs

The dominance argument of §3 is sound wherever time and e both favour
the field. A passing note keeps rule 2's idea, takes the time model from
the declared durations box (F2) with the operators the declared device
needs (F1, F6), sourced for the population (F3, F4), and states the
decision rule for overlapping ranges. Whether the grade 4 board survives
is then computed, not asserted.
