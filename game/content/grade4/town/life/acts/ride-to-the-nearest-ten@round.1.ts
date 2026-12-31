/** Ride to the nearest ten: each pushes a little coaster car up the track, one to 32 and one to 37, hops in and they let
 *  go together, arms up: 32 rolls back to 30 and 37 on to 40. Then the one at 40 tries to stop at 35: turns the car's number
 *  card over from 37 to 35, pushes up to the very top, wobbles there, this way and that, and is carried off to 40 while the
 *  other points and laughs. At last the card is turned back to 37. */
import type { Dot, Solids } from "../../../../../src/life/draw";
import type { Act, Arm, Face, Pose } from "../../../../../src/life/figure";
import { span, swing } from "../../../../../src/life/motion";
import { C45 } from "../../../../../src/life/pixels";

const LOOP = 384;
const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
const mix = (a: number, b: number, t: number) => a + (b - a) * t;
const PIXEL = .1414;

// ---- the building (building.py). Heights here are as the screen shows them, depth and height together.
const HALF = 3.8, LOW = 2.75, HIGH = 5.9, FOOT = 2.3;
/** The top of the cream rail, at its front. */
const track = (x: number) => LOW + (HIGH - LOW) * (1 + Math.cos(Math.PI * Math.min(1, Math.abs(x) / HALF))) / 2 + .35 - .22;
const slope = (x: number) => (track(x + .05) - track(x - .05)) / .1;

/** The seats, on the two platforms; the act's middle is the building's, and its ground the platforms' floor. */
const SEATS = [{ x: -4.9, y: -.45, face: 1 as Face }, { x: 4.9, y: -.45, face: 3 as Face }];
const SIDE = [-1, 1];
/** Where each car waits at its station, and where it is let go: 32 and 37. */
const PARK = [-4.1, 4.1], START = [-2.76, 1.95];
const GO = 118, ROLL = [30, 40];
// The second try, from 40 to the very top.
const UP = 214, TOPPED = 268, IN = 284, TIP = 314, DOWN = 340;
/** When the number card of car 37 is turned over, to 35 and, at the end, back again. */
const FLIPS = [[190, 206], [364, 380]];

/** Where the wobble at the top leaves the car at frame t of it: rocking toward 30 and toward 40, wider each time. */
const rock = (t: number) => .34 * Math.sin(2 * Math.PI * t / 20) * swing(t / 16);

/** Where car i is along the track. */
function car(i: number, k: number): number {
  const [park, start] = [PARK[i], START[i]];
  if (i === 1 && k >= UP) {
    if (k < IN) return mix(park, 0, ease(k, UP, TOPPED));
    if (k < TIP) return rock(k - IN);
    return mix(rock(TIP - IN), park, ease(k, TIP, DOWN));
  }
  if (k < GO) return mix(park, start, ease(k, 24, i ? 78 : 62));
  return mix(start, park, ease(k, GO, GO + ROLL[i]));
}

// ---- the riders
/** Their feet at screen height h, on the track: a pixel sunk, so that no shadow hangs in the air. */
function onTrack(i: number, x: number, h: number, pose: Pose): Pose {
  return { ...pose, dx: x - SEATS[i].x, dy: h - FOOT - SEATS[i].y, hop: PIXEL, sunk: PIXEL };
}
const HANG: Arm[] = [[-1, .06, 0, -.32], [1, .06, 0, -.32]];
const HANDS_UP: Arm[] = [[-1, .32, .05, .44], [1, .32, .05, .44]];
const PUSH: Arm[] = [[-1, 0, .42, -.08], [1, 0, .42, -.08]];

/** Where the pusher of car i stands: behind it, on the side of its station. */
const behind = (i: number, x: number) => x + SIDE[i] * 1.4;

