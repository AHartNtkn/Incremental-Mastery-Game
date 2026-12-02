"""Flag documents that may hold an examination paper whose items may be Book I's.

Note 50 H3: the search that finds "every form available" is stored so that
a second builder can rerun it. Usage:

    python3 -I flag.py <dir of OCR *.txt files, one per identifier> > flags_raw.tsv
    python3 -I flag.py --test        # the recall check on known headings

A hit is either (1) a syllabus line naming Book I alone (or a range of its
propositions) within eight non-blank lines after an examination header
line, or (2) a rubric naming the questions answered by candidates who take
only Book I. Each hit is then inspected by hand and recorded in hits.csv as
a form or as rejected, with the reason.

Revision 2 (2026-11-26, domain review 1, finding 6): the syllabus pattern
accepts the heading forms "Euclid. Book I. (Two hours.)", "Geometry.--Euclid,
Book I.", "EUCLID I.", "First Book of Euclid.", "Book I., with easy
deductions" and proposition ranges written with "to"; the rubric pattern
accepts "who take Book I. only". KNOWN holds the recall check.

Revision 3 (domain review 2, finding 4): the syllabus rule is written over
the parts of a heading (a reference to Book I and none to another book),
not over a list of known headings; KNOWN gains held-out cases.

Revision 4 (2026-12-02, note 39 S3 and note 50 H1 as rewritten): no tag
decides scope, so a paper on several books, or on Euclid or geometry with
no book named, holds items that may be Book I's and enters by the trace
test. The syllabus rule flags a short line that names Euclid, geometry, or
a list of books that includes Book I, after an examination header; the
rubric rule is unchanged. KNOWN now expects the wider headings to flag.
A third rule, "paper", flags such a heading followed within six lines by
a first question, in a document that is a collection of papers (one paper
in it flagged by the header rule, or a title naming examinations, papers
or questions): collections print the examining body once and each paper
under its own heading.
"""
import os
import re
import sys

HEADER = re.compile(
    r"EXAMINATION|EXAMINERS|\bCLASS\b|CERTIFICATE|MATRICULATION|LOCAL|"
    r"COMMISSION|APPOINTMENTS|PRELIMINARY|RESPONSIONS|ADMISSION|ENTRANCE|"
    r"CADET|SCHOLARSHIP")

# Revision 3 (domain review 2, finding 4): the rule is written over the parts
# of a heading, not over a list of known headings. A syllabus line is a short
# line that refers to Book I and to no other book. A reference to Book I is
# "Book I", "Bk. I", "Book 1", "Euclid I", "Euclid 1" or "First Book";
# another book is any other book numeral or the plural "Books".
BOOK1_REF = re.compile(
    r"\b(?:book|bk)\.?\s*(?:I|1)\b(?![\s.,]*(?:[-–—]|to\b|and\b|&)\s*(?:book\s*)?(?:[IVX]+|\d+)\b)"
    r"|\beuclid\W+(?:I|1)\b(?![\s.,]*(?:[-–—]|to\b|and\b|&)\s*(?:[IVX]+|\d+)\b)"
    r"|\bfirst\s+book\b", re.I)
OTHER_BOOK = re.compile(
    r"\bbooks\b|\b(?:book|bk)\.?\s*(?:II|III|IV|V|VI|VII|VIII|IX|X|XI|XII|XIII|[2-9]|1[0-3])\b"
    r"|\beuclid\W+(?:II|III|IV|V|VI|XI|[2-9])\b|\b(?:second|third|fourth|sixth)\s+book\b", re.I)
RUBRIC = re.compile(
    r"\bonly\s+(?:book|bk)\.?\s*(?:I|1)\b|\b(?:book|bk)\.?\s*(?:I|1)\b\W*only\b"
    r"|\bfor\s+(?:book|bk)\.?\s*(?:I|1)\b\W*only\b", re.I)


# Revision 4: a list of books that includes Book I ("Books I.-IV.", "Books
# I., II.", "Euclid I.-VI."), Euclid named alone, or geometry.
BOOKS_WITH_I = re.compile(r"\bbooks?\W+(?:I|1)\b|\beuclid\W+(?:I|1)\b", re.I)
SUBJECT = re.compile(r"\beuclid\b|\bgeometr", re.I)


def book1_line(l):
    """A short line naming Euclid, geometry, or a list of books including Book I."""
    if len(l) > 90:
        return False
    return bool(BOOK1_REF.search(l) or BOOKS_WITH_I.search(l) or SUBJECT.search(l))


def lines(path):
    with open(path, errors="ignore") as fh:
        return [l.strip() for l in fh.read().split("\n") if l.strip()]


