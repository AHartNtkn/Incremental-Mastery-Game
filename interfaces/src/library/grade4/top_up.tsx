// "What must be added?": a tower of amounts. Between two neighbours hangs a bead string: the player pulls out of it what
// is added to the left one to reach the right one, along the line that stays under ten or the line that goes past it.
// The beads pulled are themselves a number of the next row down. Nothing says whether they are right; once submitted,
// the adding plays out down the tower.
import { translate, type Svgx } from "dragology";
import { C, digit, wanted } from "../look";
import type { Drop, Inlet, Kind, Outlet, Ui } from "../table";

const WAYS = ["under", "over"] as const;
type Way = (typeof WAYS)[number];
type Made = { k: number; way: Way };
type S = {
  /** The top row; a missing digit is an empty place that takes a number. */
  top: (number | undefined)[];
  /** The beads pulled out, by "row.place": row r hangs under row r-1, its place i between places i and i+1 there. */
  made: Partial<Record<string, Made>>;
  /** Once submitted, how far the adding has played out. */
  ran?: number;
};

const DX = 150, DY = 69, ST = { w: 46, h: 52 }, PAD = 12, TOP = 6, FRAME = { w: 146, h: 60 };
/** The bead strings inside a frame, from its middle: the line of each way, where the pull rests, where the pull
 *  stands once k beads are out, with a little room after the fifth, and where each line says what it arrives at. */
const LINE: Record<Way, number> = { over: -17, under: 17 };
const REST = -65, ARRIVE = 60;
const spot = (k: number) => -54 + k * 10.4 + (k >= 5 ? 5 : 0);

const n = (s: S) => s.top.length;
const width = (s: S) => n(s) * DX + 2 * PAD;
const height = (s: S) => TOP + n(s) * DY;
/** The middle of place i of row r. */
const at = (r: number, i: number) => ({ x: PAD + i * DX + (r * DX) / 2 + DX / 2, y: TOP + r * DY + ST.h / 2 });
const places = (s: S) => Array.from({ length: n(s) - 1 }, (_, k) => k + 1).flatMap((r) => Array.from({ length: n(s) - r }, (_, i) => ({ r, i, key: `${r}.${i}` })));
/** The number that stands at place i of row r, if one does. */
const value = (s: S, r: number, i: number): number | undefined => (r === 0 ? s.top[i] : s.made[`${r}.${i}`]?.k);
/** Whether beads can be pulled there: both numbers above stand. */
const open = (s: S, r: number, i: number) => value(s, r - 1, i) !== undefined && value(s, r - 1, i + 1) !== undefined;

/** What the player made at place i of row r (from 1). */
export const laid = (s: S, r: number, i: number) => {
  const c = s.made[`${r}.${i}`];
  return c ? { add: c.k, over: c.way === "over" } : undefined;
};

// ---- once submitted -----------------------------------------------------------------------------------------------
/** The ticks one row takes: nine to count, and some to settle. */
const ROW_TICKS = 12;
/** How many ticks into its count a place of row r is; below 0, not begun. */
const into = (s: S, r: number) => (s.ran ?? -1) - (r - 1) * ROW_TICKS;
/** Whether the beads under two numbers, added to the left one by their line, make the right one. */
function holds(s: S, r: number, i: number): boolean {
  const c = s.made[`${r}.${i}`], a = value(s, r - 1, i), b = value(s, r - 1, i + 1);
  return !!c && a !== undefined && b !== undefined && a + c.k === b + (c.way === "over" ? 10 : 0);
}
/** Whether it holds, and everything it hangs from. */
const sound = (s: S, r: number, i: number): boolean => r === 0 || (holds(s, r, i) && sound(s, r - 1, i) && sound(s, r - 1, i + 1));
/** A place has played out when its count is over. */
const settled = (s: S, r: number, i: number) => into(s, r) > (s.made[`${r}.${i}`]?.k ?? 0);
/** How a place has come to rest: held, broken by its own beads, or hanging from something broken. */
const rest = (s: S, r: number, i: number) => (!settled(s, r, i) ? undefined : !holds(s, r, i) ? "broken" : sound(s, r, i) ? "held" : "loose");
const playOut = (s: S): S[] => Array.from({ length: (n(s) - 1) * ROW_TICKS + 1 }, (_, t) => ({ ...s, ran: t }));

