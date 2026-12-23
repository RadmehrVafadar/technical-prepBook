- Confidence: 3/5
- Result: need review
- Workon: Write the stored state after each update and use it unchanged for both boundary queries.

# 1352. Product of the Last K Numbers

## Code

[Python](1352-product-of-the-last-k-numbers-v1.py)

## Session summary

1. Started 2026-12-23 17:04:41 EST.
2. You clarified bounds, query validity, repeated calls, duplicates, workload and overflow.
3. You independently corrected the starting index to n - k and explained worst-case linear query time and storage.
   The interviewer supplied the per-operation costs.
4. After prompts about subtraction and multiplying by zero, you used the list length and initialized the product to one.
5. The interviewer suggested tracing [1, 2, 3] and pointed out that indices should access the stored list.
   You chose the prompt example [2, 5, 4] and predicted 20 for k = 2, but the loop still indexed self.k.
   The interviewer asked which attribute supplies the first factor.
6. You identified the correct attribute and saved the fix after the prompt.
7. After baseline feedback, you resumed the constant-time follow-up and independently derived prefix division for positive inputs using 240 divided by 12 and 48.
8. The interviewer raised zero, explained why replacing it with one fails, and supplied the reset to [1], count boundary and division rule using [2, 0, 3].
   You restated when a query crosses zero and began implementing the follow-up.
9. After prompts about the first append and the zero branch, you initialized the sentinel and used an else to prevent appending zero.
10. On the interviewer’s 2, 0, 3 trace, you corrected the equality guard for k = 2.
    The interviewer clarified negative indexing and corrected the top value to 3 for k = 1.
11. Asked about the return type, you identified float division and switched to integer division.
    The interviewer pointed out the query method spelling.

12. You corrected the public method name and requested the full evaluation.

## Feedback

### Full mock

- **Advance this person to the next round? Yes, narrowly.** Your working baseline and independent derivation of the key optimization meet the internship bar despite substantial help with zeros.
- **Technical. 3 out of 4.** Your final implementation handles both sides of the zero boundary, though you needed prompts to fix control flow, indexing and the return type.
- **Problem solving. 2 out of 4.** You derived the ratio for positive values independently, but the interviewer supplied the reset, sentinel and exact boundary.
- **Communication. 3 out of 4.** You clarified the contract thoroughly and explained your examples, though you switched the last value from 3 to 2 during the trace.
- **Things you did well.** Changing k while keeping the stream fixed helped you identify the correct divisor.
- **Areas of improvement.** Carry known constraints into the redesign and distinguish amortized update cost from worst-case cost.
- **My advice.** Write down the state once after a reset and reuse it to trace the shortest query that crosses zero and the longest one that avoids it.

### Baseline

- **Advance this person to the next round? Yes.** You independently derived a viable baseline and completed it with focused debugging help at the intern level.
- **Technical. 3 out of 4.** The corrected code handles zero and repeated queries, though the initial trace missed a runtime attribute error.
- **Problem solving. 3 out of 4.** You justified the suffix boundary and worst-case costs independently but needed help with initialization and state access.
- **Communication. 3 out of 4.** You clarified the contract thoroughly and explained the loop bounds, though you briefly mixed up the query argument and result.
- **Things you did well.** Your own examples exposed the extra index subtraction before coding.
- **Areas of improvement.** Account for amortized constant-time append, O(k) queries and O(n) storage separately, and check a query that includes zero.
- **My advice.** Read each expression literally and name the object and value it resolves to before moving on.
