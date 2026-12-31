/** In the giant mug of cocoa: one lies back on a marshmallow, feet up, bobbing blissfully; a friend's head comes up
 *  through the cocoa, takes hold, and tips them off with a soft brown splash, climbs on and is just as blissful; then it
 *  is tipped the other way. At last both are swimming, only eyes and noses above the cocoa, and the marshmallow has the
 *  mug to itself, floating between them, until the friend slips under and the first one swims back to where it began. */
import type { Dot, Solids } from "../../../../../src/life/draw";
import type { Act, Face, Pose } from "../../../../../src/life/figure";
import { mod, span, swing } from "../../../../../src/life/motion";
import { C45, px, stamp } from "../../../../../src/life/pixels";

const LOOP = 384;
const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
const mix = (a: number, b: number, t: number) => a + (b - a) * t;
/** A path through [frame, value] points, easing from each to the next. */
const path = (k: number, points: [number, number][]) => {
  let v = points[0][1];
  for (let i = 1; i < points.length; i++) if (k > points[i - 1][0]) v = mix(points[i - 1][1], points[i][1], ease(k, points[i - 1][0], points[i][0]));
  return v;
};

// Places are the building's own (building.json), across and back; heights are over the cocoa, at z 1.73. The mug's cocoa
// is a round 2.24 across about (-3.87, -.25), and the ladder stands over its front right.
const SEAT: [number, number] = [-4.25, -.3];
const LEFT = -4.88, RIGHT = -3.28, BACK = .34, RAFT: [number, number] = [-4.18, -.4];
/** The marshmallow's radius, and the height of its top over the cocoa. */
const R = .7, TOP = .38;

/** The frames at which things happen. */
const ON = 30, PEEP = 84, GRAB = 128, TIP = 146, OFF = 156, CLIMB = 182, UPON = 196, AGAIN = 222, GRAB2 = 250, TIP2 = 266, OFF2 = 276, BOTH = 296, DIVE = 348;

/** The raft rocks all the while; a tip raises one side, +: its left one. */
const tilt = (k: number) => .06 * Math.sin((k / LOOP) * Math.PI * 24)
  + path(k, [[GRAB, 0], [GRAB + 10, -.16], [TIP, -.1], [OFF, .55], [OFF + 8, -.2], [OFF + 16, .1], [OFF + 24, 0],
    [CLIMB, 0], [CLIMB + 6, .2], [UPON + 6, 0], [GRAB2, 0], [GRAB2 + 8, .16], [TIP2, .1], [OFF2, -.55], [OFF2 + 8, .2], [OFF2 + 16, -.1], [OFF2 + 24, 0]]);
const bobbing = (k: number) => .04 * Math.sin((k / LOOP) * Math.PI * 32);
// Before anyone is on it, and when all is over, it waits to the right and behind, clear of whoever stands at their seat.
const raftX = (k: number) => RAFT[0] + path(k, [[ON - 22, .6], [ON - 4, 0], [OFF - 8, 0], [OFF + 10, .14], [CLIMB, .14], [UPON + 8, 0], [OFF2 - 8, 0], [OFF2 + 10, -.12], [BOTH, -.12], [BOTH + 30, .02], [DIVE, 0], [LOOP - 10, .6]]);
const raftY = (k: number) => path(k, [[ON - 22, .3], [ON - 4, RAFT[1]], [DIVE + 8, RAFT[1]], [LOOP - 6, .3]]);

type Swimmer = {
  x: number; y: number;
  /** 0 swimming, 1 up on the marshmallow. */ on: number;
  /** While swimming, how high their eyes are over the cocoa; below -.5 they are right under. */ eyes: number;
};
/** Right under. */
const UNDER = -3;

