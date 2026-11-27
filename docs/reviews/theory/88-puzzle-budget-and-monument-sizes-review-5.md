# Theory review: note 88 §§4a–4b, Anthony's answer and a fixed level count (review 5)

**Verdict: pass, with three corrections that change no rule.** §4a's
one-return tail, the new a_p and the feasibility statement are right.
§4b's fixed ℓ_max = 12 removes the breakpoints from Prop. 4, and its
monotone outer iteration stands. Three corrections:

- the text lists a monument as a possible last purchase, which with
  monument puzzles always refuses;
- (d)'s reading of "mastering" should be stated;
- the bisection on d presumes a monotonicity that the calculation should
  check, as Prop. 4 checks its own.

Reviewer: the thread that wrote reviews 1 to 4 of note 88 (CLAUDE.md
rule 3, workflow-correction.md W8). Reviewed at `8e9832a`
([note 88](../../theory/88-puzzle-budget-and-monument-sizes-resolution.md)).
No tool records reviews of theory notes, so this file is the record.

## What was checked against what

- §§4a and 4b against Anthony's 00:31 and 00:33 words
  (`docs/vision/anthony-in-his-own-words.md` §6), his 00:20 and 22:20
  words, note 85 (Rule S, Rule M, §2), note 76 (§4 item 6, Prop. 9: a
  monument is a puzzle site), and §4's Prop. 4.
- The tail algebra and the feasibility bounds, by hand.

## What holds

- **The one-return tail.** A purchase made by the first return after
  completion cannot be told apart from one made at completion, because
  the game runs on the day lattice (§2 item 4). This reconciles 00:20's
  "approximately" with 22:20's "exactly", and it is the shortest tail
  that lets a late puzzle matter.
- **(b) with the tail.** The leave-one-out member is short
  B̄_p·I_p·X_c at t_c, plus the reference's tail purchases δ₋·X_c·F_max,
  at income X_c(F_max − B̄_p). w_p > h gives B̄_p(I_p + h) ≥ (h − δ₋)F_max,
  so a_p = (h − δ₋)/(I_p + h) and F_max = 1/(1 − Σa_p). At I_p = 0,
  a_p = 6/7, so one late puzzle no longer makes F_max unbounded. Right.
- **Feasibility, stated honestly.** A late puzzle takes about 6/7 of the
  share. Early puzzles with I_p of 50 to 100 days take about 0.06 to 0.1
  each. So one late puzzle leaves room for only one or two others. The
  note says this, refuses with the list, and names the question
  (how long a tail) that would relax it.
- **(d) by construction.** Every building, and its whole line, comes only
  from a lesson, and monuments open by units. So a player missing a
  skill cannot buy everything, at any wait.
- **ℓ_max = 12 as a content input.** Levels are authored flourishes, so
  their number is a chosen content input under rule 12, like a puzzle.
  Anthony's "about a dozen" is the source. With ℓ_max fixed, (c) gives
  k = F_max^(1/11). F*(k) rises with k because I_p falls, so
  k_{j+1} = F*(k_j)^(1/11) from 1 rises to the least fixed point, with no
  breakpoints. The no-puzzle case is reported.
- **O1 for the reference needs d ≤ δ₋, and it is reported.** At the
  reference's pace (λ₊ = 1 over about 200 days), review 2's toy reached
  10 levels at one day each with k = 2, and 8 at k = 1.2. So twelve
  levels need d below a day, and O1 holds there. That direction is the
  common case, and the report covers the other.

## Corrections

**ZZ1 (a monument cannot be the last purchase).** §4a: "the last purchase
(the last monument, or the last levels) is priced so that the
reference's cumulative coins reach the total price at t_c + δ₋". A
monument is a puzzle site (note 76 Prop. 9), and its puzzles count from
its purchase on the reference path (§1, note 85 Rule M). A monument
bought in the tail opens its puzzles at or after t_c + δ₋, so leaving one
of them out cannot block a purchase that is already made. a_p reaches 1,
and the calculation refuses for any such content. More broadly, the
last monument's puzzles use the one late-puzzle slot that the
feasibility bound allows. State that the last purchases are levels, and
that Rule M must place the last monument early enough for its puzzles
to meet (b). Otherwise the stated option is one the construction always
refuses.

**ZZ2 (say how "mastering" is read in (d)).** (d) reads "mastering every
skill but one" as "missing one skill", that is, its lesson never passed.
In a mastery-learning game a passed lesson is a mastered unit, so that
is a fair reading. But a player can pass every lesson and later let one
unit lapse. That player has every building, and its lapsed unit only
lowers m_i. (d) as built does not cover them, and a 1/n share cannot
(the note's "stronger reading"). Say which reading is taken and why.

**ZZ3 (the bisection on d presumes monotonicity).** "A larger d delays
every purchase, so d is found by bisection." Prices are d·Y_ref(t_ℓ),
taken when the reference first needs a level. A larger d moves t_ℓ
later, when more buildings exist, so a price rises by more than d's
ratio. The finish time is very likely increasing in d, but this is
asserted, not shown. As Prop. 4 does for its iterations, have the
calculation check that the finish time is monotone over its bracket, and
refuse otherwise.

## Common-sense look

- **A strong puzzler.** A level about every day, every puzzle worth
  having, and the last purchase made on the first return after the
  content ends. Good.
- **A capstone puzzle.** If one opens at the end, the rules make it carry
  about six sevenths of final income, multiplying income about sevenfold
  for the tail return. Levels each add about 19% (k = 7^(1/11)). That is
  strange to look at, a puzzle worth more than the rest of the town on
  its last day. But it is exactly what Anthony's 00:31 answer implies
  with a one-return tail, and the note says so, with the question that
  would soften it.
- **A player who skips one puzzle.** Blocked from finishing for more than
  a week after the content, as Anthony asked.
- **A player missing a skill.** Cannot finish at all, as Anthony asked.
- **Late levels.** Small, bought for completion. Anthony said that is
  fine.

## The rule

§§4a and 4b can be carried into `docs/decisions.md` with ZZ1 to ZZ3
written in: the tail, a_p = (h − δ₋)/(I_p + h), the feasibility refusal,
(d) by construction, ℓ_max = 12 as content, d computed, and k from the
monotone iteration. Open: the tail's length if content is infeasible,
and the monument share (§2).