// ---- drops ---------------------------------------------------------------------------------------------------------
function drops(s: S): Drop<S>[] {
  if (s.ran !== undefined) return [];
  const out: Drop<S>[] = [];
  for (const p of places(s)) {
    const now = s.made[p.key];
    if (!now && !open(s, p.r, p.i)) continue;
    // every length of either line, and back to rest: a slide, so the beads come out as they are pulled
    for (const way of WAYS) for (let k = 0; k <= 9; k++) {
      if (now?.way === way && now.k === k) continue;
      out.push({ piece: `pull${p.key}`, step: { skill: "missing.1" }, to: { ...s, made: { ...s.made, [p.key]: { k, way } } } });
    }
    if (now) {
      const made = { ...s.made };
      delete made[p.key];
      out.push({ piece: `pull${p.key}`, step: "move", to: { ...s, made } });
    }
  }
  return out;
}

// ---- the drawing ---------------------------------------------------------------------------------------------------
const OVER = "#6d28d9", UNDER = "#57534e", BEAD = "#b45309";
/** What a line arrives at: the number on the right, or ten more than it. */
function arrival(way: Way, to: number): Svgx {
  const over = way === "over", w = over ? 28 : 22;
  return (
    <g>
      <rect transform={translate(-w / 2, -11)} width={w} height={22} rx={6} fill={over ? "#ede9fe" : C.paper} stroke={over ? OVER : UNDER} strokeWidth={1.8} />
      <text transform={translate(0, 6)} textAnchor="middle" fontSize={17} fontWeight={700} fill={over ? OVER : C.ink}>{String(over ? 10 + to : to)}</text>
    </g>);
}

/** Under two numbers: the frame with its two bead strings, hung from the one on its left and the one on its right. It
 *  is faint until both stand. */
function frame(s: S, ui: Ui, p: { r: number; i: number; key: string }): Svgx {
  const l = at(p.r - 1, p.i), rt = at(p.r - 1, p.i + 1), m = at(p.r, p.i), y = l.y + (p.r === 1 ? ST.h / 2 : FRAME.h / 2 + 1);
  const c = s.made[p.key], how = rest(s, p.r, p.i), ready = open(s, p.r, p.i) || !!c;
  const from = value(s, p.r - 1, p.i), to = value(s, p.r - 1, p.i + 1), playing = into(s, p.r) >= 0 && !!c;
  // once its count has begun a frame shows only the line taken, and the count stands where the other line's end was
  const join = how === "broken"
    ? `M${l.x} ${y}l4 3M${m.x - 34} ${m.y - 30}l-5 -3M${rt.x} ${y}l-4 3M${m.x + 34} ${m.y - 30}l5 -3`
    : `M${l.x} ${y}L${m.x - 34} ${m.y - 30}M${rt.x} ${y}L${m.x + 34} ${m.y - 30}`;
  const tip = how === "broken" ? 6 : how === "loose" ? 3 : 0;
  const counted = playing ? Math.min(into(s, p.r), c.k) : 0;
  return (
    <g id={`frame${p.key}`} opacity={!ready ? 0.3 : how === "loose" ? 0.55 : 1}>
      <path id={`join${p.key}.${how === "broken" ? "parted" : "whole"}`} d={join} fill="none" stroke={how === "held" ? C.ink : "#a8a29e"} strokeWidth={how === "held" ? 5 : 3} strokeLinecap="round" />
      <g transform={translate(m.x, m.y)}>
        <g transform={`rotate(${tip})`}>
          <rect transform={translate(-FRAME.w / 2, -FRAME.h / 2)} width={FRAME.w} height={FRAME.h} rx={14} fill={how === "held" ? "#dbe4ef" : "#f6ecd6"} stroke={how === "held" ? C.ink : "#b08650"} strokeWidth={how === "held" ? 3 : 1.5} />
          {WAYS.map((way) => (
            <line x1={spot(0) - 4} x2={ARRIVE - 14} y1={LINE[way]} y2={LINE[way]} stroke={way === "over" ? "#a78bda" : "#b08650"} strokeWidth={2.5} strokeLinecap="round" opacity={playing && c.way !== way ? 0 : 1} />))}
          {to === undefined ? null : (playing ? [c.way] : [...WAYS]).map((way) => (
            <g id={`arrive${p.key}.${way}`} transform={translate(ARRIVE, LINE[way])}>{arrival(way, to)}</g>))}
        </g>
      </g>
      {c ? (
        <g {...ui.piece(`beads${p.key}`)} transform={translate(m.x, m.y + LINE[c.way])}>
          {Array.from({ length: c.k }, (_, j) => (
            <g id={`bead${p.key}.${j}`} transform={translate(spot(j), 0)}>
              <circle r={5} fill={j < counted ? C.ink : BEAD} />
              <circle transform={translate(-1.6, -1.8)} r={1.5} fill={C.paper} opacity={0.6} />
            </g>))}
        </g>) : null}
      {c ? (
        <g id={`amount${p.key}`} transform={translate(m.x - 4, m.y)} pointerEvents="none">
          <rect transform={translate(-13, -9)} width={26} height={18} rx={5} fill={C.paper} stroke={C.ink} strokeWidth={1.2} />
          <text transform={translate(0, 6)} textAnchor="middle" fontSize={17} fontWeight={700} fill={C.ink}>{String(c.k)}</text>
        </g>) : null}
      <g {...ui.piece(`pull${p.key}`)} transform={c ? translate(m.x + spot(c.k), m.y + LINE[c.way]) : translate(m.x + REST + 14, m.y)}>
        <rect transform={translate(-10, -13)} width={20} height={26} fill="transparent" />
        <rect transform={translate(-4.5, -8)} width={9} height={16} rx={4.5} fill={playing ? C.muted : "#2563eb"} />
      </g>
    </g>);
}

