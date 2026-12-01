# Theory review 17 of note 110: bounding every act at a commit site, undo and the test's cap (round 9, reader A)

- **Reviewer:** thread "Review note 110 round 9 (reviewer A)", reader A of round 9 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 17: reader A of a round takes the odd number.
- **Not read:** reader B's review of this round. I did not look for it before recording this.
- **Reviewed:** [note 110](../../theory/110-undo-and-test-tries-resolution.md) at `81f94c9c` (round
  9: defect commit `5e2c1447`, note 103 R2 method (a); side commit `81f94c9c`, R3), its index row,
  its measurements [m2](../../theory/110-measurements/m2-display-offers-at-cap.ts) and
  [m3](../../theory/110-measurements/m3-sort-channel.ts), the drafts
  [`undo-lessons-tests.json`](../../ask-drafts/undo-lessons-tests.json) and
  [`undo-guide.json`](../../ask-drafts/undo-guide.json), and the defect commit's edit of theory 69 §4
  item 1.
- **Checked against:**
  - every finding of reviews [15](110-undo-and-test-tries-review-15.md) (reader A, `da40aed6`) and
    [16](110-undo-and-test-tries-review-16.md) (reader B, `525aa16`), one by one (table below);
  - note 103 R2 and R3; note 107 R1; note 42 Q2 steps 1–3 and Q3; note 68 §1, §4 and §5 (its
    pattern, `lesson-refusal-cap.json`); note 46 §2 (R3) and §5; note 75 §2; note 15 §7.9 item 4,
    §7.10 item 3 and §7.18 rule 6; theory 69 §1, §4 and §5 and the decision 2026-11-26 "Compiled
    items take their offers from the display; until then the gate report says so"; note 105 as
    adopted (R7, R8 brief 5); `docs/research-asks.md` A1–A4 and its exits; `procedure/ask.py`;
    CLAUDE.md "How to settle an open question" step 2 and the repo conventions;
  - the decisions 2026-11-23 "Assessment is honest, not gentle (and not harsh)" and 2026-11-24
    "Interfaces never perform a step that is a skill" (Consequences);
  - the code: `interfaces/src/engine/session.ts` (`undo`), `game/src/ui/ItemRunner.tsx`,
    `procedure/construct.py` (`fits`), grade 4's `translation.json` (`field_templates`).
