---
name: davinci-resolve
description: Drive DaVinci Resolve edits via MCP
version: 1.0.0
author: Nik
license: MIT
platforms: [macos]
metadata:
  hermes:
    tags: [RE:Anime, Creative, DaVinci, Editing, Post]
---

# DaVinci Resolve

Drives Nik's DaVinci Resolve edit and finishing work through the davinci-resolve-mcp server. Assumes Resolve is open and the MCP is connected. Nik's cinematography background sets the quality bar for every cut and grade.

## When to Use
Assembling a timeline, syncing and organizing footage, cutting a sequence, placing markers, color work, or rendering a deliverable. Common on the fan film and pitch footage.

## Preconditions
- DaVinci Resolve is running with the target project open.
- The davinci-resolve-mcp server is connected.
- Confirm the current project and timeline before making changes so you edit the right one.

## Common operations
Map each request to the matching MCP action.
- **Media:** import clips into the media pool, create bins, organize by scene or shot.
- **Timeline:** create a timeline, append or insert clips, trim, reorder, split.
- **Markers:** drop markers for notes, beats, or VFX handoffs.
- **Color:** move to the color page, apply or copy a grade, balance shots in a scene.
- **Deliver:** set a render preset, add to the render queue, export.

## Procedure
1. Confirm the project and timeline you are operating on.
2. Make the requested change through the MCP, one clear step at a time.
3. For a destructive edit like a large reorder or a ripple delete, describe the change to Nik before committing.
4. For a render, confirm the preset, resolution, codec, and output path, then queue it.
5. Report what changed and where the output landed.

## Pitfalls
- Do not assume the active timeline is the right one. Verify first.
- A render can overwrite an existing file. Confirm the output path and name.
- Keep the grade consistent across a scene. Do not grade one shot in isolation and leave neighbors mismatched.

## Verification
The change lands on the correct timeline, the sequence plays as intended, and any render completes to the confirmed path with the right settings.
