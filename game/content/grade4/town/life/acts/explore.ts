/** Exploring: one tiptoes after a ladybug, a big magnifying glass held out over it, and stops with a foot in the air when
 *  it stops. It flies up and lands on the explorer's own head, who looks about for it, until it flies down again to where
 *  it began and the explorer creeps round behind it to start over. Company has seen where it went, and points.
 *
 *  Heads are at different heights, so the explorer draws the ladybug on and just above its own (in `hold`, from its own
 *  solids) and the ladybug is a thing of its own on the ground and on its way up and down. The two meet at MEET above the
 *  explorer, so it never jumps. Everything is placed on whole pixels, so that the glass stays over what it looks at. */
import { draw, type Dot, type Solids } from "../../../../../src/life/draw";
import { THING, type Act, type Face, type Hold, type Pose, type Thing } from "../../../../../src/life/figure";
import { smooth, span, swing } from "../../../../../src/life/motion";
import { C45, line, px, round, spot, stamp, type Spot } from "../../../../../src/life/pixels";

const LOOP = 96;
/** A pixel of depth, in units. */
const DEEP = 1 / (10 * C45);
/** The explorer's own seat, in pixels right of and up from the middle. */
const HOME: Spot = [-21, -2];
/** Where the glass is from the explorer's feet: so far ahead, so high. */
const AHEAD = 15, LOW = 2;
const FAR = 15;   // how far the ladybug crawls
const UP = 48, OVER = 60, LAND = 64, LEAVE = 76, DOWN = 80, BACK = 91;   // the flight
const MEET = 28;

// ---- the crawl: it goes, stops, goes, stops, goes
const GOES: [number, number, number][] = [[2, 14, 6], [22, 34, 6], [40, 46, 3]];   // from, to, pixels
const going = (k: number) => GOES.find(([a, b]) => a <= k && k < b);
const crawled = (k: number) => GOES.reduce((d, [a, b, n]) => d + n * Math.min(1, Math.max(0, span(k, a, b))), 0);
const winding = (d: number) => round(2 * Math.sin(2 * Math.PI * d / FAR));
/** The ladybug on the ground: column and row. */
const crawl = (d: number): Spot => [HOME[0] + AHEAD + round(d), HOME[1] + winding(d)];
const START = crawl(0), END = crawl(FAR);

/** The explorer's feet, in pixels from its seat. It moves a tiptoe at a time, then creeps back round behind. */
function feet(k: number): Spot {
  if (k < 82) {
    const g = going(k), d = round(crawled(g ? g[0] + 4 * Math.floor((k - g[0]) / 4) + 2 : k));
    return [d, winding(d)];
  }
  const u = span(k, 82, 94);
  return [round(FAR * (1 - swing(u))), round(6 * Math.sin(Math.PI * Math.min(1, Math.max(0, u))))];
}

// ---- the ladybug: as it is, and as the glass shows it
const RED = { r: "#d9483f", l: "#f4885f", d: "#9e3443", k: "#2b2140", w: "#faf3e0", g: "#8d7165" };
const SMALL = [".rr.k",
               "lkrkk",
               "rrdkk",
               "k.k.."];
const SMALL_STEP = [".rr.k",
                    "lkrkk",
                    "rrdkk",
                    ".k.k."];
const BIG = ["......k.k",
             "..rrr..k.",
             ".rlrrrkk.",
             "rlrkrrkwk",
             "rrrrrrkkk",
             "rkrrkrkk.",
             ".ddddddd.",
             "..k..k..k"];
const FLY = [[".w.w.", "wwrww", ".rkrk", "..k.."], [".....", ".wrwk", "wrkrk", "..k.."]];

/** The pixels of a thing of the upgrade's own, from its middle. */
function likeness(thing: Thing, k: number): [number, number, string][] {
  const p = draw((s) => thing(s, 0, 0, 0, k), THING.w, THING.h, THING.foot), m: [number, number, string][] = [];
  for (let j = 0; j < p.h; j++) for (let i = 0; i < p.w; i++) {
    const at = (j * p.w + i) * 4;
    if (p.data[at + 3] === 255) m.push([i - p.left, p.foot - 1 - j, "#" + [0, 1, 2].map((c) => p.data[at + c].toString(16).padStart(2, "0")).join("")]);
  }
  return m;
}

