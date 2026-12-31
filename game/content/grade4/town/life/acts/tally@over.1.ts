/** Tally at the toss house, whose roof is a line plot (buildings/over.1/building.py). A friend in the yard holds up a
 *  number; the one on the roof trots along behind the columns, pulls a card with an X from behind their back and claps it
 *  on top of that number's column. A 2, a 5... then 4, and 4, and 4 again: the column grows five cards tall and sways,
 *  and the roof one hangs on to it with both hands. They count it again from the bottom, each card lighting up, the
 *  friend showing one, two, three, four, five. Then the five new cards flutter down, one by one, on to a neat pile in the
 *  friend's hand, who tucks it away: the roof is as it was. */
import type { Dot, Solids, V3 } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Pose } from "../../../../../src/life/figure";
import { span, swing } from "../../../../../src/life/motion";
import { C45, px } from "../../../../../src/life/pixels";

/** Pixels copied exactly from the building's images: each column of building.png (from its cap, at row 65 - 7n, columns
 *  104, 119, 134, 149 and 164), scoreboard.png from (102, 38) and winners-star.png from (134, 27). */
const INKS: Record<string, string> = { A: "#8b7cac", B: "#ac98c4", C: "#faf3e0", D: "#745f99", E: "#c8c1c8", F: "#9e3443", G: "#e16052", H: "#130063", I: "#171976", J: "#1e3986", K: "#724f40", L: "#a57c5f", M: "#e3b347", N: "#f9cc69" };
const COLUMNS = [
  [
    "AAAAAAAAAAAA", "BCCCCCCCCCCA", "DEEEEEEEEEED", "DEFFGEEGFFED",
    "DEEFFFFFFEED", "DEEEFFFFEEED", "DEEFFFFFFEED", "DEFFEEEEFFED",
    "DEEEEEEEEEED", "DEEEEEEEEEED", "DEFFEEEEFFED", "DEEFFFFFFEED",
    "DEEEFFFFEEED", "EEEFFFFFFEEE", "EEFFEEEEFFEE", "EEEEEEEEEEEE",
  ],
  [
    "AAAAAAAAAAAA", "BCCCCCCCCCCA", "DEEEEEEEEEED", "DEFFGEEGFFED",
    "DEEFFFFFFEED", "DEEEFFFFEEED", "DEGFFFFFFFED", "DEFFEEEEFFED",
    "DEEEEEEEEEED", "DEEEEEEEEEED", "DEFFFEEGFFED", "DEEFFFFFFEED",
    "DEEEFFFFEEED", "DEEFFFFFFEED", "DEFFEEEEFFED", "DEEEEEEEEEED",
    "DEEEEEEEEEED", "DEFFEEEEFFED", "DEEFFFFFFEED", "DEEEFFFFEEED",
    "EEEFFFFFFEEE", "EEFFEEEEFFEE", "EEEEEEEEEEEE",
  ],
  [
    "AAAAAAAAAAAA", "BCCCCCCCCCCB", "DEEEEEEEEEED", "DEFFGEEGFFED",
    "DEEFFFFFFEED", "DEEEFFFFEEED", "DEGFFFFFFFED", "DEFFEEEEFFED",
    "DEEEEEEEEEED", "DEEEEEEEEEED", "DEFFFEEGFFED", "DEEFFFFFFEED",
    "DEEEFFFFEEED", "DEGFFFFFFFED", "DEFFEEEEFFED", "DEEEEEEEEEED",
    "DEEEEEEEEEED", "DEFFFEEGFFED", "DEEFFFFFFEED", "DEEEFFFFEEED",
    "DEEFFFFFFEED", "DEFFEEEEFFED", "DEEEEEEEEEED", "DEEEEEEEEEED",
    "DEFFEEEEFFED", "DEEFFFFFFEED", "DEEEFFFFEEED", "EEEFFFFFFEEE",
    "EEFFEEEEFFEE", "EEEEEEEEEEEE",
  ],
  [
    "AAAAAAAAAAAA", "ACCCCCCCCCCB", "DEEEEEEEEEED", "DEFFGEEGFFED",
    "DEEFFFFFFEED", "DEEEFFFFEEED", "DEEFFFFFFEED", "DEFFEEEEFFED",
    "DEEEEEEEEEED", "DEEEEEEEEEED", "DEFFEEEEFFED", "DEEFFFFFFEED",
    "DEEEFFFFEEED", "EEEFFFFFFEEE", "EEFFEEEEFFEE", "EEEEEEEEEEEE",
  ],
  [
    "AAAAAAAAAAAA", "ACCCCCCCCCCB", "DEEEEEEEEEED", "DEFFEEEEFFED",
    "DEEFFFFFFEED", "DEEEFFFFEEED", "EEEFFFFFFEEE", "EEFFEEEEFFEE",
    "EEEEEEEEEEEE",
  ],
];
const SCORE = [
  "..............................HHC..........CHH..............................",
  "..............................HIE..........EHH..............................",
  "..............................HIE..........EHH..............................",
  "..............................HIE..........EHH..............................",
  "..............................HIE..........EHH..............................",
  "...............IIIIIIIIIIIIIIIIIE..........EHH..............................",
  "...............HICCCCCCCCCCCCHIIE..........EHH..............................",
  "...............HIC..........CHHIE..........EHH..............................",
  "...............HIE..........EHHIE..........EHH..............................",
  "...............HIE..........EHHIE..........EHH..............................",
  "...............HIE..........EHHIE..........EHH..............................",
  "...............HIE..........EHHIE..........EHH..............................",
  "IIIIIIIIIIIIIIIIIE..........EHHIE..........EHHHHIIIIIIIIIIIII...............",
  "HICCCCCCCCCCCCIIIE..........EHHIE..........EHHICCCCCCCCCCCCHH...............",
  "HIC..........CHHIE..........EHHIE..........EHHIC..........CHH...............",
  "HIE..........EHHHE..........EHHIE..........EHHIE..........EHH...............",
  "HIE..........EHHHE..........EHHIE..........EHHIE..........EHH...............",
  "HIE..........EHHHE..........EHHIE..........EHHIE..........EHH...............",
  "HIE..........EHHHE..........EHHIE..........EHHIE..........EHH...............",
  "HIE..........EHHHE..........EHHIE..........EHHIE..........EHHHHHIIIIIIIIIIJJ",
  "HIE..........EHHHE..........EHHIE..........EHHIE..........EHHHCCCCCCCCCCCCHH",
  "HIE..........EHHHE..........EHHIE..........EHHIE..........EHHHC..........CHH",
  "HIE..........EHHHE..........EHHIE..........EHHIE..........EHHHE..........EHH",
  "HIE..........EHHHE..........EHHIE..........EHHIE..........EHHHE..........EHH",
  "IIE..........EHHHE..........EHHIE..........EHHIE..........EHHHE..........EHH",
  "IIE..........EHHHE..........EHHIE..........EHHIE..........EHHHE..........EHH",
  "II............HHH............HHI............HHI............HHH............HH",
];
const STAR = [
  ".....KK.....", ".....KK.....", "LLLLLMMLLLLL", "KMMMMNNMMMMK",
  ".KMMMNNMMMK.", "..KMMNNMMK..", ".LMMMNNMMML.", ".KMMMMMMMMK.",
  ".KMKKKKKKMK.", ".KK......KK.", ".CC......CC.",
];

