/** On the roof of perimeter.1, two polish the great snail's shell. One rubs it in slow circles until it gleams, then
 *  stops to pull faces in it: the curved shell makes them wide, then tall, then cheeky. The friend with the box of cloths
 *  shakes with laughing, and has to take the cloth and finish the job. The snail loves every bit of it. */
import type { Dot, Solids, V3 } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Pose } from "../../../../../src/life/figure";
import { mod, span, swing } from "../../../../../src/life/motion";
import { px, spot, stamp } from "../../../../../src/life/pixels";
import { snail, type SnailPose } from "./great-snail@perimeter.1";

const LOOP = 384;
const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
const bump = (k: number, a: number, b: number, c: number, d: number) => ease(k, a, b) - ease(k, c, d);
const within = (k: number, a: number, b: number) => k >= a && k < b;

/** The snail's own place from the activity's middle. */
const SNAIL: V3 = [2.3, .95, -.08];
/** Where the box of cloths is waited with, from the polishing place. */
const B = { x: -1.1, y: -1.05 };
/** Nearer the shell, where the rubbing is done. */
const IN = { x: .3, y: .5 };

// Who has the cloth: the first one, then the friend from their meeting, then the first one again.
const GIVE = 252, BACK = 352;
const clothSeat = (k: number) => (within(k, GIVE, BACK) ? 1 : 0);
/** How long each has been rubbing, for where the cloth is on its circle, and how strongly it is rubbing. */
const rubbing = (k: number) => bump(k, 6, 20, 138, 150) + bump(k, 262, 272, 320, 330);
const circle = (k: number) => 2 * Math.PI * (k < 200 ? k - 8 : k - 262) / 30;

/** How clean the shell is. */
const shine = (k: number) => .5 * ease(k, 24, 90) + .3 * ease(k, 90, 148) + .2 * ease(k, 268, 322) - ease(k, 356, 380);

// ---- the snail ----

function snailPose(k: number): SnailPose {
  // Round its eyes come to see; shut in bliss; wide for the funny faces; shut again for the friend's turn.
  const watch = bump(k, 34, 52, 340, 366);
  const bliss = Math.max(bump(k, 82, 96, 150, 162), bump(k, 274, 288, 336, 348));
  const crane = bump(k, 160, 172, 232, 246);
  const blink = (at: number) => bump(k, at, at + 3, at + 4, at + 8);
  const eye = (late: number, lean: number, tall: number): NonNullable<SnailPose["eyes"]>[number] => ({
    lean: -lean * watch + .08 * bliss * Math.sin(2 * Math.PI * k / 64),
    tall: tall * crane + .22 * watch - .1 * bliss,
    look: [-.75 * watch, -.6 * watch],
    shut: Math.max(bliss, blink(20 + late), blink(68 + late), blink(206 + late), blink(372 + late)),
  });
  return {
    breath: .5 - .5 * Math.cos(2 * Math.PI * k / 48),
    mouth: .35 * bliss + .55 * bump(k, 196, 206, 236, 248),
    shine: shine(k),
    eyes: [eye(0, 0, .15), eye(4, .15, .25)],
  };
}

// The shell's face in the snail's own pixels.
const CX = -3, CY = 8;
const dot = (c: number, r: number, colour: string): Dot => px(c, r, colour, -.6);

/** A four pointed star with arms this long. */
function star(c: number, r: number, arm: number): Dot[] {
  if (arm < 1) return [];
  const m = [dot(c, r, "#ffffff")];
  for (let i = 1; i <= arm; i++) for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) m.push(dot(c + a * i, r + b * i, i < arm ? "#ffffff" : "#ffeea2"));
  if (arm > 2) for (const [a, b] of [[1, 1], [-1, 1], [1, -1], [-1, -1]]) m.push(dot(c + a, r + b, "#ffeea2"));
  return m;
}

/** Two bright slanting stripes, as on a window: they widen as the shell comes up clean, and stars wink. */
function gloss(k: number): Dot[] {
  const s = shine(k), m: Dot[] = [];
  if (s <= .05) return m;
  const reach = 13 * Math.min(1, s * 1.2);
  for (let i = -13; i <= 13; i++) for (let j = -13; j <= 13; j++) {
    if (i * i + j * j > 150) continue;
    const along = (i + j) / Math.SQRT2, across = (j - i) / Math.SQRT2;
    if (Math.abs(across - 1) > reach) continue;
    // A broad stripe and a narrow one beside it.
    if (along > 4 && along < 4 + 2.6 * s) m.push(dot(CX + i, CY + j, "#faf3e0"));
    else if (s > .45 && along > 8 && along < 9.1) m.push(dot(CX + i, CY + j, "#e6e3e3"));
  }
  const wink = (at: number, size: number, from: number) => (s < from ? 0 : Math.round(size * Math.max(0, Math.sin(2 * Math.PI * (k + at) / 48))));
  return [...m, ...star(CX + 7, CY + 9, wink(0, 4, .4)), ...star(CX + 9, CY - 6, wink(20, 3, .65)), ...star(CX - 5, CY + 11, wink(32, 3, .9))];
}

