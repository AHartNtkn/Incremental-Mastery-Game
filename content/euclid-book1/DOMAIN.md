# Book I domain: where the sample problems come from

2026-11-26. The first input of the Book I restart under procedure P (the
earlier build is blocked, see `README.md`). It applies
[note 39](../../docs/theory/39-sampling-the-domain.md) (S1–S5)
and [note 50](../../docs/theory/50-sampling-from-historical-papers.md)
(H1–H4) to the mastery target Anthony chose on 2026-11-24: *use Book I's
results and solve new riders; Euclid's own proofs are practice material,
not things to memorize* (`docs/vision/anthony-in-his-own-words.md` §10).
The stored domain is in `procedure/domain/`.

## Sources (S1, S2, H1–H3)

Book I has no current assessment, but nineteenth-century examining bodies
set papers on it, assembled to a published syllabus and administered to
candidates. Those papers are instruments built to sample the target, so S1
prefers them to practice material (textbook exercises, rider collections).

Three independent publishers set papers whose own tag is Book I alone:

| Source | Publisher | Tag on the paper | Forms kept |
|---|---|---|---|
| `CSC-FA` | Civil Service Commissioners (UK), Examination for First Appointments to the Cavalry and Infantry | Paper heading "Euclid (Book I.)" | May 1873, Aug 1873, Jan 1874 |
| `ONT-2C` | Ontario Council of Public Instruction, Second Class Provincial Certificates | Rubric: "candidates who take only Book I will confine themselves to the first 7 (or 8) questions" | 1873 (a), 1873 (b), 1874, 1875 |
| `COP-2C` | College of Preceptors (London), Second Class | Paper heading "Book I." | Pupils' Christmas 1888, Certificate Christmas 1889 |

All three survive only as reprints in textbooks and collections on
archive.org (links in `sources.csv`). All are public domain, so item text
is stored. Where two reprints of a form exist, the transcription was
checked against both.

**Every administration (H3, rewritten 2026-12-02).** Every form the
stored search finds is taken, whatever version of its publisher's syllabus
it was set under, and papers on several books, on part of Book I, or on
geometry generally are taken too, their items entering by the trace test
below (note 39 S3; note 50 H1–H3). The three sources above were the first
build's; the forms the rewritten rules add are listed, with the screen of
every question, in `procedure/domain/screen/forms.tsv`. Until each form's
in-D items have families, they stay out of `items.csv`.

**The two 1873 Ontario papers.** Both are headed "Second Class Provincial
Certificates, 1873". Paper (a) (Book I run 1–8) is printed in Smith 1879
and in the Potts editions `euclidselemewest00pott`, `euclidselementso00pott`
and `euclidselements00kirkgoog`. Paper (b) (run 1–7) is printed only in
the New York 1876 Potts (`euclidselementso0000unse`), which has no 1872
paper. Nothing found says whether (b) is a second 1873 sitting or a
misdated paper of another year. It falls in the same version either way
(its rubric names the same scope), so the question does not change D.

**Editions (H4, as amended after domain review 3).** The editions examined
are the editions of Book I among the documents of the stored search (H3),
each dated by the date the search gives. `procedure/domain/search/editions.py`
lists them and checks every reproducing part against each admissible
edition; `search/by_hand.tsv` records every verdict read by hand, with the
line numbers it rests on (rerun: `python3 -I editions.py <OCR folder>`).

- *Edition of the text:* a title naming Euclid that prints Book I in
  Euclid's order with proofs (I.1 and I.47 found, numbered 47). Keys,
  enunciation lists, rearranged texts, direct-proof texts, Books IV–XII
  only, and Epitomes that omit proofs are not editions. 123 qualify.
