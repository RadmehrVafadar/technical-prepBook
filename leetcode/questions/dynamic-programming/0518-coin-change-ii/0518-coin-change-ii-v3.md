- Confidence: 3/5
- Result: can get with hint
- Workon: Map each row index to its represented amount before coding the loop bounds and base case.

# 518. Coin Change II

## Code

[Python working file](0518-coin-change-ii-v3.py)

## Session summary

1. Started December 15, 2026 at 5:05:29 PM EST (America/Toronto).
2. You clarified the types, input bounds, ordering, uniqueness, unlimited reuse, unreachable targets, and complexity expectations.
3. You proposed take-or-skip enumeration and raised Python recursion depth as a concern.
   The interviewer prompted you to include the denomination index alongside the sum in the explicit stack state.
4. You switched to cached counts before implementing enumeration.
   The interviewer supplied coins one and two with target three to probe double counting and confirmed that target zero has one combination.
5. You drew a table and traced the count for three by combining the previous row at three with the current row at one.
6. You wrote the two-row implementation.
   The interviewer flagged the use of the length of the integer target and, after several prompts about the index mapping, suggested using the target directly as the last index.
7. You chose to dry-run the same example through the written method.
   You corrected the row assignment and return value, traced both denomination passes to a result of two, and updated the space bound after a question about row size.

## Feedback

- **Advance this person to the next round? Yes.** You completed a correct counting method, corrected the row handoff during your trace, and justified the work in both loops.
- **Technical. 3 out of 4.** The saved method handles the agreed cases in O(n × (m + 1)) time and O(m + 1) auxiliary space, where n is the number of denominations and m is the target.
- **Problem solving. 3 out of 4.** You derived the two-row update after a double-counting probe and needed a direct prompt to translate your reversed table into valid Python indices.
- **Communication. 3 out of 4.** You clarified the contract precisely and made the repair observable when you traced actual row values through both passes.
- **Things you did well.** You caught and fixed the cached-row assignment and final lookup during your own dry run.
- **Areas of improvement.** State what index zero and the last index represent before translating a drawn table into array bounds.
- **My advice.** Write the index-to-amount mapping before writing either loop.
