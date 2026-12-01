// Monuments on the screen (note 88 §4c; note 76 Props. 8 and 9). A monument opens on the town when its
// puzzle's units are learned; it is bought once with coins, for the price fixed at its opening (Rule M″), and
// buying it opens its one puzzle. The puzzle is a drag workspace with the puzzle's moves only, run in the
// session's play mode: nothing is graded and nothing is study (Prop. 8 condition 2). Each solution's scores
// join the player's best, and the panel states what the puzzle adds to coin income now, up front (principle 13).

import { useMemo, useState } from "react";
import type { ContentPackage } from "../content/schema";
import type { Puzzle } from "../../../interfaces/src/engine/puzzle";
import { puzzleItem, scoresOf } from "../../../interfaces/src/engine/puzzle";
import { puzzleUnits } from "../content/monuments";
import { DAY_MS, nowLattice, type GameState } from "../core/game";
import { canBuyMonument, income, monumentPrice, puzzleGain, currentSchedule } from "../core/coins";
import type { Node } from "../content/schema";
import { ItemRunner } from "./ItemRunner";
import { coins } from "./CoinShop";
import { countdown } from "./clock";
import { scaled } from "../core/puzzles";

/** The radial chart of a puzzle's scores (decision 2026-12-01 "Puzzle score shown as a radial chart"): one axis per
 *  metric, the ideal at the rim and the worst counted at the centre, each kept solution a polygon. With fewer than
 *  three metrics the axes are bars. The bonus is computed from the dominated region (core/puzzles.ts), not from
 *  the drawn area. */
export function ScoreChart({ puzzle, front }: { puzzle: Puzzle<any>; front: number[][] }) {
  const n = puzzle.metrics.length, R = 46;
  const at = (i: number, r: number) => {
    const a = -Math.PI / 2 + (2 * Math.PI * i) / n;
    return [R * r * Math.cos(a), R * r * Math.sin(a)];
  };
  const v = (s: number[], i: number) => scaled(s[i], puzzle.metrics[i].worst, puzzle.metrics[i].ideal);
  if (n < 3) return (
    <svg className="scorechart" viewBox={`0 0 120 ${14 * n + 4}`} role="img" aria-label="Your best scores">
      {puzzle.metrics.map((m, i) => (
        <g key={m.id} transform={`translate(0,${2 + 14 * i})`}>
          <text x={0} y={9} className="axis">{m.name}</text>
          <rect x={44} y={2} width={72} height={8} rx={3} className="bar-bg" />
          <rect x={44} y={2} width={72 * Math.max(0, ...front.map((s) => v(s, i)))} height={8} rx={3} className="bar-fg" />
        </g>
      ))}
    </svg>
  );
  return (
    <svg className="scorechart" viewBox="-70 -60 140 120" role="img" aria-label="Your best scores">
      {puzzle.metrics.map((m, i) => { const [x, y] = at(i, 1), [tx, ty] = at(i, 1.22); return (
        <g key={m.id}><line x1={0} y1={0} x2={x} y2={y} className="axis-line" /><text x={tx} y={ty} textAnchor="middle" className="axis">{m.name}</text></g>
      ); })}
      <polygon points={puzzle.metrics.map((_, i) => at(i, 1).join(",")).join(" ")} className="rim" />
      {front.map((s, k) => <polygon key={k} points={puzzle.metrics.map((_, i) => at(i, v(s, i)).join(",")).join(" ")} className="solution" />)}
    </svg>
  );
}

const percent = (x: number) => `${Math.round(100 * x)}%`;

