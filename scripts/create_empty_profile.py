#!/usr/bin/env python3
"""
Create an empty dinosaur profile and note from templates.

Usage:
  python scripts/create_empty_profile.py Gallimimus
"""

from pathlib import Path
import json
import re
import sys
from datetime import date

ROOT = Path(__file__).resolve().parents[1]

def slugify(name: str) -> str:
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", name.strip().lower()).strip("-")
    return slug or "unnamed-dinosaur"

def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: python scripts/create_empty_profile.py <Dinosaur Name>")
        return 1

    name = " ".join(sys.argv[1:]).strip()
    slug = slugify(name)

    profile_template = json.loads((ROOT / "templates/dinosaur_profile.template.json").read_text(encoding="utf-8"))
    profile_template["name"] = name
    profile_template["short_description"] = ""
    profile_template["source"]["retrieved_at"] = str(date.today())

    profile_path = ROOT / "data" / "profiles" / f"{slug}.json"
    note_path = ROOT / "data" / "notes" / f"{slug}.md"

    if profile_path.exists() or note_path.exists():
        print(f"Profile or note already exists for {slug}.")
        return 1

    profile_path.write_text(json.dumps(profile_template, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    note = (ROOT / "templates/wiki_note.template.md").read_text(encoding="utf-8").replace("{{name}}", name).replace("{{short_description}}", "")
    note_path.write_text(note, encoding="utf-8")

    print(f"Created {profile_path}")
    print(f"Created {note_path}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
