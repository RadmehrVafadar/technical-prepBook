- Confidence: 2/5
- Result: need review
- Workon: State what one helper call returns before coding.

# 1079. Letter Tile Possibilities

## Code

[Python](1079-letter-tile-possibilities-v2.py)

## Session summary

1. Started 2026-12-20 11:33:00 EST (America/Toronto).
2. You clarified the alphabet, duplicates, length, output and complexity requirements.
   I pointed out the missing single B in your example.
3. You used the small bound to justify generating arrangements and deduplicating with a set.
   I challenged the subset runtime and supplied frequency-based recursion, counting and restoration before you implemented your baseline.
4. You asked for less unsolicited help, then asked why frequencies work and how branches change.
   I traced restoration and explained how positive counts determine the choices.
5. You began tracing AAB and worked through subtotal scope with guidance.
   I flagged the extra argument, local initialization, indentation and discarded return.
   You corrected these and explained why the root returns the full count.
6. You traced AAB through the zero-count leaf, restoration and the next choices, predicting eight.
   I supplied the branch totals of five and three.
7. You justified linear stack depth and reconsidered exponential subset counting after an all-distinct prompt.
   I supplied the scan cost and factorial call count, which you combined correctly.

## Feedback

- **Advance this person to the next round? No.** Your final code works, but the guided implementation leaves too little evidence of independent completion for this internship mock.
- **Technical. 2 out of 4.** You restored counts correctly and explained stack depth, but needed prompts to fix subtotal scope and return flow and to account for each key scan.
- **Problem solving. 2 out of 4.** You proposed a viable set-based baseline using the input bound, and I intervened too early to see whether you could finish it independently.
- **Communication. 3 out of 4.** You clarified the contract and pinpointed your uncertainty about branching, though the trace skipped the subtotals at the root.
- **Things you did well.** You explained why the exhausted call returns zero and why the root result answers the question.
- **Areas of improvement.** Distinguish the shared counts from each call's local subtotal and track both when a child returns.
- **My advice.** Before coding, finish the sentence "Given these remaining tiles, this call returns ..." and use it to predict a leaf and its parent.