# A document is a collection of papers when one paper in it is flagged by the
# header rule, or when its title (results_ab.tsv, results_c.tsv) says so.
TITLE = re.compile(r"examination|exam\b|papers|questions", re.I)
TITLES = {}
for _n in ("results_ab.tsv", "results_c.tsv"):
    _p = os.path.join(os.path.dirname(os.path.abspath(__file__)), _n)
    if os.path.exists(_p):
        for _l in open(_p, errors="ignore"):
            _f = _l.rstrip("\n").split("\t")
            if len(_f) >= 3:
                TITLES[_f[0]] = _f[2]
NUMBERED = re.compile(r"^[ (]*1\s*[.,)]\s+\S")


def flag(path):
    L = lines(path)
    head = [i for i, l in enumerate(L) if book1_line(l) and any(HEADER.search(b) for b in L[max(0, i - 8):i])]
    exam_doc = bool(head) or bool(TITLE.search(TITLES.get(os.path.basename(path)[:-4], "")))
    for i, l in enumerate(L):
        # Revision 4: in a document with any examination header, a paper's own
        # heading followed by its first question is flagged even when the
        # collection's examination header is pages away.
        if exam_doc and book1_line(l) and any(NUMBERED.match(x) for x in L[i + 1:i + 7]) \
                and not any(HEADER.search(b) for b in L[max(0, i - 8):i]):
            yield i, "paper", " | ".join(L[max(0, i - 2):i + 2])[:200]
        if RUBRIC.search(" ".join(L[i:i + 2])):
            yield i, "rubric", " | ".join(L[max(0, i - 3):i + 2])[:200]
        if book1_line(l):
            back = L[max(0, i - 8):i]
            if any(HEADER.search(b) for b in back):
                yield i, "syllabus", " | ".join(back[-4:] + [l])[:200]


# Recall check: headings and rubrics a Book I form may carry (true) and ones
# that name a wider scope (false). Sources: the kept forms' own headings and
# the variants listed in domain review 1, finding 6.
KNOWN = [
    ("Euclid (Book I.)", True),
    ("Book I.", True),
    ("Euclid. (Book I.) l^hr.", True),
    ("Euclid. (Book i.). l^hr.", True),
    ("Second Class. Book I.", True),
    ("Euclid. Book I. (Two hours.)", True),
    ("Euclid, Book I. 1½ hours", True),
    ("Geometry.—Euclid, Book I.", True),
    ("EUCLID I.", True),
    ("First Book of Euclid.", True),
    ("Euclid. Book I., with easy deductions.", True),
    ("Book I. Props. 1 to 32.", True),
    ("Book I. Prop. 1-26.", True),
    ("Euclid, Books I. and II.", True),
    ("Euclid, Books I.-IV.", True),
    ("Euclid I. and II.", True),
    ("Euclid, Book I. to Book IV.", True),
    ("Euclid I.—VI.", True),
    ("Book II.", False),
    # revision 4: wider papers flag; a line on other subjects does not
    ("Mathematics (Geometry and Trigonometry). 3 hrs.", True),
    ("I. EUCLID (Books I.— IV. and VI.).", True),
    ("Mathematics, Section I. Euclid. 3hrs.", True),
    ("Arithmetic and Logarithms. 3 hrs.", False),
    ("ALGEBRA.", False),
    # held out: written after revision 2 by domain review 2, not used to write the rule
    ("Book 1.", True),
    ("Bk. I.", True),
    ("Book I. of Euclid.", True),
    ("Euclid, Book I. (Time, 2 hours.)", True),
    ("Euclid, Books 1 and 2.", True),
    ("Euclid, Book I. and Book II.", True),
]
KNOWN_RUBRIC = [
    ("Candidates who take only Book I. will confine themselves to the first seven questions", True),
    ("Candidates who take Book I. only will answer the first seven questions", True),
    ("Candidates who take Books I. and II. will omit questions 3 and 5", False),
    ("Candidates for Book I. only will answer questions 1-6", True),
]


def test():
    bad = [(s, w) for s, w in KNOWN if book1_line(s) != w]
    bad += [(s, w) for s, w in KNOWN_RUBRIC if bool(RUBRIC.search(s)) != w]
    for s, w in bad:
        print(f"FAIL: {s!r} expected {w}")
    print(f"{len(KNOWN) + len(KNOWN_RUBRIC) - len(bad)} of {len(KNOWN) + len(KNOWN_RUBRIC)} known lines classed right")
    return not bad


def main(d):
    seen = set()
    for f in sorted(os.listdir(d)):
        if not f.endswith(".txt"):
            continue
        for i, kind, ctx in flag(os.path.join(d, f)):
            key = (f, kind, i)
            if key in seen:
                continue
            seen.add(key)
            print(f"{f[:-4]}\t{i}\t{kind}\t{ctx}")


if __name__ == "__main__":
    if sys.argv[1:] == ["--test"]:
        sys.exit(0 if test() else 1)
    main(sys.argv[1])
