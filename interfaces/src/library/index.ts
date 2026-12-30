// The component library (interfaces/README.md, "One shared library", "The library is kept apart from the skill graph"):
// each subject's components, by name. Which component does a skill is said by the component (table.tsx `Kind.skills`).
import type { AnyDef } from "./framework";
import type { AnyKind, Kinds } from "./table";

const by = (...kinds: AnyKind[]): Kinds => Object.fromEntries(kinds.map((k) => [k.kind, k]));

export const KINDS: Record<string, Kinds> = { grade4: by() };

/** The component that does a skill. */
export const componentOf = (subject: string, skill: string): AnyKind | undefined =>
  Object.values(KINDS[subject] ?? {}).find((k) => skill in k.skills);

export const LIBRARY: Record<string, Record<string, AnyDef>> = {};
