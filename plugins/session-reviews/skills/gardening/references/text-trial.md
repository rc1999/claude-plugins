# The text trial

Finds out whether instructions for agents (root files, skills, rules, design docs) change the result. It costs many full agent runs, so estimate the price and get the user's yes first. It is worth it when always-loaded text is large, and again when the project moves to a new model, which may no longer need rules written for the last one. Below a few kilobytes, prune by judgment.

If the pstack `no-prose` skill is installed, follow it. Otherwise:

1. **Prune first.** Delete claims that restate code. Turn enforceable ones into guards. Try only what is left.
2. **Pick two real tasks**, one a past fix undone and one unsolved, with hidden tests. **Pilot them.** If the smallest text already scores near the top, the tasks are too easy to tell the texts apart: pick harder ones.
3. **Freeze the rule in writing before the first run.** For example: drop the larger text unless its median beats the smaller by 2 points in 10 on either task, or the smaller passes fewer hidden tests.
4. **Run three fresh agents per text and task.** Arms: everything, domain docs only, the minimum. Only the text differs. The runs cannot see each other, the fix, or its history.
5. **Audit the transcripts** for which files each run opened, and for leaks.
6. **Grade blind**: hidden tests and the repo's checks first, then a judge from another vendor on diffs with names and hashes stripped, read in both orders. Say so if the judge is the same model.
7. **Apply the rule as written**, and only to text these tasks exercise. Security, operations and deploy instructions were not tested, so they stay.

Report medians, spread, cost, the files nobody opened, and the limits. Read the judge's complaints about each diff too: they can point at real bugs.
