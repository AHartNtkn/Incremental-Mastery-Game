// "Is it a multiple?": a little shunting yard. The number is a train, one digit to a car, and the divisor is a driving
// wheel fitted to one of three works: look, add or divide. A car is dragged by its body, a car with all behind it by
// the coupling in front of it. At "add" the cars are shunted onto the works' own track and the player sets their sum on
// a weighbeam; at "divide" they go into the short-division component, where the wheel is the divisor. What the player
// judged is left on the Yes or the No siding, and that siding is the result.
import { Children, cloneElement, isValidElement, type ReactElement, type ReactNode } from "react";
import { translate, type Svgx } from "dragology";
import { C, digit, slot } from "../look";
import { within, type Drop, type Inlet, type Kind, type Outlet, type Rect, type Step, type Ui } from "../table";
import { shortDivision } from "./short_division";

type Works = "signal" | "buffers" | "shed";
type Side = "yes" | "no";
type Div = ReturnType<typeof shortDivision.start>;
/** What stands on a siding: some cars, or a number made at a works. */
type Parked = { side: Side } & ({ what: "cars"; cars: number[] } | { what: "total" | "quot" | "rem"; v: string });
type S = {
  n?: string;
  d?: string;
  carriedN?: boolean;
  carriedD?: boolean;
  /** The works the wheel is on; none while it is in its rest. */
  wheel?: Works;
  /** The cars (by their position in the number) shunted to "add", and the sum the player has set for them. */
  load: number[];
  total?: number;
  /** The cars in "divide", and the division as far as it has come. */
  shed: number[];
  div?: Div;
  parked?: Parked;
};

const asNumber = (v: unknown) => (v !== undefined && /^\d{1,5}$/.test(String(v)) ? String(v) : undefined);
const asDivisor = (v: unknown) => (v !== undefined && /^[2-9]$/.test(String(v)) ? String(v) : undefined);

// ---- where things are ----------------------------------------------------------------------------------------------
const W = 776, H = 404;
const CAR = { w: 62, h: 66 }, PITCH = 88, TRACK_Y = 14;
const FLOOR: Rect = { x: 136, y: 97, w: 508, h: 307 };
const TRACK: Rect = { x: 88, y: 2, w: 552, h: 92 };
const HOME = { x: 44, y: 49 };
const R = 25;
const WORKS: Works[] = ["signal", "buffers", "shed"];
const station = (w: Works): Rect => ({ x: 6, y: 100 + WORKS.indexOf(w) * 102, w: 124, h: 96 });
const seat = (w: Works) => ({ x: station(w).x + 90, y: station(w).y + 48 });
const siding = (side: Side): Rect => ({ x: 650, y: side === "yes" ? 100 : 254, w: 120, h: 148 });
/** The left edge of car i on the top track, the train centred. */
const carX = (s: S, i: number) => Math.round(370 - ((s.n?.length ?? 1) * PITCH - 26) / 2 + i * PITCH);
const LOAD = { x: 40, y: 24, pitch: 70 };
const BEAM = { x: 25, y: 250, step: 10, max: 45 };

// ---- the values ----------------------------------------------------------------------------------------------------
const all = (s: S) => [...(s.n ?? "")].map((_, i) => i);
const parkedCars = (s: S) => (s.parked?.what === "cars" ? s.parked.cars : []);
const onTrack = (s: S) => all(s).filter((i) => !s.load.includes(i) && !s.shed.includes(i) && !parkedCars(s).includes(i));
const without = (a: number[], b: number[]) => a.filter((i) => !b.includes(i));
const union = (a: number[], b: number[]) => [...new Set([...a, ...b])].sort((x, y) => x - y);
const division = (s: S, shed: number[]) => shortDivision.start({ n: shed.map((i) => s.n![i]).join("") || undefined, d: s.d });
const inner = (s: S) => s.div ?? division(s, s.shed);
const untouched = (s: S) => !s.wheel && !s.load.length && !s.shed.length && !s.parked && s.total === undefined;

