// The Book I catalog: base gestures plus the skill modules built so far.
import { Catalog } from "../engine/session";
import { BASE_MODULES } from "./kit/base";
import { audit, type EState } from "./kit/state";
import { RADII, SUB, TRANS } from "./skills/inferences";
import { EQUILATERAL_TOOL } from "./skills/tools";

export const SKILLS = [RADII, TRANS, SUB, EQUILATERAL_TOOL];
export const catalog = new Catalog<EState>(BASE_MODULES, SKILLS, audit);