// Everything below is placed in pixels of the building's canvas (280 by 136): its middle is column 140, its ground row 108.
const LOOP = 476;
const mix = (a: number, b: number, t: number) => a + (b - a) * t;
const ease = (k: number, a: number, b: number) => swing(span(k, a, b));

/** building.json's `at`, [3.6, 1.6, 5.3]. */
const AT = { x: 3.6, up: 6.9 };
/** The caller's place in the yard: clear of the door, and in front of the throwing mat's end. */
const YARD = { x: 3.9, y: -2.6 };
/** How far back on the roof the other one walks, where the short columns leave them in full view. */
const BACK = 2.7;

/** Column i's left pixel, and how many cards it has in the building's own picture. */
const LEFT = [104, 119, 134, 149, 164], OWN = [2, 3, 4, 2, 1];

/** The cards added, in order: which column, when it is pulled out, set down, there; and when it flutters off. */
const CARDS = [
  { column: 1, pull: 80, go: 96, there: 110, off: 424 },
  { column: 4, pull: 170, go: 182, there: 196, off: 414 },
  { column: 3, pull: 204, go: 214, there: 226, off: 404 },
  { column: 3, pull: 232, go: 242, there: 254, off: 394 },
  { column: 3, pull: 260, go: 270, there: 282, off: 384 },
];
/** How many cards were on that column before card n came. */
const under = (n: number) => OWN[CARDS[n].column] + CARDS.slice(0, n).filter((c) => c.column === CARDS[n].column).length;