/** What is followed, its middle at column c, its foot at row r. */
function itself(s: Solids, c: number, r: number, k: number, thing?: Thing, flying = false, walking = false, ground = r): Dot[] {
  // A thing of the upgrade's own stands where it is, so that its shadow falls on the ground beneath it.
  if (thing) return thing(s, c / 10, ground * DEEP, (r - ground) * DEEP, k) ?? [];
  const art = flying ? FLY[Math.floor(k / 2) % 2] : walking && Math.floor(k / 2) % 2 ? SMALL_STEP : SMALL;
  return stamp(art, RED, c - 2, r + 3);
}

/** A round glass about (cx, cy), with what lies (ox, oy) from its middle seen twice as big. */
function glass(cx: number, cy: number, ox: number, oy: number, k: number, thing?: Thing): Dot[] {
  const seen = new Map<string, string>();
  if (thing) {
    const like = likeness(thing, k), top = Math.max(...like.map((q) => q[1])), foot = Math.min(...like.map((q) => q[1]));
    const mid = Math.floor((top + foot + 1) / 2);
    for (const [c, r, colour] of like) for (const i of [0, 1]) for (const j of [0, 1]) seen.set(`${2 * (ox + c) + i},${2 * (oy + r - mid) + j}`, colour);
  } else {
    BIG.forEach((row, j) => [...row].forEach((ch, i) => { if (ch !== ".") seen.set(`${2 * ox + i - 4},${2 * oy + 3 - j}`, RED[ch as keyof typeof RED]); }));
  }
  const m: Dot[] = [];
  for (let i = -7; i <= 7; i++) for (let j = -7; j <= 7; j++) {
    const q = Math.hypot(i, j);
    if (q > 6.2) continue;
    let colour: string;
    if (q > 5.1) colour = j - i > 3 ? "#f9cc69" : j - i < -3 ? "#8b5846" : "#d57c47";
    // Behind what it shows: pale glass, two slanting gleams, and shade round the lower right.
    else colour = seen.get(`${i},${j}`) ?? ((j - i === 5 || (j - i === 2 && Math.abs(i + j) < 3)) && q < 4.6 ? "#faf3e0" : q > 3.8 && j - i < -3 ? "#7bb4e0" : "#b0d3db");
    m.push(px(cx + i, cy + j, colour));
  }
  return m;
}

// ---- the explorer
/** Which way it looks. */
function facing(k: number): Face {
  if (k < 66) return 1;
  if (k < 70) return 3;
  if (k < 72) return 0;
  if (k < 76) return 1;
  if (k < 82) return 0;
  return k < 93 ? 3 : k < 94 ? 0 : 1;
}
/** How far the glass is held out over the ground: 1 looking, 0 drawn back. */
const held = (k: number) => (k < 48 ? 1 : 1 - smooth(span(k, 60, 66)) + smooth(span(k, 93, 96)));

/** Where the middle of the ladybug is on the explorer's head, from its solids. */
function crown(s: Solids): Spot {
  const top = s.list.reduce((a, q) => (q.hi[2] > a.hi[2] ? q : a));
  return spot([(top.lo[0] + top.hi[0]) / 2, (top.lo[1] + top.hi[1]) / 2, top.hi[2]]);
}

const hand = (k: number, thing?: Thing): Hold => (s, p, hands) => {
  const head = crown(s), hop = lift(k), [fx, fy] = feet(k), m: Dot[] = [];
  // Its near hand holds the glass, low and ahead; drawn back, it hangs beside it.
  const h = spot([hands[0][0], hands[0][1], hands[0][2] + hop]), u = held(k), side = p.rx * (p.face === 3 ? 1 : -1);
  const away: Spot = [h[0] + (p.fx ? 8 * p.fx : 9 * side), h[1]], over: Spot = [AHEAD, LOW];
  const cx = round(away[0] + (over[0] - away[0]) * u), cy = round(away[1] + (over[1] - away[1]) * u);
  const back = Math.hypot(h[0] - cx, h[1] - cy) || 1;
  const rim: Spot = [round(cx + 5.5 * (h[0] - cx) / back), round(cy + 5.5 * (h[1] - cy) / back)];
  for (const [c, r] of line(h, rim)) m.push(px(c, r, "#8b5846"), px(c, r - 1, "#4e2c2f"));
  // Where the ladybug is from the middle of the glass, while it is on the ground under it.
  const bug = k < UP ? crawl(crawled(k)) : k >= DOWN + 10 ? START : undefined;
  const [ox, oy] = bug ? [bug[0] - HOME[0] - fx - cx, bug[1] + 2 - HOME[1] - fy - cy] : [99, 99];
  m.push(...glass(cx, cy, ox, oy, k, thing));
  m.push(px(h[0], h[1], "#38343f"), px(h[0], h[1] - 1, "#38343f"));
  // On its head, or just coming or going.
  if (OVER <= k && k < DOWN) {
    const t = k < LAND ? 1 - swing(span(k, OVER, LAND)) : swing(span(k, LEAVE, DOWN));
    const c = round(head[0] * (1 - t)), r = round(head[1] + (MEET - head[1]) * t);
    m.push(...itself(s, c, r, k, thing, k < LAND || k >= LEAVE));
  }
  // All of it was placed where it is to be seen: the hop that follows is taken off beforehand.
  return m.map(([a, b, c, d]): Dot => [a, b, c - hop, d]);
};

