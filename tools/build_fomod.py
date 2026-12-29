#!/usr/bin/env python3
"""Builds the FOMOD installer: one zip with ESC and its patches, for mod managers and for installing by hand.

The pages come from the folders, so nobody writes the installer's XML by hand:
  main/<name>/     complete versions of the mod; the player gets one (no question if there is only one)
  patches/<name>/  small extras for other mods; the player picks any number, all on one page
Each folder has an about.json. A new version or patch is a new folder. A merged patch only names its parts ("merges").

Usage:
    python3 tools/build_fomod.py [--output dist]

It stops if a folder lacks its about.json or a file, if a plugin was built as another version, or if README.md or CHANGELOG.md
has another number than VERSION, the only place where the version is written by hand. Then it
plays the installer for every combination of choices and compares the installed files with the originals.
Uses only the Python standard library.
"""

from __future__ import annotations

import argparse
import itertools
import json
import re
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAME = "ESC - Every Spell Counts"
WEBSITE = "https://github.com/chocotrastico-ops/ESC-Every-Spell-Counts-OpenMW"
SCHEMA = "http://qconsulting.ca/fo3/ModConfig5.0.xsd"
XSI = "http://www.w3.org/2001/XMLSchema-instance"
FIRST = "Read me first.txt"
ALSO = ("CHANGELOG.md", "LICENSE")
STAMP = (2026, 1, 1, 0, 0, 0)  # the same files always give the same zip


def read_version(root: Path) -> str:
    return (root / "VERSION").read_text(encoding="utf-8").strip()


def read_about(folder: Path) -> dict:
    """A folder's about.json, with the version that everything shares. A merged patch gets what it needs, and what it is made for, from its parts."""
    data = json.loads((folder / "about.json").read_text(encoding="utf-8"))
    data["version"] = read_version(folder.parent.parent)
    if "merges" in data:
        parts = [read_about(folder.parent / name) for name in data["merges"]]
        data["needs"] = [need for part in parts for need in part["needs"]]
        data["made_for"] = ", ".join(part["made_for"] for part in parts)
    return data


def read_folders(kind: str, fields: tuple[str, ...], root: Path) -> list[tuple[Path, dict]]:
    """Every folder in main/ or patches/ with its about.json, by name."""
    found = []
    for folder in sorted(p for p in (root / kind).iterdir() if p.is_dir()):
        if not (folder / "about.json").is_file():
            sys.exit(f"{kind}/{folder.name} has no about.json.")
        data = read_about(folder)
        missing = [f for f in fields if not data.get(f)]
        if missing:
            sys.exit(f"{kind}/{folder.name}/about.json lacks {', '.join(missing)}.")
        for name in (data[f] for f in ("plugin", "scripts") if f in data):
            if not (folder / name).is_file():
                sys.exit(f"{kind}/{folder.name}: {name} is missing.")
        number = rf"(?<![\d.]){re.escape(data['version'])}(?!\.?\d)"  # so that 0.26.1 isn't found in 0.26.10
        if not re.search(number.encode(), (folder / data["plugin"]).read_bytes()[:400]):  # the plugin's description
            sys.exit(f"{kind}/{folder.name}: the plugin wasn't built as version {data['version']}. Build it again.")
        found.append((folder, data))
    return found


def check_versions(version: str, root: Path) -> None:
    """The changelog and the README must agree with VERSION."""
    if not any(line.startswith(f"## {version} ") for line in (root / "CHANGELOG.md").read_text(encoding="utf-8").splitlines()):
        sys.exit(f"CHANGELOG.md has no section '## {version} ...', but VERSION says {version}.")
    if f"version **{version}**" not in (root / "README.md").read_text(encoding="utf-8"):
        sys.exit(f"README.md doesn't say version {version}: run tools/build.py")


def add(parent: ET.Element, tag: str, text: str = "", **attributes: str) -> ET.Element:
    child = ET.SubElement(parent, tag, attributes)
    child.text = text or None
    return child


def info_xml(version: str, summary: str) -> ET.Element:
    root = ET.Element("fomod")
    for tag, text in (("Name", NAME), ("Author", "chocotrastico-ops"), ("Version", version), ("Website", WEBSITE),
                      ("Description", f"{summary} For OpenMW 0.51 or newer.")):
        add(root, tag, text)
    return root


