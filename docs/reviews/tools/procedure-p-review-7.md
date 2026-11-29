# Tool review 7: procedure-p

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 9f020914 (with 878a53f7, its workflow-changes row): `procedure/construct.py` (`RealInterval`, `param_domain`, `enumerated_support`, `cells_from_cuts`), `procedure/check.py` (cell reproduction, `_partition_check`), both test files, `procedure/README.md`
**Governing:** decision 2026-11-29 "A declared range is integers unless marked real; real ranges are certified by half-open cells"; note 15 §7.18 rule 12; CLAUDE.md rules 12–14; docs/workflow-correction.md W9, W10 and note 87 R1
**Verdict:** fail

## The change

- `param_domain` reads `{"range": [lo, hi]}` as the integers in [lo, hi] and `{"range": [lo, hi], "real": true}` as a `RealInterval`.
- It refuses three things: an unmarked range with a non-integer endpoint, a `real` that is not a boolean, and an empty range.
- `enumerated_support` refuses a real axis.
- `cells_from_cuts` cuts a real axis into the cells [lo, c1), …, [ck, hi]. Each cell marks its open upper ends in `upper_open`, and its representative is the cell's least corner.
- `check.py` reproduces the cells, `upper_open` included. Its residual partition test now reads half-open ends.

## The construction itself works

I tried the construction on the following cases. Every result is correct.

- **A mixed real and integer family** (x real in [0, 1] cut at 0.25 and 0.5; n an integer in [1, 3] cut at 2).
  - It gives 6 cells.
  - `upper_open` is on the first two x-intervals and absent from the last one.
  - Every least corner lies in its cell.
  - The cells survive a JSON round trip unchanged, so check.py's comparison of a stored record with the rebuilt one holds.
- **A real axis with no upper bound**, `[0, None]` cut at 1, gives [0, 1) and [1, None]. That is correct.
- **Bad cuts are refused:**
  - a cut at lo, (0);
  - a cut at hi, (1.0);
  - a repeated cut, (0.5, 0.5).
- **The residual partition test** treats two cells that share a boundary as disjoint when one side is open there. It still reports a real overlap.

### Checks run

- `pytest procedure/tests`: 174 passed. The builder reported 176; the two test files of this change pass 91 of 91.
- `check.py content/grade4`: passes.
- `check.py content/euclid-book1`: passes.
- `--stage translate` for grade 4: the same 6 findings before and after this commit (I checked the parent commit in a worktree). They are not caused by this change.
- `--stage translate` for Book I: refuses only because translation.json is missing, as before.
- `verify.py`: 0 errors, 15 warnings. All of the warnings are missing reviews elsewhere.

## F1. The work in flight is not migrated, and what is left is not listed with an owner (W10)

The decision's own measurement is the stored Book I `content/euclid-book1/procedure/domain/families.json`: all 34 families declare real ranges. After this commit, 0 of those ranges carry `"real": true`.

I ran `construct.param_domain` over every declared family:

- **28 of the 34 Book I families are now refused** for an unmarked non-integer endpoint (for example, a coordinate range [0.0, 1.0]).
  - This is the construction refusing as it should.
  - But it means no Book I family can now be certified until its declaration is changed.
- **The other 6 families are accepted and silently read as integers.** This is the exact defect the decision measured, and it is still on the stored work. Examples:
  - `exterior_angles_four_right`: 24 coordinates declared [0, 1] become {0, 1};
  - `angles_about_point_four_right`: 22 angles declared [0, 360] become the 361 whole degrees;
  - the [1, 179] angle ranges of `angles_on_one_side_two_right` become whole degrees.
  - Book I's generator draws all of these uniformly from the reals. The decision says so itself (`tools/sweep.py`, `rnd.uniform`).
  - `enumerated_support` would accept these families and certify a measure-zero subset of Θ, which is what rule 12 forbids.
- **The integer-written ranges add up.** Across the families, 109 ranges are written with integer endpoints, and all of them stay integers until someone marks them.

W10 asks for one of two things in the same commit:

- the stored inputs adopted (here, the Book I declarations marked `"real": true`); or
- what is not migrated listed with its owner.

Neither happened:

- The commit message says "Book I check gates rerun and pass". They pass only because Book I has no translation record yet, so that gate never reads the families.
- The workflow-changes row lists "every Book I range marked real" as something to measure later. That is a grading criterion. It is not a migration, and it names no owner.

The declarations are chosen inputs of the Book I pipeline. `pipeline.json` lists `domain/families.json` among its inputs. The Book I translate thread is the one about to certify families by cells, under `book1-translate` in owners.json. So nothing in the repo stops that thread from certifying the 6 accepted families as integers.

**To pass, either:**

- mark every real Book I range `"real": true` in the same kind of commit, through its owner; or
- list the unmigrated declarations (the 34 families, the 199 ranges, the 109 with integer endpoints) with their owner, for example as a note on `book1-translate` or `book1-tools` in owners.json or in the Book I status, and tell that thread.

## F2. The residual names no catcher (W9, not counted toward the verdict)

The row in `docs/reviews/workflow-changes.md` states the residual plainly: a real range written with integer endpoints and left unmarked is still read as integers. W9 also asks who catches that instead, and the row names no one.

F1's fix would name a catcher for the stored ranges. A rule for new declarations, such as the subject's generator reading the mark, is the builder's choice. I record this finding as a residual only.
