// The component of `compose_units` (grade 4): a count of ten or more of one place-value unit, as a count of the next
// larger unit and fewer than ten of the first. Notes 163 (the tests) and 169 (the framework).
//
// The method (the skill's rules `group` and `trade`): split the count into as many groups of ten as it holds, and
// what is left over; trade each group of ten for one of the next larger unit, the leftover beside them.
//
// The picture: the count and its unit are a card (nothing on the screen is `c` things long: no heap, no ruler, no
// mark). Ten lanes lie under it, each a strip ten squares high and a hundred columns long, drawn alike whatever the
// count is. A ribbon is laid in them by hand, a column of ten squares being one group: the ribbon's handle (on the
// left, on the first lane) is taken to where the ribbon is to end, and the ribbon follows it, lane after lane (a
// full lane holds a hundred groups, ten lanes a thousand: a count of 10,000 is a thousand groups). Beside the lanes a
// stack of single squares, "left over", has its own handle that is pulled up as high as it is to stand (the same
// squares, so ten of them are one group's worth). On the right a shelf of the unit names, one block each, in the
// order of the alphabet (nothing there is in the order of the units): a block carried onto the lanes swaps every
// column of the ribbon for one block of that unit.
//
// Own steps (the rules `group` and `trade`; each one drag):
//   cu.group   the ribbon's handle taken to where it is to end, and the leftover's handle pulled to its height; the
//              first of the two is a `part`, the second (or either again, after both have been set) the step, [c, u]
//              giving [groups, left over]: rule `group`. The player supplies both numbers by how far each is
//              taken: the number of groups (columns laid, whole lanes and the columns of the last) and the number
//              of single squares left over. No lane, column or height is marked, the count shows nowhere as a
//              length (nothing is laid until the hand lays it), and while a handle is held the numbers beside the
//              ribbon give way to dots, so no place says which one is the right one.
//   cu.trade   a unit block carried onto the lanes: every column becomes one block of that unit (rule `trade`),
//              the groups and what is left over beside them, giving the count in the next larger unit and the
//              first unit, as text. The player supplies the unit: the one groups of ten of u are traded for. The
//              shelf lists the units in alphabetical order, all alike, and a block is carried to the same place
//              whichever it is, so neither the order nor the place says which one is right. A block carried does
//              not leave the shelf: it is a supply.
// The result is the text the pieces make once the trade is made. Its pieces: `big` (the blocks, with their count) and
// `rest` (what is left over of the first unit), each drawn as a chip at the top, which a caller's own steps can take.
//
// What the component does by itself, each predictable at a glance and none working anything out: the ribbon
// follows the hand and fills a lane's columns before it goes on to the next (a lane holds a hundred columns); a
// handle let go settles on the nearest whole column (or square); the numbers beside a ribbon read off the
// columns and squares laid (they hide while a handle is held); a block carried onto the lanes turns every
// column into one block, one for one, and gives the block's own name; whoever pulls a handle again makes the
// step again, and a trade made before is undone.
import type { ReactElement } from "react";
import type { Draggable } from "dragology";
import { param, translate } from "dragology";
import { begin, blind, own, part, shows, type ComponentDef, type ComponentState, type Givens, type Value } from "../framework";

export const GROUP = "cu.group";
export const TRADE = "cu.trade";

/** The place-value units, smallest first. */
export const LADDER = ["hundredths", "tenths", "ones", "tens", "hundreds", "thousands", "ten thousands", "hundred thousands", "millions"];
/** What the player is offered to trade for: every unit but the smallest, in alphabetical order. */
export const SHELF = LADDER.slice(1).sort();
/** The unit as the ladder names it, from a unit written singular or plural. */
export function unitName(u: string): string {
  const t = u.toLowerCase().replace(/-/g, " ").replace(/\s+/g, " ").trim();
  const plural = (x: string) => (x.endsWith("s") ? x : x + "s");
  return LADDER.find((n) => n === plural(t)) ?? t;
}
/** The next larger unit's name, by the ladder. */
export const nextUnit = (u: string): string => LADDER[LADDER.indexOf(unitName(u)) + 1] ?? "";

