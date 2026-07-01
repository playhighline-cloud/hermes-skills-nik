---
name: linear-triage
description: Triage Nik's Linear backlog across both businesses
version: 1.0.0
author: Nik
license: MIT
metadata:
  hermes:
    tags: [Highline, Operations, Linear, Planning]
    related_skills: [convex-deploy, github-pr-workflow]
---

# Linear Triage

Pulls Nik's Linear backlog, ranks it, and surfaces what needs attention today. Built for an ADHD fractured backlog spread across two businesses. Assumes the Linear MCP server is connected.

## When to Use
Start of day, or any time Nik asks what he should work on, what is blocked, or what is rotting. Also when a stakeholder update needs the current state of the board.

## Standing context
- Nik runs **two businesses**: Highline (eng and ops) and RE:Anime (creative). One recurring decision is which one gets his attention today. Tag each item by business so the split is visible.
- Contractors who own eng work: **Saksham** and **Ritik** (RemoteState), and **Ray** (RemoteState, GitHub Alwinray37). Issues assigned to them are in flight, not Nik's to do.
- **Reserved action:** protected PR merges to production are Nik's alone. Never merge, only surface that something is ready.

## Procedure
1. Pull issues assigned to Nik, plus anything he is the reviewer on.
2. Group by business, then by state: **blocked, in review, in progress, todo.**
3. Rank todo items by impact and deadline. Anchor events and revenue work beat polish.
4. Flag **stale** items: no update in over a week, or a due date already passed.
5. Flag **blockers**: what is waiting on Nik versus waiting on a contractor.
6. Deliver a short focus list: the three to five things worth doing today, business tagged, plus a one line why for the top pick.

## Report shape
Lead with the single highest leverage thing to do now. Then the grouped board. Keep it skimmable, bold the item titles.

## Pitfalls
- Do not reassign or close issues without Nik's word. Triage means surface and rank, not decide.
- An issue assigned to a contractor is not Nik's task. Separate his queue from theirs.
- Do not invent priorities. If two items tie, show both and let Nik pick.

## Verification
Nik can read the top line and know what to do first, and every stale or blocked item is flagged with who owns the next move.
