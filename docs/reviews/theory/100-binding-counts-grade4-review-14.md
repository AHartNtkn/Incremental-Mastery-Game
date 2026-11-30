# Theory review 14 of note 100: counting binding alternatives in grade 4's evidence (round 8, reader B)

- **Reviewer:** thread "Review note 100 round 8 (reviewer B)", reader B of round 8 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Generalist reading (note 97, GG). Numbered 14, not 13: round 7 numbered reader A 11 and
  reader B 12, and reader A of this round, working in parallel, takes 13 by the same pattern.
- **Not read:** reader A's round 8 review. None was on main when I started (`origin/main` at
  `a9210e12`: reviews 1 to 12).
- **Read:** reviews 9 to 12 (rounds 6 and 7).
- **Reviewed:** [note 100](../../theory/100-binding-counts-grade4-resolution.md) at `a9210e12`.
  That is the defect fix `429fc6ec` (method (b), note 103 R2: §2 item 4 re-derived whole) and the
  side fix `a9210e12` (note 103 R3: §1's bound, §3's counter description).
- **Checked against:**
  - the resolution of problem 38: its Result line, §3 (the paragraph "A finite implementation …"
    and tests 1 to 4) and §5 ("Feasibility comes first");
  - note 15 §7.18 rules 6 to 9, 11 and 14;
  - note 102's ask (its options, the derivation's exclusion of "evidence first", the outcome
    table) and research-question-quality.md row "102 → 102 res.";
  - `docs/research-asks.md` A1 and A4;
  - `docs/vision/anthony-in-his-own-words.md`, 2026-11-24 19:13 ("When a choice is left open");
  - decision 2026-11-30 "A family refused under rule 7(d) is a reported obstruction";
  - `content/grade4/procedure/tools/bindings.py` and `translation.json` at HEAD.
- **Method:**
  - I reran `100-measurements/pick_orders.py` and `100-measurements/fallback_s.py` from
    `content/grade4/procedure`.
  - I measured four more things with
    [`100-binding-counts-grade4-review-14-check.py`](100-binding-counts-grade4-review-14-check.py)
    (same directory, `orders.json` from `pick_orders.py` as its argument):
    - the (O′) refusal figure;
    - one set decoder the note did not try;
    - where the ordered readings give different |B| at the bank's contexts;
    - `bindings.count` against brute-force enumeration.

## Question

Do the note's claims follow from its inputs? Round 8 claims three things in §2 item 4:
- the choice between a set pick and an ordered pick is decided by what it costs, under Anthony's
  rule for an open choice: the set pick refuses 123 families, every ordered reading none;
- the choice among the ordered readings (H₂), (H⁻), (H), (H*), (H_D) is a pending decision, with a
  well-formed A1 record and a next step at A4;
- the side fix states §1's bound for every reading item 4 leaves, and §3 describes the counter as
  it stands.

## Verdict

Not accepted (F1, F2, F3 on the question; S1 to S3 are minor and side).

## Findings on the question

**F1. The A4 step does not compare what it says it compares. (H⁻) and (H) are not "the two ends
that differ at the most types". At the bank's contexts they differ at one type, so agreement
between them shows nothing about the other readings.**

- Item 4's next step says: "the record is computed under (H⁻) and under (H), the two ends that
  differ at the most types … If they agree, the choice changes no selection or certification."
- The readings in the table are nested: (H₂) ⊂ (H⁻) ⊂ (H) ⊂ (H*) ⊂ (H_D). The ends are (H₂) and
  (H_D). Wherever two adjacent readings differ, the ends differ too.
- Measured with `bindings.count` at all 5,329 `ports` contexts:
  - (H⁻) and (H) give a different |B| at **1 type, 4 contexts** (`cnt.decide_keep`, its bounded
    `word{1,2}` port). The 125 mixed steps bind a single-input port and a `*` port of different
    sorts. Grade 4's sorts are disjoint, so letting a carrier be in both adds nothing there.
  - (H) and (H*) differ at **44 types**: every type with a `*` port at a context with two or more
    carriers of its sort.
  - (H₂) and (H⁻) differ at **17 types**: those with three or more single-input ports of one sort
    (review 11 F1, review 12 F1).
- So the pair the note picks is the pair that differs least. If the two records agree, that says
  nothing about (H₂), (H*) or (H_D). The conclusion "the choice changes no selection or
  certification" does not follow.
- Research-asks A4 also asks for "one part per option", evaluated on the simplest instance and at
  the operating point. Two of five named options, plus "readings between them", is not that.
- **For a pass:** evaluate every reading the record names. Or show that selection and
  certification are monotone along the nesting, and evaluate the two ends, (H₂) and (H_D).

**F2. The decision record's status quo is not among its options. This is the defect of review 10
F1 and review 12 F2, now in the new record.**

- Research-asks A1 defines the status quo as "the option that runs now and keeps running if nothing
  is learned".
- The record says: "Status quo: none runs; the record counts no bindings and the renderer picks a
  set (§4)". The options are the ordered readings. The set reading that runs is the one this
  round's own decision excludes.
- This has a consequence beyond form. The ordered decision lands in the law's text, the counter
  and the renderer's pick (§5), and each of those needs one reading. So while the pending decision
  stays open, the ordered decision cannot take effect, and (S) keeps running. "If nothing is
  learned", the item's own decision changes nothing.
- **For a pass:** name the ordered reading that runs once the ordered decision is adopted, with
  the reason it is the default. Or keep (S) among the options, with its measured refusals.

**F3. The rule that decides set against ordered is not applied to the ordered readings. Nor is it
squared with rule 6's order, which the note cites in the same item.**

