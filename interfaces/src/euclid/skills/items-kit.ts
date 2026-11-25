// Shared helpers for gate items: givens, jitter for fresh seeds, script steps, strict grading.
// Subject content: the learner does not read this.

import type { Item, Move, ScriptStep, Verdict } from "../../engine/types";
import { SLOTS } from "../kit/ledger";
import { CITES, SIZE } from "../kit/cite";
import { rng, type XY } from "../kit/geom";
import { ang, ordered, type EState, type Fact, type FactKind, type Obj, type Pt } from "../kit/state";

export type GivenPt = { id: string; at: XY; on?: string[] };
export function givens(pts: GivenPt[], objs: Omit<Obj, "id">[], facts: ([string, string] | { kind: FactKind; s: string[]; assumed?: boolean; common?: boolean })[] = []): EState {
  const o: Obj[] = objs.map((x, i) => ({ ...x, id: `o${i + 1}` }));
  const p: Pt[] = pts.map((g) => ({ id: g.id, x: g.at.x, y: g.at.y, on: [...(g.on ?? [])] }));
  for (const ob of o) for (const d of ob.kind === "seg" ? [ob.a, ob.b] : [ob.b]) {
    const q = p.find((x) => x.id === d)!;
    if (!q.on.includes(ob.id)) q.on.push(ob.id);
  }
  const f: Fact[] = facts.map((x, i) => {
    const t: { kind: FactKind; s: string[]; assumed?: boolean; common?: boolean } = Array.isArray(x) ? { kind: "seg_eq", s: x } : x;
    return { id: `f${i + 1}`, s: ordered(t.kind) ? [...t.s] : [...t.s].sort(), kind: t.kind === "seg_eq" ? undefined : t.kind, rule: t.assumed ? "assumed" : t.common ? "common" : "given", prem: [], sound: true, given: true };
  });
  return { pts: p, objs: o, facts: f, nObj: o.length, nFact: f.length };
}

export const polar = (c: XY, r: number, deg: number): XY => ({ x: c.x + r * Math.cos((deg * Math.PI) / 180), y: c.y + r * Math.sin((deg * Math.PI) / 180) });
/** Seed 0 is the canonical figure; other seeds jitter it (fresh givens for replay, §7.9 item 9). */
export const jitter = (seed: number) => {
  const r = rng(seed * 7919 + 1);
  return (v: number, amp: number) => (seed === 0 ? v : v + (r() * 2 - 1) * amp);
};
export const mv = (kind: string, ...args: (string | number)[]): Move => ({ kind, args });
export const step = (move: Move, instructional = true, extra: Partial<ScriptStep> = {}): ScriptStep => ({ move, instructional, ...extra });
export const need = (ok: boolean, error: string): Verdict => (ok ? { ok: true } : { ok: false, error });
/** A written proof with a false line fails, whatever else it shows (review P3). */
export const strict = (grade: (s: EState) => Verdict) => (s: EState): Verdict =>
  s.facts.some((f) => !f.sound) ? { ok: false, error: "A stated line does not follow." } : grade(s);
export const g = (goal: string, direction?: string, why?: string): Partial<ScriptStep> => ({ goal, direction, why });


/**
 * Per-seed relabelling of a gate item (single-step, or a short chain whose point and fact arguments map
 * the same way, as vertical angles) (review of batch 4): seed 0 keeps the worked example's
 * letters; every other seed permutes the point letters and the order of the given statements, so a
 * move copied from the worked example does not pass a test. The prompt and the script follow the
 * same map. Statement parts are put back in canonical form for their kind.
 */