// ---- whose step ----------------------------------------------------------------------------------------------------
/** The step of judging: of a digit or digits, of the sum, or of what the division left. */
function judged(s: S, what: Parked["what"]): Step {
  if (what === "quot" || what === "rem") return { skill: "group7.1" };
  const d = s.d;
  return { skill: d === "2" ? "test.1" : d === "5" ? "test.2" : d === "3" ? "test.3" : d === "9" ? "test.4" : d === "6" ? (what === "total" ? "test.3" : "test.1") : "group7.1" };
}
/** The step of taking cars in to be divided. */
function taken(s: S): Step {
  const d = s.d;
  if (d === "6") return "move";
  return { skill: d === "4" ? (s.n!.length >= 3 ? "test.6" : "test.7") : d === "2" ? "test.1" : d === "5" ? "test.2" : d === "3" ? "test.3" : d === "9" ? "test.4" : "test.7" };
}

// ---- the division held inside ----------------------------------------------------------------------------------------
function held(s: S) {
  const i = inner(s), z = shortDivision.size(i);
  const at = { x: FLOOR.x + Math.round((FLOOR.w - z.w) / 2), y: FLOOR.y + 6 };
  const put = (div: Div): S => ({ ...s, div, ...(s.parked?.what === "quot" || s.parked?.what === "rem" ? { parked: undefined } : {}) });
  const w = within(shortDivision, i, "shed", at, put);
  // what has been shunted to a siding is no longer here
  const gone = new Set<string>();
  if (s.parked?.what === "quot") gone.add("shed.quot");
  if (s.parked?.what === "rem") { gone.add("shed.rem"); const o = w.outlets.find((x) => x.piece !== "shed.quot"); if (o) gone.add(o.piece); }
  return { ...w, gone };
}

// ---- drops ---------------------------------------------------------------------------------------------------------
function drops(s: S): Drop<S>[] {
  const out: Drop<S>[] = [];
  if (s.d !== undefined) {
    // the wheel; what was in a works goes back to the track when the wheel leaves it
    const left: S = { ...s, load: [], total: undefined, shed: [], div: undefined };
    for (const w of WORKS) if (w !== s.wheel) out.push({ piece: "wheel", step: { skill: "multiple.1" }, zone: station(w), to: { ...left, wheel: w } });
    if (s.wheel) out.push({ piece: "wheel", step: "move", zone: { x: HOME.x - 36, y: HOME.y - 36, w: 72, h: 72 }, to: { ...left, wheel: undefined } });
  }
  const park = (piece: string, side: Side, p: Parked, step: Step) => {
    const cars = p.what === "cars" ? p.cars : [];
    out.push({ piece, step, zone: siding(side), to: { ...s, parked: p, load: without(s.load, cars) } });
  };
  const both = (f: (side: Side) => void) => { f("yes"); f("no"); };
  if (s.wheel) {
    const track = onTrack(s);
    const pieces: [string, number[]][] = [
      ...[...track, ...s.load].map((i): [string, number[]] => [`car${i}`, [i]]),
      ...track.map((i): [string, number[]] => [`tail${i}`, track.filter((j) => j >= i)]),
    ];
    for (const [piece, cars] of pieces) {
      both((side) => park(piece, side, { side, what: "cars", cars }, judged(s, "cars")));
      if (s.load.includes(cars[0])) {
        out.push({ piece, step: "move", zone: TRACK, to: { ...s, load: without(s.load, cars) } });
        continue;
      }
      if (s.wheel === "buffers") out.push({ piece, step: { skill: "run.1", part: true }, zone: FLOOR, to: { ...s, load: union(s.load, cars) } });
      if (s.wheel === "shed") {
        const shed = union(s.shed, cars);
        const parked = s.parked?.what === "quot" || s.parked?.what === "rem" ? undefined : s.parked;
        out.push({ piece, step: taken(s), zone: FLOOR, to: { ...s, shed, div: division(s, shed), parked } });
      }
    }
  }
  if (s.wheel === "buffers") {
    for (let v = 0; v <= BEAM.max; v++) {
      if (v !== s.total) out.push({ piece: "weight", step: { skill: "run.1" }, to: { ...s, total: v, parked: s.parked?.what === "total" ? undefined : s.parked } });
    }
    if (s.total !== undefined && s.parked?.what !== "total") both((side) => park("total", side, { side, what: "total", v: String(s.total) }, judged(s, "total")));
  }
  if (s.wheel === "shed") {
    const h = held(s);
    out.push(...h.drops.filter((d) => !h.gone.has(d.piece)));
    h.outlets.forEach((o) => {
      const what = o.piece === "shed.quot" ? "quot" : "rem";
      if (!h.gone.has(o.piece)) both((side) => park(o.piece, side, { side, what, v: String(o.value) }, judged(s, what)));
    });
    if (s.shed.length) out.push({ piece: "tow", step: "move", zone: TRACK, to: { ...s, shed: [], div: undefined, parked: s.parked?.what === "cars" ? s.parked : undefined } });
  }
  const p = s.parked;
  if (p) {
    const other: Side = p.side === "yes" ? "no" : "yes";
    out.push({ piece: "parked", step: judged(s, p.what), zone: siding(other), to: { ...s, parked: { ...p, side: other } } });
    out.push({ piece: "parked", step: "move", zone: p.what === "cars" ? TRACK : FLOOR, to: { ...s, parked: undefined } });
  }
  return out;
}

