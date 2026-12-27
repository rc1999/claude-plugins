# The score

How many past bugs would the guards stop today? A count of guards does not say.

1. **Pick the bugs before you look at them**: the last 20 merged fixes of bugs in the product, or all of them where there are fewer. Write the list down first. Leave out fixes to docs and to the checks. Where guards were built during that time, take 20 from before the first guard as well, and score the two groups apart: the later fixes are often the bugs the guards were written for.
2. **Put each bug back** in a throwaway copy of the current code: reverse the fix, and leave out the tests that came with it. A fix's own test catches that one bug and says nothing about the next like it. Where the reversal conflicts, put the bug back by hand from the fix's description. Reversals that touch different code can share one copy, so the full test suite runs once for all of them. Then bring back each fix's own tests and see them fail: that proves the bug is really there.
3. **Run the checks** from the cheapest: types, every lint command the repo has, then the tests. Read each failure. It counts only when it fails because of the bug. A type error in the fix's own test, or a check that only says "this code changed", does not.
4. **Sort each bug** into one group:
   - **stopped**: a check that covers the whole family fails for the right reason, or the bug can no longer be written. A guard that landed with the fix counts here
   - **own test only**
   - **missed**
   - **could not be put back**: the code has moved on too far
5. **Score**: stopped, out of all but the last group. Report the four counts, never the percentage alone.

Read the missed and own-test-only bugs together. Two alike are a weed for step 2 of the skill.

Record the score in the ledger with its date and commit. Measure again at the next full run on newer fixes, so the score says whether guards stop new mistakes and not only the ones they were written for. It is a measure, never a target: a guard built to raise it still has to pass step 4 of the skill.
