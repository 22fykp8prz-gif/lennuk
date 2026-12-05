# Video-game RPG systems in depth

How the major systems of a computer RPG work inside: the design choices, the
data each one needs, the core algorithm, what to tune, and how to test it.

This is the implementation-level companion to file 04 (which covers scope,
engines, architecture and production) and file 06 (which surveys subgenres).
Concepts and probability maths are in file 01. Examples use the invented
London crime caper from file 05.

**How to read the code.** Python is used as readable pseudocode. Every block
parses, but most are fragments that assume a `state` object and helper
functions around them. JSON blocks are valid JSON. Numbers given as "typical"
are starting points from common practice, not measurements; tune them by
playtest. Where I am unsure, it says so.

**Contents**

1. Stats and modifiers
2. Skill checks
3. Combat
4. Stealth and crime
5. Dialogue
6. Quests
7. Reputation, factions, relationships and debts
8. Inventory and itemisation
9. Economy
10. Progression
11. World structure
12. Companions and party
13. Save system
14. Difficulty
15. Camera, controls and feel
16. Tooling and a worked balance simulation
17. Classic bugs and exploits

---

## 1. Stats and modifiers

**Purpose.** Turn "a character with gear, perks, buffs and injuries" into the
single numbers every other system reads. Almost every RPG bug that players
call "broken build" starts here.

### 1.1 Design options

| Choice | Options | Trade-off |
| --- | --- | --- |
| How bonuses combine | All additive; additive then multiplicative; several multiplicative buckets | More buckets give more build depth and more runaway combinations |
| Stacking | Everything stacks; same-source does not stack; highest-only per tag | Free stacking is simple and exploitable; tags are safer and need explaining |
| Caps | Hard cap; soft cap (diminishing returns); none | Hard caps are clear and make late upgrades worthless; soft caps hide the maths |
| When to recalculate | Every read; on change (dirty flag); every frame | On-change is the usual answer; every-frame hides bugs and wastes time |
| Rounding | Keep floats, round for display; round at each step | Rounding at each step causes visible off-by-one errors. Round once, at the end |

### 1.2 The usual pipeline

```
final = clamp( (base + sum(flat)) * (1 + sum(percent_additive)) * product(1 + multiplier), min, max )
```

- **base**: from level, attributes, playbook.
- **flat**: "+5 Front" from a suit.
- **percent_additive**: "+10% Front" bonuses that add to each other.
- **multiplier**: rare, separate, multiply each other ("×1.5 while disguised").

Two +50% bonuses in the additive bucket give ×2.0. Two ×1.5 multipliers give
×2.25. That difference is the whole reason for having two buckets: put common
bonuses in the additive bucket and keep true multipliers rare.

### 1.3 Data model

```json
{
  "stat": "front",
  "base": 2,
  "modifiers": [
    {"id": "savile_row_suit", "source": "item", "kind": "flat", "value": 1, "tag": "clothing"},
    {"id": "three_pints", "source": "status", "kind": "percent", "value": -0.25, "tag": "drunk", "expires_at": 5400},
    {"id": "known_face", "source": "perk", "kind": "multiplier", "value": 0.5, "tag": "reputation", "condition": "room == 'street'"}
  ],
  "min": 0,
  "max": 6
}
```

### 1.4 Algorithm

```python
def final_value(stat: dict, context: dict, now: float) -> float:
    flat = percent = 0.0
    product = 1.0
    best_per_tag: dict[tuple[str, str], float] = {}

    for mod in stat["modifiers"]:
        if mod.get("expires_at") is not None and now >= mod["expires_at"]:
            continue
        if not condition_holds(mod.get("condition"), context):
            continue
        # Stacking rule: within one tag, only the strongest of each kind applies.
        key = (mod["tag"], mod["kind"])
        if key in best_per_tag and abs(mod["value"]) <= abs(best_per_tag[key]):
            continue
        best_per_tag[key] = mod["value"]

    for (tag, kind), value in best_per_tag.items():
        if kind == "flat":
            flat += value
        elif kind == "percent":
            percent += value
        elif kind == "multiplier":
            product *= 1.0 + value

    raw = (stat["base"] + flat) * (1.0 + percent) * product
    return max(stat["min"], min(stat["max"], raw))
```

A soft cap, if wanted, replaces the final clamp:

```python
def soft_cap(value: float, knee: float, ceiling: float) -> float:
    """Full value up to the knee, then diminishing returns toward the ceiling."""
    if value <= knee:
        return value
    excess = value - knee
    room = ceiling - knee
    return knee + room * (excess / (excess + room))
```

### 1.5 Tuning, UI, edge cases, tests

| | |
| --- | --- |
| **Knobs** | Number of buckets (2 is typical); stacking tags; caps. Keep the largest single multiplier under about ×2 unless the game is built around breaking it |
| **UI** | A breakdown tooltip: base, each modifier by name, the total. Players forgive almost any formula they can see |
| **Derived stats** | Recalculate in dependency order (attribute, then derived stat, then anything derived from that). A cycle is a design error; detect it at load |
| **Edge cases** | Modifier expiring mid-action; removing an item that granted the health the character is currently living on; negative percent sums below −100%; equipment that requires the stat it boosts |
| **Tests** | Unit tests for each bucket and the stacking rule; a property test that adding then removing any modifier returns the original value; a load-time check that every modifier references a real stat |

---

## 2. Skill checks

**Purpose.** Decide whether a non-combat action works, in a way the player
finds fair.

### 2.1 Design options

| Model | How it works | Feels like | Known for |
| --- | --- | --- | --- |
| **Threshold** | Succeeds if skill ≥ difficulty. No randomness | Planning, builds matter, no reloading | Many dialogue-gated RPGs |
| **Roll** | Random roll plus skill against a target | Tension, stories of unlikely wins; invites reloading | Tabletop adaptations |
| **Roll with visible odds** | As above, with the percentage shown before committing | Informed gambling | Dice-driven narrative RPGs |
| **Threshold with spend** | Short of the threshold? Pay a resource to make up the gap | Player-controlled risk | Resource-driven narrative games |
| **Minigame** | Player skill, with character skill easing it | Hands-on; tiresome when repeated | Lockpicking, hacking |

A mixed approach is common and sensible: thresholds for conversation options,
rolls for risky physical actions.

### 2.2 Retry and reload rules

| Problem | Countermeasure | Cost |
| --- | --- | --- |
| Player reloads until the roll succeeds | **Seeded results**: derive the roll from the save's seed plus the check's ID, so the same attempt always gives the same result | Players may feel cheated if they notice; say so in a tooltip |
| | **Fail forward**: make failure lead somewhere interesting, so reloading is not worth it | Needs more writing |
| | **No retry until something changes**: lock the check until the skill rises or the situation changes | Needs clear UI |
| | **Autosave after the result**, single save slot | Harsh; suits short games |
| Player spams the check | Each failure raises difficulty, costs time, raises alarm, or consumes a tool | Simple and effective |

### 2.3 Data model

```json
{
  "id": "harcombe_gunroom_lock",
  "skill": "graft",
  "difficulty": 12,
  "mode": "roll",
  "visible_odds": true,
  "retry": {"policy": "on_change", "cost": {"item": "lockpick", "amount": 1}},
  "modifiers": [
    {"if": "has_item('keeper_keys')", "bonus": 4, "label": "Col's old keys"},
    {"if": "alert_level >= 2", "bonus": -2, "label": "Hurrying"}
  ],
  "on_success": ["set_flag('gunroom_open')"],
  "on_partial": ["set_flag('gunroom_open')", "add_heat(1)"],
  "on_failure": ["raise_alert(1)", "set_flag('lock_jammed')"]
}
```

### 2.4 Algorithm

The example uses two six-sided dice plus skill against a target, with a margin
band for partial success.

```python
import hashlib
import random

def seeded_rng(save_seed: int, check_id: str, attempt: int) -> random.Random:
    """Same save, same check, same attempt number: same roll."""
    digest = hashlib.sha256(f"{save_seed}:{check_id}:{attempt}".encode()).digest()
    return random.Random(int.from_bytes(digest[:8], "big"))

def resolve_check(check: dict, skill_value: int, bonus: int, rng: random.Random) -> str:
    if check["mode"] == "threshold":
        return "success" if skill_value + bonus >= check["difficulty"] else "failure"
    roll = rng.randint(1, 6) + rng.randint(1, 6)
    margin = roll + skill_value + bonus - check["difficulty"]
    if margin >= 0:
        return "success"
    if margin >= -2:
        return "partial"
    return "failure"

def success_chance(check: dict, skill_value: int, bonus: int) -> float:
    """Exact odds of full success on 2d6, for the tooltip."""
    need = check["difficulty"] - skill_value - bonus
    ways = sum(1 for a in range(1, 7) for b in range(1, 7) if a + b >= need)
    return ways / 36
```

### 2.5 Tuning, UI, tests

| | |
| --- | --- |
| **Knobs** | Target numbers per tier (easy, standard, hard); width of the partial band; how much one skill point is worth. Aim for a specialist to succeed about 80 to 90% of the time at standard difficulty and a non-specialist 30 to 50% |
| **UI** | Show the skill used, the odds or the gap, and each modifier by name. Mark options that are locked and why. After the roll, show what happened |
| **Edge cases** | Bonus conditions that change between showing the odds and rolling; checks whose three outcomes all set the same flag (wasted writing); checks that can make the main quest impossible |
| **Tests** | Compare `success_chance` against 100,000 simulated rolls; a script that lists every check with its difficulty and which builds can pass it; a walk of the critical path at minimum skill |

---

## 3. Combat

**Purpose.** A repeatable contest with clear inputs, visible state and
meaningful choices. Pick one mode and build it well; hybrid modes cost more
than twice as much.

### 3.1 Modes compared

| Mode | Player decides | Strengths | Costs | Known for |
| --- | --- | --- | --- | --- |
| **Turn-based, menu** | One action per turn from a list | Cheapest to build and balance; readable | Slow if animations are long | Classic Japanese RPGs |
| **Turn-based, action points** | How to split points among move, attack, item | Tactical depth | UI complexity | Classic isometric RPGs |
| **Active-time** | As menu-based, but gauges fill in real time | Urgency | Menu pressure; hard to read | 1990s Japanese RPGs |
| **Tactical grid** | Position, facing, cover, range | Deep; great for small squads | Level design per fight; AI is hard | Tactics games |
| **Real-time with pause** | Queue orders for a party, pause at will | Party play without turn waiting | Chaotic; pathfinding and AI heavy | Party-based CRPGs |
| **Action** | Timing, spacing, aim | Immediate; skill-expressive | Animation, hit detection, camera, netcode if online | Action RPGs and soulslikes |

For a first game, turn-based with a small action menu is the realistic choice.

### 3.2 Turn order

| Scheme | How | Note |
| --- | --- | --- |
| Side-based | All players, then all enemies | Simplest; alpha strikes dominate |
| Initiative roll | Sort once by speed plus random | Classic; speed is a weak stat unless order matters |
| Timeline / tick | Each action has a delay; next actor is whoever has least time remaining | Speed becomes continuous and visible; fast characters act more often |
| Popcorn | Whoever just acted picks who goes next | Tactical; odd for AI |

