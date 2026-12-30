// "Add": two numbers added column by column. The first number lies as beads, one tray to a place. Each digit of the
// second is a bag that pours into whatever tray it is let go over. Beads settle into ten-frames, and a full frame is
// one piece: set down in another tray it is one bead there. The sum is how many each tray holds, read off in a row.
import { translate, type Svgx } from "dragology";
import { C, DIGIT, digit, place, places, slot } from "../look";
import type { Drop, Inlet, Kind, Outlet, Rect, Ui } from "../table";

/** A bead. A carried one stands for the ten in `ten`, which came from place `from`. */
type Bead = { id: string; bag?: number; ten?: Bead[]; from?: number };
type S = {
  a?: string;
  b?: string;
  /** The number was carried in, not given: until work starts, another may be carried in its stead. */
  carriedA?: boolean;
  carriedB?: boolean;
  /** The beads in each tray, by place: 0 the ones, -1 the tenths. */
  beads: Record<number, Bead[]>;
  /** Where each poured bag went: its index in the second number, then the place. */
  poured: Record<number, number>;
  /** The point stands after this place. */
  point?: number;
  carries: number;
};

const NUMBER = /^\d+(\.\d+)?$/;
const given = (v: unknown) => (v !== undefined && NUMBER.test(String(v)) ? String(v) : undefined);

// ---- the values ----------------------------------------------------------------------------------------------------
const bags = (s: S) => (s.b === undefined ? [] : places(s.b));
const count = (s: S, p: number) => s.beads[p]?.length ?? 0;
const needsPoint = (s: S) => [s.a, s.b].some((n) => n?.includes("."));
const lowest = (n?: string) => (n === undefined ? 0 : Math.min(...places(n).map((x) => x.i)));
const untouched = (s: S) => !s.carries && s.point === undefined && !Object.keys(s.poured).length;

/** The beads of a number, put into its trays. */
function lay(beads: S["beads"], n: string): S["beads"] {
  const out: S["beads"] = Object.fromEntries(Object.entries(beads).map(([p, l]) => [p, l.filter((x) => !x.id.startsWith("a"))]));
  for (const { d, i } of places(n)) out[i] = [...Array.from({ length: Number(d) }, (_, j) => ({ id: `a${i}.${j}` })), ...(out[i] ?? [])];
  return out;
}

// ---- where things are ----------------------------------------------------------------------------------------------
const GAP = 8, WIDE = 776;
const SHELF = 56, FIRST_Y = 57, TRAY_Y = 104, TRAY_H = 250, SUM_Y = 358, H = 404;
const PITCH = 41, FRAME = { w: 100, h: 40 };
const BAG = { w: 40, h: 56, pitch: 44 }, PLUS = 26, DOT = 30;

/** The trays: always six for whole numbers, or three places before the point and two after, so that their number does
 *  not say whether a digit in front will come; more only for longer numbers. */
function trays(s: S) {
  const all = [s.a, s.b].flatMap((n) => (n === undefined ? [] : places(n).map((x) => x.i)));
  const used = Object.keys(s.beads).map(Number).filter((p) => count(s, p));
  const dec = needsPoint(s);
  const hi = Math.max(dec ? 2 : 5, ...all, ...used), lo = Math.min(dec ? -2 : 0, ...all, ...used);
  const n = hi - lo + 1;
  const w = Math.min(120, Math.floor((WIDE - GAP * (n - 1)) / n));
  const x = (p: number) => (hi - p) * (w + GAP);
  return { hi, lo, w, x, width: n * w + GAP * (n - 1), list: Array.from({ length: n }, (_, k) => hi - k) };
}
type Trays = ReturnType<typeof trays>;
const trayRect = (t: Trays, p: number): Rect => ({ x: t.x(p), y: TRAY_Y, w: t.w, h: TRAY_H });
/** The gap in the row of the sum between place g and the next one down. */
const gapRect = (t: Trays, g: number): Rect => ({ x: t.x(g) + t.w + GAP / 2 - 30, y: SUM_Y, w: 60, h: H - SUM_Y });

