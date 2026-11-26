# Theory review: note 78, the time a gesture takes, in choosing drag or entry (review 2)

**Verdict: fail.** Review 1's findings F1 to F7 are resolved. But the
note's conclusion for grade 4 is not what its own rule gives: under the
declared durations box, rule 2 can never remove the board, or any drag
of the instrument, and two of the three inputs the note says decide it
cannot change that (M1). The note leaves undetermined a verdict the
declared sources already settle, and misnames what is still open.
Reviewer: a thread that wrote neither note 78 nor review 1 (CLAUDE.md
rule 3, workflow-correction.md W8). Reviewed at `206749e`
([note 78](../../theory/78-gesture-time-in-template-selection-resolution.md)).
No tool records reviews of theory notes, so this file is the record.

M1 must be answered before adoption; M2 to M5 are corrections.

## What was checked against what

- The note against note 15 §7.18 rules 6, 8, 9 and 11; the resolution of
  problem 38 §§3 and 5 (its priorities are "declared design
  conventions"); note 38 C1–C5 and H1; the decision of 2026-11-24 "Skill
  tests use declarative dragging by default"; note 44's durations box as
  declared in `content/grade4/procedure/durations.json` (box in minutes,
  formulas and sources).
- The measurements against `content/grade4/procedure/translation.json`
  (214 types; 47 `number-board`, 111 `option-drop`, 19 `number-field`),
  `content/grade4/TRANSLATE.md` §1 (desktop window and mouse; board
  29 × 15 at 44 px; field templates "typed, committed with enter") and
  the field editors in `translate.py` ("keypad 0-9, backspace, enter",
  which does not say physical or on screen).
- The cited literature: KLM operators as `durations.json` states them
  from Card, Moran & Newell (1980, 1983) and Kieras (1993) (M 0.6–1.35 s,
  P 0.8–1.5 s, B 0.1 s, K 0.12–1.2 s, 1.2 s being "worst typist,
  unfamiliar with keyboard"); Hick (1952) and Hyman (1953) as choice
  reaction among at most about ten stimuli, as the note says.

## Review 1's findings

| Finding | Status | Where |
|---|---|---|
| F1 entry omitted pointing at the field | Resolved | §2 uses the box's entry formula with P + BB; the intervals now overlap and the note no longer claims the field is faster |
| F2 a second time model | Resolved | §1 and rule 1 use the durations box and declare no second model |
| F3 adult K used for children | Resolved | Listed as an undeclared input, not used (but see M4) |
| F4 unsourced locate term | Resolved | b = 0.15 s withdrawn; the term is an open input |
| F5 "equivalently, N per type" | Resolved | Rule 2 is a new feasibility condition in rule 11, said to be one |
| F6 physical keys | Resolved | Rule 1 requires the instrument to declare them |
| F7 what changes in problem 38's resolution | Resolved | §3 says the condition is added, not read out, and cites H1 and the 2026-11-24 decision |

Numbers in §2 reproduce: board drag 2.4 to 4.55 s (box
`commit:drag` 0.04 to 0.0758 min); field high M + P + BB + 3K = 6.65 s;
on-screen keypad M + 3(P + BB) = 3.6 to 6.45 s. One slip (M3).

## What holds

- The question is real: rule 11 and C1–C5 price no time, and study is
  planned in minutes.
- §3's dominance argument: where the field separates at least as well
  and is faster for every admissible operator value, preferring the drag
  serves no criterion the drag default exists for. Rule 2 is sound: it
  never removes a drag that is not dominated.

## Findings

**M1 (the box already decides rule 2 for grade 4; two of the three
"deciding" inputs cannot change it). Must fix.** Rule 2 removes a drag
only when the entry template's upper time bound is below the drag's
lower bound. Under the declared box the drag's lower bound is
M + P + B + P + B at the low ends, 2.4 s, plus `extra_options` whose low
end is 0. The entry's upper bound for a response of n characters is
M + P + BB + (n+1)K at the high ends: 1.35 + 1.5 + 0.2 + (n+1)·1.2,
at least 5.45 s for n = 1. So:

- rule 2 cannot fire for the board, or for any drag template of the
  instrument against any field, under the declared box;
- input 1 (a sourced K for 9- to 10-year-olds) cannot make it fire: the
  field's upper bound is at least M + P + BB = 3.05 s even at K = 0, and
  a population source for children will not put the slowest child below
  KLM's adult worst typist, so it can only raise the field side;
- input 2 (physical or on-screen keys) cannot make it fire: the
  on-screen reading gives an upper bound of at least
  M + 2(P + BB) = 4.75 s.

Only input 3 can: a locate term whose lower bound, over the whole
population including the fastest practised player, exceeds
0.65 + (n+1)K_hi s (3.05 s for a one-digit commit and 4.25 s for two
digits at K_hi = 1.2). The declared model is KLM, which predicts
practised, error-free time (the note's own residual), and the box
declares the low end of option search as 0. So the sources settle the
verdict today: the board stays feasible under rule 2. §2 answers a
different question ("is the board slower than the field?"), which is
undetermined and does not matter to the rule; §5 says the rule "changes
nothing until inputs 1–3 of §2 are declared", which implies declaring 1
and 2 could change it. Say instead: under the declared box rule 2 keeps
every drag; the only input that could change that for a drag is a
sourced lower bound on locating one destination among m, and give the
threshold it would have to exceed. That also shows rule 2's content is
entirely a locate-term rule under KLM, which the note should say
plainly.

**M2 (shared operators). Correction.** Rule 2 compares the two
templates' intervals as if M and K were drawn independently for each.
They are the same player's: M enters both once and cancels, and K is a
property of the player. The exact dominance test is that
t_entry(θ) < t_drag(θ) for every operator vector θ in the box, with the
player's operators shared and only P varying by target. Interval
disjointness implies it but is not implied by it, so the rule as written
removes fewer drags than the declared model supports. It does not change
M1: with shared operators the board is dominated only if the locate term
exceeds P_f + (n+1)K − P₁ − P₂ at its worst, 3.5 s for two digits.

**M3 (the field's low end). Correction.** §2 gives the two-digit
number-field low as 0.84 s, "M + K + K". That is the box's
template-wide low (one character and Enter). For a two-digit response
rule 2's own instruction ("with that commit's response length") gives
M + 3K = 0.96 s, as review 1 had. Separately, §1's e ≈ 0.999999 for a
language of every whole number of at most 7 digits is 1 − 10⁻⁷ ≈
0.9999999 (review 1 repeated the same figure). Neither changes a
conclusion.

**M4 (the box claims to cover the players). Correction.**
`durations.json` sources `speed = [1, 1]` with "player variation is
already in the box (typist and reader ranges)". So the declared model
does declare K for this instrument's players: KLM's adult range. Input 1
is therefore not undeclared; it is declared from an adult source with an
unsourced claim that it covers 9- to 10-year-olds. The note should say
so, and record that gap against the durations box (its tool's queue in
`procedure/owners.json`) rather than leave the box's claim and the note's
contradicting each other. By M1 it does not affect rule 2.

**M5 (where the condition joins). Correction.** §3 calls rule 2
admissible "as a declared instrument convention under rule 6 and C1".
Rule 6 lists properties of the instrument (carriers, templates, laws,
bounds). Rule 2 is a selection criterion between templates; the
resolution of problem 38 §5 says its priorities "are declared design
conventions", and that is the text a new feasibility criterion amends.
Cite that, and carry the change into §7.18 rule 11 on adoption.

## What a passing version needs

Keep rule 1 and rule 2 (with M2's shared-operator test). Replace §2's
and §5's conclusion with what the declared box gives: no drag is
dominated, and the one input that could change that is a sourced lower
bound on locating a destination among m, with its threshold. With that,
the question the note leaves open is one narrow, sourceable quantity, not
three.
