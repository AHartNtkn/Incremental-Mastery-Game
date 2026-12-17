// The component of `time_before` (grade 4): the time that long before a given time. Notes 163 (the tests) and 169
// (the framework).
//
// The method (the skill's rule `subtract`): take a length of time, or part of it, from a time; the time on the
// clock that long before: an hour making 60 minutes, and the clock going back past 12 (a.m. turning to p.m. and
// back).
//
// The picture: one clock and the length of time, as two linked views of one piece of work.
//   The clock: a dial with its hour numbers and its minutes numbered by fives, an hour hand, a minute hand, and
//   a two-sided "a.m. | p.m." switch under it. It starts showing the given time. Each hand has a knob at its tip
//   and each is turned on its own: the minute hand to any minute, the hour hand to any hour, the switch to either
//   side. They are not geared to each other as to what they say: the hour hand sits, as a real one does, a little
//   further round the more minutes the minute hand shows, and that is all.
//   The length: a tape cut into the pieces its words name, "1 hour" and "50 minutes" for 1 hour 50 minutes, each a
//   chunk the player can lift.
//   The work, down the right: the given time as a small clock; for each chunk the player has taken off, the chunk
//   and, under it, a small clock showing the hands as they stood when it was taken off.
//
// Own step, several drops (framework `part`, then `own`): `tb.subtract`
//   The player works out what time it is that much earlier than the clock now shows and turns the clock to it: the
//   hour hand, the minute hand and the switch, as many of them as that takes (each drop a `part`). Then the chunk
//   that was taken off goes down to the work (the drop that finishes the step, `own`): inputs [the time before the
//   step, the chunk's words], result the time the clock then shows. The player supplies the whole of the result:
//   the minutes (the hour borrowed or not), the hour and the side of noon or midnight. None of it comes from a
//   place the screen offers as an answer: the dial's ticks are the clock's, the same for every time; no place,
//   mark or snap is chosen by the given, and while a knob is held the other pieces stay as they were. The chunk
//   is whichever part of the length the player takes off (any chunk, in any order, once); taking it off with the
//   clock unmoved leaves the clock as it was, and it is recorded so.
//
// What the component does by itself, each predictable at a glance and none working anything out: the clock starts
// at the given time and the chain of work starts with a small copy of it; a knob snaps to the nearest tick or hour
// number while held and stays where it is let go; the hour hand rides a little round with the minutes, as on any
// clock; a chunk let go over the work goes into the next place there and leaves its place on the tape; a small
// clock appears under it showing the big clock's hands as they are (a picture of the hands, not a reading of them).
// Nothing is read off the clock into numbers: no digital time is shown, and the player reads the dial.
import type { ReactElement } from "react";
import type { Draggable } from "dragology";
import { translate } from "dragology";
import { begin, own, part, shows, type ComponentDef, type ComponentState, type Givens } from "../framework";

export type Clock = { h: number; m: number; ap: "a" | "p" };
export type Chunk = { id: string; text: string };
export type TimeState = ComponentState & {
  /** The given time and length, as written. */
  t: string;
  d: string;
  /** The time the clock was started at. */
  t0: Clock;
  /** What the clock shows now. */
  h: number;
  m: number;
  ap: "a" | "p";
  chunks: Chunk[];
  /** The chunks taken off, in order, each with the hands as they stood when it was taken off. */
  done: (Chunk & Clock)[];
  /** The id of the piece the last drop moved. */
  piece?: string;
  /** In a preview of a drop only: where the chunk being dragged would be drawn. */
  g?: { id: string; x: number; y: number };
};

export const SUBTRACT = "tb.subtract";

/** Whether a step on these values is the base's, read from the base list's words: never. `time_in_minutes` takes a
 *  clock and gives its time, or takes two times and gives the interval between them; nothing in the list takes a
 *  time and a length and gives the time that long before, whatever the values. The hour making 60 minutes and the
 *  subtraction of minutes are inside the step, as the base's arithmetic the player brings to it. */
export function isBase(_rule: string, _inputs: unknown[]): boolean {
  return false;
}

// ---- times as written -----------------------------------------------------------------------------------------
const pad = (m: number) => (m < 10 ? `0${m}` : String(m));
/** A clock's time written as the skill writes times: "3:15 p.m.". */
export const clockText = (c: Clock): string => `${c.h}:${pad(c.m)} ${c.ap}.m.`;
export function parseTime(s: string): Clock {
  const r = /(\d{1,2}):(\d{2})\s*([ap])/i.exec(s);
  if (!r) return { h: 12, m: 0, ap: "p" };
  return { h: Number(r[1]), m: Number(r[2]), ap: r[3].toLowerCase() as "a" | "p" };
}
/** The chunks of a length as it is written: each number with its unit; a length that has none is one chunk. */
export function chunksOf(d: string): Chunk[] {
  const found = [...d.matchAll(/\d+\s*(?:hours?|hrs?|h|minutes?|mins?|m)\b/gi)].map((m) => m[0]);
  return (found.length ? found : [d]).map((text, i) => ({ id: `c${i}`, text }));
}