// ---- the drawing ---------------------------------------------------------------------------------------------------
const IRON = "#334155", WAGON = { fill: "#c2685a", edge: "#7f2f25" }, BRASS = { fill: "#f4c95d", edge: "#8a6212" }, SLEEPER = "#d6c4a3";

const word = (text: string, x: number, y: number, size = 17, fill = C.ink): Svgx =>
  <text transform={translate(x, y + size * 0.36)} textAnchor="middle" fontSize={size} fontWeight={800} fill={fill}>{text}</text>;

/** A length of rail on its sleepers, from x to x + w. */
function rail(x: number, y: number, w: number): Svgx {
  const n = Math.floor((w - 8) / 16);
  return (
    <g transform={translate(x, y)}>
      <path d={Array.from({ length: n + 1 }, (_, i) => `M${4 + i * 16} -1V8`).join("")} stroke={SLEEPER} strokeWidth={5} />
      <path d={`M0 1H${w}`} stroke="#78716c" strokeWidth={3} strokeLinecap="round" />
    </g>);
}

/** A goods car with its digit, 62 by 66, standing on a rail at its foot. */
function wagon(d: string): Svgx {
  return (
    <g>
      <rect transform={translate(1, 3)} width={CAR.w} height={54} rx={9} fill={C.ink} fillOpacity={0.18} />
      <rect width={CAR.w} height={54} rx={9} fill={WAGON.fill} stroke={WAGON.edge} strokeWidth={1.8} />
      <path d="M6 6V48M56 6V48" stroke={WAGON.edge} strokeWidth={2} strokeLinecap="round" />
      <g transform={translate(12, 5)}>{digit(d, { w: 38, h: 44 })}</g>
      {[15, 47].map((x) => (
        <g transform={translate(x, 57)}>
          <circle r={8} fill={IRON} stroke="#0f172a" strokeWidth={1.2} />
          <circle r={2.5} fill="#cbd5e1" />
        </g>))}
    </g>);
}

/** The coupling in front of a car: pull it, and the car comes with all behind it. */
function coupling(on: boolean): Svgx {
  return (
    <g transform={translate(-13, 36)}>
      <path d="M-13 0H13" stroke={IRON} strokeWidth={5} />
      {on ? (
        <g>
          <circle transform={translate(1, 2.5)} r={12} fill={C.ink} fillOpacity={0.2} />
          <circle r={12} fill={BRASS.fill} stroke={BRASS.edge} strokeWidth={1.8} />
          <path d="M-5 -4H5M-5 0H5M-5 4H5" stroke={BRASS.edge} strokeWidth={1.7} strokeLinecap="round" />
        </g>) : <g><circle r={6} fill={IRON} /></g>}
    </g>);
}

/** The train on the top track: each car holds, after it, all the train behind it. */
function train(s: S, ui: Ui, cars: number[], from: number): Svgx | null {
  if (!cars.length) return null;
  const [i, ...rest] = cars, x = carX(s, i);
  return (
    <g {...ui.piece(`tail${i}`)} transform={translate(x - from, 0)}>
      {coupling(ui.can(`tail${i}`))}
      <g {...ui.piece(`car${i}`)}>{wagon(s.n![i])}</g>
      {train(s, ui, rest, x)}
    </g>);
}

