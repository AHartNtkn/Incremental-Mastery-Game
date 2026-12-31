/** A little band at the back (drum, triangle, shaker) and whoever likes dancing in front, all on one slow beat. */
import type { Dot, Solids, V3 } from "../../../../../src/life/draw";
import type { Act, Arm, Face, Hold, Pose, Thing } from "../../../../../src/life/figure";
import { mod, smooth } from "../../../../../src/life/motion";
import { line, px, round, spot, type Spot } from "../../../../../src/life/pixels";

const B = 10, LOOP = 8 * B;   // one beat every 10 frames, eight beats to the round
const SEATS: { x: number; y: number; face: Face }[] = [{ x: -2.3, y: 1.4, face: 0 }, { x: 0, y: 1.4, face: 0 }, { x: 2.3, y: 1.4, face: 0 },
  { x: -1.0, y: -1.9, face: 0 }, { x: 1.3, y: -2.3, face: 0 }, { x: -3.8, y: -1.2, face: 0 }, { x: 3.6, y: -1.6, face: 0 }];

const wave = (k: number, period: number, shift = 0) => Math.sin(2 * Math.PI * (k - shift) / period);
/** 0 on the strike, 1 while waiting for it: up slowly, down a little quicker. */
function lift(k: number, at: number, every: number) {
  const d = mod(k - at, every);
  return d < every - 3 ? smooth(d / 4) : smooth((every - d) / 3);
}
/** A thin stick between two points, all of it as deep as the first. */
const stick = (a: V3, b: V3, colour: string): Dot[] => line(spot(a), spot(b)).map(([c, r]) => px(c, r, colour, a[1]));

// ---- the drum, a red tin with a cream head, and its sticks
const DY = -1.35, TOP = .88;
function drum(s: Solids, k: number, thing?: Thing): Dot[] | void {
  const y = DY - .01;   // its piece stands just behind the drummer, so that the sticks come over it
  if (thing) return thing(s, 0, y, 0, k);
  s.cyl("#e0ab3e", 0, y, 0, .52, .14); s.cyl("#d9483f", 0, y, .14, .49, .62); s.cyl("#e0ab3e", 0, y, .74, .52, .1); s.cyl("#f8efd8", 0, y, .8, .4, .06);
  // The cords, zigzag round the front.
  const m: Dot[] = [];
  for (let i = -4; i <= 4; i++) {
    const x = i * .1;
    m.push([x, y - Math.sqrt(.53 ** 2 - x * x), .24 + .14 * [0, 1, 2, 3, 2, 1][(i + 4) % 6], "#fff3d0"]);
  }
  return m;
}

const sticks = (k: number): Hold => (_s, _p, hands) => {
  const m: Dot[] = [];
  ([-1, 1] as const).forEach((q, i) => {
    const u = lift(k, i * B, 2 * B), tip: V3 = [q * (.17 + .55 * u), DY + .45 * u, TOP + .04 + .75 * u];
    const [cx, cy] = spot(tip);
    m.push(...stick(hands[i], tip, "#6b4330"));
    for (const [e, f, c] of [[0, 0, "#fff8e6"], [q, 0, "#fff8e6"], [0, 1, "#fff8e6"], [q, 1, "#f4e8cc"]] as const) m.push(px(cx + e, cy + f, c, tip[1]));
  });
  return m;
};

// ---- the triangle, hung from one hand, and its beater in the other
const triangle = (k: number): Hold => (_s, _p, hands) => {
  const [beater, top] = hands, u = lift(k, B, 2 * B), y = top[1], d = mod(k - B, 2 * B);
  const ring = d < 4 && d % 2 === 0 ? 1 : 0;   // it trembles once when struck
  const [x, cy] = spot(top), cx = x + ring, apex: Spot = [cx, cy - 1], L: Spot = [cx - 4, cy - 7], R: Spot = [cx + 4, cy - 7];
  const dot = ([c, r]: Spot, colour: string) => px(c, r, colour, y);
  const side = (a: Spot, b: Spot, colour: string) => line(a, b).map((q) => dot(q, colour));
  const m = [dot([cx - ring, cy], "#6b4330"), ...side(apex, L, "#33415f"), ...side(apex, R, "#33415f"), ...side(L, [R[0] - 2, R[1]], "#33415f")];
  m.push(dot([cx - 1, cy - 2], "#f4f9ff"), dot([cx - 2, cy - 3], "#f4f9ff"));
  // The beater comes up to the left side and draws back.
  const tip = dot([cx - 3 - round(3 * u), cy - 6 - round(u)], "#2b2140");
  m.push(...stick(beater, [tip[0], tip[1], tip[2]], "#2b2140"));
  if (d < 5) m.push(dot([cx + 5, cy - 2], "#fff8e6"), dot([cx + 6, cy - 1], "#fff8e6"));
  return m;
};

