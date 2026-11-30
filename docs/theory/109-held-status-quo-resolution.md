# 109. The act while a status quo that is dominated or fails a constraint has no single replacement

**Status:** research (Claude, 2026-11-30); open. No stored draft or sent ask is in the case. Governs: note 111 case 5 (held, from note 105 R6): which act replaces a dominated or excluded status quo when no single replacement is derived. Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

**The question.** [Note 111](111-a4-comparison-exits-resolution.md) (from [note 105](105-usable-answers-resolution.md) R6) sorts a decision's options at A4 of the research-ask construction ([`research-asks.md`](../research-asks.md)). Its case 5 (held) covers three positions:
- more than two undominated classes, pairwise unseparated;
- the status quo S feasible but dominated by two or more undominated classes;
- S excluded by a sourced constraint, with two or more undominated classes left.

In the last two, the status quo is out and no single option is derived to replace it. Which act should run while the decision is pending, and which act should a "not determined" answer take, when the act that runs now is dominated or breaks a sourced constraint and more than one undominated option is left? Note 105 reviews 5 F2, 6 F1, 10 F2, 15 B3, 16 B1 and 18 B2 each found that the rounds of note 105 left this without an act, and the coordinator asked (2026-11-30, after reviews 17 and 18) that it be settled here rather than patched in R6 again.

## 1. What the governing texts say

- **A6** maps "not determined" to the status quo. That holds where the status quo is feasible and undominated (note 111 case 3). It gives no act when the status quo is out.
- **Note 105 §3 item 2.** An act that another beats on every reading is never chosen: every criterion Milnor compares for choosing under ignorance (Laplace, Wald's maximin, Hurwicz, Savage's minimax regret) satisfies strong domination. Among undominated acts no criterion meets all of Milnor's requirements, so choosing one is a convention, taken only from a source (CLAUDE.md rule 1).
- **Note 46 R3** gives a declared convention or minimax over a declared range for quantities describing learners. It is not a rule for choosing among options at A4; note 105's rounds 2 to 6 borrowed it here, and reviews 7 to 10 refused the borrowing.
- **Note 68** chooses by minimax regret for its own decision (three tries). It states that choice for that decision only.

No governing text names a criterion for this case. It is open (CLAUDE.md rule 2).

## 2. What can be derived without a criterion

1. **Keeping a dominated S is never better than replacing it with a dominator.** Let D(S) be the undominated options that dominate S. Each is at least as good as S on every reading and better on one, so every criterion of §1 ranks each at least as high as S (note 105 review 18 counted 12,200 tables in which two unseparated options both dominate S, and none of the four criteria made S its unique optimum). A rule that keeps S is therefore never preferred to a rule that lands some member of D(S), under any of the criteria.
2. **Keeping an excluded S breaks a sourced constraint.** Every remaining option meets it.
3. **Which replacement is a choice among undominated options.** The members of D(S), or for an excluded S the undominated options left, are pairwise unseparated: none dominates another, since all are undominated, tied ones are one class, and a traded-off pair takes note 111's first exit before case 5. Choosing one with no prior over the readings is the choice §1's second item says needs a sourced criterion.
4. **What runs meanwhile.** A decision not yet taken changes nothing that runs: the code and content that hold S keep holding it until a commit changes them. So until the case is settled, S runs. That is a fact about the repository, not a choice of S; note 111 case 5 states it, naming S as dominated or failing its constraint row.
5. **No ask waits on this note.** Note 111 case 5 builds no ask for a held decision (its not-determined row would have no act, A6), so nothing sent depends on an answer here (note 105 review 12 F1).

## 3. Routes to an act

- **Narrowing the decision.** Claude's research note on the held decision looks for a source that excludes or separates its options (a constraint, or an input that ranks them). When narrowing leaves one dominator of S, note 111 case 4 lands it; when it leaves one undominated option, the second exit decides it; when it leaves two with a feasible, undominated status quo, the third exit builds the ask. This is the route R6 case 5 takes first.
- **When narrowing fails.** What is then needed is a rule for the act on no answer when the running act is out: a criterion among the members of D(S) (or the feasible undominated options), or a reason the project should take none and hold. That is a question about procedure only (CLAUDE.md rule 9), and a well-defined one: given options of which several dominate the running act and none is ranked by a source, which act should the no-answer row take? It goes to the outside researchers (CLAUDE.md rule 2), built by the construction note 105 amends, after note 105 is adopted.

## 4. What is decided here, and what is not

Decided by derivation: §2 items 1 to 5, and the narrowing route of §3. Open: the rule when narrowing fails. No stored draft or sent ask is in the case (note 111 "On the cases"), so the ask is built when note 105 is adopted, and R6 case 5 changes when this note is settled.
