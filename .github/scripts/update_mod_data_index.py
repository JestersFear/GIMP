"""Validate provider pages and generate the mod-data index."""
import argparse
from pathlib import Path
import re
import sys


DIRECTORY = Path(__file__).resolve().parents[2] / "mod-data-repository"
START = "<!-- BEGIN GENERATED INDEX -->"
END = "<!-- END GENERATED INDEX -->"
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
MOD_ID_ROW = re.compile(r"^\|\s*`modid`\s*\|\s*String\s*\|\s*`([A-Za-z0-9][A-Za-z0-9_.-]*)`\s*\|\s*$", re.MULTILINE)


def generate(directory):
    index = directory / "README.md"
    original = index.read_text(encoding="utf-8")
    if original.count(START) != 1 or original.count(END) != 1 or original.index(START) > original.index(END):
        raise ValueError(f"{index.name}: expected one ordered pair of generated index markers")
    entries = []
    providers = {}
    for page in sorted(directory.glob("*.md")):
        if page == index:
            continue
        if page.is_symlink() or not SLUG.fullmatch(page.stem):
            raise ValueError(f"{page.name}: use a regular file with a lowercase, hyphenated name")
        content = page.read_text(encoding="utf-8")
        heading = re.match(r"# ([^\n]+)", content)
        identifiers = set(MOD_ID_ROW.findall(content))
        if not heading or not heading[1].strip() or len(identifiers) != 1:
            raise ValueError(f"{page.name}: expected a mod name heading and one consistent modid")
        identifier = identifiers.pop()
        previous = providers.get(identifier.casefold())
        if previous is not None:
            raise ValueError(f"{page.name}: duplicate modid {identifier!r}, already listed in {previous}")
        providers[identifier.casefold()] = page.name
        entries.append((heading[1].strip(), identifier, page.name))

    rows = ["| Mod | Provider ID |", "|---|---|"]
    for title, identifier, filename in sorted(entries, key=lambda row: (row[0].casefold(), row[2])):
        label = re.sub(r"([\\\[\]|`*_<>])", r"\\\1", title)
        rows.append(f"| [{label}]({filename}) | `{identifier}` |")
    return original[:original.index(START) + len(START)] + "\n" + "\n".join(rows) + "\n" + original[original.index(END):]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Require the committed index to match")
    args = parser.parse_args()
    try:
        index = DIRECTORY / "README.md"
        updated = generate(DIRECTORY)
        if updated != index.read_text(encoding="utf-8"):
            if args.check:
                raise ValueError("The mod-data index needs regeneration. Run .github/scripts/update_mod_data_index.py.")
            index.write_text(updated, encoding="utf-8", newline="\n")
        print("Mod-data entries and index are valid.")
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
