// "What must be added?": digits stand along a path. Between two of them there are two ways: straight across, which
// arrives at the next digit, and over a ten, which arrives at ten more. The player lays a numbered coin on one of the
// two: the piece is what is added, the way is whether it passes ten. The straight way ends at the digit, the way over
// ends at a sign with ten more. Nothing is added up on screen.
import { translate, type Svgx } from "dragology";
import { C, digit, number, numberWidth, slot } from "../look";
import type { Drop, Inlet, Kind, Outlet, Rect, Ui } from "../table";

export type Way = "straight" | "over";
export type Coin = { id: string; k: number };
type S = {
  /** The digits along the path; a missing one is an empty place that takes a number. */
  path: (number | undefined)[];
  /** What lies between digit i and digit i+1. */
  links: Partial<Record<number, { way: Way; coin: Coin }>>;
  /** The id of the coin of each size now in the rack. */
  rack: string[];
  next: number;
};

const PITCH = 156, ST = { w: 46, h: 58 }, MID = 148, OVER = 40, RACK_Y = 254, RACK_P = 58, H = 300, PAD = 16;
const P = { w: 46, h: 68 }, TEN = { w: 24, h: 32 };

const links = (s: S) => s.path.length - 1;
const span = (s: S) => links(s) * PITCH + ST.w;
const width = (s: S) => Math.max(span(s), 10 * RACK_P) + 2 * PAD;
const stationX = (s: S, i: number) => (width(s) - span(s)) / 2 + i * PITCH;
const spot = (s: S, i: number, way: Way) => ({ x: stationX(s, i) + ST.w / 2 + PITCH / 2, y: way === "over" ? OVER : MID });
const zone = (s: S, i: number, way: Way): Rect => {
  const p = spot(s, i, way);
  return { x: p.x - PITCH / 2 + 8, y: p.y - 40, w: PITCH - 16, h: 80 };
};
const ready = (s: S, i: number) => s.path[i] !== undefined && s.path[i + 1] !== undefined;

/** What the player laid between digit i and digit i+1. */
export const laid = (s: S, i: number) => (s.links[i] ? { add: s.links[i]!.coin.k, over: s.links[i]!.way === "over" } : undefined);

function without(s: S, i: number): S {
  const next = { ...s.links };
  delete next[i];
  return { ...s, links: next };
}
/** The state with this piece on a way of link i, the one that lay on that link going back to the rack. */
function put(s: S, i: number, way: Way, coin: Coin): S {
  const old = s.links[i]?.coin, rack = [...s.rack];
  if (old && old.id !== coin.id) rack[old.k] = old.id;
  return { ...s, rack, links: { ...s.links, [i]: { way, coin } } };
}

function drops(s: S): Drop<S>[] {
  const out: Drop<S>[] = [], step = { skill: "plus:ad" }, ways: Way[] = ["over", "straight"];
  const all: Rect = { x: 0, y: 0, w: width(s), h: H };
  const open = Array.from({ length: links(s) }, (_, i) => i).filter((i) => ready(s, i));
  s.rack.forEach((id, k) => {
    for (const i of open) for (const way of ways) {
      const rack = s.rack.map((r, j) => (j === k ? `c${k}.${s.next}` : r));
      out.push({ piece: id, step, zone: zone(s, i, way), to: put({ ...s, rack, next: s.next + 1 }, i, way, { id, k }) });
    }
  });
  for (const i of open) {
    const l = s.links[i];
    if (!l) continue;
    for (const j of open) for (const way of ways) {
      if (i !== j || way !== l.way) out.push({ piece: l.coin.id, step, zone: zone(s, j, way), to: put(without(s, i), j, way, l.coin) });
    }
    out.push({ piece: l.coin.id, step: "move", zone: zone(s, i, l.way), to: s });
    out.push({ piece: l.coin.id, step: "move", zone: all, to: { ...without(s, i), rack: s.rack.map((r, k) => (k === l.coin.k ? l.coin.id : r)) } });
  }
  return out;
}

/** A piece: that many beads, in fives, over its numeral. */
function coin(s: S, ui: Ui, c: Coin, at: { x: number; y: number }): Svgx {
  return (
    <g {...ui.piece(c.id)} transform={translate(at.x, at.y)}>
      <rect transform={translate(-P.w / 2, -P.h / 2)} width={P.w} height={P.h} rx={10} fill="#fde68a" stroke={C.warm} strokeWidth={2} />
      {Array.from({ length: c.k }, (_, j) => (
        <circle transform={translate(j < 5 ? -8 : 8, -P.h / 2 + 8 + (j % 5) * 8.4)} r={3.6} fill="#334155" />))}
      <text transform={translate(0, P.h / 2 - 6)} textAnchor="middle" fontSize={21} fontWeight={700} fill={C.ink}>{String(c.k)}</text>
    </g>);
}

/** An empty place for a piece, with the sign for what a piece laid there does. */
const socket = (p: { x: number; y: number }) => (
  <g transform={translate(p.x, p.y)}>
    <rect transform={translate(-P.w / 2 - 2, -P.h / 2 - 2)} width={P.w + 4} height={P.h + 4} rx={12} fill={C.slot} stroke={C.muted} strokeWidth={1.5} strokeDasharray="6 5" />
    <path d="M-9 0H9M0 -9V9" stroke={C.muted} strokeWidth={3} strokeLinecap="round" />
  </g>);

