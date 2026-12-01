# Theory review 20 of note 106: certifying real parameter boxes (round 10, reader B)

- **Reviewer:** thread "Review note 106 rounds 9–10 (reviewer B)", reader B of round 10 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 20 on the pairs' pattern (reader A 19); reader A works in parallel.
- **Not read:** reader A's review of round 10. None was on main when I started or when I committed.
  Review 17 (round 9, reader A) is read now only as a source the note cites.
- **Reviewed:** [note 106](../../theory/106-real-box-certificates-resolution.md) §11 at `7207860b`:
  the blocking commit `2acc244c` (method (a), patching round 9), then the side commit `7207860b`.
  The draft is [`docs/ask-drafts/real-box-certificates-10.json`](../../ask-drafts/real-box-certificates-10.json),
  with its A2 exit record, and the note's
  [`a2_past_exit.py`](../../theory/106-measurements/a2_past_exit.py).
- **Checked against:** `docs/research-asks.md` A1 and A2; note 105 (R1, R2, R7); note 103 (R2,
  R3); `procedure/ask.py`; `procedure/P.md` §7.2 and §7.18; the 21 entries of `decisions.md` that
  name `translate.py` or `bindings.py`; the decisions the new rows quote; Book I's
  `tools/sweep.py`, `tools/solve.py`, `tools/bindings.py`; reviews 17 and 18, every finding.
- **Method:** [`106-real-box-certificates-review-20-check.py`](106-real-box-certificates-review-20-check.py)
  (run from the repository root; writes nothing; about 1 minute, or `--quick` without item 4)
  runs the note's past-exit script, lists the search's hits, runs row `edge_fixed`'s source, and
  measures the declared parameter edges again.

## Verdict

**Fail.** No blocking finding; editorial E1–E3. Under the two-reader rule a round passes only
when both readers report nothing, so these three must be fixed. None of them changes the
construction.

## What holds

- **A2 past the exit is clean (item 1).** With the two pending rows given a stand-in source,
  ask.py's quote, summary and unit tests report nothing. The script that shows this is in the note's
  measurements and reproduces review 18's 11 refusals on draft `-9`. A1 parses. The A2 exit is
  exactly `proof_reach` and `float_bound`, dated 2026-12-01.
- **P §7 is sourced where it lives.** Rows `rule12`, `feasibility_first` and `domain_D`, the
  exclusion of "the stored instances as Θ", A1's `lands` and the two disposal units all name
  `procedure/P.md` (review 18 B1, first two parts).
- **The search is redone for the new landing file (item 2).** Exactly 21 entries name
  `translate.py` or `bindings.py`. The six on Book I are rows (`cite_counts`, `blind_law`, `frame`,
  `free_point`, `compiled_counts`, `ports_reading`), and each quote lies in its entry. Of the
  others, 14 govern grade 4's files, and I read the two that are not plainly grade 4's
  ("Stated-method realizations …", which governs grade 4's `extend.py`; "A look that finds a wrong
  template …", whose obstruction route is already row `obstruction`). The last, "A kit's responses
  …", governs `compile.ts`. The disposals hold (review 18 B2).
- **Summary rows (review 18 B1, third and fourth parts).**
  - `float_path` is withdrawn, so nothing is listed that its source does not compute.
  - `code` is split into four rows, each sourced to the file it describes.
  - `sweep` is sourced to `tools/sweep.py`.
  - `platform_pin` quotes its decision.
  - `grade4_rank` quotes its decision (but see E3).
- **`edge_fixed`'s value is right (item 4).** At the 168 declared edges, 40 draws each, no edge
  has a draw that is refused with the rounding and passes without it. Some draw is left out at 125
  edges.
- **Note 103 R3.** Blocking and side fixes are two commits. The side commit holds only reviews
  17's and 18's editorial items (E2's "both directions" also enters `float_bound`'s pending text).
  Round 9's single commit is classed in §11 as asked.
- **Review 18's editorial items.** E1: the texts are carried into §11.2. E2: both directions are
  named. E3: R3 classing is given. E4: "the first and third of these three". E5: the exit was rerun
  on 2026-12-01.

## Editorial

- **E1. Row `edge_fixed`'s source no longer runs (item 3).** The source is review 17's check
  script, which splits the note on `"## 11. Round 9"`. Round 10 renamed that heading, so the script
  stops at line 14 with an `IndexError` before it reaches its item 7. The row's value is correct
  (item 4 reproduces it), but its source cannot recompute it at the commit that cites it. Source the
  row to a script among the note's own measurements, as `a2_past_exit.py` is, so that a later edit
  of the note cannot break it.
- **E2. §11.3 item 4 names the wrong method.** It says the note resumes "under method (a) by note
  103 R2's alternation". Round 9 was (b) and round 10 was (a), so R2's next is (b). The sentence is
  round 9's, left unchanged.
- **E3. Row `grade4_rank` is now kind "constraint".** Its quote is a review's finding (a stated
  2/3 refuted by instances of Θ). It is a measured fact the note uses as evidence that a written
  proof can escape. It does not limit the certificate form. Rendered, it would be read as a
  constraint on the decision. Class it as an operating point or a model row with its quote.

## Reviews 17 and 18

I review round 10 against review 18's findings, listed below. Review 17's findings are the other
reader's. §11's statements of them were checked only where they meet mine (B1's sources and B2's
search, which both reviews raised).

| Finding | Status at round 10 |
|---|---|
| R18 B1 (11 refusals past the exit; `float_path` and `code` sources) | Resolved: past the exit reports nothing; `float_path` withdrawn; `code` split. `edge_fixed`'s new source fails to run: E1 |
| R18 B2 (search not redone for `translate.py`) | Resolved: 21 hits, 6 rows, 15 disposed of |
| R18 E1 (superseded §10.2 still live) | Resolved: texts carried into §11.2 |
| R18 E2 (code faults, one direction) | Resolved: both directions named in the split decision and `float_bound` |
| R18 E3 (R3, one commit) | Resolved: round 9's items classed; round 10 in two commits |
| R18 E4 ("first and third") | Resolved |
| R18 E5 (exit date) | Resolved: 2026-12-01 |
| R18 handed on (ask.py's exit order) | Stated as handed on; the past-exit script stands in meanwhile |
