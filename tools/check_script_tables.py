#!/usr/bin/env python3
"""Check the two tables of the NPC spell script that people edit: enemy_spells.lua and merchant_spells.lua.

A mistake there doesn't stop the game. An enemy or a merchant just lacks a spell, so it is easy to miss.

Both: only known parts, small letters, no ID twice in a list, and every spell exists (in ESC.json, or in
npc_spell_data.lua for those that ESC leaves vanilla).
enemy_spells.lua: the schools are real, every job has its own name, its rows go from the highest skill to the
lowest, and no enemy gets a curse (docs/DECISIONS.md, decision 29) or an Absorb Health or Paralyze spell from a shop (decisions 45 and 47).
merchant_spells.lua: every spell is in tools/spells_for_sale.json, so the balance checks and docs/SPELLS.md know it.

Not checked, because it needs the game's master files: whether a merchant exists and sells spells. The script names
those in openmw.log, and dev/engine_tests (npcs) fails on them.

Needs luajit. Otherwise only the Python standard library.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "main" / "ESC - Every Spell Counts" / "scripts" / "ESC"
SCHOOLS = {"alteration", "conjuration", "destruction", "illusion", "mysticism", "restoration"}
# Prints the table that a Lua file returns as JSON. A table with a first entry is a list.
TO_JSON = r"""
local function text(s) return '"' .. s:gsub('[%c"\\]', function(c) return ('\\u%04x'):format(c:byte()) end) .. '"' end
local function json(v)
    if type(v) == 'string' then return text(v) end
    if type(v) ~= 'table' then return tostring(v) end
    local parts, count = {}, 0
    for _ in pairs(v) do count = count + 1 end
    if #v > 0 then
        assert(count == #v, 'a list has a named part or a gap')
        for i, item in ipairs(v) do parts[i] = json(item) end
        return '[' .. table.concat(parts, ',') .. ']'
    end
    for key, item in pairs(v) do parts[#parts + 1] = text(tostring(key)) .. ':' .. json(item) end
    return '{' .. table.concat(parts, ',') .. '}'
end
io.write(json(dofile(arg[1])))
"""


def read_lua(path: Path):
    result = subprocess.run(["luajit", "-", str(path)], input=TO_JSON, capture_output=True, text=True, encoding="utf-8")
    if result.returncode:
        sys.exit(f"Could not read {path.name}: {result.stderr.strip()}")
    return json.loads(result.stdout)


def parts(where: str, table, needed: set[str], optional: set[str] = frozenset()) -> list[str]:
    """Missing and unknown parts, such as a misspelled 'minor'."""
    names = set(table) if isinstance(table, dict) else set()
    return [f"{where}: '{name}' is missing" for name in sorted(needed - names)] + [
        f"{where}: unknown part '{name}'" for name in sorted(names - needed - optional)]


def ids(where: str, found: list, known: set[str], what: str = "spell") -> list[str]:
    errors = [f"{where}: '{i}' is there twice" for i, n in Counter(found).items() if n > 1]
    for i in dict.fromkeys(found):
        if not isinstance(i, str):
            errors.append(f"{where}: {i} isn't an ID")
        elif i != i.lower():
            errors.append(f"{where}: '{i}' must be in small letters")
        elif known and i not in known:
            errors.append(f"{where}: no {what} has the ID '{i}'")
    return errors


def is_number(value) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def check_enemies(table: dict, known: set[str]) -> list[str]:
    file = "enemy_spells.lua"
    errors = parts(file, table, {"costLimit", "beforePoison", "jobs", "enemyVersion", "handWritten"})
    if errors:
        return errors
    if not is_number(table["costLimit"]) or not 0 < table["costLimit"] <= 1:
        errors.append(f"{file}: costLimit must be above 0 and at most 1")
    errors += ids(f"{file}, beforePoison", list(table["beforePoison"]), known)
    errors += [f"{file}: two jobs are called '{name}'" for name, n in Counter(j.get("job") for j in table["jobs"]).items() if n > 1]
    for job in table["jobs"]:
        where = f"{file}, job '{job.get('job')}'"
        wrong = parts(where, job, {"job", "school", "rows"}, {"minor"})
        if wrong:
            errors += wrong
            continue
        if job["school"] not in SCHOOLS:
            errors.append(f"{where}: unknown school '{job['school']}'")
        if not isinstance(job.get("minor", True), bool):
            errors.append(f"{where}: minor must be true or false")
        before = 100
        for row in job["rows"]:
            if not isinstance(row, list) or not is_number(row[0]) or len(row) < 2:
                errors.append(f"{where}: a row needs a skill and at least one spell")
                continue
            if row[0] > before:
                errors.append(f"{where}: the row for skill {row[0]} stands below the one for {before}")
            before = row[0]
            errors += ids(f"{where}, skill {row[0]}", row[1:], known)
            errors += [f"{where}, skill {row[0]}: '{i}' is a curse" for i in row[1:] if "curse" in str(i).lower()]
            errors += [f"{where}, skill {row[0]}: '{i}' is in enemyVersion" for i in row[1:] if i in table["enemyVersion"]]

    where = f"{file}, enemyVersion"
    errors += ids(where, list(table["enemyVersion"]), known)
    for other in dict.fromkeys(table["enemyVersion"].values()):
        errors += ids(where, [other], known)
        if other in table["enemyVersion"]:
            errors.append(f"{where}: '{other}' is given, but it is also taken away")

    rules, where = table["handWritten"], f"{file}, handWritten"
    wrong = parts(where, rules, {"never", "expertSkill", "expertsOnly", "instead"})
    if wrong:
        return errors + wrong
    if not is_number(rules["expertSkill"]):
        errors.append(f"{where}: expertSkill must be a number")
    errors += ids(f"{where}, never", list(rules["never"]), known)
    errors += ids(f"{where}, expertsOnly", list(rules["expertsOnly"]), known)
    errors += [f"{where}, expertsOnly: unknown school '{s}'" for s in rules["expertsOnly"].values() if s not in SCHOOLS]
    errors += ids(f"{where}, instead", list(rules["instead"]), known)
    lost = {*rules["never"], *rules["instead"]}
    for other in dict.fromkeys(rules["instead"].values()):
        errors += ids(f"{where}, instead", [other], known)
        if other in lost:
            errors.append(f"{where}, instead: '{other}' is given, but it is also taken away")
    errors += [f"{where}: '{i}' is for experts, but it is also taken away" for i in rules["expertsOnly"] if i in lost]
    return errors


def check_merchants(groups: list, known: set[str], for_sale: set[str]) -> list[str]:
    errors = []
    for number, group in enumerate(groups, 1):
        where = f"merchant_spells.lua, group {number}"
        wrong = parts(where, group, {"merchants", "spells"})
        if wrong:
            errors += wrong
            continue
        where += f" ({', '.join(str(m) for m in list(group['merchants'])[:2])})"
        errors += ids(where, list(group["merchants"]), set(), "person")
        errors += ids(where, list(group["spells"]), known)
        errors += [f"{where}: '{i}' isn't in tools/spells_for_sale.json" for i in group["spells"] if i in known - for_sale]
    return errors


def main() -> int:
    records = json.loads((ROOT / "ESC.json").read_text(encoding="utf-8"))
    vanilla = re.findall(r'id = "([^"]+)"', (SCRIPTS / "npc_spell_data.lua").read_text(encoding="utf-8"))
    known = {r["id"].lower() for r in records if r["type"] == "Spell"} | set(vanilla)
    lists = json.loads((ROOT / "tools" / "spells_for_sale.json").read_text(encoding="utf-8"))
    for_sale = {i.lower() for school in lists.values() for i in school}

    enemies, merchants = read_lua(SCRIPTS / "enemy_spells.lua"), read_lua(SCRIPTS / "merchant_spells.lua")
    errors = check_enemies(enemies, known) + check_merchants(merchants, known, for_sale)
    for error in errors:
        print(f"error: {error}")
    print(f"Checked {len(enemies.get('jobs', []))} jobs and {len(merchants)} merchant groups: {len(errors)} error(s).")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