// ---- the start ------------------------------------------------------------------------------------------------
function start(g: Givens): TimeState {
  const t = String(g.t), d = String(g.d), c = parseTime(t);
  return begin("time_before", { t, d, t0: c, ...c, chunks: chunksOf(d), done: [] as (Chunk & Clock)[] });
}

// ---- what each drop leads to (every target state is built with `part` or `own`) -------------------------------
const clockOf = (s: TimeState): Clock => ({ h: s.h, m: s.m, ap: s.ap });
/** The minute hand let go at minute m. */
export const minuteDrop = (s: TimeState, m: number): TimeState => part(s, SUBTRACT, { m, piece: "min-knob" });
/** The hour hand let go at hour h (1 to 12). */
export const hourDrop = (s: TimeState, h: number): TimeState => part(s, SUBTRACT, { h, piece: "hour-knob" });
/** The switch let go on side ap. */
export const sideDrop = (s: TimeState, ap: "a" | "p"): TimeState => part(s, SUBTRACT, { ap, piece: "ap-knob" });
/** The time before the step being made: the clock as the last chunk was taken off, or as it was started. */
export const before = (s: TimeState): Clock => (s.done.length ? s.done[s.done.length - 1] : s.t0);
/** A chunk taken off: the step finished, its result what the clock now shows. */
export function takeOff(s: TimeState, id: string): TimeState {
  const c = s.chunks.find((x) => x.id === id)!;
  const prev = s.done.length ? clockText(before(s)) : s.t;
  return own(s, SUBTRACT, [prev, c.text], clockText(clockOf(s)), { chunks: s.chunks.filter((x) => x.id !== id), done: [...s.done, { ...c, ...clockOf(s) }], piece: `chunk-${id}` });
}
export const setClock = (s: TimeState, c: Clock): TimeState => sideDrop(hourDrop(minuteDrop(s, c.m), c.h), c.ap);

const HOURS = Array.from({ length: 12 }, (_, i) => i + 1);
const MINUTES = Array.from({ length: 60 }, (_, i) => i);
const minuteDrops = (s: TimeState) => MINUTES.filter((m) => m !== s.m).map((m) => minuteDrop(s, m));
const hourDrops = (s: TimeState) => HOURS.filter((h) => h !== s.h).map((h) => hourDrop(s, h));
const sideDrops = (s: TimeState) => [sideDrop(s, s.ap === "a" ? "p" : "a")];
const chunkDrops = (s: TimeState, id: string) => [takeOff(s, id)];
function moves(s: TimeState): TimeState[] {
  return [...minuteDrops(s), ...hourDrops(s), ...sideDrops(s), ...s.chunks.flatMap((c) => chunkDrops(s, c.id))];
}
const dragged = (to: TimeState): string => to.piece as string;

/** The time the result is, once the player has done anything. */
const resultOf = (s: TimeState): string | undefined => (s.steps.some((r) => r.kind === "own" || r.kind === "part") ? clockText(clockOf(s)) : undefined);

// ---- layout ---------------------------------------------------------------------------------------------------
const CX = 262, CY = 285, R = 200;
const HOUR_LEN = 105, MIN_LEN = 176;
const ZONE = { x: 520, y: 176, w: 366, h: 410 };
const rows = (s: TimeState) => s.chunks.length + s.done.length + 1;
const spacing = (s: TimeState) => Math.min(112, (ZONE.h - 16) / rows(s));
const rowY = (s: TimeState, i: number) => ZONE.y + 8 + spacing(s) * (i + 0.5);
const THUMB_X = 584;
const chunkW = (s: TimeState) => Math.min(150, (340 - 10 * (rows(s) - 2)) / Math.max(1, s.chunks.length + s.done.length));
const CHUNK_H = 52;
const polar = (cx: number, cy: number, r: number, deg: number) => ({ x: cx + r * Math.sin((deg * Math.PI) / 180), y: cy - r * Math.cos((deg * Math.PI) / 180) });
const hourDeg = (c: Clock) => ((c.h % 12) + c.m / 60) * 30;
const minDeg = (c: Clock) => c.m * 6;