/** The divisor on its driving wheel, centred on (0, 0). */
function wheel(d: string): Svgx {
  return (
    <g>
      <circle transform={translate(1.5, 3)} r={R} fill={C.ink} fillOpacity={0.22} />
      <circle r={R} fill={IRON} stroke="#0f172a" strokeWidth={1.5} />
      <circle r={R - 4} fill="none" stroke="#94a3b8" strokeWidth={1.5} />
      <path d={Array.from({ length: 8 }, (_, k) => {
        const a = (k * Math.PI) / 4;
        return `M${(14 * Math.cos(a)).toFixed(1)} ${(14 * Math.sin(a)).toFixed(1)}L${(21 * Math.cos(a)).toFixed(1)} ${(21 * Math.sin(a)).toFixed(1)}`;
      }).join("")} stroke="#cbd5e1" strokeWidth={3} />
      <circle r={16} fill="#fffbeb" stroke={BRASS.edge} strokeWidth={2} />
      {word(d, 0, 0, 25)}
    </g>);
}

const ICONS: Record<Works, Svgx> = {
  signal: (
    <g fill="none" stroke={IRON} strokeWidth={2.6} strokeLinecap="round">
      <path d="M-17 0Q0 -15 17 0Q0 15 -17 0Z" />
      <circle r={5} fill={IRON} />
    </g>),
  buffers: <path d="M-12 0H12M0 -12V12" stroke={IRON} strokeWidth={4.5} strokeLinecap="round" />,
  shed: (
    <g fill={IRON} stroke={IRON} strokeWidth={4} strokeLinecap="round">
      <path d="M-13 0H13" />
      <circle transform={translate(0, -9)} r={1.5} />
      <circle transform={translate(0, 9)} r={1.5} />
    </g>),
};
const NAMES: Record<Works, string> = { signal: "Look", buffers: "Add", shed: "Divide" };

function works(s: S, w: Works): Svgx {
  const r = station(w), on = s.wheel === w, c = seat(w);
  return (
    <g id={`works-${w}`} transform={translate(r.x, r.y)}>
      <rect width={r.w} height={r.h} rx={12} fill={on ? "#dbeafe" : "#f1f5f9"} stroke={on ? C.accent : "#94a3b8"} strokeWidth={on ? 3 : 1.5} />
      <g transform={translate(32, 36)}>{ICONS[w]}</g>
      {word(NAMES[w], 32, 70, 15)}
      <circle transform={translate(c.x - r.x, c.y - r.y)} r={R + 1} fill={on && w === "shed" ? "#bfdbfe" : C.paper} stroke={C.muted} strokeWidth={1.5} strokeDasharray="5 5" />
      {/* the line from the wheel's seat to the floor it has opened */}
      {on ? <path id={`open-${w}`} d={`M${r.w} 48H${FLOOR.x - r.x}`} stroke={C.accent} strokeWidth={6} /> : null}
    </g>);
}

function parkedPiece(s: S, ui: Ui): Svgx | null {
  const p = s.parked;
  if (!p) return null;
  const r = siding(p.side);
  const at = (w: number) => translate(r.x + r.w / 2 - w / 2, r.y + 62);
  // one car stands there as it is
  if (p.what === "cars" && p.cars.length === 1) {
    const i = p.cars[0];
    return <g {...ui.piece("parked")} transform={at(CAR.w)}><g id={`car${i}`}>{wagon(s.n![i])}</g></g>;
  }
  const n = p.what === "cars" ? p.cars.length : 0;
  const w = p.what === "cars" ? n * 22 + 8 : Math.max(62, p.v.length * 19 + 20);
  const look = p.what === "cars" ? WAGON : BRASS;
  return (
    <g {...ui.piece("parked")} transform={at(w)}>
      <g id={p.what === "cars" ? "parked-cars" : "parked-number"}>
        <rect transform={translate(1, 3)} width={w} height={54} rx={9} fill={C.ink} fillOpacity={0.18} />
        <rect width={w} height={54} rx={9} fill={look.fill} stroke={look.edge} strokeWidth={1.8} />
        {p.what === "cars"
          ? p.cars.map((i, k) => <g id={`judged${i}`} transform={translate(4.5 + k * 22, 8)}>{digit(s.n![i], { w: 21, h: 38 })}</g>)
          : word(p.v, w / 2, 27, 32)}
        {[14, w - 14].map((x) => <circle transform={translate(x, 57)} r={8} fill={IRON} />)}
      </g>
    </g>);
}

