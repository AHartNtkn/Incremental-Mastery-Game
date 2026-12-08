# Book I domain: the sample stage's record

The sample stage's document (`procedure/tasks.md` row 1): where Book I's
sampled problems come from, how the sources were searched, screened and
classed, and what is stored in this folder. The skill side never opens this
folder except `statements.json` (`procedure/tasks.md` §4); what it reads of
the domain is described in [`DOMAIN.md`](../../DOMAIN.md), which also holds
the trace test and the readings this stage applies.

2026-11-26. The first input of the Book I restart under procedure P. It
applies [note 39](../../../../docs/theory/39-sampling-the-domain.md) (S1–S5)
and [note 50](../../../../docs/theory/50-sampling-from-historical-papers.md)
(H1–H4) to the mastery target in [`DOMAIN.md`](../../DOMAIN.md).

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
of `DOMAIN.md` (note 39 S3; note 50 H1–H3). The three sources above were the first
build's; the forms the rewritten rules add are listed, with the screen of
every question, in `screen/forms.tsv`. Until each form's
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
each dated by the date the search gives. `search/editions.py`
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
The readings these matches settle are stated without their sources in
[`DOMAIN.md`](../../DOMAIN.md) "Readings".

**Left out, with the reason** (one row per form in
`dropped.csv`, 99 rows, with the document, the tag as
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

## The search (H3)

Rerunnable from `search/`:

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
   screened (`screen/`), except a reprint of a form
   already taken.

3,490 documents were listed; 53 have no usable OCR text
(`search/no_ocr.txt`; an empty file or an archive error page counts as
none) and 3,437 were searched. `search/fetch.py` reruns the listing and the
fetch. The rule flags 3,760 lines in 352 documents
(`search/flags_raw.tsv`); `search/queries.md` gives the queries, the counts
and how the documents were decided.

## Classes and weights (note 50 H4, §7.9 item 7)

The project lead's target sets the weight of *reproducing* to zero and keeps *using*
and *new* problems at the frequencies the forms give (decision of
2026-11-26 in the decisions log (removed 2026-12-08; see git history)). Each item part is classed by matching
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

- `forms.json`: every kept form of the first build, item by item, with
  class, matched statement or family, and the item text.
- `screen/forms.tsv` and `screen/<document>.tsv`: every other form found
  and the screen of each of its parts: verdict, the requested result in our
  words (`result`) and the screener's notes (`remark`; `screen/screen.py`
  describes the columns).
- `bank_params.json`: each traced problem's family and figure, with the
  part it was sampled from.
- `build.py` writes `sources.csv`, `items.csv` and `statements.json` from
  these. `statements.json` is all the skill side reads of the domain
  (`procedure/tasks.md` row 2): each traced problem named by its family,
  each untraced result by a digest of its words, with weights and nothing
  of the part's source, year, heading, class, reference or remark.
  `build.py` refuses a result that cites a numbered statement, a book, a
  paper, a document or a year; such a result is rewritten in the screen.
- `dropped.csv`: every form seen and left out, with the rule.

## Counts

Every form listed is screened (`screen/screen.py`): 1,057
forms, 13,550 item parts. 1,260 are reproducing (weight 0), 5,593 are out
(they need a notion Book I does not have), 6,508 are in D (6,441 with a
sketch of a Book-I-only solution, 67 by the model test), and 189 cannot be
read (a figure given only as a diagram the OCR does not hold, text lost or
garbled, or a statement that does not fix its figure). The D sketches use
110 production keys, every one covered by a full trace (`I.26` in a sketch
names either of its two readings, both traced).

The pick and where-to-apply keys are screened by note 134 §4: the bound
B(S) of a production sketch clears none of the 6,441 sketched parts, so
every in-D part, the 67 of the model test included, gets a sketch at the
grain of its choices in `screen/choices.tsv`. `screen.py` reports how many
are done and every key they add that no full trace uses; each such key's
witness goes to the skill side to be traced (`procedure/tasks.md` §4: by
its id in `statements.json`, nothing else).

100 sampled problems are traced in full, one per family. Split gives 595
units, each a node of the DAG; no skill has posed problems yet
(`procedure/tasks.md` §5).
