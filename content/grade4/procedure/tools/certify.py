"""P step 4, Translate: the parameter certificates (note 15 §7.18 rule 12; resolution of problem 38 §6).

A family's declared parameter set Θ is the support of its draw: every instance its generator can
produce, over the values its declared parameters take where they are arguments of the draw. This
file enumerates that support exactly, by running the draw with a branching random source that
visits every sequence of choices (randint, choice, sample, shuffle; random() takes one value below
and one above every threshold in (0, 1)). For every instance it

  - writes the worked solutions (every step is step-checked as it is written, tools/teacher.py),
  - checks each answer with the family's checker,
  - computes, for every step, the responses each candidate template could give there (the same
    counts as tools/translate.py) and keeps the least evidence per step type and template, and the
    largest whole-number result per step type (the number board must reach it).

An instance where the solver fails, a checker rejects the worked answer, or the checker accepts every
perturbation of it (a checker that cannot tell a wrong answer) is an outstanding obligation, and the family
is not certified. A template with e ≤ 0 at some commit is not a failure of the family: rule 8 discards that
template for the step type, and the least e recorded here does exactly that in translation.json. Whether
each admitted route matches a source method, both ways, is checked by replay on the built interfaces
(gates G10 and G16), at every parameter value recorded here. Families whose support is too large to
enumerate are certified by the symbolic proofs in content/grade4/proofs/ instead (listed in
SYMBOLIC below); this file reports them as such and never certifies them by sampling.

Run from content/grade4/procedure:
    python3 tools/certify.py [--limit N] [--no-dedupe] [family ...]   (writes certificates/<family>.json)
"""
import collections, csv, hashlib, inspect, itertools, json, math, multiprocessing as mp, pathlib, sys, time

HERE = pathlib.Path(__file__).resolve().parent
PROC = HERE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(PROC))
import catalog as C          # noqa: E402
import productions as P      # noqa: E402
import translate as TR       # noqa: E402
import chart as CH           # noqa: E402
sys.path.insert(0, str(PROC.parents[2] / "procedure"))
import resume                # noqa: E402  (note 114: units kept while nothing they used changed)

OUT = PROC / "certificates"
LIMIT = 2_000_000            # choice paths enumerated per family before it is handed to a symbolic proof
# Families whose supports are enumerated in full past the default limit (proofs/README.md lists them);
# the limit is a bound on the run, not on Θ: the enumeration still visits every choice path.
LARGER = {"dec_compare_test": 8_000_000, "mixed_sum_test": 8_000_000, "add_missing": 40_000_000,
          "round_test": 40_000_000, "frac_sum_test": 40_000_000, "between_test": 300_000_000}


class TooBig(Exception):
    pass


class BranchRNG:
    """A random source that follows a given path of choice indices and records each choice's size."""
    def __init__(self, path):
        self.path, self.i, self.sizes = path, 0, []
        self.prob = 1.0       # the probability of this choice path: each choice is uniform over its options

    def _pick(self, n):
        if n <= 0:
            raise ValueError("empty choice")
        if self.i < len(self.path):
            k = self.path[self.i]
        else:
            k = 0
            self.path.append(0)
        self.sizes.append(n)
        self.prob /= n
        self.i += 1
        return k

    def randint(self, a, b):
        return a + self._pick(b - a + 1)

    def choice(self, seq):
        seq = list(seq)
        return seq[self._pick(len(seq))]

    def random(self):
        # a threshold on random() has no known probability on a choice path; draws use randint instead
        raise ValueError("a draw must not call random(): use randint, so every choice path has a known probability")

    def sample(self, pop, k):
        pop, out = list(pop), []
        for _ in range(k):
            out.append(pop.pop(self._pick(len(pop))))
        return out

    def shuffle(self, x):
        x[:] = self.sample(x, len(x))


def support(draw, kw, limit=LIMIT, with_prob=False):
    """Every instance the draw can return with these arguments, streamed (each choice path once); with
    with_prob, each with its choice path's probability (the draw's own distribution, before rejection)."""
    path, paths = [], 0
    while True:
        r = BranchRNG(path)
        g = draw(r, **kw)
        paths += 1
        if paths > limit:
            raise TooBig(paths)
        if g:
            yield (g, r.prob) if with_prob else g
        p = r.path[:len(r.sizes)]
        j = len(p) - 1
        while j >= 0 and p[j] + 1 >= r.sizes[j]:
            j -= 1
        if j < 0:
            return
        path = p[:j] + [p[j] + 1]


def count_paths(draw, kw, limit=LIMIT):
    n = 0
    for _ in support(draw, kw, limit):
        n += 1
    return n


