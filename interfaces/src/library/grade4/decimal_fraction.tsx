// "Decimal and fraction": a fraction is a cart. Its load is the top, the deck is the fraction bar, and underneath
// rides the bottom: a cab marked 1 pulling one wheel marked 0 for each zero. A pin in the load is the decimal point.
// A fraction: set the cart down, and the pin drops between the cab and the first wheel. A decimal: pull the cab along
// until its wheels say the bottom, and pull the pin out to leave the top.
import { translate, type Svgx } from "dragology";
import { C, digit, slot } from "../look";
import type { Drop, Inlet, Kind, Outlet, Rect, Step, Ui } from "../table";

/** A digit on the bed; `added` if it is a zero the player took from the supply. */
type Item = { id: string; d: string; added?: boolean };
type Input = { top?: string; bottom?: string; decimal?: string };
type S = {
  inp: Input;
  /** The values that were carried in, not given: until work starts, another may be carried in its stead. */
  carried: (keyof Input)[];
  load: (Item | null)[];
  /** The original digits thrown in the bin. */
  out: Item[];
  /** How many zeros have left the supply. */
  made: number;
  /** The column the cab is in; null while the cart is on its siding. */
  cab: number | null;
  /** A decimal's point: the column boundary it stands on, or null once pulled out. (A fraction's comes with the cart.) */
  pin: number | null;
};

const TOP = /^\d{1,4}$/, BOTTOM = /^10{0,3}$/;
const DECIMAL = /^(?=(\.?\d){1,4}\.?$)\d*\.?\d*$/;
const PATTERN = { top: TOP, bottom: BOTTOM, decimal: DECIMAL };

// ---- where things are ----------------------------------------------------------------------------------------------
const COLS = 9, COL = 64, X0 = 20, SQ = { w: 52, h: 56 };
/** The column of a number's last digit, as it is put on the bed. */
const END = 5;
const W = 756, LOAD_Y = 56, DECK_Y = 119, CART_Y = 136, PARK_Y = 260, POINT_Y = LOAD_Y + 49;
const BIN: Rect = { x: 646, y: 52, w: 98, h: 184 };
const colX = (j: number) => X0 + j * COL;
const sqX = (j: number) => colX(j) + (COL - SQ.w) / 2;
const boundary = (b: number) => X0 + b * COL;
const PARK_X = X0 + 26;
const GRIP_X = 604;

const isDecimal = (s: S) => s.inp.decimal !== undefined;
const empty = (s: S) => s.inp.top === undefined && s.inp.bottom === undefined && s.inp.decimal === undefined;
const wheelsOf = (s: S) => (s.inp.bottom ? s.inp.bottom.length - 1 : 0);
/** The cart's wheels as it stands: a fraction's are its bottom's; a decimal's reach from the cab to the last digit. */
const wheels = (s: S) => (isDecimal(s) ? Math.max(0, END - s.cab!) : wheelsOf(s));
const point = (s: S): number | null => (isDecimal(s) ? s.pin : s.cab === null ? null : s.cab + 1);

function build(inp: Input, carried: (keyof Input)[]): S {
  const load: (Item | null)[] = Array<null>(COLS).fill(null);
  const digits = (inp.decimal ?? inp.top ?? "").replace(".", "");
  const first = END + 1 - digits.length;
  [...digits].forEach((d, k) => { load[first + k] = { id: `d${k}`, d }; });
  const at = inp.decimal?.indexOf(".") ?? -1;
  return {
    inp, carried, load, out: [], made: 0,
    cab: inp.decimal === undefined ? null : END,
    pin: at < 0 ? null : first + at,
  };
}

// ---- the values ----------------------------------------------------------------------------------------------------
/** What is written on the bed, left to right, with the point where it stands. A bare place inside it reads "_". */
function written(s: S, b: number | null): string | undefined {
  const at = s.load.flatMap((x, j) => (x ? [j] : []));
  if (!at.length) return undefined;
  const first = Math.min(...at, ...(b === null ? [] : [b])), last = Math.max(...at, ...(b === null ? [] : [b - 1]));
  let out = "";
  for (let j = first; j <= last; j++) out += (j === b ? "." : "") + (s.load[j]?.d ?? "_");
  return b === last + 1 ? `${out}.` : out;
}

