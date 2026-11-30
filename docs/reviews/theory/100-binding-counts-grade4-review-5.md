# Theory review 5 of note 100: counting binding alternatives in grade 4's evidence (round 4, reader B)

**Verdict: fail (F1, F2).**

What holds:
- `pick_orders.py` reproduces every figure in §2 item 4's table.
- The cases against (O), (O′), (M), (S) and (S′) hold.
- Rule 1 does make a binding a function from port positions to carriers.

What fails:
- **F1.** (H) is not the only reading of its kind. Repetition can occur in
  three places, not the two the note lists: at two fixed ports, within a
  `*` port, and between a fixed port and a `*` port. No bank trace step
  puts one carrier at a fixed port and also inside a `*` port. So a
  reading that forbids that also decodes every step, with a finite count
  and no parameter, and it gives a different B at 14 types.
- **F2.** Rule 2 compares bindings by equality. Whether that equality is
  literal or taken over symmetries is set by note 15 §7.10 rule 3, which
  has each production declare its symmetries. Grade 4 has never declared
  them. So §3's count is given under only one of note 102's two clauses,
  and the count differs between the clauses.

- **Reviewer:** this thread, reader B of round 4, under decision
  2026-11-30 "Two independent reviewers read each review round of a
  theory note (note 96, note 92 C2)", decision 2026-11-30 "Reviews run
  until clean (note 92 C1, status quo kept)" and note 97's GG. Findings
  are measured on the stored work (workflow-correction.md W1). I wrote
  reviews 2 and 4 of rounds 1 and 2. This review judges round 4 on its
  own text.
- **Not read:** reader A's round 4 review. No other review of round 4 was
  on main when I took the number (`git pull` at `911ec90`: reviews 1 to 4
  only).
