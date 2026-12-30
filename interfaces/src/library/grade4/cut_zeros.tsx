// "Divide by 10, 100 or 1000": the number's digits are threaded on a cord. The player pulls a digit (or the knot after
// the last one) into one of two chutes: the cord snaps before it, it goes there with all that is strung after it, and
// the rest goes to the other chute. A chute drops zeros from the front, and shows 0 when nothing else is in it.
import { translate, type Svgx } from "dragology";
import { C, digit, number, numberWidth, slot } from "../look";
import type { Drop, Inlet, Kind, Outlet, Rect, Ui } from "../table";

/** "q" is the chute of the quotient, "r" the chute of what is left over. */
type Side = "q" | "r";
type S = {
  /** The number divided, and the divisor. */
  n?: string;
  d?: string;
  /** The value was carried in, not given: until the cord is snapped, another may be carried in its stead. */
  carriedN?: boolean;
  carriedD?: boolean;
  /** Where the cord was snapped: the digits from `at` on (none, when `at` is the number's length) went to `to`. */
  cut?: { at: number; to: Side };
};

const asNumber = (v: unknown) => (v !== undefined && /^\d{1,5}$/.test(String(v)) ? String(v) : undefined);
const asDivisor = (v: unknown) => (v !== undefined && /^10{1,3}$/.test(String(v)) ? String(v) : undefined);

// ---- where things are ----------------------------------------------------------------------------------------------
const W = 720, H = 344, MID = 172;
const BEAD = { w: 44, h: 56 }, GAP = 8, PITCH = BEAD.w + GAP;
/** The left edge of the first bead, and the top of every bead. */
const X0 = 58, TOP = MID - BEAD.h / 2;
const CHUTE = { w: 280, h: 140 };
const chute = (side: Side): Rect => ({ x: W - CHUTE.w, y: side === "q" ? 16 : H - 16 - CHUTE.h, ...CHUTE });
const CORD_ZONE: Rect = { x: 24, y: TOP - 16, w: 364, h: BEAD.h + 32 };
const NUMBER_SLOT: Rect = { x: X0 - 4, y: TOP - 4, w: 5 * PITCH, h: BEAD.h + 8 };
const PLATE = { x: 58, y: 44, h: 60 };
/** The divisor's digits, or the place that waits for them. */
const DIVISOR = { x: PLATE.x + 48, y: PLATE.y + 8 };
const DIVISOR_SLOT: Rect = { x: DIVISOR.x, y: DIVISOR.y, w: 4 * 34, h: 44 };

// ---- the values ----------------------------------------------------------------------------------------------------
type Bead = { id: string; d: string };
/** What shows in a chute: the digits sent there without the zeros in front, and 0 when that leaves nothing. */
function inChute(s: S, side: Side): Bead[] {
  const { at, to } = s.cut!, all = [...s.n!].map((d, i) => ({ id: `b${i}`, d }));
  const got = side === to ? all.slice(at) : all.slice(0, at);
  while (got.length > 1 && got[0].d === "0") got.shift();
  return got.length ? got : [{ id: `none-${side}`, d: "0" }];
}
const value = (s: S, side: Side) => inChute(s, side).map((b) => b.d).join("");
const STRIP = { quot: "q", rem: "r" } as const;

// ---- drops ---------------------------------------------------------------------------------------------------------
function drops(s: S): Drop<S>[] {
  if (s.n === undefined || s.d === undefined) return [];
  if (s.cut) {
    const { cut: _, ...whole } = s;
    return Object.keys(STRIP).map((piece) => ({ piece, to: whole, step: "move", zone: CORD_ZONE }));
  }
  const pieces = [...[...s.n].map((_, i) => `b${i}`), "end"];
  return pieces.flatMap((piece, at) => (["q", "r"] as const).map((to): Drop<S> => (
    { piece, to: { ...s, cut: { at, to } }, step: { skill: "cut.1" }, zone: chute(to) })));
}

// ---- the drawing ---------------------------------------------------------------------------------------------------
const WOOD = { face: "#e8c48a", edge: "#8a5a24", deep: "#c99a5b", floor: "#f8ead0" };
const CORD = { dark: "#9f2d20", light: "#e8705a" };
const KNOT = 34;

const text = (t: string, x: number, y: number, size: number, fill = C.ink): Svgx =>
  <text transform={translate(x, y + size * 0.35)} textAnchor="middle" fontSize={size} fontWeight={800} fill={fill}>{t}</text>;