function outlets(s: S): Outlet[] {
  if (isDecimal(s)) {
    // leading zeros of a top fall away as it is carried off
    const top = written(s, s.pin)?.replace(/^0+(?=\d)/, "");
    return [
      ...(top === undefined ? [] : [{ piece: "top", type: "number", value: top }]),
      { piece: "bottom", type: "number", value: "1" + "0".repeat(wheels(s)) },
    ];
  }
  const v = s.cab === null ? undefined : written(s, point(s));
  return v === undefined ? [] : [{ piece: "decimal", type: "number", value: v }];
}

// ---- drops ---------------------------------------------------------------------------------------------------------
const squareZone = (j: number): Rect => ({ x: colX(j) + 1, y: LOAD_Y - 4, w: COL - 2, h: SQ.h + 8 });

function drops(s: S): Drop<S>[] {
  if (empty(s)) return [];
  const out: Drop<S>[] = [];
  const dec = isDecimal(s);
  const skill = dec ? "fromdecimal.1" : "todecimal.1";
  const part: Step = { skill, part: true };
  const set = (j: number, x: Item | null, load = s.load) => load.map((y, i) => (i === j ? x : y));
  const free = s.load.flatMap((x, j) => (x ? [] : [j]));

  // a zero from the supply
  const zero: Item = { id: `z${s.made}`, d: "0", added: true };
  for (const j of free) out.push({ piece: zero.id, zone: squareZone(j), step: dec ? "move" : part, to: { ...s, load: set(j, zero), made: s.made + 1 } });

  s.load.forEach((x, j) => {
    if (!x) return;
    if (x.added) {
      for (const i of free) out.push({ piece: x.id, zone: squareZone(i), step: dec ? "move" : part, to: { ...s, load: set(i, x, set(j, null)) } });
      out.push({ piece: x.id, zone: BIN, step: "move", to: { ...s, load: set(j, null) } });
    } else {
      out.push({ piece: x.id, zone: BIN, step: part, to: { ...s, load: set(j, null), out: [...s.out, x] } });
    }
  });
  for (const x of s.out) {
    for (const j of free) out.push({ piece: x.id, zone: squareZone(j), step: "move", to: { ...s, load: set(j, x), out: s.out.filter((y) => y !== x) } });
  }

  if (dec) {
    // the cab slides, and its wheels unroll behind it
    for (let c = 0; c < COLS; c++) if (c !== s.cab) out.push({ piece: "cart", step: { skill }, to: { ...s, cab: c } });
    if (s.inp.decimal!.includes(".")) {
      if (s.pin !== null) out.push({ piece: "pin", zone: BIN, step: part, to: { ...s, pin: null } });
      else for (let b = 0; b <= COLS; b++) out.push({ piece: "pin", zone: { x: boundary(b) - 20, y: 8, w: 40, h: 104 }, step: "move", to: { ...s, pin: b } });
    }
  } else if (s.inp.bottom !== undefined) {
    const n = wheelsOf(s);
    for (let c = 0; c + n < COLS; c++) {
      if (c !== s.cab) out.push({ piece: "cart", step: { skill }, zone: { x: colX(c), y: CART_Y - 6, w: COL, h: 84 }, to: { ...s, cab: c } });
    }
    if (s.cab !== null) out.push({ piece: "cart", step: "move", zone: { x: PARK_X - 6, y: PARK_Y - 8, w: (n + 1) * COL, h: 84 }, to: { ...s, cab: null } });
  }
  return out;
}

// ---- the drawing ---------------------------------------------------------------------------------------------------
const WOOD = { face: "#d9a760", edge: "#7c4a14" };
const CAB = { fill: "#bfdbfe", line: "#1d4ed8" };
const PIN = { face: "#f43f5e", edge: "#9f1239" };

const shadow = (w: number, h: number): Svgx => <rect transform={translate(1, 3)} width={w} height={h} rx={8} fill={C.ink} fillOpacity={0.18} />;
const figure = (text: string, x: number, y: number, size: number, fill: string = C.ink): Svgx =>
  <text transform={translate(x, y + size * 0.36)} textAnchor="middle" fontSize={size} fontWeight={700} fill={fill}>{text}</text>;

