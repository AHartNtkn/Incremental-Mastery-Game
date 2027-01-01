// "Multiply": two numbers, a rack of digits, and a tray for each digit of the second number, with a place for every
// column. The component multiplies nothing: each times fact is the player's, put down on a column as digits from the
// rack, its left figure on the left half and its right figure on the right. A number of two figures stands as two digit
// tiles on one plate, and either tile can be taken to another column, where it is added to what stands there, or thrown
// back into the rack. Nothing is carried by itself. A column takes one times fact, takes in one carried digit and gives
// one away, so that a product can't be got by adding a digit over and over. With a second number of several digits, a tray has a socket for the
// digit its line is for, and a 0 of the second number set in a column takes that column, what lay there and above moving
// one up. A tray taken by its grip is emptied into another.
import { translate, type Svgx } from "dragology";
import { C, DIGIT, WOOD, carryFrame, digit, dots, wanted } from "../look";
import { digitDrops, freshDigits, rack, rackRect, type DigitPlace, type Digits } from "../digits";
import type { Drop, Inlet, Kind, Outlet, Rect, Step, Ui } from "../table";

/** What stands in one column: the number as written there, "" where nothing does. `key` stays with it when it is moved
 *  up, so that it is seen to slide. */
type Col = {
  v: string; key: number;
  /** What it has had: the left and the right figure of its times fact, a digit carried in, a digit carried off. */
  hi?: boolean; lo?: boolean; got?: boolean; sent?: boolean;
};
type Tray = {
  /** The digit of the second number in the socket, by its index as written. */
  m?: number;
  cols: Col[];
  /** The zeros set in columns: the digit of the second number each is, and its column. */
  zeros: { k: number; at: number }[];
  /** Another tray has been emptied into this one. */
  got?: boolean;
};
type S = {
  a?: string;
  b?: string;
  /** The number was carried in, not given: until work starts, another may be carried in its stead. */
  carriedA?: boolean;
  carriedB?: boolean;
  trays: Tray[];
  digits: Digits;
};

const NUMBER = /^\d+$/;
const given = (v: unknown) => (v !== undefined && NUMBER.test(String(v)) ? String(v) : undefined);

// ---- the values ----------------------------------------------------------------------------------------------------
/** Six columns whatever the values, so that they do not say how long the product is; more only for longer numbers. */
const columns = (a?: string, b?: string) => Math.max(6, (a?.length ?? 0) + (b?.length ?? 0));
const fresh = (n: number): Col[] => Array.from({ length: n }, (_, key) => ({ v: "", key }));
/** A second number of two digits or more has a line for each. */
const lined = (s: { b?: string }) => (s.b?.length ?? 1) > 1;
const sum = (x: string, y: string) => (x === "" ? y : y === "" ? x : String(Number(x) + Number(y)));
/** A tray for each digit of the second number. */
const made = (a?: string, b?: string): Tray[] => Array.from({ length: b?.length ?? 1 }, () => ({ cols: fresh(columns(a, b)), zeros: [] }));
const empty = (t: Tray) => t.cols.every((c) => c.v === "");
const bare = (t: Tray) => empty(t) && !t.zeros.length && !t.got;
const untouched = (s: S) => s.trays.every((t) => bare(t) && t.m === undefined);

/** What a tray reads: each column's number, from the highest that holds anything down to the ones. */
function amounts(tray: Tray): string[] {
  let top = -1;
  tray.cols.forEach((c, i) => { if (c.v !== "") top = i; });
  for (const z of tray.zeros) top = Math.max(top, z.at);
  return tray.cols.slice(0, top + 1).map((c) => c.v || "0");
}
const reading = (tray: Tray) => amounts(tray).reverse().join("");

// ---- where things are ----------------------------------------------------------------------------------------------
const WIDE = 776, GAP = 6, TOP = 62, SOCKET = { w: 36, h: 48 }, BETWEEN = 6, CELL = 66, LIP = 26;
const PITCH = 38, GRIP = { x: 54, w: 28 }, TILE = { w: 32, h: 44 };

