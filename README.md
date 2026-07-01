# Hermes Skills, Nik

Custom Nous Hermes Agent skills for Nik's operation. Highline Volleyball (eng and ops), RE:Anime Films and REFORGE (creative), plus personal workflow.

13 skills across 3 categories.

## Install as a tap (recommended)
On any machine with Hermes, once this repo is on GitHub:

    hermes skills tap add <owner>/<repo>
    hermes skills browse            # these skills show up, labeled by the tap
    hermes skills install <name>    # install any one

## Install by copy (no GitHub)
    cp -R highline reanime personal ~/.hermes/skills/

## Push this repo to GitHub
This download is already a git repo with one commit on main. Add your remote and push:

    git remote add origin git@github.com:<owner>/<repo>.git
    git push -u origin main

## Structure
    highline/   Highline eng and ops
    reanime/    RE:Anime and REFORGE creative
    personal/   Cross cutting personal workflow

## Skills
highline
  convex-deploy         Safe Convex deploys, hard stop before prod
  highline-roster-add   Add teams to a tournament via the browser
  klaviyo-campaign      Draft campaigns, guard the SMS consent boundary
  klaviyo-convex-sync   Maintain the Convex to Klaviyo sync, guard the write boundary
  linear-triage         Rank the backlog across both businesses, flag rot
  sponsor-outreach      Source leads on profile, draft outreach, name the tier
  sm-permits            Santa Monica permitting, three tracks, real contacts

reanime
  higgsfield-lock       Tag locked character elements, preflight credits
  pitch-deck            Deck anatomy, phased distribution, Gamma output
  kling-prompt          Kling 3.0 prompt anatomy and the start_image rule
  davinci-resolve       Drive Resolve edits and renders via MCP

personal
  nik-voice             Write emails and texts in Nik's voice
  expense-reconcile     Split commingled spend, crew meals rule, flag ambiguous

## Config after install
    hermes config set skills.config.highline.repo_path <path>
    hermes config set skills.config.ledger.repo_path <path>

## Versioning
Bump the version in a skill's frontmatter when you change it, commit, and push. Re-pull on other machines through your tap.
