# FarmCoop Claw Manager 🦞

An OpenClaw workspace that manages two real jobs for one owner in Nigeria:

1. **A bounty / hackathon pipeline** — every lead is screened against hard
   rules before any time is spent on it.
2. **A farm cooperative plan** — savings and input maths for poultry,
   fishing and crop, standing as equals.

By **Eze Godwin Chiedozie**. Built for the OpenClaw Challenge: Round 2
(Workshop Wonders track).

## The idea

An agent that only chats will guess numbers and forget rules. So this
workspace splits the work:

- **OpenClaw** holds the context: `workspace/AGENTS.md` (operating rules),
  `SOUL.md`, `USER.md`, `MEMORY.md`, `HEARTBEAT.md`, and two workspace
  skills, `bounty-triage` and `farmcoop-manager`.
- **A small Python tool layer** (`src/farmclaw.py`, no dependencies) does
  the deterministic work: lead scoring, cooperative maths, morning brief.
- **A state file** (`data/state.sample.json`) holds what is sent, what is
  moving, the leads, and the farm numbers. Chat is never the only record.
- **An approval gate** ends every flow. The agent prepares; the owner
  approves every submission, post and payment.

## Hard rules the triage enforces

- No deposit, fee, bond, paid credits, card or wallet funding.
- No token-only prizes. No voting or engagement-ranked winners.
- No minimum payout — small money counts.
- Weak leads are parked fast, with the reason written down.

## Run it

```bash
python3 src/farmclaw.py triage data/state.sample.json
python3 src/farmclaw.py farm   data/state.sample.json
python3 src/farmclaw.py brief  data/state.sample.json
python3 -m unittest discover -s tests -v   # 9 tests
```

## Use it with OpenClaw

Point an OpenClaw agent's workspace at `workspace/`, add your model
provider, and talk to it the way you already talk. The skills tell the
agent when to call the tool layer instead of guessing. The heartbeat
file tells it when a morning brief is worth sending — and when to stay
quiet.

## Honest scope

The tool layer is real and tested. The sample state uses sample numbers,
labelled as such. This entry does not claim live users, live income, or a
deployed farm. It is the manager workflow, working end to end on sample
data, ready for real state.
