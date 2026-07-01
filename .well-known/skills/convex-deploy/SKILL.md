---
name: convex-deploy
description: Safe Convex deploy with prod guardrails
version: 1.0.0
author: Nik
license: MIT
metadata:
  hermes:
    tags: [DevOps, Convex, Deploy, Highline]
    related_skills: [github-pr-workflow, klaviyo-convex-sync]
    config:
      - key: highline.repo_path
        description: Local path to the highline-web-app repo
        default: "~/code/highline-web-app"
        prompt: Path to the Highline web app repo
      - key: highline.convex_prod_name
        description: Convex production deployment name for Highline
        default: ""
        prompt: Convex prod deployment name (from npx convex dashboard)
required_environment_variables:
  - name: CONVEX_DEPLOY_KEY
    prompt: Convex deploy key
    help: Generate in the Convex dashboard under Settings, Deploy Keys
    required_for: non-interactive production deploys
---

# Convex Deploy

Runs Convex deploys for Nik's Next plus Convex apps. The whole point of this skill is the guardrail: **never push to production without Nik.** Dev deploys and previews run freely.

## Reserved actions (hard stop)
Nik reserves three actions for himself. If a task would trigger any of them, stop, report exactly what you were about to run, and wait for his explicit go.
1. **Prod Convex deploy** (`npx convex deploy` against the production deployment)
2. **Protected PR merge to production**
3. **Any command containing `--prod`**

You may prepare, diff, and stage everything up to that line. You do not cross it.

## When to Use
Loading a schema change, a new Convex function, or a mutation and needing it live. Also when verifying a dev deployment before Nik ships to prod himself.

## Quick Reference
| Goal | Command | Guarded |
| --- | --- | --- |
| Start dev sync | `npx convex dev` | No |
| One shot dev push | `npx convex dev --once` | No |
| Open dashboard | `npx convex dashboard` | No |
| Show deploy diff | `npx convex deploy --dry-run` | No |
| Prod deploy | `npx convex deploy` | Yes, Nik only |

## Procedure
1. `cd` to the repo at the configured `highline.repo_path`.
2. Confirm the branch and that the working tree is clean with `git status`.
3. Push to the **dev** deployment first with `npx convex dev --once`. Watch for schema or type errors and fix them.
4. Run `npx convex deploy --dry-run` and read the diff to Nik. Summarize what changes: functions added or changed, schema migrations, index changes.
5. **Stop.** Present the diff and say the prod deploy is ready for him to run. Do not run `npx convex deploy` yourself.
6. After Nik deploys, verify with `npx convex dashboard` or a smoke query that the new functions resolve.

## Pitfalls
- A schema change that drops or renames a field can break live reads. Flag any field removal loudly in the dry run summary.
- Environment variables live in the Convex deployment, not the repo. If a new function reads an env var, remind Nik to set it in the prod deployment before he deploys, or it fails at runtime.
- Never write consent or subscription fields from a deploy. Those are owned by the Klaviyo sync boundary.

## Verification
Prod is healthy when the dashboard shows the new function list, a smoke query returns, and Vercel has not logged a runtime error against the changed endpoints.