/** The tall column's sway, in pixels at its top: it starts with the last card, and stops under the roof one's hands. */
const sway = (k: number) => (k < 280 || k >= 331 ? 0 : 4.8 * Math.sin((k - 280) / 24 * 2 * Math.PI) * ease(k, 280, 290) * (1 - ease(k, 306, 330)));
/** Each card of that column, from the bottom, moves so far of it. */
const bend = (i: number, k: number) => Math.round(sway(k) * [0, 0, .3, .65, 1][i]);

/** The count: when each card of the tall column lights, from the bottom up; all go out together. */
const COUNT = [332, 341, 350, 359, 368], DARK = 383;

/** A picture of pixels standing `up` pixels above the building's ground, its column 0 at canvas column `mid`. */
type Put = (x: number, y: number, colour: string) => void;
const canvas = (mid: number, up: number, paint: (put: Put) => void): Dot[] => {
  const dots: Dot[] = [];
  paint((x, y, colour) => void dots.push(px(x - mid, 107 - y - up, colour)));
  return dots;
};
const paste = (put: Put, rows: string[], x: number, y: number) => rows.forEach((row, j) => [...row].forEach((q, i) => { if (q !== ".") put(x + i, y + j, INKS[q]); }));

/** A card like those of column c: the top ten rows of that column, its left pixel at x and its foot row at `foot`. Each row
 *  may be slid sideways, as it flutters. */
const card = (put: Put, c: number, x: number, foot: number, tilt = 0) =>
  COLUMNS[c].slice(0, 10).forEach((row, j) => paste(put, [row], x + Math.round(tilt * (j - 4.5) / 4.5), foot - 9 + j));

/** The columns: the building's own pixels, to stand before the roof one, and the cards added to them. */
function columns(_: Solids, k: number): Dot[] {
  const seen = new Map<number, string>(), put: Put = (x, y, c) => void seen.set(y * 280 + x, c);
  COLUMNS.forEach((rows, c) => paste(put, rows, LEFT[c], 65 - 7 * OWN[c]));
  CARDS.forEach((q, n) => {
    if (k >= q.there && k < q.off) card(put, q.column, LEFT[q.column] + (q.column === 3 ? bend(under(n), k) : 0), 67 - 7 * under(n));
  });
  // Counted cards turn gold, from the bottom.
  COUNT.forEach((from, i) => {
    if (k < from || k >= DARK) return;
    for (let y = 59 - 7 * i; y <= 65 - 7 * i; y++) for (let x = LEFT[3]; x < LEFT[3] + 12; x++) {
      const at = y * 280 + x, c = seen.get(at);
      if (c === "#c8c1c8" || c === "#faf3e0") seen.set(at, "#ffeea2");
    }
  });
  return canvas(140, 44, (out) => {
    for (const [at, c] of seen) out(at % 280, Math.floor(at / 280), c);
    // A little clap of light either side of a card as it lands.
    CARDS.forEach((q, n) => {
      const age = k - q.there;
      if (age < 0 || age >= 7) return;
      const x = LEFT[q.column], y = 63 - 7 * under(n), far = 2 + (age >> 1);
      for (const [dx, dy] of [[0, 0], [1, -3], [1, 3]]) { out(x - far - dx, y + dy, "#f4964c"); out(x + 11 + far + dx, y + dy, "#f4964c"); }
    });
    // The roof one's hands round the edge of the swaying column.
    if (k >= 298 && k < 330) for (const y of [39, 46]) {
      const x = LEFT[3] + 10 + bend(y < 43 ? 3 : 2, k);
      for (const [dx, dy] of [[0, 0], [1, 0], [2, 0], [0, 1], [1, 1], [2, 1], [3, 1]]) out(x + dx, y + dy, "#38343f");
      out(x, y - 1, "#38343f");
    }
    // Twinkles when the count is done.
    const t = k - 373;
    if (t >= 0 && t < 10) for (const [x, y] of [[146, 33], [163, 40], [147, 52]]) {
      const r = t < 3 || t >= 7 ? 1 : 2;
      for (let i = -r; i <= r; i++) { out(x + i, y, "#e3b347"); out(x, y + i, "#e3b347"); }
      out(x, y, "#faf3e0");
    }
  });
}

