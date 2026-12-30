// "Multiply": two numbers, and a tray for each digit of the second. A digit of the second number set in a tray's
// socket makes it that tray's multiplier; a digit of the first set in a column pours that many times itself there.
// A column's tens and its ones lie as two clumps, each on a card like the other. Nothing leaves its column by itself:
// the player takes a clump to another column, where a ten is one bead. A 0 set in a column takes that column, and
// what lay there and above moves one up. A tray taken by its grip is emptied into another. Under each tray, its own
// number: what each of its columns holds.
import { translate, type Svgx } from "dragology";
import { C, DIGIT, digit, place, slot } from "../look";
import type { Drop, Inlet, Kind, Outlet, Rect, Step, Ui } from "../table";

/** What one column of a tray holds. `key` stays with the heap when it is moved up, so that it is seen to slide. */
type Col = { n: number; key: number };
type Tray = {
  /** The digit of the second number in the socket, by its index as written. */
  m?: number;
  /** The columns, 0 the ones. */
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
};

const NUMBER = /^\d+$/;
const given = (v: unknown) => (v !== undefined && NUMBER.test(String(v)) ? String(v) : undefined);

// ---- the values ----------------------------------------------------------------------------------------------------
/** Six columns whatever the values, so that they do not say how long the product is; more only for longer numbers. */
const columns = (a?: string, b?: string) => Math.max(6, (a?.length ?? 0) + (b?.length ?? 0));
const fresh = (n: number): Col[] => Array.from({ length: n }, (_, key) => ({ n: 0, key }));
/** A tray for each digit of the second number. */
const made = (a?: string, b?: string): Tray[] => Array.from({ length: b?.length ?? 1 }, () => ({ cols: fresh(columns(a, b)), zeros: [] }));
const empty = (t: Tray) => t.cols.every((c) => !c.n);
const untouched = (s: S) => s.trays.every((t) => t.m === undefined && empty(t) && !t.zeros.length);

/** What a tray reads: each column's whole amount, from the highest that holds anything down to the ones. */
function amounts(tray: Tray): number[] {
  let top = -1;
  tray.cols.forEach((c, i) => { if (c.n) top = i; });
  for (const z of tray.zeros) top = Math.max(top, z.at);
  return tray.cols.slice(0, top + 1).map((c) => c.n);
}
const reading = (tray: Tray) => [...amounts(tray)].reverse().join("");

// ---- where things are ----------------------------------------------------------------------------------------------
const WIDE = 776, GAP = 6, SIDE = 90, TOP = 54, BETWEEN = 4, HEAPS = 84, LIP = 30;
const PITCH = 38, SOCKET = { x: 19, alone: 36, w: 37, h: 50 }, GRIP = { x: 60, w: 28 };
const CARD = { w: 100, h: 40 };

/** Each tray is a strip: its heaps, and under them, on its lip, its number. */
function frame(s: S) {
  const n = s.trays[0].cols.length, rows = s.trays.length;
  const w = Math.floor((WIDE - SIDE - GAP * (n + 1)) / n);
  const tall = Math.min(HEAPS + LIP, Math.floor((404 - TOP - BETWEEN * (rows - 1)) / rows)), h = tall - LIP;
  const x = (i: number) => SIDE + GAP + (n - 1 - i) * (w + GAP);
  const y = (t: number) => TOP + t * (tall + BETWEEN);
  return { n, rows, w, h, tall, x, y, height: y(rows - 1) + tall };
}
type Frame = ReturnType<typeof frame>;
const colRect = (f: Frame, t: number, i: number): Rect => ({ x: f.x(i), y: f.y(t), w: f.w, h: f.h });
const socketRect = (f: Frame, t: number): Rect => ({ x: f.rows > 1 ? SOCKET.x : SOCKET.alone, y: f.y(t) + (f.h - SOCKET.h) / 2, w: SOCKET.w, h: SOCKET.h });
const trayRect = (f: Frame, t: number): Rect => ({ x: 0, y: f.y(t), w: WIDE, h: f.tall });