/** The face looking back out of the shell, bent by its curve: wide, then tall, then cheeky. */
function reflection(k: number): Dot[] {
  const shown = bump(k, 164, 172, 236, 244);
  if (shown <= .05) return [];
  const tall = bump(k, 188, 196, 212, 220), cheek = ease(k, 212, 220), wide = 1 - tall - cheek;
  const rx = shown * (9.5 * wide + 4.6 * tall + 6.5 * cheek), ry = shown * (5 * wide + 9.5 * tall + 6.5 * cheek);
  const ox = CX - 1, oy = CY + 2, m: Dot[] = [];
  for (let i = -11; i <= 11; i++) for (let j = -11; j <= 11; j++) {
    const d = (i / rx) ** 2 + (j / ry) ** 2;
    if (d <= 1) m.push(dot(ox + i, oy + j, d > .72 ? "#ac98c4" : i < -rx * .25 && j > ry * .25 ? "#faf3e0" : "#e6e3e3"));
  }
  if (shown < .9) return m;
  const ink = "#2b2140", at = (i: number, j: number, c = ink) => m.push(dot(ox + i, oy + j, c));
  const eye = (i: number, j: number) => { for (const a of [0, 1]) for (const b of [0, 1]) at(i + a, j + b); };
  if (wide > .5) {
    // Eyes far apart and a grin from ear to ear.
    eye(-6, 1); eye(4, 1);
    for (let i = -6; i <= 6; i++) at(i, Math.abs(i) > 4 ? -1 : -2);
    for (let i = -3; i <= 3; i++) at(i, -3);
  } else if (tall > .5) {
    // Eyes high and close, and a long round "oh".
    eye(-2, 3); eye(1, 3);
    for (let i = -1; i <= 1; i++) for (let j = -6; j <= -1; j++) if (i === 0 || (j > -6 && j < -1)) at(i, j, j < -3 ? "#c34a48" : ink);
  } else {
    // A wink and a tongue.
    eye(-4, 1);
    for (const i of [2, 3, 4]) at(i, 2);
    for (let i = -4; i <= 4; i++) at(i, Math.abs(i) > 3 ? -1 : -2);
    const wag = Math.floor(k / 6) % 2;
    for (let i = -1; i <= 2; i++) for (let j = -5; j <= -3; j++) if (j > -5 || (i > -1 && i < 2)) at(i + wag, j, i === 0 && j > -5 ? "#c34a48" : "#e16052");
  }
  return m;
}

// ---- the two of them ----

const DUSTER = { o: "#c97d24", y: "#ffd84a", l: "#fff3a0" };
/** The duster in the hand, and while it rubs, a pale swoosh behind it round its circle. */
function cloth(k: number, hand: V3): Dot[] {
  const r = rubbing(k), a = circle(k), [u, v] = spot(hand), y = hand[1] - .05, m: Dot[] = [];
  const dx = Math.round(r * (4 + 3.2 * Math.cos(a))) + 1, dy = Math.round(r * (3 + 3.2 * Math.sin(a)));
  if (r > .6) {
    const x = u + dx - Math.round(3.2 * Math.cos(a)), z = v + dy - Math.round(3.2 * Math.sin(a));
    for (let t = .5; t < 4.2; t += .08) {
      const c = x + Math.round(4.4 * Math.cos(a - t)), w = z + Math.round(4.4 * Math.sin(a - t));
      m.push(px(c, w, t < 2.6 ? "#ffffff" : "#c8c1c8", y));
      if (t < 2) m.push(px(c, w - 1, "#faf3e0", y));
    }
  }
  const flip = r > .5 && Math.cos(a) < 0;
  return [...m, ...stamp(flip
    ? [".ooooo..", "olllyyo.", "olyyyyyo", "oyyyyyyo", ".oyyoyyo", "..oo.oo."]
    : ["..ooooo.", ".oyylllo", "oyyyyylo", "oyyyyyyo", "oyyoyyo.", ".oo.oo.."], DUSTER, u + dx - 4, v + dy + 3, y)];
}

/** The box of cloths, its middle at (x, y) and its foot at z. */
function box(s: Solids, x: number, y: number, z: number) {
  s.box("wood", x, y - .25, z, .66, .5, .3);
  s.box("lightwood", x, y - .29, z + .24, .74, .58, .08);
  s.ball("blue", x - .17, y - .08, z + .36, .17);
  s.ball("pink", x + .15, y - .02, z + .38, .18);
  s.ball("white", x + .02, y + .08, z + .42, .14);
}

