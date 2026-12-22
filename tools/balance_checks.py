"""Two design rules that can be checked by a program (docs/DESIGN.md §3, §16), for the spells for sale:

- No spell may be a worse copy of another one: same effects, no better in any number,
  and no cheaper.
- No spell may cost more than 1 magicka above the same spell made at a spellmaker.

The first rule also holds for scrolls, compared by gold.

`tools/sync_spells.py` runs them on every build of ESC.json, because they need the effect
base costs from the master files. A deliberate exception goes in the lists below, with a reason.
"""

from __future__ import annotations

from gen_npc_spell_data import APPLIED_ONCE, HARDCODED_FLAGS, NO_DURATION, NO_MAGNITUDE, TES3CONV_ALIASES

# spell ID -> why it may cost more than its homemade version
DEARER_THAN_HOMEMADE: dict[str, str] = {}
# (worse spell ID, better spell ID) -> why it may stay
WORSE_COPIES: dict[tuple[str, str], str] = {}

# scrolls outside the comparison: a test copy that is not in the game, and quest items
SCROLLS_LEFT_ALONE = {"sc_chappy_sniper_test", "sc_hiddenkiller", "sc_chridittepanacea"}

REACH = {"OnSelf": 0, "OnTouch": 1, "OnTarget": 2}


def flags_of(effect: dict) -> int:
    key = effect["magic_effect"].lower()
    return HARDCODED_FLAGS[TES3CONV_ALIASES.get(key, key)]


def homemade_cost(effects: list[dict], base_costs: dict[str, float]) -> int:
    """Magicka cost of these effects at a spellmaker (OpenMW 0.51, spellcreationdialog.cpp)."""
    total = 0.0
    for e in effects:
        flags = flags_of(e)
        low = 1 if flags & NO_MAGNITUDE else max(1, e["min_magnitude"])
        high = 1 if flags & NO_MAGNITUDE else max(1, e["max_magnitude"])
        duration = 1 if flags & NO_DURATION else e["duration"]
        if not flags & APPLIED_ONCE:
            duration = max(1, duration)
        base = base_costs[e["magic_effect"]]
        cost = 0.5 * (low + high) * 0.1 * base * (1 + duration) + 0.05 * max(1, e["area"]) * base
        total += max(1.0, cost * 0.5)
        if e["range"] == "OnTarget":
            total *= 1.5
    return int(total)


def covers(a: dict, b: dict) -> bool:
    """True if effect a is at least as good as effect b in every number."""
    if any(a[k] != b[k] for k in ("magic_effect", "skill", "attribute")):
        return False
    if (a["range"] == "OnSelf") != (b["range"] == "OnSelf") or REACH[a["range"]] < REACH[b["range"]]:
        return False
    flags = flags_of(a)
    if not flags & NO_DURATION and max(1, a["duration"]) < max(1, b["duration"]):
        return False
    if not flags & NO_MAGNITUDE and (
        a["min_magnitude"] < b["min_magnitude"] or a["max_magnitude"] < b["max_magnitude"]
    ):
        return False
    return a["area"] >= b["area"]


def check_scrolls(scrolls: list[dict]) -> list[str]:
    """scrolls: id, name, gold and effects of every scroll. Returns the scrolls that are a worse copy of another."""
    errors = []
    for s in scrolls:
        for other in scrolls:
            if other is s or other["gold"] > s["gold"] or s["id"] in SCROLLS_LEFT_ALONE or other["id"] in SCROLLS_LEFT_ALONE:
                continue
            if all(any(covers(x, y) for x in other["effects"]) for y in s["effects"]):
                errors.append(f"{s['name']} ({s['gold']} gold) is a worse copy of {other['name']} ({other['gold']} gold)")
    return errors


def check(spells: list[dict], base_costs: dict[str, float]) -> list[str]:
    """spells: the Spell records of the spells for sale. Returns the broken rules."""
    errors = []
    used_dearer, used_worse = set(), set()
    for s in spells:
        sid, cost = s["id"].lower(), s["data"]["cost"]
        homemade = homemade_cost(s["effects"], base_costs)
        if cost > homemade + 1:
            used_dearer.add(sid)
            if sid not in DEARER_THAN_HOMEMADE:
                errors.append(f"{s['id']!r} ({s['name']}) costs {cost}, but {homemade} at a spellmaker")
        for other in spells:
            if other is s or other["data"]["cost"] > cost:
                continue
            if all(any(covers(x, y) for x in other["effects"]) for y in s["effects"]):
                pair = (sid, other["id"].lower())
                used_worse.add(pair)
                if pair not in WORSE_COPIES:
                    errors.append(f"{s['id']!r} ({s['name']}, {cost}) is a worse copy of "
                                  f"{other['id']!r} ({other['name']}, {other['data']['cost']})")
    errors += [f"balance_checks.py: {x!r} is no longer an exception" for x in
               sorted(set(DEARER_THAN_HOMEMADE) - used_dearer) + sorted(set(WORSE_COPIES) - used_worse)]
    return errors
