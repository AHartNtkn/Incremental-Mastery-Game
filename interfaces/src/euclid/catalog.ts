// The Book I catalog: base gestures plus the skill modules built so far.
import { Catalog } from "../engine/session";
import { BASE_MODULES } from "./kit/base";
import { audit, type EState } from "./kit/state";
import { JUDGE_NOT_RADII, RADII, SUB, TRANS } from "./skills/inferences";
import { CITED_TOOLS, EQUILATERAL_TOOL } from "./skills/tools";
import { ANGLE_SKILLS } from "./skills/angles";
import { PARALLEL_SKILLS } from "./skills/parallels";
import { TRIANGLE_SKILLS } from "./skills/triangles";
import { INEQUALITY_SKILLS } from "./skills/inequalities";
import { CONGRUENCE_SKILLS } from "./skills/congruence";

export const SKILLS = [RADII, TRANS, SUB, EQUILATERAL_TOOL, JUDGE_NOT_RADII, ...ANGLE_SKILLS, ...PARALLEL_SKILLS, ...TRIANGLE_SKILLS, ...INEQUALITY_SKILLS, ...CONGRUENCE_SKILLS, ...CITED_TOOLS];
export const catalog = new Catalog<EState>(BASE_MODULES, SKILLS, audit);
