# Theory review 1 of note 111: A4's comparison of options and its exits (round 1, reader A)

- **Reviewer:** thread "Review note 111 round 1 (reviewer A)", reader A of round 1 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 1: reader A of a round takes the first number of the pair.
- **Not read:** reader B's review of this round, and reviews 21 and 22 of note 105 (note 105's
  current round). While finding the review file format I saw the first screen of note 105 review
  22. It is about note 105 R8 brief 4, and no finding here comes from it.
- **Reviewed:** [note 111](../../theory/111-a4-comparison-exits-resolution.md) round 1 at
  `48b7096a`, with the small fixes in `cecd2964` (R7 references, §2's residual, §3's carried
  items), and [note 109](../../theory/109-held-status-quo-resolution.md) as rescoped in `48b7096a`
  (unchanged in `cecd2964`).
- **Checked against:**
  - `docs/research-asks.md` A1 to A9 (A2's exit, A3's instances, A4's evaluation and exits, A5,
    A6), `procedure/ask.py`, and every draft under `docs/ask-drafts/`;
  - CLAUDE.md rules 1, 2 and 9 to 14; decisions 2026-11-26 "Research asks are constructed, not
    checked" and "A lesson item allows three tries at each commit site", and 2026-11-30 "A
    question a well-defined question can settle goes to the researchers";
  - notes 46 (R3), 68 (§§4, 5), 95, 103 (R2, R3), 105 (round 12: §3, R3, R5, R7, R8) and
    107 (R1);
  - the cases: note 102 and its resolution; note 104 (§§3 to 6) with the drafts
    `pick-set-or-ordered`, `pick-fixed-ports`, `pick-star-ports`, `pick-reading` and
    `pick-star-size-bound`; `lesson-refusal-cap` and note 68; `regime-l-terminal-value` and
    `carrier-per-act`; `interfaces/src/engine/session.ts`;
  - the R6 findings of note 105 reviews 5 to 20, finding by finding.
- **Method.** [`111-a4-comparison-exits-review-1-check.py`](111-a4-comparison-exits-review-1-check.py)
  (same directory; reads git objects only) prints every quote below and the stored draft fields
  cited. It also implements §2's pair kinds and classes on small tables, which it uses for B1,
  B2 and B4. I ran §2's cases by hand on each stored draft with an A4, and on note 102.

## Question

Does round 1 give the right exit on the stored drafts and on the inputs its own rules reach? Does
every position where the status quo is out and nothing lands say so and point to note 109? Does
note 109 give that position a route? Are the R6 findings of note 105 reviews 5 to 20 resolved,
reviews 19 and 20 in particular?

## Verdict

Not accepted.
- **B1** is blocking, with **no live instance**. Cases 5 and 1 can end with the status quo out
  and nothing landed, and no sentence of either note names them. Case 5 also has no exit when the
  input cannot be measured to a separating value.
- **B2** is blocking, with a **live instance**: `regime-l-terminal-value`. Under round 1's own
  readings its exit is not case 1. No act changes, because note 75 has since decided that
  decision.
- **B3** is blocking, with a **live instance**: `lesson-refusal-cap`. Both notes say its status
  quo runs, but three tries per site have run since decision 2026-11-26. No act changes. Note
  109's list of stored instances is wrong.
- **B4** is blocking, with **no live instance**. A4's family records cannot drop an unbounded part
  that is dominated piece by piece. They also cannot see a status quo that only an unbounded part
  dominates.
- **B5** is blocking. Its instance is `pick-reading`, and whether it is live is **not
  determined**: no stored artefact gives the value it turns on. The draft's case rests on a
  dominance that its stored A4 shows on one of its two objective rows only.
- **E1 to E5** are editorial. None changes an act on a stored case.

Review 19 B1 and B2 and review 20 B1, B3 and B4 are resolved in rule. Review 20 B2 is resolved
except for the positions in B1. Reviews 19 and 20's editorial findings are resolved. See
"Earlier rounds' findings".

The findings with no live instance are on inputs that §2 itself quantifies over, so W1 counts
them: "An input the tool's own rules reach from a state ordinary use produces counts as ordinary
use".

