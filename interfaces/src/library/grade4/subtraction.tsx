// "Subtract": what must be added, column by column. A column's lower digit stands as a line of beads, and beside it
// the player stands a second line, a rod from the rack, to bring the two to the upper digit, or to ten more. After a
// column that took ten more the player sets one more bead on the next one's line. The screen never totals the two
// lines and never marks a ten. The difference is the rods that were stood.
import { translate, type Svgx } from "dragology";
import { C, digit, place, slot } from "../look";
import type { Drop, Inlet, Kind, Outlet, Rect, Ui } from "../table";

/** A rod stood on a column: its size, and its id as a piece. */
type Rod = { k: number; id: string };
type Col = { rod?: Rod; one?: string };
type S = {
  a?: string;
  b?: string;
  /** The number was carried in, not given: until work starts, another may be carried in its stead. */
  carriedA?: boolean;
  carriedB?: boolean;
  /** By place: 0 is the ones. */
  cols: Record<number, Col>;
  /** The id of the rod of each size now in the rack, and of the single bead there. A rod that is taken out leaves a
   *  new one behind it, so the one in the hand is the one that lands. */
  rack: string[];
  spare: string;
  next: number;
};

const given = (v: unknown) => (v !== undefined && /^\d{1,5}$/.test(String(v)) ? String(v).replace(/^0+(?=\d)/, "") : undefined);

// ---- the values ----------------------------------------------------------------------------------------------------
/** The digit of a number at place i, if it has one. */
const at = (n: string | undefined, i: number) => (n === undefined || i >= n.length ? undefined : Number(n[n.length - 1 - i]));
const used = (s: S) => Object.entries(s.cols).filter(([, c]) => c.rod || c.one !== undefined).map(([i]) => Number(i));
/** How many columns there are: as many as the longer number has; three while neither is there. */
const columns = (s: S) => Math.max(s.a === undefined && s.b === undefined ? 3 : 1, s.a?.length ?? 0, s.b?.length ?? 0, ...used(s).map((i) => i + 1));
const places = (s: S) => Array.from({ length: columns(s) }, (_, k) => columns(s) - 1 - k);
const done = (s: S) => s.a !== undefined && s.b !== undefined && places(s).every((i) => s.cols[i]?.rod);
const difference = (s: S) => places(s).map((i) => s.cols[i].rod!.k).join("").replace(/^0+(?=\d)/, "");

// ---- where things are ----------------------------------------------------------------------------------------------
const LEFT = 24, COL = 104, GAP = 6, RACK = 192, H = 376;
const NUM = { w: 44, h: 54 };
const A_Y = 4, B_Y = 62, TRAY_Y = 122, TRAY_H = 188, DIFF_Y = 316;
const FLOOR = TRAY_Y + TRAY_H - 6;
/** Where the two lines of a column stand: the lower digit's, and the one the player adds. */
const GIVEN_X = 32, ADDED_X = 72, PITCH = 17;
const ROW_Y = 50, ROW = 32;

const area = (s: S) => columns(s) * (COL + GAP) - GAP;
const colX = (s: S, i: number) => LEFT + (columns(s) - 1 - i) * (COL + GAP);
const rackX = (s: S) => LEFT + area(s) + 12;
/** All of the drawing: where a bead or a rod taken off a column goes, wherever no column is. */
const anywhere = (s: S): Rect => ({ x: 0, y: 0, w: rackX(s) + RACK, h: H });
const colRect = (s: S, i: number): Rect => ({ x: colX(s, i), y: 0, w: COL, h: H });
const rowRect = (s: S, y: number): Rect => ({ x: LEFT, y, w: area(s), h: NUM.h });

/** The height of the j-th bead of a line, from the bottom, with a little room after the fifth. */
const beadY = (j: number) => FLOOR - 10 - j * PITCH - (j > 4 ? 4 : 0);
const lower = (s: S, i: number) => at(s.b, i) ?? 0;

// ---- drops ---------------------------------------------------------------------------------------------------------
const set = (s: S, i: number, c: Col): S["cols"] => ({ ...s.cols, [i]: c });

/** The state with this rod on column i, the one that lay there going back to the rack. */
function lay(s: S, i: number, rod: Rod): S {
  const old = s.cols[i]?.rod, rack = [...s.rack];
  if (old) rack[old.k] = old.id;
  return { ...s, rack, cols: set(s, i, { ...s.cols[i], rod }) };
}
const lift = (s: S, i: number): S => ({ ...s, cols: set(s, i, { one: s.cols[i].one }) });
const give = (s: S, i: number, one: string): S => ({ ...s, cols: set(s, i, { ...s.cols[i], one }) });
const unbead = (s: S, i: number): S => ({ ...s, cols: set(s, i, { rod: s.cols[i].rod }) });

