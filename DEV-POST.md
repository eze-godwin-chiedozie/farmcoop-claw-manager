---
title: "FarmCoop Claw Manager: my OpenClaw agent parks bad bounties and does the farm maths"
published: false
tags: devchallenge, openclawchallenge, ai, productivity
---

*This is a submission for the [OpenClaw Challenge: Round 2](https://dev.to/challenges/openclaw-2026-12-16).*

## What I built

I am building toward a farm business in Nigeria — poultry, fishing and
crop, growing together — and I fund that goal through bug bounties,
hackathons and creator contests. That means two piles of recurring work:
screening opportunities so I never waste days on a lane that wants a
deposit or pays in tokens, and keeping cooperative savings and input
costs straight.

FarmCoop Claw Manager is an OpenClaw workspace that manages both. I talk
to it like a manager, not a menu. It triages, decides, prepares the work,
and brings me proof. I make the final call on every submission, post and
payment.

**Track: Workshop Wonders** — automations and skills that change how the
work gets done.

## Demo

<!-- TODO before publishing: embed the demo video link here.
     Local file: demo/farmcoop-claw-manager-demo.mp4 -->

In the demo you will see the tool layer screen four leads (two run, two
parked with reasons), split a cooperative savings target equally across
poultry, fishing and crop, and print the morning brief.

## How it works

The lesson I kept learning: an agent that only chats will guess numbers
and forget rules. So I split the job into three parts.

**OpenClaw holds the context.** The workspace carries `AGENTS.md` with the
operating rules, `SOUL.md` for tone, `USER.md`, `MEMORY.md`, a
`HEARTBEAT.md` that says when a brief is worth sending and when to stay
quiet, and two workspace skills: `bounty-triage` and `farmcoop-manager`.

**A small Python tool does the deterministic work.** `farmclaw.py` has no
dependencies and three commands:

- `triage` screens a lead against hard rules — no deposit, fee, bond,
  paid credits, card or wallet funding; no token-only prizes; no voting
  lanes — then scores what survives on pay, deadline and speed. There is
  no minimum payout. Small money counts.
- `farm` does the cooperative maths: savings split equally across the
  three arms and across members, feed cost, fingerling cost, crop inputs.
- `brief` turns the state file into a short morning brief: what is sent
  and waiting, what is moving, which leads run and which are parked.

**A state file holds the truth.** What is sent, what is moving, the
leads and the farm numbers live in JSON, not only in chat history. The
agent reads it, the tool computes from it, and nothing important exists
only in a conversation.

Every flow ends at an approval gate. The agent prepares; I approve.
Nothing is submitted, posted or paid behind my back, and the agent never
holds a seed phrase or private key.

## What the output looks like

```text
RUN   Clean cash bounty  score=90
PARK  Deposit contest  score=0
      park: asks for a deposit, fee, bond or paid credits
PARK  Token-only drop  score=0
      park: prize is token only, no cash
RUN   Small fast task  score=75
```

That $10,000 deposit contest is exactly the kind of shiny trap this
exists to park in one second, with the reason written down.

## Setup

```bash
python3 src/farmclaw.py triage data/state.sample.json
python3 src/farmclaw.py farm   data/state.sample.json
python3 src/farmclaw.py brief  data/state.sample.json
python3 -m unittest discover -s tests -v
```

Point an OpenClaw agent's workspace at the `workspace/` folder, add your
model provider, and the skills tell the agent when to call the tool
instead of guessing.

Code: https://github.com/eze-godwin-chiedozie/farmcoop-claw-manager

## Honest notes

The tool layer is real and covered by 9 tests. The demo runs on sample
data, labelled as sample. I am not claiming live users or live income —
this is the manager workflow working end to end, ready for real state.
When it wins, the Requesty credits go straight into running the models
behind this manager.

— Eze Godwin Chiedozie