// ---- drawing --------------------------------------------------------------------------------------------------
const COL = { ink: "#0f172a", muted: "#64748b", line: "#94a3b8", faint: "#cbd5e1", zone: "#f8fafc", min: "#2563eb", chunk: "#fde68a", chunkLine: "#b45309", face: "#ffffff" };

function miniClock(c: Clock, r: number, id: string): ReactElement {
  const ticks = Array.from({ length: 12 }, (_, i) => {
    const a = polar(0, 0, r * 0.82, i * 30), b = polar(0, 0, r * 0.95, i * 30);
    return <line x1={a.x} y1={a.y} x2={b.x} y2={b.y} stroke={COL.muted} strokeWidth={Math.max(1, r / 20)} />;
  });
  const h = polar(0, 0, r * 0.5, hourDeg(c)), m = polar(0, 0, r * 0.78, minDeg(c));
  return (
    <g id={id}>
      <circle r={r} fill={COL.face} stroke={COL.ink} strokeWidth={Math.max(1.5, r / 14)} />
      {ticks}
      <line x1={0} y1={0} x2={h.x} y2={h.y} stroke={COL.ink} strokeWidth={Math.max(2, r / 7)} strokeLinecap="round" />
      <line x1={0} y1={0} x2={m.x} y2={m.y} stroke={COL.min} strokeWidth={Math.max(1.5, r / 11)} strokeLinecap="round" />
      <text transform={translate(0, r + 17)} textAnchor="middle" fontSize={15} fill={COL.muted}>{c.ap}.m.</text>
    </g>
  );
}