/** The top row: the first number, the times sign, the second. */
function head(s: S) {
  const a = 8, aw = s.a === undefined ? 150 : s.a.length * PITCH - 4;
  const times = a + aw + 28;
  const b = times + 28, bw = s.b === undefined ? 130 : s.b.length * PITCH - 4;
  return { a, aw, times, b, bw, aZone: { x: a - 4, y: 0, w: aw + 8, h: 48 }, bZone: { x: b - 4, y: 0, w: bw + 8, h: 48 } };
}

// ---- drops ---------------------------------------------------------------------------------------------------------
const set = (s: S, t: number, tray: Tray): S => ({ ...s, trays: s.trays.map((x, k) => (k === t ? tray : x)) });
const cols = (tray: Tray, change: Record<number, number>): Tray => ({ ...tray, cols: tray.cols.map((c, i) => (i in change ? { ...c, n: change[i] } : c)) });
const spare = (tray: Tray) => 1 + Math.max(...tray.cols.map((c) => c.key));

/** A 0 set in column `p`: what lay there and above is one column up. What is in the last column stays there. */
function insert(tray: Tray, k: number, p: number): Tray {
  const out = [...tray.cols.slice(0, p), { n: 0, key: spare(tray) }, ...tray.cols.slice(p)];
  const over = out.pop()!;
  if (over.n) out[out.length - 1] = { ...out[out.length - 1], n: out[out.length - 1].n + over.n };
  const top = tray.cols.length - 1;
  return { ...tray, cols: out, zeros: [...tray.zeros.map((z) => (z.at >= p ? { ...z, at: Math.min(top, z.at + 1) } : z)), { k, at: p }] };
}
/** The `j`th zero taken out again, and what lay above it one column down. */
function takeOut(tray: Tray, j: number): Tray {
  const p = tray.zeros[j].at;
  const out = [...tray.cols.slice(0, p), ...tray.cols.slice(p + 1), { n: 0, key: spare(tray) }];
  return { ...tray, cols: out, zeros: tray.zeros.filter((_, i) => i !== j).map((z) => (z.at > p ? { ...z, at: z.at - 1 } : z)) };
}

function drops(s: S): Drop<S>[] {
  const f = frame(s), out: Drop<S>[] = [], home = head(s).bZone;
  const all = s.trays.map((_, t) => t);
  // the second number's digits: into a socket, and a 0 also into a column
  [...(s.b ?? "")].forEach((d, k) => {
    for (const t of all) {
      const tray = s.trays[t];
      if (tray.m !== k) out.push({ piece: `b${k}`, step: { skill: "multiply.1" }, zone: socketRect(f, t), to: set(s, t, { ...tray, m: k }) });
      if (d !== "0") continue;
      for (let i = 0; i < f.n; i++) out.push({ piece: `b${k}`, step: { skill: "multiply.3" }, zone: colRect(f, t, i), to: set(s, t, insert(tray, k, i)) });
    }
  });
  // the first number's digits: into a column of a tray that has its multiplier
  [...(s.a ?? "")].forEach((d, k) => {
    for (const t of all) {
      const tray = s.trays[t];
      if (tray.m === undefined) continue;
      const amount = Number(d) * Number(s.b![tray.m]);
      if (!amount) continue;
      // the first heap of a line settles where the line starts
      const step = { skill: empty(tray) && !tray.got ? "line.2" : "along.1" };
      for (let i = 0; i < f.n; i++) out.push({ piece: `a${k}`, step, zone: colRect(f, t, i), to: set(s, t, cols(tray, { [i]: tray.cols[i].n + amount })) });
    }
  });
  for (const t of all) {
    const tray = s.trays[t];
    const carry: Step = { skill: tray.got ? "total.1" : "along.1" };
    // a column's tens and its ones: either clump goes to any column, and is there as many beads as it has pieces
    tray.cols.forEach((c, i) => {
      const tens = Math.floor(c.n / 10), ones = c.n % 10;
      for (let j = 0; j < f.n; j++) {
        if (j === i) continue;
        const zone = colRect(f, t, j), there = tray.cols[j].n;
        if (tens) out.push({ piece: `r${t}.${c.key}`, step: carry, zone, to: set(s, t, cols(tray, { [i]: ones, [j]: there + tens })) });
        if (ones) out.push({ piece: `o${t}.${c.key}`, step: carry, zone, to: set(s, t, cols(tray, { [i]: c.n - ones, [j]: there + ones })) });
      }
    });
    // the multiplier taken out again, and with it what was poured under it
    if (tray.m !== undefined) {
      const { m: _, ...rest } = tray;
      out.push({ piece: `m${t}`, step: "move", zone: home, to: set(s, t, tray.got ? rest : { cols: fresh(f.n), zeros: [] }) });
      if (empty(tray)) {
        for (const u of all) if (u !== t && s.trays[u].m === undefined) {
          out.push({ piece: `m${t}`, step: "move", zone: socketRect(f, u), to: set(set(s, t, rest), u, { ...s.trays[u], m: tray.m }) });
        }
      }
    }
    tray.zeros.forEach((z, j) => {
      if (!tray.cols[z.at].n) out.push({ piece: `z${t}.${j}`, step: "move", zone: home, to: set(s, t, takeOut(tray, j)) });
    });
    if (!empty(tray)) {
      for (const u of all) {
        if (u === t) continue;
        const into = s.trays[u];
        const sum: Tray = { ...into, got: true, cols: into.cols.map((c, i) => ({ ...c, n: c.n + tray.cols[i].n })) };
        const left: Tray = { ...(tray.m === undefined ? {} : { m: tray.m }), cols: fresh(f.n), zeros: [] };
        out.push({ piece: `grip${t}`, step: { skill: "total.1" }, zone: trayRect(f, u), to: set(set(s, u, sum), t, left) });
      }
    }
  }
  return out;
}