/** How someone sits in car i: the line that hides what is inside it, and how far above that line their eyes come. */
const RIM = 11, ABOVE = .9;
function seat(x: number) {
  const a = Math.atan(slope(x) * C45);
  return { x: x - Math.sin(a) * RIM / 10, line: track(x) + Math.cos(a) * RIM * C45 / 5 - Math.abs(Math.sin(a)) * .5 };
}
/** In the car: eyes just above its side, whatever their height. */
function riding(i: number, x: number, pose: Pose): Pose {
  const s = seat(x), p: Pose = { ...pose, face: 0, dx: s.x - SEATS[i].x, dy: s.line - FOOT - SEATS[i].y, sunk: 1 };
  p.hold = (_s, body) => { p.hop = 1 + ABOVE - (body.eyeline ?? 1.1); };
  return p;
}
/** A hop from standing behind car i (waiting at x) into it, t from 0 to 1. */
function hopIn(i: number, x: number, t: number): Pose {
  const from = behind(i, x), h = track(from), s = seat(x), u = swing(t), line = mix(h, s.line, u);
  const p: Pose = { face: 0, arms: HANG, dx: mix(from, s.x, u) - SEATS[i].x, dy: line - FOOT - SEATS[i].y, sunk: 1 };
  p.hold = (_s, body) => { p.hop = 1 + .6 * Math.sin(Math.PI * t) + u * (ABOVE - (body.eyeline ?? 1.1)); };
  return p;
}

/** Between car and platform: at frame k of a hop from a to b, out of car i (waiting at its station) to their seat. The
 *  second half of it is before the car, so they are not drawn behind it until they land and then pop out. */
function hopOut(i: number, x: number, k: number, a: number, b: number, pose: Pose): Pose {
  const t = 1 - span(k, a, b), s = seat(x), u = swing(t), arc = .6 * Math.sin(Math.PI * t), to = SEATS[i], floor = to.y + FOOT;
  const out = u < .5, line = out ? floor : mix(floor, s.line, u), sunk = out ? 0 : 1;
  const p: Pose = { ...pose, dx: mix(to.x, s.x, u) - to.x, dy: line - floor, sunk };
  p.hold = (_s, body) => { p.hop = sunk + mix(floor, s.line + ABOVE - (body.eyeline ?? 1.1), u) - line + arc; };
  return p;
}

/** The walk up behind the car: a step onto the track, then pushing. */
function push(i: number, k: number, from: number, to: number, blink: boolean): Pose {
  const x = car(i, k), face: Face = i ? 3 : 1, seatH = SEATS[i].y + FOOT;
  const on = ease(k, from - 8, from), at = mix(SEATS[i].x, behind(i, x), on);
  const h = mix(seatH, track(behind(i, x)), on) + .3 * Math.sin(Math.PI * on);
  const walking = k < to || on < 1;
  return onTrack(i, at, h, { face, blink, arms: on < .7 ? HANG : PUSH, step: walking ? Math.floor(k / 4) % 4 : undefined, lean: 0 });
}

/** At the car, on tiptoe, turning its card over from frame a to frame b; a step aside first, so as not to hide it. */
function turnCard(k: number, [a, b]: number[], blink: boolean): Pose {
  const near = ease(k, a - 4, a) - ease(k, b - 2, b + 2), reach = ease(k, a - 3, a + 2) - ease(k, b - 4, b), turn = ease(k, a, b);
  const up = mix(-.32, .22 + .2 * Math.sin(Math.PI * turn), reach);
  return { face: 3, blink, dx: .25 * near, hop: .25 * reach, arms: [[-1, .06, .42 * reach, up], [1, .06, .42 * reach, up]] };
}

/** Little strokes of laughter beside the head, now to one side, now higher. */
const ha = (n: number): Pose["hold"] => (_s, body) => {
  const c = n ? -8 : -6, r = Math.round(((body.eyeline ?? 1.1) + .5) * C45 * 10) + n * 2;
  return [[0, 0], [1, 1], [-1, 3], [0, 3], [3, 3], [3, 4]].map(([i, j]): Dot => [(c + i + .5) / 10, 0, (r + j + .5) / (10 * C45), "#faf3e0"]);
};