/** The second number as it stands on the shelf: its bags, and the point between them where it is written. */
function shelf(s: S) {
  let x = PLUS;
  const at: number[] = [];
  let dot: number | undefined;
  for (const [k, b] of bags(s).entries()) {
    if (b.i === -1) { dot = x; x += DOT; }
    at[k] = x;
    x += BAG.pitch;
  }
  if (s.b === undefined) x += 150;
  if (dot === undefined && needsPoint(s)) { dot = x; x += DOT; }
  return { at, dot, zone: { x: 0, y: 0, w: Math.max(x, 180), h: SHELF } };
}

// ---- the sum -------------------------------------------------------------------------------------------------------
/** The places whose count is read: from the highest tray holding a bead down to the lowest place of either number.
 *  Empty places in front stay blank. The point, once down, has a figure before it. */
function read(s: S): number[] {
  const used = Object.keys(s.beads).map(Number).filter((p) => count(s, p));
  const low = Math.min(lowest(s.a), lowest(s.b), ...used);
  if (s.a === undefined && !used.length) return [];
  let top = used.length ? Math.max(...used) : low < 0 ? low : 0;
  let bottom = low;
  if (s.point !== undefined) { top = Math.max(top, s.point); bottom = Math.min(bottom, s.point); }
  return Array.from({ length: Math.max(0, top - bottom + 1) }, (_, k) => top - k);
}
/** The sum as a written number: what the squares read, one after another. */
function total(s: S): string {
  return read(s).map((p) => String(count(s, p)) + (p === s.point ? "." : "")).join("").replace(/\.$/, "");
}
const done = (s: S) =>
  s.a !== undefined && s.b !== undefined && bags(s).every((b, k) => b.d === "0" || k in s.poured) && (!needsPoint(s) || s.point !== undefined);

// ---- drops ---------------------------------------------------------------------------------------------------------
const without = (s: S, p: number, gone: Bead[]) => (s.beads[p] ?? []).filter((x) => !gone.includes(x));
const put = (s: S, p: number, more: Bead[], beads = s.beads): S["beads"] => ({ ...beads, [p]: [...(beads[p] ?? []), ...more] });
const tensOf = (s: S, p: number) => Math.floor(count(s, p) / 10);

/** A poured bag's beads, while every one of them still lies loose in the tray it went to. */
function still(s: S, k: number): Bead[] | undefined {
  const mine = (s.beads[s.poured[k]] ?? []).filter((x) => x.bag === k);
  return mine.length === Number(bags(s)[k].d) ? mine : undefined;
}

function drops(s: S): Drop<S>[] {
  const t = trays(s), home = shelf(s).zone, out: Drop<S>[] = [];
  const add = { skill: "sum.1" }, carry = { skill: "group40.1" };
  bags(s).forEach((b, k) => {
    if (b.d === "0") return;
    const piece = `bag${k}`, from = s.poured[k];
    if (from === undefined) {
      const fresh = Array.from({ length: Number(b.d) }, (_, j) => ({ id: `b${k}.${j}`, bag: k }));
      for (const p of t.list) out.push({ piece, step: add, zone: trayRect(t, p), to: { ...s, beads: put(s, p, fresh), poured: { ...s.poured, [k]: p } } });
      return;
    }
    const mine = still(s, k);
    if (!mine) return;
    const left = { ...s.beads, [from]: without(s, from, mine) };
    for (const p of t.list) if (p !== from) out.push({ piece, step: add, zone: trayRect(t, p), to: { ...s, beads: put(s, p, mine, left), poured: { ...s.poured, [k]: p } } });
    const { [k]: _, ...rest } = s.poured;
    out.push({ piece, step: "move", zone: home, to: { ...s, beads: left, poured: rest } });
  });
  for (const p of t.list) {
    const here = s.beads[p] ?? [];
    for (let f = 0; f < tensOf(s, p); f++) {
      const ten = here.slice(f * 10, f * 10 + 10), left = { ...s.beads, [p]: without(s, p, ten) };
      const one: Bead = { id: `c${s.carries}`, ten, from: p };
      for (const q of t.list) if (q !== p) out.push({ piece: `f${p}.${f}`, step: carry, zone: trayRect(t, q), to: { ...s, beads: put(s, q, [one], left), carries: s.carries + 1 } });
    }
    // a carried bead can be taken up again: set down elsewhere, or back where it came from as its ten
    for (const x of here.slice(tensOf(s, p) * 10)) {
      if (!x.ten) continue;
      const left = { ...s.beads, [p]: without(s, p, [x]) };
      for (const q of t.list) if (q !== p) {
        const back = q === x.from;
        out.push({ piece: x.id, step: back ? "move" : carry, zone: trayRect(t, q), to: { ...s, beads: put(s, q, back ? x.ten : [x], left) } });
      }
    }
  }
  if (needsPoint(s)) {
    for (const g of t.list.slice(0, -1)) if (g !== s.point) out.push({ piece: "point", step: { skill: "sum.2" }, zone: gapRect(t, g), to: { ...s, point: g } });
    if (s.point !== undefined) out.push({ piece: "point", step: "move", zone: home, to: { ...s, point: undefined } });
  }
  return out;
}