Timeline scheduling with a priority queue:

```python
import heapq
import itertools

class Timeline:
    def __init__(self) -> None:
        self._heap: list[tuple[float, int, str]] = []
        self._tiebreak = itertools.count()

    def schedule(self, actor_id: str, at_time: float) -> None:
        heapq.heappush(self._heap, (at_time, next(self._tiebreak), actor_id))

    def next_actor(self) -> tuple[float, str]:
        at_time, _, actor_id = heapq.heappop(self._heap)
        return at_time, actor_id

def action_delay(base_delay: float, speed: float) -> float:
    """Speed 10 is average. Speed 20 acts twice as often."""
    return base_delay * 10.0 / max(speed, 1.0)
```

**Action points.** Give each actor a pool per turn (4 to 8 is typical). Moving
one tile costs 1; a basic attack 2 or 3; a heavy action most of the pool.
Unspent points either vanish, carry over in part, or convert to defence.
Carry-over rewards patience and needs a cap.

**Active-time.** Each actor has a gauge filling at a rate set by speed; at
full, they may act. Decide whether time stops while the player is in a menu
("wait" mode) or not ("active"); offer both.

### 3.3 Tactical grid

| Element | Usual implementation |
| --- | --- |
| **Grid** | Squares (simple, diagonal-distance question) or hexes (even distances, awkward straight corridors) |
| **Movement** | Breadth-first or Dijkstra flood from the unit, with per-tile cost, to get all reachable tiles and paths |
| **Line of sight** | Ray or Bresenham line between tile centres; blocked by wall tiles |
| **Cover** | Each tile edge has none, half or full cover. Cover applies if it lies between attacker and target. Half cover commonly gives −20 to −25% to hit, full −40 to −50% |
| **Flanking** | Attacker's angle makes the cover irrelevant; often grants a crit bonus |
| **Height** | Bonus to hit and range from above |
| **Area effects** | A template (circle, cone, line) expressed as tile offsets, filtered by line of sight from the origin |
| **Zones of control / overwatch** | Leaving a threatened tile or crossing a watched one triggers a free attack |

```python
from collections import deque

def reachable(start: tuple[int, int], points: int, cost_of, passable) -> dict:
    """Tiles reachable with the given movement points -> points left on arrival."""
    best = {start: points}
    frontier = deque([start])
    while frontier:
        x, y = frontier.popleft()
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nxt = (x + dx, y + dy)
            if not passable(nxt):
                continue
            left = best[(x, y)] - cost_of(nxt)
            if left >= 0 and left > best.get(nxt, -1):
                best[nxt] = left
                frontier.append(nxt)
    return best

def line_of_sight(a: tuple[int, int], b: tuple[int, int], blocks_sight) -> bool:
    """Bresenham line between two tiles; end tiles are not tested."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = abs(x1 - x0), -abs(y1 - y0)
    sx = 1 if x0 < x1 else -1
    sy = 1 if y0 < y1 else -1
    err = dx + dy
    while (x0, y0) != (x1, y1):
        if (x0, y0) != a and blocks_sight((x0, y0)):
            return False
        e2 = 2 * err
        if e2 >= dy:
            err += dy
            x0 += sx
        if e2 <= dx:
            err += dx
            y0 += sy
    return True
```

### 3.4 Real-time with pause

Characters act on their own cooldowns; the player pauses to issue orders.
Requirements that are easy to underestimate:

- **Pathfinding** with units avoiding each other.
- **Auto-pause options**: on enemy sighted, on ally down, on spell ready.
- **Party AI scripts** so the player need not micromanage ("heal below 40%").
- **A readable combat log**, because too much happens to watch.
- **Rounds or cooldowns** internally. Many such games are turn-based rules
  running on a timer.

### 3.5 Action combat

| Concept | Meaning | Typical values (uncertain; vary by game feel) |
| --- | --- | --- |
| **Hitbox / hurtbox** | Shapes that deal and receive damage; active only on certain animation frames | Active window 3 to 8 frames at 60 fps |
| **Startup, active, recovery** | The three phases of an attack animation | Light attack: 6 to 12 frames startup; heavy: 20 to 40 |
| **Animation commitment** | Whether an attack can be cancelled once started | More commitment means slower, weightier combat |
| **Invincibility frames** | Frames during a dodge when the hurtbox is off | 8 to 16 frames of a 30-frame roll |
| **Stamina** | Spent on attack, dodge, block; regenerates when idle | 3 to 5 actions from full; 1 to 2 seconds to refill |
| **Poise / stagger** | Hidden meter; when emptied, the target is interrupted | Bosses have high poise and telegraphed breaks |
| **Hit stop** | Brief freeze on impact to sell weight | 2 to 6 frames |
| **Lock-on** | Camera and facing track one target | Needs target switching and break distance |

Action combat is tuned in frames, by feel, with video capture. Stats still
matter but sit behind timing: a typical split is that level and gear set
damage and health, while survival depends on reading attacks.

### 3.6 Damage formulas

Attack 40 against rising armour:

| Armour | Subtractive `atk − arm` (min 1) | Divisive `atk² / (atk + arm)` | Percentage `atk × (1 − arm / (arm + 50))` |
| --- | --- | --- | --- |
| 0 | 40 | 40.0 | 40.0 |
| 10 | 30 | 32.0 | 33.3 |
| 20 | 20 | 26.7 | 28.6 |
| 40 | 1 | 20.0 | 22.2 |
| 80 | 1 | 13.3 | 15.4 |

| Formula | Behaviour | Good for | Problem |
| --- | --- | --- | --- |
| **Subtractive** | Armour is a wall. Weak, fast attacks do nothing; big hits go through | Small numbers, clear thresholds, "you need a bigger gun" | Breaks at the edges: damage is either trivial or full. Needs a minimum |
| **Divisive** | Smooth; equal attack and armour gives half damage | Games with wide stat ranges | Less legible to players |
| **Percentage armour** | Each armour point is worth less than the last; never reaches 100% | Long progression, lots of gear | The constant (50 here) must scale with level, or armour's value drifts |

```python
def damage_subtractive(attack: float, armour: float) -> float:
    return max(1.0, attack - armour)

def damage_divisive(attack: float, armour: float) -> float:
    return attack * attack / (attack + armour) if attack + armour > 0 else 0.0

def damage_percentage(attack: float, armour: float, k: float = 50.0) -> float:
    return attack * (1.0 - armour / (armour + k))
```

A full hit resolves in a fixed order. Write the order down and never vary it:

```python
def resolve_attack(attacker: dict, defender: dict, skill: dict, rng) -> dict:
    hit_chance = min(0.95, max(0.05, attacker["accuracy"] - defender["evasion"] + skill["accuracy_bonus"]))
    if rng.random() >= hit_chance:
        return {"hit": False, "damage": 0, "crit": False, "applied": []}

    raw = rng.uniform(skill["min_damage"], skill["max_damage"]) * (1.0 + attacker["power"])
    crit = rng.random() < attacker["crit_chance"]
    if crit:
        raw *= attacker["crit_multiplier"]

    mitigated = damage_percentage(raw, defender["armour"][skill["damage_type"]])
    mitigated *= 1.0 - defender["resist"].get(skill["damage_type"], 0.0)
    absorbed = min(defender["shield"], mitigated)
    final = max(0, round(mitigated - absorbed))

    applied = [s for s in skill["statuses"] if rng.random() < s["chance"]]
    return {"hit": True, "damage": final, "crit": crit, "absorbed": absorbed, "applied": applied}
```

**Time to kill** is the number to tune toward. For a turn-based game, a common
target is 3 to 5 hits for an ordinary enemy to fall, 8 to 15 for the player,
and 15 to 30 player actions for a boss. Derive health from the formula, not
the other way round:

```
enemy_health = desired_hits_to_kill × average_player_damage_after_mitigation
```

### 3.7 Status effects

| Field | Purpose |
| --- | --- |
| `id`, `tags` | Identity, and groups for immunity and cleansing ("poison", "mental") |
| `duration` | Turns or seconds; `null` for until cured |
| `tick` | Effect each turn (damage, heal) |
| `modifiers` | Stat changes while active (feed the pipeline in section 1) |
| `stacking` | `refresh`, `extend`, `stack` (with `max_stacks`), or `ignore` |
| `on_apply`, `on_expire` | Hooks |
| `dispel` | What removes it |

```json
{
  "id": "winded",
  "tags": ["physical", "debuff"],
  "duration": 2,
  "stacking": "refresh",
  "modifiers": [{"stat": "legs", "kind": "flat", "value": -1}],
  "tick": null,
  "dispel": ["rest", "item:inhaler"]
}
```

Rules worth fixing early: effects tick at the **start** of the affected
actor's turn; a stun applied during the target's own turn takes its *next*
turn; hard control (stun, sleep) grants brief immunity afterwards so that
enemies and players cannot chain it for ever; bosses resist hard control but
take a reduced version rather than nothing.

### 3.8 Enemy AI

| Method | How it works | Use when |
| --- | --- | --- |
| **Finite state machine** | States (patrol, chase, attack, flee) with transitions | Simple enemies, real-time games. Easy to debug |
| **Behaviour tree** | A tree of selectors and sequences evaluated top-down | Many enemy types sharing behaviours; action games |
| **Utility AI** | Score every available action; pick the best, with some noise | Turn-based and tactical games, where "what is the best move?" is the question |
| **Scripted** | Fixed sequence, possibly by health phase | Bosses, tutorials |

Utility scoring for a turn-based enemy:

```python
def choose_action(actor: dict, options: list[dict], rng) -> dict:
    scored = []
    for option in options:
        score = option["expected_damage"] * actor["weights"]["aggression"]
        score += option["expected_healing"] * actor["weights"]["self_preservation"] * (1.0 - actor["hp_fraction"])
        score += option["kills_target"] * 25.0
        score -= option["risk"] * actor["weights"]["caution"]
        score += 10.0 if option["target_is_marked"] else 0.0
        scored.append((score, option))
    scored.sort(key=lambda pair: pair[0], reverse=True)
    top = scored[: actor.get("choice_pool", 2)]
    # Picking among the top few stops the AI being perfectly predictable.
    return rng.choice(top)[1]
```

RPG enemies should usually be **legible, not optimal**. Give each type one
clear habit the player can learn (the bouncer always shoves first; the brief
never fights and calls the police on round three).

### 3.9 Encounter and boss design

**Encounter budget.** Give each enemy a point cost based on its effective
health times its damage per turn. A standard fight spends a budget equal to
the party's own score times a difficulty factor (roughly 0.5 easy, 0.75
standard, 1.0 hard, 1.25+ boss). More enemies are worth more than their sum,
because they act more often: multiply by about 1.5 for 3 to 4 enemies and 2
for 5 or more. Treat these factors as starting guesses.

**Roles.** Build encounters from complementary roles, not identical bodies:

