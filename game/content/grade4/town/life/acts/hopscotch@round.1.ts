/** Rounding to the nearest ten on Forty-and-Thirty's number walk (buildings/round.1/number-walk.py): toss a pebble onto a
 *  block, hop to it, then run to whichever end is nearer. 37 runs on to 40 and 32 runs back to 30, while a friend checks.
 *  Then the pebble lands on the yellow 35: green, says one, red, says the other, until it dawns on both of them that
 *  halfway goes up, and they race each other to the red end. */
import type { Dot, Solids } from "../../../../../src/life/draw";
import type { Act, Arm, Face, Pose } from "../../../../../src/life/figure";
import { span, swing } from "../../../../../src/life/motion";

/** Where seat 0 stands in the building (building.json), which is this activity's middle. */
const AT = { x: -2.1, y: -1.1 };
/** The middle of the block that counts n, from the activity's middle: the blocks are 1.05 apart, 35 before the door. */
const block = (n: number) => (n - 35) * 1.05 - AT.x;

/** Toward the far edge of an end block, where the one cheering hides less of the station's number. */
const EDGE = .3;
/** The frames at which things happen. */
const TOSS1 = 16, HOP1 = 38, RUN1 = 76, YAY1 = 90, BACK1 = 108, PICK1 = 126, ON1 = 138;
const TOSS2 = 160, HOP2 = 182, RUN2 = 202, YAY2 = 214, BACK2 = 232, PICK2 = 246, ON2 = 258;
const TOSS3 = 270, HOP3 = 292, ASIDE = 312, SAY = 320, THINK = 372, IDEA = 386, GO = 406, THERE = 436, HOME = 458, PICK3 = 488, ON3 = 500;
const LOOP = 540;
/** From the windup to the pebble leaving the hand, and to its landing. */
const LET = 8, LAND = 21;

const part = (k: number, a: number, b: number) => Math.min(1, Math.max(0, span(k, a, b)));
const within = (k: number, a: number, b: number) => k >= a && k < b;

/** The hand on our side, of one facing left or right. */
const near = (face: Face) => (face === 1 ? -1 : 1) as -1 | 1;
const far = (face: Face) => (face === 1 ? 1 : -1) as -1 | 1;
/** Hands hanging. */
const rest: Arm[] = [[-1, .12, .06, -.34], [1, .12, .06, -.34]];
const cheer = (k: number): Pose => ({
  face: 0, hop: .24 * Math.abs(Math.sin(k * Math.PI / 9)), blink: true,
  arms: [[-1, .3, 0, .4], [1, .3, 0, .4]],
});
const walk = (k: number, face: Face): Pose => ({ face, step: Math.floor(k / 3) % 4, arms: rest });
const run = (k: number, face: Face): Pose => {
  const s = Math.floor(k / 2) % 4, q = s < 2 ? 1 : -1;
  return { face, step: s, hop: s % 2 ? .12 : 0, arms: [[near(face), .08, .3 * q, -.16], [far(face), .06, .24, -.22]] };
};

// The thrower.

/** Stooping for the pebble and coming up with it. */
const stoop = (k: number, a: number, face: Face): Pose => {
  const down = swing(part(k, a, a + 5)) - swing(part(k, a + 7, a + 12));
  return { face, hop: -.3 * down, arms: [[near(face), .06, .14 + .28 * down, -.34 - .1 * down], [far(face), .1, .1, -.3]] };
};
/** Back low, forward and up, and watch it fly. */
const toss = (k: number, a: number, face: Face): Pose => {
  const t = k - a, back = swing(part(t, 0, LET - 2)), over = swing(part(t, LET - 2, LET + 2));
  const hand: Arm = [near(face), .1 + .06 * over, .1 - .5 * back + .86 * over, -.3 + .06 * back + .36 * over];
  return { face, hop: -.12 * (back - over), arms: [hand, [far(face), .1, .14, -.28]] };
};
/** From block to block, `n` of them from `a` on, 9 frames to each: crouch, fly, land, arms out for balance. */
const hops = (k: number, a: number, from: number, n: number, face: Face): Pose => {
  const way = face === 1 ? 1 : -1, i = Math.min(n - 1, Math.floor((k - a) / 9)), t = k - a - 9 * i;
  const u = part(t, 1, 7), air = t >= 2 && t < 7;
  const tip = air ? .06 : 0;
  return {
    dx: block(from + way * (i + u)), face, hop: air ? .55 * Math.sin(Math.PI * u) : -.12,
    arms: [[near(face), .12, -.42, -.06 + tip * 2], [far(face), .08, .44, -.2 + tip]],
  };
};
/** Holding the pebble, or not, and doing nothing much. */
const idle = (k: number, face: Face): Pose => ({ face, arms: rest, blink: k % 61 < 2 });