// ---- the drawing ---------------------------------------------------------------------------------------------------
const WOOD = { face: "#f6e7c8", edge: "#b08650", floor: "#fbf2de" };
const CLOTH = { face: "#e3c38b", edge: "#8a6530" };

function bead(x: Bead, p: number): Svgx {
  const c = place(p);
  return (
    <g>
      <circle r={9} fill={c.line} />
      {x.ten
        ? <g><circle r={6} fill="none" stroke={C.paper} strokeWidth={2.2} /><circle r={9} fill="none" stroke={C.ink} strokeWidth={1.5} /></g>
        : <circle transform={translate(-3, -3.2)} r={2.6} fill={C.paper} opacity={0.55} />}
    </g>);
}

function tray(s: S, t: Trays, p: number, ui: Ui): Svgx {
  const here = s.beads[p] ?? [], c = place(p), sc = Math.min(1, (t.w - 4) / FRAME.w);
  const frames = Math.ceil(here.length / 10), pitch = Math.min(PITCH, (TRAY_H - 6) / Math.max(1, frames));
  const k = Math.min(sc, pitch / PITCH);
  const holes = (from: number, stroke: string) => Array.from({ length: 10 - from }, (_, n) => {
    const j = from + n;
    return <circle transform={translate((j % 5) * 20 + 10, j < 5 ? 30 : 10)} r={6.5} fill="none" stroke={stroke} strokeWidth={1.2} />;
  });
  const out: Svgx[] = [];
  for (let f = 0; f < frames; f++) {
    const ten = here.slice(f * 10, f * 10 + 10), full = ten.length === 10, id = `f${p}.${f}`;
    out.push(
      <g {...(full ? ui.piece(id) : { id })} transform={translate(t.x(p) + (t.w - FRAME.w * k) / 2, TRAY_Y + TRAY_H - 4 - (f + 1) * pitch + 1)}>
        <g transform={`scale(${k})`}>
          <rect transform={translate(1.5, 2.5)} width={FRAME.w} height={FRAME.h} rx={8} fill={C.ink} opacity={full ? 0.18 : 0} />
          <rect width={FRAME.w} height={FRAME.h} rx={8} fill={full ? c.fill : C.paper} stroke={full ? c.line : WOOD.edge} strokeWidth={full ? 2.5 : 1} strokeOpacity={full ? 1 : 0.6} />
          <g>{holes(ten.length, C.line)}</g>
          {ten.map((x, j) => (
            <g {...(!full && x.ten ? ui.piece(x.id) : { id: x.id, pointerEvents: "none" })} transform={translate((j % 5) * 20 + 10, j < 5 ? 30 : 10)}>{bead(x, p)}</g>))}
        </g>
      </g>);
  }
  return (
    <g id={`tray${p}`}>
      <g transform={translate(t.x(p), TRAY_Y)}>
        <rect width={t.w} height={TRAY_H} rx={12} fill={WOOD.face} stroke={WOOD.edge} strokeWidth={1.5} />
        <rect transform={translate(3, 3)} width={t.w - 6} height={TRAY_H - 6} rx={9} fill={WOOD.floor} />
      </g>
      {frames ? null : (
        <g id={`empty${p}`} transform={translate(t.x(p) + (t.w - FRAME.w * sc) / 2, TRAY_Y + TRAY_H - 4 - PITCH + 1)}>
          <g transform={`scale(${sc})`} opacity={0.7}>{holes(0, C.line)}</g>
        </g>)}
      {out}
    </g>);
}

