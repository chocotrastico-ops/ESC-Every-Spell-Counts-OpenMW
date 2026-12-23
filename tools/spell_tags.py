"""The tag in front of every name, like [DFiA1] (docs/DESIGN.md §8), and the check that it is true.

A tag is school + function + target + reach + tier, and every part starts with a capital:
- school: one letter; function: one letter, or two if another function of the school starts with the same
  one (Fi and Fr; Da, Di and Dr) or if it is a T, which means touch (Tu, Te);
- target: what the function works on, if it can work on several things: [RRH] restores Health, [RRF] Fatigue;
- reach: T is touch, A is an area. No T means not touch: ranged, or on yourself. R is only written
  for an effect that you would expect on yourself (a cure, Dispel) and that is ranged;
- tier: a digit, ~ for a variant, nothing if there is only one. ! marks a curse that only enemies cast.
The whole tag except the tier follows from the effects, so the build can check it.
"""

from __future__ import annotations

import re

SCHOOLS = {"A": "Alteration", "C": "Conjuration", "D": "Destruction",
           "I": "Illusion", "M": "Mysticism", "R": "Restoration"}
# (school letter, function code) -> what it means, and the effects it covers (a FAMILY covers all that start with it)
FAMILIES = {"Bound", "Command", "Summon", "Disintegrate", "Drain", "Weakness", "Calm", "Frenzy", "Rally", "Detect",
            "Cure", "Fortify", "Resist"}
FUNCTIONS: dict[tuple[str, str], tuple[str, tuple[str, ...]]] = {
    ("A", "B"): ("Burden", ("Burden",)),
    ("A", "F"): ("Feather", ("Feather",)),
    ("A", "J"): ("Jump", ("Jump",)),
    ("A", "Le"): ("Levitate", ("Levitate",)),
    ("A", "Lo"): ("Lock", ("Lock",)),
    ("A", "O"): ("Open", ("Open",)),
    ("A", "Sh"): ("Shield", ("Shield", "FireShield", "FrostShield", "LightningShield")),
    ("A", "Sl"): ("Slowfall", ("SlowFall",)),
    ("A", "Sw"): ("Swift Swim", ("SwiftSwim",)),
    ("A", "Wb"): ("Water Breathing", ("WaterBreathing",)),
    ("A", "Ww"): ("Water Walking", ("WaterWalking",)),
    ("C", "B"): ("Bound gear", ("Bound",)),
    ("C", "C"): ("Command", ("Command",)),
    ("C", "S"): ("Summon", ("Summon",)),
    ("C", "Tu"): ("Turn Undead", ("TurnUndead",)),
    ("D", "Da"): ("Damage: gone until restored", ("DamageHealth", "DamageFatigue", "DamageMagicka", "DamageAttribute")),
    ("D", "Di"): ("Disintegrate", ("Disintegrate",)),
    ("D", "Dr"): ("Drain: comes back by itself", ("Drain",)),
    ("D", "Fi"): ("Fire", ("FireDamage",)),
    ("D", "Fr"): ("Frost", ("FrostDamage",)),
    ("D", "Po"): ("Poison", ("Poison",)),
    ("D", "S"): ("Shock", ("ShockDamage",)),
    ("D", "W"): ("Weakness", ("Weakness",)),
    ("I", "B"): ("Blind", ("Blind",)),
    ("I", "Ca"): ("Calm", ("Calm",)),
    ("I", "Ch"): ("Chameleon", ("Chameleon",)),
    ("I", "Cm"): ("Charm", ("Charm",)),
    ("I", "Dm"): ("Demoralize", ("DemoralizeCreature", "DemoralizeHumanoid")),
    ("I", "F"): ("Frenzy", ("Frenzy",)),
    ("I", "I"): ("Invisibility", ("Invisibility",)),
    ("I", "L"): ("Light", ("Light",)),
    ("I", "N"): ("Night-Eye", ("NightEye",)),
    ("I", "P"): ("Paralyze", ("Paralyze",)),
    ("I", "R"): ("Rally", ("Rally",)),
    ("I", "Sa"): ("Sanctuary", ("Sanctuary",)),
    ("I", "Si"): ("Silence", ("Silence",)),
    ("I", "So"): ("Sound", ("Sound",)),
    ("M", "A"): ("Absorb", ("AbsorbHealth", "AbsorbFatigue", "AbsorbMagicka", "AbsorbAttribute", "AbsorbSkill")),
    ("M", "De"): ("Detect", ("Detect",)),
    ("M", "Di"): ("Dispel", ("Dispel",)),
    ("M", "Dm"): ("Demoralize", ("DemoralizeHumanoid", "DemoralizeCreature")),
    ("M", "I"): ("Intervention", ("DivineIntervention", "AlmsiviIntervention")),
    ("M", "M"): ("Mark", ("Mark",)),
    ("M", "Rf"): ("Reflect", ("Reflect",)),
    ("M", "Rc"): ("Recall", ("Recall",)),
    ("M", "So"): ("Soul Trap", ("SoulTrap",)),
    ("M", "Sa"): ("Spell Absorption", ("SpellAbsorption",)),
    ("M", "Te"): ("Telekinesis", ("Telekinesis",)),
    ("R", "C"): ("Cure", ("Cure",)),
    ("R", "F"): ("Fortify", ("Fortify",)),
    ("R", "R"): ("Restore", ("RestoreHealth", "RestoreFatigue", "RestoreMagicka", "RestoreAttribute", "RestoreSkill")),
    ("R", "Rs"): ("Resist", ("Resist",)),
}
# What a function works on: target letters -> meaning, in the order they are written.
ATTRIBUTES = {"Strength": "Str", "Intelligence": "Int", "Willpower": "Wil", "Agility": "Agi", "Speed": "Spd",
              "Endurance": "End", "Personality": "Per", "Luck": "Luc"}
