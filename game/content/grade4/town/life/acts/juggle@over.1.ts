/** Juggling at the toss house (buildings/over.1). Two fat bean bags go round in high, soft arcs. A little bounce, "one
 *  more!", and the friend lobs in a third. Plop: it lands on the juggler's head like a flat cap. Nobody moves. Then they
 *  carry on with two, the third on their head and one leg out, as if that was the trick, and the friend claps. The cap
 *  slides slowly down over their eyes; both bags go up wild, and by luck land one in each hand. Ta-da, a bow to nobody,
 *  and they flip the cap back to the friend. */
import { MATERIALS, type Dot, type Solids, type V3 } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Pose } from "../../../../../src/life/figure";
import { mod, span, swing } from "../../../../../src/life/motion";
import { C45, px, spot, stamp, type Spot } from "../../../../../src/life/pixels";

const LOOP = 372;
/** A throw every TICK frames, each in the air for FLY. */
const TICK = 14, FLY = 21;
/** The first juggling (8 throws), the bounces, the lob, the plop, carrying on (4 throws), the cap slipping, over the
 *  eyes and the last wild throw, both caught, the bow, the cap flipped back. */
const FIRST = 14, ASK = 138, LOB = 160, PLOP = 184, ON = 214, SLIP = 244, BLIND = 282, CAUGHT = 312, BOW = 328, BACK = 346, HOME = 366;

const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
const within = (k: number, a: number, b: number) => k >= a && k < b;
const mix = (a: number, b: number, t: number) => a + (b - a) * t;
const arc = (t: number) => 4 * t * (1 - t);

// ---- The bags. ----

type Ink = Record<string, string>;
const RED: Ink = { o: "#230820", l: "#eeada4", c: "#e16052", d: "#9e3443" };
const YELLOW: Ink = { o: "#30151b", l: "#ffeea2", c: "#f9cc69", d: "#d57c47" };
const BLUE: Ink = { o: "#130063", l: "#b0d3db", c: "#7bb4e0", d: "#3d6db5" };
const BAG = [".oooo.",
             "ollcco",
             "occccdo",
             "ocddddo",
             ".ooooo."];
/** The third bag, flopped over a head. */
const CAP = ["...ooooo...",
             ".oollllcoo.",
             "ollcccccccdo",
             "occccccccddo",
             "oddo.oo.oddo",
             ".oo......oo."];
/** And squashed flat as it lands. */
const SPLAT = ["..ooooooooo..",
               "oollllccccdoo",
               "occcccccccddo",
               ".ooooooooooo."];
/** A bag with its middle at this pixel. */
const bag = ([c, r]: Spot, ink: Ink) => stamp(BAG, ink, c - 3, r + 2);

// ---- The juggler. ----

const READY: Arm[] = [[-1, .18, .2, -.05], [1, .18, .2, -.05]];
const WIDE: Arm[] = [[-1, .42, .12, .14], [1, .42, .12, .14]];

/** Which hand (-1 left, 1 right) throws bag `n` of the two, and where the bag is, `k` frames into a run of `throws`. */
function flight(n: number, k: number, throws: number): { from: -1 | 1; to: -1 | 1; t: number } {
  let at: -1 | 1 = n ? 1 : -1;
  for (let i = n; i < throws; i += 2) {
    const a = i * TICK;
    if (k < a) break;
    const to = -at as -1 | 1;
    if (k < a + FLY) return { from: at, to, t: (k - a) / FLY };
    at = to;
  }
  return { from: at, to: at, t: 0 };
}

/** The highest the camera sees of them (y + z). */
function crown(s: Solids) {
  return Math.max(...s.list.map((q) => q.kind === "ball" ? q.c[1] + q.c[2] + q.r * Math.hypot(1, q.tall)
    : q.kind === "cone" && q.axis === 2 ? q.c[1] + q.r1 + q.hi[2] : q.hi[1] + q.hi[2]));
}
/** Legs and feet, as against the thinner arms. */
const isLeg = (q: Solids["list"][number]) => q.colour === MATERIALS.black && q.hi[2] < 1 && (q.kind === "cone" || (q.kind === "ball" && q.r > .1));

