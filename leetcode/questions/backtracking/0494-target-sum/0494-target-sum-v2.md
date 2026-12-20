- Confidence: 4/5
- Result: clean
- Workon: Identify a repeated call and explain what result you can reuse.

# 494. Target Sum

## Code

[Python](0494-target-sum-v2.py)

## Session summary

1. Started 2026-12-20 13:05:54 EST.
2. You recalled parity and sum checks, clarified bounds and asked about zero signs.
   I explained the doubling effect of zero.
3. You described both branches, leaf counts and complexity before coding.
   I repeated your base case while you were writing it.
   You independently combined the counts and returned the initial call.
4. You chose three ones targeting one and corrected your prediction to three.
   After I isolated the call at index two with sum negative two, you traced both leaves and their combined return correctly.
5. You suggested caching and requested another attempt to finish the optimization follow-up, eligible from 2026-12-21 13:28 EST.

## Feedback

- **Advance this person to the next round? Yes.** You delivered a correct baseline for the stated bounds and explained the count.
- **Technical. 3 out of 4.** Your implementation and complexity analysis are correct, though the range check misses an early exit for large negative targets.
- **Problem solving. 3 out of 4.** You independently derived the counting recurrence and identified caching without defining the reusable state.
- **Communication. 3 out of 4.** You explained the branches clearly and distinguished intermediate sums from leaf checks after a focused question.
- **Things you did well.** You predicted the count by choosing the negative position and reconciled it with the recursive returns.
- **Areas of improvement.** Check both ends of the reachable range and distinguish the running sum from the returned count during traces.
- **My advice.** Trace two paths to the same call and explain what you could reuse.
