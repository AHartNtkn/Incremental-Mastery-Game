# Tool review 11: procedure-p (carrier search by components)

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 09f8e81f: `construct._least_carriers`, `check.py`'s "too many" message, `test_carrier_components_equal_brute_force`
**Governing:** decision 2026-11-30 "The carrier search of the joint selection is exact by components"; note 15 §7.18 rule 11; note 81 rule 7; CLAUDE.md rules 12 to 14
**Verdict:** pass

## The decomposition is exact

- **C.** A shared carrier's takers are all joined into one component, and
  a carrier only one rule can take belongs to that rule's component. So C,
  the number of distinct non-null carriers, is the sum of the components'
  C. Every build of least total C has each component at its least C.
- **The code.** It is the JSON of the rule map in sorted key order. Two
  builds over the same rules have the same keys, so the first differing
  character falls in the first differing entry. A list entry's JSON is
  never a proper prefix of another's, because `]` meets `,`. So the
  comparison is entry by entry, and each entry belongs to one component.
- **Hence the global least.** Take any other least-C build and the first
  rule where it differs from the product of the component minima. That
  rule's component minimum agrees with it on the component's earlier rules
  and is smaller there. So the product of the component lexicographic
  minima is the global least.
- **Unchanged parts.** Within a component, the search over used shared
  carriers is the earlier exact search, with `shared` restricted to the
  component.

## Measured

- **An independent brute force.** I wrote my own (`carrfuzz.py`, not the
  test's `brute_best`). It enumerates every assignment and takes the least
  (C, code), over 3,000 random menus:
  - 2 to 9 rules and 1 to 7 shared carriers;
  - own carriers and nulls;
  - templates chosen to be prefixes of one another ("a" and "ab", "b" and
    "ba") and modes "drag" and "dragx", to stress the string comparison.

  _least_carriers matched in all 3,000, with 0 mismatches.
- **Tests and gates.**
  - `pytest procedure/tests`: 187 passed.
  - `check.py content/grade4` and `content/euclid-book1`: both pass.
  - `verify.py`: 0 errors.
  - The decision licenses all three kernel files changed.
- **Grade 4's translate check.** It fails both before this commit (191
  findings, in a worktree at the parent) and after it (423). The stored
  record predates any selection. Its types have no mode and template, and
  the selection now exists and differs: for example, 43 families stored
  with 'rack' against a selected 'chart'. `pipeline.py status grade4` marks
  record **stale**, so the path itself sends the record stage to be rerun
  by its owner, the grade 4 thread, whose measurement started this change.
  That is the migration W10 asks for.

## Also (not counted)

- `docs/reviews/workflow-changes.md` has no row for this change yet (W11).
- check.py chooses its message by whether any layout requires a template.
  When both causes are present, it names only the layout.
