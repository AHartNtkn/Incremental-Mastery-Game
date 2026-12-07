"""The admissible editions of each publisher, and the check of every reproducing
part against each of them (note 50 H4, as amended after domain review 3).

Usage (from this folder):

    python3 -I editions.py <dir of OCR *.txt, one per identifier>

Writes editions.tsv (every edition of Book I in the stored search, its date,
and whether it is admissible for each publisher) and matches.tsv (each
reproducing part against each admissible edition of its publisher), and lists
the parts read as differing in some admissible edition: those are not
reproducing, and forms.json must class them N. Exits 1 if any edition or pair
is left undecided.

Editions. An edition of the text is a document of the stored search
(results_ab.tsv, results_c.tsv) whose title names Euclid and which prints
Book I in Euclid's numbering: the enunciations of I.1 and I.47 are found, and
the numeral 47 (or XLVII) stands within twelve words before I.47's. Its date
is the date the stored search gives. It is admissible for a publisher's paper
when that date is no later than the paper's year and it passes the
publisher's consistency test (TESTS): the statements its papers cite by
number or presuppose. A test that only flags is settled by reading: every
flagged edition is read and the verdict, with its reason, is recorded in
by_hand.tsv, which overrides the script.

Matching. A proposition matches when its enunciation, in the paper's words,
is found: a window of the edition holding at least 80% of the enunciation's
content words, in at most twice its length. Wording may differ (H4 (a), "up
to lettering and wording"), so a miss is read by hand before it counts.
Requests for a definition or a meaning are H4 (b) and need no edition, only
that the edition uses the term. Every other request is read by hand.
"""
import collections
import csv
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DOM = os.path.dirname(HERE)

ENUN = {
    "I.1": "To describe an equilateral triangle upon a given finite straight line.",
    "I.47": "In any right-angled triangle, the square which is described upon the side subtending the right angle, is equal to the squares described upon the sides which contain the right angle.",
    "I.14": "If, at a point in a straight line, two other straight lines, upon the opposite sides of it, make the adjacent angles together equal to two right angles, these two straight lines shall be in one and the same straight line.",
    # the College paper's own words for I.13 (1888 Pupils' 3a)
    "I.13": "The angles which one straight line makes with another on one side of it are together equal to two right angles.",
}

STOP = set("the which that shall with them they their these those each other from upon unto into also have".split())


def words(s):
    s = re.sub(r"-\s*\n\s*", "", s)
    return re.findall(r"[a-z0-9]+", s.lower())


def content(ws):
    """Content words, cut to five letters so that inflexions match (contain, containing)."""
    return [w[:5] for w in ws if len(w) >= 4 and w not in STOP and not w.isdigit()]


