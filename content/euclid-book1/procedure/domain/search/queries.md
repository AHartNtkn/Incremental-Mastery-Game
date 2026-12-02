# The search for Book I forms (note 50 H3)

Run on 2026-11-26 against archive.org. Results lists are stored beside this
file (identifier, date, title).

| Set | Query (archive.org advanced search) | Documents |
|---|---|---|
| a | `title:(euclid) AND date:[1850-01-01 TO 1915-12-31] AND mediatype:texts` | 208 |
| b | `(title:(examination papers) OR title:(exam papers) OR title:(test papers)) AND date:[1850-01-01 TO 1915-12-31] AND mediatype:texts AND (subject:(mathematics) OR subject:(geometry) OR title:(mathematic*) OR title:(geometr*))` | 16 |
| c | `(title:(geometry) OR title:(geometrical) OR title:(deductions) OR title:(riders) OR title:(mathematical papers) OR title:(examination questions)) AND date:[1850-01-01 TO 1915-12-31] AND mediatype:texts AND language:(English OR eng)` | 3351 |

Sets a and b together: 223 distinct documents (`results_ab.tsv`). Set c,
fetched with the scrape API (`results_c.tsv`): 3351, of which 3267 were not
already in a or b. For each of the 3,490 documents the OCR text
`https://archive.org/download/<id>/<id>_djvu.txt` was fetched. For the 646
where that path was empty, the item's file list was read and its own
`*_djvu.txt` fetched instead. Counted by the stored rule (`fetch.py`: an
empty file or an archive error page is no text), 53 documents have no usable
OCR (`no_ocr.txt`) and 3,437 were searched. (The first count, 57, was made
by hand before the rule was stored.) Every document with text was run
through `flag.py`; its raw output is `flags_raw.tsv`.


The flag rule is revision 4 of `flag.py` (its docstring gives the rule and
its history): a short line naming Euclid, geometry, or a list of books
that includes Book I after an examination header; a "take only Book I"
rubric; and, in a collection of papers, a paper heading followed by a
first question. On the 3,437 documents with text it flags 3,760 lines in
352 documents (`flags_raw.tsv`).

Every flagged document is decided as a whole:
- 34 were read paper by paper and screened directly (the earlier
  revisions' lines are decided one by one in `hits.csv`; the Woolwich
  1885–1894 and Sandhurst 1881–1889 volumes were read by hand while the
  rule was designed);
- the other 318 are decided in `documents.tsv`: `forms` (it prints papers
  set by an examining body, with geometry; each paper listed with its
  lines and any earlier form it reprints), `copy` (another copy or edition
  of a decided document), `practice` (textbook exercises or an author's own
  papers, note 39 S1), `no_geometry`, or `irrelevant` (not examination
  material).

Every paper of a `forms` document is screened in `../screen/` unless it
reprints a form already taken (note 50 H3).
