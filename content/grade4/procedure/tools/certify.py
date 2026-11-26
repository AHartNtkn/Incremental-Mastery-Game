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

An instance where the solver fails, a checker rejects, or a recorded template has e ≤ 0 is an
outstanding obligation and the family is not certified. Families whose support is too large to
enumerate are certified by the symbolic proofs in content/grade4/proofs/ instead (listed in
SYMBOLIC below); this file reports them as such and never certifies them by sampling.

Run from content/grade4/procedure:
    python3 tools/certify.py [--limit N] [--no-dedupe] [family ...]   (writes certificates/<family>.json)
"""
import collections, csv, inspect, itertools, json, multiprocessing as mp, pathlib, sys, time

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

    def _pick(self, n):
        if n <= 0:
            raise ValueError("empty choice")
        if self.i < len(self.path):
            k = self.path[self.i]
        else:
            k = 0
            self.path.append(0)
        self.sizes.append(n)
        self.i += 1
        return k

    def randint(self, a, b):
        return a + self._pick(b - a + 1)

    def choice(self, seq):
        seq = list(seq)
        return seq[self._pick(len(seq))]

    def random(self):
        return (0.0, 0.999999)[self._pick(2)]

    def sample(self, pop, k):
        pop, out = list(pop), []
        for _ in range(k):
            out.append(pop.pop(self._pick(len(pop))))
        return out

    def shuffle(self, x):
        x[:] = self.sample(x, len(x))


def support(draw, kw, limit=LIMIT):
    """Every instance the draw can return with these arguments, streamed (each choice path once)."""
    path, paths = [], 0
    while True:
        r = BranchRNG(path)
        g = draw(r, **kw)
        paths += 1
        if paths > limit:
            raise TooBig(paths)
        if g:
            yield g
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
    for tr in traces:
        if not P.CHECKERS[cls.checker](g, {}, tr["steps"][-1]["result"]):
            return False, f"checker rejects {tr['steps'][-1]['result']!r}", {}, {}
    occ = TR.contexts_of([{"id": "x", "givens": g, "traces": traces}])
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


def _work(args):
    fid, chunk = args
    out = []
    for g in chunk:
        out.append((g, run_instance(fid, g)))
    return out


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
            h = hash(json.dumps(g, sort_keys=True, default=str))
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
    with mp.Pool(procs) as pool:
        for res in pool.imap_unordered(_work, ((fid, ch) for ch in chunks(instances(cls, limit, dedupe), 2000))):
            for g, (ok, why, le, tp) in res:
                n += 1
                if not ok:
                    fails.append({"givens": g, "why": why})
                    continue
                for k, e in le.items():
                    if e < least.get(k, 2):
                        least[k] = e
                for k, v in tp.items():
                    top[k] = max(top.get(k, v), v)
    rec = {"family": fid, "theta": "the draw's support over " + (", ".join(grid(cls)[0]) or "its default arguments"),
           "grid": grid(cls), "instances": n, "distinct": dedupe, "failures": len(fails), "failed": fails[:20],
           "least_evidence": {f"{r}|{t}": round(e, 6) for (r, t), e in sorted(least.items())},
           "largest_result": dict(sorted(top.items())), "seconds": round(time.time() - t0, 1)}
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
