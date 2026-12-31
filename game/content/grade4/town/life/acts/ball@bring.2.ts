/** Ball, at the packing house bring.2: two friends toss a ball like the left-over red one, a little higher every time,
 *  until the friend's mightiest throw carries it up to the cat's shelf. The cat, who has watched every toss, bats it
 *  straight down; the one below is so astonished that it bounces off their head into the friend's arms. The cat then
 *  looks away as if it had been nowhere near, and the friend lobs the ball back to begin again.
 *
 *  The building's middle tub is at x 0, under the cat's left paw, so the one who is bonked stands there, and a little
 *  nearer us than the friend, clear of the big tubs. Places below are in pixels' terms: x from seat 0, and H = y + z,
 *  the height on screen. The ball is drawn by whoever holds it (from their real hands, and on their real head) and is a
 *  thing of its own only on its way. */
import type { Dot, Solids, V3 } from "../../../../../src/life/draw";
import type { Act, Face, Hold, Pose } from "../../../../../src/life/figure";
import { mod, smooth, span, swing } from "../../../../../src/life/motion";
import { C45, px, stamp } from "../../../../../src/life/pixels";
import { cat, pawAt, type CatPose } from "./shelf-cat@bring.2";

const LOOP = 384;
/** Where seat 0 stands (building.json) and where the cat's own (0, 0, 0) is. */
const AT: V3 = [-2.6, -1.5, 0], CAT: V3 = [.72, 1.25, 6];
const FRIEND = 0, ONE = 1;
const SEATS: { x: number; y: number; face: Face }[] = [{ x: 0, y: 0, face: 1 }, { x: 2.6, y: -.9, face: 3 }];

type P = [x: number, h: number];
/** Where each one's throw leaves and catch begins. */
const HANDS: [P, P] = [[.8, 1.9], [1.8, 1.4]];
const END = 3;                       // frames at each end of a flight that are drawn from the hands
/** Who throws, when it leaves them, when it is caught, and how high it goes. */
const TOSSES: { who: number; go: number; in: number; top: number }[] = [
  { who: ONE, go: 24, in: 41, top: 2.9 },
  { who: FRIEND, go: 56, in: 76, top: 3.8 },
  { who: ONE, go: 90, in: 112, top: 4.8 },
  { who: FRIEND, go: 126, in: 151, top: 5.9 },
  { who: ONE, go: 164, in: 192, top: 7.1 },
  { who: FRIEND, go: 338, in: 358, top: 3.2 },          // lobbed back, to begin again
];
// The great throw: up, the paw, down, the head, the friend's arms.
const GREAT = 214, THERE = 237, SWIPE = 240, DROP = 244, NEAR = 251, BONK = 256, OFF = 261, ARMS = 278;

const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
const bump = (k: number, a: number, b: number, c: number, d: number) => ease(k, a, b) - ease(k, c, d);
const mix = (a: number, b: number, t: number) => a + (b - a) * t;
const between = (a: P, b: P, t: number): P => [mix(a[0], b[0], t), mix(a[1], b[1], t)];
/** Along a thrown thing's way from a to b, u from 0 to 1, rising to `top`. */
function arc(a: P, b: P, top: number, u: number): P {
  const rise = top - (a[1] + b[1]) / 2, [x, h] = between(a, b, u);
  return [x, h + 4 * rise * u * (1 - u)];
}

/** Under the raised paw, and under it again when it has swiped. */
const under = (bat: number): P => { const [x, y, z] = pawAt({ bat }); return [x - AT[0], y + z - AT[1] - .78]; };
const HIGH = under(1), LOW = under(2);
const ABOVE: P = [2.6, 3.4], OVER: P = [2.2, 3.5];    // above the head, coming and going

/** Where the ball is when nobody draws it. */
function flying(k: number): P | undefined {
  for (const t of TOSSES) if (k >= t.go + END && k < t.in - END) return arc(HANDS[t.who], HANDS[1 - t.who], t.top, span(k, t.go + END, t.in - END));
  if (k >= GREAT + END && k < THERE) {
    const u = span(k, GREAT + END, THERE), to = between(HANDS[FRIEND], HIGH, 1);
    return [mix(HANDS[FRIEND][0], to[0], u), mix(HANDS[FRIEND][1], to[1], 1 - (1 - u) ** 2)];
  }
  if (k >= THERE && k < SWIPE) return HIGH;
  if (k >= SWIPE && k < DROP) return between(HIGH, LOW, span(k, SWIPE, DROP));
  if (k >= DROP && k < NEAR) { const u = span(k, DROP, NEAR); return [mix(LOW[0], ABOVE[0], u), mix(LOW[1], ABOVE[1], u * u * .5 + u * .5)]; }
  if (k >= OFF && k < ARMS - END) return arc(OVER, HANDS[FRIEND], 4.9, span(k, OFF, ARMS - END));
}

