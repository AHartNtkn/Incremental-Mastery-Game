# Tool review 3: procedure-p

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 3d1d99b, "check.py reads written anchor families from the split-anchor output", which made review 2's pass stale
**Verdict:** fail (F1)

## What holds

- The change implements its decision: written anchor families join the families that the trace and anchor steps read, and only those steps.
- A family in anchor_families.json is refused unless it is of kind `anchor`, and refused if it shares an id with a domain family.
- The three new tests each fail on the parent's check.py and pass on the new one. All 145 procedure tests pass.
- Both subjects' checks pass, and `verify.py` reports 0 errors.
- Book I: all 124 problems in anchor families carry `written_anchor`, and no problem in a domain family does.

## F1 (blocking): a problem in an anchor family can pass as a sampled problem

The check never ties membership of an anchor family to the `written_anchor` mark.

In a scratch copy of Book I, I deleted `written_anchor` from one problem in an anchor family. The check still passed. That problem, which is outside D's support (the decision's own premise), now counts as sampled:
- `anchors()` builds `sampled` from every row that is not in `written_rows`, so the problem can anchor an atom as if a sampled problem isolated it;
- the "write anchors only where missing" refusal (§7.3 step 4) no longer looks at it.

Before this change the same problem named no family and was refused. So the change opened the gap.

The fix is one refusal each way:
- a problem whose family comes from anchor_families.json must carry `written_anchor`;
- a problem that carries `written_anchor` must name an anchor family.

Each needs a planted test.

## Not a finding

Written anchor rows also enter `construct.split`. That predates this change (anchors already carried `written_anchor` and were rows before), and a single-step row can only refuse a merge, never create one.
