# Theory review 23 of note 106: certifying real parameter boxes (round 12, reader A)

- **Reviewer:** thread "Review note 106 round 9 (reviewer A)", now reader A of round 12 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 23, the next after round 11's 21 and 22; reader B works in parallel.
- **Not read:** reader B's review of round 12. None was on main when I started or when I committed.
  I read review 22 (round 11's reader B) to check that its findings are answered.
- **Reviewed:** [note 106](../../theory/106-real-box-certificates-resolution.md) §12 at `c5cb0754`:
  defect commit `e042baff` (method (a), patching round 11), then side commit `c5cb0754`. Its draft is
  [`docs/ask-drafts/real-box-certificates-12.json`](../../ask-drafts/real-box-certificates-12.json),
  with its A2 exit record, and its measurements
  [`search.py`](../../theory/106-measurements/search.py),
  [`edges.py`](../../theory/106-measurements/edges.py) and
  [`a2_past_exit.py`](../../theory/106-measurements/a2_past_exit.py). Nothing in the note, the draft,
  `procedure/`, `decisions.md` or Book I changed between `c5cb0754` and the commit this review is
  recorded on.
- **Checked against:** `docs/research-asks.md` A1 and A2 ("List the components where the decision
  lands (A1's files and rules) … Enter every hit as a constraint row"); CLAUDE.md rules 2, 3, 11, 12
  and 14; `procedure/ask.py`; note 103 (R2, R3); resolution of problem 38 §6; P §7.18; Book I's
  `productions.py` (`side_ratio`, the 1/5 stop, `stated_bounds`, `param_bounds`); every
  `decisions.md` entry that names P §7.18; the box-fix decision; reviews 21 and 22.
- **Method:** [`106-real-box-certificates-review-23-check.py`](106-real-box-certificates-review-23-check.py)
  (run from the repository root; writes nothing; about 5 s). It re-runs A1 and A2 through ask.py,
  runs `a2_past_exit.py` and `search.py` on `-12`, diffs `-12` against `-11`, imports `search.py`'s
  patterns, and lists the entries that name P §7.18 but are neither rows nor hits of the script. I
  also ran `edges.py`: reject 0 of 168; other refusals at 125; `param_bounds` admits at 168 of 168;
  at the ratio stop the stored triangle passes and the least exact triangle rounding to it is
  6.5e-9 under 1/5, as §12.2 states.

## Verdict

**Fail.** Blocking B1. No editorial findings.

## What holds

- **ask.py.** A1 parses and is unchanged from `-11`. A2 takes its exit on exactly `proof_reach` and
  `float_bound`, and the steps and exit it writes equal the committed ones (date aside). Past the
  exit, `a2_past_exit.py` reports nothing. 84 rows: the 4 added (`free_def`, `ranking_switch`,
  `computed_unit`, `anchor_support_read`) and 3 changed (`box_slack`, `code_productions`,
  `float_bound`) are those §12.2 lists. Each new quote lies in its entry.
- **Note 103.** Round 11 was (b), so round 12 patches (a), and §12.3 item 4 names (b) next. Defect
  and side fixes are two commits. The side commit holds only 21 E1, 21 E2 and the method line.
  22 E1, done in the defect commit, is named with the reason.
- **Review 21 B1 / review 22 B1, as posed.** The search is a script that states what "names a
  component" means, takes `construct.py` and `check.py` whole, prints each hit against the rows and
  the dispositions, writes each reason, and exits 1 on a hit with neither. It exits 0 at this
  commit: 51 entries, 31 rows, 20 disposed of. §12.2's counts are its output. The three entries
  reviews 21 and 22 named are rows or disposed of: "Note 91 adopted …" is `free_def`, "Ranking e:
  the range exception …" is `ranking_switch`, "A computed decision is one unit …" is
  `computed_unit`, and "Productions declare their port sorts …" and "game/tools …" fall to the
  script's patterns. The narrowing of "rule 12" to P's rule 12 is stated and holds: the entries it
  drops cite CLAUDE.md's rule 12 (item 2's search of "rule 12" outside the pattern finds only
  those).
- **Review 21 B2 / review 22 E1 (the admit direction).** `code_productions` states each stated
  bound's and the stop's pass condition from the code: a stored measure passes down to
  lo − (`FLOAT` + its error bound), and the stop refuses only under 0.2 − `FLOAT` − its error bound.
  `box_slack` gives the exact figure's reach as `FLOAT` plus up to twice the error bound, with
  `edges.py` part 3's witness. `param_bounds`' 1e-9 is dated before the fix (the fix's Governs line
  does not name it), and the fix is said to have widened the admit direction, not opened it.
- **Review 21 E1 and E2.** §12.1 says a wrongly admitted θ is played only once an instances stage
  stores it, which Book I lacks, and that a θ outside a parameter range is never drawn. The grouped
  rule 12 entries are no longer hits, and the script names every hit.

## Blocking

**B1. A1 lands in P §7.18, but the search takes only its rule 12. Entries that name other rules of
§7.18 and bear on the decision are neither rows nor disposed of.**

- §12.2 takes `construct.py` and `check.py` whole because "A1 lands in both files". That is review
  22 B1's standard: search a component "as A1 names it …, not a subset chosen in advance". A1's
  `lands` names `procedure/P.md`, and §12.1 gives "P §7.18". `search.py`'s component is "P §7.18
  rule 12" alone (item 2).
- 22 entries name §7.18 and are neither rows nor hits of the script (item 2). Most are about
  templates and interfaces. Three bear:
  - **2026-11-26 "A route's success includes the method's scored work; decisions come first"**
    (§7.18 rule 1). "A step type the support uses that no sampled problem shows is a certificate
    failure, fixed by extending the bank with the generator …, never by narrowing the support. The
    earlier restriction to an item support Θ′ is withdrawn (resolution §6 allows Θ′ only where a
    template's own predicates fail)." That is a rule on when Θ may be restricted, which is the
    split decision's "mandatory" and restriction question (§12.1). It also bears on row
    `restriction`.
  - **2026-11-26 "A look that finds a wrong template prompts a reading of the source's assessed
    act"**. It governs §7.18 rules 1, 8, 10, 11 and 14, and rule 14 is the source of the exclusion
    of "the stored instances as Θ". Round 11 disposed of it in §12.2's text. Round 12 replaced that
    text with the script, whose patterns do not reach it, so its disposition was dropped.
  - **2026-11-30 "The interfaces stage builds no family the record refuses, and the gate report
    lists it"**. It applies the "reportable obstruction" (§7.18 rule 11) downstream: a refused
    family is not compiled or gated, and it is listed. That is what happens to a family no
    candidate covers, the split decision's fourth point (rows `record_refuses`, `obstruction`,
    `refused_family`).
- *For a pass:* make the script's P component §7.18 as A1 names it (every rule of the section), or
  say in the script why a part of §7.18 the decision lands in cannot bear. Then enter each hit as a
  row or dispose of it there, the three above among them.

## Reviews 21 and 22, every finding

| Finding | Status at round 12 |
|---|---|
| R21 B1 (search not complete; counts typed) | Resolved: `search.py`, counts its output. The P §7.18 component is narrower than A1: B1 |
| R21 B2 (admit extent understated; edges.py measured no stated bound) | Resolved: extent `FLOAT` + 2·err, stated from code and witnessed at the stop |
| R21 E1 ("drawn, stored and played") | Resolved |
| R21 E2 (the eight grouped entries) | Resolved: no longer hits under P's pattern; the script names every hit |
| R22 B1 (three hits; search `construct.py` as A1 names it) | Resolved for `construct.py` and `check.py`; the same standard for P §7.18: B1 |
| R22 E1 (the admit direction predates the fix) | Resolved |
