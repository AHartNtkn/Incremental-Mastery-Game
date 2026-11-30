# Theory review 21 of note 110: bounding every act at a commit site, undo and the test's cap (round 11, reader A)

- **Reviewer:** thread "Review note 110 round 11 (reviewer A)", reader A of round 11 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 21: reader A of a round takes the odd number.
- **Not read:** reader B's review of this round. I did not look for it before recording this.
- **Reviewed:** [note 110](../../theory/110-undo-and-test-tries-resolution.md) at `8fa3f2f3` (round
  11: defect commit `59ac1301`, note 103 R2 method (b); side commit `8fa3f2f3`, R3, the pointer in
  note 68 §4 item 1), its index row, the drafts
  [`undo-lessons-tests.json`](../../ask-drafts/undo-lessons-tests.json) and
  [`undo-guide.json`](../../ask-drafts/undo-guide.json), and
  [m3](../../theory/110-measurements/m3-sort-channel.ts) with its output.
- **Checked against:**
  - every finding of reviews [19](110-undo-and-test-tries-review-19.md) (reader A, `d1d15ac1`) and
    [20](110-undo-and-test-tries-review-20.md) (reader B, `2f4e101d`), one by one (table below);
  - note 103 R2 and R3; note 107 R1; note 25 C4 (c); note 42 Q2 steps 1–3 and Q3; note 44 (items 1,
    2 and the finiteness paragraph); note 46 §2 (R3) and §5; note 68 §1, §4 (and its draft
    `lesson-refusal-cap.json`, A4) and §5; note 75 §2; note 15 §7.9 item 4; theory 69 §1 and §4;
    note 105 as adopted (R5, R7, brief 5); `docs/research-asks.md` (A4, A5 "Its terms, quoted") and
    `procedure/ask.py`;
  - the decisions 2026-11-23 "Assessment is honest, not gentle (and not harsh)", 2026-11-24
    "Interfaces never perform a step that is a skill" (Consequences), 2026-11-24 "Skill tests use
    declarative dragging by default", 2026-11-26 "A lesson item allows three tries at each commit
    site", 2026-11-26 "The session log marks each act on its actual inputs after a wrong commit in a
    test", and the 2026-11-30 durations entries;
  - CLAUDE.md "How to settle an open question" step 2 and "Repo conventions" ("Never leave two live
    versions");
  - the code: `interfaces/src/engine/session.ts` (`kept`, `undo`), `interfaces/src/engine/compile.ts`
    (`budget`, `grade`), `procedure/durations.py` (`cap.undo`).
- **Method.** Reading, plus three runs. Nothing written by the runs is committed.
  1. **ask.py rerun.** In a detached worktree of `8fa3f2f3`, each draft's stored A1–A4 artefacts were
     set again in order under a fresh slug with `ask.py new` and `ask.py set`. Every step was
     accepted. The rebuilt steps equal the stored ones, and the exits are the stored ones:
     `undo-lessons-tests` stops at A4's first exit ("the objective does not rank this decision"),
     `undo-guide` at A4 "the derivation decides". `ask.py next` on the committed drafts reports the
     same exits.
  2. **m3 rerun.** `m3-sort-channel.ts` run from the root reproduces `m3-output.txt` byte for byte
     (183 pairs on 31 items; whole numbers as parsed close 0; parts 133 on 29).
  3. **Review 20's check rerun.**
     [`110-undo-and-test-tries-review-20-check.ts`](110-undo-and-test-tries-review-20-check.ts)
     reproduces its counts: 12 items with methods of different lengths, 5 of them among the 172 whose
     script is as long as the budget; 12 of 12 test runs (wrong commit, undo, shortest method) pass
     with commits made ≤ budget; 12 of 12 pass without the undo on today's offers. Under the primed
     count (undos counted too), 6 of the 12 have room.

## Question

Does round 11 resolve every finding of reviews 19 and 20? In particular: is "accepted commits, kept or
later undone" derived from the texts? Is the regret tie correct at gain, with bias read only at equal
gain? Is editing adopted note 68 §4 with a pointer lawful, and if not, which route does "How to
settle" require? Read fresh, does the note follow its governing texts?

## Verdict

**Fail.** One blocking finding:

- **B1.** The tie in lessons and tests rests on reading the regret's second level as undefined when
  the compared policies' gains differ. Note 75 §2 does not say that. It defines each policy's bias
  relative to its own gain, finite whether or not the gains are equal, and Blackwell's criterion,
  which note 46 adopts and 75 §2 reads, gives the regret a defined constant term at unequal gain.
  "Bias is read only at equal gain" holds for the pairwise order, not for regret. Note 68 §4's
  regret half, which the note keeps as its support, rests on the same "most negative attainable"
  centring as the maximin half the note rejects. So the tie is not derived: at best the sources give
  two readings, which is A2's exit, not A4's first exit.

Six editorial findings, E1 to E6. By note 107 R1 they would fail the round on their own.

**What holds.**
- **The drafts reproduce, and the exits are the tool's** (method 1).
- **"Accepted commits, kept or later undone" is derived.** In a test the deadline reading of round
  10 stands (review 19 and 20 both found it derived), now with "moves undone" and note 25 C4 (c)'s
  nonnegative-cost graph cited. A test refuses nothing at kept < budget, so there accepted equals
  made. In a lesson, counting refused commits would leave the script unfinishable after one refusal
  (the script is as long as the budget on 172 items), against the three-tries decision, which offers
  the second and third tries after a refusal. A refusal is feedback after a move, where 2.5 lets the
  modes differ, and the lesson state after a refusal, with its accepted commits, is the state a test
  reaches with the same accepted commits, so 2.5 makes the offers there follow the test's count.
  Kept-cap counts are excluded in a test by the deadline and carried to lessons by 2.5. What is left
  is "accepted" and "accepted and undos", and both stay as options (U5–U9, primed). Rule 3 now gives
  `cap.kept_at_commit` one meaning in every mode (accepted ≤ budget). Review 19 B1 is resolved.
- **The first level of the regret comparison ties.** L+ and L− are in note 42 Q2 step 1's class
  (encoding may depend on the first practice record, and undos are in it), and each gives one side a
  gain regret of one node. Neither option's largest gain regret is less than one node. The test leg
  cannot raise it above one node: in the class a scored item cannot encode, and with s ≤ 0.10 drawn
  fresh per scored item an encoded node is eventually held under every option (method 3 confirms the
  12 items the note now states). Review 20 B2 is resolved. B1 is about the second level only.
- **The maximin half of 68 §4 does fail under 75 §2.** At the common worst law (nothing encoded)
  every option has the same gain, each bias is finite relative to its own gain, and attempt time
  separates them. 68 §4's "same value" took the never-held policy's bias as "the most negative
  attainable" (`lesson-refusal-cap.json`, A4), which is the centring 75 §2 names as the source of
  "the −∞". B1 is that the regret half shares that premise.
- **The pointer in 68 §4 item 1 is lawful in route.** CLAUDE.md "How to settle" step 2 asks, for
  conflicting texts, to settle from the results, record it where the conflict lives and edit the
  earlier text to point at the resolution. The side commit does that, says "in review", and puts it in
  its own commit under note 103 R3. 68 §4 item 1 is a record of an A4 run, not decided text: the
  three-tries decision rests on §5's range, so no decision entry is needed (as with the 69 §4 pointer,
  which reviews 17–20 found lawful). Two conditions follow from that route, not from a different one:
  the pointer must follow what 110 settles (B1 changes it), and when 110 is adopted the half must be
  struck or bannered at 68 §4, not left live beside a pointer (E6).
