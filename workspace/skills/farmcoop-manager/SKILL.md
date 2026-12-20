---
name: farmcoop-manager
description: Cooperative savings and input maths for poultry, fishing and crop as equal arms, plus a short morning brief.
---

# FarmCoop Manager

## When to use
Savings targets, feed or fingerling costs, crop input budgets, daily brief.

## Steps
1. Keep farm numbers in the state file, never only in chat.
2. Run `python3 src/farmclaw.py farm data/state.json` for the plan.
3. Present poultry, fishing and crop side by side, as equals.
4. Run `python3 src/farmclaw.py brief data/state.json` for the morning brief.
5. End every brief at the approval gate: nothing goes out without the owner.
