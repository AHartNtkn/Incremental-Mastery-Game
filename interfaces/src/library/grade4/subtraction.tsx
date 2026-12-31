// "Subtract": what must be added, column by column. A column's lower digit stands as a line of beads. Beside it the
// digit the player lays under the column stands as a second line, to bring the two to the upper digit, or to ten more.
// After a column that took ten more the player sets one more bead on the next one's line. The screen never totals the
// two lines and never marks a ten. The difference is the digits that were laid.
import { translate, type Svgx } from "dragology";
import { digitDrops, freshDigits, laidTile, rack, rackRect, rackSize, type Digits } from "../digits";
import { C, DIGIT, GRIP, ONE_MORE, TILE, WOOD, bead, carryGrip, digit, oneMore, place, slot, wanted } from "../look";
import type { Drop, Inlet, Kind, Outlet, Rect, Ui } from "../table";

type S = {
  a?: string;
  b?: string;
  /** The number was carried in, not given: until work starts, another may be carried in its stead. */
  carriedA?: boolean;
  carriedB?: boolean;
  /** The rack, and the digits laid under the columns, each named for its place: "0" is the ones. */
  digits: Digits;
  /** The single beads set on columns, by place, and the one that waits: their ids. */
  ones: Record<number, string>;
  spare: string;
  next: number;
};

const given = (v: unknown) => (v !== undefined && /^\d{1,5}$/.test(String(v)) ? String(v).replace(/^0+(?=\d)/, "") : undefined);

// ---- the values ----------------------------------------------------------------------------------------------------
/** The digit of a number at place i, if it has one. */
const at = (n: string | undefined, i: number) => (n === undefined || i >= n.length ? undefined : Number(n[n.length - 1 - i]));
const used = (s: S) => [...Object.keys(s.digits.laid), ...Object.keys(s.ones)].map(Number);
const laid = (s: S, i: number) => s.digits.laid[String(i)];
/** How many columns there are: as many as the longer number has; three while neither is there. */
const columns = (s: S) => Math.max(s.a === undefined && s.b === undefined ? 3 : 1, s.a?.length ?? 0, s.b?.length ?? 0, ...used(s).map((i) => i + 1));
const places = (s: S) => Array.from({ length: columns(s) }, (_, k) => columns(s) - 1 - k);
const done = (s: S) => s.a !== undefined && s.b !== undefined && places(s).every((i) => laid(s, i));
const difference = (s: S) => places(s).map((i) => laid(s, i).d).join("").replace(/^0+(?=\d)/, "");

// ---- where things are ----------------------------------------------------------------------------------------------
const LEFT = 30, COL = 104, GAP = 6, RACK = rackSize(2).w;
const A_Y = 2, B_Y = 50, TRAY_Y = 100, TRAY_H = 188, LAID_Y = 295, H = 336, RACK_Y = 100;
const FLOOR = TRAY_Y + TRAY_H - 6;
/** Where the two lines of a column stand: the lower digit's, and the one the player adds. */
const GIVEN_X = 32, ADDED_X = 72, PITCH = 17;

const area = (s: S) => columns(s) * (COL + GAP) - GAP;
const colX = (s: S, i: number) => LEFT + (columns(s) - 1 - i) * (COL + GAP);
const rackX = (s: S) => LEFT + area(s) + 12;
/** The strip at the side that digits and the single bead come from and go back to. */
const side = (s: S): Rect => ({ x: rackX(s), y: 0, w: RACK, h: H });
const underneath = (s: S, i: number) => ({ x: colX(s, i) + (COL - TILE.w) / 2, y: LAID_Y });
const colRect = (s: S, i: number): Rect => ({ x: colX(s, i), y: 0, w: COL, h: H });
const rowRect = (s: S, y: number): Rect => ({ x: LEFT, y, w: area(s), h: DIGIT.h });

/** The height of the j-th bead of a line, from the bottom, with a little room after the fifth. */
const beadY = (j: number) => FLOOR - 10 - j * PITCH - (j > 4 ? 4 : 0);
const lower = (s: S, i: number) => at(s.b, i) ?? 0;

