# 88. The puzzle budget, the level factor and monument sizes, from the objectives

**Now:** Superseded by note 161 (2026-12-08 index correction): computed on the reference player, which is removed. The status below is the note's history.

**Status:** resolution, §§4–4d adopted (Claude, 2026-11-27; §4d review 8 passed; §4e review 14 passed after review 13 failed; §4c's Rule M″ from the project lead's 01:09 answer adopted after review 12 passed (AH1–AH3 applied) and review 11 failed, review 10 passed after review 9 failed,
review 7 passed after review 6 failed; §§4a–4b review 5 passed, §4 review 4 passed,
decision 2026-11-27 "Coin budget and level factor from the completion,
leave-one-out and balance rules"). Reviews 1–3 failed
(`docs/reviews/theory/88-puzzle-budget-and-monument-sizes-review-1.md`
to `…-review-3.md`), and their findings are applied. Result: §4 computes k
and the puzzle budget from the project lead's 2026-11-27 rules by one stated
calculation (Prop. 4), with h = δ₊, the weakest reading. The project lead answered the late-puzzle question (§4a). Monuments hold one
puzzle each and cost one return of the reference's base income, saved for (§4c Rule M″, the project lead 01:09), so §2's monument share and sizes are
withdrawn. §§1–2 are the earlier analysis, and §4 supplies statements 1 and
2 of §2's list. Nothing types a value for any of them (the project lead,
2026-11-26 23:08). Governs: Rule B's budget and split, the level factor
k, monument sizes D_j (note 85).

**The question.** Note 85 left two "stated choices": the puzzle budget
F_max = κ and the monument sizes D_j. It derived k* from the budget. Can
the objectives fix all three, so that every one is computed from the
reference path?

**Inputs.** Note 85 (Props. 1–8, Rules S, B, M, k*); note 11 §1.4 (the
measured quantities β, α, γ) and note 12; note 76 (D1–D5, Prop. 6);
the project lead's requirements as note 85 quotes them.

## 1. The budget: "best" gives a floor, "outsized" is unmeasured

**What the budget does not touch.** Rule S prices levels in income, and
Rule M prices monuments on the reference path, which has F = 1. So O1
and O3, for every member, and D1–D3 and D5 hold for every budget (note
85 Prop. 5, Rule M, §4). D4's weakening for slower members is set by the
last gate τ(ℓ_max) = L_ref(t_c − δ₊), which is independent of the budget
as well.

**Proposition 1.** A larger budget moves no price and opens nothing. It
only raises the income of members who solve puzzles. At a fixed content,
more income can only bring a full ceiling earlier, so it weakly raises
those members' blocking and abundance (note 11's β and α), and it raises
growth γ. The one stated aim it serves is Prop. 3 of note 85, the project lead's
"best upgrades possible": each puzzle at the curated best beats the best
single level at every moment it is open. So the vector pushes the budget down to
the least that meets that aim. ∎

But the project lead asked for more than "best": puzzles should have "an outsized
effect" (22:10). Review 1 (VV3), as review 2 of note 85 (PP1) did, shows
that the least budget makes a late puzzle at the curated best worth about
one level on one building, (k − 1)/n of income. That is not outsized. So
"outsized" sets a floor above Rule B′'s, and no source says how large.

**Rule B′ (the floor from "best").** With c(t) =
(k − 1)·s_max(t) on the reference path, B̄ is the least vector with

  B̄_p ≥ c(t) · (1 + Σ_{q ≠ p, open at t} B̄_q)  for every t and every p open at t.

It is the least fixed point of a monotone map, computed by iterating from
B̄ = 0. A finite one exists iff c(t)·(P(t) − 1) < 1 at every t, with P(t)
the puzzles open at t. Otherwise the construction refuses k. So k has a
computed ceiling, 1 + min_t 1/(s_max(t)·(P(t) − 1)). B_p(g) keeps note
85's log gap form with this B̄_p. Monument puzzles count from their
purchase on the reference path, as in Rule M. Every puzzle then ties the
best level at its tightest moment, which is note 85's k* condition read
the other way. Any budget the outsized requirement fixes must be at least
this, at every puzzle.

## 2. k and the monuments' share are not fixed by the sources

**k (review 1, VV2).** Every coordinate of note 11's vector weakly prefers
a smaller k (§1 and Prop. 1: a smaller k lowers the floor of the budget,
puzzlers' income and growth γ, and Rule S makes non-puzzlers indifferent).
The stated aim that resists it is "always some incentive to build them up
… regardless of what state they might be in" (21:42). Every k > 1 meets
those words, since a level always adds income (note 85 §2). A stronger
reading needs a horizon within which a level must repay its price: its
round, δ₊, the course, or the next monument. No source names one, and
the payback must integrate x_i over the horizon because memory m_i grows
from about 1.55 to 5 within a round late in the course. So the
objectives push k toward 1 with no floor above it. That is A4's first
exit: the objective ties across k.

**φ (review 1, VV1).** Monuments open by units, so members richer than
the reference can buy each one as it opens, and a monument covers almost
none of their returns. Raising φ instead removes L-gated levels, which
are what those members buy ahead with. In review 1's toy the slowest
member's everything-bought share rises from 39% at φ = 0 to 58% at
φ = 0.6, and the monument-wait share stays at 0–1%. So the vector points
to φ → 0, which makes a monument nearly free. ~~That contradicts what
monuments are for, goals bought with coins (note 76, the project lead 19:29).~~
What monuments are for is now §4c's question: one reading of the project lead's
00:43 words gives them no role but their puzzle's place, the other a
saving goal, and the game runs on the first while he is asked (review
10, AF1–AF2).
No source says what a monument's price should achieve (whose saving, for
how long), so the vector gives no interior φ.

