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
    "medusa's gaze": "Remmy set 40; homemade costs less since vanilla's base costs are back (decision 45)",
    "sp_rangedheal": "Healing Word: 20 is the price in the plan that Remmy approved, a round number (vanilla: 19)",
}
# (worse spell ID, better spell ID) -> why it may stay
WORSE_COPIES: dict[tuple[str, str], str] = {
    ("esc_blood_tithe", "absorb health"): "all four Absorb Health spells cost the same on purpose (decision 45)",
}

# scrolls outside the comparison: a test copy that is not in the game, and quest items
SCROLLS_LEFT_ALONE = {"sc_chappy_sniper_test", "sc_hiddenkiller", "sc_chridittepanacea"}

# The strengths of VARI's potions, where they add a step to those of the spells for sale.
VARI_STEPS = {
    ("FortifyAttribute", "Speed"): (10, 20, 30, 40, 50), ("FortifyAttribute", "Endurance"): (10, 20, 30, 40, 50),
    **{("FortifyAttribute", a): (5, 10, 20, 30, 40)
       for a in ("Strength", "Agility", "Intelligence", "Willpower", "Personality", "Luck")},
    "FortifyMagicka": (25, 50, 100, 150, 200), "Feather": (50, 100, 200, 250), "SwiftSwim": (20, 40, 80, 100),
    "Light": (10, 20, 30, 40, 50), "NightEye": (5, 10, 20, 30, 40), "Jump": (1, 5, 10, 15, 20),
    "Chameleon": (5, 10, 20, 30, 40), "Levitate": (10, 20, 30, 40, 50), "RestoreHealth": (1, 2),
    "Reflect": (5, 10, 20, 30, 40), "SpellAbsorption": (5, 10, 20, 30, 40), "SlowFall": (10,),
    "FortifyAttackBonus": (25,),
}
# (scroll ID, effect) -> why its strength may differ from every spell and potion
OWN_STRENGTH: dict[tuple[str, str], str] = {
    **{(i, e): "restoring has its own numbers: a whole use for the gold" for i, e in (
        ("sc_healing", "RestoreHealth"), ("sc_purityofbody", "RestoreHealth"), ("sc_purityofbody", "RestoreFatigue"),
        ("sc_restoration", "RestoreMagicka"), ("sc_argentglow", "RestoreFatigue"), ("sc_argentglow", "RestoreMagicka"),
        ("sc_bloodfire", "RestoreFatigue"), ("sc_vigor", "RestoreFatigue"), ("sc_manarape", "AbsorbMagicka"))},
    **{(i, e): "vanilla's strength" for i, e in (
        ("sc_warriorsblessing", "RestoreHealth"), ("sc_warriorsblessing", "RestoreFatigue"),
        ("sc_warriorsblessing", "FortifyAttackBonus"), ("sc_golnaraseyemaze", "Chameleon"),
        ("sc_tranasasspelltrap", "Reflect"), ("sc_tranasasspellmire", "SpellAbsorption"),
        ("sc_ondusisunhinging", "Open"), ("sc_ekashslocksplitter", "Open"), ("sc_windform", "Levitate"),
        ("sc_drathissoulrot", "DamageAttribute"), ("sc_blackdeath", "DamageHealth"), ("sc_reddeath", "AbsorbHealth"))},
    **{(i, e): "exceptional, and priced for it" for i, e in (
        ("sc_windwalker", "Levitate"), ("sc_ninthbarrier", "Shield"),
        ("sc_ninthbarrier", "ResistFire"), ("sc_ninthbarrier", "ResistFrost"), ("sc_ninthbarrier", "ResistShock"),
        ("sc_greaterdomination", "CommandCreature"), ("sc_greaterdomination", "CommandHumanoid"),
        ("sc_supremedomination", "CommandCreature"), ("sc_supremedomination", "CommandHumanoid"))},
    **{("sc_black" + i, "DamageAttribute"): "5 is a scratch; a scroll has one try"
       for i in ("weakness", "mind", "despair", "sloth", "scorn", "fate")},
    **{("sc_red" + i, "AbsorbHealth"): "a small bonus" for i in ("weakness", "mind", "despair", "sloth", "scorn", "fate")},
    ("sc_dedresmasterfuleye", "CalmCreature"): "85 like the other mind effects; calming a pack must work",
    ("sc_tevilspeace", "CalmHumanoid"): "85 like the other mind effects",
    ("sc_tevilspeace", "CalmCreature"): "85 like the other mind effects",
    ("sc_greydeath", "DrainHealth"): "the finisher: it kills whoever has 60 health or less",
    ("sc_vaerminaspromise", "Charm"): "the step above the spells' 10 and 20",
    ("sc_gamblersprayer", "FortifyAttribute"): "the gamble",
    ("sc_bloodfire", "FortifyAttackBonus"): "a small bonus",
    ("sc_galmsesseal", "Lock"): "a door that stays shut",
    **{(i, e): "the strength before decision 37: a scroll works once, a spell all day" for i, e in (
        ("sc_selisfieryward", "FireShield"), ("sc_radiyasicymask", "FrostShield"), ("sc_stormward", "LightningShield"),
        ("sc_salensvivication", "ResistPoison"))},
    **{("sc_grey" + i, "DrainFatigue"): "the strength before decision 40: here it is only a small bonus"
       for i in ("weakness", "mind", "despair", "sloth", "scorn", "fate")},
    ("sc_drathissoulrot", "Poison"): "3 per second, from before the poison rule for spells (decision 27); scrolls kept theirs",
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
    steps: dict[object, set[tuple[int, int]]] = {}

    def key(e: dict) -> object:  # each fortified attribute has its own ladder; harm shares one
        return (e["magic_effect"], e["attribute"]) if e["magic_effect"] == "FortifyAttribute" else e["magic_effect"]

    for spell in sold:
        for e in spell["effects"]:
            steps.setdefault(key(e), set()).add((e["min_magnitude"], e["max_magnitude"]))
    for k, values in VARI_STEPS.items():
        steps.setdefault(k, set()).update((v, v) for v in values)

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
            if effect in ("RestoreHealth", "RestoreMagicka", "RestoreFatigue") and 1 < seconds < 60:
                errors.append(f"{where} must be instant, or regeneration")
            if flags_of(e) & NO_MAGNITUDE or (low, high) in steps.get(key(e), ()):
                continue
            used.add((s["id"], effect))
            if (s["id"], effect) not in OWN_STRENGTH:
                known = sorted(steps.get(key(e), ()))
                errors.append(f"{where} {low}-{high} is no strength of a spell or potion {known}")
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
