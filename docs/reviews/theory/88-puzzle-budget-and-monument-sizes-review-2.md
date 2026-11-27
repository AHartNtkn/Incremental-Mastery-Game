# Theory review: note 88 §4, Anthony's three rules (review 2)

**Verdict: fail, four findings and three corrections.**

The algebra of §4 is right where it stands alone:

- the leave-one-out condition and its closed form F_max = 1/(1 − Σa_p);
- the bounds on I_p;
- the equal-importance condition k^(ℓ_max − 1) = F_max.

Four things fail:

- **WW1.** Prop. 4 computes in an order the definitions do not allow.
  The reference path that gives I_p and ℓ_max needs k and F first, so
  this is a fixed point, and the note neither states nor solves it.
- **WW2.** (b) is infeasible for any single puzzle that opens near the
  end of the course, not only when there are "many" or "late" ones. One
  such puzzle sends F_max to infinity.
- **WW3.** The change of reference removes note 85's lower envelope.
  Every guarantee that rested on it, O1 for every member included, is
  left unstated.
- **WW4.** (a)'s "decent scores" and (c)'s "max score" are both read as
  the curated best, and Anthony distinguished them.

Reviewer: the thread that wrote review 1 of note 88 and reviews 1 to 5 of
note 85 (CLAUDE.md rule 3, workflow-correction.md W8). Reviewed at
`67d2283`
([note 88](../../theory/88-puzzle-budget-and-monument-sizes-resolution.md)).
No tool records reviews of theory notes, so this file is the record.
Under note 87, each finding shows a contradiction between §4's text and
a cited definition or quotation. No hypothetical input is used.

## What was checked against what

- §4 against Anthony's 2026-11-27 00:20 and 00:12 words and his 22:20
  words, as `docs/vision/anthony-in-his-own-words.md` §6 and note 85
  record them.
- §4 against note 85 (Rule S, the lower-envelope reference and what
  rests on it: Prop. 5, Property I, Rule M's no-tail argument, the bonus
  bound at the ideal point) and note 88 §§1–3.
- Every formula by hand.

## What holds

- **(b)'s algebra.** F_max − B̄_p = 1 + Σ_{q≠p}B̄_q, so w_p ≥ h is
  B̄_p ≥ (h/I_p)(1 + Σ_{q≠p}B̄_q), and also B̄_p ≥ a_p·F_max with
  a_p = h/(I_p + h). Taking equality, F_max = 1 + F_max·Σa_p, so
  F_max = 1/(1 − Σa_p), which exists iff Σa_p < 1. Right, under the
  shortfall model stated (XX2 is about that model).
- **The bound on I_p.** With final base production growing at rate g,
  I_p ≤ (1 − e^(−gT))/g < 1/g, so 50 to 100 days at 1–2% a day. Then
  a_p ≥ 7/107 to 7/57 at h = 7. Right.
- **(c)'s condition.** In the limit, Y = u·Σm_i·k^(ℓ_max − 1)·F, and two
  product factors are of equal importance iff they are equal. That holds
  on log shares. It also holds for a Shapley split of Y itself, where
  A's value is ½(A − 1)(1 + B), equal to B's iff A = B. So the
  conclusion is robust, though "the only importance measure that does
  not depend on order" overstates it (XX3). Memory left out as "not an
  upgrade" fits Anthony's words. The number of levels enters, as he
  expected.
- **Prop. 1 of note 85 under the new reference.** Prices include F_ref(t)
  but never the player's own F, so a puzzle improvement still never
  lengthens the player's own wait.

## Findings

**WW1 (Prop. 4 is a fixed point, stated as a sequence). Must fix.** Prop.
4 says: "the reference path gives I_p and ℓ_max, then F_max …, then k".
But the reference path is defined by k and F:

- base production is X = Σ_i u·k^(ℓ_i − 1)·m_i;
- the new reference has every puzzle at B̄_p, so its income is X·F;
- Rule S's prices are δ₋·Y_ref(t_ℓ) with Y_ref = X·F_ref.

So I_p = ∫X dt / X_c depends on k, because X grows faster with a larger
k and I_p shrinks. The path, and with it ℓ_max and t_ℓ, depends on the
budget through Y_ref. "I_p … independent of the budget" holds only for a
fixed path, and the path is not fixed until k and F are.

Prop. 4 is therefore a fixed point in (k, F_max), with
k = F_max^(1/(ℓ_max(k, F) − 1)) and F_max = 1/(1 − Σa_p(k, F)). Neither
its existence nor its uniqueness is shown. If it is to be computed by
iteration, that has to be stated as the calculation, with the conditions
under which it converges, to meet Anthony's 23:08 rule that a
calculation, not trial and error, sets the value.

**WW2 (one late puzzle makes (b) infeasible). Must fix.** a_p =
h/(I_p + h), and I_p ≤ T_p, the days puzzle p is open before t_c. A
puzzle that opens a week before the end has a_p ≥ 0.5 at h = 7. One that
opens in the last days has a_p near 1, and then F_max = 1/(1 − Σa) is
unbounded on its own. This does not depend on how many puzzles there
are. Puzzles open "by the units their moves use" (note 76 Prop. 8), so
any puzzle using one of the last units learned opens at about t_c.
Monument puzzles count from their purchase on the reference path (§1,
note 85 Rule M), so a monument bought near the end does the same.

§4 frames infeasibility as arising from "many puzzles, or a puzzle that
opens late", and gives "about 8–14 puzzles that open early" as the
capacity. But a single late puzzle refuses the whole construction.
Whether the DAG has one is a content fact, and a course whose last
skills appear in its hardest puzzles would have one.

