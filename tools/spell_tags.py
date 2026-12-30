"""The tag in front of every name, like [DHF1] or [DFDT2&] (docs/DESIGN.md §8), and the check that it is true.

A tag is school + family + effect + reach + tier + symbols. Letters and tier are at most 5 characters.
The tag only names the main effect: the one the spell is known for.
- school: one letter;
- family: one letter, that no other family of the school has. A family holds the effects that do the same job for the
  player, so they stand together in the game's list, which is alphabetical (Remmy);
- effect: one letter, only if the family has more than one. Effects that work on an attribute or a skill have a family
  of their own, with the letter of the attribute or skill in this place. X is several;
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
# School -> family -> its name and its effects by letter. A family with one effect needs no letter for it.
# The order in the game's list matters more than a letter that reminds you of the effect (Remmy). An effect letter is never
# T or R, because those are the reach. Letters mean the same everywhere: F, I, P, S, M are fire, frost (ice), poison, shock
# and magicka; H, F, M are Health, Fatigue and Magicka; D and E are damage and drain; C and H are creature and humanoid.
FAMILIES: dict[str, dict[str, tuple[str, dict[str, str]]]] = {
    "A": {"B": ("Burden", {"": "Burden"}),
          "E": ("Elemental shields", {"F": "FireShield", "I": "FrostShield", "S": "LightningShield"}),
          "F": ("Feather", {"": "Feather"}),
          "K": ("Lock", {"": "Lock"}),
          "O": ("Open", {"": "Open"}),
          "S": ("Shield", {"": "Shield"}),
          "V": ("Vertical movement", {"J": "Jump", "L": "Levitate", "S": "SlowFall"}),
          "W": ("Water travel", {"B": "WaterBreathing", "S": "SwiftSwim", "W": "WaterWalking"})},
    "C": {"B": ("Bound equipment", {"A": "BoundArmor", "W": "BoundWeapon"}),
          "C": ("Command", {"C": "CommandCreature", "H": "CommandHumanoid"}),
          "S": ("Summon", {"": "Summon"}),
          "T": ("Turn Undead", {"": "TurnUndead"})},
    "D": {"A": ("Damage Attribute", {"": "DamageAttribute"}),
          "B": ("Drain Attribute", {"": "DrainAttribute"}),
          "C": ("Drain Skill", {"": "DrainSkill"}),
          "D": ("Weakness to disease", {"B": "WeaknessToBlightDisease", "C": "WeaknessToCommonDisease", "O": "WeaknessToCorprus"}),
          "F": ("Take Fatigue", {"D": "DamageFatigue", "E": "DrainFatigue"}),
          "G": ("Break gear", {"A": "DisintegrateArmor", "W": "DisintegrateWeapon"}),
          "H": ("Take Health", {"D": "DamageHealth", "E": "DrainHealth", "F": "FireDamage", "I": "FrostDamage", "P": "Poison",
                                "S": "ShockDamage"}),
          "M": ("Take Magicka", {"D": "DamageMagicka", "E": "DrainMagicka"}),
          "W": ("Weakness to damage", {"F": "WeaknessToFire", "I": "WeaknessToFrost", "M": "WeaknessToMagicka",
                                       "P": "WeaknessToPoison", "S": "WeaknessToShock"})},
    "I": {"A": ("Sanctuary", {"": "Sanctuary"}),
          "B": ("Blind", {"": "Blind"}),
          "C": ("Calm", {"C": "CalmCreature", "H": "CalmHumanoid"}),
          "D": ("Demoralize Creature", {"": "DemoralizeCreature"}),
          "F": ("Frenzy", {"C": "FrenzyCreature", "H": "FrenzyHumanoid"}),
          "H": ("Hiding", {"C": "Chameleon", "I": "Invisibility"}),
          "L": ("Seeing in the dark", {"L": "Light", "N": "NightEye"}),
          "M": ("Charm", {"": "Charm"}),
          "P": ("Paralyze", {"": "Paralyze"}),
          "R": ("Rally", {"C": "RallyCreature", "H": "RallyHumanoid"}),
          "S": ("Stop spellcasting", {"N": "Sound", "S": "Silence"})},
    "M": {"A": ("Absorb Attribute", {"": "AbsorbAttribute"}),
          "B": ("Absorb Health, Fatigue, Magicka", {"F": "AbsorbFatigue", "H": "AbsorbHealth", "M": "AbsorbMagicka"}),
          "C": ("Absorb Skill", {"": "AbsorbSkill"}),
          "D": ("Detect", {"C": "DetectAnimal", "E": "DetectEnchantment", "K": "DetectKey"}),
          "N": ("Dispel", {"": "Dispel"}),
          "O": ("Soul Trap", {"": "SoulTrap"}),
          "P": ("Demoralize Humanoid", {"": "DemoralizeHumanoid"}),  # Mysticism in Morrowind.esm, unlike the one for creatures
          "S": ("Stop incoming spells", {"A": "SpellAbsorption", "F": "Reflect"}),
          "T": ("Telekinesis", {"": "Telekinesis"}),
          "V": ("Teleport", {"A": "AlmsiviIntervention", "D": "DivineIntervention", "L": "Recall", "M": "Mark"})},
    "R": {"A": ("Restore Attribute", {"": "RestoreAttribute"}),
          "B": ("Restore Skill", {"": "RestoreSkill"}),
          "C": ("Cure", {"B": "CureBlightDisease", "C": "CureCommonDisease", "P": "CurePoison"}),
          "D": ("Resist disease", {"B": "ResistBlightDisease", "C": "ResistCommonDisease", "O": "ResistCorprus"}),
          "E": ("Fortify Health, Fatigue, Magicka", {"F": "FortifyFatigue", "H": "FortifyHealth", "M": "FortifyMagicka"}),
          "F": ("Fortify Attribute", {"": "FortifyAttribute"}),
          "G": ("Fortify Skill", {"": "FortifySkill"}),
          "M": ("Resist damage and magic", {"F": "ResistFire", "I": "ResistFrost", "M": "ResistMagicka", "P": "ResistPoison",
                                            "S": "ResistShock"}),
          "P": ("Resist Paralysis", {"": "ResistParalysis"}),
          "R": ("Restore Health and Fatigue", {"F": "RestoreFatigue", "H": "RestoreHealth"})},
}
# The letters of an effect without attribute, skill or reach: "DHF" -> "FireDamage", "AB" -> "Burden".
EFFECTS = {school + family + letter: effect for school, families in FAMILIES.items()
           for family, (_, effects) in families.items() for letter, effect in effects.items()}
CODES = {effect: code for code, effect in EFFECTS.items()}
MIXED = {"DWX"}  # several weaknesses, equally strong: Weakness to Elements has no main one
ATTRIBUTES = {"Strength": "S", "Intelligence": "I", "Willpower": "W", "Agility": "A", "Speed": "D", "Endurance": "E",
              "Personality": "P", "Luck": "L"}
SKILLS = {"Alchemy": "A", "Alteration": "L", "Athletics": "H", "Acrobatics": "C", "Block": "B", "Conjuration": "J",
          "Destruction": "D", "Illusion": "I", "Mysticism": "M", "Restoration": "E", "Unarmored": "U"}
MANY = "X"  # several attributes or skills, or a skill without a letter
WEAPONS = {"BattleAxe", "Dagger", "Longbow", "Longsword", "Mace", "Spear"}
# Effects of a spell for or against others: ranged is the obvious reach. All the rest is on yourself.
FOR_OTHERS = {"Burden", "Open", "Lock", "CommandCreature", "CommandHumanoid", "TurnUndead", "SoulTrap",
              *(e for c, e in EFFECTS.items() if c[0] == "D"),
              *(e for c, e in EFFECTS.items() if c[0] == "M" and e.startswith(("Absorb", "Demoralize"))),
              *(e for c, e in EFFECTS.items() if c[0] == "I" and e not in ("Chameleon", "Invisibility", "Light", "NightEye", "Sanctuary"))}

HARMFUL = 0x10  # the game's own flag
LONG, LONG_POISON = 60, 100  # seconds
LARGE_AREA = 20  # feet
MOST_CHARACTERS = 5  # letters and tier; symbols come on top
TAG = re.compile(r"\[([A-Z]+)([1-9]?)([!&^?~]?)(\+?)\] (\S.*)")


def kind(effect: dict) -> str:
    """The effect as the tags know it: all summons are one, and all bound weapons, and all bound armor."""
    name = effect["magic_effect"]
    if name.startswith("Summon"):
        return "Summon"
    if name.startswith("Bound"):
        return "BoundWeapon" if name[5:] in WEAPONS else "BoundArmor"
    return name


def is_mixed(code: str, effects: list[dict]) -> bool:
    """Has this spell several effects of the family that are equally strong, so that none is the main one?"""
    strength = {kind(e): e["max_magnitude"] for e in effects if CODES.get(kind(e), "").startswith(code[:2])}
    return len(strength) > 1 and len(set(strength.values())) == 1


def letters_for(code: str, effects: list[dict]) -> str:
    """The letters of the tag if this is the spell's main effect: ("DHF", a touch spell) -> "DHFT"."""
    if any(code[:2] == mixed[:2] and (code == mixed) != is_mixed(code, effects) for mixed in MIXED):
        raise ValueError(f"X is for several effects of {FAMILIES[code[0]][code[1]][0]!r} that are equally strong, and only for them")
    mine = [e for e in effects if CODES.get(kind(e)) == code or code in MIXED and CODES.get(kind(e), "").startswith(code[:2])]
    if not mine:
        raise ValueError(f"no effect of this spell is {EFFECTS[code]} ({SCHOOLS[code[0]]})")
    name, which = kind(mine[0]), ""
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
    return code + which + way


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


