// The component library: each skill's component, by subject and skill id (interfaces/README.md, "The library
// is kept apart from the skill graph"; note 169). Empty until grade 4's counting board (content/grade4/methods/board.py)
// is drawn: its skills are all played on that one board.
import type { AnyDef } from "./framework";

export const LIBRARY: Record<string, Record<string, AnyDef>> = {};
