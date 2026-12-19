- Confidence: 3/5
- Result: need review
- Workon: Define what each recursive call counts before coding.

# 494. Target Sum

## Code

[Python](0494-target-sum-v1.py)

## Session summary

1. Started 2026-12-19 10:42:09 EST.
2. You clarified the example, bounds, ordering, sign restrictions, unreachable targets and return type.
3. I explained distinct signs for zero, the absolute target bound and parity, then suggested tracking counts by reachable sum and mentioned a subset transformation.
4. You explored parity and corrected your proposed return from false to zero. I reminded you to check the absolute target.
5. You proposed recursively branching on each sign, counting matching totals at the leaves, and justified exponential time and linear stack space using the length bound.
6. You corrected the stopping index and returned one or zero at each leaf. After I asked about counter scope, you identified the local binding. I explained the uninitialized read and suggested returning both branch counts added together and returning the initial call. You implemented that change.
7. You traced the guards for five ones, then switched to three ones targeting three and followed the subtraction path. I supplied the leaf result and all-positive outcome before you combined the root counts.
8. You declined a second trace. I demonstrated two ones targeting zero, so independent verification of two contributing branches remains open.
9. You ended the mock before attempting optimization. I mentioned memoization by index and running sum at wrap-up.
10. You requested a later retry, eligible from 2026-12-20 12:23 EST.

## Feedback

- **Advance this person to the next round? No.** You completed a correct baseline, but needed direct guidance on the central counting step and verification.
- **Technical. 2 out of 4.** Your final recursion is correct with exponential time and linear stack space, but you needed help resolving scope and propagating counts.
- **Problem solving. 2 out of 4.** You independently chose exhaustive search and defined the leaf result, while I supplied the pruning rules and how to combine returns.
- **Communication. 3 out of 4.** You clarified the contract and explained branching and stack depth clearly, though repeated requests for more questions delayed implementation.
- **Things you did well.** You caught the stopping-index error and explained why the length bound makes recursion manageable.
- **Areas of improvement.** Trace both child returns yourself before concluding the count is correct.
  Your guard compares the sum to the signed target, so large negative targets can cause unnecessary work without changing the answer.
- **My advice.** Before coding, say what one helper call returns for the remaining positions.
