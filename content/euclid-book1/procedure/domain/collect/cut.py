"""Cuts each source's printed solution out of the copy read, for every place where a source solves its problem in full
(P step 1), and writes solutions.json, which collect.py reads.

    python3 cut.py <dir with the copies' OCR text> ...     # each copy is <dir>/<archive.org identifier>.txt

A place's solution is found in one of two ways.

Where the source prints the solution right after the problem (a worked-example part, or a part that sources.json
gives "solutions" with "where": "after each question"), it runs from the place's line to the first of:
  - the line before the next place found in that copy (any transcript), or the part's last line;
  - a heading (HEAD below), from the place's third line on: the next proposition, corollary, note, exercise set;
    not a line naming the book, a broken reference, or a page's head printed where a sentence runs on across a
    page number (mid_page), and the next numbered remark only in the remark's own numerals;
  - the next item's number (one, two or three past this one), from the third line on, on a line with at least as
    many lower-case letters as capitals, so a running head is not taken for it;
  - the line saying the proof is finished (END), unless the next line goes on with another case (GOON).
cut_fixes.json then records what reading each cut found:
  "bare"   places whose cut holds no full solution, only the problem as stated, a remark on it, or a pointer to
           another result: not solved;
  "shared" groups of places one text solves each of, such as one proof written for two propositions: only these
           may have the same cut;
  "illegible"  places whose solution the copy read has lost to its OCR, so the steps cannot be followed: not solved;
  "outside"  places whose solution rests on a result outside the domain (DOMAIN.md), such as ratio or similar
           figures: not a Book I solution, so not solved;
  "end"    places whose solution goes on past where the rules above stop it: its last line.

  "lines"  places whose solution does not start at the place's line (several places on one line, or a solution
           printed further on): its first and last line, or a list of [first, last] spans read in order when the
           solution's own lines are interleaved with another's (notation set once and used by several).

Where the source prints its solutions apart from the problems (a part whose "solutions" has another "where"),
cut_fixes.json "lines" gives, for each place it solves, the first and last line of its solution; a place of such
a part that "lines" does not name is not solved there.

Job 2 must not see where a problem came from (procedure/tasks.md), so the text leaves out what can say so: a page's
running head, a title line in capitals, a page number alone, a scanner's watermark, a footnote sending the reader
to a book or journal, and a citation of the examination that set the problem, such as "(Cam. Ex. Pap. 1861)". Each
of cut_fixes.json's "names", the authors and examining bodies that reading the cuts found named in them, is
replaced by a dash, and a line that is one of its "heads", the titles that reading the cuts found printed at the
top of a page, is left out.

A place is named by its number, or by <number>@<line> where a transcript uses one number for two places.

solutions.json: {"<source>.<part>": {"<place>": {"lines": [first, last], "text": solution as printed}}}
"""
import difflib
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
HEAD = re.compile(r'^\s*(P[RBEK][O0][PF](OSITION)?\b|P[bk]op\.|PROBLEM\b|THEOREM\b|COR(OLLARY)?\b|Cor\.\s|SCHOLIUM|Sch(olium)?\.|NOTE\b|'
                  r'Note\b|EXERCISES?\b|Exercises\b|EXAMPLES?\b|DEFINITIONS?|APPENDIX|SECTION\b|LECTURE|Ex\.\s*\d+|'
                  r'Example\s+\d+|Proposition\s+[IVXLC\d]+|Prop\.\s*[IVXLC\d]+|[Pp]roposition\s+[IVXLC]+\b|1[89]\d\d\s*\.?\s*$)')
END = re.compile(r'(Q\s*[.,]\s*E\s*[.,]\s*[DF]\b|[Ww]hich was to be (proved|done|shewn|shown|demonstrated))')
GOON = re.compile(r'^\s*(Case|CASE|Again|Or\b|Similarly|Second|Secondly|Next|\(\d\)|\d\.|If\b|Otherwise|Also|'
                  r'In (the|like)|Hence|But)')
# a running head: a page number and the page's title, mostly in capitals (the title can name the book)
def running_head(line):
    t = line.strip()
    if not re.match(r'^\d+\s|.*\s\d+\.?$', t) or re.search(r'[=+<>]|\.-\.', t):
        return False
    letters = re.sub(r'[^A-Za-z]', '', t)
    words = [w for w in re.findall(r"[A-Za-z][A-Za-z']{3,}", t) if re.search(r'[AEIOUaeiou]', w)]
    return len(letters) >= 6 and sum(c.islower() for c in letters) <= len(letters) * 0.3 and \
        any(sum(c.isupper() for c in w) >= 3 for w in words)


