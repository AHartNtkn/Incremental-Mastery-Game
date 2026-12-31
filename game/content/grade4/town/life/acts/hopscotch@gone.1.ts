/** The squares on the Hopscotch Terrace (buildings/gone.1/terrace.py). One walks to the first pair, scuffing the pink
 *  square by the door away on the way there without noticing, and hops while a friend holds up fingers for the squares
 *  still to go. At the square before the gap they are stuck on one leg, wobbling, until the friend scrambles over and
 *  chalks it back, just before they topple. */
import { type Dot, type Solids, type V3 } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Face, Pose } from "../../../../../src/life/figure";
import { span, swing } from "../../../../../src/life/motion";

/** Where seat 0 stands in the building (building.json), which is this activity's middle. */
const AT = { x: 1.65, y: -1.45 };
const PER = 10 * Math.SQRT1_2, ROW = 1 / PER;
const X = (b: number) => b - AT.x, Y = (b: number) => b - AT.y;
/** The squares hopped, in the building's units: a pair, one, the pink one that goes, a pair, and two more. */
const SQUARES = [-1.9, -.8, .3, 1.4, 2.5, 3.6].map(X);
const SINGLE = [false, true, true, false, true, true];
const LINE = Y(-1.33), FRIEND = { x: .7, y: 1.35 };
/** Where the friend crouches to chalk, behind the gap. */
const KNEEL = { x: X(.65), y: Y(-.55) };

const LOOP = 336, OFF = 12, THERE = 48;
/** When each hop starts; 3 frames of crouch, 6 in the air. */
const HOPS = [62, 188, 212, 228, 244];
const LANDS = HOPS.map((a) => a + 9);
const STUCK = 84, SEEN = 94, RUN = 104, KNELT = 126, DRAW = 134, DRAWN = 182, HOME = 292, BACK = 314;

const part = (k: number, a: number, b: number) => Math.min(1, Math.max(0, span(k, a, b)));
const within = (k: number, a: number, b: number) => k >= a && k < b;
const mix = (a: number, b: number, t: number) => a + (b - a) * t;
const rest: Arm[] = [[-1, .12, .06, -.34], [1, .12, .06, -.34]];

// The pink square, pixel by pixel of the terrace's own picture (terrace.png): where its chalk is, in the building's
// canvas, and the slate that lies under it there. Seat 0's pixel in that canvas is (157, 118).
const SLATE = "#436156", SPECK = "#437454";
const chalk: [number, number][] = [];
for (let r = 113; r <= 120; r++) for (let c = 138; c <= 148; c++)
  if (r === 113 || r === 120 || c === 138 || c >= 147) chalk.push([c, r]);
const dot = (c: number, r: number, colour: string): Dot => [(c - 157 + .5) / 10, (118 - r - .5) * ROW, 0, colour];
/** How far round the square a pixel is, 0 to 1, from the top left, clockwise: the order it is chalked in. */
const round = (c: number, r: number) => ((Math.atan2((r - 116.5) / 3.5, (c - 143) / 5) + Math.PI * .8 + Math.PI * 2) % (Math.PI * 2)) / (Math.PI * 2);
/** The column the scuffing foot has reached: everything from there rightward is gone. */
const scuffed = (k: number) => {
  const x = AT.x + hopper(k).dx!;
  return k < OFF ? 999 : k >= THERE ? 0 : Math.round(140 + x * 10) - 1;
};
const drawn = (k: number) => part(k, DRAW, DRAWN);
function gap(_s: Solids, k: number): Dot[] {
  if (k >= DRAWN) return [];
  const from = scuffed(k), done = drawn(k);
  const out = chalk.filter(([c, r]) => c >= from && !(k >= DRAW && round(c, r) <= done)).map(([c, r]) => dot(c, r, c === 140 && r === 118 ? SPECK : SLATE));
  // What the foot left of it: a few smears.
  if (k < DRAW) for (const [c, r] of [[139, 118], [140, 117], [141, 117], [144, 114], [145, 114]]) if (c >= from) out.push(dot(c, r, "#8b7cac"));
  return out;
}

/** Takes away one of the legs the body has drawn and puts it up, bent: behind, seen from the side, or out to one side. */
const oneLeg = (s: Solids, p: Body) => {
  const black = "#38343f", q = p.face === 1 ? 1 : -1;
  const legs = s.list.filter((o) => o.colour === black && o.lo[2] < .05 && (o.kind === "cone" || (o.kind === "ball" && o.r === .13)));
  const side = (o: (typeof legs)[number]) => ((o.lo[0] + o.hi[0]) * p.rx + (o.lo[1] + o.hi[1]) * p.ry) * q;
  const gone = legs.filter((o) => side(o) > .05);
  if (!gone.length) return;
  s.list = s.list.filter((o) => !gone.includes(o));
  const sx = p.rx * q, sy = p.ry * q, out = p.face === 0 ? 1 : 0, back = p.face === 0 ? 0 : 1;
  for (let i = 0; i <= 8; i++) {
    const t = i / 8, a = .17 + out * .36 * t, b = -back * .55 * t;
    s.ball("black", sx * a + p.fx * b, sy * a + p.fy * b - .04, .58 - .22 * t, .085);
  }
  s.ball("black", sx * (.17 + out * .46) - p.fx * back * .62, sy * (.17 + out * .46) - p.fy * back * .62 - .04, .34, .14, .8);
};