/** With the Midnight Scoreboard: its blue backs before the roof one too, and the same blue beside each new card. */
const backs = (_: Solids, k: number): Dot[] => canvas(140, 45, (put) => {
  paste(put, SCORE, 102, 38);
  CARDS.forEach((q, n) => {
    if (k < q.there || k >= q.off) return;
    const x = LEFT[q.column] + (q.column === 3 ? bend(under(n), k) : 0), top = 58 - 7 * under(n);
    for (let y = top; y < top + 8; y++) { put(x - 2, y, "#130063"); put(x - 1, y, "#171976"); put(x + 12, y, "#171976"); put(x + 13, y, "#130063"); }
  });
});
/** ...and nearer than the columns, what the scoreboard changes of them: their light edges, and their caps while they are the top. */
const edges = (_: Solids, k: number): Dot[] => canvas(140, 43, (put) => {
  LEFT.forEach((left, c) => {
    const top = 65 - 7 * OWN[c], more = CARDS.some((q) => q.column === c && k >= q.there && k < q.off);
    SCORE.forEach((row, j) => [...row].forEach((q, i) => {
      const x = 102 + i, y = 38 + j;
      if (q === "." || x < left || x >= left + 12 || y < top || y >= top + 2 + 7 * OWN[c]) return;
      if (!more || ((x === left || x === left + 11) && y >= top + 3)) put(x, y, INKS[q]);
    }));
  });
  CARDS.forEach((q, n) => {
    if (k < q.there || k >= q.off) return;
    const x = LEFT[q.column] + (q.column === 3 ? bend(under(n), k) : 0), top = 58 - 7 * under(n);
    for (let y = top + 1; y < top + 8; y++) { put(x, y, "#c8c1c8"); put(x + 11, y, "#c8c1c8"); }
  });
});
const star = (): Dot[] => canvas(140, 42, (put) => paste(put, STAR, 134, 27));

// ---- the cards on their way down
/** The pile is by the friend's right hand: its left column and its foot row, each card 3 rows on the last. */
const PILE = { x: 184, foot: 122 }, FALL = 24, TUCK = 456;
/** Where the n-th card to come down is at frame k: its left column and foot row, or nothing while it isn't flying or lying. */
function fallen(n: number, k: number): { x: number; foot: number; t: number; lies: number } | undefined {
  const i = CARDS.length - 1 - n, q = CARDS[i];
  if (k < q.off || k >= TUCK + 10) return;
  const t = span(k, q.off, q.off + FALL), from = { x: LEFT[q.column], foot: 67 - 7 * under(i) }, lies = PILE.foot - 3 * n;
  if (t >= 1) return { x: Math.round(PILE.x - 9 * ease(k, TUCK, TUCK + 10)), foot: lies, t: 1, lies: n };
  const u = swing(t);
  return { x: Math.round(mix(from.x, PILE.x, u) + 7 * Math.sin(t * 3 * Math.PI) * (1 - t)), foot: Math.round(mix(from.foot, lies, t * t * .6 + u * .4) - 8 * Math.sin(Math.PI * Math.min(1, t * 2))), t, lies: n };
}
const upOf = (n: number, k: number) => {
  const f = fallen(n, k);
  return !f || f.foot < 75 ? 44 : k >= TUCK ? -16 : -20;
};
const falling = [0, 1, 2, 3, 4].map((n) => ({
  x: 2 - AT.x,
  y: (k: number) => upOf(n, k) * .1 / C45 - AT.up,
  draw: (_: Solids, k: number): Dot[] => {
    const f = fallen(n, k), c = CARDS[CARDS.length - 1 - n].column;
    if (!f) return [];
    return canvas(160, upOf(n, k), (put) => {
      if (f.t < .9) return card(put, c, f.x, f.foot, 3 * Math.sin(f.t * 3 * Math.PI));
      // Lying flat: a slab with its X squashed. Tucked away, it narrows to nothing.
      const gone = k >= TUCK ? Math.round(5 * ease(k, TUCK, TUCK + 10)) : 0;
      ["BBBBBBBBBBBB", "DCCGGCCGGCCD", "DCCCCGGCCCCD", "DCCGGCCGGCCD", "BBBBBBBBBBBB"].forEach((row, j) => [...row].forEach((q, i) => {
        if (i < gone || i >= 12 - gone) return;
        put(f.x + i, f.foot - 4 + j, q === "B" ? "#745f99" : q === "D" ? "#8b7cac" : q === "G" ? "#9e3443" : "#faf3e0");
      }));
    });
  },
}));

// ---- the one on the roof
const walk = (k: number) => Math.floor(k / 3) % 4;
/** Their walks: from when to when, and from where to where along the roof (the building's x). */
const WALKS = [[24, 80, AT.x, -2.75], [116, 170, -2.75, 3.9], [196, 205, 3.9, 3.05], [448, 466, 3.05, AT.x]];