/** Each tray is a strip: its columns, and under them, on its lip, the stamps they have had. */
function frame(s: S) {
  const n = s.trays[0].cols.length, rows = s.trays.length;
  // room at the left for the sockets and grips, only where there are several lines
  const side = rows > 1 ? 90 : 0;
  const w = Math.floor((WIDE - side - GAP * (n + 1)) / n);
  const tall = CELL + LIP, h = CELL;
  const x = (i: number) => side + GAP + (n - 1 - i) * (w + GAP);
  const y = (t: number) => TOP + t * (tall + BETWEEN);
  return { n, rows, w, h, tall, x, y, height: y(rows - 1) + tall };
}
type Frame = ReturnType<typeof frame>;
const colRect = (f: Frame, t: number, i: number): Rect => ({ x: f.x(i), y: f.y(t), w: f.w, h: f.h });
const socketRect = (f: Frame, t: number): Rect => ({ x: 10, y: f.y(t) + (f.h - SOCKET.h) / 2, w: SOCKET.w, h: SOCKET.h });
const RACK = rackRect(WIDE - rackRect(0, 0, 10).w, 4, 10);
const trayRect = (f: Frame, t: number): Rect => ({ x: 0, y: f.y(t), w: WIDE, h: f.tall });

/** The top row: the first number on its board, the times sign, the second number's stamps. */
function head(s: S) {
  const a = 24, aw = s.a === undefined ? 150 : s.a.length * PITCH - 4;
  const times = a + aw + 36;
  const b = times + 22, bw = s.b === undefined ? 130 : s.b.length * PITCH - 4;
  return { a, aw, times, b, bw, aZone: { x: a - 4, y: 2, w: aw + 8, h: 50 }, bZone: { x: b - 4, y: 2, w: bw + 8, h: 50 } };
}

// ---- drops ---------------------------------------------------------------------------------------------------------
const set = (s: S, t: number, tray: Tray): S => ({ ...s, trays: s.trays.map((x, k) => (k === t ? tray : x)) });
const put = (tray: Tray, change: Record<number, string>): Tray => ({ ...tray, cols: tray.cols.map((c, i) => (i in change ? { ...c, v: change[i] } : c)) });
const spare = (tray: Tray) => 1 + Math.max(...tray.cols.map((c) => c.key));

/** A 0 set in column `p`: what lay there and above is one column up. What is in the last column stays there. */
function insert(tray: Tray, k: number, p: number): Tray {
  const out = [...tray.cols.slice(0, p), { v: "", key: spare(tray) }, ...tray.cols.slice(p)];
  const over = out.pop()!;
  if (over.v !== "") out[out.length - 1] = { ...out[out.length - 1], v: sum(out[out.length - 1].v, over.v) };
  const top = tray.cols.length - 1;
  return { ...tray, cols: out, zeros: [...tray.zeros.map((z) => (z.at >= p ? { ...z, at: Math.min(top, z.at + 1) } : z)), { k, at: p }] };
}
/** The `j`th zero taken out again, and what lay above it one column down. */
function takeOut(tray: Tray, j: number): Tray {
  const p = tray.zeros[j].at;
  const out = [...tray.cols.slice(0, p), ...tray.cols.slice(p + 1), { v: "", key: spare(tray) }];
  return { ...tray, cols: out, zeros: tray.zeros.filter((_, i) => i !== j).map((z) => (z.at > p ? { ...z, at: z.at - 1 } : z)) };
}

/** The id of the tile `r` places from the right of what stands in a column. */
const tile = (t: number, c: Col, r: number) => `d${t}.${c.key}.${r}`;