/** A big gloved hand with so many fingers up, to be read from across the terrace: the fifth is the thumb, out to the side. */
const INK = "#2b2140", GLOVE = "#faf3e0";
const fingers = (at: V3, n: number): Dot[] => {
  const cells = new Set<string>(), add = (c: number, r: number) => cells.add(`${c},${r}`);
  // The palm, rounded at the wrist, and the four knuckles.
  for (let c = 0; c < 7; c++) for (let r = 0; r < 4; r++) if (r || (c > 0 && c < 6)) add(c, r);
  [4, 5, 5, 3].forEach((h, i) => { for (let r = 4; r < 4 + (i < n ? h : 1); r++) add(2 * i, r); });
  if (n === 5) for (const [c, r] of [[7, 1], [7, 2], [8, 2], [8, 3], [9, 3], [9, 4]]) add(c, r);
  const rim = new Set<string>();
  for (const key of cells) {
    const [c, r] = key.split(",").map(Number);
    for (const [a, b] of [[c - 1, r], [c + 1, r], [c, r + 1], [c, r - 1]]) if (!cells.has(`${a},${b}`)) rim.add(`${a},${b}`);
  }
  const put = (colour: string) => (key: string): Dot => {
    const [c, r] = key.split(",").map(Number);
    return [at[0] + (c - 5) / 10, at[1], at[2] + (r - 1) * ROW, colour];
  };
  return [...[...rim].map(put(INK)), ...[...cells].map(put(GLOVE))];
};

function hopper(k: number): Pose {
  if (k < OFF) return { arms: rest, blink: within(k, 5, 7) };
  if (k < THERE) {   // back to the start, dragging a foot over the pink square without a look down
    const u = span(k, OFF, THERE);
    return { dx: mix(0, SQUARES[0], u), dy: LINE * part(k, OFF, OFF + 8), face: 3, step: Math.floor(k / 3) % 4, arms: rest };
  }
  const at = (i: number): Pose => ({ dx: SQUARES[i], dy: LINE, face: 1 });
  const stand = (i: number): Pose => ({ ...at(i), arms: [[-1, .34, 0, -.08], [1, .34, 0, -.08]], hold: SINGLE[i] ? (s, p) => oneLeg(s, p) : undefined });
  if (k >= HOME) {
    if (k >= BACK) return { arms: rest, blink: within(k, 322, 324) };
    return { dx: mix(SQUARES[5], 0, swing(span(k, HOME, BACK))), dy: LINE * (1 - part(k, BACK - 8, BACK)), face: 3, step: Math.floor(k / 3) % 4, arms: rest };
  }
  if (k >= LANDS[4] + 6) return { ...at(5), face: 0, hop: .2 * Math.abs(Math.sin((k - LANDS[4] - 6) * Math.PI / 10)), blink: true, arms: [[-1, .32, 0, .38], [1, .32, 0, .38]] };
  for (let h = 0; h < HOPS.length; h++) {
    const a = HOPS[h], t = k - a;
    if (t < 0 || t >= 13) continue;
    if (t < 3) return { ...stand(h), hop: -.05 * (t + 1) };
    if (t < 9) {
      const u = (t - 2) / 7, air = Math.sin(Math.PI * u);
      return { ...at(h), dx: mix(SQUARES[h], SQUARES[h + 1], swing(u)), hop: .5 * air, arms: [[-1, .4, 0, .05 + .2 * air], [1, .4, 0, .05 + .2 * air]] };
    }
    return { ...stand(h + 1), hop: t < 11 ? -.12 : 0 };
  }
  if (k < HOPS[0]) return { ...at(0), arms: rest, blink: within(k, 54, 56) };
  if (h0(k) === 1 && within(k, STUCK, HOPS[1])) {
    // Ready to go, and nowhere to go: tipping forward, then round to us, waving for balance.
    if (k < STUCK + 10) {
      const u = Math.sin(Math.PI * part(k, STUCK, STUCK + 10));
      return { ...stand(1), dx: SQUARES[1] + .25 * u, arms: [[-1, .1, -.45, .1 + .3 * u], [1, .1, -.3, .1 + .3 * u]] };
    }
    const t = k - STUCK - 10, more = .65 + .35 * part(k, 140, 176), s = Math.sin(t * Math.PI / 11) * more;
    return {
      ...at(1), face: 0, lean: .15 * s, dx: SQUARES[1] + .2 * s,
      arms: [[-1, .42, 0, .04 + .4 * s], [1, .42, 0, .04 - .4 * s]],
      // A bead of sweat, leaping off and falling.
      hold: (s2, p) => {
        oneLeg(s2, p);
        const u = (t % 24) / 14, z = (p.eyeline ?? 1.2) + .42 - .6 * u * u, x = .55 + .2 * u;
        if (u > 1) return [];
        return [[x, -.4, z + 2 * ROW, "#5596c4"], [x, -.4, z + ROW, "#b0d3db"], [x - .1, -.4, z, "#5596c4"], [x, -.4, z, "#faf3e0"], [x + .1, -.4, z, "#5596c4"], [x, -.4, z - ROW, "#5596c4"]];
      },
    };
  }
  return stand(h0(k));
}
/** Which square the hopper has come to. */
const h0 = (k: number) => LANDS.filter((l) => k >= l).length;