/** A loose digit: the same wherever it lies, on the bed, the supply or in the bin. */
const tile = (d: string, size = SQ): Svgx => <g>{shadow(size.w, size.h)}{digit(d, size)}</g>;
/** The cab: a 1 behind a headlight, taller than a wheel, with a grip to take hold of. Where it slides, it says which ways. */
function cab(slides: boolean): Svgx {
  const h = 70;
  return (
    <g>
      {shadow(SQ.w, h)}
      <path d={`M18 0H${SQ.w - 6}Q${SQ.w} 0 ${SQ.w} 6V${h - 8}Q${SQ.w} ${h} ${SQ.w - 8} ${h}H8Q0 ${h} 0 ${h - 8}V20Q0 0 18 0Z`}
        fill={CAB.fill} stroke={CAB.line} strokeWidth={2.5} />
      <circle transform={translate(1, 28)} r={6.5} fill="#fde047" stroke="#a16207" strokeWidth={1.5} />
      {figure("1", SQ.w / 2 + 1, 26, 34)}
      {slides
        ? <path d="M16 51L9 57L16 63M36 51L43 57L36 63M12 57H40" fill="none" stroke={CAB.line} strokeWidth={3} strokeLinecap="round" strokeLinejoin="round" />
        : [0, 1].flatMap((r) => [0, 1, 2].map((c) => <circle transform={translate(16 + c * 10, 53 + r * 9)} r={2.8} fill={CAB.line} />))}
    </g>);
}
/** A zero wheel: a plain 0 on its tyre. */
function wheel(): Svgx {
  return (
    <g>
      <circle transform={translate(SQ.w / 2, SQ.h + 1)} r={13} fill={C.ink} />
      <circle transform={translate(SQ.w / 2, SQ.h + 1)} r={5} fill="#cbd5e1" />
      {digit("0", SQ)}
    </g>);
}
const coupling = (): Svgx => <rect transform={translate(-COL + SQ.w - 3, SQ.h - 13)} width={COL - SQ.w + 6} height={7} rx={2} fill={C.ink} />;

function cart(s: S, ui: Ui): Svgx[] {
  const n = wheels(s), at = s.cab === null ? { x: PARK_X, y: PARK_Y } : { x: sqX(s.cab), y: CART_Y };
  const unit = (k: number) => <g>{coupling()}{wheel()}</g>;
  if (isDecimal(s)) {
    // the wheels stay where the digits are; only the cab is in the hand
    return [
      ...Array.from({ length: n }, (_, k) => <g id={`w${END - k}`} transform={translate(sqX(END - k), CART_Y)}>{unit(k)}</g>),
      <g {...ui.piece("cart")} transform={translate(at.x, at.y)}>{cab(true)}</g>,
    ];
  }
  return [
    <g {...ui.piece("cart")} transform={translate(at.x, at.y)}>
      {Array.from({ length: n }, (_, k) => <g id={`w${k}`} transform={translate((k + 1) * COL, 0)} pointerEvents="none">{unit(k)}</g>)}
      {cab(false)}
    </g>,
  ];
}

/** The pin of a decimal, drawn about its column boundary: a knob to pull, a needle, and the point. */
function pin(s: S, ui: Ui): Svgx {
  const held = s.pin !== null;
  const x = held ? boundary(s.pin!) : BIN.x + BIN.w / 2, y = held ? 0 : 180;
  const tip = held ? POINT_Y : 50, knob = held ? 27 : 24;
  return (
    <g {...ui.piece("pin")} transform={translate(x, y)}>
      <path d={`M0 ${knob}V${tip}`} stroke="#475569" strokeWidth={3} />
      <circle transform={translate(0, tip)} r={6} fill={C.ink} />
      <circle transform={translate(1, knob + 3)} r={17} fill={C.ink} fillOpacity={0.18} />
      <circle transform={translate(0, knob)} r={17} fill={PIN.face} stroke={PIN.edge} strokeWidth={2} />
      <path transform={translate(0, knob)} d="M-7 2L0 -6L7 2M0 -5V8" fill="none" stroke="#ffffff" strokeWidth={3} strokeLinecap="round" strokeLinejoin="round" />
    </g>);
}

/** A grip that carries a result off. */
function grip(id: string, y: number, ui: Ui): Svgx | null {
  if (!ui.can(id)) return null;
  return (
    <g {...ui.piece(id)} transform={translate(GRIP_X, y)}>
      {shadow(32, 48)}
      <rect width={32} height={48} rx={8} fill={C.warmFill} stroke={C.warm} strokeWidth={1.8} />
      {[0, 1, 2].flatMap((r) => [0, 1].map((c) => <circle transform={translate(11 + c * 10, 14 + r * 10)} r={2.8} fill={C.warm} />))}
    </g>);
}

