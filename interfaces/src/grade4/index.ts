// The 4th-grade catalog and gate items (content/grade4/dag.json item ids).
// The prototype imports CATALOG and ITEMS; each item's state carries `widget`
// (its format id) and the item has show(s), a plain-text rendering.
import { Catalog } from "../engine/session";
import type { Role } from "../engine/types";
import { audit, moduleFor, type G4Item, type G4State } from "./kit";
import { NUMERIC_ITEMS } from "./items";
import { OTHER_ITEMS } from "./items-other";
import { REGISTRY } from "./registry";

const REG = REGISTRY as unknown as { units: Record<string, { role: Role; caption: string }>; base: Record<string, string> };
export const SKILLS = Object.entries(REG.units).map(([u, x]) => moduleFor(u, x.role, x.caption));
export const CATALOG = new Catalog<G4State>([], SKILLS, audit);
export const ITEM_LIST: G4Item[] = [...NUMERIC_ITEMS, ...OTHER_ITEMS];
export const ITEMS: Record<string, G4Item> = Object.fromEntries(ITEM_LIST.map((i) => [i.id, i]));
export type { G4State, G4Item };
