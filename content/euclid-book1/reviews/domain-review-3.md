# Independent review 3: P step 1 (Sample the domain), Euclid Book I

2026-11-26. Reviewer independent of the builder. Reviewed at commit 88ea908.
The later commits acda3de and 805efaa change none of the files reviewed
here. Checked against the same governing documents as review 2: CLAUDE.md,
note 39 (S1–S5), note 50 (H1–H4 as amended in 88ea908), note 15 §7.2 and
§7.9 item 7, the `docs/decisions.md` entry of 2026-11-26 and
`docs/vision/anthony-in-his-own-words.md` §10. I checked each of review 2's
nine findings against the new state. I reran `build.py` in a scratch copy,
`flag.py --test`, and `flag.py` on all 3,437 texts. I scanned the editions
in the stored search for corollaries to I.13, and compared the new family
with its item.

## Verdict

**Accepted.** No finding blocks acceptance. The blocking finding of review 2
is fixed. H4 (d) now reads a pointer in each admissible edition and classes
each reading by (a)–(c). COP 1888 3b is N, with a family that matches Hall
and Stevens's corollary. The stored domain is correct on all the evidence I
could check. Two findings should still be fixed in note 50, because they
are defects of the rule, not of this sample:

- The set of editions that must be examined is not closed. The stored search
  holds an admissible edition that was not examined (Playfair). It does not
  change D.
- A new sentence in H4 rests a general rule on an empirical claim about this
  subject's editions.

Neither changes the sample as stored. Both would let a second builder, on
this publisher or another, reach a different D. The remaining findings are
minor: text left stale by the fixes, and one family whose declared range
contradicts its own constraint.

## Status of review 2's findings

| # | Review 2 finding | Status |
|---|---|---|
| 1 | H4 (d) contradicts (c); COP 1888 3b misclassed | Resolved. (d) rewritten; "needs no edition" removed and its history noted; 3b is N with `supplements_of_same_angle_equal` and a `class_reason`. The family's range has a small defect: finding 3. |
| 2 | No universe of admissible editions; COP set undeclared | Partly resolved. Admissible now means published by the administration and consistent with the papers. The College's set is declared by its evidence and dated (Mackay 1887; Hall and Stevens 1888, preface July 1888). COP `ref` values now name clauses. Still open: which editions must be examined: finding 1. |
| 3 | H3 ambiguity | Resolved in note 50 ("which of its tags cover the declared scope"). `DOMAIN.md` still paraphrases the old wording: finding 4. |
| 4 | Flag rule a patched list | Mostly resolved. Revision 3 is written over the parts of a heading. It reproduces `flags_raw.tsv` exactly (249 lines in 59 documents), and `hits.csv` decides every line (249 = 249, no extras). Residual OCR gap and an overstated "held out": finding 5. |
| 5 | Stale "classed against Simson's text" | Resolved (`DOMAIN.md` "Classes and weights"). |
| 6 | `dropped.csv` coverage; paraphrased tag | Mostly resolved. Every flagged reprint is now covered by two grouped rows, the 1876 rubric is verbatim, and Cambridge Locals Seniors was added. Leftovers: finding 4. |
| 7 | Angle and point bounds as restrictions | Resolved: every declared bound is to be recorded `restricted` at step 4. |
| 8 | Card paraphrased; scope of weight 0 | Partly resolved. The decision entry now argues why weight 0 covers statements as well as proofs. The card is still not quoted verbatim, and the new sentence misstates it: finding 6. |
| 9 | `ref` with two meanings | Resolved (`class_reason` column; `ref` empty on N rows). |

## Findings

### 1. H4 still does not say which admissible editions must be examined (should fix)

