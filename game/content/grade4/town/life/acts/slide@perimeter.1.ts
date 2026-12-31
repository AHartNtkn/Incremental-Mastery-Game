/** Up the great snail's shell, hand over hand, a proud sit on the very top, and down its back. One eye comes slowly
 *  round to see who that was. */
import type { Act, Arm, Pose } from "../../../../../src/life/figure";
import { span, swing } from "../../../../../src/life/motion";
import { snail } from "./great-snail@perimeter.1";

const LOOP = 192;
const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
const bump = (k: number, a: number, b: number, c: number, d: number) => ease(k, a, b) - ease(k, c, d);
const mix = (a: number, b: number, t: number) => a + (b - a) * t;
const breath = (k: number) => .5 - .5 * Math.cos(2 * Math.PI * k / 48);

/** The snail is drawn about (0, 0). Its picture is sorted BACK up the picture, and drawn as far down again, so that
 *  someone high on its shell is still in front of it. */
const BACK = 24 / (10 * Math.SQRT1_2) - .08;   // a whole number of pixels, or the snail shifts by one
const SEAT = { x: -2.3, y: -.95, face: 1 as const };

/** Where the top of the shell is at x, as a height in the picture (y and z together, as the camera adds them): the far
 *  edge of its round top, from the measures in great-snail.ts. */
function rim(x: number, k: number) {
  const g = 1 + .035 * breath(k), R = 1.5 * g, mid = -.08 + 1.34 * (.18 + 1.12 * g);
  return .47 + mid + Math.sqrt(Math.max(0, R * R - (x + .3) ** 2));
}
/** How far below that edge a sitter's place is, so that they sit on the shell's top and not on the air behind it. */
const SAT = .3;

/** Someone at x, v up the picture: up to just short of the snail's own sorting by moving, the rest by a hop. Off the
 *  roof, the shadow they would cast on flat ground would hang in the air: a hop clears their feet of the line that `sunk`
 *  cuts at, which takes the shadow with it (and lowers them one pixel, given back in dy). */
function put(x: number, v: number, pose: Pose): Pose {
  const high = v > -.25, y = Math.min(v - (high ? .8 : 0), BACK - .3);
  return { ...pose, dx: x - SEAT.x, dy: y - SEAT.y + (high ? PIXEL : 0), hop: v - y, sunk: high ? PIXEL : 0 };
}
const PIXEL = .1414;

// The climb: the foot of it, then each pull's end, a slip after the fourth.
const FOOT: [number, number] = [-.55, -.45], FIRST = 36, PULL = 11;
const HOLDS: [number, number][] = [[-.68, .15], [-.45, .8], [-.66, 1.45], [-.42, 2.1], [-.55, 2.7], [-.3, 3.33]];
const SLIP = 14;   // frames lost to it
/** When pull n begins. */
const begins = (n: number) => FIRST + n * PULL + (n >= 4 ? SLIP : 0);
const TOP = begins(HOLDS.length);   // 116
const OFF = 132, LAND = 151;

const DOWN: Arm[] = [[-1, .05, 0, -.32], [1, .05, 0, -.32]];
const reach = (side: -1 | 1): Arm[] => [[side, .2, .05, .44], [side === 1 ? -1 : 1, .27, .05, .08]];

/** The way down, x and height, at even steps: over the shell's shoulder, down its back, off the tail. */
function way(t: number, k: number): [number, number] {
  const onShell = (x: number): [number, number] => [x, rim(x, k) - SAT];
  if (t < .5) return onShell(mix(-.3, -1.6, t / .5));
  const a = onShell(-1.6), q = (t - .5) / .5, r = 1 - q;
  // A curve from the shoulder to the roof, steep first and then running out flat.
  return [r * r * a[0] + 2 * r * q * -2.15 + q * q * SEAT.x, r * r * a[1] + 2 * r * q * -.2 + q * q * SEAT.y];
}