function drops(s: S): Drop<S>[] {
  const out: Drop<S>[] = [], list = places(s), off = anywhere(s);
  const add = { skill: "plus:ad" }, more = { skill: "take.1" };
  /** The columns that can take the single bead: a column holds one. */
  const free = list.filter((i) => s.cols[i]?.one === undefined);
  s.rack.forEach((id, k) => {
    for (const i of list) {
      const fresh = { ...s, rack: s.rack.map((r, j) => (j === k ? `rod${k}.${s.next}` : r)), next: s.next + 1 };
      out.push({ piece: id, step: add, zone: colRect(s, i), to: lay(fresh, i, { k, id }) });
    }
  });
  for (const i of free) out.push({ piece: s.spare, step: more, zone: colRect(s, i), to: give({ ...s, spare: `one.${s.next}`, next: s.next + 1 }, i, s.spare) });
  // what stands on a column goes to another, back on its own, or off anywhere else
  for (const i of list) {
    const { rod, one } = s.cols[i] ?? {};
    if (rod) {
      for (const j of list) if (j !== i) out.push({ piece: rod.id, step: add, zone: colRect(s, j), to: lay(lift(s, i), j, rod) });
      out.push({ piece: rod.id, step: "move", zone: colRect(s, i), to: s });
      out.push({ piece: rod.id, step: "move", zone: off, to: { ...lift(s, i), rack: s.rack.map((r, k) => (k === rod.k ? rod.id : r)) } });
    }
    if (one !== undefined) {
      for (const j of free) out.push({ piece: one, step: more, zone: colRect(s, j), to: give(unbead(s, i), j, one) });
      out.push({ piece: one, step: "move", zone: colRect(s, i), to: s });
      out.push({ piece: one, step: "move", zone: off, to: { ...unbead(s, i), spare: one } });
    }
  }
  return out;
}

// ---- the drawing ---------------------------------------------------------------------------------------------------
const WOOD = { face: "#f6e7c8", edge: "#b08650", floor: "#fbf2de" };
/** The colour of the beads the player adds, unlike every place's; and of the single bead while it is in no place. */
const ADDED = "#334155", LOOSE = "#9a4f2c";

/** A bead as on every component; `ringed` is the one that stands for a ten. */
function bead(fill: string, ringed = false): Svgx {
  return (
    <g>
      <circle r={9} fill={fill} />
      {ringed
        ? <g><circle r={6} fill="none" stroke={C.paper} strokeWidth={2.2} /><circle r={9} fill="none" stroke={C.ink} strokeWidth={1.5} /></g>
        : <circle transform={translate(-3, -3.2)} r={2.6} fill={C.paper} opacity={0.55} />}
    </g>);
}

/** A rod: lying in the rack, or standing on column i. The same elements both ways, so that its beads travel from one
 *  to the other. */
function rod(s: S, ui: Ui, r: Rod, i?: number): Svgx {
  const up = i !== undefined;
  const spots = Array.from({ length: r.k }, (_, j) => (up ? { x: ADDED_X, y: beadY(j) } : { x: 36 + j * PITCH + (j > 4 ? 4 : 0), y: ROW / 2 }));
  // standing, its wire comes out above its beads; a rod of no beads is the bare wire
  const top = r.k ? beadY(r.k - 1) - 17 : FLOOR - 40;
  const hit: Rect = up ? { x: ADDED_X - 16, y: top - 4, w: 32, h: FLOOR - top + 6 } : { x: 2, y: 1, w: RACK - 4, h: ROW - 2 };
  const wire = up ? { x1: ADDED_X, y1: FLOOR - 1, x2: ADDED_X, y2: top } : { x1: 28, y1: ROW / 2, x2: RACK - 8, y2: ROW / 2 };
  return (
    <g {...ui.piece(r.id)} transform={up ? translate(colX(s, i), 0) : translate(rackX(s), ROW_Y + r.k * ROW)}>
      <rect transform={translate(hit.x, hit.y)} width={hit.w} height={hit.h} rx={8} fill="transparent" />
      <line {...wire} stroke={WOOD.edge} strokeWidth={3} strokeLinecap="round" />
      <text transform={translate(15, ROW / 2 + 6)} textAnchor="middle" fontSize={18} fontWeight={700} fill={C.ink} opacity={up ? 0 : 1} pointerEvents={up ? "none" : undefined}>{String(r.k)}</text>
      {spots.map((p) => <g transform={translate(p.x, p.y)}>{bead(ADDED)}</g>)}
    </g>);
}

/** The single bead: in the rack with its name, or at the head of column i's line. */
function single(s: S, ui: Ui, id: string, i?: number): Svgx {
  const up = i !== undefined;
  const p = up ? { x: colX(s, i) + GIVEN_X, y: beadY(lower(s, i)) } : { x: rackX(s) + 78, y: 24 };
  return (
    <g {...ui.piece(id)} transform={translate(p.x, p.y)}>
      <rect transform={translate(-15, -15)} width={up ? 30 : 66} height={30} rx={9} fill="transparent" />
      {bead(up ? place(i).line : LOOSE, true)}
      <text transform={translate(16, 7)} fontSize={20} fontWeight={700} fill={C.ink} opacity={up ? 0 : 1} pointerEvents={up ? "none" : undefined}>+1</text>
    </g>);
}

