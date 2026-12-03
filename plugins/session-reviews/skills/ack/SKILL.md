---
name: ack
description: Acknowledge and clear Claude Code inbox items by id, session_id, or all.
disable-model-invocation: true
argument-hint: "[id|session_id|all]"
arguments: [target]
allowed-tools: Bash(python3 "${CLAUDE_PLUGIN_ROOT}/scripts/inbox.py" *)
---

Acknowledge inbox item(s) `$target` (required: an item id, a session_id, or `all`). Then show the remaining open items as-is. Do not invent items.

!`python3 "${CLAUDE_PLUGIN_ROOT}/scripts/inbox.py" ack "$target" && python3 "${CLAUDE_PLUGIN_ROOT}/scripts/inbox.py" list`
