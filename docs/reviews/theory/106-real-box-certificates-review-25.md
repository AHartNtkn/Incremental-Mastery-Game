# Theory review 25 of note 106: certifying real parameter boxes (round 13, reader A)

- **Reviewer:** thread "Review note 106 round 9 (reviewer A)", now reader A of round 13 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 25, the next after round 12's 23 and 24; reader B works in parallel.
- **Not read:** reader B's review of round 13. None was on main when I started or when I committed.
  I read review 24 (round 12's reader B) to check that its finding is answered.
- **Reviewed:** [note 106](../../theory/106-real-box-certificates-resolution.md) §13 at `a00dc04f`
  (method (b), rederived from A1, one commit). Its draft is
  [`docs/ask-drafts/real-box-certificates-13.json`](../../ask-drafts/real-box-certificates-13.json),
  with its A2 exit record, and its measurements `search.py`, `edges.py` and `a2_past_exit.py` in
  [`docs/theory/106-measurements/`](../../theory/106-measurements/). Nothing in the note, the draft,
  the measurements, `procedure/`, `decisions.md` or Book I changed between `a00dc04f` and the commit
  this review is recorded on.
- **Checked against:** `docs/research-asks.md` A1 and A2; CLAUDE.md rules 2, 3, 11, 12 and 14;
  `procedure/ask.py`; note 103 (R2, R3); P §7.18 (rules 10 and 12); every `decisions.md` entry
  `search.py` finds, against its row or disposition; reviews 23 and 24.
- **Method:** [`106-real-box-certificates-review-25-check.py`](106-real-box-certificates-review-25-check.py)
  (run from the repository root; writes nothing; about 5 s). It re-runs A1 and A2 through ask.py,
  runs `a2_past_exit.py` and `search.py` at this commit, diffs `-13` against `-12`, and reads one
  disposition against its entry. I also ran `edges.py`: reject 0 of 168, other refusals at 125,
  `param_bounds` admits at 168 of 168, and the ratio-stop witness is 6.5e-9 under 1/5, as §13.2
  states. I checked every entry that mentions "7.18" in any spelling: each is a hit of the script.

## Verdict

**Fail.** Blocking B1 and B2. No editorial findings.

## What holds

- **ask.py.** A1 parses and is unchanged from `-12`. A2 takes its exit on exactly `proof_reach` and
  `float_bound`, and the steps and exit it writes equal the committed ones (date aside). Past the
  exit, `a2_past_exit.py` reports nothing. 89 rows: the 5 added (`support_not_narrowed`,
  `look_template`, `refused_not_built`, `boxes_tr4`, `boxes_tr5`) are those §13 names, and none
  changed. Each new quote lies in its entry.
- **Note 103.** Round 12 was (a), so round 13 rederives (b). Reviews 23 and 24 had no editorial
  findings, so one commit carries no side fix (R3).
- **Review 23 B1.** `search.py`'s P component is §7.18 whole. The three entries I named are rows,
  and §13.1 uses them: the narrowing rule is among the split decision's texts, and the two
  refused-family texts are among the fourth point's.
- **Review 24 B1.** The trace review 4 and 5 sentences are rows. §13.1 gives them to the
  "mandatory" question with a reason they do not settle it (boxes narrowed before any certificate).
  The review 5 entry's disposition is withdrawn, and the script now refuses an entry that is both a
  row and disposed of.

## Blocking

**B1. `search.py` fails at the commit that cites it. §13.2's "73 entries … none is left" is not
its output.**

- Run at `a00dc04f`, `search.py` exits 1: "entries named: 74; rows 35; disposed 38; undisposed 1"
  (item 2). The undisposed hit is 2026-12-01 "Component reads follow check.py; gate B reads Book I
  (note 56 §3)", which names `procedure/check.py`. It came with `f505f78e`, the parent of the round
  13 commit, so the count was taken before the round was rebased onto it.
- §13.2 gives the script's output as its count. A script that exits 1 is the construction refusing,
  and the note states a pass.
- The entry itself likely does not bear. It concerns the compiler's reading of `#k` components and
  gate B's reproduction of Book I's count, which reaches m only through rows `ports_reading` and
  `compiled_counts`. But the script, not the reviewer, must say so.
- *For a pass:* dispose of the entry in the script (or enter it), run the script on the commit that
  cites it, and take §13.2's counts from that run.

**B2. One new P §7.18 disposition says the entry "states nothing a certificate of Θ must hold".
The entry states such a thing.**

- `search.py` disposes of 2026-11-26 "Column digits are committed at their chart cell; acts after a
  wrong commit are graded on their actual inputs" with the shared reason: "a §7.18 rule on
  templates, layouts or compiled items for a given instance; it reads no parameter range and states
  nothing a certificate of Θ must hold".
- The entry (governing §7.18 rule 10) says the chart's rows and "the cell counts per column and row
  are maxima over the certified Θ, recorded by certify.py or stated by proof cells, and drawn at
  every parameter" (item 3). So a layout is sized from extrema over the certified Θ. Where Θ is not
  enumerated, the proof cells must state them.
- That is the same kind of requirement as row `computed_unit` ("applies where Θ is enumerated or
  proof cells state the atoms"), which this round's search entered. It bears on what a cell
  certificate of a real range must state, beside row `masses` (§6's "ranking extrema"). The entry's
  chart is grade 4's, but its rule is §7.18 rule 10's, and Book I's layouts are drawn at every θ
  too.
- *For a pass:* enter its sentence as a row, or give it a disposition that is true of it (for
  example, why layout maxima over Θ add nothing to rows `masses` and `computed_unit` for Book I).
  Check the other entries that share this reason against their text.

## Reviews 23 and 24, every finding

| Finding | Status at round 13 |
|---|---|
| R23 B1 (P §7.18 searched as rule 12 only; three bearing hits) | Resolved: §7.18 whole; three rows. One new disposition is untrue of its entry: B2 |
| R24 B1 (trace reviews 4 and 5 on narrowing boxes) | Resolved: rows `boxes_tr4`, `boxes_tr5`; disposition withdrawn |
