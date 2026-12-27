# Adopting gardening in another project

For the first run in a repo, when it has no ledger. The aim is one guard the team trusts, not a clean sweep.

## Is it worth it here?

Judge by the number of fixes, not by age: agents can fill two weeks with more repeats than a small team makes in a year. Count the fix commits and closed bugs, and read any lessons or post-mortems the repo keeps. Those are the richest evidence there is.

| The project | Do |
| --- | --- |
| Dozens of fixes, some of them repeats, with tests and CI | The full skill |
| The same, but weak tests or no CI | Get the existing checks running in CI first. That is the first pull request |
| Few fixes so far, whatever its age | Skip it. Take the few starter-pack guards that fit the stack, and start the ledger with "seen once" |
| A prototype that will be thrown away | Do nothing |
| Several projects in one repository | One project at a time, each with its own ledger |
| Someone else's or a shared repo | Ask its owner first. Send the list of weeds before any code |

## Agree with the user first

Ask in one go, and suggest an answer for each:

1. **Merging**: you open pull requests and a person merges (suggested to start), or you merge when checks are green.
2. **Limits**: how many pull requests in the first run (suggested: three), how many open at once, and how much added CI time is acceptable.
3. **Off limits**: folders, generated or vendored code, public interfaces, and anything another person is working on now.
4. **Tests that must stay**: which guard security, privacy, money or legal duties here.
5. **Where the ledger lives.**

Write the answers at the top of the ledger, so no later run asks again.

## Fit it to the stack

Keep the order (design, type, lint, test) and use the tools the project already has. Add a tool only when none of them can hold the guard, and say so in the pull request.

| | Types | Lint with your own rule | Rows, races, state |
| --- | --- | --- | --- |
| TypeScript | Strict mode, unions, branded values | ESLint rule | Real database test, TLA+ |
| Python | mypy or pyright, enums, dataclasses | Ruff for known rules, a flake8 plugin or `ast` script for your own | Hypothesis, real database test |
| Go | Small types, unexported fields | `go/analysis` analyzer | `-race`, fuzzing |
| Rust | Newtypes, enums, private constructors | Clippy settings, `dylint` | `loom`, `proptest` |
| Java, Kotlin | Sealed types, records | Error Prone, ArchUnit, detekt | jqwik, Testcontainers |
| Ruby, PHP | Sorbet; PHPStan or Psalm | RuboCop cop; PHPStan rule | Real database test |

In a language without static types, more weight falls on design and tests. Where writing a lint rule is hard, a short script that fails CI and names the fix does the same job.

A starter-pack row is an idea, not code to copy. Carry over the weed and the principle, then write the guard in this project's own terms.

## The first run

1. **Look only.** Steps 1 and 2 of the skill. Show the top five and change nothing.
2. **One guard, end to end.** Take the weed with clear evidence and the easiest proof, not the worst one. This tests the project's checks, review and merging as much as the guard.
3. **Ask the user** whether the pull request was clear, the right size and worth it. Put what they say in the ledger.
4. **Then the rest**, worst first, up to the limit.

Leave formal models, the text trial, the score and the weekly pass until a first guard has landed.

With many live cases, use a baseline that can only shrink, so nobody else's work is blocked on the day the guard arrives. Tell the team in the pull request what will now fail and how to fix it.

## Has it taken?

Look again after about a month:

- **Yes**: weeds have not come back, nobody is suppressing the guards, and the team adds a guard without being asked. Offer the weekly pass.
- **Noisy**: suppressions are growing. Remove the worst guard before adding another.
- **Ignored**: pull requests sit unmerged. Stop opening them and ask why.
