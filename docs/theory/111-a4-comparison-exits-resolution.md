# 111. A4's comparison of options and its exits

**Status:** research (Claude, 2026-11-30); round 1, in review. Moved from [note 105](105-usable-answers-resolution.md) R6 after its round 10. Round 1 answers the findings note 105's reviews 19 and 20 left on R6 (§1). Governs: the research-ask construction's A4 comparison and exits and A6's not-determined row (docs/research-asks.md A4, A6, and A5's and A6's several-unknown sentences), and procedure/ask.py's A4 parser. Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

**The question.** At A4 of the research-ask construction ([`research-asks.md`](../research-asks.md)), how are a decision's options compared, which exit does the comparison take, and which act does an ask's not-determined row take, so that no answer lands on an option another option beats (note 105 §1, class D4) and the exit is computed from the author's comparisons rather than declared?

**Why it is its own note.** Note 105 proposed this as its R6. From round 3 to round 10 (reviews 5 to 20 of note 105), every round failed on findings inside R6, while R1 to R5, R7 and R8 held from round 2 on. Note 105 adopts the rules that held and leaves A4's exits and A6's not-determined row as `research-asks.md` writes them until this note passes. References below to §§1 to 4, to the classes D1 to D6 and to R1 to R8 are note 105's. Its sub-question, the act when the status quo is out and no single replacement is derived, is [note 109](109-held-status-quo-resolution.md).

## 1. Findings carried from note 105 (reviews 19 and 20 on R6's round-10 text)

- Review 19 B1: a pair is unseparated only across readings, yet an ask is about a fact the inputs fix that A4 has not derived, which is neither a reading nor a coordinate; so only input-range pairs reach an ask, and note 107 R1 measures those rather than asking. Review 8 F1 raised the same gap.
- Review 19 B2: a family with one undominated member that is not best, the rest dominated along an endless chain, fits no kind.
- Review 20 B1 (live, `pick-reading`): case 1 comes before case 4, so a uniquely dominating class is not switched in when it has tied members, an unbounded family remains, or two classes are traded off.
- Review 20 B2 (live, `pick-star-ports`, `lesson-refusal-cap`, `pick-reading`): the first exit leaves a dominated or excluded status quo running without saying so; reviews 3 S5 and 5 S5 were not answered.
- Review 20 B3 and review 19 E4: note 109's route when narrowing fails is an ask the construction would stop at A2 (choosing among undominated options is a convention; two criteria disagree in 1,028 of 12,200 tables).
- Review 20 B4: "frontier" as "anything else" is too broad, and A4 records no comparison between a family and an outside option.
- Editorial (reviews 19 E1 to E3, 20 E1 to E4): the instances example (L1 and L3 against L2); the Why overstates what an answer cannot do for a traded-off pair; a sourced order with a row stated per context; side items belong in a separate commit (note 103 R3).

## 2. The rule (round 1)

### Terms

A4's tables vary along two different things, and the rule keeps them apart.

