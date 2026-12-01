// Which steps make a subject's items guessable: for each item over the guess-rate bound (G14), every
// script step with its type, template, accepted and offered counts (a, m), sorted by the steps' share.
//
//   node --import tsx <repo>/interfaces/scripts/guess_steps.ts <subject>
import { scriptOf } from "../src/engine/annotate";
import { contextCounts, MAX_GUESS } from "../src/engine/presentation";

const subject = process.argv[2];
const mod = await import(`../src/${subject}/index.ts`);
const { ITEMS, CATALOG } = mod;
const byType = new Map<string, { template: string; items: number; worst: number }>();
let failing = 0;
for (const [id, item] of Object.entries(ITEMS) as [string, any][]) {
  let s = item.givens(0), g = 1;
  const rows: string[] = [];
  const steps: { kind: string; template: string; p: number }[] = [];
  for (const st of scriptOf(item, 0)) {
    const sp = CATALOG.spec(st.move.kind);
    const { m, a } = contextCounts(sp, s, st.move);
    if (m > 0) { g *= a / m; steps.push({ kind: st.move.kind, template: sp.template ?? "?", p: a / m }); rows.push(`${st.move.kind} [${sp.template}] ${a}/${m}`); }
    s = sp.apply(s, st.move).state;
  }
  if (g <= MAX_GUESS) continue;
  failing++;
  console.log(`${id}: ${g.toPrecision(3)}  ${rows.join(" · ")}`);
  for (const x of steps) {
    const e = byType.get(x.kind) ?? { template: x.template, items: 0, worst: 0 };
    e.items++; e.worst = Math.max(e.worst, x.p); byType.set(x.kind, e);
  }
}
console.log(`\n${failing} items over ${MAX_GUESS}. Step types on them (items, largest a/m):`);
for (const [k, v] of [...byType].sort((a, b) => b[1].items - a[1].items)) console.log(`  ${k} [${v.template}] ${v.items} items, a/m up to ${v.worst.toPrecision(3)}`);