/** The one who was there first. */
function first(k: number): Swimmer {
  return {
    x: path(k, [[ON - 16, SEAT[0]], [ON, RAFT[0]], [TIP, RAFT[0]], [OFF + 4, LEFT - .05], [AGAIN, LEFT], [GRAB2, LEFT], [TIP2, LEFT], [OFF2, LEFT], [DIVE + 4, LEFT], [LOOP - 4, SEAT[0]]]),
    y: path(k, [[ON - 12, SEAT[1]], [ON, RAFT[1] + .15], [TIP, RAFT[1] + .15], [OFF, BACK], [DIVE + 4, BACK], [LOOP - 4, SEAT[1]]]),
    on: path(k, [[ON - 10, 0], [ON + 2, 1], [TIP + 2, 1], [OFF + 4, 0]]),
    eyes: path(k, [[0, .28], [TIP + 4, .28], [OFF + 6, UNDER], [CLIMB, UNDER], [CLIMB + 14, .4], [CLIMB + 24, .24], [AGAIN, .28], [GRAB2, .34], [OFF2, .34], [BOTH, .4]]) + (k > CLIMB + 14 || k < ON ? .035 * Math.sin(k / LOOP * Math.PI * 40) : 0),
  };
}
/** The friend. */
function friend(k: number): Swimmer {
  return {
    x: path(k, [[CLIMB, RIGHT], [UPON, RAFT[0]], [TIP2, RAFT[0]], [OFF2 + 4, RIGHT]]),
    y: path(k, [[CLIMB, BACK], [UPON, RAFT[1] + .15], [TIP2, RAFT[1] + .15], [OFF2, BACK]]),
    on: path(k, [[CLIMB + 2, 0], [UPON + 2, 1], [TIP2 + 2, 1], [OFF2 + 4, 0]]),
    eyes: path(k, [[PEEP, UNDER], [PEEP + 16, .1], [PEEP + 26, .1], [PEEP + 36, .34], [OFF2, .34], [OFF2 + 6, UNDER], [BOTH - 4, UNDER], [BOTH + 14, .4], [DIVE, .4], [DIVE + 18, UNDER]])
      + (k > PEEP + 36 && k < DIVE ? .035 * Math.sin(k / LOOP * Math.PI * 40 + 2) : 0),
  };
}

/** Sets the body where it is: down in the cocoa by its eyes, or up on the raft with its feet in the air. */
const place = (k: number, who: (k: number) => Swimmer, seed: number) => (s: Solids, p: Parameters<NonNullable<Pose["hold"]>>[1]): Dot[] => {
  const w = who(k), on = w.on, dots: Dot[] = [];
  // No legs under it: they are in the cocoa, or (drawn below) up in the air.
  const legs = (q: (typeof s.list)[number]) => q.colour === "#38343f" && q.hi[2] < .34 + p.up + .36;
  if (p.pose.sit) s.list = s.list.filter((q) => !legs(q));
  const body = s.list.filter((q) => q.colour !== "#38343f");
  const top = Math.max(...body.map((q) => q.hi[2])), bottom = Math.min(...body.map((q) => q.lo[2]));
  const front = -Math.min(...body.map((q) => q.lo[1])), half = Math.max(...body.map((q) => q.hi[0]));
  const eyes = p.eyeline ?? top - .5;
  const under = w.eyes <= -.5 ? Math.min(1, (-.5 - w.eyes) / 2.5) : 0;
  const swim = -mix(Math.max(.14, eyes - front - Math.max(w.eyes, -.5)), top + .9, under);
  const sat = TOP + bobbing(k) - bottom - .02;
  const hopUp = (k > ON - 10 && k < ON + 2) || (k > CLIMB + 2 && k < UPON + 2) ? .25 * Math.sin(Math.PI * on) : 0;
  const offset = mix(swim, sat, on) + hopUp;
  // Always a hair of `sunk`, so that no shadow falls past the mug.
  p.pose.hop = offset + .15;
  /** A height over the cocoa at depth y, in the body's own measure. */
  const over = (y: number, h: number) => h - offset - y;
  if (on > .8) {
    // Feet up! High in the air on either side, soles to us, kicking lazily one after the other.
    for (const q of [-1, 1]) {
      const kick = .09 * Math.sin(k / 7 + q * 1.6 + seed), from = bottom + .12;
      const fx = q * (half + .28), fy = -front + .05, fz = bottom + 1.05 + kick;
      for (let i = 0; i <= 8; i++) s.ball("black", mix(q * half * .6, fx, i / 8), mix(-front, fy, i / 8), mix(from, fz, i / 8), .08);
      s.ball("black", fx, fy, fz + .1, .17, 1.25);
      dots.push([fx - .05, fy - .2, fz + .1 - .02, "#c8c1c8"], [fx + .05, fy - .2, fz + .1 - .02, "#c8c1c8"]);
    }
  } else if (under < .3 && offset < -.1) {
    // The cocoa's edge about them.
    const out = Math.floor(k / 8 + seed) % 2 * .1;
    for (let x = -half - .15 - out; x <= half + .16 + out; x += .1) {
      const edge = Math.abs(x) > half - .06;
      if (onCocoa(w.x + x, w.y - .1)) dots.push([x, -front - .02, over(-front - .02, edge ? .1 : .02), edge ? "#c39d63" : "#5e3b32"]);
    }
  }
  return dots;
};

