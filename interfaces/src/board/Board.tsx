// The board as a piece of a page: what to do is written over it, with its tools, and it is handed a problem to pose or a
// walk to lead (board.ts).
import { useEffect, useReducer, useRef } from "react";
import { Board, type Tool } from "./board";
import type { Posed, Walk } from "./problem";
import { HOW } from "./Drawing";
import "./board.css";

/** One problem to solve. `judge` says whether what is handed in is right; `onDone` is called when the player goes on. */
export function PosedBoard(props: { posed: Posed; ask: string; judge: (text: string) => boolean; onDone: (text: string, ok: boolean) => void; onShow?: () => void }) {
  const [svg, board] = useBoard((b) => b.pose(props.posed), (text) => now.current.judge(text), () => { const r = board.current!.result!; now.current.onDone(r.text, r.ok); });
  const now = useRef(props);
  now.current = props;
  const b = board.current, tool = (t: Tool, name: string) => <button className="ghost" aria-pressed={b?.tool === t} onClick={() => b?.take(t)}>{name}</button>;
  return (
    <div className="board">
      <p className="board-ask">{props.ask}</p>
      <div className="board-tools">
        {tool("chalk", "Chalk")}{tool("rubber", "Rubber")}
        <button className="ghost" disabled={!b?.canUndo} onClick={() => b?.undo()}>Undo</button>
        <button className="ghost" disabled={!!b?.result} onClick={() => b?.wipe()}>Wipe</button>
        {props.onShow && <button className="ghost" disabled={!!b?.result} onClick={props.onShow}>Show me</button>}
      </div>
      <svg ref={svg} role="application" aria-label="Board" />
      {props.posed.figure?.probe && <div className="probe-foot"><p>{HOW}</p></div>}
    </div>
  );
}

/** A walk through a problem's solution. `mine` is the player's own answer, where that is what brought them here. */
export function WalkedBoard(props: { walk: Walk; mine?: string; label: string; onDone: () => void }) {
  const { walk, mine } = props;
  const [svg, board] = useBoard((b) => b.walk(walk, mine));
  const b = board.current, step = b ? b.step : walk.steps[0];
  return (
    <div className="board">
      <p className="board-ask" aria-live="polite">{step ? step.say : `${walk.end}${mine === undefined ? "" : walk.answer ? " Your answer is underneath, to compare." : ` Your answer was ${mine.split("|").join(", ")}.`}`}</p>
      <svg ref={svg} role="application" aria-label="Board" />
      {step && walk.figure?.probe ? <div className="probe-foot"><p>{HOW}</p></div>
        : <div className="actions">{!step && <button className="primary" onClick={props.onDone}>{props.label}</button>}</div>}
    </div>
  );
}

/** A board set up once, for as long as it is on the page. */
function useBoard(begin: (b: Board) => void, judge: (text: string) => boolean = () => false, next?: () => void) {
  const svg = useRef<SVGSVGElement>(null), board = useRef<Board>(undefined);
  const [, redraw] = useReducer((n: number) => n + 1, 0);
  useEffect(() => {
    const b = (board.current = new Board(svg.current!, redraw, judge));
    b.onNext = next;
    begin(b);
    return () => b.close();
    // eslint-disable-next-line react-hooks/exhaustive-deps -- the board is set up once; what changes is read through refs
  }, []);
  return [svg, board] as const;
}
