# Handoff Format

A handoff should let another chat continue with minimal repeated explanation.

## Required sections

### Goal
State the outcome the user wants, not merely the latest message.

### Completed work
List concrete results. Distinguish completed work from suggestions.

### Current state
Describe what currently exists and whether it works.

### Important facts and constraints
Include versions, platforms, decisions, user preferences, and restrictions.

### Relevant files
List filenames and their purposes. Include code only when essential.

### Errors and open problems
Preserve exact error messages. Do not convert an unresolved problem into a solved one.

### Next action
Give one specific action the next chat should take.

## Quality checks

Before returning a handoff:

- Remove secrets.
- Remove repeated conversation.
- Preserve uncertainty.
- Do not claim tests were run when they were not.
- Keep it under 300 words unless the user requests otherwise.
- Put the handoff in one copyable Markdown block.