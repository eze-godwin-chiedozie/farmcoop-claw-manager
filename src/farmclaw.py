#!/usr/bin/env python3
"""FarmCoop Claw Manager — the deterministic tool layer for an OpenClaw workspace.

OpenClaw does the talking, memory and scheduling. This tool does the maths
and the rules, so the agent never has to guess a number or a filter.

Three jobs:
  1. triage   — screen a bounty / hackathon / contest lead against hard rules
  2. farm     — cooperative maths for poultry, fishing and crop, as equals
  3. brief    — turn the workspace state file into a short morning brief

Nothing here submits, posts, pays or signs up for anything. Every output
ends at a draft that a human approves first.
"""
import argparse
import json
import sys
from pathlib import Path

# ---------------------------------------------------------------- triage

HARD_REJECTS = {
    "deposit": "asks for a deposit, fee, bond or paid credits",
    "token_only": "prize is token only, no cash",
    "voting": "winner is decided by votes or engagement",
    "card": "needs a card before entry",
    "wallet_funding": "needs wallet funding before entry",
}


def triage(lead: dict) -> dict:
    """Screen one lead. Returns verdict, score and plain reasons."""
    reasons = []
    for flag, why in HARD_REJECTS.items():
        if lead.get(flag):
            reasons.append(f"park: {why}")
    if reasons:
        return {"name": lead.get("name", "unnamed"), "verdict": "PARK",
                "score": 0, "reasons": reasons}

    score = 0
    pay = float(lead.get("pay_usd", 0) or 0)
    if pay >= 1000:
        score += 40
    elif pay >= 250:
        score += 30
    elif pay > 0:
        score += 15  # no minimum: small money still counts
    else:
        reasons.append("pay not stated yet, confirm before building")

    days = lead.get("days_to_deadline")
    if days is not None:
        if days < 0:
            return {"name": lead.get("name", "unnamed"), "verdict": "PARK",
                    "score": 0, "reasons": ["park: deadline already passed"]}
        if 2 <= days <= 21:
            score += 25
            reasons.append(f"{days} days left, enough time to do it well")
        elif days < 2:
            score += 5
            reasons.append("very tight deadline, only if the work is small")
        else:
            score += 15

    if lead.get("cash"):
        score += 20
        reasons.append("pays cash")
    if lead.get("fast_pay"):
        score += 15
        reasons.append("pays fast after confirmation")

    verdict = "RUN" if score >= 55 else "WATCH"
    return {"name": lead.get("name", "unnamed"), "verdict": verdict,
            "score": score, "reasons": reasons or ["clean lane, modest pay"]}


# ---------------------------------------------------------------- farm

ARMS = ("poultry", "fishing", "crop")


def split_savings(total_naira: float, members: int) -> dict:
    """Split a cooperative savings target equally across the three arms
    and across members. Poultry, fishing and crop stand as equals."""
    if members < 1:
        raise ValueError("members must be at least 1")
    if total_naira < 0:
        raise ValueError("total cannot be negative")
    per_arm = round(total_naira / 3, 2)
    return {
        "total_naira": total_naira,
        "members": members,
        "per_member_naira": round(total_naira / members, 2),
        "arms": {arm: per_arm for arm in ARMS},
    }


def feed_cost(birds: int, kg_per_bird: float, price_per_kg: float) -> dict:
    if birds < 0 or kg_per_bird < 0 or price_per_kg < 0:
        raise ValueError("inputs cannot be negative")
    kg = round(birds * kg_per_bird, 2)
    return {"birds": birds, "feed_kg": kg,
            "cost_naira": round(kg * price_per_kg, 2)}


def pond_stock(ponds: int, fish_per_pond: int, price_per_fingerling: float) -> dict:
    if ponds < 0 or fish_per_pond < 0 or price_per_fingerling < 0:
        raise ValueError("inputs cannot be negative")
    fish = ponds * fish_per_pond
    return {"ponds": ponds, "fish": fish,
            "fingerling_cost_naira": round(fish * price_per_fingerling, 2)}


def crop_inputs(hectares: float, cost_per_hectare: float) -> dict:
    if hectares < 0 or cost_per_hectare < 0:
        raise ValueError("inputs cannot be negative")
    return {"hectares": hectares,
            "input_cost_naira": round(hectares * cost_per_hectare, 2)}


def farm_plan(state: dict) -> dict:
    """One plan covering all three arms from the workspace state file."""
    plan = {"arms": list(ARMS)}
    plan["savings"] = split_savings(state["savings_target_naira"], state["members"])
    plan["poultry"] = feed_cost(**state["poultry"])
    plan["fishing"] = pond_stock(**state["fishing"])
    plan["crop"] = crop_inputs(**state["crop"])
    plan["known_cost_naira"] = round(
        plan["poultry"]["cost_naira"]
        + plan["fishing"]["fingerling_cost_naira"]
        + plan["crop"]["input_cost_naira"], 2)
    return plan


# ---------------------------------------------------------------- brief

def morning_brief(state: dict) -> str:
    """Short brief the OpenClaw heartbeat can send. Proof, not promises."""
    lines = ["Morning brief — FarmCoop Claw Manager", ""]
    sent = state.get("sent", [])
    moving = state.get("moving", [])
    lines.append(f"Sent and waiting: {len(sent)}")
    for item in sent:
        lines.append(f"  - {item}")
    lines.append(f"Moving now: {len(moving)}")
    for item in moving:
        lines.append(f"  - {item}")
    leads = [triage(lead) for lead in state.get("leads", [])]
    run = [l for l in leads if l["verdict"] == "RUN"]
    park = [l for l in leads if l["verdict"] == "PARK"]
    lines.append(f"New leads: {len(leads)} checked, {len(run)} to run, "
                 f"{len(park)} parked")
    for lead in run:
        lines.append(f"  RUN {lead['name']} (score {lead['score']})")
    for lead in park:
        lines.append(f"  PARK {lead['name']}: {lead['reasons'][0]}")
    lines.append("")
    lines.append("Nothing is submitted without your approval.")
    return "\n".join(lines)


# ---------------------------------------------------------------- cli

def _load(path: str) -> dict:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog="farmclaw")
    sub = parser.add_subparsers(dest="cmd", required=True)
    for name in ("triage", "farm", "brief"):
        p = sub.add_parser(name)
        p.add_argument("file", help="JSON file to read")
    args = parser.parse_args(argv)
    data = _load(args.file)

    if args.cmd == "triage":
        leads = data if isinstance(data, list) else data.get("leads", [])
        for lead in leads:
            r = triage(lead)
            print(f"{r['verdict']:5} {r['name']}  score={r['score']}")
            for reason in r["reasons"]:
                print(f"      {reason}")
    elif args.cmd == "farm":
        print(json.dumps(farm_plan(data), indent=2))
    elif args.cmd == "brief":
        print(morning_brief(data))
    return 0


if __name__ == "__main__":
    sys.exit(main())
