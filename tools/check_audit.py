#!/usr/bin/env python3
"""Audit the check levels of a job and simulate crews through each approach.

Applies docs/rpg/08_check_levels_and_strategy.md to a job written for the
dice-pool rules in docs/rpg/05_worked_example_crime_caper.md.

Usage:
    python tools/check_audit.py docs/rpg/examples/matched_pair_checks.json
    python tools/check_audit.py job.json --runs 20000 --seed 1
"""

from __future__ import annotations

import argparse
import json
import random
from collections import Counter
from pathlib import Path

LEVELS = ["easy", "medium", "hard", "very_hard", "heroic"]

# How each ladder level is expressed in a system with no target numbers
# (file 08, section 1.11): position sets how bad failure is, limited effect
# means one success is not enough, and the top level also costs a die.
LEVEL_RULES = {
    "easy":      {"position": "sweet",     "rolls_needed": 1, "dice": 0},
    "medium":    {"position": "dicey",     "rolls_needed": 1, "dice": 0},
    "hard":      {"position": "dicey",     "rolls_needed": 2, "dice": 0},
    "very_hard": {"position": "desperate", "rolls_needed": 2, "dice": 0},
    "heroic":    {"position": "desperate", "rolls_needed": 2, "dice": -1},
}

# Trouble is a single tuning number for "how badly did that go": harm, heat,
# lost time and collision-clock ticks rolled together.
TROUBLE = {
    "sweet":     {"wrong": 1, "cost": 0},
    "dicey":     {"wrong": 2, "cost": 1},
    "desperate": {"wrong": 3, "cost": 1},
}

HELPED_LEVELS = {"hard", "very_hard", "heroic"}
BOTTLE_MAX = 8
PUSH_COST = 2


def roll(dice: int, rng: random.Random) -> str:
    """Roll a pool and read the highest die. Zero or fewer: two dice, take the lower."""
    if dice <= 0:
        top = min(rng.randint(1, 6), rng.randint(1, 6))
    else:
        top = max(rng.randint(1, 6) for _ in range(dice))
    return "clean" if top == 6 else "cost" if top >= 4 else "wrong"


def odds(dice: int) -> dict[str, float]:
    """Exact chances of each result for a pool."""
    if dice <= 0:
        wrong, clean = 1 - 0.5 ** 2, (1 / 6) ** 2
    else:
        wrong, clean = 0.5 ** dice, 1 - (5 / 6) ** dice
    return {"wrong": wrong, "cost": 1 - wrong - clean, "clean": clean}


def pool(character: dict, check: dict) -> int:
    """Dice for this character on this check, including the Room rule."""
    dice = character["stats"][check["stat"]] + LEVEL_RULES[check["level"]]["dice"]
    room = check["room"]
    if room != "none":
        tongue = character["tongues"][room]
        if tongue == 0 or (tongue == 1 and check["speech"]):
            dice -= 1
    return dice


def best_member(crew: list[str], characters: dict, check: dict) -> tuple[str, int]:
    """The crew member with the biggest pool takes the check.

    On a check that is hard or above, a second crew member helps: +1 die.
    """
    name, dice = max(((name, pool(characters[name], check)) for name in crew),
                     key=lambda pair: pair[1])
    if len(crew) > 1 and check["level"] in HELPED_LEVELS:
        dice += 1
    return name, dice


def audit(job: dict) -> list[str]:
    """Static checks on the spread of levels. Returns report lines."""
    checks = job["checks"]
    out = ["LEVEL SPREAD"]
    by_level = Counter(c["level"] for c in checks)
    for level in LEVELS:
        share = 100 * by_level[level] / len(checks)
        out.append(f"  {level:<10} {by_level[level]:>2}  {share:4.0f}%")

    out.append("CHECKS PER STAT (level counts: easy/medium/hard/very_hard/heroic)")
    stats = sorted({s for ch in job["characters"].values() for s in ch["stats"]})
    for stat in stats:
        mine = [c for c in checks if c["stat"] == stat]
        spread = "/".join(str(sum(c["level"] == lv for c in mine)) for lv in LEVELS)
        flag = "   <-- few checks: a trap stat?" if len(mine) < 2 else ""
        out.append(f"  {stat:<8} {len(mine):>2}  {spread}{flag}")

    out.append("CHECKS PER ROOM")
    for room, n in sorted(Counter(c["room"] for c in checks).items()):
        out.append(f"  {room:<13} {n:>2}")

    out.append("ROUTES")
    by_id = {c["id"]: c for c in checks}
    for route, ids in job["routes"].items():
        levels = [by_id[i]["level"] for i in ids]
        hard = sum(lv in ("hard", "very_hard", "heroic") for lv in levels)
        stats_used = Counter(by_id[i]["stat"] for i in ids)
        lead, lead_n = stats_used.most_common(1)[0]
        heat = job.get("route_heat", {}).get(route, 0)
        out.append(f"  {route:<9} {len(ids)} checks, {hard} hard or above, "
                   f"leans on {lead} ({lead_n} of {len(ids)}), heat +{heat}")

    unused = sorted(set(by_id) - {i for ids in job["routes"].values() for i in ids})
    if unused:
        out.append("UNUSED CHECKS: " + ", ".join(unused))
    return out