/** Bent low to look, upright once it has lost it. Whole pixels. */
const lift = (k: number) => -DEEP * round(held(k));

function explorer(k: number, thing?: Thing): Pose {
  const [fx, fy] = feet(k), face = facing(k), near = face === 3 ? 1 : -1, g = going(k);
  let step: number | undefined;
  if (g) step = [3, 0, 1, 0][Math.floor((k - g[0]) / 2) % 4];
  else if (k < UP + 12) step = k < 2 ? undefined : 3;   // stopped short, a foot in the air
  else if (82 <= k && k < 93) step = [1, 0, 3, 0][Math.floor((k - 82) / 2) % 4];
  const u = held(k);
  return {
    face, dx: fx / 10, dy: fy * DEEP, step, hop: lift(k),
    blink: [18, 19, 62, 63, 65, 79, 80].includes(k),
    arms: [[near, .05, .2, -.14 - .06 * u], [near === 1 ? -1 : 1, .14, -.12 * u, -.3 + .06 * u]],
    hold: hand(k, thing),
  };
}

// ---- company: it saw where it went
function pointer(k: number): Pose {
  // Down along the ground after it, up at the explorer's head, and down again after it.
  const up = smooth(span(k, 50, 62)) - smooth(span(k, 78, 90));
  const eager = 66 <= k && k < 78 ? Math.sin(Math.PI * (k - 66) / 6) ** 2 : 0;
  return {
    hop: .14 * eager, lean: .04 * Math.sin(2 * Math.PI * k / 48),
    blink: [30, 31, 74, 75].includes(k),
    // Out to its side, clear of its face.
    arms: [[-1, .5 - .08 * up, .05, -.22 + .46 * up + .06 * eager], [1, .08, .05, -.34]],
  };
}

// ---- the ladybug on its own
/** Where it is when it is a thing of its own: column, row, and whether flying. */
function loose(k: number): [number, number, boolean] | undefined {
  if (k < UP) return [...crawl(crawled(k)), false];
  if (k >= DOWN + 10) return [...START, false];
  if (k >= OVER && k < DOWN) return;
  const rising = k < OVER, t = rising ? span(k, UP, OVER) : span(k, DOWN, DOWN + 10), u = swing(t);
  const [dx, dy] = feet(rising ? OVER : DOWN - 1), meet: Spot = [HOME[0] + dx, HOME[1] + dy + MEET];
  const [from, to] = rising ? [END, meet] : [meet, START];
  // A small loop on the way.
  const turn = 2 * Math.PI * u, size = rising ? 4 : 3;
  return [round(from[0] + (to[0] - from[0]) * u + size * Math.sin(turn)), round(from[1] + (to[1] - from[1]) * u + size * (1 - Math.cos(turn))), true];
}
/** Behind the explorer while the glass is over it, so that the glass covers it; else in front of all. */
const order = (k: number) => (k < UP || k >= 94 ? HOME[1] + feet(k)[1] + 1 : -30);

export default {
  loop: LOOP,
  when: ["morning", "clubs"],
  seats: [{ x: HOME[0] / 10, y: HOME[1] * DEEP, face: 1 }, { x: 2.3, y: 5 * DEEP, face: 0 }],
  least: 1,
  pose: (i, k, thing) => (i === 0 ? explorer(k, thing) : pointer(k)),
  stand: [{
    x: 0, y: (k) => order(k) * DEEP,
    draw: (s, k, thing) => {
      const at = loose(k);
      if (!at) return [];
      const [c, r, flying] = at;
      return itself(s, c, r - order(k), k, thing, flying, !!going(k), (flying ? HOME[1] : r) - order(k));
    },
  }],
} satisfies Act;
