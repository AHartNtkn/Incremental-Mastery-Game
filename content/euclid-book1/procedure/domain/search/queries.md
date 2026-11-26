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

Result of the first rule and of revision 2: 121 flagged lines in 22 documents (`hits.csv`). Every one was read.
All are reprints of the nine forms in `../forms.json` or the College of
Preceptors Third Class paper (left out under note 50 H2). Two label
variants were checked against the questions: later reprints of the Ontario
1875 paper head it "1876", and OCR reads the 1873 (a) heading as "1878" in
two scans; the question texts are identical.

Also read by hand while designing the flag rule, before the sets were run:
the Woolwich admission papers 1885–1894 (`cu31924031287737`) and the
Sandhurst papers 1881–1889 (`sandhurstmathema00sanduoft`), both papers on
several books with no finer tag.

Revision 3 of `flag.py` (after domain review 2) flags 249 lines in 59
documents, a superset of the 121. Every line is decided in `hits.csv`; no
new form was found.