/** Who holds the box: the friend, then nobody, then the first one, then nobody, then the friend again. */
const boxSeat = (k: number) => (within(k, 236, 266) || within(k, 338, 366) ? -1 : within(k, 266, 338) ? 0 : 1);

/** Little marks of laughing that jump out above the head. */
function haha(k: number, p: Body): Dot[] {
  const [u, v] = spot([0, 0, (p.eyeline ?? 1.4) + 1]), out = Math.floor(k / 6) % 2;
  return [[-4, 0, -1], [0, 2, 0], [4, 0, 1]].flatMap(([c, r, a]) =>
    [0, 1, 2].map((i) => px(u + c + a * (i + out), v + r + i + out, i ? "#ffffff" : "#ffeea2", -.5)));
}

const laughing = (k: number) => bump(k, 176, 184, 232, 242);
const walkStep = (k: number) => Math.floor(k / 3) % 4;

function pose(seat: number, k: number): Pose {
  // 0 at the box, 1 at the shell.
  const first = seat === 0;
  const there = ease(k, 240, 264), home = ease(k, 340, 364);
  const near = first ? 1 - there + home : there - home;
  const walking = within(k, 240, 264) || within(k, 340, 364);
  const toShell = first ? k >= 340 : k < 300;
  // They pass each other on either side.
  const bow = walking ? (first ? -.45 : .45) * Math.sin(Math.PI * near) : 0;
  const atShell = Math.max(0, near * 2 - 1);
  const o: Pose = {
    dx: (first ? 0 : -B.x) + B.x * (1 - near) + IN.x * atShell + bow,
    dy: (first ? 0 : -B.y) + B.y * (1 - near) + IN.y * atShell,
    face: walking ? (toShell ? 1 : 3) : 1,
    step: walking ? walkStep(k) : undefined,
    blink: mod(k + (first ? 0 : 29), 96) < 3,
  };
  const has = clothSeat(k) === seat, box_ = boxSeat(k) === seat;
  let arms: Arm[] | undefined;

  if (has) {
    const r = rubbing(k), a = circle(k);
    arms = [[-1, 0, .2 + r * (.1 + .15 * Math.cos(a)), -.2 + r * (.46 + .18 * Math.sin(a))]];
  }
  if (box_) arms = [[-1, 0, .28, -.24], [1, 0, .28, -.24]];

  // The faces: down and wide, up and tall, then nose to the shell with a hand waggling.
  if (first && within(k, 150, 240)) {
    const squat = bump(k, 166, 174, 186, 194), stretch = bump(k, 190, 198, 210, 218), cheek = bump(k, 214, 222, 232, 240);
    o.sunk = .2 * squat;
    o.hop = .3 * stretch;
    o.dx! += .2 * cheek - .15 * bump(k, 152, 160, 164, 170);
    const wag = .1 * Math.sin(2 * Math.PI * k / 12) * cheek;
    arms = [[-1, 0, .12 + .25 * cheek + .1 * squat, -.08 + .5 * cheek + wag + .2 * stretch]];
    if (squat > .5 || stretch > .5) arms.push([1, 0, .35, squat > .5 ? .1 : .3]);
  }
  // The friend's shoulders shake, eyes squeezed shut.
  if (!first) {
    const l = laughing(k);
    if (l > .5) {
      o.blink = mod(k, 24) < 18;
      o.hop = .13 * l * Math.abs(Math.sin(Math.PI * k / 8));
      o.dx! += .06 * l * Math.sin(Math.PI * k / 8);
    } else if (within(k, 30, 160)) o.dx! += .08 * bump(k, 92, 102, 126, 136);
  }
  // A hop of joy from the one holding the box when it is all done.
  if (first && within(k, 322, 338)) o.hop = .25 * Math.sin(Math.PI * span(k, 322, 338));
  o.arms = arms;

  o.hold = (s, p, hands) => {
    const m: Dot[] = [];
    if (box_ && hands.length) box(s, hands[0][0] + .12, 0, hands[0][2] - .2);
    if (has && hands.length) m.push(...cloth(k, hands[0]));
    if (!first && laughing(k) > .6) m.push(...haha(k, p));
    return m;
  };
  return o;
}

export default {
  loop: LOOP,
  when: ["morning", "clubs"],
  seats: [{ x: 0, y: 0, face: 1 }, { x: B.x, y: B.y, face: 1 }],
  least: 2,
  instead: "great-snail@perimeter.1",
  pose,
  stand: [
    {
      x: SNAIL[0], y: SNAIL[1],
      draw: (s, k) => [...snail(s, snailPose(k), [0, 0, SNAIL[2]]), ...gloss(k), ...reflection(k)],
    },
    // The box, set down while they change places.
    { x: B.x + .7, y: B.y, draw: (s, k) => { if (boxSeat(k) < 0) box(s, 0, 0, 0); } },
  ],
} satisfies Act;
