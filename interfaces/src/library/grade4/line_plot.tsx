// Line plot: the measurements lie unsorted above a number line, and over each mark rests a cap that is pulled upward,
// drawing a column of crosses out of the line behind it. How high to pull it takes going through all the measurements
// for that mark. Nothing is tallied by itself, so the screen never prevents a double count. A card can be nudged down
// and back to keep one's place.
import { translate, type Svgx } from "dragology";
import { C, digit, slot } from "../look";
import type { Drop, Inlet, Kind, Outlet } from "../table";

export type State = {
  /** The scale's parts to a whole ("2", "4", "8"), as given or carried in. Every written number is one over it. */
  den?: string;
  /** The measurements, each the top of its fraction; null is a place still empty. */
  data: (string | null)[];
  /** Left out, every mark has a cap (the whole plot). Else only this mark has one; null while none is named. */
  mark?: string | null;
  /** How many crosses have been pulled up over each mark, by the top of its fraction. */
  counts: Record<string, number>;
  /** The cards nudged down. */
  down: number[];
  /** The places that were empty at the start: they go on taking carried values, so a wrong one can be replaced. */
  open: { den: boolean; mark: boolean; data: number[] };
};

const MOST = 9, W = 776, H = 404;
/** The line: where 0 and 1 are across the plot, one cross's height, and the gap that sets the first five apart. */
const X0 = 34, X1 = 730, ROW = 22, FIVE = 8;
const CAP = { w: 56, h: 28 };
/** How high `n` crosses reach above the line. */
const reach = (n: number) => n * ROW + (n > 5 ? FIVE : 0);
const TALL = reach(MOST);
/** The line's height in the component, and in `drawPlot`, whose top is nine crosses up. */
const BASE = 318;
/** The room `drawPlot` takes. */
export const PLOT = { w: W, h: TALL + 80 };

const CARD = { w: 40, h: 64 }, PITCH = 56, CARD_Y = 8, NUDGE = 10;
const CELL = { w: 28, h: 28 };
/** The most parts to a whole whose marks still have room for their numbers. */
const FINEST = 12;

const parts = (den?: string) => { const n = Number(den); return Number.isInteger(n) && n >= 1 && n <= FINEST ? n : 0; };
const markX = (k: number, den: number) => X0 + (k * (X1 - X0)) / den;

/** A whole number in the square of a written number, narrowed so that two digits take the room of one. */
function cell(n: string): Svgx {
  if (n.length < 2) return digit(n, CELL);
  return <g>{[...n].map((d, i) => <g transform={translate((i * CELL.w) / n.length, 0)}>{digit(d, { w: CELL.w / n.length, h: CELL.h })}</g>)}</g>;
}
const bar = (y: number): Svgx => <rect transform={translate(-16, y - 1.5)} width={32} height={3} rx={1.5} fill={C.ink} />;

/** One cross, centred on (0, 0). */
const cross: Svgx = <path d="M -7 -7 L 7 7 M 7 -7 L -7 7" fill="none" stroke={C.accent} strokeWidth={4.5} strokeLinecap="round" />;

/** The line from 0 to 1 with its marks, at height 0, and under each mark what `label` draws for its top number. */
function axis(den: number, label: (k: number) => Svgx): Svgx {
  return (
    <g>
      <path d={`M ${X0} 0 L ${X1} 0`} fill="none" stroke={C.ink} strokeWidth={3} strokeLinecap="round" />
      <path d={`M ${X0} -9 L ${X0} 9`} fill="none" stroke={C.ink} strokeWidth={3} strokeLinecap="round" />
      <text transform={translate(X0, 30)} textAnchor="middle" fontSize={18} fontWeight={600} fill={C.ink}>0</text>
      {den === 0 ? <path d={`M ${X1} -9 L ${X1} 9`} fill="none" stroke={C.ink} strokeWidth={3} strokeLinecap="round" /> : null}
      {Array.from({ length: den }, (_, i) => (
        <g id={`mark-${i + 1}`} transform={translate(markX(i + 1, den), 0)}>
          <path d="M 0 0 L 0 7" fill="none" stroke={C.ink} strokeWidth={3} strokeLinecap="round" />
          {label(i + 1)}
        </g>))}
    </g>);
}

/** The crosses over each mark: `counts[k]` of them over k/den, standing on a line at height 0. */
function columns(counts: Record<string, number>, den: number): Svgx {
  return (
    <g>
      {Array.from({ length: den }, (_, i) => (
        <g id={`column-${i + 1}`} transform={translate(markX(i + 1, den), 0)}>
          {Array.from({ length: counts[String(i + 1)] ?? 0 }, (_, n) => <g id={`x-${i + 1}-${n}`} transform={translate(0, -reach(n + 1) + ROW / 2)}>{cross}</g>)}
        </g>))}
    </g>);
}