| Role | Job | Counter |
| --- | --- | --- |
| Bruiser | Soak and hit | Kite, debuff |
| Skirmisher | Reach the back line | Block lanes, overwatch |
| Shooter | Damage from range | Close in, use cover |
| Controller | Disable, move the party | Kill first, cleanse |
| Support | Heal, buff | Kill first, silence |
| Swarm | Many weak bodies | Area attacks |

**Bosses.** A boss is a test of what the game has taught. Common structure:

1. **Phases** at health thresholds (commonly 70% and 35%), each adding or
   changing one mechanic.
2. **Telegraphs** before every dangerous move, with a consistent tell.
3. **An opening** after big moves, so aggression is rewarded.
4. **Adds or an arena hazard** to occupy a party.
5. **No hard stun-lock** in either direction.
6. A **soft enrage** (damage rising over time) only if stalling is otherwise
   optimal.

In a caper game the "boss" may be a situation: the shoot lunch where the
caterers are a rival crew, with phases set by the collision clock.

### 3.10 UI, edge cases, tests

| | |
| --- | --- |
| **UI** | Turn order display; predicted damage and hit chance before committing; clear status icons with remaining duration; damage numbers; a log; target info on hover |
| **Edge cases** | Actor dies mid-queue (remove pending turns); simultaneous deaths; effects that trigger effects (cap recursion depth); attacks on already-dead targets; fleeing with the quest item; battle ending while a delayed effect is pending |
| **Tests** | Deterministic combat from a seed and an action script; fuzzing with random legal actions for thousands of fights to catch crashes and infinite loops; simulation for win rate and time to kill (section 16) |

---

## 4. Stealth and crime

**Purpose.** Let the player break rules and make the world notice in graded,
predictable ways.

### 4.1 Detection

The standard model is a **meter per observer** that fills while the player is
perceivable and drains otherwise.

| Input | Typical effect on fill rate |
| --- | --- |
| Distance | Faster when close; zero beyond view range |
| Angle | Full in a central cone (about 60° either side), reduced in peripheral vision |
| Light | Multiplier from the light level at the player's position |
| Movement | Standing < crouching < walking < running |
| Line of sight | Zero if blocked; partial behind low cover |
| Sound | Separate radius per action (footsteps, breaking glass, gunshot) that sets a point of interest |
| Disguise | Multiplier, or a separate rule (section 4.4) |

```python
def detection_rate(observer: dict, player: dict, world) -> float:
    """Meter units per second. The meter runs 0..1."""
    distance = world.distance(observer["pos"], player["pos"])
    if distance > observer["view_range"] or not world.line_of_sight(observer["pos"], player["pos"]):
        return -observer["forget_rate"]
    angle = world.angle_between(observer["facing"], observer["pos"], player["pos"])
    if angle > observer["view_angle"]:
        return -observer["forget_rate"]

    closeness = 1.0 - distance / observer["view_range"]
    cone = 1.0 if angle < observer["view_angle"] * 0.5 else 0.4
    light = 0.2 + 0.8 * world.light_at(player["pos"])
    motion = {"still": 0.3, "sneak": 0.5, "walk": 1.0, "run": 2.0}[player["movement"]]
    return observer["perception"] * closeness * cone * light * motion * player["visibility_multiplier"]

def update_observer(observer: dict, rate: float, dt: float) -> str:
    observer["meter"] = min(1.0, max(0.0, observer["meter"] + rate * dt))
    if observer["meter"] >= 1.0:
        return "alerted"
    if observer["meter"] >= 0.5:
        return "suspicious"
    return "unaware"
```

In a turn-based or node-based game the same idea becomes a **noise or
exposure counter per scene**: each risky action adds to it, and thresholds
trigger responses. This is much cheaper to build and suits text-first games.

### 4.2 Alert states

| State | Behaviour | Exits to |
| --- | --- | --- |
| **Unaware** | Routine, schedule, idle talk | Suspicious when the meter passes half or a sound is heard |
| **Suspicious** | Stops, looks, walks to the point of interest; barks ("Who's there?") | Unaware after a timer; Alerted on sight |
| **Searching** | Checks hiding spots near the last known position, calls others | Unaware (with raised perception for a while) |
| **Alerted** | Fights, flees or raises the alarm according to type | Searching when the player is lost |
| **Alarm (area-wide)** | Reinforcements, locked doors, objective changes | A long timer, or never during this mission |

Always give the player a **grace period** between "seen" and "everyone knows":
the guard must reach a phone, a button or a colleague. That gap is where
stealth play becomes exciting.

### 4.3 Crime, witnesses and heat

```json
{
  "crime": {"type": "theft", "value": 400, "location": "harcombe_park", "time": 73200},
  "witnesses": ["estate_manager"],
  "reported": false,
  "evidence": ["staff_code_logged"],
  "heat_if_reported": 2
}
```

| Element | Options |
| --- | --- |
| **What counts** | Trespass, theft, assault, murder, being seen with a weapon, being in disguise in the wrong place |
| **Who notices** | Only NPCs with line of sight (fair); or everyone in the area (cheap, feels psychic) |
| **Reporting** | A witness must reach a guard or phone; stopping them prevents the report. Intimidated or bribed witnesses stay quiet for a time |
| **Bounty or heat** | Per faction or region. Rises with severity; decays slowly; cleared by fine, jail, bribe, or a contact |
| **Response tiers** | Questions, fines, arrest attempts, armed response, named investigator |
| **Fines and jail** | Pay; lose stolen goods; serve time (skip time, lose skill progress or money); escape as a minigame or quest |
| **Stolen goods** | Flagged items that ordinary vendors refuse; a fence buys at a discount; the flag clears after time or laundering |

```python
def commit_crime(state, crime: dict, witnesses: list[str]) -> None:
    crime["witnesses"] = witnesses
    state.open_crimes.append(crime)
    for npc_id in witnesses:
        state.npc(npc_id)["intent"] = "report"      # they will try to reach an authority

def on_witness_reports(state, crime: dict) -> None:
    crime["reported"] = True
    region = state.region_of(crime["location"])
    region["heat"] = min(9, region["heat"] + crime["heat_if_reported"])
    for tier in sorted(region["response_tiers"], key=lambda t: t["at"]):
        if region["heat"] >= tier["at"] and tier["id"] not in region["triggered"]:
            region["triggered"].append(tier["id"])
            state.fire_event(tier["event"])

def decay_heat(region: dict, days: float) -> None:
    if not region["lying_low"]:
        return
    region["heat"] = max(0, region["heat"] - region["decay_per_day"] * days)
```

### 4.4 Disguises

| Model | Rule |
| --- | --- |
| **Uniform as key** | Wearing the right outfit makes an area non-hostile; certain NPC types ("supervisors") see through it |
| **Suspicion meter** | Disguise slows detection; acting out of role (running, wrong room) speeds it |
| **Social disguise** | The disguise is a claimed identity, tested in conversation. In the caper design, this is the Tongues rule: the outfit gets you through the door, the voice keeps you inside |

### 4.5 Lockpicking and pickpocketing

| Model | How | Verdict |
| --- | --- | --- |
| **Pure check** | Skill against difficulty, as in section 2 | Fast; no tedium; least memorable |
| **Tension and pick** | Rotate to find a sweet spot whose width shrinks with difficulty and grows with skill | Popular; tiresome after the fiftieth lock |
| **Pin sequence** | Set pins in an order discovered by feedback | A small logic puzzle |
| **Timed stop** | Stop a moving marker in a zone | Arcade feel |
| **Pickpocket** | Chance from skill, item value and weight, target awareness; or a timing game behind the target | Failure should be graded: nothing, target suspicious, caught |

If there is a minigame, add an auto-resolve for locks far below the
character's skill.

### 4.6 UI, edge cases, tests

| | |
| --- | --- |
| **UI** | Detection indicators pointing at each observer; visible light level; noise rings; a "hidden / seen" state icon; a clear message when a crime is witnessed and by whom |
| **Edge cases** | Witness dies after seeing but before reporting; crimes seen by companions; animals as witnesses; bodies discovered later; the player reported for a crime an NPC committed; heat on a save loaded after long real time (use game time only) |
| **Tests** | A test map with one observer and scripted approaches at each speed and light level, asserting time-to-detect; a soak test with NPCs on schedules to catch false alarms; a table of every crime type with its heat and response |

---

## 5. Dialogue

**Purpose.** Deliver story and choice through conversation, read and write
game state, and stay maintainable at tens of thousands of words.

### 5.1 Structure options

| Structure | Shape | Use |
| --- | --- | --- |
| **Tree** | Branches that rarely rejoin | Short, high-stakes scenes. Grows exponentially |
| **Hub and spokes** | A menu of topics returning to the hub | Information gathering, vendors, companions |
| **Waterfall with branches** | A linear spine with short detours that rejoin | Most story scenes. Cheapest for the reactivity delivered |
| **Storylets** | Free-floating fragments chosen by condition | Reactive, replayable; hard to give a through-line |
| **Keyword / parser** | Player raises topics | Investigations; needs many fallbacks |

Authoring tools: purpose-built narrative scripting languages such as Ink and
Yarn Spinner, node-graph editors, or your own JSON. File 04 compares them.
The data model below is what all of them reduce to.

### 5.2 Data model

```json
{
  "id": "harcombe_lunch_01",
  "speaker": "lord_harcombe",
  "room": "drawing_room",
  "text_key": "harcombe_lunch_01.text",
  "text": "And you are? I don't believe we've been introduced.",
  "voice": "vo/harcombe/lunch_01.ogg",
  "on_enter": ["set_flag('met_harcombe')"],
  "choices": [
    {
      "id": "c1",
      "text_key": "harcombe_lunch_01.c1",
      "text": "\"Tolly Vane-Tarrant's cousin. He did say he'd mention it.\"",
      "tongue": "drawing_room",
      "check": {"skill": "front", "difficulty": 9, "mode": "roll"},
      "conditions": ["flag('knows_tolly')"],
      "on_success": {"effects": ["disposition('lord_harcombe', 10)"], "goto": "harcombe_lunch_02_warm"},
      "on_failure": {"effects": ["set_flag('accent_slipped')", "disposition('lord_harcombe', -10)"], "goto": "harcombe_lunch_02_cold"}
    },
    {
      "id": "c2",
      "text_key": "harcombe_lunch_01.c2",
      "text": "\"Catering, sir. Just checking the sideboard.\"",
      "tongue": "street",
      "conditions": ["outfit() == 'caterer'"],
      "effects": ["set_flag('posing_as_staff')"],
      "goto": "harcombe_lunch_02_staff"
    },
    {
      "id": "c3",
      "text_key": "harcombe_lunch_01.c3",
      "text": "Say nothing. Look at the dog.",
      "tongue": "country",
      "min_tongue": 2,
      "effects": ["disposition('lord_harcombe', 5)"],
      "goto": "harcombe_lunch_02_dog"
    }
  ],
  "fallback_goto": "harcombe_lunch_exit"
}
```

Every choice carries `conditions` (whether it is offered), optional `check`
(whether it works), `effects` (what changes) and `goto` (where next).

### 5.3 Interpreter loop

