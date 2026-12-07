// One compiled item drawn by the game's renderer (src/render/ItemView.tsx), for scripts/preview.ts to
// screenshot: ?item=<id>&at=start shows the item as posed, ?at=end after its worked example (the
// first stored method's script) is committed move by move through the session, as a player would;
// ?at=<k> after its first k moves (a state midway, such as a supposition's argument);
// &seed=<k> poses the skill's problem k alone (0 is the worked example, the problems' order in packaged items);
// ?at=play is the item as posed and live, each gesture committed through the session, with the
// accepted commits' count on #ready (data-accepted) for a driver to read.
// It reads the items preview.ts writes beside it (src/__preview__/index.ts); nothing here is subject
// content.
import { createRoot } from "react-dom/client";
import type { SState as CState } from "./engine/skill";
import { Session, type Catalog } from "./engine/session";
import type { Item } from "./engine/types";
import { ItemView, type Instrument } from "./render/ItemView";
import "./style.css";

type Compiled = { ITEMS: Record<string, Item<CState>>; CATALOG: Catalog<CState>; INSTRUMENT: Instrument };
const mods = import.meta.glob<Compiled>("./__preview__/index.ts");
const q = new URLSearchParams(location.search);
const root = createRoot(document.getElementById("root")!);
const load = mods["./__preview__/index.ts"];
if (!load) root.render(<p>No items to preview: run scripts/preview.ts.</p>);
else load().then((c) => {
  (window as unknown as { __ITEMS__: string[] }).__ITEMS__ = Object.keys(c.ITEMS).sort();
  const top = c.ITEMS[q.get("item") ?? ""];
  const item = top && q.get("seed") !== null && top.one ? top.one(Number(q.get("seed"))) : top;
  if (!item) { root.render(<p id="ready">{Object.keys(c.ITEMS).length} items</p>); return; }
  const ses = new Session(c.CATALOG, item, "lesson", () => 0);
  let refused = 0;
  const upTo = q.get("at") === "end" ? item.script.length : /^\d+$/.test(q.get("at") ?? "") ? Number(q.get("at")) : 0;
  for (const st of item.script.slice(0, upTo)) if (!ses.commit(st.move).accepted) refused++;
  let accepted = 0;
  const draw = () => root.render(
    <main id="ready" data-refused={refused} data-accepted={accepted}>
      <h2>{item.prompt}</h2>
      <ItemView session={ses} instrument={c.INSTRUMENT} disabled={upTo > 0}
        commit={(m) => { if (q.get("at") !== "play") return; if (ses.commit(m).accepted) accepted++; else refused++; draw(); }} />
    </main>,
  );
  draw();
});