function pose(seat: number, k: number): Pose {
  const who = seat ? friend : first, w = who(k), from = seat ? [SEAT[0] + 1.5, SEAT[1] + .1] : SEAT;
  const up = w.on > .5;
  const p: Pose = { dx: w.x - SEAT[0] - (seat ? 1.5 : 0), dy: w.y - from[1], sunk: .15, face: 0, hold: place(k, who, seat * 2), sit: up };
  const at = (a: number, b: number) => k >= a && k < b;
  if (up) {
    // Bliss: eyes shut, arms spread, rocking with the marshmallow; one peep at the sky.
    const startled = seat ? at(GRAB2, OFF2 + 4) : at(GRAB, OFF + 4);
    const peep = seat ? at(232, 238) : at(66, 72) || at(PEEP + 34, PEEP + 40);
    return {
      ...p, lean: -tilt(k) * (startled ? .45 : .22) + .05 * Math.sin(k / 13), blink: !startled && !peep,
      arms: startled ? [[-1, .34, 0, .28], [1, .34, 0, .28]] : [],
    };
  }
  let face: Face = 0, blink = false;
  if (!seat) {
    face = at(AGAIN, AGAIN + 20) || at(GRAB2 - 6, OFF2) || at(BOTH + 22, BOTH + 44) ? 1 : 0;
    blink = at(8, 10) || at(CLIMB + 14, CLIMB + 17) || at(CLIMB + 20, CLIMB + 22) || at(BOTH + 8, BOTH + 10) || at(BOTH + 46, BOTH + 58) || at(LOOP - 24, LOOP - 22);
  } else {
    face = at(PEEP + 18, PEEP + 26) ? 1 : at(PEEP + 28, OFF) || at(BOTH + 24, BOTH + 44) ? 3 : 0;
    blink = at(PEEP + 14, PEEP + 16) || at(OFF + 12, OFF + 18) || at(BOTH + 16, BOTH + 19) || at(BOTH + 46, BOTH + 58);
  }
  return { ...p, face, blink, lean: .04 * Math.sin((k / LOOP) * Math.PI * 12 + seat * 2) };
}

// ---- The marshmallow, the hands on it, the cocoa about them, and the mug's near side. ----

/** A marshmallow of one's own, big enough to lie on: slices side by side, each as high as its tilt puts it. */
function raft(s: Solids, k: number) {
  s.floor = [0, 0, 0, 0];
  const t = tilt(k), n = 14, w = 2 * R / n;
  for (let i = 0; i < n; i++) {
    const x = -R + (i + .5) * w, d = Math.sqrt(R * R - x * x), z = bobbing(k) - x * t * .8;
    const low = Math.max(0, z - .06), high = Math.max(low + .06, z + TOP - (Math.abs(x) > R - w ? .05 : 0));
    s.box(Math.abs(x) > R - w ? "#e6e3e3" : "#faf3e0", x, -d * .85 - .25, low, w + .005, d * 1.7, high - low);
  }
}

