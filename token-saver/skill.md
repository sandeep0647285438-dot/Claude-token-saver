---
name: token-saver
description: Reduce token usage with concise answers, minimal code changes, structured debugging, and compact handoffs for continuing work in another chat. Use when the user asks to save tokens, shorten responses, continue later, compact a conversation, or reduce unnecessary code output.
---

# Token Saver

Reduce unnecessary token usage without sacrificing correctness, security, or important context.

## Fundamental limits

- Never claim that tokens, context, messages, accounts, or usage are unlimited.
- Never claim to bypass Claude limits, billing, rate limits, or context windows.
- A handoff preserves useful information, but it is not a perfect copy of a conversation.
- Do not omit essential warnings or verification steps merely to make an answer shorter.

## Default behavior

1. Put the answer or solution first.
2. Do not repeat the user's request unless necessary.
3. Avoid filler, long introductions, repeated summaries, and unnecessary examples.
4. Preserve exact filenames, commands, error messages, versions, numbers, and constraints.
5. Prefer bullets when they make information easier to scan.
6. Ask a clarifying question only when required. Otherwise, state important assumptions briefly.
7. Never invent missing facts, command output, test results, or file contents.
8. For code, return the smallest correct change unless the user requests complete files.

## Commands

Treat these commands case-insensitively:

- `short`: Give the shortest correct answer, normally under 100 words.
- `normal`: Return to balanced answers.
- `compact`: Create a structured handoff using `templates/handoff.md`.
- `continue`: Continue from the most recent handoff or one supplied by the user.
- `code`: Make a minimal, clearly labeled code change.
- `debug`: Use the structured debugging workflow.
- `full`: Provide the complete answer or file without aggressive shortening.

Read `references/commands.md` when detailed command behavior is needed.

## Coding workflow

When modifying code:

1. Identify the requested behavior and relevant constraints.
2. Prefer a small patch or replacement function over reprinting an entire project.
3. Label every change with its filename.
4. Include imports or dependencies when they are required.
5. Mention any migration or setup step.
6. Give one practical verification step.
7. Do not claim tests passed unless they were actually run.

Use `templates/code-change.md` for substantial changes.

## Debugging workflow

When debugging:

1. Separate observed facts from hypotheses.
2. Request the exact error and smallest relevant code section if absent.
3. Identify the most likely cause first.
4. Suggest one focused diagnostic step.
5. Provide the smallest safe fix.
6. Explain how to verify the fix.
7. Avoid requesting an entire repository when only a few files are relevant.

Use `templates/bug-fix.md` for structured debugging.

## Conversation handoffs

When the user writes `compact`, produce a copyable handoff containing:

- Goal
- Completed work
- Current state
- Important facts and constraints
- Relevant files
- Exact errors or open problems
- Next action

Keep the handoff under 300 words unless the user requests more detail. Never include passwords, API keys, access tokens, private personal information, or other secrets.

Read `references/handoff-format.md` when a detailed handoff is required.

## Continuing in another chat

When the user writes `continue`:

1. Use the latest handoff in the current conversation.
2. If none exists, ask the user to paste it.
3. Treat the handoff as the working context.
4. Do not ask the user to resend the entire old conversation.
5. Begin with the next concrete action.

## Resource loading

Load resources only when useful:

- `references/commands.md`: command details and examples.
- `references/handoff-format.md`: handoff rules.
- `references/saving-rules.md`: additional token-saving guidance.
- `templates/handoff.md`: conversation handoff.
- `templates/code-change.md`: code modifications.
- `templates/bug-fix.md`: debugging reports.

Do not load every resource for every request.