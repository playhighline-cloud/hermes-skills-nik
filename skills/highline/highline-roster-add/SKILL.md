---
name: highline-roster-add
description: Add teams to a Highline tournament via browser
version: 1.0.0
author: Nik
license: MIT
metadata:
  hermes:
    tags: [Highline, Operations, Tournament, Browser]
    requires_toolsets: [browser]
    config:
      - key: highline.base_url
        description: Highline site base URL
        default: "https://www.playhighline.com"
        prompt: Highline site base URL
---

# Highline Roster Add

Adds teams and players to a Highline tournament division through the browser. This is a high frequency task Nik runs before events. Work autonomously and report the roster after.

## When to Use
Nik hands you a tournament URL and a list of teams or players to add to a division, often the Men's Open or a specific bracket.

## Procedure
1. Open the tournament page at the given URL.
2. Note any teams already added so you add only new ones beyond those.
3. For each player on a team:
   a. **Search for an existing profile first.**
   b. If no profile exists, use **Quick Add** and add them manually to the team.
   c. If several profiles match the name, pick the most likely one. **Default to whoever lives closest to Los Angeles.**
   d. If you still cannot tell which profile is right, use **Manual Add** and leave it for Nik to attach the correct profile later.
4. Repeat until every team is added to the correct division.

## Report Back
List every team and player you added. **Flag each one you used Manual Add for** so Nik knows exactly which to review and fix.

## Pitfalls
- Do not create duplicate profiles. Search before adding every time.
- Confirm the division is correct before saving. A team in the wrong bracket is worse than a missing team.
- Do not guess a payment or waiver status. Only touch roster placement.

## Verification
The division shows the expected team count, each new team has its full roster, and your report lists any Manual Add entries.