// ---- the drawing ---------------------------------------------------------------------------------------------------
const WOOD = { face: "#f6e7c8", edge: "#b08650", floor: "#fbf2de" };

// A heap's drawing has the same elements whatever it holds, the unused ones unseen, so that any can glide into any.
const hidden = (on: boolean) => ({ opacity: on ? 1 : 0, ...(on ? {} : { pointerEvents: "none" }) });

/** A bead, the same as on "Add". */
function bead(i: number): Svgx {
  return (
    <g>
      <circle r={9} fill={place(i).line} />
      <circle transform={translate(-3, -3.2)} r={2.6} fill={C.paper} opacity={0.55} />
    </g>);
}

/** A rod: ten beads pressed into one, standing. */
function rod(i: number): Svgx {
  return (
    <g>
      <rect width={7.6} height={32} rx={3} fill={place(i).line} />
      {Array.from({ length: 9 }, (_, j) => <rect transform={translate(0, (j + 1) * 3.2 - 0.5)} width={7.6} height={1} fill={C.paper} />)}
    </g>);
}

/** The card a clump lies on, the same under both. */
const card = (): Svgx => (
  <g>
    <rect transform={translate(1.5, 2.5)} width={CARD.w} height={CARD.h} rx={8} fill={C.ink} opacity={0.12} />
    <rect width={CARD.w} height={CARD.h} rx={8} fill={C.paper} stroke={WOOD.edge} strokeWidth={1.5} />
  </g>);

/** Up to nine beads on their card. */
const onesClump = (i: number, n: number): Svgx => (
  <g>
    {card()}
    {Array.from({ length: 10 }, (_, j) => {
      const at = translate((j % 5) * 20 + 10, j < 5 ? 30 : 10);
      return (
        <g transform={at}>
          <circle r={6.5} fill="none" stroke={C.line} strokeWidth={1.2} />
          <g opacity={j < n ? 1 : 0}>{bead(i)}</g>
        </g>);
    })}
  </g>);

