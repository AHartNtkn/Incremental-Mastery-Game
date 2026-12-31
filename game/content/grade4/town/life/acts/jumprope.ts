/** Jump rope: two turn a long rope, slowly over the top and round again. One skips it neatly; a friend beside is always a
 *  touch late and flings its arms up. After a few turns the rope lies still, they all catch their breath, and off it
 *  goes again.
 *  The turners' hands are at a different height and reach on every kind of resident, so each turner draws its own end
 *  of the rope (in `hold`, from its real hand) up to a fixed point, and the middle is a piece of its own between the
 *  two points, behind the jumpers or in front of them as the rope goes round. */
import type { Dot, Solids, V3 } from "../../../../../src/life/draw";
import type { Act, Arm, Face, Hold, Pose, Thing } from "../../../../../src/life/figure";
import { mod, smooth, span } from "../../../../../src/life/motion";
import { line, px, spot, type Spot } from "../../../../../src/life/pixels";

const LOOP = 96;
const SEATS: { x: number; y: number; face: Face }[] = [{ x: -2.8, y: 0, face: 1 }, { x: 2.8, y: 0, face: 3 }, { x: -.4, y: 0, face: 0 }, { x: 1.1, y: 0, face: 0 }];

const REST = 14, RAMP = 14, TURNS = 4;   // frames the rope lies still; frames to get going and to stop; turns in between
const LIE = .1;                          // how far past the bottom it comes to lie, in turns: on the ground, a little in front
const FAST = 1 / (LOOP - REST - RAMP) * TURNS;

/** Turns made since the rope set off: gently up to speed, steady (17 frames a turn), gently to a stop. */
function turned(k: number): number {
  const t = mod(k, LOOP) - REST, T = LOOP - REST;
  if (t <= 0) return 0;
  if (t < RAMP) return FAST * t * t / (2 * RAMP);
  if (t <= T - RAMP) return FAST * (t - RAMP / 2);
  return TURNS - FAST * (T - t) ** 2 / (2 * RAMP);
}
/** Where the rope is round its turn: 0 over the top, then down behind, under (a half) and up in front. It lingers at the top. */
function angle(k: number): number {
  const u = LIE + turned(k);   // turns since it was last straight under
  return 2 * Math.PI * (u + .5) + .26 * Math.sin(2 * Math.PI * u);
}
/** The frames at which it passes under the feet. */
const UNDER = Array.from({ length: TURNS }, (_, j) => {
  let k = REST;
  while (turned(k) < j + 1 - LIE) k += .25;
  return k;
});

const JOIN = 1.6, AXIS = 1;   // where the middle piece ends; the height the rope turns about
/** How far the rope swings out at x, 1 in the middle. */
const belly = (x: number) => 1 - (x / 2.25) ** 2;
/** A point of the rope at x across; it brushes along the ground at the bottom. */
function rope(x: number, a: number): V3 {
  const w = belly(x);
  return [x, 1.05 * w * Math.sin(a), Math.max(.04, AXIS + 1.85 * w * Math.cos(a))];
}

const ROPE = "#c34a48", UNDERSIDE = "#6f0f32", FAR_ROPE = "#9e3443";
/** A run of points as a clean line one pixel wide; where it is near us, a second darker pixel under it. */
function cord(points: V3[], a: number): Dot[] {
  const near = Math.sin(a) < -.45 && Math.cos(a) < .3, far = Math.sin(a) > .35;   // near: low and in front, clear of faces
  const at = new Map<string, Spot>();
  for (let i = 0; i + 1 < points.length; i++) for (const q of line(spot(points[i]), spot(points[i + 1]))) at.set(`${q}`, q);
  const m: Dot[] = [];
  if (near) for (const [c, r] of at.values()) if (!at.has(`${[c, r - 1]}`)) m.push(px(c, r - 1, UNDERSIDE, points[0][1]));
  for (const [c, r] of at.values()) m.push(px(c, r, far ? FAR_ROPE : ROPE, points[0][1]));
  return m;
}

function middle(_s: Solids, k: number): Dot[] {
  const a = angle(k);
  return cord(Array.from({ length: 39 }, (_, i) => rope(-JOIN + 2 * JOIN * i / 38, a)), a);
}