- **Where:** note 50 H4 ("the admissible editions: editions of the text
  published on or before the administration whose content is consistent
  with that publisher's papers ... Each publisher's edition, or the editions
  examined and the evidence that admits them, is declared"). `DOMAIN.md`
  "Editions", `COP-2C`.
- **Rule:** note 50 H3's standard, that a second builder reruns the procedure
  and gets the same forms (it applies equally to classes). CLAUDE.md rule 2.
- **Evidence:** the admissible set is now defined, but the declaration
  covers only "the editions examined", and nothing says which ones must be
  examined. A part is N as soon as one admissible edition fails to match,
  and each non-matching reading becomes its own problem. So both the class
  and the set of N problems depend on which editions a builder happened to
  open. The stored search itself contains an admissible College edition
  that was not examined. Playfair's *Elements of Geometry*
  (`elementsgeometr01euclgoog`, 1856; it is in `results_ab.tsv` and
  `results_c.tsv`) prints a corollary to I.13: "The sum of all the angles,
  formed on the same side of a straight line DC, is equal to two right
  angles; because their sum is equal to that of the two adjacent angles
  DBA, ABC." It is published before 1888 and prints a corollary to I.13, so
  it passes the College criterion that `DOMAIN.md` states. It prints a
  reason with the corollary, so 3b's class and family do not change. A crude
  scan of the other Book I texts in the stored search (heading I.13, then
  "Cor" lines before I.14) found only Mackay (also as `cihm_59096`) and a
  later 1893 edition. Hall and Stevens is read in the 1892 reprint and
  assumed to match the 1888 first edition. `DOMAIN.md` does not state that
  assumption.
- **Fix:** close the set in note 50. For example: "the editions to examine
  are every edition of the text in the stored search (H3) published on or
  before the administration; an edition outside it may be added only with
  its identifier and date". In `DOMAIN.md`, list the College's admissible
  editions found that way, with Playfair among them. Record that Hall and
  Stevens is read from a later reprint, and why that is accepted.

### 2. A new H4 sentence states a fact about this text's editions as a premise of the general rule (should fix)

- **Where:** note 50 H4: "The enunciations of the text's propositions and
  their numbering are common to every edition, so a match against an
  enunciation holds in all of them; only corollaries, printed proofs and
  pointer requests need editions examined." Repeated in `DOMAIN.md`
  ("enunciations and their numbering are common to every edition").
- **Rule:** CLAUDE.md rule 9 (research notes are procedure only) and
  rule 10 (subject specifics live beside the content). Rule 11's "rest on no
  unfounded premise", applied here as good practice. Note 50 is written for
  any classical text whose instruments are historical papers.
- **Evidence:** the sentence is an empirical claim about one text's editions,
  used to exempt a class of matches from examination. It is not argued, and
  nothing guarantees it for another classical text. Editions of this text
  already depart from shared numbering elsewhere. Mackay has 11 axioms, with
  "the whole is greater than its part" as Axiom 8 and no 12th axiom
  (`b1t3elementsofeuclid00mack` line 740 ff.). Hall and Stevens put
  Euclid's ninth axiom before the eighth. For propositions the claim holds
  in the editions examined: Mackay's preface says no change was made to
  Euclid's sequence of propositions. So D is unaffected.
- **Fix:** remove the sentence from note 50. State the rule procedurally:
  a match needs every admissible edition examined, unless the domain
  declaration records evidence that the matched statement is printed in each
  of them. Then put the evidence for this text (proposition sequence and
  enunciations common to the editions examined, with citations) in
  `DOMAIN.md`.

### 3. `supplements_of_same_angle_equal`: declared range contradicts its constraint (minor)

- **Where:** `families.json`, family `supplements_of_same_angle_equal`
  (`angle_deg` range [1, 89]; constraint "for 'supplementary' ... angle_deg
  is read on [1, 179]").
- **Rule:** note 39 S4 (declared ranges and the constraints a generator must
  respect).
- **Evidence:** the parameter's declared box is [1, 89], and a constraint
  then widens it for one value of `kind`. A generator that reads the box
  never produces an obtuse angle in the supplementary case. One that reads
  the constraint does. The bank instance (`bank_params.json`, `cop1888_3b`,
  70°) does not show which reading holds. The rest of the family matches
  Hall and Stevens's corollary as `DOMAIN.md` quotes it: both cases,
  three separate angles, the result.
- **Fix:** declare the range per case, for example with two parameters or a
  range keyed by `kind`, so that the box alone states the support.

### 4. `DOMAIN.md` text left stale by the fixes (minor)

- **Where:** `DOMAIN.md` lines 34–36, 54–58, 83–84, 92–94 and 163;
  `dropped.csv`, row S1.
- **Rule:** repo conventions ("Never leave two live versions").
- **Evidence:**
  - Line 34 still gives H3's old wording ("the set of tags or the scope a
    tag names").
  - Lines 35–36 say the 1876 paper names "which questions Books I and II
    candidates omit". Line 131 and the verbatim `dropped.csv` row say Book
    II.
  - Lines 54–58 count Smith's Toronto edition (1879) among the Ontario
    editions. Under the new date condition it is not admissible for the
    1873–1875 administrations. The class is unchanged, since Simson, Potts
    and Todhunter all print the proof of I.32 Cor. 2.
  - Lines 83–84 say `dropped.csv` has 99 rows; it has 102.
  - Lines 92–94 keep the Cambridge Locals "section letter" sentence with no
    row behind it.
  - Line 163 says every box is "narrower than the wording". The full-turn
    boxes are not.
  - The `dropped.csv` S1 row names no document, although `hits.csv` names
    Deakin's two scans (`riderpapersoneu00deakgoog`,
    `riderpapersoneuc00deakuoft`).
- **Fix:** bring each line into agreement with note 50 and the stored files.
  Name the Deakin documents in the S1 row.

### 5. Revision 3 still misses the OCR "l" for the numeral; "held out" is overstated (minor)

- **Where:** `search/flag.py` (`BOOK1_REF`, `RUBRIC`, `KNOWN`). `DOMAIN.md`
  lines 125–127.
- **Rule:** note 50 H3. CLAUDE.md rule 3.
- **Evidence:** `BOOK1_REF` and `RUBRIC` accept "I" and "1" but not "l" or
  "L", the commonest OCR readings of the numeral. Review 2 named "Book l."
  explicitly, and it still fails, as do "Euclid, Book L" and "Candidates
  who take Book l. only". Also missed: "Euclid, Book the First." and the
  rubric "Candidates who take only the First Book". The six "held out" cases
  were printed in review 2, which the builder read before writing revision
  3, so they were not held out from the rule's author. Mitigation: the
  permissive probe of review 2 accepted "l". Over the same corpus it found no
  form outside the kept nine, so D is unaffected.
- **Fix:** accept "l" and "L" as the numeral, "the First", and "first book"
  in the rubric pattern. Rerun and decide any new lines. Describe the six
  cases as "added after review 2", not as held out.

### 6. The decision entry still paraphrases the card, and its new sentence misstates it (minor)

- **Where:** `docs/decisions.md`, 2026-11-26 entry ("its reason is that the
  text is practice material"). `DOMAIN.md` lines 7–9 (an italicised
  paraphrase presented as the card).
- **Rule:** repo conventions (decisions record who decided and why).
  CLAUDE.md rule 1.
- **Evidence:** the card reads: "The target is applying Book I's results and
  proving unseen problems. Euclid's specific proofs are practice material,
  not things to memorize." It calls the proofs practice material, not "the
  text". The argument that weight 0 also covers statements stands. It rests
  on the card's first sentence (the target names only applying results and
  proving unseen problems), not on a reason the card does not give.
