# /// script
# requires-python = ">=3.10"
# dependencies = ["pyyaml>=6"]
# ///
"""Checks what a schema cannot: the references between the dataset's files."""

import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent


def load(path: Path):
    with path.open(encoding="utf-8") as f:
        return yaml.safe_load(f)


def check_rules(categories: set[str], errors: list[str]) -> set[str]:
    """Unique tech ids and aliases; every rule's folder is a category."""
    seen: dict[str, Path] = {}
    for path in sorted((ROOT / "techs").glob("*/*.yaml")):
        rule = load(path) or {}
        rel = path.relative_to(ROOT)
        category = rule.get("type") or path.parent.name
        if category not in categories:
            errors.append(f"{rel}: category {category!r} is not in config/categories.yaml")
        for key in [rule.get("tech")] + list(rule.get("aliases") or []):
            if not key:
                continue
            k = str(key).lower()
            if k in seen and seen[k] != path:
                errors.append(f"{rel}: {key!r} is already used by {seen[k].relative_to(ROOT)}")
            seen[k] = path
    return {str(load(p).get("tech")) for p in (ROOT / "techs").glob("*/*.yaml")}


def check_ecosystems(techs: set[str], errors: list[str]) -> None:
    """Unique ecosystem names; every tech an ecosystem names exists."""
    names: set[str] = set()
    for eco in load(ROOT / "config/ecosystems.yaml")["ecosystems"]:
        if eco["name"] in names:
            errors.append(f"config/ecosystems.yaml: ecosystem {eco['name']!r} twice")
        names.add(eco["name"])
        for tech in eco.get("techs") or []:
            if tech not in techs:
                errors.append(f"config/ecosystems.yaml: {eco['name']}: unknown tech {tech!r}")


def check_identities(errors: list[str]) -> None:
    """Unique identity ids across all identity files."""
    ids: set[str] = set()
    for path in sorted((ROOT / "identities").glob("*.yaml")):
        for entry in load(path) or []:
            if entry["id"] in ids:
                errors.append(f"{path.relative_to(ROOT)}: identity id {entry['id']!r} twice")
            ids.add(entry["id"])


def main() -> int:
    errors: list[str] = []
    categories = set(load(ROOT / "config/categories.yaml")["categories"])
    techs = check_rules(categories, errors)
    check_ecosystems(techs, errors)
    check_identities(errors)
    for e in errors:
        print(e, file=sys.stderr)
    print(f"references: {len(techs)} techs, {len(errors)} error(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