export type UnitsState = ComponentState & {
  c: number;
  u: string;
  /** Columns of ten laid, and whether the ribbon's handle has been let go yet. */
  g: number;
  gSet: boolean;
  /** Single squares left over, and whether that handle has been let go yet. */
  r: number;
  rSet: boolean;
  /** The ribbon's handle (where the hand has it, in the picture) and the leftover's (its height). */
  hg: { x: number; y: number };
  hr: { y: number };
  /** The unit the columns were traded for, once a block has been carried onto the lanes. */
  traded?: string;
  /** The id of the piece the last drop moved. */
  piece?: string;
  /** In a preview of a drop only: where the block being carried would be drawn. */
  ghost?: { id: string; x: number; y: number };
};

// ---- layout ---------------------------------------------------------------------------------------------
const CELL = 6; // one square
const COLS = 100; // columns in a lane
const LANES = 10;
const MAXG = COLS * LANES;
const X0 = 30, Y0 = 86, PITCH = 74, LANE_H = 10 * CELL;
const laneTop = (i: number) => Y0 + i * PITCH;
const laneMid = (i: number) => laneTop(i) + LANE_H / 2;
const LEFT = { x: 668, base: Y0 + LANE_H }; // the stack of single squares
const SHELF_X = 740, SHELF_Y = Y0 + 4;
const BOARD = { x: X0 - 10, y: Y0 - 12, w: COLS * CELL + 20, h: LANES * PITCH - 2 };
export const SIZE = { w: 930, h: Y0 + LANES * PITCH + 4 };

/** The columns laid for a handle at (x, y): the lane it is over, then how far along it is. */
export function columnsAt(x: number, y: number): number {
  const lane = Math.min(LANES - 1, Math.max(0, Math.floor((y - (Y0 - (PITCH - LANE_H) / 2)) / PITCH)));
  const col = Math.min(COLS, Math.max(0, Math.round((x - X0) / CELL)));
  return lane * COLS + col;
}
/** The squares left over for a handle at height y. */
export const squaresAt = (y: number): number => Math.min(10, Math.max(0, Math.round((LEFT.base - y) / CELL)));
/** Where the ribbon's handle sits for g columns: the end of the ribbon. */
export function handleOf(g: number): { x: number; y: number } {
  const lane = Math.max(0, Math.ceil(g / COLS) - 1);
  return { x: X0 + (g - lane * COLS) * CELL, y: laneMid(lane) };
}
const handleR = (r: number) => ({ y: LEFT.base - r * CELL });

// ---- whether a step is the base's ----------------------------------------------------------------------
/** The value of one unit, as a power of ten (hundredths -2, ones 0, tens 1, ...). */
const power = (u: string) => LADDER.indexOf(unitName(u)) - 2;
/** Whether a step on these values is the base's, read from the base list's words: `place_value_within_1000` takes a
 *  whole number below 1,000 and gives its hundreds, tens and ones, so a count of ones or tens whose amount is below
 *  1,000 and that is itself below 100 (a two-digit number: its tens digit is the groups, its ones digit what is
 *  left) is read off as digits; naming the next unit (tens, hundreds) is the same entry. A count of 100 or more,
 *  or of any larger unit, is not: its groups are a number of two or more digits. The component carries both kinds
 *  out the same way: nothing before the move tells them apart. */
export function isBase(rule: string, c: number, u: string): boolean {
  if (rule !== GROUP && rule !== TRADE) return false;
  const p = power(u);
  return p >= 0 && c < 100 && c * 10 ** p < 1000;
}