function drops(s: S): Drop<S>[] {
  const f = frame(s), out: Drop<S>[] = [], home = head(s).bZone;
  const all = s.trays.map((_, t) => t);
  if (s.a === undefined || s.b === undefined) return out;
  // a digit of a times fact, from the rack to the left or the right half of a column
  const places: (DigitPlace & { t: number; i: number; left: boolean })[] = all.flatMap((t) => Array.from({ length: f.n }, (_, i) => i).flatMap((i) => {
    const tray = s.trays[t], c = tray.cols[i], r = colRect(f, t, i);
    // the first digit put on a line settles where the line starts
    const skill = tray.got ? "multiply.1" : lined(s) && empty(tray) ? "digitproduct.1" : "along.1";
    return [true, false].filter((left) => !c.sent && !(left ? c.hi : c.lo)).map((left) => (
      { t, i, left, name: `${t}.${i}.${left ? 1 : 0}`, zone: { ...r, x: r.x + (left ? 0 : r.w / 2), w: r.w / 2 }, step: () => ({ skill }) }));
  }));
  out.push(...digitDrops<S>(s.digits, places, RACK, (digits, m) => {
    const p = places.find((x) => x.name === m.to);
    const next = { ...s, digits: { ...digits, laid: {} } };
    if (!p) return next;
    const c = s.trays[p.t].cols[p.i];
    const col: Col = { ...c, v: sum(c.v, String(p.left ? m.d * 10 : m.d)), ...(p.left ? { hi: true } : { lo: true }) };
    return set(next, p.t, { ...s.trays[p.t], cols: s.trays[p.t].cols.map((x, k) => (k === p.i ? col : x)) });
  }));
  // the digits of a second number of several digits: into a socket, and a 0 into a column
  if (lined(s)) [...s.b].forEach((d, k) => {
    for (const t of all) {
      const tray = s.trays[t];
      if (d === "0") {
        for (let i = 0; i < f.n; i++) out.push({ piece: `b${k}`, step: { skill: "multiply.3" }, zone: colRect(f, t, i), to: set(s, t, insert(tray, k, i)) });
      } else if (tray.m !== k) {
        out.push({ piece: `b${k}`, step: { skill: "multiply.1" }, zone: socketRect(f, t), to: set(s, t, { ...tray, m: k }) });
      }
    }
  });
  for (const t of all) {
    const tray = s.trays[t];
    const carry: Step = { skill: tray.got ? "multiply.1" : "along.1" };
    // any one digit of what stands in a column, taken to another: what it shows is added there
    tray.cols.forEach((c, i) => {
      for (let r = 0; r < c.v.length; r++) {
        const at = c.v.length - 1 - r, rest = c.v.slice(0, at) + c.v.slice(at + 1);
        out.push({ piece: tile(t, c, r), step: "move", zone: RACK, to: set(s, t, put(tray, { [i]: rest })) });
        for (let j = 0; j < f.n; j++) {
          if (j === i || c.sent || tray.cols[j].got) continue;
          const cols = tray.cols.map((x, k) => (k === i ? { ...x, v: rest, sent: true } : k === j ? { ...x, v: sum(x.v, c.v[at]), got: true } : x));
          out.push({ piece: tile(t, c, r), step: carry, zone: colRect(f, t, j), to: set(s, t, { ...tray, cols }) });
        }
      }
    });
    if (tray.m !== undefined) {
      const { m: _, ...off } = tray;
      out.push({ piece: `m${t}`, step: "move", zone: home, to: set(s, t, off) });
    }
    tray.zeros.forEach((z, j) => {
      if (tray.cols[z.at].v === "") out.push({ piece: `z${t}.${j}`, step: "move", zone: home, to: set(s, t, takeOut(tray, j)) });
    });
    if (!empty(tray)) {
      for (const u of all) {
        if (u === t) continue;
        const into = s.trays[u];
        const added: Tray = { ...into, got: true, cols: into.cols.map((c, i) => ({ v: sum(c.v, tray.cols[i].v), key: c.key, hi: c.hi, lo: c.lo })) };
        const left: Tray = { ...(tray.m === undefined ? {} : { m: tray.m }), cols: fresh(f.n), zeros: [] };
        out.push({ piece: `grip${t}`, step: { skill: "multiply.1" }, zone: trayRect(f, u), to: set(set(s, u, added), t, left) });
      }
    }
  }
  return out;
}