/** The ball, its middle on the pixel corner (c, r): red like the one on the saucer. */
function ball(c: number, r: number, squash = false): Dot[] {
  const colours = { o: "#230820", s: "#9e3443", r: "#e16052", h: "#eeada4", w: "#faf3e0" };
  return squash
    ? stamp(["..oooooo..", ".ohhrrrro.", "ohwrrrrrso", "orrrrrssso", ".osssssso.", "..oooooo.."], colours, c - 5, r + 2)
    : stamp(["..oooo..", ".ohhrro.", "ohwhrrso", "ohhrrrso", "orrrrsso", "orrrssso", ".osssso.", "..oooo.."], colours, c - 4, r + 3);
}

/** The ball in the air, from a stand at x 1.3 and `y`. */
function inAir(s: Solids, k: number, high: boolean): Dot[] | void {
  const at = flying(k), y = high ? 2 : -1.1;
  if (!at || (at[1] >= 5) !== high) return;
  return ball(Math.round((at[0] - 1.3) * 10), Math.round((at[1] - y) * C45 * 10));
}

/** Who holds or is taking or letting go of the ball at frame k, and how far it is from their hands to the flight (0 in
 *  the hands, 1 at the point where it leaves them). */
function inHands(k: number): [who: number, away: number] | undefined {
  const all = [...TOSSES, { who: FRIEND, go: GREAT, in: ARMS, top: 0 }].sort((a, b) => a.go - b.go);
  for (const t of all) {
    if (k >= t.go && k < t.go + END) return [t.who, (k - t.go) / END];
    const to = 1 - t.who;
    if (t.go !== GREAT && k >= t.in - END && k < t.in) return [to, (t.in - k) / END];
  }
  if (k >= ARMS - END && k < ARMS) return [FRIEND, (ARMS - k) / END];
  // Between a catch and the next throw.
  const held: [from: number, to: number, who: number][] = [[0, 24, ONE], [41, 56, FRIEND], [76, 90, ONE], [112, 126, FRIEND], [151, 164, ONE], [192, GREAT, FRIEND], [ARMS, 338, FRIEND], [358, LOOP, ONE]];
  for (const [a, b, who] of held) if (k >= a && k < b) return [who, 0];
}

/** The top of this one's head, from the solids it was built of. */
const topOf = (s: Solids) => Math.max(...s.list.map((q) => q.hi[2]));
/** How far toward us (a negative y) its face is in the middle at height z: the nearest of those solids there. */
function faceAt(s: Solids, z: number) {
  let front = 0;
  for (const q of s.list) {
    if (z < q.lo[2] || z > q.hi[2] || q.lo[0] > 0 || q.hi[0] < 0) continue;
    if (q.kind === "poly") front = Math.min(front, Math.max(...q.planes.filter(([n]) => n[1] < 0).map(([n, d]) => (d - n[2] * z) / n[1])));
    else if (q.kind === "ball") front = Math.min(front, q.c[1] - Math.sqrt(Math.max(0, q.r ** 2 - q.c[0] ** 2 - ((z - q.c[2]) / q.tall) ** 2)));
    else if (q.axis === 2) front = Math.min(front, q.c[1] - Math.sqrt(Math.max(0, (q.r0 + (q.r1 - q.r0) * (z - q.c[2]) / q.length) ** 2 - q.c[0] ** 2)));
  }
  return front;
}

type Key = [frame: number, forward: number, up: number, out: number];
function arms(keys: Key[], k: number): [number, number, number] {
  let i = 0;
  while (i + 2 < keys.length && keys[i + 1][0] <= k) i++;
  const a = keys[i], b = keys[i + 1], u = smooth(span(k, a[0], b[0]));
  return [mix(a[1], b[1], u), mix(a[2], b[2], u), mix(a[3], b[3], u)];
}
const HOLD = [.3, -.12, -.22] as const, REST = [0, -.37, .07] as const, READY = [.4, -.02, -.14] as const, LET = [.42, .06, -.18] as const, DIP = [.16, -.3, -.2] as const;
/** The one under the cat: a small neat push, and hands held out to catch. */
const ONE_ARMS: Key[] = [
  [0, ...HOLD], [18, ...HOLD], [21, ...DIP], [25, ...LET], [32, ...REST], [62, ...REST], [72, ...READY], [78, ...HOLD], [85, ...HOLD], [88, ...DIP], [91, ...LET],
  [98, ...REST], [136, ...REST], [146, ...READY], [153, ...HOLD], [159, ...HOLD], [162, ...DIP], [165, ...LET], [172, ...REST], [222, ...REST], [232, ...READY],
  [246, ...READY], [249, 0, .02, .42], [268, 0, .02, .42], [280, ...REST], [346, ...REST], [354, ...READY], [360, ...HOLD], [LOOP, ...HOLD]];