const draggable: Draggable<TimeState> = (props) => {
  const { state: s, d, draggedId } = props;
  const z = (id: string) => (draggedId === id ? "/1" : false);
  const els: ReactElement[] = [];
  const here = clockOf(s);

  // the given time, unless a caller already shows it
  if (shows(s, "t")) els.push(
    <g id="card-t" transform={translate(20, 8)}>
      <rect width={150} height={44} rx={10} fill="#ffffff" stroke={COL.ink} strokeWidth={2} />
      <text transform={translate(75, 31)} textAnchor="middle" fontSize={24} fontFamily="monospace" fill={COL.ink}>{s.t}</text>
    </g>,
  );

  // the dial
  const dial: ReactElement[] = [];
  for (let i = 0; i < 60; i++) {
    const big = i % 5 === 0, a = polar(CX, CY, R - (big ? 18 : 10), i * 6), b = polar(CX, CY, R, i * 6);
    dial.push(<line x1={a.x} y1={a.y} x2={b.x} y2={b.y} stroke={COL.ink} strokeWidth={big ? 3 : 1.5} />);
  }
  for (let i = 1; i <= 12; i++) {
    const p = polar(CX, CY, R - 56, i * 30), q = polar(CX, CY, R + 20, i * 30);
    dial.push(
      <text transform={translate(p.x, p.y + 10)} textAnchor="middle" fontSize={30} fontFamily="monospace" fill={COL.ink}>{i}</text>,
      <text transform={translate(q.x, q.y + 5)} textAnchor="middle" fontSize={14} fill={COL.muted}>{i * 5 === 60 ? 0 : i * 5}</text>,
    );
  }
  els.push(<g id="dial"><circle transform={translate(CX, CY)} r={R} fill={COL.face} stroke={COL.ink} strokeWidth={4} />{dial}</g>);

  // the hands
  const hd = polar(CX, CY, HOUR_LEN, hourDeg(here)), md = polar(CX, CY, MIN_LEN, minDeg(here));
  const tailH = polar(CX, CY, -18, hourDeg(here)), tailM = polar(CX, CY, -26, minDeg(here));
  els.push(
    <g id="hour-hand"><line x1={tailH.x} y1={tailH.y} x2={hd.x} y2={hd.y} stroke={COL.ink} strokeWidth={10} strokeLinecap="round" /></g>,
    <g id="min-hand"><line x1={tailM.x} y1={tailM.y} x2={md.x} y2={md.y} stroke={COL.min} strokeWidth={5} strokeLinecap="round" /></g>,
    <g id="hub"><circle transform={translate(CX, CY)} r={9} fill={COL.ink} /></g>,
  );
  const knob = (id: string, p: { x: number; y: number }, r: number, fill: string, drops: TimeState[]): ReactElement => (
    <g id={id} transform={translate(p.x, p.y)} dragologyZIndex={z(id)} dragologyOnDrag={(() => d.closest([...drops, s])) as never} style={{ cursor: "grab" }}>
      <circle r={r + 12} fill="#ffffff" fillOpacity={0.01} />
      <circle r={r} fill={fill} stroke={COL.ink} strokeWidth={2.5} />
      <circle r={r / 3} fill="#ffffff" />
    </g>
  );
  els.push(knob("hour-knob", hd, 14, COL.ink, hourDrops(s)), knob("min-knob", md, 11, COL.min, minuteDrops(s)));

  // the a.m. | p.m. switch
  const SW = { x: CX - 80, y: CY + R + 36, w: 160, h: 40 };
  const sideX = (ap: "a" | "p") => SW.x + (ap === "a" ? 40 : 120);
  els.push(
    <g id="switch" transform={translate(SW.x, SW.y)}>
      <rect width={SW.w} height={SW.h} rx={20} fill={COL.zone} stroke={COL.line} strokeWidth={2} />
      <text transform={translate(40, 27)} textAnchor="middle" fontSize={19} fill={COL.muted}>a.m.</text>
      <text transform={translate(120, 27)} textAnchor="middle" fontSize={19} fill={COL.muted}>p.m.</text>
    </g>,
    <g id="ap-knob" transform={translate(sideX(s.ap), SW.y + SW.h / 2)} dragologyZIndex={z("ap-knob")} dragologyOnDrag={(() => d.closest([...sideDrops(s), s])) as never} style={{ cursor: "grab" }}>
      <rect transform={translate(-36, -20)} width={72} height={40} rx={20} fill="#ffffff" fillOpacity={0.01} />
      <rect transform={translate(-34, -17)} width={68} height={34} rx={17} fill={COL.ink} />
      <text transform={translate(0, 7)} textAnchor="middle" fontSize={19} fill="#ffffff">{s.ap}.m.</text>
    </g>,
  );

  // the work: the given time as a small clock, then each chunk taken off with the hands as they were
  const r = Math.min(40, spacing(s) * 0.4), cw = chunkW(s);
  els.push(
    <g id="work" transform={translate(ZONE.x, ZONE.y)}>
      <rect width={ZONE.w} height={ZONE.h} rx={12} fill={COL.zone} stroke={COL.line} strokeWidth={1.5} strokeDasharray="8 6" />
    </g>,
    <g id="thumb-0" transform={translate(THUMB_X, rowY(s, 0))}>{miniClock(s.t0, r, "thumb-0-face")}</g>,
  );
  const chunkEl = (c: Chunk, x: number, y: number): ReactElement => {
    const gone = s.done.some((q) => q.id === c.id);
    const at = s.g?.id === `chunk-${c.id}` ? { x: s.g.x - cw / 2, y: s.g.y - CHUNK_H / 2 } : { x, y };
    const drop = gone ? [] : chunkDrops(s, c.id).map((t) => ({ ...t, g: { id: `chunk-${c.id}`, x: ZONE.x + ZONE.w / 2 + 40, y: rowY(s, s.done.length + 1) } }));
    return (
      <g id={`chunk-${c.id}`} transform={translate(at.x, at.y)} dragologyZIndex={z(`chunk-${c.id}`)}
        dragologyOnDrag={(gone ? undefined : () => d.closest([...drop, s]).withFloating().whenFar(s, { gap: 160 }).onDrop((t: TimeState) => ({ ...t, g: undefined }))) as never} style={{ cursor: gone ? "default" : "grab" }}>
        <rect width={cw} height={CHUNK_H} rx={8} fill={COL.chunk} stroke={COL.chunkLine} strokeWidth={2} />
        <text transform={translate(cw / 2, CHUNK_H / 2 + 7)} textAnchor="middle" fontSize={20} fill={COL.ink}>{c.text}</text>
      </g>
    );
  };
  s.chunks.forEach((c, i) => els.push(chunkEl(c, ZONE.x + 12 + i * (cw + 10), 70)));
  s.done.forEach((c, i) => {
    const y = rowY(s, i + 1);
    els.push(
      <g id={`thumb-${i + 1}`} transform={translate(THUMB_X, y)}>{miniClock(c, r, `thumb-${i + 1}-face`)}</g>,
      chunkEl(c, THUMB_X + r + 36, y - CHUNK_H / 2),
    );
  });
  return <g>{els}</g>;
};

export const timeBefore: ComponentDef<TimeState> = {
  skill: "time_before",
  start,
  draggable,
  moves,
  dragged,
  result: resultOf,
  resultPieces: (s) => [{ id: "min-knob", value: s.m }, { id: "hour-knob", value: s.h }, { id: "ap-knob", value: s.ap }],
  size: { w: 900, h: 640 },
};
