// The component of `factors` (grade 4): every whole number that divides a number with no remainder, 1 and itself
// included, each listed once. Notes 163 (the tests) and 169 (the framework).
//
// The method: find the number's factor pairs (the contained skill `factor_pairs`, called, never copied), then
// list the numbers of those pairs, each once. The picture: `factor_pairs`' own component on the left (its
// board and list of pairs, drawn by it), started on the number from the outset, since the method always
// begins there; the number shows once, here, above it. Each pair in its list shows its two sides as chips. On
// the right, a tray, "factors". The player carries chips from that list, one at a time, into the tray: the same
// chips, which then sit in the tray, not copies of them (interfaces/README.md, "Built to be contained"). The tray
// is the result, in the order the chips came.
//
// The skill's definition lists no own-step rules, so the step is decided here, from the definition and the
// method ("list the numbers of the pairs, each once"):
//   fac.list   carry one side of one pair in the list of pairs to the tray. inputs [n, [a, b], v, listed], result the
//              list with v added. Never base: the method's decision of what to list, and what not to list twice
//              (a number times itself shows two chips; a number in two pairs shows it twice), is the player's,
//              and the screen shows neither which chips repeat a listed number nor how many there should be.
//              Right when [a, b] is a pair of n (a x b = n), v is a or b, and v is not listed yet. Any chip goes
//              to the tray as it is, a repeat too.
// Not a step with a drag: finding the pairs (the contained component's, drawn and dragged inside it), calling
// it (the method's only way in, so it is called at the start, not by a drop), and stopping.
import type { ReactElement } from "react";
import type { Draggable } from "dragology";
import { translate } from "dragology";
import { begin, call, callResult, drawCall, own, shows, type ComponentDef, type ComponentState, type Value } from "../framework";
import { factorPairs, type Pair } from "./factor_pairs";

export type FactorsState = ComponentState & {
  n: number;
  taken: string[]; // ids of the tiles carried to the tray, in order
  listed: number[]; // the tray: what each carried tile held
  tile?: string; // the tile of the last drop
};

export const LIST = "fac.list";
const FP = "fp";

// ---- layout ---------------------------------------------------------------------------------------------
const K = 0.7; // the contained component's scale
const EMBED = { x: 0, y: 0, k: K };
const PANEL_X = 700;
const TC = 0.8; // a chip's scale in the tray, from its size in `factor_pairs`
const TRAY = { x: PANEL_X, y: 60, w: 270, h: 420 };
// a chip's left edge; a rod's own origin is its column, 54 to the right of its box
const slot = (j: number) => ({ x: TRAY.x + 14 + (j % 4) * 64, y: TRAY.y + 44 + Math.floor(j / 4) * 100 });
const slotOf = (id: string, j: number) => { const p = slot(j); return /rod-/.test(id) ? { x: p.x + 54 * TC, y: p.y } : p; };
const CARD = { x: 20 * K, y: EMBED.y + 4 * K, w: 130, h: 44 }; // drawn at the contained component's scale

const pairsOf = (s: FactorsState): Pair[] => (callResult(s, factorPairs, FP) as Pair[] | undefined) ?? [];
/** A chip in the list of pairs: one side of one pair, by its id in `factor_pairs` (the rod and the count of each array on its bench). */
type Chip = { id: string; i: number; v: number };
const chipsOf = (s: FactorsState): Chip[] =>
  s.calls[FP] ? (factorPairs.resultPieces!(s.calls[FP] as never) ?? []).map((c, j) => ({ id: c.id, i: Math.floor(j / 2), v: c.value as number })) : [];

function start(g: Record<string, Value>): FactorsState {
  const s = begin("factors", { n: g.n as number, taken: [] as string[], listed: [] as number[] });
  return call(s, factorPairs, FP, { n: s.n }, {}, ["n"]);
}

/** The drop of one chip into the tray. */
export function takeDrop(s: FactorsState, t: Chip): FactorsState {
  const p = pairsOf(s)[t.i];
  return own(s, LIST, [s.n, p, t.v, s.listed], [...s.listed, t.v], { taken: [...s.taken, t.id], listed: [...s.listed, t.v], tile: t.id });
}
export function takeDrops(s: FactorsState): FactorsState[] {
  return chipsOf(s).filter((t) => !s.taken.includes(t.id)).map((t) => takeDrop(s, t));
}
function moves(s: FactorsState): FactorsState[] {
  return takeDrops(s);
}
function dragged(to: FactorsState): string {
  return `${FP}.${to.tile as string}`;
}

// ---- drawing --------------------------------------------------------------------------------------------
const COL = { ink: "#0f172a", muted: "#64748b", tray: "#f8fafc" };

const draggable: Draggable<FactorsState> = (props) => {
  const { state: s, d } = props;
  // a chip is carried into the tray: anywhere in or near it counts
  const chipSpec = (c: FactorsState) => () => d.closest([c]).withFloating().whenFar(s, { gap: 170 });
  const els: ReactElement[] = [];

  els.push(
    <g id="tray" transform={translate(TRAY.x, TRAY.y)}>
      <rect width={TRAY.w} height={TRAY.h} rx={10} fill={COL.tray} stroke={COL.muted} strokeWidth={1.5} />
      <text transform={translate(12, 24)} fontSize={16} fill={COL.muted}>factors</text>
    </g>,
  );
  const chips = new Map(chipsOf(s).map((c) => [c.id, c]));
  els.push(
    <g id="pairs-work">
      {drawCall(props, factorPairs, FP, {
        frame: EMBED,
        carry: (id) => (chips.has(id) && !s.taken.includes(id) ? chipSpec(takeDrop(s, chips.get(id)!)) : undefined),
        place: (id) => { const j = s.taken.indexOf(id); return j >= 0 ? { ...slotOf(id, j), k: TC } : undefined; },
      })}
    </g>,
  );
  // the number, unless a caller already shows it
  if (shows(s, "n")) els.push(
    <g id="card" transform={`${translate(CARD.x, CARD.y)} scale(${K})`}>
      <rect width={CARD.w} height={CARD.h} rx={10} fill="#ffffff" stroke={COL.ink} strokeWidth={2} />
      <text transform={translate(CARD.w / 2, 33)} textAnchor="middle" fontSize={30} fontFamily="monospace" fill={COL.ink}>{s.n}</text>
    </g>,
  );
  return <g>{els}</g>;
};

export const factors: ComponentDef<FactorsState> = {
  skill: "factors",
  start,
  draggable,
  moves,
  dragged,
  result: (s) => (s.listed.length ? s.listed : undefined),
  resultPieces: (s) => s.taken.map((id, j) => ({ id: `${FP}.${id}`, value: s.listed[j] })),
  size: { w: 980, h: 500 },
};
