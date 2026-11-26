# Book I domain: where the sample problems come from

2026-11-26. The first input of the Book I restart under procedure P (the
earlier build is blocked, see `README.md`). It applies
[note 39](../../docs/theory/39-sampling-the-domain-resolution.md) (S1–S5)
and [note 50](../../docs/theory/50-sampling-from-historical-papers-resolution.md)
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

**Current specification (H3, as amended).** Each publisher's forms above are
the last version of its specification with a Book I tag that the search
found. A version changes only when the set of tags or the scope a tag names
changes. Ontario dropped the Book I rubric in 1876 (the 1876 paper says only
which questions Books I and II candidates omit), so 1873–1875 is its last
Book I version. Within it the Book I run is the first eight questions on
1873 (a) and the first seven on the other three papers. The scope the
rubric names ("only Book I") is the same on all four, so the run length is
the size of each form's sample, not a new version, and all four are kept.

**The two 1873 Ontario papers.** Both are headed "Second Class Provincial
Certificates, 1873". Paper (a) (Book I run 1–8) is printed in Smith 1879
and in the Potts editions `euclidselemewest00pott`, `euclidselementso00pott`
and `euclidselements00kirkgoog`. Paper (b) (run 1–7) is printed only in
the New York 1876 Potts (`euclidselementso0000unse`), which has no 1872
paper. Nothing found says whether (b) is a second 1873 sitting or a
misdated paper of another year. It falls in the same version either way
(its rubric names the same scope), so the question does not change D.

**Editions (H4, as amended).** Each publisher's text is fixed by its own
evidence:

- `ONT-2C`: the papers cite "(26, I.)", "Proposition XXXII." and "the 12th
  Axiom", the numbering of Simson's text, which the period's school
  editions of that text (Simson, Potts, Todhunter, and Smith's Toronto
  edition) share. The one part whose class could depend on the edition,
  the proof of I.32 Cor. 2, is printed in all four, so it is reproducing.
- `CSC-FA`: the papers cite nothing; their enunciations are Simson's words.
  Every R part on them is an enunciation or definition, which reads the
  same in every edition of Simson's text.
- `COP-2C`: the 1888 paper asks for I.13 "and its corollaries", so the
  College's admissible editions are those, published by the administration,
  that print corollaries to I.13. Simson's, Todhunter's and Layng's do not,
  so they are not admissible. Two that do were examined: Mackay (1887;
  `b1t3elementsofeuclid00mack`) prints two corollaries with their proofs,
  and Hall and Stevens (first edition 1888, preface dated July 1888;
  read in the 1892 reprint `elementseuclidv01simsgoog`) prints one,
  "angles which are complementary or supplementary to the same angle are
  equal to one another", with no proof. Read by clause (d) in each, the
  1888 part is reproducing in Mackay and not in Hall and Stevens, so it is
  using or new, read as Hall and Stevens's corollary (family
  `supplements_of_same_angle_equal`). The 1889 request to prove the I.6
  corollary "after the manner of Euclid's sixth proposition" asks for a
  proof neither admissible edition prints (Mackay states the corollary
  alone; Hall and Stevens gives "Hence"), so it is using or new under
  clause (c) (family `equiangular_is_equilateral`). Every other R part on
  these papers is an enunciation of a proposition, a definition, or the
  meaning of a term; enunciations and their numbering are common to every
  edition, and meanings need no edition (H4 (b)). The COP `ref` values
  name the clause, not an edition's numbering.

**Left out, with the reason** (one row per form in
`procedure/domain/dropped.csv`, 99 rows, with the document, the tag as
printed and the rule):

- Papers on several books with no finer publisher tag (H1): RMA Woolwich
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

## The search (H3)

Rerunnable from `procedure/domain/search/`:

1. archive.org, `mediatype:texts`, dated 1850–1915, by title: (a) `euclid`;
   (b) examination, exam or test papers in mathematics or geometry;
   (c) geometry, geometrical, deductions, riders, mathematical papers or
   examination questions (English). Exact queries and counts are in
   `search/queries.md`.
2. Each document's OCR text was run through `search/flag.py`, which flags a
   Book-I-only syllabus line after an examination header, or a "take only
   Book I" rubric.
3. Each flagged hit was inspected and recorded in `search/hits.csv` as a
   form or as rejected, with the reason.

3,490 documents were listed; 53 have no usable OCR text
(`search/no_ocr.txt`; an empty file or an archive error page counts as
none) and 3,437 were searched. `search/fetch.py` reruns the listing and the
fetch.

The flag rule has had three versions. The first flagged 121 lines in 22
documents. Revision 3 (after domain review 2) is written over the parts of
a heading rather than a list of known headings: a short line that refers
to Book I ("Book I", "Bk. I", "Book 1", "Euclid I", "First Book") and to no
other book, after an examination header, or a line that says "only" of
Book I. Its recall check (`python3 -I search/flag.py --test`) has 29 known
headings and rubrics, 6 of them held out (written by the reviewer, not
used to write the rule), all classed right. On the 3,437 documents it flags
249 lines in 59 documents (`search/flags_raw.tsv`), including all 121
earlier lines. Every line is decided in `search/hits.csv`: all are reprints
of the nine kept forms, the College of Preceptors Third Class paper (H2),
the Ontario July 1876 paper (its rubric names Book II), Deakin's practice
papers (S1), or lines that are not paper headings at all. No new form.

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
alternatives, and a family.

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
  every side and including its sides and vertices. Position and scale are free, and the canvas fixes them at
  translation.
- `procedure/domain/dropped.csv`: every form seen and left out, with the
  rule.

## Counts

9 forms, 82 item parts under a kept tag: 57 reproducing (weight 0) and 25
using or new, in 25 families (23 at weight 1, 2 alternatives at ½). 12
further rows are the Ontario questions outside the Book I run
(`tag_kept = no`).

## Reviews

- [Domain review 1](reviews/domain-review-1.md), 2026-11-26: not accepted
  (2 blocking, 6 should fix, 10 minor). Addressed: note 50 H3 and H4
  amended (versions, editions per publisher, corollary proofs, pointer-only
  requests, alternatives); findings 4–18 applied as described above.
- [Domain review 2](reviews/domain-review-2.md), 2026-11-26: not accepted
  (1 blocking, 4 should fix, 4 minor). Addressed: H4 (d) corrected to read
  a pointer in each admissible edition, and admissible editions defined;
  H3's wording narrowed to tags covering the declared scope; COP 1888 3b
  reclassed; flag rule revision 3 with held-out recall cases; the Simson
  paragraph replaced; `dropped.csv` completed; every bound recorded as
  restricted; the decision entry explains the scope of weight 0;
  `class_reason` split from `ref`.