/** The tens on their card: up to ten rods side by side; more are one strapped bundle with its number. */
function tensClump(i: number, n: number): Svgx {
  const many = n > 10;
  return (
    <g>
      {card()}
      {Array.from({ length: 10 }, (_, j) => (
        <g transform={translate(3 + j * 9.6, 4)}>
          <rect width={7.6} height={32} rx={3} fill="none" stroke={C.line} strokeWidth={1.2} opacity={many ? 0 : 1} />
          <g opacity={j < (many ? 3 : n) ? 1 : 0}>{rod(i)}</g>
        </g>))}
      <rect transform={translate(2, 16)} width={31} height={8} rx={3} fill={C.ink} opacity={many ? 1 : 0} />
      <text transform={translate(64, 29)} textAnchor="middle" fontSize={24} fontWeight={700} fill={place(i).line} opacity={many ? 1 : 0}>{String(n)}</text>
    </g>);
}

/** A column's two clumps, the tens above the ones. */
function heap(f: Frame, tray: Tray, t: number, i: number, ui: Ui): Svgx[] {
  const c = tray.cols[i], tens = Math.floor(c.n / 10), ones = c.n % 10;
  const k = Math.min(1, (f.w - 6) / CARD.w, f.h / HEAPS);
  const x = f.x(i) + (f.w - CARD.w * k) / 2;
  const clump = (id: string, y: number, body: Svgx) => (
    <g {...ui.piece(id)} transform={translate(x, y)}><g transform={`scale(${k})`}>{body}</g></g>);
  const out: Svgx[] = [];
  if (tens) out.push(clump(`r${t}.${c.key}`, f.y(t) + 2, tensClump(i, tens)));
  if (ones) out.push(clump(`o${t}.${c.key}`, f.y(t) + f.h - CARD.h * k - 2, onesClump(i, ones)));
  return out;
}

/** The zeros set in a tray's columns, each standing where it was set while nothing lies on it. */
function zeros(f: Frame, tray: Tray, t: number, ui: Ui): Svgx[] {
  const size = { w: 30, h: Math.min(38, f.h - 8) };
  return tray.zeros.map((z, j) => (
    <g {...ui.piece(`z${t}.${j}`)} transform={translate(f.x(z.at) + (f.w - size.w) / 2, f.y(t) + (f.h - size.h) / 2)}
      {...hidden(!tray.cols[z.at].n)}>{digit(0, size)}</g>));
}

function trayDrawing(s: S, f: Frame, t: number, ui: Ui): Svgx {
  const tray = s.trays[t], sock = socketRect(f, t), grip = { y: f.y(t) + 8, h: f.h - 16 };
  return (
    <g id={`tray${t}`}>
      <g transform={translate(0, f.y(t))}>
        <rect width={WIDE} height={f.tall} rx={12} fill={WOOD.face} stroke={WOOD.edge} strokeWidth={1.5} />
        {Array.from({ length: f.n }, (_, i) => (
          <rect transform={translate(f.x(i), 1)} width={f.w} height={f.h - 1} rx={8} fill={WOOD.floor} stroke={WOOD.edge} strokeOpacity={0.45} />))}
      </g>
      <g id={`times${t}`} transform={translate(f.rows > 1 ? 10 : 22, f.y(t) + f.h / 2)}>
        <path d="M-4 -4L4 4M-4 4L4 -4" stroke={WOOD.edge} strokeWidth={2.5} strokeLinecap="round" />
      </g>
      {tray.m === undefined
        ? <g id={`socket${t}`}>{slot(sock)}</g>
        : <g {...ui.piece(`m${t}`)} transform={translate(sock.x, sock.y)}>{digit(s.b![tray.m], { w: sock.w, h: sock.h })}</g>}
      {ui.can(`grip${t}`) ? (
        <g {...ui.piece(`grip${t}`)} transform={translate(GRIP.x, grip.y)}>
          <rect width={GRIP.w} height={grip.h} rx={9} fill={WOOD.edge} stroke={WOOD.edge} strokeWidth={1.5} />
          {[-9, 0, 9].map((d) => <path d={`M7 ${grip.h / 2 + d}H${GRIP.w - 7}`} stroke={C.paper} strokeWidth={3} strokeLinecap="round" />)}
        </g>) : null}
    </g>);
}

