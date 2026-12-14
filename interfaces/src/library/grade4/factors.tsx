// The component of `factors` (grade 4): every whole number that divides a number with no remainder, 1 and itself
// included, each listed once. Notes 163 (the tests) and 169 (the framework).
//
// The method: find the number's factor pairs (the contained skill `factor_pairs`, called, never copied), then
// list the numbers of those pairs, each once. The picture: the number as a card; the player drops it into the
// frame on the left, which starts `factor_pairs`' own component there (its rectangle, shelf and bin, drawn by it,
// scaled to fit). Beside it, a tile for each side of each pair on its shelf, and a tray, "factors". The player
// drags tiles one at a time into the tray; the tray is the result, in the order the tiles came.
//
// The skill's definition lists no own-step rules, so the step is decided here, from the definition and the
// method ("list the numbers of the pairs, each once"):
//   fac.list   carry one tile (one side of one pair on the shelf) to the tray. inputs [n, [a, b], v, listed],
//              result the list with v added. Never base: the method's decision of what to list, and what not to
//              list twice (a number times itself shows two tiles; a number in two pairs shows it twice), is
//              the player's, and the screen shows neither which tiles repeat a listed number nor how many
//              there should be. Right when [a, b] is a pair of n (a x b = n), v is a or b, and v is not listed
//              yet. Any tile goes to the tray as it is, a repeat too.
// Not a step with a drag: finding the pairs (the contained component's, drawn and dragged inside it), and
// stopping.
// The caller's step is the one drop of the number card into the frame: it starts `factor_pairs` on {n}.
import type { ReactElement } from "react";
import type { Draggable } from "dragology";
import { translate } from "dragology";
import { begin, call, callResult, drawCall, own, type ComponentDef, type ComponentState, type Value } from "../framework";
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
const K = 0.66; // the contained component's scale
const EMBED = { x: 8, y: 20 };
const FRAME = { x: 8, y: 20, w: 900 * K, h: 620 * K };
const PANEL_X = 628;
const TW = 40, TH = 34;
const CARD = { x: PANEL_X + 40, y: 120, w: 130, h: 62 };
const tileHome = (i: number, k: number) => ({ x: PANEL_X + (i % 2) * 138 + k * 46, y: 54 + Math.floor(i / 2) * 44 });
const TRAY = { x: PANEL_X, y: 300, w: 262, h: 190 };
const slot = (j: number) => ({ x: TRAY.x + 8 + (j % 6) * 42, y: TRAY.y + 36 + Math.floor(j / 6) * 38 });

const pairsOf = (s: FactorsState): Pair[] => (callResult(s, factorPairs, FP) as Pair[] | undefined) ?? [];
const tid = (i: number, k: number) => `tile-${i}-${k}`;
type Tile = { id: string; i: number; k: number; v: number };
const tilesOf = (s: FactorsState): Tile[] => pairsOf(s).flatMap((p, i) => [0, 1].map((k) => ({ id: tid(i, k), i, k, v: p[k] })));

function start(g: Record<string, Value>): FactorsState {
  return begin("factors", { n: g.n as number, taken: [] as string[], listed: [] as number[] });
}

/** The drop of the number card: starts the contained component. */
export function callDrop(s: FactorsState): FactorsState[] {
  return s.calls[FP] ? [] : [call(s, factorPairs, FP, { n: s.n })];
}
/** The drop of one tile into the tray. */
export function takeDrop(s: FactorsState, t: Tile): FactorsState {
  const p = pairsOf(s)[t.i];
  return own(s, LIST, [s.n, p, t.v, s.listed], [...s.listed, t.v], { taken: [...s.taken, t.id], listed: [...s.listed, t.v], tile: t.id });
}
export function takeDrops(s: FactorsState): FactorsState[] {
  return tilesOf(s).filter((t) => !s.taken.includes(t.id)).map((t) => takeDrop(s, t));
}
function moves(s: FactorsState): FactorsState[] {
  return [...callDrop(s), ...takeDrops(s)];
}
function dragged(to: FactorsState): string {
  const r = to.steps[to.steps.length - 1];
  return r.kind === "call" ? "card" : (to.tile as string);
}

