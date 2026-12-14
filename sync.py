"""Build a Korean resource file for a checkout from a known English baseline."""
import argparse
from pathlib import Path
import re
from xml.etree import ElementTree as ET


def catalog(path):
    tree = ET.parse(path)
    data = {}
    for entry in tree.findall("data"):
        key = entry.attrib["name"]
        if key in data or not entry.findtext("value"):
            raise ValueError(f"Duplicate key or empty string in {path}: {key}")
        data[key] = entry.findtext("value")
    if not data:
        raise ValueError(f"No entries in {path}")
    return tree, data


def slots(text):
    return sorted(re.findall(r"\{[^{}]+\}|%[0-9$#.+-]*[a-zA-Z]", text))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("english", type=Path, help="Upstream en-us/Resources.resw")
    parser.add_argument("output", type=Path, help="New file, never overwritten")
    args = parser.parse_args()
    here = Path(__file__).resolve().parent
    _, base = catalog(here / "English.resw")
    _, ko = catalog(here / "Korean.resw")
    tree, current = catalog(args.english)
    if base.keys() != ko.keys():
        raise ValueError("Baseline keys differ")
    reused = 0
    for entry in tree.findall("data"):
        key = entry.attrib["name"]
        if base.get(key) != current[key]:
            print("Review", key)
            continue
        if slots(current[key]) != slots(ko[key]):
            raise ValueError(f"Placeholder mismatch for {key}")
        entry.find("value").text = ko[key]
        reused += 1
    with args.output.open("xb") as out:
        tree.write(out, encoding="utf-8", xml_declaration=True)
    print(f"{reused} reused, {len(current)-reused} English fallbacks")


if __name__ == "__main__":
    main()
