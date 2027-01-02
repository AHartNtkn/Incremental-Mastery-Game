// What a new player has to know, and no more (docs/theory/176): one page, whose button gives the first coin.

export const TUTORIAL = [
  "Everything you learn makes coins while you play.",
  "Coins buy flash cards and skills. Each skill you learn puts up a building. Coins also buy upgrades, which make a building earn more.",
  "When something you learned is due for review, it stops earning until you review it.",
];

export function Tutorial({ onDone }: { onDone: () => void }) {
  return (
    <div className="veil">
      <section className="card tutorial" role="dialog" aria-label="How to play">
        <header className="cardhead"><h2>Welcome to your town</h2></header>
        {TUTORIAL.map((t) => <p key={t}>{t}</p>)}
        <p>Here is your first coin. It buys your first flash card.</p>
        <div className="actions"><button className="primary" autoFocus onClick={onDone}>Take the coin 🪙</button></div>
      </section>
    </div>
  );
}
