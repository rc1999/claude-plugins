# The weekly pass

A small run that catches new weeds while they are young.

1. Read the ledger ([format](ledger.md)). Take only what is newer than its "read up to" commit: merged fixes, reverts, review comments, failed CI runs.
2. Match each mistake against "Seen once". A second sighting is a weed. Add the rest to that list.
3. Check the guards, as the ledger page says.
4. Fix the one or two worst weeds by steps 3 to 7 of the skill. Open the pull requests and leave them for the user to merge, unless the user has allowed merging for this task.
5. Read the last scheduled CI run, which nobody waits for. A job that failed there is this week's chore: run it as [one mistake](one-mistake.md), and ask why no pull request caught it.
6. Otherwise do one chore where there is something to do: remove code nothing uses, or fix the cause of the test that failed most often without a code change. Its own pull request, with proof: the search that shows no caller, or the failure repeated and then gone.
7. Move "read up to" forward, in one of the weeds' pull requests. With no weed, the ledger does not move: put anything seen once in the report, so the next pass reads that range again.

Report in five lines or fewer. When there is nothing, say so in one line.

## Scheduling it

A scheduled run starts from nothing, often on a machine without this plugin. Its prompt therefore names the repo, says to read this skill from where it is installed or from its public source, says "weekly", and says what the run may do alone: open pull requests, or merge them too. Show the user that prompt, the day and the time before you create the task.
