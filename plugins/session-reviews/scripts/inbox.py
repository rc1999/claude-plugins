#!/usr/bin/env python3
"""Claude Code hook inbox. Hook commands must print nothing on stdout."""
from __future__ import annotations

import fcntl
import json
import os
import subprocess
import sys
import tempfile
import uuid
from datetime import datetime, timezone
from pathlib import Path

INBOX = Path.home() / ".claude" / "inbox.json"
NOTIFY_TYPES_ADD = {
    "permission_prompt",
    "idle_prompt",
    "elicitation_dialog",
    "elicitation_url_dialog",
    "agent_needs_input",
    "quota_auto_resume_stale",
}
NOTIFY_TYPES_CLEAR = {
    "elicitation_response": ("elicitation",),
    "elicitation_complete": ("elicitation",),
    "agent_completed": ("agent_input",),
    "quota_auto_resume_fired": ("quota_stale",),
    "quota_auto_resume_disabled": ("quota_stale",),
}
KIND_FROM_NOTIFY = {
    "permission_prompt": "permission",
    "idle_prompt": "idle",
    "elicitation_dialog": "elicitation",
    "elicitation_url_dialog": "elicitation",
    "agent_needs_input": "agent_input",
    "quota_auto_resume_stale": "quota_stale",
}
# Cleared when the session moves on (next tool, or the same tool just ran).
ACTIVE_KINDS = ("permission", "question", "elicitation", "agent_input")
# Cleared when he types again, or the session ends.
IDLE_KINDS = ("idle", "quota_stale")


def _now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def _read_payload() -> dict:
    raw = sys.stdin.read()
    if not raw.strip():
        return {}
    return json.loads(raw)


def _lock_and_load(fh):
    fcntl.flock(fh.fileno(), fcntl.LOCK_EX)
    try:
        fh.seek(0)
        text = fh.read()
        items = json.loads(text) if text.strip() else []
    except json.JSONDecodeError:
        items = []
    if not isinstance(items, list):
        items = []
    return items


def _save(fh, items: list) -> None:
    tmp = Path(tempfile.mkstemp(prefix="inbox.", suffix=".json", dir=str(INBOX.parent))[1])
    tmp.write_text(json.dumps(items, indent=2) + "\n")
    os.replace(tmp, INBOX)
    fh.seek(0)
    fh.truncate()
    # Keep the locked fd in sync so a later load in this process is consistent.
    fh.write(json.dumps(items, indent=2) + "\n")
    fh.flush()


def _open_db():
    INBOX.parent.mkdir(parents=True, exist_ok=True)
    INBOX.touch(exist_ok=True)
    return open(INBOX, "r+", encoding="utf-8")


def _summarize(payload: dict, kind: str) -> str:
    if kind == "permission":
        tool = payload.get("tool_name") or "tool"
        inp = payload.get("tool_input") or {}
        detail = inp.get("command") or inp.get("description") or inp.get("file_path") or ""
        return f"Permission: {tool}" + (f" — {detail}" if detail else "")
    if kind == "question":
        inp = payload.get("tool_input") or {}
        questions = inp.get("questions") or inp.get("question") or inp
        return f"Question: {questions}"[:400]
    msg = payload.get("message") or payload.get("notification_type") or kind
    title = payload.get("title")
    return f"{title}: {msg}" if title else str(msg)


