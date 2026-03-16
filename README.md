# AI Code Reviewer

A lightweight, rule-based Python tool that simulates how AI systems evaluate code quality. It analyzes a Python snippet and returns a list of improvement suggestions — no external dependencies required.

---

## How the Analysis Works

The reviewer applies three independent rule checks against the submitted source code:

1. Print statement detection  
   Scans each line with a regex pattern. Any bare `print()` call is flagged in favor of the `logging` module, which supports log levels, formatting, and output routing.

2. Long function detection  
   Parses the code into an Abstract Syntax Tree (AST) and measures the line span of every function or async function. Functions exceeding 20 lines are flagged as candidates for refactoring.

3. Missing docstring detection  
   Walks the AST and checks whether each function, async function, or class has a docstring as its first statement. Missing docstrings are flagged to encourage self-documenting code.

Each rule returns a list of suggestion strings. The analyzer collects all results and prints them as a review report.

---

## Usage

```bash
python reviewer.py
```

Paste your code at the prompt, then type `END` on a blank line to submit.

---

## Example Code Snippet

```python
class DataProcessor:
    def process(self, data):
        result = []
        for item in data:
            if item > 0:
                result.append(item * 2)
            else:
                result.append(0)
        print("Processing complete")
        print(f"Items processed: {len(result)}")
        return result
```

---

## Example Review Output

```
=== AI Code Reviewer ===
Paste your Python code below. Enter a blank line followed by END to finish.

--- Review Results ---
  • Line 9: Avoid using `print()` for logging. Use the `logging` module instead.
  • Line 10: Avoid using `print()` for logging. Use the `logging` module instead.
  • Line 2: Function `process` is missing a docstring.
  • Line 1: Class `DataProcessor` is missing a docstring.
```

---

## Relevance to AI Model Training and Code Evaluation

This project mirrors concepts used in real AI-assisted code review systems:

- Rule extraction: Each check encodes a known best practice as a discrete, testable rule — similar to how labeled training data encodes human judgment.
- AST-based analysis: Parsing code into a structured tree is the same foundation used by tools like GitHub Copilot and SonarQube to understand code semantics beyond plain text.
- Suggestion generation: Mapping detected patterns to human-readable feedback reflects the output format of fine-tuned code LLMs (e.g., CodeBERT, CodeT5).
- Modular rules: Adding a new rule is as simple as writing a new function — the same plug-in pattern used in linters like `pylint` and `flake8`, which are often used to generate training labels for AI models.
