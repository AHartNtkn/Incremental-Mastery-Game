// "What must be added?": a tower of digits. Between two neighbours hangs a place for what is added to the left one to
// reach the right one. It is laid on one of two ways, straight on or over a ten, and is itself a digit of the next row
// down. Nothing is added up on screen, and nothing says whether a digit is right.
import { translate, type Svgx } from "dragology";
import { clearDigits, digitDrops, freshDigits, laidTile, rack, rackRect, rackSize, type DigitPlace, type Digits } from "../digits";
import { C, TILE, digit, wanted } from "../look";
import type { Drop, Inlet, Kind, Outlet, Ui } from "../table";

type S = {
  /** The top row; a missing digit is an empty place that takes a number. */
  top: (number | undefined)[];
  /** The digit tiles; a place is "row.i.way": row r hangs under row r-1, its place i between places i and i+1 there. */
  tiles: Digits;
};

const DX = 86, DY = 69, ST = { w: 46, h: 52 }, PAD = 12, TOP = 4;
const WAYS = ["under", "over"] as const;
type Way = (typeof WAYS)[number];

const n = (s: S) => s.top.length;
const width = (s: S) => Math.max(n(s) * DX, rackSize(10).w) + 2 * PAD;
const rackAt = (s: S) => rackRect((width(s) - rackSize(10).w) / 2, TOP + n(s) * DY + 4, 10);
const height = (s: S) => rackAt(s).y + rackSize(10).h + 4;
/** The middle of place i of row r. */
const at = (s: S, r: number, i: number) => ({ x: (width(s) - n(s) * DX) / 2 + i * DX + (r * DX) / 2 + DX / 2, y: TOP + r * DY + ST.h / 2 });
const places = (s: S) => Array.from({ length: n(s) - 1 }, (_, k) => k + 1).flatMap((r) => Array.from({ length: n(s) - r }, (_, i) => ({ r, i, key: `${r}.${i}` })));
/** The tile laid between two digits, and the way it took. */
const taken = (s: S, key: string) => WAYS.map((way) => ({ way, tile: s.tiles.laid[`${key}.${way}`] })).find((x) => x.tile);
/** The digit that stands at place i of row r, if one does. */
const value = (s: S, r: number, i: number): number | undefined => (r === 0 ? s.top[i] : taken(s, `${r}.${i}`)?.tile.d);
/** Whether a tile can be laid there: both digits above it stand. */
const open = (s: S, r: number, i: number) => value(s, r - 1, i) !== undefined && value(s, r - 1, i + 1) !== undefined;

/** What the player laid at place i of row r (from 1). */
export const laid = (s: S, r: number, i: number) => {
  const c = taken(s, `${r}.${i}`);
  return c ? { add: c.tile.d, over: c.way === "over" } : undefined;
};

const wayX = (way: Way) => (way === "under" ? -20 : 20);
const placeAt = (s: S, r: number, i: number, way: Way) => ({ x: at(s, r, i).x + wayX(way) - TILE.w / 2, y: at(s, r, i).y - 10 });

function drops(s: S): Drop<S>[] {
  const list: DigitPlace[] = places(s).flatMap((p) => WAYS.map((way) => ({
    name: `${p.key}.${way}`,
    zone: { x: at(s, p.r, p.i).x + (way === "under" ? -40 : 1), y: at(s, p.r, p.i).y - 29, w: 39, h: 60 },
    step: () => (open(s, p.r, p.i) || taken(s, p.key) ? { skill: "plus:ad" } : undefined),
  })));
  // two digits hold one tile between them, so a tile on one way sends back the one on the other
  return digitDrops(s.tiles, list, rackAt(s), (tiles, m) => ({
    ...s, tiles: m.to ? clearDigits(tiles, [m.to.endsWith(".under") ? m.to.replace(/under$/, "over") : m.to.replace(/over$/, "under")]) : tiles,
  }));
}

const OVER = "#6d28d9", UNDER = "#57534e";
/** The mark of a way: straight on, or up over a ten. */
const mark = (way: Way) => (way === "over"
  ? <g><path d="M-9 4C-9 -7 7 -7 7 2" fill="none" stroke={OVER} strokeWidth={2.5} strokeLinecap="round" /><path d="M3 -1L7 4L11 -1" fill="none" stroke={OVER} strokeWidth={2.5} strokeLinecap="round" /></g>
  : <g><path d="M-9 0H8M3 -5L9 0L3 5" fill="none" stroke={UNDER} strokeWidth={2.5} strokeLinecap="round" /></g>);

/** Under two digits: a frame that holds both ways, hung from the digit on its left and the one on its right. It is
 *  faint until both stand. */