// ---- drops ---------------------------------------------------------------------------------------------------------
function drops(s: S): Drop<S>[] {
  const list = places(s), more = { skill: "take.1" };
  const out = digitDrops(s.digits, list.map((i) => ({ name: String(i), zone: colRect(s, i), step: () => ({ skill: "missing.1" }) })), side(s), (digits) => ({ ...s, digits }));
  /** The columns that can take the single bead: a column holds one. */
  const free = list.filter((i) => s.ones[i] === undefined);
  for (const i of free) out.push({ piece: s.spare, step: more, zone: colRect(s, i), to: { ...s, ones: { ...s.ones, [i]: s.spare }, spare: `one.${s.next}`, next: s.next + 1 } });
  for (const [from, id] of Object.entries(s.ones)) {
    const { [Number(from)]: _, ...rest } = s.ones;
    for (const i of free) out.push({ piece: id, step: more, zone: colRect(s, i), to: { ...s, ones: { ...rest, [i]: id } } });
    out.push({ piece: id, step: "move", zone: side(s), to: { ...s, ones: rest, spare: id } });
  }
  return out;
}

// ---- the drawing ---------------------------------------------------------------------------------------------------
/** The colour of the beads the player adds, unlike every place's. */
const ADDED = "#334155";

/** The line of beads a laid digit stands as, on its wire, which comes out above them; for 0 it is the bare wire. */
function line(s: S, i: number): Svgx | null {
  const t = laid(s, i);
  if (!t) return null;
  return (
    <g id={`line${i}`} pointerEvents="none" transform={translate(colX(s, i) + ADDED_X, 0)}>
      <path d={`M0 ${FLOOR - 1}V${t.d ? beadY(t.d - 1) - 17 : FLOOR - 40}`} stroke={WOOD.edge} strokeWidth={3} strokeLinecap="round" />
      {Array.from({ length: t.d }, (_, j) => <g transform={translate(0, beadY(j))}>{bead(ADDED)}</g>)}
    </g>);
}

/** The single bead: waiting over the rack as "+1", or at the head of column i's line, ringed, since it stands for a
 *  ten. The same elements both ways, so that one turns into the other. */
function single(s: S, ui: Ui, id: string, i?: number): Svgx {
  const up = i !== undefined;
  const p = up ? { x: colX(s, i) + GIVEN_X, y: beadY(lower(s, i)) } : { x: rackX(s) + RACK / 2, y: RACK_Y - 24 };
  return (
    <g {...ui.piece(id)} transform={translate(p.x, p.y)}>
      <rect transform={translate(-ONE_MORE.w / 2, -15)} width={ONE_MORE.w} height={30} fill="transparent" />
      <g opacity={up ? 0 : 1}>{oneMore()}</g>
      <g opacity={up ? 1 : 0}>
        <circle r={9} fill={up ? place(i).line : ONE_MORE.fill} />
        <circle r={6} fill="none" stroke={C.paper} strokeWidth={2.2} />
        <circle r={9} fill="none" stroke={C.ink} strokeWidth={1.5} />
      </g>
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
  if (n === undefined) return <g id={`slot${key}`}>{wanted(rowRect(s, y))}</g>;
  return (
    <g id={key}>
      {[...n].map((d, k) => {
        const i = n.length - 1 - k;
        return <g id={`${key}${i}`} transform={translate(colX(s, i) + (COL - DIGIT.w) / 2, y)}>{digit(d)}</g>;
      })}
    </g>);
}

function draw(s: S, ui: Ui): Svgx {
  const list = places(s);
  return (
    <g>
      <g id="minus" transform={translate(14, B_Y + DIGIT.h / 2)}>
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
      {list.map((i) => line(s, i))}
      {list.map((i) => <g id={`under${i}`}>{slot({ ...underneath(s, i), ...TILE })}</g>)}
      {rack(s.digits, ui, rackRect(rackX(s), RACK_Y, 2), 2)}
      {list.map((i) => (laid(s, i) ? laidTile(laid(s, i), ui, underneath(s, i)) : null))}
      {list.map((i) => (s.ones[i] === undefined ? null : single(s, ui, s.ones[i], i)))}
      {single(s, ui, s.spare)}
      {ui.can("diff") ? <g {...ui.piece("diff")} transform={translate(LEFT - GRIP.w - 3, LAID_Y - 1)}>{carryGrip()}</g> : null}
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
    "missing.1": "Lay a digit under a column.",
    "take.1": "Set one more bead on a column.",
  },
  start: (g) => ({
    a: given(g.a), b: given(g.b), digits: freshDigits(), ones: {}, spare: "one.0", next: 1,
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