- Set against ordered is decided by the vision line ("Unless you have a clear argument that the
  choice doesn't matter, then the sense in which it does matter should dictate the decision"),
  with the sense taken as refusals.
- Those refusals are computed from the candidate templates. `fallback_s.py` refuses a type when
  every one of its candidates in `translation.json` picks `ports`. So the law is chosen by what its
  candidates refuse.
- Item 4 also says "The law is a convention published before candidates (§7.18 rule 6)".
  - Note 102's derivation excluded its option "evidence first" on exactly that ground: a
    convention chosen by what it produces after candidates reverses rule 6's order.
  - The research grading (row "102 → 102 res.") found that exclusion "by timing alone" not
    established. That leaves the question open, not settled either way.
  - The note does not say why choosing the law by its candidates' refusals is consistent with
    rule 6.
- For the ordered readings the note then says "No text ranks them". It also says they "differ … in
  |B| and through it in m and e".
  - Rule 11 ranks builds by their least e. Rule 14 records per-step evidence.
  - Across the readings a is the same: every reading decodes every alive method's enabled step.
    So under the blind law, e = 1 − a/m rises with |B|.
  - That is a sense in which the choice matters. By the rule the note has just applied, it should
    dictate the choice unless an argument shows it does not matter.
- Either way the item is inconsistent:
  - If choosing a convention by its downstream outcome is admissible (as the set-against-ordered
    decision assumes), the vision line ranks the ordered readings by the senses in which they
    differ, and "no text ranks them" is wrong.
  - If it is not admissible, the set-against-ordered decision falls under the same rule 6 objection.
- F1's exit inherits this. "If they agree [on selection and certification]" leaves e and m
  different, and the note does not argue that a difference in recorded e is not a sense in which
  the choice matters.
- **For a pass:** state from governing text why a convention may be chosen by what its candidates
  refuse, given rule 6. Then apply the same rule to the ordered readings, or show why it does not
  apply to them.

## Checked (holds)

- **The figures reproduce.** `pick_orders.py`: 5,329 steps; `repeat_fixed` 147 in 4 types;
  `inv_fixed` 1,142 in 52 types (`inv_fixed_changes` 679 in 35); `inv_variadic` 435 in 20; `mixed`
  125 in 14; 34 types in both value orders. `fallback_s.py`: 68 types undecodable, 58 refused, 123
  families, 144.75 of 154.0. My check gives (O′) as the note states: 4 types, 50 families, 72.166.
  The four repeat types are among the 68, so `fallback_s.py` leaving them out of its set changes
  nothing.
- **Ordered against set, as a direction.** Every ordered reading decodes every step, so on
  refusals it is at least as good as any set reading, whatever the decoder. The note measures (S)
  in display order and says other decoders are not ruled out. I tried one it did not: take the
  ordering of the picked same-sort carriers on which the production is defined when exactly one
  is, otherwise display order. It still refuses 45 types, 116 families, 136.5 of the weight. So the
  decision's direction does not rest on the choice of decoder, though the note argues it from one
  decoder rather than from weak dominance.
- **Source coverage as the cost.** Lost weight is a cost in governing text as well as in the
  vision line. Note 38 §5 puts "source coverage" under "Feasibility comes first", and §7.18 rule 14
  says a translation "never authorizes a different target distribution". F3 is about consistency
  and rule 6, not about whether refusals cost something.
- **Refusal is allowed and reported.** Item 4 now states this, against note 38's Result line and
  the refusal decision. That answers review 12 F2 and review 11 F1's last bullet.
- **The extension criterion is withdrawn.** It is withdrawn whole, and (H₂) is listed. That
  answers review 11 F1 and review 12 F1 as far as the withdrawal goes. F1 to F3 above concern
  what replaces it.
- **The side fix to §1.** At one length, (O′) ⊆ (H₂) ⊆ … ⊆ (H_D) ⊆ (O), so the "distinct carriers,
  ordered" b is a lower bound on §3's b under every reading left, where no symmetry is declared.
  This holds.
- **The side fix to §3.** It matches `bindings.py`: Burnside over the single-input ports' group,
  Stirling numbers under (H⁻), and subsets for a symmetric run. With no symmetries,
  `bindings.count` agrees with brute-force enumeration in 6,000 of 6,000 random cases, both laws.
  I did not re-check the symmetric cases. The "399 displays" figure is in the commit message
  `e187548d` and is not reproduced by any committed test.
- **Most of review 11 F2's stale lines are gone.** The set-decoder claim is now stated for the
  decoders tried, and the Status line names the pick law among what it governs (S3 below is what
  remains).

## Minor (side)

- **S1.** The (O′) figure (50 families, 72.166) is produced by no committed script, because
  `fallback_s.py` computes only (S). My check reproduces it. The measurement script should compute
  every figure the item cites.
- **S2.** "Every other ordered reading … refuses nothing" should say "nothing more". Five families
  (1.917 of the weight) are already refused under rule 7(d) for `cnt.choose` and `fac.pick_side`,
  under any pick law. The claim also covers decoding (rule 7(a)) only. It holds for rule 9 today
  only because grade 4's `bounds` are empty.
- **S3.** The theory index row for note 100 (`docs/theory/README.md`) still does not name grade
  4's `ports` pick law, although the Status line now does (review 11 F2, last bullet).

## Handed on

- `types` (grade 4's `tools/bindings.py`): the docstring says "the pick law is (H-) (§2 item 4)",
  which round 8 turned into a pending decision among (H₂) to (H_D). The counter implements only
  (H⁻) and (H), the pair F1 finds differs at one type. If the A4 step is to run, it needs at least
  (H₂) and (H_D).