TARGETS = {
    "H": "Health", "F": "Fatigue", "M": "Magicka", "Fi": "Fire", "Fr": "Frost", "S": "Shock", "Po": "Poison",
    "Pa": "Paralysis", "D": "Common Disease", "B": "Blight", "C": "Corprus", "Ar": "Armor", "We": "Weapon",
    "Hu": "Humanoid", "Cr": "Creature", "K": "Key", "E": "Enchantment",
    "Pro": "Proficiency (skills)",  # only in patches: Restore and Absorb; "Skl" would land among the Resists
}
MANY = "Atr"  # several attributes; also Restore, where the name says which one
# Effects whose target isn't simply the end of their ID.
TARGET_OF = {
    "Shield": "", "LightningShield": "S", "FireShield": "Fi", "FrostShield": "Fr", "DetectAnimal": "Cr",
    "CureParalyzation": "Pa", "FortifyAttackBonus": "", "RestoreSkill": "Pro", "AbsorbSkill": "Pro",
    **{f"Bound{x}": "Ar" for x in ("Boots", "Cuirass", "Gloves", "Helm", "Shield")},
    **{f"Bound{x}": "We" for x in ("BattleAxe", "Dagger", "Longbow", "Longsword", "Mace", "Spear")},
}
# The functions that work on one thing only, or on something the name always says (a summon, an Intervention).
WITH_TARGET = {("A", "Sh"), ("C", "B"), ("C", "C"), ("D", "Da"), ("D", "Di"), ("D", "Dr"), ("D", "W"),
               ("I", "Ca"), ("I", "Dm"), ("I", "F"), ("I", "R"), ("M", "A"), ("M", "De"), ("M", "Dm"),
               ("R", "C"), ("R", "F"), ("R", "R"), ("R", "Rs")}
# Effects you expect on yourself: a ranged one gets an R.
USUALLY_SELF = ("Cure", "Restore", "Fortify", "Resist", "Dispel")