/** What the monument panel says and offers: buy it, wait for coins, or play its puzzle. */
export function MonumentPanel(props: {
  g: GameState; nodes: Node[]; id: string; puzzle: Puzzle<any>; open: boolean;
  onBuy: () => void; onPlay: () => void; onClose: () => void;
}) {
  const { g, id, puzzle } = props;
  const bought = g.coins.monuments.includes(id);
  const price = monumentPrice(id);
  const y = income(g.coins, g.mem, props.nodes, nowLattice(g));
  const step = currentSchedule().bonuses[puzzle.id];
  const best = g.coins.fronts[puzzle.id] ?? [];
  let text: string;
  if (bought) {
    const gain = puzzleGain(g.coins, puzzle.id);
    text = best.length
      ? `Your best: ${best.map((s) => puzzle.metrics.map((m, i) => `${s[i]} ${m.name}`).join(", ")).join("; ")}. It adds ${percent(gain)} to coin income${step !== undefined ? `; ${percent(step)} at the best score found so far, more beyond it` : ""}.`
      : `Solve it to raise coin income${step !== undefined ? `, by ${percent(step)} at the best score found so far` : ""}. Every better solution adds more.`;
  } else if (price === undefined) {
    const why = currentSchedule().missing[0];
    text = `Its puzzle is ready, but no price is computed for it yet${why ? `: ${why}` : "."}`;
  } else {
    const short = price - g.coins.m;
    text = `${coins(price)} opens its puzzle${step !== undefined ? `, which can raise coin income by ${percent(step)} and more` : ""}.${short > 0 ? ` Enough coins in ${y > 0 ? countdown((short / y) * DAY_MS) : "–"}.` : ""}`;
  }
  return (
    <div className="peek" role="status">
      <b>{puzzle.placeholder ? "A monument (placeholder puzzle)" : "A monument"}</b>
      <span>{text}</span>
      {bought && best.length > 0 && <ScoreChart puzzle={puzzle} front={best} />}
      <div className="picks">
        {!bought && price !== undefined && <button className="buy" disabled={!canBuyMonument(g.coins, id, props.open)} onClick={props.onBuy}>{`Buy for ${coins(price)}`}</button>}
        {bought && <button className="buy" onClick={props.onPlay}>{best.length ? "Play again" : "Play the puzzle"}</button>}
        <button className="ghost" onClick={props.onClose}>×</button>
      </div>
    </div>
  );
}

/** The puzzle slot: the puzzle's workspace in play mode. Done with a solution hands its scores on. */
export function PuzzleCard(props: { pkg: ContentPackage; puzzle: Puzzle<any>; dev: boolean; onSolved: (scores: number[]) => void; onClose: () => void }) {
  const { pkg, puzzle } = props;
  const item = useMemo(() => puzzleItem(puzzle, puzzleUnits(puzzle, pkg.catalog)), [puzzle, pkg]);
  const [last, setLast] = useState<number[] | null>(null);
  const [round, setRound] = useState(0);
  return (
    <div className="veil" onClick={props.onClose}>
      <section className="card" role="dialog" aria-label="Puzzle" onClick={(e) => e.stopPropagation()}>
        <header className="cardhead">
          <h2>Puzzle</h2>
          <button className="ghost close" aria-label="Close" onClick={props.onClose}>×</button>
        </header>
        {last ? (
          <>
            <p className="say">{`Solved: ${puzzle.metrics.map((m, i) => `${last[i]} ${m.name}`).join(", ")}.`}</p>
            <div className="actions">
              <button className="ghost" onClick={props.onClose}>Close</button>
              <button className="primary" onClick={() => { setLast(null); setRound((r) => r + 1); }}>Try another way</button>
            </div>
          </>
        ) : (
          <ItemRunner key={round} catalog={pkg.catalog} item={item} mode="play" seed={0} instrument={pkg.instrument} dev={props.dev}
            show={(s) => pkg.show?.(item.id, s) ?? ""}
            onDone={(r) => {
              if (!r.verdict.ok) return;
              const scores = scoresOf(puzzle, r.state, r.moves ?? []);
              setLast(scores);
              props.onSolved(scores);
            }} />
        )}
      </section>
    </div>
  );
}

/** The bubble over a monument: its price until bought, then what its puzzle adds now. */
export function monumentLabel(g: GameState, id: string, puzzle: string): string | undefined {
  if (g.coins.monuments.includes(id)) return `🧩 +${percent(puzzleGain(g.coins, puzzle))}`;
  const p = monumentPrice(id);
  return p === undefined ? undefined : coins(p);
}
