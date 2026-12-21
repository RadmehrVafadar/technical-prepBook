- Confidence: 3/5
- Result: can get with hint
- Workon: Trace a request that clears the first booking but conflicts with the second before asking for review.

# 729. My Calendar I

## Code

[Python](0729-my-calendar-i-v2.py)

## Session summary

1. Started December 21, 2026 at 6:28:12 PM EST (America/Toronto).
2. You clarified duplicates, endpoint behavior, bounds and return values. When asked about omissions, I raised arrival order and corrected your reading of the example.
3. You identified linear insertion cost despite binary search and proposed scanning all bookings before accepting.
4. When I asked about touching endpoints, you corrected both strict comparisons.
5. I flagged early acceptance after one nonconflict. You negated the separation test and moved acceptance outside the loop.
6. After I asked where the loop found its list, you fixed the missing instance reference.
7. You chose the supplied example and traced all three calls, including unchanged state after rejection and acceptance at equality.

## Feedback

- **Advance this person to the next round? Yes.** You independently chose a suitable baseline, corrected it with focused prompts and demonstrated the final behavior at the intern level.
- **Technical. 3 out of 4.** Your final scan correctly handles overlap and touching in linear worst-case time per call with linear total storage.
- **Problem solving. 2 out of 4.** You identified the cost of sorted insertion independently but needed prompts on equality and when acceptance was safe.
- **Communication. 3 out of 4.** You clarified the contract and traced the negation precisely despite briefly mixing up arrival order and overlap.
- **Things you did well.** You tracked the rejected request through the next call and explained why the calendar still contained just one booking.
- **Areas of improvement.** Your example never checked more than one saved booking, so it could miss the early acceptance bug.
- **My advice.** Before review, trace a request that clears the first booking and conflicts with the second.
