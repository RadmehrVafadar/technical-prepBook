- Confidence: 3/5
- Result: can get with hint
- Workon: Trace the written code through the callable interface and traversal before concluding it works.

# 1020. Number of Enclaves

## Code

[Python working file](1020-number-of-enclaves-v1.py)

## Session summary

1. Started November 12, 2026 at 06:20:07 PM EST (America/Toronto).
2. You clarified the grid shape, bounds, allowed moves and mutation, and expected return value.
3. You chose iterative traversal after considering Python recursion depth, proposed clearing land reachable from the boundary, and gave worst-case time and space proportional to the number of cells.
4. After an interviewer reminder to count individual land cells, you stated that you would count the remaining ones.
5. You wrote a stack-based traversal and explained marking land when adding it to prevent duplicates.
6. After your walkthrough, the interviewer asked you to trace the constructor assignment before dry-running the first example.
7. You paused for time before the dry run and asked to resume this attempt later.
8. After resuming, the interviewer asked about the constructor assignment, and you corrected a misspelling.
9. After a question about the traversal call, you identified and added the missing stack-processing loop.
10. After an interviewer question about name resolution, you corrected the method call.
11. You traced the first example through boundary removal and counting, identifying three remaining land cells.

## Feedback

1. **Advance this person to the next round?** No.
   You completed a viable solution, but the callable implementation and traversal needed interviewer prompts to uncover defects.
2. **Technical: 2 out of 4.** Your final code implements the stated traversal and count, while the initial version had a constructor typo, a method call error, and an incomplete traversal.
3. **Problem solving: 3 out of 4.** You chose a suitable boundary traversal and identified the missing loop after a prompt to inspect the call.
4. **Communication: 3 out of 4.** You clarified the input and explained the traversal and final count.
5. **Things you did well:** You chose iterative traversal with recursion depth in mind and marked cells when adding them to the stack.
6. **Areas of improvement:** Trace the actual callable interface and operations in the written code before concluding that it works.
7. **My advice:** Walk through object construction, the helper call, and one stack iteration against the written statements.
