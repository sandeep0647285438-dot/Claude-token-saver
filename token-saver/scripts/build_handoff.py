#!/usr/bin/env python3
"""Build a Markdown conversation handoff from a JSON object."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any


SECTIONS = [
    ("goal", "Goal"),
    ("completed", "Completed work"),
    ("current_state", "Current state"),
    ("facts", "Important facts and constraints"),
    ("files", "Relevant files"),
    ("errors", "Errors and open problems"),
    ("next_step", "Next action"),
]


def bullet_lines(value: Any) -> list[str]:
    if value is None:
        return []

    if isinstance(value, list):
        items = [str(item).strip() for item in value if str(item).strip()]
    else:
        items = [
            line.strip()
            for line in str(value).splitlines()
            if line.strip()
        ]

    bullets: list[str] = []
    for item in items:
        if re.match(r"^(?:[-*]|\d+\.)\s+", item):
            bullets.append(item)
        else:
            bullets.append(f"- {item}")
    return bullets


def build_handoff(data: dict[str, Any]) -> str:
    if not isinstance(data, dict):
        raise ValueError("The JSON root must be an object.")

    if not str(data.get("goal", "")).strip():
        raise ValueError("The JSON object must contain a non-empty 'goal'.")

    output = [
        "# Conversation Handoff",
        "",
        "Continue from this summary instead of resending the entire conversation.",
        "",
    ]

    for key, title in SECTIONS:
        output.append(f"## {title}")
        lines = bullet_lines(data.get(key))
        output.extend(lines or ["- None provided."])
        output.append("")

    output.extend(
        [
            "## Instructions for the next chat",
            "- Continue from this handoff and preserve its constraints.",
            "- Do not repeat completed work.",
            "- Begin with the next concrete action.",
            "- Ask for more information only when essential.",
            "",
        ]
    )

    return "\n".join(output).rstrip() + "\n"


def load_json(filename: str | None) -> Any:
    if not filename or filename == "-":
        return json.load(sys.stdin)

    with Path(filename).open("r", encoding="utf-8") as handle:
        return json.load(handle)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Convert a handoff JSON file into Markdown."
    )
    parser.add_argument(
        "input",
        nargs="?",
        help="Input JSON file. Use '-' or omit it to read standard input.",
    )
    parser.add_argument(
        "-o",
        "--output",
        help="Output Markdown file. Prints to standard output when omitted.",
    )
    args = parser.parse_args()

    try:
        data = load_json(args.input)
        markdown = build_handoff(data)

        if args.output:
            Path(args.output).write_text(markdown, encoding="utf-8")
        else:
            sys.stdout.write(markdown)
    except (OSError, UnicodeError, json.JSONDecodeError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())