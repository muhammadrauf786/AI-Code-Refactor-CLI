# AI Code Refactor CLI: Simplify Complex Python, Honest Limits

A small Python sketch: scan a file for the highest naive branch-score function above a threshold, send that function to a model, show a colourised diff, and apply only after typed approval with a backup first. Read the limits before trusting a rewrite.

Write-up with honest limits: https://muhammadrauf.com/ai-code-refactor-cli-cyclomatic-complexity/

## Honest scope

- Credit: local scan, configurable threshold, low temperature, raw-code prompt, colour diff before writing, cancellation by default, warning to run tests, and a backup before replacement.
- Async functions are missed, verified. Nested branches count in both outer and inner functions, match cases add nothing, with blocks add points, and try plus handler adds two, verified. The score is a naive branch counter, not settled cyclomatic complexity.
- Only the highest scoring function is offered, verified. Imports, decorators, class context, helpers, callers and tests are not sent. A method reply can dedent out of its class, verified.
- The reply is trusted word for word. Empty and invalid Python, prose and an unexpected fence label are accepted, verified. No parse, name, signature, async, complexity or truncation check exists.
- Approval writes without verification. Empty replacement deletes the function and invalid syntax is celebrated, verified. Existing backups are overwritten, line endings and the final blank line are normalised, verified.
- Source is uploaded unfenced with no preview, redaction or size cap. A 200,066 character function was sent whole in stubbed execution, verified.

## Installation

```bash
git clone https://github.com/muhammadrauf786/AI-Code-Refactor-CLI.git
cd AI-Code-Refactor-CLI
pip install -r requirements.txt
python -m src.cli path/to/script.py --threshold 5
```

Set OPENAI_API_KEY in the environment or a local .env file. The selected function is sent to the model provider. Use only on version-controlled code, read every diff line, and run your test suite after any approved rewrite.

## Testing

Checked 28 December 2026. All six Python files compile and the committed analyser test passes when run directly. Behaviour exercised on invented temporary files with model, environment and colour libraries stubbed: async missed, nested double counting, match ignored, decorator range excluded, empty and invalid replies accepted, method dedent, only highest offered, yes cancelling, backup overwrite, line ending normalisation, syntax and directory crashes. The suite was not run as a suite because pytest and the runtime libraries are not installed in the check environment. No live model call was made and no real project file was touched.

## Build order

1. Measure async and nested functions honestly, count match cases, label the metric accurately.
2. Send decorators, imports, class context, helpers and tests with preview and redaction.
3. Parse and validate replies, preserve indentation and signature, reject empty or prose output.
4. Run targeted tests before and after, remeasure complexity, show results beside the diff.
5. Timestamp backups, preserve line endings, recheck file hash, write atomically, restore on failed checks.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Keep honest limits explicit in any change.

## License

MIT, see [LICENSE](LICENSE).
