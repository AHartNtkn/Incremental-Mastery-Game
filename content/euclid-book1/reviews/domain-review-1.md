# Independent review 1: P step 1 (Sample the domain), Euclid Book I

2026-11-26. Reviewer independent of the builder. Checked against CLAUDE.md,
note 39 (S1–S5), note 50 (H1–H4), note 15 §7.2 and §7.9 item 7, note 21
lines 55–70, `docs/vision/anthony-in-his-own-words.md` §10 and
`procedure/README.md`. I compared the text of every item part in `forms.json`
(all 82, not only 15) with the archive.org OCR of the cited reprints:
`recentmilitaryn00arnegoog` (Arnett 1874), `elementsofgeomet00smituoft`
(Smith 1879), `euclidselementso0000unse` (Potts, New York 1876),
`layngeuclid00euclrich` (Layng 1891). I checked the R refs against Simson's text
(`elementsofeuclid00eucl`, Simson's edition, 1806). I reran
`build.py` in a scratch copy: it reproduces `sources.csv` and `items.csv`
byte for byte (9 forms, 82 parts, 59 R and 23 N, 23 families).

Note for later reviewers: `elementseuclidv01simsgoog`, the identifier
suggested for Simson, is Hall and Stevens' *Text-book of Euclid's Elements*
(1892), not Simson.

## Verdict

**Not yet accepted.** Transcription is good: one wording error, on a
weight-0 part. The choice of sources and their independence are sound
(S1, S2). The H1 and H2 exclusions are applied correctly. The build is
reproducible from `forms.json`. Two findings block acceptance. First, the
H3 choice of the "last specification" for Ontario contradicts note 50 as
it is written: the in-scope rubric changes from eight questions to seven
between the kept forms, and nothing records why that is not a new version.
Second, the edition used for H4 classing is declared once, from Ontario
evidence alone, but a College of Preceptors item refers to corollaries of
Simson's I.13. Simson's I.13 has none, so that publisher's papers follow
a different edition, and one R class rests on nothing in the declared
text. Several should-fix findings concern the stored record (out-of-run
items, dropped forms, search inputs) and two families whose ranges do not
match the item's wording.

Note 50 was needed: note 39 does not settle tags on a whole paper or on a
run of questions, papers on part of the scope, discontinued
specifications, or classing for §7.9 item 7. Its rules are sound in
substance, but H3 and H4 contain the ambiguities listed in findings 1, 2
and 3. Under CLAUDE.md rule 2, these should be settled in note 50 itself,
not decided one item at a time in the build.

## Findings

### 1. Ontario "last version" ignores a change in the in-scope rubric (blocking)

- **Where:** `DOMAIN.md` lines 32–36. `forms.json` lines 44–59 (ONT-2C
  1873 (a)). `sources.csv` row 4.
- **Rule:** note 50 H3: "a change in the syllabus line, or in a rubric that
  defines the in-scope run, starts a new version".
- **Evidence:** Smith 1879's 1873 (a) rubric: "Candidates who take only Book
  I, will confine themselves to the first **eight** questions". 1873 (b),
  1874 and 1875: "the first **seven** questions". The rubric that defines
  the in-scope run changed, so under H3 as written, 1873 (a) belongs to an
  earlier version and must be left out. It holds 8 parts, 3 of them N
  (`kite_right_angles`, `trapezium_midline_halves`,
  `midpoints_line_parallel`). The order of (a) and (b) within 1873 is
  also unknown. Read literally, any change of wording would make every
  Ontario paper its own version: the Books I–II clause changes every year,
  and 1875 reads "Those students" for "Candidates". That reading is
  clearly not intended. H3 does not define which changes count.
- **Fix:** settle it in note 50 by research (CLAUDE.md rule 2). A
  defensible rule: a version changes only when the set of tags, or the
  scope a tag names, changes. The length of the run does not count. Then
  record the application in `DOMAIN.md`. Otherwise, apply H3 as written
  and drop 1873 (a) with the reason recorded. Either way, `DOMAIN.md` must
  say why the kept Ontario forms share one version.

### 2. One edition declared for all publishers. COP evidence contradicts Simson (blocking)

- **Where:** `DOMAIN.md` lines 75–78. `forms.json` line 120 (COP 1888-12
  Pupils', item 3b, `"ref": "corollaries of the text"`).
- **Rule:** note 50 H4: "The text is the edition the publisher's syllabus
  names. Where the syllabus names none, it is the edition whose numbering
  the papers' own references follow ... declared ... with that evidence."
- **Evidence:** every reference `DOMAIN.md` cites for Simson ("(26, I.)",
  "Proposition XXXII.", "the 12th Axiom", "(5, II.)") comes from the
  Ontario papers. The CSC papers cite nothing. Their wording is Simson's
  verbatim, which is consistent with Simson. The COP 1888 paper asks for
  I.13 "and its corollaries". Simson's I.13 has no corollary: in Simson
  the corollaries are at I.15. School editions of the period (Hall and
  Stevens, for example) attach a corollary to I.13. So COP's papers do not
  follow Simson. The R class of 1888 item 3b has no statement in the
  declared text, so under H4 it is not shown to be reproducing.
- **Fix:** determine the edition per publisher, as H4's own wording
  requires, and declare each with its evidence. Note 50 must also say what
  happens when publishers follow different editions, because it speaks of
  "the edition" in the singular. Then reclass COP 1888 3b against that
  edition. If no edition can be fixed for COP, record that and settle the
  class by the amended rule. A part that ends up N needs a family.

### 3. Proving a corollary: H4 does not say which clause applies (should fix)

- **Where:** `forms.json` line 140 (COP 1889 item 2, "After the manner of
  Euclid's sixth proposition, prove that an equiangular triangle is also
  equilateral", ref `I.6 Cor.`). Line 106 (ONT 1875 item 5, "deduce the
  corollary", ref `I.32 Cor. 2`).
- **Rule:** note 50 H4 (a) lists "enunciation or corollary" as statements.
  (c) covers "the proof or construction of one of the text's
  **enunciations**".
- **Evidence:** both parts ask for a proof, not a statement. For I.32
  Cor. 2, Simson prints a proof, so reproducing it is reproducing the text.
  For I.6 Cor., Simson gives only "Hence", and the item asks for a new
  proof modelled on I.6. That proof is not in the text. Read literally, H4
  classes the second N, and possibly both. The build classes both R and
  gives no reasoning.
- **Fix:** amend H4 to say whether (c) covers corollaries, and whether it
  covers proofs the text does not print. Then apply the amended rule and
  record the reasoning per part.

### 4. Kept forms' out-of-run items are not stored; `tag_kept` is vacuous (should fix)

- **Where:** `build.py` line 55 (`"tag_kept": "yes"` hard-coded).
  `items.csv`.
- **Rule:** note 39 S4 ("one row per item (... in scope or not ...)").
  Note 50 ("`items.csv` gains two columns: `tag_kept` (the S3 filter of
  H1)").
- **Evidence:** the four Ontario forms hold 10, 10, 11 and 10 questions.
  The rows outside the Book I run (for example 1873 (a) Q9–10, 1874
  Q8–11) are absent, so the H1 filter cannot be seen in the data, and
  `tag_kept` is "yes" on every row.
- **Fix:** add the out-of-run questions of each kept form as rows with
  `tag_kept = no` and `in_scope = no`, with their tag (for example "Books
  I and II run"). Text can be stored or a reference given.

### 5. Dropped forms are recorded only as categories (should fix)

- **Where:** `DOMAIN.md` lines 38–51.
- **Rule:** note 50 H1: a form dropped whole is dropped and "the build
  records it as dropped with that reason". H3: the search must be
  rerunnable.
- **Evidence:** the dropped forms are listed by exam name only, with no
  document id, administration or tag. Some of them, for example Ontario
  1871, 1872 and 1876 Second Class and its First Class papers, are in the
  same reprints as the kept forms, so they could be listed exactly.
  `hits.csv` records only what `flag.py` flagged, so the H1 drops are
  stored nowhere.
- **Fix:** add a `dropped.csv` (document, form, tag as printed, rule H1 or
  H2 or S1, reason) for every form the build saw and left out. That
  includes the hand-read Woolwich and Sandhurst papers and the papers in
  the kept reprints.

### 6. The search is not fully rerunnable, and the flag rule's recall is unchecked (should fix)

- **Where:** `search/queries.md` lines 12–19. `search/flag.py` lines
  22–26.
- **Rule:** note 50 H3 (store the archive, exact queries, counts, the flag
  rule). Note 39 S2 ("take every form available").
- **Evidence:**
  - Not stored: the fetch procedure, including the fallback for the 646
    documents with an empty default `_djvu.txt` path; the list of the 57
    documents without OCR; the raw `flag.py` output. `hits.csv` is the
    inspected subset, and it happens to equal the full output: 121 lines.
  - The `BOOK1` pattern rejects common heading forms. I tested
    `"Euclid. Book I. (Two hours.)"`, `"Euclid, Book I. 1½ hours"`,
    `"Geometry.—Euclid, Book I."`, `"EUCLID I."`, `"First Book of
    Euclid."`, `"Euclid. Book I., with easy deductions."` and `"Book I.
    Props. 1 to 32."`: all fail. `"Book I. Prop. 1-26."` passes, so a
    range written with "to" and one written with "-" are treated
    differently. `RUBRIC` misses "who take Book I. only".
  - No test of the rule against known positives or negatives is
    recorded.
- **Fix:** store the fetch script, the no-OCR id list and the raw flag
  output. Widen `BOOK1` and `RUBRIC` to the variants above, or record why
  they are excluded. Rerun, inspect every new flag, and record a recall
  check: the rule run on the hand-read documents.

### 7. `quad_bisectors_angle` drops the re-entrant quadrilaterals the item allows (should fix)

- **Where:** `families.json` line 187 and following (`"constraints":
  ["convex_quadrilateral(A,B,C,D)", ...]`). Item CSC 1874-01 Q4
  (`forms.json` line 39).
- **Rule:** note 39 S4 (declared ranges and constraints of the item).
  `DOMAIN.md` line 98 ("Parameters cover the whole shape space the item's
  wording allows").
- **Evidence:** the item says "a quadrilateral", which Simson's Def. 22
  defines as any figure contained by four straight lines. In a re-entrant
  quadrilateral the two bisectors still meet, because angle A + angle B is
  less than 360°, and the result holds. Requiring convexity drops those
  cases. The second constraint, "angle(A)+angle(B) < 360", always holds
  and excludes nothing.
- **Fix:** replace `convex_quadrilateral` with `simple_quadrilateral`, as
  `quad_sides_exceed_diagonals` already does, and drop the vacuous
  constraint.

### 8. "Any point" families have no frame for the point's range (should fix)

- **Where:** `families.json`: `rectangle_point_squares` (line 255 and
  following: `Px`, `Py` in [0,1] with only `width`, `height` and
  `turn_deg` for the rectangle) and `bisect_parallelogram_from_point`
  (line 490 and following: `Ex`, `Ey` in [0,1] with the parallelogram
  unplaced).
- **Rule:** note 39 S4 (declared ranges). The item says "any point P" and
  "a given point E".
- **Evidence:** the figure has no position parameter, and `DOMAIN.md`
  line 99 says position is set later, at translation. The point's range
  therefore has no stated relation to the figure. Nobody can tell whether
  points outside the figure, on it, or at a vertex are in the support.
  The item includes all of them.
- **Fix:** give the point relative to the figure, for example in the
  figure's own frame with a range that extends beyond it on every side.
  State explicitly whether points on the figure and the vertices are
  included.

### 9. `parallels_equal_inclinations` admits a degenerate case (minor)

- **Where:** `families.json` line 723 and following.
- **Rule:** note 39 S4 (constraints a generator must respect).
- **Evidence:** when C lies on line AP, CQ falls on AP and the two lines
  coincide. They are then not two parallel lines, and nothing excludes
  this case.
- **Fix:** add the constraint "C not on line AP".

### 10. Claim that the parameters cover the whole shape space (minor)

- **Where:** `DOMAIN.md` lines 97–99. All families with bounded ratio or
  angle boxes, for example `trapezium_midline_halves` (shift/height ≤ 5),
  `isosceles_perpendiculars_sum` (base angle in [1, 89]) and
  `rhombus_opposite_angles` (angle in [1, 179]).
- **Rule:** note 39 S4. The claim is the build's own.
- **Evidence:** these are finite boxes. They are reasonable, but they do
  not cover every shape the wording allows.
- **Fix:** reword the claim to "declared boxes, chosen as ...", with the
  reason for each bound, or make the bounds explicit as canvas-driven
  restrictions so that step 4's `restricted` and `lost` records can carry
  them.

### 11. `square_secant_exceeds_diagonal` fixes one of the two sides the item allows (minor)

- **Where:** `families.json` line 148 and following. Item CSC 1873-08 Q6.
- **Evidence:** the item reads "cutting **one of** the opposite sides,
  and meeting the other produced". The family always cuts BC and never
  CD. It has no `mirror` parameter, unlike `sss_equal_in_every_respect`.
  The two cases are mirror images, so this is a presentation gap, not a
  missing problem.
- **Fix:** add a `mirror` or side parameter, or record that the two
  cases are one case up to relabelling.

### 12. `perpendicular_shortest` givens do not match its requested result (minor)

- **Where:** `families.json` line 863 and following.
- **Evidence:** the givens list A, which is never used, and leave out R,
  which the requested result names.
- **Fix:** givens `B, C, P, Q, R`. Add R's position, the `QR` parameter,
  to the description.

### 13. Transcription error: ONT 1873 (b) Q5 (minor)

- **Where:** `forms.json` line 73.
- **Evidence:** Potts 1876 reads: "If two triangles have two angles of the
  one equal to angles of the other, each to each, and one side equal to
  one side, namely, either the side adjacent to the equal angles, &c. (26,
  I.)". `forms.json` inserts "two" and leaves out ", namely, either the
  side adjacent to the equal angles,". This is the only wording error I
  found in 82 parts. Item numbering, part splits, form assignment and the
  Book I runs (1–8, 1–7, 1–7, 1–7) are correct on all nine forms. On
  COP 1889 item 5, which the OCR misreads as "6", the builder's number is
  right. The part has weight 0, so D is unaffected.
- **Fix:** correct the text. The `_about` line also says OCR errors were
  corrected "against a second scan where one exists". For 1873 (b),
  `hits.csv` lists only one scan, so say that it was checked against one
  scan.

### 14. Ontario 1873 (a) and (b): provenance not recorded (minor)

- **Where:** `DOMAIN.md` line 24. `hits.csv`.
- **Evidence:** both papers are headed "Second Class Provincial
  Certificates, 1873". (a) is in Smith and in the other Potts editions
  (`euclidselemewest00pott`, `euclidselementso00pott`,
  `euclidselements00kirkgoog`). Only the New York 1876 Potts prints (b),
  and that volume also has no 1872 paper. "Reprinted ... by Smith and by
  Potts" therefore misstates which reprints carry which paper, and it
  is not shown whether (b) is a second 1873 sitting or a misdated paper.
  This matters for finding 1.
- **Fix:** state which reprints carry each paper and what evidence there
  is about the sitting. If the evidence cannot decide it, say so.

### 15. Alternatives counted as two items with no rule behind it (minor)

- **Where:** `forms.json` lines 151–152 (`"choice": "either 8 or 9"`).
  `DOMAIN.md` lines 84–86.
- **Rule:** CLAUDE.md rules 1 and 2. Note 50 H4 ("each item keeps weight
  1") does not address alternatives.
- **Evidence:** each candidate answered one of the two, so weight 1 each
  doubles that slot compared with the paper's operational load. Weight ½
  each would not. Nothing settles which is right. The build asserted a
  choice.
- **Fix:** settle it in note 50 (one line with its reason), then apply.

### 16. R refs that are vague or miss the text's own statement (minor)

- **Where:** `forms.json` line 117 (COP 1888 Q1, `"Defs. (surface, ...)"`,
  without numbers). Line 90 (ONT 1874 Q5a, "meaning of terms
  (parallelogram)"). Simson states it in the N.B. to I.34: "A
  parallelogram is a four sided figure, of which the opposite sides are
  parallel", so this is H4 (a), not (b). Line 66 includes Def. 8, which is
  harmless.
- **Rule:** note 50 H4 (the class is recorded with the statement it
  matches).
- **Fix:** give the definition numbers (5, 7, 8, 14, I.34 N.B., 29), and
  cite the I.34 N.B. for the parallelogram.

### 17. Weights are a design input but are not recorded as a decision (minor)

- **Where:** `DOMAIN.md` lines 74–81.
- **Rule:** note 15 §7.9 item 7 ("How much D weighs using, reproducing and
  new problems is a design input"). Note 39 ("declared and stored under
  S4"). CLAUDE.md conventions (decisions go in `docs/decisions.md`).
- **Evidence:** reproducing = 0 and using/new = 1 is read off Anthony's
  2026-11-24 decision card. The option text on that card was written by
  Claude. The weights are declared in `DOMAIN.md`, but `docs/decisions.md`
  has no entry for them. The entry can be written without any Book I
  content ("Book I target: reproducing weight 0; using and new at form
  frequencies").
- **Fix:** add that entry, citing the card.

### 18. Theory index bookkeeping (minor)

- **Where:** `docs/theory/README.md` line 25 ("Next free number:
  **50**").
- **Fix:** change it to 51.

## Checked and found sound

- **S1:** examination papers set to a published syllabus, preferred over
  rider collections and textbook "test papers". Right.
- **S2:** CSC (UK), Ontario Council of Public Instruction and College of
  Preceptors are independent publishers.
- **H1:** finest-grain tags read correctly. CSC paper heading "Euclid
  (Book I.)". Ontario rubric runs 1–8, 1–7, 1–7 and 1–7, quoted
  correctly. COP "Second Class. Book I." Multi-book papers are dropped
  whole.
- **H2:** COP Third Class ("Book I. Prop. 1–26") is a strict subset and
  correctly left out.
- **Classing:** every other R ref matches Simson: I.4, I.6, I.8, I.9,
  I.12, I.13 as the converse of I.14, I.14, I.16, I.19, I.20, I.21, I.22,
  I.26, I.27, I.28, I.29 as the converse of I.27, I.32, I.34, I.35, I.36,
  I.40, I.42, I.43, I.44, I.46, I.47, I.48, Axiom 12 first used in I.29,
  and Defs. 10, 30–35. No N part is a Simson proposition or corollary.
  I.8's enunciation gives only the angle, so "equal in every respect" is
  correctly N. Simson has no corollary on the shortest perpendicular, so
  that part is correctly N.
- **Families** not listed above match their items: givens, requested
  result and admissible cases, including the outward square in
  `square_on_hypotenuse_angles`, which the result requires, and the
  scalene constraint in `isosceles_equal_to_triangle`. S5 holds: no
  answer formats are stored. The checker names exist in `productions.py`
  `CHECKERS`. They all map to one goal check, so the per-family ✓ is the
  family's `requested` statement.
- **Search:** the counts in `queries.md` and `DOMAIN.md` agree (223 + 3267
  = 3,490; 121 flagged lines in 22 documents), and `hits.csv` records a
  decision for every flag.