/** One leg stuck out to the side: theirs taken away and drawn again. (Those without legs only lean.) */
function legOut(s: Solids, much: number) {
  const right = s.list.filter((q) => isLeg(q) && (q.lo[0] + q.hi[0]) / 2 > .02);
  if (!right.length || much <= 0) return;
  const hip = Math.max(...right.map((q) => q.hi[2])), x = (right[0].lo[0] + right[0].hi[0]) / 2;
  s.list = s.list.filter((q) => !right.includes(q));
  const foot: V3 = [x + .5 * much, -.05, mix(.08, Math.max(.3, hip - .12), much)];
  for (let i = 0; i <= 7; i++) s.ball("black", mix(x, foot[0], i / 7), mix(0, foot[1], i / 7), mix(hip, foot[2], i / 7), .085);
  s.ball("black", foot[0] + .04, foot[1], foot[2], .14, .9);
}
/** All but the legs, so far down. */
function dip(s: Solids, by: number) {
  const all = s.list;
  s.list = all.filter((q) => !isLeg(q));
  s.lift(-by);
  s.list = all;
}

/** The bow: how deep. */
const bowing = (k: number) => ease(k, BOW, BOW + 7) * (1 - ease(k, BACK - 7, BACK));

/** Where the friend's hands hold the third bag, from the juggler. */
const HELD: Spot = [-15, 7];

function juggling(k: number) {
  return (s: Solids, p: Body, hands: V3[]): Dot[] => {
    const eyes = p.eyeline, deep = Math.max(.1, -hands[0][1] - .2);
    const top = crown(s), lean = Math.round(p.at(top)[0] * 10);
    const sits = Math.floor(top * C45 * 10) - 2;
    // The row of the cap's middle when it has slipped over their eyes.
    const over = Math.floor(((eyes ?? hands[0][2] + .4) + .08 - deep) * C45 * 10);
    const dots: Dot[] = [];
    if (within(k, ON, BLIND)) legOut(s, ease(k, ON, ON + 8));
    else if (within(k, BLIND, CAUGHT + 4)) legOut(s, 1 - ease(k, CAUGHT - 6, CAUGHT + 2));
    const down = .3 * bowing(k);
    if (down) dip(s, down);

    const held = hands.map((h): Spot => { const [c, r] = spot(h); return [c, r + 2 - Math.round(down * C45 * 10)]; });
    const hand = (side: -1 | 1) => held[side < 0 ? 0 : 1];
    const apex = Math.min(32, sits + 9);
    const inAir = (from: -1 | 1, to: -1 | 1, t: number, high: number): Spot => {
      const a = hand(from), b = hand(to), c = Math.round(mix(a[0], b[0], t) + (from === to ? from * 4 * arc(t) : 0));
      const base = mix(a[1], b[1], t);
      return [c, Math.round(base + (high - (a[1] + b[1]) / 2) * arc(t))];
    };
    const inks = [RED, YELLOW];
    // The third bag first, so that the two pass before it.
    let cap: Dot[] = [];
    const rows = (r: number) => stamp(CAP, BLUE, lean - 6, r + 3);
    if (within(k, LOB, PLOP)) {
      const t = span(k, LOB, PLOP);
      cap = bag([Math.round(mix(HELD[0], lean, t)), Math.round(mix(HELD[1], sits + 1, t) + 11 * arc(t))], BLUE);
    } else if (within(k, PLOP, PLOP + 5)) cap = stamp(SPLAT, BLUE, lean - 6, sits + 1);
    else if (within(k, PLOP + 5, BACK)) {
      // Slowly, then all at once: flump.
      const slide = .55 * Math.max(0, Math.min(1, span(k, SLIP, BLIND - 4))) + .45 * ease(k, BLIND - 4, BLIND + 2);
      cap = rows(Math.round(mix(sits, over, slide)) - Math.round(down * C45 * 5));
    } else if (within(k, BACK, HOME)) {
      const t = span(k, BACK, HOME);
      cap = bag([Math.round(mix(0, HELD[0], t)), Math.round(mix(over + 2, HELD[1], t) + Math.max(10, sits - over + 6) * arc(t))], BLUE);
    }
    dots.push(...cap);

    for (const n of [0, 1]) {
      let at: Spot;
      if (within(k, FIRST, ASK)) { const f = flight(n, k - FIRST, 8); at = f.t ? inAir(f.from, f.to, f.t, apex) : hand(f.from); }
      else if (within(k, ON, BLIND)) { const f = flight(n, k - ON, 4); at = f.t ? inAir(f.from, f.to, f.t, apex) : hand(f.from); }
      else if (within(k, BLIND, CAUGHT)) {
        // Both up at once, high and wide, and each comes down where a hand happens to be.
        const side = n ? 1 : -1, t = span(k, BLIND + n * 3, CAUGHT - 3 + n * 3);
        at = t <= 0 ? hand(side) : t >= 1 ? hand(side) : inAir(side, side, t, Math.min(33, apex + 3 - n * 4));
      } else at = hand(n ? 1 : -1);
      dots.push(...bag(at, inks[n]));
    }
    return dots;
  };
}

