// Blocks already standing, with nothing written under them: what a problem shows when the player is to work back from
// blocks to a digit and its place. The blocks are the ones "What digits are worth" stands on its ground, the same size
// there and here. Nothing on it can be moved.
import { translate, type Svgx } from "dragology";
import { C } from "../look";
import type { Kind } from "../table";
import { heap } from "./place_value";

type S = { of: { d: number; z: number }[] };
const W = 700, H = 170, GROUND = 320;
// the heaps stand together in the middle, so that where one stands says nothing about which digit it is
const PITCH = 170;

export const pile: Kind<S> = {
  kind: "pile",
  name: "Blocks",
  scene: true,
  tools: [],
  skills: {},
  /** `of`: the heaps, as the numbers they stand for, such as "400,20". */
  start: (g) => ({
    of: String(g.of ?? "").split(",").filter((x) => /^[1-9]0{0,3}$/.test(x)).map((x) => ({ d: Number(x[0]), z: x.length - 1 })),
  }),
  size: () => ({ w: W, h: H }),
  draw: (s): Svgx => (
    <g>
      <rect width={W} height={H} rx={14} fill={C.table} stroke={C.line} strokeWidth={1.5} />
      <rect transform={translate(12, H - 16)} width={W - 24} height={3} rx={1.5} fill={C.muted} />
      {s.of.map(({ d, z }, i) => (
        <g id={`heap${i}`} transform={translate(0, H - 16 - GROUND)}>{heap(i, d, z, W / 2 + (i - (s.of.length - 1) / 2) * PITCH, PITCH - 24)}</g>))}
    </g>),
  drops: () => [],
  card: () => "Blocks",
  samples: [{ of: "3" }, { of: "400,20" }, { of: "9000,9" }, {}],
};