/** A length of twisted cord from x1 to x2 at height y. */
const cord = (x1: number, x2: number, y: number): Svgx => (
  <g>
    <path d={`M${x1} ${y}H${x2}`} stroke={CORD.dark} strokeWidth={7} />
    <path d={`M${x1} ${y}H${x2}`} stroke={CORD.light} strokeWidth={3} strokeDasharray="3 5" />
  </g>);

/** A digit threaded on the cord. */
const bead = (d: string): Svgx => (
  <g>
    <rect transform={translate(1.5, 4)} width={BEAD.w} height={BEAD.h} rx={9} fill={C.ink} fillOpacity={0.2} />
    {digit(d, BEAD)}
  </g>);

/** The knot and tassel that close the cord, its centre on the cord at (x, 0). */
const knot = (x: number): Svgx => (
  <g transform={translate(x, 0)}>
    <path d="M6 3Q22 4 27 20M6 1Q26 0 34 11M4 5Q13 12 14 27" fill="none" stroke={CORD.dark} strokeWidth={4} strokeLinecap="round" />
    <circle transform={translate(1.5, 3.5)} r={KNOT / 2} fill={C.ink} fillOpacity={0.2} />
    <circle r={KNOT / 2} fill={CORD.light} stroke={CORD.dark} strokeWidth={3} />
    <path d="M-12 -5Q2 -1 5 14M-5 -14Q10 -8 14 6" fill="none" stroke={CORD.dark} strokeWidth={2.5} strokeLinecap="round" />
  </g>);

/** The cord from digit i on. Each digit holds everything strung after it, so that what is picked up is what leaves. */
function tail(n: string, i: number, ui: Ui): Svgx {
  const at = i ? translate(PITCH, 0) : translate(X0, MID);
  if (i === n.length) {
    return (
      <g {...ui.piece("end")} transform={at}>
        {cord(-GAP, 6, 0)}
        {knot(KNOT / 2 + 2)}
      </g>);
  }
  return (
    <g {...ui.piece(`b${i}`)} transform={at}>
      {cord(-GAP, 0, 0)}
      <g transform={translate(0, -BEAD.h / 2)}>{bead(n[i])}</g>
      {tail(n, i + 1, ui)}
    </g>);
}

function chuteBox(s: S, side: Side): Svgx {
  const r = chute(side);
  const label = side === "r" ? "left over" : s.d === undefined ? "?" : `${s.d}s`;
  return (
    <g id={`chute-${side}`} transform={translate(r.x, r.y)}>
      <rect transform={translate(2, 4)} width={r.w - 2} height={r.h - 2} rx={16} fill={C.ink} fillOpacity={0.14} />
      <rect width={r.w} height={r.h} rx={16} fill={WOOD.face} stroke={WOOD.edge} strokeWidth={2} />
      <rect transform={translate(10, 38)} width={r.w - 20} height={r.h - 48} rx={10} fill={WOOD.floor} />
      <path transform={translate(10, 38)} d={`M10 0H${r.w - 30}`} stroke={WOOD.deep} strokeWidth={5} strokeLinecap="round" />
      {text(label, r.w / 2, 20, 22)}
    </g>);
}

/** What a chute holds, as one strip that can be taken up: back to the cord, or on to another component. */
function strip(s: S, piece: "quot" | "rem", ui: Ui): Svgx {
  const side = STRIP[piece], r = chute(side), got = inChute(s, side);
  const w = numberWidth(value(s, side), BEAD), x = r.x + (r.w - w) / 2, y = r.y + 38 + (r.h - 48 - BEAD.h) / 2 + 2;
  return (
    <g {...ui.piece(piece)} transform={translate(x, y)}>
      {ui.can(piece) ? (
        <g>
          <rect transform={translate(-4, 0)} width={w + 12} height={BEAD.h + 10} rx={11} fill={C.ink} fillOpacity={0.2} />
          <rect transform={translate(-6, -6)} width={w + 12} height={BEAD.h + 12} rx={11} fill={C.warmFill} stroke={C.warm} strokeWidth={2} />
        </g>) : null}
      {/* built like a digit on the cord, so that each digit flies from its place there to its place here; a press on
          one goes through to the frame under it, which is the strip that is picked up */}
      {got.map((b, i) => (
        <g id={b.id} transform={translate(i * BEAD.w, BEAD.h / 2)} pointerEvents="none">
          {cord(0, 0, 0)}
          <g transform={translate(0, -BEAD.h / 2)}>{bead(b.d)}</g>
        </g>))}
    </g>);
}

