---
name: bounty-triage
description: Screen bounty, hackathon and contest leads against hard no-deposit, no-token, no-voting rules and score the clean ones.
---

# Bounty Triage

## When to use
The owner sends a link or a lead, or a scheduled scan finds new lanes.

## Steps
1. Verify the official rules first: pay, currency, deadline, deposit, token,
   voting, identity gate. A social post is a lead, never proof.
2. Write the lead into the state file with honest flags.
3. Run `python3 src/farmclaw.py triage data/state.json`.
4. Report in one short message: RUN, WATCH or PARK, with the reason.
5. Prepare the work. Stop at the approval gate before any submission.
