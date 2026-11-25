// Fill a script's goal/direction/why from the owning module's templates
// (annotations are written once per unit and compose through the call tree).
import type { Catalog } from "./session";
import type { Item, ScriptStep } from "./types";

export function annotated<S>(catalog: Catalog<S>, item: Item<S>): ScriptStep[] {
  return item.script.map((st) => {
    const spec = catalog.spec(st.move.kind);
    const t = catalog.modules.get(spec.unit)!.annotations[spec.step];
    const fill = (x?: string) => x?.replace(/\{(\d+)\}/g, (_, i) => String(st.move.args[Number(i)]));
    return { ...st, goal: st.goal ?? fill(t?.goal), direction: st.direction ?? fill(t?.direction), why: st.why ?? fill(t?.why) };
  });
}