function sidingDraw(side: Side): Svgx {
  const r = siding(side);
  return (
    <g id={`siding-${side}`} transform={translate(r.x, r.y)}>
      <rect width={r.w} height={r.h} rx={12} fill="#f5f0e4" stroke="#a8a29e" strokeWidth={1.5} />
      {rail(6, 123, r.w - 20)}
      <path transform={translate(r.w - 14, 123)} d="M0 4V-12M-4 -12H6" stroke={IRON} strokeWidth={4} strokeLinecap="round" />
      <rect transform={translate(30, 10)} width={60} height={32} rx={8} fill={IRON} />
      {word(side === "yes" ? "Yes" : "No", 60, 26, 20, "#fffbeb")}
    </g>);
}

/** The floor of "add": the cars shunted together, their sum on its plate, and the weighbeam that sets it. */
function adding(s: S, ui: Ui): Svgx {
  const v = s.total, hidden = s.parked?.what === "total";
  return (
    <g id="adding" transform={translate(FLOOR.x, FLOOR.y)}>
      {rail(14, LOAD.y + 66, FLOOR.w - 28)}
      <g transform={translate(28, LOAD.y)}>
        <path d="M-14 65L0 34M0 65V14M-16 65H8" stroke={IRON} strokeWidth={5} strokeLinecap="round" />
        <rect transform={translate(-2, 14)} width={12} height={34} rx={4} fill={BRASS.fill} stroke={BRASS.edge} strokeWidth={1.8} />
      </g>
      {s.load.map((i, k) => <g {...ui.piece(`car${i}`)} transform={translate(LOAD.x + k * LOAD.pitch, LOAD.y)}>{wagon(s.n![i])}</g>)}
      <g transform={translate(FLOOR.w / 2 - 110, 134)}>{ICONS.buffers}</g>
      <rect transform={translate(FLOOR.w / 2 - 66, 108)} width={132} height={60} rx={12} fill={C.slot} stroke="#94a3b8" strokeWidth={1.5} strokeDasharray="6 5" />
      {v === undefined || hidden ? null : (
        <g {...ui.piece("total")} transform={translate(FLOOR.w / 2 - 60, 112)}>
          <rect transform={translate(1, 3)} width={120} height={52} rx={10} fill={C.ink} fillOpacity={0.2} />
          <rect width={120} height={52} rx={10} fill={BRASS.fill} stroke={BRASS.edge} strokeWidth={2} />
          {word(String(v), 60, 26, 36)}
          <path d="M9 18V34M15 18V34M105 18V34M111 18V34" stroke={BRASS.edge} strokeWidth={2} strokeLinecap="round" />
        </g>)}
      <g id="beam" transform={translate(BEAM.x, BEAM.y)}>
        <rect transform={translate(-14, -5)} width={BEAM.max * BEAM.step + 28} height={10} rx={5} fill="#cbd5e1" stroke={IRON} strokeWidth={1.5} />
        <path d={Array.from({ length: BEAM.max + 1 }, (_, i) => `M${i * BEAM.step} 9V${i % 5 ? 16 : 22}`).join("")} stroke={IRON} strokeWidth={1.5} />
        {Array.from({ length: 10 }, (_, k) => word(String(k * 5), k * 5 * BEAM.step, 34, 15))}
      </g>
      <g {...ui.piece("weight")} transform={translate(BEAM.x + (v ?? 0) * BEAM.step, BEAM.y)}>
        <path transform={translate(1, 3)} d="M-7 9L-14 -26Q-15 -31 -10 -31H10Q15 -31 14 -26L7 9L0 15Z" fill={C.ink} fillOpacity={0.2} />
        <path d="M-7 9L-14 -26Q-15 -31 -10 -31H10Q15 -31 14 -26L7 9L0 15Z" fill={BRASS.fill} stroke={BRASS.edge} strokeWidth={1.8} strokeLinejoin="round" />
        <path d="M-6 -21H6M-5 -15H5M-4 -9H4" stroke={BRASS.edge} strokeWidth={2} strokeLinecap="round" />
      </g>
    </g>);
}

