#!/usr/bin/env python3
"""Validate the skill layout and keep the repository lightweight."""

from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SKILL_DIR = ROOT / "token-saver"
MAX_FILE_BYTES = 500_000
MAX_REPOSITORY_BYTES = 2_000_000


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    if not text.startswith("---\n"):
        raise ValueError("SKILL.md must start with YAML frontmatter.")

    closing = text.find("\n---\n", 4)
    if closing == -1:
        raise ValueError("SKILL.md frontmatter is not closed.")

    values: dict[str, str] = {}
    for raw_line in text[4:closing].splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        if ":" not in raw_line:
            raise ValueError(f"Invalid frontmatter line: {raw_line}")

        key, value = raw_line.split(":", 1)
        values[key.strip()] = value.strip().strip('"').strip("'")

    return values, text[closing + 5 :]


def main() -> int:
    errors: list[str] = []
    skill_file = SKILL_DIR / "SKILL.md"

    if not skill_file.is_file():
        errors.append("Missing token-saver/SKILL.md")
    else:
        try:
            text = skill_file.read_text(encoding="utf-8")
            metadata, body = parse_frontmatter(text)

            name = metadata.get("name", "")
            description = metadata.get("description", "")

            if not re.fullmatch(r"[a-z0-9-]{1,64}", name):
                errors.append("Skill name must use lowercase letters, numbers, and hyphens.")
            if name != SKILL_DIR.name:
                errors.append("Skill name must match the token-saver directory name.")
            if "claude" in name or "anthropic" in name:
                errors.append("Skill name contains a reserved product name.")
            if not description:
                errors.append("Skill description is empty.")
            if len(description) > 1024:
                errors.append("Skill description exceeds 1024 characters.")
            if not body.strip():
                errors.append("SKILL.md has no instructions after its frontmatter.")
        except (OSError, UnicodeError, ValueError) as exc:
            errors.append(str(exc))

    required = [
        "token-saver/references/commands.md",
        "token-saver/references/handoff-format.md",
        "token-saver/references/saving-rules.md",
        "token-saver/templates/handoff.md",
        "token-saver/templates/code-change.md",
        "token-saver/templates/bug-fix.md",
        "web/index.html",
        "web/styles.css",
        "web/app.js",
        "web/service-worker.js",
        "web/manifest.webmanifest",
    ]

    for relative in required:
        if not (ROOT / relative).is_file():
            errors.append(f"Missing {relative}")

    files = [
        path
        for path in ROOT.rglob("*")
        if path.is_file() and ".git" not in path.parts
    ]
    total_size = sum(path.stat().st_size for path in files)

    for path in files:
        if path.stat().st_size > MAX_FILE_BYTES:
            errors.append(f"File is unexpectedly large: {path.relative_to(ROOT)}")

    if total_size > MAX_REPOSITORY_BYTES:
        errors.append("Repository exceeds the lightweight two-MB limit.")

    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1

    print(
        f"OK: skill structure is valid; "
        f"{len(files)} files, {total_size / 1024:.1f} KiB total."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())