```python
def run_conversation(state, graph: dict, start_id: str, ui) -> None:
    node = graph[start_id]
    while node is not None:
        for effect in node.get("on_enter", []):
            state.apply(effect)
        ui.show_line(node["speaker"], state.localise(node["text_key"]), node.get("voice"))

        choices = [c for c in node.get("choices", []) if is_available(state, node, c)]
        if not choices:
            node = graph.get(node.get("fallback_goto"))
            continue

        choice = ui.pick(choices, annotate=lambda c: describe(state, node, c))
        state.record_choice(node["id"], choice["id"])

        if "check" in choice:
            outcome = state.resolve_check(choice["check"], room=node.get("room"), tongue=choice.get("tongue"))
            branch = choice["on_success"] if outcome != "failure" else choice["on_failure"]
        else:
            branch = choice

        for effect in branch.get("effects", []):
            state.apply(effect)
        node = graph.get(branch.get("goto"))

def is_available(state, node: dict, choice: dict) -> bool:
    if not all(state.evaluate(cond) for cond in choice.get("conditions", [])):
        return False
    if state.was_chosen(node["id"], choice["id"]) and choice.get("once", False):
        return False
    return state.tongue(choice.get("tongue")) >= choice.get("min_tongue", 0)
```

**Never evaluate conditions with a general-purpose `eval`.** Write a small
expression parser or use the scripting tool's own, so that content cannot run
arbitrary code and so that every referenced flag can be checked at build time.

### 5.4 Skill-gated and register-gated options

| Presentation | Effect |
| --- | --- |
| Show gated options with their requirement, greyed if unmet | Players see what builds unlock; encourages replay |
| Hide unmet options | Cleaner; players never know what they missed |
| Show the option, hide that it is gated | Surprise; can feel arbitrary |

**Register as a gate.** Using the three Tongues from file 05:

- Each node has a `room` (whose social rules apply).
- Each choice has a `tongue` (the voice the line is spoken in).
- `min_tongue` hides or locks lines the character could not carry off.
- A choice whose tongue does not match the room takes a penalty on its check,
  or shifts the listener's disposition, unless flagged as a deliberate
  fish-out-of-water play.
- A failed check in a borrowed tongue sets a flag (`accent_slipped`) that
  later nodes can read.

```python
def tongue_modifier(state, room: str, tongue: str, is_speech: bool) -> tuple[int, int]:
    """Return (check bonus, effect bonus) for speaking `tongue` in `room`."""
    rating = state.tongue(tongue)
    if tongue != room:
        return (-2, 1) if state.flag("playing_the_outsider") else (-2, 0)
    if rating == 0 or (rating == 1 and is_speech):
        return (-2, 0)
    if rating >= 3:
        return (0, 1)
    return (0, 0)
```

This also gives the writers a rule: write each choice in its tongue, using the
voice sheets in `docs/dialect/06_comparison_and_craft.md`.

### 5.5 Disposition

A per-NPC number (commonly −100 to 100) summarising attitude.

```python
def disposition(state, npc_id: str) -> int:
    npc = state.npc(npc_id)
    value = npc["base_disposition"]
    value += state.faction_reputation(npc["faction"]) * npc["faction_weight"]
    value += npc["personal_delta"]                    # from conversation choices and deeds
    value += 10 if state.outfit_fits(npc["expects_dress"]) else -10
    value -= 15 if state.flag(f"lied_to_{npc_id}_and_caught") else 0
    return max(-100, min(100, round(value)))
```

