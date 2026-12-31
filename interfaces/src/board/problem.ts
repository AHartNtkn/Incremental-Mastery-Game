// A problem done on the board, and the walk through its solution. Subject-free: a subject's own generator writes these
// (for grade 4, content/grade4/methods/lessons.py) into content/<subject>/problems/<skill id>.json.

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
  /** What the squares hold at the start. */
  given: Record<string, string>;
  steps: WalkStep[];
  /** What is said once every step is made. */
  end: string;
  /** The row that ends up holding the answer, where the player's own can be set under it to compare. */
  answer?: string;
};

export type BoardProblem = {
  id: string;
  /** The lines written on the board. */
  board: string[];
  /** What to do, in a short sentence. */
  ask: string;
  /** The number to hand in. */
  answer: string;
  walk: Walk;
};
