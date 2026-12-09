"""Find the collected problems that give and ask a result, whatever letters they use.

    python3 content/euclid-book1/procedure/job2/find.py "<what is given>" "<what is asked>" [n]
    python3 content/euclid-book1/procedure/job2/find.py --common [k]

--common lists every collected problem with at least k solutions (default 2), one line each. The results
solutions cite most, Euclid's own propositions among them, are printed by many sources, so they are in this
list; read it once before dividing and look a cited result up in it first.

Job 2 looks up the collected problem a group of steps answers. collected.json writes each problem with its
figure's letters ("a triangle ABC with AB equal to AC" / "angle ABC equal to angle ACB"), so a search by
wording or by the letters a solution uses misses it. This ranks every collected problem by how much of its
gives and asks matches the query once letters are set aside: each run of capitals is one token, and words
are weighted by how rare they are among the collected problems (tf-idf, cosine). It prints the best n
(default 12) with their solution counts; deciding which, if any, gives and asks the same thing is the reader's.

Euclid's propositions are collected as statements about a lettered figure ("straight lines AB and CD cutting
at E" / "angle AEC equal to angle DEB"), so a query in a result's usual name ("vertical angles are equal")
shares few words with them. Write the query as such a statement, in letters, as well as in plain words, and
where both miss, grep collected.json for a word the statement must use before reporting the result missing.
"""
import json
import math
import pathlib
import re
import sys
from collections import Counter

STOP = set("a an the of to and or in on at by is are be its it their them that this which with from as for".split())


def tokens(s):
    s = re.sub(r"\b[A-Z][A-Z0-9'′]*\b", " L ", s)
    out = []
    for w in re.findall(r"[a-zA-Z]+", s.lower()):
        if w in STOP:
            continue
        out.append(stem(w))
    return out


def stem(w):
    """One form per word: bisect, bisects, bisected, bisecting and bisection all become bisect."""
    for suf, rep in (("ies", "y"), ("ied", "y"), ("ing", ""), ("ion", ""), ("ed", ""), ("es", ""), ("s", "")):
        if w.endswith(suf) and len(w) > len(suf) + 3:
            w = w[: -len(suf)] + rep
            if rep == "" and len(w) > 3 and w[-1] == w[-2] and w[-1] not in "ls":
                w = w[:-1]  # cutting -> cut
            break
    return w


def vec(toks, idf):
    c = Counter(toks)
    v = {t: n * idf.get(t, 0.0) for t, n in c.items()}
    norm = math.sqrt(sum(x * x for x in v.values())) or 1.0
    return {t: x / norm for t, x in v.items()}


def main():
    if len(sys.argv) >= 2 and sys.argv[1] == "--common":
        k = int(sys.argv[2]) if len(sys.argv) > 2 else 2
        coll = json.loads((pathlib.Path(__file__).resolve().parent.parent / "domain/collect/collected.json").read_text())
        for p in sorted(coll, key=lambda p: -len(p["solutions"])):
            if len(p["solutions"]) >= k:
                print(f"{p['id']} | " + "; ".join(p["gives"].values()) + " | asks: " + p["asks"])
        return
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    gives, asks = sys.argv[1], sys.argv[2]
    n = int(sys.argv[3]) if len(sys.argv) > 3 else 12
    coll = json.loads((pathlib.Path(__file__).resolve().parent.parent / "domain/collect/collected.json").read_text())
    docs = [(p, tokens(" ".join(p["gives"].values())), tokens(p["asks"])) for p in coll]
    # one problem's gives may hold just the letters the query has none of: a lettered query and a plain one
    # are both fair, so try writing each result both ways (see the docstring)
    df = Counter(t for _, g, a in docs for t in set(g + a))
    idf = {t: math.log(len(docs) / d) for t, d in df.items()}
    qg, qa = vec(tokens(gives), idf), vec(tokens(asks), idf)
    scored = []
    for p, g, a in docs:
        vg = vec(g, idf)
        # a problem that asks several things matches a query on any one of them: best clause, or the whole
        parts = [a] + [tokens(c) for c in p["asks"].split(";") if c.strip()]
        sa = max(sum(qa.get(t, 0) * x for t, x in vec(c, idf).items()) for c in parts)
        s = sum(qg.get(t, 0) * x for t, x in vg.items()) + 2 * sa
        scored.append((s, p))
    scored.sort(key=lambda x: -x[0])
    for s, p in scored[:n]:
        print(f"{p['id']}  ({len(p['solutions'])} solutions, score {s:.2f})")
        print("   gives:", "; ".join(f"{k}: {v}" for k, v in p["gives"].items()))
        print("   asks: ", p["asks"])


if __name__ == "__main__":
    try:
        main()
    except BrokenPipeError:
        pass