def split(name: str) -> tuple[str, str, str, str, str]:
    """[DHFT2&] Name -> ("DHF", "DHFT", "2", "&", "Name"). Raises ValueError if there is no good tag."""
    if m := TAG.fullmatch(name):
        letters = m[1]
        code = letters[:2] if letters[:2] in EFFECTS else letters[:3]
        if code in EFFECTS or code in MIXED:
            return code, letters, m[2], m[3] + m[4], m[5]
    raise ValueError(f"{name!r} does not start with a known tag (docs/DESIGN.md §8)")


def check_name(name: str, effects: list[dict]) -> list[str]:
    """Is the tag true for these effects? Returns the problems."""
    try:
        code, letters, tier, symbols, _ = split(name)
        right = letters_for(code, effects)
    except ValueError as exc:
        return [str(exc) if repr(name) in str(exc) else f"{name!r}: {exc}"]
    errors = [] if letters == right else [f"{name!r}: the letters should be {right}"]
    if len(letters + tier) > MOST_CHARACTERS:
        errors.append(f"{name!r}: letters and tier are more than {MOST_CHARACTERS} characters")
    want, given = symbol_for(effects), symbols.rstrip("+")
    if given != want and (want or given in ("!", "&")):
        errors.append(f"{name!r}: the symbol should be {want or 'none, or one of ^ ? ~'}")
    if ("+" in symbols) != bool(area_for(effects)):
        errors.append(f"{name!r}: + is for an area of {LARGE_AREA} feet or more")
    return errors


def check_groups(names: list[str]) -> list[str]:
    """In the game's order (alphabetical, ignoring case) every family must stay together, and in it every effect."""
    codes = [split(n)[0] for n in sorted(names, key=str.lower)]
    errors = []
    for length in (2, 3):
        parts = [c[:length] for c in codes]
        starts = [p for i, p in enumerate(parts) if i == 0 or parts[i - 1] != p]
        errors += [f"the spells of {p} don't stay together in the game's list" for p in sorted(set(starts)) if starts.count(p) > 1]
    return errors


def check_unique(names: list[str], what: str) -> list[str]:
    lower = [n.lower() for n in names]
    return [f"two {what} are called {n!r}" for n in sorted({n for n in names if lower.count(n.lower()) > 1})]


# A letter used twice would already be lost in the dict; an effect used twice not.
assert len(CODES) == len(EFFECTS)
for _school, _families in FAMILIES.items():
    for _title, _effects in _families.values():
        assert ("" in _effects) == (len(_effects) == 1) and not {"T", "R", MANY} & set(_effects), _title