export function relabeled(item: Item<EState>): Item<EState> {
  const perm = (seed: number, s: EState) => {
    // letters drawn from the whole alphabet, not a shuffle of the authored ones, so a copied move rarely names the same points
    const ids = s.pts.map((p) => p.id), r = rng(seed * 8191 + 77 + [...item.id].reduce((h, c) => (h * 31 + c.charCodeAt(0)) % 100003, 0)), pool = [..."ABCDEFGHJKLMNPQRSTUVWXYZ"];
    for (let i = pool.length - 1; i > 0; i--) { const k = Math.floor(r() * (i + 1)); [pool[i], pool[k]] = [pool[k], pool[i]]; }
    const to = pool.slice(0, ids.length);
    const order = s.facts.map((_, i) => i);
    for (let i = order.length - 1; i > 0; i--) { const k = Math.floor(r() * (i + 1)); [order[i], order[k]] = [order[k], order[i]]; }
    return { m: new Map(ids.map((x, i) => [x, to[i]])), order };
  };
  const mapPart = (m: Map<string, string>, k: FactKind | undefined, x: string) => {
    const y = [...x].map((c) => m.get(c) ?? c);
    if (x.length === 2) return [...y].sort().join("");
    return k === "area" ? [...y].sort().join("") : ang(y[0], y[1], y[2]);
  };
  const relabel = (s: EState, m: Map<string, string>): EState => ({
    ...s, pts: s.pts.map((p) => ({ ...p, id: m.get(p.id) ?? p.id })), objs: s.objs.map((o) => ({ ...o, a: m.get(o.a) ?? o.a, b: m.get(o.b) ?? o.b })),
    facts: s.facts.map((f) => { const parts = f.s.map((x) => mapPart(m, f.kind, x)); return { ...f, s: ordered(f.kind ?? "seg_eq") ? parts : parts.sort() }; }),
    cited: s.cited?.map((c) => ({ ...c, pts: c.pts.map((x) => m.get(x) ?? x) })), tris: s.tris?.map((t) => mapPart(m, "area", t)),
    cands: s.cands?.map((c) => ({ ...c, s: c.s.map((x) => mapPart(m, c.kind, x)) })),
    target: s.target && { ...s.target, parts: s.target.parts.map((x) => mapPart(m, s.target!.kind, x)) },
  });
  const mapState = (s: EState, seed: number) => {
    const { m, order } = perm(seed, s), fid = new Map(order.map((oldI, newI) => [s.facts[oldI].id, `f${newI + 1}`]));
    const r = relabel(s, m);
    const facts = order.map((oldI, newI) => ({ ...r.facts[oldI], id: `f${newI + 1}` }));
    return { m, fid, state: { ...r, facts, labels: Object.fromEntries([...m].map(([a, b]) => [b, a])) } };
  };
  // "A" followed by an ordinary lowercase word is the article, not the point (review of batch 5)
  const ARTICLE = /^ (?!(?:and|is|lies|to|or|has|from|as|on)\b)[a-z]/;
  const words = (m: Map<string, string>, text: string) => text.replace(/\b[A-Z]+\b/g, (w, at: number) =>
    (w === "A" && ARTICLE.test(text.slice(at + 1)) ? w : [...w].every((c) => m.has(c)) ? [...w].map((c) => m.get(c)).join("") : w));
  const scriptAt = (seed: number) => {
    if (!seed) return item.script;
    const g0 = item.givens(seed), { m, fid, state } = mapState(g0, seed);
    const script = item.scriptFor ? item.scriptFor(seed) : item.script;
    // Points the script creates take the next free letters, in order, in both letterings (labels are
    // handed out in order and never reused): map them in the order they first appear.
    const given = new Set(g0.pts.map((p) => p.id)), used = new Set(state.pts.map((p) => p.id));
    const fresh = [..."ABCDEFGHIJKLMNOPQRSTUVWXYZ"].filter((c) => !used.has(c));
    for (const st of script) for (const a of st.move.args) {
      const x = String(a);
      if (/^[A-Z]$/.test(x) && !given.has(x) && !m.has(x)) m.set(x, fresh.shift()!);
    }
    return script.map((st) => {
      const concl = SLOTS[st.move.kind];
      const n = concl?.slots.length ?? 0;
      const args = st.move.args.map((a, i) => {
        const x = String(a);
        if (/^f\d+$/.test(x)) return fid.get(x) ?? x;
        if (/^o\d+$/.test(x) || typeof a === "number") return a;
        if (concl && i >= n) return mapPart(m, concl.concl, x);
        if (st.move.kind.startsWith("pick.") && x.length === 3 && [...x].every((c) => m.has(c))) return mapPart(m, undefined, x);
        return [...x].every((c) => m.has(c)) ? [...x].map((c) => m.get(c)).join("") : x;
      });
      const cd = CITES[st.move.kind];
      if (cd) {
        // a cited tool's inputs stay in canonical order (segments sorted, angle arms sorted); swapping
        // a segment's ends changes which variant names the same result
        let i = 0;
        const swapped = cd.inputs.map((k) => {
          const x = args.slice(i, i + SIZE[k]).map(String), at = i;
          i += SIZE[k];
          const [a0, b0] = k === "angle" ? [x[0], x[2]] : [x[0], x[1]];
          if (k === "pt" || a0 < b0) return false;
          if (k === "angle") { args[at] = b0; args[at + 2] = a0; return false; }
          args[at] = b0; args[at + 1] = a0;
          return true;
        });
        args[i] = cd.reorder ? cd.reorder(Number(args[i]), swapped) : args[i];
      }
      return { ...st, move: { ...st.move, args }, goal: st.goal && words(m, st.goal), why: st.why && words(m, st.why), direction: st.direction && words(m, st.direction) };
    });
  };
  return {
    ...item,
    givens: (seed) => (seed ? mapState(item.givens(seed), seed).state : item.givens(0)),
    scriptFor: scriptAt,
    promptFor: (seed) => { const p = item.promptFor?.(seed) ?? item.prompt; return seed ? words(mapState(item.givens(seed), seed).m, p) : p; },
    // in the authored letters: shown letters differ on every seed, which would make G4's check vacuous
    answersOf: item.answersOf ?? ((seed) => JSON.stringify((item.scriptFor ? item.scriptFor(seed) : item.script).map((st) => st.move))),
    // grade the authored figure: map the shown letters back, then the error's letters forward
    grade: (s) => {
      if (!s.labels) return item.grade(s);
      const back = new Map(Object.entries(s.labels)), fwd = new Map([...back].map(([a, b]) => [b, a]));
      // points the learner added keep distinct letters that clash with no authored one
      const free = [..."ABCDEFGHIJKLMNOPQRSTUVWXYZ"].filter((c) => !back.has(c) && !fwd.has(c));
      for (const p of s.pts) if (!back.has(p.id)) { const c = fwd.has(p.id) ? free.shift()! : p.id; back.set(p.id, c); fwd.set(c, p.id); }
      const v = item.grade(relabel(s, back));
      return v.ok ? v : { ...v, error: v.error && words(fwd, v.error) };
    },
  };
}
