// Construction tools as holes (brainstorm 07 §3). The compact form cites the
// construction on its input, and the player chooses the side; that one commit
// is the tool's unit. The expanded form is the construction done again in
// place, inside a frame. Subject content: the learner does not read this.

import type { MoveSpec, SkillModule } from "../../engine/types";
import { crossings, near } from "../kit/geom";
import { addFact, addObj, hasPt, nextLabel, pt, ptKey, segKey, type EState } from "../kit/state";

const segObj = (s: EState, p: string, q: string) =>
  s.objs.find((o) => o.kind === "seg" && [o.a, o.b].sort().join() === [p, q].sort().join());

function apex(s: EState, p: string, q: string, side: number) {
  const P = pt(s, p), Q = pt(s, q), r = Math.hypot(P.x - Q.x, P.y - Q.y);
  return crossings({ kind: "circle", c: P, r }, { kind: "circle", c: Q, r })[side];
}

const citeEquilateral: MoveSpec<EState> = {
  kind: "cite.equilateral", unit: "tool.equilateral", step: "cite construction", bundle: ["drop tool on segment", "choose side"],
  effects: ["draw", "mark", "statement"], maxDeps: 1,
  offers: (s) => s.objs.filter((o) => o.kind === "seg").flatMap((o) => {
    const [p, q] = [o.a, o.b].sort();
    return [0, 1].filter((side) => !s.pts.some((x) => near(x, apex(s, p, q, side)))).map((side) => ({ kind: "cite.equilateral", args: [p, q, side] }));
  }),
  accepts: (s, m) => {
    const [p, q] = [String(m.args[0]), String(m.args[1])];
    return hasPt(s, p) && hasPt(s, q) && p < q && !!segObj(s, p, q) && [0, 1].includes(Number(m.args[2])) &&
      !s.pts.some((x) => near(x, apex(s, p, q, Number(m.args[2]))));
  },
  apply: (s, m) => {
    const [p, q, side] = [String(m.args[0]), String(m.args[1]), Number(m.args[2])];
    const xy = apex(s, p, q, side), r = nextLabel(s);
    let t: EState = { ...s, pts: [...s.pts, { id: r, x: xy.x, y: xy.y, on: [] }] };
    t = addObj(t, "seg", p, r).state;
    t = addObj(t, "seg", q, r).state;
    t = addFact(t, p + q, [p, r].sort().join(""), "tool.equilateral", [], true).state;
    t = addFact(t, p + q, [q, r].sort().join(""), "tool.equilateral", [], true).state;
    t = addFact(t, [p, r].sort().join(""), [q, r].sort().join(""), "tool.equilateral", [], true).state;
    return { state: t, effects: [{ kind: "draw", unit: "tool.equilateral", detail: `triangle ${p}${q}${r}` }, { kind: "statement", unit: "tool.equilateral", detail: "its three sides equal" }] };
  },
  verdict: () => ({ ok: true }),
  deps: (s, m) => [`obj:${segObj(s, String(m.args[0]), String(m.args[1]))!.id}`],
  products: (before, after) => {
    const r = after.pts[after.pts.length - 1].id;
    const objs = after.objs.slice(before.objs.length), facts = after.facts.slice(before.facts.length);
    return [`pt:${r}`, ...objs.flatMap((o) => [`obj:${o.id}`, `on:${o.a}:${o.id}`, `on:${o.b}:${o.id}`]), ...facts.map((f) => `fact:${f.id}`)];
  },
  key: (s, m) => `tool.equilateral(${segKey(s, String(m.args[0]) + String(m.args[1]))};${ptKey({ ...s, pts: [{ id: "?", ...apex(s, String(m.args[0]), String(m.args[1]), Number(m.args[2])), on: [] }] }, "?")})`,
  describe: (_s, m) => `equilateral triangle on ${m.args[0]}${m.args[1]} (side ${m.args[2]})`,
};

export const EQUILATERAL_TOOL: SkillModule<EState> = {
  unit: "tool.equilateral", role: "execute", node: "equilateral-on-segment", moves: [citeEquilateral],
  annotations: { "cite construction": { goal: "Build an equilateral triangle on a segment.", direction: "Drop the triangle tool on {0}{1} and choose the side.", why: "This construction is already proved, so it can be used as one step." } },
  oracle: (s) => citeEquilateral.offers(s),
};

