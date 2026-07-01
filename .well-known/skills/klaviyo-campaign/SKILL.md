---
name: klaviyo-campaign
description: Draft Highline Klaviyo campaigns and guard consent
version: 1.0.0
author: Nik
license: MIT
metadata:
  hermes:
    tags: [Highline, Marketing, Klaviyo, Email, SMS]
    related_skills: [nik-voice, klaviyo-convex-sync]
    config:
      - key: klaviyo.revision
        description: Klaviyo API revision to pin
        default: ""
        prompt: Klaviyo API revision (stable value)
required_environment_variables:
  - name: KLAVIYO_PRIVATE_API_KEY
    prompt: Klaviyo private API key
    help: Klaviyo account Settings, API Keys, private key
    required_for: reading segments and creating campaigns
---

# Klaviyo Campaign

Drafts Highline email and SMS campaigns and, above all, protects the consent boundary. Copy is in Nik's voice, so load the nik-voice skill alongside this one.

## The consent boundary (never violate)
Highline tracks two different things. Do not conflate them.
- **smsOptOut** is transactional opt out. It is not marketing consent.
- **smsConsent** plus **smsConsentTimestamp** are the TCPA marketing consent record.

Rules:
1. Never treat someone with smsConsent false as reachable by marketing SMS, even if smsOptOut is false.
2. Never write, infer, or backfill smsConsent or smsConsentTimestamp from a campaign task. Consent is captured at the source, never by you.
3. When building an SMS audience, filter on smsConsent true. Email audiences filter on email consent, not SMS fields.

## Segmentation context
Player fields sync from Convex to Klaviyo keyed on the Convex player id as external_id: **firstName, lastName, phone, rating, gender.** Use these for segmentation. If a segment is defaulting to the master list, the sync is likely missing fields. Hand that to the klaviyo-convex-sync skill rather than papering over it in the campaign.

## Procedure
1. Confirm the goal, the audience, and the channel with Nik if not obvious.
2. Build or select the segment using synced fields. For SMS, gate on smsConsent true.
3. Draft the copy in Nik's voice. Lead with the hook. No dashes.
4. Present the draft, the audience definition, and the estimated recipient count.
5. **Do not send or publish without Nik's approval.** Sending is his call.

## Pitfalls
- A missing rating or gender field means the segment silently shrinks. Check field coverage before trusting a count.
- SMS copy has tight character limits and compliance footer rules. Keep it short and include the required opt out language.

## Verification
The audience filters are correct, SMS audiences are consent gated, the copy reads like Nik, and nothing sent without his go.