// ---- drawing --------------------------------------------------------------------------------------------
const COL = { ink: "#0f172a", muted: "#64748b", faint: "#cbd5e1", tile: "#fef3c7", tileLine: "#b45309", tray: "#f8fafc" };

function Tile({ v }: { v: number }) {
  return (
    <g>
      <rect width={TW} height={TH} rx={7} fill={COL.tile} stroke={COL.tileLine} strokeWidth={1.4} />
      <text transform={translate(TW / 2, TH / 2 + 6)} textAnchor="middle" fontSize={String(v).length > 2 ? 15 : 19} fontFamily="monospace" fill={COL.ink}>{v}</text>
    </g>
  );
}

const draggable: Draggable<FactorsState> = (props) => {
  const { state: s, d, draggedId } = props;
  const z = (id: string) => (draggedId === id ? "/1" : false);
  const spec = (cands: FactorsState[]) => () => d.closest(cands).withFloating().whenFar(s, { gap: 70 });
  // a tile is carried into the tray: anywhere on it (or near it) counts
  const tileSpec = (c: FactorsState) => () => d.closest([c]).withFloating().whenFar(s, { gap: 170 });
  const els: ReactElement[] = [];
  const called = !!s.calls[FP];

  // the number card: dropped into the frame it starts the contained component, and then sits where that one
  // writes its number
  const home = called ? { x: EMBED.x + 90 * K, y: EMBED.y + 36 * K, k: K } : { x: CARD.x, y: CARD.y, k: 1 };
  if (called) els.push(<g id="pairs-work" transform={`translate(${EMBED.x} ${EMBED.y}) scale(${K})`}>{drawCall(props, factorPairs, FP)}</g>);
  else els.push(<rect id="frame" transform={translate(FRAME.x, FRAME.y)} width={FRAME.w} height={FRAME.h} rx={8} fill="none" stroke={COL.faint} strokeDasharray="6 5" />);
  els.push(
    <g id="card" transform={`translate(${home.x} ${home.y}) scale(${home.k})`} dragologyZIndex={z("card")} {...(called ? {} : { dragologyOnDrag: (() => d.closest(callDrop(s)).withFloating().whenFar(s, { gap: 700 })) as never })} style={{ cursor: called ? "default" : "grab" }}>
      <rect width={CARD.w} height={CARD.h} rx={10} fill="#ffffff" stroke={COL.ink} strokeWidth={2} />
      <text transform={translate(CARD.w / 2, 44)} textAnchor="middle" fontSize={36} fontFamily="monospace" fill={COL.ink}>{s.n}</text>
    </g>,
  );

  els.push(
    <g id="tray" transform={translate(TRAY.x, TRAY.y)}>
      <rect width={TRAY.w} height={TRAY.h} rx={10} fill={COL.tray} stroke={COL.muted} strokeWidth={1.5} />
      <text transform={translate(10, 22)} fontSize={15} fill={COL.muted}>factors</text>
    </g>,
  );
  // the tiles: one for each side of each pair on the shelf; carried ones sit in the tray
  const tiles = tilesOf(s);
  for (const t of tiles) {
    const j = s.taken.indexOf(t.id);
    const at = j >= 0 ? slot(j) : tileHome(t.i, t.k);
    els.push(
      <g id={t.id} transform={translate(at.x, at.y)} dragologyZIndex={z(t.id)} {...(j >= 0 ? {} : { dragologyOnDrag: tileSpec(takeDrop(s, t)) as never })} style={{ cursor: j >= 0 ? "default" : "grab" }}>
        <Tile v={t.v} />
      </g>,
    );
  }

  return <g>{els}</g>;
};

export const factors: ComponentDef<FactorsState> = {
  skill: "factors",
  start,
  draggable,
  moves,
  dragged,
  result: (s) => (s.listed.length ? s.listed : undefined),
  size: { w: 900, h: 500 },
};
