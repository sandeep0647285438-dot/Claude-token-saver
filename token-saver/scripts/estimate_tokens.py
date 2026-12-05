#!/usr/bin/env python3
"""Print rough token statistics for text files or standard input.

This is a heuristic, not Claude's tokenizer. Do not use it for exact billing
or context-window calculations.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from pathlib import Path


def estimate_tokens(text: str) -> int:
    """Return a deliberately rough token estimate."""
    if not text:
        return 0

    words = re.findall(r"\S+", text, flags=re.UNICODE)
    character_estimate = math.ceil(len(text) / 4)
    word_estimate = math.ceil(len(words) * 1.3)
    return max(1, character_estimate, word_estimate)


def analyze(text: str) -> dict[str, int]:
    return {
        "characters": len(text),
        "words": len(text.split()),
        "lines": text.count("\n") + 1 if text else 0,
        "estimated_tokens": estimate_tokens(text),
    }


def read_inputs(filenames: list[str]) -> dict[str, str]:
    if not filenames:
        return {"stdin": sys.stdin.read()}

    contents: dict[str, str] = {}
    for filename in filenames:
        path = Path(filename)
        contents[str(path)] = path.read_text(encoding="utf-8")
    return contents


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Roughly estimate tokens in UTF-8 text files or stdin."
    )
    parser.add_argument(
        "files",
        nargs="*",
        help="Files to analyze. Reads standard input when omitted.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Print machine-readable JSON.",
    )
    args = parser.parse_args()

    try:
        inputs = read_inputs(args.files)
    except (OSError, UnicodeError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    results = {name: analyze(text) for name, text in inputs.items()}

    if args.json:
        print(json.dumps(results, indent=2))
    else:
        for name, stats in results.items():
            print(
                f"{name}: ~{stats['estimated_tokens']} tokens, "
                f"{stats['words']} words, "
                f"{stats['characters']} characters, "
                f"{stats['lines']} lines"
            )
        print("Note: estimates are approximate, not Claude tokenizer output.")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())