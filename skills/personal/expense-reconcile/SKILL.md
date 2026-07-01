---
name: expense-reconcile
description: Categorize and split Nik's commingled expenses
version: 1.0.0
author: Nik
license: MIT
metadata:
  hermes:
    tags: [Finance, Admin, Bookkeeping, Highline, RE:Anime]
    config:
      - key: ledger.repo_path
        description: Local path to the private ledger finance repo
        default: "~/code/ledger"
        prompt: Path to the ledger finance tracker repo
---

# Expense Reconcile

Categorizes bank and card statements and splits commingled spend across Highline and RE:Anime. This is bookkeeping and categorization, not tax or accounting advice. Flag anything that needs a CPA.

## Standing rules
- **UberEats and DoorDash on Highline cards are business expenses.** They are crew meals delivered to tournaments, not personal spending. Never file them as personal.
- Spend is **commingled** across two businesses and personal. Every line gets tagged: Highline, RE:Anime, or personal.
- Watch for **fragmented installment debt** and **overlapping subscriptions**. Surface duplicates and split payment plans, do not just categorize and move on.

## Procedure
1. Read the statement.
2. Tag each line: **Highline, RE:Anime, or personal**, plus a category (software, travel, crew meals, equipment, fees, and so on).
3. Apply the crew meals rule for UberEats and DoorDash on Highline cards.
4. Flag the ambiguous lines in a separate list for Nik to confirm rather than guessing the business.
5. Surface **subscription overlap** (two tools doing the same job) and **installment plans** so Nik can see recurring drain at a glance.
6. Output a clean split: totals per business, per category, and the flagged list.

## Pitfalls
- Do not guess which business an ambiguous charge belongs to. Ambiguous goes on the flag list.
- Do not offer tax positions or deductions. Categorize and hand judgment calls to a CPA.
- The ledger repo is private, password gated, and not wired to the Highline deploy. Keep it separate.

## Verification
Every line is tagged to a business and category, crew meal deliveries are business not personal, ambiguous charges are flagged not guessed, and overlaps and installment debt are surfaced.
