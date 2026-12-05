# Claude Token Saver

A lightweight Claude Skill and offline mobile toolbox for concise answers,
minimal code changes, structured debugging, and compact conversation handoffs.

This project does **not** provide unlimited tokens, free Claude usage, extra
context capacity, or a way around usage and billing restrictions.

## Features

- Claude Skill with progressive reference loading
- Concise, coding, debugging, learning, and full-answer modes
- Structured conversation handoffs
- Minimal-diff coding instructions
- Offline mobile web app
- Browser-local saving with `localStorage`
- Markdown and JSON exports
- Rough token estimator
- Python handoff generator
- Repository validator and automated tests
- No runtime dependencies, frameworks, tracking, or API keys

## Use the Claude Skill

Only the `token-saver` directory is needed for the Skill.

1. Open the Skills settings in your Claude app or on claude.ai.
2. Choose the option to add or upload a custom Skill.
3. Provide the `token-saver` directory using the import method supported by
   your version.
4. Enable the Skill.
5. Try: `Use token-saver and answer in short mode.`

Some Claude versions require a locally created ZIP for Skill upload. This
repository does not contain a ZIP. If required, compress only the
`token-saver` directory on your device, preserving this structure:

```text
token-saver/
└── SKILL.md
```

Do not upload the entire repository as the Skill.

## Use the web toolbox with GitHub Pages

1. Open the repository on GitHub.
2. Go to **Settings → Pages**.
3. Under **Build and deployment**, select **Deploy from a branch**.
4. Select the `main` branch and `/(root)` folder.
5. Save and wait for deployment.
6. Open:

```text
https://YOUR-USERNAME.github.io/REPOSITORY-NAME/web/
```

The web app is a companion tool. It does not connect to Claude or use an API.

## Commands

- `short`: shortest correct answer
- `normal`: balanced default
- `compact`: create a conversation handoff
- `continue`: continue from a handoff
- `code`: produce a minimal code change
- `debug`: use structured debugging
- `full`: prioritize completeness

## Python tools

These tools use only the Python standard library.

Estimate text size:

```bash
python token-saver/scripts/estimate_tokens.py README.md
```

Read from standard input and emit JSON:

```bash
cat notes.txt | python token-saver/scripts/estimate_tokens.py --json
```

Build a handoff:

```bash
python token-saver/scripts/build_handoff.py handoff.json -o handoff.md
```

Example `handoff.json`:

```json
{
  "goal": "Finish the mobile toolbox",
  "completed": [
    "Created the interface",
    "Added local saving"
  ],
  "current_state": "The app works but needs testing",
  "facts": [
    "No dependencies",
    "Must work on a phone"
  ],
  "files": [
    "web/index.html",
    "web/app.js"
  ],
  "errors": [],
  "next_step": "Run validation and browser tests"
}
```

Validate the repository:

```bash
python token-saver/scripts/validate_skill.py
```

Run tests:

```bash
python -m unittest discover -s tests -v
```

## Privacy

The web app stores form data only in your browser's local storage. It makes no
API requests and contains no analytics. Do not place passwords, API keys,
private keys, session cookies, or other secrets in handoffs.

## Mobile repository editing

On GitHub's mobile website, use **Add file → Create new file**. Enter the full
path, such as `web/app.js`, as the filename. GitHub creates the folders
automatically. Repeat for each file.