- *Admissible for a publisher:* dated no later than the paper, and
  consistent with that publisher's papers. `ONT-2C` cites "the 12th Axiom"
  as the parallels axiom, so editions numbering the axioms otherwise
  (Playfair's, Law's, Pryde's) are out: 34 admissible for 1873–1874, 35 for
  1875. `CSC-FA` asks to define a rhombus and uses the term, so editions
  that never use it (Law Part I, Elrington) are out: 39. `COP-2C` asks for
  I.13 "and its corollaries", so editions printing no corollary to I.13
  are out: 20.

Results:

- 1,064 part–edition pairs matched by the script, 288 meaning requests
  (H4 (b)), and 425 read by hand as matching. Rewording, OCR damage and
  renumbering account for every pair the script missed.
- `ONT-2C 1873 (b) 2d` asks for the proposition in which the 12th Axiom is
  first used. Green's *Gradations* (two copies) first cites it in an added
  lemma before I.27. Read by clause (d), that is a statement Green prints,
  so the part is reproducing in Green too.
- `ONT-2C 1875 5` (deduce I.32 Cor. 2) is printed with a proof in 34 of the
  35 admissible editions; Lowres (1852) prints the corollary without
  proof. The part is therefore using or new (family
  `exterior_angles_four_right`).
- `COP-2C 1888 3b` ("prove also its corollaries", read by clause (d) in
  each of the 20 editions): Mackay (ten copies) prints two corollaries
  with proofs and Playfair (four copies) one with its reason, so those
  readings are reproducing. Law (1860) and Elrington (1872) print three
  without proof; Lowres (1852) and Wallace (1855) two; Casey (1885) five.
  The part is using or new, with three readings that share its weight
  (⅓ each), and each corollary of a reading shares that reading's share:

  | Reading | Results (family) | Weight each |
  |---|---|---|
  | Law, Elrington | lines on one side (`angles_on_one_side_two_right`), two lines cutting (`intersecting_lines_four_right`), lines about a point (`angles_about_point_four_right`) | 1/9 |
  | Lowres, Wallace | lines on one side, lines about a point | 1/6 |
  | Casey | `supplemental_angles_two_right`, `no_common_segment`, `bisector_bisects_reentrant`, `bisectors_of_supplements_right`, `half_difference_of_supplements` | 1/15 |

  The earlier reading through Hall and Stevens (1888) is withdrawn: that
  edition is not among the documents of the stored search.
- `CSC-FA 1874-01 6` speaks of "a rectangle". The admissible editions
  define the term two ways (`search/rectangle.tsv`): 29 in Book II Def. 1
  as a right-angled parallelogram, three (1852, 1860, 1869) as the oblong
  of Book I, with all its angles right angles but not all its sides
  equal; one (1854) prints both, and in six no definition was found. The
  two readings give different hypotheses, so each is its own problem and
  they share the part's weight, ½ each: `rectangle_point_squares` (a
  parallelogram with one right angle; the others by I.29) and
  `rectangle_point_squares_oblong` (four right angles; the parallels by
  I.28; width and height unequal).
- Self-pairing. I.4, I.8 and I.26 are enunciated of two triangles. Of the
  39 editions above, 35 have OCR (`search/self_pairing.tsv`); none applies
  one of them to a single triangle paired with itself (Pappus's proof of
  I.5). The hits for superposition and for Pappus are about two triangles.
  So the productions refuse a triangle paired with itself (trace review 3
  O2).
- `COP-2C 1889 2` asks for a proof "after the manner of" I.6, which is not
  under clause (c) in any edition, so it stays using or new
  (`equiangular_is_equilateral`).

The `ref` column names the statement matched (for `COP-2C`, the clause).

**Left out, with the reason** (one row per form in
`procedure/domain/dropped.csv`, 99 rows, with the document, the tag as
printed and the rule):

- Papers on several books with no finer publisher tag, dropped under the
  first H1 (note 50 H1 as rewritten 2026-12-02 admits their items by the
  trace test instead; not yet applied, size under Counts): RMA Woolwich
  admission (Books I–IV, VI), RMC Sandhurst ("Euclid and Trigonometry"),
  London Matriculation (I–IV), Oxford and Cambridge Locals, Oxford
  Responsions (I–II), Cambridge Previous, Education Department training
  college papers (I–II and up), College of Preceptors First Class (I–IV),
  Ontario 1871, 1872 and 1876 and its First Class papers. The Cambridge
  Locals section letter covers Books I–II together, so it is not a Book I
  tag either.
- Papers on a part of Book I (H2): College of Preceptors Third Class
  ("Book I. Prop. 1–26").