/** The floor of "look": a signal beside a line. There is nothing to work here; the digits are read off the train. */
function looking(): Svgx {
  return (
    <g id="looking" transform={translate(FLOOR.x, FLOOR.y)} opacity={0.5}>
      {rail(14, 254, FLOOR.w - 28)}
      <path transform={translate(FLOOR.w - 62, 0)} d="M0 254V150M-14 254H14" stroke={IRON} strokeWidth={6} strokeLinecap="round" />
      <g transform={translate(FLOOR.w - 62, 128)}>
        <rect transform={translate(-28, -22)} width={56} height={44} rx={14} fill={IRON} />
        <path d="M-17 0Q0 -16 17 0Q0 16 -17 0Z" fill="#fffbeb" />
        <circle r={5} fill={IRON} />
      </g>
    </g>);
}

/** The engine that pulls what is in "divide" back out. */
function tow(ui: Ui): Svgx {
  return (
    <g {...ui.piece("tow")} transform={translate(FLOOR.x + 6, FLOOR.y + 256)}>
      <rect width={56} height={50} rx={10} fill="transparent" />
      <path transform={translate(1, 3)} d="M4 8H24V20H46Q52 20 52 26V38H4Z" fill={C.ink} fillOpacity={0.2} />
      <path d="M4 8H24V20H46Q52 20 52 26V38H4Z" fill="#4d7c6a" stroke="#1f4436" strokeWidth={1.8} strokeLinejoin="round" />
      <rect transform={translate(9, 12)} width={10} height={10} rx={2} fill="#fffbeb" />
      <path d="M40 20V11H47V20" fill="#1f4436" />
      {[13, 30, 45].map((x) => <circle transform={translate(x, 40)} r={6.5} fill={IRON} />)}
      <path d="M36 29H21M27 24L21 29L27 34" fill="none" stroke="#fffbeb" strokeWidth={2.5} strokeLinecap="round" strokeLinejoin="round" />
    </g>);
}

/** The same drawing without the pieces named, and with others drawn in place of theirs. */
function change(node: ReactNode, gone: Set<string>, other: Record<string, Svgx>): ReactNode {
  if (Array.isArray(node)) return node.map((n) => change(n, gone, other));
  if (!isValidElement(node)) return node;
  const p = node.props as { id?: string; transform?: string; children?: ReactNode };
  if (p.id && gone.has(p.id)) return null;
  if (p.id && other[p.id]) return <g id={p.id} transform={p.transform}>{other[p.id]}</g>;
  if (p.children === undefined) return node;
  const kids = !Array.isArray(p.children) && Children.count(p.children) === 1
    ? change(p.children, gone, other) : Children.map(p.children, (c) => change(c, gone, other));
  return cloneElement(node as ReactElement, undefined, kids);
}

function dividing(s: S, ui: Ui): Svgx {
  const h = held(s);
  // here the wheel is the divisor, so the number is on the screen once
  const onWheel = <g {...ui.piece("wheel")} transform={translate(14, 19)}>{wheel(s.d!)}</g>;
  return (
    <g id="dividing">
      {change(h.draw(ui), h.gone, { "shed.divisor": onWheel })}
      {s.shed.length ? tow(ui) : null}
    </g>);
}

/** The floor with no works open: a line from each of the three, meeting at the points. */
function points(): Svgx {
  const x = FLOOR.x, mid = seat("buffers").y, to = x + 190;
  const way = (y: number) => `M${x} ${y}C${x + 100} ${y} ${x + 90} ${mid} ${to} ${mid}`;
  const d = `${WORKS.map((w) => way(seat(w).y)).join("")}H${x + FLOOR.w - 24}`;
  return (
    <g fill="none" opacity={0.6}>
      <path d={d} stroke={SLEEPER} strokeWidth={11} strokeDasharray="5 11" />
      <path d={d} stroke="#78716c" strokeWidth={3} strokeLinecap="round" />
      <path transform={translate(x + FLOOR.w - 22, mid)} d="M0 -10V10" stroke={IRON} strokeWidth={5} strokeLinecap="round" />
    </g>);
}