const head = (x: number, y: number, down: boolean) => (
  <path transform={translate(x, y)} d={down ? "M-7 -11L0 0L7 -11" : "M-11 -7L0 0L-11 7"} fill="none" stroke="#78716c" strokeWidth={3} strokeLinecap="round" />);

/** One step: a road that forks. The frame holds both its places, which take one piece between them. */
function link(s: S, i: number): Svgx {
  const a = stationX(s, i) + ST.w, b = stationX(s, i + 1), mid = spot(s, i, "over").x;
  const fork = a + 10, end = b + ST.w / 2, sign = 60;
  const next = s.path[i + 1], more = next === undefined ? "1?" : `1${next}`;
  return (
    <g id={`link${i}`}>
      <rect transform={translate(mid - 33, OVER - 39)} width={66} height={MID - OVER + 78} rx={18} fill="#eef2f7" />
      <path d={`M${a} ${MID}H${b - 3}`} fill="none" stroke="#a8a29e" strokeWidth={6} strokeLinecap="round" />
      {head(b - 2, MID, false)}
      <path d={`M${fork} ${MID}C${fork + 14} ${MID} ${fork + 2} ${OVER} ${mid - 26} ${OVER}H${mid + 26}C${end - 6} ${OVER} ${end} ${OVER} ${end} ${sign - 4}`} fill="none" stroke="#a8a29e" strokeWidth={6} strokeLinecap="round" />
      {head(end, sign - 2, true)}
      <circle transform={translate(fork, MID)} r={6} fill="#78716c" />
      <g id={`ten${i}.${more}`} transform={translate(end - numberWidth(more, TEN) / 2, sign)}>{number(more, TEN)}</g>
    </g>);
}

function draw(s: S, ui: Ui): Svgx {
  const rackX = (k: number) => (width(s) - 10 * RACK_P) / 2 + k * RACK_P + RACK_P / 2;
  return (
    <g>
      <rect id="rack" transform={translate(PAD / 2, RACK_Y - 42)} width={width(s) - PAD} height={84} rx={14} fill="#fbf2de" stroke="#b08650" strokeWidth={1.5} />
      {Array.from({ length: links(s) }, (_, i) => link(s, i))}
      {s.path.map((d, i) => (
        <g id={`st${i}`} transform={translate(stationX(s, i), MID - ST.h / 2)}>
          {d === undefined ? slot({ x: 0, y: 0, ...ST }) : digit(d, ST)}
        </g>))}
      {Array.from({ length: links(s) }, (_, i) => (["over", "straight"] as const).map((way) => (
        <g id={`socket${i}.${way}`}>{socket(spot(s, i, way))}</g>)))}
      {s.rack.map((id, k) => coin(s, ui, { id, k }, { x: rackX(k), y: RACK_Y }))}
      {Array.from({ length: links(s) }, (_, i) => (s.links[i] ? coin(s, ui, s.links[i]!.coin, spot(s, i, s.links[i]!.way)) : null))}
    </g>);
}

/** The path as given: a string of 2 to 5 digits, or `from` and `to` for one step. */
function start(g: Record<string, unknown>): S {
  const d = (v: unknown) => (v !== undefined && /^\d$/.test(String(v)) ? Number(v) : undefined);
  const path = typeof g.path === "string" && /^\d{2,5}$/.test(g.path) ? [...g.path].map(Number) : [d(g.from), d(g.to)];
  return { path, links: {}, rack: Array.from({ length: 10 }, (_, k) => `c${k}.0`), next: 1 };
}

/** The digits carried into empty places, when the path isn't given. */
function inlets(s: S): Inlet<S>[] {
  if (links(s) !== 1 || s.links[0]) return [];
  const out: Inlet<S>[] = [];
  s.path.forEach((v, i) => {
    if (v !== undefined) return;
    out.push({
      type: "number", zone: { x: stationX(s, i), y: MID - ST.h / 2, ...ST },
      put: (x) => (/^\d$/.test(String(x)) ? { ...s, path: s.path.map((p, j) => (j === i ? Number(x) : p)) } : s),
    });
  });
  return out;
}

export const topUp: Kind<S> = {
  kind: "top-up",
  name: "What must be added?",
  skills: { "plus:ad": "Lay an amount on one of the two ways between two digits." },
  start,
  size: (s) => ({ w: width(s), h: H }),
  draw,
  drops,
  // each piece laid can be carried off as a number; each way that holds one reads as its amount, which is what a
  // problem asks of the table
  outlets: (s): Outlet[] => Object.entries(s.links).flatMap(([i, l]) => [
    { piece: l!.coin.id, type: "number", value: String(l!.coin.k) },
    { piece: `socket${i}.${l!.way}`, type: "laid", value: String(l!.coin.k) },
  ]),
  inlets,
  card: (s) => s.path.map((d) => d ?? "?").join(" → "),
  samples: [{ path: "72" }, { path: "72835" }, { path: "00000" }, { path: "90909" }, { from: "4", to: "1" }, { from: "9" }],
};
