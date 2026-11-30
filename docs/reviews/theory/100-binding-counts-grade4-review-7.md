# Theory review 7 of note 100: counting binding alternatives in grade 4's evidence (round 5, reader A)

**Reviewer:** thread "Review note 100 round 1 (reviewer A)", one of the two
independent readers of round 5 (decision 2026-11-30 "Two independent
reviewers read each review round of a theory note (note 96, note 92 C2)").
Generalist reading (note 97: GG stands). I have not read reader B's
round-5 review. I read review 5 (reader B, round 4) as part of this round's
reading list. I wrote reviews 1, 3 and 6.

**Reviewed:** [note 100](../../theory/100-binding-counts-grade4-resolution.md)
in full at `ad2a7d2a` (round 5 at `ef5d6f2e`, plus the side fix to §1).
I reran `100-measurements/pick_orders.py` from `content/grade4/procedure`,
at `0239a920` for `tools/bindings.py`.

**Checked against:**
- note 69 §§1–4 (in full);
- the resolution of problem 38, §3 (the finite implementation and tests
  1–3) and §5;
- note 15 §7.10 rule 3 and §7.18 rules 6 and 7;
- note 102's resolution, §§8 and 10;
- reviews 5 and 6;
- grade 4's `productions.py` (`PORTS`) and the 296 bank files.

## Question

Do the note's claims follow from its inputs? In particular, is the
criterion that selects (H) over (H⁻), that the law "restricts the ports'
sorts only where rule 4 requires", stated and sourced in governing text,
or only asserted?

## Verdict

Not accepted.

## Findings on the question

- **F1. The criterion is not in the governing text. The text it cites, read
  in context, says the opposite.**
  - §2 item 4 grounds the criterion in two quotations:
    - rule 1, a binding is legal "when the template's pick and drop law and
      the ports' declared sorts allow it";
    - note 38 §3 test 2, "an offer that restricts required alternatives
      ... fails".
    From these it concludes that "a restriction the law adds to the sorts
    needs a ground in the rules".
  - **Rule 1 names the law as a condition of its own,** beside the sorts.
    Note 69 §1 says so in its definition: "A binding is a choice of
    visible carriers for the step type's input ports that the template's
    pick and drop law allows." Nothing in rule 1 says the law may only
    restrict where another rule demands it.
  - **"Required alternatives" is defined in note 69, and not as "every
    sort-respecting function".** Note 69 §1 ("When a restriction is a
    guard") puts the line at test 3: "An offer set is legitimate if it can
    be computed from the public display and the instrument conventions
    alone. It is a guard if computing it needs to know which act is
    correct." §2 item 1 then applies test 2's "required alternatives" to
    the trace-restricted binding, a restriction computed from the traces.
  - (H⁻)'s cross-port restriction is computed from the display and a
    published convention. So by note 69 §1 it is a legitimate offer set,
    not a restricted required alternative. The same holds for (H)'s own
    restriction within a `*` port.
  - So "restricts the ports' sorts only where rule 4 requires" is a new
    principle of least restriction. No text states it, and the cited text
    gives the opposite reading. Choosing between (H) and (H⁻) stays
    unsettled by the texts. That is the open decision review 5 F1 asked
    to be carried, with its measured difference in B.
  - **For a pass:** either source a least-restriction rule in governing
    text, or carry (H) against (H⁻) as an open decision for
    research-asks.md A1. The A4 derivation should state the difference in
    B at the 14 mixed types.

- **F2. Even granted, the criterion does not select (H). Its key step,
  "with no parameter the only finite allowance is one use per carrier",
  is false.**
  - **A counterexample.** Take (R): as (H), but within a `*` port a carrier
    may repeat, and the list holds at most n_s entries, where n_s is the
    number of display carriers of the port's sort.
    - It has no parameter. Its bound is display-dependent, exactly as
      (H)'s is (note 102 res. §8.2: H's length bound is "a
      display-dependent restriction, rather than a constant extracted
      from the trace bank").
    - It is finite: at most Σ_{k≤n} n^k lists.
    - It decodes every trace step. No trace step repeats a carrier within
      a `*` port (`repeat_variadic` 0 on the rerun), and a list of
      distinct carriers is never longer than n_s.
    - It contains every (H) list, plus lists such as `[c, c]`. So it
      restricts the sorts strictly less than (H).
  - **There is no least restriction.** Raise (R)'s cap to the whole
    display's carrier count N, then to N + n_s, and so on. Each is finite
    and parameter-free, and each restricts less than the last. Rule 4
    requires finiteness, and every finite cap can be relaxed further.
  - So "restrict only where rule 4 requires" has no least element among
    the finite laws. Read as "the least restriction that makes the count
    finite", it does not pick (H) or any other law.
  - (H)'s "one use per carrier within a `*` port" is one parameter-free
    finite restriction among many. It needs its own ground, as the
    cross-port question in F1 does.
  - **For a pass:** if a least-restriction criterion is kept, show that it
    has a solution and that the solution is (H). Otherwise put the
    `*`-port restriction in the same open decision as F1.

## Checked (holds)

- **The rerun reproduces every figure.** `pick_orders.py` at `ad2a7d2a`
  gives:
  - 5,329 steps;
  - `mixed` 125;
  - `repeat_cross` 0 and `repeat_variadic` 0 (not printed when zero);
  - `repeat_fixed` 147;
  - `inv_fixed` 1,142, with 679 of them changing the result;
  - `inv_variadic` 435;
  - 34 types with both value orders.
- **(H⁻) is listed with the right row.** It decodes every step and is
  finite (reviews 5 F1, 6 F1).
- **Item 3 now states the symmetry input** from note 15 §7.10 rule 3 and
  note 38 §3. It treats the missing declaration as owed, not as the
  identity group, and says how a declared symmetry is verified
  (note 102 res. §7). The 679 and 463 split is stated (reviews 5 F2,
  6 F2). §3 counts B as classes under the declared symmetries, and says
  that `tools/bindings.py` gives the count only while none is declared.
  §5 puts the grammar's symmetry field before the counter.
- **§1's side fix** names the per-context b that bounds §3's (not shown,
  and only where no symmetry is declared), and says the 13 types are
  counted as multisets (review 6 F3).
- **Bounded tokens.** (H)'s row now says how a bounded port behaves.
  `cnt.decide_keep`'s `word{1,2}` is the only bounded token among the
  `ports` types.