// ---- the drawing ---------------------------------------------------------------------------------------------------
const hidden = (on: boolean) => ({ opacity: on ? 1 : 0, ...(on ? {} : { pointerEvents: "none" }) });

/** What stands in a column: its digit tiles side by side, on one plate where there are several. */
function standing(f: Frame, c: Col, t: number, i: number, ui: Ui): Svgx[] {
  const len = c.v.length;
  if (!len) return [];
  const w = Math.min(TILE.w, Math.floor((f.w - 10) / len));
  const x = f.x(i) + (f.w - len * w) / 2, y = f.y(t) + (f.h - TILE.h) / 2;
  const out: Svgx[] = [
    <g id={`plate${t}.${c.key}`} transform={translate(x - 4, y - 5)} {...hidden(len > 1)}>
      <rect width={len * w + 8} height={TILE.h + 10} rx={10} fill={WOOD.face} stroke={WOOD.edge} strokeWidth={2} />
    </g>];
  for (let at = 0; at < len; at++) {
    out.push(
      <g {...ui.piece(tile(t, c, len - 1 - at))} transform={translate(x + at * w, y)}>{digit(c.v[at], { w: w - 1, h: TILE.h })}</g>);
  }
  return out;
}

/** The zeros set in a tray's columns, each standing where it was set while nothing lies on it. */
function zeros(f: Frame, tray: Tray, t: number, ui: Ui): Svgx[] {
  return tray.zeros.map((z, j) => (
    <g {...ui.piece(`z${t}.${j}`)} transform={translate(f.x(z.at) + (f.w - TILE.w) / 2, f.y(t) + (f.h - TILE.h) / 2)}
      {...hidden(tray.cols[z.at].v === "")}>{digit(0, TILE)}</g>));
}

function trayDrawing(s: S, f: Frame, t: number, ui: Ui): Svgx {
  const m = s.trays[t].m, sock = socketRect(f, t);
  const grip = { y: f.y(t) + 10, h: f.tall - 20 };
  return (
    <g id={`tray${t}`}>
      <g transform={translate(0, f.y(t))}>
        <rect width={WIDE} height={f.tall} rx={12} fill={WOOD.face} stroke={WOOD.edge} strokeWidth={1.5} />
        {Array.from({ length: f.n }, (_, i) => (
          <rect transform={translate(f.x(i), 1)} width={f.w} height={f.h - 1} rx={8} fill={WOOD.floor} stroke={WOOD.edge} strokeOpacity={0.45} />))}
      </g>
      {f.rows === 1 ? null : m === undefined
        ? <g id={`socket${t}`}>{wanted(sock)}</g>
        : <g {...ui.piece(`m${t}`)} transform={translate(sock.x, sock.y)}>{digit(s.b![m], { w: sock.w, h: sock.h })}</g>}
      {ui.can(`grip${t}`) && f.rows > 1 ? (
        <g {...ui.piece(`grip${t}`)} transform={translate(GRIP.x, grip.y)}>
          <rect width={GRIP.w} height={grip.h} rx={9} fill={WOOD.edge} stroke={WOOD.edge} strokeWidth={1.5} />
          <g transform={translate(GRIP.w / 2, grip.h / 2)}>{dots(2, 3, C.paper)}</g>
        </g>) : null}
    </g>);
}

/** The first number on its board. */
const board = (a: string): Svgx => (
  <g>
    <rect width={a.length * PITCH + 8} height={50} rx={10} fill={WOOD.face} stroke={WOOD.edge} strokeWidth={1.5} />
    {[...a].map((d, k) => <g transform={translate(6 + k * PITCH, 3)}>{digit(d)}</g>)}
  </g>);

/** A tray's lip, which carries the tray's number off, where there is a place for it. */
const lip = (f: Frame, t: number, ui: Ui): Svgx => (
  <g {...ui.piece(`product${t}`)}>
    {carryFrame({ x: f.x(f.n - 1), y: f.y(t) + f.h + 2, w: f.x(0) + f.w - f.x(f.n - 1), h: LIP - 5 }, ui.can(`product${t}`))}
  </g>);

