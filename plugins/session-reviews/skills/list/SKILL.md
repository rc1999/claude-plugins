---
name: list
description: List open Claude Code inbox items that need a response, ack, or awareness. Use when asked to show the inbox.
disable-model-invocation: true
allowed-tools: Bash(python3 "${CLAUDE_PLUGIN_ROOT}/scripts/inbox.py" *)
---

Show the user this inbox listing as-is. If it says "Inbox empty.", say so briefly. Do not invent items.

## Open items

!`python3 "${CLAUDE_PLUGIN_ROOT}/scripts/inbox.py" list`
