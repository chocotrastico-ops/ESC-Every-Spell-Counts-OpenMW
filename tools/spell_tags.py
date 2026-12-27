"""The tag in front of every name, like [DF1] or [DFT2&] (docs/DESIGN.md §8), and the check that it is true.

A tag is school + effect + attribute or skill + reach + tier + symbols. Letters and tier are at most 4 characters.
The tag only names the main effect: the one the spell is known for.
- school: one letter;
- effect: one letter, that no other effect of the school has. The same letter may be used in another school;
- attribute or skill: one letter, only for an effect that works on one of them;
- reach: only written if it is not the obvious one. A spell that helps you is on yourself, a spell for or against
  others is ranged. T is touch; R is a ranged spell that you would expect on yourself (Dispel, a cure);
- tier: a digit, or nothing if there is only one;
- symbols: + is an area of 20 feet or more and comes last. Of the others a name has at most one:
  ! a negative effect that lasts more than 60 s (a poison: more than 100 s), & two or more different effects,
  ^ perfection, or nearly, ? a gamble, ~ an uncommon spell in its family without another effect.
!, & and + follow from the effects, like the letters, so the build checks them. ^, ? and ~ are chosen by hand.
"""

from __future__ import annotations

import re

from gen_npc_spell_data import HARDCODED_FLAGS, TES3CONV_ALIASES

SCHOOLS = {"A": "Alteration", "C": "Conjuration", "D": "Destruction",
           "I": "Illusion", "M": "Mysticism", "R": "Restoration"}
# School -> letter -> effect. An effect gets its first letter; where two of a school want the same one,
# the more useful or common one gets it (Remmy).
EFFECTS: dict[str, dict[str, str]] = {
    "A": {"B": "Burden", "F": "Feather", "J": "Jump", "L": "Levitate", "O": "Open", "S": "Shield", "W": "WaterBreathing",
          "A": "WaterWalking", "C": "FrostShield", "G": "SlowFall", "H": "FireShield", "K": "Lock", "M": "SwiftSwim",
          "Z": "LightningShield"},
    "C": {"B": "BoundArmor", "C": "CommandCreature", "S": "Summon", "T": "TurnUndead", "H": "CommandHumanoid", "W": "BoundWeapon"},
    "D": {"F": "FireDamage", "S": "ShockDamage", "P": "Poison", "C": "FrostDamage",
          "D": "DamageHealth", "T": "DamageFatigue", "M": "DamageMagicka", "A": "DamageAttribute",
          "H": "DrainHealth", "E": "DrainFatigue", "N": "DrainMagicka", "R": "DrainAttribute", "K": "DrainSkill",
          "B": "DisintegrateArmor", "G": "DisintegrateWeapon",
          "W": "WeaknessToPoison", "I": "WeaknessToFire", "Y": "WeaknessToFrost", "V": "WeaknessToShock",
          "X": "WeaknessToMagicka", "U": "WeaknessToCommonDisease", "L": "WeaknessToBlightDisease", "O": "WeaknessToCorprus"},
    "I": {"B": "Blind", "C": "Chameleon", "D": "DemoralizeCreature", "F": "FrenzyCreature", "I": "Invisibility", "L": "Light",
          "N": "NightEye", "P": "Paralyze", "R": "RallyHumanoid", "S": "Sound", "A": "Sanctuary", "E": "CalmCreature",
          "G": "FrenzyHumanoid", "K": "CalmHumanoid", "M": "Charm", "Q": "Silence", "Y": "RallyCreature"},
    "M": {"A": "AbsorbAttribute", "D": "Dispel", "I": "AlmsiviIntervention", "M": "Mark", "R": "Reflect", "S": "SpellAbsorption",
          "T": "Telekinesis", "H": "AbsorbHealth", "F": "AbsorbFatigue", "N": "AbsorbMagicka", "U": "AbsorbSkill",
          "V": "DivineIntervention", "C": "DetectAnimal", "E": "DetectEnchantment", "K": "DetectKey", "L": "Recall",
          "O": "SoulTrap", "P": "DemoralizeHumanoid"},
    "R": {"R": "RestoreHealth", "E": "RestoreFatigue", "A": "RestoreAttribute", "J": "RestoreSkill",
          "C": "CureCommonDisease", "B": "CureBlightDisease", "P": "CurePoison",
          "F": "FortifyAttribute", "K": "FortifySkill", "V": "FortifyHealth", "S": "FortifyFatigue", "N": "FortifyMagicka",
          "H": "ResistFire", "W": "ResistFrost", "Z": "ResistShock", "M": "ResistMagicka", "O": "ResistPoison",
          "L": "ResistParalysis", "D": "ResistCommonDisease", "G": "ResistBlightDisease", "X": "ResistCorprus"},
}
ATTRIBUTES = {"Strength": "S", "Intelligence": "I", "Willpower": "W", "Agility": "A", "Speed": "D", "Endurance": "E",
              "Personality": "P", "Luck": "L"}
SKILLS = {"Alchemy": "A", "Alteration": "L", "Athletics": "H", "Acrobatics": "C", "Block": "B", "Conjuration": "J",
          "Destruction": "D", "Illusion": "I", "Mysticism": "M", "Restoration": "E", "Unarmored": "U"}