# a reference broken across lines, "Prop. 4) : therefore ...", "Prop. 5, Cor. 2] FE'": not a heading
CITE_CLOSE = re.compile(r"^\s*\S[^()\[\]]{0,25}[)\]]|^\s*Ex\.\s*\d+\s*,\s*p\.\s*\d+")


# a page head that is one heading word and the page number, "APPENDIX.  305", "APPENDIX A. 299": not a heading
PAGE_HEAD = re.compile(r"^\W*[A-Za-z]+\.?\s*([A-Z]\.?)?\s*\d{3}\W*$|^\W*[A-Za-z]+\.?\s+BOOK\s+[IVXL]+\.?\s+[ivxlc\d]+\W*$")


# a line naming the book is a running head ("EXERCISES ON EUCLID", "EUCLID'S ELEMENTS"), never a heading that ends a cut
NAMES_BOOK = re.compile(r"\b[EB][UV][CO][LI1][IL1T]?[DO]|ELEMENTS", re.I)


# a page's running head that names the book in mixed case ("116  Euclid's  Elements.", "Lardner's Euclid, p. 91")
BOOK_HEAD = re.compile(r"^\W*[\dIlOoSi> ]{0,5}[^=+<>]{0,12}\b[EB][uo][cefo][lI1i][il1]d\W{0,3}s?\s+([A-Za-z]{0,3}(lem|LEM|lrof|lbm|lkm|rof)\w*|p\.\s*\d+)[^=+<>]{0,20}$")


# the same where the scan garbled the author's name: "EUGLinS  ELEMENTS.", "xxviii  EUCLID'S  ELEMENTS."
ELEMENTS_HEAD = re.compile(r"^\W*(\S{1,7}\s+)?\S{5,9}\W{0,3}\s+ELEMENTS?\b\W*([\dIlOoSixvXV]{1,7}\W*)?$", re.I)


def book_head(line):
    t = line.strip()
    return len(t) <= 50 and bool(BOOK_HEAD.match(t) or ELEMENTS_HEAD.match(t))


# a page's title on a line of its own, in capitals; words a solution itself puts in capitals are kept
KEEP = re.compile(r"^\W*(CONSTRUCTION|CONST|PROOF|DEM|OTHERWISE|DEMONSTRATION|ANALYSIS|SYNTHESIS|ALGEBRAICAL|"
                  r"CORRESPONDING|NOTE|CASE|COR|SCHOLIUM|CONVERSE|DISCUSSION|HENCE|THEREFORE|GIVEN|REQUIRED|TO PROVE)")


def title_line(line):
    t = line.strip()
    if re.search(r'[a-z=+<>^]|\.-\.', t) or KEEP.match(t):
        return False
    words = [w for w in re.findall(r"[A-Z][A-Z']{3,}", t) if re.search(r'[AEIOU]', w) and not re.fullmatch(r'[A-H]+', w)]
    return bool(words) and len(re.sub(r'[^A-Z]', '', t)) >= 7


def page_mark(line):
    """A page number alone, or a scanner's watermark."""
    t = line.strip()
    return bool(re.fullmatch(r'[\[(\]I|]?\s*\d{2,3}\s*[\])\]J|]?\.?', t)) or bool(re.search(r'Digiti[sz]ed by|y Google$', t))


def question_number(number, in_place_exam):
    """The item's own number, for spotting the next item; None where the number has parts (e.g. 203.2), as a
    sub-part's number is not followed by the next item's."""
    if in_place_exam:   # an examination question's id: <paper>.<question>[.<part>]
        q = number.split(".")
        return int(q[1]) if len(q) > 1 and q[1].isdigit() else None
    m = re.fullmatch(r'\D*?(\d+)', number)
    if m:
        return int(m.group(1))
    m = re.search(r'(Schol|Use|Cor)\.?\s*(\d+|[IVX]+)$', number)   # a numbered remark after a proposition
    if m and (m.group(2).isdigit() or m.group(2) in ROMAN):
        return Remark(m.group(2))
    return None


class Remark(int):
    """The number of a remark in a numbered list after a proposition ("2.", "II."): the next one is looked for in
    the same numerals, and only with its full stop, since the scan reads an angle sign as a 4."""
    def __new__(cls, numeral):
        self = super().__new__(cls, int(numeral) if numeral.isdigit() else ROMAN[numeral])
        self.roman = not numeral.isdigit()
        return self


ROMAN = {r: i for i, r in enumerate("I II III IV V VI VII VIII IX X XI XII XIII".split(), 1)}