## Blocking findings

**B1. Cases 5 and 1 can end with S out and nothing landed. The summary sentence, case 5 itself,
and note 109's scope leave them out. Case 5 has no exit when measurement does not separate the
classes. No live instance.**

- **What round 1 says** (check item 1).
  - The summary sentence: "Wherever a case ends with S out and no setting landed (cases 3 with
    tied members, 4 and 7), what replaces S is note 109's question, and the note that stops the
    construction says that S runs and why it is out."
  - Note 109's status line governs "wherever note 111 lands no setting (its cases 3 with tied
    members, 4 and 7)".
  - Case 5: "Exactly two undominated classes, unseparated, and the readings that flip them
    differ in a measured input. That input is measured where the project can measure it and the
    construction restarts". Its condition says nothing about S.
- **The position** (check item 1). Take S, X and Y on one objective row, with two readings that
  differ only in a measured input: S = (0, 0), X = (2, 1) and Y = (1, 2).
  - X and Y each dominate S, and X and Y are unseparated. C(S) is two classes, so case 3 does not
    fire. No family remains, the classes are not traded off, and there is no single tied class,
    so case 4 does not fire. Case 5 fires.
  - S is dominated and keeps running while the input is measured. Case 5 does not say so, and the
    summary sentence does not list it.
  - Without case 5, this is case 7's "S out with … several" candidates, which note 109 governs.
    Case 5 takes the position first and drops both the statement and the pointer.
