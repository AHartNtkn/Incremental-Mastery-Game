# Tool review 5: pipeline

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 3314d47, which adds these files to the tool's coverage: procedure/hooks/git_gate.py, the four githooks, procedure/tests/test_git_gate.py, .github/workflows/verify.yml and procedure/pipelines.json
**Verdict:** pass

The newly owned files are the same ones exercised in reviews 2 to 4:
- The hooks refuse a staged tree the verifier rejects (review 2's staged-tree test).
- The pre-push hook and CI run the remote verifier, then `--full`; review 3 checked this, and review 4 confirmed CI reproduces once Julia was pinned.
- The registry lists every pipeline.

None of them changed in 3314d47; only their ownership did. Every procedure and hook file in kernel.json now belongs to a tool (procedure-p review 1 F5). Expanding kernel.json's globs still finds five kernel files that no tool lists: interfaces/src/engine/annotate.ts, guide.ts, conformance.test.ts, gates.test.ts and presentation.test.ts. They fall under the interface tools (item-compiler, gates), not this one, so they are reported to the coordinator rather than counted against the pipeline tool. No new findings for this tool.
