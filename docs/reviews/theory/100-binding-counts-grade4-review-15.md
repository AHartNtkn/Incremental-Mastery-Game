# Theory review 15 of note 100: counting binding alternatives in grade 4's evidence (round 9, reader A)

- **Reviewer:** thread "Review note 100 round 9 (reviewer A)", reader A of round 9 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Generalist reading (note 97, GG). Numbered 15 by the pattern of rounds 7 and 8 (reader A
  takes the odd number); reader B of this round, working in parallel, takes 16.
- **Not read:** reader B's round 9 review. None was on main when I started (`origin/main` at
  `3a44614f`: reviews 1 to 14).
- **Read:** reviews 10 to 14 (rounds 6 to 8), with 13 and 14 against round 9's answers.
- **Reviewed:** [note 100](../../theory/100-binding-counts-grade4-resolution.md) at `3a44614f`:
  the defect fix `37aaa43c` (method (a), note 103 R2: §2 item 4 patched; round 8 was (b), so the
  alternation holds) and the side fix `3a44614f` (note 103 R3: the scripts, net weights, the index
  row). `f07a5af1` (`bindings.py` counts all five readings) landed after I started. It is not under
  review, and I use it only as a counter.
- **Checked against:**
  - `docs/vision/anthony-in-his-own-words.md`, 2026-11-24 19:13 ("When a choice is left open");
  - note 15 §7.18 rules 6, 11 and 14;
  - note 38 §5 (feasibility first; the selection priorities; "Renaming and ties");
  - note 102 res. §9.3 (whole section) and §10;
  - `docs/research-asks.md` A1, A4 and A6;
  - CLAUDE.md rules 1, 2 and 12;
  - `interfaces/src/engine/presentation.ts` (where the record's `min_evidence` is read);
  - reviews 13 and 14, their findings and their "for a pass".
- **Method:**
  - I reran `100-measurements/pick_orders.py` and `100-measurements/fallback_s.py` from
    `content/grade4/procedure`.
  - I measured where the ordered readings differ at the bank's contexts, including one reading
    between two named ones, with
    [`100-binding-counts-grade4-review-15-check.py`](100-binding-counts-grade4-review-15-check.py)
    (same directory, `orders.json` from `pick_orders.py` as its argument).

## Question

Does round 9's §2 item 4 follow from its inputs, and does it answer reviews 13 and 14? Round 9
claims three things:
- the choice among the ordered readings is a declared convention, and grade 4 declares (H⁻);
- (H⁻) is the default that runs once the decision is adopted (review 14 F2);
- the vision rule is applied to the ordered readings: the record is computed under all five named
  readings, and (H⁻) takes effect only if they agree on selection, certification and refusals
  (review 13 F1, review 14 F1 and F3).

## Verdict

Not accepted (F1, F2, F3 on the question; S1 and S2 are minor and side).

## Findings on the question

**F1. Agreement on selection, certification and refusals is not shown to be an argument that "the
choice doesn't matter". The readings differ in what the build records and in what the player can
do, and the note does not argue those differences away. This is review 14 F3's last bullet,
unanswered.**

- The vision line asks for "a clear argument that the choice doesn't matter". Otherwise "the sense
  in which it does matter should dictate the decision".
- The item itself says the readings "differ only in which wrong groups are legal, so in |B| and
  through it in m and e". Measured with `bindings.count`: some named reading gives (H⁻) a
  different |B| at **61 types, 1,278 contexts**. At each of them, e = 1 − a/m differs unless a = 0.
- Those differences reach three places that the three compared outputs do not cover:
  - **What a build records.** §7.18 rule 14 says a build records "per-step evidence, per-gate
    guess rate". Both depend on |B|. The record writes rule 8's e per type as `min_evidence`, and
    the ranking e as `ranking_evidence`.
  - **What the gates check.** `presentation.ts` refuses an item whose interface e falls below
    the record's `min_evidence` ("the record claims e >= …"). The recorded e and the interface's
    count have to be the same reading's.
  - **What the player handles.** The renderer's pick is the declared reading (§5). Which wrong
    groups a player can form is player-facing.
- The new sentence "If they agree on all three, the choice changes no decision the record takes"
  narrows the claim to the record's decisions. But the vision line's test is whether the choice
  matters, not whether it changes the record's decisions. Review 14 asked the note to argue "that a
  difference in recorded e is not a sense in which the choice matters". It does not.
- **For a pass:** say, from governing text, why the recorded evidence, the guess rates and the
  legal wrong groups are not senses in which the choice matters. Or let them enter the comparison,
  and say what follows if they differ (they will: 61 types).

**F2. The comparison covers the five named readings, but the option set includes "readings
between them", and agreement at five points of a family that is not shown monotone does not cover
the rest. This is review 13 F1's first "for a pass", answered only in part.**

- Item 4 lists the options as "(H₂), (H⁻), (H), (H*) and (H_D), with readings between them". The
  gate computes the record "under each of the five readings".
- The readings between are real at the bank's contexts, not limiting cases:
  - **Between (H₂) and (H⁻)**: a carrier at most three times at single-input ports ("H3" in my
    check). It differs from (H₂) at 17 types (217 contexts) and from (H⁻) at 8 types (141
    contexts). The largest number of same-sort single-input ports is 4, so this is the only cap
    between them.
  - **Between (H) and (H*)**: a cap on how often one carrier may occur in a `*` list. The largest
    display count of a `*` port's sort is 77, so caps 2 to 76 lie between (75 readings). (H) and
    (H*) differ at 44 types, 1,040 contexts.
  - **Elsewhere:** (H)'s two relaxations taken one at a time lie between (H⁻) and (H), and length
    limits lie between (H*) and (H_D). I did not count these.
- Five agreeing records would decide nothing about these readings. Selection is rule 11's joint
  "largest minimum of e" with the carrier and code tie-breaks. Each template's e rises with |B| at
  each context. But the context where a template's e is least can change between readings, and
  templates of one type gain at different rates. So the selection's order is not monotone along the
  nesting, and agreement at five points does not imply agreement between them. Review 13 said so
  ("Selection by least e is not obviously monotone in |B| across templates, so that proof is
  needed. Also bound or list the 'readings between them'").
- **For a pass:** either drop the readings between from the option set, with a reason. Or prove
  selection, certification and refusals monotone along the nesting. Or evaluate them; the family is
  finite at the bank (above).

**F3. The tie exit the note takes is not one its cited texts give, and its declaration rests on
citations that do not say what the note uses them for.**

- **A4's tie exit.** The note cites research-asks.md A4 for its comparison. A4's first exit is:
  "The objective is infinite, or ties, for every option at the operating point. Then the objective
  does not rank this decision … The pending decision becomes the objective itself … restarted at
  A1". Round 9's agreeing branch is a tie on the compared outputs. Its exit is "(H⁻) stands as
  declared". A4 has no exit that adopts one tied option by declaration.
- **Note 102 res. §9.3, quoted for the order of rule 6.** The note quotes §9.3's first two
  sentences. The same section goes on: "This does not select evidence-first … Evidence-first would
  also need defined feasible laws, defined contexts, defined response and guessing measures, and an
  actual optimum or a tie rule." Set against ordered has its optimum: every ordered reading weakly
  dominates on refusals. Among the ordered readings the note says there is no optimum ("the family
  has no largest member"). Its tie rule is the declaration itself, and no text supplies it. (The
  quoted part holds. §9.3 leaves open whether the full notes hold a stronger rule against choosing a
  convention by its consequences. I searched note 15 and note 38 for "published before", "before
  candidates" and "adapt" and found none beyond rule 6's heading.)
- **The texts cited for "declared convention":**
  - §7.18 rule 6 says when conventions are published ("before candidates") and lists what is
    declared. It does not say how a value is chosen when no text ranks the options.
  - Note 38 §5's "These priorities are declared design conventions" refers to note 38's own
    selection priorities, which that note states as its own result. It does not license a subject
    to declare an unranked value.
  - CLAUDE.md rule 12 lists "sourced conventions" among the inputs that are written. (H⁻) has no
    source; the note says "nothing here ranks the two".
- **The stated reason fits (H₂) better than (H⁻).** "(H⁻) … is the ordered pick the measured
  steps use". But the table says each of the 147 steps "uses one carrier exactly twice", which is
  (H₂). (H⁻) also allows three or four, which no step uses (8 types have four same-sort
  single-input ports). The note concedes the reason does not rank (H₂) and (H⁻), so the choice of
  (H⁻) is unsourced. CLAUDE.md rules 1 and 2 say an unsettled choice goes to research or to the
  researchers, not to invention.
- **The disagreeing branch.** If any reading differs, "(H⁻) does not take effect" and the record
  "runs as now". §4 says that is (S): no bindings counted, a set pick. That is the reading the
  same item decided against, at 142.833 of the weight beyond shared refusals. So review 13 F1's
  second "for a pass" and review 14 F2 are answered only in the agreeing branch. Where the
  comparison matters, the status quo is still outside the option set. A6 maps the no-decision row
  to the status quo, so an ask built from that record would land on (S).
- **For a pass:** give the tie rule from a governing text, and keep a status quo among the ordered
  readings in both branches. If no text supplies a tie rule, say so and take A4's exit. For
  example, (H₂) could stand as status quo because it is the narrowest reading that decodes every
  step, and that reason would itself need a source.

## Checked (holds)

- **The figures reproduce.** `pick_orders.py`: 5,329 steps; `inv_fixed` 1,142 in 52 types
  (`inv_fixed_changes` 679 in 35); `inv_variadic` 435 in 20; `repeat_fixed` 147 in 4; `mixed` 125
  in 14; 34 types in both value orders; `rev_fixed` 1,346 in 58 and `rev_variadic` 381 in 35.
  `fallback_s.py`: (S) 68 types undecodable, 58 refused, 123 families, 144.75, net 119 families
  and 142.833; (O′) 4 types, 50 families, 72.166, net 47 and 70.5; 1.917 already refused, of 154.0.
  Every figure item 4 cites is now printed by a committed script (review 13 F2, review 14 S1).
- **The reverse-display counters** (`rev_fixed`, `rev_variadic`) test the right inequality: a
  reversed decoder fails where same-sort carriers lie in display order.
- **Set against ordered**, as a direction, still holds. The cost is now stated net of the shared
  refusals (review 13 F2).
- **Rule 6's order.** Comparing conventions before fixing one is not excluded by rule 6's timing
  (note 102 res. §9.3), and my search (F3) found no stronger rule. This answers review
  14 F3's first "for a pass" for set against ordered. F3 above is about the ordered readings,
  where §9.3's further conditions are not met.
- **Five readings, not two.** The comparison now covers (H₂) to (H_D), not only (H⁻) and (H)
  (review 13 F1, review 14 F1, as far as the named readings go). `bindings.count` now implements
  all five (`f07a5af1`).
- **The alternation** of note 103 R2 holds (round 8 (b), round 9 (a)), and R3's split into a
  defect commit and a side commit holds.

## Minor (side)

- **S1.** "Every ordered reading below decodes every step and refuses nothing" (and "refuse
  nothing" in the next paragraph) should say "nothing more". The net figures just before it
  already count the 1.917 every law refuses (review 14 S2, carried).
- **S2.** The theory index row now names the pick law in its Status column, but its Governs column
  still omits "grade 4's `ports` pick law (§7.18 rule 6)", which the note's Status line lists under
  Governs (review 14 S3). §3's "checked against enumeration on 399 random displays" is still not
  reproduced by a committed test.

## Handed on

None.
