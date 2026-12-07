"""The screen of every admitted question (note 134 C1-C4; note 39 S3; note 50 H1, H4).

    python3 content/euclid-book1/procedure/domain/screen/screen.py [<OCR dir>]

Each <document>.tsv in this folder holds one row per item part of the
forms that document prints, with these tab-separated columns:

    form     the form's id (forms.tsv in this folder names it)
    item     the item number on the paper
    part     a, b, ... when one item asks for several results
    lines    the line span in the document's OCR text (<id>_djvu.txt), e.g. 333-344
    verdict  R:<ref>        reproducing: a statement of the text (H4), weight 0
             O:<notion>     out: the statement needs a notion Book I does not
                            have (note 134 C4; DOMAIN.md "The trace test")
             U:<why>        no Book-I-only solution written yet: undecided
             D:<keys>       in D: a Book-I-only solution exists; its sketch,
                            the productions it applies, comma-separated
    result   for a D row, the requested result in our words: the whole statement, with
             no reference to a numbered statement, book, paper, document or year
             (build.py refuses one that has; it is all the skill side reads of the row)
    remark   the screener's notes: references, readings, the state of the text, routes

With an OCR folder, the item text is read from the lines given and printed
with any row whose span is empty. Without one, the script counts verdicts
and lists every key the D sketches use that is not a unit of the current split (../../split.json).
"""
import csv
import glob
import json
import os
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
COLS = ["form", "item", "part", "lines", "verdict", "result", "remark"]


def rows():
    out = []
    for f in sorted(glob.glob(str(HERE / "*.tsv"))):
        if f.endswith("forms.tsv"):
            continue
        with open(f, newline="") as fh:
            rd = csv.DictReader(fh, delimiter="\t")
            assert rd.fieldnames == COLS, f"{Path(f).name}: columns {rd.fieldnames}, not {COLS}"
            for r in rd:
                r["doc"] = Path(f).stem
                out.append(r)
    return out


def traced_keys():
    """The units of the current split (P step 3): every key a full trace uses."""
    return set(json.loads((HERE.parent.parent / "split.json").read_text())["atoms"])


def main():
    rs = rows()
    forms = {}
    with open(HERE / "forms.tsv", newline="") as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            forms[r["form"]] = r
    bad = [r for r in rs if r["form"] not in forms or r["verdict"][:2] not in ("R:", "O:", "U:", "D:")]
    for r in bad:
        print("BAD ROW", r)
    c = Counter(r["verdict"][0] for r in rs)
    print(f"{len({r['form'] for r in rs})} forms screened of {len(forms)} listed; {len(rs)} parts: "
          f"{c['R']} reproducing, {c['O']} out, {c['U']} undecided, {c['D']} in D")
    have = traced_keys()
    used = Counter()
    for r in rs:
        if r["verdict"].startswith("D:"):
            for k in r["verdict"][2:].split(","):
                if k.strip():
                    used[k.strip()] += 1
    new = {k: n for k, n in used.items() if k not in have}
    print(f"{len(used)} keys in D sketches; {len(new)} not in any full trace:")
    for k, n in sorted(new.items()):
        wit = [f"{r['form']}/{r['item']}{r['part']}" for r in rs if r["verdict"].startswith("D:") and k in r["verdict"]]
        print(f"  {k}: {n} ({', '.join(wit[:4])})")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
