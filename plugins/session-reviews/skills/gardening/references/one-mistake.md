# One mistake

A small run for a mistake somebody has just corrected. One pull request holds the fix and what stops the next one.

1. **Name it.** Say in one sentence what went wrong and what is right. Take it from what the user typed, or from their last correction in this chat.
2. **Find its earliest catch.** Ask what could have caught this before the user did: a design, a type, a lint, a test, in that order. A check that already exists and missed it has a hole. Fix the hole before you add a second check. The usual holes: the check keeps its own copy of a list the code already has, or it runs only at night.
3. **Look for siblings.** Search the code for the same mistake, and the ledger and git log for an earlier sighting.
4. **Choose:**
   - A second sighting is a **weed**. Treat a first one that lost data or crossed a permission the same way. Build the guard by steps 3 to 5 of the skill.
   - A first sighting with a cheap guard, such as turning on a rule the linter already has: build it.
   - Any other first sighting: fix it, and add it to "Seen once" in the ledger.
5. **Show it fails.** Take your fix out, watch the guard fail for that reason, and put the fix back. Then run the whole check, not only the case you fixed: one loud failure can hide a second.
6. **Land** by step 7 of the skill.

Fix the cause, even where that touches more code than a patch would. The next agent copies the nearest pattern, so a patch left in place spreads.
