/** Morning exercises on little mats. One leads, facing us: up on tiptoe, over to one side, to the other, down low and up
 *  again, at the pace of a slow breath. The others copy a beat late, each in their own way: one exactly; one who leans
 *  the wrong way, peeks, and puts it right; one who wobbles on tiptoe; and one asleep sitting up, who joins in for the
 *  last move only and nods off again. */
import type { Dot, Solids } from "../../../../../src/life/draw";
import { lighter, type Act, type Arm, type Face, type Pose, type Thing } from "../../../../../src/life/figure";
import { mod, smooth, span, swing } from "../../../../../src/life/motion";

const LOOP = 96, BEAT = 8;
const SEATS: { x: number; y: number; face: Face }[] = [
  { x: 0, y: 1.6, face: 0 }, { x: -1.3, y: -1.55, face: 2 }, { x: 1.3, y: -1.7, face: 2 }, { x: -2.85, y: .55, face: 1 }, { x: 2.85, y: .45, face: 3 }];

/** 0, up to 1 from a to b, and back to 0 from c to d. */
const bump = (k: number, a: number, b: number, c: number, d: number) => swing(span(k, a, b)) - swing(span(k, c, d));

// The routine, by the leader's clock.
const reach = (t: number) => bump(t, 2, 18, 60, 70);       // arms up
const toes = (t: number) => bump(t, 8, 18, 24, 31);        // up on tiptoe
const side = (t: number) => bump(t, 43, 53, 59, 67) - bump(t, 24, 34, 43, 53);   // over to the left (-1), then the right (1)
const sink = (t: number) => bump(t, 66, 75, 80, 90);

const mix = (a: number, b: number, u: number) => a + (b - a) * u;
type Limb = [out: number, forward: number, up: number];
const toward = (a: Limb, b: Limb, u: number): Limb => [mix(a[0], b[0], u), mix(a[1], b[1], u), mix(a[2], b[2], u)];

const REST: Limb = [.14, .03, -.3], UP: Limb = [.37, 0, .4], OVER: Limb = [.2, 0, .5], AWAY: Limb = [.54, 0, -.02], LOW: Limb = [.48, .14, -.02];

/** The move as seen from the front or the back: `over` is which way on screen (-1 to 1). */
function move(face: 0 | 2, up: number, over: number, down: number, tip: number): Pose {
  const flip = face === 0 ? 1 : -1, a = Math.abs(over), way = Math.sign(over);
  const arms = ([-1, 1] as const).map((q): Arm => {   // q: the side on screen
    let p = toward(REST, UP, up);
    p = toward(p, q === way ? AWAY : OVER, a * up);
    p = toward(p, LOW, down);
    return [(q * flip) as -1 | 1, ...p];
  });
  return { arms, lean: .15 * over * flip, dx: .2 * over, hop: .16 * tip - .24 * down };
}

const blinks = (k: number, ...at: number[]) => at.some((a) => mod(k - a, LOOP) < 2);

function leader(k: number): Pose {
  const t = mod(k, LOOP);
  // Shuts its eyes to breathe out, at the bottom.
  return { ...move(0, reach(t), side(t), sink(t), toes(t)), blink: (t >= 74 && t < 82) || blinks(k, 20) };
}

/** Does just what it sees. */
function exact(k: number): Pose {
  const t = mod(k - BEAT, LOOP);
  return { ...move(2, reach(t), side(t), sink(t), toes(t)), blink: blinks(k, 30) };
}

/** Each lean starts the wrong way; a look at the neighbour, and over it goes to the right one. */
function muddled(k: number): Pose {
  const t = mod(k - BEAT, LOOP);
  // Right when it should be left, put right; then still left when it should be right, put right again.
  const go = (a: number, b: number) => swing(span(t, a, b));
  const o = go(24, 31) - 2 * go(40, 47) + 2 * go(57, 64) - go(64, 71);
  const peek = (t >= 33 && t < 40) || (t >= 50 && t < 57);
  const q = move(2, reach(t), o, sink(t), toes(t));
  if (!peek) return { ...q, blink: blinks(k, 90) };
  // Turns its head (all of it) to see, arms still up where they were.
  return { ...q, face: 3, lean: 0, arms: [[-1, .06, .1, .35], [1, .04, .2, -.36]], blink: t === 37 || t === 56 };
}

