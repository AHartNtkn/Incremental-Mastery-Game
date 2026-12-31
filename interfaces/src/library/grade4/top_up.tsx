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
  /** Once submitted, how far the adding has played out. */
  ran?: number;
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

// ---- once submitted -----------------------------------------------------------------------------------------------
/** The ticks one row takes: nine to count, and some to settle. */
const ROW_TICKS = 12;
/** How many ticks into its count a place of row r is; below 0, not begun. */
const into = (s: S, r: number) => (s.ran ?? -1) - (r - 1) * ROW_TICKS;
/** Whether the tile under two digits, added to the left one by its way, makes the right one. */
function holds(s: S, r: number, i: number): boolean {
  const c = taken(s, `${r}.${i}`), a = value(s, r - 1, i), b = value(s, r - 1, i + 1);
  return !!c && a !== undefined && b !== undefined && a + c.tile.d === b + (c.way === "over" ? 10 : 0);
}
/** Whether it holds, and everything it hangs from. */
const sound = (s: S, r: number, i: number): boolean => r === 0 || (holds(s, r, i) && sound(s, r - 1, i) && sound(s, r - 1, i + 1));
/** A place has played out when its count is over. */
const settled = (s: S, r: number, i: number) => into(s, r) > (taken(s, `${r}.${i}`)?.tile.d ?? 0);
/** How a place has come to rest: held, broken by its own tile, or hanging from something broken. */
const rest = (s: S, r: number, i: number) => (!settled(s, r, i) ? undefined : !holds(s, r, i) ? "broken" : sound(s, r, i) ? "held" : "loose");
const playOut = (s: S): S[] => Array.from({ length: (n(s) - 1) * ROW_TICKS + 1 }, (_, t) => ({ ...s, ran: t }));

function drops(s: S): Drop<S>[] {
  if (s.ran !== undefined) return [];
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
  const ready = open(s, p.r, p.i) || !!taken(s, p.key), how = rest(s, p.r, p.i);
  // once its count has begun a place shows only the way taken, so that what is counted reads as that way's sum; a way
  // that the sum didn't take is left crooked
  const c = taken(s, p.key), from = value(s, p.r - 1, p.i), playing = into(s, p.r) >= 0 && !!c;
  const shownWays = playing ? [c.way] : [...WAYS];
  const wrongWay = playing && settled(s, p.r, p.i) && from !== undefined && from + c.tile.d >= 10 !== (c.way === "over");
  // held: the two joins close up; broken: they part; loose: they stay, faint, with nothing under them
  const join = how === "broken"
    ? `M${l.x} ${y}l4 4M${m.x - 26} ${m.y - 29}l-4 -4M${rt.x} ${y}l-4 4M${m.x + 26} ${m.y - 29}l4 -4`
    : `M${l.x} ${y}L${m.x - 26} ${m.y - 29}M${rt.x} ${y}L${m.x + 26} ${m.y - 29}`;
  return (
    <g id={`between${p.key}`} opacity={!ready ? 0.3 : how === "loose" ? 0.55 : 1}>
      <path id={`join${p.key}.${how === "broken" ? "parted" : "whole"}`} d={join} fill="none" stroke={how === "held" ? C.ink : "#a8a29e"} strokeWidth={how === "held" ? 6 : 3} strokeLinecap="round" />
      <g transform={translate(m.x, m.y)}>
        <g transform={`rotate(${how === "broken" ? 8 : how === "loose" ? 4 : 0})`}>
          <rect transform={translate(-41, -29)} width={82} height={60} rx={12} fill={how === "held" ? "#dbe4ef" : "#eef2f7"} stroke={how === "held" ? C.ink : C.muted} strokeWidth={how === "held" ? 3 : 1.5} />
        </g>
      </g>
      {shownWays.map((way) => (
        <g id={`mark${p.key}.${way}`} transform={translate(m.x + wayX(way), m.y - 20)}>
          <g transform={`rotate(${wrongWay ? 40 : 0})`}>{mark(way)}</g>
        </g>))}
      {(playing ? [] : WAYS).map((way) => (
        <g id={`empty${p.key}.${way}`} transform={translate(m.x + wayX(way) - TILE.w / 2, m.y - 10)}>
          <rect width={TILE.w} height={TILE.h} rx={7} fill={C.paper} stroke={way === "over" ? OVER : C.muted} strokeWidth={1.5} strokeDasharray="5 4" />
          <path d={`M${TILE.w / 2 - 7} ${TILE.h / 2}h14M${TILE.w / 2} ${TILE.h / 2 - 7}v14`} stroke={C.muted} strokeWidth={2.5} strokeLinecap="round" />
        </g>))}
    </g>);
}

/** The adding, counting up from the left digit by as much as the tile says, in the place beside the tile. */
function count(s: S, p: { r: number; i: number; key: string }): Svgx {
  const c = taken(s, p.key)!, a = value(s, p.r - 1, p.i), m = at(s, p.r, p.i);
  if (a === undefined) return <g id={`count${p.key}`} />;
  const other: Way = c.way === "under" ? "over" : "under";
  const now = a + Math.min(into(s, p.r), c.tile.d);
  return (
    <g id={`count${p.key}`} transform={translate(m.x + wayX(other) - TILE.w / 2, m.y - 10)} pointerEvents="none">
      <rect width={TILE.w} height={TILE.h} rx={19} fill={C.ink} />
      <text transform={translate(TILE.w / 2, TILE.h / 2 + 7)} textAnchor="middle" fontSize={20} fontWeight={700} fill={C.paper}>{String(now)}</text>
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
      <g id="store" opacity={s.ran === undefined ? 1 : 0.25}>{rack(s.tiles, ui, rackAt(s), 10)}</g>
      {places(s).map((p) => {
        const c = taken(s, p.key);
        return c ? laidTile(c.tile, ui, placeAt(s, p.r, p.i, c.way)) : null;
      })}
      {places(s).map((p) => (into(s, p.r) >= 0 && taken(s, p.key) ? count(s, p) : null))}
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
  submitted: playOut,
  card: (s) => s.top.map((d) => d ?? "?").join(" "),
  samples: [{ top: "72" }, { top: "385" }, { top: "12486" }, { top: "00000" }, { top: "90909" }, { from: "4", to: "1" }, { from: "9" }],
};
