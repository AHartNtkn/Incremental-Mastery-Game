# Theory review 27 of note 106: certifying real parameter boxes (round 14, reader A)

- **Reviewer:** thread "Review note 106 round 9 (reviewer A)", now reader A of round 14 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 27, the next after round 13's 25 and 26; reader B works in parallel.
- **Not read:** reader B's review of round 14. None was on main when I started or when I committed.
  I read review 26 (round 13's reader B) to check that its finding is answered.
- **Reviewed:** [note 106](../../theory/106-real-box-certificates-resolution.md) §13 at `1959b904`
  (method (a), patching round 13, one commit). Its draft is
  [`docs/ask-drafts/real-box-certificates-14.json`](../../ask-drafts/real-box-certificates-14.json),
  with its A2 exit record, and its measurements in
  [`docs/theory/106-measurements/`](../../theory/106-measurements/). Nothing in the note, the draft,
  the measurements, `decisions.md` or Book I changed between `1959b904` and the commit this review
  is recorded on.
- **Checked against:** `docs/research-asks.md` A1 and A2; CLAUDE.md rules 2, 3, 11, 12 and 14;
  `procedure/ask.py`; note 103 (R2, R3); P §7.18; every `decisions.md` entry `search.py` finds,
  against its row or disposition; reviews 25 and 26.
- **Method:** [`106-real-box-certificates-review-27-check.py`](106-real-box-certificates-review-27-check.py)
  (run from the repository root; writes nothing; about 5 s). It re-runs A1 and A2 through ask.py,
  runs `a2_past_exit.py` and `search.py` at this commit, diffs `-14` against `-13`, checks the two
  new rows' quotes in their entries, and prints, for every disposed entry, which of "Θ", "θ",
  "certified", "parameter", "support" and "proof cell" its text contains, so that each disposition
  can be read against the words that would contradict it. Book I's code and `edges.py` are unchanged
  since round 13, whose figures I reproduced in review 25.

## Verdict

**Pass.** No findings.

## What holds

- **ask.py.** A1 parses and is unchanged from `-13`. A2 takes its exit on exactly `proof_reach` and
  `float_bound`, and the steps and exit it writes equal the committed ones (date aside). Past the
  exit, `a2_past_exit.py` reports nothing. 91 rows: the 2 added (`layout_maxima`,
  `certified_results`) are those §13.2 names, none changed, and each quote lies in its entry.
- **Review 25 B1 / review 26 B1.** `search.py` exits 0 at `1959b904`: 74 entries, 37 rows, 37
  disposed of, none left, none both, no contradicted disposition. These are §13.2's counts. "Component
  reads follow check.py; gate B reads Book I" is disposed of with a reason true of its text: it
  concerns the compiler's reading of `#k` and gate B's count, and mentions no Θ or parameter.
- **Review 25 B2.** "Column digits are committed at their chart cell …" is row `layout_maxima`. The
  script now refuses a "reads no parameter" or "nothing a certificate" reason on an entry whose text
  speaks of Θ, a certified support or every parameter. It also refuses a grade-4-only reason on an
  entry adopted into §7.18. That recheck made "Template selection counts only functional foils …"
  row `certified_results`. I confirmed that entry adopts note 78's rules into note 15 §7.18 and
  reads R_T as "the type's certified result set".
- **The remaining dispositions.** The nine other entries with the layout reason name no Θ, θ,
  certified support or parameter. I read each disposed entry that does use one of those words
  against its reason:
  - "dag.py …" certifies the DAG's realization search, not a family's Θ.
  - "A declared decision domain …" names a decision production's input domain, and its restricted
    support is row `anchor_support_read`.
  - The anchor entries concern families outside D's support.
  - The grade 4 entries speak of grade 4's own Θ or certificates, with integer ranges, and adopt
    nothing into §7.18.
  - "Notes that state game or pipeline rules are records …" says where an adopted rule lives.
  - "Lesson offers, pass rules …" concerns the scheduler's certificate.

  Each reason holds.
- **§13.1.** Rows `layout_maxima` and `certified_results` are placed with `masses` and
  `computed_unit` as what a certificate must state beyond the support itself. Where Θ is not
  enumerated, the proof cells must state a layout's maxima and a type's R_T. That is what the two
  entries say.
- **Note 103.** Round 13 was (b), so round 14 patches (a), and §13.3 item 4 names (b) next. Reviews
  25 and 26 had no editorial findings, so one commit carries no side fix (R3).
- **What stays open is stated as open.** `proof_reach` and `float_bound` have no source, so the
  draft stops at A2's exit, and the note proposes no rule and builds no ask. The split decision
  precedes component 1's landing. O0 runs meanwhile.

## Reviews 25 and 26, every finding

| Finding | Status at round 14 |
|---|---|
| R25 B1 (search.py exits 1 at the reviewed commit) | Resolved: disposed of; exits 0 at `1959b904`; counts are its output |
| R25 B2 (a disposition untrue of its entry) | Resolved: row `layout_maxima`; the script refuses such reasons; recheck found `certified_results` |
| R26 B1 (the same undisposed hit) | Resolved |