function pose(i: number, k: number): Pose {
  const blink = (i ? [10, 11, 88, 89, 176, 177, 256, 257, 360, 361] : [6, 7, 68, 69, 92, 93, 204, 205, 276, 277, 351, 352]).includes(k);
  const home: Pose = { face: SEATS[i].face, arms: HANG, blink };
  const arrive = i ? 78 : 62, landed = GO + ROLL[i];

  // Round one.
  if (k < 16) return home;
  if (k < 86) return push(i, k, 24, arrive, blink);
  if (k < 100) return hopIn(i, START[i], span(k, 86, 100));
  if (k < GO) return riding(i, START[i], { blink: blink || (k >= 108 && k < 110), arms: k < 110 ? HANG : HANDS_UP });
  if (k < 172) {
    const there = k >= landed, bump = there && k < landed + 8 ? Math.sin(Math.PI * (k - landed) / 8) : 0;
    return riding(i, car(i, k), { arms: HANDS_UP, blink: there && k > landed + 8 && k < landed + 16, lean: .08 * bump });
  }
  if (k < 186) return hopOut(i, PARK[i], k, 172, 186, home);

  // Round two: one tries to stop at 35, the other watches.
  if (i === 0) {
    if (k < 286) return home;
    if (k < 306) return { face: 1, arms: [[-1, .06, 0, -.32], [1, .05, .4, .12]], blink };   // look at that
    if (k < 346) {   // points and laughs, shaking
      const beat = Math.floor((k - 306) / 4) % 2;
      return { face: 0, lean: beat ? .07 : .03, hop: beat ? .1 : 0, blink: k >= 316, arms: [[-1, -.08, .2, beat ? -.16 : -.22], [1, .48, .05, beat ? .22 : .16]], hold: ha(Math.floor((k - 306) / 8) % 2) };
    }
    return home;
  }
  if (k < UP - 8) return turnCard(k, FLIPS[0], blink);
  if (k < TOPPED + 2) return push(1, k, UP, TOPPED, blink);
  if (k < IN) return hopIn(1, 0, span(k, TOPPED + 2, IN));
  if (k < TIP) {   // arms out, one up and one down, against the rocking
    const x = car(1, k), tip = x / .34, on = swing((k - IN) / 8);
    return riding(1, x, { lean: -.13 * tip, arms: [[-1, .42, 0, .1 + .26 * tip * on], [1, .42, 0, .1 - .26 * tip * on]], blink: k === IN + 6 });
  }
  if (k < 344) {   // and off it goes
    const t = ease(k, TIP, TIP + 8);
    return riding(1, car(1, k), { arms: [[-1, mix(.42, .32, t), .05, mix(.1, .44, t)], [1, mix(.42, .32, t), .05, mix(.1, .44, t)]], blink: k >= DOWN });
  }
  if (k < 358) return hopOut(1, PARK[1], k, 344, 358, home);
  return turnCard(k, FLIPS[1], blink);
}

// ---- the cars, pixel by pixel so that they tilt with the track and their numbers stay crisp
const DIGIT: Record<string, string> = { "2": "111 001 111 100 111", "3": "111 001 111 001 111", "5": "111 100 111 001 111", "7": "111 001 010 010 010" };
const INK = "#10142b", PATCH = "#faf3e0", HALFWAY = "#f9cc69", RED = "#c34a48", DEEPRED = "#7c2938", TYRE = "#230820", HUB = "#e6e3e3";
/** Car 32 is blue and car 37 purple, so that neither is taken for the yellow ones standing behind: outline, body, shine. */
const PAINT = [["#1e3986", "#3d6db5", "#7bb4e0"], ["#4d2b73", "#745f99", "#ac98c4"]];

/** The colour at u along the car and v up from the track, in pixels, or none. */
function body(u: number, v: number, [, mid, light]: string[]): string | undefined {
  for (const w of [-5, 5]) {
    const d = Math.hypot(u - w, v - 2.2);
    if (d < 2.5) return d < 1 ? HUB : TYRE;
  }
  if (v >= 2.6 && v < 4.6 && Math.abs(u) < 8.4) return v < 3.6 ? DEEPRED : RED;
  // A round-cornered tub.
  const qu = Math.max(0, Math.abs(u) - 5.5), qv = Math.max(0, Math.abs(v - 8) - .5);
  if (v >= 4.6 && Math.hypot(qu, qv) < 3) return v > 9.6 ? light : mid;
}