def run_route(crew: list[str], route: list[str], job: dict, rng: random.Random) -> dict:
    """Play one crew through one route once."""
    characters = job["characters"]
    by_id = {c["id"]: c for c in job["checks"]}
    bottle = {name: BOTTLE_MAX for name in crew}
    tally = Counter()
    trouble = 0
    for check_id in route:
        check = by_id[check_id]
        rule = LEVEL_RULES[check["level"]]
        name, dice = best_member(crew, characters, check)
        for _ in range(rule["rolls_needed"]):
            pushed = 0
            # Policy: push when the pool is thin and failure would hurt.
            if dice <= 1 and rule["position"] != "sweet" and bottle[name] >= PUSH_COST:
                bottle[name] -= PUSH_COST
                pushed = 1
                tally["pushes"] += 1
            result = roll(dice + pushed, rng)
            tally[result] += 1
            trouble += TROUBLE[rule["position"]].get(result, 0)
    tally["trouble"] = trouble
    tally["bottle_spent"] = sum(BOTTLE_MAX - b for b in bottle.values())
    return tally


def simulate(job: dict, runs: int, seed: int) -> list[str]:
    rng = random.Random(seed)
    out = [f"SIMULATION ({runs} runs per cell)",
           f"  {'crew':<17}{'route':<10}{'rolls':>6}{'wrong':>7}{'cost':>6}{'clean':>7}"
           f"{'trouble':>9}{'rough':>7}{'bottle':>8}{'heat':>6}"]
    for crew_name, crew in job["crews"].items():
        for route_name, route in job["routes"].items():
            totals = Counter()
            rough = 0
            for _ in range(runs):
                t = run_route(crew, route, job, rng)
                totals.update(t)
                rough += t["trouble"] >= ROUGH_AT
            rolls = (totals["wrong"] + totals["cost"] + totals["clean"]) / runs
            out.append(
                f"  {crew_name:<17}{route_name:<10}{rolls:>6.1f}"
                f"{totals['wrong'] / runs:>7.1f}{totals['cost'] / runs:>6.1f}"
                f"{totals['clean'] / runs:>7.1f}{totals['trouble'] / runs:>9.1f}"
                f"{100 * rough / runs:>6.0f}%{totals['bottle_spent'] / runs:>8.1f}"
                f"{job.get('route_heat', {}).get(route_name, 0):>6}")
    return out


def pools_table(job: dict) -> list[str]:
    """Who takes each check in the first crew, and at what odds."""
    crew_name, crew = next(iter(job["crews"].items()))
    out = [f"WHO TAKES EACH CHECK ({crew_name})",
           f"  {'check':<15}{'level':<11}{'taken by':<10}{'dice':>5}{'wrong':>7}{'cost':>6}{'clean':>7}"]
    for check in job["checks"]:
        name, dice = best_member(crew, job["characters"], check)
        o = odds(dice)
        out.append(f"  {check['id']:<15}{check['level']:<11}{name:<10}{dice:>5}"
                   f"{100 * o['wrong']:>6.0f}%{100 * o['cost']:>5.0f}%{100 * o['clean']:>6.0f}%")
    return out


ROUGH_AT = 10  # total trouble at which a job counts as having gone badly


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("job", type=Path, help="job file (JSON)")
    ap.add_argument("--runs", type=int, default=20000)
    ap.add_argument("--seed", type=int, default=1)
    args = ap.parse_args()
    job = json.loads(args.job.read_text(encoding="utf-8"))
    print(f"JOB: {job['job']}\n")
    for block in (audit(job), pools_table(job), simulate(job, args.runs, args.seed)):
        print("\n".join(block), end="\n\n")


if __name__ == "__main__":
    main()
