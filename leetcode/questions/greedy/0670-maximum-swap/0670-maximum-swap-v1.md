- Confidence: 3/5
- Result: not finished
- Workon: Run the saved function through one complete sample before discussing optimization.

# 670. Maximum Swap

## Code

[Python working file](0670-maximum-swap-v1.py)

## Session summary

1. Started November 30, 2026 at 5:41:46 PM EST (America/Toronto).
2. You clarified the input and output types, value range, complexity target, and behavior for zeros and already-maximal inputs.
3. The interviewer suggested enumerating digit pairs and explained the pair count and its factorial derivation after you asked for clarification.
4. You proposed scanning each suffix for an improvement and, after a tie-breaking question, chose the rightmost maximum.
   You explained quadratic time in the digit count and corrected your space estimate to linear after choosing a digit list.
5. You traced the sample and predicted the expected result, though the trace mixed up the index and value of the seven.
   After prompts, you corrected digit-list initialization and conversion, the swap assignment, and the join call.
6. On the interviewer-supplied duplicate-digit example, you explained why scanning from the right with a strict comparison keeps the rightmost nine.
   The interviewer supplied both swap results.
   You set aside the remaining indentation issue and requested wrap-up.

## Feedback

- **Advance this person to the next round? No.** You found a sound selection rule and needed several prompts to carry it through input conversion, the swap assignment, and the return.
- **Technical: 2 out of 4.** The selection logic is sound, and you corrected several implementation details after prompts. The required method interface remained incomplete.
- **Problem solving: 3 out of 4.** You developed the suffix scan, chose the rightmost tie after a prompt, and correctly accounted for repeated scans and digit storage.
- **Communication: 3 out of 4.** You clarified the contract and explained the tie rule, though the sample trace mixed up indices and values.
- **Things you did well.** You kept the first maximum encountered from the right and corrected your space estimate when you introduced the digit list.
- **Areas of improvement.** Verify the saved function through its intended entry point and track indices separately from digit values during the trace.
- **My advice.** Run one sample end to end before moving on.