/** A card pulled from behind their back and raised over their head, until it is set down. */
const carried = (n: number, k: number) => (_: Solids, p: Body): Dot[] => {
  const q = CARDS[n], t = ease(k, q.pull, q.pull + 9), eye = (p.eyeline ?? 1.2) * 10 * C45;
  const low = Math.round(eye) - 8, high = Math.round(eye) + 5, x = Math.round((p.face === 1 ? -5 : 5) * (1 - t)) - 6, foot = Math.round(mix(low, high, t));
  return COLUMNS[q.column].slice(0, 10).flatMap((row, j) => [...row].flatMap((c, i): Dot[] => (c === "." ? [] : [px(x + i, foot + 9 - j, INKS[c])])));
};

function roof(k: number): Pose {
  let x = AT.x, face: Pose["face"] = 3, step: number | undefined;
  for (const [a, b, from, to] of WALKS) {
    if (k < a) break;
    x = mix(from, to, ease(k, a, b));
    face = to > from ? 1 : 3;
    if (k < b) step = walk(k);
  }
  // Having walked to column 2 they face it; to column 5, they turn back to it.
  if (k >= 80 && k < 116) face = 1;
  if (k >= 170 && k < 196) face = 3;
  if (k >= 205 && k < 448) face = 3;
  const y = mix(1.6, BACK, ease(k, 16, 28) - ease(k, 448, 466));
  // A pixel sunk, so that no shadow spills off the roof.
  const p: Pose = { dx: x - AT.x, dy: y - 1.6, hop: .142, sunk: .142, face, step, blink: [8, 9, 112, 113, 318, 430, 431].includes(k) };
  if (k < 14 || k >= 468) return { ...p, face: 3, blink: k === 8 || k === 9 };
  const n = CARDS.findIndex((q) => k >= q.pull && k < q.go + 8);
  if (n >= 0) {
    const q = CARDS[n], t = ease(k, q.go, q.go + 8);
    if (k < q.go) return { ...p, arms: [[-1, .12, .05, .42], [1, .12, .05, .42]], hold: carried(n, k) };
    // ...and slap! Both arms come down after it.
    return { ...p, lean: (face === 1 ? .1 : -.1) * (1 - t), arms: [[-1, .05, .45, .2 - .45 * t], [1, .05, .45, .2 - .45 * t]] };
  }
  if (k >= 282 && k < 298) {
    // Uh oh.
    return { ...p, hop: .142 + .15 * Math.sin(Math.PI * span(k, 284, 292)) * (k < 292 ? 1 : 0), arms: [[-1, .34, .1, .3], [1, .34, .1, .3]] };
  }
  if (k >= 298 && k < 330) return { ...p, lean: Math.max(-.15, Math.min(.15, sway(k) * .03)) - .05, arms: [[-1, 0, .5, -.02], [1, 0, .5, .14]] };
  if (k >= COUNT[0] - 4 && k < DARK) {
    // Pointing, card by card, higher each time.
    let i = 0;
    while (i < 4 && k >= COUNT[i + 1] - 2) i++;
    const jab = k >= COUNT[i] && k < COUNT[i] + 4 ? .08 : 0;
    if (k >= 376) return { ...p, face: 0, hop: .142 + .2 * Math.sin(Math.PI * span(k, 376, 383)), arms: [[-1, .32, .05, .4], [1, .32, .05, .4]] };
    return { ...p, arms: [[-1, .05, .05, -.3], [1, .04, .4 + jab, -.22 + .11 * i]] };
  }
  // Watching them go, and a wave after the last.
  if (k >= 426 && k < 448) return { ...p, face: 0, arms: [[-1, .12, 0, -.32], [1, .3 + .08 * Math.sin((k - 426) / 8 * 2 * Math.PI), 0, .38]] };
  return { ...p, arms: step === undefined ? [[-1, .06, 0, -.32], [1, .06, 0, -.32]] : undefined };
}

// ---- the friend in the yard
const FIGURES: Record<number, string[]> = {
  1: ["..##..", "..##..", "####..", "####..", "..##..", "..##..", "..##..", "..##..", "######", "######"],
  2: ["######", "######", "....##", "....##", "######", "######", "##....", "##....", "######", "######"],
  3: ["######", "######", "....##", "....##", "######", "######", "....##", "....##", "######", "######"],
  4: ["##..##", "##..##", "##..##", "##..##", "######", "######", "....##", "....##", "....##", "....##"],
  5: ["######", "######", "##....", "##....", "######", "######", "....##", "....##", "######", "######"],
};
/** The numbers called, and while each is held up. */
const CALLS = [[2, 16, 76], [5, 116, 164], [4, 197, 224], [4, 228, 252], [4, 256, 280]];

