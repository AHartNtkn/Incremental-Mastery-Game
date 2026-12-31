/** Checkers on an upturned crate. One thinks long, reaches, thinks better of it, thinks again and at last moves a counter
 *  one square. The other slowly straightens: it can be jumped! So back it goes. Company looks to and fro, and once
 *  cannot bear to look. */
import type { Dot, Solids, V3 } from "../../../../../src/life/draw";
import type { Act, Arm, Face, Hold, Pose, Thing } from "../../../../../src/life/figure";
import { smooth, span } from "../../../../../src/life/motion";
import { C45, px, stamp } from "../../../../../src/life/pixels";

const LOOP = 96;
const SEATS: { x: number; y: number; face: Face }[] = [{ x: -2,  y: -.05, face: 1 }, { x: 2,  y: -.05, face: 3 }, { x: 0, y: 1.85, face: 0 }];
const ease = (k: number, a: number, b: number) => smooth(span(k, a, b));
/** 0, up to 1 from a to b, back to 0 from c to d. */
const bump = (k: number, a: number, b: number, c: number, d: number) => ease(k, a, b) - ease(k, c, d);

// ---- the board, 4 by 4, a square 4 pixels wide and 3 high; columns from the left, rows from the front
const LEFT = -8, FOOT = 1;
/** The counter that moves goes from column 0, row 0 to column 1, row 1, and back. */
const moved = (k: number) => ease(k, 56, 63) - ease(k, 82, 89);
/** Its lower left pixel. It is lifted a pixel on its way. */
function mover(k: number): [number, number] {
  const u = moved(k);
  return [LEFT + Math.round(4 * u), FOOT + Math.round(3 * u) + (u > .08 && u < .92 ? 1 : 0)];
}

const COUNTER = [".ll.",
                 "llaa",
                 "aaaa",
                 ".dd."];
const RED = { l: "#ff9a7c", a: "#d9483f", d: "#7c2938" };
const DARK = { l: "#745f99", a: "#38343f", d: "#10142b" };

function board(k: number): Dot[] {
  const m: Dot[] = [];
  for (let c = -1; c <= 16; c++) {
    for (let r = -2; r <= 12; r++) {
      const rim = c < 0 || c > 15 || r < 0 || r > 11;
      const colour = r === -2 ? "#5e3b32" : rim ? (r === 12 || c < 0 ? "#b0743f" : "#8b5846") : (Math.floor(c / 4) + Math.floor(r / 3)) % 2 ? "#faf3e0" : "#98ca6c";
      m.push(px(LEFT + c, FOOT + r, colour));
    }
  }
  const put = (c: number, r: number, colours: Record<string, string>) => m.push(...stamp(COUNTER, colours, c, r + 3));
  const at = (i: number, j: number, colours: Record<string, string>) => put(LEFT + 4 * i, FOOT + 3 * j, colours);
  at(0, 2, RED); at(1, 3, DARK); at(2, 2, DARK); at(3, 1, DARK);
  put(...mover(k), RED);
  return m;
}

/** An upturned crate, the board leaning on it. */
function table(s: Solids, k: number, thing?: Thing): Dot[] | void {
  s.box("wood", 0, -.45, 0, 1.5, .95, .42);
  for (const q of [-1, 1]) s.box("darkwood", q * .7, -.49, 0, .14, .1, .42);
  s.box("lightwood", 0, -.49, .34, 1.54, 1.03, .08);
  if (thing) return thing(s, 0, 0, .42, k);
  return board(k);
}
/** The board once more over the players, so that their shadows don't dim it; all but where a hand can be. */
function unshaded(_s: Solids, k: number, thing?: Thing): Dot[] | void {
  if (thing) return;
  const [c, r] = mover(k), out = reach(k) > 0;
  // (A dot's column and row, from where it is.)
  return board(k).filter(([x, y, z]) => {
    const col = Math.floor(x * 10 + 1e-6), row = Math.floor((y + z) * C45 * 10);
    // Left clear: a narrow strip from the counter back and a little down, where the arm lies.
    const back = c + 2 - col, off = row - (r + 2 - .4 * back);
    return !out || back < -1 || Math.abs(off) > 1.6;
  });
}

// ---- the players
/** A small mark over whoever's head, however tall: rows from the top down. */
function mark(s: Solids, rows: string[], colour: string, dc: number, rise: number): Dot[] {
  const top = Math.max(...s.list.filter((q) => q.colour !== "#38343f").map((q) => q.hi[1] + q.hi[2]));
  const foot = Math.round(top * C45 * 10) + 1 + rise;
  return stamp(rows, { a: colour }, dc, foot + rows.length - 1);
}
const mitt = (s: Solids, [x, y, z]: V3) => s.ball("black", x, y, z, .11);
const limb = (s: Solids, a: V3, b: V3) => { for (let i = 1; i <= 8; i++) s.ball("black", a[0] + (b[0] - a[0]) * i / 8, a[1] + (b[1] - a[1]) * i / 8, a[2] + (b[2] - a[2]) * i / 8, .075); };
/** An arm ends at the elbow, this far under the shoulder; from there the hand goes up to the chin. */
const ELBOW = -.42;
/** Where the chin is, from the elbow: a little under the shoulder, but higher for the few whose eyes ride well above. */
const chin = ([x, y, z]: V3, way: number): V3 => [x + .08 * way, y, z + .2 + Math.max(0, z - ELBOW - 1.1) * 2.5];