function between(s: S, p: { r: number; i: number; key: string }): Svgx {
  const l = at(s, p.r - 1, p.i), rt = at(s, p.r - 1, p.i + 1), m = at(s, p.r, p.i), y = l.y + (p.r === 1 ? ST.h / 2 : 31);
  const ready = open(s, p.r, p.i) || !!taken(s, p.key);
  return (
    <g id={`between${p.key}`} opacity={ready ? 1 : 0.3}>
      <path d={`M${l.x} ${y}L${m.x - 26} ${m.y - 29}M${rt.x} ${y}L${m.x + 26} ${m.y - 29}`} fill="none" stroke="#a8a29e" strokeWidth={3} strokeLinecap="round" />
      <rect transform={translate(m.x - 41, m.y - 29)} width={82} height={60} rx={12} fill="#eef2f7" stroke={C.muted} strokeWidth={1.5} />
      {WAYS.map((way) => (
        <g transform={translate(m.x + wayX(way), m.y - 20)}>{mark(way)}</g>))}
      {WAYS.map((way) => (
        <g transform={translate(m.x + wayX(way) - TILE.w / 2, m.y - 10)}>
          <rect width={TILE.w} height={TILE.h} rx={7} fill={C.paper} stroke={way === "over" ? OVER : C.muted} strokeWidth={1.5} strokeDasharray="5 4" />
          <path d={`M${TILE.w / 2 - 7} ${TILE.h / 2}h14M${TILE.w / 2} ${TILE.h / 2 - 7}v14`} stroke={C.muted} strokeWidth={2.5} strokeLinecap="round" />
        </g>))}
    </g>);
}

function draw(s: S, ui: Ui): Svgx {
  return (
    <g>
      {places(s).map((p) => between(s, p))}
      {s.top.map((d, i) => (
        <g id={`top${i}`} transform={translate(at(s, 0, i).x - ST.w / 2, at(s, 0, i).y - ST.h / 2)}>
          {d === undefined ? wanted({ x: 0, y: 0, ...ST }) : digit(d, ST)}
        </g>))}
      {rack(s.tiles, ui, rackAt(s), 10)}
      {places(s).map((p) => {
        const c = taken(s, p.key);
        return c ? laidTile(c.tile, ui, placeAt(s, p.r, p.i, c.way)) : null;
      })}
      {places(s).map((p) => (taken(s, p.key) ? <g id={`read${p.key}.${taken(s, p.key)!.way}`} /> : null))}
    </g>);
}

/** The top row as given: a string of 2 to 5 digits, or `from` and `to` for one step. */
function start(g: Record<string, unknown>): S {
  const d = (v: unknown) => (v !== undefined && /^\d$/.test(String(v)) ? Number(v) : undefined);
  const top = typeof g.top === "string" && /^\d{2,5}$/.test(g.top) ? [...g.top].map(Number) : [d(g.from), d(g.to)];
  return { top, tiles: freshDigits() };
}

/** The digits carried into empty places, when the top row isn't given. */
function inlets(s: S): Inlet<S>[] {
  if (n(s) !== 2 || taken(s, "1.0")) return [];
  const out: Inlet<S>[] = [];
  s.top.forEach((v, i) => {
    if (v !== undefined) return;
    out.push({
      type: "number", zone: { x: at(s, 0, i).x - ST.w / 2, y: at(s, 0, i).y - ST.h / 2, ...ST },
      put: (x) => (/^\d$/.test(String(x)) ? { ...s, top: s.top.map((p, j) => (j === i ? Number(x) : p)) } : s),
    });
  });
  return out;
}

export const topUp: Kind<S> = {
  kind: "top-up",
  name: "What must be added?",
  skills: { "plus:ad": "Lay a digit on one of the two ways between two digits." },
  start,
  size: (s) => ({ w: width(s), h: height(s) }),
  draw,
  drops,
  // each card laid can be carried off as a number; each place that holds one reads as its amount, under the way taken,
  // which is what a problem asks of the table
  outlets: (s): Outlet[] => places(s).flatMap((p) => {
    const c = taken(s, p.key);
    return c ? [{ piece: c.tile.id, type: "number", value: String(c.tile.d) }, { piece: `read${p.key}.${c.way}`, type: "laid", value: String(c.tile.d) }] : [];
  }),
  inlets,
  card: (s) => s.top.map((d) => d ?? "?").join(" "),
  samples: [{ top: "72" }, { top: "385" }, { top: "12486" }, { top: "00000" }, { top: "90909" }, { from: "4", to: "1" }, { from: "9" }],
};