- **Reviewed:** [note 100](../../theory/100-binding-counts-grade4-resolution.md)
  at `858bceef`, with the side fix `25c540b7` (§1's bounds) and
  `100-measurements/pick_orders.py`. I also read note 102's resolution
  (§§1, 8–10, both clauses of §10) and its no-decision record
  (`92473122`).
- **Declared question:**
  - Is the pick law (H) the only order or repetition reading with no
    parameter that decodes every `ports` trace step (rule 7(a)) with a
    finite count, under either clause of note 102's answer?
  - Do note 69 §4 rules 1 and 2 define a binding as a port function,
    compared by equality?
- **Method:**
  - I read note 69 §4, note 15 §7.10 rule 3 and §7.18 rules 6 and 7, and
    note 38 §1 and §5 (test 1's "occurrences in their roles", the
    encoding over "allowed symmetries").
  - I reran `pick_orders.py` from `content/grade4/procedure`.
  - I ran a copy of it with two added counters per step:
    - `repeat_cross`: one carrier both at a fixed port and in the `*`
      port;
    - `has_both`: the step uses a fixed port and a `*` port.
  - I searched `productions.py` and `procedure/construct.py` for any
    symmetry declaration.

## Checked (holds)

- **The table in §2 item 4.** `pick_orders.py` reproduces each figure:
  - 5,329 steps, none unmatched;
  - `repeat_fixed` 147 (4 types) and `repeat_variadic` 0;
  - `inv_fixed` 1,142 (52 types) and `inv_variadic` 435 (20 types);
  - `inv_fixed_changes` 679 (35 types);
  - 34 types are taken in both value orders;
  - `inv_any_decoder` 0, so no set is bound in two orders at one display.
- **The readings the note rules out:**
  - (O) is infinite at a populated `*` port (note 102 res. §8.2);
  - (O′) cannot decode the 147 steps;
  - (M), (S) and (S′) decoded in display order fail at the 1,142 and the
    435 steps;
  - value order fails at 34 types;
  - a trace-independent set decoder that decodes every step would need
    the traces, which rule 1 forbids;
  - the symmetry clause still rules out a set at the 679 steps where the
    swap changes the result.
- **(H) is finite with no limit.** A `*` list of distinct carriers is no
  longer than the display's carriers of its sort (note 102 res. §8.2). No
  `ports` type has a bounded variadic token `{lo,hi}` with hi ≥ 2, so
  "fixed" (hi ≤ 1) and "`*`" cover every port, as `pick_orders.py`
  assumes.
- **§1's bounds after `25c540b7`.** At one length, every (O′) group is an
  (H) group. §3 counts (H) at every length, so the (O′) row's b is a lower
  bound on §3's. The note says the "a < b" rows bound nothing in either
  direction, and that is right.
- **Rule 1 gives a port function.** "every legal binding of visible
  carriers to the type's input ports" assigns one carrier per port
  position, a variadic port's positions in order. That matches the
  compiler's `CompiledStep.inputs` and test 1's "occurrences in their
  roles".

## Findings

**F1. A second reading in the note's own family decodes every step with a
finite count: (H) is not unique.**

- §2 item 4 builds its readings from order, and from repetition "at fixed
  ports and within a `*` port". There is a third place a carrier can
  repeat: at a fixed port and also inside the `*` port of the same
  signature.
- Neither (H)'s row nor item 4 says what (H) does there. Note 102's
  exact-port clause allows it ("Repeated IDs at different ports are
  permitted").
- Measured: 125 `ports` trace steps use both a fixed port and a `*` port,
  in 14 types:
  - `ans.state` 45, `rel.join` 18, `rel.perimeter` 17,
    `rel.equal_groups_total` 12, `geo.rect_sides` 7,
    `rel.square_perimeter` 7, and 8 more.
  - At none of them is one carrier at a fixed port and in the `*` port
    (`repeat_cross` 0).
- So take (H⁻): ordered, repetition allowed between fixed ports, distinct
  within the `*` port, and no carrier at both a fixed port and the `*`
  port.
  - It decodes all 5,329 steps.
  - It is finite, since it is a subset of (H).
  - It has no parameter.
  - Its B differs from (H)'s at those 14 types. For example, at
    `ans.state ["number", "number*"]`, (H) offers `[x, x]` and (H⁻) does
    not.
- So "(H) is the only one that decodes every trace step with a finite
  count" does not hold. The choice between (H) and (H⁻) is not derived.
- Note 102's clause text is not a source for (H) here. The researchers
  call its two clauses "alternative amendments, not conclusions", and say
  of the exact-port clause that "it does not … claim that H is uniquely
  optimal" (res. §10).
- **For a pass:** either derive the cross-port case from a sourced text,
  or carry (H) against (H⁻) as an open decision with its measured
  difference in B. Then state the family of readings so that it lists
  every place a carrier can repeat.

**F2. Rules 1 and 2 give a port function compared by "equal", but which
equality is set by §7.10 rule 3's symmetries, which grade 4 has not
declared. §3 counts under one clause only.**

- Rule 2's "equal an enabled step" compares bindings. Note 15 §7.10
  rule 3 gives each production "a typed local template with ports, guard
  and symmetries". It makes the rule field "the least encoding over
  declared symmetries". Note 38 §5 encodes a tuple preserving "port
  order" under "allowed symmetries".
- So the published signature carries each production's symmetries, and a
  step's identity is taken over them. That is note 102's symmetry clause
  when a production declares a nontrivial group, and the exact-port
  clause when it declares the trivial group.
- Grade 4's port grammar has no symmetry field
  (`procedure/construct.py`, "port sorts"), and `productions.py` declares
  none. That is not a declaration of the trivial group. §7.10 rule 3
  requires an input that was never supplied.
  - The bank has productions whose swap keeps the result, such as
    `add.fact` and `mul.fact` (review 4 F2: 1,248 such steps).
  - Note 102 res. §10 says the symmetry clause "still requires the
    missing production definitions and their symmetry/transition checks".
- Item 3 says as much: the 1,248 reorderings are "a question … for the
  productions (does one declare a symmetry, §7.10 rule 3 …)". But:
  - "Items 1 to 3 are the rules' text" and "as the rules and productions
    stand … U_bind = 0" treat the missing declaration as the trivial
    group;
  - §3 gives one count, with B and a over literal port functions.
- Under the symmetry clause, offers and evidence are counted over orbits.
  So both |B| and a change (note 102 res. §8.4's witness: m, a of 12, 1
  against 9, 1 or 12, 2). The pick law may be the same under either
  clause, as item 4 says, but the count this note asks for is not.
- **For a pass:**
  - Say that rules 1 and 2 give a port function and an equality whose
    group §7.10 rule 3 makes part of the published signature.
  - Say that grade 4 has not supplied that group, and how §3's count
    depends on it (count under both clauses, or make the group's
    declaration a prerequisite of §5).
  - Do not record U_bind = 0 as the rules' text.

## Handed on

- `procedure-p` (the port grammar, `procedure/construct.py`): §7.10
  rule 3 asks each production's template to declare its symmetries, and
  the port declaration has no field for them. This is independent of how
  note 100 settles F2.