The cause is the reading. The leave-one-out shortfall is counted as
income lost while p was open, so a puzzle open only briefly can hardly
create a shortfall, whatever its bonus. Anthony's words ("a really good
score on all but one of the puzzles … even if you have everything else
unlocked") do not say the shortfall must come from past income. The
note should either give the construction a reading of (b) that a late
puzzle can satisfy, or state that (b) is restricted to puzzles open at
least some span, and source that span. As written, the rule refuses
probable content outright.

**WW3 (the new reference drops note 85's envelope guarantees). Must fix.**
Note 85 made the reference the class's pointwise lower envelope. Then
"every other member has at least its cumulative coins at the same
content" (Rule M). Several results rest on that:

- Prop. 5's O1 "for every class member";
- Property I part 1 ("for every class member it is affordable now or by
  the next daily return");
- Rule M's no-tail argument ("so every member can have bought everything
  by its own completion");
- QQ3's "nothing is refused".

§4 makes the reference the fastest member with every puzzle at the
curated best, and says only that "a member without puzzles … cannot buy
everything at completion". During the course, the same member pays
F_ref(t)/F_member days of its income for a level priced at one day of
the reference's. So O1 at the daily return fails for every member whose
puzzles are below the curated best. The note should state which of
Prop. 5, Property I and Rule M's no-tail argument survive, for which
members, and what replaces the rest.

The post-completion tail for weak puzzlers may be what (a) and (b)
intend. During-course O1 is a separate guarantee, and nothing in
Anthony's 00:20 words withdraws it.

**WW4 ("decent" and "max" are both read as the curated best). Must fix.**
For (a), §4 reads Anthony's 22:20 "decent scores on all of the problems"
as B_p = B̄_p, the curated best. For (c), it reads 00:20's "in the limit
of purchasing everything and getting a max score on the puzzles" as the
same F_max. Anthony used two words, and note 85 pays beyond the curated
best up to the ideal point, where B_p(0) = B̄_p·log((1 + ε)/ε)/log((1 + ε)/(g_best + ε)).
That factor is 1.41 at ε = g_best = 0.1.

If "max" means the ideal point, (c) becomes
k^(ℓ_max − 1) = 1 + Σ_p B_p(0). k then depends on ε, which no rule
computes (0 < ε ≤ g_best is a range). If "decent" means less than the
curated best, (a)'s reference changes. Either way one of the two
readings needs an argument, and if (c) uses the ideal point, ε must be
derived before k can be.

## Corrections

**XX1 (two live versions of the result).** The status block says "the
stated objectives do not fix the puzzle budget, k or the monuments'
share", and §3, placed after §4, says "k, the budget and D_j are not
determined". §4 Prop. 4 says the budget and k are determined given h.
The CLAUDE.md economy row still names "three missing objective
statements". Bring the status, §2's list and §3 into line with §4, and
mark which of §2's missing statements Anthony's 00:20 rules now supply.

**XX2 ((b)'s shortfall is first order, so its budget is sufficient but
not least).** The leave-one-out member earns X·(F_max − B̄_p), less than
the reference. At the reference's prices it buys its levels later, so its
own X(t) falls below the reference's X(t), and the shortfall compounds.
§4 counts only B̄_p·∫X_ref. Its post-completion rate uses X_c, the
reference's final base production, which the member has not reached. So
the true w_p exceeds the computed one, and the closed form gives a
budget that meets (b) with room to spare. It is not the least one that
Prop. 1 asks for. Either say the closed form is a conservative first
order, or compute w_p on the member's own path.

**XX3 (h, and the two phrases).**

- *h = δ₊ is the weakest reading, not a derived value.* Anthony's 00:12
  words make a week the longest absence the schedule serves, and say it
  is "better than I would actually ask for". A weekly player meets a
  wait of up to a week at a single return, so such a wait cannot be
  "unreasonable", and (b) needs w_p > δ₊. That bounds h from below by
  δ₊. It does not set h equal to δ₊. If Anthony's "reasonable" extends
  past a week, the budget rises. Record h = δ₊ as the lower bound the
  sources support, with the consequence that larger readings raise
  F_max.
- *(a)'s "exceptionally long period" and (b)'s "reasonable amount of
  time" are not "equivalently" one h.* They bound different players'
  waits: a full scorer finishing early in (a), the leave-one-out member
  in (b). In plain words "exceptionally long" exceeds "reasonable". Say
  how each is read, even if both come out at δ₊.
- *(c)'s uniqueness claim.* Say "log shares, which a Shapley split of Y
  also yields", not "the only importance measure that does not depend on
  order".

## Common-sense look

- **A strong puzzler.** Under the new reference it is the player the
  economy is tuned for: a level a day, everything bought at the end. Good.
- **A player who ignores puzzles.** Each level costs it F_ref days of
  income instead of one, and it ends with a long tail. That is (b)'s
  intent at the end, but during the course "a purchase every day" is
  gone for it, and the note does not say so (WW3). If F_max is around 3,
  it buys about one level every three days and finishes far behind.
  Whether that is the intended "trade-off between the minor rewards and
  the big rewards" is for the note to state, not leave implicit.
- **A course whose capstone puzzle uses the last skill.** The
  construction refuses, and the game has no coin numbers (WW2). That is
  the most likely course shape, so as written §4 produces nothing for
  it.

## What a passing version needs

The (k, F_max) fixed point stated and solved by a stated calculation
(WW1). A reading of (b) that a puzzle opening near t_c can satisfy, or a
sourced restriction (WW2). The list of note 85 guarantees that survive
the new reference, and what replaces the rest (WW3). Separate readings
of "decent" and "max", with ε derived if (c) uses the ideal point (WW4).
The text brought to one version (XX1), the closed form labelled
first-order or recomputed (XX2), and h recorded as δ₊'s lower bound,
with each phrase read separately (XX3).
