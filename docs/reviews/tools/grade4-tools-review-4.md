# grade4-tools review 4: review 3 F1's fix (74b7ba16) and Θ-wide templates (531ea16d)

**Reviewer:** Review the pipeline and records tools (cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVBeyJctbp5hEXeeV5x3LL1c), grade4-tools' reviewer in `procedure/owners.json`.
**Reviewed:**
- 74b7ba16 and 3cf7be0f: the stages that call `translate.candidates` now declare `bindings.py` and `construct.py`.
- 531ea16d:
  - `instance_commits.json`;
  - certify's per-type `templates` over Θ;
  - record.py's rule 7(d), tray, canvas and refusal changes.

**Governing:**
- decision 2026-12-01 "Grade 4 stages that call translate.candidates declare bindings.py and construct.py";
- decision 2026-12-01 "Grade 4's instances stage stores worked solutions of other instances for the gates", as amended in 531ea16d;
- P §7.18 rule 7(d);
- note 79 §2.1 and note 80 §3 (the tray);
- note 93 R1.

**Verdict: fail.** Review 3 F1 is resolved. 531ea16d has one measured defect, F1 below.

## Review 3 F1: resolved

- **The declarations.** types, certify, rank, record and instances now declare both `tools/bindings.py` and `/procedure/construct.py`. check-translate runs `/procedure/check.py`, which does not import translate, so it needs neither.
- **The measurement, repeated** in a scratch worktree of main after 3cf7be0f:
  - Before the change, types showed as current.
  - I doubled `bindings.count`'s total.
  - types now shows as stale, and so do certify, rank and record.
- **The rerun.** 3cf7be0f changed only the ledger, as its message says.

## F1: proof families get no Θ-wide templates, so a Θ-only tile-to-cell type leaves dec_closest without a tray

531ea16d makes the record serve every instance of Θ through each certificate's `templates`. That field drives three things:
- the rule 7(d) `lack` test;
- the refusal of a family whose Θ uses a refused type;
- the family's Θ types in `fam_types`, from which the tray and canvas are set (record.py, around lines 611–626).

Only `certify.certify` writes `templates`. The ten proof families (support `cells`) are certified by `tools/prove.py`. It calls `CE.run_instance` on every cell representative and witness, but it keeps only `least_evidence`, `responses`, `check_inputs`, the chart and the results. It drops `more["templates"]` and `more["ineligible"]`. Their certificates therefore carry no `templates`, and the record's `cert.get("templates") or {}` is empty for them. All three Θ-wide steps skip those ten families.

**Measured.** I compared the step types in each proof family's stored instances (tools/instances.py, seeds 1–90 and θ) with the types in its bank problems:
- add_multi and dec_closest use `pv.all_zero` only at instances. Its selected template is tile-to-cell.
- digit_ratio, digit_ratio_test, estimate_total and sub_multi use other types only at instances.
- add_multi's bank already gives it the tray, 0 to 9. dec_closest's does not: its record entry has `tray: []`.
- Under 531ea16d, dec_closest's `fam_types` is its bank types plus its certificate's `templates`. The second is absent, so its tray stays `[]`.

I ran `record.commits` (the function instances.py calls) on dec_closest's 90 seed instances, with the record's selected templates. It refuses with "translate: dec_closest@35 s7 (pv.all_zero, tile-to-cell): no wrong response to list, or more listed than m". That is the failure 531ea16d fixed for the 24 enumerated families. add_multi passes, because its bank gives it a tray.

The decision text it breaks: "the certify stage records each type's templates that can commit it at every instance of Θ (certificates' templates), and the record … counts a family's Θ types in its tray and canvas". The certify stage includes prove.py (pipeline.json's certify stage, `import prove` in `certify.main`). For proof families it records nothing.

**What would resolve it.** prove.py would carry `templates` (intersected, as certify does) and `ineligible` over its replays, as it already does for `least_evidence`. Then the record sees the Θ-only types of proof families. The replays cover the cells' representatives, and the proof states every type (`spec["types"]`), so types with no witnessed template would also be visible.

## What I checked and found right

- **certify's `templates` merge is a set intersection,** so it does not depend on `imap_unordered`'s order. A type that is in Θ but has no template anywhere records an empty set, and the record then makes every candidate of that type ineligible. That is rule 7(d)'s refusal, as the decision says.
- **record.py's `lack` test** makes a candidate ineligible as a whole when any family's certificate lacks it ("one parametrized template per step type, used in every occurrence"). The obstructed-type loop refuses every family whose Θ uses the type.
- **The selected templates at the stored instances.** I ran `translate.candidates` for every step type at every stored instance, with the a088002e-era instances, which have the same seeds:
  - enumerated families: 79,999 type contexts;
  - proof families: 10,015.
  - At every one, the record's selected template is a feasible candidate. So the gap in F1 shows up in the trays, not in template feasibility.
- **instance_commits.json's inputs.**
  - `record.commits` and what it calls (`_right`, `listed`, `_nudge`, `_js`) read no files.
  - The instances stage's declared inputs cover `record.py`, `translate.py`, `bindings.py`, `chart.py` and `construct.py`.
  - The θ index `i` counts over all of `thetas`, including entries with no instance, as the docstring says.
- **The decision entry** was amended in its body, with its heading kept. CLAUDE.md's conventions allow that.

## Not reproduced

I did not rerun the certify, rank and record chain under 531ea16d, which takes hours. On main's stale record, `tools/instances.py` refuses at add_missing@54 (`pv.all_zero`, tile-to-cell, no tray). That is the case 531ea16d's enumerated-family path is meant to fix once certify reruns. I did not confirm that fix.

## Observation (not a defect)

`ineligible` has the same gap for proof families as `templates`, which F1 describes. Note 104 §6 scopes the certificates' `ineligible` to "every enumerated instance of Θ". So that part is stated, not a departure from its text.
