from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def load_module(name: str, relative_path: str):
    path = ROOT / relative_path
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Cannot load {path}")

    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


estimate_tool = load_module(
    "estimate_tokens",
    "token-saver/scripts/estimate_tokens.py",
)
handoff_tool = load_module(
    "build_handoff",
    "token-saver/scripts/build_handoff.py",
)


class EstimateTokenTests(unittest.TestCase):
    def test_empty_text(self):
        self.assertEqual(estimate_tool.estimate_tokens(""), 0)

    def test_nonempty_text(self):
        self.assertGreater(
            estimate_tool.estimate_tokens("Save tokens on mobile."),
            0,
        )

    def test_statistics(self):
        stats = estimate_tool.analyze("first line\nsecond line")
        self.assertEqual(stats["lines"], 2)
        self.assertEqual(stats["words"], 4)
        self.assertGreater(stats["estimated_tokens"], 0)


class HandoffTests(unittest.TestCase):
    def test_builds_required_sections(self):
        result = handoff_tool.build_handoff(
            {
                "goal": "Finish the mobile toolbox",
                "completed": ["Created the interface"],
                "facts": "No dependencies",
                "next_step": "Run the tests",
            }
        )

        self.assertIn("# Conversation Handoff", result)
        self.assertIn("## Goal", result)
        self.assertIn("- Finish the mobile toolbox", result)
        self.assertIn("- Created the interface", result)
        self.assertIn("## Next action", result)

    def test_goal_is_required(self):
        with self.assertRaises(ValueError):
            handoff_tool.build_handoff({})

    def test_empty_sections_are_explicit(self):
        result = handoff_tool.build_handoff({"goal": "Test"})
        self.assertIn("- None provided.", result)


if __name__ == "__main__":
    unittest.main()