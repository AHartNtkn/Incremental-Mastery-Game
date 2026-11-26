"""Menus at inference sites (note 54 C1-C3; note 15 §7.12 item 3, §7.15 item 13).

    python3 content/euclid-book1/procedure/tools/menus.py [problem ids]

For each step of a trace that applies a taught production (an inference, a
recognition of the figure, or a construction cited as a tool; not a base
gesture, a figure-case decision or a supposition), find the menu: the
productions of the family's declared palette that have a binding on what
is accessible at that point and conclude a statement of the same kind as
the step. Where the menu holds a rival, the step gets `pick: {goal, menu}`.

Kinds. A fact's kind is its relation with the types of its terms (`=:a`
an equality of angles, `>:s` of straight lines, `par`, `sq` ...). The
step's goal is the set of kinds of the facts of its result that later steps
use (all of them for the last step). A card concludes a statement of the
same kind when its result's kinds include every goal kind.

Bindings. A production is tried on tuples of accessible values of the types
its inputs take: points (distinct), drawn objects, and facts of the kinds
that position has. Input types and the kinds a production can conclude are
read off its uses in the bank, or given in EXTRA for productions the bank
never uses; the axioms (ax.*) can conclude any kind. A proposition about a
triangle is tried on its facts and receives its vertices as the step
builder supplies them. What is accessible only grows within a scope, so a
production found at one site is on the menu at every later site of the
scope with the same goal. A production is excluded from a menu only by
trying every tuple. Tuples are tried lazily (see `search`): a run that
fails before reading an input settles every tuple that agrees on what it
read, which is exact. When a search passes LIMIT runs without a binding,
the menu is marked incomplete (note 54 C3): the pick still stands, and the
menu must be completed before the choice's gate is realized.
"""
import itertools
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from trace import P  # noqa: E402

LIMIT = 200_000
CTX = {}

# productions the bank does not use: input types and conclusion kinds, from their docstrings
EXTRA = {
    "I.18": ([("fact", {">:s"})], [{">:a"}]),
    "I.48": ([("fact", {"=:S"})], [{"=:a"}]),
    "I.28.ext": ([("fact", {"=:a"})] + [("pt", None)] * 7, [{"par"}]),
    "I.32.ext": ([("pt", None)] * 4, [{"=:a"}]),
    "I.35": ([("fact", {"=:s"}), ("fact", {"par"}), ("fact", {"pg", "rect"}), ("fact", {"pg", "rect"})]
             + [("pt", None)] * 8, [{"=:q"}]),
    "I.40": ([("fact", {"=:t"})] + [("pt", None)] * 4, [{"par"}]),
    "ax.subtract_unequal": ([("fact", None), ("fact", None)], None),
    "ax.whole_part_ang": ([("pt", None)] * 4, [{">:a"}]),
    "ax.whole_part_seg": ([("pt", None)] * 3, [{">:s"}]),
}


def term_type(t):
    return "a" if t == "R" else t.split(":")[0]


def fact_kind(f):
    if not P.is_fact(f):
        return None
    k = f[0]
    if k in ("=", ">"):
        return k + ":" + "".join(sorted({term_type(t) for side in f[1:] for t in side}))
    if k == "not":
        return "not:" + str(fact_kind(f[1]))
    return k


def kinds_of(v):
    return frozenset({fact_kind(f) for f in P.facts_of(v)} - {None})


def value_type(v):
    if P.is_point(v):
        return "pt"
    if isinstance(v, dict) and not v.get("facts"):
        return "obj"
    if P.is_fact(v) or (isinstance(v, list) and v and P.is_fact(v[0])):
        return "fact"
    return None


def walk(steps, givens, res=None, args=None, fig=None, scope=0):
    """Yield (step, input values, scope id) through a trace, scopes included."""
    res = {} if res is None else res
    for st in steps:
        vals = []
        for ref in st["inputs"]:
            ref, _, comp = str(ref).partition("#")
            kind, _, name = ref.partition(":")
            v = {"given": lambda: givens[name], "step": lambda: res[name],
                 "arg": lambda: args[int(name)], "fig": lambda: fig[name]}[kind]()
            if comp:
                v = P.facts_of(v)[int(comp)]
            vals.append(v)
        if st.get("kind") == "suppose":
            CTX[id(st)] = (st["figure"], [st["supposed"]] + vals)
            yield from walk(st["expansion"], givens, {}, [st["supposed"]] + vals, st["figure"], scope=id(st))
        else:
            yield st, vals, scope
        res[st["id"]] = st["result"]