/** A turner's end: from its hand to where the middle piece begins, meeting it at the same slope, with a yellow grip. */
const end = (seat: number, k: number): Hold => (_s, _p, hands) => {
  const a = angle(k), side = seat ? 1 : -1, x0 = SEATS[seat].x, hand = hands[0];
  const join = rope(side * JOIN, a), before = rope(side * (JOIN - .1), a);
  const reach = Math.abs(x0 + hand[0] - join[0]) * .5;
  const bend: V3 = [join[0] + side * reach, join[1] + (join[1] - before[1]) * 10 * reach, Math.max(.04, join[2] + (join[2] - before[2]) * 10 * reach)];
  const from: V3 = [x0 + hand[0], hand[1], hand[2]];
  // On screen (depth and height together) the bend stays between the two it joins, so that low hands make no hump.
  const up = (v: V3) => v[1] + v[2], lo = Math.min(up(from), up(join)), hi = Math.max(up(from), up(join));
  bend[2] += Math.min(hi, Math.max(lo, up(bend))) - up(bend);
  const points = Array.from({ length: 13 }, (_, i): V3 => {
    const t = i / 12, at = (j: 0 | 1 | 2) => (1 - t) ** 2 * from[j] + 2 * t * (1 - t) * bend[j] + t * t * join[j];
    return [at(0) - x0, at(1), at(2)];
  });
  const m = cord(points, a), [c, r] = spot(hand);
  // The grip, and the hand closed round it.
  for (const [e, f, colour] of [[0, 0, "#38343f"], [-side, 0, "#f9cc69"], [-2 * side, 0, "#e3b347"], [side, 0, "#f9cc69"]] as const) m.push(px(c + e, r + f, colour, hand[1]));
  return m;
};

/** 0 to 1 and back over a spell of frames. */
const spell = (k: number, a: number, b: number, fade = 5) => smooth(span(k, a, a + fade)) * (1 - smooth(span(k, b - fade, b)));
/** Catching one's breath while the rope lies still: two slow heaves. */
const puff = (k: number, shift = 0) => {
  const t = mod(k - shift, LOOP);
  return t < 18 ? Math.sin(Math.PI * t / 9) ** 2 : 0;
};

/** A skip over the rope at each pass, `late` frames after it: a little crouch, up, and a soft landing. */
function skip(k: number, late: number, high: number): [hop: number, up: number] {
  for (const under of UNDER) {
    const t = mod(k - under - late + LOOP / 2, LOOP) - LOOP / 2;   // frames from the top of the skip
    if (Math.abs(t) < 4.5) { const u = Math.cos(Math.PI * t / 9); return [high * u ** .8, u]; }
    if (Math.abs(t) < 6.5) return [-.07, 0];
  }
  return [0, 0];
}

function turner(i: number, k: number): Pose {
  // The near hand goes round with the rope; the other rests, and swings a little for balance.
  const a = angle(k), near = i ? 1 : -1;
  const calm = puff(k, i ? 3 : 0);
  const arms: Arm[] = [[near, -.15 * Math.sin(a), .34 + .02 * Math.cos(a), -.14 + .2 * Math.cos(a) - .04 * calm], [i ? -1 : 1, .06, .04, -.34 + .05 * calm]];
  return { arms, hold: end(i, k), blink: mod(k - (i ? 61 : 27), LOOP) < 2 || (mod(k - (i ? 7 : 4), LOOP) < 3) };
}

function pose(i: number, k: number): Pose {
  if (i < 2) return turner(i, k);
  const both = (out: number, forward: number, up: number): Arm[] => [[-1, out, forward, up], [1, out, forward, up]];
  if (i === 2) {   // neat: elbows in, hands out a touch as it goes up; at the rest, hands on knees and two heaves
    const [hop, u] = skip(k, 0, .48), rest = spell(mod(k + 3, LOOP), 0, 18), heave = puff(k, 1);
    return {
      hop: hop - (heave > .5 ? .07 : 0), arms: both(.18 + .1 * u - .08 * rest, .08 + .14 * rest, -.24 + .14 * u - .13 * rest),
      blink: mod(k - 9, LOOP) < 3 || mod(k - 55, LOOP) < 2,
    };
  }
  // Late, and all arms. When the rope stops it fans itself with one of them.
  const [hop, u] = skip(k, 2, .42), fan = spell(mod(k + 4, LOOP), 2, 22);
  const arms = both(.28 + .08 * u, .03, -.2 + .5 * u);
  if (fan) arms[1] = [1, .28 - .04 * fan, .03 - .03 * fan, -.2 + (.58 + .09 * Math.sin(2 * Math.PI * k / 8)) * fan];
  return { hop, arms, lean: .06 * u - .05 * fan, blink: (k > 1 && k < 13) || mod(k - 71, LOOP) < 2 };
}

/** What the rope came in, when it is an upgrade's own. */
function bag(s: Solids, k: number, thing?: Thing): Dot[] | void {
  if (thing) return thing(s, 0, 0, 0, k);
}

export default {
  loop: LOOP,
  when: ["recess"],
  seats: SEATS,
  least: 3,
  pose,
  stand: [
    { x: 0, y: (k) => (Math.sin(angle(k)) > 0 ? .06 : -.06), draw: middle },
    { x: -3.9, y: -.75, draw: bag },
  ],
} satisfies Act;
