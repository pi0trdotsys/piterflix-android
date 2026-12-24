#!/usr/bin/env python3
"""Fails when a text exists in English only, when placeholders differ, or when Polish is typed straight into Kotlin code."""
import pathlib
import re
import sys
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parent.parent
TAGS = ("string", "plurals", "string-array")
PLACEHOLDER = re.compile(r"%(?:\d+\$)?[-+0,.\d]*[a-zA-Z]")
POLISH = re.compile("[ąćęłńóśźżĄĆĘŁŃÓŚŹŻ]")


def load(folder):
    found = {}
    for file in sorted(folder.glob("*.xml")):
        for element in ET.parse(file).getroot():
            if element.tag in TAGS and element.get("translatable") != "false":
                found[element.tag, element.get("name")] = element
    return found


def neutral(name, element):
    """Arrays of stored values, or of links to texts that are translated on their own."""
    items = [item.text or "" for item in element]
    return element.tag == "string-array" and (
        name.endswith("_values") or all(i.startswith("@") or re.fullmatch(r"[a-z0-9-]+", i) for i in items)
    )


def placeholders(element):
    texts = [item.text or "" for item in element] if element.tag == "plurals" else ["".join(element.itertext())]
    # A lone %s and %1$s mean the same.
    found = [PLACEHOLDER.findall(t) for t in texts]
    return {tuple(sorted(f)) if len(f) > 1 else tuple(re.sub(r"\d+\$", "", p) for p in f) for f in found}


problems = []
for english_dir in sorted(ROOT.glob("**/src/main/res/values")):
    if "build" in english_dir.relative_to(ROOT).parts:
        continue
    english, polish = load(english_dir), load(english_dir.with_name("values-pl"))
    module = english_dir.relative_to(ROOT).parts[0]
    for (tag, name), element in english.items():
        other = polish.get((tag, name))
        if other is None:
            if not neutral(name, element):
                problems.append(f"{module}: {tag} {name} has no Polish text")
        elif tag != "string-array" and placeholders(element) != placeholders(other):
            problems.append(f"{module}: {tag} {name} has different placeholders")
        elif tag == "string-array" and len(element) != len(other):
            problems.append(f"{module}: {tag} {name} has a different number of items")
        elif tag == "plurals" and {i.get("quantity") for i in other} != {"one", "few", "many", "other"}:
            problems.append(f"{module}: {tag} {name} needs one, few, many and other in Polish")
    problems += [f"{module}: {tag} {name} exists only in Polish" for tag, name in polish if (tag, name) not in english]

for file in sorted(ROOT.glob("**/src/main/**/*.kt")):
    if "dummy" in file.parts:
        continue
    for number, line in enumerate(file.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip().startswith(("//", "*", "/*")) and any(POLISH.search(t) for t in re.findall(r'"([^"]*)"', line)):
            problems.append(f"{file.relative_to(ROOT)}:{number}: Polish text in code")

print("\n".join(problems) or "English and Polish texts match.")
sys.exit(bool(problems))
