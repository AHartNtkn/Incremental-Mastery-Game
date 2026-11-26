# Independent review 2: P step 1 (Sample the domain), Euclid Book I

2026-11-26. Reviewer independent of the builder. Reviewed at commit 9341fcc.
Checked against CLAUDE.md (rules 1–3, 9, 10 and the repo conventions),
note 39 (S1–S5), note 50 (H1–H4 as amended in 9341fcc), note 15 §7.2 and
§7.9 item 7, the new `docs/decisions.md` entry of 2026-11-26 and
`docs/vision/anthony-in-his-own-words.md` §10. I checked each of review 1's
18 findings against the commit, and checked the edition claims in
`DOMAIN.md` ("Editions") against the archive.org OCR of Hall and Stevens
(`elementseuclidv01simsgoog`), Mackay (`b1t3elementsofeuclid00mack`, Toronto
1887), Todhunter (`1876elementsofeuc00todh`), Layng (`layngeuclid00euclrich`),
Potts (`euclidselementso0000unse`) and Smith (`elementsofgeomet00smituoft`).
I reran `build.py` in a scratch copy and `flag.py` (its test and the whole
corpus), and ran a wider probe of my own over the corpus.

## Verdict

**Not yet accepted.** Most of review 1 is fixed well. Findings 4, 7, 8, 9,
11, 12, 13, 14, 15, 16 and 18 are resolved. Findings 1 and 3 are resolved by
sound amendments to note 50, though the H3 text has a new ambiguity. One
finding blocks acceptance, and it was introduced by the fix for review 1's
finding 2. The new clause H4 (d) classes the College of Preceptors 1888
"prove also its corollaries" part as reproducing "without an edition". That
contradicts H4 (c) and the new every-edition rule. The same reasoning made
1889 item 2 using-or-new. Hall and Stevens, one of the editions `DOMAIN.md`
itself admits for that publisher, prints its I.13 corollary without a proof.
So under (c) and the every-edition rule the part is not reproducing. Review 1's
findings 6 and 10 are only partly resolved. The flag rule is still a list
patched to the strings review 1 named, and its recall test certifies that
list. A wider probe I ran finds no missed form, so the sample stands.

## Status of review 1's findings