- **Round 10's method is recorded as labelled, and round 11 is (b).** Rounds 9 and 10 were labelled
  (a); R2's next is (b), and the header says round 10 should be left out of M14 or counted as
  labelled. Review 20 B3 is resolved.
- **The guide's U3 stands,** now with the corrective walk (review 19 E4): its acts are directed (68
  §1 item 5), the record the class names is the first practice record, which ended at the third
  refusal, so no declared law makes encoding depend on the walk's own undos. Gains are equal at every
  law, so the comparison is in bias at equal gain under either reading of B1.
- **m3's bound is restated** as at most 31 items in the status line, 4a, "What would change it" and
  the index row (review 19 E2; E2 below on L8's row).

## Measured

| Check | Result |
|---|---|
| `ask.py` replay of `undo-lessons-tests` (fresh slug) | A1–A4 accepted; steps equal to the stored draft; exit A4 "infinite or tie" |
| `ask.py` replay of `undo-guide` (fresh slug) | A1–A4 accepted; steps equal to the stored draft; exit A4 "separated" |
| m3 rerun | identical to `m3-output.txt` |
| review 20 check rerun | 12 items with methods of different lengths (5 among the 172); 12/12 pass with an undo within an accepted cap; 12/12 pass without it on today's offers; 6 of 12 have room when undos count too |

## Blocking findings

### B1. The regret's second level is defined at unequal gain; the tie is not derived

**Where.** 4d, *U3 against each accepted-cap option M*: "The second level is not reached at those
laws, since the gains differ there and bias is read only at equal gain. … That comparison is not
defined, and it is withdrawn." The same in the draft's A4 (*Minimax regret*: "the second level is not
reached at those laws: the gains differ there, and `bias at its own gain` compares bias only at equal
gain"); 4d's opening ("Bias is read only at equal gain"); 4d *Note 68 §4* ("Its regret half agrees
with the tie above"); 4e; the status line, the index row and "What would change it".

**The defect.**
- **What 75 §2 says.** The A2 row `bias at its own gain` quotes: "the comparison is lexicographic in
  (g, h), with h each policy's bias relative to its own gain. At equal gain this equals the bias
  relative to the common gain." It goes on: "Neither policy needs to reach g\*. The −∞ of A4 comes
  from centring both policies on g\* instead." So each policy's h is finite and defined at its own
  gain, whatever the other policy's gain is. What the row restricts to equal gain is the *pairwise*
  order: between two policies, h decides only when g ties. The note's paraphrase, "compares bias only
  at equal gain", is not in the quote.
- **Regret is not the pairwise order.** It compares each option's largest shortfall across laws.
  Under Blackwell's criterion, which note 46 §5 adopts and 75 §2 reads through the expansion
  v_β(π) = g(π)/(1 − β) + h(π) + o(1), the shortfall of U3 against M at L+ is
  (g_M − g_U3)/(1 − β) + (h_M − h_U3) + o(1), with both h at their own gains, and M's at L− is the
  mirror. Both leading terms are one node. So for β near 1 the largest regrets are compared on their
  constant terms, which 75 §2 defines. Read as a lexicographic regret vector, (one node, Δh) against
  (one node, Δh′), the second coordinate decides in the same way. Either way the second level *is*
  reached at L+ and L−. That is the comparison round 10 made, and it is defined.
- **68 §4's regret half is no support.** The note keeps it ("Its regret half agrees") and rejects the
  maximin half as coming "from centring every option's bias on one gain". In
  `lesson-refusal-cap.json` A4, both halves follow from one premise, stated before both bullets: "Its
  contribution to gain is 0 and its bias is the most negative attainable." The regret bullet computes
  the gain level only, and "The ranking therefore never reaches the time cost" is drawn after both.
  "Never reaches" holds for regret only if the never-held option's bias is −∞, so that the constant
  term is infinite for every option. That is the centring 75 §2 rejects. So 68 §4 is wrong, or
  unsourced, in both halves under 75 §2, not in one.
- **What this leaves.** Review 20 B1 asked to "derive from note 75 §2 what the regret's second level
  is when the compared policies' gains differ, or record the two readings and take A2's exit." The
  derivation offered is the paraphrase above, so it is not one. The sources give at least two
  readings of "minimax regret" for this class: the plain gain-level maximum, under which the options
  tie, and the Blackwell regret, whose constant term may separate them (round 10 found U3 ahead
  there, by the undos' attempt time). `docs/research-asks.md` A5 ("Its terms, quoted"): "If no source
  defines a term, or two readings of the sources give different values, the term is a pending input:
  A2's exit (`ask.py stop`), not a question." The draft instead takes A4's first exit, and the note
  hands on "a narrower declared range" as the only missing input. If the Blackwell reading is the
  right one, a narrower range may not be needed at all.

**Against.** Note 75 §2; note 46 §5; `lesson-refusal-cap.json` A4; note 68 §4 item 1;
`docs/research-asks.md` A4 and A5; review 20 B1's "For a pass".

**For a pass.** Derive the regret's second level for this class from note 46 §5 and 75 §2. For
example, state the regret under Blackwell's criterion and evaluate the constant terms at L+ and L−
(and the supremum over the class's laws with the same gain gap), or show from a source why the
gain-level maximum is the whole of "minimax regret in bias" as the three-tries decision applied it.
If both readings survive, record them and take A2's exit with `ask.py stop`. Then restate 4d, the
draft's A4, 4e, the status line, the index row, "What would change it", and what 110 says of 68 §4
(both halves rest on the centring), with the 68 pointer to match.

## Editorial findings

- **E1. Stale disposal reasons in both drafts.** Six A2 disposal entries in each draft (25 C1–C3,
  C5–C7) read "only C4's undo semantics bears, entered as 'undo with previews'". No row of that name
  exists any more: C4 is entered as `forcing graph` (round 11 dropped the preview row, review 20 E4).
  Restate the six reasons so they name the row that does cite C4.
- **E2. L8's row still states the channel as 31 items.** §1's L8 says the dependents' channel
  "survives it through the ports' sorts on 31 items (m3 …)". Everywhere else round 11 says "at most 31"
  (review 19 E2). The row should too.
- **E3. "Less than one node in gain" at equal gain.** 4d and the draft's A4: "At laws where the gains
  are equal …, U3's attempts are cheaper, but those regrets are less than one node in gain". At those
  laws the gain regret is zero and the shortfall is in bias, so it is not measured in nodes of gain.
  What sets the maximum is that (0, b) is below (one node, ·) in the lexicographic order. Say that
  (and see B1 on what happens among the maxima).
- **E4. A quote the derivation uses is in no row.** 4d and the draft's A4 quote the 2026-11-30
  durations entry, "budget kept commits plus cap.undo.test undos", and read it as the engine's (review
  20 E2). The row that cites that entry, `undo bound published`, quotes only "Items are refused when
  they publish no per-site bound, no undo bound per mode (cap.undo)". `docs/research-asks.md` A5
  quotes a term's source "through the input row that cites that source". Add the sentence to the row.
- **E5. The lesson leg's two small gaps.**
  - The draft's A4 says that with refusals counted "the second try at a site could not complete the
    item". On 5 of the 172 a shorter method fits (method 3), so it could there. The script cannot be
    finished, which is what the note's own sentence says; keep the draft to that.
  - What the accepted-cap options do in a lesson is not stated. A lesson keeps only right commits, so
    an undo there can only withdraw a right one. Under an accepted cap that undo spends a commit, and
    on the 167 items with no shorter method the item can then no longer pass. This is the same
    unfinishability 4d uses to exclude counting refusals, applied to M. It does not change the first
    level (L+ only needs a record with an undo), but it is what M's lesson leg is, and the regret's
    second level (B1) is evaluated on it.
- **E6. Citation items in the defect commit, and the 68 pointer's adoption step.**
  - `59ac1301` (the defect commit) carries the Governs line's two decisions (review 19 E3, a citation
    item) and the dropped preview citation (review 20 E4). Note 103 R3 puts "fixes to side or citation
    items" in their own commit, as review 17 E3 found before. Where a citation sits inside a section
    re-derived whole under method (b), say so in the commit message so M14 can class it.
  - The pointer added to 68 §4 item 1 says only that 110 "reads the maximin half … against note 75
    §2". Step 2 asks the earlier text to point at the resolution. When 110 is adopted, the half (or,
    after B1, both halves) should be struck or bannered there, as "Never leave two live versions" asks.
    Hand that to the adopting commit in 4e, as 4e does for `session.ts` and `durations.py`.

