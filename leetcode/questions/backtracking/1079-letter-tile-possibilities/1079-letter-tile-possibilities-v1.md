- Confidence: 2/5
- Result: need review
- Workon: Trace one recursive call at a time, recording its local total before and after each child returns.

# 1079. Letter Tile Possibilities

## Code

[Python working file](1079-letter-tile-possibilities-v1.py)

## Session summary

1. Started 2026-12-16 16:59:30 EST (America/Toronto).

2. You enumerated the first example, recognized that the empty string is excluded, and clarified the input, bounds, output, tile reuse, ordering, and complexity expectations.
3. You proposed keeping or dropping each tile and deduplicating results.
   When asked how that would produce BA from AAB, you identified that it preserves input order.
4. You independently proposed letter frequencies and asked for a hint about reordering.
   The interviewer prompted you to use the remaining counts to choose the next letter.

5. You proposed decrementing positive counts and worried that restarting could repeat paths.
   The interviewer suggested iterating over distinct available letters once per position and connected this to Generate Parentheses.
6. At 18:03 EST you reported watching a solution video and described accumulating counts across lengths with frequency-based backtracking.
   You estimated exponential time with base two and linear space.
   The interviewer asked you to reconsider the time estimate using distinct tiles.

7. After prompts about the choices left at each position, you suggested factorial and the interviewer confirmed the four-tile count.
8. You implemented decrement, recursive accumulation, and restoration.
   After questions about initialization and resetting the total, you moved it outside the loop and added the missing import after a prompt.
9. You chose AAB and predicted eight, then lost track of the local totals during the trace.
   After coaching on separate call frames, you identified the next recursive call and which caller waits for it.
10. You ended the mock reporting that the code and complexity were still unclear.

## Feedback

- **Advance this person to the next round? No.** For this internship mock, you needed substantial help and could not yet explain the working implementation independently.
- **Technical. 2 out of 4.** Your final recurrence and restoration are correct, but you needed help fixing the accumulator and did not account for recursive stack depth or justify runtime.
- **Problem solving. 2 out of 4.** You identified frequencies independently but needed a counterexample, hints, and a solution video to develop the traversal.
- **Communication. 3 out of 4.** You clarified the contract precisely and identified where you lost track of state, though the trace left the caller and child totals ambiguous.
- **Things you did well.** You reconciled the empty string with the example and explained why resetting the total inside the loop discarded earlier choices.
- **Areas of improvement.** Explain what each call returns and separate the number of calls from the work per call.
- **My advice.** Keep one line per active call and update the waiting total only when its child returns.