def learn(bank):
    """Input types and conclusion kinds of each production, from its uses."""
    sigs, concl = {}, {}
    for q in bank:
        for t in q["traces"]:
            for st, vals, _ in walk(t["steps"], q["givens"]):
                prod = P.PRODUCTIONS[st["rule"]]
                if "triangles" in prod:
                    vals = vals[:prod["triangles"][0]]
                sig = [(value_type(v), set(kinds_of(v)) if value_type(v) == "fact" else None) for v in vals]
                key = tuple(x[0] for x in sig)
                old = sigs.setdefault(st["rule"], {}).get(key)
                if old:
                    for i, (a, b) in enumerate(sig):
                        if b is not None:
                            old[i] = (a, old[i][1] | b)
                else:
                    sigs[st["rule"]][key] = sig
                concl.setdefault(st["rule"], set()).add(kinds_of(st["result"]))
    sigs = {r: list(v.values()) for r, v in sigs.items()}
    for r, (s, k) in EXTRA.items():
        sigs.setdefault(r, [s])
        if k is not None:
            concl.setdefault(r, set()).update(frozenset(x) for x in k)
    for r in list(concl):
        if r.startswith("ax."):
            concl[r] = None          # an axiom concludes whatever kind its premises have
    for r in sigs:
        concl.setdefault(r, None if r.startswith("ax.") else set())
    return sigs, concl


def try_rule(rule, vals, points):
    prod = P.PRODUCTIONS[rule]
    if "triangles" in prod and len(vals) == prod["triangles"][0]:
        tris = prod["triangles"][1](vals)
        vals = list(vals) + [points[c] for tr in tris for c in tr]
    if "run" in prod:
        return prod["run"](vals)
    if rule in P.WANT:
        _, facts = P.WANT[rule](vals, "Z")
        return {"facts": facts}
    return None


class NeedPoint(BaseException):
    """Raised when a production reads an input position not yet bound."""


def _need(self, *_a, **_k):
    raise NeedPoint(self.i)


class Hole(dict):
    """An unbound point position. Reading anything of it, or comparing it, raises
    NeedPoint, so a production run on a partial tuple either reads only bound
    positions (and then behaves as it would on every completion) or names the
    position it needs next."""
    def __init__(self, i):
        super().__init__()
        self.i = i
    __getitem__ = __contains__ = __iter__ = __len__ = get = keys = items = values = _need
    __eq__ = __ne__ = __hash__ = __bool__ = _need


class FactHole(list):
    """An unbound fact position, as Hole."""
    def __init__(self, i):
        super().__init__()
        self.i = i
    __getitem__ = __contains__ = __iter__ = __len__ = __reversed__ = index = count = _need
    __eq__ = __ne__ = __lt__ = __le__ = __gt__ = __ge__ = __hash__ = __bool__ = _need


def search(rule, sig, a, goal, budget):
    """Is there a tuple on which `rule` concludes every kind in goal? Returns
    (True, used) when found, (False, used) when every tuple was tried, and
    (None, used) when the budget ran out first.

    Points and facts are bound lazily: the production is run with holes in
    those positions, and a position is branched on only when the run reads it.
    A run that fails or returns before reading a hole has the same outcome for
    every way of filling the holes, so the subtree is settled by that one run.
    This is exact: a hole raises a BaseException, which no production catches,
    on every read and every comparison."""
    fact_pos = [i for i, (t, _) in enumerate(sig) if t == "fact"]
    obj_pos = [i for i, (t, _) in enumerate(sig) if t == "obj"]
    pools = {i: [f for f in a["fact"] if sig[i][1] is None or fact_kind(f) in sig[i][1]] for i in fact_pos}
    pt_pos = {i for i, (t, _) in enumerate(sig) if t == "pt"}
    opools = [a["obj"] for _ in obj_pos]
    used = [0]
    pts = sorted(a["pt"].values(), key=lambda p: p["pt"])

    def run(tup):
        used[0] += 1
        if used[0] > budget:
            raise TimeoutError
        try:
            res = try_rule(rule, tup, a["pt"])
            return res is not None and goal <= kinds_of(res)
        except NeedPoint as e:
            i = e.args[0]
            if i in pt_pos:
                taken = {id(v) for k, v in enumerate(tup) if k in pt_pos and not isinstance(v, Hole)}
                cands = [p for p in pts if id(p) not in taken]
            else:
                cands = pools[i]
            for c in cands:
                t2 = list(tup)
                t2[i] = c
                if run(t2):
                    return True
            return False
        except Exception:
            return False

    try:
        for os_ in itertools.product(*opools):
            tup = [None] * len(sig)
            for i, v in zip(obj_pos, os_):
                tup[i] = v
            for i in fact_pos:
                tup[i] = FactHole(i)
            for i in pt_pos:
                tup[i] = Hole(i)
            if run(tup):
                return True, used[0]
    except TimeoutError:
        return None, used[0]
    return False, used[0]