def rows(path):
    head, out = {}, []
    for line in path.read_text().splitlines():
        if line.startswith("@"):
            k, _, v = line[1:].partition(" ")
            head[k] = v.strip()
        elif line.strip():
            f = line.split("|")
            out.append((f[0].strip(), int(f[1])))
    return head, out


PAGE_NO = re.compile(r'^\W*\d{1,3}\W*$')


def mid_page(lines, i):
    """Line i is a page's head printed mid-sentence: a page number stands beside it and the words run on across it."""
    def near(step):
        j, got = i + step, []
        while 0 < j <= len(lines) and len(got) < 2:
            if lines[j - 1].strip():
                got.append(lines[j - 1].strip())
            j += step
        return got
    before, after = near(-1), near(1)
    if not any(PAGE_NO.match(t) for t in before + after):
        return False
    said = next((t for t in before if not PAGE_NO.match(t)), "")
    goes = next((t for t in after if not PAGE_NO.match(t)), "")
    prose = len(re.findall(r'\b[a-z]{2,}\b', said)) >= 3
    return not re.search(r'[.?!:]\W{0,3}$', said) and (prose or bool(re.match(r'[a-z]', goes)))


def cut(lines, a, hard, n, heads=()):
    if isinstance(n, Remark):
        nums = [r for r, i in ROMAN.items() if n < i <= n + 3] if n.roman else [str(n + j) for j in (1, 2, 3)]
        nxt = re.compile(r'^\s*(%s)\.\s*\S' % "|".join(nums))
    else:
        nxt = re.compile(r'^\s*\(?(%s)\)?\s*[.,]?\s+\S' % "|".join(str(n + j) for j in (1, 2, 3))) if n else None
    for i in range(a + 2, hard):
        t = lines[i - 1]
        if HEAD.match(t) and not (NAMES_BOOK.search(t) or CITE_CLOSE.match(t) or PAGE_HEAD.match(t) or mid_page(lines, i) or work_title(t, heads)) or (nxt and nxt.match(t) and
                             sum(c.islower() for c in t) >= sum(c.isupper() for c in t)):
            return i - 1
        last = i if END.search(t) else i + 1 if i < hard - 1 and END.search(t + " " + lines[i]) else None
        if last:   # the words may break across two lines
            j = last
            while j < hard - 1 and not lines[j].strip():
                j += 1
            if j >= hard - 1 or not GOON.match(lines[j]):
                return last
    return hard - 1


# where a problem was set, cited in brackets after it, e.g. "(Cam. Ex. Pap. 1861)"
CITED = re.compile(r"[({\[][^(){}\[\]]{0,200}?(\bPaps?\b|\bPap\.|\bPop\b|\b[Pp]aper\b|Exam|\bCam\.?\s+Ex\b|\bUniv|Senate|Tripos|Matric)"
                   r"[^(){}\[\]]{0,200}?([)}\]]|$)")
# a line of a footnote citing a journal or book by volume and page
CITATION = re.compile(r"\b[Vv]ol\.\s*[ivxlcIVXLC\d]+\b.*\bpp?\.\s*\d+")
# a footnote sending the reader to a book or journal
FOOTNOTE = re.compile(r"^\s*[*\u2020\u2021\u2666\u2022\u00bb'\"]+\s*.*\b(See|see|Vide|vide|Journal|Proc|Transactions|"
                      r"Magazine|edition|Sequel|p\.|pp\.|vol\.|Vol\.)")


# the same, where the scan lost the opening bracket: "... Ex Pap 1866 )"
CITED_OPEN = re.compile(r"(\S+[ \t]+){0,2}\S*\bPaps?\b[ \t,.]*[\w'\"^]{0,6}[ \t,]*(q[ \t.]*\d+)?[ \t]*[)\]}^]")


def work_title(line, heads):
    """The line is a page's head giving a work's or chapter's title (cut_fixes.json "heads"), read through OCR damage."""
    t = line.strip()
    if not t or len(t) > 70:
        return False
    words = re.sub(r'[^a-z ]', '', re.sub(r'\b[\dIlOoi]{1,3}\b|\[?§\s*\d+\.?', ' ', t).lower()).split()
    got = " ".join(w for w in words if len(w) > 1 or w in "a")
    return any(difflib.SequenceMatcher(None, got, h.lower()).ratio() >= 0.8 for h in heads)


# a section number left alone on a line by a page's head ("§22.]")
SECTION_MARK = re.compile(r"^\W*§\s*\d+\W*$")