// ---- the start and the drops (every target state is built with `own` or `part`) ------------------------
function start(g: Givens): UnitsState {
  return begin("compose_units", {
    c: g.c as number, u: String(g.u), g: 0, gSet: false, r: 0, rSet: false,
    hg: handleOf(0), hr: handleR(0),
  });
}
const undone = { traded: undefined } as const;
/** The ribbon's handle let go at g columns. */
export function ribbonDrop(s: UnitsState, g: number): UnitsState {
  const next = { g, gSet: true, hg: handleOf(g), ...undone, piece: "hg", ghost: undefined };
  return s.rSet ? own(s, GROUP, [s.c, s.u], { groups: g, left: s.r, unit: s.u }, next) : part(s, GROUP, next);
}
/** The leftover's handle let go at r squares. */
export function leftDrop(s: UnitsState, r: number): UnitsState {
  const next = { r, rSet: true, hr: handleR(r), ...undone, piece: "hr", ghost: undefined };
  return s.gSet ? own(s, GROUP, [s.c, s.u], { groups: s.g, left: r, unit: s.u }, next) : part(s, GROUP, next);
}
/** The text the pieces make: the blocks and what is left over of the first unit (left out when none is left). */
export const textOf = (g: number, name: string, r: number, u: string): string => `${g} ${name}` + (r > 0 ? ` ${r} ${u}` : "");
/** A block of `name` carried onto the lanes: every column traded for one. */
export function tradeDrop(s: UnitsState, name: string): UnitsState {
  return own(s, TRADE, [s.g, s.r, s.u], textOf(s.g, name, s.r, s.u), { traded: name, piece: bid(name), ghost: undefined });
}
const ribbonDrops = (s: UnitsState): UnitsState[] => Array.from({ length: MAXG + 1 }, (_, g) => g).filter((g) => g !== s.g || !s.gSet).map((g) => ribbonDrop(s, g));
const leftDrops = (s: UnitsState): UnitsState[] => Array.from({ length: 11 }, (_, r) => r).filter((r) => r !== s.r || !s.rSet).map((r) => leftDrop(s, r));
const tradeDrops = (s: UnitsState): UnitsState[] => SHELF.filter((n) => n !== s.traded).map((n) => tradeDrop(s, n));
const moves = (s: UnitsState): UnitsState[] => [...ribbonDrops(s), ...leftDrops(s), ...tradeDrops(s)];
const dragged = (to: UnitsState): string => to.piece as string;

const bid = (name: string) => `blk-${name.replace(/ /g, "-")}`;
const result = (s: UnitsState): Value | undefined => (s.traded === undefined ? undefined : textOf(s.g, s.traded, s.r, s.u));

// ---- drawing --------------------------------------------------------------------------------------------
const COL = { ink: "#0f172a", muted: "#64748b", line: "#94a3b8", faint: "#e2e8f0", zone: "#f8fafc", cell: "#bfdbfe", grid: "#60a5fa", five: "#1d4ed8", blk: "#f59e0b", blkLine: "#b45309", left: "#a7f3d0", leftLine: "#047857" };