def config_xml(mains: list[tuple[Path, dict]], patches: list[tuple[Path, dict]]) -> ET.Element:
    root = ET.Element("config", {f"{{{XSI}}}noNamespaceSchemaLocation": SCHEMA})
    add(root, "moduleName", NAME)
    if len(mains) == 1:
        add(add(root, "requiredInstallFiles"), "folder", source=f"main\\{mains[0][0].name}", destination="", priority="0")
    steps = add(root, "installSteps", order="Explicit")

    def page(title: str, group: str, how: str) -> ET.Element:
        step = add(steps, "installStep", name=title)
        groups = add(step, "optionalFileGroups", order="Explicit")
        return add(add(groups, "group", name=group, type=how), "plugins", order="Explicit")

    if len(mains) > 1:
        choices = page("Version", "Pick one version", "SelectExactlyOne")
        for folder, data in mains:
            option = add(choices, "plugin", name=f"{data['name']} {data['version']}")
            add(option, "description", data["summary"])
            add(add(option, "files"), "folder", source=f"main\\{folder.name}", destination="", priority="0")
            add(add(option, "typeDescriptor"), "type", name="Optional")
    if patches:
        choices = page("Patches", "Pick only the patches for mods that you use", "SelectAny")
        for folder, data in sorted(patches, key=lambda p: "merges" in p[1]):  # the merged ones last
            needs = [name for name, _ in data["needs"]]
            text = f"{data['summary']}\n\nMade for {data['made_for']}.\n\n"
            text += f"Needs {', '.join(needs)}. The game doesn't start without {'them' if len(needs) > 1 else 'it'}."
            if "merges" in data:
                text += f"\n\nPick this instead of the separate patches: {', '.join(data['merges'])}."
            option = add(choices, "plugin", name=f"{data['name']} {data['version']}")
            add(option, "description", text)
            add(add(option, "files"), "file", source=f"patches\\{folder.name}\\{data['plugin']}",
                destination=data["plugin"], priority="0")
            if "merges" in data:
                add(add(option, "typeDescriptor"), "type", name="Optional")
                continue
            # Ticked beforehand if the manager sees the other mod's plugins; the player can always untick it.
            kind = add(add(option, "typeDescriptor"), "dependencyType")
            add(kind, "defaultType", name="Optional")
            pattern = add(add(kind, "patterns"), "pattern")
            conditions = add(pattern, "dependencies", operator="And")
            for name in needs:
                add(conditions, "fileDependency", file=name, state="Active")
            add(pattern, "type", name="Recommended")
    return root


def kind_of(data: dict) -> str:
    return "Merged patch" if "merges" in data else "Patch"


def after_installing(data: dict) -> str:
    return (f"Enable both {data['plugin']} and {data['scripts']}. Without the second one, about 520 NPCs lose their spells.\n\n"
            "If you used 0.14.0 or older, first remove the old files: every plugin has a new name.\n\n"
            "Put each patch below ESC and below the mod it is for.")


def read_me(version: str, mains: list[tuple[Path, dict]], patches: list[tuple[Path, dict]]) -> str:
    lines = [f"{NAME}, installer {version}", "", "For OpenMW 0.51 or newer, with Tribunal and Bloodmoon.", "",
             "WITH A MOD MANAGER", "Install this zip. The manager asks which patches you want.", "",
             "BY HAND", "1. Unzip this file.",
             f"2. Add the folder main/{mains[0][0].name} as a data directory in the OpenMW launcher."
             + (" (Pick one of the folders in main.)" if len(mains) > 1 else ""),
             "3. For each patch you want, add its folder in patches as a data directory too.",
             *([f"   ({' and '.join(d['name'] for _, d in patches if 'merges' in d)}: several patches in one file. Don't add their separate ones as well.)"]
               if any("merges" in d for _, d in patches) else []),
             "4. Enable the files as described below.", "",
             "THEN, IN THE OPENMW LAUNCHER", *after_installing(mains[0][1]).split("\n\n"), "", "WHAT IS INSIDE"]
    for _, data in mains:
        lines.append(f"- {data['name']} {data['version']}: {data['summary']}")
    for _, data in patches:
        lines.append(f"- {kind_of(data)}: {data['name']} {data['version']}: {data['summary']} Made for {data['made_for']}.")
    return "\r\n".join([*lines, "", f"Spell lists, sources and news: {WEBSITE}", ""])


def as_bytes(root: ET.Element) -> bytes:
    ET.register_namespace("xsi", XSI)
    ET.indent(root)
    return ET.tostring(root, encoding="utf-8", xml_declaration=True)


