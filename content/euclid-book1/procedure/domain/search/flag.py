"""Flag documents that may hold an examination paper set on Book I alone.

Note 50 H3: the search that finds "every form available" is stored so that
a second builder can rerun it. Usage:

    python3 -I flag.py <dir of archive.org *_djvu.txt files> > flags.tsv

A hit is either (1) a syllabus line naming Book I alone within eight
non-blank lines after an examination header line, or (2) a rubric naming
the questions answered by candidates who take only Book I. Each hit is
then inspected by hand and recorded in hits.csv as a form or as rejected,
with the reason.
"""
import os
import re
import sys

HEADER = re.compile(
    r"EXAMINATION|EXAMINERS|\bCLASS\b|CERTIFICATE|MATRICULATION|LOCAL|"
    r"COMMISSION|APPOINTMENTS|PRELIMINARY|RESPONSIONS|ADMISSION|ENTRANCE|"
    r"CADET|SCHOLARSHIP")
BOOK1 = re.compile(
    r"^\W*(Euclid[\W]*)?\(?\s*Book\s+I\b[\W]*\)?[\W]*"
    r"(Prop[^\n]*|\d?\W*hrs?\W*|l\W*hrs?\W*)?$", re.I)
NOT_ONLY = re.compile(r"Books|\bII\b|\bIII\b|\bIV\b|\bVI\b|and|to|&|-\s*I", re.I)
RUBRIC = re.compile(r"(take|taking)\s+only\s+Book\s+I\b", re.I)


def lines(path):
    with open(path, errors="ignore") as fh:
        return [l.strip() for l in fh.read().split("\n") if l.strip()]


def flag(path):
    L = lines(path)
    for i, l in enumerate(L):
        if RUBRIC.search(" ".join(L[i:i + 2])):
            yield i, "rubric", " | ".join(L[max(0, i - 3):i + 2])[:200]
        if BOOK1.match(l) and not NOT_ONLY.search(l):
            back = L[max(0, i - 8):i]
            if any(HEADER.search(b) for b in back):
                yield i, "syllabus", " | ".join(back[-4:] + [l])[:200]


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
    main(sys.argv[1])
