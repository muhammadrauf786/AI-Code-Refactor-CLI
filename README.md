# Day 016 - AI Code Refactor CLI

**Engineering Tooling** designed to detect high cyclomatic complexity and offer LLM-assisted refactors with visual git-style diffs.

## Features
- Scans Python files using `ast` for overly complex functions.
- Connects to OpenAI to rewrite nested logic into cleaner code.
- Colorized diff generation via `difflib`.
- Safely backups files with `.bak` before applying changes.

## Setup
```bash
pip install -r requirements.txt
```

Set your `OPENAI_API_KEY` in `.env` or environment variables.

## Usage
```bash
python -m src.cli path/to/script.py
```

> **White-Hat Educational Disclaimer:** This tool automatically parses and modifies files on disk. Always version-control your work and run tests after letting the AI rewrite your code to ensure no business logic was changed.
