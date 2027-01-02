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
      { title: "Facts to remember", picture: "fact", text: ["Some math is a single fact that is worth knowing by heart, such as 2 + 2 = 4. Each seedling in the park has one of these facts for you to learn.", "Tap a seedling to buy a few facts and learn them. They cost much less than a book, and the price is written beside them. When you remember a fact, its seedling grows into a tree that earns coins."] },
    ],
    done: "Keep playing",
  },
  review: {
    pages: [
      { title: "Do you still remember?", picture: "building", text: ["After a while, the game checks that you still remember what you learned. A building or tree that is ready for a check glows, and it earns nothing until you have done the check.", "Tap whatever is glowing and answer the question. If you get it right, it earns coins again, and the next check comes later."] },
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
