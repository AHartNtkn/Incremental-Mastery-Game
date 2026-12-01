# grade4-tools review 3: the ordered ports pick (a088002e) and the instances stage (1714ca96)

**Reviewer:** Review the pipeline and records tools (cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVBeyJctbp5hEXeeV5x3LL1c), grade4-tools' reviewer in `procedure/owners.json`.
**Reviewed:** a088002e (bindings.py `mixed` and `decodes`, translate.py `candidates` and the law grammar, certify.py's `ineligible`, record.py reading it, TRANSLATE.md §1, note 104 §6), 1714ca96 (tools/instances.py, the instances stage in pipeline.json, its decision), and 3f9fe687 (the types rerun). ItemView.tsx's ordered pick is out of scope; item-compiler review 4 covers it.
**Governing:**
- decision 2026-11-30 "Grade 4's ports pick is ordered, with (H) on unmixed signatures";
- note 104 §§1, 3–6;
- note 100 §2 items 2–3 and note 69 §4 rule 4 (counts follow the offers);
- decision 2026-12-01 "Grade 4's instances stage stores worked solutions of other instances for the gates";
- docs/tools/item-compiler-and-gates.md §1;
- note 93 R1 and pipeline.py's header (a stage's declared inputs are what its ledger hashes);
- grade4-tools review 2 ("the import closure").

**Verdict: fail.** One measured defect, F1. Everything else I probed matches its governing text.

## F1: four stages do not declare `tools/bindings.py`, which now changes their outputs

a088002e makes `translate.py` import `bindings.py`, and `bindings.py` imports `/procedure/construct.py` (`parse_token`). `candidates()` now calls `bindings.mixed`, `bindings.decodes` and `bindings.count`. Its results go into the evidence m and a, into the ineligible reasons, and into certify's `ineligible`.

Four stages run code that calls `candidates()`. These are their declared inputs:

| Stage | Declares `tools/bindings.py` | Declares `/procedure/construct.py` |
|---|---|---|
| types (`translate.py`) | no | no |
| certify | no | no |
| rank | no | no |
| record | no | yes |

The ledger hashes only declared inputs (pipeline.py's header, note 93 R1). So a change to `bindings.py` leaves all four stages "current" while their stored outputs no longer match what their tools now compute. Review 2 recorded certify's inputs as "the import closure of certify.py"; this commit broke that closure.

**Measured,** in a scratch worktree of main at 3f9fe687:
1. `pipeline.py status grade4` shows `4. types current`.
2. I changed one line of `bindings.count`: the total is doubled.
3. Status still shows `4. types current`.
4. I ran `python3 tools/translate.py`. `translation_types.json` changed by 543 lines in and 543 out.
5. Status now shows `types hand-edited`, and `verify.py` reports `1 output(s) differ`.

Without that manual rerun, the stage claims to be current while its output is stale. I restored the worktree afterwards.

**What would resolve it:** declare `tools/bindings.py` in the inputs of types, certify, rank and record, and `/procedure/construct.py` in the inputs of types, certify and rank.
- pipeline.json is a kernel file, so the change needs a blessing.
- The decision 2026-12-01 "Grade 4's instances stage stores worked solutions…" licenses pipeline.json. A blessing that cites that decision would not fit this change, though, because its text is about the instances stage.

## What I checked and found right

- **`decodes()` against an independent predicate.** Under (H), every single-input and bounded port may repeat a carrier, and a `*` run must be pairwise distinct. So a binding fails exactly when every parse puts a repeated carrier in a `*` run.
  - I wrote that predicate without reading `LAWS` or `decodes` and ran both over every step context of the bank (`translate.contexts_of` on `bank/*.json`).
  - Of 5,761 contexts, both say decodable at 5,755 and both say not at 6. They never disagree.
  - The 6 are the `pv.all_zero` steps the commit names.
- **Mixed signatures.**
  - `candidates()` tests `bindings.mixed(rule)` on the whole production before any context. On a mixed signature it makes every `ports` candidate ineligible and leaves the other candidates alone. That is note 104 §6 step 5 and decision item (4).
  - The reason starts "note 104 §1:", so the type is refused only through rule 7(d).
  - `decodes`' `None` branch is never reached on this path.
  - No grade 4 signature is mixed (`mixed()` is empty for every rule the bank uses), as the decision says.
- **The law grammar.** It publishes (H) in §1's words, with the `*` interim marked undecided and with no law on a mixed signature. Every `ports` law carries `pick.order: "ordered"`. That is note 104 §6 step 2.
- **Counts follow the offers** (note 69 §4 rule 4). m is multiplied by `bindings.count(rule, sorts, None, "H")`. a sums over the accepted bindings of the alive methods' enabled steps (note 100 §2 item 2), with each step's own response count. Where the template has no candidate for that other step, a counts 1, the step's result.
- **certify's `ineligible`.** On other_rectangle, three runs give the same `ineligible` entries: `pv.all_zero|number-board` and the field, at the same first instance. record.py makes the candidate ineligible as a whole when any family's certificate names it (§6 step 5: "a candidate is eligible or not as a whole"). One thing could make it unstable. certify merges chunks of 2,000 instances through `pool.imap_unordered`, so in a family with an ineligible instance in more than one chunk, the recorded "first" instance depends on which chunk finishes first. I did not measure this as a defect. other_rectangle (56 instances), mul_2by2 (7,921), mul_then_add (5,056), angle_equation_solve, dec_plot and round_cards (311,040; two runs of 6 minutes) all give the same `ineligible` on every run, and only other_rectangle has any entry. I did not run mul_1digit or round_test, which are larger. The existing `failed` list (`fails[:20]`) has the same order dependence.
- **The instances stage.** I ran `tools/instances.py` twice in the scratch worktree.
  - Both runs give the same 104 files and 9,614 instances: 90 seeds per kept family and 254 parameters. 6 parameters have no instance and are written `"instances": 0`. It took about 5 s, and the files total 41 MB.
  - The output is byte-identical between the two runs. It is deterministic: seeds come from `random.Random("instance:<family>:<k>")`.
  - It skips refused families and written anchors, as the decision says. other_rectangle is refused under rule 7(d) on main's record, so it has no file.
  - Its trace format matches the bank's (`method`, `answer`, `steps`).
  - The files it actually reads are `translation.json` and the modules productions, catalog, teacher and certify. It also loads translate, chart, bindings, construct and resume through certify's imports, but calls only `certify.support`, `grid`, `LARGER` and `LIMIT`, which use none of them. So its declared inputs cover what its output depends on.
- **verify.py:** 0 errors on main.
- **The stage outputs:** certify, rank and record are stale on main, as the commit says ("the certify chain runs after the reuse fix passes"). The types rerun 3f9fe687 is current.

## Not reproduced

The commit's "evidence rises at 213 candidates, 123 equal, none down" needs the stale certify chain run first. I did not reproduce it.

## Observations (not defects of this tool)

- **Seeds that equal the bank problem.** A family's draw can return the bank problem itself.
  - 249 of the 9,360 seed instances equal a bank problem of their family, in 36 families. 1,847 seeds repeat another seed.
  - name_figure's support has one instance (its certificate: `instances: 1`), so all 90 of its seeds are its bank problem. regroup_units has 3.
  - The decision asks for the family's own draw, so the tool follows it. But G4's copy test (`gates.ts`, fail at more than 22.5 of 90) cannot pass on a one-instance family. That is for the gates' reviewer and the family's support, not this tool.
- **Readability.** The rule 7(a) reason in the record prints internal carrier tuples (`('p', ('pv.split', …), 0)`). It is correct, but hard for a reader to follow.