Use thresholds, not the raw number, in content ("at 30 he tells you about the
second lender"). Show the player a word (*wary, civil, warm*), not a figure,
unless the game is openly numerical.

### 5.6 Interruptions, barks, voice, localisation

| Topic | Practice |
| --- | --- |
| **Interruptions** | Timed choices and player-initiated cut-ins need a default outcome when the timer lapses, and must never cut a line that carries required information |
| **Barks** | Short context lines outside conversation ("Oi, that's staff only"). Stored as pools keyed by event and speaker type, with cooldowns and no-repeat memory. Budget 5 to 10 variants per common event |
| **Ambient chatter** | NPC-to-NPC exchanges triggered by proximity; a cheap way to deliver world detail and to react to flags |
| **Voice-over** | Every line needs a stable ID that never changes once recorded. Export scripts per actor with context notes. Text changes after recording are expensive; lock text first |
| **Localisation** | No concatenated sentences. Use whole-line keys with named placeholders. Allow for longer text (German and others can run about 30% longer). Dialect-heavy writing is hard to translate; keep a plain-language gloss column for translators |
| **Text length** | Keep player choices under about 12 words and say what the character will *do*; paraphrased choices that surprise the player are a common complaint |

### 5.7 Edge cases and tests

| | |
| --- | --- |
| **Edge cases** | A node whose choices are all conditional and all false (needs `fallback_goto`); loops with no exit; a flag set in a branch the player never took but read later; conversations interrupted by combat; the speaker dying mid-quest |
| **Static tests** | Every `goto` resolves; every node is reachable from a start; every flag read is set somewhere; every `text_key` exists in every language; no node lacks an exit |
| **Dynamic tests** | A random walker that plays each conversation thousands of times with random legal choices and random state, reporting dead ends and unreached nodes; word-count and coverage reports per character |

---

## 6. Quests

**Purpose.** Track what the player has been asked to do, what they have done,
and what the world should now look like.

### 6.1 Design options

| Choice | Options |
| --- | --- |
| Granularity | One state per quest; or a quest made of objectives, each with its own state |
| Flow | Linear stages; a graph of objectives with prerequisites; a bag of independent objectives |
| Failure | Quests cannot fail; fail on a trigger (death of an NPC, time limit); fail forward into a different quest |
| Authority | The quest object is the source of truth; or global flags are, and the quest log merely reads them |

Flags-as-truth is more flexible and harder to debug. A typed quest object with
explicit state is safer for a first game.

### 6.2 Data model

```json
{
  "id": "a_matched_pair",
  "title_key": "q.matched_pair.title",
  "giver": "mr_doyle",
  "requires": {"quests_done": ["meet_the_lender"], "flags": [], "min_respect": {"street": 0}},
  "objectives": [
    {"id": "find_staff", "text_key": "q.matched_pair.find_staff", "optional": true,
     "complete_when": "flag('knows_estate_manager')"},
    {"id": "enter_house", "text_key": "q.matched_pair.enter_house",
     "complete_when": "location() == 'harcombe_gunroom'"},
    {"id": "take_first_gun", "text_key": "q.matched_pair.first_gun", "after": ["enter_house"],
     "complete_when": "has_item('wetherby_crane_no1')"},
    {"id": "find_second_gun", "text_key": "q.matched_pair.second_gun", "after": ["take_first_gun"],
     "hidden_until_active": true,
     "complete_when": "has_item('wetherby_crane_no2')",
     "fail_when": "flag('second_gun_destroyed')"},
    {"id": "get_away", "text_key": "q.matched_pair.get_away", "after": ["take_first_gun"],
     "complete_when": "location() == 'a40_layby'"}
  ],
  "outcomes": [
    {"id": "both", "when": "has_item('wetherby_crane_no1') and has_item('wetherby_crane_no2')",
     "effects": ["pay(4)", "respect('country', -1)", "start_quest('the_collector')"]},
    {"id": "one", "when": "has_item('wetherby_crane_no1')",
     "effects": ["pay(2)", "add_debt('mr_doyle', 2)", "start_quest('the_other_barrel')"]},
    {"id": "none", "when": "true",
     "effects": ["add_debt('mr_doyle', 3)", "respect('street', -1)"]}
  ],
  "fail_when": "flag('doyle_dead')"
}
```

### 6.3 State machine

```
unavailable -> available -> active -> (completed | failed)
                                 \-> abandoned (optional)
```

Each objective has its own `locked -> active -> (done | failed | skipped)`.

```python
def update_quest(state, quest: dict) -> None:
    progress = state.quest_progress(quest["id"])
    if progress["status"] != "active":
        return

    if quest.get("fail_when") and state.evaluate(quest["fail_when"]):
        finish(state, quest, progress, "failed", outcome=None)
        return

    for objective in quest["objectives"]:
        status = progress["objectives"][objective["id"]]
        if status == "locked" and all(progress["objectives"][o] == "done" for o in objective.get("after", [])):
            status = "active"
            state.notify("objective_added", quest["id"], objective["id"])
        if status == "active":
            if objective.get("fail_when") and state.evaluate(objective["fail_when"]):
                status = "failed"
            elif state.evaluate(objective["complete_when"]):
                status = "done"
                state.notify("objective_done", quest["id"], objective["id"])
        progress["objectives"][objective["id"]] = status

    required = [o for o in quest["objectives"] if not o.get("optional")]
    if all(progress["objectives"][o["id"]] in ("done", "failed") for o in required):
        outcome = next(o for o in quest["outcomes"] if state.evaluate(o["when"]))
        finish(state, quest, progress, "completed", outcome)

def finish(state, quest: dict, progress: dict, status: str, outcome: dict | None) -> None:
    progress["status"] = status
    progress["outcome"] = outcome["id"] if outcome else None
    for effect in (outcome or {}).get("effects", []):
        state.apply(effect)
    state.notify("quest_" + status, quest["id"])
```

Run `update_quest` in response to events (item gained, location entered, flag
set), not every frame.

### 6.4 Journal text

The journal should say what the character knows, not what the designer knows.

- One entry per objective state change, written in the narrator's or the
  character's voice.
- Text chosen by flags: "Col says one gun is missing" versus "One gun is
  missing and the lads from the village had it Thursday".
- Never reveal hidden objectives or name an NPC the player has not met.
- Keep a "what next" line that is always true; stale directions are the most
  common journal bug.

### 6.5 Tuning, edge cases, tests

| | |
| --- | --- |
| **Knobs** | Number of active quests shown; marker precision (exact point, area, none); how long before a hint appears |
| **Sequence breaking** | The player gets the item before being asked. Make `complete_when` state-based ("has the gun"), not event-based ("picked up the gun after stage 2"), and write a line acknowledging it |
| **Edge cases** | Quest-critical NPC killed; quest item sold, dropped or destroyed; two quests wanting the same item; failing a quest that another quest requires; quests started from a save made before the quest existed |
| **Tests** | Dependency graph check for cycles and unreachable quests; a script that completes each quest by applying its conditions in every legal order; a "killable NPC" report listing quests each death would break |

---

## 7. Reputation, factions, relationships and debts

**Purpose.** Make the world remember.

### 7.1 Data model

```json
{
  "factions": {
    "doyle_firm": {"world": "street", "reputation": 10,
                    "relations": {"south_london_firm": -60, "harcombe_estate": -10}},
    "harcombe_estate": {"world": "establishment", "reputation": 0,
                         "relations": {"heythrop_set": 50}},
    "upper_slatterby": {"world": "country", "reputation": -5, "relations": {"harcombe_estate": 30}}
  },
  "respect": {"street": 1, "establishment": 0, "country": -1},
  "relationships": {
    "col_yarrow": {"approval": 35, "trust": 2, "flags": ["knows_about_the_ram"]}
  },
  "ledger": [
    {"id": "debt_001", "creditor": "mr_doyle", "debtor": "crew", "size": 2,
     "reason": "the van", "due_day": 14, "status": "open", "holder": "mr_doyle"}
  ]
}
```

| Layer | Scale | Changes by |
| --- | --- | --- |
| **Faction reputation** | −100 to 100 | Deeds for or against the faction, witnessed or reported |
| **World respect** | −3 to +3 (coarse, as in file 05) | Job outcomes |
| **Personal relationship** | Approval −100 to 100, plus discrete trust steps | Conversation, gifts, shared jobs, betrayals |
| **Debts** | Individual objects | Favours taken, loans, promises |

### 7.2 Propagation

A deed against one faction should ripple to its friends and enemies, weakened.

```python
def change_reputation(state, faction_id: str, delta: float, witnessed: bool = True) -> None:
    if not witnessed:
        state.pending_rumours.append((faction_id, delta))   # may surface later
        return
    faction = state.factions[faction_id]
    faction["reputation"] = clamp(faction["reputation"] + delta, -100, 100)
    for other_id, relation in faction["relations"].items():
        # Friends share the opinion in part; enemies take the opposite view.
        ripple = delta * (relation / 100.0) * 0.5
        other = state.factions[other_id]
        other["reputation"] = clamp(other["reputation"] + ripple, -100, 100)
    check_thresholds(state, faction_id)

def clamp(value: float, low: float, high: float) -> float:
    return max(low, min(high, value))
```

Ripple only one step. Recursive propagation through a dense faction graph
produces surprising swings and is hard to explain.

### 7.3 Thresholds, decay, consequences

| Reputation | Label | Consequences |
| --- | --- | --- |
| ≤ −60 | Hunted | Attacked on sight; bounty; allies of the faction refuse service |
| −59 to −20 | Unwelcome | Higher prices; some doors closed; hostile barks |
| −19 to 19 | Unknown | Default |
| 20 to 59 | Known | Discounts; side jobs; information |
| ≥ 60 | One of us | Safe houses; backup; faction-only quests; the faction's enemies react |

- **Decay**: drift toward zero slowly (1 to 2 points per game week), with
  floors and ceilings for major deeds so that a betrayal is not forgotten.
- **Hysteresis**: enter a tier at 20, leave it at 15, to stop flickering.
- **Mutual exclusion**: make rising with one faction cost standing with its
  rival, so reputation is a choice and not a completion bar.

### 7.4 Debts as objects

```python
def call_in_debt(state, debt: dict) -> None:
    """The creditor asks for something. Refusing has a price."""
    debt["status"] = "called"
    state.start_conversation(debt["holder"], topic=f"debt:{debt['id']}")

def refuse_debt(state, debt: dict) -> None:
    creditor = state.npc(debt["holder"])
    state.respect[creditor["world"]] = max(-3, state.respect[creditor["world"]] - 1)
    debt["status"] = "defaulted"
    debt["size"] += 1
    state.schedule_event("collector_visit", in_days=3, payload=debt["id"])

def sell_debt(state, debt: dict, buyer_id: str) -> None:
    """Debts can change hands. The worst buyer is usually interested."""
    debt["holder"] = buyer_id
    state.notify("debt_sold", debt["id"], buyer_id)
```

Rules that keep debts dramatic: at most one debt called per job; the creditor
asks for something specific, not money alone; debts appear in the journal in
the creditor's voice.

### 7.5 UI, edge cases, tests

| | |
| --- | --- |
| **UI** | A faction screen with tier label and recent causes ("−10: the business at the lunch"); a ledger screen; a notification when standing changes, naming the reason |
| **Edge cases** | Reputation changes while disguised (attribute to the disguise identity, or to nobody); the player joining two rival factions; a creditor who dies (the debt passes to an heir); reputation with a destroyed faction |
| **Tests** | Tabulate the reputation effect of every quest outcome and check no path locks all factions; simulate decay over a long idle period; assert that every threshold has at least one piece of content reacting to it |

---

## 8. Inventory and itemisation

**Purpose.** Give the player things to want, choose between and manage.

### 8.1 Container models

| Model | Limit | Feels like | Cost |
| --- | --- | --- | --- |
| **Unlimited list** | None | Frictionless; hoarding | Needs sorting, filters, search |
| **Slot count** | N stacks | Simple decisions | Stack rules matter |
| **Weight** | Total weight against carry capacity | Simulation; "over-encumbered" | Constant minor annoyance; players dump strength for a mule |
| **Grid** | Items have shapes on a grid | A puzzle in itself | UI work; auto-sort expected |
| **Loadout** | A few meaningful slots chosen before a mission | Planning; suits heists | Little looting |

For a caper game the loadout model fits: each character carries a small number
of declared items plus undeclared "would have brought" items resolved by
flashback.

### 8.2 Item data

```json
{
  "id": "wetherby_crane_no1",
  "name_key": "item.wetherby_crane_no1",
  "type": "weapon",
  "subtype": "shotgun",
  "slot": "two_hand",
  "weight": 3.2,
  "stack_max": 1,
  "value": 60000,
  "rarity": "unique",
  "item_level": 0,
  "tags": ["quest", "antique", "paired:wetherby_crane", "stolen"],
  "base_stats": {"damage_min": 18, "damage_max": 30, "range": 6},
  "affixes": [],
  "set": "wetherby_crane_pair",
  "flags": {"droppable": false, "sellable_to": ["fence", "collector"]}
}
```

A stack in an inventory is an **instance** referring to that template:

```json
{"template": "lockpick", "quantity": 3, "instance_data": {}}
```

Items with rolled affixes or durability need per-instance data and therefore
do not stack.

### 8.3 Rarity, affixes, sets, uniques

| Tier | Share of drops (typical, uncertain) | Affixes | Purpose |
| --- | --- | --- | --- |
| Common | 60 to 70% | 0 | Baseline, vendor fodder |
| Uncommon | 20 to 25% | 1 | Small choices |
| Rare | 8 to 12% | 2 to 3 | Build pieces |
| Epic | 2 to 4% | 3 to 4 | Chase items |
| Unique / legendary | Under 1%, or placed by hand | Fixed special effect | Change how you play |

**Affixes** are small modifiers drawn from pools: a prefix ("Weighted":
+stagger) and a suffix ("of the Docks": +Street respect while worn). Each
affix has a level range and a weight; each item type lists which pools it
may draw from. This is the loot-driven action RPG approach; a hand-authored
RPG may use none.

**Set items** grant bonuses at 2, 3, 4 pieces. **Uniques** should offer a new
rule ("the first lie each scene cannot slip") in preference to bigger numbers.

### 8.4 Loot tables

```json
{
  "id": "village_pub_backroom",
  "rolls": 2,
  "entries": [
    {"item": "cash_small", "weight": 50, "quantity": [1, 3]},
    {"item": "betting_slip", "weight": 25},
    {"item": "lockpick", "weight": 15, "quantity": [1, 2]},
    {"table": "keys_and_cards", "weight": 8},
    {"item": "keeper_keys", "weight": 2, "unique": true, "pity_group": "estate_access"}
  ],
  "guaranteed": [{"item": "pub_slate", "if": "not flag('seen_slate')"}]
}
```

```python
def roll_loot(table: dict, state, rng) -> list[dict]:
    drops = [g for g in table.get("guaranteed", []) if state.evaluate(g.get("if", "true"))]
    for _ in range(table["rolls"]):
        entries = [e for e in table["entries"]
                   if not (e.get("unique") and state.has_ever_dropped(e["item"]))]
        weights = [effective_weight(e, state) for e in entries]
        entry = rng.choices(entries, weights=weights, k=1)[0]
        if "table" in entry:
            drops.extend(roll_loot(state.loot_table(entry["table"]), state, rng))
            continue
        low, high = entry.get("quantity", [1, 1])
        drops.append({"item": entry["item"], "quantity": rng.randint(low, high)})
        note_pity(entry, state)
    return drops

def effective_weight(entry: dict, state) -> float:
    """Bad-luck protection: each miss raises the weight of the rare entry."""
    group = entry.get("pity_group")
    if not group:
        return entry["weight"]
    misses = state.pity_counters.get(group, 0)
    return entry["weight"] * (1.0 + 0.5 * misses)

def note_pity(chosen: dict, state) -> None:
    for group in list(state.pity_counters):
        state.pity_counters[group] += 1
    if chosen.get("pity_group"):
        state.pity_counters[chosen["pity_group"]] = 0
```

(In real code, register each pity group in `state.pity_counters` when its
table is loaded, so the counter exists before the first roll.)

**Item level and scaling.** Either drops are fixed per location (the world has
a difficulty map), or they scale to the player (always relevant, never
exciting), or they scale within a band (location level ± a few). Banded
scaling is the usual compromise.

### 8.5 UI, edge cases, tests

| | |
| --- | --- |
| **UI** | Comparison against the equipped item; sort and filter; "junk" marking with sell-all; a clear indicator for stolen and quest items; new-item markers |
| **Edge cases** | Full inventory when a quest item must be given (quest items take no space); stack splitting and merging; duplication through simultaneous actions (drop and trade in the same frame); equipping an item whose requirement is met only by the item being replaced |
| **Tests** | Roll each loot table 100,000 times and compare observed with intended rates; invariant test that total item count is unchanged by any move, split or merge; a report of every item that no table or vendor can produce |

---

## 9. Economy

**Purpose.** Make money worth having for the whole game.

### 9.1 Faucets and sinks

| Faucets (money in) | Sinks (money out) |
| --- | --- |
| Quest rewards | Gear and consumables |
| Loot and selling loot | Repairs, ammunition, upkeep |
| Crime | Bribes, fines, bail |
| Wages, businesses | Training, respec fees |
| Gambling (net negative by design) | Travel, lodging |
| | Housing, upgrades, cosmetics |
| | Debts and interest |
| | Crew wages and cuts |

If total faucets outrun total sinks, the player ends rich and prices stop
mattering. That is the default outcome unless designed against. The cures are
**ongoing costs** (crew cuts, upkeep, debt interest), **prestige sinks**
(property, favours, influence) and **value loss on resale**.

### 9.2 Prices

```python
def buy_price(item: dict, vendor: dict, state) -> int:
    price = item["value"] * vendor["markup"]                 # typical 1.0 to 1.5
    price *= 1.0 - 0.02 * state.skill("front")               # haggling, capped below
    price *= 1.0 - 0.10 * state.reputation_tier(vendor["faction"]) / 2
    return max(1, round(price))

def sell_price(item: dict, vendor: dict, state) -> int:
    rate = vendor["buyback"]                                  # typical 0.2 to 0.5
    if "stolen" in item["tags"]:
        if not vendor["is_fence"]:
            return 0
        rate *= 0.5
    rate = min(rate * (1.0 + 0.02 * state.skill("front")), vendor["markup"] * 0.9)
    return max(0, round(item["value"] * rate))
```

**The spread** between buy and sell must never invert. The final `min` above
guarantees that a player cannot buy from a vendor and sell back at a profit,
however high the skill. This is the oldest economy exploit there is.

| Knob | Typical range | Effect |
| --- | --- | --- |
| Vendor markup | 1.0 to 1.5 | General price level |
| Buyback rate | 0.2 to 0.5 | How much loot is worth; lower means less vendor-trash hauling |
| Vendor cash limit | Small to unlimited | Limits dumping; annoying if too low |
| Restock period | 1 to 7 game days | Controls supply of consumables |
| Skill discount | 1 to 3% per point, capped at 20 to 30% | Value of social skills |
| Regional price variation | ±10 to 30% | Enables trading as play; enables exploits |

### 9.3 Modelling it in a spreadsheet

One row per hour (or per quest) of expected play:

| Column | Content |
| --- | --- |
| Expected level | From the XP curve (section 10) |
| Income this hour | Quest rewards + average loot value × buyback |
| Cumulative income | Running total |
| Price of the "next upgrade" at this level | From the item tables |
| Expected consumable spend | Per fight × fights per hour |
| Fixed costs | Upkeep, cuts, interest |
| Disposable money | Cumulative income − cumulative spend |
| Hours to afford next upgrade | Upgrade price ÷ net income per hour |

Tune so that "hours to afford next upgrade" stays in a comfortable band (often
1 to 3 hours) through the whole game. If it falls toward zero, add sinks or
raise prices geometrically; if it climbs, the game is a grind.

### 9.4 Edge cases and tests

| | |
| --- | --- |
| **Edge cases** | Buy-low-sell-high loops between vendors; crafting an item worth more than its ingredients and selling it without limit; infinite restock of a profitable item; interest overflow on long saves; money as a float (use integers) |
| **Tests** | An automated search over all vendors and recipes for any cycle with positive profit; a bot that plays the economy greedily for simulated hours; assertions that money never goes negative and never changes without a logged transaction |

---

## 10. Progression

**Purpose.** A steady supply of meaningful improvement and choice.

### 10.1 XP curves

XP needed to go from level L to L+1:

| Level | Linear `100 × L` | Polynomial `50 × L²` | Exponential `100 × 1.5^(L−1)` |
| --- | --- | --- | --- |
| 1 | 100 | 50 | 100 |
| 2 | 200 | 200 | 150 |
| 3 | 300 | 450 | 225 |
| 5 | 500 | 1,250 | 506 |
| 10 | 1,000 | 5,000 | 3,844 |
| 20 | 2,000 | 20,000 | 221,684 |

| Curve | Behaviour | Use |
| --- | --- | --- |
| **Linear** | Levels come at a nearly steady rate if rewards rise a little | Short games, 10 to 20 levels |
| **Polynomial** (power 1.5 to 2.5) | Slows gently | Most single-player RPGs |
| **Exponential** | Each level costs a fixed percentage more; rewards must grow exponentially too | Long games and games with level-scaled rewards |
| **Table** | Hand-set numbers | When you want specific levels at specific story points |

Design from pacing, not from the formula: decide how many **minutes per
level** you want at each stage, multiply by expected XP per minute at that
stage, and fit a curve to the result.

```python
def xp_to_next(level: int, base: float = 50.0, power: float = 2.0) -> int:
    return round(base * level ** power)

def level_for_xp(total_xp: int, max_level: int = 30) -> int:
    level = 1
    while level < max_level and total_xp >= xp_to_next(level):
        total_xp -= xp_to_next(level)
        level += 1
    return level

def xp_reward(base_xp: int, enemy_level: int, player_level: int) -> int:
    """Scale rewards by level gap so that farming weak enemies is poor value."""
    gap = enemy_level - player_level
    factor = max(0.1, min(1.5, 1.0 + 0.1 * gap))
    return round(base_xp * factor)
```

### 10.2 What gives XP

| Source | Encourages | Risk |
| --- | --- | --- |
| Kills | Fighting everything | Punishes stealth and talking |
| Quest completion | Finishing things by any means | Less moment-to-moment reward |
| Skill use | Doing what you want to be good at | Grinding (jumping everywhere) |
| Discovery | Exploring | Checklist play |
| Objectives regardless of method | Freedom of approach | Needs careful parity |
| Failure and risk (as in file 05) | Boldness | Can feel odd |

For a caper game, reward **outcomes and style**, not bodies.

### 10.3 Level scaling

| Approach | Effect | Problem |
| --- | --- | --- |
| **None** (fixed world) | Areas have levels; returning stronger feels good | Order of play is constrained; out-levelled content is trivial |
| **Full scaling** | Everything matches the player | Levelling feels pointless |
| **Banded** | Each area scales within a range | Good compromise; needs range tuning |
| **Scaling up only** | Enemies never drop below their base | Keeps early areas easy, late ones relevant |
| **Per-encounter fixed at first visit** | Level set when first seen, then frozen | Predictable; needs saving per area |

### 10.4 Skill trees, perks, respec

| Topic | Guidance |
| --- | --- |
| **Shape** | A tree (prerequisites), a web, tiers unlocked by points spent, or a flat list. Deep trees look impressive and hide a few good paths; flat lists are honest |
| **Perk types** | Prefer *new verbs* ("can talk during combat") and *rule changes* ("flashbacks cost one less") over flat percentages. A perk the player cannot feel is a wasted perk |
| **Choice** | Offer two or three options per level. One point per level in a large tree is slow; many points at once is overwhelming |
| **Traps** | Do not ship perks that are strictly worse than others; players find them and resent them |
| **Respec** | Allow it, for a rising fee or a rare item. Without it, players consult guides before playing |
| **Power budget** | Assign each perk a cost in "points of power" and keep every tier's options roughly equal. A simple yardstick: what percentage does this add to effective damage or effective health in its best case? |

```json
{
  "id": "patter",
  "playbook": "face",
  "tier": 2,
  "requires": ["silver_tongue"],
  "description_key": "perk.patter.desc",
  "effects": [{"hook": "on_check_failed", "if": "check.skill == 'front' and not used_this_job('patter')",
               "do": ["upgrade_outcome('partial')", "mark_used('patter')"]}]
}
```

### 10.5 Tuning, edge cases, tests

| | |
| --- | --- |
| **Knobs** | Levels in the game (10 to 30 for a small RPG); minutes per level (rising from about 10 to 45); points per level; cap |
| **UI** | An XP bar with the next reward visible; a level-up screen that explains each option in play terms; a preview of the tree |
| **Edge cases** | Multiple level-ups from one reward; XP after the cap; respec while a perk-granted item is equipped; perks whose hooks fire each other |
| **Tests** | Simulate a critical-path-only run and a completionist run and compare final levels (a gap of more than about 30% makes the ending either too hard or trivial); a script that buys every perk in every order to catch crashes |

---

## 11. World structure

**Purpose.** Organise space so that it supports the quests, the pacing and
the budget.

### 11.1 Layouts

| Layout | Description | Cost | Suits |
| --- | --- | --- | --- |
| **Node map** | Locations as points on a map; travel is a click, perhaps with an event | Lowest | Text-first and narrative RPGs, caper games |
| **Hub and spoke** | One home hub; missions go out and return | Low to medium | Mission-based games, small teams |
| **Zones** | Several medium areas connected by gates | Medium | Most mid-size RPGs |
| **Open world** | One continuous map | Highest; streaming, travel, filler content | Large teams |
| **Dungeon run** | Generated or hand-made levels entered from a town | Medium | Action RPGs, roguelikes |

A node map of London and the Cotswolds, with each node a scene set, is enough
for the caper game and is the only layout a solo developer can fill.

### 11.2 Level design for RPG spaces

| Principle | Meaning |
| --- | --- |
| **Critical path** | The route the main quest needs. It must be completable by every build and readable without a marker |
| **Optional content** | Off the path, visible from it. Reward curiosity within 30 to 60 seconds of leaving the path |
| **Gating** | Hard gates (key, story flag), soft gates (tough enemies), skill gates (locks, conversations), knowledge gates (the player now knows the code) |
| **Multiple approaches** | For each objective, a route for talk, stealth and force at least. Mark them with consistent visual language |
| **Shortcuts and loops** | One-way doors and unlockable routes that fold the level back on itself |
| **Landmarks** | One tall or distinctive feature per area for orientation |
| **Density** | Something to do or see every 20 to 40 seconds of travel; less feels empty, more is exhausting. (A rule of thumb, not a measurement.) |
| **Safe spaces** | Places with no threat, for vendors, companions and saving |

### 11.3 Fast travel

| Option | Effect |
| --- | --- |
| From anywhere to any discovered point | Convenient; shrinks the world |
| Between travel points only | Preserves local travel |
| Costs money or time | A sink; time cost interacts with schedules and deadlines |
| Can be interrupted by events | Keeps travel alive; annoying if frequent |
| None, with shortcuts | Strong sense of place; demands excellent level design |

### 11.4 Time and schedules

```json
{
  "npc": "estate_manager",
  "schedule": [
    {"from": "07:00", "to": "12:30", "at": "estate_office", "activity": "work"},
    {"from": "12:30", "to": "13:30", "at": "plough_inn", "activity": "lunch"},
    {"from": "13:30", "to": "18:00", "at": "estate_office", "activity": "work"},
    {"from": "18:00", "to": "23:00", "at": "home", "activity": "home"}
  ],
  "overrides": [
    {"if": "day_of_week() == 'saturday'", "at": "shoot_lunch", "from": "12:00", "to": "15:00"},
    {"if": "flag('alarm_raised')", "at": "estate_office", "activity": "phoning_police"}
  ]
}
```

```python
def current_slot(npc: dict, state) -> dict:
    for override in npc.get("overrides", []):
        if state.evaluate(override["if"]) and within(state.clock, override.get("from"), override.get("to")):
            return override
    for slot in npc["schedule"]:
        if within(state.clock, slot["from"], slot["to"]):
            return slot
    return npc["schedule"][-1]

def within(clock: str, start: str | None, end: str | None) -> bool:
    if start is None or end is None:
        return True
    return start <= clock < end if start <= end else (clock >= start or clock < end)
```

Simulate fully only the NPCs near the player; for the rest, **teleport them to
where the schedule says they are** when the player arrives. Schedules create
opportunities (the office is empty at lunch) and bugs (the quest giver is
asleep). Give quest-critical NPCs a rule that they can always be found or
woken.

### 11.5 Encounters

| Type | Trigger | Note |
| --- | --- | --- |
| **Scripted** | Entering a volume, a flag | Reliable, authored, one-off |
| **Random on travel** | Chance per step or journey, from a regional table | Cheap content; cap frequency; let high stealth or reputation avoid them |
| **Visible roaming** | Enemies on the map the player can dodge | Fairer than invisible rolls |
| **Systemic** | Arising from simulation (a rival crew's schedule crosses yours) | The most memorable and the hardest to control |

Protect the player from streaks: after an encounter, suppress the next roll
for a while.

### 11.6 Procedural generation, in outline

| Technique | Use |
| --- | --- |
| Room-and-corridor, binary space partition | Interiors, dungeons |
| Cellular automata | Caves |
| Noise functions | Terrain |
| Wave function collapse, tile grammars | Structured layouts from examples |
| Templates with slots | Hand-made rooms assembled at random; the usual best choice for RPGs |
| Generated quests and contracts | Fill between authored content; keep the grammar small and the stakes low |

Generated content needs validation (is the exit reachable? is the key before
the lock?) and a seed stored in the save. I have not gone into the algorithms
here.

### 11.7 Tests

A flood-fill check that every area is reachable; a bot that walks the critical
path; a report of every locked door and what opens it; schedule simulation
over a week to find NPCs who never reach their slot.

---

## 12. Companions and party

**Purpose.** Characters the player lives with: extra hands in play, and the
main carriers of voice and reaction.

### 12.1 Design options

| Choice | Options |
| --- | --- |
| Party size | 1 plus 1 to 3 active companions is typical; more needs a bench |
| Control | Full control of everyone; AI-controlled with orders; AI-controlled with behaviour presets; switchable lead |
| Recruitment | By story; by quest; by reputation; hired |
| Permanence | Can leave or die permanently; can be dismissed and recalled; fixed |
| Progression | Level with the player (simple); level only when used (punishes experimenting); auto-build or manual |

### 12.2 Data model

```json
{
  "id": "col_yarrow",
  "playbook": "keeper",
  "recruited": true,
  "in_party": true,
  "approval": 35,
  "approval_thresholds": [
    {"at": -50, "event": "col_leaves"},
    {"at": 25, "event": "col_personal_quest_available"},
    {"at": 60, "event": "col_confides"}
  ],
  "values": {"harming_animals": -15, "respecting_the_ground": 8, "showing_off": -4, "paying_what_is_owed": 6},
  "behaviour": {"preset": "cautious", "use_consumables": false, "hold_fire_until_ordered": true},
  "banter": {"cooldown_minutes": 6, "seen": ["col_on_london_01"]},
  "personal_quest": "the_under_keeper"
}
```

### 12.3 Approval

```python
def react(state, companion_id: str, deed_tag: str, weight: float = 1.0) -> None:
    companion = state.companion(companion_id)
    if not companion["in_party"] and not state.deed_is_public(deed_tag):
        return                                          # they did not see it and did not hear
    delta = companion["values"].get(deed_tag, 0) * weight
    if delta == 0:
        return
    before = companion["approval"]
    companion["approval"] = max(-100, min(100, before + delta))
    state.ui.toast(companion_id, "approves" if delta > 0 else "disapproves")
    for threshold in companion["approval_thresholds"]:
        crossed_up = before < threshold["at"] <= companion["approval"]
        crossed_down = before > threshold["at"] >= companion["approval"] and threshold["at"] < 0
        if crossed_up or crossed_down:
            state.fire_event(threshold["event"])
```

Write values as *principles* ("paying what is owed"), tag deeds with them, and
approval follows without per-choice scripting. Make companions disagree with
each other, so that pleasing everyone is impossible.

### 12.4 Banter

| Trigger | Example |
| --- | --- |
| Location | Entering the Drawing Room world with the Keeper in the party |
| Pairing | Two specific companions together |
| Event | After a failed check, a fight, a called debt |
| State | Low health, drunk, in disguise |
| Idle timer | Nothing has happened for a while |

Rules: a global cooldown; never during combat or conversation; no repeats
until the pool is exhausted; priority for lines tied to recent events;
interruptible. In the caper game, banter is where the three registers rub
against each other, and it is the cheapest place to put the comedy.

### 12.5 Companion AI

| Preset | Behaviour |
| --- | --- |
| Aggressive | Attack the player's target; use abilities freely |
| Cautious | Keep distance; act when ordered or when the player is attacked |
| Support | Heal or buff below thresholds; otherwise attack weakest |
| Passive / stealth | Never break stealth; follow and hide |

Companions must **never** break the player's stealth, block doorways, steal
kills that matter, or spend rare consumables unasked. Those four rules prevent
most complaints. Many games simply make companions invisible to enemies until
the player is detected; it is a cheat, and the right one.

### 12.6 Edge cases and tests

| | |
| --- | --- |
| **Edge cases** | A companion required by a quest has left; companion-specific dialogue when they are absent or dead; a companion holding a quest item when dismissed; approval events firing mid-combat |
| **Tests** | Run each main quest with every party combination that changes dialogue (or a sampled subset) to catch missing lines; a path-following stress test through every door and ladder |

---

## 13. Save system

**Purpose.** Persist exactly the state needed to restore play, robustly across
versions.

### 13.1 What to save

| Save | Do not save |
| --- | --- |
| Player and party: stats, inventory, position | Anything derivable from data files (item definitions, dialogue text) |
| All flags and variables | Cached or computed values (final stats, pathfinding) |
| Quest progress | Asset references by memory address or load order |
| World deltas: opened containers, dead NPCs, moved objects, changed doors | The whole world, if only changes are needed |
| Faction, relationship and ledger state | |
| Clock, calendar, scheduled events | |
| Random seeds and pity counters | |
| Save metadata: version, playtime, location name, screenshot | |

Save **deltas against the authored world**, keyed by stable IDs. Every object
that can change needs an ID that never changes between builds.

### 13.2 Format and versioning

```json
{
  "meta": {"save_version": 7, "game_build": "0.4.2", "playtime_seconds": 15840,
           "location": "Upper Slatterby", "created": "2026-12-05T14:10:00Z"},
  "seed": 918273645,
  "clock": {"day": 12, "time": "13:05"},
  "party": [{"id": "denny_okafor", "level": 3, "xp": 410, "bottle": 5, "harm": 1,
             "inventory": [{"template": "lockpick", "quantity": 2}]}],
  "flags": {"met_harcombe": true, "accent_slipped": false},
  "quests": {"a_matched_pair": {"status": "active",
                                "objectives": {"enter_house": "done", "take_first_gun": "active"}}},
  "world": {"harcombe_gunroom": {"cabinet_open": true, "removed": ["wetherby_crane_no1"]}},
  "factions": {"doyle_firm": 10},
  "ledger": [{"id": "debt_001", "holder": "mr_doyle", "size": 2, "status": "open"}],
  "scheduled": [{"event": "collector_visit", "day": 15, "payload": "debt_001"}]
}
```

```python
import json
import os
import tempfile

CURRENT_VERSION = 7

def migrate_5_to_6(data: dict) -> dict:
    # Version 6 split the single reputation number into three worlds.
    old = data.pop("reputation", 0)
    data["respect"] = {"street": old, "establishment": 0, "country": 0}
    return data

def migrate_6_to_7(data: dict) -> dict:
    data.setdefault("ledger", [])
    return data

MIGRATIONS = {5: migrate_5_to_6, 6: migrate_6_to_7}

def load_save(path: str) -> dict:
    with open(path, encoding="utf-8") as handle:
        data = json.load(handle)
    version = data["meta"]["save_version"]
    if version > CURRENT_VERSION:
        raise ValueError("Save is from a newer version of the game")
    while version < CURRENT_VERSION:
        if version not in MIGRATIONS:
            raise ValueError(f"No migration from save version {version}")
        data = MIGRATIONS[version](data)
        version += 1
        data["meta"]["save_version"] = version
    return data

def write_save(path: str, data: dict) -> None:
    """Write to a temporary file, then replace, so a crash cannot leave half a save."""
    directory = os.path.dirname(path) or "."
    fd, tmp_path = tempfile.mkstemp(dir=directory, suffix=".tmp")
    with os.fdopen(fd, "w", encoding="utf-8") as handle:
        json.dump(data, handle)
        handle.flush()
        os.fsync(handle.fileno())
    os.replace(tmp_path, path)
```

### 13.3 Save policy

| Policy | Effect |
| --- | --- |
| **Save anywhere** | Player-friendly; enables save-scumming; state must be serialisable at any instant (hard mid-combat or mid-conversation) |
| **Save outside combat and conversation** | The common compromise |
| **Checkpoints / safe rooms** | Tension; simple state; frustrating if far apart |
| **Single rolling autosave** | Commits the player to choices; risky if a bug traps them |
| **Ironman option** | A mode, not the default |

**Autosave rules**: on area transition, before a point of no return, after a
major quest step, on a timer when safe. Keep at least three rotating
autosaves. Never autosave while the player is falling, dying, in combat, or
with a pending scripted event, or the autosave becomes a trap.

### 13.4 Edge cases and tests

| | |
| --- | --- |
| **Edge cases** | Corrupt or truncated file (keep a backup and validate on load); saves from removed content (drop unknown IDs with a log entry, do not crash); cloud sync conflicts; very large saves from accumulated world deltas (prune reset areas) |
| **Tests** | Round trip: save, load, save again, and compare the two files; keep a library of saves from every released version and load them all in automated tests; save and load at random moments during a bot playthrough and check the run still completes |

---

## 14. Difficulty

**Purpose.** Let different players have the experience intended.

### 14.1 Levers

| Lever | Effect | Note |
| --- | --- | --- |
| Enemy health and damage multipliers | Cheapest | Above about ×1.5 health, fights feel spongy, not harder |
| Player damage taken / healing | Similar | |
| Enemy AI quality | Better play, more abilities used | More interesting than numbers; more work |
| Enemy count and composition | Changes tactics | Needs per-encounter authoring |
| Resource scarcity | Fewer consumables, costlier rest | Changes pacing |
| Information | Hide odds, markers, enemy health | Changes the kind of thinking |
| Check difficulty | Higher targets for skill checks | Makes builds matter more |
| Permadeath, limited saves | Stakes | Optional modes |

Prefer several independent sliders (combat, checks, economy, stealth) to one
global setting. A player who loves the writing and dislikes the fights is a
common case.

### 14.2 Data

```json
{
  "story":    {"enemy_hp": 0.7, "enemy_damage": 0.6, "check_bonus": 2, "heat_gain": 0.75, "ai_choice_pool": 3},
  "standard": {"enemy_hp": 1.0, "enemy_damage": 1.0, "check_bonus": 0, "heat_gain": 1.0, "ai_choice_pool": 2},
  "hard":     {"enemy_hp": 1.2, "enemy_damage": 1.3, "check_bonus": -1, "heat_gain": 1.25, "ai_choice_pool": 1}
}
```

### 14.3 Dynamic adjustment

Quietly easing after repeated failure:

```python
def adjusted_enemy_damage(base_multiplier: float, deaths_at_this_encounter: int) -> float:
    """Ease by 5% per death after the second, to a floor of 75% of the setting."""
    relief = 0.05 * max(0, deaths_at_this_encounter - 2)
    return base_multiplier * max(0.75, 1.0 - relief)
```

Keep dynamic adjustment small, bounded, and off on the hardest setting. Many
players dislike it when they find out; consider offering an explicit "lower
the difficulty for this fight?" prompt instead.

### 14.4 Assist and accessibility options

Slower game speed; skip or auto-resolve minigames; aim assist; invulnerability
toggle; extended timers on timed choices; odds always shown; hold-to-press
alternatives; remappable controls; text size and contrast; subtitles with
speaker names; a glossary for dialect words (useful in a game built on
register). None of these harms anyone who leaves them off.

### 14.5 Tests

Run the simulator (section 16) at each setting and compare win rates; have a
deliberately weak build attempt the critical path on standard; check that no
setting makes a required skill check impossible.

---

## 15. Camera, controls and feel

An outline only. Each of these is a discipline in its own right.

| Mode | Camera | Controls | What makes it feel right |
| --- | --- | --- | --- |
| **Turn-based menu** | Fixed or cinematic cuts | Menu navigation; remember last choice | Fast animations with a speed-up option; snappy menus; clear turn order; impact effects on hits |
| **Tactical grid** | Free or rotatable overhead; snap to active unit | Cursor on tiles; confirm and undo for moves | Movement preview with path and cost; hit chance and cover shown before commit; undo until an attack |
| **Real-time with pause** | Overhead or over-shoulder, zoomable | Click to move and target; hotbar; pause key | Auto-pause options; queued orders visible; formation controls; a good log |
| **Action** | Third-person follow with lock-on | Direct, low latency | Input buffering (accept a press slightly early, about 0.1 to 0.2 s); generous timing windows; hit stop, screen shake and sound on impact; camera that never fights the player |
| **Dialogue** | Shot/reverse-shot or portraits | Choices on number keys and stick; skip and history | Text speed setting; a backlog; no accidental skips |
| **Stealth** | Wider field of view; lean or peek | Crouch toggle; contextual actions | Clear readable light and sound; consistent rules |
| **Text-first** | None | Click or key per choice | Readable type; pacing by paragraph; sound and small animations on outcomes |

Universal rules: respond to input within one frame even if the action takes
longer; never take control from the player without showing why; let every
unskippable thing be skipped the second time.

---

## 16. Tooling and a worked balance simulation

### 16.1 Tools to build early

| Tool | What it does | Why early |
| --- | --- | --- |
| **Debug console** | Commands: set flag, give item, set stat, teleport, start or complete quest, set time, set reputation, spawn enemy, kill target | Every tester and writer needs to reach any state in seconds |
| **State inspector** | Live view of flags, quests, modifiers on a stat, AI state, detection meters | Most RPG bugs are "why is this number that?" |
| **Jump-to-scene** | Start the game at any conversation or mission with a preset state | Writers can test their own scenes |
| **Content validator** | Static checks: dangling references, unreachable nodes, missing text keys, impossible checks | Runs on every build; catches most content bugs before play |
| **Combat simulator** | Headless fights by the thousand | Balance without playing |
| **Random walker** | A bot making random legal choices through dialogue and quests | Finds dead ends and crashes |
| **Economy model** | The spreadsheet in section 9.3, or a script | Finds inflation early |
| **Telemetry (optional)** | Logs where playtesters die, quit, and what they choose | Replaces guesswork; tell players what is collected |
| **Replay from seed** | Re-run a session from seed plus input log | Reproduces rare bugs |

A minimal console:

```python
COMMANDS = {}

def command(name: str):
    def register(func):
        COMMANDS[name] = func
        return func
    return register

@command("flag")
def cmd_flag(state, name: str, value: str = "true") -> str:
    state.flags[name] = value.lower() == "true"
    return f"{name} = {state.flags[name]}"

@command("give")
def cmd_give(state, item_id: str, quantity: str = "1") -> str:
    state.inventory.add(item_id, int(quantity))
    return f"added {quantity} x {item_id}"

@command("quest")
def cmd_quest(state, quest_id: str, status: str) -> str:
    state.quest_progress(quest_id)["status"] = status
    return f"{quest_id} -> {status}"

def run_command(state, line: str) -> str:
    name, *args = line.split()
    if name not in COMMANDS:
        return f"unknown command: {name}"
    try:
        return COMMANDS[name](state, *args)
    except (TypeError, ValueError, KeyError) as err:
        return f"error: {err}"
```

Strip or lock the console in release builds, or accept that players will use
it.

### 16.2 A worked balance simulation

Question: is a street-level enemy a fair fight for a starting character, and
what does an elite do to them?

```python
import random
import statistics

def mitigate(damage: float, armour: float, k: float = 50.0) -> float:
    """Percentage armour: each point is worth less than the last."""
    return damage * (1.0 - armour / (armour + k))

def duel(hero: dict, foe: dict, rng: random.Random) -> tuple[bool, int, float]:
    """Fight to the finish. Returns (hero won, rounds, hero hp left as a fraction)."""
    hero_hp, foe_hp, rounds = hero["hp"], foe["hp"], 0
    while hero_hp > 0 and foe_hp > 0:
        rounds += 1
        for attacker, defender in ((hero, foe), (foe, hero)):
            if rng.random() < attacker["hit"]:
                dmg = rng.uniform(*attacker["dmg"])
                if rng.random() < attacker["crit"]:
                    dmg *= 1.5
                dmg = mitigate(dmg, defender["armour"])
                if defender is foe:
                    foe_hp -= dmg
                else:
                    hero_hp -= dmg
            if foe_hp <= 0:
                break
    return foe_hp <= 0, rounds, max(hero_hp, 0) / hero["hp"]

def report(hero: dict, foe: dict, runs: int = 10_000, seed: int = 1) -> dict:
    rng = random.Random(seed)
    results = [duel(hero, foe, rng) for _ in range(runs)]
    wins = [r for r in results if r[0]]
    return {
        "win_rate": round(len(wins) / runs, 3),
        "median_rounds": statistics.median(r[1] for r in results),
        "hp_left_when_winning": round(statistics.mean(r[2] for r in wins), 2) if wins else 0.0,
    }

HERO = {"hp": 120, "hit": 0.80, "crit": 0.10, "dmg": (14, 22), "armour": 20}
BOUNCER = {"hp": 90, "hit": 0.70, "crit": 0.05, "dmg": (10, 16), "armour": 10}
ENFORCER = {"hp": 160, "hit": 0.75, "crit": 0.10, "dmg": (16, 24), "armour": 30}

if __name__ == "__main__":
    print("bouncer ", report(HERO, BOUNCER))
    print("enforcer", report(HERO, ENFORCER))
    print("enforcer, hero armour 40", report({**HERO, "armour": 40}, ENFORCER))
```

Output from running this script (10,000 fights each, seed 1):

| Match-up | Win rate | Median rounds | Health left when winning |
| --- | --- | --- | --- |
| Hero v. bouncer | 100% | 8 | 62% |
| Hero v. enforcer | 3.4% | 11 | 11% |
| Hero (armour 40) v. enforcer | 20.3% | 14 | 12% |

**Reading it.**

- The bouncer is safe but costly: winning every time while losing about 38% of
  health means **two bouncers in a row without healing is a real threat**, and
  three is lethal. That sets the encounter budget and the healing economy.
- Eight rounds is long for a basic enemy. If the target is 4 to 5, cut bouncer
  health to about 55 or raise hero damage.
- The enforcer is a wall for a lone starting character, as intended for an
  elite: the answer should be a crew, a plan, or not fighting.
- Doubling armour from 20 to 40 lifts the win rate from 3% to 20%. That
  measures what an armour upgrade is worth against this enemy, and tells you
  how to price it.

Extend the same script to parties, abilities and status effects, and run it in
automated tests with assertions such as "a level-3 party beats the standard
level-3 encounter 85 to 95% of the time with 40 to 70% health left". When a
data change breaks an assertion, the build fails, and balance regressions are
caught the day they happen.

**Limits.** A simulation with simple policies ("always attack") understates
what a clever player does and overstates what a careless one does. Use it for
orders of magnitude and regressions; use playtests for feel.

---

## 17. Classic bugs and exploits

| Problem | Cause | Prevention |
| --- | --- | --- |
| **Vendor loop**: buy and resell at a profit | Sell price can exceed buy price through skills, reputation or regional prices | Clamp sell below buy for every vendor pair; automated cycle search (section 9.4) |
| **Crafting money machine** | Product worth more than ingredients, unlimited supply | Value products at or below inputs; limit stock; diminishing sale price |
| **Item duplication** | Two operations on one stack in one frame; drop during save; trade interrupted | One authoritative inventory transaction at a time; item-count invariant tests |
| **Stat overflow or underflow** | Unbounded stacking; integer wrap; negative percentages | Caps; clamp after every pipeline stage; integers for money |
| **Infinite buff stacking** | Reapplying an effect adds a new instance | Explicit stacking policy per effect (section 3.7) |
| **Permanent temporary buff** | Buff captured in a snapshot (saved, or baked into a summoned ally) | Never save final values; recompute on load |
| **Save-scumming checks** | Random result rerolled on reload | Seeded results; fail forward; lock retries |
| **Sequence break softlock** | Player does step 3 before step 1; a required NPC is dead or a door locked for ever | State-based completion conditions; essential NPCs protected or replaceable; a softlock audit of every gate |
| **Quest item lost** | Sold, dropped, stolen, destroyed | Undroppable flag; or a recovery route |
| **Out-of-bounds** | Geometry gaps; movement abilities | Kill planes and return-to-safe-point; bot exploration |
| **Stuck in conversation or combat** | Node with no exit; combat that cannot end (unreachable or invulnerable enemy) | Static dialogue validation; a combat timeout that ends unreachable fights |
| **Kiting and cheese spots** | Enemies cannot path to the player | Leash with full heal on reset; ranged fallback attacks |
| **Stun-lock** | Chained hard control | Diminishing returns and brief immunity |
| **XP farming** | Respawning enemies or repeatable checks grant full reward | Level-gap scaling; one-time rewards for checks; diminishing returns |
| **Pickpocket or steal-back loop** | Sell an item, steal it back, repeat | Mark sold goods; vendors hold stock in a non-stealable store |
| **Reputation laundering** | Cheap repeatable deed raises standing after serious crimes | Caps per deed type; floors after major betrayals |
| **Schedule deadlock** | Quest giver asleep, travelling, or dead at the needed time | Wake-on-interact; quest-critical availability rule |
| **Companion blocks a doorway** | Collision with party members | Swap places on push; no collision out of combat |
| **Autosave trap** | Autosave at one hit point, mid-fall, or after an unwinnable choice | Autosave only in safe states; keep several rotating slots |
| **Save incompatibility after a patch** | Changed IDs or structure | Stable IDs; version field; migrations; a library of old saves in tests |
| **Timer tied to frame rate** | Logic in per-frame updates | Fixed timestep for simulation |
| **Localisation breakage** | Concatenated strings; text overflowing UI | Whole-line keys with placeholders; pseudo-localisation test with long strings |
| **Condition typo silently false** | Misspelt flag names evaluate as unset | Declare all flags; validator fails the build on unknown names |
| **Minigame skip by menu** | Opening a menu pauses the timer but not input | Define what pause freezes; test each minigame with every menu |
| **Difficulty spike from scaling** | Enemies scale faster than a non-combat build | Scale to combat capability, not level; simulate weak builds |

---

## A short order of work

If building these for the caper game in file 05, a sensible order is:

1. Stats and the check function (sections 1 and 2).
2. Dialogue interpreter with conditions, effects and the Tongues gate (section 5).
3. Flags, quest objects and the journal (section 6).
4. Save and load (section 13). Do this before there is much state.
5. Debug console and content validator (section 16).
6. Reputation, heat and the ledger (sections 4.3 and 7).
7. A loadout inventory (section 8).
8. Only then, if the design needs it: a combat mode (section 3), a stealth
   layer (section 4), an economy beyond abstract Wedge (section 9).

Each step should end with something playable.
