/** A small moment at the ticket office (buildings/round.1): a go at touching the stripy awning. Jump: just short.
 *  A harder jump, both arms up: so nearly. Back off to one side, paw the ground, run, and leap: BONK, with the head.
 *  The awning wobbles, and they sit down underneath it, as pleased as can be. Every kind jumps its own height, so that
 *  all miss by the same little bit twice and reach it the third time. */
import type { Dot, Solids } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Face, Hold, Pose } from "../../../../../src/life/figure";
import { span, swing } from "../../../../../src/life/motion";
import { C45, px, stamp } from "../../../../../src/life/pixels";

const LOOP = 252;
/** The frames at which things happen. */
const OUT = 8, LOOK = 20, ONE = 36, TWO = 74, SIDE = 102, READY = 122, RUN = 140, LEAP = 156, BONK = 166, SIT = 177, UP = 222, HOME = 228;
/** How far toward us of the seat they jump, so that the tallest stands clear below the awning; and where the run starts. */
const D = -1.6, FAR = 1.9;
/** The awning's lower edge on screen (y + z), from the seat. */
const EDGE = 1.88;

const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
const within = (k: number, a: number, b: number) => k >= a && k < b;
/** Up and down again, quick off the ground and slow at the top. */
const arc = (t: number) => (t <= 0 || t >= 1 ? 0 : 4 * t * (1 - t));

/** The highest the camera sees of them (y + z), standing on the ground. */
function crown(s: Solids) {
  return Math.max(...s.list.map((q) => q.kind === "ball" ? q.c[1] + q.c[2] + q.r * Math.hypot(1, q.tall)
    : q.kind === "cone" && q.axis === 2 ? q.c[1] + q.r1 + q.hi[2] : q.hi[1] + q.hi[2]));
}
/** Raises them `much` of the way to where their top is `over` above the awning's edge (below it, if negative). */
const jump = (much: number, over: number): Hold => (s, p: Body) => {
  p.pose.hop = much * (EDGE + over - (p.pose.dy ?? 0) - crown(s));
};

/** Little puffs kicked up behind their heels, on the side they come from. */
const dust = (age: number): Hold => () => {
  if (age < 0 || age >= 8) return [];
  const x = .6 + age * .07, z = .08 + age * .03;
  const dots: Dot[] = [[x, 0, z, "#faf3e0"], [x + .1, 0, z, "#e9dabc"], [x, 0, z + .14, "#faf3e0"]];
  if (age < 5) dots.push([x + .1, 0, z + .14, "#e9dabc"], [x + .25, 0, z + .3, "#faf3e0"]);
  return dots;
};

const HEART = [".a.a.",
               "alaaa",
               "aaaaa",
               ".aaa.",
               "..a.."];
/** A heart floating up from their head, born at the given ages ago: so very pleased. */
const hearts = (...ages: number[]): Hold => (s) => {
  const top = Math.floor(crown(s) * C45 * 10);
  return ages.flatMap((age) => (age < 0 || age >= 16 ? [] : stamp(HEART, { a: "#e16052", l: "#eeada4" }, -2 + (age >= 6 && age < 12 ? 1 : 0), top + 6 + Math.floor(age / 3), -.5)));
};

const both = (out: number, forward: number, up: number): Arm[] => [[-1, out, forward, up], [1, out, forward, up]];

