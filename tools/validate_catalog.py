#!/usr/bin/env python3
"""Checks catalog/projects/*: required fields, asset references, Play URL and theme contrast."""
import json
import re
import sys
from pathlib import Path

PROJECTS = Path(__file__).resolve().parent.parent / "catalog" / "projects"


def luminance(h: str) -> float:
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def contrast(a: str, b: str) -> float:
    hi, lo = sorted((luminance(a), luminance(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def check(folder: Path) -> list:
    errors = []
    try:
        p = json.loads((folder / "project.json").read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        return [f"project.json unreadable: {e}"]
    errors += [f"missing field '{k}'" for k in ("id", "name", "type", "tagline", "description") if not p.get(k)]
    if p.get("id") != folder.name:
        errors.append("'id' must equal the folder name")
    refs = re.findall(r"""src=["']assets/([^"']+)""", p.get("description", "")) + p.get("screenshots", [])
    errors += [f"missing asset {r}" for r in sorted(set(refs)) if not (folder / "assets" / r).is_file()]
    url = p.get("play_store_url")
    if url:
        if url != f"https://play.google.com/store/apps/details?id={p.get('package')}":
            errors.append("play_store_url does not match 'package'")
        if not (folder / "privacy.md").is_file():
            errors.append("Play Store app has no privacy.md")
    theme = p.get("theme")
    if theme:
        for key, background in (("brand", None), ("accent_light", "#ffffff"), ("accent_dark", "#131b2e")):
            value = theme.get(key, "")
            if not re.match(r"^#[0-9a-fA-F]{6}$", value):
                errors.append(f"theme.{key} must be #rrggbb")
            elif background and contrast(value, background) < 4.5:
                errors.append(f"theme.{key} {value} is below 4.5:1 contrast on {background}")
    return errors


def main() -> int:
    failed = [f"{d.name}: {e}" for d in sorted(PROJECTS.iterdir()) if d.is_dir() for e in check(d)]
    print("\n".join(failed) or "catalog OK")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