function thrower(k: number): Pose {
  const at = (n: number, p: Pose): Pose => ({ dx: block(n), ...p });
  const stand = (n: number) => block(n) + (n === 40 ? EDGE : n === 30 ? -EDGE : 0);
  const move = (a: number, b: number, from: number, to: number, p: Pose): Pose => ({ ...p, dx: stand(from) + (stand(to) - stand(from)) * part(k, a, b) });
  if (k < TOSS1) return at(33, k < 8 ? idle(k, 0) : idle(k, 1));
  if (k < HOP1) return at(33, toss(k, TOSS1, 1));
  if (k < RUN1) return hops(k, HOP1, 33, 4, 1);
  if (k < YAY1) return move(RUN1, YAY1, 37, 40, run(k, 1));
  if (k < BACK1) return { ...cheer(k - YAY1), dx: stand(40) };
  if (k < PICK1) return move(BACK1, PICK1, 40, 37, walk(k, 3));
  if (k < ON1) return at(37, stoop(k, PICK1, 3));
  if (k < TOSS2) return move(ON1, TOSS2, 37, 34, walk(k, 3));
  if (k < HOP2) return at(34, toss(k, TOSS2, 3));
  if (k < RUN2) return hops(k, HOP2, 34, 2, 3);
  if (k < YAY2) return move(RUN2, YAY2, 32, 30, run(k, 3));
  if (k < BACK2) return { ...cheer(k - YAY2), dx: stand(30) };
  if (k < PICK2) return move(BACK2, PICK2, 30, 32, walk(k, 1));
  if (k < ON2) return at(32, stoop(k, PICK2, 1));
  if (k < TOSS3) return move(ON2, TOSS3, 32, 33, walk(k, 1));
  if (k < HOP3) return at(33, toss(k, TOSS3, 1));
  if (k < ASIDE) return hops(k, HOP3, 33, 2, 1);
  // A step back from the yellow block, so that the pebble lies there for all to see.
  if (k < SAY) return move(ASIDE, SAY, 35, 34.1, { ...walk(k, 1), face: 1 });
  if (k < THINK) return at(34.1, argue(k - SAY, 1));
  if (k < GO) return at(34.1, dawn(k, 1));
  if (k < THERE) return move(GO, THERE, 34.1, 40, run(k, 1));
  if (k < HOME) return { ...cheer(k - THERE + 4), dx: stand(40) };
  if (k < PICK3) return move(HOME, PICK3, 40, 35, walk(k, 3));
  if (k < ON3) return at(35, stoop(k, PICK3, 3));
  if (k < LOOP - 8) return move(ON3, LOOP - 8, 35, 33, walk(k, 3));
  return at(33, idle(k, 0));
}

// The friend who checks, behind the walk.

/** Where the friend waits, watches each pebble from, and argues. */
const WAIT = { x: 1.15, y: -.32 }, CHECK1 = { x: 1.15, y: -.32 }, CHECK2 = { x: -2, y: -.32 }, FACE_OFF = { x: 1.2, y: -.8 }, WIN = { x: 2.9, y: -.55 };
type Spot = { x: number; y: number };
const put = (s: Spot, p: Pose, seat: Spot = WAIT): Pose => ({ ...p, dx: s.x - seat.x, dy: s.y - seat.y });
const go = (k: number, a: number, b: number, from: Spot, to: Spot, running = false): Pose => {
  const t = part(k, a, b), face: Face = to.x > from.x ? 1 : 3;
  return put({ x: from.x + (to.x - from.x) * t, y: from.y + (to.y - from.y) * t }, running ? run(k + 2, face) : walk(k, face));
};
/** A look down at the pebble, then a finger to the nearer end. */
const check = (k: number, a: number, face: Face): Pose => {
  if (k < a + 14) return { face, hop: -.14 * (swing(part(k, a, a + 5)) - swing(part(k, a + 9, a + 14))), arms: rest };
  const up = swing(part(k, a + 14, a + 19));
  return { face, arms: [[near(face), .08, .12 + .42 * up, -.32 + .42 * up], [far(face), .1, .06, -.34]] };
};

