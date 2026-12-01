- Confidence: 4/5
- Result: can get with hint
- Workon: Explain why keeping the earlier end preserves the best achievable result.

# 435. Non-overlapping Intervals

## Code

[Python working file](0435-non-overlapping-intervals-v3.py)

## Session summary

1. Started December 1, 2026 at 5:06:37 PM EST (America/Toronto).

2. You said you remembered the problem and clarified the input shape and bounds, endpoint validity, ordering, duplicates, overlap, and the zero-removals result.
   Your saved notes already covered input mutation when the interviewer raised it.

3. You proposed sorting and keeping a stack of compatible intervals, retaining the earlier end on conflict.
   The interviewer restated the end comparison while you worked through the cases, and you combined them into one branch.
   After the interviewer asked what the stack represented, you changed the return value to the original count minus the retained count.

4. You chose a dry run that exercised equal ends and touching endpoints and traced a result of one.
   The interviewer pointed you to the sort call, and you corrected its reference to the input parameter.

## Feedback

- **Advance this person to the next round? Yes.** The corrected baseline meets the agreed contract and the return-value and naming fixes needed only focused prompts.
- **Technical: 3 out of 4.** Your implementation handles conflicting intervals and touching endpoints with O(n log n) time and O(n) auxiliary space after the sort-variable correction.
- **Problem solving: 3 out of 4.** You proposed the earlier-end rule and consolidated the conflict branches, then derived the removal count after a prompt about what the stack held.
- **Communication: 3 out of 4.** You clarified the contract and traced the stack through a case that exercised the overlap boundary.
- **Things you did well.** You checked what happens when endpoints touch and walked through the actual replacement and append branches.
- **Areas of improvement.** Your justification leaned on interval size, which does not fully explain why the earlier end is the right comparison.
- **My advice.** Explain why any later interval compatible with the later-ending choice also fits after the earlier-ending choice.