function draw(s: S, ui: Ui): Svgx {
  const plateW = 48 + (s.d?.length ?? 4) * 34 + 10;
  return (
    <g>
      <g id="plate">
        <rect transform={translate(PLATE.x + 2, PLATE.y + 4)} width={plateW} height={PLATE.h} rx={12} fill={C.ink} fillOpacity={0.14} />
        <rect transform={translate(PLATE.x, PLATE.y)} width={plateW} height={PLATE.h} rx={12} fill={WOOD.face} stroke={WOOD.edge} strokeWidth={2} />
        {text("÷", PLATE.x + 25, PLATE.y + PLATE.h / 2 - 1, 36)}
        {s.d === undefined
          ? <g>{slot(DIVISOR_SLOT)}{text("?", DIVISOR_SLOT.x + DIVISOR_SLOT.w / 2, DIVISOR_SLOT.y + 22, 22, C.muted)}</g>
          : <g transform={translate(DIVISOR.x, DIVISOR.y)}>{number(s.d)}</g>}
      </g>
      {chuteBox(s, "q")}
      {chuteBox(s, "r")}
      <g id="peg" transform={translate(24, MID)}>
        <rect transform={translate(-10, -34)} width={20} height={68} rx={7} fill={WOOD.deep} stroke={WOOD.edge} strokeWidth={2} />
        <circle r={8} fill="#d9a521" stroke={WOOD.edge} strokeWidth={2} />
      </g>
      {s.n === undefined ? (
        <g id="slotN">
          <g transform={translate(0, MID)}>{cord(24, NUMBER_SLOT.x, 0)}</g>
          {slot(NUMBER_SLOT)}
          {text("?", NUMBER_SLOT.x + NUMBER_SLOT.w / 2, MID, 28, C.muted)}
        </g>
      ) : s.cut ? (
        // the snapped cord, and faint marks where the digits hung
        <g id="bare" transform={translate(0, MID)}>
          {cord(24, X0 - 18, 0)}
          <path transform={translate(X0 - 18, 0)} d="M0 -2L10 -9M0 0L12 1M0 2L9 10" fill="none" stroke={CORD.dark} strokeWidth={2} strokeLinecap="round" />
          {[...s.n].map((d, i) => (
            <g transform={translate(X0 + i * PITCH, -BEAD.h / 2)}>
              <rect width={BEAD.w} height={BEAD.h} rx={9} fill="none" stroke="#94a3b8" strokeWidth={1.5} strokeDasharray="5 5" />
              {text(d, BEAD.w / 2, BEAD.h / 2 + 1, 32, "#94a3b8")}
            </g>))}
        </g>
      ) : (
        <g id="strung">
          <g transform={translate(0, MID)}>{cord(24, X0 - GAP, 0)}</g>
          {tail(s.n, 0, ui)}
        </g>
      )}
      {s.cut ? strip(s, "quot", ui) : null}
      {s.cut ? strip(s, "rem", ui) : null}
    </g>);
}

function inlets(s: S): Inlet<S>[] {
  const out: Inlet<S>[] = [];
  if (s.n === undefined || (s.carriedN && !s.cut)) {
    out.push({ type: "number", zone: NUMBER_SLOT, put: (v) => { const n = asNumber(v); return n === undefined ? s : { ...s, n, carriedN: true }; } });
  }
  if (s.d === undefined || (s.carriedD && !s.cut)) {
    out.push({ type: "number", zone: DIVISOR_SLOT, put: (v) => { const d = asDivisor(v); return d === undefined ? s : { ...s, d, carriedD: true }; } });
  }
  return out;
}

export const cutZeros: Kind<S> = {
  kind: "cut-zeros",
  name: "Divide by 10, 100 or 1000",
  skills: {
    "cut.1": "Pull a digit, or the knot, into a chute: the cord snaps before it, and it goes there with all that is after it.",
  },
  start: (g) => ({ n: asNumber(g.n), d: asDivisor(g.d) }),
  size: () => ({ w: W, h: H }),
  draw,
  drops,
  outlets: (s): Outlet[] => (s.cut ? [
    { piece: "quot", type: "number", value: value(s, "q") },
    { piece: "rem", type: "number", value: value(s, "r") },
  ] : []),
  inlets,
  card: (s) => `${s.n ?? "?"} ÷ ${s.d ?? "?"}`,
  samples: [
    { n: "47", d: "10" }, { n: "40075", d: "1000" }, { n: "7", d: "100" }, { n: "1", d: "10" }, { n: "99999", d: "10" },
    { n: "400", d: "100" }, { n: "10000", d: "1000" }, { n: "08", d: "10" }, { d: "100" }, { n: "305" },
  ],
};
