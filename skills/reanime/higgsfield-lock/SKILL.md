---
name: higgsfield-lock
description: Lock and tag Higgsfield character elements
version: 1.0.0
author: Nik
license: MIT
metadata:
  hermes:
    tags: [RE:Anime, Creative, Higgsfield, Video, Image]
    related_skills: [seedance-director, kling-prompt]
---

# Higgsfield Lock

Governs how Nik's RE:Anime shots use locked Higgsfield character elements, and preflights every generation. Assumes the Higgsfield MCP server is connected.

## The tagging rule (never break)
Every locked character element that appears in a shot **must be tagged with its element placeholder** in the prompt. **Never represent a second locked character through text description alone.** If two locked characters share a frame, both carry their placeholders. A text only character silently drifts off model.

## Locked elements (Anima)
Current locked set. Confirm before use and extend as Nik locks more.
| Character | Element id |
| --- | --- |
| Nawa | 68cc0a9c-cf57-4928-b1b2-082a4afd7b27 |
| Zuma | 52ffc51c-f51a-4aa9-94f1-1653f7e87915 |
| art_woman | 4920a8e0-6c07-4cd8-9ea3-98bb310f7e5c |

## Generation preflight (every image or video)
Before submitting any generation:
1. If Nik has not specified **duration, resolution, and aspect ratio**, ask first. Never default to longer or higher than he said.
2. Run **get_cost** for the job.
3. Check his Higgsfield **balance**.
4. Tell him the **estimated credits** and **what he will have left** after.
5. Only then submit.

## When to Use
Building any RE:Anime or Anima shot in Higgsfield, or when a generated character looks off model and you need to check whether its element was tagged.

## Procedure
1. Identify every locked character in the shot.
2. Insert each character's placeholder in the prompt. Confirm none are described by text alone.
3. Set the shot direction: framing, motion, lens, lighting. Nik's cinematography background is the bar, so treat these as real camera choices.
4. Run the generation preflight above.
5. Submit, then report the job and the credits used.

## Pitfalls
- Two locked characters in frame with only one placeholder is the most common miss. The untagged one drifts. Always double check.
- Do not swap an element id from memory. Confirm against the locked set.
- Aspect ratio and duration change cost. Never quietly upgrade them.

## Verification
Every locked character in the output matches its reference, the prompt carried a placeholder for each, and the credit cost matched the preflight estimate.