const draggable: Draggable<UnitsState> = (props) => {
  const { state: s, d, draggedId } = props;
  const z = (id: string) => (draggedId === id ? "/1" : false);
  const els: ReactElement[] = [];
  const holdG = draggedId === "hg", holdR = draggedId === "hr";

  els.push(
    <defs>
      <pattern id="cells" width={CELL} height={CELL} patternUnits="userSpaceOnUse"><path d={`M ${CELL} 0 V ${CELL} H 0`} fill="none" stroke={COL.grid} strokeWidth={1} /></pattern>
      <pattern id="tens" width={10 * CELL} height={CELL} patternUnits="userSpaceOnUse"><path d={`M ${10 * CELL} 0 V ${CELL}`} fill="none" stroke={COL.five} strokeWidth={2} /></pattern>
      <pattern id="singles" width={CELL} height={CELL} patternUnits="userSpaceOnUse"><path d={`M ${CELL} 0 V ${CELL} H 0`} fill="none" stroke={COL.leftLine} strokeWidth={1} /></pattern>
      <pattern id="blocks" width={CELL} height={10 * CELL} patternUnits="userSpaceOnUse"><path d={`M ${CELL} 0 V ${10 * CELL}`} fill="none" stroke={COL.blkLine} strokeWidth={1} /></pattern>
    </defs>,
  );

  // the count and its unit, unless a caller already shows them
  const showC = shows(s, "c"), showU = shows(s, "u");
  if (showC || showU) els.push(
    <g id="card" transform={translate(24, 10)}>
      <rect width={showC && showU ? 250 : 130} height={46} rx={10} fill="#ffffff" stroke={COL.ink} strokeWidth={2} />
      <text transform={translate(14, 33)} fontSize={28} fontFamily="monospace" fill={COL.ink}>{`${showC ? s.c : ""}${showC && showU ? " " : ""}${showU ? s.u : ""}`}</text>
    </g>,
  );

  // the lanes, drawn alike whatever the count is
  els.push(
    <g id="board" transform={translate(BOARD.x, BOARD.y)}>
      <rect width={BOARD.w} height={BOARD.h} rx={10} fill="#ffffff" stroke={COL.line} strokeWidth={1.5} />
    </g>,
  );
  for (let i = 0; i < LANES; i++) els.push(
    <g id={`lane-${i}`} transform={translate(X0, laneTop(i))}>
      <rect width={COLS * CELL} height={LANE_H} fill={COL.zone} stroke={COL.faint} strokeWidth={1} />
    </g>,
  );

  // the ribbon: whole lanes, then the columns of the last
  const cols = holdG ? columnsAt(s.hg.x, s.hg.y) : s.g;
  const blocks = s.traded !== undefined && !holdG;
  for (let i = 0; i * COLS < cols; i++) {
    const w = Math.min(COLS, cols - i * COLS) * CELL;
    els.push(
      <g id={`ribbon-${i}`} transform={translate(X0, laneTop(i))}>
        <rect width={w} height={LANE_H} fill={blocks ? COL.blk : COL.cell} />
        <rect width={w} height={LANE_H} fill={blocks ? "url(#blocks)" : "url(#cells)"} />
        <rect width={w} height={LANE_H} fill="url(#tens)" fillOpacity={blocks ? 0 : 1} />
        <rect width={w} height={LANE_H} fill="none" stroke={blocks ? COL.blkLine : COL.five} strokeWidth={1.5} />
      </g>,
    );
  }
  // the stack of single squares
  const sq = holdR ? squaresAt(s.hr.y) : s.r;
  els.push(
    <g id="left" transform={translate(LEFT.x, Y0)}>
      <rect transform={translate(-10, -34)} width={46} height={LANE_H + 62} rx={8} fill={COL.zone} stroke={COL.line} strokeWidth={1.5} strokeDasharray="6 4" />
      <text transform={translate(13, LANE_H + 22)} textAnchor="middle" fontSize={13} fill={COL.muted}>left over</text>
    </g>,
    <g id="stack" transform={translate(LEFT.x + 9, LEFT.base - sq * CELL)}>
      <rect width={CELL} height={sq * CELL} fill={COL.left} />
      <rect width={CELL} height={sq * CELL} fill="url(#singles)" />
      <rect width={CELL} height={sq * CELL} fill="none" stroke={COL.leftLine} strokeWidth={sq ? 1.5 : 0} />
    </g>,
  );

  // the numbers beside the ribbon, read off what is laid; the unit once traded
  const pulling = holdG || holdR;
  const big = !s.gSet ? null : pulling ? "…" : `${s.g}${s.traded !== undefined ? " " + s.traded : ""}`;
  const rest = !s.rSet ? null : pulling ? "…" : s.traded !== undefined && s.r === 0 ? null : `${s.r}${s.traded !== undefined ? " " + s.u : ""}`;
  if (big !== null) els.push(
    <g id="big" transform={translate(300, 10)}>
      <rect width={Math.max(60, 24 + 16 * big.length)} height={46} rx={10} fill={s.traded !== undefined ? "#fef3c7" : "#ffffff"} stroke={COL.ink} strokeWidth={2} />
      <text transform={translate(12, 33)} fontSize={26} fontFamily="monospace" fill={COL.ink}>{big}</text>
    </g>,
  );
  if (rest !== null) els.push(
    <g id="rest" transform={translate(300 + Math.max(60, 24 + 16 * (big ?? "").length) + 16, 10)}>
      <rect width={Math.max(60, 24 + 16 * rest.length)} height={46} rx={10} fill="#ffffff" stroke={COL.ink} strokeWidth={2} />
      <text transform={translate(12, 33)} fontSize={26} fontFamily="monospace" fill={COL.ink}>{rest}</text>
    </g>,
  );

  // the handles
  const hx = s.hg.x, hy = s.hg.y; // not clamped: `vary` needs the handle to follow its parameters everywhere
  const dragG = () => d.vary(s, [param("hg", "x"), param("hg", "y")]).onDrop((q: UnitsState) => ribbonDrop(s, columnsAt(q.hg.x, q.hg.y)));
  els.push(
    <g id="hg" transform={translate(hx, hy)} dragologyZIndex={z("hg")} dragologyOnDrag={dragG as never} style={{ cursor: "grab" }}>
      <rect transform={translate(-9, -22)} width={18} height={44} rx={5} fill="#e2e8f0" stroke={COL.muted} strokeWidth={1.5} />
      <text transform={translate(0, 5)} textAnchor="middle" fontSize={15} fill={COL.ink}>⇆</text>
    </g>,
  );
  const ry = s.hr.y;
  const dragR = () => d.vary(s, [param("hr", "y")]).onDrop((q: UnitsState) => leftDrop(s, squaresAt(q.hr.y)));
  els.push(
    <g id="hr" transform={translate(LEFT.x + 12, ry)} dragologyZIndex={z("hr")} dragologyOnDrag={dragR as never} style={{ cursor: "ns-resize" }}>
      <rect transform={translate(-18, -7)} width={36} height={14} rx={5} fill="#e2e8f0" stroke={COL.muted} strokeWidth={1.5} />
      <text transform={translate(0, 4)} textAnchor="middle" fontSize={12} fill={COL.ink}>⇅</text>
    </g>,
  );

  // the shelf of unit blocks, a supply: each is carried onto the lanes
  els.push(
    <g id="shelf" transform={translate(SHELF_X - 12, SHELF_Y - 18)}>
      <rect width={190} height={SHELF.length * 46 + 14} rx={10} fill={COL.zone} stroke={COL.line} strokeWidth={1.5} />
    </g>,
  );
  SHELF.forEach((name, i) => {
    const target = { ...tradeDrop(s, name), ghost: { id: bid(name), x: BOARD.x + BOARD.w / 2, y: BOARD.y + 90 } };
    const drag = () => d.closest([target, s]).with(blind(s)).withFloating().whenFar(s, { gap: 260 }).onDrop((t: UnitsState) => ({ ...t, ghost: undefined }));
    const at = s.ghost?.id === bid(name) ? { x: s.ghost.x - 80, y: s.ghost.y - 17 } : { x: SHELF_X, y: SHELF_Y + i * 46 };
    els.push(
      <g id={bid(name)} transform={translate(at.x, at.y)} dragologyZIndex={z(bid(name))} dragologyOnDrag={drag as never} style={{ cursor: "grab" }}>
        <rect width={166} height={34} rx={8} fill="#fef3c7" stroke={COL.blkLine} strokeWidth={2} />
        <text transform={translate(83, 24)} textAnchor="middle" fontSize={19} fill={COL.ink}>{name}</text>
      </g>,
    );
  });
  return <g>{els}</g>;
};

export const composeUnits: ComponentDef<UnitsState> = {
  skill: "compose_units",
  start,
  draggable,
  moves,
  dragged,
  result,
  resultPieces: (s) => (s.traded === undefined ? [] : [{ id: "big", value: `${s.g} ${s.traded}` }, ...(s.r > 0 ? [{ id: "rest", value: `${s.r} ${s.u}` }] : [])]),
  size: SIZE,
};
