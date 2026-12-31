// "What must be added?": a tower of digits. Between two neighbours hangs a place for what is added to the left one to
// reach the right one. A card is picked from those that stay under ten or those that pass it, and the card laid is
// itself a digit of the next row down. Nothing is added up on screen, and nothing says whether a card is right.
import { translate, type Svgx } from "dragology";
import { C, digit, slot } from "../look";
import type { Drop, Inlet, Kind, Outlet, Rect, Ui } from "../table";

export type Card = { id: string; k: number; over: boolean };
type S = {
  /** The top row; a missing digit is an empty place that takes a number. */
  top: (number | undefined)[];
  /** The cards laid, by "row.place": row r hangs under row r-1, its place i between places i and i+1 of that row. */
  cells: Partial<Record<string, Card>>;
  /** The id of the card of each sort now in the rack: the ten that stay under ten, then the ten that pass it. */
  rack: string[];
  next: number;
};

const DX = 76, DY = 68, ST = { w: 46, h: 52 }, PAD = 16, TOP = 12;
const R = { w: 42, h: 52, dx: 48, dy: 58 }, BLOCK = 162;

const n = (s: S) => s.top.length;
const towerW = (s: S) => n(s) * DX;
const rackX = (s: S) => PAD + towerW(s) + 20;
const width = (s: S) => rackX(s) + 5 * R.dx + PAD;
const height = (s: S) => Math.max(TOP + n(s) * DY, 2 * BLOCK);
/** The middle of place i of row r. */
const at = (r: number, i: number) => ({ x: PAD + i * DX + (r * DX) / 2 + DX / 2, y: TOP + r * DY + ST.h / 2 });
const zone = (r: number, i: number): Rect => ({ x: at(r, i).x - DX / 2 + 2, y: at(r, i).y - DY / 2 + 2, w: DX - 4, h: DY - 4 });
const places = (s: S) => Array.from({ length: n(s) - 1 }, (_, k) => k + 1).flatMap((r) => Array.from({ length: n(s) - r }, (_, i) => ({ r, i, key: `${r}.${i}` })));
/** The digit that stands at place i of row r, if one does. */
const value = (s: S, r: number, i: number) => (r === 0 ? s.top[i] : s.cells[`${r}.${i}`]?.k);
/** Whether a card can be laid there: both digits above it stand. */
const open = (s: S, r: number, i: number) => value(s, r - 1, i) !== undefined && value(s, r - 1, i + 1) !== undefined;

/** What the player laid at place i of row r (from 1). */
export const laid = (s: S, r: number, i: number) => {
  const c = s.cells[`${r}.${i}`];
  return c ? { add: c.k, over: c.over } : undefined;
};

const sort = (c: { k: number; over: boolean }) => c.k + (c.over ? 10 : 0);
function lift(s: S, key: string): S {
  const cells = { ...s.cells };
  delete cells[key];
  return { ...s, cells };
}
/** The state with this card at a place, the one that lay there going back to the rack. */
function put(s: S, key: string, card: Card): S {
  const old = s.cells[key], rack = [...s.rack];
  if (old && old.id !== card.id) rack[sort(old)] = old.id;
  return { ...s, rack, cells: { ...s.cells, [key]: card } };
}

function drops(s: S): Drop<S>[] {
  const out: Drop<S>[] = [], step = { skill: "plus:ad" };
  const all: Rect = { x: 0, y: 0, w: width(s), h: height(s) };
  const list = places(s).filter((p) => open(s, p.r, p.i) || s.cells[p.key]);
  s.rack.forEach((id, j) => {
    const k = j % 10, over = j >= 10;
    for (const p of list) {
      const rack = s.rack.map((x, m) => (m === j ? `c${j}.${s.next}` : x));
      out.push({ piece: id, step, zone: zone(p.r, p.i), to: put({ ...s, rack, next: s.next + 1 }, p.key, { id, k, over }) });
    }
  });
  for (const p of places(s)) {
    const c = s.cells[p.key];
    if (!c) continue;
    for (const q of list) if (q.key !== p.key) out.push({ piece: c.id, step, zone: zone(q.r, q.i), to: put(lift(s, p.key), q.key, c) });
    out.push({ piece: c.id, step: "move", zone: zone(p.r, p.i), to: s });
    out.push({ piece: c.id, step: "move", zone: all, to: { ...lift(s, p.key), rack: s.rack.map((x, m) => (m === sort(c) ? c.id : x)) } });
  }
  return out;
}

const WOOD = "#b08650", OVER = "#6d28d9";
/** The mark of a way: straight on, or up over a ten. */
const way = (over: boolean, colour: string) => (over
  ? <g><path d="M-11 5C-11 -9 11 -9 11 3" fill="none" stroke={colour} strokeWidth={2.5} strokeLinecap="round" /><path d="M7 -1L11 5L15 -1" fill="none" stroke={colour} strokeWidth={2.5} strokeLinecap="round" /></g>
  : <g><path d="M-11 0H10M5 -5L11 0L5 5" fill="none" stroke={colour} strokeWidth={2.5} strokeLinecap="round" /></g>);