- **Fix:** quote the card verbatim in both places. Rest the reading on the
  target sentence.

## Checked and found sound

- **Build:** `build.py` in a scratch copy reproduces `items.csv` and
  `sources.csv` byte for byte: 9 forms, 94 rows, 82 parts (57 R, 25 N), 12
  out-of-run rows, 25 families. Total weight is 24 (23 × 1 + 2 × ½),
  matching "Counts". `procedure/check.py` raises no Sample finding. Only the
  missing split and anchors remain.
- **Search:** `flag.py --test` prints 29 of 29. Revision 3 on all 3,437
  texts reproduces `flags_raw.tsv` exactly, and it contains all of
  revision 2's 121 lines. I read every "rejected: not an examination
  heading" and Deakin line in `hits.csv`. All 44 non-heading rejects are
  running heads, textbook prose, citations or advertisements. The 17 Deakin
  lines are question references inside an author's practice papers (S1).
  The 1876 rejects quote the "Book II" rubric correctly.
- **Note 50 amendments, apart from findings 1 and 2:**
  - H3's narrowed text ("which of its tags cover the declared scope") removes
    the ambiguity.
  - (d) as a per-edition reading is consistent with (c) and the every-edition
    rule.
  - The rule that a part is N "read as" the non-matching editions' readings,
    each a problem at a shared weight, is argued: those are the problems a
    candidate of that publisher could meet as new.
  - The date condition (published by the administration) is right.
  - The new text contains no Book I theorems or proof content.
- **COP classing:** 3b is N on the strength of Hall and Stevens's unproved
  corollary. Mackay's corollaries are printed with proofs, so they are R
  there; Playfair's is printed with a reason, also R. 1889 item 2 stays N in
  every edition considered.
- **Form records:** `class_reason` on both COP N parts states the clause and
  the editions. The COP R `ref` values now name the clause rather than
  Simson's numbering. ONT 1875 item 5 remains R: the proof of I.32 Cor. 2
  is printed in Simson, Potts and Todhunter, all published before 1873.
