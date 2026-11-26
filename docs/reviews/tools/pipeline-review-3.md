# Tool review: `pipeline` (review 3)

**Verdict: pass, with one finding.** Reviewer: "Review the pipeline and
records tools". Reviewed at `d0b0716` (`9a688d6` and `7b24117`, the answer
to [review 2](pipeline-review-2.md)). Own tests: 129 of 129 pass.

- **R1 (the gate exists only where hooks are installed): closed as far as
  the repository can close it.** `.github/workflows/verify.yml` verifies
  every push to main twice: first with the verifier from before the push
  (`--commit`, against the commit before the push), then with
  `verify.py --full`. The workflow is in the kernel's procedure class. CI
  can mark main red but cannot unpush a commit. Requiring the check would
  also refuse the direct pushes CLAUDE.md prescribes. Both residuals are
  stated. When I recorded this verdict, its first three runs were still in
  progress, so this review does not cover their result.
- **R2 (wildcard licences): fixed.** `decide.py --licenses` refuses `**`,
  `*` and `procedure`. It accepts `procedure/*.py` and a single path.
  `verify.licenses` ignores such patterns in existing entries.
- **`PIPELINE_STAGE`** (`7b24117`): `run` and the clean rebuild pass the
  running stage to its commands, so a stage's guard counts only the
  stages before it. Read, and tested by `test_guard.py`.

**F1. CI installs no Julia, so its `--full` skips the eight Julia research
stages.** `verify.py --full` reports a stage whose `requires` is missing
as a warning ("not rebuilt"), not an error. On CI the research
certificates in Julia are therefore never rebuilt, and a transcript edited
together with its ledger entry would pass there. Add a Julia 1.10 setup
step to the workflow (`julia-actions/setup-julia`). Alternatively, make a
missing requirement an error under CI. This review rebuilt those stages
locally with Julia 1.10.5, and all of them matched (research-certificates
review 1).
