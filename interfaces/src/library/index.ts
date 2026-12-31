// The component library (interfaces/README.md, "One shared library", "The library is kept apart from the skill graph"):
// each subject's components, by name. Which component does a skill is said by the component (table.tsx `Kind.skills`).
import type { AnyDef } from "./framework";
import { addition } from "./grade4/addition";
import { compareNumbers } from "./grade4/compare_numbers";
import { foldCheck } from "./grade4/fold_check";
import { multiplication } from "./grade4/multiplication";
import { shortDivision } from "./grade4/short_division";
import { subtraction } from "./grade4/subtraction";
import { cutZeros } from "./grade4/cut_zeros";
import { rounding } from "./grade4/rounding";
import { placeValue } from "./grade4/place_value";
import { pile } from "./grade4/pile";
import { decimalFraction } from "./grade4/decimal_fraction";
import { longDivision } from "./grade4/long_division";
import { multipleTest } from "./grade4/multiple_test";
import { fourSides } from "./grade4/four_sides";
import { linePlot } from "./grade4/line_plot";
import { mirrorPicture } from "./grade4/mirror_picture";
import { triangleSides } from "./grade4/triangle_sides";
import { topUp } from "./grade4/top_up";
import type { AnyKind, Kinds } from "./table";

const by = (...kinds: AnyKind[]): Kinds => Object.fromEntries(kinds.map((k) => [k.kind, k]));

export const KINDS: Record<string, Kinds> = { grade4: by(
  addition, topUp, compareNumbers, foldCheck, multiplication, shortDivision, subtraction, cutZeros, rounding, placeValue, pile, decimalFraction, longDivision, multipleTest,
  fourSides, linePlot, mirrorPicture, triangleSides,
) };

/** The component that does a skill. */
export const componentOf = (subject: string, skill: string): AnyKind | undefined =>
  Object.values(KINDS[subject] ?? {}).find((k) => skill in k.skills);

export const LIBRARY: Record<string, Record<string, AnyDef>> = {};