/** The friend: a deeper swing for every throw, and arms flung up after it. */
const FRIEND_ARMS: Key[] = [
  [0, ...REST], [28, ...REST], [38, ...READY], [44, ...HOLD], [49, ...HOLD], [54, .12, -.34, -.18], [58, .44, .12, -.16], [68, ...REST],
  [100, ...REST], [110, ...READY], [115, ...HOLD], [118, ...HOLD], [124, .06, -.37, -.14], [128, .42, .24, -.08], [140, ...REST],
  [180, ...REST], [190, ...READY], [195, ...HOLD], [200, ...HOLD], [211, -.1, -.38, -.08], [216, .36, .4, .02], [232, .3, .36, .08], [246, ...REST], [262, ...REST],
  [272, ...READY], [280, .26, -.14, -.24], [332, .26, -.14, -.24], [336, ...DIP], [340, ...LET], [350, ...REST], [LOOP, ...REST]];

/** A hop from frame a to b. */
const hop = (k: number, a: number, b: number, high: number) => (k > a && k < b ? Math.sin(Math.PI * span(k, a, b)) * high : 0);

function pose(i: number, k: number): Pose {
  const [fwd, up, out] = arms(i === ONE ? ONE_ARMS : FRIEND_ARMS, k);
  const p: Pose = { arms: [[-1, out, fwd, up], [1, out, fwd, up]] };
  if (i === ONE) {
    // Turned to us, astonished, from the swat until the ball has left their head and their wits are back.
    const amazed = k >= 245 && k < 300;
    if (amazed) p.face = 0;
    if (k >= BONK && k < BONK + 5) p.sunk = .28;
    else if (k >= BONK + 5 && k < BONK + 8) p.sunk = .14;
    p.hop = hop(k, 304, 314, .2) + hop(k, 314, 324, .2);
    p.blink = [12, 13, 104, 105, 266, 267, 268, 273, 274, 275, 374, 375].includes(k);
  } else {
    // Gets ready lower, and goes up further, every time.
    p.sunk = (k >= 52 && k < 56) || (k >= 121 && k < 126) ? .14 : k >= 204 && k < GREAT ? .28 : 0;
    p.hop = hop(k, 56, 66, .18) + hop(k, 126, 140, .4) + hop(k, GREAT, 234, .7) + hop(k, 290, 300, .25) + hop(k, 302, 312, .25);
    if (k >= 204 && k < 214) p.lean = -.07;
    if (k >= 282 && k < 332) p.face = 0;
    p.blink = [34, 35, 170, 171, 362, 363].includes(k) || (k >= 290 && k < 326);
  }
  const h = inHands(k), bonk = i === ONE && k >= NEAR && k < OFF, amazed = i === ONE && k >= 247 && k < 298;
  if (h?.[0] !== i && !bonk && !amazed) return p;
  const face = p.face ?? SEATS[i].face, seat = SEATS[i];
  const hold: Hold = (s, body, hands) => {
    const dots: Dot[] = [];
    if (amazed) {
      // A round open mouth.
      const eyes = body.eyeline ?? 1.2, front = faceAt(s, eyes - .2), r = Math.floor((eyes + front) * C45 * 10) - 2;
      dots.push(...stamp([".kk.", "kppk", ".kk."], { k: "#230820", p: "#9e3443" }, -2, r, front));
    }
    if (bonk) {
      const head = topOf(s) + .42;
      const u = k < BONK ? span(k, NEAR, BONK) : span(k, BONK, OFF);
      const x = k < BONK ? mix(ABOVE[0] - seat.x, 0, u) : mix(0, OVER[0] - seat.x, u * u);
      const z = k < BONK ? mix(ABOVE[1] - seat.y, head, u) : mix(head, OVER[1] - seat.y, 1 - (1 - u) ** 2);
      const c = Math.round(x * 10), r = Math.round(z * C45 * 10);
      dots.push(...ball(c, k >= BONK && k < BONK + 2 ? r - 1 : r, k >= BONK && k < BONK + 2));
      // The bonk's little rays.
      if (k >= BONK && k < OFF) for (const q of [-1, 1]) for (let n = 0; n < 3; n++) {
        const far = 7 + n + (k - BONK);
        dots.push(px(c + q * far - (q < 0 ? 1 : 0), r - 3, "#461c7a"), px(c + q * (far - 1) - (q < 0 ? 1 : 0), r + 1 + n, "#461c7a"));
      }
    }
    // Stars going round a bumped head.
    if (i === ONE && k >= OFF && k < 292) {
      const r = Math.round(topOf(s) * C45 * 10) + 3;
      for (let n = 0; n < 2; n++) {
        const a = (k - OFF) / 16 * 2 * Math.PI + n * Math.PI;
        dots.push(...stamp([".y.", "ywy", ".y."], { y: "#e3b347", w: "#ffeea2" }, Math.round(5 * Math.cos(a)) - 1, r + Math.round(1.6 * Math.sin(a)) + 1));
      }
    }
    if (h?.[0] === i) {
      const away = h[1], n = hands.length;
      const fwd = face === 0 ? 0 : body.fx * .2;
      const hx = hands.reduce((a, q) => a + q[0], 0) / n + fwd, hz = hands.reduce((a, q) => a + q[2] + q[1], 0) / n + (face === 0 ? -.05 : .22);
      const [tx, th] = HANDS[i];
      const x = mix(hx, tx - seat.x, away), z = mix(hz, th - seat.y, swing(away));
      const c = Math.round(x * 10), r = Math.round(z * C45 * 10);
      dots.push(...ball(c, r));
      // The hands, in sight around it.
      if (!away) for (const q of face === 0 ? hands : [hands.reduce((a, b) => (b[1] < a[1] ? b : a))]) {
        const hc = face === 0 ? c + (q[0] < 0 ? -4 : 2) : c + (face === 1 ? -3 : 1), hr = Math.floor((q[1] + q[2]) * C45 * 10);
        dots.push(px(hc, hr, "#38343f"), px(hc + 1, hr, "#38343f"));
      }
    }
    return dots;
  };
  return { ...p, hold };
}