/** Two hands over its edge: whoever means to tip it, or to climb on. */
function hands(who: (k: number) => Swimmer, side: -1 | 1, times: [number, number][]) {
  return (s: Solids, k: number) => {
    s.floor = [0, 0, 0, 0];
    if (!times.some(([a, b]) => k >= a && k < b) || who(k).on > .5) return;
    const t = tilt(k), [a] = times.find(([a, b]) => k >= a && k < b)!;
    const reach = ease(k, a, a + 6), edge = side * (R - .14);
    for (const q of [0, 1]) {
      const x = edge - side * q * .2, z = TOP + bobbing(k) - x * t * .8, y = -q * .22;
      const hx = mix(side * (R + .1), x, reach);
      s.ball("black", hx, y, z + .03, .11, .9);
      for (let i = 1; i < 4; i++) s.ball("black", mix(hx, side * (R + .12), i / 3), y, mix(z, .12, i / 3), .07);
    }
  };
}

const onCocoa = (x: number, y: number) => ((x + 3.87) / 1.1) ** 2 + ((y + .25) / 1.1) ** 2 < 1;
/** A dot lying on the cocoa at (x, y), from a stand at `from`; only where there is cocoa. */
const lies = (x: number, y: number, c: string, from: [number, number]): Dot[] => (onCocoa(x, y) ? [[x - from[0], y - from[1], 0, c]] : []);
function ring(x: number, y: number, r: number, t: number, from: [number, number]): Dot[] {
  if (t <= 0 || t >= 1) return [];
  const n = Math.round(r * 44), c = t < .5 ? "#c39d63" : "#a57c5f";
  return Array.from({ length: n }, (_, i) => i).filter((i) => t < .65 || i % 3).flatMap((i) => lies(x + r * Math.cos((i / n) * 2 * Math.PI), y + r * .6 * Math.sin((i / n) * 2 * Math.PI), c, from));
}

/** Behind them all: the picture's little white marshmallow covered with cocoa (theirs floats there), and the rings. */
const PATCH = [".....ooooo", "....oo....", "..oooooo..", "..oooooo..", "..oooooo..", "..oooooo..", "..oooooo..", "..oooooo..", "...ooo.o..", "....o....."];
const FAR: [number, number] = [-4, (13 * .1) / C45 - 1.73];
function cocoa(_s: Solids, k: number): Dot[] {
  // FAR is at column -40 and row 13 of the building.
  const m: Dot[] = stamp(PATCH, { o: "#8b5846" }, -7, 0);
  for (const from of [0, 16]) { const t = mod(k + from, 32) / 32; m.push(...ring(raftX(k), raftY(k) + .15, .62 + .4 * t, t, FAR)); }
  for (const [at, x] of [[OFF, LEFT + .1], [OFF2, RIGHT - .1]]) for (const [late, big] of [[0, .9], [9, .7]]) { const t = span(k, at + late, at + late + 24); m.push(...ring(x, BACK - .1, .25 + big * t, t, FAR)); }
  // Bubbles where someone is under.
  for (const [a, b, x] of [[PEEP - 18, PEEP + 4, RIGHT], [OFF + 8, CLIMB, LEFT], [OFF2 + 8, BOTH, RIGHT], [DIVE + 18, DIVE + 32, RIGHT]])
    if (k >= a && k < b) for (let i = 0; i < 3; i++) if ((k + i * 4) % 12 < 7) m.push(...lies(x - .25 + i * .24, BACK - .1 + (i % 2) * .2, "#d7ae76", FAR), ...lies(x - .15 + i * .24, BACK - .1 + (i % 2) * .2, "#c39d63", FAR));
  return m;
}