function pose(_seat: number, k: number): Pose {
  const blink = [4, 5, 24, 25, 62, 63, 98, 99, 244, 245].includes(k);
  if (k < OUT) return { blink };
  // Out from the door, to where there is room.
  if (k < LOOK) return { dy: D * ease(k, OUT, LOOK), step: Math.floor(k / 3) % 4 };
  const here: Pose = { dy: D, face: 2, blink };
  if (k < ONE - 6) return { ...here, lean: -.05 * ease(k, LOOK + 2, LOOK + 6) };
  // The first jump: one arm.
  if (k < ONE) return { ...here, hold: (_s, p) => { p.pose.hop = -.14 * ease(k, ONE - 6, ONE - 1); } };
  if (k < ONE + 16) {
    const t = span(k, ONE, ONE + 14);
    return { ...here, arms: t < 1 ? [[-1, .12, 0, -.3], [1, .22, 0, .46]] : [], hold: jump(arc(t), -.28) };
  }
  if (k < TWO - 10) return { ...here, face: within(k, 56, TWO - 10) ? 0 : 2, lean: within(k, 56, 60) ? -.06 : within(k, 60, 64) ? .06 : 0, arms: within(k, 56, 64) ? both(.3, 0, -.14) : [] };
  // The second: a deeper crouch and both arms, as high as they go.
  if (k < TWO) return { ...here, arms: both(.2, -.2, -.3), hold: (_s, p) => { p.pose.hop = -.28 * ease(k, TWO - 10, TWO - 3); } };
  if (k < TWO + 17) {
    const t = span(k, TWO, TWO + 17);
    return { ...here, arms: t < .9 ? both(.24, 0, .45) : [], hold: jump(arc(t), -.14) };
  }
  // Hmph. A look at us, and an idea.
  if (k < SIDE) return { dy: D, face: 0, blink, lean: within(k, 93, 97) ? -.04 : 0, hop: k >= 97 ? .14 * arc(span(k, 97, SIDE)) : 0, arms: k >= 97 ? both(.34, 0, .18) : [] };
  if (k < READY) return { dy: D, dx: FAR * ease(k, SIDE, READY), face: 1, step: Math.floor(k / 3) % 4 };
  const back: Pose = { dy: D, dx: FAR, face: 3 };
  // On their marks: two scrapes of the foot.
  if (k < RUN) {
    const scrape = within(k, 126, 130) || within(k, 133, 137);
    const age = k >= 133 ? k - 133 : k - 126;
    return { ...back, lean: -.1 * ease(k, READY, READY + 4), step: scrape ? 1 : undefined, arms: [[-1, .06, -.35, -.2], [1, .06, -.35, -.2]], hold: dust(age), blink: k === 139 };
  }
  // The run.
  if (k < LEAP) {
    const t = span(k, RUN, LEAP), far = t * t * (1.6 - .6 * t), pump = Math.floor((k - RUN) / 3) % 2;
    return {
      ...back, dx: FAR + (.45 - FAR) * far, step: Math.floor((k - RUN) / 2) % 4, hop: pump ? .12 : 0,
      arms: [[-1, .06, pump ? .35 : -.35, -.18], [1, .06, pump ? -.35 : .35, -.18]], hold: k >= RUN + 4 ? dust((k - RUN) % 8) : undefined,
    };
  }
  // The leap, head first, arms swept down and back.
  if (k < SIT) {
    // Up to the edge and a pixel or two past it, a moment there, and down.
    const much = k < BONK ? Math.sin((Math.PI / 2) * span(k, LEAP, BONK)) : k < BONK + 3 ? 1 : 1 - span(k, BONK + 3, SIT) ** 2;
    return { dy: D, dx: .45 * (1 - span(k, LEAP, BONK)), face: 3, blink: k >= BONK, arms: k < BONK ? both(.06, -.35, -.2) : both(.06, .3, -.2), hold: jump(much, .32) };
  }
  // Down they sit, with a bounce, and beam: eyes shut, swaying, chin up.
  if (k < UP) {
    const bounce = .2 * arc(span(k, SIT, SIT + 8)), sway = k >= 190 ? .07 * Math.sin((k - 190) / 4.5) * (1 - ease(k, 214, UP)) : 0;
    const clap = within(k, 196, 214) && Math.floor(k / 5) % 2;
    return {
      dy: D, face: 3, sit: true, lean: sway, hop: bounce, hold: hearts(k - 188, k - 206), blink: !within(k, 184, 190) && k < 216,
      arms: within(k, 196, 214) ? both(.04, .36, clap ? .02 : -.14) : both(.06, -.2, -.3),
    };
  }
  if (k < HOME) return { dy: D, face: k < UP + 3 ? 3 : 2, hop: .08 * arc(span(k, UP, HOME)) };
  if (k < LOOP - 8) return { dy: D * (1 - ease(k, HOME, LOOP - 8)), face: 2, step: Math.floor(k / 3) % 4 };
  return { blink };
}

