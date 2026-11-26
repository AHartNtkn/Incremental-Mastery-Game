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
| `ONT-2C` | Ontario Council of Public Instruction, Second Class Provincial Certificates | Rubric: "candidates who take only Book I will confine themselves to the first 7 (or 8) questions" | 1873 (two different papers, reprinted under the same year by Smith and by Potts), 1874, 1875 |
| `COP-2C` | College of Preceptors (London), Second Class | Paper heading "Book I." | Pupils' Christmas 1888, Certificate Christmas 1889 |

All three survive only as reprints in textbooks and collections on
archive.org (links in `sources.csv`). All are public domain, so item text
is stored. Where two reprints of a form exist, the transcription was
checked against both.

**Current specification (H3).** Each publisher's forms above are the last
version of its specification with a Book I tag that the search found.
Ontario dropped the Book I rubric in 1876 (the 1876 paper says only which
questions Book II candidates omit), so 1873–1875 is its last Book I
version.

**Left out, with the reason:**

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

3,490 documents were searched (57 have no OCR text). The 121 flagged lines
fall in 22 documents and are all reprints of the nine forms above, or the
Third Class paper left out under H2.

## Classes and weights (note 50 H4, §7.9 item 7)

Anthony's target sets the weight of *reproducing* to zero and keeps *using*
and *new* problems at the frequencies the forms give. Each item part is
classed by matching its requested result against Simson's text, the
edition whose numbering the papers' own references follow ("(26, I.)",
"Proposition XXXII.", "the 12th Axiom", "(5, II.)"). The class and, for
reproducing parts, the statement matched are in `items.csv` (`class`,
`ref`). Reproducing parts stay in `items.csv` with weight 0 and
`in_scope = no`. Every other part has weight 1 and a family.

The source's format is not the problem (S5). Every item here is a written
answer, so there are no options to drop. Two items on one form were set as
alternatives ("either 8 or 9"). Each is an operational item and both are
kept (`choice` column).

## What is stored (S4)

- `procedure/domain/forms.json`: every kept form, item by item, with class,
  matched statement or family, and the item text.
- `procedure/domain/build.py`: writes `sources.csv` and `items.csv` from
  it.
- `procedure/domain/families.json`: one family per in-support part, in
  our own words. Each family has its givens, requested result, parameters
  with declared ranges, constraints, and its checker (`proof`,
  `construction` or `value_with_proof`, defined in `productions.py` at P
  step 2). Parameters cover the whole shape space the item's wording
  allows. Position and scale are free, and the canvas fixes them at
  translation.

## Counts

9 forms, 82 item parts: 59 reproducing (weight 0) and 23 using or new
(weight 1), in 23 families.