function friend(k: number): Pose {
  if (k < TOSS1 + LAND) return put(WAIT, idle(k + 30, within(k, TOSS1 + LET, TOSS1 + LAND) ? 1 : 0));
  if (k < YAY1) return put(CHECK1, check(k, TOSS1 + LAND, 1));
  if (k < BACK1) return put(CHECK1, cheer(k - YAY1 + 3));
  if (k < TOSS2) return put(WAIT, idle(k, k < ON1 ? 1 : 0));
  if (k < TOSS2 + LET) return put(WAIT, idle(k, 3));
  if (k < HOP2 + 10) return go(k, TOSS2 + LET, HOP2 + 10, WAIT, CHECK2);
  if (k < YAY2) return put(CHECK2, check(k, HOP2 + 10, 3));
  if (k < BACK2) return put(CHECK2, cheer(k - YAY2 + 3));
  if (k < PICK2) return put(CHECK2, idle(k, 3));
  if (k < TOSS3) return go(k, PICK2, TOSS3, CHECK2, WAIT);
  if (k < ASIDE - 6) return put(WAIT, idle(k, 3));
  if (k < SAY) return { ...go(k, ASIDE - 6, SAY, WAIT, FACE_OFF), face: k < SAY - 3 ? 1 : 3 };
  if (k < THINK) return put(FACE_OFF, argue(k - SAY, 3));
  if (k < GO) return put(FACE_OFF, dawn(k, 3));
  if (k < THERE) return go(k, GO, THERE, FACE_OFF, WIN, true);
  if (k < HOME) return put(WIN, cheer(k - THERE));
  if (k < HOME + 46) return go(k, HOME, HOME + 46, WIN, WAIT);
  return put(WAIT, idle(k, 0));
}

// The argument. Each says their piece twice, green first, then both at once.

/** Who is speaking at frame t of it: the thrower (facing 1) says green, the friend (3) says red. */
const speaking = (t: number, face: Face) => (face === 1 ? within(t, 0, 14) || within(t, 26, 38) : within(t, 13, 27) || within(t, 37, THINK - SAY)) || t >= 40;
function argue(t: number, face: Face): Pose {
  const on = speaking(t, face), shake = on ? Math.abs(Math.sin(t * Math.PI / 6)) : 0;
  return {
    face, hop: .14 * shake, lean: (face === 1 ? 1 : -1) * (on ? .06 : -.04),
    arms: on ? [[near(face), .12, .46, -.06 + .14 * shake], [far(face), .1, .2, -.2]] : [[near(face), .2, -.04, -.24], [far(face), .2, -.04, -.24]],
  };
}
/** Both look down at it; then they have it, and point the same way. */
function dawn(k: number, face: Face): Pose {
  if (k < IDEA) return { face, hop: -.16 * swing(part(k, THINK, THINK + 6)), arms: rest, blink: within(k, THINK + 8, THINK + 10) };
  const up = swing(part(k, IDEA, IDEA + 4));
  return { face: k < IDEA + 4 ? face : 1, hop: .4 * Math.sin(Math.PI * part(k, IDEA, IDEA + 9)), arms: [[-1, .28 * up, .1, -.3 + .6 * up], [1, .1, .1, -.3]] };
}

// What they say: a bubble with an arrow in it.