/** The mover: how far its hand is out to the counter, and how far its body has come in. */
const reach = (k: number) => bump(k, 22, 31, 36, 43) * .8 + bump(k, 49, 56, 65, 71) + bump(k, 77, 82, 89, 94);
const leanIn = (k: number) => 1 - bump(k, 64, 72, 88, 96) * .8;   // in over the board, but sat back while it is admired

function thinker(k: number): Pose {
  const g = reach(k), dx = .12 * leanIn(k) + .16 * g;
  // Chin in hand while it thinks; a finger taps the chin once or twice.
  const tap = [14, 15, 18, 19, 45, 46].includes(k) ? .06 : 0;
  const near: Arm = [-1, -.04, .08 + .38 * g, ELBOW];
  const hold: Hold = (s, _p, hands) => {
    const [hx, hy, hz] = hands[0], [cx, , cz] = chin(hands[0], 1), [c, r] = mover(k), hover = bump(k, 22, 31, 36, 43);
    // The hand goes right to the counter, whatever the arm's height; hovering, it stays above and wavers.
    const x = (c + 1.5) / 10 - (SEATS[0].x + dx) + .05 * Math.sin(k * .9) * hover;
    const z = (r + 3 + 3 * hover) / 10 / C45 - (SEATS[0].y + hy);
    const tip: V3 = [cx + (x - cx) * g, hy, cz - tap + (z - cz + tap) * g];
    limb(s, hands[0], tip);
    mitt(s, tip);
    // Three dots, one after another, while it ponders.
    const m: Dot[] = [];
    for (const [a, b] of [[4, 24], [39, 51]]) {
      for (let i = 0; i < 3; i++) if (k >= a + 4 * i && k < b) m.push(...mark(s, ["aa", "aa"], "#5e448b", -6 + 4 * i, i === 1 ? 1 : 0));
    }
    return m;
  };
  return {
    dx, hop: -.06 * bump(k, 6, 20, 46, 54), hold,
    arms: [near],
    blink: [10, 11, 34, 35, 74, 75, 92, 93].includes(k),
  };
}

/** The other: chin on hand, patient, eyes drooping; then up it comes, slowly, and then settles. */
function waiter(k: number): Pose {
  const up = bump(k, 63, 73, 83, 93), dx = -.14 + .36 * up;
  const hold: Hold = (s, _p, hands) => {
    // Chin in hand, until the hand comes away in surprise.
    const [x, y, z] = chin([hands[0][0], hands[0][1], hands[0][2] - .06 * up], -1), tip: V3 = [x + .14 * up, y, z + .12 * up];
    limb(s, hands[0], tip); mitt(s, tip);
    return k >= 71 && k < 84 ? mark(s, ["aa", "aa", "aa", "..", "aa"], "#c34a48", -1, k === 71 ? -1 : 0) : [];
  };
  return {
    dx, hop: -.05 * (1 - up) + .14 * up, hold,
    lean: .05 * Math.sin(2 * Math.PI * k / LOOP) * (1 - up),
    arms: [[1, -.04, .08, ELBOW + .06 * up]],
    blink: [6, 7, 8, 26, 27, 28, 29, 30, 46, 47, 48].includes(k),
  };
}

/** Company: looks at one, then the other; hides its eyes while the counter goes, and peeps out. */
function watcher(k: number): Pose {
  const hide = bump(k, 52, 58, 69, 75);
  const face: Face = (8 <= k && k < 24) || (84 <= k && k < 92) ? 3 : (28 <= k && k < 44) || (76 <= k && k < 84) ? 1 : 0;
  const side = face === 3 ? -1 : face === 1 ? 1 : 0;
  const arm = (q: -1 | 1): Arm => [q, .02 - .24 * hide, .02 + .12 * hide, -.38 + .34 * hide];
  // Hands over the eyes, reaching higher where the eyes are high.
  const hold: Hold = (s, _p, hands) => {
    for (const h of hands) {
      const over: V3 = [h[0], h[1] - .05, h[2] + Math.max(0, h[2] + .04 - 1) * 1.6];
      limb(s, h, over); s.ball("black", ...over, .13, 1.4);
    }
  };
  return { face, arms: face === 0 ? [arm(-1), arm(1)] : [], hold: face === 0 && hide > .5 ? hold : undefined, lean: .08 * side, blink: hide > .5 || [2, 3, 49, 50, 80].includes(k) };
}

export default {
  loop: LOOP,
  when: ["lunch", "clubs"],
  seats: SEATS,
  least: 2,
  pose: (i, k) => (i === 0 ? thinker(k) : i === 1 ? waiter(k) : watcher(k)),
  stand: [{ x: 0, y: 0, draw: table }, { x: 0, y: -.1, draw: unshaded }],
} satisfies Act;