/** The top number of a mark's label, the bar and the bottom number. */
const written = (top: Svgx, den: string): Svgx => (
  <g>
    <g transform={translate(-CELL.w / 2, 12)}>{top}</g>
    {bar(46)}
    <g transform={translate(-CELL.w / 2, 50)}>{cell(den)}</g>
  </g>);

/** A finished plot, for components that read one: `counts` by the top of each mark's fraction, on a scale of `den`
 *  parts. It takes PLOT, from (0, 0). `top` may draw a mark's top number its own way, to make it a piece. */
export function drawPlot(counts: Record<string, number>, den: number, top: (k: number) => Svgx = (k) => cell(String(k))): Svgx {
  return (
    <g transform={translate(0, TALL)}>
      {axis(den, (k) => written(top(k), String(den)))}
      {columns(counts, den)}
    </g>);
}

/** The cap: ridged, to be taken hold of. */
const cap: Svgx = (
  <g transform={translate(-CAP.w / 2, -CAP.h)}>
    <rect width={CAP.w} height={CAP.h} rx={11} fill={C.warmFill} stroke={C.warm} strokeWidth={2.5} />
    {[9, 14, 19].map((y) => <path d={`M 16 ${y} L ${CAP.w - 16} ${y}`} fill="none" stroke={C.warm} strokeWidth={2.2} strokeLinecap="round" />)}
  </g>);

/** A measurement's card, its top-left corner at (0, 0). */
function card(n: string, den: string | undefined, nudged: boolean): Svgx {
  return (
    <g>
      {/* a card stands proud of the table, and lies flat once nudged down */}
      <rect transform={translate(0, 4)} width={CARD.w} height={CARD.h} rx={9} fill={C.muted} opacity={nudged ? 0 : 0.55} />
      <rect width={CARD.w} height={CARD.h} rx={9} fill={nudged ? C.line : C.paper} stroke={C.muted} strokeWidth={1.5} />
      <g transform={translate((CARD.w - CELL.w) / 2, 2)}>{cell(n)}</g>
      <g transform={translate(CARD.w / 2, 0)}>{bar(CARD.h / 2 + 1)}</g>
      {den === undefined ? null : <g transform={translate((CARD.w - CELL.w) / 2, CARD.h - CELL.h - 1)}>{cell(den)}</g>}
    </g>);
}

const cardX = (i: number, n: number) => (W - n * PITCH) / 2 + i * PITCH + (PITCH - CARD.w) / 2;
/** Where a mark carried in is shown, and where a missing scale is waited for. */
const MARK = { x: 12, y: 100, ...CARD };
const DEN = { x: X1 - 20, y: BASE + 20, w: 40, h: 48 };
/** The marks that have a cap. */
function capped(s: State): number[] {
  const all = Array.from({ length: parts(s.den) }, (_, i) => i + 1);
  return s.mark === undefined ? all : all.filter((k) => String(k) === s.mark);
}

const given = (v: unknown) => (v === undefined || v === null || v === "" ? null : String(v));

