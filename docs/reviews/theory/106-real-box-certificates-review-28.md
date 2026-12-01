# Theory review 28 of note 106: certifying real parameter boxes (round 14, reader B)

- **Reviewer:** thread "Review note 106 rounds 9–14 (reviewer B)", reader B of round 14 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 28 on the pairs' pattern (reader A 27); reader A works in parallel.
- **Not read:** reader A's review of round 14. None was on main when I started or when I committed.
  Review 25 (round 13, reader A) is read now, only to check round 14's answers to it.
- **Reviewed:** [note 106](../../theory/106-real-box-certificates-resolution.md) §13 at `1959b904`
  (method (a), one commit), with
  [`docs/ask-drafts/real-box-certificates-14.json`](../../ask-drafts/real-box-certificates-14.json),
  [`search.py`](../../theory/106-measurements/search.py) and
  [`a2_past_exit.py`](../../theory/106-measurements/a2_past_exit.py).
- **Checked against:** `docs/research-asks.md` A2; note 105 R1, R2, R7; note 103 R2, R3; P §7.18;
  every entry `search.py` disposes of, read against its reason; Book I's `tools/record.py`; reviews
  25 and 26, every finding.
- **Method:** [`106-real-box-certificates-review-28-check.py`](106-real-box-certificates-review-28-check.py)
  (run from the repository root at `1959b904`; writes nothing). I listed every disposed entry whose
  text speaks of Θ, certification, a support, a parameter or a range, whatever its reason, and
  read each one against the reason it is given. This goes further than the script's new refusal,
  which looks at two kinds of reason only.

## Verdict

**Fail.** No blocking finding; editorial E1. It changes no conclusion, but under the two-reader rule
a round passes only when both readers report nothing.

## What holds

- **The search passes at the commit that carries it (item 1).** `search.py` exits 0 at `1959b904`:
  74 entries, 37 rows, 37 disposed of, none left over, none both, none contradicted. Past the exit
  nothing is refused (91 rows; the exit is A2's on `proof_reach` and `float_bound`). §13.2's counts
  are this output (review 26 B1).
- **The new disposition answers review 26 B1.** "Component reads follow check.py; gate B reads
  Book I" is the compiler's `#k` reading and gate B's reproduction of the count. m reaches the note
  through rows `ports_reading` and `compiled_counts`. I agree it does not bear.
- **Review 25 B2's two rows.**
  - `layout_maxima` (maxima over the certified Θ, recorded or stated by proof cells) and
    `certified_results` (R_T, the type's certified result set) are what a certificate must give
    beyond the support. §13.2 groups them so.
  - The script now refuses a "reads no parameter" or "nothing a certificate" reason on an entry that
    speaks of Θ, and a grade-4-only reason on an entry adopted into §7.18.
- **The other reasons I read hold.** Of the disposed entries that speak of Θ, certification, a
  support or a range:
  - the DAG's certified realization search is the graph's, not a family's Θ;
  - the gate certificate in "Lesson offers …" is a gate's;
  - "A declared decision domain must give two outcomes" names a production's declared domain;
  - the grade 4 entries (port sorts sampled "over Θ", the certify imports, the anchors' one-instance
    support) concern integer ranges or finite supports.
- **Note 103.** Round 14 is (a) after (b), and item 4 names (b) next. With no editorial findings
  in reviews 25 and 26, one commit is consistent with R3.

## Editorial

- **E1. Four dispositions say anchors have no Θ to certify. Book I's record certifies each anchor
  over a one-instance Θ (item 2).**
  - The four entries:
    - "Book I: anchor families are the split-anchor stage's own output";
    - "The procedure check reads written anchor families …";
    - "Book I: an anchor problem carries its source's figure";
    - "A problem is a written anchor exactly when …".
  - Their reasons say anchor families "have no declared Θ to certify", or come "with no declared
    Θ".
  - `tools/record.py` `support()` records an anchor's support as `"status": "certified", "method":
    "enumerated"`, which "covers" "rule 12 over a one-instance Θ: the anchor's stored trace,
    step-checked when written". Grade 4's record does the same ("a support certified over their
    one-instance Θ").
  - So an anchor does have a Θ, of one instance, and rule 12 certifies it by enumeration. The
    conclusion stands, because a one-instance Θ is finite, enumerated and has no real range. The
    stated reason is false, though, and it is the reason the script records as the judgment.
  - Word it so: an anchor's Θ is one instance, certified by enumeration in `record.py`, with no
    real range.

## Reviews 25 and 26

Review 25's findings are the other reader's. I checked round 14's answers to them only where they
meet mine, which is the search and its dispositions.

| Finding | Status at round 14 |
|---|---|
| R26 B1 (`search.py` exits 1 at the reviewed commit; counts not its output) | Resolved: exit 0 at `1959b904`, counts its output |
| R25 B1 (as R26 B1) | Resolved, as above |
| R25 B2 (a disposition its entry contradicts) | Resolved: rows `layout_maxima`, `certified_results`; the script refuses that pattern. Four anchor reasons misstate Θ: E1 |
