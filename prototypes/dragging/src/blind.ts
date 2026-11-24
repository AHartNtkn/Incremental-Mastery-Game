// A Dragology modifier that hides a drag's consequences.
//
// Declarative dragging previews the state a drop would produce. That is
// what makes it intuitive, and it is also feedforward: it shows the
// learner the result of a move before they commit to it. In a lesson
// that is teaching. In a test it gives away the part of the skill that
// is predicting the result.
//
// `blind(shown)` keeps the wrapped spec's drop state (so the drop still
// does what it would have done) but renders `shown` as the preview,
// usually the state at drag start. Put `.withFloating()` outside it so the
// dragged element still follows the pointer.

import {
  Modifier,
  modifier,
  renderStateReadOnly,
  type DragFrame,
  type DragInitContext,
  type DragSpecData,
} from "dragology";

class BlindOp<T extends object> extends Modifier<T> {
  readonly name = "blind";
  constructor(
    ctx: DragInitContext<T>,
    inner: DragSpecData<T>,
    readonly shown: (dropState: T) => T,
  ) {
    super(ctx, inner);
  }
  frame(frame: DragFrame) {
    const result = this.inner.run(frame);
    const shownState = this.shown(result.dropState);
    return { ...result, preview: () => renderStateReadOnly(this.ctx, shownState) };
  }
}

export const blind = modifier(BlindOp) as <T extends object>(
  shown: (dropState: T) => T,
) => (spec: import("dragology").DragSpec<T>) => import("dragology").DragSpec<T>;