def play(package: zipfile.ZipFile, chosen: set[str]) -> dict[str, bytes]:
    """What a mod manager installs for these choices: path -> content."""
    config = ET.fromstring(package.read("fomod/ModuleConfig.xml"))
    lists = config.findall("requiredInstallFiles")
    for option in (o for o in config.iter("plugin") if o.get("name") in chosen):
        lists += option.findall("files")
    installed: dict[str, bytes] = {}
    for item in (i for files in lists for i in files):
        source, to = (item.get(k).replace("\\", "/") for k in ("source", "destination"))
        names = [source] if item.tag == "file" else [n for n in package.namelist() if n.startswith(source + "/")]
        if not names:
            sys.exit(f"The installer asks for {source}, which isn't in the zip.")
        for name in names:
            target = to if item.tag == "file" else (to + "/" if to else "") + name[len(source) + 1:]
            if target in installed:
                sys.exit(f"The installer installs {target} twice.")
            installed[target] = package.read(name)
    return installed


def check(path: Path, mains: list[tuple[Path, dict]], patches: list[tuple[Path, dict]]) -> int:
    """Plays every combination of choices. Returns how many there are."""
    label = lambda data: f"{data['name']} {data['version']}"
    count = 0
    with zipfile.ZipFile(path) as package:
        for main in mains:
            for picked in itertools.chain(*(itertools.combinations(patches, n) for n in range(len(patches) + 1))):
                expected = {str(p.relative_to(main[0]).as_posix()): p.read_bytes() for p in files_of(main[0])}
                expected |= {d["plugin"]: (folder / d["plugin"]).read_bytes() for folder, d in picked}
                chosen = {label(d) for _, d in picked} | ({label(main[1])} if len(mains) > 1 else set())
                if play(package, chosen) != expected:
                    sys.exit(f"The installer installs the wrong files for {sorted(chosen) or 'no patches'}.")
                count += 1
    return count


def files_of(folder: Path) -> list[Path]:
    return [p for p in sorted(folder.rglob("*")) if p.is_file() and p.name != "about.json"]


def build(output: Path, root: Path = ROOT) -> Path:
    version = read_version(root)
    mains = read_folders("main", ("name", "plugin", "scripts", "summary"), root)
    patches = read_folders("patches", ("name", "plugin", "summary", "made_for", "needs"), root)
    if not mains:
        sys.exit("main/ is empty.")
    check_versions(version, root)
    content = {"fomod/info.xml": as_bytes(info_xml(version, mains[0][1]["summary"])),
               "fomod/ModuleConfig.xml": as_bytes(config_xml(mains, patches)),
               FIRST: read_me(version, mains, patches).encode("utf-8")}
    content |= {name: (root / name).read_bytes() for name in ALSO}
    content |= {p.relative_to(root).as_posix(): p.read_bytes() for folder, _ in mains for p in files_of(folder)}
    content |= {(folder / d["plugin"]).relative_to(root).as_posix(): (folder / d["plugin"]).read_bytes() for folder, d in patches}
    output.mkdir(parents=True, exist_ok=True)
    path = output / f"ESC-Every-Spell-Counts-{version}.zip"
    with zipfile.ZipFile(path, "w") as package:
        for name in sorted(content, key=lambda n: (not n.startswith("fomod/"), n)):
            entry = zipfile.ZipInfo(name, STAMP)
            entry.compress_type, entry.external_attr = zipfile.ZIP_DEFLATED, 0o644 << 16
            package.writestr(entry, content[name])
    count = check(path, mains, patches)
    notes = [f"Installer {version}, for OpenMW 0.51 or newer. Download the zip below and install it with your mod manager, "
             f"or unzip it and follow *{FIRST}*.", "", "| Part | Version | Made for |", "| --- | --- | --- |"]
    notes += [f"| {d['name']} | {d['version']} | Morrowind, Tribunal, Bloodmoon |" for _, d in mains]
    notes += [f"| {kind_of(d)}: {d['name']} | {d['version']} | {d['made_for']} |" for _, d in patches]
    notes += ["", f"[What changed]({WEBSITE}/blob/main/CHANGELOG.md)", ""]
    (output / "notes.md").write_text("\n".join(notes), encoding="utf-8")
    print(f"Built {path.name}: {len(content)} files, {path.stat().st_size // 1024} KB. "
          f"Played {count} combinations of choices; the installed files are right.")
    return path


def main() -> int:
    parser = argparse.ArgumentParser(description="Builds the FOMOD installer.")
    parser.add_argument("--output", type=Path, default=ROOT / "dist", help="folder for the zip (default: dist)")
    build(parser.parse_args().output)
    return 0


if __name__ == "__main__":
    sys.exit(main())