/** A soft brown splash: fat drops up and out, and down again. */
function splash(x: number, at: number) {
  return (s: Solids, k: number): Dot[] => {
    s.floor = [0, 0, 0, 0];
    const t = span(k, at - 4, at + 14);
    if (t <= 0 || t >= 1) return [];
    const m: Dot[] = [];
    [[-.95, .65], [-.62, 1.15], [-.3, .8], [0, 1.4], [.32, .95], [.62, 1.2], [.95, .6]].forEach(([dx, up], i) => {
      const a = x + dx * (.3 + .7 * t), z = .15 + 4 * up * t * (1 - t);
      if (t < .85) s.ball(i % 2 ? "#c39d63" : "#8b5846", a, 0, z, t < .6 ? .13 : .09);
      m.push([a + dx * .12, -.2, z + .2, i % 2 ? "#d7ae76" : "#faf3e0"]);
    });
    if (t < .5) for (let i = -6; i <= 6; i++) m.push([x + i * .1, -.2, .05 + .1 * ((i * i) % 3), i % 2 ? "#d7ae76" : "#c39d63"]);
    return m;
  };
}

/** The mug's near rim and the ladder over it, ladder-mug.png's own pixels with building.png behind them: from column -52
 *  and row 11 down, right of and up from the middle of the building's foot. */
const FRONT = ["...........................",
"...........................",
"ab...........cc......cc.aad",
"aa...........ec......cc.aad",
"baa..........cc......cc.afd",
"faag.........cc......ccahid",
"fbaag........jj......jjabik",
"fbbaaa.......ll......lladdm",
"kbbbaaag.....ll....aalldddm",
"nbbbbbaaaaagoppqbbbaapldddm",
"rrbbbbbbbaaaappppppppplddkm",
"rrsbbbbbbbbbbppppppplpldkmt"];
const INK = {a: "#faf3e0", b: "#e6e3e3", c: "#6f0f32", d: "#b4abc2", e: "#e16052", f: "#8b7cac", g: "#724f40", h: "#c8c1c8", i: "#5e448b", j: "#7c2938", k: "#1e3986", l: "#4e0632", m: "#130063", n: "#171976", o: "#5e3b32", p: "#9e3443", q: "#3a2532", r: "#3d6db5", s: "#5b86c2", t: "#8b5846"};
const NEAR: [number, number] = [-4, (4 * .1) / C45 - 1.73];
const rim = (): Dot[] => stamp(FRONT, INK, -52 + 40, 11 - 4);

export default {
  loop: LOOP,
  when: ["recess", "clubs"],
  seats: [{ x: 0, y: 0, face: 0 }, { x: 1.5, y: .1, face: 0 }],
  least: 2,
  pose,
  stand: [
    { x: FAR[0] - SEAT[0], y: FAR[1] - SEAT[1], draw: cocoa },
    { x: (k: number) => raftX(k) - SEAT[0], y: (k: number) => raftY(k) - SEAT[1] + .25, draw: raft },
    { x: (k: number) => raftX(k) - SEAT[0], y: (k: number) => raftY(k) - SEAT[1] - .12, draw: hands(friend, 1, [[GRAB, OFF], [CLIMB - 4, UPON]]) },
    { x: (k: number) => raftX(k) - SEAT[0], y: (k: number) => raftY(k) - SEAT[1] - .12, draw: hands(first, -1, [[GRAB2, OFF2]]) },
    { x: LEFT + .1 - SEAT[0], y: BACK - .5 - SEAT[1], draw: splash(0, OFF) },
    { x: RIGHT - .1 - SEAT[0], y: BACK - .5 - SEAT[1], draw: splash(0, OFF2) },
    { x: NEAR[0] - SEAT[0], y: NEAR[1] - SEAT[1], draw: rim },
  ],
} satisfies Act;
