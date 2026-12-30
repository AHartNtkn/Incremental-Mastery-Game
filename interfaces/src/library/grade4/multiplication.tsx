// "Multiply": two numbers, and a tray for each digit of the second. A digit of the second number set in a tray's
// socket makes it that tray's multiplier; a digit of the first set in a column pours that many times itself there, as
// rods of ten and beads. Nothing leaves its column by itself: the player takes rods or beads to another column, where
// each is one bead; a 0 set at the end shoves every heap one column up; a tray taken by its grip is emptied into
// another. The product is what each column of the bottom tray holds, read off in a row.
import { translate, type Svgx } from "dragology";
import { C, DIGIT, digit, place, slot } from "../look";
import type { Drop, Inlet, Kind, Outlet, Rect, Step, Ui } from "../table";

/** What one column of a tray holds. `c`: the beads last brought here, while they still lie loose: how many, the
 *  column they left, and whether they were rods there. */
type Col = { n: number; c?: { k: number; from: number; rods: boolean } };
type Tray = {
  /** The digit of the second number in the socket, by its index as written. */
  m?: number;
  /** The columns, 0 the ones. */
  cols: Col[];
  /** The zeros set at the end, each by its index in the second number. */
  zeros: number[];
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
const fresh = (n: number): Col[] => Array.from({ length: n }, () => ({ n: 0 }));
/** A tray for each digit of the second number. */
const made = (a?: string, b?: string): Tray[] => Array.from({ length: b?.length ?? 1 }, () => ({ cols: fresh(columns(a, b)), zeros: [] }));
const empty = (t: Tray) => t.cols.every((c) => !c.n);
const untouched = (s: S) => s.trays.every((t) => t.m === undefined && empty(t));

/** What the bottom tray reads: each column's whole amount, from the highest that holds anything down to the ones. */
function amounts(s: S): number[] {
  const cols = s.trays[s.trays.length - 1].cols;
  let top = -1;
  cols.forEach((c, i) => { if (c.n) top = i; });
  return cols.slice(0, top + 1).map((c) => c.n);
}
const product = (s: S) => [...amounts(s)].reverse().join("");

// ---- where things are ----------------------------------------------------------------------------------------------
const WIDE = 776, GAP = 6, SIDE = 90, END = 44, TOP = 54, TRAY = 94, PLATE = 46;
const PITCH = 38, SOCKET = { x: 19, alone: 36, w: 37, h: 50 }, GRIP = { x: 60, w: 28 };

function frame(s: S) {
  const n = s.trays[0].cols.length, rows = s.trays.length;
  const w = Math.floor((WIDE - SIDE - END - GAP * (n + 1)) / n);
  const h = Math.min(TRAY, Math.floor((404 - TOP - GAP - PLATE - GAP * (rows - 1)) / rows));
  const x = (i: number) => SIDE + GAP + (n - 1 - i) * (w + GAP);
  const y = (t: number) => TOP + t * (h + GAP);
  const plate = y(rows - 1) + h + GAP;
  return { n, rows, w, h, x, y, plate, end: SIDE + GAP + n * (w + GAP), height: plate + PLATE };
}
type Frame = ReturnType<typeof frame>;
const colRect = (f: Frame, t: number, i: number): Rect => ({ x: f.x(i), y: f.y(t), w: f.w, h: f.h });
const socketRect = (f: Frame, t: number): Rect => ({ x: f.rows > 1 ? SOCKET.x : SOCKET.alone, y: f.y(t) + (f.h - SOCKET.h) / 2, w: SOCKET.w, h: SOCKET.h });
const endRect = (f: Frame, t: number): Rect => ({ x: f.end, y: f.y(t), w: END, h: f.h });
const trayRect = (f: Frame, t: number): Rect => ({ x: 0, y: f.y(t), w: WIDE, h: f.h });

/** The top row: the first number, the times sign, the second. */
function head(s: S) {
  const a = 8, aw = s.a === undefined ? 150 : s.a.length * PITCH - 4;
  const times = a + aw + 28;
  const b = times + 28, bw = s.b === undefined ? 130 : s.b.length * PITCH - 4;
  return { a, aw, times, b, bw, aZone: { x: a - 4, y: 0, w: aw + 8, h: 48 }, bZone: { x: b - 4, y: 0, w: bw + 8, h: 48 } };
}

// ---- drops ---------------------------------------------------------------------------------------------------------
const set = (s: S, t: number, tray: Tray): S => ({ ...s, trays: s.trays.map((x, k) => (k === t ? tray : x)) });
const cols = (tray: Tray, change: Record<number, Col>): Tray => ({ ...tray, cols: tray.cols.map((c, i) => change[i] ?? c) });
/** `k` beads brought to a column: they stay marked as brought while they lie loose there. */
const bring = (to: Col, k: number, from: number, rods: boolean): Col =>
  ({ n: to.n + k, ...((to.n % 10) + k <= 9 ? { c: { k, from, rods } } : {}) });
/** Every heap one column up (`by` 1) or back down (-1); what is in the last column stays there. */
function shove(tray: Tray, by: 1 | -1): Col[] {
  const out = fresh(tray.cols.length);
  tray.cols.forEach((c, i) => {
    const j = Math.min(tray.cols.length - 1, i + by);
    if (j < 0 || !c.n) return;
    out[j] = out[j].n ? { n: out[j].n + c.n } : { n: c.n, ...(c.c ? { c: { ...c.c, from: c.c.from + by } } : {}) };
  });
  return out;
}

/** A heap's id goes up with it when it is shoved, so that it is seen to slide. */
const heapId = (what: "r" | "o" | "c", t: number, i: number, tray: Tray) => `${what}${t}.${i - tray.zeros.length}`;

function drops(s: S): Drop<S>[] {
  const f = frame(s), out: Drop<S>[] = [], home = head(s).bZone;
  const all = s.trays.map((_, t) => t);
  // the second number's digits: into a socket, and a 0 also to the end of a tray
  [...(s.b ?? "")].forEach((d, k) => {
    for (const t of all) {
      const tray = s.trays[t];
      if (tray.m !== k) out.push({ piece: `b${k}`, step: { skill: "multiply.1" }, zone: socketRect(f, t), to: set(s, t, { ...tray, m: k }) });
      if (d === "0" && !empty(tray)) {
        out.push({ piece: `b${k}`, step: { skill: "multiply.3" }, zone: endRect(f, t), to: set(s, t, { ...tray, cols: shove(tray, 1), zeros: [...tray.zeros, k] }) });
      }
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
      for (let i = 0; i < f.n; i++) out.push({ piece: `a${k}`, step, zone: colRect(f, t, i), to: set(s, t, cols(tray, { [i]: { n: tray.cols[i].n + amount } })) });
    }
  });
  for (const t of all) {
    const tray = s.trays[t];
    const carry: Step = { skill: tray.got ? "total.1" : "along.1" };
    tray.cols.forEach((c, i) => {
      const rods = Math.floor(c.n / 10), brought = c.c?.k ?? 0, loose = (c.n % 10) - brought;
      for (let j = 0; j < f.n; j++) {
        if (j === i) continue;
        const to = tray.cols[j], zone = colRect(f, t, j);
        if (rods) {
          out.push({ piece: heapId("r", t, i, tray), step: carry, zone, to: set(s, t, cols(tray, { [i]: { ...c, n: c.n - rods * 10 }, [j]: bring(to, rods, i, true) })) });
        }
        if (loose) {
          out.push({ piece: heapId("o", t, i, tray), step: carry, zone, to: set(s, t, cols(tray, { [i]: { n: c.n - loose }, [j]: bring(to, loose, i, false) })) });
        }
        if (c.c) {
          // back where they came from, they are what they were there
          const back = j === c.c.from;
          const there = back ? { n: to.n + c.c.k * (c.c.rods ? 10 : 1) } : bring(to, c.c.k, c.c.from, c.c.rods);
          out.push({ piece: heapId("c", t, i, tray), step: back ? "move" : carry, zone, to: set(s, t, cols(tray, { [i]: { n: c.n - c.c.k }, [j]: there })) });
        }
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
    if (tray.zeros.length && !tray.cols[0].n) {
      out.push({ piece: `z${t}`, step: "move", zone: home, to: set(s, t, { ...tray, cols: shove(tray, -1), zeros: tray.zeros.slice(0, -1) }) });
    }
    if (!empty(tray)) {
      for (const u of all) {
        if (u === t) continue;
        const into = s.trays[u];
        const sum: Tray = { ...into, got: true, cols: into.cols.map((c, i) => (tray.cols[i].n ? { n: c.n + tray.cols[i].n } : c)) };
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

/** A bead, the same as on "Add": a ringed one has been brought from another column. */
function bead(i: number, ringed: boolean): Svgx {
  const c = place(i);
  return (
    <g>
      <circle r={9} fill={c.line} />
      {ringed
        ? <g><circle r={6} fill="none" stroke={C.paper} strokeWidth={2.2} /><circle r={9} fill="none" stroke={C.ink} strokeWidth={1.5} /></g>
        : <circle transform={translate(-3, -3.2)} r={2.6} fill={C.paper} opacity={0.55} />}
    </g>);
}
/** Where bead `j` of a column lies, in the column's box of 100 by 94: two rows of five, the lower one first. */
const spot = (j: number) => ({ x: (j % 5) * 20 + 10, y: j % 10 < 5 ? 80 : 60 });
/** `n` beads, lying from place `from` on. */
const beads = (i: number, from: number, n: number, ringed: boolean): Svgx => (
  <g>
    {Array.from({ length: 9 }, (_, j) => (
      <g transform={translate(spot(from + j).x, spot(from + j).y)} {...hidden(j < n)}>{bead(i, ringed)}</g>))}
  </g>);

/** A rod: ten beads pressed into one, standing. */
function rod(i: number): Svgx {
  const c = place(i);
  return (
    <g>
      <rect width={9.5} height={44} rx={3.5} fill={c.line} />
      {Array.from({ length: 9 }, (_, j) => <rect transform={translate(0, (j + 1) * 4.4 - 0.6)} width={9.5} height={1.2} fill={C.paper} />)}
      <rect transform={translate(1.6, 2)} width={1.6} height={40} rx={0.8} fill={C.paper} opacity={0.35} />
    </g>);
}

/** The rods of a column: up to nine side by side; more are one strapped bundle with its number. */
function bundle(i: number, rods: number): Svgx {
  const many = rods > 9, shown = many ? 3 : rods;
  const pitch = many ? 10.8 : Math.min(14, 96 / rods), left = many ? 12 : 50 - (rods * pitch - (pitch - 9.5)) / 2;
  return (
    <g>
      {Array.from({ length: 9 }, (_, j) => <g transform={translate(left + Math.min(j, shown - 1) * pitch, 5)} {...hidden(j < shown)}>{rod(i)}</g>)}
      <rect transform={translate(9, 20)} width={37} height={9} rx={3} fill={C.ink} {...hidden(many)} />
      <text transform={translate(68, 34)} textAnchor="middle" fontSize={24} fontWeight={700} fill={place(i).line} {...hidden(many)}>{String(rods)}</text>
    </g>);
}

/** What a column holds, drawn in its box. */
function heap(s: S, f: Frame, t: number, i: number, ui: Ui): Svgx[] {
  const tray = s.trays[t], c = tray.cols[i];
  if (!c.n) return [];
  const rods = Math.floor(c.n / 10), brought = c.c?.k ?? 0, loose = (c.n % 10) - brought;
  const k = Math.min(1, f.w / 100, f.h / TRAY);
  const at = translate(f.x(i) + (f.w - 100 * k) / 2, f.y(t) + (f.h - TRAY * k) / 2);
  const part = (what: "r" | "o" | "c", body: Svgx) => (
    <g {...ui.piece(heapId(what, t, i, tray))} transform={at}><g transform={`scale(${k})`}>{body}</g></g>);
  const out: Svgx[] = [];
  if (rods) out.push(part("r", <g><rect transform={translate(2, 1)} width={96} height={48} rx={8} fill={C.paper} fillOpacity={0} />{bundle(i, rods)}</g>));
  if (loose) {
    out.push(part("o", (
      <g>
        <rect transform={translate(0, loose > 5 ? 50 : 70)} width={Math.min(loose, 5) * 20} height={loose > 5 ? 40 : 20} fill={C.paper} fillOpacity={0} />
        {beads(i, 0, loose, false)}
      </g>)));
  }
  if (brought) out.push(part("c", beads(i, loose, brought, true)));
  return out;
}

function trayDrawing(s: S, f: Frame, t: number, ui: Ui): Svgx {
  const tray = s.trays[t], sock = socketRect(f, t), end = endRect(f, t), grip = { y: f.y(t) + 8, h: f.h - 16 };
  const full = !empty(tray);
  return (
    <g id={`tray${t}`}>
      <g transform={translate(0, f.y(t))}>
        <rect width={WIDE} height={f.h} rx={12} fill={WOOD.face} stroke={WOOD.edge} strokeWidth={1.5} />
        {Array.from({ length: f.n }, (_, i) => <rect transform={translate(f.x(i), 4)} width={f.w} height={f.h - 8} rx={9} fill={WOOD.floor} />)}
      </g>
      <g id={`times${t}`} transform={translate(f.rows > 1 ? 10 : 22, f.y(t) + f.h / 2)}>
        <path d="M-4 -4L4 4M-4 4L4 -4" stroke={WOOD.edge} strokeWidth={2.5} strokeLinecap="round" />
      </g>
      {tray.m === undefined
        ? <g id={`socket${t}`}>{slot(sock)}</g>
        : <g {...ui.piece(`m${t}`)} transform={translate(sock.x, sock.y)}>{digit(s.b![tray.m], { w: sock.w, h: sock.h })}</g>}
      {f.rows > 1 ? (
        <g {...ui.piece(`grip${t}`)} transform={translate(GRIP.x, grip.y)}>
          <rect width={GRIP.w} height={grip.h} rx={9} fill={full ? WOOD.edge : WOOD.face} stroke={WOOD.edge} strokeWidth={1.5} />
          {[-9, 0, 9].map((d) => <path d={`M7 ${grip.h / 2 + d}H${GRIP.w - 7}`} stroke={full ? C.paper : WOOD.edge} strokeWidth={3} strokeLinecap="round" />)}
        </g>) : null}
      <g id={`end${t}`} transform={translate(end.x, end.y + 4)}>
        <rect width={END - 4} height={end.h - 8} rx={9} fill={tray.zeros.length ? "none" : C.slot} fillOpacity={0.6} stroke={WOOD.edge} strokeWidth={1.2} strokeDasharray="5 4" />
        <path opacity={tray.zeros.length ? 0 : 1} d={`M22 ${end.h / 2 - 13}l-9 9l9 9M31 ${end.h / 2 - 13}l-9 9l9 9`} fill="none" stroke={WOOD.edge} strokeWidth={2.5} strokeLinecap="round" strokeLinejoin="round" />
      </g>
    </g>);
}

/** The zeros set at the end of a tray, the last one on top. */
function zeros(s: S, f: Frame, t: number, ui: Ui): Svgx[] {
  const n = s.trays[t].zeros.length, shown = Math.min(n, 3);
  if (!shown) return [];
  const end = endRect(f, t), size = { w: 30, h: Math.min(36, end.h - 14) };
  const step = 7, top = end.y + (end.h - size.h - (shown - 1) * step) / 2;
  return Array.from({ length: shown }, (_, j) => {
    const last = j === shown - 1;
    return (
      <g {...(last ? ui.piece(`z${t}`) : { id: `z${t}.${j}` })} transform={translate(end.x + 5, top + j * step)}>
        {digit(0, size)}
        <text transform={translate(size.w - 2, 9)} textAnchor="end" fontSize={11} fill={C.ink} opacity={last && n > 3 ? 1 : 0}>{String(n)}</text>
      </g>);
  });
}

function plate(s: S, f: Frame, ui: Ui): Svgx {
  const read = amounts(s), ready = read.length && s.a !== undefined && s.b !== undefined;
  const middle = (i: number) => f.x(i) + f.w / 2;
  const box = read.length ? { x: middle(read.length - 1) - 36, w: middle(0) - middle(read.length - 1) + 72 } : { x: 0, w: 0 };
  return (
    <g>
      {Array.from({ length: f.n }, (_, i) => (i < read.length ? null : (
        <g id={`blank${i}`} transform={translate(middle(i) - DIGIT.w / 2, f.plate + 1)}>
          <rect width={DIGIT.w} height={DIGIT.h} rx={7} fill={C.slot} stroke={C.line} strokeWidth={1.5} />
        </g>)))}
      <g {...ui.piece("product")}>
        <rect transform={translate(box.x, f.plate)} width={box.w} height={PLATE} rx={11} fill={C.warmFill} stroke={C.warm} strokeWidth={1.5} opacity={ready ? 1 : 0} />
        {read.map((n, i) => {
          const v = String(n), w = v.length > 1 ? 14 + v.length * 17 : DIGIT.w;
          return <g id={`s${i}`} transform={translate(middle(i) - w / 2, f.plate + 1)}>{digit(v, { w, h: DIGIT.h })}</g>;
        })}
      </g>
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
      {s.trays.flatMap((tray, t) => tray.cols.flatMap((_, i) => heap(s, f, t, i, ui)))}
      {s.trays.flatMap((_, t) => zeros(s, f, t, ui))}
      {plate(s, f, ui)}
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
    "along.1": "Pour a further digit of the first number into a tray, or take a column's rods or beads to another column.",
    "line.2": "Pour the first digit into a tray, in the column where its line starts.",
    "total.1": "Take a tray by its grip and empty it into another tray (and carry in the tray that took it).",
    "multiply.1": "Set a digit of the second number in a tray's socket.",
    "multiply.3": "Set a 0 of the second number at the end of a tray, which shoves every heap one column up.",
  },
  start(g) {
    const a = given(g.a), b = given(g.b);
    return { a, b, trays: made(a, b) };
  },
  size: (s) => ({ w: Math.max(WIDE, head(s).bZone.x + head(s).bZone.w), h: frame(s).height }),
  draw,
  drops,
  outlets: (s): Outlet[] => (s.a !== undefined && s.b !== undefined && amounts(s).length ? [{ piece: "product", type: "number", value: product(s) }] : []),
  inlets,
  card: (s) => `${s.a ?? "?"} × ${s.b ?? "?"}`.slice(0, 22),
  samples: [
    { a: "23", b: "4" }, { a: "1", b: "1" }, { a: "9999", b: "9" }, { a: "999", b: "99" }, { a: "99", b: "999" },
    { a: "4738", b: "6" }, { a: "999", b: "90" }, { a: "407", b: "30" }, { a: "5000", b: "2" }, { a: "38", b: "205" },
    { a: "12", b: "300" }, { a: "5" }, { b: "25" },
  ],
};
