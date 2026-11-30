"""P step 4, Translate: the ranking evidence of drag templates whose responses leave R_T (note 78 rule 4).

Rule 4: for a step type T with |R_T| >= 2, rule 11 ranks a template by g under the blind law uniform over
the template's responses *in R_T*, at each context; the least over every family's Θ is the type's ranking
e. R_T is the union of the certificates' `results` (note 78 §7.1), so it is known only once every
family is certified: this stage runs after certify and prove, reads all their certificates, and computes
the ranking exactly where the certificates cannot give it, that is for each (family, type|template) whose
recorded responses contain a value outside R_T. Elsewhere every response at every context is in R_T, the
declared law is rule 4's law, and the record takes the certificate's least evidence unchanged.

At one context with responses V (tools/translate.py response_values), W = V ∩ R_T, and the type accepts
a of W (one, its run, or for a check type those its check takes): e = 1 - a/|W|. A family certified by
enumeration is enumerated again, over the same support as certify.py. A family certified by proof
(tools/prove.py) states its least in the proof (PROOFS[fid]["rank"]); its replays here may only refute
it: a replay below the stated least, or no replay reaching it, refuses the family.

Run from content/grade4/procedure, through the pipeline:
    python3 tools/rank.py            (writes ranks/<family>.json, one per family that needs one)
"""
import json, multiprocessing as mp, pathlib, sys, time

HERE = pathlib.Path(__file__).resolve().parent
PROC = HERE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(PROC))
sys.path.insert(0, str(PROC.parents[2] / "procedure"))
import catalog as C          # noqa: E402
import certify as CE         # noqa: E402
import translate as TR       # noqa: E402
import resume                # noqa: E402  (note 93 R2)

CERTS = PROC / "certificates"
OUT = PROC / "ranks"


def r_t():
    """R_T for every type: the union of the certificates' recorded results (note 78 §7.1)."""
    R = {}
    for f in sorted(CERTS.glob("*.json")):
        for rule, runs in (json.loads(f.read_text()).get("results") or {}).items():
            R.setdefault(rule, set()).update(x for lo, hi in runs for x in range(lo, hi + 1))
    return R


def targets(R):
    """{family: [type|template]} where a recorded response lies outside R_T and |R_T| >= 2."""
    out = {}
    for f in sorted(CERTS.glob("*.json")):
        c = json.loads(f.read_text())
        for key, vals in sorted((c.get("responses") or {}).items()):
            rule = key.split("|")[0]
            if len(R.get(rule, ())) >= 2 and set(vals) - R[rule]:
                out.setdefault(c["family"], []).append(key)
    return out


def least_at(fid, g, keys, R):
    """{key: least e over the contexts of instance g} under rule 4's law."""
    cls = C.FAMILIES[fid]
    traces = [{"method": m, "steps": t.steps} for m, t in cls.solve_all(g)]
    occ = TR.contexts_of([{"id": "x", "givens": g, "traces": traces}])
    out = {}
    for key in keys:
        rule, tpl = key.split("|", 1)
        for _, ctx in occ.get(rule, []):
            V = TR.response_values(rule, tpl, ctx)
            if V is None:
                continue
            W = V & R[rule]
            e = 1 - TR._accepted(rule, ctx["inputs"], W) / len(W) if W else 0.0
            out[key] = min(out.get(key, 2), e)
    return out


_STATE = {}


def _init(R):
    _STATE["R"] = R


def _work(args):
    fid, keys, chunk = args
    acc = {}
    for g in chunk:
        for k, e in least_at(fid, g, keys, _STATE["R"]).items():
            acc[k] = min(acc.get(k, 2), e)
    return acc


def by_enumeration(fid, keys, R, procs=4):
    cls = C.FAMILIES[fid]
    limit = CE.LARGER.get(fid, CE.LIMIT)
    least, n = {}, 0
    with mp.Pool(procs, initializer=_init, initargs=(R,)) as pool:
        work = ((fid, keys, ch) for ch in CE.chunks(CE.instances(cls, limit, True), 2000))
        for acc in pool.imap_unordered(_work, work):
            for k, e in acc.items():
                least[k] = min(least.get(k, 2), e)
    return least, {"method": "enumeration", "theta": "the support certify.py enumerates"}


def by_proof(fid, keys, R):
    import prove as PV
    spec = PV.PROOFS[fid]
    stated = spec.get("rank") or {}
    cls = C.FAMILIES[fid]
    reps = []
    for f in sorted((PROC / "bank").glob("*.json")):
        q = json.loads(f.read_text())
        if q.get("family") == fid:
            reps.append(CE.instance(q))
    reps += [cls.finish(raw) for raw in spec.get("witnesses", [])]
    for kw in spec["cells"]():
        reps += PV.representatives(fid, kw)
    least, fails = {}, []
    for g in reps:
        for k, e in least_at(fid, g, keys, R).items():
            least[k] = min(least.get(k, 2), e)
    for k in keys:
        if k not in stated:
            fails.append(f"{k}: the proof states no least ranking e (PROOFS['{fid}']['rank'])")
        elif least.get(k, 2) < stated[k] - 1e-9:
            fails.append(f"{k}: a replay gives e = {least[k]}, below the proof's least {stated[k]}")
        elif least.get(k, 2) > stated[k] + 1e-9:
            fails.append(f"{k}: no replay attains the proof's least {stated[k]} (least seen {least.get(k)}); the proof needs a witness")
    return {k: stated.get(k, least.get(k)) for k in keys}, {"method": "proof", "proof": f"proofs/{fid}.md",
                                                            "replays": len(reps), "failures": fails}


def main():
    R = r_t()
    tg = targets(R)
    import prove as PV
    bad = []
    for fid, keys in sorted(tg.items()):
        out = OUT / f"{fid}.json"
        if resume.done(out):
            print(f"{fid:28} kept from an earlier run with the same inputs", flush=True)
            continue
        t0 = time.time()
        least, how = (by_proof(fid, keys, R) if fid in PV.PROOFS else by_enumeration(fid, keys, R))
        rec = {"family": fid, **how,
               "rank": {k: CE.floor6(least[k]) for k in sorted(least) if least[k] is not None and least[k] <= 1},
               "outside_R_T": {k: sorted(set(json.loads((CERTS / f"{fid}.json").read_text())["responses"][k]) - R[k.split("|")[0]])[:20]
                               for k in keys},
               "seconds": round(time.time() - t0, 1)}
        bad += [f"{fid}: {w}" for w in how.get("failures", [])]
        resume.write_json(out, rec)
        print(f"{fid:28} {', '.join(f'{k} {v}' for k, v in rec['rank'].items())}  {rec['seconds']}s", flush=True)
    stale = sorted(p.stem for p in OUT.glob("*.json") if p.stem not in tg) if OUT.exists() else []
    for s in stale:
        (OUT / f"{s}.json").unlink()
    if bad:
        raise SystemExit("rank: " + "; ".join(bad))


if __name__ == "__main__":
    main()
