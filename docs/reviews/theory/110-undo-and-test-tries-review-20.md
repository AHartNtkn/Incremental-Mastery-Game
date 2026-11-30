# Theory review 20 of note 110: bounding every act at a commit site, undo and the test's cap (round 10, reader B)

- **Reviewer:** thread "Review note 110 round 10 (reviewer B)", reader B of round 10 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 20: reader A of a round takes the odd number and reader B the even one.
- **Not read:** reader A's review of this round (review 19). I did not look for it before recording this.
- **Reviewed:** [note 110](../../theory/110-undo-and-test-tries-resolution.md) at `25bd1ea6` (round
  10: defect commit `e4793b58`; side commit `25bd1ea6`, note 103 R3), its index row, the drafts
  [`undo-lessons-tests.json`](../../ask-drafts/undo-lessons-tests.json) and
  [`undo-guide.json`](../../ask-drafts/undo-guide.json), and
  [m3](../../theory/110-measurements/m3-sort-channel.ts) with its output.
- **Checked against:**
  - every finding of reviews [17](110-undo-and-test-tries-review-17.md) (reader A, `50b55fd`) and
    [18](110-undo-and-test-tries-review-18.md) (reader B, `d458cf1`), one by one (table below);
  - note 103 R2 and R3; note 107 R1; note 42 Q2 steps 1–3 and Q3; note 44 (items 1, 2 and the
    finiteness paragraph); note 68 §1 item 3, §4 and §5; note 75 §2; note 46 §2 (R3) and §5; note 15
    §7.9 item 4; theory 69 §1 and §4; note 25 C4 (c); note 105 as adopted (R5, R7, R8 brief 5);
    `docs/research-asks.md` A1–A4 and its exits; `procedure/ask.py`;
  - the decisions 2026-11-23 "Assessment is honest, not gentle (and not harsh)", 2026-11-24
    "Interfaces never perform a step that is a skill" (Consequences), 2026-11-24 "Skill tests use
    declarative dragging by default", 2026-11-24 "Rules for composed skill tests (theory/25)",
    2026-11-26 "A lesson item allows three tries at each commit site", 2026-11-26 "The session log
    marks each act on its actual inputs after a wrong commit in a test", and the 2026-11-30
    durations entries that name `cap.undo`;
  - every hit of "undo" in `docs/decisions.md`, `docs/principles.md`, `docs/vision/`, the theory
    notes and brainstorm 09 (for adopted text on undo in lessons or practice);
  - the code: `interfaces/src/engine/session.ts` (`kept`, `undo`, `submit`),
    `interfaces/src/engine/compile.ts` (`budget`, `grade`, `scriptOf`).
- **Method.** Reading; `ask.py` replay of both drafts; m3 rerun; and
  [`110-undo-and-test-tries-review-20-check.ts`](110-undo-and-test-tries-review-20-check.ts) (run from
  the repository root as its header says; writes nothing): (1) each compiled item's budget, shortest
  method and script length; (2) in a test, a wrong commit, its undo, then the shortest method's right
  acts, counting commits made against `budget`; (3) the same run without the undo, on today's offers.

## Question