export const linePlot: Kind<State> = {
  kind: "line-plot",
  name: "Line plot",
  skills: {
    "howmany.1": "With one mark to count: pull its cap up to as many crosses as the measurements have of it.",
    "over.1": "With the whole scale: pull the cap over a mark up to its crosses, one mark after another.",
  },

  start: (g) => {
    const den = given(g.den), mark = "mark" in g ? given(g.mark) : undefined;
    const data = Array.isArray(g.data) ? g.data.map(given) : Array.from({ length: MOST }, () => null);
    return {
      ...(den === null ? {} : { den }), data, ...(mark === undefined ? {} : { mark }), counts: {}, down: [],
      open: { den: den === null, mark: mark === null, data: data.flatMap((v, i) => (v === null ? [i] : [])) },
    };
  },

  size: () => ({ w: W, h: H }),

  draw(s, ui) {
    const den = parts(s.den), n = s.data.length;
    return (
      <g>
        <rect id="case" width={W} height={H} rx={18} fill={C.table} stroke={C.line} strokeWidth={1.5} />

        {/* the track each cap runs on, as high as it can be pulled */}
        {capped(s).map((k) => (
          <g id={`track-${k}`} transform={translate(markX(k, den), BASE)}>
            <rect transform={translate(-4, -TALL - CAP.h)} width={8} height={TALL + CAP.h} rx={4} fill={C.line} fillOpacity={0.45} />
          </g>))}

        <g id="plot" transform={translate(0, BASE - TALL)}>
          {drawPlot(s.counts, den, (k) => (
            <g {...ui.piece(`top-${k}`)}>
              {cell(String(k))}
              {/* a frame, only while the number has somewhere to go */}
              {ui.can(`top-${k}`) ? <rect transform={translate(-3, -3)} width={CELL.w + 6} height={CELL.h + 6} rx={9} fill="none" stroke={C.warm} strokeWidth={2.5} /> : null}
            </g>))}
        </g>

        {capped(s).map((k) => {
          const p = ui.piece(`cap-${k}`);
          // dragology lifts pieces out of their groups: the cap is kept above the line's ticks
          return <g {...p} dragologyZIndex={(p.dragologyZIndex as string | false) || "/1"} transform={translate(markX(k, den), BASE - reach(s.counts[String(k)] ?? 0))}>{cap}</g>;
        })}

        {s.data.map((v, i) => {
          const nudged = s.down.includes(i);
          return v === null
            ? <g id={`empty-${i}`}>{slot({ x: cardX(i, n), y: CARD_Y, w: CARD.w, h: CARD.h })}</g>
            : (
              <g {...ui.piece(`m-${i}`)} transform={translate(cardX(i, n), CARD_Y + (nudged ? NUDGE : 0))}>
                {card(v, s.den, nudged)}
              </g>);
        })}

        {/* shaped like the cards, bar and all: a fraction goes here */}
        {s.mark === null ? <g id="mark-empty">{slot(MARK)}<g transform={translate(MARK.x + MARK.w / 2, MARK.y + MARK.h / 2)}><path d="M -12 0 L 12 0" fill="none" stroke={C.muted} strokeWidth={3} strokeLinecap="round" /></g></g>
          : s.open.mark && s.mark !== undefined ? <g id="mark-shown" transform={translate(MARK.x, MARK.y)}>{card(s.mark, s.den, false)}</g> : null}

        {s.den === undefined ? <g id="den-empty">{slot(DEN)}</g> : null}
        {/* a scale carried in that the line cannot show is still shown */}
        {s.den !== undefined && den === 0 ? <g id="den-shown" transform={translate(X1 - CELL.w / 2, DEN.y + 10)}>{cell(s.den)}</g> : null}
      </g>);
  },

  drops(s) {
    const out: Drop<State>[] = [], skill = s.mark === undefined ? "over.1" : "howmany.1";
    for (const k of capped(s)) {
      const now = s.counts[String(k)] ?? 0;
      for (let c = 0; c <= MOST; c++) {
        if (c === now) continue;
        // all the way down is taking the column back
        out.push({ piece: `cap-${k}`, to: { ...s, counts: { ...s.counts, [k]: c } }, step: c === 0 ? "move" : { skill } });
      }
    }
    s.data.forEach((v, i) => {
      if (v === null) return;
      const down = s.down.includes(i) ? s.down.filter((j) => j !== i) : [...s.down, i].sort((a, b) => a - b);
      out.push({ piece: `m-${i}`, to: { ...s, down }, step: "move" });
    });
    return out;
  },

  outlets: (s) => Array.from({ length: parts(s.den) }, (_, i): Outlet => ({ piece: `top-${i + 1}`, type: "number", value: String(i + 1) })),

  inlets(s) {
    const n = s.data.length, out: Inlet<State>[] = s.open.data.map((i) => ({
      type: "number", zone: { x: cardX(i, n), y: CARD_Y, w: CARD.w, h: CARD.h },
      put: (v) => ({ ...s, data: s.data.map((d, j) => (j === i ? String(v) : d)), down: s.down.filter((j) => j !== i) }),
    }));
    // a column belongs to the scale or the mark it was counted for: a new one starts it over
    if (s.open.den) out.push({ type: "number", zone: DEN, put: (v) => ({ ...s, den: String(v), counts: {} }) });
    if (s.open.mark) out.push({ type: "number", zone: MARK, put: (v) => ({ ...s, mark: String(v), counts: {} }) });
    return out;
  },

  card: (s) => {
    const text = `${s.data.map((v) => v ?? "…").join(",")} /${s.den ?? "…"}`;
    return text.length <= 22 ? text : `${text.slice(0, 21)}…`;
  },

  samples: [
    { den: "2", data: ["2", "1"] },
    { den: "8", data: ["3", "7", "1", "3", "5", "2", "8", "4", "6"] },
    { den: "8", data: ["5", "5", "5", "5", "5", "5", "5", "5", "5"] },
    { den: "4", data: ["1", "4", "4", "2", "1", "4"] },
    { den: "8", data: ["3", "5", "3", "8", "3", "5", "3"], mark: "3" },
    { den: "4", data: ["1", "", "3"], mark: "" },
    { data: ["1", "2"] },
  ],
};