def draw_args(cls):
    """The draw's own keyword arguments (the family decorator wraps it)."""
    f = cls.draw
    for c in (f.__closure__ or []):
        v = c.cell_contents
        if callable(v) and getattr(v, "__name__", "") == "draw":
            f = v
    return [p for p in inspect.signature(f).parameters if p != "r"]


def grid(cls):
    """The parameter values Θ ranges over that are arguments of the draw: one draw per combination."""
    args = set(draw_args(cls))
    keys = [k for k in cls.params if k in args]
    vals = []
    for k in keys:
        v = cls.params[k]
        vals.append(list(v["values"]) if "values" in v else list(range(v["range"][0], v["range"][1] + 1)))
    return [dict(zip(keys, combo)) for combo in itertools.product(*vals)] or [{}]


def runs(vals):
    """A set of whole numbers as its maximal runs [[lo, hi], ...], ascending: how certificates store a
    result set, so a set like 200..1,999,998 stays one pair."""
    out = []
    for v in sorted(vals):
        if out and v == out[-1][1] + 1:
            out[-1][1] = v
        else:
            out.append([v, v])
    return out


def run_instance(fid, g):
    """Solve, check, and count. Returns (ok, why, per-(rule, template) least e, per-rule set of whole-number
    results, more): more holds each drag template's whole-number responses (note 78 rule 4), the inputs of
    each check type with whole-number results, and the chart tally (note 79 §2.2)."""
    cls = C.FAMILIES[fid]
    try:
        traces = [{"method": m, "steps": t.steps} for m, t in cls.solve_all(g)]
    except Exception as e:     # the worked solution cannot be written at this instance
        return False, f"solver: {type(e).__name__}: {e}", {}, {}, {}
    if not traces:
        return False, "no worked solution", {}, {}, {}
    chk = P.CHECKERS[cls.checker]
    for tr in traces:
        r = tr["steps"][-1]["result"]
        if not chk(g, {}, r):
            return False, f"checker rejects {r!r}", {}, {}, {}
        if all(_accepts(chk, g, w) for w in wrong(r)):
            return False, f"the checker accepts every perturbation of {r!r}", {}, {}, {}
    occ = TR.contexts_of([{"id": "x", "givens": g, "traces": traces}])
    unsampled = sorted(set(occ) - bank_types())
    if unsampled:
        # Σ_D is taken over the whole support (§7.3): a step type the support uses must be shown by a
        # sampled problem, or it has no unit and no template. The bank is extended by the generator
        # (§7.3 step 1; tools/extend.py), never the support narrowed.
        return False, "a step type no sampled problem shows: " + ", ".join(unsampled) + " (extend the bank: tools/extend.py)", {}, {}, {}
    least, top, resp, chk_in, inel, avail, unbound = {}, {}, {}, {}, {}, {}, {}
    for rule, os_ in occ.items():
        for c in TR.candidates(rule, os_):
            if len(c) == 4 and c[3].startswith(TR.BINDING_REFUSALS):
                inel.setdefault(f"{rule}|{c[1]}", c[3])    # the pick law fails at this instance (note 104 §6 step 5)
            if len(c) == 4 or c[2] is None:
                continue
            avail.setdefault(rule, set()).add(c[1])
            if c[1] != "tile-to-cell":       # its m is the family's tray, which the record sets (note 79 §2.1)
                least[(rule, c[1])] = TR.evidence(c[2])
            for _, ctx in os_:
                v = TR.response_values(rule, c[1], ctx)
                if v is not None:
                    resp.setdefault((rule, c[1]), set()).update(v)
        for c in TR._candidates(rule, os_):
            # the least e without the binding count (note 104's lemma: under it, e is at least this where m is
            # constant over Θ), which tools/prove.py's proofs state
            if len(c) == 3 and c[2] and c[1] != "tile-to-cell":
                unbound[(rule, c[1])] = TR.evidence(c[2])
        ints = {s["result"] for s, _ in os_ if TR._ints(s["result"])}
        if ints:
            top[rule] = ints           # the whole-number results this instance gives (note 78 §7.1: R_T)
            if "check" in P.PRODUCTIONS[rule]:
                chk_in[rule] = {json.dumps(ctx["inputs"], sort_keys=True, default=str) for _, ctx in os_}
    tally = CH.Tally()
    tally.add([tr["steps"] for tr in traces])      # one instance, all its worked solutions (note 101)
    return True, "", least, top, {"responses": resp, "check_inputs": chk_in, "chart": tally, "ineligible": inel,
                          "templates": {r: avail.get(r, set()) for r in occ}, "least_unbound": unbound}