/** A tray's own number, each column's amount under its column. It can be carried off where there is a place for it. */
function number(f: Frame, tray: Tray, t: number, ui: Ui): Svgx {
  const read = amounts(tray), y = f.y(t) + f.h, left = f.x(f.n - 1);
  return (
    <g {...ui.piece(`product${t}`)}>
      <rect transform={translate(left, y)} width={f.x(0) + f.w - left} height={LIP - 2} rx={9} fill={C.warmFill} stroke={C.warm} strokeWidth={1.5}
        {...hidden(ui.can(`product${t}`))} />
      {Array.from({ length: f.n }, (_, i) => {
        const v = i < read.length ? String(read[i]) : "", w = Math.max(30, 12 + v.length * 15);
        return <g id={`s${t}.${i}`} transform={translate(f.x(i) + (f.w - w) / 2, y)} opacity={v ? 1 : 0}>{digit(v, { w, h: LIP - 2 })}</g>;
      })}
    </g>);
}

function draw(s: S, ui: Ui): Svgx {
  const f = frame(s), h = head(s);
  return (
    <g>
      {s.a === undefined
        ? <g id="slotA">{slot({ x: h.a, y: 1, w: h.aw, h: 46 })}</g>
        : [...s.a].map((d, k) => (
          <g id={`at${k}`} transform={translate(h.a + k * PITCH, 2)}>
            {/* what stays behind while a copy is carried */}
            <g id={`au${k}`}>{digit(d)}</g>
            <g {...ui.piece(`a${k}`)}>{digit(d)}</g>
          </g>))}
      <g id="times" transform={translate(h.times, 24)}>
        <path d="M-7 -7L7 7M-7 7L7 -7" stroke={C.ink} strokeWidth={3.5} strokeLinecap="round" />
      </g>
      {s.b === undefined
        ? <g id="slotB">{slot({ x: h.b, y: 1, w: h.bw, h: 46 })}</g>
        : [...s.b].map((d, k) => (
          <g id={`bt${k}`} transform={translate(h.b + k * PITCH, 2)}>
            <g id={`bu${k}`}>{digit(d)}</g>
            <g {...ui.piece(`b${k}`)}>{digit(d)}</g>
          </g>))}
      {s.trays.map((_, t) => trayDrawing(s, f, t, ui))}
      {s.trays.map((tray, t) => number(f, tray, t, ui))}
      {s.trays.flatMap((tray, t) => tray.cols.flatMap((_, i) => heap(f, tray, t, i, ui)))}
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
    "along.1": "Pour a further digit of the first number into a tray, or take one of a column's clumps to another column.",
    "line.2": "Pour the first digit into a tray, in the column where its line starts.",
    "total.1": "Take a tray by its grip and empty it into another tray (and carry in the tray that took it).",
    "multiply.1": "Set a digit of the second number in a tray's socket.",
    "multiply.3": "Set a 0 of the second number in a column of a tray: what lies there and above moves one column up.",
  },
  start(g) {
    const a = given(g.a), b = given(g.b);
    return { a, b, trays: made(a, b) };
  },
  size: (s) => ({ w: Math.max(WIDE, head(s).bZone.x + head(s).bZone.w), h: frame(s).height }),
  draw,
  drops,
  outlets: (s): Outlet[] => (s.a === undefined || s.b === undefined ? [] : s.trays.flatMap((tray, t) =>
    (amounts(tray).length ? [{ piece: `product${t}`, type: "number", value: reading(tray) }] : []))),
  inlets,
  card: (s) => `${s.a ?? "?"} × ${s.b ?? "?"}`.slice(0, 22),
  samples: [
    { a: "23", b: "4" }, { a: "1", b: "1" }, { a: "9999", b: "9" }, { a: "999", b: "99" }, { a: "99", b: "999" },
    { a: "4738", b: "6" }, { a: "999", b: "90" }, { a: "407", b: "30" }, { a: "5000", b: "2" }, { a: "38", b: "205" },
    { a: "12", b: "300" }, { a: "5" }, { b: "25" },
  ],
};
