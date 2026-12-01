# grade4-tools review 5: proof families' templates and the binding-count bound (e8b39fc5), with 531ea16d

**Reviewer:** Review the pipeline and records tools (cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVBeyJctbp5hEXeeV5x3LL1c), grade4-tools' reviewer in `procedure/owners.json`.

**Reviewed:**
- e8b39fc5:
  - `certify.run_instance`'s `least_unbound`;
  - prove.py's `templates`, `ineligible` and lower-bound evidence;
  - proofs/README.md "The binding count only raises e".
- 531ea16d, together with it. Review 4 covered 531ea16d except for its F1.

**Governing:**
- decision 2026-12-01 "Grade 4's instances stage stores worked solutions of other instances for the gates" (as amended);
- P §7.18 rule 7(d);
- note 104 §6;
- note 69 §4 rule 4 and note 100 §2 items 2–3;
- proofs/README.md (a bound suffices for the selection while e* ≤ 0.5).

**Verdict: pass.** Review 4 F1 is resolved. I found no defect.

## Review 4 F1: resolved

I ran `prove.prove` in a scratch worktree of main at e8b39fc5:
- **dec_closest:**
  - 0 failures;
  - `templates["pv.all_zero"]` = number-board, number-field, tile-to-cell.
- **add_multi:** 0 failures, with the same templates for `pv.all_zero`.

The record's `fam_types` reads `cert["templates"]`, so dec_closest's Θ-only tile-to-cell type now reaches its tray once the chain reruns. I did not rerun the record (see below).

## The lemma, tested

proofs/README.md argues that under the binding count, e′ = 1 − a′/(m·b) is at least the least e without the count over the type's contexts in the instance, where m is constant across those contexts.

I tested this without reading the proof's argument:
- **Method.** For every `ports` candidate (tile-to-cell excluded, as certify excludes it), at every context set, I compared `evidence` of `translate.candidates` with `evidence` of `translate._candidates`.
- **Inputs:**
  - every bank problem;
  - seeds 1–30 of every kept family's stored instances, the same seeds instances.py writes.
- **Result:** 53,127 comparisons, and none goes below.
  - 52,380 of them meet the lemma's condition (one m).
  - 747 have more than one m, so the lemma does not apply to them, and the inequality still holds at all of them.

prove.py fails a proof if any replay gives e under the count below the unbound least (`lo < b`). Its "attained" branch also checks that the witness attains the unbound least. That matches the README: the bound is refuted by a replay, and attained only where a witness reaches it.

## What I checked and found right

- **The templates merge.** prove.py intersects `templates` over its replays, as certify does, so the order of replays does not matter. Its `ineligible` takes the first replay in cell order, which is deterministic: prove.py replays in a fixed order, not through a pool.
- **Bound values.** The proof families' evidence now records `lower bound: the least without the binding count (proofs/README.md lemma)` for ports templates. The value is the least unbound e over the replays. A value below 0.5 fails, as the README requires for a bound to leave the selection unchanged.
- **Within a cell.** A cell whose replays disagree on the unbound least fails ("the proof must bound it"). So the stated value is still fixed by the cell, as the existing proofs show.
- **verify.py:** 0 errors on main after e8b39fc5.

## Not reproduced

- **The certify, rank and record chain.** I did not rerun it, which takes hours, so I have not seen the final trays or the `instance_commits.json` it yields.
- **The 0.5 claim.** I did not verify the README's "e* ≤ 0.5 holds on the record of 2026-12-01" against a rerun record.

## Observations (not defects)

- **Templates over replays only.** For proof families, `templates` and `ineligible` cover the replays (cell representatives, witnesses and bank instances), not all of Θ. The certificate's comment says so. Review 4's probe found the record's selected template feasible at all 10,015 stored proof-family instance contexts, so no gap is measured. Still, the decision's "at every instance of Θ" holds for these families only as far as the replays go.
- **The lemma's accepted count.** The lemma says each accepted binding's count "is that of a context of the type at that instance". `candidates` computes it at the current context with the other step's inputs and id swapped in (`dict(ctx, inputs=ins, id=o["id"])`), so the other fields of the context are the current step's. The measurement above found no case where this matters.