/** The hands during a run of throws: each dips and lifts as it throws. */
function throwing(k: number, throws: number, base: number): Arm[] {
  return ([-1, 1] as const).map((side): Arm => {
    let up = 0;
    for (let i = 0; i < throws; i++) {
      // Throw i goes from the left if it is bag 0's first, third...: by turns as flight() has it.
      const n = i % 2, from = ((Math.floor(i / 2) % 2 ? -1 : 1) * (n ? 1 : -1)) as -1 | 1;
      if (from !== side) continue;
      const d = k - i * TICK;
      if (within(d, -5, 0)) up = -.09 * swing((d + 5) / 5);
      else if (within(d, 0, 7)) up = mix(-.09, .13, swing(d / 4)) * (1 - ease(d, 4, 7));
    }
    return [side, .2, .2, base + up];
  });
}

/** Toward the bag that is highest: their eyes, and all of them, follow it. */
function follow(k: number, throws: number): number {
  const i = Math.floor((k - FLY / 2 + TICK / 2) / TICK);
  if (k < 0 || i >= throws) return 0;
  const n = mod(i, 2), from = (Math.floor(i / 2) % 2 ? -1 : 1) * (n ? 1 : -1), t = span(k, i * TICK, i * TICK + FLY);
  return t <= 0 || t >= 1 ? 0 : .07 * from * (2 * t - 1) * Math.sin(Math.PI * t) ** .3;
}

function juggler(k: number): Pose {
  const hold = juggling(k);
  const blink = [6, 7, 70, 71, 150, 151, 200, 201].includes(k);
  if (k < ASK) {
    const run = k - FIRST;
    return { arms: throwing(run, 8, -.04), lean: follow(run, 8), blink, hold };
  }
  if (k < PLOP) {
    // Two little bounces at the friend: one more!
    const hop = within(k, ASK + 4, ASK + 10) || within(k, ASK + 13, ASK + 19) ? .14 : 0;
    return { arms: READY, lean: -.07 * ease(k, ASK, ASK + 8) * (1 - ease(k, LOB + 12, PLOP)), hop, blink: hop > 0, hold };
  }
  // Plop. Not a move, but a blink, and another.
  if (k < ON) return { arms: READY, blink: within(k, PLOP, PLOP + 5) || within(k, 200, 202) || within(k, 207, 209), hold };
  if (k < BLIND) {
    const run = k - ON;
    // Very proud: eyes shut.
    return { arms: throwing(run, 4, .02), lean: -.04 * ease(k, ON, ON + 8) + follow(run, 4) * .5, blink: within(k, ON + 6, SLIP + 4), hold };
  }
  if (k < CAUGHT) {
    // Blind: the hands grope about, and come to rest wide.
    const t = ease(k, BLIND, BLIND + 6), grope = Math.sin((k - BLIND) / 3) * (1 - ease(k, CAUGHT - 10, CAUGHT - 3));
    return { arms: [[-1, mix(.2, .42, t), .15, .14 * t + .14 * grope], [1, mix(.2, .42, t), .15, .14 * t - .14 * grope]], lean: .08 * grope, blink: true, hold };
  }
  // Caught! Held quite still, then raised: ta-da.
  if (k < BOW) return { arms: WIDE, hop: within(k, CAUGHT, CAUGHT + 3) ? 0 : .14 * arc(Math.max(0, Math.min(1, span(k, CAUGHT + 3, BOW)))), blink: true, hold };
  // A deep bow, arms wide, seeing nothing at all.
  if (k < BACK) {
    const b = bowing(k);
    return { arms: [[-1, .42, mix(.12, -.05, b), mix(.14, .24, b)], [1, .42, mix(.12, -.05, b), mix(.14, .24, b)]], blink: true, hold };
  }
  return { arms: READY, hop: within(k, BACK, BACK + 5) ? .14 : 0, blink: within(k, HOME, HOME + 2), hold };
}

