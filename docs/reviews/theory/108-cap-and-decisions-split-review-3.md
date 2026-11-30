# Theory review 3 of note 108: a cap on workflow notes, and splitting decisions.md (round 2, reader A)

**Verdict: pass.** I report nothing, either on the question or as a side
item. Every finding of round 1 (reviews 1 and 2) is resolved, and the
fixes introduce nothing new.

- **Reviewer:** reader A of round 2. Decision 2026-11-30 "Two independent
  reviewers read each review round of a theory note (note 96, note 92
  C2)" makes two readers per round. The procedure followed is that
  decision and three others:
  - decision 2026-11-30 "Reviews run until clean (note 92 C1, status quo kept)";
  - decision 2026-11-26 "Review findings are measured defects" (W1, note 87 R1);
  - decision 2026-11-26 "A review answers its declared question".
- **Reviewed:** [note 108](../../theory/108-cap-and-decisions-split-resolution.md)
  and `92-measurements/m17-decisions-rows.csv`, at `5d98c1f2`.
- **Read:** reviews 1 (reader B) and 2 (mine), from round 1.
- **Not read:** reader B's round-2 review.
- **Method:**
  - I read the diff of `5d98c1f2`.
  - I checked each of the five CSV rows against its finding in the review
    file.
  - I searched the other 33 rows' review files for any mention of
    `decisions.md` near a finding.
  - `m17.py` is unchanged, so its round-1 figures stand.

## Round-1 findings

- **F1 (review 2) and B1 (review 1): resolved.** §1 now classes five rows,
  and `m17-decisions-rows.csv` lists them. Each class matches the finding
  as written:
  - **Unstruck text in an entry (three rows).** These are Book I trace
    review 6 M4, note 88 review 6 AB4 and game review 17 H2.
  - **A misread of an entry (note 88 review 9 AE1).** The finding quotes
    the 2026-11-26 coin entry, "trial and error is not a calculation", and
    faults the amendment's reading of it. So the entry was found, and its
    content was misread.
  - **Code that had not yet applied the entry in force (game review 19,
    finding 1).** The review itself places the decision 27 seconds before
    the reviewed commit, as work in flight.

  None of the other 33 rows' findings locates or misreads a
  `decisions.md` entry. I checked the mentions in 86 review 1, 88 reviews
  7 and 11, 91 review 1, game review 4 and grade 4 trace review 24. Each
  is a source citation or a different finding. So 5 + 33 = 38 holds.

  §3 now derives D4 from all five rows, by kind:
  - P would move the three unstruck sentences with their entries.
  - The other two are not cases of a worker failing to find an entry,
    which is the defect R2's trigger names.

  So D4 and R2 stand on the corrected count.
- **Reader B's S1: resolved.** Note 94 C9 is added, and the count is now
  nine decisions; the three changed decisions are unchanged.
- **Review 1's S2 and review 2's S2: resolved.** "Mostly" is replaced by
  the stated mix of standing rules and one-off justifications, with an
  example of each.
- **Review 2's S1: resolved.** The critical-path bullet now takes the
  owners and stage states from `owners.json` and `verify.py` at
  `7c7dc210`. The compute estimate and the waits stay attributed to the
  reports, and §5 keeps that as a residual.

## Findings on the question

None.

## Side items

None.