/** Car i with its middle on the track at x, in its piece's picture. */
function drawCar(number: string, x: number, paint: string[], half = 3): Dot[] {
  const a = Math.atan(slope(x) * C45), c = Math.cos(a), s = Math.sin(a);
  // The canvas pixel of the track under it, from the piece's own.
  const left = x * 10 - Math.round(x * 10), top = Math.round((-.38 + FOOT) * C45 * 10) - track(x) * C45 * 10;
  const at = (i: number, j: number) => {
    const du = i + .5 - left, dv = -(j + .5 - top);
    return body(du * c + dv * s, -du * s + dv * c, paint);
  };
  const dots: Dot[] = [], put = (i: number, j: number, colour: string) => dots.push([(i + .5) / 10, 0, (-j - .5) / (10 * C45), colour]);
  const mi = Math.round(left - s * 8), mj = Math.round(top - c * 8);
  for (let j = mj - 16; j <= mj + 16; j++) for (let i = mi - 16; i <= mi + 16; i++) {
    const q = at(i, j);
    if (!q) continue;
    const rim = !at(i - 1, j) || !at(i + 1, j) || !at(i, j - 1) || !at(i, j + 1);
    put(i, j, rim && q !== TYRE && q !== HUB ? (q === RED || q === DEEPRED ? TYRE : paint[0]) : q);
  }
  // Its number, upright, on a card: white, or for 35 the yellow of the halfway sign. A card being turned over is seen
  // `half` pixels high each way from its middle.
  for (let j = -half; j <= half; j++) for (let i = -4; i <= 4; i++) put(mi + i, mj + j, number === "35" ? HALFWAY : PATCH);
  if (half >= 2) [...number].forEach((n, d) => DIGIT[n].split(" ").forEach((row, j) => [...row].forEach((bit, i) => { if (bit === "1") put(mi - 3 + d * 4 + i, mj - 2 + j, INK); })));
  return dots;
}
/** What car i says at frame k, and how much of its card is seen: a turn shows its edge halfway through. */
function card(i: number, k: number): [string, number] {
  if (!i) return ["32", 3];
  const [out, back] = FLIPS.map(([a, b]) => ease(k, a, b));
  return [out >= .5 && back < .5 ? "35" : "37", Math.round(3 * Math.abs(Math.cos(Math.PI * (out + back))))];
}
const nowhere = (s: Solids) => { s.floor = [99, 99, 99, 99]; };

// ---- the shelters' front posts, before the riders (the cars, nearer still, pass before them): pixels copied from roof-30.png and roof-40.png, rows 77 to 93
const POST: Record<string, string> = { a: "#230820", b: "#30151b", c: "#4e2c2f", d: "#3a2532" };
const POSTS: [side: number, columns: [number, string][]][] = [
  [-1, [[82, "aaaaaaaaaaaaaabbb"], [83, "aaaaaaaaabcccccdb"], [104, "aaaaaaaaabbbbbbbb"], [105, "aaaaaaaacbcccccdb"]]],
  [1, [[174, "aaaaaaaacbbbbbbbb"], [175, "aaaaaaaaabcccccdb"], [196, "aaaaaaaaabbbbbbbb"], [197, "aaaaaaaaaaaaaacdb"]]],
];
/** Each stands at its station's middle: that column of the canvas (280 wide), and the row of its point. */
const posts = POSTS.map(([side, columns]) => ({
  x: side * 4.6, y: -.37,
  draw: (): Dot[] => columns.flatMap(([column, rows]) => [...rows].map((q, j): Dot => [(column - 140 - side * 46 + .5) / 10, 0, -(77 + j - 95 + .5) / (10 * C45), POST[q]])),
}));

export default {
  loop: LOOP,
  when: ["recess", "clubs"],
  seats: SEATS,
  least: 2,
  pose,
  stand: [
    ...[0, 1].map((i) => ({
      x: (k: number) => Math.round(car(i, k) * 10) / 10, y: -.38,
      draw: (s: Solids, k: number) => { nowhere(s); const [number, half] = card(i, k); return drawCar(number, car(i, k), PAINT[i], half); },
    })),
    ...posts,
  ],
} satisfies Act;