/** A digit of the second number in its bag; once poured, the emptied bag, which still shows what it held. */
function bag(d: string, poured: boolean): Svgx {
  const sack = "M13 11 C5 17 0 27 0 40 C0 52 6 56 20 56 C34 56 40 52 40 40 C40 27 35 17 27 11 L31 2 Q25 5 20 1 Q15 5 9 2 Z";
  return (
    <g>
      <path d={sack} fill={poured ? C.paper : CLOTH.face} stroke={CLOTH.edge} strokeWidth={1.5} strokeDasharray={poured ? "4 4" : undefined} strokeOpacity={poured ? 0.7 : 1} />
      <rect transform={translate(11, 9)} width={18} height={4} rx={2} fill={CLOTH.edge} opacity={poured ? 0 : 1} />
      <g transform={translate(8, 20)} opacity={poured ? 0.45 : 1}>{digit(d, { w: 24, h: 31 })}</g>
    </g>);
}

const point = (r: number): Svgx => <circle r={r} fill={C.ink} />;
/** The point as a piece: a dot with room round it to take hold of, ringed while it is loose. The same elements both
 *  ways, so that it can glide from one to the other. */
function loose(down: boolean): Svgx {
  return (
    <g>
      <circle r={14} fill={C.paper} fillOpacity={down ? 0 : 1} stroke={C.muted} strokeWidth={1.5} strokeOpacity={down ? 0 : 1} />
      <circle r={down ? 6 : 5.5} fill={C.ink} />
    </g>);
}

