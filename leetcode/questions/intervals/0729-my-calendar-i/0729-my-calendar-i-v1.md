- Confidence: 2/5
- Result: need review
- Workon: Trace the overlap condition on touching and overlapping bookings before appending.

# 729. My Calendar I

## Code

[Python](0729-my-calendar-i-v1.py)

## Session summary

1. Started December 17, 2026 at 5:05:27 PM EST (America/Toronto).

2. You clarified rejection behavior, overlap frequency, touching endpoints, input ordering, integer bounds, Boolean output, and complexity requirements.
3. The interviewer corrected the exponent for one billion to nine.
4. When you asked about missing clarifications, the interviewer suggested asking how many booking calls the calendar must handle.

5. You clarified request order and confirmed the limit of 1,000 requests after the prompt.
6. You proposed sorted bookings and checks on both neighbors. After questions about front insertion, you revised the worst-case booking time from logarithmic to linear.
7. After a prompt about a single booking, you included equality in the loop condition. The interviewer explained where the left pointer lands for earlier and later starts.
8. The interviewer asked you to trace the first two example calls and explained short-circuit evaluation and the strict index bound.
9. You traced the incorrect insertion of (7, 12) after (4, 9), noticed the missing return, and identified the previous booking's end check.
10. The interviewer suggested using the final left pointer directly and asked about adjacent indices. You paused to look for a video before completing the implementation.

11. You returned and proposed a linear scan because sorted list insertion already costs linear time in the worst case.
12. You chose to reject during the scan and append only after it finishes. The interviewer prompted you to describe non-overlap and supplied the reversed touching example.
13. You suggested using or for non-overlap. The interviewer used your overlapping example to expose the reversed comparison and explained that the two strict overlap comparisons require and.
14. When the touching case remained unclear, the interviewer suggested comparing the later start with the earlier end.

15. The interviewer incorrectly described the handoff at nine as an overlap, then corrected that statement and explained the shared hour when the first booking extends to ten.
16. The interviewer reframed the check as two ways a request can fit around a fixed booking.

17. You tried testing whether either endpoint falls inside a booking. The interviewer flagged touching endpoints and supplied a containment case.
18. At your request, the interviewer supplied the comparison between the later start and earlier end in Python.

19. You returned to the two non-overlap cases and wrote a working scan that rejects conflicts before appending.
20. You declined a final dry run, leaving your own trace of state across rejection and a later call unverified.
21. For a million requests you proposed a binary search tree. The interviewer mistakenly said overlapping requests, then clarified that the bookings were consecutive after you pointed out that overlaps would be rejected.
22. You identified the chain produced by chronological insertion. After the interviewer introduced self-balancing trees and a three-node example, you selected the middle booking as root.
23. You explained why the left subtree can be skipped and included equality after a boundary prompt. You chose the linear scan for the original limit.

## Feedback

- **Advance this person to the next round? No.** You completed the implementation, but needed substantial guidance to turn the booking rules into a reliable condition at the internship level.
- **Technical. 3 out of 4.** Your final scan correctly handles touching and containment, preserves state on rejection, and uses linear worst-case time per request and linear total storage.
- **Problem solving. 2 out of 4.** You recognized that a scan matches sorted-list insertion in the worst case, but needed repeated help with insertion indices and overlap logic.
- **Communication. 3 out of 4.** You clarified input order and endpoint rules and narrated the faulty insertion precisely, though your explanations sometimes switched between acceptance and rejection.
- **Things you did well.** You simplified the design and identified how ordered input can turn a tree into a chain.
- **Areas of improvement.** I gave conflicting guidance about touching endpoints, which added confusion. Your final code resolved that boundary, but you skipped tracing the corrected state changes.
- **My advice.** Before calling the next implementation complete, trace a rejected request followed by a valid request that would fail if the rejected one had been saved.