| # | Review 1 finding | Status |
|---|---|---|
| 1 | Ontario version and the 8→7 rubric | Resolved. H3 amended with a reason; applied in `DOMAIN.md`. New ambiguity in the amended text: finding 3 below. |
| 2 | One edition for all publishers | Partly resolved. Editions are now declared per publisher, but the COP set is open and the COP 1888 part is classed by a clause that contradicts H4: findings 1 and 2. |
| 3 | Corollary proofs under H4 (c) | Resolved. (c) amended; COP 1889 item 2 reclassed to N with a family; ONT 1875 item 5 kept R. I verified that I.32 Cor. 2 has a printed proof in Simson's text, Potts (line 2053 ff.), Todhunter (line 2108 ff.) and Smith (Cor. 2 with proof). |
| 4 | Out-of-run rows | Resolved. 12 rows with `tag_kept = no`, the Books I–II tag, and a reference instead of text. Counts 2, 3, 4, 3 match the reprints. |
| 5 | Dropped forms only as categories | Mostly resolved (`dropped.csv`, 99 rows). Gaps: finding 6. |
| 6 | Search not rerunnable; recall unchecked | Partly resolved. `fetch.py`, `no_ocr.txt` and `flags_raw.tsv` are stored, and the stored rule reproduces `flags_raw.tsv` exactly. The recall check is the patched list: finding 4. |
| 7 | `quad_bisectors_angle` convexity | Resolved (`simple_quadrilateral`; vacuous constraint dropped). |
| 8 | "Any point" frames | Resolved (u, v in [−1, 2] in the figure's frame; boundary and vertices included; the centre case noted). |
| 9 | `parallels_equal_inclinations` degenerate case | Resolved. |
| 10 | "Whole shape space" claim | Partly resolved. Reworded, but only ratio bounds go to step 4 as `restricted`: finding 7. |
| 11 | `square_secant_exceeds_diagonal` mirror | Resolved (`mirror` parameter). |
| 12 | `perpendicular_shortest` givens | Resolved (givens B, C, P, Q, R; R placed by constraint). |
| 13 | ONT 1873 (b) Q5 transcription | Resolved; `_about` corrected. |
| 14 | 1873 (a)/(b) provenance | Resolved. I confirmed that (b) is not Smith's 1872 paper, which has different questions and no rubric. |
| 15 | Alternatives | Resolved in H4 (½ each); weights in `items.csv` are 0.5 and 0.5. |
| 16 | Vague refs | Resolved (numbers given; parallelogram cites the N.B. to I.34). |
| 17 | Weights not a decision | Resolved (entry of 2026-11-26); wording: finding 8. |
| 18 | Next free number | Resolved (51). |

## Findings

### 1. H4 (d) contradicts (c) and the every-edition rule; COP 1888 item 3b is misclassed (blocking)

- **Where:** note 50 H4, clause (d) and "Clause (d) needs no edition".
  `forms.json` line 132 (COP 1888-12 item 3b, class R, ref "H4 (d)").
  `DOMAIN.md` lines 62–71.
- **Rule:** note 50 H4 as amended. (c): "A proof the edition does not print
  ... is not under (c)". Also: "When the evidence leaves several editions and
  they class a part differently, the part is reproducing only if it matches
  in every one of them".
- **Evidence:** the item reads "Having proved this proposition, prove also
  its corollaries." It asks for proofs. `DOMAIN.md` admits Mackay and Hall
  and Stevens for the College ("an edition of that kind"). Mackay prints two
  corollaries to I.13, each with a proof (`b1t3elementsofeuclid00mack`
  line 2353 ff.). Hall and Stevens prints one corollary, "Angles which are
  complementary or supplementary to the same angle are equal to one
  another", with no proof (`elementseuclidv01simsgoog` line 2397). In Hall
  and Stevens the requested proof is therefore one the edition does not
  print. Under (c) that is not reproducing, and under the every-edition rule
  the part is using-or-new. The build applies exactly this reasoning to COP
  1889 item 2: Hall and Stevens gives the I.6 corollary with "Hence" and no
  proof, so that item is N. Clause (d) reaches the opposite class for the
  same situation by declaring the edition irrelevant. "Needs no edition" is
  false whenever what the pointer reaches (a statement only, or a statement
  with its proof) depends on the edition. In the editions that print no
  corollary at I.13 (Simson, Todhunter, Layng), the pointer reaches nothing.
  The rule of note 50's own "why" ("H4 classes by an established match")
  is not met.
- **Fix:** amend (d) so that it only resolves the pointer. A request that
  names its result only by pointing into the text has, in each admissible
  edition, the result the pointer reaches there. That result is then classed
  by (a)–(c) in each edition, and the every-edition rule applies. Delete
  "Clause (d) needs no edition" and the matching sentence in "Why the
  amendments". Then reclass COP 1888 3b. On the present evidence it is N
  and needs a family. A family for "prove the corollaries" must also say
  which statements it covers when admissible editions print different ones
  (one corollary in Hall and Stevens, two in Mackay). Settle that in
  note 50 by the same research, not in the family. Alternatively, narrow
  the College's edition set with evidence that excludes Hall and Stevens
  (finding 2), and record it.

### 2. H4's set of admissible editions has no stated universe; the COP set is not declared (should fix)

- **Where:** note 50 H4 ("the editions consistent with that publisher's
  papers"). `DOMAIN.md` lines 62–71. COP `ref` values in `forms.json` lines
  129–161.
- **Rule:** note 50 H4 ("Each publisher's edition, or set of editions, is
  declared in the domain declaration with that evidence"). Note 50's own
  standard for H3, that a second builder reruns the rule and gets the same
  result. CLAUDE.md rule 2.
- **Evidence:** "Consistent with the papers" ranges over an unstated
  universe of editions, and the every-edition rule makes the class depend on
  that universe. One added edition can turn any R part into N. `DOMAIN.md`
  declares the College's set only as "an edition of that kind" (one with
  corollaries at I.13). Yet it tests 1889 item 2 against Simson and Layng,
  which that same evidence excludes, and it never lists the members. No
  date condition is stated either. Mackay is entered 1887 and Hall and
  Stevens is first edition 1888 (preface July 1888), so both predate the
  Christmas 1888 paper, but `DOMAIN.md` does not show this. Last, the
  College's R `ref` values give Simson's numbers ("Defs. 30-34", "Defs. 1,
  10, 15"). The `_about` defines `ref` as "the statement of the publisher's
  edition", and the College's edition is not Simson's.
- **Fix:** in note 50, fix the universe so that it is closed and can be
  rerun. One option: the editions of the text found by the stored search
  (H3), published before the administration. Each publisher's admissible set
  is then that universe filtered by the papers' evidence. In `DOMAIN.md`,
  list each publisher's set by identifier and date, with the evidence for
  each member and for each exclusion. Give COP `ref` values in that set's
  terms, or say that the numbers are Simson's and used only as labels.

### 3. Amended H3 is ambiguous about tags outside the scope (should fix)

- **Where:** note 50 H3: a version changes when "the set of tags the
  publisher uses" changes, but "a tag outside the declared scope does not
  start a new version".
- **Rule:** CLAUDE.md rule 2 (an unclear governing text is settled, not
  left to the builder).
- **Evidence:** if a publisher adds or drops a tag outside the scope (a
  Book III rubric, say), the first clause starts a new version and the
  second does not. Which forms are pooled depends on the reading. For
  Ontario the result is the same under both readings. I checked the
  rubrics: 1873 (a) "first eight" plus a Books I and II clause; 1873 (b)
  and 1874 "first seven" plus such a clause; 1875 the same with "Those
  students". 1876 has only "Candidates who take Book II will omit Questions
  1, 2 and 3" in three reprints. So the Book I tag disappears in 1876, as
  `DOMAIN.md` says. The argument for the amendment is sound: a version is
  the publisher's statement of the target, and run length is sample size.
- **Fix:** say it once. For example: "A version changes when a tag naming
  the declared scope appears or disappears, or when the scope such a tag
  names changes; changes to other tags never start a new version." Add one
  line on why tags outside the scope do not bear on the target.

### 4. The flag rule is still a patched list, and its recall test certifies the list (should fix)

- **Where:** `search/flag.py` (`CORE`, `TAIL`, `RUBRIC`, `KNOWN`).
  `DOMAIN.md` lines 112–119.
- **Rule:** note 50 H3 (the stored flag rule is what makes "every form
  available" a procedure). CLAUDE.md rule 3 ("certification against a
  hand-written list certifies the list").
- **Evidence:** the 22 test strings are the kept forms' own headings and
  exactly the variants review 1 named, so the test passes by construction.
  New variants of the same kind still fail `book1_line`: "Book 1.",
  "Book l." and "Euclid, Book 1." (common OCR of the numeral), "Euclid, Bk.
  I.", "Book I. of Euclid.", "Euclid's Elements, Book I.", "Euclid. Book I.
  (Time, 2 hours.)", "EUCLID, BOOK I. Time allowed, two hours.", "Euclid:
  Book I. with simple deductions.", "Euclid, Book I., and easy
  deductions.". They also fail `RUBRIC`: "Candidates for Book I. only",
  "Candidates who offer Book I. only", "who take Book 1 only". Because the
  rule accepts a line only when everything after the core is on an allowed
  list, every unlisted tail is a miss. Mitigation: I ran a permissive probe
  over all 3,437 texts. It accepted any line of 90 characters or fewer naming
  Book I/1/l or "Bk." with no wider scope, after an examination header, and
  any "Book I … only" or "only … first book" within two lines. It returned
  237 lines. Every line outside the 22 known documents is a textbook
  heading, a rider worded "by the first book only", a bar-examination
  heading or prose. None is a form on Book I alone. So no form was missed in
  this corpus, and D is unaffected.
- **Fix:** make the stored rule permissive by design and put precision in
  the hand inspection that already follows. Accept OCR forms of the
  numeral, allow any tail that does not widen the scope, and allow any
  "only" rubric that names Book I or the first book. Rerun it, record each
  new flag in `hits.csv`, and test recall on headings not used to write the
  rule (for example, ones drawn from the probe output above, or from a
  stored list a second person writes).

### 5. `DOMAIN.md` still says every part is classed against Simson's text (should fix)

- **Where:** `DOMAIN.md` lines 123–127 ("Each item part is classed by
  matching its requested result against Simson's text, the edition whose
  numbering the papers' own references follow ...").
- **Rule:** repo conventions ("Never leave two live versions"). Note 50 H4
  as amended (editions per publisher).
- **Evidence:** this sentence is the pre-amendment rule, and it lists
  Ontario's references as if they fixed every publisher's edition. It
  contradicts the "Editions" section 50 lines above and the COP classing.
- **Fix:** replace it with a pointer to "Editions": each part is classed
  against its publisher's declared set.

### 6. `dropped.csv` does not cover every document seen, and one tag is paraphrased (minor)

- **Where:** `procedure/domain/dropped.csv`. `DOMAIN.md` lines 82–84.
- **Rule:** note 50 H1 (a dropped form is recorded with its reason). Review
  1 finding 5 ("every form the build saw and left out").
- **Evidence:** the 22 flagged documents include `euclidselemewest00pott`,
  `euclidselementso00pott`, `euclidselements00kirkgoog`, the other Smith
  printings and the `cihm_*` scans. All hold the same left-out papers
  (Ontario Second Class 1871, 1872, 1876; First Class; Toronto
  Matriculation), but only `euclidselementso0000unse` has a "same papers as
  Smith" row. The Cambridge Locals "section letter" in `DOMAIN.md` has no
  row. The 1876 row's `tag_as_printed` paraphrases the rubric ("names only
  what Books I and II candidates omit"). The reprints print "Candidates who
  take Book II will omit Questions 1, 2 and 3".
- **Fix:** add a reprints column, or one row per document, so that every
  flagged document's left-out forms are traceable. Store `tag_as_printed`
  verbatim. Add the Cambridge Locals row or drop the sentence.

### 7. Angle cut-offs and point frames are restrictions too, but only ratio bounds go to step 4 (minor)

- **Where:** `DOMAIN.md` lines 147–155. Families with [1, 89] or [1, 179]
  angle boxes. The u, v ∈ [−1, 2] point frames.
- **Rule:** note 39 S4. Note 15 §7.18 rule 12 (`restricted` and `lost`).
- **Evidence:** "stopping 1° short of a degenerate figure" removes
  admissible figures (base angles in (0°, 1°)), and the point frames
  exclude points far from the figure that "any point" allows. Both are
  narrower than the wording in the same way as the ratio bounds. Only the
  ratio bounds are said to go to step 4 as `restricted`.
- **Fix:** state one rule: every declared bound narrower than the item's
  wording is recorded as `restricted` at step 4, with what is lost.

### 8. The decision entry and `DOMAIN.md` paraphrase the card, and the step from "proofs" to the whole reproducing class is not stated (minor)

- **Where:** `docs/decisions.md`, 2026-11-26 entry. `DOMAIN.md` lines 7–9.
- **Rule:** repo conventions (decisions record who decided and why).
  §7.9 item 7.
- **Evidence:** the card in §10 reads "Use results and solve new riders":
  "The target is applying Book I's results and proving unseen problems.
  Euclid's specific proofs are practice material, not things to memorize."
  The entry says "not things to reproduce". `DOMAIN.md` italicises a
  paraphrase as if it were the card. The applied rule gives weight 0 to all
  of H4's reproducing class (definitions, statements, meanings of terms), not
  only to proofs. That follows from the card's first sentence, but neither
  text says so.
- **Fix:** quote the card verbatim in both places. Add one sentence to the
  "Applied" line: the target names only applying results and proving unseen
  problems, so every reproducing request in (a)–(d) has weight 0.

### 9. `items.csv` `ref` holds two kinds of value (minor)

- **Where:** `build.py` line 65 (`it.get("ref", it.get("class_reason",
  ""))`). `items.csv` row COP 1889-12 item 2.
- **Evidence:** for R rows `ref` is the matched statement. For the N row
  it holds the reason that the part is not reproducing. A reader of
  `items.csv` cannot tell which kind a value is.
- **Fix:** add a `class_reason` column, or leave `ref` empty on N rows.

## Checked and found sound

- **Build:** `python3 build.py` in a scratch copy reproduces `items.csv`
  and `sources.csv` byte for byte: 9 forms, 94 rows, 82 parts under a kept
  tag (58 R, 24 N), 12 out-of-run rows, 24 families. The total weight is
  23 (22 × 1 + 2 × ½), matching "Counts". `procedure/check.py` raises no
  Sample finding. Its failures are all step 2–4 (traces, split, anchors).
- **Search:** `python3 -I search/flag.py --test` prints 22 of 22. Rerun on
  all 3,437 local texts, `flag.py` reproduces `flags_raw.tsv` exactly (121
  lines, 22 documents). `no_ocr.txt` (53) equals the listed identifiers
  (223 + 3,267 = 3,490) minus the texts present (3,437). `hits.csv` records a
  decision for all 121 lines. The hand-read Woolwich and Sandhurst documents
  are in the corpus and are not flagged.
- **Editions, as stated in `DOMAIN.md`:** Simson, Todhunter and Layng
  print no corollary at I.13. Mackay prints two, and Hall and Stevens one
  (findings 1 and 2 cover what follows from that). For the I.6 corollary,
  Todhunter and Hall and Stevens give only "Hence", Mackay gives a "Cor."
  with no proof, and Layng has none. So COP 1889 item 2 is N under the
  amended (c) in every edition considered. The Ontario numbering claims
  ("(26, I.)", "12th Axiom", "Proposition XXXII.") fit Simson, Potts,
  Todhunter and Smith. Correction to review 1: the identifier it named for
  Simson's text (`elementsofeuclid00eucl`) is not in the local material, so
  I took Simson's I.13 and I.32 from the reprints that follow it (Potts and
  Todhunter) and from Smith's note that "the following Corollaries to Prop.
  32 were first given in Simson's Edition".
- **Note 50 amendments, apart from findings 1–3:** procedure only. The
  examples ("its corollaries", "Euclid's proof", "answer either 8 or 9",
  "after the manner of") are request forms, not Book I content. The H3
  argument (a version is the publisher's statement of the target; run length
  is sample size) is sound. So are the per-publisher edition (evidence about
  one publisher's candidates says nothing of another's), the every-edition
  rule (reproducing is the positive claim, using-or-new the default), (c)
  covering printed corollary proofs and excluding unprinted ones, and
  alternatives sharing one slot (S1's frequencies are the form's). The
  `docs/theory/README.md` row and the next-free number are correct.
- **Transcription of changed rows:** ONT 1873 (b) Q5 now matches Potts.
  The COP 1889 paper's parts match Layng's reprint (line 21815 ff.),
  including "Either … Or" on items 8 and 9.
- **Families changed in 9341fcc:** the re-entrant case of
  `quad_bisectors_angle` holds. The interior bisectors meet because
  A/2 + B/2 < 180°, and the angle at O is (C + D)/2. The other edits match
  their items. The new family `equiangular_is_equilateral` keeps the item's
  "after the manner of" condition in its requested result, as the item
  requires.
- **Rule 10:** the decision entry and note 50 carry no Book I theorems,
  constructions or proof strategies.
