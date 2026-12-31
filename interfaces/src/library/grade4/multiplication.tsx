// "Multiply": two numbers, and a tray for each digit of the second, with a place for every column. A digit of the second
// number is a stamp: pressed on a column, the number standing there becomes that many times as much, as one number,
// whatever it is, a carried digit included. A number of two figures stands as two digit tiles on one plate, and either
// tile can be taken to another column, where what it shows is added to what stands there. Nothing is parted or carried
// by itself. With a second number of one digit the first stands on the tray from the start; with more digits each tray
// is empty until the first number is set down on it, at whichever column it is let go over, and a 0 of the second
// number set in a column takes that column, what lay there and above moving one up. A tray taken by its grip is emptied
// into another. Under each column, the stamps it has had.
import { translate, type Svgx } from "dragology";
import { C, DIGIT, digit, slot } from "../look";
import type { Drop, Inlet, Kind, Outlet, Rect, Step, Ui } from "../table";

/** What stands in one column: the number as written there, "" where nothing does. `key` stays with it when it is moved
 *  up, so that it is seen to slide. `by`: the stamps pressed on it, in order. */
type Col = { v: string; key: number; by: string };
type Tray = {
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
const fresh = (n: number): Col[] => Array.from({ length: n }, (_, key) => ({ v: "", key, by: "" }));
/** A second number of two digits or more has a line for each. */
const lined = (s: { b?: string }) => (s.b?.length ?? 1) > 1;
/** The first number standing in a tray's columns, its last digit in column `j`, added to what is there. */
const laid = (tray: Tray, a: string, j: number): Tray => {
  const digits = [...a].reverse();
  return { ...tray, cols: tray.cols.map((c, i) => (i >= j && i - j < digits.length ? { ...c, v: sum(c.v, digits[i - j]) } : c)) };
};
const sum = (x: string, y: string) => (x === "" ? y : y === "" ? x : String(Number(x) + Number(y)));
/** A tray for each digit of the second number. Where there is only one, the first number stands on it. */
const made = (a?: string, b?: string): Tray[] => Array.from({ length: b?.length ?? 1 }, () => {
  const tray: Tray = { cols: fresh(columns(a, b)), zeros: [] };
  return a !== undefined && b !== undefined && b.length === 1 ? laid(tray, a, 0) : tray;
});
const empty = (t: Tray) => t.cols.every((c) => c.v === "");
const bare = (t: Tray) => empty(t) && !t.zeros.length && !t.got && t.cols.every((c) => !c.by);
const untouched = (s: S) => s.trays.every((t) => !t.got && !t.zeros.length && t.cols.every((c) => !c.by));

/** What a tray reads: each column's number, from the highest that holds anything down to the ones. */
function amounts(tray: Tray): string[] {
  let top = -1;
  tray.cols.forEach((c, i) => { if (c.v !== "") top = i; });
  for (const z of tray.zeros) top = Math.max(top, z.at);
  return tray.cols.slice(0, top + 1).map((c) => c.v || "0");
}
const reading = (tray: Tray) => amounts(tray).reverse().join("");

// ---- where things are ----------------------------------------------------------------------------------------------
const WIDE = 776, GAP = 6, SIDE = 44, TOP = 62, BETWEEN = 6, CELL = 66, LIP = 26;
const PITCH = 38, GRIP = { x: 8, w: 28 }, TILE = { w: 32, h: 44 };

/** Each tray is a strip: its columns, and under them, on its lip, the stamps they have had. */
function frame(s: S) {
  const n = s.trays[0].cols.length, rows = s.trays.length;
  const w = Math.floor((WIDE - SIDE - GAP * (n + 1)) / n);
  const tall = CELL + LIP, h = CELL;
  const x = (i: number) => SIDE + GAP + (n - 1 - i) * (w + GAP);
  const y = (t: number) => TOP + t * (tall + BETWEEN);
  return { n, rows, w, h, tall, x, y, height: y(rows - 1) + tall };
}
type Frame = ReturnType<typeof frame>;
const colRect = (f: Frame, t: number, i: number): Rect => ({ x: f.x(i), y: f.y(t), w: f.w, h: f.h });
const trayRect = (f: Frame, t: number): Rect => ({ x: 0, y: f.y(t), w: WIDE, h: f.tall });

/** The top row: the first number on its board, the times sign, the second number's stamps. */
function head(s: S) {
  const a = 24, aw = s.a === undefined ? 150 : s.a.length * PITCH - 4;
  const times = a + aw + 36;
  const b = times + 30, bw = s.b === undefined ? 130 : s.b.length * PITCH - 4;
  return { a, aw, times, b, bw, aZone: { x: a - 4, y: 2, w: aw + 8, h: 50 }, bZone: { x: b - 4, y: 2, w: bw + 8, h: 50 } };
}

// ---- drops ---------------------------------------------------------------------------------------------------------
const set = (s: S, t: number, tray: Tray): S => ({ ...s, trays: s.trays.map((x, k) => (k === t ? tray : x)) });
const put = (tray: Tray, change: Record<number, string>): Tray => ({ ...tray, cols: tray.cols.map((c, i) => (i in change ? { ...c, v: change[i] } : c)) });
const spare = (tray: Tray) => 1 + Math.max(...tray.cols.map((c) => c.key));

/** A 0 set in column `p`: what lay there and above is one column up. What is in the last column stays there. */
function insert(tray: Tray, k: number, p: number): Tray {
  const out = [...tray.cols.slice(0, p), { v: "", key: spare(tray), by: "" }, ...tray.cols.slice(p)];
  const over = out.pop()!;
  if (over.v !== "") out[out.length - 1] = { ...out[out.length - 1], v: sum(out[out.length - 1].v, over.v) };
  const top = tray.cols.length - 1;
  return { ...tray, cols: out, zeros: [...tray.zeros.map((z) => (z.at >= p ? { ...z, at: Math.min(top, z.at + 1) } : z)), { k, at: p }] };
}
/** The `j`th zero taken out again, and what lay above it one column down. */
function takeOut(tray: Tray, j: number): Tray {
  const p = tray.zeros[j].at;
  const out = [...tray.cols.slice(0, p), ...tray.cols.slice(p + 1), { v: "", key: spare(tray), by: "" }];
  return { ...tray, cols: out, zeros: tray.zeros.filter((_, i) => i !== j).map((z) => (z.at > p ? { ...z, at: z.at - 1 } : z)) };
}

/** The id of the tile `r` places from the right of what stands in a column. */
const tile = (t: number, c: Col, r: number) => `d${t}.${c.key}.${r}`;

function drops(s: S): Drop<S>[] {
  const f = frame(s), out: Drop<S>[] = [], home = head(s).bZone;
  const all = s.trays.map((_, t) => t);
  // the first number set down on an empty tray: its last digit in the column it is let go over
  if (s.a !== undefined && s.b !== undefined && lined(s)) {
    for (const t of all) {
      if (!empty(s.trays[t])) continue;
      for (let j = 0; j + s.a.length <= f.n; j++) {
        out.push({ piece: "num", step: { skill: "line.2" }, zone: colRect(f, t, j), to: set(s, t, laid(s.trays[t], s.a, j)) });
      }
    }
  }
  // a digit of the second number pressed on a column; in a second number of several digits a 0 is set in instead
  [...(s.b ?? "")].forEach((d, k) => {
    for (const t of all) {
      const tray = s.trays[t];
      for (let i = 0; i < f.n; i++) {
        if (d === "0" && lined(s)) {
          out.push({ piece: `b${k}`, step: { skill: "multiply.3" }, zone: colRect(f, t, i), to: set(s, t, insert(tray, k, i)) });
          continue;
        }
        const c = tray.cols[i];
        const v = c.v === "" ? "" : String(Number(c.v) * Number(d));
        // four figures is as much as a column shows: a number pressed over and over stops there
        if (v.length > 4) continue;
        const pressed = { ...tray, cols: tray.cols.map((x, j) => (j === i ? { ...c, v, by: c.by.length < 3 ? c.by + d : c.by } : x)) };
        // the first stamp on a line settles which digit it is for
        const skill = lined(s) && tray.cols.every((x) => !x.by) && !tray.got ? "multiply.1" : "along.1";
        out.push({ piece: `b${k}`, step: { skill }, zone: colRect(f, t, i), to: set(s, t, pressed) });
      }
    }
  });
  for (const t of all) {
    const tray = s.trays[t];
    const carry: Step = { skill: tray.got ? "total.1" : "along.1" };
    // any one digit of what stands in a column, taken to another: what it shows is added there
    tray.cols.forEach((c, i) => {
      for (let r = 0; r < c.v.length; r++) {
        const at = c.v.length - 1 - r, rest = c.v.slice(0, at) + c.v.slice(at + 1);
        for (let j = 0; j < f.n; j++) {
          if (j === i) continue;
          const to = sum(tray.cols[j].v, c.v[at]);
          if (to.length > 4) continue;
          out.push({ piece: tile(t, c, r), step: carry, zone: colRect(f, t, j), to: set(s, t, put(tray, { [i]: rest, [j]: to })) });
        }
      }
    });
    tray.zeros.forEach((z, j) => {
      if (tray.cols[z.at].v === "") out.push({ piece: `z${t}.${j}`, step: "move", zone: home, to: set(s, t, takeOut(tray, j)) });
    });
    if (!empty(tray)) {
      for (const u of all) {
        if (u === t) continue;
        const into = s.trays[u];
        const added: Tray = { ...into, got: true, cols: into.cols.map((c, i) => ({ ...c, v: sum(c.v, tray.cols[i].v) })) };
        const left: Tray = { cols: fresh(f.n), zeros: [] };
        out.push({ piece: `grip${t}`, step: { skill: "total.1" }, zone: trayRect(f, u), to: set(set(s, u, added), t, left) });
      }
    }
  }
  return out;
}

// ---- the drawing ---------------------------------------------------------------------------------------------------
const WOOD = { face: "#f6e7c8", edge: "#b08650", floor: "#fbf2de" };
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

function trayDrawing(f: Frame, t: number, ui: Ui): Svgx {
  const grip = { y: f.y(t) + 10, h: f.tall - 20 };
  return (
    <g id={`tray${t}`}>
      <g transform={translate(0, f.y(t))}>
        <rect width={WIDE} height={f.tall} rx={12} fill={WOOD.face} stroke={WOOD.edge} strokeWidth={1.5} />
        {Array.from({ length: f.n }, (_, i) => (
          <rect transform={translate(f.x(i), 1)} width={f.w} height={f.h - 1} rx={8} fill={WOOD.floor} stroke={WOOD.edge} strokeOpacity={0.45} />))}
      </g>
      {ui.can(`grip${t}`) && f.rows > 1 ? (
        <g {...ui.piece(`grip${t}`)} transform={translate(GRIP.x, grip.y)}>
          <rect width={GRIP.w} height={grip.h} rx={9} fill={WOOD.edge} stroke={WOOD.edge} strokeWidth={1.5} />
          {[-9, 0, 9].map((d) => <path d={`M7 ${grip.h / 2 + d}H${GRIP.w - 7}`} stroke={C.paper} strokeWidth={3} strokeLinecap="round" />)}
        </g>) : null}
    </g>);
}

/** A digit of the second number as a stamp: a knob to hold it by over the face that prints. */
const stamp = (d: string): Svgx => (
  <g>
    <rect transform={translate(14, 5)} width={6} height={9} fill={WOOD.edge} />
    <ellipse transform={translate(17, 5)} rx={11} ry={5.5} fill={WOOD.edge} />
    <rect transform={translate(-1, 11)} width={DIGIT.w + 2} height={7} rx={3} fill={WOOD.edge} />
    <g transform={translate(0, 16)}>{digit(d, { w: DIGIT.w, h: 34 })}</g>
  </g>);

/** The first number on its board; where it is to be set down, with a grip at its ones end. */
const board = (a: string, grip: boolean): Svgx => {
  const w = a.length * PITCH - 4;
  return (
    <g>
      <rect width={w + (grip ? 30 : 12)} height={50} rx={10} fill={WOOD.face} stroke={WOOD.edge} strokeWidth={1.5} />
      {grip ? [0, 1, 2].flatMap((j) => [0, 1].map((k) => <circle transform={translate(w + 12 + k * 7, 17 + j * 8)} r={2.2} fill={WOOD.edge} />)) : null}
      {[...a].map((d, k) => <g transform={translate(6 + k * PITCH, 3)}>{digit(d)}</g>)}
    </g>);
};

/** A tray's lip: the stamps each column has had. The whole lip carries the tray's number off, where there is a place for
 *  it. */
function lip(f: Frame, tray: Tray, t: number, ui: Ui): Svgx {
  const left = f.x(f.n - 1);
  return (
    <g {...ui.piece(`product${t}`)}>
      <rect transform={translate(left, f.y(t) + f.h + 2)} width={f.x(0) + f.w - left} height={LIP - 5} rx={8} fill={C.warmFill} stroke={C.warm} strokeWidth={1.5}
        {...hidden(ui.can(`product${t}`))} />
      {tray.cols.map((c, i) => (
        <text id={`by${t}.${i}`} transform={translate(f.x(i) + f.w / 2, f.y(t) + f.h + 19)} textAnchor="middle" fontSize={16} fontWeight={700} fill={WOOD.edge} opacity={c.by ? 1 : 0}>
          {[...c.by].map((d) => `×${d}`).join(" ")}
        </text>))}
    </g>);
}

function draw(s: S, ui: Ui): Svgx {
  const f = frame(s), h = head(s);
  return (
    <g>
      {s.a === undefined
        ? <g id="slotA">{slot({ x: h.a, y: 3, w: h.aw, h: 48 })}</g>
        : <g id="first" transform={translate(h.a - 6, 2)}>
          {/* what stays behind while a copy is carried */}
          <g id="stays">{board(s.a, lined(s))}</g>
          <g {...ui.piece("num")}>{board(s.a, lined(s))}</g>
        </g>}
      <g id="times" transform={translate(h.times, 30)}>
        <path d="M-7 -7L7 7M-7 7L7 -7" stroke={C.ink} strokeWidth={3.5} strokeLinecap="round" />
      </g>
      {s.b === undefined
        ? <g id="slotB">{slot({ x: h.b, y: 3, w: h.bw, h: 48 })}</g>
        : [...s.b].map((d, k) => (
          <g id={`bt${k}`} transform={translate(h.b + k * PITCH, 2)}>
            <g id={`bu${k}`}>{stamp(d)}</g>
            <g {...ui.piece(`b${k}`)}>{stamp(d)}</g>
          </g>))}
      {s.trays.map((_, t) => trayDrawing(f, t, ui))}
      {s.trays.map((tray, t) => lip(f, tray, t, ui))}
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
    "along.1": "Press the second number's digit on a column, or take one digit of what stands in a column to another column.",
    "line.2": "With a second number of several digits, set the first number down on a tray, at the column where that line starts.",
    "total.1": "Take a tray by its grip and empty it into another tray (and carry in the tray that took it).",
    "multiply.1": "Press the first stamp on a line, choosing which digit that line is for.",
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
    (bare(tray) ? [] : [{ piece: `product${t}`, type: "number", value: reading(tray) }]))),
  inlets,
  card: (s) => `${s.a ?? "?"} × ${s.b ?? "?"}`.slice(0, 22),
  samples: [
    { a: "23", b: "4" }, { a: "1", b: "1" }, { a: "9999", b: "9" }, { a: "999", b: "99" }, { a: "99", b: "999" },
    { a: "4738", b: "6" }, { a: "999", b: "90" }, { a: "407", b: "30" }, { a: "5000", b: "2" }, { a: "38", b: "205" },
    { a: "12", b: "300" }, { a: "5" }, { b: "25" },
  ],
};
