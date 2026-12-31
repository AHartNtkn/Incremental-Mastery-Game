/** A small moment on the number walk before The Round (buildings/round.1): someone stands on one foot on the yellow
 *  halfway block and teeters toward green, then toward red, further each time, both arms flapping; hangs right out over
 *  the green end for one long held breath; and at last comes back, tips over the other way, hops onto red and bows.
 *  Then they stroll back to the middle. */
import { MATERIALS, type Dot, type Solids } from "../../../../../src/life/draw";
import type { Act, Arm, Hold, Pose } from "../../../../../src/life/figure";
import { mod, span, swing } from "../../../../../src/life/motion";

/** The frames at which things happen. */
const FOOT = 10, TEETER = 24, FLAP = 104, HANG = 134, BACK = 162, HOP = 184, LAND = 194, BOW = 200, WALK = 230, HOME = 246;
const LOOP = 252;
/** From the middle of the yellow block to the middle of the first red one (number-walk.py). */
const RED = 1.05;
/** They stand near the block's front edge, clear of the dark door, and their feet shuffle a little the way they tip. */
const NEARER = -.3, SLIDE = .35;

const mix = (a: number, b: number, t: number) => a + (b - a) * t;
const ease = (k: number, a: number, b: number) => swing(span(k, a, b));

/** How far they tip, toward green (less than 0) or red: [frame, lean], eased from each to the next. */
const TIP: [number, number][] = [
  [TEETER, 0], [34, -.09], [48, .13], [64, -.19], [84, .24], [FLAP, -.22], [112, .13], [120, -.17], [HANG, -.32],
  [BACK, -.34], [176, .02], [HOP, .26], [LAND, .06], [BOW, 0],
];
function tip(k: number) {
  let v = 0;
  for (let i = 1; i < TIP.length; i++) if (k > TIP[i - 1][0]) v = mix(TIP[i - 1][1], TIP[i][1], ease(k, TIP[i - 1][0], TIP[i][0]));
  return v;
}

/** Where they are along the walk. */
const X = (k: number) => (k < WALK ? RED * span(Math.min(LAND, Math.max(HOP, k)), HOP, LAND) : RED * (1 - ease(k, WALK, HOME)));

/** How far up the right foot is, 0 to 1: it kicks out higher the further they tip the other way. */
const raised = (k: number) => (ease(k, FOOT, FOOT + 10) - ease(k, HOP + 3, LAND)) * Math.min(1.15, Math.max(.55, .75 - 2 * tip(k)));

/** Standing on one leg: the right one is taken off and drawn again, bent out to the side. Kinds that walk on something
 *  of their own keep it, and only lean. */
function oneFoot(s: Solids, k: number) {
  const up = raised(k);
  if (up <= .02) return;
  const legs = s.list.filter((q) => q.colour === MATERIALS.black && ((q.kind === "cone" && q.r0 === .07) || (q.kind === "ball" && q.r === .13 && q.tall === .7)));
  const right = legs.filter((q) => q.kind !== "poly" && q.c[0] > 0), shin = right.find((q) => q.kind === "cone");
  if (!shin || shin.kind !== "cone") return;
  s.list = s.list.filter((q) => !right.includes(q));
  const x = shin.c[0], h = shin.length + .08;
  const knee = [x + .3 * up, mix(h * .45, h * .82, up)], foot = [x + .58 * up, mix(.08, h * .72, up)];
  for (let i = 0; i <= 5; i++) {
    s.ball("black", mix(x, knee[0], i / 5), -.08, mix(h, knee[1], i / 5), .08);
    s.ball("black", mix(knee[0], foot[0], i / 5), -.08, mix(knee[1], foot[1], i / 5), .08);
  }
  s.ball("black", foot[0] + .05, -.12, foot[1], .14, .75);
}

const SWEAT = "#7bb4e0", PALE = "#b0d3db", WHITE = "#faf3e0", MARK = "#2b2140";