function draw(s: S, ui: Ui): Svgx {
  const f = frame(s), h = head(s);
  return (
    <g>
      {s.a === undefined
        ? <g id="slotA">{wanted({ x: h.a, y: 3, w: h.aw, h: 48 })}</g>
        : <g id="first" transform={translate(h.a - 6, 2)}>{board(s.a)}</g>}
      <g id="times" transform={translate(h.times, 30)}>
        <path d="M-7 -7L7 7M-7 7L7 -7" stroke={C.ink} strokeWidth={3.5} strokeLinecap="round" />
      </g>
      {s.b === undefined
        ? <g id="slotB">{wanted({ x: h.b, y: 3, w: h.bw, h: 48 })}</g>
        : [...s.b].map((d, k) => (
          <g id={`bt${k}`} transform={translate(h.b + k * PITCH, 5)}>
            <g id={`bu${k}`}>{digit(d)}</g>
            {lined(s) ? <g {...ui.piece(`b${k}`)}>{digit(d)}</g> : null}
          </g>))}
      {rack(s.digits, ui, RACK, 10)}
      {s.trays.map((_, t) => trayDrawing(s, f, t, ui))}
      {s.trays.map((_, t) => lip(f, t, ui))}
      {s.trays.flatMap((tray, t) => tray.cols.flatMap((c, i) => standing(f, c, t, i, ui)))}
      {s.trays.flatMap((tray, t) => zeros(f, tray, t, ui))}
    </g>);
}

function inlets(s: S): Inlet<S>[] {
  const h = head(s), out: Inlet<S>[] = [];
  const take = (which: "a" | "b") => (v: unknown): S => {
    const n = given(v);
    if (n === undefined) return s;
    const next = { ...s, [which]: n, [which === "a" ? "carriedA" : "carriedB"]: true };
    return { ...next, trays: made(next.a, next.b) };
  };
  if (s.a === undefined || (s.carriedA && untouched(s))) out.push({ type: "number", zone: h.aZone, put: take("a") });
  if (s.b === undefined || (s.carriedB && untouched(s))) out.push({ type: "number", zone: h.bZone, put: take("b") });
  return out;
}

export const multiplication: Kind<S> = {
  kind: "multiplication",
  name: "Multiply",
  skills: {
    "along.1": "Put a figure of a times fact from the rack on a column, or take one figure of what stands in a column to another.",
    "digitproduct.1": "With a second number of several digits, put the first digit of a line in the column where that line starts.",
    "multiply.1": "Set a digit of the second number in a tray's socket. Take a tray by its grip and empty it into another tray (and carry in the tray that took it).",
    "multiply.3": "Set a 0 of the second number in a column of a tray: what lies there and above moves one column up.",
  },
  start(g) {
    const a = given(g.a), b = given(g.b);
    return { a, b, trays: made(a, b), digits: freshDigits() };
  },
  size: (s) => ({ w: Math.max(WIDE, head(s).bZone.x + head(s).bZone.w), h: frame(s).height }),
  draw,
  drops,
  outlets: (s): Outlet[] => (s.a === undefined || s.b === undefined ? [] : s.trays.flatMap((tray, t) =>
    (bare(tray) ? [] : [{ piece: `product${t}`, type: "number", value: reading(tray) }]))),
  inlets,
  card: (s) => `${s.a ?? "?"} × ${s.b ?? "?"}`.slice(0, 22),
  samples: [
    { a: "23", b: "4" }, { a: "1", b: "1" }, { a: "9999", b: "9" }, { a: "999", b: "99" }, { a: "99", b: "999" },
    { a: "4738", b: "6" }, { a: "999", b: "90" }, { a: "407", b: "30" }, { a: "5000", b: "2" }, { a: "38", b: "205" },
    { a: "12", b: "300" }, { a: "5" }, { b: "25" },
  ],
};
