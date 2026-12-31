"""Two design rules that can be checked by a program (docs/DESIGN.md §3, §16), for the spells for sale:

- No spell may be a worse copy of another one: same effects, no better in any number,
  and no cheaper.
- No spell may cost more than 1 magicka above the same spell made at a spellmaker.

The first rule also holds for scrolls, compared by gold. Scrolls must also follow the conventions of
the spells and of VARI's potions (docs/DESIGN.md §16.6): a strength those use, the damage
personalities, and instant restoring.

`tools/sync_spells.py` runs them on every build of ESC.json, because they need the effect
base costs from the master files. A deliberate exception goes in the lists below, with a reason.
"""

from __future__ import annotations

from gen_npc_spell_data import APPLIED_ONCE, HARDCODED_FLAGS, NO_DURATION, NO_MAGNITUDE, TES3CONV_ALIASES

# spell ID -> why it may cost more than its homemade version
DEARER_THAN_HOMEMADE: dict[str, str] = {
    **{i: "5,000 gold on purpose: buying it unlocks Absorb Health for spellmaking (decision 45)"
       for i in ("absorb health", "absorb health [ranged]", "esc_blood_tithe", "righteousness")},
    **{i: "5,000 gold on purpose: buying it unlocks Paralyze for spellmaking (decision 47)" for i in ("paralysis", "medusa's gaze")},
    "sp_rangedheal": "Healing Word: 20 is the price in the plan that Remmy approved, a round number (vanilla: 19)",
}
# (worse spell ID, better spell ID) -> why it may stay
WORSE_COPIES: dict[tuple[str, str], str] = {
    ("esc_blood_tithe", "absorb health"): "all four Absorb Health spells cost the same on purpose (decision 45)",
    ("paralysis", "medusa's gaze"): "both Paralyze spells cost the same on purpose (decision 47)",
}

# scrolls outside the comparison: a test copy that is not in the game, and quest items
SCROLLS_LEFT_ALONE = {"sc_chappy_sniper_test", "sc_hiddenkiller", "sc_chridittepanacea"}

# A scroll is up to this much stronger than a spell for sale (Remmy: 10 to 25%). Some only match their spell.
SCROLL_BONUS = 1.25
# (scroll ID, effect) -> why its strength may be anything else
GREY_RED_BLACK = ("weakness", "mind", "despair", "sloth", "scorn", "fate")
OWN_STRENGTH: dict[tuple[str, str], str] = {
    **{(i, e): "restoring has its own numbers: a whole use for the gold" for i, e in (
        ("sc_vitality", "RestoreHealth"),
        ("sc_restoration", "RestoreHealth"), ("sc_restoration", "RestoreMagicka"), ("sc_argentglow", "RestoreFatigue"), ("sc_argentglow", "RestoreMagicka"),
        ("sc_bloodfire", "RestoreFatigue"), ("sc_vigor", "RestoreFatigue"), ("sc_manarape", "AbsorbMagicka"),
        ("sc_toususabidingbeast", "RestoreHealth"), ("sc_purityofbody", "RestoreHealth"), ("sc_warriorsblessing", "RestoreFatigue"))},
    **{(i, e): "vanilla's strength" for i, e in (
        ("sc_golnaraseyemaze", "Chameleon"), ("sc_tranasasspelltrap", "Reflect"), ("sc_tranasasspellmire", "SpellAbsorption"),
        ("sc_ekashslocksplitter", "Open"), ("sc_windform", "Levitate"), ("sc_drathissoulrot", "DamageAttribute"),
        ("sc_reddeath", "AbsorbHealth"))},
    **{(i, e): "exceptional, and priced for it" for i, e in (
        ("sc_windwalker", "Levitate"), ("sc_ninthbarrier", "Shield"),
        ("sc_ninthbarrier", "ResistFire"), ("sc_ninthbarrier", "ResistFrost"), ("sc_ninthbarrier", "ResistShock"),
        ("sc_greaterdomination", "CommandCreature"), ("sc_greaterdomination", "CommandHumanoid"),
        ("sc_supremedomination", "CommandCreature"), ("sc_supremedomination", "CommandHumanoid"))},
    **{(i, e): "far above the spell, but only for one fight: a nerfed spell doesn't mean a nerfed scroll (Remmy)" for i, e in (
        ("sc_savagemight", "FortifyAttribute"), ("sc_dawnsprite", "FortifyAttribute"), ("sc_insight", "FortifyAttribute"),
        ("sc_oathfast", "FortifyAttribute"), ("sc_heartwise", "FortifyAttribute"), ("sc_mageweal", "FortifyMagicka"),
        ("sc_tranasasspelltwist", "Reflect"), ("sc_tranasasspelltwist", "SpellAbsorption"))},
    **{(i, e): "Remmy, 2026-12-31: 200% for half the time" for i, e in (
        ("sc_flamebane", "WeaknessToFire"), ("sc_frostbane", "WeaknessToFrost"), ("sc_shockbane", "WeaknessToShock"))},
    **{("sc_black" + i, "DamageAttribute"): "5 is a scratch; a scroll has one try" for i in GREY_RED_BLACK},
    ("sc_dedresmasterfuleye", "CalmCreature"): "85 like the other mind effects; calming a pack must work",
    ("sc_tevilspeace", "CalmHumanoid"): "85 like the other mind effects",
    ("sc_tevilspeace", "CalmCreature"): "85 like the other mind effects",
    ("sc_greydeath", "DrainHealth"): "the finisher: it kills whoever has 60 health or less",
    ("sc_vaerminaspromise", "Charm"): "twice the spell: Charm also gives better prices",
    ("sc_gamblersprayer", "FortifyAttribute"): "the gamble",
    ("sc_galmsesseal", "Lock"): "Remmy, 2026-12-31: weaker than the spell, and cheap",
    ("sc_ondusisunhinging", "Open"): "Remmy, 2026-12-31: weaker than the spell and cheap, because it is common in loot",
    ("sc_windform", "SlowFall"): "a safe landing after 10 s of flight",
    ("sc_greyfate", "DrainAttribute"): "nobody sells Drain Luck; 25% above the enemies' spell (40)",
    **{(i, "FortifyAttackBonus"): "no spell for sale raises attack" for i in ("sc_warriorsblessing", "sc_bloodfire", "sc_telvinscourage")},
    **{("sc_grey" + i, "DrainFatigue"): "only a small bonus" for i in GREY_RED_BLACK},
}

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