function bin(s: S, ui: Ui): Svgx[] {
  const x = BIN.x + (BIN.w - SQ.w) / 2;
  return [
    <g id="bin">
      <rect transform={translate(BIN.x, BIN.y)} width={BIN.w} height={BIN.h} rx={14} fill="#e2e8f0" stroke="#64748b" strokeWidth={2} />
      <rect transform={translate(x + 7, LOAD_Y + 12)} width={SQ.w} height={SQ.h} rx={7} fill="#fffbeb" stroke="#a8a29e" strokeWidth={1.5} />
      <rect transform={translate(x + 3.5, LOAD_Y + 8)} width={SQ.w} height={SQ.h} rx={7} fill="#fffbeb" stroke="#a8a29e" strokeWidth={1.5} />
    </g>,
    <g {...ui.piece(`z${s.made}`)} transform={translate(x, LOAD_Y + 4)}>{tile("0")}</g>,
    ...s.out.map((t, k) => (
      <g {...ui.piece(t.id)} transform={translate(BIN.x + 14 + (k % 2) * 38, 122 + Math.floor(k / 2) * 33)}>{tile(t.d, { w: 30, h: 30 })}</g>)),
  ];
}

/** Nothing carried in yet: a top over a bottom, or one decimal. */
function waiting(): Svgx {
  const q = (x: number, y: number) => figure("?", x, y, 28, C.muted);
  return (
    <g>
      <g id="slotTop">{slot(TOP_EMPTY)}{q(TOP_EMPTY.x + TOP_EMPTY.w / 2, TOP_EMPTY.y + 32)}</g>
      <rect id="deck" transform={translate(TOP_EMPTY.x - 10, DECK_Y)} width={TOP_EMPTY.w + 20} height={9} rx={4.5} fill={WOOD.face} stroke={WOOD.edge} strokeWidth={1.5} />
      <g id="slotBottom">{slot(BOTTOM_EMPTY)}{q(BOTTOM_EMPTY.x + BOTTOM_EMPTY.w / 2, BOTTOM_EMPTY.y + 32)}</g>
      <g id="or">{figure("or", 378, DECK_Y + 4, 24, C.muted)}</g>
      <g id="slotDecimal">
        {slot(DECIMAL_EMPTY)}
        {q(DECIMAL_EMPTY.x + 60, DECIMAL_EMPTY.y + 32)}
        <circle transform={translate(DECIMAL_EMPTY.x + DECIMAL_EMPTY.w / 2, DECIMAL_EMPTY.y + 46)} r={6} fill={C.muted} />
        {q(DECIMAL_EMPTY.x + DECIMAL_EMPTY.w - 60, DECIMAL_EMPTY.y + 32)}
      </g>
    </g>);
}
const TOP_EMPTY: Rect = { x: 120, y: LOAD_Y - 4, w: 180, h: 64 };
const BOTTOM_EMPTY: Rect = { x: 120, y: CART_Y - 2, w: 180, h: 64 };
const DECIMAL_EMPTY: Rect = { x: 456, y: DECK_Y - 28, w: 204, h: 64 };
const TOP_SLOT: Rect = { x: colX(3), y: LOAD_Y - 4, w: 3 * COL, h: 64 };
const BOTTOM_SLOT: Rect = { x: PARK_X, y: PARK_Y - 4, w: 3 * COL, h: 64 };

function inlets(s: S): Inlet<S>[] {
  const fresh = JSON.stringify(s) === JSON.stringify(build(s.inp, s.carried));
  const inlet = (key: keyof Input, zone: Rect): Inlet<S>[] => {
    if (s.inp[key] !== undefined && !(s.carried.includes(key) && fresh)) return [];
    return [{
      type: "number", zone,
      put: (v) => (PATTERN[key].test(String(v))
        ? build({ ...s.inp, [key]: String(v) }, [...s.carried.filter((k) => k !== key), key]) : s),
    }];
  };
  if (empty(s)) return [...inlet("top", TOP_EMPTY), ...inlet("bottom", BOTTOM_EMPTY), ...inlet("decimal", DECIMAL_EMPTY)];
  if (isDecimal(s)) return inlet("decimal", { x: colX(2), y: LOAD_Y - 4, w: 4 * COL, h: 64 });
  return [...inlet("top", TOP_SLOT), ...inlet("bottom", BOTTOM_SLOT)];
}

