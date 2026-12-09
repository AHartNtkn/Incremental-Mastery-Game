"""Cuts each source's printed solution out of the copy read, for every place where a source solves its problem in full
(P step 1), and writes solutions.json, which collect.py reads.

    python3 cut.py <dir with the copies' OCR text> ...     # each copy is <dir>/<archive.org identifier>.txt

A place's solution is found in one of two ways.

Where the source prints the solution right after the problem (a worked-example part, or a part that sources.json
gives "solutions" with "where": "after each question"), it runs from the place's line to the first of:
  - the line before the next place found in that copy (any transcript), or the part's last line;
  - a heading (HEAD below), from the place's third line on: the next proposition, corollary, note, exercise set;
  - the next item's number (one, two or three past this one), from the third line on, on a line with at least as
    many lower-case letters as capitals, so a running head is not taken for it;
  - the line saying the proof is finished (END), unless the next line goes on with another case (GOON).
cut_fixes.json then records what reading each cut found:
  "bare"   places whose cut holds only the problem as stated, with no solution: not solved;
  "end"    places whose solution goes on past where the rules above stop it: its last line.

Where the source prints its solutions apart from the problems (a part whose "solutions" has another "where"),
cut_fixes.json "apart" gives, for each place it solves, the first and last line of its solution; a place of such
a part that "apart" does not name is not solved there.

Running heads (a page's title line, which can name the book) are left out of the text, since job 2 must not see
where a problem came from (procedure/tasks.md).

A place is named by its number, or by <number>@<line> where a transcript uses one number for two places.

solutions.json: {"<source>.<part>": {"<place>": {"lines": [first, last], "text": solution as printed}}}
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
HEAD = re.compile(r'^\s*(P[RE]O[PF](OSITION)?\b|PROBLEM\b|THEOREM\b|COR(OLLARY)?\b|Cor\.\s|SCHOLIUM|Sch(olium)?\.|NOTE\b|'
                  r'Note\b|EXERCISES?\b|Exercises\b|EXAMPLES?\b|DEFINITIONS?|APPENDIX|SECTION\b|LECTURE|Ex\.\s*\d+|'
                  r'Example\s+\d+|Proposition\s+[IVXLC\d]+|Prop\.\s*[IVXLC\d]+)')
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


def question_number(number, in_place_exam):
    """The item's own number, for spotting the next item; None where the number has parts (e.g. 203.2), as a
    sub-part's number is not followed by the next item's."""
    if in_place_exam:   # an examination question's id: <paper>.<question>[.<part>]
        q = number.split(".")
        return int(q[1]) if len(q) > 1 and q[1].isdigit() else None
    m = re.fullmatch(r'\D*?(\d+)', number)
    return int(m.group(1)) if m else None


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


def cut(lines, a, hard, n):
    nxt = re.compile(r'^\s*\(?(%s)\)?\s*[.,]?\s+\S' % "|".join(str(n + j) for j in (1, 2, 3))) if n else None
    for i in range(a + 2, hard):
        t = lines[i - 1]
        if HEAD.match(t) or (nxt and nxt.match(t) and
                             sum(c.islower() for c in t) >= sum(c.isupper() for c in t)):
            return i - 1
        if END.search(t):
            j = i
            while j < hard - 1 and not lines[j].strip():
                j += 1
            if j >= hard - 1 or not GOON.match(lines[j]):
                return i
    return hard - 1


def text(lines, a, b):
    body = [t.rstrip() for t in lines[a - 1:b] if not running_head(t)]
    return re.sub(r'\n{3,}', '\n\n', "\n".join(body)).strip()


def main(dirs):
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
        apart = fixes["apart"].get(key, {})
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
        for kind in ("bare", "end"):
            for n in set(fixes[kind].get(key, {})) - numbers:
                errs.append(f"cut_fixes.json {kind} {key}: {n} is no place")
        for n in set(apart) - numbers:
            errs.append(f"cut_fixes.json apart {key}: {n} is no place")
        bounds = sorted(placed[doc] | {q["lines"][1] + 1})
        got = {}
        for n, (_, at) in zip(keys, rs):
            if in_place:
                if n in fixes["bare"].get(key, []):
                    continue
                hard = min([b for b in bounds if b > at] or [at + 1])
                b = fixes["end"].get(key, {}).get(n) or cut(lines, at, hard, question_number(n, q["kind"] != "worked example"))
                got[n] = {"lines": [at, b], "text": text(lines, at, b)}
            elif n in apart:
                a, b = apart[n]
                got[n] = {"lines": [a, b], "text": text(lines, a, b)}
        out[key] = got
    if errs:
        print("\n".join(errs))
        sys.exit(1)
    (HERE / "solutions.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
    print(f"{sum(len(v) for v in out.values())} places solved, in {len(out)} parts")


if __name__ == "__main__":
    main(sys.argv[1:])
