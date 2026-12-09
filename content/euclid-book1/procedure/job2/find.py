"""Find the collected problems that give and ask a result, whatever letters they use.

    python3 content/euclid-book1/procedure/job2/find.py "<what is given>" "<what is asked>" [n]

Job 2 looks up the collected problem a group of steps answers. collected.json writes each problem with its
figure's letters ("a triangle ABC with AB equal to AC" / "angle ABC equal to angle ACB"), so a search by
wording or by the letters a solution uses misses it. This ranks every collected problem by how much of its
gives and asks matches the query once letters are set aside: each run of capitals is one token, and words
are weighted by how rare they are among the collected problems (tf-idf, cosine). It prints the best n
(default 12) with their solution counts; deciding which, if any, gives and asks the same thing is the reader's.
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
        for suf in ("ies", "es", "s"):
            if w.endswith(suf) and len(w) > len(suf) + 2:
                w = w[: -len(suf)] + ("y" if suf == "ies" else "")
                break
        out.append(w)
    return out


def vec(toks, idf):
    c = Counter(toks)
    v = {t: n * idf.get(t, 0.0) for t, n in c.items()}
    norm = math.sqrt(sum(x * x for x in v.values())) or 1.0
    return {t: x / norm for t, x in v.items()}


def main():
    gives, asks = sys.argv[1], sys.argv[2]
    n = int(sys.argv[3]) if len(sys.argv) > 3 else 12
    coll = json.loads((pathlib.Path(__file__).resolve().parent.parent / "domain/collect/collected.json").read_text())
    docs = [(p, tokens(" ".join(p["gives"].values())), tokens(p["asks"])) for p in coll]
    df = Counter(t for _, g, a in docs for t in set(g + a))
    idf = {t: math.log(len(docs) / d) for t, d in df.items()}
    qg, qa = vec(tokens(gives), idf), vec(tokens(asks), idf)
    scored = []
    for p, g, a in docs:
        vg, va = vec(g, idf), vec(a, idf)
        s = sum(qg.get(t, 0) * x for t, x in vg.items()) + 2 * sum(qa.get(t, 0) * x for t, x in va.items())
        scored.append((s, p))
    scored.sort(key=lambda x: -x[0])
    for s, p in scored[:n]:
        print(f"{p['id']}  ({len(p['solutions'])} solutions, score {s:.2f})")
        print("   gives:", "; ".join(f"{k}: {v}" for k, v in p["gives"].items()))
        print("   asks: ", p["asks"])


if __name__ == "__main__":
    main()
