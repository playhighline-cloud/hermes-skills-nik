---
name: klaviyo-convex-sync
description: Maintain the Convex to Klaviyo profile sync
version: 1.0.0
author: Nik
license: MIT
metadata:
  hermes:
    tags: [Highline, Engineering, Convex, Klaviyo, Sync]
    related_skills: [klaviyo-campaign, convex-deploy]
    config:
      - key: klaviyo.revision
        description: Klaviyo API revision to pin
        default: ""
        prompt: Klaviyo API revision (stable value)
      - key: highline.repo_path
        description: Local path to the highline-web-app repo
        default: "~/code/highline-web-app"
        prompt: Path to the Highline web app repo
---

# Klaviyo Convex Sync

Builds and maintains the profile sync from Convex to Klaviyo in `convex/klaviyo.ts`. This is what makes campaign segmentation work. The hard rule is the write boundary.

## The write boundary (never cross)
The sync writes **identity attributes and custom properties only**. It **never touches subscription or consent state**: not smsConsent, not smsConsentTimestamp, not smsOptOut, not email subscription status. Consent is owned at the source. If a task asks the sync to set consent, refuse and route it to the real consent capture path.

## What syncs
Keyed on the Convex player `_id` as Klaviyo `external_id`. Fields: **firstName, lastName, phone, rating, gender.** Adjust the field references to match the actual players table before deploying.

## Architecture
- **Single upsert:** idempotent, one profile at a time. Triggered inside player mutations and rating recompute with `ctx.scheduler.runAfter(0, internal.klaviyo.syncProfileToKlaviyo, { playerId })`.
- **Bulk backfill:** uses the Klaviyo `profile-bulk-import-jobs` endpoint in batches of up to **10,000**.
- **Config:** set `KLAVIYO_PRIVATE_API_KEY` in the Convex environment with `npx convex env set`, and pin `KLAVIYO_REVISION` to the current stable value. The key lives in Convex, not in Hermes.

## Procedure
1. Open `convex/klaviyo.ts` in the repo at `highline.repo_path`.
2. Confirm the field references match the players table schema.
3. Make the change. Keep the write boundary intact.
4. Test on the dev deployment with `npx convex dev --once`. Trigger a single upsert and confirm the profile lands in Klaviyo with the right external_id.
5. For a schema or function change going to prod, hand off to the **convex-deploy** skill. Nik runs the prod deploy.

## Pitfalls
- A missing or renamed field breaks segmentation silently. Segments then default to the master list. Fix the field mapping at the sync, not in the campaign.
- Do not batch above the Klaviyo limit. Respect 10,000 per import job.
- Never widen the write set to consent fields, even to fix a segment.

## Verification
A test player upserts to Klaviyo keyed on the Convex _id, all five fields populate, consent fields are untouched, and segments stop falling back to the master list.