def check_scroll_conventions(scrolls: list[dict], sold: list[dict]) -> list[str]:
    """Do the scrolls follow the spells? scrolls: as in check_scrolls, plus "special" (left alone)."""
    steps: dict[object, set[float]] = {}  # the average strengths of the spells for sale

    def key(e: dict) -> object:  # each attribute has its own ladder
        return (e["magic_effect"], e["attribute"]) if e["magic_effect"].endswith("Attribute") else e["magic_effect"]

    def average(e: dict) -> float:
        return (e["min_magnitude"] + e["max_magnitude"]) / 2

    for spell in sold:
        for e in spell["effects"]:
            steps.setdefault(key(e), set()).add(average(e))

    errors, used = [], set()
    for s in scrolls:
        if s["special"]:
            continue
        for e in s["effects"]:
            effect, low, high, seconds = e["magic_effect"], e["min_magnitude"], e["max_magnitude"], e["duration"]
            where = f"{s['name']}: {effect}"
            if effect in ("FireDamage", "FrostDamage", "ShockDamage"):
                continue  # the hit is vanilla's; its second effect is checked below
            if effect == "Poison" and not (1 <= low <= high <= 3 and seconds >= 30):
                errors.append(f"{where} must be 1-3 for 30 s or more")
            if effect in ("DamageHealth", "DamageFatigue", "DamageMagicka", "DamageAttribute", "AbsorbHealth",
                          "AbsorbMagicka") and seconds > 1:
                errors.append(f"{where} must be instant")
            if effect in ("RestoreHealth", "RestoreMagicka", "RestoreFatigue") and 1 < seconds < 60 and s["id"] != "sc_healing":  # Remmy: 3 s
                errors.append(f"{where} must be instant, or regeneration")
            if flags_of(e) & NO_MAGNITUDE or any(step <= average(e) <= step * SCROLL_BONUS for step in steps.get(key(e), ())):
                continue
            used.add((s["id"], effect))
            if (s["id"], effect) not in OWN_STRENGTH:
                known = ", ".join(f"{x:g}" for x in sorted(steps.get(key(e), ())))
                errors.append(f"{where} {low}-{high} isn't up to 25% above a spell for sale ({known or 'none'})")
        for effect, part, wait in (("FireDamage", 0.20, 5), ("FrostDamage", 0.10, 3)):
            hits = [e for e in s["effects"] if e["magic_effect"] == effect]
            if not hits:
                continue
            hit = hits[0]
            want = tuple(max(1, round(hit[k] * max(1, hit["duration"]) * part / wait))
                         for k in ("min_magnitude", "max_magnitude"))
            if len(hits) != 2 or hits[1]["duration"] != wait or hits[1]["area"] != hit["area"] or want != (
                    hits[1]["min_magnitude"], hits[1]["max_magnitude"]):
                errors.append(f"{s['name']}: {effect} needs a second effect of {want[0]}-{want[1]} for {wait} s")
    errors += [f"balance_checks.py: {x!r} is no longer an exception" for x in sorted(set(OWN_STRENGTH) - used)]
    return errors


def check(spells: list[dict], base_costs: dict[str, float], worse_copies: dict[tuple[str, str], str] = WORSE_COPIES,
          dearer: dict[str, str] = DEARER_THAN_HOMEMADE) -> list[str]:
    """spells: the Spell records of the spells for sale; worse_copies and dearer: the exceptions. Returns the broken rules."""
    errors = []
    used_dearer, used_worse = set(), set()
    for s in spells:
        sid, cost = s["id"].lower(), s["data"]["cost"]
        homemade = homemade_cost(s["effects"], base_costs)
        if cost > homemade + 1:
            used_dearer.add(sid)
            if sid not in dearer:
                errors.append(f"{s['id']!r} ({s['name']}) costs {cost}, but {homemade} at a spellmaker")
        for other in spells:
            if other is s or other["data"]["cost"] > cost:
                continue
            if all(any(covers(x, y) for x in other["effects"]) for y in s["effects"]):
                pair = (sid, other["id"].lower())
                used_worse.add(pair)
                if pair not in worse_copies:
                    errors.append(f"{s['id']!r} ({s['name']}, {cost}) is a worse copy of "
                                  f"{other['id']!r} ({other['name']}, {other['data']['cost']})")
    errors += [f"balance_checks.py: {x!r} is no longer an exception" for x in
               sorted(set(dearer) - used_dearer) + sorted(set(worse_copies) - used_worse)]
    return errors