MANY = "X"  # several attributes or skills, or a skill without a letter
WEAPONS = {"BattleAxe", "Dagger", "Longbow", "Longsword", "Mace", "Spear"}
# Effects of a spell for or against others: ranged is the obvious reach. All the rest is on yourself.
FOR_OTHERS = {"Burden", "Open", "Lock", "CommandCreature", "CommandHumanoid", "TurnUndead", "SoulTrap",
              *EFFECTS["D"].values(), *(e for e in EFFECTS["M"].values() if e.startswith(("Absorb", "Demoralize"))),
              *(set(EFFECTS["I"].values()) - {"Chameleon", "Invisibility", "Light", "NightEye", "Sanctuary"})}

HARMFUL = 0x10  # the game's own flag
LONG, LONG_POISON = 60, 100  # seconds
LARGE_AREA = 20  # feet
SYMBOLS = "!&^?~"
TAG = re.compile(r"\[([ACDIMR])([A-Z])([A-Z]{0,2})([1-9]?)([!&^?~]?)(\+?)\] (\S.*)")


def kind(effect: dict) -> str:
    """The effect as the tags know it: all summons are one, and all bound weapons, and all bound armor."""
    name = effect["magic_effect"]
    if name.startswith("Summon"):
        return "Summon"
    if name.startswith("Bound"):
        return "BoundWeapon" if name[5:] in WEAPONS else "BoundArmor"
    return name


def code_of(effect: dict) -> tuple[str, str]:
    """An effect -> its school and letter."""
    for school, letters in EFFECTS.items():
        for letter, name in letters.items():
            if name == kind(effect):
                return school, letter
    raise ValueError(f"{effect['magic_effect']} has no letter in tools/spell_tags.py")


def letters_for(code: tuple[str, str], effects: list[dict]) -> str:
    """The letters of the tag if this is the spell's main effect: (("D", "F"), a touch spell) -> "DFT"."""
    name = EFFECTS[code[0]].get(code[1])
    mine = [e for e in effects if kind(e) == name]
    if not mine:
        raise ValueError(f"no effect of this spell is {name or code[1]} ({SCHOOLS[code[0]]})")
    which = ""
    for field, table in (("attribute", ATTRIBUTES), ("skill", SKILLS)):
        if name.lower().endswith(field):
            found = {e[field] for e in mine}
            which = MANY if len(found) > 1 else table.get(found.pop(), MANY)
    reach = mine[0]["range"]
    if reach == "OnTouch":
        way = "T"
    elif (reach == "OnTarget") == (name in FOR_OTHERS):
        way = ""
    elif reach == "OnTarget":
        way = "R"
    else:
        raise ValueError(f"a spell with {name} on yourself has no tag")
    return "".join(code) + which + way


def symbol_for(effects: list[dict]) -> str:
    """The symbol that the effects ask for: ! or &, or nothing. ! comes first (Remmy)."""
    def flags(e: dict) -> int:
        key = e["magic_effect"].lower()
        return HARDCODED_FLAGS[TES3CONV_ALIASES.get(key, key)]

    if any(flags(e) & HARMFUL and e["range"] != "OnSelf"
           and e["duration"] > (LONG_POISON if e["magic_effect"] == "Poison" else LONG) for e in effects):
        return "!"
    return "&" if len({e["magic_effect"] for e in effects}) > 1 else ""


def area_for(effects: list[dict]) -> str:
    return "+" if max(e["area"] for e in effects) >= LARGE_AREA else ""


def split(name: str) -> tuple[tuple[str, str], str, str, str, str]:
    """[DFT2&] Name -> (("D", "F"), "DFT", "2", "&", "Name"). Raises ValueError if there is no good tag."""
    m = TAG.fullmatch(name)
    if not m or m[2] not in EFFECTS[m[1]]:
        raise ValueError(f"{name!r} does not start with a known tag (docs/DESIGN.md §8)")
    return (m[1], m[2]), m[1] + m[2] + m[3], m[4], m[5] + m[6], m[7]


def check_name(name: str, effects: list[dict]) -> list[str]:
    """Is the tag true for these effects? Returns the problems."""
    try:
        code, letters, tier, symbols, _ = split(name)
        right = letters_for(code, effects)
    except ValueError as exc:
        return [str(exc) if repr(name) in str(exc) else f"{name!r}: {exc}"]
    errors = [] if letters == right else [f"{name!r}: the letters should be {right}"]
    if len(letters + tier) > 4:
        errors.append(f"{name!r}: letters and tier are more than 4 characters")
    want, given = symbol_for(effects), symbols.rstrip("+")
    if given != want and (want or given in ("!", "&")):
        errors.append(f"{name!r}: the symbol should be {want or 'none, or one of ^ ? ~'}")
    if ("+" in symbols) != bool(area_for(effects)):
        errors.append(f"{name!r}: + is for an area of {LARGE_AREA} feet or more")
    return errors


def check_groups(names: list[str]) -> list[str]:
    """In the game's order (alphabetical, ignoring case) every effect must stay together."""
    codes = [split(n)[0] for n in sorted(names, key=str.lower)]
    starts = [c for i, c in enumerate(codes) if i == 0 or codes[i - 1] != c]
    return [f"the spells of {''.join(c)} don't stay together in the game's list" for c in sorted(set(starts)) if starts.count(c) > 1]


def check_unique(names: list[str], what: str) -> list[str]:
    lower = [n.lower() for n in names]
    return [f"two {what} are called {n!r}" for n in sorted({n for n in names if lower.count(n.lower()) > 1})]


for _school, _letters in EFFECTS.items():  # a letter used twice would already be lost in the dict; an effect used twice not
    assert len(set(_letters.values())) == len(_letters), _school
