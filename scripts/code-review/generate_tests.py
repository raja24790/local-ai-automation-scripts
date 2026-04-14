"""Generate unit tests for a Python or JavaScript file.

Usage:
    python scripts/code-review/generate_tests.py app/utils.py
    python scripts/code-review/generate_tests.py src/helpers.ts
"""
import sys
import argparse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))
from config.settings import chat, load_file, OUTPUT_DIR

SYSTEM = """You are an expert test writer. Generate comprehensive unit tests that cover:
- Happy path (normal usage)
- Edge cases (empty input, None/null, boundaries)
- Error cases (invalid types, missing data)
Use pytest for Python, Jest/Vitest for JavaScript/TypeScript.
Include clear test names that describe what's being tested."""


def generate_tests(file_path: str) -> str:
    code = load_file(file_path)
    ext = Path(file_path).suffix
    filename = Path(file_path).name

    if ext == ".py":
        framework = "pytest"
    elif ext in (".js", ".ts", ".tsx", ".jsx"):
        framework = "Jest or Vitest"
    else:
        framework = "appropriate test framework"

    prompt = f"""Generate comprehensive unit tests for this file using {framework}:

File: {filename}
```{ext.lstrip('.')}
{code}
```

Requirements:
- Test every public function/method
- Include happy path, edge cases, and error cases
- Use descriptive test names
- Add comments explaining what each test verifies
- Mock external dependencies if needed"""

    return chat(prompt, system=SYSTEM)


def main():
    parser = argparse.ArgumentParser(description="Generate tests for a code file")
    parser.add_argument("file", help="Path to code file")
    args = parser.parse_args()

    print(f"🧪 Generating tests for: {args.file}")
    result = generate_tests(args.file)

    print("\n" + result)

    stem = Path(args.file).stem
    ext = Path(args.file).suffix
    test_ext = ext if ext in (".py", ".ts", ".js") else ".py"
    out = OUTPUT_DIR / f"test_{stem}{test_ext}"
    out.write_text(result)
    print(f"\n💾 Saved to: {out}")


if __name__ == "__main__":
    main()
