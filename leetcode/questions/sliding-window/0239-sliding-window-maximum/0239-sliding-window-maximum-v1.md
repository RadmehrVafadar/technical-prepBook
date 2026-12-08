- Confidence: 2/5
- Result: not finished
- Workon: Trace when a candidate leaves the deque and when its index leaves the window.

# 239. Sliding Window Maximum

## Code

[Python working file](0239-sliding-window-maximum-v1.py)

## Session summary

1. Started November 25, 2026 at 6:07:44 PM EST (America/Toronto).

2. You clarified the size and value bounds, the allowed window length, ordering, duplicates, input mutation, and the absence of a stated complexity target.
   You walked through the opening example to confirm the return order.
3. You proposed rescanning each window and independently revised your initial linear estimate to a quadratic worst-case estimate after noticing the windows overlap.
   After a question about the first window's indices, you settled on inclusive endpoints for the code and independently switched the initial maximum from zero to negative infinity.
4. The interviewer initially said the saved code advanced both pointers, but the first saved version lacked both updates.
   You identified the omission independently and added the updates after appending each maximum.
5. At the interviewer's request, you chose [3, 3, 5, 5] with a window length of 2 and traced the saved method from initialization through the return of [3, 5, 5].
   You checked the duplicate maxima and the condition that stops the loop after the final full window.

6. You counted three windows and two checks per window on your example.
   When generalizing, you initially proposed dividing the list length by the window length and then adding one.
   The interviewer supplied the last starting index, the inclusive count, and the multiplication by the window length.
   You restated the resulting time bound.

7. You identified repeated maximum scans as the bottleneck and suggested a monotonic queue while comparing heaps, prefix maxima, and sorting.
   You noticed that removing one occurrence of a duplicated maximum can leave another occurrence in the window.
8. Your proposed rule skipped smaller arrivals.
   The interviewer asked what the queue would return after the maximum expired, and you identified that it could be empty.
   The interviewer suggested retaining smaller arrivals as candidates and asked whether an older, smaller value could still matter after a larger arrival.
   You proposed removing those older values from the back and, after a prompt about arrival order, identified the front as the end to check for expiration.
9. In your example starting with [-1, -2, 5], the interviewer walked through discarding the first two candidates when 5 arrived.
   The interviewer clarified that the front is removed only when its index is outside the new window.
   You requested a pause while working through the distinction between discarding a smaller candidate and expiring an index.
   You had completed and traced the baseline, and the optimization remained at the design stage.

## Feedback