const height = (s: S) => (!empty(s) && !isDecimal(s) ? 344 : 244);

function draw(s: S, ui: Ui): Svgx {
  if (empty(s)) return waiting();
  const dec = isDecimal(s);
  const rail = (y: number, x: number, w: number): Svgx => (
    <path transform={translate(x, y)} d={`M0 0H${w}`} stroke="#94a3b8" strokeWidth={4} strokeLinecap="round" />);
  return (
    <g>
      <g id="bed">
        {s.load.map((_, j) => <rect transform={translate(sqX(j), LOAD_Y)} width={SQ.w} height={SQ.h} rx={7} fill={C.slot} stroke="#dbe2ea" strokeWidth={1.5} />)}
        {rail(CART_Y + SQ.h + 16, X0, COLS * COL)}
        {dec ? null : rail(PARK_Y + SQ.h + 16, X0, 5 * COL)}
      </g>
      <rect id="deck" transform={translate(X0 - 4, DECK_Y)} width={COLS * COL + 8} height={9} rx={4.5} fill={WOOD.face} stroke={WOOD.edge} strokeWidth={1.5} />
      {!dec && s.inp.top === undefined ? <g id="slotTop">{slot(TOP_SLOT)}{figure("?", TOP_SLOT.x + TOP_SLOT.w / 2, TOP_SLOT.y + 32, 28, C.muted)}</g> : null}
      {!dec && s.inp.bottom === undefined ? <g id="slotBottom">{slot(BOTTOM_SLOT)}{figure("?", BOTTOM_SLOT.x + BOTTOM_SLOT.w / 2, BOTTOM_SLOT.y + 32, 28, C.muted)}</g> : null}
      {s.load.map((x, j) => (x ? <g {...ui.piece(x.id)} transform={translate(sqX(j), LOAD_Y)}>{tile(x.d)}</g> : null))}
      {bin(s, ui)}
      {dec || s.inp.bottom !== undefined ? cart(s, ui) : null}
      {!dec && s.cab !== null ? (
        // the fraction's point comes with the cart: it stands over the joint behind the cab
        <g id="point" transform={translate(boundary(s.cab + 1), 0)}>
          <path d={`M0 ${POINT_Y}V${CART_Y + SQ.h - 10}`} stroke={C.ink} strokeWidth={3} />
          <circle transform={translate(0, POINT_Y)} r={6.5} fill={C.ink} />
        </g>) : null}
      {dec && s.inp.decimal!.includes(".") ? pin(s, ui) : null}
      {dec ? [grip("top", LOAD_Y + 4, ui), grip("bottom", CART_Y + 4, ui)] : grip("decimal", LOAD_Y + 4, ui)}
    </g>);
}

export const decimalFraction: Kind<S> = {
  kind: "decimal-fraction",
  name: "Decimal and fraction",
  skills: {
    "todecimal.1": "Set the cart, cab and zero wheels, under the number: the point drops behind the cab. Fill bare places with zeros.",
    "fromdecimal.1": "Pull the cab along until its zero wheels make the bottom, and pull the pin out of the top.",
  },
  start(g) {
    const read = (key: keyof Input) => (g[key] !== undefined && PATTERN[key].test(String(g[key])) ? String(g[key]) : undefined);
    const decimal = read("decimal");
    return build(decimal !== undefined ? { decimal } : { top: read("top"), bottom: read("bottom") }, []);
  },
  size: (s) => ({ w: W, h: height(s) }),
  draw,
  drops,
  outlets,
  inlets,
  card: (s) => (isDecimal(s) ? s.inp.decimal! : `${s.inp.top ?? "?"} / ${s.inp.bottom ?? "?"}`),
  samples: [
    { top: "7", bottom: "10" }, { top: "999", bottom: "100" }, { top: "257", bottom: "100" }, { top: "7", bottom: "100" },
    { decimal: "0.3" }, { decimal: "99.99" }, { decimal: "0.07" }, { decimal: "3.5" }, { decimal: "12.50" },
    { top: "45" }, { bottom: "100" },
  ],
};