const extras = (k: number): Hold => (s, p, hands) => {
  // Mittens, so that the arms' seesaw and flapping can be followed at a glance.
  for (const h of hands) s.ball("black", ...h, .13);
  oneFoot(s, k);
  const dots: Dot[] = [];
  const top = Math.max(...s.list.map((q) => q.hi[2])), half = Math.max(...s.list.filter((q) => q.hi[2] > top - .8).map((q) => q.hi[0]));
  const y = -.5;
  // The held breath: a drop of sweat swells by their head, on the side they aren't falling to, and slides.
  if (k >= HANG + 6 && k < BACK + 6) {
    const x = half + .2, z = (p.eyeline ?? top - .4) + .3 - .5 * ease(k, HANG + 14, BACK + 6);
    dots.push([x, y, z + .28, PALE], [x, y, z + .14, SWEAT], [x, y, z, SWEAT], [x + .1, y, z, SWEAT], [x - .1, y, z, PALE]);
  }
  // Air pushed about by all that flapping.
  if (k >= FLAP && k < HANG - 2 && mod(k - FLAP, 8) < 5) {
    for (const q of [-1, 1]) {
      const x = p.at(1)[0] + q * (half + .55);
      for (const [dx, z] of [[0, .7], [.1, .84], [.1, .98], [0, 1.12]]) dots.push([x + q * dx, y, z, WHITE]);
    }
  }
  // A little puff where they land.
  if (k >= LAND && k < LAND + 8) {
    const t = ease(k, LAND, LAND + 8);
    for (const q of [-1, 1]) {
      const x = q * (.42 + .3 * t);
      dots.push([x, y, .08, WHITE], [x + q * .1, y, .22 + .14 * t, WHITE], [x + q * .2, y, .08, PALE]);
    }
  }
  return dots;
};

/** Both hands out to the sides, the one toward green `l` up from its shoulder, the one toward red `r`. */
const wings = (l: number, r: number, out = .52): Arm[] => [[-1, out, .02, l], [1, out, .02, r]];

function pose(_seat: number, k: number): Pose {
  const p: Pose = { dx: X(k) + SLIDE * tip(k), dy: NEARER * (ease(k, 0, FOOT) - ease(k, HOME - 4, LOOP - 1)), lean: tip(k), hold: extras(k), blink: [6, 7, 21, 22, 228, 229].includes(k) };
  const lean = p.lean!;
  if (k < FOOT) return p;
  if (k < TEETER) {
    // Arms out, and up comes a foot.
    const t = ease(k, FOOT, FOOT + 10);
    return { ...p, arms: wings(mix(-.3, .06, t), mix(-.3, .06, t), mix(.14, .52, t)) };
  }
  if (k < FLAP) {
    // Seesaw arms: the high one is on the side away from the fall.
    const t = Math.max(-.36, Math.min(.36, lean * 1.7));
    return { ...p, arms: wings(.06 + t, .06 - t) };
  }
  if (k < HANG) {
    // Flap, both together.
    const a = .06 + .34 * Math.sin(((k - FLAP) / 8) * 2 * Math.PI);
    return { ...p, arms: wings(a, a, .46) };
  }
  if (k < BACK) {
    // Stock still, right out over the green. Only the far hand makes one tiny circle.
    const a = Math.PI * 2 * span(k, HANG + 14, HANG + 24), on = k >= HANG + 14 && k < HANG + 24;
    return { ...p, arms: wings(-.12, .36 + (on ? .08 * Math.sin(a) : 0), .5) };
  }
  if (k < HOP) {
    // Saved, with all the flapping there is left.
    const a = .08 + .32 * Math.sin(((k - BACK) / 8) * 2 * Math.PI);
    return { ...p, arms: wings(a, a, .46) };
  }
  if (k < LAND) {
    const t = span(k, HOP, LAND);
    return { ...p, hop: .5 * Math.sin(Math.PI * t), blink: false, arms: wings(.36, .36, .36) };
  }
  if (k < BOW) {
    const down = Math.sin(Math.PI * span(k, LAND, BOW));
    return { ...p, hop: -.1 * down, arms: wings(.1, .1) };
  }
  if (k < WALK) {
    // Ta-da, and a deep bow: arms swept wide and back, eyes shut.
    const up = ease(k, BOW, BOW + 5), down = ease(k, BOW + 9, BOW + 15) - ease(k, WALK - 7, WALK - 1);
    const arms = ([-1, 1] as const).map((q): Arm => [q, .34 + .12 * down, -.14 * down, mix(.1, .38, up) * (1 - down) - .12 * down - .4 * ease(k, WALK - 6, WALK - 1)]);
    return { ...p, hop: -.26 * down, blink: down > .4, arms };
  }
  if (k < HOME) return { ...p, face: 3, step: Math.floor((k - WALK) / 3) % 4, hop: .06 * Math.sin(Math.PI * span(k, WALK, HOME)) };
  return p;
}

export default {
  loop: LOOP,
  when: [],
  seats: [{ x: 0, y: 0, face: 0 }],
  least: 1,
  pose,
} satisfies Act;
