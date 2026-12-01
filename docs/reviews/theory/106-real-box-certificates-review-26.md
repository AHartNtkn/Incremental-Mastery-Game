# Theory review 26 of note 106: certifying real parameter boxes (round 13, reader B)

- **Reviewer:** thread "Review note 106 rounds 9–13 (reviewer B)", reader B of round 13 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 26 on the pairs' pattern (reader A 25); reader A works in parallel.
- **Not read:** reader A's review of round 13. None was on main when I started or when I committed.
  Review 23 (round 12, reader A) is read now, only to check round 13's answers to it.
- **Reviewed:** [note 106](../../theory/106-real-box-certificates-resolution.md) §13 at `a00dc04f`
  (method (b), one commit), with
  [`docs/ask-drafts/real-box-certificates-13.json`](../../ask-drafts/real-box-certificates-13.json),
  [`search.py`](../../theory/106-measurements/search.py) and
  [`a2_past_exit.py`](../../theory/106-measurements/a2_past_exit.py).
- **Checked against:** `docs/research-asks.md` A2 (the recorded search, "Enter every hit as a
  constraint row"); note 105 R1, R2, R7; note 103 R2, R3; resolution 38 §6; P §7.18; every entry
  `search.py` finds and each disposition it gives under P §7.18; reviews 23 and 24, every finding.
- **Method:** [`106-real-box-certificates-review-26-check.py`](106-real-box-certificates-review-26-check.py)
  (run from the repository root at `a00dc04f`; writes nothing) runs the note's two scripts and shows
  the commit order. I read the 22 dispositions under P §7.18 against their entries, and the five
  new rows against theirs.

## Verdict

**Fail.** Blocking B1. No editorial findings.

## What holds

- **Past the exit, nothing is refused.** The draft has 89 rows and exits at A2 on `proof_reach` and
  `float_bound`. Every row is named in §13.
- **Review 24 B1 is answered.**
  - Rows `boxes_tr4` and `boxes_tr5` quote the two entries' sentence on Book I's boxes.
  - The review 5 disposition is withdrawn, and the script now refuses an entry that is both a row
    and disposed of.
  - §13.1 weighs both entries for the "mandatory" question with the right limit: the boxes were
    narrowed at the trace stage, before any certificate. It sets against them
    `support_not_narrowed`: "never by narrowing the support"; Θ′ "only where a template's own
    predicates fail". I read that entry, and the quotes and their reading hold.
- **P §7.18 is searched whole.**
  - `look_template` and `refused_not_built` are rows, and §13.1 uses them for the family no
    candidate covers.
  - The 22 dispositions under §7.18 hold as I read them. They cover:
    - per-instance compiler and layout rules (items keyed by their bank problem; the commit's m
      and a, with the parameter support replayed by row `posed_instances`);
    - grade 4's own files;
    - the DAG's realization search;
    - the carrier tie-breaks;
    - the decisions that move §7 to P.md.
- **Note 103.** Round 13 is (b) after round 12's (a), and §13.3 item 4 names (a) next. Reviews 23
  and 24 had no editorial findings, so one commit is consistent with R3.

## Blocking

**B1. At the commit under review, `search.py` exits 1 with an undisposed hit, and §13.2's counts
are not its output (item 2).**

- `a00dc04f` was written at 13:37 UTC, and then rebased onto `f505f78e` (committed 13:46 UTC). That
  commit adds the decision "2026-12-01. Component reads follow check.py; gate B reads Book I
  (note 56 §3)". It names `procedure/check.py`, a component, so `search.py` lists it as
  "UNDISPOSED". The script finds 74 entries (35 rows, 38 disposed, 1 undisposed), not §13.2's
  "73 … none is left".
- §13.2 calls the search "its output at this round". Research-asks.md A2 enters every hit. The
  script was built to refuse exactly this state, and at the commit it refuses.
- The entry probably does not bear. It changes how the item compiler reads a `#k` component, and
  lets gate B run on Book I. Its one point near this note is that `bindings.decodes` now gets the
  display "so the reach bound is reproduced", and m's count is already row `ports_reading`. But the
  disposition is the author's to write.
- *For a pass:* dispose of the entry (or enter it), rerun `search.py` on the tree the round is
  committed on, and state its counts from that run.
- *Why this is not only bad luck:* `procedure/push.py` rebases a round onto whatever landed first,
  so this can recur on any round whose search reads `decisions.md`. A remedy may be outside this
  note: for example, the push gate could run the note's own search script. That would be a workflow
  change under CLAUDE.md rule 14, so I note it here without proposing it.

## Reviews 23 and 24

Review 23's findings are the other reader's. I checked §13's answer to its B1 only by reading the
22 dispositions under P §7.18 and the new rows that it produced.

| Finding | Status at round 13 |
|---|---|
| R24 B1 (trace review 5's box sentence disposed of; precedent for "mandatory") | Resolved: rows `boxes_tr4`, `boxes_tr5`; §13.1 weighs them; the script refuses a row also disposed of |
| R23 B1 (P §7.18 searched only for rule 12) | Resolved as far as I checked: §7.18 searched whole, three rows, 22 dispositions that hold. One hit landed after the search ran: B1 |
