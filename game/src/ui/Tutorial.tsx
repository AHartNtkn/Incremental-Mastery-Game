// What a new player has to know, and when they need it (docs/theory/176): three short pages before the first lesson, the
// last of which gives the first coin, and two more notes, one when the first building stands and one when the first
// review is due. Each page explains one thing, next to its picture.

import { useState, type ReactNode } from "react";
import type { Sprite } from "../content/schema";
import type { Building } from "../content/town";
import { ShutBook } from "./Arrival";

type Page = { title: string; text: string[]; picture: "book" | "building" | "coin" | "fact" };

export const TUTORIAL: Record<"start" | "built" | "review", { pages: Page[]; done: string }> = {
  start: {
    pages: [
      { title: "Welcome!", picture: "book", text: ["This town grows when you learn math.", "A book lying on the ground is a lesson. Tap a book to open it. The lesson shows you how to do something, and then gives you a few problems to try."] },
      { title: "Lessons become buildings", picture: "building", text: ["When you pass a lesson, a building goes up where the book was.", "The building earns coins for you for as long as you are playing."] },
      { title: "Your first coin", picture: "coin", text: ["Opening a book costs coins. The price is written under it.", "Here is one coin. It is enough for your first book."] },
    ],
    done: "Take the coin",
  },
  built: {
    pages: [
      { title: "Your first building", picture: "building", text: ["It is earning coins now. You can see how many you have at the top of the screen.", "Tap the building to buy something for it, such as a tree or a lantern. Each thing you add makes the building earn more."] },
      { title: "Facts to remember", picture: "fact", text: ["Some things in math are worth knowing by heart, such as 2 + 2 = 4. Each of these facts belongs to something small in the town, such as a tree, a signpost or a stone by the road.", "You can start with the seedlings in the park. Tap one to buy a few facts and learn them. The price is written beside them, and it is much less than a book costs.", "As soon as you learn a fact, the thing it belongs to starts earning coins. If it is a seedling, it also grows into a tree."] },
    ],
    done: "Keep playing",
  },
  review: {
    pages: [
      { title: "Time for a little care", picture: "building", text: ["Everyone forgets things after a while. So now and then, a place you made will glow and need a little care, such as sweeping or mowing. It takes a break from earning coins until then.", "Tap it and answer a question about what you learned there. That puts it right, and it goes back to earning coins. If you don't remember, that's all right. The game will show you."] },
    ],
    done: "Keep playing",
  },
};

export function Tutorial({ part, plot, seedling, onDone }: { part: keyof typeof TUTORIAL; plot?: Building; /** What a fact's thing looks like in town before it is bought; without one, the town has none. */ seedling?: Sprite; onDone: () => void }) {
  const done = TUTORIAL[part].done, pages = TUTORIAL[part].pages.filter((p) => p.picture !== "fact" || seedling);
  const [at, setAt] = useState(0), page = pages[at], last = at === pages.length - 1;
  const house = plot?.building && <img src={plot.building.src} alt="" />;
  const pictures: Record<Page["picture"], ReactNode> = {
    book: plot?.arriving && <svg viewBox="-75 0 150 95" aria-hidden><ShutBook sprite={plot.arriving} /></svg>,
    building: house, coin: <span aria-hidden>🪙</span>, // small things are drawn on a canvas around their place, their foot 40 below it, so this is the part with something on it
    fact: seedling && <svg viewBox={`${seedling.width / 2 - 13} ${seedling.height / 2 + 20} 26 24`} aria-hidden><image href={seedling.src} width={seedling.width} height={seedling.height} /></svg>,
  };
  return (
    <div className="veil">
      <section className="card tutorial" role="dialog" aria-label={page.title}>
        <div className="picture">{pictures[page.picture]}</div>
        <h2>{page.title}</h2>
        {page.text.map((t) => <p key={t}>{t}</p>)}
        <div className="actions">
          {at > 0 && <button className="ghost" onClick={() => setAt(at - 1)}>Back</button>}
          <button key={at} className="primary" autoFocus onClick={() => (last ? onDone() : setAt(at + 1))}>{last ? done : "Next"}</button>
        </div>
      </section>
    </div>
  );
}
