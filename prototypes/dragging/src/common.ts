// Shared vocabulary for every prototype.
//
// A skill test here is three things:
//   - a model state (plain data, never pixels),
//   - a move set: for each draggable element, the states a drag can reach,
//   - a grader: a pure function from the final state to pass/fail plus the
//     first unmet requirement.
// Every drop is logged as one move, in model terms, so the record of an
// attempt is a sequence of named moves rather than one right/wrong bit.

/** "lesson": the interface previews consequences and offers only legal
 *  moves. "test": no previews, and illegal moves are reachable (and logged). */
export type Mode = "lesson" | "test";

export type Move = {
  /** The move type: the name of the rule the drop applied, or of the error. */
  kind: string;
  /** Human-readable detail, e.g. "circle centre A through B". */
  detail: string;
  /** false when the move was illegal or broke an invariant. */
  ok: boolean;
};

export type Verdict = { pass: boolean; message: string };
