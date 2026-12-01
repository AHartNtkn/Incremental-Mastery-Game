# Theory review 29 of note 106: certifying real parameter boxes (round 15, reader A)

- **Reviewer:** thread "Review note 106 round 9 (reviewer A)", now reader A of round 15 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 29, the next after round 14's 27 and 28; reader B works in parallel.
- **Not read:** reader B's review of round 15. None was on main when I started or when I committed.
  I read review 28 (round 14's reader B) to check that its finding is answered.
- **Reviewed:** [note 106](../../theory/106-real-box-certificates-resolution.md) §14 at `ba6d2c8a`
  (method (b), rederived from A1, one commit). Its draft is
  [`docs/ask-drafts/real-box-certificates-15.json`](../../ask-drafts/real-box-certificates-15.json),
  with its A2 exit record, and its measurements in
  [`docs/theory/106-measurements/`](../../theory/106-measurements/). Nothing in the note, the draft,
  the measurements, `decisions.md` or Book I changed between `ba6d2c8a` and the commit this review
  is recorded on.
- **Checked against:** `docs/research-asks.md` A1 and A2; CLAUDE.md rules 2, 3, 11, 12 and 14;
  `procedure/ask.py`; note 103 (R2, R3); P §7.18; Book I's `tools/record.py` (`support`); every
  `decisions.md` entry `search.py` finds, against its row or disposition; reviews 27 and 28.
- **Method:** [`106-real-box-certificates-review-29-check.py`](106-real-box-certificates-review-29-check.py)
  (run from the repository root; writes nothing; about 5 s). It re-runs A1 and A2 through ask.py,
  runs `a2_past_exit.py` and `search.py` at this commit, diffs `-15` against `-14`, tallies the
  script's hits by component, and reads the four reworded anchor dispositions against `record.py`
  and their entries. The only change to `search.py` since round 14 is those four reasons and the
  default slug. Book I's code and `edges.py` are unchanged since round 13, whose figures I
  reproduced in review 25.

## Verdict

**Pass.** No findings.

## What holds

- **ask.py.** A1 and A2 equal `-14`'s. A1 parses; A2 takes its exit on exactly `proof_reach` and
  `float_bound`, and the steps and exit it writes equal the committed ones (date aside). Past the
  exit, `a2_past_exit.py` reports nothing. 91 rows, as §14.2 states.
- **Review 28 E1.** The four dispositions now say an anchor's Θ is its one stored instance,
  certified by enumeration in `tools/record.py`, with no real range. That is what `support` does
  for an anchor: it calls `enumerated_support`, which refuses a parameter an anchor should not have,
  and records `"status": "certified", "method": "enumerated"` over one θ and one instance. None of
  the four entries speaks of Θ, θ, a parameter, a range, certification or enumeration, so none
  contradicts its reason. §14's conclusion, that such a Θ is finite and enumerated and nothing in
  the note's question reads it, holds: row `anchor_support_read` concerns note 77's decision
  anchors reading a family's restricted support, not a written anchor's own Θ.
- **The search.** `search.py` exits 0 at `ba6d2c8a`: 74 entries, 37 rows, 37 disposed of, none left,
  none both, no contradicted disposition. The decisions entered since round 14 add no hit. The
  per-component counts are §14.2's (P §7.18 44 (24, 20); `construct.py` 16 (10, 6); `check.py` 26
  (12, 14); `families.json`, `productions.py` and `TRANSLATE.md` 12 each; `tools/translate.py` 6;
  `tools/bindings.py` 2; `tools/record.py` 1), and `docs/principles.md` names none.
- **§14 is whole.** It carries §13's text it relies on: the decision record, the two pending
  inputs, both directions of the box, the program index and O0's standing. §13 carries a banner
  pointing to §14, and the index row names round 15 and §14.
- **Note 103.** Round 14 was (a), so round 15 rederives (b), and §14.3 item 4 names (a) next.
  Review 28 had one editorial finding and no blocking one, so the round is that change in one
  commit (R3).
- **What stays open is stated as open.** `proof_reach` and `float_bound` have no source, so the
  draft stops at A2's exit, and the note proposes no rule and builds no ask. The split decision
  precedes component 1's landing. O0 runs meanwhile.

## Reviews 27 and 28, every finding

| Finding | Status at round 15 |
|---|---|
| R27 (pass, no findings) | — |
| R28 E1 (four anchor dispositions said anchors have no declared Θ) | Resolved: each now names the one-instance Θ certified by enumeration in `record.py`, which is true of the code and of each entry |