/** A card: the amount, under the mark of its way. */
function card(ui: Ui, c: Card, p: { x: number; y: number }): Svgx {
  return (
    <g {...ui.piece(c.id)} transform={translate(p.x, p.y)}>
      <rect transform={translate(-R.w / 2, -R.h / 2)} width={R.w} height={R.h} rx={9} fill={c.over ? "#ede9fe" : "#fde68a"} stroke={c.over ? OVER : C.warm} strokeWidth={2} />
      <g transform={translate(0, -R.h / 2 + 13)}>{way(c.over, c.over ? OVER : C.warm)}</g>
      <text transform={translate(0, R.h / 2 - 8)} textAnchor="middle" fontSize={28} fontWeight={700} fill={C.ink}>{String(c.k)}</text>
    </g>);
}

/** The thread from the digit on the left, through the place, to the digit on the right. */
function thread(r: number, i: number): Svgx {
  const l = at(r - 1, i), rt = at(r - 1, i + 1), m = at(r, i), y = l.y + ST.h / 2;
  return (
    <g id={`thread${r}.${i}`}>
      <path d={`M${l.x} ${y}Q${l.x} ${m.y} ${m.x - R.w / 2} ${m.y}M${m.x + R.w / 2} ${m.y}Q${rt.x} ${m.y} ${rt.x} ${y + 3}`} fill="none" stroke="#a8a29e" strokeWidth={3} strokeLinecap="round" />
      <path transform={translate(rt.x, y + 2)} d="M-6 8L0 0L6 8" fill="none" stroke="#78716c" strokeWidth={2.5} strokeLinecap="round" />
    </g>);
}

function draw(s: S, ui: Ui): Svgx {
  const spot = (j: number) => ({ x: rackX(s) + (j % 5) * R.dx + R.dx / 2, y: (j >= 10 ? BLOCK : 0) + 34 + Math.floor((j % 10) / 5) * R.dy + R.h / 2 });
  return (
    <g>
      {[false, true].map((over, b) => (
        <g id={`block${b}`} transform={translate(rackX(s) - 6, b * BLOCK + 2)}>
          <rect width={5 * R.dx + 12} height={BLOCK - 8} rx={12} fill={over ? "#f5f3ff" : "#fbf2de"} stroke={over ? OVER : WOOD} strokeWidth={1.5} />
          <g transform={translate(over ? 108 : (5 * R.dx + 12) / 2, 18)}>{way(over, over ? OVER : C.warm)}</g>
          {over ? <text transform={translate(128, 23)} fontSize={15} fontWeight={700} fill={OVER}>10</text> : null}
        </g>))}
      {places(s).map((p) => thread(p.r, p.i))}
      {s.top.map((d, i) => (
        <g id={`top${i}`} transform={translate(at(0, i).x - ST.w / 2, at(0, i).y - ST.h / 2)}>
          {d === undefined ? slot({ x: 0, y: 0, ...ST }) : digit(d, ST)}
        </g>))}
      {places(s).map((p) => (
        <g id={`place${p.key}`}>{slot({ x: at(p.r, p.i).x - R.w / 2 - 2, y: at(p.r, p.i).y - R.h / 2 - 2, w: R.w + 4, h: R.h + 4 })}</g>))}
      {s.rack.map((id, j) => card(ui, { id, k: j % 10, over: j >= 10 }, spot(j)))}
      {places(s).map((p) => (s.cells[p.key] ? card(ui, s.cells[p.key]!, at(p.r, p.i)) : null))}
      {places(s).map((p) => (s.cells[p.key] ? <g id={`read${p.key}.${s.cells[p.key]!.over ? "over" : "under"}`} /> : null))}
    </g>);
}

/** The top row as given: a string of 2 to 5 digits, or `from` and `to` for one step. */
function start(g: Record<string, unknown>): S {
  const d = (v: unknown) => (v !== undefined && /^\d$/.test(String(v)) ? Number(v) : undefined);
  const top = typeof g.top === "string" && /^\d{2,5}$/.test(g.top) ? [...g.top].map(Number) : [d(g.from), d(g.to)];
  return { top, cells: {}, rack: Array.from({ length: 20 }, (_, j) => `c${j}.0`), next: 1 };
}

/** The digits carried into empty places, when the top row isn't given. */
function inlets(s: S): Inlet<S>[] {
  if (n(s) !== 2 || s.cells["1.0"]) return [];
  const out: Inlet<S>[] = [];
  s.top.forEach((v, i) => {
    if (v !== undefined) return;
    out.push({
      type: "number", zone: { x: at(0, i).x - ST.w / 2, y: at(0, i).y - ST.h / 2, ...ST },
      put: (x) => (/^\d$/.test(String(x)) ? { ...s, top: s.top.map((p, j) => (j === i ? Number(x) : p)) } : s),
    });
  });
  return out;
}

export const topUp: Kind<S> = {
  kind: "top-up",
  name: "What must be added?",
  skills: { "plus:ad": "Lay a card between two digits." },
  start,
  size: (s) => ({ w: width(s), h: height(s) }),
  draw,
  drops,
  // each card laid can be carried off as a number; each place that holds one reads as its amount, under the way taken,
  // which is what a problem asks of the table
  outlets: (s): Outlet[] => places(s).flatMap((p) => {
    const c = s.cells[p.key];
    return c ? [{ piece: c.id, type: "number", value: String(c.k) }, { piece: `read${p.key}.${c.over ? "over" : "under"}`, type: "laid", value: String(c.k) }] : [];
  }),
  inlets,
  card: (s) => s.top.map((d) => d ?? "?").join(" "),
  samples: [{ top: "72" }, { top: "385" }, { top: "12486" }, { top: "00000" }, { top: "90909" }, { from: "4", to: "1" }, { from: "9" }],
};