// ---- The awning, over itself. ----

/** awning.png's own pixels, its top left one 8 left of the door's middle and 16 rows above the building's foot. */
const AWNING = ["aaabccccaabbcccc",
                "ddddeeeeddddeeee",
                "ddddeeeeddddeeee",
                "bbbbccccbbbbcccc",
                "fbbbccccbbbbcccg",
                "faaaccccaaaacccg",
                "hdddeeeeddddeeei",
                "hddhieeihddhieei",
                ".hh..ii..hh..ii."];
const INK = { a: "#ffeea2", b: "#f9cc69", c: "#faf3e0", d: "#e3b347", e: "#c8c1c8", f: "#a57c5f", g: "#8b7cac", h: "#724f40", i: "#745f99" };
/** What building.png has behind it, row for row. */
const BEHIND = ["hhhhhhhhhhhhhhhh",
                "ffffffffffffffff",
                "ffffffffffffffff",
                "hhhhhhhhhhhhhhhh",
                "eeeeeeeeeeeeeeee",
                "eejkkkjkkkjkkkee",
                "eejkkkjkkkjkkkee",
                "eejkkkjkkkjkkkee",
                "eejkkkjkkkjkkkee"];
const WALL: Record<string, string> = { f: "#a57c5f", h: "#8d7165", e: "#c8c1c8", j: "#30151b", k: "#3a2532" };
/** How far up it goes, in pixels at its middle, frame by frame from the bonk: up, down past, up a little, still. */
const WOBBLE = [2, 2, 2, 1, 0, -1, -1, -1, 0, 0, 1, 1, 1, 0, 0, -1, -1];

/** The stand's place, .75 behind the seat, is the building's foot in the middle of the door. */
function awning(_s: Solids, k: number): Dot[] | void {
  const up = WOBBLE[k - BONK];
  if (!up) return;
  return [...AWNING[0]].flatMap((_, i) => {
    // Less at its ends than in its middle.
    const lift = i < 2 || i > 13 ? 0 : i < 5 || i > 10 ? Math.sign(up) : up;
    return Array.from({ length: 13 }, (_, n): Dot[] => {
      // Row n here is row n - 3 of the awning, from as far above it as it rises to a row below its foot.
      const now = AWNING[n - 3 + lift]?.[i] ?? ".", was = AWNING[n - 3]?.[i] ?? ".";
      if (now !== ".") return stamp([now], INK, i - 8, 19 - n);
      return was !== "." ? [px(i - 8, 19 - n, WALL[BEHIND[n - 3][i]])] : [];
    }).flat();
  });
}

/** Three short strokes to each side of where the head struck. */
function bonk(_s: Solids, k: number): Dot[] {
  const t = k - BONK;
  if (t < 0 || t >= 12) return [];
  const far = t < 4 ? 0 : t < 8 ? 1 : 2;
  return [-1, 1].flatMap((q) => [[10, 6, 1, -1], [10, 10, 1, 0], [10, 14, 1, 1]].flatMap(([c, r, dc, dr]) =>
    [far, far + 1].map((d) => px(q < 0 ? -c - 1 - d * dc : c + d * dc, r + d * dr, t < 8 ? "#faf3e0" : "#ffeea2"))));
}

/** Twinkles beside them as they beam. */
function pleased(_s: Solids, k: number): Dot[] {
  return [[184, -8, 9], [196, 8, 12], [208, -9, 4]].flatMap(([born, c, r]) => {
    const age = k - born;
    if (age < 0 || age >= 14) return [];
    const big = age >= 3 && age < 11;
    return [px(c, r, "#faf3e0"), ...(big ? [px(c - 1, r, "#ffeea2"), px(c + 1, r, "#ffeea2"), px(c, r - 1, "#ffeea2"), px(c, r + 1, "#ffeea2")] : [])];
  });
}

export default {
  loop: LOOP,
  when: [],
  seats: [{ x: 0, y: 0, face: 0 as Face }],
  least: 1,
  pose,
  stand: [{ x: 0, y: .75, draw: awning }, { x: 0, y: .74, draw: bonk }, { x: 0, y: D + .05, draw: pleased }],
} satisfies Act;