- **Method.** Reading, plus three runs.
  1. **ask.py rerun.** In a detached worktree of `81f94c9c`, each draft's A1–A4 artefacts were
     extracted and stored again under a fresh slug with `ask.py new` and `ask.py set` in order. The
     tool accepted every step and took the same exits ("the objective does not rank this decision
     where the game runs" for `undo-lessons-tests`; "the derivation decides" for `undo-guide`).
     `ask.py next` on the committed drafts reports the same exits.
  2. **m3 rerun.** `m3-sort-channel.ts` run from the root reproduces `m3-output.txt` byte for byte.
  3. **m3 split.** [`110-undo-and-test-tries-review-17-check.ts`](110-undo-and-test-tries-review-17-check.ts)
     (run from the root as its header says; writes nothing) probes m3's pairs with three probe sets
     and counts them per producing template.

## Question

Does round 9 resolve every finding of reviews 15 and 16? Are the author's claims true: the undo
exits now come from `ask.py` (a tie for lessons and tests with U0 and U4 infinite, and "separated",
U3, for the guide); F2's exclusion is derived from note 15 §7.9 item 4; m3 finds the sort channel
(183 pairs on 31 items), legitimate under 69 §1, affecting only the test leg; theory 69 §4 item 1 now
holds only a pointer? Is the tie a correct A4 first exit under note 105 R8 brief 5, with no option
dominating? Is "infinite" sourced for U0 and U4? Is editing adopted theory 69, even with a pointer,
lawful before 110 is adopted? Read fresh, does the note follow its governing texts?

## Verdict

**Fail.** One blocking finding:

- **B1.** The tie for lessons and tests stops at the first level of a lexicographic objective. At
  the common worst law (the node never held) every finite option has the same gain, and the second
  level, bias, reads the time spent on attempts, where U3 is cheapest. That is how adopted note 68 §5
  and this round's own `undo-guide` draft read bias. The draft instead calls the never-held node's
  bias "the most negative attainable", which is the −∞ that note 75 §2 says comes from centring on
  g\* and is "not the order note 46 adopts". Note 75 §2 is disposed as "does not bear" in A2. So
  maximin does not tie, and minimax regret's bias level is not evaluated. A4's first exit is not
  shown.

Three editorial findings, E1 to E3. By note 107 R1 they would fail the round on their own.

**What holds.**
- **The drafts exist and the tool takes their exits.** Both drafts carry A1–A4 and the exit step.
  Rerun (method 1), `ask.py` accepts each step and takes the same exits. 4c, 4d and 4e cite them.
  2.5's framing is now a reading of the decision's text, which runs no construction, and the test leg
  takes no A2 stop. Review 16 B1 is answered as to form. B1 here is on the tie's content.
- **U0 and U4 are infinite, with sources.** U0 is what runs: `session.ts` `undo` has no bound
  ("undo is free"), and `ItemRunner.tsx` enables Undo whenever something is kept. Commit, undo and
  the same commit then repeat without end (L1, measured). The draft's rows quote note 44's
  finiteness paragraph ("Unrestricted pauses, retries within an item, … cannot support a hard
  wall-clock guarantee"), item 1 ("Expand the published task protocol into its possible
  executions") and item 2 ("Use one count per kind of commit"). Together these make U4's re-commits
  counted, so U4 has U0's executions. The decision 2026-11-30 on durations refuses an item with no
  `cap.undo`. Both are excluded on both instances. This matches the pattern of 68 §4, whose
  unbounded option was infinite on the same rows.
- **The guide's U3.** The class names one dependence of encoding ("dependence on the first practice
  record"). The walk's own record precedes it, and "Show me how" follows the verdict. So every finite
  option has the same encoding law, and the options differ in time only, where U3 is least. The
  argument is sound, and B1 turns on that same time argument.
- **F2 from §7.9 item 4.** "H_b the chance the search and execution succeed by the deadline" puts
  success on what holds by the budget. A run that passes at kept = budget and then acts has
  succeeded. F2 fails it, and F1 never offers the act. The exclusion no longer leans on the
  2026-11-23 decision, and it is the same reading that excludes (iv). Review 15 B1 is answered (E1 on
  which state "there" names).
- **The sort channel is recorded and argued.** m3 reproduces exactly (method 2). The 69 §1 argument
  holds as a reading. 69 §4 item 1 itself computes legal bindings from "the ports' declared sorts".
  69 §1 calls an offer set legitimate when it reads only "the public display and the instrument
  conventions". 69 therefore counts the sorts among what legitimate offers read. The fallback ("If
  that reading fails") says what the channel does under each undo option. Review 15 B2 is answered,
  subject to E2 on the counts and B1 on "the objective does not reach" the test leg.
- **Theory 69 §4 item 1's pointer is lawful.** The sentence now reads "([Note 110] 3c, in review,
  derives what an item's stopping rule does to these offers at its cap.)". It states no rule, and it
  narrows nothing. Every word of item 1 that 69's decision adopted is unchanged against `67124fd~1`.
  It labels 110 as in review. No decision or convention forbids a cross-reference in an adopted note.
  "How to settle" step 2 and the supersession convention govern changes to what a text rules, and
  this changes nothing that 69 rules. Reviews 15 E1 and 16 E5 asked for exactly this ("Keep at most a
  pointer until 110 passes"). Note 68 carries such a pointer since 110's round 6. Adoption will have
  to confirm the pointer, and withdrawal will have to remove it. E3 covers which commit it went in.
- **F1 meets both halves of 69 §1.** The budget enters as "the published task protocol" (note 44
  item 1) and as "part of the task specification" (68 §1 item 1). The runner's display of it is
  handed on in 4e.
- **Note 103.** Round 8 was (b) and round 9 is (a). There are two commits, but see E3.

## Measured

| Check | Result |
|---|---|
| `ask.py` replay of each draft's A1–A4 (fresh slug) | every step accepted; exits as committed: `infinite_or_tie` (lessons and tests), `separated` (guide) |
| m3 as committed | reproduces `m3-output.txt` exactly: 183 pairs, 31 items |
| m3's pairs, (a) m3's probes "1/2", "apple", "x=1" | 183 on 31 items. Relation-field 164 pairs on 29 items (all three close). Equation-field 15 on 5 (**only "1/2" closes**). Answer-field 4 on 2 |
| (b) whole numbers "7", "0", "1000000" | **35 on 18 items**. Relation-field 31 on 16, answer-field 4 on 2, equation-field 0 |
| (c) "1÷2", "x", "x = 1", "5 × b = 16", "3 + 4 = 7", "1.5", … | 183 on 31. Equation-field 15 on 5, **closed only by "1.5"** ("1÷2" and the equations fit) |

## Blocking findings

### B1. The lesson-and-test tie omits the bias level, where the options differ in time

**Where.** `undo-lessons-tests.json` A4 derivation: "Its gain contribution is 0, and its bias is the
most negative attainable. *Maximin.* The law that encodes nothing gives every option the same value
… Tie. *Minimax regret.* … the supremum of regret is the node's full value for every finite option.
Tie." Also: "The objective never reaches the test leg or the time cost (U3 is cheapest) that would
separate the options". Its verdict is `infinite_or_tie`. A2 disposes note 75 §2 as "does not bear".
The note's 4d *Together* says "Maximin and minimax regret tie every option, whatever the test leg's
values". 4a: "the objective does not reach (4d), so 4d's tie does not depend on it". The status line
and the index row say "a tie".

**The defect.**
- **The objective is lexicographic.** The draft's own `objective` row (note 46 §5): "First keep as
  much of the course as can be kept for good. Then, among the ways of doing that, minimize the total
  time spent not knowing it." Where the first level ties, the second decides.
- **At the common worst law, gain ties and bias does not.** Under "the law that encodes nothing",
  every finite option leaves the node never held, and A3 reschedules the failed lesson "with the same
  profile". The gains are equal. The options still differ in the time each lesson attempt takes:
  U1 and U2 add undos and re-commits to U and H, and U3 adds none.
  - Adopted note 68 §5, in the pattern 110 cites: "Under gain, every bound that eventually encodes
    ties, so the comparison is in bias. Bias is node-days held, less the time spent on attempts."
  - This round's `undo-guide` draft, at equal gain: "the option with less time has a bias at least as
    large, since lesson time is study time not spent elsewhere … U3 is at least as good as every
    finite option … and strictly better wherever an undo is possible". On the lesson leg's worst law,
    that same argument gives U3 the largest worst-case value.
  So the maximin values are not equal, and U3's is at least every other finite option's.
- **"The most negative attainable" is the centring note 75 §2 rejects.** Note 75 §2: "the comparison
  is lexicographic in (g, h), with h each policy's bias relative to its own gain. At equal gain this
  equals the bias relative to the common gain. … The −∞ of A4 comes from centring both policies on g\*
  instead, and that is not the order note 46 adopts." A2 marks §2 "does not bear", with the reason
  that undo reaches the planner "only through encoding and U and H". Yet U and H are exactly what the
  second level compares. That is a missing text in R8 brief 2's sense. It is also the reading that
  makes the time cost unreachable.
- **Minimax regret is stopped at gain.** Every finite option's supremum of gain regret is one node,
  which ties the first level. The derivation does not carry regret to bias, as 68 §5 did. Where the
  first level ties, the second level of the lexicographic regret has to be evaluated before "tie" is
  claimed.
- **The pattern cited is not the adopted one.** 68 §4's tie (`lesson-refusal-cap.json`) has the same
  shape. 68 §5 re-ran A4 and compared in bias. 68 §4's "tie" is no longer 68's derivation, so "as
  note 68 §4 recorded its own" does not license the stop.
- **What rests on it.** A4's first exit, the test leg's "never reached" (4d), the fallback for the
  sort channel ("so 4d's tie does not depend on it", 4a), 4e's "missing input", the status line, the
  index row and "What would change it". Under maximin the derivation may separate in favour of U3,
  which would decide undo in lessons and tests. Under minimax regret, the test leg may then be
  reached.

**Against.** Note 46 §5 (the `objective` row); note 68 §5 ("Bias is node-days held, less the time
spent on attempts"); note 75 §2; the `undo-guide` draft's own A4; `docs/research-asks.md` A4 (its
first exit: the objective "ties, for every option at the operating point"); note 105 R8 briefs 2 and
5.

**For a pass.** Bring note 75 §2 into A2 as an input. In A4, evaluate both levels of the objective
at the worst laws, with bias as 68 §5 and 75 §2 read it. State which minimax note 46 R3's "minimax
over a declared range" is (68 §5 applied regret), with its source. If the result separates, take
A4's second exit and decide. If it ties at both levels, show that, and re-store A4 with `ask.py`
(which voids nothing beyond A4). Then restate 4d, 4e, the 4a fallback, the status line and the index
row to match.

## Editorial findings

- **E1. Which state "there" names in 3c.** "Whether a run succeeded is settled at kept ≤ `budget`, by
  the grade of its state there". The exclusion of F2 needs "there" to be the last state with kept ≤
  budget. F1's "its verdict is … the item's H_b event" needs the same. "Succeed by the deadline" also
  reads as "a passing state reached by the deadline". On that reading a run that passes below the cap
  and then breaks its state is failed at submit under F1 too, which the note concedes arises "under
  every form alike". It does not separate F1 from F2, so it does not block. Say which state is read,
  and that the other reading touches the grade, not the cap's form.
- **E2. m3's probes are not drawn from the producing template's language, and the counts depend on
  it.** The equation-field's language is "numbers, one letter and the signs + − × ÷ =". On its 15
  pairs (5 items) only "1/2" closes the consumer, and among entries that language holds only a
  decimal "1.5" does. "1÷2" and the equations fit (check, rows a and c). "apple" and "x=1" are not
  in the relation-field's language ("one relation word … and its quantities in role boxes").
  Whole numbers, which every field takes, close **35 pairs on 18 items** (row b). So "survives 69 §4
  on those 31 items" holds where the fields take fractions or decimals, and the note does not show
  that they do. Give the counts per template with probes from each template's language, or say the
  31 is an upper bound and 18 a lower one. The fine-grained sorts also deserve a line: a whole number
  closes the pairs in row b because their ports' sorts are narrower than "a number".
- **E3. Two side items in the defect commit (note 103 R3).** The 69 §4 item 1 pointer (a citation
  item, by the note's own account "keeps only a pointer") and the dropped rule 8 stub clause (an idle
  side claim, reviews 15 E2 and 16 E6) are in `5e2c1447`. R3 puts "fixes to side or citation items"
  in their own commit, "to keep M14's counts … free of side fixes' children".

## Handed on

- **Durations builder:** `procedure/durations.py` lines 48 and 250 still price a test at
  `budget + 1` "while theory 110 §4a leaves open … F1 … or F2". Unchanged until 110 is adopted.
- **The 69 pointer:** whichever way 110 ends, its last round confirms or removes the pointer in 69 §4
  item 1, and in note 68.

## Earlier rounds' findings

| Finding | Status at `81f94c9c` |
|---|---|
| Review 15 B1 (F2's exclusion not from the 2026-11-23 decision) | Resolved: derived from §7.9 item 4, as (iv)'s. The decision is no longer cited as the source. 69 §4 item 3's open question is placed below the cap, under every form (E1 on the state read). |
| Review 15 B2 (the sort channel survives 69 §4) | Resolved as to recording: m3 measures it on all items, 4a argues it legitimate under 69 §1 and states the fallback. E2 on the counts. Its "the objective does not reach" rests on B1. |
| Review 15 E1 (69 §4 item 1 edit; F1 and "no offer depends on the traces") | Resolved: a pointer only, and F1 reads a published parameter. |
| Review 15 E2 (rule 8's stub clause) | Resolved: dropped. |
| Review 15 E3 (eleven templates; m2 scope and citation) | Resolved in `81f94c9c`: twelve; m2 a lower bound; the right product's visibility cited to `display`. |
| Review 15, handed on (durations; compiler carries the sort channel) | Durations: open, see Handed on. Compiler: 4e hands the sort channel on. |
| Review 16 B1 (exits taken without a committed draft, note 105 R7) | Resolved as to form: both drafts committed, the exits taken by `ask.py`, and 2.5's framing and the test leg no longer named as exits. B1 here is on the tie's content. |
| Review 16 E1 (twelve templates) | Resolved. |
| Review 16 E2 (4a's condition) | Resolved: worded on the checker's verdict. |
| Review 16 E3 (both halves of 69 §1; runner shows no budget) | Resolved; the runner is handed on in 4e. |
| Review 16 E4 (F2's bridge from grade-at-submit) | Resolved: added to 3c's (iii). |
| Review 16 E5 (69 rule text changed) | Resolved: a pointer only (E3 on its commit). |
| Review 16 E6 (rule 8's stub clause) | Resolved: dropped. |
| Review 16 E7 ((iv) under 69 §4) | Resolved: (iv) now says how its run is offered under 69 §4. |
| Review 16, handed on (durations; runner) | Durations: open. Runner: handed on in 4e. |
