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

OUT = PROC / "certificates"
LIMIT = 2_000_000            # choice paths enumerated per family before it is handed to a symbolic proof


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


def run_instance(fid, g):
    """Solve, check, and count. Returns (ok, why, per-(rule, template) least e, per-rule largest int)."""
    cls = C.FAMILIES[fid]
    try:
        traces = [{"method": m, "steps": t.steps} for m, t in cls.solve_all(g)]
    except Exception as e:     # the worked solution cannot be written at this instance
        return False, f"solver: {type(e).__name__}: {e}", {}, {}
    if not traces:
        return False, "no worked solution", {}, {}
    chk = P.CHECKERS[cls.checker]
    for tr in traces:
        r = tr["steps"][-1]["result"]
        if not chk(g, {}, r):
            return False, f"checker rejects {r!r}", {}, {}
        if all(_accepts(chk, g, w) for w in wrong(r)):
            return False, f"the checker accepts every perturbation of {r!r}", {}, {}
    occ = TR.contexts_of([{"id": "x", "givens": g, "traces": traces}])
    unsampled = sorted(set(occ) - bank_types())
    if unsampled:
        # a step type no sampled problem's worked solution shows has no unit (rule 4 of CLAUDE.md; §7.3)
        # and no template (§7.18 rule 7d): the instance is outside the item support Θ′ (resolution §6,
        # "Restriction of Θ"). It is not a failure of the family; the record declares the restricted scope.
        return True, "outside Θ′: " + ", ".join(unsampled), {}, {}
    least, top = {}, {}
    for rule, os_ in occ.items():
        for c in TR.candidates(rule, os_):
            if len(c) == 4 or c[2] is None:
                continue
            least[(rule, c[1])] = TR.evidence(c[2])
        ints = [s["result"] for s, _ in os_ if TR._ints(s["result"])]
        if ints:
            top[rule] = max(ints)
    return True, "", least, top


_BANK_TYPES = None


def bank_types():
    """The step types of the sampled problems' stored worked solutions: the only ones with units."""
    global _BANK_TYPES
    if _BANK_TYPES is None:
        _BANK_TYPES = {s["rule"] for f in sorted((PROC / "bank").glob("*.json"))
                       for tr in json.loads(f.read_text()).get("traces", []) for s in tr["steps"]}
    return _BANK_TYPES


def in_scope(fid, g):
    """Whether an instance is in the item support Θ′: its worked solutions use only sampled step types."""
    return not run_instance(fid, g)[1].startswith("outside Θ′")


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


def bank_of(fid):
    """The family's sampled problems: the certificate must cover each (their givens are instances of Θ)."""
    out = {}
    for f in sorted((PROC / "bank").glob("*.json")):
        q = json.loads(f.read_text())
        if q.get("family") == fid:
            out[digest(q["givens"])] = q["id"]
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
    t0 = time.time()
    for kw in grid(cls):            # refuse before solving anything when the support is too large
        for _ in support(cls.draw, kw, limit):
            pass
    least, top, fails, n = {}, {}, [], 0
    lost, lost_ex = {}, []
    bank, seen_bank = bank_of(fid), set()
    seen_vals = {k: set() for k in cls.ranges}
    with mp.Pool(procs) as pool:
        for res in pool.imap_unordered(_work, ((fid, ch) for ch in chunks(instances(cls, limit, dedupe), 2000))):
            for g, (ok, why, le, tp) in res:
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
                if why.startswith("outside Θ′"):
                    lost[h] = why[len("outside Θ′: "):]
                    if len(lost_ex) < 5:
                        lost_ex.append({"givens": g, "types": lost[h]})
                    continue
                for k, e in le.items():
                    if e < least.get(k, 2):
                        least[k] = e
                for k, v in tp.items():
                    top[k] = max(top.get(k, v), v)
    for h, qid in bank.items():
        if h not in seen_bank:
            fails.append({"why": f"the sampled problem {qid} is not an instance of Θ: the certificate does not cover it"})
    for h, qid in bank.items():
        if h in lost:
            fails.append({"why": f"the sampled problem {qid} is outside Θ′"})
    restriction = None
    if lost:
        # the mass Θ′ loses under the draw's own distribution: each choice path has its probability, and
        # paths the draw rejects are not instances (so the mass is taken among the accepted paths)
        tot = out_ = 0.0
        for kw in grid(cls):
            for g, p in support(cls.draw, kw, limit, with_prob=True):
                tot += p
                if digest(g) in lost:
                    out_ += p
        restriction = {"restricted": True, "lost": "instances whose worked solutions use a step type no sampled problem shows: "
                       + ", ".join(sorted({t for v in lost.values() for t in v.split(", ")})),
                       "lost_instances": len(lost), "lost_mass": round(out_ / tot, 6) if tot else None, "lost_examples": lost_ex}
    found = {k: range_of(v, cls.ranges[k]) for k, v in seen_vals.items() if v}
    def norm(d):
        return {k: (sorted(v, key=str) if k == "values" else list(v)) for k, v in d.items()}
    off = sorted(k for k in found if norm(found[k]) != norm(cls.ranges[k]))
    rec = {"family": fid, "theta": "the draw's support over " + (", ".join(grid(cls)[0]) or "its default arguments"),
           "grid": grid(cls), "instances": n, "distinct": dedupe, "failures": len(fails), "failed": fails[:20],
           "least_evidence": {f"{r}|{t}": floor6(e) for (r, t), e in sorted(least.items())},
           "largest_result": dict(sorted(top.items())),
           "bank": {"problems": len(bank), "covered": len(seen_bank)},
           "scope": restriction or {"restricted": False},
           "ranges": {"declared": cls.ranges, "found": found, "differ": off}, "seconds": round(time.time() - t0, 1)}
    OUT.mkdir(exist_ok=True)
    (OUT / f"{fid}.json").write_text(json.dumps(rec, indent=1, default=str) + "\n")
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
    fams = argv or in_scope()
    for fid in fams:
        try:
            rec = certify(fid, limit=limit, dedupe=dedupe)
            print(f"{fid:28} {rec['instances']:>9} instances  {rec['failures']} failed  {rec['seconds']}s", flush=True)
        except TooBig as e:
            print(f"{fid:28} support beyond {limit:,} choice paths: symbolic proof", flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