function tray(s: S, i: number): Svgx {
  return (
    <g id={`col${i}`} transform={translate(colX(s, i), TRAY_Y)}>
      <rect width={COL} height={TRAY_H} rx={12} fill={WOOD.face} stroke={WOOD.edge} strokeWidth={1.5} />
      <rect transform={translate(3, 3)} width={COL - 6} height={TRAY_H - 6} rx={9} fill={WOOD.floor} />
    </g>);
}
function number(s: S, n: string | undefined, key: string, y: number): Svgx {
  if (n === undefined) return <g id={`slot${key}`}>{slot(rowRect(s, y))}</g>;
  return (
    <g id={key}>
      {[...n].map((d, k) => {
        const i = n.length - 1 - k;
        return <g id={`${key}${i}`} transform={translate(colX(s, i) + (COL - NUM.w) / 2, y)}>{digit(d, NUM)}</g>;
      })}
    </g>);
}

function draw(s: S, ui: Ui): Svgx {
  const list = places(s);
  return (
    <g>
      <g id="rack" transform={translate(rackX(s), 0)}>
        <rect width={RACK} height={H} rx={12} fill={WOOD.face} stroke={WOOD.edge} strokeWidth={1.5} />
        <rect transform={translate(3, ROW_Y - 3)} width={RACK - 6} height={H - ROW_Y} rx={9} fill={WOOD.floor} />
      </g>
      <g id="minus" transform={translate(11, B_Y + NUM.h / 2)}>
        <path d="M-8 0H8" stroke={C.ink} strokeWidth={3.5} strokeLinecap="round" />
      </g>
      {number(s, s.a, "a", A_Y)}
      {number(s, s.b, "b", B_Y)}
      {list.map((i) => tray(s, i))}
      {list.map((i) => (
        <g id={`lower${i}`}>
          {Array.from({ length: lower(s, i) }, (_, j) => (
            <g id={`l${i}.${j}`} pointerEvents="none" transform={translate(colX(s, i) + GIVEN_X, beadY(j))}>{bead(place(i).line)}</g>))}
        </g>))}
      {s.rack.map((id, k) => rod(s, ui, { k, id }))}
      {list.map((i) => (s.cols[i]?.rod ? rod(s, ui, s.cols[i].rod!, i) : null))}
      {list.map((i) => (s.cols[i]?.one === undefined ? null : single(s, ui, s.cols[i].one!, i)))}
      {single(s, ui, s.spare)}
      <g {...ui.piece("diff")}>
        <rect transform={translate(LEFT, DIFF_Y - 2)} width={area(s)} height={NUM.h + 4} rx={11} fill={C.warmFill} stroke={C.warm} strokeWidth={1.5} opacity={ui.can("diff") ? 1 : 0} />
        {list.map((i) => {
          const r = s.cols[i]?.rod;
          return (
            <g id={`d${i}`} pointerEvents="none" transform={translate(colX(s, i) + (COL - NUM.w) / 2, DIFF_Y)}>
              {r
                ? <g id={`is${i}.${r.k}`} pointerEvents="none">{digit(r.k, NUM)}</g>
                : <rect id={`none${i}`} pointerEvents="none" width={NUM.w} height={NUM.h} rx={7} fill={C.slot} stroke={C.muted} strokeWidth={1.5} />}
            </g>);
        })}
      </g>
    </g>);
}

function inlets(s: S): Inlet<S>[] {
  const out: Inlet<S>[] = [], untouched = !used(s).length;
  if (s.a === undefined || (s.carriedA && untouched)) {
    out.push({ type: "number", zone: rowRect(s, A_Y), put: (v) => { const n = given(v); return n === undefined ? s : { ...s, a: n, carriedA: true }; } });
  }
  if (s.b === undefined || (s.carriedB && untouched)) {
    out.push({ type: "number", zone: rowRect(s, B_Y), put: (v) => { const n = given(v); return n === undefined ? s : { ...s, b: n, carriedB: true }; } });
  }
  return out;
}

export const subtraction: Kind<S> = {
  kind: "subtraction",
  name: "Subtract",
  skills: {
    "plus:ad": "Stand a rod of beads on a column.",
    "take.1": "Set one more bead on a column.",
  },
  start: (g) => ({
    a: given(g.a), b: given(g.b), cols: {}, rack: Array.from({ length: 10 }, (_, k) => `rod${k}.0`), spare: "one.0", next: 1,
  }),
  size: (s) => ({ w: rackX(s) + RACK, h: H }),
  draw,
  drops,
  outlets: (s): Outlet[] => (done(s) ? [{ piece: "diff", type: "number", value: difference(s) }] : []),
  inlets,
  card: (s) => `${s.a ?? "?"} − ${s.b ?? "?"}`,
  samples: [
    { a: "52", b: "7" }, { a: "50000", b: "12345" }, { a: "7", b: "2" }, { a: "0", b: "0" }, { a: "99999", b: "99999" },
    { a: "10000", b: "9999" }, { a: "99999", b: "0" }, { a: "403", b: "158" }, { a: "9" }, { b: "4" },
  ],
};