class Text:
    def __init__(self, path):
        self.raw = open(path, errors="ignore").read()
        self.w = words(self.raw)
        self.s = [w[:5] for w in self.w]
        self.pos = collections.defaultdict(list)
        for i, w in enumerate(self.s):
            self.pos[w].append(i)

    def windows(self, query):
        """Every window for the query, as (coverage, start word index), in text order."""
        q = content(words(query))
        if not q:
            return []
        want = collections.Counter(q)
        span = 2 * len(words(query))
        seeds = sorted(set(q), key=lambda w: len(self.pos.get(w, ())))[:2]
        out = {}
        for s in seeds:
            for i in self.pos.get(s, ()):
                lo = max(0, i - span // 2)
                win = collections.Counter(self.s[lo:lo + span])
                got = sum(min(c, win[w]) for w, c in want.items())
                out[lo] = max(out.get(lo, 0), got / len(q))
        return sorted(((c, lo) for lo, c in out.items()), key=lambda x: x[1])

    def find(self, query):
        return max(self.windows(query), default=(0.0, -1))

    def snippet(self, start, n=30):
        return " ".join(self.w[start:start + n]) if start >= 0 else ""


def euclid_numbering(t):
    """The numeral 47 (XLVII, as OCR reads it) near an enunciation of I.47."""
    n = len(words(ENUN["I.47"]))
    for c, i in t.windows(ENUN["I.47"]):
        if c >= 0.8:
            head = t.w[max(0, i - 12):i + n]
            if any(re.fullmatch(r"47|xlv[il1u]{0,2}", w) for w in head):
                return True
    return False


# Each kept paper's year (README.md in the domain folder), keyed as in items.csv.
PAPERS = {("ONT-2C", "1873 (a)"): 1873, ("ONT-2C", "1873 (b)"): 1873, ("ONT-2C", "1874"): 1874,
          ("ONT-2C", "1875"): 1875, ("CSC-FA", "1873-05"): 1873, ("CSC-FA", "1873-08"): 1873,
          ("CSC-FA", "1874-01"): 1874, ("COP-2C", "1888-12 Pupils'"): 1888,
          ("COP-2C", "1889-12 Certificate"): 1889}


def candidates(corpus):
    rows = {}
    for name in ("results_ab.tsv", "results_c.tsv"):
        for line in open(os.path.join(HERE, name)):
            ident, year, title = (line.rstrip("\n").split("\t") + ["", ""])[:3]
            if re.search(r"euclid", title, re.I) and year.isdigit() and int(year) <= max(PAPERS.values()):
                rows[ident] = (int(year), title)
    out, dropped = {}, []
    for ident, (year, title) in sorted(rows.items()):
        p = os.path.join(corpus, ident + ".txt")
        if not os.path.exists(p):
            dropped.append((ident, "no OCR"))
            continue
        t = Text(p)
        if max(t.find(ENUN["I.1"])[0], t.find(ENUN["I.47"])[0]) < 0.7:
            dropped.append((ident, "neither I.1 nor I.47 found"))
        else:
            out[ident] = (year, title, t)
    return out, dropped


def cop_corollary_to_I13(t):
    """The 1888 paper asks for I.13 "and its corollaries", so an admissible
    edition prints a corollary to I.13. Excluded without reading only when the
    enunciations of I.13 and of the next I.14 are both found and nothing that
    OCR could make of "Cor." lies between them; every other edition is read."""
    w13 = [i for c, i in t.windows(ENUN["I.13"]) if c >= 0.8]
    w14 = [i for c, i in t.windows(ENUN["I.14"]) if c >= 0.8]
    half = len(words(ENUN["I.14"]))
    seen = False
    for i in w13:
        nxt = [j for j in w14 if i + 60 < j < i + 600]
        if not nxt:
            continue
        seen = True
        if any(re.match(r"c[o0][rbaeu]", w) for w in t.w[i + 20:nxt[0] + half]):
            return "flag"
    return "fail" if seen else "flag"


def ont_axiom_12(t):
    """The edition prints the parallels axiom as its 12th axiom (the 1873 (b)
    paper quotes "Euclid's 12th Axiom: 'If a straight line meet two straight
    lines...'"). The numeral is read as OCR gives it: 12, I2, l2, XII, XIl, Xn.
    An edition where this is not found is read."""
    return "pass" if re.search(r"(?<![a-z0-9])(12|[il]2|xii|xil|xn)\W{1,12}if\s+a\s+straight\s+line\s+meets?\s+two\s+straight\s+lines",
                               t.raw.lower()) else "flag"


def edition_test(t):
    """An edition of Book I in Euclid's numbering: I.1 and I.47 found, with the
    numeral 47 by I.47. Anything short of that is flagged and read."""
    ok = t.find(ENUN["I.1"])[0] >= 0.8 and t.find(ENUN["I.47"])[0] >= 0.8 and euclid_numbering(t)
    return "pass" if ok else "flag"


TESTS = {"edition": edition_test, "ONT-2C": ont_axiom_12, "CSC-FA": None, "COP-2C": cop_corollary_to_I13}


def by_hand():
    eds, parts_ = {}, {}
    p = os.path.join(HERE, "by_hand.tsv")
    for line in open(p) if os.path.exists(p) else []:
        if line.startswith("#") or not line.strip():
            continue
        f = line.rstrip("\n").split("\t")
        if f[0] == "edition":          # edition, id, publisher, admit|exclude, reason
            eds[(f[1], f[2])] = (f[3], f[4])
        elif f[0] == "part":           # part, part key, id or *, match|differs, note
            parts_[(f[1], f[2])] = (f[3], f[4])
    return eds, parts_


def terms_asked(text):
    s = re.sub(r"^.*?\b(define|distinguish between|distinguish|what (?:is|are)|when is|name and define)\s+(the terms\s+|the various\s+)?", "", text.lower())
    s = re.sub(r"\b(said to be|to another|from an?|which are|in all respects)\b.*?(,|$)", r"\2", s)
    parts_ = re.split(r",|\band\b|\bor\b|;|\?|\.", s)
    out = []
    for a in parts_:
        a = re.sub(r"\b(a|an|the|one|straight line)\b", " ", a)
        a = re.sub(r"[^a-z -]", "", a).strip()
        if a:
            out.append(a.split()[-1])
    return out


def kind(r):
    ref = r["ref"]
    if re.fullmatch(r"I\.\d+", ref) and not re.search(r"converse|in which|enunciate the proposition", r["text"], re.I):
        return "prop"
    if re.match(r"(H4 \(b\)|meaning of terms|Defs?\.|H4 \(a\) and \(b\)|H4 \(a\): the definitions|H4 \(a\): Simson, N\.B\.)", ref):
        return "meaning"
    return "hand"


def main(corpus):
    eds, dropped = candidates(corpus)
    hand_ed, hand_part = by_hand()
    adm = collections.defaultdict(list)
    flagged = []
    with open(os.path.join(HERE, "editions.tsv"), "w") as fh:
        fh.write("identifier\tyear\ttitle\t" + "\t".join(TESTS) + "\n")
        for ident, (year, title, t) in eds.items():
            row = [ident, str(year), " ".join(title.split())[:90]]
            is_ed = None
            for pub, test in TESTS.items():
                if pub == "edition":
                    verdict = hand_ed.get((ident, "edition"))
                    res = test(t)
                    if verdict:
                        is_ed, cell = verdict[0] == "admit", f"{verdict[0]} (read): {verdict[1]}"
                    elif res == "flag":
                        is_ed, cell = False, "flagged, not yet read"
                        flagged.append((ident, pub))
                    else:
                        is_ed, cell = True, "edition"
                    row.append(cell)
                    continue
                if not is_ed:
                    row.append("")
                    continue
                applies = any(year <= y for (p, _), y in PAPERS.items() if p == pub)
                res = "pass" if test is None else test(t)
                verdict = hand_ed.get((ident, pub))
                if not applies:
                    ok, cell = False, "after the papers"
                elif verdict:
                    ok, cell = verdict[0] == "admit", f"{verdict[0]} (read): {verdict[1]}"
                elif res == "flag":
                    ok, cell = False, "flagged, not yet read"
                    flagged.append((ident, pub))
                else:
                    ok, cell = res == "pass", "admit" if res == "pass" else "exclude (test)"
                row.append(cell)
                for (p, paper), y in PAPERS.items():
                    if p == pub and ok and year <= y:
                        adm[(p, paper)].append(ident)
            fh.write("\t".join(row) + "\n")
        for ident, why in dropped:
            fh.write(f"{ident}\t\t(left out: {why})\t\t\t\t\n")
    open_, differs = [], []
    with open(os.path.join(HERE, "matches.tsv"), "w") as fh:
        fh.write("part\tedition\tresult\tcoverage\twindow\n")
        for r in csv.DictReader(open(os.path.join(DOM, "items.csv"))):
            if r["class"] != "R":
                continue
            key = f"{r['source']} {r['year']} {r['item']}{r['part']}"
            k = kind(r)
            for ident in adm[(r["source"], r["year"])]:
                t = eds[ident][2]
                h = hand_part.get((key, ident)) or hand_part.get((key, "*"))
                if h:
                    fh.write(f"{key}\t{ident}\t{h[0]} (read)\t\t{h[1]}\n")
                    if h[0] != "match":
                        differs.append((key, ident, h[1]))
                    continue
                if k == "prop":
                    cov, i = t.find(r["text"])
                    res = "match" if cov >= 0.8 else "not found"
                    fh.write(f"{key}\t{ident}\t{res}\t{cov:.2f}\t{t.snippet(i)}\n")
                elif k == "meaning":
                    missing = [x for x in terms_asked(r["text"]) if x[:5] not in t.pos]
                    res = "H4 (b): terms used" if not missing else "term not found: " + ", ".join(missing)
                    fh.write(f"{key}\t{ident}\t{res}\t\t\n")
                else:
                    res = "to read"
                    fh.write(f"{key}\t{ident}\t{res}\t\t\n")
                if not (res == "match" or res.startswith("H4 (b)")):
                    open_.append((key, ident, res))
    print(f"{len(eds)} editions of Book I in the stored search ({len(dropped)} titles naming Euclid left out); "
          "admissible per paper: " + "; ".join(f"{p} {y}: {len(adm[(p, y)])}" for (p, y) in PAPERS))
    print(f"{len(flagged)} flagged editions not yet read; {len(open_)} part-edition pairs open")
    for x in flagged:
        print("  flagged:", *x)
    for x in open_:
        print("  open:", *x)
    # a read 'differs' is decided: the part is not reproducing (H4: one admissible
    # edition without a match makes it using or new), so its class must be N
    rows = {f"{r['source']} {r['year']} {r['item']}{r['part']}": r["class"]
            for r in csv.DictReader(open(os.path.join(DOM, "items.csv")))}
    print(f"{len({k for k, _, _ in differs})} parts differ in some admissible edition and are N:")
    for k in sorted({k for k, _, _ in differs}):
        print("  N:", k, "|", "; ".join(i for kk, i, _ in differs if kk == k),
              "" if rows.get(k) == "N" else "<- still classed " + rows.get(k, "?"))
    return not (open_ or flagged or any(rows.get(k) != "N" for k, _, _ in differs))


if __name__ == "__main__":
    sys.exit(0 if main(sys.argv[1]) else 1)
