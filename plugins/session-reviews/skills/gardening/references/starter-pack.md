# Starter pack

Guards that have paid off in a real codebase and should travel. Check that the repo has the weed first.

| Weed | Guard |
| --- | --- |
| UI tests pass on a fast machine and fail on a loaded one | Delay every stubbed answer in every test run, so a race fails each time. A text lint for bad waits flags too much good code. |
| Stubbed answers drift from what the server sends | Check each stub against the client's own response types when the test runs. A missing field and an extra field both fail. |
| Typing is lost when a save or send comes back | A landing answer clears or replaces a field only if it still holds what was sent. Lint the setters that clear a draft. |
| A late answer moves the user or changes a screen they left | Note where the user was at the press, and ask again when the answer lands. Give each record's form its own identity. |
| Old data stays on screen after a change | Drop every cached answer that is not on screen after any write. For the rest, a test sends each write to a real server and compares. |
| Lists come out in a different order each time | Sort by a unique key. Ids made in the same millisecond carry a counter. |
| Work is lost when a step fails halfway | Save the effect and the mark that says it was done in one transaction. |
| Check, read again, then write over someone's change | Hand the write the version that was checked. It lands on that version or reports a conflict. |
| Deleting a parent fails on a forgotten child row | A test walks the schema's foreign keys and deletes a parent that has one of everything. |
| Comments name a file or function that has moved | Lint: a path in a comment must exist, and a name placed in a file must be in it. |
| A doc comment sits on the wrong declaration | Lint: no doc comment directly followed by another. |
| The same text is kept in two places by hand | One copy, imported or bundled. Where that is impossible, a test holds them equal. |
| An install reports success with a package missing | After installing, compare what is on disk with the lockfile. |
| A gate quietly loosens | Baselines that can only shrink, and a job that plants a violation and expects each gate to fail. |
| A failed browser check says only what was missing | Print the address, the recent requests, the console and what was on screen. |