**What would fix them.** Four objective statements (the fourth now stated; §4 supplies the first two from the project lead's 2026-11-27 rules), each the kind of
statement the project lead's balance target already is:

1. *How large "outsized" is:* what a puzzle at the curated best should be
   worth, in a measure the game has (for example relative to a lesson's
   pace, or to a day of coins). With it, the budget is the larger of that
   and Rule B′, computed.
2. *The horizon of "an incentive to build up":* within what span a level
   must repay its price. With it, k is the least value that meets it on
   the reference path, computed from the integral of x_i.
3. ~~*What a monument's price is for:* whom it should make save, and for
   how long, in the game's measures. With it, D_j follow on the reference
   path, under Rule M's refusal.~~ Withdrawn (§4c): a monument holds one
   puzzle and is priced by Rule M′ (§4c, Prop. 7).
4. *The longest absence the coin schedule must serve (δ₊).* **Settled
   2026-11-27:** the project lead stated it ("if you can guarantee at least 7
   days, that's better than I would actually ask for",
   the project lead's words (file removed 2026-12-07; see git history) §6), so δ₊ = 7 days is a
   sourced objective. It sets Rule S's gate lead. δ₋ = 1 day is derived: the game plans and stamps practice on
   whole days (decision 2026-11-26 "The game stamps practice on the
   memory model's day lattice"), so a return more often than daily finds
   no new work, and one day is the shortest gap that changes anything.

Each is an objective, not an unknown about a fixed objective, so the
research-ask construction stops at A2 and none is sent. Until they exist
the coin economy has no valid k, budget or monument prices.

## 2a. What idle-game practice says about the four (2026-11-27)

The project lead asked whether these have standard answers in idle and
incremental games. The published design write-ups were read for each.

| Target | What practice does | Why, as stated | Adoptable? |
|---|---|---|---|
| 1. Size of "outsized" | Side-system and prestige multipliers vary widely: milestone ×2 stacks (AdVenture Capitalist), sub-prestige about ×5 (Egg, Inc.), ×16 at 500 generators (Realm Grinder). Prestige currency typically grows as about the square root of a run's earnings (Realm Grinder doubles at 4× earnings; AdVenture Capitalist 3–4×; Cookie Clicker 8×; Egg, Inc. 128×) | No source gives a reason for any size relative to ordinary upgrades | No: the range spans orders of magnitude, with no rule |
| 2. Payback horizon of an upgrade | No source states a payback or return-on-investment target. Cost multipliers of 1.07–1.15 per purchase are common (Clicker Heroes 1.07, Cookie Clicker 1.15) | "The common appearance of the same multipliers across different games suggests that the curves … are balanced and satisfying" (Tuts+). One designer (Guan) picks cost ×1.15 against production ×1.1 "to slow down the rate of progression", with no test data | No: the stated basis is that other games used it, which is convention by trial and error |
| 3. Monument saving time | No source gives a saving-length target for a large purchase. Timed sinks lengthen geometrically (Guan: 20 minutes, 5 hours, 2 days, matching check-ins "once an hour, then a couple times a day, and eventually once a week") | Re-engagement at the player's natural check-in rhythm | Partly: the shape (wait matched to the player's return gap) agrees with note 85's δ₋ pricing, but no length for a big goal |
| 4. Longest absence served | Offline caps range from 2 hours (Egg, Inc.) through 10–24 hours (several idle RPGs, vendor-reported) to none (Clicker Heroes) | Daily check-in retention and simulation cost | No: practice ranges from 2 hours to unlimited, and our principles forbid punishing absence (note 11 §1.4), so a cap is not the same object as δ₊ |

The one structural convention that is well supported, that costs grow
exponentially while production grows more slowly (Pecorella, Part I and
II; Tuts+), is already what Rule S gives: the price ratio exceeds the
production ratio by the town's growth (note 85 Prop. 5). Nothing found
fixes any of the four by an objective. Practice settles them by
convention and playtest, which the project lead has ruled out as a calculation
(2026-11-26 23:08). So §2's first three remain open; the fourth was then stated by the project lead.

Sources: Pecorella, "The Math of Idle Games" Parts I–III
(gamedeveloper.com, 2016) and GDC Europe 2016 "Quest for Progress";
"Numbers Getting Bigger: The Design and Math of Incremental Games"
(code.tutsplus.com); Eric Guan, "Idle Game Design Principles"
(ericguan.substack.com, 2025); "Offline progression in Clicker Heroes"
(blog.clickerheroes.com, 2025); Tideward, "Offline progression"
(vendor page, other games' caps unverified).

## 4. The project lead's three rules (2026-11-27 00:20)

The project lead then stated what sets the puzzle and level rewards
(the project lead's words (file removed 2026-12-07; see git history) §6). Three rules:

- **(a) Completion.** Everything is bought at about the time the content
  is over, and "you generally cannot purchase everything before them, not
  without waiting an exceptionally long period of time".
- **(b) Leave one out.** "If you have a really good score on all but one
  of the puzzles, you should not be able to afford everything in a
  reasonable amount of time, even if you have everything else unlocked."
- **(c) Balance in the limit.** "In the limit of purchasing everything
  and getting a max score on the puzzles", the levels and the puzzles are
  of equal importance, and the number of upgrades enters.

**The scores (review 2, WW4).** (b) makes the player who finishes on
time the one with a really good score on every puzzle, which is later
and more precise than 22:20's "decent scores on all of the problems", so
(b) governs: the completion reference has every open puzzle at the
curated best, B_p = B̄_p. For (c), "max score" is read as the best
attainable score that is known, the curated best. The ideal point g = 0
reaches every metric's best at once and is in general unattainable, so it
is not a score a player gets. The pay beyond the curated best (up to the
ideal-point factor of note 85 §1) stays a bounded reward outside the
balance.

**(c): equal log shares.** With every building at ℓ_max, the levels
multiply every building's output by the same k^(ℓ_max − 1), so in the
limit they act on the whole town, as F does:

  Y = u · Σ_i m_i · k^(ℓ_max − 1) · F_max.

Equal importance is read as equal log shares: removing either factor
divides income by the same amount, and a Shapley split of log Y gives
the same answer. So k^(ℓ_max − 1) = F_max. The level count enters, as
the project lead expected, and his worry about per-building versus town-wide
effects vanishes in the limit, where every building is at the same level.
Memory m_i is not an upgrade and stays out.

**(a): the reference, and what it costs (review 2, WW3).** Rule S's
reference becomes the fastest member following the planner with every
open puzzle at the curated best. Prices p(ℓ) = δ₋·Y_ref(t_ℓ) then include
F_ref(t). Prices still never move with the player's own F (note 85 Prop.
1 holds), but they are set on a reference with puzzles. "Not before
without an exceptionally long wait" is met by the gates: τ(ℓ) on L opens
nothing early, whatever a member's coins.

The reference is no longer the class's lower envelope, so note 85's
guarantees hold only for members at least as rich as it at each content
(puzzles at the curated best or better, any pace):

| Guarantee | Members at least as rich as the reference | A member whose F is below F_ref |
|---|---|---|
| O1 at each daily return (note 85 Prop. 5) | Holds | A level costs F_ref/F_member of its days, so it waits up to that many returns |
| Property I part 1 | Holds | Holds with "by the next daily return" replaced by "within F_ref/F_member returns" |
| Rule M, no post-content tail | Holds | A tail, which each puzzle improvement shortens (note 85 Prop. 2) |

That is the trade the project lead names, "a kind of trade-off between the minor
rewards and the big rewards": a player who leaves puzzles undone buys
levels more slowly through the course and finishes buying late, and the
remedy is a puzzle, not waiting. Each of those waits is shortened by an
action available now, so none is the artificial waiting O1 rules out.

**(b): the budget, given the horizon (corrections XX2, XX3).** Let the
leave-one-out member be the reference with B_p = 0. To first order it
earns B̄_p·X(t) less a day while p is open, so it is short
B̄_p·∫_{o_p}^{t_c} X dt at completion, and afterwards earns
X_c·(F_max − B̄_p) a day. Its wait to buy everything is at least
w_p = B̄_p·I_p/(F_max − B̄_p), with I_p = ∫_{o_p}^{t_c} X dt / X_c. The
true wait is longer, because the member also buys its levels later and
its own X falls behind; so the budget below meets (b) with room to
spare, and is sufficient, not least. (b) asks w_p > h for every p,
that is B̄_p ≥ c_p·(1 + Σ_{q≠p} B̄_q) with c_p = h/I_p. With
a_p = h/(I_p + h), the least solution is

  B̄_p = a_p · F_max,  F_max = 1 / (1 − Σ_p a_p),  if Σ_p a_p < 1.

**The horizon h.** A weekly player meets a wait of up to δ₊ = 7 days at
a single return (the project lead, 00:12), so such a wait is reasonable, and (b)
needs w_p > δ₊: h ≥ δ₊. The budget rises with h, and Prop. 1 (§1)
prefers the least budget, so h = δ₊ is the weakest reading the sources
support (review 3, YY3). Any longer reading of "reasonable" raises the
budget. (a)'s "exceptionally long" is a
different phrase about a different player, and the gates meet it
outright.

**Proposition 4 (the calculation; reviews 2 and 3, WW1, YY1).** The
reference path depends on both unknowns: purchases within a round raise
income, so a round takes about n·δ₋·ln k/(k − 1) days, and puzzles
speed it further. So ℓ_max = ℓ_max(k, F) and I_p = I_p(k, F), both
computed by running Rule S on the simulator's reference path. (Review
3's toy gives ℓ_max = 8, 9, 10, 12, 14 for k from 1.2 to 4.) The
conditions are the pair

  F = Φ(k, F) := 1 / (1 − Σ_p h/(I_p(k, F) + h)),  k^(ℓ_max(k, F) − 1) = F.

The calculation solves them in two nested steps.

1. *Inner, F given k.* Iterate F₀ = 1, F_{j+1} = Φ(k, F_j). If Φ is
   increasing in F, which holds when a larger F lowers every I_p, the
   iterates increase to the least fixed point F*(k). The calculation
   does not assume that. It checks that the iterates increase and
   settle within tolerance, and refuses otherwise, or when Σ a_p reaches 1.
2. *Outer, k (amended 2026-11-27: no grid).* (c) asks for the least k
   with k ≥ g(k) := F*(k)^(1/(ℓ_max(k) − 1)), writing ℓ_max(k) for
   ℓ_max(k, F*(k)). On a piece of k where ℓ_max is constant, g is
   increasing when F* is, so the same monotone iteration as the inner
   step finds the least fixed point. The pieces are found as the
   iteration goes:
   - start at k₀ = 1. A course with no puzzles has F* = 1, so g(1) = 1
     and k = 1. The calculation reports that levels then produce nothing,
     and does not return it silently;
   - at k_j, with L = ℓ_max(k_j): if g(k_j) ≤ k_j, stop. The answer is
     k_j, and when g(k_j) < k_j (a jump of ℓ_max overshot equality) the
     calculation reports the log-share gap log k_j − log g(k_j);
   - otherwise let b be the least k > k_j with ℓ_max(k) > L, found by
     bisection on that predicate to adjacent doubles. Set
     k_{j+1} = min(g(k_j), b). Within a piece g is increasing, so
     no step passes the least root, and a step that reaches b moves to
     the next piece.

   The calculation checks that F* rises and ℓ_max never falls along the
   iterates, and refuses otherwise. It also refuses at Rule B′'s ceiling
   1 + min_t 1/(s_max(t)·(P(t) − 1)). Nothing in it is a chosen step
   size: bisection runs to adjacent doubles, and the iterations stop
   when they stop rising.

Then F_max = F*(k), B̄_p = a_p·F_max, and Rule B′ (§1) must still hold,
so every puzzle stays the best upgrade. Neither uniqueness nor existence
is proved. The calculation either returns the least solution it brackets
or refuses with the reason. ∎

**What is left (review 2, WW2): late puzzles.** I_p ≤ T_p, the days p is
open before t_c. A puzzle that opens near t_c, a capstone using the last
skills or a monument bought near the end, has a_p near 1, and F_max is
unbounded on its own. That is not a defect of the reading. A bonus that
starts at the end cannot change what is affordable by the end, so (a)
and (b) cannot both hold for such a puzzle. Either something stays for
sale after the content ends, against (a), or (b) does not apply to it.
The project lead's words do not decide which, and nothing else in the sources
does. It is one question for him:

> For a puzzle that only opens near the end of the course, should
> leaving it out still stop a player from buying everything? If yes, some
> purchase has to stay open after the content ends. If no, the rule
> applies only to puzzles open long enough, and the question becomes how
> long.

Until it is answered, the calculation refuses outright whenever any
puzzle's a_p makes Σ a_p ≥ 1 (review 3, YY2). It names the puzzles in
order of opening, latest first, with each one's a_p, and excludes none
on its own. (§4a records
the project lead's answer.)

## 4a. The project lead's answer (2026-11-27 00:31)

The project lead answered §4's question: "Yes. Completing every puzzle but one
and mastering every skill but one shouldn't be sufficient for
everything (without waiting an unreasonable amount of time)"
(the project lead's words (file removed 2026-12-07; see git history) §6). So (b) covers every
puzzle, late ones included, and a second rule (d) covers skills.

**What stays open after completion.** For a late puzzle to matter, some
purchase must still be open after its bonus starts, so the reference
cannot have bought everything at t_c exactly. (a) says "approximately",
and 22:20 says "exactly at the point that you're finished". The shortest
tail the game can tell apart from none is one return, τ = δ₋: a purchase
made by the first return after completion is made at completion, as far
as the player can see (δ₋ is derived from the day lattice, §2 item 4).
So the reference buys everything by t_c + δ₋. Rule S's ℓ_max and Rule
M's refusal move from t_c to t_c + δ₋. Concretely, the last purchases are
levels, priced so that the reference's cumulative coins reach the total
price at t_c + δ₋, and nothing is priced later. A monument cannot be the
last purchase (review 5, ZZ1). Its puzzles count from its purchase, so a
monument bought in the tail would open puzzles that no leave-one-out
could matter for. Rule M must place the last monument early enough that
its puzzles meet (b), and the calculation refuses a monument placement
that leaves one of its puzzles with a_p too large to fit.

**(b) with the tail.** The leave-one-out member must then still be short
after h, counted from completion. Its shortfall at t_c is B̄_p·I_p·X_c as
before, plus the tail's price δ₋·X_c·F_max, at income X_c·(F_max − B̄_p):

  w_p = (B̄_p·I_p + δ₋·F_max)/(F_max − B̄_p) > h.

That gives B̄_p·(I_p + h) ≥ (h − δ₋)·F_max, so

  a_p = (h − δ₋)/(I_p + h),  B̄_p = a_p·F_max,  F_max = 1/(1 − Σ_p a_p).

The tail keeps every a_p below (h − δ₋)/h = 6/7, even for a puzzle that
opens at t_c (I_p = 0). So one late puzzle no longer makes the budget
unbounded. Prop. 4's calculation is unchanged except for this a_p.

**What still fails.** Feasibility needs Σ_p a_p < 1. A puzzle opening at
the end takes a_p ≈ 6/7 on its own, so the rules can hold for at most
one such puzzle. With two late puzzles, or one late puzzle and a few
early ones, no budget meets (b) with a one-return tail. That is a
property of the rules, not of the reading: each late puzzle must carry
most of final income, and shares sum to one. The calculation refuses as
before, naming the puzzles latest first with their a_p. A longer tail τ
relaxes it (a_p = (h − τ)/(I_p + h)), but (a) and 22:20's "exactly" give
no tail longer than one return. If content makes the rules infeasible,
the question for the project lead is how long after completion the strong
puzzler may take to finish buying.

**(d) Skills: holds by construction.** "Mastering every skill but one"
is read as one lesson never passed (review 5, ZZ2). In this game a
passed lesson is a mastered unit (note 42's pass rules). A unit that
lapses afterwards is still mastered: its review restores it, and a
lapse only lowers that building's amplifier m_i, which is one building's
share of about 1/n. A lapse therefore cannot block "everything", and the
rule is not read as covering it. Every lesson builds a building
whose whole line is for sale, and buildings come only from lessons (note
85 §2). A player missing one skill lacks that building and its line, so
it cannot buy everything, at any wait. Monuments whose puzzles use that
skill's units do not open either (note 76 §4 item 6). (d) therefore
constrains neither prices nor gates. Read more strongly, "everything
open to that player", it would need the last purchases to depend on
each skill's income, which one building's share of about 1/n cannot
carry. The words "sufficient for everything" are met by the literal
reading.

## 4b. A fixed number of levels (2026-11-27 00:33)

The project lead: the levels need not follow the leave-one-out rule, "the last
few can contribute marginally … they will be bought just for the sake of
completion", and about a dozen per building is reasonable
(the project lead's words (file removed 2026-12-07; see git history) §6). Each level is a
flourish to author (the player picks which flourish each level buys, in
any order; only the count matters, the project lead 00:36), so ℓ_max = 12 is a content input, like the puzzles,
not an output of the schedule. Nothing in §4 required the levels to
satisfy (b), so that part changes nothing.

**What changes in Rule S.** With one day of reference income per level,
ℓ_max came out of the path (§4, review 3's toy: 8 to 14). With ℓ_max
fixed, the price of a level becomes d days of reference income,

  p(ℓ) = d · Y_ref(t_ℓ),  τ(ℓ) = L_ref(t_ℓ − δ₊),

and d is computed: the value at which the reference, buying a level
whenever one is affordable, buys its last level on its last building at
t_c + δ₋ (§4a's tail). A larger d raises every price, and prices taken
later rise by more, so the finish time is expected to increase with d.
That is not proved, so the calculation checks it: d is found by
bisection to adjacent doubles, and every evaluation must give finish
times ordered as their d (review 5, ZZ3). If any pair is out of order,
the calculation refuses. One-day pricing survives only if the
content happens to give d = δ₋.

**Purchases fall on returns (implementation finding, 2026-11-27).** The
reference buys only at returns, so its finish time moves in whole
returns and is a step function of d. An exact d with the last purchase
at t_c + δ₋ often does not exist. The rule is read as §4a states it,
"buys everything by t_c + δ₋": d is the largest value whose finish is at
or before t_c + δ₋. The ordering check of ZZ3 is then non-decreasing:
equal finish times for different d are allowed, and a later d finishing
earlier is a refusal.

**O1 for the reference needs d ≤ δ₋.** A frontier level then costs at
most a day of income, so one is affordable at every daily return. If
the course is long enough that twelve levels at one a day would finish
early, d comes out above δ₋. The reference then waits more than a day
for some levels, and O1 fails for it. The calculation reports d, and
when the course has monuments it refuses, because Rule M″ needs
d·F_ref(o_j) < δ₋ (§4c; review 11, AG5). If d > δ₋, the remedy is more levels per building, which is a content
choice, and the project lead's "about a dozen" is the input until then.

**(c) and Prop. 4 simplify.** With ℓ_max = 12 fixed, (c) is
k = F_max^(1/11), and ℓ_max no longer depends on k or F. Prop. 4's
outer step becomes the same monotone iteration as the inner one: k₀ = 1,
k_{j+1} = F*(k_j)^(1/11). F* rises with k, because I_p falls, and the
iterates rise to the least fixed point. There are no breakpoints. For
each trial (k, F), the path is computed with its own d. The checks and
refusals of Prop. 4 stand: iterates must rise, Σ a_p < 1, and Rule B′'s
ceiling holds. A course with no puzzles gives k = 1, and the calculation
reports it. With F_ref in the prices, a larger F
can change when frontier levels fall due, so Φ need not increase in F;
the implementation's synthetic paths show a falling inner iterate for a
mid-course puzzle. The refusal then applies, and whether real reference
paths rise is for the simulator run to show.

**The late levels.** With k fixed and n buildings, a late level adds
(k − 1)/n of income. The project lead expects that and accepts it ("bought just
for the sake of completion"). The incentive to build up is the level
itself, which is the next purchase (Property I part 1). That needs no
size.

## 4c. One puzzle per monument (2026-11-27 00:42)

The project lead: each monument holds exactly one puzzle, and a monument is the
puzzle's diegetic place, distinct from ordinary buildings
(the project lead's words (file removed 2026-12-07; see git history) §6). Monuments are still
bought with coins (note 76 §4 item 6), and they open when the units
their puzzle uses are learned. So a monument's purchase is when its
puzzle opens, and the number of monuments is the number of puzzles.

**What this does to the monuments' price.** A monument is no longer a
saving goal in its own right. That was §2's φ, and note 85 Rule M's
role of covering richer members' ceilings, which review 1 of this note
found it barely did. Rule M's other clauses stand: monuments open by
their puzzle's units, the reference path saves for each open monument
until it is bought, Rule S's times are computed with them bought, and a
monument the reference would buy after t_c is refused (note 85 Rule M).
Only its sizes D_j change.

A monument's price p_j is spent on the reference path. A larger p_j
can delay its own purchase, so its puzzle opens later and I_p falls. It
also takes coins from levels, so d falls, which moves every level
purchase, X(t), every I_q, F_max and k (review 6, AB1). So the budget is
not indifferent to p_j.

~~**Proposition 5** (p_j = 0 gives the least budget).~~ Withdrawn: on the
builder's test path (41 returns, 3 buildings, puzzle p at day 0,
monument w with puzzle q at day 20), pricing w at one level's price gives
F = 1.75018 against 1.75747 free. ~~The convention that replaced it~~
(c1b9c2d) is withdrawn too, with the reason it gave: a stated search run
by one function, with its refusals, is a calculation, as d's bisection
and §4d's are, and the project lead's 23:08 rule does not exclude it (review 9,
AE1).

**Measurement (review 9, AE1).** F_max at a fixed price p for w on the
same test path, by §4d's calculation in a scratch copy of the builder's
run (the slack split as §4d states it, rounded to six places; the
builder's probes above recompute their price inside the iteration, so
they do not appear on this grid):

| p | 0 | 100 | 1000 | 1500 | 2000 | 2500 | 3000 | 4000 | 6000 | 10000 | 20000 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F_max | 1.757469 | 1.758356 | 1.764643 | 1.748394 | 1.766753 | 1.791060 | 1.793008 | 1.792962 | 1.923509 | 1.999357 | refused (Rule M) |

F_max is a step function of p that falls and rises again (1000 → 1500 →
2000, and 3000 → 4000). Its least is therefore not found by bisection or
any search that assumes a direction. A complete search exists in
principle, because a path on whole returns has finitely many schedules.
But it would need the breakpoints of three nested calculations (d, the
inner budget, k) traced exactly in p, jointly over one price per puzzle.
That is the open part of AE1's "compute it". The next paragraph shows it
is not needed, because the least budget is not the rule for p_j.

**Proposition 7 (Prop. 1 does not fix a monument's price).** Prop. 1's
argument rests on its first sentence: a larger budget moves no price and
opens nothing, so it only raises the income of members who solve
puzzles, and every stated aim but "best" is served by less of it. A
monument's price does not meet that premise. Raising p_j above 0 does
three things at once:

1. it lowers d, so every level of every building is cheaper for every
   member;
2. it makes every member pay p_j for the monument;
3. above the coins the reference has on hand at o_j, it delays the
   monument's purchase, and with it the puzzle's opening, and
   during the saving no level is bought (Rule M).

Item 1 moves full ceilings earlier for members who buy little at the
monument's time, which is the direction Prop. 1 calls harmful (more
blocking and abundance). Item 2 moves them later. Item 3 holds back the
puzzle whose units the learner has already learned. Whether a budget
0.5% lower is worth those moves is a comparison no stated objective
makes. So minimizing F_max over p_j is not what Prop. 1 proves, and the
measured argmin, near 1500 here, is a tuning of d to the path's return
grid rather than a value any aim asks for. ∎

**What fixes the price: the monument's role, on a reading.** The project lead,
00:43: "Monuments were just a diegetic location for puzzles that's
distinct from other kinds of buildings"
(the project lead's words (file removed 2026-12-07; see git history) §6). The words answer his own
question about how puzzles relate to monuments, so "just" may contrast
only with that misunderstanding and say nothing about coins (review 10,
AF1). Two readings follow:

- **No role but the place.** A monument is the in-world place of its
  puzzle and has no role in the coin economy. This is the plainest
  reading of "just a … location", and the decision that monuments are
  "bought with the second currency" (note 76 §4 item 6) names a
  currency, so that no graded task sits behind side play (note 76
  Prop. 9), and states no amount (review 7).
- **A goal saved for.** What this reading rests on: the decision of
  2026-11-26, "Monuments, the wonder included, are bought with the
  second currency", from the project lead's 19:29 advice; that decision's
  striking of the 2026-11-24 sentence that the wonder "costs nothing";
  and §2's struck sentence calling monuments "goals bought with coins".

The sources do not settle which one he means, and that is intent, his
to state (review 10, AF2). Until he answers, the game runs on the first
reading, which fixes the price:

**~~Rule M′~~ (on the reading "no role but the place"; superseded by Rule M″ below, the project lead 01:09).** p_j = 0. It is the one price that leaves every
member's coins, d, every level price and every puzzle opening exactly
as they are on the same path without the monument. Every positive price
changes at least the coins of every member who buys it (item 2). So the
monument opens at the first return after its puzzle's units are
learned, bought at no cost, as every building's first level is under
Rule S (note 85 §3).

If the project lead means the second reading, a monument is something the
player saves for. That role needs the saving length a monument should
take, and §2 item 3 found no source for it, so his answer would also
have to give it, or it becomes a research question. He is being asked
which reading he means (review 9, AE3; review 10, AF2). The budget at the
builder's two probe prices served only the withdrawn convention, and
no rule uses it now, so the calculation does not compute it.

**The project lead's answer (2026-11-27 01:09): monuments are saved for.** "It
should be more expensive than a basic upgrade. Saving up for sounds
right, but the player shouldn't have to save up excessively.
Specifically, the player should be able to get one per gameplay
session, if they desire. But it should be a meaningful cost."
(the project lead's words (file removed 2026-12-07; see git history) §6.) So the second reading
holds, and Rule M′ above is superseded by Rule M″. Prop. 7 stands: the
price's rule is his, not the least budget.

His words give two bounds and a direction, at the monument's opening
o_j on the reference path:

- **Lower: "more expensive than a basic upgrade".** A basic upgrade is a
  level, and the level due then costs d·Y_ref(o_j) (Rule S). So
  p_j > d·Y_ref(o_j).
- **Upper: "able to get one per gameplay session, if they desire".**
  *What a session is.* A monument opens when its puzzle's units are
  learned, and units are stamped at the next day start (decision
  2026-11-26, "The game stamps practice on the memory model's day
  lattice"). So new monuments appear at most once a day, and a second
  session on the same day has none to buy, whatever the price. "One per
  session" therefore binds at daily sessions, δ₋ = 1 day apart.
  What a session can spend is the coins earned since the last one, so
  a session's length does not matter. Several monuments opening on one
  day are still one per session over the days that follow (review 11,
  AG4).
  *Which player.* "The player" is any player, not only the reference,
  the fastest member with every puzzle at the curated best (review 11,
  AG1). The project lead's 00:20 trade between the minor and the big rewards is
  about buying everything by the end, not about monuments, so it does
  not cover them. The bound is set on the coins the reference path's
  base production earns over the return after o_j,

    C_j = ∫ from o_j to o_j + δ₋ of X_ref dt,

  the integral the path gives, not a rate times δ₋, since an amplifier
  min(1, R/0.9) can fall during the day (review 12, AH3). A member m
  earns F_m·X_m over the same return, so it can buy one monument per
  session when F_m(o_j)·X_m(o_j) ≥ X_ref(o_j), integrated over the
  return: its puzzle bonus makes up for its lag behind the reference's
  levels. That is the class the rule covers (review 12, AH2). It
  includes most players who play the puzzles at all, because k is near
  1, so a level lag costs little income. It does not include players who
  skip puzzles: with k ≈ 1.05 and F_ref ≈ 1.7, a player at F = 1
  throughout ends about 5 of 12 levels behind, earns about 0.79·C_j per
  return, and needs about 1.3 sessions per monument. That is the cost of
  skipping puzzles.
- **Direction: "saving up for sounds right" and "a meaningful cost".**
  Below one return's coins a monument may be affordable at once, with
  no saving, and "meaningful" says a larger price means more; nothing
  measures either. The upper bound is the only limit, so the rule takes
  the top of the interval, as Rule S takes the largest d that finishes
  in time (§4b).

**Rule M″ (monument price).** p_j = C_j: the coins the reference's base
production earns over the return after its puzzle's units are learned,
computed from the path and fixed then, as Rule S fixes a level's price
when it falls due. Every player whose puzzle bonus makes up for its
level lag (above) earns at least that over the return, so each can buy
it at the next session. The reference saves for it (Rule M) and
earns F_ref·C_j ≥ C_j over the return, so it buys it at o_j or the next
return, and its puzzle opens then. The calculation checks that each
monument is bought by o_j + δ₋ and refuses otherwise. The rest of Rule
M stands: Rule S's times are computed with the monuments bought, so d
is computed with these prices spent, and a monument bought after t_c is
refused.

**When the interval is empty.** The interval (d·F_ref(o_j)·X_ref(o_j), C_j]
holds a price only if d·Y_ref(o_j) < C_j, which on a path whose X is
steady over the return is d·F_ref(o_j) < δ₋: a level must
cost less than one return of income for a player with no puzzle bonus,
which is O1 for that player with a strict margin. Otherwise no price is
both more than a level and one per session for the whole class. The
calculation then refuses and names d, F_ref(o_j) and the monument. The
remedy is in the content, as for O1 (§4b): more levels per building
lower d. On the builder's test town d ≈ 1.316 > δ₋ = 1, so that town is
refused.

**What it does not cover.** A player whose puzzle bonus does not make
up for its level lag, such as one who skips puzzles (about 1.3 sessions
per monument, above), or one with overdue reviews that lower an
amplifier, earns less than C_j and needs more than one session. Such a player is also
behind the reference's level purchases, which Rule S prices on the
reference, so that player waits longer for levels as well (§4's table).

**What is left.** Nothing in the monument rule. A monument whose puzzle
uses the last units still opens at the end, or one return after. ZZ1's placement condition
becomes a content fact, when that puzzle's units are learned, and the
feasibility refusal of §4a still applies to it. §2's φ and D_j are
withdrawn as inputs.

## 4e. Course length and the refusal: the puzzles decide it (2026-11-30)

**The question.** Rule M″ refuses a course with monuments unless a level
due at each opening costs less than C_j, about d·F_ref(o_j) < δ₋ (§4c).
On the builder's 41-day test town d ≈ 1.316, and a reading of that town
said a dozen levels per building fits only short courses. The project lead,
2026-11-30: "This was discussed earlier. My understanding is that there
was a way to set it up so the session length doesn't matter."
(the project lead's words (file removed 2026-12-07; see git history) §6.)

**What was set up earlier.** Two settled rules make the number of
levels grow with the course:

- a building's coin production is its skill's, U × log(1 + S) ×
  min(1, R/0.9) with the skill's interval and recall (decision
  2026-11-26 on the second currency), and the game places one building
  per DAG node (`game/README.md`, choice 1);
- one new unit per lesson (CLAUDE.md rule 7, decision 2026-11-25).

So buildings open at about the lesson rate b per day, each with ℓ_max
levels, and a longer course has proportionally more levels to buy. The
test town had 3 buildings in 41 days, b ≈ 0.07, which no course with a
building per learned node has. Its refusal came from that, not from the
course's length.

**Proposition 8 (d scales with 1/(b·ℓ_max), not with length; an
estimate).** Rule S takes the largest d at which the reference buys
everything by t_c + δ₋, so over the course it spends about what it
earns. Away from the ends it earns Y per day and must buy about b·ℓ_max
levels per day, each at d·Y. So d ≈ c/(b·ℓ_max) per day, with c of
order 1 set by the ends of the course (levels of buildings that open
late must fit before t_c + δ₋). The course length enters only through
c. ∎ This is a scale argument, not a bound; the calculation still
computes d and refuses on the real path.

**But the refusal is on d·F_ref(o_j), and F_ref depends on the puzzles
(review 13, E1).** F_ref(o_j) is 1 plus the bonuses of the puzzles open
at the monument's opening. Prop. 8 says nothing about it. It is at most
the budget F_max = 1/(1 − Σ_p a_p) of rule (b) (§4a), and that is set by
how many puzzles the course has and when they open, not by its days as
such. Two premises then give two answers:

- **A fixed set of puzzles.** If the puzzle count does not grow with the
  course, F_max does not grow with it, and by Prop. 8 neither does d. The
  refusal is then decided by b·ℓ_max against F_max, whatever the length.
- **Puzzles at a fixed density ρ per day.** Each a_p = (h − δ₋)/(I_p + h)
  (§4a), and I_p is about the days from o_p to the end, weighted by base
  production. Summed over puzzles opening at density ρ through a course
  of length T, Σ_p a_p grows like (h − δ₋)·ρ·ln(1 + T/h), without bound
  (an estimate: puzzles near the end each add almost (h − δ₋)/h). So
  F_max rises with the length, and rule (b) itself refuses once Σ a_p
  reaches 1. Rule M″ refuses somewhat earlier, since d·F_ref(o_j) < δ₋ is
  stricter than F_max finite. Review 13 measured both: at b = 1/2,
  monuments on days 10, 20, 30, 40 of an 81-day course are refused by
  Rule M″ (d = 0.475, F_ref = 2.218 at day 40, product 1.05), and four
  monuments on days 5–20 of a 41-day course are refused by rule (b).

So what decides the refusal is the puzzles against b·ℓ_max, and the
course length matters only through how many puzzles it holds. The
number of puzzles is content: the decision of 2026-11-26 has them
"chosen from many candidates as a set (fewer than skills …; the
set-level standard is open)". Rule (b) and Rule M″ are constraints that
standard must meet, computed on the real path; this note does not fix
the count.

**Measurement (review 13, E2–E3).** The builder's calculation
(`game/src/core/coin-schedule.ts` at bca7f02) on flat paths (m̄ = 1),
ℓ_max = 12, one building every 1/b days from day 0, one puzzle per
monument; the probe is stored as
`docs/theory/88-measurements/course-length.ts`. F_max is the budget,
an upper bound on F_ref(o_j) (at 41 days and b = 1, F_ref is about 1.59
at the second monument, review 13):

| Course (days) | b (per day) | Monument days | d (days) | F_max | d·F_max | Result |
|---|---|---|---|---|---|---|
| 41 | 1 | 10, 20 | 0.180 | 2.267 | 0.41 | passes |
| 81 | 1 | 20, 40 | 0.214 | 1.452 | 0.31 | passes |
| 41 | 1/2 | 10, 20 | 0.383 | 2.218 | 0.85 | passes |
| 81 | 1/2 | 20, 40 | 0.431 | 1.447 | 0.62 | passes |
| 121 | 1/2 | 30, 60 | 0.494 | 1.274 | 0.63 | passes |
| 81 | 1/2 | 10, 20, 30, 40 | 0.475 | 2.218 | 1.05 | refused (Rule M″; review 13) |
| 41 | 1/2 | 5, 10, 15, 20 | — | — | — | refused (rule (b); review 13) |
| 41 (test town) | 3/41 | 20, plus a puzzle on day 0 with no monument | 1.316 | 1.315 (F_ref at day 20, builder) | 1.73 | refused |

The test-town row is the builder's town of review 9 (buildings on days 0, 5 and 12; `game/src/core/coin-schedule.test.ts`), not the stored probe, which places no monument-less puzzle. Halving b doubles d (0.180 → 0.383 at 41 days). With two puzzles,
doubling or tripling the course moves d by 12–29% at a fixed b. With
puzzles at a fixed density, a longer course is refused.

**What this changes.** No rule. The refusal of §4c stays, computed on
the real reference path. The flag that "a dozen levels fits only a
short course" is withdrawn as stated: the level side does not depend on
the course's length, because buildings open at the lesson rate. It is
replaced by this: a course is refused when its puzzles, against b·ℓ_max,
push d·F_ref(o_j) to δ₋ or Σ a_p to 1, and with puzzles at a fixed
density that happens in a long enough course. The length of a play
session does not matter either, as §4c already showed: a session spends
the coins earned since the last one, and monuments open at most once a
day.

**What it does not show.** The paths are flat (m̄ = 1). A real reference
path from the planner simulator's class run replaces them, and the
calculation decides on that path.

## 4d. The calculation, amended (game review 17, 2026-11-27)

Game review 17 (`docs/reviews/tools/game-review-17.md`) ran Prop. 4 on
reference paths of the shape this note quantifies over. On every path
whose puzzles fit, Φ falls in F: F₁ = 1.734511, F₂ = 1.729180, F₃ = F₂
at k = 1.0486. So the iterates fall, the check "iterates rise" refuses,
and no course with puzzles gets a schedule. Prop. 4's step 1 and §4b's
outer iteration assumed the maps rise. They need not, because F_ref is
in the prices (§4b). The rule below replaces both steps and does not
depend on the direction.

**The least sufficient value.** Both steps ask for a number v ≥ 1 that
satisfies a requirement of the form v ≥ T(v), where T is computed on the
path that v itself produces:

- inner, v = F at a given k, T = Φ(k, ·). F ≥ Φ(F) says the budget F
  lets every puzzle meet (b) on F's own path: Σ a_p ≤ 1 − 1/F, so
  B̄_p ≥ a_p·F can be met with Σ B̄_p = F − 1 (with the stated split
  of F − 1, T is the per-puzzle form below, review 11 AG2);
- outer, v = k, T(k) = F*(k)^(1/11). k ≥ T(k) says the levels' log share
  is at least the puzzles', (c) with equality where the two meet.

The answer is the least v ≥ 1 with v ≥ T(v), because Prop. 1 (§1) takes
the least budget. Write D(v) = v − T(v). Then D(1) ≤ 0, since T(1) ≥ 1.

**Proposition 6 (what the least sufficient value is).**

- If T is nonincreasing, as review 17 measured for Φ, D is increasing,
  so there is exactly one sign change in [1, T(1)]. D(T(1)) =
  T(1) − T(T(1)) ≥ 0 because T(1) ≥ 1. The answer is that crossing,
  the unique fixed point.
- If T is nondecreasing, the least v with v ≥ T(v) is the least
  prefixed point. The upward iteration of Prop. 4 reaches Tarski's least
  fixed point only if T is continuous from below. On a returns-based
  path T is a step function, so the answer is taken as the least
  evaluated v with v ≥ T(v) (review 8, AD3).
- Otherwise the least sufficient value is still well defined, but
  nothing here shows a search finds it. ∎

**The computation.** Iterate v₀ = 1, v_{j+1} = T(v_j) until D(v_j) ≥ 0.
This brackets the answer between the last v with D < 0 and the first
with D ≥ 0. In the falling case it stops at v₁. Then bisect on that
bracket, to adjacent doubles, and return the upper end: the least
evaluated v at which the requirement holds. A step of a returns-based
path can make D jump over zero, and the upper end is then "the least v
at which the rule holds", with the jump reported. At such an F, Σ a_p is
below 1 − 1/F, so the B̄_p = a_p·F leave slack. The slack is split by
one common factor: B̄_p = c·a_p·F with c = (F − 1)/(F·Σ a_p) ≥ 1. That
keeps each puzzle's share in the ratio (b) sets and adds no input
(review 8, AD1).

**Which a_p set the shares (builder's reading, 2026-11-27).** To build
v's path, the bonuses must be known before that path's a_p are, so the
shares cannot come from v's own path without a further fixed point. The
shares are taken from the run with no bonuses: B̄_p = (v − 1)·a⁰_p/Σa⁰,
with a⁰ from the no-bonus run at the same k. This is a construction
with no extra input.

**One condition for the search and the rule (review 11, AG2).** With
the shares s_p fixed, (b) asks each puzzle for
B̄_p = (v − 1)·s_p ≥ a_p(v)·v, with a_p(v) on v's own path. That is
v ≥ 1/(1 − a_p(v)/s_p) for every p. So the inner step's map is

  T(v) = max_p 1/(1 − a_p(v)/s_p),

refused when some a_p(v) ≥ s_p. Where the shares on v's path equal the
s_p, T reduces to 1/(1 − Σ a_p). Elsewhere the sum test alone could
pass at a v where one puzzle is short: review 17's trace has the first
puzzle's share at 0.46257 from the no-bonus run against 0.46269 on the
bonus path. The least v with v ≥ T(v) is found as above, so the
returned v meets (b) for every puzzle by construction, and no separate
per-puzzle check is needed. At a jump the slack is left where the split
puts it, with every puzzle at or above its a_p·v.

**The shares at their fixed point (review 12, AH1).** A split that
differs from the shares on v's own path gives a larger least v, because
some puzzle then needs more than its share, and Prop. 1 asks for the
least budget. So the shares are iterated: s⁰ from the no-bonus run;
v_i the least sufficient value under s^i; s^{i+1}_p = a_p(v_i)/Σa(v_i)
on v_i's path. It stops when s^{i+1} = s^i exactly, and T then reduces
to 1/(1 − Σ a_p). It refuses if a share vector recurs without settling
(a cycle), naming the shares and the v at each. On the test town the
no-bonus split and the settled split give the same F to six places
(1.757469).

The calculation refuses:

- if the shares cycle without settling;
- if some a_p(v) reaches its share s_p;

- if the iterates neither reach D ≥ 0 nor keep rising;
- if Σ a_p reaches 1, or v reaches Rule B′'s ceiling;
- if the bisection's evaluations are inconsistent with one sign change,
  that is a v with D ≥ 0 below an evaluated v with D < 0.

The last refusal is a check on each path, not a proof. On review 17's
paths the inner step returns F* ≈ 1.72918 at the probe value k = 1.0486.
That is the inner crossing at that k, not the joint answer:
1.0486^11 ≈ 1.685 < 1.729, so the outer step moves on, to a joint k of
about 1.051 (review 8, AD2).

## 5. What this changes now

- Note 85's κ ≈ 3.3, r ≈ 6% and k* are withdrawn as inputs. Rule B′ is
  the budget's floor, not the budget.
- k and the budget are computed by §4 Prop. 4 on the reference path,
  which now has every puzzle at the curated best. (b) covers late
  puzzles (§4a), with a one-return tail after completion, and the
  calculation refuses by name when the puzzles' shares cannot fit.
- Monuments hold one puzzle each and cost the coins the reference's base production earns over the return after their opening, C_j, refused when a level then costs as much (§4c, Rule M″). §2's φ
  and D_j are withdrawn.
- Nothing types a value for any of them. The functions in
  `game/src/core` that implement Rules S, B and M compute them, and
  refuse where an input is missing.