Does round 10 resolve every finding of reviews 17 and 18? Are the author's claims true: lessons and
tests now take U3, with A4 separated; 4d derives that the deadline counts commits made (from §7.9
item 4's "by the deadline", the 2026-11-24 per-move log and 68 §1 item 3) and so excludes U1 and U2
in tests and, by 2.5, in lessons; A1 adds the made-cap options U5–U7 and U5′–U7′; with note 75 §2
and 68 §5's bias as inputs, U3 dominates under both maximin and regret; m3 covers 18 to 31 items;
rule 7 sets `cap.undo = 0` in every mode? Is the "commits made" reading derived, not chosen? Is the
option set complete? Does removing undo from lessons conflict with adopted text? Read fresh, does the
note follow its governing texts?

## Verdict

**Fail.** Three blocking findings:

- **B1.** The lesson-and-test separation contradicts adopted note 68 §4 item 1, which takes the
  same class, the same objective and the same shape of options and finds that "Maximin and minimax
  regret then tie every finite N, and the time cost that separates them is never reached". The note
  neither settles the conflict nor records it (CLAUDE.md "How to settle" step 2). Its regret leg
  also compares biases of policies whose gains differ, which note 75 §2's order does not define.
- **B2.** The test leg's dismissal rests on a false claim: "on the 172 items whose script is as long
  as the budget … the undo never turns a slip into a pass there". On 5 of those 172 a shorter method
  fits, and on 12 items in all a slip, its undo and a method pass within a made cap (check 2). The
  regret leg's holding values include that test leg.
- **B3.** Round 10 is labelled note 103 R2 method (a), as round 9 was. R2 alternates the defect fix
  method by round, so round 10 is method (b).

Five editorial findings, E1 to E5. By note 107 R1 they would fail the round on their own.

**What holds.**
- **The drafts reproduce.** Each draft's A1–A4 stored again under a fresh slug with `ask.py new` and
  `ask.py set` is accepted at every step, the rebuilt steps equal the stored ones, and both stop at
  A4 with "the derivation decides" (separated). `ask.py next` on the committed drafts reports the
  same exits. The fresh drafts were deleted and not committed.
- **The "commits made" reading is derived.** It is not chosen. Note 15 §7.9 item 4 sets "a move or
  time budget b" and makes success H_b, "succeed by the deadline". A time budget is never given back
  by an undo, and the move budget is its counterpart. The 2026-11-24 decision that the draft's row
  `moves logged` renders whole names undone moves as moves: "so wasted or unproductive moves
  (illegal moves, moves undone, moves that don't advance toward the goal) and time spent are recorded
  alongside the pass/fail result". 68 §1 item 3 reads the cap on the test's "length". Note 25 C4 (c),
  which states §7.9 item 4's forcing rule for budgets, prices routes "in a finite weighted graph with
  nonnegative costs". There a path's cost never falls on an undo, and a kept-commit budget would need
  an undo to refund its commit. So no text that defines the budget or the deadline gives the kept reading (E2 on one that describes the engine). `session.ts`'s "the cap
  counts these; undo is free" has none either. With the 2026-11-24 parenthetical and note 25 C4 (c)
  cited, the derivation would be tighter (E3). U1 and U2 then fail the deadline in a test, and check
  1 of review 18 measures this on 172 items. 2.5 carries the exclusion to lessons, since what F1
  reads at the cap is offered at a state both modes reach.
- **The made-cap options are present.** U5–U7 and U5′–U7′ set every value of "what the budget
  counts" against every undo value, and U2 and U6 declare u as a family with its argument. E1 covers
  the one value that is still missing.
- **The guide's U3** stands as reviews 17 and 18 found. In the class, encoding does not depend on the
  walk's undos at any law, so gains are equal at every law, and the comparison in time is the one
  note 75 §2 defines.
- **The maximin leg holds at the common worst law.** At "encodes nothing" no option holds the node,
  gains are equal, and U3's attempts are the least. That is a comparison at one law and at equal
  gain, as note 75 §2 requires. B1 is about how this squares with 68 §4, not about the arithmetic.
- **3c reads the last state at or under the cap** (17 E1, 18 E1), and its undo clause now cites 4d.
- **m3 reproduces.** The rerun output is identical to `m3-output.txt`: 183 pairs on 31 items as the
  upper bound, and 35 on 18 with whole numbers as the lower bound. 133 pairs on 29 items bind a part,
  and every one comes from the relation-field. 4a, L8's row and "What would change it" say 18 to 31.
- **Rule 7** sets `cap.undo` to 0 for the guide, the lesson and the test, and the Governs line and
  index row match.
- **No adopted text requires undo in a lesson.** Brainstorm 07 §8's "Stepping backward is free" is
  not adopted (2.6, struck). The vision documents, `docs/principles.md` and brainstorm 09 never
  mention undo. The decisions mention it only as something recorded or something with a defined
  effect, never as something offered. E4 names the two texts whose wording presupposes it.

## Measured

| Check | Result |
|---|---|
| `ask.py` replay of `undo-lessons-tests` (fresh slug) | A1–A4 accepted; steps equal to the stored draft; exit A4, separated |
| `ask.py` replay of `undo-guide` (fresh slug) | A1–A4 accepted; steps equal to the stored draft; exit A4, separated |
| m3 rerun | identical to `m3-output.txt` (183 on 31 upper; 35 on 18 lower; parts 133 on 29) |
| (1) methods of different lengths | 12 of 179 items. Shortest + 1 ≤ budget (commits made): **12**. Shortest + 2 ≤ budget (commits and undos): 6. Of the 172 with script = budget, **5** have such a shorter method |
| (2) test: wrong commit, undo, then the shortest method's right acts | 12 runs; **12 pass with commits made ≤ budget** |
| (3) the same without the undo (U3), today's offers | 12 runs; 12 pass |

## Blocking findings

### B1. The separation contradicts note 68 §4 on the same class, and the regret leg compares biases at unequal gain

**Where.** The draft `undo-lessons-tests` A4 (*Worst-case value*, *Minimax regret*, *Verdict*); 4d
*U3 against each made-cap option M* and **Lessons and tests take U3**; 4e ("Nothing for the undo
decision"); the status line, index row and "What would change it".

**The defect.**
- **The adopted text on the same structure.** Note 68 §4 item 1, live and unstruck, on the refusal
  bound: "The effect of refusals on encoding enters, by note 46 R3, as a minimax over note 42 Q2 step
  1's encoding class. A4 exits at *infinite or tie*. … Every finite N meets a law in that class that
  encodes only after more than N refusals, so the node is never held. Maximin and minimax regret then
  tie every finite N, and the time cost that separates them is never reached." Its "What is missing"
  is "a narrower declared range", which §5 then sources. The decision 2026-11-26 "A lesson item allows
  three tries at each commit site" rests on §5's sourced range, "under minimax regret in bias".
- **110's lesson leg has that structure.** Each finite option meets a law in the same class under
  which the node is never held (L+ for U3, L− for each M, and "encodes nothing" for all). The options
  differ in attempt time. 110 concludes that the time cost is reached under both criteria, which is
  what 68 §4 says does not happen. The draft cites 68 §4 only for ranging over acts ("as 68 §4's laws
  ranged over refusal records"), and A2 has no row for §4 (its units cited are §1 and §5). Review 17
  B1 called 68 §4's tie "no longer 68's derivation", but §4 is not struck, §5 does not withdraw it,
  and §5 compares in bias only because under its range "every bound that eventually encodes ties"
  under gain, at every law. That is not the case here.
- **The regret leg compares at unequal gain.** "Each option's largest gain regret is one node: U3's
  at L+, and M's at L−. Where the gain regrets are equal, the bias component decides." At L+ M holds
  the node and U3 does not, so their gains differ, and at L− the same holds the other way. Note 75 §2:
  "the comparison is lexicographic in (g, h), with h each policy's bias relative to its own gain. At
  equal gain this equals the bias relative to the common gain." The order reads h only at equal g. A
  bias difference between a holding and a never-holding policy is not a term the order defines. It
  is a second reading of "regret" beside 68 §4's, under which both regrets are one node and tie. By
  `docs/research-asks.md` A4, "where they give two readings, the term is a pending input and the
  construction takes A2's exit (note 105 R3)". Review 17 asked the author to "State which minimax note
  46 R3's 'minimax over a declared range' is (68 §5 applied regret), with its source". "Under either
  reading" answers that only if both legs hold.
- **What the maximin leg does to 68.** At "encodes nothing" all options have equal gain, and the
  comparison in time is defined. Applied to 68 §4's options, the same step would separate the refusal
  bounds in favour of the fewest refusals, which 68 §4 denies. One of the two texts is wrong on the
  same objective and class. CLAUDE.md "How to settle" step 2 says: "settle it from the results
  themselves, not by recency, and record it where the conflict lives, editing the earlier text to
  point at the resolution." Neither is done.
- **What rests on it.** If maximin is the criterion and 68 §4 is wrong there, U3 follows and 68 §4
  must be corrected with a pointer. If regret is the criterion, as the three-tries decision applied
  it, and its bias term is read as 68 §4 reads it, the lesson-and-test decision ties under the free
  class. It then takes A4's first exit, or a sourced range for how encoding depends on undo, as 68 §5
  did for refusals. 4e's "Nothing for the undo decision" would then be false.

**Against.** Note 68 §4 item 1 and §5; note 75 §2; note 46 R3; the decision 2026-11-26 "A lesson item
allows three tries at each commit site" (Why); `docs/research-asks.md` A4 (its exits, and two
readings as A2's exit); note 105 R3 and R8 brief 2; CLAUDE.md "How to settle an open question" step 2.

**For a pass.** Put 68 §4 item 1 in A2. Say which minimax note 46 R3 is for this class, with its
source. For regret, derive from note 75 §2 what the regret's second level is when the compared
policies' gains differ, or record the two readings and take A2's exit. If the result contradicts 68
§4, settle the conflict from the results and record it in 68 §4 with a pointer, in the same commit.
Then restate 4d, 4e, the status line, the index row and "What would change it".

### B2. "The undo never turns a slip into a pass" on the 172 items is false where a shorter method fits

**Where.** The draft's A4, *The test leg does not change this*: "Under a made cap, on the 172 items
whose script is as long as the budget, a run with an undo has fewer than budget commits left for the
script, so the undo never turns a slip into a pass there." Note 4d, *The test leg*, says the same.

**The defect.**
- `budget` is the longest method's length (`compile.ts`), and `grade` passes when "some method has
  every step done". The script is one method. 12 compiled items have methods of different lengths.
  On all 12, the shortest method plus one commit fits the budget, and on 5 of the 172 a shorter
  method fits beside a script as long as the budget (check 1). Run in a test with a made cap, a wrong
  commit, its undo and the shortest method pass within the budget on all 12 (check 2). So on 12
  items an undo turns a slip into a pass under every made-cap option. That is 5 of the 172, plus the
  7 with a short script that the sentence leaves out without saying what happens on them.
- Under U3 on today's offers the same 12 runs pass without the undo (check 3), since the wrong commit
  is written to `wrong` and the step stays offered. Under 69 §4 whether they pass turns on item 3's
  open question, whether a wrong product sits beside the right one in the grade, which 3c leaves to
  the compiler. So M and U3 may differ in the test leg on these 12 items, by a source still open.
- The other reason, "The worst case, and the largest regret, are set at laws where the node is never
  held", is true of the worst case. It is not true of regret. Each option's largest regret is set
  against another option that holds the node (M at L+, U3 at L−), and that holding value includes its
  scored items. Where M recovers a holder's slip that U3 cannot, the holding term the pairing compares
  is larger under M, against the direction the pairing needs. The gap might close (for instance, if
  every supremum is attained on records without slips), but the note does not show it.

**Against.** `compile.ts` (`budget`, `grade`); theory 69 §4 item 3; 3c (iii)'s placement of that open
question; check 1–3; the draft's own regret pairing.

**For a pass.** Replace the claim with the measured one (12 items, 5 of them among the 172). Then show
that the test leg cannot move either criterion's comparison, or carry it into the regret comparison.

### B3. Round 10 repeats method (a); note 103 R2 makes it method (b)

**Where.** The round-10 header: "**Round 10 patches the named text** (note 103 R2, method (a))"; the
defect commit's message. Round 9's header is also method (a).

**The defect.** Note 103 R2: "Defect fixes alternate by round between patching and rederiving the
affected step, until M14 separates them." Rounds 2 to 9 alternate (b), (a), …, (b), (a), so round 10
re-derives the affected steps. Reviews 17 and 18 each checked the alternation ("Round 8 was (b) and
round 9 is (a)"). M14 counts children per defect fix by method, so a second (a) in a row corrupts
the measurement R2 exists for. The defect commit did rebuild the draft's A1–A4 and rewrite 4c and 4d.
If that is a re-derivation, the record mislabels it. If it is a patch, the round broke R2.

**Against.** Note 103 R2 and M14; the round headers of 110.

**For a pass.** State the method the round actually used. If it was (a), round 11 does not make up for
it: say so in the header, so M14 can leave round 10 out or count it as it was, and use (b) next.

## Editorial findings

- **E1. One undo value an adopted decision names is not in A1.** The decision 2026-11-30 that drops
  `cap.tries_per_site` says "cap.undo stays per mode, and its form (per run or per site, U2 or U3)
  waits on 110 §4". A1's "undo offered" has a per-site bound (U2, U6) but no per-run bound ("at most u
  undos in the item"). Every argument in A4 covers it: under a kept cap one undo passes past the
  deadline, and under a made cap the L+ and L− pairing applies. Add the value, or state the arguments
  over "any setting that allows at least one undo". Say too that "none" with each budget value is one
  set of runs, so U3 stands for all three (note 105 R5 (a), each option one setting of every
  component).
- **E2. A row that uses "budget" with the kept reading is not quoted.** The row `undo bound
  published` renders the whole 2026-11-30 durations paragraph, which says "A scored item (test mode)
  is at most budget kept commits plus cap.undo.test undos and redos". `docs/research-asks.md` A4:
  "quote what each constraint row that uses the term says it is, and derive from that text first."
  It prices the engine "as the engine runs it", so it describes the status quo and does not define the
  deadline. Say so in the derivation.
- **E3. The deadline derivation leaves out its strongest words.** It cites "Every drop is logged as a
  named move with its time" and stops there. The sentence goes on: "(illegal moves, moves undone,
  moves that don't advance toward the goal)". That names an undone move as a move. Note 25 C4 (c)'s
  graph with nonnegative costs, in which the same forcing rule is stated, shows that a
  route's cost never falls on an undo. Cite both.
- **E4. "Undo" means two acts, and two adopted texts need a pointer at adoption.**
  - The row `undo with previews` (note 25 C4 (c), "A hover reveals its specified preview, undo
    restores the committed state, and only the drop commits") is about leaving a drag before its
    drop. It returns to the committed state and withdraws no commit. The draft cites it for U0's loop,
    and rule 7's "No mode offers undo" could be read as banning that cancel too. Say that rule 7
    removes the withdrawal of a kept commit, and drop the citation from U0.
  - The decision 2026-11-26 "The session log marks each act on its actual inputs after a wrong commit
    in a test" says "Undo restores the state before the wrong commit". It is a test rule with no
    object under rule 7. The Governs line should name it, so the adopting commit can banner the
    clause (CLAUDE.md: "never leave two live versions").
- **E5. Idle undo clauses.** Under rule 7 no undo is made, but 3e, 3f and rule 6 still count "a kept
  commit or an undo" and "plus undos". Say they read zero, or drop them.

## Handed on

- **Durations builder:** `procedure/durations.py` still prices a test at `budget + 1` while 110 is
  open. With U3, `cap.undo.test = 0` and F1, the price becomes `budget` once 110 is adopted.
- **Session owner:** `session.ts`'s "the cap counts these; undo is free" has no source. Under rule 7 it
  goes with the undo.

## Earlier rounds' findings

| Finding | Status at `25bd1ea6` |
|---|---|
| Review 17 B1 (the tie omits the bias level) | Partly resolved: note 75 §2 and 68 §5's bias are A2 rows, and the bias level is evaluated. The evaluation contradicts 68 §4 and compares biases at unequal gain in its regret leg (B1), and its test-leg step is false on 12 items (B2). |
| Review 17 E1 ("there" in 3c) | Resolved: the last state at or under the cap, and the other reading is said to touch the grade, not the form. |
| Review 17 E2 (m3's probes) | Resolved: 18 to 31 items, the lower bound with whole numbers. |
| Review 17 E3 (side items in the defect commit) | Resolved this round: the R5 citation is in the side commit. |
| Review 17, handed on (durations; the 69 pointer) | Durations: open, see Handed on. Pointer: unchanged and lawful. |
| Review 18 B1 (what the deadline counts; the missing option) | Resolved as to the reading: commits made is derived (What holds; E2 and E3 on how it is written), U1 and U2 are excluded, and the made-cap options are listed (E1 on the per-run value). The decision it leads to has B1 and B2. |
| Review 18 E1 ("last") | Resolved. |
| Review 18 E2 (U2 a family) | Resolved: declared, with its argument. |
| Review 18 E3 (shape channel) | Resolved: the parts' channel lies on the same items. |
| Review 18 E4 (R5 (c) citation) | Resolved in `25bd1ea6`: R5 (a), at the pairs. |
| Review 18, handed on (durations; session) | Open: see Handed on. |
