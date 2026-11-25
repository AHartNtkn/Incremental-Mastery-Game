import { enumerateRoutes } from "../src/engine/enumerate";
import { catalog } from "../src/euclid/catalog";
import { SLICE_ITEMS } from "../src/euclid/skills/items";
const which = process.argv[2];
for (const it of SLICE_ITEMS.filter((i) => !which || i.id === which)) {
  const t = Date.now();
  const e = enumerateRoutes(catalog, it, { stateLimit: Number(process.argv[3] ?? 300000) });
  console.log(it.id, { exhausted: e.exhausted, states: e.states, routes: e.routes.length, forced: e.forced, possible: e.possible, ms: Date.now() - t });
  for (const r of e.routes.slice(0, 6)) console.log("  ", r.size, r.units.join(" "));
}
