"""The tag in front of every name, like [DFiA1] (docs/DESIGN.md §8), and the check that it is true.

A tag is school + function + reach + tier:
- school: one letter; function: one letter, or two if another function of the school starts with the same
  one (Fi and Fr; Da, Di and Dr) or if it is a T, which means touch (Tu, Te). So the game's alphabetical
  list never puts one function in the middle of another;
- reach: T is touch, A is an area. No T means not touch: ranged, or on yourself. R is only written
  for an effect that you would expect on yourself (a cure, Dispel) and that is ranged;
- tier: a digit, ~ for a variant, nothing if there is only one. ! marks a curse that only enemies cast.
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
    ("A", "Sh"): ("Shield, plain or of an element", ("Shield", "FireShield", "FrostShield", "LightningShield")),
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
    ("D", "P"): ("Poison", ("Poison",)),
    ("D", "S"): ("Shock", ("ShockDamage",)),
    ("D", "W"): ("Weakness", ("Weakness",)),
    ("I", "B"): ("Blind", ("Blind",)),
    ("I", "Ca"): ("Calm", ("Calm",)),
    ("I", "Ch"): ("Chameleon", ("Chameleon",)),
    ("I", "Cm"): ("Charm", ("Charm",)),
    ("I", "D"): ("Demoralize a creature", ("DemoralizeCreature",)),
    ("I", "F"): ("Frenzy", ("Frenzy",)),
    ("I", "I"): ("Invisibility", ("Invisibility",)),
    ("I", "L"): ("Light", ("Light",)),
    ("I", "N"): ("Night-Eye", ("NightEye",)),
    ("I", "P"): ("Paralyze", ("Paralyze",)),
    ("I", "R"): ("Rally", ("Rally",)),
    ("I", "Sa"): ("Sanctuary", ("Sanctuary",)),
    ("I", "Si"): ("Silence", ("Silence",)),
    ("I", "So"): ("Sound", ("Sound",)),
    ("M", "A"): ("Absorb", ("AbsorbHealth", "AbsorbFatigue", "AbsorbMagicka", "AbsorbAttribute")),
    ("M", "De"): ("Detect", ("Detect",)),
    ("M", "Di"): ("Dispel", ("Dispel",)),
    ("M", "Dm"): ("Demoralize a person", ("DemoralizeHumanoid",)),
    ("M", "I"): ("Intervention", ("DivineIntervention", "AlmsiviIntervention")),
    ("M", "M"): ("Mark", ("Mark",)),
    ("M", "Rf"): ("Reflect", ("Reflect",)),
    ("M", "Rc"): ("Recall", ("Recall",)),
    ("M", "So"): ("Soul Trap", ("SoulTrap",)),
    ("M", "Sa"): ("Spell Absorption", ("SpellAbsorption",)),
    ("M", "Te"): ("Telekinesis", ("Telekinesis",)),
    ("R", "C"): ("Cure", ("Cure",)),
    ("R", "F"): ("Fortify", ("Fortify",)),
    ("R", "H"): ("Heal: restore health", ("RestoreHealth",)),
    ("R", "Re"): ("Restore fatigue or an attribute", ("RestoreFatigue", "RestoreMagicka", "RestoreAttribute")),
    ("R", "Rs"): ("Resist", ("Resist",)),
}
# Effects you expect on yourself: a ranged one gets an R.
USUALLY_SELF = ("Cure", "Restore", "Fortify", "Resist", "Dispel")
# One function letter covers several targets here, so the tag or the name must say which one.
NAME_WORDS = {
    "Health": ("Health",), "Fatigue": ("Fatigue",), "Magicka": ("Magicka", "Magick", "Mana"),
    "CureBlightDisease": ("Blight",), "CureCommonDisease": ("Disease",), "CurePoison": ("Poison", "Antidote"),
    "ResistBlightDisease": ("Blight",), "ResistCommonDisease": ("Disease",), "ResistCorprus": ("Corprus",),
    "ResistParalysis": ("Paralysis",), "ResistPoison": ("Poison",), "ResistMagicka": ("Magicka", "Magick"),
    "ResistFire": ("Fire", "Flame"), "ResistFrost": ("Frost",), "ResistShock": ("Shock",),
    "WeaknessToFire": ("Fire", "Flame"), "WeaknessToFrost": ("Frost",), "WeaknessToShock": ("Shock",),
    "WeaknessToMagicka": ("Magicka",), "WeaknessToPoison": ("Poison",), "WeaknessToCommonDisease": ("Disease",),
    "DetectKey": ("Key",), "DetectEnchantment": ("Enchantment",), "DetectAnimal": ("Creature", "Beast"),
    "CalmCreature": ("Creature", "Beast"), "FrenzyCreature": ("Creature", "Beast"),
    "RallyCreature": ("Creature", "Beast"), "CommandCreature": ("Creature", "Beast"),
    "DisintegrateArmor": ("Armor",), "DisintegrateWeapon": ("Weapon",),
    "FireShield": ("Fire", "Fiery"), "FrostShield": ("Frost", "Cold", "Icy"), "LightningShield": ("Lightning", "Shock", "Storm"),
}
POOLS = ("Damage", "Drain", "Absorb", "Fortify", "RestoreFatigue")

TAG = re.compile(r"\[([ACDIMR])([A-Z][a-z]?)(R?)(T?)(A?)([1-9~]?)(!?)\] (\S.*)")


def covers(code: tuple[str, str], effect: dict) -> bool:
    kind = effect["magic_effect"]
    return any(kind == e or (e in FAMILIES and kind.startswith(e)) for e in FUNCTIONS[code][1])


def reach(effect: dict) -> str:
    """The reach letters of one effect."""
    ranged = effect["range"] == "OnTarget" and effect["magic_effect"].startswith(USUALLY_SELF)
    return ("R" if ranged else "") + ("T" if effect["range"] == "OnTouch" else "") + ("A" if effect["area"] else "")


def split(name: str) -> tuple[tuple[str, str], str, str, str]:
    """[DFiTA1] Name -> (("D", "Fi"), "TA", "1", "Name"). Raises ValueError if there is no good tag."""
    m = TAG.fullmatch(name)
    if not m or (m[1], m[2]) not in FUNCTIONS:
        raise ValueError(f"{name!r} does not start with a known tag (docs/DESIGN.md §8)")
    return (m[1], m[2]), m[3] + m[4] + m[5], m[6] + m[7], m[8]


def words_for(effect: dict) -> tuple[str, ...]:
    """What the name must say about this effect, because its letter covers more than one target."""
    kind = effect["magic_effect"]
    if kind in NAME_WORDS:
        return NAME_WORDS[kind]
    if kind.endswith("Attribute"):
        return (effect["attribute"],)
    if kind.endswith("Skill"):
        return (re.sub(r"(?<=[a-z])(?=[A-Z])", " ", effect["skill"]),)
    if kind.startswith(POOLS):
        return next((words for pool, words in NAME_WORDS.items() if kind.endswith(pool)), ())
    return ()


def check_name(name: str, effects: list[dict]) -> list[str]:
    """Is the tag true for these effects? Returns the problems."""
    try:
        code, letters, _, rest = split(name)
    except ValueError as exc:
        return [str(exc)]
    mine = [e for e in effects if covers(code, e)]
    if not mine:
        return [f"{name!r}: no effect of this spell is {FUNCTIONS[code][0]} ({SCHOOLS[code[0]]})"]
    if letters != reach(mine[0]):
        return [f"{name!r}: the reach letters should be {reach(mine[0])!r}"]
    # A name need not list several targets (Blood Thief: four attributes) or several functions (Hand of Vivec).
    wanted = {words_for(e) for e in mine} if len(mine) == len(effects) else set()
    if len(wanted) == 1 and (words := wanted.pop()) and not any(w.lower() in rest.lower() for w in words):
        return [f"{name!r}: the name should say {' or '.join(words)}"]
    return []


def check_groups(names: list[str]) -> list[str]:
    """In the game's order (alphabetical, ignoring case) every function must stay together."""
    codes = [split(n)[0] for n in sorted(names, key=str.lower)]
    starts = [c for i, c in enumerate(codes) if i == 0 or codes[i - 1] != c]
    return [f"the spells of {c[0]}{c[1]} don't stay together in the game's list" for c in FUNCTIONS if starts.count(c) > 1]


def check_unique(names: list[str], what: str) -> list[str]:
    lower = [n.lower() for n in names]
    return [f"two {what} are called {n!r}" for n in sorted({n for n in names if lower.count(n.lower()) > 1})]