/** Never quite steady up there: rocks, arms going round, catches itself. */
function wobbly(k: number): Pose {
  const t = mod(k - BEAT, LOOP);
  const up = reach(t), down = sink(t), tip = bump(t, 8, 18, 34, 41);
  const w = bump(t, 16, 22, 33, 41), s = Math.sin(2 * Math.PI * (t - 16) / 12) * w;
  const over = side(t) * (1 - w);
  const arms = ([-1, 1] as const).map((q): Arm => {
    let p = toward(REST, [.08, .3, .42], up);
    p = toward(p, [.1, .2 + .3 * q * s, .26 + .18 * q * s], w);
    p = toward(p, [.08, .5, -.1], down);
    return [q, ...p];
  });
  return { arms, dx: .24 * s + .25 * over, hop: .2 * tip + .1 * Math.abs(s) - .24 * down, blink: blinks(k, 62) };
}

/** Sitting with its eyes shut, breathing. Up with a great stretch as the others rise, and down again. */
function sleepy(k: number): Pose {
  const t = mod(k - BEAT - 72, LOOP);   // 0 is just before the leader's rise
  const breath = Math.sin(2 * Math.PI * k / 48);
  if (t >= 10 && t < 34) {
    const u = bump(t, 10, 18, 25, 33);
    const arms = ([-1, 1] as const).map((q): Arm => [q, ...toward([.1, .2, -.25], [.14, q < 0 ? .22 : -.12, .48], u)]);
    return { arms, hop: -.24 * (1 - smooth(u * 1.5)) + .1 * bump(t, 17, 21, 23, 26), blink: t < 14 || t >= 29 };
  }
  return { sit: true, blink: true, hop: .06 * Math.max(0, breath) };
}

const WHO = [leader, exact, muddled, wobbly, sleepy];
const pose = (i: number, k: number): Pose => WHO[i](k);

const MATS = ["#f2bd3a", "#3a9c97", "#ee9aa6", "#3f78c9", "#8662b3"];
function mats(s: Solids) {
  SEATS.forEach(({ x, y, face }, i) => {
    const across = face % 2 === 1, w = across ? 1.7 : 1.3, d = across ? .9 : 1.15, c = MATS[i];
    const cx = x + (face === 1 ? .15 : face === 3 ? -.15 : 0), y0 = y - d / 2;
    s.box(c, cx, y0, 0, w, d, .03);
    s.box(lighter(c, .45), cx, y0 + .14, 0, w - .28, d - .28, .045);
    s.box(c, cx, y0 + .26, 0, w - .52, d - .52, .06);
  });
}

/** A little radio playing the morning's tune, or the upgrade's own thing. */
function radio(s: Solids, k: number, thing?: Thing): Dot[] | void {
  if (thing) return thing(s, 0, 0, 0, k);
  s.box("#d9483f", 0, -.2, 0, 1.1, .4, .72);
  s.disc("cream", -.22, -.25, .34, .26, .06); s.disc("#8b5846", -.22, -.27, .34, .13, .04);
  s.disc("brass", .3, -.25, .26, .13, .06);
  s.box("cream", .3, -.24, .5, .3, .05, .12);
  for (const q of [-1, 1]) s.box("#38343f", q * .34, -.04, .72, .08, .08, .14);
  s.box("#38343f", 0, -.04, .86, .76, .08, .08);
  // One note at a time floats up, slowly.
  const a = mod(k, 48) / 36, m: Dot[] = [];
  if (a < 1) {
    const u = .45 + .12 * Math.round(Math.sin(a * 6)), z = 1.25 + 1.1 * a;
    for (const [c, r] of [[0, 0], [1, 0], [0, 1], [1, 1], [1, 2], [1, 3], [1, 4], [2, 4], [3, 3]]) m.push([u + c / 10, 0, z + r * .141, "#4d2b73"]);
  }
  return m;
}

export default {
  loop: LOOP,
  when: ["morning"],
  seats: SEATS,
  least: 2,
  pose,
  flat: [mats],
  stand: [{ x: 1.65, y: 1.75, draw: radio }],
} satisfies Act;
