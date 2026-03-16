"""
AI Code Reviewer - Rule-based code analysis tool.
"""

import ast
import re


# --- Rules ---

def check_print_statements(source: str) -> list[str]:
    """Flag print() calls that should be replaced with proper logging."""
    suggestions = []
    for i, line in enumerate(source.splitlines(), start=1):
        stripped = line.strip()
        if re.match(r'^print\s*\(', stripped):
            suggestions.append(
                f"Line {i}: Avoid using `print()` for logging. Use the `logging` module instead."
            )
    return suggestions


def check_long_functions(source: str, max_lines: int = 20) -> list[str]:
    """Flag functions that exceed max_lines lines."""
    suggestions = []
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return ["Could not parse source: SyntaxError detected."]

    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            length = node.end_lineno - node.lineno + 1
            if length > max_lines:
                suggestions.append(
                    f"Line {node.lineno}: Function `{node.name}` is {length} lines long. "
                    f"Consider breaking it into smaller functions (max {max_lines} lines)."
                )
    return suggestions


def check_missing_docstrings(source: str) -> list[str]:
    """Flag functions and classes that are missing docstrings."""
    suggestions = []
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return []

    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            if not (node.body and isinstance(node.body[0], ast.Expr) and
                    isinstance(node.body[0].value, ast.Constant)):
                kind = "Function" if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) else "Class"
                suggestions.append(
                    f"Line {node.lineno}: {kind} `{node.name}` is missing a docstring."
                )
    return suggestions


# --- Analyzer ---

def analyze(source: str) -> list[str]:
    """Run all rules against the provided source code and return suggestions."""
    suggestions = []
    suggestions.extend(check_print_statements(source))
    suggestions.extend(check_long_functions(source))
    suggestions.extend(check_missing_docstrings(source))
    return suggestions


# --- Entry point ---

def main():
    print("=== AI Code Reviewer ===")
    print("Paste your Python code below. Enter a blank line followed by END to finish.\n")

    lines = []
    while True:
        line = input()
        if line.strip() == "END":
            break
        lines.append(line)

    source = "\n".join(lines)

    if not source.strip():
        print("No code provided.")
        return

    suggestions = analyze(source)

    print("\n--- Review Results ---")
    if suggestions:
        for s in suggestions:
            print(f"  • {s}")
    else:
        print("  No issues found. Looks good!")


if __name__ == "__main__":
    main()