function draw(s: S, ui: Ui): Svgx {
  const at = s.wheel && s.wheel !== "shed" ? seat(s.wheel) : HOME;
  const mid = carX(s, 0) + ((s.n?.length ?? 1) * PITCH - 26) / 2;
  return (
    <g>
      <rect id="yard" width={W} height={H} rx={14} fill="#fbf8f1" />
      <g id="line">{rail(92, TRACK_Y + 66, 546)}</g>
      <rect id="floor" transform={translate(FLOOR.x, FLOOR.y)} width={FLOOR.w} height={FLOOR.h - 1} rx={14}
        fill={C.paper} stroke={s.wheel ? C.accent : "#a8a29e"} strokeWidth={s.wheel ? 2 : 1.5} />
      {s.wheel ? null : <g id="idle">{points()}</g>}
      {WORKS.map((w) => works(s, w))}
      {s.d === undefined ? null : <circle id="rest" transform={translate(HOME.x, HOME.y)} r={R + 4} fill={C.slot} stroke={C.muted} strokeWidth={1.5} strokeDasharray="5 5" />}
      {sidingDraw("yes")}
      {sidingDraw("no")}
      {s.n === undefined
        ? <g id="slotN">{slot({ x: mid - 130, y: TRACK_Y, w: 260, h: 62 })}{word("?", mid, TRACK_Y + 31, 30, C.muted)}</g>
        : <g id="train" transform={translate(0, TRACK_Y)}>{train(s, ui, onTrack(s), 0)}</g>}
      {s.wheel === "signal" ? looking() : s.wheel === "buffers" ? adding(s, ui) : s.wheel === "shed" ? dividing(s, ui) : null}
      {parkedPiece(s, ui)}
      {s.wheel === "shed" ? null : s.d === undefined
        ? <g id="slotD" transform={translate(HOME.x, HOME.y)}><circle r={R} fill={C.slot} stroke={C.muted} strokeWidth={1.5} strokeDasharray="6 5" />{word("?", 0, 0, 26, C.muted)}</g>
        : <g {...ui.piece("wheel")} transform={translate(at.x, at.y)}>{wheel(s.d)}</g>}
    </g>);
}

function inlets(s: S): Inlet<S>[] {
  const out: Inlet<S>[] = [];
  if (s.n === undefined || (s.carriedN && untouched(s))) {
    out.push({ type: "number", zone: TRACK, put: (v) => { const n = asNumber(v); return n === undefined ? s : { ...s, n, carriedN: true }; } });
  }
  if (s.d === undefined || (s.carriedD && untouched(s))) {
    out.push({ type: "number", zone: { x: HOME.x - 36, y: HOME.y - 36, w: 72, h: 72 }, put: (v) => { const d = asDivisor(v); return d === undefined ? s : { ...s, d, carriedD: true }; } });
  }
  return out;
}

export const multipleTest: Kind<S> = {
  kind: "multiple-test",
  name: "Is it a multiple?",
  skills: {
    "multiple.1": "Fit the divisor's wheel to a works: look, add or divide.",
    "test.1": "Judge a multiple of 2: take the digit that tells to Yes or No.",
    "test.2": "Judge a multiple of 5: take the digit that tells to Yes or No.",
    "run.1": "Shunt cars onto the adding track and set their sum on the weighbeam.",
    "test.3": "Judge a multiple of 3: take the digit sum to Yes or No.",
    "test.4": "Judge a multiple of 9: take the digit sum to Yes or No.",
    "group7.1": "Take what the division left, or a number known from the times tables, to Yes or No.",
    "test.6": "For 4, take the cars that count into the division.",
    "test.7": "For 7, 8 and short numbers by 4, take the number into the division.",
  },
  start(g) {
    return { n: asNumber(g.n), d: asDivisor(g.d), load: [], shed: [] };
  },
  size: () => ({ w: W, h: H }),
  draw,
  drops,
  outlets: (s): Outlet[] => (s.parked ? [{ piece: "parked", type: "yesno", value: s.parked.side }] : []),
  inlets,
  card: (s) => `${s.n ?? "?"} by ${s.d ?? "?"}`,
  samples: [
    { n: "51", d: "3" }, { n: "99999", d: "9" }, { n: "99999", d: "8" }, { n: "13716", d: "4" }, { n: "4718", d: "2" },
    { n: "4716", d: "6" }, { n: "7", d: "5" }, { n: "56", d: "7" }, { n: "1008", d: "4" }, { d: "3" }, { n: "63" }, {},
  ],
};