function pose(_seat: number, k: number): Pose {
  const blink = [8, 9, 124, 125, 161, 162, 166, 167, 188, 189].includes(k);
  // Stands, and looks up at the shell.
  if (k < 14) return put(SEAT.x, SEAT.y, { face: k < 4 ? 1 : 2, arms: DOWN, blink });
  if (k < 30) {
    const t = ease(k, 14, 30);
    return put(mix(SEAT.x, FOOT[0], t), mix(SEAT.y, FOOT[1], t), { face: 1, step: Math.floor(k / 3) % 4, blink });
  }
  if (k < FIRST) return put(...FOOT, { face: 2, arms: k < 33 ? DOWN : reach(1) });
  if (k < TOP) {
    // The slip: down a little, both hands clinging, legs going, a moment's stillness.
    if (k >= begins(3) + PULL && k < begins(4)) {
      const t = k - begins(4) + SLIP, [x, v] = HOLDS[3];
      return put(x, v - .42 * bump(t, 0, 4, 9, SLIP), { face: 2, arms: [[-1, .3, .05, .36], [1, .3, .05, .36]], step: t > 4 && t < 9 ? undefined : t % 4 < 2 ? 1 : 3 });
    }
    let n = 0;
    while (n < HOLDS.length - 1 && k >= begins(n + 1)) n++;
    const u = k - begins(n), side = n % 2 ? -1 : 1, from = n ? HOLDS[n - 1] : FOOT, t = ease(u, 3, 9);
    // One hand reaches, the body follows, and then the other hand goes up.
    return put(mix(from[0], HOLDS[n][0], t), mix(from[1], HOLDS[n][1], t), {
      face: 2, arms: reach(u < 8 ? side : side === 1 ? -1 : 1), step: u >= 3 && u < 8 ? (side === 1 ? 1 : 3) : undefined, lean: .08 * side * bump(u, 0, 4, 7, 11),
    });
  }
  if (k < OFF) {
    // Turns about, sits, and enjoys the view; then both arms go up.
    const v = rim(-.3, k) - mix(.05, SAT, ease(k, TOP, TOP + 6)), ready = k >= 126;
    return put(-.3, v, k < TOP + 4 ? { face: 0, arms: DOWN } : {
      face: k < 121 ? 0 : 3, sit: true, blink,
      arms: ready ? [[-1, .22, .08, .4], [1, .22, .08, .4]] : [[-1, .2, 0, -.2], [1, .2, 0, -.2]],
    });
  }
  if (k < LAND) {
    const q = (k - OFF) / (LAND - OFF), t = q * q * (1.6 - .6 * q);   // slow off the top, gathering
    return put(...way(t, k), { face: 3, sit: true, arms: [[-1, .22, .08, .42], [1, .22, .08, .42]] });
  }
  // A bump, and sits there pleased, until something is looking.
  if (k < 166) {
    const seen = k >= 159;
    return put(SEAT.x, SEAT.y, {
      sit: true, face: seen ? 1 : 0, blink: blink || (k > 152 && k < 158),
      arms: seen ? DOWN : [[-1, .2, 0, -.2], [1, .2, 0, -.2]],
    });
  }
  if (k < 185) {
    // A small wave, head on one side.
    const w = bump(k, 167, 171, 181, 185), to = .12 * Math.sin((k - 171) * Math.PI / 4);
    return put(SEAT.x, SEAT.y, { face: 0, lean: -.09 * w, blink: k >= 174 && k < 179, arms: [[-1, .02, -.1, -.3], [1, mix(.05, .26 + to, w), 0, mix(-.32, .4, w)]] });
  }
  return put(SEAT.x, SEAT.y, { face: 1, arms: DOWN, blink });
}

export default {
  loop: LOOP,
  when: [],
  instead: "great-snail@perimeter.1",
  seats: [SEAT],
  least: 1,
  pose,
  stand: [{
    x: 0, y: BACK,
    draw: (s, k) => {
      // The eye nearer the shell comes round, slowly, and goes back.
      const look = bump(k, 146, 166, 181, 191), calm = bump(k, 4, 20, 124, 140);
      return snail(s, {
        breath: breath(k),
        eyes: [
          { lean: .1 * calm * Math.sin(2 * Math.PI * k / 96) - .45 * look, tall: .22 * look, look: [-look, -.7 * look], shut: bump(k, 60, 63, 64, 68) },
          { lean: -.1 * calm * Math.sin(2 * Math.PI * k / 64), shut: bump(k, 63, 66, 67, 71) },
        ],
      // It stands .08 under our ground: given as that much nearer, which looks the same and keeps its shadow exact.
      }, [0, -BACK - .08, 0]);
    },
  }],
} satisfies Act;