function draw(s: S, ui: Ui): Svgx {
  const t = trays(s), sh = shelf(s), shown = read(s), ready = done(s);
  const middle = (p: number) => t.x(p) + t.w / 2;
  const sumBox = shown.length ? { x: middle(shown[0]) - 30, w: middle(shown[shown.length - 1]) - middle(shown[0]) + 60 } : { x: 0, w: 0 };
  const aSlot = slotA(t);
  return (
    <g>
      <rect id="plank" transform={translate(0, SHELF - 2)} width={sh.zone.w} height={3} rx={1.5} fill={WOOD.edge} />
      <g id="plus" transform={translate(11, 32)}>
        <path d="M-8 0H8M0 -8V8" stroke={C.ink} strokeWidth={3.5} strokeLinecap="round" />
      </g>
      {s.b === undefined ? <g id="slotB">{slot({ x: PLUS, y: 2, w: 140, h: 46 })}</g> : null}
      {bags(s).map((b, k) => {
        if (b.d === "0") return <g id={`bag${k}`} transform={translate(sh.at[k] + 8, 20)} opacity={0.45}>{digit("0", { w: 24, h: 31 })}</g>;
        return <g {...ui.piece(`bag${k}`)} transform={translate(sh.at[k], 0)}>{bag(b.d, k in s.poured)}</g>;
      })}
      {s.a === undefined
        ? <g id="slotA">{slot(aSlot)}</g>
        : places(s.a).map(({ d, i }) => <g id={`a${i}`} transform={translate(middle(i) - DIGIT.w / 2, FIRST_Y)}>{digit(d)}</g>)}
      {s.a?.includes(".") ? <g id="apoint" transform={translate(t.x(0) + t.w + GAP / 2, FIRST_Y + DIGIT.h - 6)}>{point(5)}</g> : null}
      {t.list.map((p) => tray(s, t, p, ui))}
      {t.list.map((p) => (shown.includes(p) ? null : (
        <g id={`blank${p}`} transform={translate(middle(p) - DIGIT.w / 2, SUM_Y)}>
          <rect width={DIGIT.w} height={DIGIT.h} rx={7} fill={C.slot} stroke={C.line} strokeWidth={1.5} />
        </g>)))}
      <g {...ui.piece("sum")}>
        <rect transform={translate(sumBox.x, SUM_Y - 2)} width={sumBox.w} height={DIGIT.h + 4} rx={11} fill={C.warmFill} stroke={C.warm} strokeWidth={1.5} opacity={ready ? 1 : 0} />
        {shown.map((p) => {
          const v = String(count(s, p)), w = v.length > 1 ? 24 + v.length * 12 : DIGIT.w;
          return <g id={`s${p}`} pointerEvents="none" transform={translate(middle(p) - w / 2, SUM_Y)}>{digit(v, { w, h: DIGIT.h })}</g>;
        })}
        {s.point !== undefined ? (
          <g {...ui.piece("point")} transform={translate(t.x(s.point) + t.w + GAP / 2, SUM_Y + DIGIT.h - 8)}>
            {loose(true)}
          </g>) : null}
      </g>
      {s.point !== undefined ? <g id="dotWas" transform={translate(sh.dot! + DOT / 2 - 1, 34)}><circle r={5.5} fill={C.ink} opacity={0.3} /></g> : null}
      {needsPoint(s) && s.point === undefined ? <g {...ui.piece("point")} transform={translate(sh.dot! + DOT / 2 - 1, 34)}>{loose(false)}</g> : null}
    </g>);
}

const slotA = (t: Trays): Rect => {
  const w = Math.min(t.width, 3 * t.w + 2 * GAP);
  return { x: t.width - w, y: FIRST_Y, w, h: DIGIT.h };
};

function inlets(s: S): Inlet<S>[] {
  const t = trays(s), out: Inlet<S>[] = [];
  if (s.a === undefined || (s.carriedA && untouched(s))) {
    out.push({
      type: "number", zone: slotA(t),
      put: (v) => { const n = given(v); return n === undefined ? s : { ...s, a: n, carriedA: true, beads: lay(s.beads, n) }; },
    });
  }
  if (s.b === undefined || (s.carriedB && untouched(s))) {
    out.push({
      type: "number", zone: shelf(s).zone,
      put: (v) => { const n = given(v); return n === undefined ? s : { ...s, b: n, carriedB: true }; },
    });
  }
  return out;
}

export const addition: Kind<S> = {
  kind: "addition",
  name: "Add",
  skills: {
    "group40.1": "Take a full ten-frame up and set it down in another tray, where it is one bead.",
    "sum.1": "Pour the bag of one digit of the second number into a tray.",
    "sum.2": "Set the point down in a gap between the figures of the sum.",
  },
  start(g) {
    const a = given(g.a), b = given(g.b);
    return { a, b, beads: a === undefined ? {} : lay({}, a), poured: {}, carries: 0 };
  },
  size: (s) => ({ w: Math.max(trays(s).width, shelf(s).zone.w), h: H }),
  draw,
  drops,
  outlets: (s): Outlet[] => (done(s) ? [{ piece: "sum", type: "number", value: total(s) }] : []),
  inlets,
  card: (s) => `${s.a ?? "?"} + ${s.b ?? "?"}`.slice(0, 22),
  samples: [
    { a: "7", b: "8" }, { a: "99999", b: "99999" }, { a: "748", b: "395" }, { a: "58", b: "67" }, { a: "40007", b: "0" },
    { a: "3.5", b: "12.75" }, { a: "99.99", b: "99.99" }, { a: "0.5", b: "0.5" }, { a: "12", b: "3.4" }, { a: "5" }, { b: "5" },
  ],
};