/** A card with a great number on it, held up by the stick in their hand. */
const sign = (digit: number, rise: number) => (_: Solids, __: Body, hands: V3[]): Dot[] => {
  const [x, y, z] = hands[0], c = Math.floor(x * 10) - 6, r = Math.floor((y + z) * C45 * 10) + rise;
  const rows = ["kkkkkkkkkk", "kccccccccck", ...FIGURES[digit].map((row) => `kc${row.replaceAll(".", "c")}ck`), "kccccccccck", "kkkkkkkkkk"];
  return rows.flatMap((row, j) => [...row.slice(0, 10)].map((q, i): Dot => px(c + i, r + 13 - j, q === "#" ? "#10142b" : q === "k" ? (i === 9 || j === 13 ? "#724f40" : "#a57c5f") : "#faf3e0")));
};

function yard(k: number): Pose {
  const to = { dx: YARD.x - AT.x, dy: YARD.y - AT.up };
  const p: Pose = { ...to, face: 0, blink: [70, 71, 158, 159, 300, 446, 447].includes(k) };
  const call = CALLS.find((c) => k >= c[1] && k < c[2]);
  if (call) {
    const [digit, a] = call, t = ease(k, a, a + 6);
    return { ...p, hop: digit === 4 ? .18 * Math.sin(Math.PI * span(k, a + 2, a + 12)) * (k < a + 12 ? 1 : 0) : 0,
      arms: [[-1, .3, .05, -.1 + .45 * t], [1, .1, 0, -.3]], hold: sign(digit, 0) };
  }
  // Watching it sway, hands to their cheeks, swaying too.
  if (k >= 286 && k < 322) return { ...p, face: 2, lean: Math.max(-.15, Math.min(.15, sway(k) * .035)), arms: [[-1, .3, .05, .25], [1, .3, .05, .25]] };
  const i = COUNT.filter((from) => k >= from).length;
  if (i && k < DARK) {
    if (k >= 376) return { ...p, hop: .25 * Math.sin(Math.PI * span(k, 376, 383)), arms: [[-1, .36, .05, .38], [1, .36, .05, .38]] };
    return { ...p, hop: .1 * Math.sin(Math.PI * Math.min(1, span(k, COUNT[i - 1], COUNT[i - 1] + 6))), arms: [[-1, .3, .05, .35], [1, .1, 0, -.3]], hold: sign(i, 0) };
  }
  // The pile grows in their hand; then it goes behind their back.
  if (k >= 388 && k < TUCK + 10) {
    const t = ease(k, TUCK, TUCK + 10);
    return { ...p, face: k >= TUCK + 4 ? 2 : 0, blink: k >= 450 && k < 455, arms: [[-1, .1, 0, -.3], [1, .46 - .36 * t, .1, -.05 - .2 * t]] };
  }
  // Waiting for the roof one, and looking up at them.
  return { ...p, face: (k >= 82 && k < 112) || (k >= 180 && k < 196) || (k >= 322 && k < 328) ? 2 : 0, arms: [[-1, .08, 0, -.3], [1, .08, 0, -.3]] };
}

const roofStand = { x: -AT.x, y: 44 * .1 / C45 - AT.up };

export default {
  loop: LOOP,
  when: ["morning", "clubs"],
  // Seat 0 on the roof, at `at`; seat 1 down in the yard (heights and depths are one on screen).
  seats: [{ x: 0, y: 0, face: 3 }, { x: YARD.x - AT.x, y: YARD.y - AT.up, face: 0 }],
  least: 2,
  pose: (seat, k) => {
    if (!seat) return roof(k);
    const { dx: _x, dy: _y, ...p } = yard(k);
    return p;
  },
  stand: [
    { needs: "scoreboard", x: -AT.x, y: 45 * .1 / C45 - AT.up, draw: backs },
    { ...roofStand, draw: columns },
    { needs: "scoreboard", x: -AT.x, y: 43 * .1 / C45 - AT.up, draw: edges },
    { needs: "winners-star", x: -AT.x, y: 42 * .1 / C45 - AT.up, draw: star },
    ...falling,
  ],
} satisfies Act;