/** The cat: watches the ball go up and down, swats it, then was never there. */
function watching(k: number): CatPose {
  // Where its eyes are: on the ball, or on whoever has it.
  const eye = (t: number): P => flying(mod(t, LOOP)) ?? (t >= NEAR && t < OFF ? [2.6, 2.5] : HANDS[inHands(mod(t, LOOP))?.[0] ?? FRIEND]);
  let x = 0, h = 0;
  for (let d = 0; d < 6; d++) { const [a, b] = eye(k - d); x += a / 6; h += b / 6; }
  const on = bump(k, 16, 34, 290, 304), airs = bump(k, 296, 308, 336, 354);
  const startled = bump(k, 222, 228, 250, 258), bat = ease(k, 226, 235) + ease(k, SWIPE, DROP) - 2 * ease(k, 254, 268);
  const down = bump(k, 250, 254, 286, 298);
  const turn = Math.max(-.55, Math.min(.2, (x - (CAT[0] - AT[0])) * .24));
  const nod = Math.max(-.85, Math.min(.35, -1 + h / 7));
  const flick = (at: number) => bump(k, at, at + 2, at + 3, at + 7);
  return {
    tail: Math.sin(2 * Math.PI * k / 96) * (1 - startled),
    turn: on * turn + .62 * airs,
    nod: on * nod * (1 - down) - .8 * down * on + .9 * airs,
    ears: .7 * on * Math.min(1, h / 7),
    twitch: [flick(96) + flick(310), flick(170) + flick(362)],
    surprise: startled,
    bat: Math.max(0, bat),
    shut: airs > .6 || [8, 9, 10, 66, 67, 68, 370, 371, 372].includes(k) ? true : undefined,
  };
}

export default {
  loop: LOOP,
  when: ["recess", "lunch", "clubs"],
  instead: "shelf-cat@bring.2",
  seats: SEATS,
  least: 2,
  pose,
  stand: [
    { x: CAT[0] - AT[0], y: CAT[1] + CAT[2] - AT[1] - AT[2], draw: (s, k) => cat(s, watching(k)) },
    { x: 1.3, y: -1.1, draw: (s, k) => inAir(s, k, false) },
    { x: 1.3, y: 2, draw: (s, k) => inAir(s, k, true) },
  ],
} satisfies Act;