- Practice material (S1): rider collections (Deakin's *Rider papers*),
  textbook exercises, and "test papers" written by textbook authors.

## The trace test (note 39 S3, note 134 C4)

An item of a paper set on more than Book I is in D exactly when Book I
alone solves it (Anthony, 12-02 18:24, "Any solvable with Book I alone";
design A6): it has a worked solution every step of which applies Book I's
definitions, postulates, axioms or propositions, or the definition of a
notion the item's statement uses. A notion a later book defines enters by
its definition (one production per definition), and any property of it the
solution needs is proved inside the solution from Book I. So these are in
when Book I solves the item:

- Book II: the rectangle contained by two straight lines (a rectangular
  parallelogram on them), the gnomon.
- Book III: a straight line or circle touching a circle, distance from the
  centre, segments and sectors, the angle of or in a segment, arcs (equal
  arcs, the middle of an arc), equal circles.
- Book IV: a figure inscribed in or described about another.
- Loci: the places of a point satisfying conditions, found and proved by
  Book I.

Words that name a Book I magnitude are read as that magnitude, since the
item is then solved by Book I:

- Equal arcs are arcs that coincide when their circles are applied; an arc
  greater than another contains an arc equal to it. A comparison of arcs is
  proved by applying the sectors on equal angles at the centres (equal
  circles, `def.III.1`, with the circle's definition and I.4's
  superposition). "An angle is measured by (half) its arc" says the angle
  equals (half) the angle at the centre on that arc.
- A length or angle stated in a unit, when it only names a given magnitude
  (a line of 2 inches, a given angle of 40°), is that given magnitude. An
  angle of a whole number of degrees that is a multiple of right angles or
  of their parts Book I constructs (90°, 180°, 60°, 45°, 30°) is that
  multiple. The item is out for numbers only when it asks to compute a
  number (a length, an area, a count of degrees).
- "The product of two lines" in an equality of areas is the rectangle they
  contain; a statement that an area is a number, or that needs
  incommensurable cases or limits, is out.
- A statement about rectangles or angles is in even when its usual proof
  uses similar triangles, because Book I proves that equiangular triangles
  ABC, DEF give equal cross rectangles (AB, EF equal to DE, BC): put E at B
  with D on BC and F on BA; the angle BDF equals the angle A, so A, C, D, F
  lie on one circle (the converse of the angles in a segment, by reductio),
  and the two secants from B give the rectangles BA, BF and BC, BD equal
  (each the square on the tangent, by I.47 and the gnomon). Only a
  statement that itself asserts a ratio, a proportion or similarity is out.

An item is out only when no such solution exists:

- Book V on: ratio and proportion of magnitudes in general, similar
  figures, duplicate ratio (Book I has no theory of proportion; a ratio of
  small whole numbers between like magnitudes reads as multiples and is
  in when Book I solves it).
- Other subjects: arithmetic, algebra, trigonometry, computing measures in
  numbers, solid geometry, mechanics, conics, limits.
- A request to define or state something, with nothing to solve.

An item whose statement passes but whose only solution written so far
cites a result outside Book I is undecided (`U`) until a Book-I-only
solution is written or shown not to exist. The screen of every question
is in `procedure/domain/screen/` (`screen.py` counts it and lists the
keys its sketches use that no full trace yet has).

## The search (H3)

Rerunnable from `procedure/domain/search/`:

1. archive.org, `mediatype:texts`, dated 1850–1915, by title: (a) `euclid`;
   (b) examination, exam or test papers in mathematics or geometry;
   (c) geometry, geometrical, deductions, riders, mathematical papers or
   examination questions (English). Exact queries and counts are in
   `search/queries.md`.
2. Each document's OCR text was run through `search/flag.py` (revision 4):
   a short line naming Euclid, geometry, or a list of books that includes
   Book I after an examination header, a "take only Book I" rubric, or a
   paper heading in a collection of papers. Under H1 as rewritten no
   heading decides scope, so the rule looks for any paper that may hold a
   Book I item.
3. Every flagged document is decided as a whole (`search/documents.tsv`,
   and `search/hits.csv` for the lines of the earlier revisions), and every
   paper of a document that prints examination papers with geometry is
   screened (`procedure/domain/screen/`), except a reprint of a form
   already taken.

3,490 documents were listed; 53 have no usable OCR text
(`search/no_ocr.txt`; an empty file or an archive error page counts as
none) and 3,437 were searched. `search/fetch.py` reruns the listing and the
fetch. The rule flags 3,760 lines in 352 documents
(`search/flags_raw.tsv`); `search/queries.md` gives the queries, the counts
and how the documents were decided.

## Classes and weights (note 50 H4, §7.9 item 7)

Anthony's target sets the weight of *reproducing* to zero and keeps *using*
and *new* problems at the frequencies the forms give (decision of
2026-11-26 in `docs/decisions.md`). Each item part is classed by matching
its requested result against its publisher's edition or admissible
editions, as set out under "Editions" above. The class and, for
reproducing parts, the statement matched are in `items.csv` (`class`,
`ref`); where a part's class needed an argument beyond a match, it is in
`class_reason`. Reproducing parts stay in `items.csv` with weight 0 and
`in_scope = no`. Every other part has weight 1, or ½ for each of two
alternatives, and a family; a part read differently in different editions
has one row per reading and requested result (`reading` column), sharing
the part's weight.

The source's format is not the problem (S5). Every item here is a written
answer, so there are no options to drop. Two items on one form were set as
alternatives ("either 8 or 9"). Both are kept (`choice` column) and share
the one slot's weight, ½ each (H4, as amended).

## What is stored (S4)

- `procedure/domain/forms.json`: every kept form, item by item, with class,
  matched statement or family, and the item text.
- `procedure/domain/build.py`: writes `sources.csv` and `items.csv` from
  it.
- `procedure/domain/families.json`: one family per in-support part, in
  our own words. Each family has its givens, requested result, parameters
  with declared ranges, constraints, and its checker (`proof`,
  `construction` or `value_with_proof`, defined in `productions.py` at P
  step 2). Parameters range over declared
  boxes, each narrower than the wording, and step 4 records every one of
  them as `restricted`: angles stop 1° short of a degenerate figure; ratios
  of lengths are bounded by the length boxes (sides in [0.1, 0.5] give
  ratios from 1/5 to 5); points the item calls "any" or "given" are placed
  in the figure's own frame, with a range reaching one figure-width beyond
  every side and including its sides and vertices, unless the item's own
  words exclude a place (`rectangle_point_squares`: P is joined to the four
  corners, and a straight line joins two different points, so P is not a
  corner). Position and scale are free, and the canvas fixes them at
  translation. Given figures the statement does not relate (families.json
  "figure" "apart", e.g. `sss_equal_in_every_respect`'s two triangles) are
  laid apart by the canvas, every reading of one against the other at
  least the margin at the figure's scale, and no reading between them is
  the item's (note 83 R4). The item's figure is itself read, at the margin of note 64 (J2–J5),
  by the readings of note 65 K1: a configuration where two of its points
  are within the margin of one place, a point is within the margin of a
  drawn segment the statement does not put it on, or two drawn segments
  through a point are within the margin of one straight line, is left out
  (`productions.box_check`, `item_readings`), unless a family's snap puts
  the figure on that relation and states it. The item's figure is the
  given points and lines with the construction the statement fixes, never
  what a method draws. No other reading cuts the box: a figure's inside
  is read only through its points ([note 73](../../docs/theory/73-readings-through-known-lines.md) P1).
  Every bound a family states on its figure or its parameters (a ratio of
  lengths, two angles the statement makes unequal, a convex or simple
  figure, the angles round a point) is declared in `families.json`
  "bounds" and applied by the box (`productions.stated_bounds`,
  `param_bounds`); the prose constraint states its reason. The sweeps and
  stop grids are built from the same declarations (`tools/sweep.py`, the
  pipeline's sweep stage).
- A construction the item's hypothesis states as made ("if AD be joined",
  "perpendiculars be let fall", "the middle points are joined") is part of
  the given figure: its lines are given segments, and what the hypothesis
  says of them is a given fact. A construction the item tells the learner
  to make ("cut off AD ... and join BD", "draw a straight line"), and every
  line the proof needs besides, is a step on the trace.
- A result the item grants by name ("having proved this proposition",
  "assuming Proposition XXXII") is in the family's palette and recorded as
  `granted`; a statement it does not name, such as a corollary of the
  granted proposition, is masked when it contains the requested result
  ([note 55](../../docs/theory/55-granted-results-and-obligations.md)).
- `procedure/domain/dropped.csv`: every form seen and left out, with the
  rule.

## Counts

9 forms, 92 rows under a kept tag: 56 reproducing parts (weight 0) and 36
rows in the support of D. Those are 24 parts at weight 1 or ½ (two
alternatives), the 2 reading rows of `CSC-FA 1874-01 6` (½ each), and the
10 result rows of the three readings of `COP-2C 1888 3b`, which together
carry that part's weight 1. Total weight 25, in 34 families. 12 further rows are the Ontario questions outside the
Book I run, not transcribed; note 39 S3 (rewritten 2026-12-02) admits each
whose worked solution uses only Book I, and that test is not yet applied.
Applying it to the 98 forms dropped under the first H1 means transcribing
about 1,000 to 1,150 questions from the scans (the kept forms average about
11.5 rows each), roughly ten times the present bank, then tracing each one
to see whether it uses only Book I.

## Reviews

- Domain review 1, 2026-11-26: not accepted
  (2 blocking, 6 should fix, 10 minor). Addressed: note 50 H3 and H4
  amended (versions, editions per publisher, corollary proofs, pointer-only
  requests, alternatives); findings 4–18 applied as described above.
- Domain review 2, 2026-11-26: not accepted
  (1 blocking, 4 should fix, 4 minor). Addressed: H4 (d) corrected to read
  a pointer in each admissible edition, and admissible editions defined;
  H3's wording narrowed to tags covering the declared scope; COP 1888 3b
  reclassed; flag rule revision 3 with held-out recall cases; the Simson
  paragraph replaced; `dropped.csv` completed; every bound recorded as
  restricted; the decision entry explains the scope of weight 0;
  `class_reason` split from `ref`.