def text(lines, a, b, names=(), heads=()):
    body = [t.rstrip() for i, t in enumerate(lines[a - 1:b], a)
            if not (running_head(t) or book_head(t) or PAGE_HEAD.match(t.strip()) or title_line(t) or page_mark(t) or FOOTNOTE.match(t)
                    or HEAD.match(t) and mid_page(lines, i) or work_title(t, heads) or CITATION.search(t) or SECTION_MARK.match(t))]
    out = CITED_OPEN.sub("", CITED.sub("", "\n".join(body)))
    for n in names:
        out = re.sub(r"(Dr\.?\s+|Mr\.?\s+|Prof\.?\s+|Professor\s+)?" + r"\s+".join(map(re.escape, n.split())) + r"\b(['’]s\b)?", "—", out)
    out = re.sub(r"\(\s*—\s*\)|\[\s*—\s*\]", "", out)   # an attribution in brackets that was only a name
    return re.sub(r'\n{3,}', '\n\n', out).strip()


def cuts(dirs):
    """({part: {place: {lines, text, hard}}}, faults); hard is the last line the place's cut could reach."""
    sources = {s["id"]: s for s in json.loads((HERE / "sources.json").read_text())}
    fixes = json.loads((HERE / "cut_fixes.json").read_text())
    copies, placed = {}, {}
    files = sorted((HERE / "found").glob("*.txt"))
    for f in files:
        head, rs = rows(f)
        placed.setdefault(head["doc"], set()).update(at for _, at in rs)
    errs, out = [], {}
    for f in files:
        key = f.stem
        source, part = key.split(".", 1)
        q = {p["part"]: p for p in sources[source]["parts"]}[part]
        sol = q.get("solutions") or {}
        in_place = q["kind"] == "worked example" or sol.get("where") == "after each question"
        apart = fixes["lines"].get(key, {})
        if not in_place and not apart:
            continue
        head, rs = rows(f)
        doc = head["doc"]
        if doc not in copies:
            hit = [pathlib.Path(d) / f"{doc}.txt" for d in dirs if (pathlib.Path(d) / f"{doc}.txt").exists()]
            if not hit:
                errs.append(f"{key}: no copy of {doc} in {dirs}")
                continue
            copies[doc] = hit[0].read_text(errors="ignore").split("\n")
        lines = copies[doc]
        seen = [n for n, _ in rs]
        keys = [n if seen.count(n) == 1 else f"{n}@{at}" for n, at in rs]   # a number used twice: number@line
        numbers = set(keys)
        for kind in ("bare", "illegible", "outside", "end"):
            for n in set(fixes[kind].get(key, {})) - numbers:
                errs.append(f"cut_fixes.json {kind} {key}: {n} is no place")
        for n in set(apart) - numbers:
            errs.append(f"cut_fixes.json lines {key}: {n} is no place")
        bounds = sorted(placed[doc] | {q["lines"][1] + 1})
        got = {}
        for n, (_, at) in zip(keys, rs):
            if n in fixes["illegible"].get(key, []) or n in fixes["outside"].get(key, []):
                continue
            if n in apart:
                spans = apart[n] if isinstance(apart[n][0], list) else [apart[n]]
                got[n] = {"lines": apart[n], "text": "\n".join(text(lines, a, b, fixes["names"], fixes["heads"]) for a, b in spans),
                          "hard": spans[-1][1], "doc": doc}
            elif in_place:
                if n in fixes["bare"].get(key, []):
                    continue
                hard = min([b for b in bounds if b > at] or [at + 1])
                b = fixes["end"].get(key, {}).get(n) or cut(lines, at, hard, question_number(n, q["kind"] != "worked example"),
                                                                fixes["heads"])
                got[n] = {"lines": [at, b], "text": text(lines, at, b, fixes["names"], fixes["heads"]), "hard": hard - 1, "doc": doc}
        shared = [set(g) for g in fixes.get("shared", {}).get(key, [])]
        by_span = {}
        for n, o in got.items():
            by_span.setdefault(json.dumps(o["lines"]), []).append(n)
        for span, ns in by_span.items():
            if len(ns) > 1 and set(ns) not in shared:
                errs.append(f"{key}: {', '.join(ns)} share the cut {span}; give each its own lines, mark the ones it "
                            f"does not solve bare, or list them under cut_fixes.json shared")
        out[key] = got
    return out, errs


def main(dirs):
    out, errs = cuts(dirs)
    if errs:
        print("\n".join(errs))
        sys.exit(1)
    out = {k: {n: {"lines": o["lines"], "text": o["text"]} for n, o in v.items()} for k, v in out.items()}
    (HERE / "solutions.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
    print(f"{sum(len(v) for v in out.values())} places solved, in {len(out)} parts")


if __name__ == "__main__":
    main(sys.argv[1:])
