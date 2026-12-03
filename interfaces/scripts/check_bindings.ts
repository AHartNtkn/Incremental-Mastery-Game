// Reproduces a subject's binding counts and decodings in the session's code (theory/69 §4 rules 1 and 4).
//
//   node --import tsx <repo>/interfaces/scripts/check_bindings.ts <subject>
//
// The session judges a pick by src/engine/bindings.ts, which writes again the grammar and the ordered
// readings that the subject's tools/bindings.py implements (the session cannot run Python). This check
// is that reproduction (note 56 §3): on every context of every posed problem's stored trace (procedure/solved,
// never the sampled bank: procedure/tasks.md; bindings.annotate), for each
// step type with a `ports` pick, the session's count of legal groups must equal bindings.count under the
// published reading, and the session must decode the step's own binding, and each other order of it, as
// bindings.decodes does. It exits non-zero on the first disagreement it lists. A subject without
// tools/bindings.py has nothing to reproduce.
//
// A context's `sorts` from bindings.annotate is either the count of display carriers of each sort (grade
// 4, whose sorts are disjoint: reproduced by countOrdered) or the list of every display carrier's sorts
// (a subject whose carriers may be in two sorts, as Book I's: reproduced by countFree, which counts only
// under a free reading), and bindings.count takes the same form back.
import { execFileSync } from "node:child_process";
import { existsSync } from "node:fs";
import { join, resolve } from "node:path";
import { countFree, countOrdered, legalOrdered, type Ports, type Reading, type Sorted } from "../src/engine/bindings";

const ROOT = resolve(new URL("..", import.meta.url).pathname, "..");
const subject = process.argv[2];
if (!subject) { console.error("usage: check_bindings.ts <subject>"); process.exit(2); }
const PROC = join(ROOT, "content", subject, "procedure");
if (!existsSync(join(PROC, "tools", "bindings.py"))) { console.log(`check_bindings ${subject}: no tools/bindings.py, nothing to reproduce`); process.exit(0); }

type Case = { problem: string; step: string; rule: string; sorts: Record<string, number> | Sorted[]; count: number;
  groups: { ids: string[]; vals: Sorted[]; decodes: boolean | null }[] };
const out = JSON.parse(execFileSync("python3", ["-c", `
import itertools, inspect, json, glob, sys
sys.path.insert(0, sys.argv[1]); sys.path.insert(0, sys.argv[2] + '/tools')
import construct as C, bindings as BI, translate as T, productions as P
law = T.PORTS_LAW
ports = {k: {'sigs': [[list(C.parse_token(x)) for x in s] for s in v['ports']], 'extras': v.get('extras')} for k, v in C.port_table(P, require_all=False)['productions'].items()}
types = json.load(open(sys.argv[2] + '/translation.json'))['types']
laws = T.CONVENTIONS['laws']
def sorted_(v):
    return [[k, P.REFINE[k](v) if k in getattr(P, 'REFINE', {}) else None] for k, f in P.SORTS.items() if f(v)]
cases = []
posed = []
for f in sorted(glob.glob(sys.argv[2] + '/solved/*.json')):
    d = json.load(open(f))
    posed += [{'id': d['family'] + '@' + str(x['seed']), 'family': d['family'], 'givens': x['givens'], 'traces': x['traces']} for x in d['seeds']]
for q in posed:
    ts = [t['steps'] for t in q['traces']]
    ann = BI.annotate(q, ts)
    for (t, sid), a in ann.items():
        st = next(s for s in ts[t] if s['id'] == sid)
        r = st['rule']; ty = types.get(r) or {}
        if not ty.get('template') or laws.get(ty['template'], {}).get('pick', {}).get('binds') != 'ports' or BI.mixed(r):
            continue
        vals = a['accept'][0][1]
        own = [repr(c) for c in a['own']]
        groups = []
        seen = set()
        for perm in itertools.islice(itertools.permutations(range(len(own))), 24):
            ids = tuple(own[i] for i in perm)
            if ids in seen: continue
            seen.add(ids)
            vs = [vals[i] for i in perm]
            # the display bounds a repeating * run's reach, as legalOrdered reads it, where the subject's
            # decodes takes it (a list-form subject); grade 4's (H) repeats no * run
            kw = {'display': a['sorts']} if isinstance(a['sorts'], list) and 'display' in inspect.signature(BI.decodes).parameters else {}
            groups.append({'ids': list(ids), 'vals': [sorted_(v) for v in vs], 'decodes': BI.decodes(r, list(ids), vs, law, **kw)})
        cases.append({'problem': q['id'], 'step': f"{t}:{sid}", 'rule': r, 'sorts': a['sorts'], 'count': BI.count(r, a['sorts'], None, law), 'groups': groups})
print(json.dumps({'law': BI.LAWS[law], 'ports': ports, 'cases': cases}, default=lambda x: sorted(x)))  # refinements may be frozensets, as in compile_items
`, join(ROOT, "procedure"), PROC], { encoding: "utf8", maxBuffer: 1 << 30 })) as { law: [number | null, number | null, [boolean, boolean], "sort" | "all"]; ports: Record<string, Ports>; cases: Case[] };

const [cap, repeaters, [repStar, repBounded], reach] = out.law;
const reading: Reading = { cap, repeaters, repStar, repBounded, reach };
// the display's carriers by their sorts, which bound a repeating `*` run's reach (legalOrdered)
const display = (sorts: Case["sorts"]): Sorted[] => Array.isArray(sorts) ? sorts : Object.entries(sorts).flatMap(([s, k]) => Array.from({ length: k }, (): Sorted => [[s, null]]));
const bad: string[] = [];
let groups = 0;
for (const c of out.cases) {
  const p = out.ports[c.rule];
  const n = Array.isArray(c.sorts) ? countFree(p, c.sorts, reading) : countOrdered(p, c.sorts, reading);
  if (n !== c.count && Math.abs(n - c.count) > 1e-9 * c.count) bad.push(`${c.problem} ${c.step} ${c.rule}: the session counts ${n} legal groups, bindings.count ${c.count}`);
  for (const g of c.groups) {
    groups++;
    const got = legalOrdered(p, g.ids, g.vals, reading, display(c.sorts));
    if (got !== (g.decodes === true)) bad.push(`${c.problem} ${c.step} ${c.rule}: the session ${got ? "takes" : "refuses"} ${g.ids.join(" ")}, bindings.decodes says ${g.decodes}`);
  }
}
if (bad.length) {
  console.error(`check_bindings ${subject}: ${bad.length} disagreements with tools/bindings.py:`);
  for (const b of bad.slice(0, 40)) console.error(`  - ${b}`);
  process.exit(1);
}
console.log(`check_bindings ${subject}: ${out.cases.length} contexts' counts and ${groups} groups' decodings agree with tools/bindings.py`);