// ---- a maraca
const maraca = (k: number): Hold => (s, _p, hands) => {
  const [x, y, z] = hands[1], t = .16 * wave(k, B), head: V3 = [x + .14 + t, y - .03, z + .56];
  const m = stick([x, y - .1, z - .12], [head[0], y - .1, z + .3], "#6b4330");
  s.ball("#3a9c97", ...head, .27, 1.2); s.cyl("#f2bd3a", head[0], head[1], head[2] - .07, .285, .13);
  return m;
};

// ---- the dancers
/** Once slowly round, a quarter every five frames; nothing when not turning. */
function turning(k: number, start: number): Face | undefined {
  const d = mod(k - start, LOOP);
  return d < 20 ? ([1, 2, 3, 0] as const)[Math.floor(d / 5)] : undefined;
}
const blink = (k: number, i: number) => mod(k - (13 * i + 7), 40) < 2;
const pair = (out: number, forward: number, up: number): Arm[] => [[-1, out, forward, up], [1, out, forward, up]];
const LOW = pair(.3, .15, -.2);

function pose(i: number, k: number): Pose {
  const a: Pose = { blink: blink(k, i) };
  if (i === 0) {
    return { ...a, arms: ([-1, 1] as const).map((q, j): Arm => [q, .3, .2, -.08 + .3 * lift(k, j * B, 2 * B)]), hold: sticks(k), lean: .035 * wave(k, 2 * B) };
  }
  if (i === 1) {
    const u = lift(k, B, 2 * B);
    return { ...a, arms: [[-1, -.12 - .0 * u, .3, -.28], [1, .55, .1, .55]], hold: triangle(k), lean: .03 * wave(k, 4 * B) };
  }
  if (i === 2) {
    const b = Math.abs(wave(k, 2 * B));
    return { ...a, arms: [[-1, .32, .05, -.1 + .22 * b], [1, .38, .08, .02 + .14 * (1 - b)]], hold: maraca(k), lean: .08 * wave(k, 2 * B) };
  }
  if (i === 3) {   // swaying, arms floating; turns at the end of the round
    const s = wave(k, 2 * B), face = turning(k, 5 * B);
    if (face === undefined) return { ...a, lean: .14 * s, arms: [[-1, .4, 0, .18 + .24 * s], [1, .4, 0, .18 - .24 * s]] };
    return { ...a, face, lean: 0, arms: face === 1 || face === 3 ? LOW : pair(.45, 0, .05) };
  }
  if (i === 4) {   // two steps to one side, rest, two back
    const t = k % (4 * B), x = -.35 + .7 * (t < 2 * B ? smooth(t / B) : 1 - smooth((t - 2 * B) / B)), moving = t % (2 * B) < B;
    const d = t < 2 * B ? 1 : -1, sway = Math.sin(Math.PI * Math.min(1, (t % (2 * B)) / (2 * B)));
    return {
      ...a, dx: x, step: moving && 2 <= t % (2 * B) && t % (2 * B) < 8 ? (d > 0 ? 1 : 3) : undefined, lean: .1 * d * Math.sin(Math.PI * (t % B) / B),
      arms: [[-1, .35, .1, .05 + (d < 0 ? .25 : -.15) * sway], [1, .35, .1, .05 + (d > 0 ? .25 : -.15) * sway]],
    };
  }
  if (i === 5) {   // a little hop every other beat, hands up as it goes
    const t = mod(k - B / 2, 2 * B), h = t < 8 ? Math.sin(Math.PI * t / 8) : 0;
    return { ...a, hop: .36 * h, arms: pair(.34, 0, -.08 + .5 * smooth(h)), lean: h ? 0 : .05 * wave(k, 4 * B) };
  }
  // Rocks from foot to foot, turns half way through.
  const s = wave(k, 2 * B, B / 2), face = turning(k, B), dx = .25 * wave(k, 4 * B);
  if (face === undefined) return { ...a, dx, lean: .11 * s, arms: [[-1, .3, .15, .05 - .2 * s], [1, .3, .15, .05 + .2 * s]] };
  return { ...a, dx, face, lean: 0, arms: face === 1 || face === 3 ? LOW : pair(.45, 0, .15) };
}

export default {
  loop: LOOP,
  when: ["clubs"],
  seats: SEATS,
  least: 2,
  pose,
  stand: [{ x: SEATS[0].x, y: SEATS[0].y + .01, draw: drum }],
} satisfies Act;