/** Squares still to go. */
const left = (k: number) => 5 - h0(k);
/** Holding the count up on the side toward the squares. */
const counting = (k: number, extra: Pose = {}): Pose => ({
  arms: [[-1, .5, .1, .22], [1, .12, .06, -.34]],
  hold: (_s, _p, hands) => fingers(hands[0], left(k)),
  // A little bob as a finger goes down.
  hop: LANDS.some((l) => within(k, l, l + 4)) ? .1 : 0,
  blink: within(k, 40, 42) || within(k, 222, 224), ...extra,
});

function friend(k: number): Pose {
  const to = { dx: KNEEL.x - FRIEND.x, dy: KNEEL.y - FRIEND.y };
  if (k < THERE + 2) return { arms: rest, blink: within(k, 26, 28) };
  if (k < SEEN) return counting(k);
  if (k < RUN) return counting(k, { hop: .3 * Math.sin(Math.PI * part(k, SEEN, RUN - 2)), face: 3 });
  if (k < KNELT) {
    const u = swing(span(k, RUN, KNELT)), s = Math.floor(k / 2) % 4;
    return { dx: to.dx * u, dy: to.dy * u, face: 3, step: s, hop: s % 2 ? .12 : 0, arms: [[-1, .1, .35, -.15], [1, .1, -.3, -.15]] };
  }
  if (k < DRAWN + 4) {   // down, and round the square with the chalk
    const down = swing(part(k, KNELT, DRAW)), at = -Math.PI * .8 + Math.PI * 2 * drawn(k), sway = .12 * Math.cos(at) * down;
    return { ...to, dx: to.dx + sway, sunk: .34 * down, arms: [[-1, .06 - sway, .42, -.32 * down], [1, .2, .1, -.1]] };
  }
  if (k < 208) {   // out of the way, and back to counting
    const u = swing(span(k, DRAWN + 4, 208));
    return { dx: to.dx * (1 - u), dy: to.dy * (1 - u), face: k < 206 ? 1 : 0, step: Math.floor(k / 3) % 4, arms: rest };
  }
  if (k < LANDS[4]) return counting(k);
  if (k < HOME) return { face: 0, hop: .2 * Math.abs(Math.sin((k - LANDS[4]) * Math.PI / 9)), blink: true, arms: [[-1, .32, 0, .38], [1, .32, 0, .38]] };
  return { arms: rest, blink: within(k, 304, 306) };
}

/** The pink chalk on the line being drawn, up to the friend's hand; and the dust the scuffing foot raises. */
const tip = (k: number) => {
  const at = -Math.PI * .8 + Math.PI * 2 * drawn(k);
  return { c: 143 + 5 * Math.cos(at), r: 116.5 + 3.5 * Math.sin(at) };
};
function stick(_s: Solids, k: number): Dot[] {
  if (!within(k, DRAW, DRAWN)) return [];
  const { c, r } = tip(k), out: Dot[] = [];
  for (let i = 0; i < 6; i++) {
    const px = Math.round(c + (146.5 - c) * i / 7), py = Math.round(r) - i;
    const put = (a: number, colour: string): Dot => [(a - 143 + .5) / 10, (116.5 - py) * ROW, 0, colour];
    out.push(put(px - 1, INK), put(px, i ? "#eeada4" : GLOVE), put(px + 1, i ? "#d89898" : GLOVE), put(px + 2, INK));
  }
  return out;
}
function dust(_s: Solids, k: number): Dot[] {
  const out: Dot[] = [];
  for (let born = 20; born <= 32; born += 4) {
    const age = k - born;
    if (age < 0 || age >= 9) continue;
    const x = (scuffed(born) - 143) / 10;
    for (const [a, b] of [[-.1, 1], [.2, 2], [.4, 0]]) out.push([x + a + .02 * age, 0, (b + age / 3) * ROW, age < 5 ? GLOVE : "#c8c1c8"]);
  }
  return out;
}

export default {
  loop: LOOP,
  when: ["recess", "clubs"],
  seats: [{ x: 0, y: 0, face: 1 }, { ...FRIEND, face: 0 }],
  least: 2,
  pose: (seat: number, k: number) => (seat === 0 ? hopper(k) : friend(k)),
  flat: [gap],
  stand: [
    // Both about the middle of the pink square, canvas pixel (143, 116.5).
    { x: X(.3), y: Y(-1.3), draw: stick },
    { x: X(.3), y: Y(-1.3) - .2, draw: dust },
  ],
} satisfies Act;