const INK = "#2b2140", PAPER = "#faf3e0";
type Arrow = "left" | "right" | "up";
const ARROWS: Record<Arrow, [string, string[]]> = {
  left: ["#437454", ["...#.....", "..##.....", ".########", "#########", ".########", "..##.....", "...#....."]],
  right: ["#c34a48", [".....#...", ".....##..", "########.", "#########", "########.", ".....##..", ".....#..."]],
  up: ["#c34a48", ["....#....", "...###...", "..#####..", ".#######.", "...###...", "...###...", "...###..."]],
};
/** Its middle x, its tail's tip at height z. */
function bubble(x: number, z: number, arrow: Arrow): Dot[] {
  const dots: Dot[] = [], W = 13, H = 11, C = Math.SQRT1_2 * 10;
  const px = (i: number, up: number, c: string) => dots.push([x + (i - 6) / 10 + .05, 0, z + (up + .5) / C, c]);
  const [colour, rows] = ARROWS[arrow];
  for (let j = 0; j < H; j++) for (let i = 0; i < W; i++) {
    const cx = Math.min(i, W - 1 - i), cy = Math.min(j, H - 1 - j);
    if (cx + cy < 1) continue;
    const edge = cx === 0 || cy === 0 || cx + cy === 1;
    px(i, H + 2 - j, edge ? INK : rows[j - 2]?.[i - 2] === "#" ? colour : PAPER);
  }
  for (const [i, up, c] of [[5, 2, PAPER], [6, 2, PAPER], [7, 2, PAPER], [4, 2, INK], [8, 2, INK], [5, 1, INK], [6, 1, PAPER], [7, 1, INK], [6, 0, INK]] as [number, number, string][]) px(i, up, c);
  return dots;
}
/** What is over the head of the one facing so at frame k, if anything. */
function said(k: number, face: Face): Arrow | undefined {
  if (within(k, SAY, THINK)) return speaking(k - SAY, face) ? face === 1 ? "left" : "right" : undefined;
  if (within(k, IDEA, GO - 8)) return "up";
  if (within(k, GO - 8, GO + 4)) return "right";
  return undefined;
}
const speech = (face: Face, x: number) => ({
  x, y: -1.2 - AT.y,
  draw: (_s: Solids, k: number) => { const a = said(k, face); return a ? bubble(0, 3, a) : []; },
});

// The pebble.

const STONE = "#5e448b";
const stone = (s: Solids, x: number, y: number, z: number) => { s.ball(STONE, x, y, z, .24, .85); };
/** Its flights: the frame of the windup, the block thrown from, and the block it lands on until it is picked up. */
const THROWS = [[TOSS1, 33, 37, PICK1], [TOSS2, 34, 32, PICK2], [TOSS3, 33, 35, PICK3]];
/** Where it is while out of the hand: x, y, z from the activity's middle. */
function pebble(k: number): [number, number, number] | undefined {
  for (const [a, from, to, pick] of THROWS) {
    if (!within(k, a + LET, pick + 6)) continue;
    const t = part(k, a + LET, a + LAND), bounce = .22 * Math.sin(Math.PI * part(k, a + LAND, a + LAND + 5));
    const x = block(from + (to - from) * t) + (to > from ? .5 : -.5) * (1 - t);
    return [x, -1.52 - AT.y, .17 + 1.1 * (1 - t) + 1.6 * Math.sin(Math.PI * t) + bounce];
  }
  return undefined;
}

function pose(seat: number, k: number): Pose {
  if (seat) return friend(k);
  const p = thrower(k);
  if (pebble(k)) return p;
  // In the hand on our side, or the only one raised.
  return { ...p, hold: (s, b, hands) => {
    const i = p.arms?.findIndex((a) => a[0] === (b.face === 0 ? 1 : near(b.face))) ?? -1, h = hands[i];
    if (h) stone(s, h[0], h[1] - .12, h[2]);
  } };
}

export default {
  loop: LOOP,
  when: ["recess", "clubs"],
  seats: [{ x: 0, y: 0, face: 1 }, { x: WAIT.x - AT.x, y: WAIT.y - AT.y, face: 0 }],
  least: 2,
  pose,
  stand: [
    { x: (k) => pebble(k)?.[0] ?? 0, y: -1.52 - AT.y, draw: (s, k) => { const p = pebble(k); if (p) stone(s, 0, 0, p[2]); } },
    speech(1, block(34.1)),
    speech(3, FACE_OFF.x - AT.x),
  ],
} satisfies Act;
