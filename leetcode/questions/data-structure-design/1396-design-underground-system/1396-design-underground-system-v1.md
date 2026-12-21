- Confidence: 2/5
- Result: need review
- Workon: Trace a second completion on the same route before requesting review.

# 1396. Design Underground System

## Code

[Python](1396-design-underground-system-v1.py)

## Session summary

1. Started 2026-12-21 17:36:16 EST.
2. You clarified direction, bounds, call mix, overlapping trips and query guarantees.
   I raised the one-active-trip rule when you asked about missed questions.
3. You proposed tracking active passengers by ID and storing durations by directed route, identifying the scan required for each average.
4. I prompted you to find two running values for constant-time queries.
   You identified total duration and count, and I clarified that the count measures completed trips.
5. You chose nested dictionaries and described updating both values.
   I flagged indexing missing keys and reminded you to remove completed passengers.

6. After focused questions, you fixed the end-station membership syntax and the undefined denominator.
7. You expected floor division to preserve the fraction.
   I explained the operator and you switched to true division.
8. When asked what remained after checkout, you identified the stale entry and deleted it by passenger ID.

9. You chose the first sample trip and correctly traced initialization, updates, removal and the average of five.
   I supplied the second-trip update after you chose to stick with the first example.
10. You described linear storage but also assigned linear time to one insertion.
    After a prompt you recognized that checkout touches a fixed number of entries, and I supplied the final complexity breakdown.

## Feedback

- **Advance this person to the next round? Yes.** You met the intern bar with a working solution, a viable independent baseline and a precise walkthrough after coaching.
- **Technical. 3 out of 4.** Your final code handles directional averages and cleanup, though you needed help with missing keys, division and the cost of one operation.
- **Problem solving. 2 out of 4.** You separated passengers from routes and identified the scan, then derived the sum and count after a targeted hint.
- **Communication. 3 out of 4.** You clarified the contract and traced state precisely, though your complexity explanation mixed one call with the entire workload.
- **Things you did well.** You explained why the active entry disappears while the completed route remains available to query.
- **Areas of improvement.** Separate average constant time per call from linear total work and count active passengers plus distinct completed routes for storage.
- **My advice.** Before requesting review, trace a repeated route with a fractional average to check accumulation and division.
