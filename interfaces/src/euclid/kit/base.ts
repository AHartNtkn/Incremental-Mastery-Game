// Base gestures (content/euclid-book1/README.md, note 15 §7.15 item 6): the
// postulate operations and marking a crossing. The player performs every one
// of them; the interface never draws or marks on its own.

import type { MoveSpec, SkillModule } from "../../engine/types";
import {
  addObj, definingPts, hasPt, obj, objKey, openCrossings, pt, ptKey, sameObj, segKey, nextLabel, type EState,
} from "./state";

const s0 = (m: { args: (string | number)[] }, i: number) => String(m.args[i]);

function opSpec(kind: "circle" | "join" | "extend", unit: string, step: string): MoveSpec<EState> {
  const objKind = kind === "circle" ? "circle" : kind === "join" ? "seg" : "ext";
  const ok = (s: EState, a: string, b: string) => {
    if (!hasPt(s, a) || !hasPt(s, b) || a === b) return false;
    if (kind === "extend" && !s.objs.some((o) => o.kind === "seg" && new Set([o.a, o.b]).size === 2 && [o.a, o.b].sort().join() === [a, b].sort().join())) return false;
    return !sameObj(s, objKind, a, b);
  };
  return {
    kind, unit, step, effects: ["draw"], maxDeps: 2,
    offers: (s) => s.pts.flatMap((p) => s.pts.filter((q) => ok(s, p.id, q.id)).map((q) => ({ kind, args: [p.id, q.id] })))
      .filter((m) => kind !== "join" || String(m.args[0]) < String(m.args[1])),
    accepts: (s, m) => ok(s, s0(m, 0), s0(m, 1)),
    apply: (s, m) => ({ state: addObj(s, objKind, s0(m, 0), s0(m, 1)).state, effects: [{ kind: "draw", detail: `${objKind} ${m.args.join("")}` }] }),
    verdict: () => ({ ok: true }),
    deps: (s, m) => {
      const [a, b] = [s0(m, 0), s0(m, 1)];
      if (kind !== "extend") return [`pt:${a}`, `pt:${b}`];
      const o = s.objs.find((o) => o.kind === "seg" && [o.a, o.b].sort().join() === [a, b].sort().join())!;
      return [`obj:${o.id}`];
    },
    products: (_b, after) => {
      const o = after.objs[after.objs.length - 1];
      return [`obj:${o.id}`, ...definingPts(o).map((p) => `on:${p}:${o.id}`)];
    },
    key: (s, m) => kind === "join" ? `join(${segKey(s, s0(m, 0) + s0(m, 1))})` : `${kind}(${ptKey(s, s0(m, 0))};${ptKey(s, s0(m, 1))})`,
    describe: (_s, m) => kind === "circle" ? `circle centre ${m.args[0]} through ${m.args[1]}` : kind === "join" ? `join ${m.args[0]}${m.args[1]}` : `extend ${m.args[0]}${m.args[1]} beyond ${m.args[1]}`,
  };
}

const mark: MoveSpec<EState> = {
  kind: "mark", unit: "op.mark", step: "mark crossing", effects: ["mark"], maxDeps: 3,
  offers: (s) => openCrossings(s).map((c) => ({ kind: "mark", args: [c.o1, c.o2, c.idx] })),
  accepts: (s, m) => openCrossings(s).some((c) => c.o1 === s0(m, 0) && c.o2 === s0(m, 1) && c.idx === Number(m.args[2])),
  apply: (s, m) => {
    const c = openCrossings(s).find((c) => c.o1 === s0(m, 0) && c.o2 === s0(m, 1) && c.idx === Number(m.args[2]))!;
    if (c.existing) {
      const state = { ...s, pts: s.pts.map((p) => p.id === c.existing ? { ...p, on: [...new Set([...p.on, c.o1, c.o2])] } : p) };
      return { state, effects: [{ kind: "mark", detail: `${c.existing} on ${c.o1}, ${c.o2}` }] };
    }
    const id = nextLabel(s);
    return { state: { ...s, pts: [...s.pts, { id, x: c.xy.x, y: c.xy.y, on: [c.o1, c.o2] }] }, effects: [{ kind: "mark", detail: `new point ${id}` }] };
  },
  verdict: () => ({ ok: true }),
  deps: (s, m) => {
    const c = openCrossings(s).find((c) => c.o1 === s0(m, 0) && c.o2 === s0(m, 1) && c.idx === Number(m.args[2]));
    return [`obj:${m.args[0]}`, `obj:${m.args[1]}`, ...(c?.existing ? [`pt:${c.existing}`] : [])];
  },
  products: (before, after, m) => {
    const added = after.pts.find((p) => !before.pts.some((q) => q.id === p.id));
    const id = added?.id ?? after.pts.find((p) => p.on.length !== pt(before, p.id).on.length)!.id;
    return [...(added ? [`pt:${id}`] : []), `on:${id}:${m.args[0]}`, `on:${id}:${m.args[1]}`];
  },
  key: (s, m) => {
    const c = openCrossings(s).find((c) => c.o1 === s0(m, 0) && c.o2 === s0(m, 1) && c.idx === Number(m.args[2]))!;
    return `mark(${[objKey(s, c.o1), objKey(s, c.o2)].sort().join("|")};${Math.round(c.xy.x * 1e3) / 1e3},${Math.round(c.xy.y * 1e3) / 1e3})`;
  },
  describe: (s, m) => `mark where ${describeObj(s, s0(m, 0))} meets ${describeObj(s, s0(m, 1))}`,
};

export function describeObj(s: EState, id: string): string {
  const o = obj(s, id);
  if (!o) return id;
  return o.kind === "circle" ? `the circle centre ${o.a} through ${o.b}` : o.kind === "seg" ? `${o.a}${o.b}` : `${o.a}${o.b} extended beyond ${o.b}`;
}

const mod = (unit: string, spec: MoveSpec<EState>, a: { goal: string; direction: string; why: string }): SkillModule<EState> =>
  ({ unit, role: "base", node: "base", moves: [spec], annotations: { [spec.step]: a } });

export const BASE_MODULES: SkillModule<EState>[] = [
  mod("op.circle", opSpec("circle", "op.circle", "draw circle"), { goal: "Draw a circle.", direction: "Drag the compass from {0} to {1}.", why: "" }),
  mod("op.join", opSpec("join", "op.join", "join"), { goal: "Join two points.", direction: "Drag the straightedge from {0} to {1}.", why: "" }),
  mod("op.extend", opSpec("extend", "op.extend", "extend"), { goal: "Extend a segment.", direction: "Drag {1} outward along {0}{1}.", why: "" }),
  mod("op.mark", mark, { goal: "Mark a crossing.", direction: "Tap the crossing.", why: "" }),
];
