# Product Requirements Document (PRD)

**Project Title:** Day 016 - AI Code Refactor CLI
**Category:** Python - AI-Assisted OS & File Automation
**Target Audience:** Software Engineers, Tech Leads.

## 1. Executive Summary & Objective
The "AI Code Refactor CLI" is a static-analysis enhancement tool. While standard linters (like `flake8` or `eslint`) point out syntax or styling issues, this tool reads ugly or inefficient code and uses an LLM to rewrite it into a cleaner, more pythonic (or idiomatic) version. It focuses on reducing cyclomatic complexity (e.g., deeply nested `if/else` statements).

## 2. Core Features & Capabilities
- **Complexity Detection:** Uses Python's `ast` (Abstract Syntax Tree) module to find functions with high cyclomatic complexity.
- **AI Refactoring:** Sends complex functions to the OpenAI API (via `AI_Core_Utilities`) asking for a refactored, simplified version without changing the core logic.
- **Diff Generation:** Instead of silently overwriting the code, it uses `difflib` to present a colorful `git`-style diff in the terminal for user review.
- **Interactive Apply:** Prompts the user `(y/N)` before applying the refactored code to the original file.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Paradigm:** OOP with NodeVisitors for traversing the AST.
- **Argument Parsing:** `argparse`.
- **Dependencies:** `python-dotenv`, `openai`, `colorama` (for diff colors).

### 3.1 Required Directory Structure
```text
Day_016_AI_Code_Refactor_CLI/
├── Day_016_AI_Code_Refactor_CLI_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   ├── __init__.py
│   ├── ast_analyzer.py
│   ├── ai_refactor.py
│   └── cli.py
└── tests/
    ├── __init__.py
    └── test_ast.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** "Engineering Tooling" style. Includes before/after code snippets in the README.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Initial setup for AI Refactor CLI`.
  - **Commit 2:** Message: `Implement AST parsing for complexity detection`.
  - **Commit 3:** Message: `Add OpenAI integration and colorized diff output`.

## 5. Security & Edge Cases
- **Logic Alteration:** The LLM might inadvertently change the logic of the code. The tool must warn users to run their unit tests *after* applying any AI refactor.
- **File Backups:** Automatically creates a `.bak` backup of the target file before applying the changes.