- **Readings** are what is still open when A4 stops. A reading gives a value to each of:
  - a **fact the inputs fix that A4's recorded derivation leaves open**: an underived proposition, or a quantity between bounds A4 computed (R3: "a quantity or proposition on A3's domain whose value the input rows fix"); this is what an ask is about;
  - a **measured input** within its sourced range (an interval an input row gives, as note 96's range of d).
  Two readings of what a source says are not readings but A2's exit (R3). A range of a quantity describing learners is not a reading: it enters as note 46 R3 and the note applying it state, and the option's value is that aggregate.
- **Coordinates** are where the objective is scored at one reading: each objective row; within a row stated per context (note 104's fidelity, a test per step), each context; within a row stated as an aggregate over contexts (rule 11's least e over a build, a total gain), that aggregate; and each instance A3 flags `operating_point`, unless an input row states an aggregate across them. A4's exits are stated at the operating point, so the simplest instance and other instances are not coordinates. No stored draft has more than one operating-point instance. Contexts and instances are where the game runs, not states it is uncertain between.
- **At one reading**, X is at least as good as Y when it is at least as good on every coordinate. Where an input row sources an order among objective rows (as rule 11 orders its tie-breaks), rows are compared in that order, a tie on a row passing to the next; a row on which the two are traded off across its contexts does not pass, and the pair is traded off at that reading. At a reading, X is **ahead** (at least as good and not equal), Y is ahead, they are **equal**, or they are **traded off** (each ahead on some coordinate).
- **Pair kinds** over the readings:
  - X **dominates** Y: at least as good at every reading, ahead at one;
  - they **tie**: equal at every reading;
  - they are **traded off**: traded off at some reading;
  - they are **unseparated**: at every reading one is at least as good as the other, X ahead at one reading and Y at another. The derivation names what the readings differ in: an open fact, a measured input, or both.
- **Exclusions.** An option that fails a sourced constraint (an input row of kind constraint) is out, with the row named, and is compared with nothing.
- **Families.** A finite family enters as its members. An infinite family is evaluated by a stated argument over its parameter (for example, monotonicity along it), which gives its undominated set U (the members no other member dominates) and whether every member outside U is dominated by, or tied with, a member of U.
  - If it is, the family is **closed**: it enters as U. U as one tied class is a best member; a finite U enters as its members; an infinite U is a **frontier**, which counts as more than two classes, unless its argument shows two members of U traded off (then the first exit's trade-off applies).
  - If it is not (U empty, or some member dominated only along an endless chain of members), the family has an **unbounded part**: the members no element of U dominates. U, if any, enters as above.
  - For each family and each option outside it, A4 records whether the option dominates every member of the unbounded part, and which members of U, if any, dominate the option or are dominated by it.
- **Undominated classes.** The tool closes "dominates" under transitivity, drops every dominated option, and merges tied options into one class. An unbounded part is dropped only when one option (outside it, or in U) dominates every member of it.
- **What runs.** The status quo S runs until a decision lands one setting; landing is a commit that changes what the landing places hold. A4 never chooses S when S is out (dominated or excluded), but while no setting is landed, S is what runs, and the note that stops the construction says so, naming S as dominated or naming the constraint row it fails.
- **The candidates** C(S): if S is dominated, the undominated classes that dominate it; if S is excluded, every undominated class.

### Cases

Taking the first that applies:

1. **First exit, infinite.** Every option's value is infinite at the operating point. Restart at A1 with the objective for that regime as the decision.
2. **Second exit.** One undominated class, with one member, and no unbounded part remains: decide it, whether or not it is S, and record the derivation as Claude's research note.
3. **Switch.** S is out and C(S) is one class. The class is landed and recorded as the second exit is (its derivation as Claude's research note; its draft saved, under note 105 R7 as §3 extends it). It is at least as good as S on every reading and better on one, or S breaks a constraint it meets, and it is the only candidate, so no choice among candidates is made; the other options stay options. With one member, that member runs, and the construction restarts at A1 with it as S. With tied members, the decision narrows to the class, and the choice among its members is the first exit's (the objective does not rank them); S runs until a member is landed.
4. **First exit, the objective does not rank.** An unbounded part remains; or two undominated classes are traded off; or one undominated class remains with several tied members. Restart at A1 with the objective for that choice as the decision. This is the exit's reason: no option is best under every criterion of note 105 §3 item 2, and the project has no sourced criterion; it is not that no criterion picks one (maximin can attain a best where a part is unbounded).
5. **A2's exit, measure.** Exactly two undominated classes, unseparated, and the readings that flip them differ in a measured input. That input is measured where the project can measure it and the construction restarts; an ask carries no project or learner data (CLAUDE.md rule 9), as note 107 R1 measures t_p rather than asking.
6. **Third exit, built.** Exactly two undominated classes, unseparated on an open fact, S feasible and in one of them. Go on to A5 with one unknown, that fact. Each side of the cut selects a class (a class with tied members is followed by the first exit for the choice within it), and the not-determined row maps to S (A6).
7. **Held.** Otherwise: more than two undominated classes, or S out with no candidate or several. No ask is built: one cut selects between two classes only, and with S out the not-determined row has no act (A6). The draft is saved (note 105 R7 as §3 extends it). Claude's research note on the decision looks for sources that exclude or separate options, and the construction restarts at A1 when it finds one. Where S is undominated and feasible, it runs, as A6 would have it. Where S is out, what replaces it is [note 109](109-held-status-quo-resolution.md)'s question.

Wherever a case ends with S out and no setting landed (cases 3 with tied members, 4 and 7), what replaces S is note 109's question, and the note that stops the construction says that S runs and why it is out.

### Why

- **Dropping a dominated option** needs no convention. A strictly dominated act is rejected by every criterion Milnor compares (note 105 §3 item 2). A weakly dominated one is never the only best act under any of them: whatever it attains on a reading, the option that dominates it attains at least as much (note 105 review 13 checked 20,000 random tables and review 14 every table with 2 or 3 states and values 0 to 2, 21,384 criterion tables, and neither found a case where a weakly dominated act is uniquely chosen). No answer can select it, so an unknown on such a pair would have both sides select the same option, which A6 refuses.
- **Pareto across coordinates** (at least as good on every coordinate, ahead on one) is the only combination that needs no weights; a sourced order is applied as written.
- **A traded-off pair takes the first exit** because a cut that leaves a traded-off reading on one side has no act for that cell: the objective does not choose there (A6). An answer that rules those readings out would decide the pair, but no answer can be relied on to, so the open part is the objective's.
- **An unseparated pair over an open fact** is what an ask is for: a correct answer about the fact puts each reading on one side of a cut, and each side selects a class. Over a measured input it is the project's own data, which is measured, not asked.
- **Case 3** needs no convention: the class landed is the only candidate. **Case 7** holds what needs what the project does not have: one cut among more than two classes, which can return rows that disagree (note 105 D4), or a choice among several candidates for replacing S, which is a choice among undominated options (note 105 rounds 2 to 6 tried conventions for it, minimax regret by note 46 R3, "no act is chosen", a named research note, and each failed review).
- **"Never chosen"** (note 105 §3 item 2) is about choosing. A4 never lands a dominated or excluded S. Keeping S while no setting is landed is not a choice of S but the absence of a landing, and the rule says so where it happens rather than calling it a decision.

### Mechanism

A4's artefact lists: the exclusions with their constraint rows; each objective row's form (per context or aggregate), the input row of any aggregate across operating-point instances, and the input row of any order among rows; every pair of remaining options with its kind (dominates, with the winner; ties; traded off; unseparated, with what the flipping readings differ in) and its derivation; and each infinite family's argument, U, whether it is closed, and its records against outside options. The tool computes the closure, drops dominated options and dominated unbounded parts, merges ties, counts classes (a frontier as more than two unless traded off), computes C(S), and computes the case. It saves the draft at every case except the third exit, which goes on (note 105 R7 as §3 extends it). The author no longer writes a verdict.

### On the cases

- **102**: under note 105 R1 and R3 it stops at A2's exit first, because "act" has two readings. On its author's own A4 alone: options 3 and 4 fail constraints and are out; S is dominated by option 2 alone, and options 1 and 2 are unseparated, so C(S) is option 2: case 3 lands it, its dominance claim (D5) reviewed. The restart's pair, options 1 and 2, turns on the two readings of "act": A2's exit again, not an ask.
- **`pick-set-or-ordered`**: S is dominated, and one undominated option is left: the second exit.
- **`pick-fixed-ports`**: the ordered options are equal on `fidelity` and nested on `menus`, with (H) above each: (H) dominates them all, the second exit, as note 104 §4 decides.
- **`pick-star-ports`**: (O_L) has no undominated member (each member below a wider one on `menus`, all equal on `fidelity`), so it is unbounded; S is "separated from every ordered option", dominated, and C(S) is empty. Case 4: the first exit, as note 104 §5 does; S runs, dominated.
- **`pick-reading`**: its rows are `fidelity` and `evidence` (0.5 for each ordered option, an aggregate), so the ordered options, (O_L) among them, tie, and S, which fails rule 7(a) on `fidelity`, is dominated. C(S) is the tied ordered class: case 3 narrows the decision to it, and the choice among its members is the first exit; S runs until a member lands. Note 104 reached the same narrowing through `pick-set-or-ordered`.
- **`lesson-refusal-cap`**: S ("no bound") is excluded by finiteness; the finite options (N = 1, N = k per item, N = k per step, for a declared k) tie. C(S) is that tied class: case 3 narrows the decision to a finite bound, and the choice among them is the first exit, where note 68 chose by minimax regret for its own decision. S runs until then, failing the finiteness row.
- **`regime-l-terminal-value`**: every value is infinite at the operating point (its stored A4 says each bias is "minus infinity unless the planner is gain-optimal, and nothing shows either planner is"): case 1.
- **`carrier-per-act`**: its options attain the same rank and tie: case 4 (one class, tied members).
- **`pick-mixed-signatures`**, `carry-learning-cost`, `pick-star-size-bound`, `puzzle-set-standard`: no A4.
- Note 105 review 20's S = (1, 0), D = (2, 1), E = (0, 3): C(S) = {D}: case 3 lands D; the restart has D and E traded off: case 4, with D running.

### Residual

Whether each pair's kind is right (note 105 D5; 100 r14 F1; 104 r2 F1; 104 r4 F1's premise), including what the flipping readings differ in; whether a family's argument, U and closedness hold; whether each objective row was entered in the form it states; and whether a learner range was entered as readings. Note 105 R8's readers check them once §3 adds them to brief 5; until then, brief 5 checks D4 and D5 directly.

## 3. What this note changes, when adopted

- `research-asks.md` A4: its three exits rewritten as §2's cases (the names stay); A5's sentence "'Exists, is finite and is attained' is three unknowns, ordered by which options depend on them" and A6's "With several unknowns, the rows follow A5's order" struck, since case 6 builds one unknown (several facts about one setting are one indicator whose proposition conjoins them, note 105 R4).
- `procedure/ask.py`'s A4 parser takes §2's artefact and computes the case; note 105 R7's list of exits gains cases 1, 2, 3, 4, 5 and 7, so the tool saves the draft there; note 105 R8 brief 5 gains the checks of §2's residual, and brief 4's refusal of a draft with several unknowns is replaced by case 6's one unknown.
- Carried from note 105's earlier rounds: an ask has one unknown; a comparison that turns on several facts about one setting is one indicator whose proposition conjoins them (note 105 R4); a pair that note 105 R5 (c) splits into components adds the mixed settings as options, which A4 compares here, so more than two undominated classes are case 7.
- Note 105 §3 item 2's "never chosen" stands, read as §2's Why reads it.