TAG = re.compile(r"\[([ACDIMR])([A-Z][A-Za-z]*)([1-9~]?)(!?)\] (\S.*)")


def covers(code: tuple[str, str], effect: dict) -> bool:
    kind = effect["magic_effect"]
    return any(kind == e or (e in FAMILIES and kind.startswith(e)) for e in FUNCTIONS[code][1])


def target(effect: dict) -> str:
    """The target letters of one effect."""
    kind = effect["magic_effect"]
    if kind in TARGET_OF:
        return TARGET_OF[kind]
    if kind == "RestoreAttribute":
        return MANY
    if kind.endswith("Attribute"):
        return ATTRIBUTES[effect["attribute"]]
    if kind.endswith("Skill"):
        return effect["skill"][:3]
    return next(letters for letters, word in TARGETS.items() if word.replace(" ", "") in kind)


def targets(effects: list[dict]) -> str:
    """The target letters of several effects: attributes and skills first, then the order of TARGETS."""
    found = list(dict.fromkeys(target(e) for e in effects))
    named = [t for t in found if t and t not in TARGETS]
    if len(named) > 1 and len(found) > 2:
        named = [MANY]
    return "".join(named + [t for t in TARGETS if t in found])


def reach(effect: dict) -> str:
    """The reach letters of one effect."""
    ranged = effect["range"] == "OnTarget" and effect["magic_effect"].startswith(USUALLY_SELF)
    return ("R" if ranged else "") + ("T" if effect["range"] == "OnTouch" else "") + ("A" if effect["area"] else "")


def letters_for(code: tuple[str, str], effects: list[dict]) -> str:
    """The tag without its tier: (("R", "R"), a spell that restores Health) -> "RRH"."""
    mine = [e for e in effects if covers(code, e)]
    # Demoralize Creature is Illusion and Demoralize Humanoid is Mysticism; the first one listed decides.
    if not mine or (code[1] == "Dm" and all(e["magic_effect"] != FUNCTIONS[code][1][0] for e in mine)):
        raise ValueError(f"no effect of this spell is {FUNCTIONS[code][0]} ({SCHOOLS[code[0]]})")
    return "".join(code) + (targets(mine) if code in WITH_TARGET else "") + reach(mine[0])


def split(name: str) -> tuple[tuple[str, str], str, str, str]:
    """[DFiTA1] Name -> (("D", "Fi"), "DFiTA", "1", "Name"). Raises ValueError if there is no good tag."""
    m = TAG.fullmatch(name)
    code = m and next(((m[1], m[2][:n]) for n in (2, 1) if (m[1], m[2][:n]) in FUNCTIONS), None)
    if not code:
        raise ValueError(f"{name!r} does not start with a known tag (docs/DESIGN.md §8)")
    return code, m[1] + m[2], m[3] + m[4], m[5]


def check_name(name: str, effects: list[dict]) -> list[str]:
    """Is the tag true for these effects? Returns the problems."""
    try:
        code, letters, _, _ = split(name)
        right = letters_for(code, effects)
    except ValueError as exc:
        return [str(exc) if repr(name) in str(exc) else f"{name!r}: {exc}"]
    return [] if letters == right else [f"{name!r}: the letters should be {right}"]


def check_groups(names: list[str]) -> list[str]:
    """In the game's order (alphabetical, ignoring case) every function must stay together."""
    codes = [split(n)[0] for n in sorted(names, key=str.lower)]
    starts = [c for i, c in enumerate(codes) if i == 0 or codes[i - 1] != c]
    return [f"the spells of {c[0]}{c[1]} don't stay together in the game's list" for c in FUNCTIONS if starts.count(c) > 1]


def check_unique(names: list[str], what: str) -> list[str]:
    lower = [n.lower() for n in names]
    return [f"two {what} are called {n!r}" for n in sorted({n for n in names if lower.count(n.lower()) > 1})]
