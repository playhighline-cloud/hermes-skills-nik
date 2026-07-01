---
name: kling-prompt
description: Structure Kling 3.0 video prompts for RE:Anime
version: 1.0.0
author: Nik
license: MIT
metadata:
  hermes:
    tags: [RE:Anime, Creative, Kling, Video, Prompt]
    related_skills: [higgsfield-lock, seedance-director]
---

# Kling Prompt

Structures prompts for Kling 3.0 in Nik's video pipeline. Kling is the motion and multi shot engine. Access is through the Higgsfield MCP. Character rules and credit preflight live in the higgsfield-lock skill, load it alongside this one.

## When to Use
Generating a Kling 3.0 shot, especially anything with strong camera movement, sustained motion, or a start frame to animate. For fast text to video, kling3_0_turbo. For a single start frame animated forward, standard kling3_0.

## The two hard rules
1. **Reference elements need a start_image.** Kling 3.0 only honors a locked character element when an explicit start_image is provided. An element placeholder alone will not trigger it. If Nik wants a locked character in a Kling shot, supply a start frame or pick a different model.
2. **Every locked character in frame carries its placeholder.** Never a second locked character by text alone. See higgsfield-lock.

## Prompt anatomy
Kling responds to specific, ordered, cinematic description. Build in this order.
1. **Subject.** Who or what, with the element placeholder if locked.
2. **Action.** The motion, beat by beat. Kling's strength is movement, so be concrete about what changes across the shot.
3. **Camera.** The move: push in, orbit, handheld follow, crane, static. Name the lens feel.
4. **Setting and light.** Location, time of day, light direction and quality.
5. **Style.** The look: anime, live action, film stock, grade. Keep it consistent with the project.

Write it as flowing cinematic description, not a keyword list. Nik's camera background is the bar. Treat every shot as a real setup.

## Procedure
1. Confirm the shot and whether a locked character is in it.
2. If a locked character is present, confirm the start_image is ready. No start frame means no reliable element.
3. Build the prompt with the anatomy above, placeholders tagged.
4. Run the generation preflight from higgsfield-lock: duration, resolution, aspect ratio, get_cost, balance, then the credits math.
5. Submit, report the job and credits used.

## Pitfalls
- Vague action wastes Kling's motion strength. Say what moves and how.
- Overloading one shot with three camera moves reads as chaos. One clear move per shot.
- Do not raise duration or resolution above what Nik set to chase quality. Cost scales with both.

## Verification
The motion matches the prompt, any locked character is on model with a start frame and placeholder, and credits matched the preflight estimate.