def menus_for_trace(steps, givens, palette, sigs, concl):
    used = {}
    flat = list(walk(steps, givens))
    for st, _, _ in flat:
        for ref in st["inputs"]:
            ref, _, comp = str(ref).partition("#")
            if ref.startswith("step:"):
                used.setdefault(ref[5:], set()).add(int(comp) if comp else None)
    acc = {}
    known = {}                   # (rule, scope, goal) -> True once a binding is found
    n_inc = 0
    for i, (st, vals, scope) in enumerate(flat):
        a = acc.get(scope)
        if a is None:
            a = acc[scope] = {"pt": {}, "obj": [], "fact": []}
            src = givens.items() if scope == 0 else list(CTX[scope][0].items()) + [(None, v) for v in CTX[scope][1]]
            for _, v in src:
                t = value_type(v)
                if t == "pt":
                    a["pt"][v["pt"]] = v
                elif t == "obj":
                    a["obj"].append(v)
                elif t == "fact":
                    a["fact"].extend(f for f in P.facts_of(v) if f not in a["fact"])
        rule = st["rule"]
        st.pop("pick", None)
        taught = (rule not in P.BASE and st.get("kind") != "decision"
                  and P.PRODUCTIONS[rule]["role"] in ("infer", "recognize", "execute"))
        if taught:
            r = st["result"]
            fs = P.facts_of(r)
            u = {None} if st is flat[-1][0] else used.get(st["id"], {None})
            goal = kinds_of(r) if None in u else frozenset(fact_kind(fs[k]) for k in u if k < len(fs))
            menu, incomplete = {rule}, False
            for other in sorted(palette - {rule}):
                if other not in sigs:
                    continue
                if concl.get(other) is not None and not any(goal <= k for k in concl[other]):
                    continue
                if known.get((other, scope, goal)):
                    menu.add(other)
                    continue
                verdict = False
                for sig in sigs[other]:
                    ok, _ = search(other, sig, a, goal, LIMIT)
                    if ok:
                        verdict = True
                        break
                    if ok is None:
                        verdict = None
                if verdict:
                    known[(other, scope, goal)] = True
                    menu.add(other)
                elif verdict is None:
                    incomplete = True
            if len(menu) >= 2 or incomplete:
                st["pick"] = {"goal": "+".join(sorted(goal)), "menu": sorted(menu)}
                if incomplete:
                    st["pick"]["complete"] = False
                    n_inc += 1
        r = st["result"]
        if P.is_point(r):
            a["pt"][r["pt"]] = {k: r[k] for k in ("pt", "at")}
        elif value_type(r) == "obj":
            a["obj"].append(r)
        a["fact"].extend(f for f in P.facts_of(r) if f not in a["fact"])
    return n_inc


def main(ids=None):
    proc = HERE.parent
    fams = {f["id"]: f for f in json.loads((proc / "domain" / "families.json").read_text())}
    files = sorted((proc / "bank").glob("*.json"))
    bank = [json.loads(f.read_text()) for f in files]
    sigs, concl = learn([q for q in bank if not q["id"].startswith("anchor.")])
    for q in bank:
        if (ids and q["id"] not in ids) or q["id"].startswith("anchor."):
            continue
        fam = fams[q["family"]]
        mask = set(fam["palette"]["mask"])
        palette = {r for r, p in P.PRODUCTIONS.items() if r not in P.BASE and r not in mask
                   and p["role"] in ("infer", "recognize", "execute") and not r.startswith("rec.")}
        inc = sum(menus_for_trace(t["steps"], q["givens"], palette, sigs, concl) for t in q["traces"])
        (proc / "bank" / f"{q['id']}.json").write_text(json.dumps(q, indent=1, ensure_ascii=False) + "\n")
        n = sum(1 for t in q["traces"] for st, _, _ in walk(t["steps"], q["givens"]) if "pick" in st)
        print(f"{q['id']}: {n} picks{', %d with an incomplete menu' % inc if inc else ''}", flush=True)


if __name__ == "__main__":
    main(sys.argv[1:] or None)
