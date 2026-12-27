# The ledger

One file per repo that lets the next run start where the last one stopped. Keep it beside the repo's other agent docs, `docs/gardening.md` where there is no such place, and reach it from one line in the root instructions only if the repo's rules allow that.

It holds what the code cannot show: the evidence, the rejections, and whether a guard is earning its place. How a guard works belongs in the guard.

```markdown
# Gardening ledger

Read up to: <commit>, <date>
Agreed: <who merges; pull requests per run; CI time; off limits; tests that stay>

## Score
| Date, commit | Stopped | Own test only | Missed | Could not be put back |
| --- | --- | --- | --- | --- |

## Guards
| Weed | Seen in | Guard | Added | CI time | False alarms | Came back |
| --- | --- | --- | --- | --- | --- | --- |
| <mistake, in a few words> | <commits, or "session" and a date> | <kind and name> | <date, PR> | <seconds> | <count> | <no, or the commit> |

## Rejected
| Idea | Why | Date |
| --- | --- | --- |

## Seen once
| Mistake | Where | Date |
| --- | --- | --- |
```

A mistake seen once waits here. Its second sighting makes it a weed.

## Check the guards

On every weekly pass, and at the start of a full run:

- **It came back**: the guard has a hole. Move up the order in step 3 of the skill, from test to lint, lint to type, type to design.
- **People switch it off** with suppressions or exceptions: it is wrong or its message is. Fix it or remove it.
- **It is slow and has caught nothing**: propose removing it to the user. A guard over security, privacy or lost data stays however quiet it is.
