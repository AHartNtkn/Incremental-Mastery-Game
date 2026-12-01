"""Book I's count of legal groups (tools/bindings.py count) against an enumeration that reads the
published convention directly (TRANSLATE.md §1: every ordered tuple of visible carriers of the ports'
sorts, a carrier appended any number of times, a `*` run reaching the display's carriers of its sort),
on the stored traces' small displays. The enumeration lists every word and asks whether some signature
parses it; it shares only the parser with count."""
import glob
import itertools
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import bindings as BI  # noqa: E402

BANK = sorted(glob.glob(str(HERE.parent / "bank" / "*.json")))


def enumerate_groups(rule, vals):
    sorts = [BI.sorted_(v) for v in vals]
    reach = {s: sum(1 for x in sorts if any(t == s for t, _ in x)) for x in sorts for s, _ in x}

    def top(tk):
        return tk[3] if tk[3] is not None else reach.get(tk[0], 0)

    longest = max([sum(top(tk) for tk in sig) for sig in BI._sigs(rule)] or [0])
    n = 0
    for k in range(1, longest + 1):
        for w in itertools.product(range(len(vals)), repeat=k):
            ws = [vals[i] for i in w]
            n += any(all(tk[3] is not None or len(r) <= top(tk) for tk, r in zip(toks, runs))
                     for toks, runs in BI._parses(rule, ws))
    return n


def small_contexts(limit=40):
    out = []
    for f in BANK:
        q = json.load(open(f))
        for rows in BI.displays(q):
            for st, _, disp in rows:
                rule = st["rule"]
                vals = [v for _, v in disp]
                if not BI._sigs(rule) or len(vals) > 6:
                    continue
                sorts = [BI.sorted_(v) for v in vals]
                reach = {s: sum(1 for x in sorts if any(t == s for t, _ in x)) for x in sorts for s, _ in x}
                if max(sum(tk[3] if tk[3] is not None else reach.get(tk[0], 0) for tk in sig) for sig in BI._sigs(rule)) > 6:
                    continue
                out.append((rule, vals))
                if len(out) == limit:
                    return out
    return out


def test_count_is_the_convention_s_words():
    cases = small_contexts()
    assert cases
    for rule, vals in cases:
        assert BI.count(rule, [BI.sorted_(v) for v in vals], law="H*") == enumerate_groups(rule, vals), rule


def test_a_star_run_counts_every_ordered_run():
    # g.state takes `fact*`: with two fact carriers and a bare point, its groups are the runs of one or
    # two facts in order with repeats, 2 + 4, not one group of every fact at once
    fact, pt = [["fact", "par"]], [["pt", None]]
    assert BI.count("g.state", [fact, fact, pt], law="H*") == 6


def test_a_carrier_in_two_sorts_is_counted_once_per_word():
    # a point made with a fact is a pt and a fact: at a one-port signature for each, the word of that
    # carrier is one group, however many signatures parse it
    both = [["pt", None], ["fact", "par"]]
    for r in ("g.point", "I.13", "ax.common", "rec.on_line"):
        sigs = BI._sigs(r)
        ones = [s for s in sigs if len(s) == 1 and s[0][3] == 1]
        if len(ones) > 1:
            assert BI.count(r, [both], law="H*") <= 1


def test_the_own_binding_decodes():
    for f in BANK[:30]:
        q = json.load(open(f))
        for (t, sid), a in BI.annotate(q, [t["steps"] for t in q["traces"]]).items():
            st, vals = a["accept"][0]
            if BI._sigs(st["rule"]):
                assert BI.decodes(st["rule"], a["own"], vals, "H*"), (q["id"], sid)