_BANK_TYPES = None


def bank_types():
    """The step types of the sampled problems' stored worked solutions: the only ones with units."""
    global _BANK_TYPES
    if _BANK_TYPES is None:
        _BANK_TYPES = {s["rule"] for f in sorted((PROC / "bank").glob("*.json"))
                       for tr in json.loads(f.read_text()).get("traces", []) for s in tr["steps"]}
    return _BANK_TYPES


def _accepts(chk, g, w):
    try:
        return bool(chk(g, {}, w))
    except Exception:
        return False


def _work(args):
    fid, chunk = args
    out = []
    for g in chunk:
        out.append((g, run_instance(fid, g)))
    return out


def key(g):
    return json.dumps(g, sort_keys=True, default=str)


def digest(g):
    """A 128-bit digest of an instance: two instances share one with probability about 2^-128 per pair."""
    return hashlib.blake2b(key(g).encode(), digest_size=16).digest()


def floor6(e):
    """e to six places, never rounded up (a record must not overstate e)."""
    return math.floor(e * 1e6) / 1e6


def wrong(r):
    """Perturbations of an answer, at least one of which the checker must reject. A whole number is
    moved by one either way and also far off (ten times, plus one), since an answer chosen from a range
    has right neighbours."""
    if isinstance(r, bool):
        return [not r]
    if isinstance(r, int):
        return [r + 1, r - 1, 10 * r + 1]
    if isinstance(r, str):
        return [r + "0", "x" + r]
    if isinstance(r, list) and r:
        out = [r[:-1], r + [r[-1]]]
        if len(r) > 1:
            out.append([r[1], r[0], *r[2:]])
        out += [[*r[:i], v, *r[i + 1:]] for i, x in enumerate(r) for v in wrong(x)[:1]]
        return out
    return [None]


def instance(q):
    """A bank problem's instance of Θ: its givens, less a stated method (`plan`, note 72 rule 2), which
    restricts the admitted methods and is not a parameter of the draw."""
    return {k: v for k, v in q["givens"].items() if k != "plan"}


def bank_of(fid):
    """The family's sampled problems: the certificate must cover each (their givens are instances of Θ)."""
    out = {}
    for f in sorted((PROC / "bank").glob("*.json")):
        q = json.loads(f.read_text())
        if q.get("family") == fid:
            out[digest(instance(q))] = q["id"]
    return out


def range_of(vals, declared):
    """The values a given takes over Θ, in the form its declared range is written in."""
    nums = [v for v in vals if isinstance(v, (int, float)) and not isinstance(v, bool)]
    if "range" in declared and nums and len(nums) == len(vals):
        return {"range": [min(nums), max(nums)]}
    return {"values": sorted(vals, key=str)}


def instances(cls, limit=LIMIT, dedupe=True):
    """The support over the grid, each distinct instance once (a draw that ignores an argument, or two
    choice paths that give the same instance, count once). Without dedupe (a support too large to hold
    its hashes in memory) every choice path is run: an instance reached by two paths is checked twice,
    which changes the count and nothing else."""
    seen = set()
    for kw in grid(cls):
        for g in support(cls.draw, kw, limit):
            if not dedupe:
                yield g
                continue
            h = digest(g)
            if h not in seen:
                seen.add(h)
                yield g


def chunks(it, n):
    buf = []
    for x in it:
        buf.append(x)
        if len(buf) == n:
            yield buf
            buf = []
    if buf:
        yield buf