def _notify_macos(text: str) -> None:
    if os.environ.get("CLAUDE_INBOX_NOTIFY", "1") == "0":
        return
    if sys.platform != "darwin":
        return
    text = " ".join(text.split())[:200] or "Claude Code needs you"
    # Official hook guide uses osascript; Script Editor must be allowed in
    # System Settings > Notifications. See hooks-guide "If no notification appears".
    script = f'display notification {json.dumps(text)} with title "Claude Code"'
    subprocess.run(["osascript", "-e", script], check=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def _upsert(items: list, payload: dict, kind: str) -> list:
    session_id = payload.get("session_id") or ""
    now = _now()
    for item in items:
        if item.get("status") == "open" and item.get("session_id") == session_id and item.get("kind") == kind:
            item["ts"] = now
            # A later permission_prompt Notification has no tool_input; keep the richer PermissionRequest text.
            new_msg = _summarize(payload, kind)
            if not item.get("message") or payload.get("tool_input") or (
                payload.get("hook_event_name") != "Notification"
                and len(new_msg) >= len(item.get("message") or "")
            ):
                item["message"] = new_msg
            item["cwd"] = payload.get("cwd") or item.get("cwd")
            item["transcript_path"] = payload.get("transcript_path") or item.get("transcript_path")
            item["tool_name"] = payload.get("tool_name") or item.get("tool_name")
            item["notification_type"] = payload.get("notification_type") or item.get("notification_type")
            if payload.get("hook_event_name") and payload.get("hook_event_name") != "Notification":
                item["hook_event_name"] = payload.get("hook_event_name")
            return items
    items.append(
        {
            "id": str(uuid.uuid4())[:8],
            "ts": now,
            "status": "open",
            "kind": kind,
            "session_id": session_id,
            "cwd": payload.get("cwd") or "",
            "transcript_path": payload.get("transcript_path") or "",
            "tool_name": payload.get("tool_name") or "",
            "notification_type": payload.get("notification_type") or "",
            "hook_event_name": payload.get("hook_event_name") or "",
            "message": _summarize(payload, kind),
        }
    )
    return items


def _ack_kinds(items: list, session_id: str, kinds: tuple[str, ...]) -> list:
    now = _now()
    for item in items:
        if (
            item.get("status") == "open"
            and item.get("session_id") == session_id
            and item.get("kind") in kinds
        ):
            item["status"] = "acked"
            item["acked_at"] = now
    return items


def cmd_add(payload: dict) -> None:
    event = payload.get("hook_event_name") or ""
    ntype = payload.get("notification_type") or ""
    kind = None
    clear_kinds = None

    if event == "Notification" and ntype in NOTIFY_TYPES_CLEAR:
        clear_kinds = NOTIFY_TYPES_CLEAR[ntype]
    elif event == "Notification" and ntype in NOTIFY_TYPES_ADD:
        kind = KIND_FROM_NOTIFY[ntype]
    elif event == "PermissionRequest":
        kind = "permission"
    elif event == "Elicitation":
        kind = "elicitation"
    elif event == "PreToolUse" and payload.get("tool_name") == "AskUserQuestion":
        kind = "question"
    else:
        return

    with _open_db() as fh:
        items = _lock_and_load(fh)
        if clear_kinds:
            items = _ack_kinds(items, payload.get("session_id") or "", clear_kinds)
        if kind:
            items = _upsert(items, payload, kind)
        _save(fh, items)
    if kind:
        _notify_macos(_summarize(payload, kind))


def cmd_on_pretool(payload: dict) -> None:
    """Clear stale waits when the session advances, then record AskUserQuestion."""
    session_id = payload.get("session_id") or ""
    tool = payload.get("tool_name") or ""
    with _open_db() as fh:
        items = _lock_and_load(fh)
        # Next tool means the previous permission/question/elicitation was
        # answered, denied, or skipped — except AskUserQuestion, which is
        # itself a new wait (and would otherwise be cleared before it is added).
        if tool == "AskUserQuestion":
            items = _ack_kinds(items, session_id, ("permission", "elicitation", "agent_input"))
            items = _upsert(items, payload, "question")
            added = True
        else:
            items = _ack_kinds(items, session_id, ACTIVE_KINDS)
            added = False
        _save(fh, items)
    if added:
        _notify_macos(_summarize(payload, "question"))


def cmd_on_prompt(payload: dict) -> None:
    """UserPromptSubmit: he typed (or the session took a new turn). Clear idle/know items."""
    with _open_db() as fh:
        items = _lock_and_load(fh)
        items = _ack_kinds(items, payload.get("session_id") or "", IDLE_KINDS)
        _save(fh, items)


def cmd_on_session_end(payload: dict) -> None:
    with _open_db() as fh:
        items = _lock_and_load(fh)
        items = _ack_kinds(items, payload.get("session_id") or "", ACTIVE_KINDS + IDLE_KINDS)
        _save(fh, items)


def cmd_list() -> None:
    if not INBOX.exists():
        print("Inbox empty.")
        return
    items = json.loads(INBOX.read_text() or "[]")
    open_items = [i for i in items if i.get("status") == "open"]
    if not open_items:
        print("Inbox empty.")
        return
    for i in open_items:
        cwd = i.get("cwd") or ""
        print(f"{i.get('id')}\t{i.get('ts')}\t{i.get('kind')}\t{i.get('session_id')}\t{cwd}\t{i.get('message')}")


def cmd_ack(target: str) -> None:
    now = _now()
    with _open_db() as fh:
        items = _lock_and_load(fh)
        for item in items:
            if item.get("status") != "open":
                continue
            if target == "all" or item.get("id") == target or item.get("session_id") == target:
                item["status"] = "acked"
                item["acked_at"] = now
        _save(fh, items)


def main() -> int:
    if len(sys.argv) < 2 or sys.argv[1] in {"-h", "--help", "help"}:
        # Print help only when invoked by hand, not as a hook.
        sys.stderr.write(
            "Usage: inbox.py add|on-pretool|on-prompt|on-session-end  # stdin: hook JSON\n"
            "       inbox.py list\n"
            "       inbox.py ack <id|session_id|all>\n"
        )
        return 1
    cmd = sys.argv[1]
    try:
        if cmd == "list":
            cmd_list()
            return 0
        if cmd == "ack":
            if len(sys.argv) < 3:
                sys.stderr.write("ack requires an id, session_id, or 'all'\n")
                return 1
            cmd_ack(sys.argv[2])
            return 0
        payload = _read_payload()
        if cmd == "add":
            cmd_add(payload)
        elif cmd == "on-pretool":
            cmd_on_pretool(payload)
        elif cmd == "on-prompt":
            cmd_on_prompt(payload)
        elif cmd == "on-session-end":
            cmd_on_session_end(payload)
        else:
            sys.stderr.write(f"unknown command: {cmd}\n")
            return 1
    except Exception as exc:  # noqa: BLE001 — hooks must not crash the session
        sys.stderr.write(f"inbox.py: {exc}\n")
        return 0
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
