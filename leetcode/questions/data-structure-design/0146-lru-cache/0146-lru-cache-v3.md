- Confidence: 3/5
- Result: can get with hint
- Workon: Trace the saved public operations from construction through an eviction and a lookup.

# 146. LRU Cache

## Code

[Python working file](0146-lru-cache-v3.py)

## Session summary

1. Started November 29, 2026 at 12:46:18 PM EST (America/Toronto).

2. You asked about key and value bounds, total calls, operation mix, runtime, and space requirements.
   At your request, the interviewer suggested clarifying capacity and existing-key writes. You described updating the stored value and recency.

3. You proposed a lookup map and linked nodes, then added backward links while working through removal. You identified the need to retain each node's key for eviction.
   When asked about the position of a node found by a read, you said it should be moved to the most-recent position.

4. You submitted a baseline with constructor, insertion and removal helpers, writes, and reads. The saved successful read returned the value without changing recency.

5. After a second question about successful-read recency, you added calls to remove and reinsert the node before returning its value.
6. You declined a dry run due to time. Focused review questions surfaced missing instance references in the constructor and helper calls, which you corrected.
7. You described the correct neighbor reconnection and corrected the misspelled local name after the interviewer pointed out the remaining mismatch. You then asked to wrap up.

8. You requested that the attempt be recorded as a pass after receiving feedback.

## Feedback

- **Advance this person to the next round? Yes.** Pass recorded at your request. You independently chose a viable design and corrected the baseline after prompts. We skipped the dry run.
- **Technical: 3 out of 4.** The final saved operations are coherent on inspection, with average constant-time operations and capacity-proportional space. The public class name differs from the required interface.
- **Problem solving: 3 out of 4.** You independently chose the lookup and linked-node design, added reverse links, and retained keys for eviction, but needed prompting to implement successful-read recency.
- **Communication: 3 out of 4.** You clarified the bounds and runtime and reasoned through both pointer updates, but did not demonstrate the full operation sequence.
- **Things you did well.** You distinguished updates from inserts and identified what eviction must remove from both representations.
- **Areas of improvement.** Carry the successful-read rule into the first implementation and verify it through the saved public operations.
- **My advice.** Trace a hit, an insert at capacity, and a lookup for the evicted key in one sequence.