// ---- The friend. ----

/** The third bag between their hands. */
const holding = (_s: Solids, _p: Body, hands: V3[]): Dot[] => {
  const [a, b] = hands;
  const [c, r] = spot([(a[0] + b[0]) / 2, (a[1] + b[1]) / 2, (a[2] + b[2]) / 2]);
  return bag([c + 1, r + 1], BLUE);
};

/** Three short strokes each side of where the hands met. */
function claps(_s: Solids, _p: Body, hands: V3[]): Dot[] {
  const [c, r] = spot([(hands[0][0] + hands[1][0]) / 2, (hands[0][1] + hands[1][1]) / 2, (hands[0][2] + hands[1][2]) / 2]);
    return [-1, 1].flatMap((q) => [[7, 0], [8, 0], [9, 0], [6, 3], [7, 4], [8, 5], [6, -3], [7, -4]].flatMap(([x, y]): Dot[] =>
    [px(c + q * x, r + 1 + y - 1, "#4d2b73"), px(c + q * x, r + 1 + y, "#faf3e0")]));
}

const OFFER: Arm[] = [[-1, -.12, .3, -.08], [1, -.12, .3, -.08]];
const REST: Arm[] = [[-1, .06, 0, -.33], [1, .06, 0, -.33]];

function friend(k: number): Pose {
  const blink = [30, 31, 96, 97, 176, 177, 226, 227, 340, 341].includes(k);
  if (k < ASK + 8) return { arms: OFFER, hold: holding, blink, lean: .03 * ease(k, FIRST, FIRST + 20) * Math.sin(2 * Math.PI * (k - FIRST) / (2 * TICK)) * (1 - ease(k, ASK - 20, ASK)) };
  // Swings it down and back, and up it goes.
  if (k < LOB - 6) return { arms: [[-1, -.12, .18, -.3], [1, -.12, .18, -.3]], lean: -.08 * ease(k, ASK + 8, LOB - 6), hold: holding };
  if (k < LOB) return { arms: OFFER, lean: -.03, hold: holding };
  if (k < PLOP + 14) return { arms: [[-1, -.05, .36, .28], [1, -.05, .36, .28]], lean: k < PLOP ? .06 : 0, blink: within(k, PLOP + 8, PLOP + 10) };
  if (k < ON + 6) return { arms: REST, blink };
  // Claps, turned to us, until the cap comes down.
  if (k < BLIND) {
    const beat = mod(k - ON - 6, 12), met = beat < 4, apart = met ? -.3 : beat < 8 ? -.08 : -.19;
    return { face: 0, arms: [[-1, apart, .3, .04], [1, apart, .3, .04]], hop: met ? .07 : 0, blink: within(k, 262, 264), hold: met ? claps : undefined };
  }
  // Holds their breath.
  if (k < CAUGHT) return { arms: [[-1, -.2, .16, .22], [1, -.2, .16, .22]], blink: false };
  if (k < BOW + 4) {
    const beat = mod(k - CAUGHT, 8), met = beat < 4;
    return { face: 0, arms: [[-1, met ? -.3 : -.08, .3, .04], [1, met ? -.3 : -.08, .3, .04]], hop: met ? .14 : 0, hold: met ? claps : undefined };
  }
  if (k < BACK + 6) return { arms: REST, blink };
  if (k < HOME) return { arms: OFFER, blink };
  return { arms: OFFER, hold: holding };
}

export default {
  loop: LOOP,
  when: ["lunch", "clubs"],
  seats: [{ x: 0, y: 0, face: 0 }, { x: -2.2, y: 0, face: 1 }],
  least: 2,
  pose: (seat: number, k: number) => (seat ? friend(k) : juggler(k)),
} satisfies Act;
