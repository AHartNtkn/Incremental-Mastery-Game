"""Host problems: the problem writer's scratch work for finding each skill's problems (P, "A skill's problems";
procedure/tasks.md row 6: "any tool may help the writer").

Every grade 4 skill is one step posed alone (dag.json), and every one of its problems is the step on
inputs written for it. Where those inputs come from is the writer's business; this tool supplies them in
the forms the steps take by running the taught methods (teacher.py) on the host problems the writer makes
up in writer_hosts.py, and collecting every step the worked solutions take. Nothing here is posed: a host
is never shown to a player, and the problems the game poses are the ones written in problems/<node>.json
and looked at there. Nothing here reads a sampled problem, a source or the skill side's families
(procedure/tasks.md row 6).

    python3 tools/hosts.py [n]    writes ../hosts/: occurrences.json (per step type, its occurrences:
                                  inputs, result, and the host each was taken on), hosts.json (the hosts,
                                  by kind and givens) and where.json (per where-step, where it is taken)
"""
import json
import pathlib
import random
import sys

HERE = pathlib.Path(__file__).resolve().parent
PROC = HERE.parent
sys.path.insert(0, str(PROC))
sys.path.insert(0, str(HERE))
import writer_hosts as W  # noqa: E402
sys.path.insert(0, str(PROC.parents[2] / "procedure"))
import construct as K  # noqa: E402

OUT = PROC / "hosts"      # scratch, not committed (.gitignore)
R = random.Random(20261207)


def run(n_per=60):
    occ, fails, done, hosts, where = {}, {}, {}, [], {}
    for kind, (draw, solve) in sorted(W.KINDS.items()):
        ok, tries, seen = 0, 0, set()
        while ok < n_per and tries < n_per * 8:
            tries += 1
            g = draw(R)
            if g is None:
                continue
            k = json.dumps(g, sort_keys=True)
            if k in seen:
                continue
            seen.add(k)
            try:
                runs = W.run_all(solve, g)
            except Exception as e:
                fails.setdefault(kind, []).append(f"{k[:120]}: {type(e).__name__}: {e}"[:300])
                continue
            ok += 1
            hosts.append({"kind": kind, "givens": g})
            for method, t in runs:
                nth = {}
                for i, s_ in enumerate(t.steps):
                    for key in K.aux_keys(s_):
                        where.setdefault(key, []).append({"host": len(hosts) - 1, "method": method, "at": nth.get(key, 0)})
                        nth[key] = nth.get(key, 0) + 1
                res = {s["id"]: s["result"] for s in t.steps}
                for s in t.steps:
                    vals = []
                    for ref in s["inputs"]:
                        r, _, comp = ref.partition("#")
                        src, _, name = r.partition(":")
                        if src == "place":
                            vals.append(int(name))
                            continue
                        v = t.givens[name] if src == "given" else res[name]
                        vals.append(v[int(comp)] if comp else v)
                    occ.setdefault(s["rule"], []).append({"inputs": vals, "result": s["result"], "kind": kind,
                                                         "method": method, "step": s["id"],
                                                         **({"aux": s["aux"]} if "aux" in s else {}),
                                                         **({k_: s[k_] for k_ in ("options", "feature") if k_ in s})})
        done[kind] = ok
    return occ, fails, done, hosts, where


if __name__ == "__main__":
    occ, fails, done, hosts, where = run(int(sys.argv[1]) if len(sys.argv) > 1 else 60)
    OUT.mkdir(exist_ok=True)
    (OUT / "occurrences.json").write_text(json.dumps(occ, ensure_ascii=False, default=str) + "\n")
    (OUT / "hosts.json").write_text(json.dumps(hosts, ensure_ascii=False, default=str) + "\n")
    (OUT / "where.json").write_text(json.dumps(where, ensure_ascii=False) + "\n")
    for f, n in sorted(done.items()):
        if n < 10:
            print(f"{f}: {n} hosts", (fails.get(f) or [""])[:2])
    for f in sorted(set(fails) - set(done)):
        print(f"{f}: {fails[f][:2]}")
    print(f"{sum(done.values())} hosts; {len(occ)} step types")