/** The adding, counting up from the left number by as many beads as were pulled, on the other line. */
function count(s: S, p: { r: number; i: number; key: string }): Svgx {
  const c = s.made[p.key]!, a = value(s, p.r - 1, p.i), m = at(p.r, p.i);
  if (a === undefined) return <g id={`count${p.key}`} />;
  const other: Way = c.way === "under" ? "over" : "under";
  return (
    <g id={`count${p.key}`} transform={translate(m.x + ARRIVE, m.y + LINE[other])} pointerEvents="none">
      <rect transform={translate(-15, -12)} width={30} height={24} rx={12} fill={C.ink} />
      <text transform={translate(0, 6)} textAnchor="middle" fontSize={17} fontWeight={700} fill={C.paper}>{String(a + Math.min(into(s, p.r), c.k))}</text>
    </g>);
}

function draw(s: S, ui: Ui): Svgx {
  return (
    <g>
      {s.top.map((d, i) => (
        <g id={`top${i}`} transform={translate(at(0, i).x - ST.w / 2, at(0, i).y - ST.h / 2)}>
          {d === undefined ? wanted({ x: 0, y: 0, ...ST }) : digit(d, ST)}
        </g>))}
      {places(s).map((p) => frame(s, ui, p))}
      {places(s).map((p) => (into(s, p.r) >= 0 && s.made[p.key] ? count(s, p) : null))}
      {places(s).map((p) => (s.made[p.key] ? <g id={`read${p.key}.${s.made[p.key]!.way}`} /> : null))}
    </g>);
}

/** The top row as given: a string of 2 to 5 digits, or `from` and `to` for one step. */
function start(g: Record<string, unknown>): S {
  const d = (v: unknown) => (v !== undefined && /^\d$/.test(String(v)) ? Number(v) : undefined);
  const top = typeof g.top === "string" && /^\d{2,5}$/.test(g.top) ? [...g.top].map(Number) : [d(g.from), d(g.to)];
  return { top, made: {} };
}

/** The digits carried into empty places, when the top row isn't given. */
function inlets(s: S): Inlet<S>[] {
  if (n(s) !== 2 || s.made["1.0"]) return [];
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
  skills: { "missing.1": "Pull beads out on one of the two lines between two numbers." },
  start,
  size: (s) => ({ w: width(s), h: height(s) }),
  draw,
  drops,
  // the beads pulled can be carried off as a number; each place reads as its amount, under the way taken, which is what
  // a problem asks of the table
  outlets: (s): Outlet[] => places(s).flatMap((p) => {
    const c = s.made[p.key];
    return c ? [...(c.k ? [{ piece: `beads${p.key}`, type: "number", value: String(c.k) }] : []), { piece: `read${p.key}.${c.way}`, type: "laid", value: String(c.k) }] : [];
  }),
  inlets,
  submitted: playOut,
  card: (s) => s.top.map((d) => d ?? "?").join(" "),
  samples: [{ top: "72" }, { top: "385" }, { top: "12486" }, { top: "00000" }, { top: "90909" }, { from: "4", to: "1" }, { from: "9" }],
};
