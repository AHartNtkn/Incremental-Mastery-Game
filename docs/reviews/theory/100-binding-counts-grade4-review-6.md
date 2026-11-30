# Theory review 6 of note 100: counting binding alternatives in grade 4's evidence (round 4, reader A)

**Reviewer:** thread "Review note 100 round 1 (reviewer A)", one of the two
independent readers of round 4 (decision 2026-11-30 "Two independent
reviewers read each review round of a theory note (note 96, note 92 C2)").
Generalist reading (note 97: GG stands). I have not read reader B's
round-4 review (review 5, which took the number I first used; I did not open it) or review 4. I wrote reviews 1 and 3.

**Reviewed:** [note 100](../../theory/100-binding-counts-grade4-resolution.md)
in full at `25c540b7` (round 4 at `858bceef`, plus the side fix to §1), with
[`100-measurements/pick_orders.py`](../../theory/100-measurements/pick_orders.py)
rerun from `content/grade4/procedure`.

**Checked against:**
- [note 102's resolution](../../theory/102-pick-law-resolution.md) (§§1, 3,
  5, 6, 8, 9 and 10 in full) and the ask
  ([102](../../theory/102-open-problem-pick-law-objective.md)), with its
  outcome table;
- note 69 §4 rules 1, 2 and 4;
- note 15 §7.3 rule 3, §7.10 rule 3, and §7.18 rules 6 and 7;
- note 38 §1, §3 ("A finite implementation is to enumerate carrier
  bindings ...") and §5;
- grade 4's `productions.py` (`PORTS`), `translation.json`, and
  `tools/bindings.py` at `858bceef` and at `911ec90b`;
- the 296 bank files.

## Question

Is the pick law (H) the only order or repetition reading with no parameter
that decodes every `ports` trace step (rule 7(a)) with a finite count, under
either clause of note 102's answer? Do note 69 rules 1 and 2 define a binding
as a port function compared by equality?

## Verdict

Not accepted.

## Findings on the question

- **F1. (H) as the note states it leaves out a dimension: reuse of one
  carrier between a fixed port and a `*` port. Both settings of it pass
  every test the note applies, so (H) is not unique.**
  - §2 item 4's family is order (kept or not) and repetition (allowed or
    not) "at fixed ports and within a `*` port". (H) is "repetition at fixed
    ports, distinct within a `*` port". Whether a carrier at a fixed port
    may also stand in the `*` list is not a setting of either.
  - **Measured.** I reran `pick_orders.py` with one more counter: a carrier
    both at a fixed port and in the variadic run of the same step. Of the
    5,329 steps, 125 in 14 types bind both a fixed port and a `*` port
    (`ans.state` 45, `rel.join` 18, `rel.perimeter` 17,
    `rel.equal_groups_total` 12, `geo.rect_sides` 7,
    `rel.square_perimeter` 7, and 8 more). None reuses a carrier across
    them.
  - So (H₊), with reuse allowed, and (H₋), with it forbidden, both decode
    every trace step. Both are finite with no parameter, since a `*` list is
    still bounded by the display. They differ in b at every context of
    those 14 types.
  - **Which one the texts give.** Note 102's exact-port clause says
    "Repeated IDs at different ports are permitted", which is (H₊) if
    adopted. Note 100 does not quote it. `tools/bindings.py` at
    `911ec90b` counts (H₊): it multiplies the fixed ports' carriers by the
    falling factorial of the variadic run, independently. That choice is
    made in the tool, not in the note.
  - **Bounded variadic ports.** The same gap exists for a bounded token.
    `cnt.decide_keep` has `word{1,2}` beside `word*`. (H)'s text speaks of
    `*` ports only. The script and the tool treat any token with hi > 1 as
    variadic.
  - **For a pass:** state cross-port reuse and bounded tokens in the law's
    text, from a source (note 102's exact-port clause is one). Then state
    the uniqueness claim over the family including those dimensions.

- **F2. The claim that no rule takes binding identity under a symmetry
  misses note 38 §3. That makes item 3's result conditional on an input
  grade 4 owes.**
  - Item 3 says no rule takes rule 2's equality under a symmetry. The
    search cited covers note 38. It concludes that "as the rules and
    productions stand" a reordered pick is another binding (U_bind = 0).
  - **Note 38 §3 has such a rule.** In the passage that defines how
    bindings are enumerated it says: "A finite implementation is to
    enumerate carrier bindings to typed input ports ... Use the declared
    port symmetries only." The binding space whose size is m (rule 4) is
    enumerated under the declared port symmetries. That is the
    quotient of note 102's symmetry clause, already in a governing text.
  - **Note 15 §7.10 rule 3 requires the declaration.** Each production is
    "a typed local template with ports, guard and symmetries", and §7.3
    rule 3 canonicalizes keys "under the declared symmetries". Grade 4's
    productions have no symmetry field. Absence is not a declaration of
    the identity group. It is a missing input that §7.10 rule 3 asks for.
  - **Consequences.**
    - Rules 1 and 2 alone do give a port function compared by equality.
      Read with note 38 §3, the bindings counted are port functions modulo
      the declared symmetries.
    - So §3's |B| (the port functions themselves) is the count only while
      every grade 4 production's symmetry group is trivial. That is not
      stated, and it is not derived.
    - The open half of item 3 ("does one declare a symmetry, §7.10 rule 3,
      and does rule 2 then compare under it?") is half answered by note
      38 §3. Its first half is a content input (each production's verified
      symmetries), not a question for the traces.
  - **Item 4's claim survives.** The gesture under (H) is the same under
    either clause. Only the equality and the count change.
  - **For a pass:**
    - quote note 38 §3 and §7.10 rule 3;
    - state that §3's |B| is taken modulo the declared symmetries;
    - either record that grade 4's productions declare the identity group,
      with a ground, or name the owed declaration. The 679 of 1,142 steps
      where the swap changes the result are no symmetry, but the other 463
      are candidates.

- **F3 (minor). The side fix labels a b that §1's table does not show.**
  - §1 now says "the b of the 'distinct carriers, ordered' row is a lower
    bound on §3's". That row, like the others, counts contexts with a < b.
    No row reports b.
  - "13 types have a = b at every bank context under these bounds" does
    not say under which row's reading.
  - **For a pass:** say that the row's per-context b (not shown) is the
    lower bound, and name the reading for the 13.

## Checked (holds)

- **`pick_orders.py` reproduces every figure in item 4.** I reran it from
  `content/grade4/procedure`:
  - 5,329 steps, none unmatched;
  - `repeat_fixed` 147 in the 4 types;
  - `repeat_variadic` 0, so no step binds a carrier twice within a `*`
    port;
  - `inv_fixed` 1,142 in 52 types, of which `inv_fixed_changes` is 679 in
    35 types;
  - `inv_variadic` 435 in 20 types;
  - 34 types with both value orders;
  - `inv_any_decoder` 0, so no set is bound in two orders at one display.
- **The exclusions within the stated family hold.**
  - (O) is infinite at a populated `*` port (note 102 res. §8.2).
  - (O′) fails at the 147 steps.
  - Sets and multisets decoded in display order fail at the 1,142 and 435
    steps; value order fails at the 34 types; and a decoder reading the
    traces is excluded by rule 1.
  - Under the symmetry clause, a set fails at the 679 steps, where the swap
    changes the result.
  - The mixed readings fail at the 435 or 147 steps, or are unbounded.
- **No signature ambiguity.** In grade 4, no sort word up to length 5
  parses under two signatures of one production with different port
  partitions. The only pair (`cnt.decide_keep`'s `word*` and `word{1,2}`)
  has the same single port. So an (H) gesture decodes to one port function
  (note 102 res. §8.3's boundary condition).
- **Rules 1 and 2.** Rule 1's "binding of visible carriers to the type's
  input ports" is a function from ports to carriers. Rule 2 compares by
  "equal", with no quotient in note 69's text.
- **Note 102's fallback.** The note does not rely on the no-decision row
  (S). It derives the law from rules 7(a) and 4 instead of from U1, which
  is what the A4 amendment of 9247312 asks for.

## Handed on

- If note 100 is adopted, the index row of note 102 ("the renderer's set
  pick stays") needs a pointer to it, so that two live versions do not
  remain (CLAUDE.md, repo conventions).
- `tools/bindings.py` changed after the reviewed commit (`911ec90b`). The
  findings above read it there only for F1's evidence.
