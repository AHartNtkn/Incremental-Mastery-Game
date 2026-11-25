// Construction tools as holes (brainstorm 07 §3). The compact form cites the
// construction on its input, and the player chooses the side; that one commit
// is the tool's unit. The expanded form is the construction done again in
// place, inside a frame. Subject content: the learner does not read this.

import type { MoveSpec, SkillModule } from "../../engine/types";
import { inferenceOracle, inferenceSpec, type InferenceDef } from "../kit/ledger";
import { crossings, near } from "../kit/geom";
import { addObj, hasPt, nextLabel, pt, ptKey, seg, segKey, type EState } from "../kit/state";

const segObj = (s: EState, p: string, q: string) =>
  s.objs.find((o) => o.kind === "seg" && [o.a, o.b].sort().join() === [p, q].sort().join());

function apex(s: EState, p: string, q: string, side: number) {
  const P = pt(s, p), Q = pt(s, q), r = Math.hypot(P.x - Q.x, P.y - Q.y);
  return crossings({ kind: "circle", c: P, r }, { kind: "circle", c: Q, r })[side];
}

const citeEquilateral: MoveSpec<EState> = {
  kind: "cite.equilateral", unit: "tool.equilateral", step: "cite construction", bundle: ["drop tool on segment", "choose side"],
  effects: ["draw", "citation"], maxDeps: 1, menu: "tools",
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
    // The compact form returns the tool's declared output only: the figure. Statements about it
    // are the player's own commits, citing the construction as their reason (review P4).
    t = { ...t, cited: [...(t.cited ?? []), { unit: "tool.equilateral", pts: [p, q, r] }] };
    return { state: t, effects: [{ kind: "draw", unit: "tool.equilateral", detail: `triangle ${p}${q}${r}` }, { kind: "citation", unit: "tool.equilateral" }] };
  },
  verdict: () => ({ ok: true }),
  deps: (s, m) => [`obj:${segObj(s, String(m.args[0]), String(m.args[1]))!.id}`],
  products: (before, after) => {
    const r = after.pts[after.pts.length - 1].id;
    const objs = after.objs.slice(before.objs.length);
    return [`pt:${r}`, `cite:${r}`, ...objs.flatMap((o) => [`obj:${o.id}`, `on:${o.a}:${o.id}`, `on:${o.b}:${o.id}`])];
  },
  key: (s, m) => `tool.equilateral(${segKey(s, String(m.args[0]) + String(m.args[1]))};${ptKey({ ...s, pts: [{ id: "?", ...apex(s, String(m.args[0]), String(m.args[1]), Number(m.args[2])), on: [] }] }, "?")})`,
  describe: (_s, m) => `equilateral triangle on ${m.args[0]}${m.args[1]} (side ${m.args[2]})`,
};

/** Stating what the cited construction gives: the player names two sides and cites the triangle. */
export const equilateralSidesDef: InferenceDef = {
  unit: "tool.equilateral", kind: "infer.equilateral", slots: ["pt", "pt", "pt"], caption: "sides of a constructed equilateral triangle",
  premiseError: (s, p) => (s.cited ?? []).some((c) => c.unit === "tool.equilateral" && p.every((x) => c.pts.includes(x))) ? null : "These three points are not a triangle built with the equilateral construction.",
  follows: (_s, [a, b, c]) => [[seg(a, b), seg(a, c)], [seg(a, b), seg(b, c)], [seg(a, c), seg(b, c)]],
  conclusionSegs: (_s, [a, b, c]) => [seg(a, b), seg(a, c), seg(b, c)],
  deps: (_s, [a, b, c]) => [`cite:${a}`, `cite:${b}`, `cite:${c}`], // only the apex's citation exists
};
const sidesSpec = inferenceSpec(equilateralSidesDef);

export const EQUILATERAL_TOOL: SkillModule<EState> = {
  unit: "tool.equilateral", role: "execute", node: "equilateral-on-segment", moves: [citeEquilateral, sidesSpec],
  annotations: {
    "cite construction": { goal: "Get a point as far from both ends of a segment as they are from each other.", direction: "Tap the triangle tool, tap {0}{1}, and choose side {2}.", why: "The construction is already proved, so it can be used as one step." },
    "state with reason": { goal: "Say what the construction gives you.", direction: "Tap the card for the constructed triangle, tap its three corners, then name {3} and {4}.", why: "All three sides of the constructed triangle are equal; that is what the construction proved." },
  },
  oracle: (s) => [...citeEquilateral.offers(s), ...inferenceOracle(equilateralSidesDef)(s)],
  menus: [{ site: "tools", options: ["tool.equilateral"], foils: { "tool.equilateral": "using the triangle where a different construction is needed" },
    responseModel: "With one tool on the shelf no tool choice is graded; the placement (segment and side) is the player's." }],
};