def certify(fid, procs=4, limit=LIMIT, dedupe=True):
    cls = C.FAMILIES[fid]
    for kw in grid(cls):            # refuse before solving anything when the support is too large
        for _ in support(cls.draw, kw, limit):
            pass
    least, top, results, fails, n = {}, {}, {}, [], 0
    resp, chk_in, tally, inel, tpls = {}, {}, CH.Tally(), {}, {}
    bank, seen_bank = bank_of(fid), set()
    seen_vals = {k: set() for k in cls.ranges}
    with mp.Pool(procs) as pool:
        for res in pool.imap_unordered(_work, ((fid, ch) for ch in chunks(instances(cls, limit, dedupe), 2000))):
            for g, (ok, why, le, tp, more) in res:
                n += 1
                h = digest(g)
                if h in bank:
                    seen_bank.add(h)
                for k in seen_vals:
                    v = g.get(k)
                    if isinstance(v, (int, float, str, bool)):
                        seen_vals[k].add(v)
                if not ok:
                    fails.append({"givens": g, "why": why})
                    continue
                for k, e in le.items():
                    if e < least.get(k, 2):
                        least[k] = e
                for k, v in tp.items():
                    top[k] = max(top.get(k, max(v)), max(v))
                    results.setdefault(k, set()).update(v)
                for k, v in more["responses"].items():
                    resp.setdefault(k, set()).update(v)
                for k, v in more["check_inputs"].items():
                    chk_in.setdefault(k, set()).update(v)
                for k, v in more["ineligible"].items():
                    inel.setdefault(k, {"reason": v, "givens": g})
                for r, v in more["templates"].items():
                    tpls[r] = tpls[r] & v if r in tpls else set(v)
                tally.merge(more["chart"])
    for h, qid in bank.items():
        if h not in seen_bank:
            fails.append({"why": f"the sampled problem {qid} is not an instance of Θ: the certificate does not cover it"})
    found = {k: range_of(v, cls.ranges[k]) for k, v in seen_vals.items() if v}
    def norm(d):
        return {k: (sorted(v, key=str) if k == "values" else list(v)) for k, v in d.items()}
    off = sorted(k for k in found if norm(found[k]) != norm(cls.ranges[k]))
    rec = {"family": fid, "theta": "the draw's support over " + (", ".join(grid(cls)[0]) or "its default arguments"),
           "grid": grid(cls), "instances": n, "distinct": dedupe, "failures": len(fails), "failed": fails[:20],
           "least_evidence": {f"{r}|{t}": floor6(e) for (r, t), e in sorted(least.items())},
           "largest_result": dict(sorted(top.items())),
           # each type's whole-number results over Θ, sorted: R_T (note 78 §7.1; decision "Template selection
           # counts only functional foils and sizes number boards to the type")
           "results": {k: runs(v) for k, v in sorted(results.items())},
           # each drag template's whole-number responses over Θ, and the distinct inputs of each check type
           # with whole-number results: the record ranks e over R_T from them (note 78 rule 4)
           "responses": {f"{r}|{t}": sorted(v) for (r, t), v in sorted(resp.items())},
           "check_inputs": {k: [json.loads(x) for x in sorted(v)] for k, v in sorted(chk_in.items())},
           # each (type, template) whose pick law fails at some instance of Θ, with the first such instance:
           # no ports law on a mixed signature, or a binding that is not a legal ordered group under (H), so
           # the pick does not decode to the step's inputs (rule 7(a); note 104 §6 step 5)
           "ineligible": dict(sorted(inel.items())),
           # each step type the support uses, with the templates that can commit it at every instance where it
           # occurs: one template per step type serves every occurrence (rule 7(d)), over the whole of Θ
           "templates": {r: sorted(v) for r, v in sorted(tpls.items())},
           # the place-value chart: each key's row and the cells per column and row over Θ (note 79 §2.2;
           # decision "Column digits are committed at their chart cell; ...")
           "chart": tally.derive(),
           "bank": {"problems": len(bank), "covered": len(seen_bank)},
           "ranges": {"declared": cls.ranges, "found": found, "differ": off}}
    return rec


def in_scope():
    with open(PROC / "domain" / "items.csv", newline="") as f:
        return sorted({r["family"] for r in csv.DictReader(f) if r["in_scope"] == "yes"})


def main(argv):
    limit, dedupe = LIMIT, True
    if "--limit" in argv:
        i = argv.index("--limit")
        limit = int(argv[i + 1])
        argv = argv[:i] + argv[i + 2:]
    if "--no-dedupe" in argv:
        argv = [a for a in argv if a != "--no-dedupe"]
        dedupe = False
    given = "--limit" in sys.argv
    if argv:
        fams = argv
    else:
        import prove           # families certified by proof are prove.py's (proofs/README.md)
        fams = [f for f in in_scope() if f not in prove.PROOFS]
    for fid in fams:
        # note 114: each family runs in its own watched process and is kept while nothing it used has changed
        args = (fid, 4, limit if given else LARGER.get(fid, limit), dedupe)
        if resume.kept(OUT / f"{fid}.json", certify, *args):
            print(f"{fid:28} kept: nothing its certificate used has changed", flush=True)
            continue
        try:
            t0 = time.time()     # the run time is printed, never stored: the certificate is a function of its inputs
            rec = resume.compute(OUT / f"{fid}.json", certify, *args)
            print(f"{fid:28} {rec['instances']:>9} instances  {rec['failures']} failed  {time.time() - t0:.1f}s", flush=True)
        except resume.UnitFailed as e:
            if e.kind != "TooBig":
                raise SystemExit(f"{fid}: {e}")
            print(f"{fid:28} support beyond {limit:,} choice paths: symbolic proof", flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