- **Case 5 has no end state of its own.** "Where the project can measure it" leaves out an input
  the project cannot measure. Even when it can, a measurement narrows the range without
  necessarily leaving the flip point outside it, and the restart then meets case 5 again. Note
  107 R1, which case 5 cites, has an end state for this: the status quo stands by A6 until the
  measurement moves the decision ("D1 is evaluated again if M2 puts a theory note's t_p below
  that cut"). Case 5 does not say what runs in either case, or what happens when the range still
  straddles the flip point.
- **Case 1** can be reached with S excluded, when every option left is infinite. Round 1 does not
  say whether an excluded S counts among "every option", and case 1 does not say that S runs or
  why it is out. No stored draft has this position: `lesson-refusal-cap`'s S is infinite and
  excluded, but its other options are finite.
- **Why this is blocking.** Review 20 B2 asked that every position where R6 leaves S running
  while it is out say so and route it. Round 1 does this for cases 3, 4 and 7 and claims the list
  is complete.
- **For a pass:** in case 5, say what runs (S where it is in a class, as note 107 R1 does), and
  when S is out, say so and point to note 109. Give case 5 an end state for a range that stays
  unseparated. Either way, say whether an excluded S counts in case 1, and add cases 1 and 5 to
  the summary sentence and to note 109's scope where they can end with S out.

**B2. Case 1 is not stated across readings, and A4's artefact as the mechanism lists it holds no
value to compute it from. `regime-l-terminal-value`'s values are infinite only at some of round 1's
own readings, so "On the cases" does not give it the case the text computes. Live instance:
`regime-l-terminal-value`. No act changes.**

- **What round 1 says** (check item 2).
  - Readings include "a **fact the inputs fix that A4's recorded derivation leaves open**: an
    underived proposition, or a quantity between bounds A4 computed". This is review 19 B1's fix.
  - Case 1: "Every option's value is infinite at the operating point." It does not say whether
    this means at every reading or at some reading.
  - Mechanism: "A4's artefact lists: the exclusions …; each objective row's form …; every pair of
    remaining options with its kind …; and each infinite family's argument". The tool "computes
    the case". No option's value or finiteness is in that list, so case 1 cannot be computed from
    it.
  - On the cases: "`regime-l-terminal-value`: every value is infinite at the operating point (its
    stored A4 says each bias is 'minus infinity unless the planner is gain-optimal, and nothing
    shows either planner is'): case 1."
- **What the stored A4 says.** Both options store `finite: false` with the value "Bias relative to
  g\* is minus infinity unless the planner is gain-optimal, and nothing shows either planner is".
  Whether a planner is gain-optimal is a proposition the inputs fix (the model, the basket rule,
  g\*), and the derivation leaves it open. Under round 1 that is a reading.
- **At those readings** (check item 2). If O0 is gain-optimal and O1 is not, O0's bias is finite
  and O1's is minus infinity, and the reverse holds when O1 is optimal and O0 is not. So the values
  are not infinite at every reading. Over the readings, the pair is unseparated over an open fact,
  and with S = O0 feasible and in a class, case 6 applies, not case 1. Case 6 then goes to A5. The
  stored derivation's "every answer would land in a no-decision row (A6 exit)" is where it would
  stop.
- **This is the check review 19 B1 asked for** ("Check the result on `regime-l-terminal-value`'s
  A4 and on 102's restart pair"). Round 1 did it for 102's restart and kept the round-10 sentence
  for `regime-l-terminal-value`.
- **What does not change.** Note 75 has since decided regime L's rollout score, as CLAUDE.md's
  table records, so the draft no longer decides anything. The defect is in case 1's statement,
  in the mechanism's list, and in what "On the cases" says.
- **For a pass:**
  - State case 1 across readings. "At every reading" is the reading that keeps an ask possible
    where an open fact decides finiteness.
  - Put each option's value or finiteness at the operating point in A4's artefact, so the tool
    can compute case 1.
  - Rerun `regime-l-terminal-value` under the result.

**B3. `lesson-refusal-cap`'s status quo does not run. Since decision 2026-11-26, three tries per
site run, landed when note 68 §5 separated the options with a sourced range. Note 111's "S runs
until then" and note 109's "In each, S runs today" are false for it, and it is not an instance of
note 109's question. Live instance: `lesson-refusal-cap`. No act changes.**

- **What the notes say** (check item 3).
  - Note 111: "`lesson-refusal-cap`: S ('no bound') is excluded by finiteness; the finite options
    … tie. C(S) is that tied class: case 3 narrows the decision to a finite bound, and the choice
    among them is the first exit, where note 68 chose by minimax regret for its own decision. S
    runs until then, failing the finiteness row."
  - Note 109's status line: "Stored instances: `pick-star-ports`, `pick-reading`,
    `lesson-refusal-cap` (§1)". Its §1 says: "In each, S runs today, as every status quo does until
    a setting is landed". Its §4 says that "note 68 has stated its choice for its own decision".
- **What runs.**
  - Decision 2026-11-26 "A lesson item allows three tries at each commit site": "the third
    refusal at one commit site ends the item". Its reason is "separates the options under minimax
    regret in bias, attained only at three tries per site. Ask construction A4's second exit:
    decide, no ask sent."
  - `session.ts` runs `export const REFUSED_PER_SITE = 2;`.
  - Note 68 §5: "**The derivation separates the options.** A4's second exit applies: decide".
- **What happened under round 1's terms.** The stored draft is note 68 §4's run. Under its broad
  encoding class, the finite bounds tie and S is excluded, which is case 3 with a tied class. Note
  68 §5 then sourced a narrower learner range, a new A2 input that enters "as note 46 R3 and the
  note applying it state", in round 1's words. That separated the options, and t = 3 per site was
  landed: case 2. This is note 109 §3's own route ("a source that excludes or separates
  candidates, which narrows the decision until note 111 lands one (case 2 or 3)") working.
  Calling it "the first exit, where note 68 chose by minimax regret" and saying that S still runs
  misdescribes both the route and the running state.
- **Why this is blocking.** The coordinator's brief and review 20 B2 ask what runs at each stored
  position. Note 109's scope and its claim that the held state is reached on stored work both
  rest on this instance. Note 105 R8 brief 3 ("Check that the status quo is what the landing
  places run now, by reading them") would fail the draft as it is stored.
- **For a pass:** say that the draft's status quo is stale, that three tries per site run and
  were landed by case 2 after note 68 §5's sourced range, and remove it from note 109's stored
  instances. It can be cited as an instance of §3's route instead.

**B4. A4's family records cannot drop an unbounded part that several options dominate piece by
piece, and cannot show that an unbounded part dominates S. The first gives the first exit where
dominance alone leaves an ask. The second lets a dominated S be reported as undominated, with no
pointer to note 109. No live instance.**

- **What round 1 says** (check item 4).
  - "An unbounded part is dropped only when one option (outside it, or in U) dominates every member
    of it."
  - "For each family and each option outside it, A4 records whether the option dominates every
    member of the unbounded part, and which members of U, if any, dominate the option or are
    dominated by it."
  - The Why: "**Dropping a dominated option** needs no convention."
- **(a) A part dominated piece by piece.** Take one objective row and two readings over an open
  fact. Let a family run along two endless chains, P_n = (1 − 1/n, 0) and Q_n = (0, 1 − 1/n), and
  let the outside options be A = (1, 0), the status quo, and B = (0, 1) (check item 4).
  - U is empty, so the whole family is an unbounded part.
  - A dominates every P_n, B dominates every Q_n, and neither dominates every member.
  - So the part is kept, and case 4 ("An unbounded part remains") sends the decision to the first
    exit.
  - Yet every member is dominated, and by the Why each can be dropped without a convention. What
    is left is A and B, unseparated over an open fact with S = A in a class: case 6, an ask.
  - Within one chain this cannot happen: an option that dominates a cofinal part of a rising chain
    dominates all of it. It needs an unbounded part with two ends, such as a family with two
    parameters, like a length limit and a repetition limit taken together (the kinds of option
    `pick-star-size-bound` lists).
- **(b) A part that dominates S.** Let S = (0) and a chain F_n = (1 − 1/n) be the only other
  options. Every F_n dominates S, but no finite option and no member of U does (check item 4).
  - The records hold whether an option dominates the part and how U relates to the option. They do
    not hold whether members of the part dominate the option. So the tool cannot see that S is out.
  - Case 4 fires, and the stopping note would say S runs, without "why it is out" and without
    note 109.
  - This is review 20 B2's defect, reached through a gap in the records.
- **On the stored drafts.** In `pick-star-ports` the finite ordered options dominate S directly,
  so the pair records already show S as out. No stored draft has either shape.
- **For a pass:** drop each member of an unbounded part that some option dominates, and keep only
  the members no option dominates. Record, for each family and outside option, whether members of
  the part dominate the option (none, some, or every member past some parameter value), and use
  that record for "S out" and for C(S).

**B5. `pick-reading`'s case rests on the ordered class dominating S, but the stored A4 shows that
only on `fidelity`. `evidence` is the draft's other objective row, and S has no value there. If
S's build were ahead on `evidence`, S and the ordered class would be traded off: case 4 with S
undominated, and `pick-reading` would leave note 109. Instance: `pick-reading`; whether it is live
is not determined.**

- **What round 1 says** (check item 5). "`pick-reading`: its rows are `fidelity` and `evidence`
  (0.5 for each ordered option, an aggregate), so the ordered options, (O_L) among them, tie, and
  S, which fails rule 7(a) on `fidelity`, is dominated."
- **What dominance needs.** §2: "X is at least as good as Y when it is at least as good on every
  coordinate", and each objective row is a coordinate. The draft's objective rows are `fidelity`
  and `evidence` (check item 5). `evidence` is "rule 11 ranks builds by their least e". As an
  aggregate over the build, it does not count the families a build refuses.
- **What is stored for S.** "Fails rule 7(a) at 1,142 + 435 steps under every decoder tried;
  refuses 119 families, 142.833 of 154 weight beyond the shared 1.917 (set-cost)". It has no e,
  and nothing says S's build's least e is at most 0.5. Under S, 119 families leave the build, so
  the 29 types that attain 0.5 for the ordered options may not be in it. No measurement on the
  tree (`104-measurements/readings_eval.py` measures ordered readings only) gives S's value.
- **What turns on it.** If S's least e is at most 0.5, S is dominated, as round 1 says. If it is
  above 0.5, S is behind on one row and ahead on the other, so the pair is traded off (check item
  5). Case 4 then applies with S undominated: S runs as A6 has it, and note 109's instance list
  loses `pick-reading`.
- **What does not change.** An ordered pick is decided through `pick-set-or-ordered` (note 104
  §3), whatever `pick-reading` gives.
- **For a pass:** measure S's build least e under rule 8's declared law, or give an argument that
  it is at most 0.5. Otherwise record the pair's kind as not derived and drop the case claim. This
  is note 105 D5 on a case the note itself cites.

## Earlier rounds' findings (R6 findings of note 105 reviews 5 to 20)

- **Review 20 (round 10, reader B).**
  - B1 is resolved. Case 3 (the switch) now comes before case 4. A status quo that exactly one
    class dominates is switched even with tied members, an unbounded part or traded-off classes
    left. The example S = (1, 0), D = (2, 1), E = (0, 3) now lands D, and the restart is case 4
    with D running. `pick-reading` is now case 3 (but see B5).
  - B2 is resolved for cases 3, 4 and 7. The summary sentence says S runs and why it is out, and
    note 109's question and **Governs:** line cover those positions with stored instances. Cases 5
    and 1 are B1 here, and one of the three stored instances is wrong (B3).
  - B3 is resolved. Note 109 §3 says the question is not an ask: it fails the clarity test, A2
    stops it, and it is the first exit's research note. It says what can supply a source, and that
    without one the held state is permanent. Note 111 §3 restates §3 item 2's "never chosen" to
    match. See E5 on how note 109 words the permanent case.
  - B4 is resolved. Families are sorted by U, an infinite U counts as more than two classes, and
    A4 records family against outside option. See B4 here for the records that are still missing.
  - E1 is resolved: only instances A3 flags `operating_point` count, and "No stored draft has more
    than one operating-point instance". E2 is resolved: a traded-off pair takes the first exit
    because a cut with a traded-off reading on one side "has no act for that cell". E3 is
    resolved: "a row on which the two are traded off across its contexts does not pass". E4 is
    resolved: `48b7096a`'s message says the editorial items are in the rewritten text and that
    M14 should not count their children.
- **Review 19 (round 10, reader A).**
  - B1 is resolved in rule. A reading now includes a fact A4 leaves open, so a pair unseparated
    over an open fact is case 6. A pair that flips only over a measured input is measured
    (case 5). The check it asked for on `regime-l-terminal-value` is B2 here. 102's restart pair is
    A2's exit, as before.
  - B2 is resolved. A family with one undominated member and a chain it does not dominate has an
    unbounded part (U = {m}, and every F_t lies outside what m dominates). With the review's family,
    case 4 applies unless S is out with C(S) = {m}. See E1 for the definition's wording.
  - E1 to E3 are resolved, as review 20 E1 to E3. E4: its first bullet is resolved as review 20 B3.
    Its second is resolved: note 109 now says the first position is outside its question (but see
    E4 here).
- **Review 18.** B1 (strict gain on every row) stays resolved: dominance is weak Pareto. B2 is
  resolved as review 20 B3. B3 (operating-point instances) is resolved by coordinates. B4 is
  resolved as review 20 B4. E1 to E6 stay resolved. E4 (a class with tied members) is now case 3.
- **Review 17.** B1 is resolved (Pareto, or a sourced order). B2 is resolved (traded off is its
  own kind). B3 is resolved: an excluded S has C(S) equal to every undominated class, and case 3
  handles it. B4 is resolved (families by U). E1 is resolved (102 stops at A2's exit, and its
  restart is A2's exit again). E2 is resolved: the Why lists what rounds 2 to 6 tried.
- **Review 16.** B1 (running a dominated S) is resolved by "What runs" and the summary sentence,
  except for B1 here. B2 (contexts as readings) is resolved: contexts are coordinates, and a row's
  stated form governs. B3 (computing the first exit for a family) is resolved by the U records,
  except for B4 here. E1 is resolved: rule 7(a) sits on `fidelity`, an objective row, and S is
  dominated, not excluded. E2 is resolved ("review 14 every table with 2 or 3 states and values 0
  to 2"). E3 is resolved by C(S) for an excluded S. E4 is resolved: §3 strikes A5's and A6's
  several-unknown sentences because case 6 builds one unknown. E5 is note 105 §7's, not R6's.
- **Review 15.** B1 is as 16 B2, resolved. B2 (the second exit deciding below an infinite family)
  is resolved: case 2 needs "no unbounded part remains". B3 is as 16 B1. E1 is resolved:
  exclusions are by constraint rows only. E2 is as 16 E2, resolved. E3 is resolved: §3 adds R5
  (c)'s mixed settings as options, and more than two classes are case 7. E4 (two commits) is
  resolved as review 20 E4.
- **Review 14.** B1 and B2 are resolved (weak dominance and families). E1 (the switch overlaps
  the second exit) holds as an overlap with the same act: case 2 comes first, and both land the
  one option. E2 is moot, since no claim of measured instances is made. E3 is resolved: a learner
  range "is not a reading". E5 is as 16 E4, resolved. E6 is resolved: §3 lists cases 1 to 5 and 7
  among R7's saving exits.
- **Review 13.** B1 is resolved (weak dominance, and coordinates). B2 is resolved, since the tool
  computes the closure from pair kinds, except for case 1 (B2 here). E1 is resolved (Exclusions).
  E2 is as 14 E3. E5 is resolved by note 109 §3.
- **Review 12.** F1 holds: no ask waits on a note in flight, since case 7 builds none and note 109
  is not an ask. F2 (note 68 as a reproduction) is moot for the rule. Round 1's account of note 68
  is B3 here. F3 is resolved: case 7 builds no ask.
- **Review 11.** B1 is resolved (case 7). E1 is resolved: the Why's claim about weak dominance is
  limited to "never the only best act". E5 is as 16 E4, resolved.
- **Review 10.** F1 is resolved: no minimax is borrowed, and a learner range enters "as note 46 R3
  and the note applying it state". F2 (no route to an act) is resolved for the stated positions by
  note 109 §3, except for B1 here. F3 is resolved (case 7). S1 is resolved (weak dominance). S3 is
  moot (no refusal of `send`). S4 holds: case 6 needs S feasible and undominated.
- **Review 9.** F1 is as 10 F1. F2 is as 10 F3. F3 is resolved: case 1 says "at the operating
  point", and §2 states the exits there. S1 is moot. S3 is resolved: "Every option's value is
  infinite".
- **Review 8.** F1 is resolved (open facts are readings). F2 is resolved: ties merge into classes,
  and a class with tied members is case 3 or 4. S1 is resolved: the switch is "Switch", not the
  third exit.
- **Review 7.** F1 is moot (no convention borrowed). S1 is resolved: case 1 fires only on infinite
  values, and (O_L) is case 4. S2 is resolved ("Third exit, built" is case 6 alone). S3 is
  resolved (weak dominance).
- **Review 6.** F1 (the third and fifth cases on opposite principles) is resolved: every case
  where S is out either lands C(S)'s one class or states that S runs and why, except for B1 here.
  S4 is resolved as review 5 S5.
- **Review 5.** F2 is as review 6 F1. S5 is resolved: "all remaining options tie, with the status
  quo out" is case 3 with tied members. Review 3 S5's question, which status quo the restart
  carries, is answered: case 3's restart takes the landed member as S, and case 4's restart keeps
  S running and says so.

## Checked (holds)

- **The stored drafts under round 1** (check item 7, by hand from the stored A1 to A4):
  - `pick-set-or-ordered`: S is behind on `fidelity`. On `menus`, its other objective row, S as
    modelled counts no binding alternative, so its menu is no larger than an ordered pick's (the
    stored A4 does not say this; it is the same gap as B5, but here the value is fixed by the
    model row). One undominated option is left: case 2, the second exit, as note 104 §3 decides.
  - `pick-fixed-ports`: (H) contains every other ordered option's menu at every context and is
    above each at the listed contexts, and all are equal on `fidelity`. (H) dominates every option:
    case 2 (case 3 would give the same act), as note 104 §4 decides.
  - `pick-star-ports`: (O_L) has U empty and is an unbounded part that no option dominates. S is
    dominated by the finite ordered options, which no pair record misses. C(S) is empty: case 4,
    S runs dominated, and note 109 applies. This matches note 104 §5.
  - `pick-reading`: case 3 with a tied class, if S is dominated (B5). The two readings of rule
    7(b) are E3.
  - `pick-star-size-bound`: A1 only (A2's exit). Round 1 has nothing to compute.
  - `lesson-refusal-cap`: case 3 on its stored A4. The status quo is stale (B3).
  - `regime-l-terminal-value`: B2.
  - `carrier-per-act`: the two options tie on every row at both instances. That is one class with
    two tied members and S in it, so case 4 applies, as round 1 says.
- **102.** Under R1 and R3 it stops at A2's exit. On its author's A4 alone, C(S) is option 2 and
  case 3 lands it. The restart's pair turns on the two readings of "act", which is A2's exit.
- **Pair kinds.** At each reading, a pair is ahead, behind, equal or traded off. Over the readings,
  "dominates", "tie", "traded off" and "unseparated" are exclusive and exhaustive (the check's
  `kind`).
- **Families by U.** "Closed" (every member outside U dominated by or tied with a member of U)
  with U one tied class is exactly a best member. A family that is not closed has, by the argument
  in review 19 B2, an endless chain outside what U dominates.
- **Case 3** chooses nothing among undominated options. Every member of C(S) is at least as good
  as S on every reading and ahead on one (or meets the constraint S fails), and when C(S) is one
  class no other class is passed over.
- **Note 109 §2** items 1 to 4 follow from note 105 §3 item 2 and review 18's count. Its §3 route
  (first exit, a source searched for, permanence stated) answers review 20 B3's pass condition.
- **Method.** Round 1 of a new note rederives the rule (method (b)), and `48b7096a` says how its
  editorial items should be counted (note 103 R3).

## Editorial (no change to an act on a stored case)

- **E1. The unbounded part's definition includes U.** "the family has an **unbounded part**: the
  members no element of U dominates". No element of U dominates a member of U, so read literally
  the part contains U, and "dropped only when one option (outside it, or in U) dominates every
  member of it" could never be met by a member of U. Say "the members outside U that no element
  of U dominates". Also, "drops every dominated option" in the next bullet would drop each chain
  member, since a later member dominates it. Say that an unbounded part's members are kept as a
  part (or change the rule as B4 asks).
- **E2. Case 3 says "The class is landed" and also "S runs until a member is landed".** For a
  class with tied members, nothing is landed. The decision narrows, as the summary sentence
  ("cases 3 with tied members") already says. Write "The decision narrows to the class" for the
  tied case, and keep "landed" for a single member.
- **E3. `pick-reading`'s stored A4 records two readings of rule 7(b)** ("Read instead as
  coverage …", "so under fidelity the ordered readings tie, or (under the coverage reading) none
  is admissible"). §2 says "Two readings of what a source says are not readings but A2's exit
  (R3)", and applies that to 102. R3 sends a term to A2's exit only when the readings "give
  different values". Here, read as pass or fail, no option meets 7(b) under coverage, so the
  comparison is the same under both readings. Say so in "On the cases", so that the case does not
  rest on the reader inferring it.
- **E4. Note 109's list of case 4 positions includes one that cannot be reached, and its first
  position names a question no note holds.**
  - "case 4 (first exit) with S out: … or one tied class is left". With S out, one tied class left
    means that C(S) is that class, so case 3 fires first, or that C(S) is empty with an unbounded
    part, which is the first branch. Drop the third branch.
  - "what is open there is how to ask over more than two classes". Note 111 case 7 sends that
    position to a research note that "looks for sources that exclude or separate options". Point
    to that instead, or say where the question of asking over more than two classes is held.
- **E5. Note 109 §3 calls the permanent hold "not a choice of S".** Its own §2 item 1 says
  "Keeping a dominated S is never better than landing a member of C(S)": every criterion of note
  105 §3 item 2 ranks S at or below each candidate. So a permanent hold accepts the one act that
  no criterion prefers, for want of a sourced rule to pick a candidate. That is the stated limit
  of CLAUDE.md rule 1, and the note is right not to pick a candidate without a source. State it
  as that cost, in its residual, rather than settling it by the wording "not a choice".

## Handed on

None. Every finding is on the text of note 111 or note 109.
