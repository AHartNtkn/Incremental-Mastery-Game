// A problem done on the board, and the walk through its solution. Subject-free: a subject's own generator writes these
// (for grade 4, content/grade4/methods/lessons.py) into content/<subject>/problems/<skill id>.json.

/** Something drawn on the board: lines, and words or signs. Its measures are its own, and it is drawn as large as fits. */
export type Figure = {
  w: number;
  h: number;
  /** A `sign`, such as an arrowhead, says something about a side and is no side itself. */
  marks: ({ path: [number, number][]; close?: boolean; thin?: boolean; dash?: boolean; sign?: boolean } | { text: string; at: [number, number]; size: number })[];
  /** Whether the shape probe comes with it: its sides, which are its thick lines, and its corners can be lifted and laid
   *  over it, and so can a square corner (probe.ts), which lies beside the drawing, or for one with several small shapes
   *  within it, at its bottom left, which has to be free. Only for a drawing whose sides and corners are as it says. */
  probe?: "beside" | "within";
  /** Places that a tap rings or, with `x`, puts a × in. Tapping a place in a column fills it from its foot up to there. */
  taps?: { id: string; box: [number, number, number, number]; x?: boolean; col?: number }[];
};

/** Which probe for amounts stands at the foot of the board (bench.ts), and the units it knows: the kind of amount each
 *  measures, and how much one of it is. A number's unit is the word after it. */
export type Bench = { kind: "strips" | "glasses"; units?: Record<string, [kind: number, size: number]>; /** Each line of the board has a scale of its own. */ rows?: boolean };

/** One row of squares in a walk. Squares are named by their row's id and their column, counted from the right: "r0". */
export type Row = {
  id: string;
  /** Lower squares, for what is carried. */
  small?: boolean;
  /** A line is drawn above it. */
  line?: boolean;
  /** Space above it, in squares. */
  gap?: number;
  /** What is written at its left. */
  label?: string;
  /** Which columns have a square; all of them if it isn't said. */
  only?: number[];
  /** Its squares belong to what was given. */
  given?: boolean;
  /** Its squares are kept in the head by someone who does this well: they need no writing (game/src/core/pace.ts). */
  held?: boolean;
};

/** One step: the squares it opens, with the sign each takes, and what to do there. */
export type WalkStep = {
  say: string;
  open: [string, string][];
  /** The squares it looks at. */
  look?: string[];
  /** The column it works in. */
  col?: number;
  /** Rows emptied before it, and squares given then. */
  clear?: string[];
  set?: Record<string, string>;
  /** Rows shown only during steps that name them, each with what is written at its left. */
  show?: Record<string, string>;
};

/** A walk lays the board out in squares, each empty or holding one sign. */
export type Walk = {
  cols: number;
  rows: Row[];
  figure?: Figure;
  /** Words over columns: which column, and what it holds. */
  heads?: [number, string][];
  /** What the squares hold at the start. */
  given: Record<string, string>;
  /** What its bench shows: amounts that come onto it once so many steps are made, each in the lane or set it says. */
  bench?: Bench & { lay: { after: number; in: number; v: number; s: string; bottom?: number; kind?: number; mine?: boolean }[] };
  steps: WalkStep[];
  /** What is said once every step is made. */
  end: string;
  /** The row that ends up holding the answer, where the player's own can be set under it to compare. */
  answer?: string;
};

/** A problem as it is posed. */
export type Posed = Pick<BoardProblem, "board" | "figure" | "ring" | "spare" | "signs" | "bench">;

export type BoardProblem = {
  id: string;
  /** The lines written on the board. {3/4} is a fraction, one over the other. A run of ▢ is a slot to write in, as wide
   *  as the run, and where there are slots they are what is handed in. */
  board: string[];
  /** Drawn over the lines, and over the squares of the walk. */
  figure?: Figure;
  bench?: Bench;
  /** The numbers on the board, or the places its figure has for it, can be ringed, and the ringed ones are what is handed in. */
  ring?: boolean;
  /** Some slots may stay empty. */
  spare?: boolean;
  /** Signs an answer may have besides digits, such as < or a decimal point. */
  signs?: string;
  /** What to do, in a short sentence. */
  ask: string;
  /** What to hand in: a number, or what each slot holds, or the ringed numbers, in the board's order, with | between. */
  answer: string;
  /** Other right answers, written the same way. */
  also?: string[];
  walk: Walk;
};

/** Whether what was handed in is right. 05 is as good as 5, and .50 as 0.5. Where some slots may stay empty, it doesn't
 *  matter which of them were used. */
export function isRight(p: BoardProblem, text: string): boolean {
  const plain = (t: string) => { const a = t.split("|").map((v) => (/^\d*\.?\d+$/.test(v) ? String(Number(v)) : v)); return (p.spare ? a.sort() : a).join("|"); };
  return [p.answer, ...(p.also ?? [])].some((a) => plain(a) === plain(text));
}
