// Fill a script's goal/direction/why from the owning module's templates
// (annotations are written once per unit and compose through the call tree).
import type { Catalog } from "./session";
import type { Item, ScriptStep } from "./types";

// an item posed on its family's stored instances (Item.at) solves each seed's instance by its own script
export const scriptOf = <S,>(item: Item<S>, seed = 0): ScriptStep[] => (seed && item.at ? item.at(seed).script : seed && item.scriptFor ? item.scriptFor(seed) : item.script);

export function annotated<S>(catalog: Catalog<S>, item: Item<S>, seed = 0): ScriptStep[] {
  return scriptOf(item, seed).map((st) => {
    const spec = catalog.spec(st.move.kind);
    const t = catalog.modules.get(spec.unit)!.annotations[spec.step];
    const fill = (x?: string) => x?.replace(/\{(\d+)\}/g, (_, i) => String(st.move.args[Number(i)]));
    // Default marking by the graph (brainstorm 07 §8): steps of earlier units (palette units other
    // than the claim) are non-instructional; base steps and the claim's own steps are instructional.
    const own = catalog.base.some((b) => b.unit === spec.unit) || spec.unit === item.claim;
    return { ...st, instructional: st.instructional && own, goal: st.goal ?? fill(t?.goal), direction: st.direction ?? fill(t?.direction), why: st.why ?? fill(t?.why) };
  });
}