## Handed on

- **Durations builder:** `procedure/durations.py` still prices a test at `budget` kept commits plus
  `cap.undo.test` undos. Under rule 3 it counts accepted commits once 110 lands (4e says so).
- **Session owner:** `session.ts`'s "the cap counts these; undo is free" has no source; it changes
  when 110's rules land (4e).
- **The 68 §4 and 69 §4 pointers:** 110's last round confirms or changes both.

## Earlier rounds' findings

| Finding | Status at `8fa3f2f3` |
|---|---|
| Review 19 B1 (refused commits under "commits made") | Resolved: "accepted commits, kept or later undone", derived (What holds); rule 3 and A1 restated. |
| Review 19 E1 (per-item undo bound; "none" with each count) | Resolved: U8, U9 and U9′ added with the family argument; U3 stands for all three counts. |
| Review 19 E2 (m3's lower bound) | Resolved in m3 and all but L8's row (E2). |
| Review 19 E3 (two decisions presupposing undo) | Resolved: named in Governs and read in 4d; carried in the defect commit (E6). |
| Review 19 E4 (the corrective walk) | Resolved: the guide's leg and `undo-guide` cover it. |
| Review 20 B1 (68 §4; bias at unequal gain) | Partly: 68 §4 is an A2 row and the conflict is recorded with a pointer. The answer to "what the regret's second level is at unequal gain" is a paraphrase of the pairwise order, and 68 §4's regret half rests on the centring too (B1 here). |
| Review 20 B2 (the test leg on 12 items) | Resolved: the measured claim (rerun here), and the first level is unchanged by it. |
| Review 20 B3 (round 10's method label) | Resolved: recorded as labelled; round 11 is (b). |
| Review 20 E1 (per-run undo value) | Resolved: U8 and U9. |
| Review 20 E2 (the durations paragraph) | Resolved in the text; the quoted sentence is not in its row (E4). |
| Review 20 E3 ("moves undone", note 25 C4 (c)) | Resolved. |
| Review 20 E4 (two senses of undo; Governs) | Resolved in the note; six stale disposal reasons remain in each draft (E1). |
| Review 20 E5 (idle undo clauses) | Resolved: rule 7 says they read zero in the guide. |
| Reviews 19 and 20, handed on | Open: see Handed on. |
