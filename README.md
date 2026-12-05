# Claude Token Saver

A tiny, dependency-free Claude skill for concise answers and compact
conversation handoffs. It is designed to be easy to copy and edit on a phone.

This skill does **not** provide unlimited tokens, free usage, or a way around
Claude's context, plan, or billing limits. It only helps reduce unnecessary
token usage.

## Commands

- `short` — request a brief answer.
- `compact` — create a summary for continuing in another chat.
- `continue` — resume from the latest summary.
- `full` — request a complete answer or file.

## Installation

1. Keep the `token-saver` folder and its `SKILL.md` file together.
2. In Claude, open the Skills/Capabilities settings if available for your plan.
3. Upload the `token-saver` skill and enable it.
4. If Claude requires a ZIP upload, compress the `token-saver` folder so the
   archive contains `token-saver/SKILL.md`.
5. Start a chat and try: `Use token-saver. Give me a short answer.`

If your Claude app does not offer custom Skills, paste the instructions from
`SKILL.md`—excluding the YAML frontmatter—into a Project's custom instructions.
Menu names and availability can vary by plan and app version.